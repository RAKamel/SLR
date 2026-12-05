r"""Download the open full-text versions found by find_versions.py (T1.11).

PowerShell (repo root):
    py -3 -P scripts\download_versions.py [--date 2026-11-24] [--ids R0007,R0012] [--workers 6]
    py -3 -P scripts\download_versions.py --selftest

Input : data/fulltext/version_candidates_2026-11-19.csv (find_versions.py output).
Target: records with >=1 high-confidence OPEN candidate (local, arxiv, s2, or an
        OpenAlex location flagged "oa: True"). DAI704 rows are not used.
Order : version_type published > accepted > preprint > unknown, then higher title_sim,
        then local before remote.
Rules : generic User-Agent, <=1 request/sec per host (arXiv: 1 per 3 s), timeout 60 s,
        max 3 tries with capped backoff, no cookies, no login, no challenge bypass, no
        Unpaywall. A host that answers 403/challenge/HTML is recorded as blocked and the
        next candidate is tried; a host with >=4 blocks and no success is skipped.
Check : %PDF magic, >=2 pages, and the title (normalised similarity >=0.85, windowed)
        or the DOI in the text of the first two pages. Failures go to wrong_document/.
Save  : published -> data/fulltext/recovered/<id>.pdf ; preprint/accepted/unknown ->
        data/fulltext/preprints/<id>.pdf. Nothing is overwritten: if the target exists
        with different bytes the new file is kept as <id>_alt_<sha8>.pdf and noted.
Text  : pdftotext -layout -enc UTF-8 (as identity_check.py) -> data/fulltext/text/<id>.txt
        and per-page data/fulltext/text_pages/<id>.txt ("=== PDF page N ==="); existing
        text files are never overwritten.
Never touches record_status.csv, the workbooks or paper/. Makes no eligibility judgement.
"""

import argparse
import csv
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unicodedata
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import urljoin, urlsplit

ROOT = Path(__file__).resolve().parent.parent
FT = ROOT / "data" / "fulltext"
USER_AGENT = "slr-review-script"
TYPE_RANK = {"published": 0, "accepted": 1, "preprint": 2, "unknown": 3}
LOG_FIELDS = ("id", "doi", "chosen_source", "version_type", "url_or_path", "status", "reason",
              "saved_path", "sha256", "pages", "title_sim_page1")
ATTEMPT_FIELDS = ("id", "source", "version_type", "url_or_path", "outcome", "reason")
MAX_BYTES = 80 * 1024 * 1024
ARXIV_STAMP = re.compile(r"arxiv\s*:\s*\d{4}\.\d{4,5}(?:v\d+)?\s*\[[a-z][a-z.\-]*\]", re.I)
CHALLENGE = re.compile(rb"just a moment|cf-chl|captcha|are you a robot|access denied|"
                       rb"verify you are human|enable javascript and cookies", re.I)


# ---------------------------------------------------------------- text helpers
def norm(value):
    t = unicodedata.normalize("NFKC", str(value or "")).casefold()
    t = t.replace("­", "").replace("​", "")
    return "".join(c for c in t if c.isalnum())


def norm_doi(value):
    t = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi\s*:\s*)", "", str(value or "").strip(), flags=re.I)
    return "".join(t.split()).casefold()


def best_window_sim(title, text):
    """Best SequenceMatcher ratio of the normalised title over windows of the text."""
    t, x = norm(title), norm(text)
    if not t or not x:
        return 0.0
    if t in x:
        return 1.0
    n, best = len(t), 0.0
    step = max(1, n // 4)
    for start in range(0, max(1, len(x) - n // 2), step):
        seg = x[start:start + n + n // 5]
        r = SequenceMatcher(None, t, seg, autojunk=False).ratio()
        if r > best:
            best = r
        if best >= 0.999:
            break
    return round(best, 4)


# ---------------------------------------------------------------- chooser
def is_open(r):
    return (r["source"] in ("local", "arxiv", "s2")
            or (r["source"] == "openalex" and "oa: True" in r["note"]))


def candidate_key(r):
    try:
        sim = float(r.get("title_sim") or 0)
    except ValueError:
        sim = 0.0
    return (TYPE_RANK.get(r.get("version_type"), 9), -sim, 0 if r["source"] == "local" else 1)


def choose(rows):
    """Order high-confidence OPEN rows of one record; drop duplicate locations."""
    rows = [r for r in rows if r["match_confidence"] == "high" and is_open(r)]
    rows.sort(key=candidate_key)
    seen, out = set(), []
    for r in rows:
        loc = r["url_or_path"].strip()
        if loc and loc not in seen:
            seen.add(loc)
            out.append(r)
    return out


# ---------------------------------------------------------------- PDF handling
def pdftotext(path):
    res = subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", str(path), "-"],
                         capture_output=True, check=True, timeout=180)
    text = res.stdout.decode("utf-8", errors="replace")
    return text.replace("\r\n", "\n").replace("\r", "\n")


def page_list(text):
    pages = text.split("\f")
    if pages and not pages[-1].strip():
        pages = pages[:-1]
    return pages


def validate(path, rec_title, rec_doi, min_pages=2, threshold=0.85):
    """Return (ok, reason, pages, title_sim_page1, text, is_arxiv_stamped)."""
    with open(path, "rb") as fh:
        head = fh.read(1024)
    if not head.lstrip(b"\x00 \r\n\t").startswith(b"%PDF"):
        return False, "not a pdf (html/challenge page)", 0, 0.0, "", False
    try:
        text = pdftotext(path)
    except Exception as exc:
        return False, f"unreadable pdf ({type(exc).__name__})", 0, 0.0, "", False
    pages = page_list(text)
    n = len(pages)
    if n < min_pages:
        return False, f"pdf has {n} page(s) (need >={min_pages})", n, 0.0, text, False
    p1 = pages[0]
    first2 = "\n".join(pages[:2])
    sim1 = best_window_sim(rec_title, p1)
    sim2 = best_window_sim(rec_title, first2)
    doi = norm_doi(rec_doi)
    doi_hit = bool(doi) and doi in "".join(first2.split()).casefold()
    stamped = bool(ARXIV_STAMP.search(p1))
    if sim2 >= threshold or doi_hit:
        return True, ("doi in first 2 pages" if doi_hit and sim2 < threshold else "title match"), n, sim1, text, stamped
    return False, f"title not found in first 2 pages (sim {sim2:.2f} < {threshold}) and no DOI", n, sim1, text, stamped


# ---------------------------------------------------------------- HTTP
class Fetcher:
    def __init__(self):
        import requests
        self.requests = requests
        self.local = threading.local()
        self.guard = threading.Lock()
        self.hosts = {}
        self.blocks = Counter()
        self.successes = Counter()

    def session(self):
        if not hasattr(self.local, "s"):
            s = self.requests.Session()
            s.headers.update({"User-Agent": USER_AGENT, "Accept": "application/pdf,*/*;q=0.8"})
            s.cookies.set_policy(__import__('http.cookiejar').cookiejar.DefaultCookiePolicy(allowed_domains=[]))
            # (empty allowed_domains list blocks every cookie: no session state is kept)
            self.local.s = s
        return self.local.s

    def host_state(self, url):
        h = (urlsplit(url).hostname or "").lower()
        key = "arxiv.org" if h.endswith("arxiv.org") else h
        with self.guard:
            return key, self.hosts.setdefault(key, [threading.Lock(), 0.0])

    def host_skipped(self, url):
        key = self.host_state(url)[0]
        return self.blocks[key] >= 4 and self.successes[key] == 0

    def fetch(self, url, dest):
        """Download url to dest. Returns (outcome, reason); outcome in ok|blocked|failed."""
        current = url
        for _hop in range(6):
            key, st = self.host_state(current)
            gap = 3.0 if key == "arxiv.org" else 1.0
            resp = None
            for attempt in range(3):
                with st[0]:
                    time.sleep(max(0.0, st[1] - time.monotonic()))
                    try:
                        resp = self.session().get(current, timeout=(15, 60), stream=True,
                                                  allow_redirects=False)
                    except self.requests.RequestException as exc:
                        st[1] = time.monotonic() + gap
                        resp = None
                        err = f"network {type(exc).__name__}"
                    else:
                        st[1] = time.monotonic() + gap
                        err = ""
                if resp is None:
                    if attempt < 2:
                        time.sleep(min(2 ** (attempt + 1), 8))
                        continue
                    return "failed", err
                code = resp.status_code
                if code in (429,) or 500 <= code <= 599:
                    ra = resp.headers.get("Retry-After", "")
                    resp.close()
                    if attempt < 2:
                        wait = min(float(ra) if ra.replace(".", "", 1).isdigit() else 2 ** (attempt + 1), 20)
                        time.sleep(wait)
                        continue
                    self.blocks[key] += (1 if code == 429 else 0)
                    return ("blocked" if code == 429 else "failed"), f"http {code}"
                break
            code = resp.status_code
            if code in (301, 302, 303, 307, 308):
                target = urljoin(current, resp.headers.get("Location", ""))
                resp.close()
                if urlsplit(target).scheme not in ("http", "https") or target == current:
                    return "failed", "invalid redirect"
                current = target
                continue
            if code in (202, 401, 403, 451):  # 202 = bot-check/deferred answer from publishers
                resp.close()
                self.blocks[key] += 1
                return "blocked", f"http {code}" + (" (bot-check/deferred, no content)" if code == 202 else "")
            if code != 200:
                resp.close()
                return "failed", f"http {code}"
            ctype = resp.headers.get("Content-Type", "").lower()
            total, first = 0, b""
            try:
                with open(dest, "wb") as fh:
                    for chunk in resp.iter_content(65536):
                        if not first:
                            first = chunk[:2048]
                        total += len(chunk)
                        if total > MAX_BYTES:
                            return "failed", "file too large"
                        fh.write(chunk)
            except self.requests.RequestException as exc:
                return "failed", f"network {type(exc).__name__}"
            finally:
                resp.close()
            if first.lstrip(b"\x00 \r\n\t").startswith(b"%PDF"):
                self.successes[key] += 1
                return "ok", ""
            if CHALLENGE.search(first) or ("html" in ctype and total < 20000):
                self.blocks[key] += 1
                return "blocked", f"html/challenge page ({ctype or 'no type'})"
            self.blocks[key] += 1
            return "blocked", f"html landing page, not a pdf ({ctype or 'no type'})"
        return "failed", "too many redirects"


def arxiv_pdf_url(url):
    m = re.match(r"https?://(?:www\.)?arxiv\.org/abs/(.+)$", url)
    return f"https://arxiv.org/pdf/{m.group(1)}" if m else url


# ---------------------------------------------------------------- saving
def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def save_valid(tmp, rec_id, vtype, sha):
    """Copy tmp into recovered/ (published) or preprints/ (else). Returns (path, note)."""
    folder = FT / ("recovered" if vtype == "published" else "preprints")
    folder.mkdir(parents=True, exist_ok=True)
    dest = folder / f"{rec_id}.pdf"
    note = ""
    if dest.exists():
        if sha256_file(dest) == sha:
            return dest, "identical file already present"
        dest = folder / f"{rec_id}_alt_{sha[:8]}.pdf"
        note = f"existing {rec_id}.pdf kept (different bytes); saved as {dest.name}"
        if dest.exists():
            return dest, note + "; alt already present"
    shutil.copy2(tmp, dest)
    return dest, note


def write_text(pdf_path, stem, text):
    """Write text/<stem>.txt and text_pages/<stem>.txt unless they already exist."""
    out = []
    for sub in ("text", "text_pages"):
        (FT / sub).mkdir(parents=True, exist_ok=True)
    tp = FT / "text" / f"{stem}.txt"
    if not tp.exists():
        tp.write_text(text, encoding="utf-8", newline="")
        out.append("text")
    pp = FT / "text_pages" / f"{stem}.txt"
    if not pp.exists():
        body = "".join(f"=== PDF page {i} ===\r\n{p.strip(chr(10))}\r\n\r\n"
                       for i, p in enumerate(page_list(text), 1))
        pp.write_text(body, encoding="utf-8", newline="")
        out.append("text_pages")
    return out


def reject(tmp, rec_id, n, reason):
    wd = FT / "wrong_document"
    wd.mkdir(parents=True, exist_ok=True)
    dest = wd / f"{rec_id}__vd_{n}.pdf"
    try:
        with open(tmp, "rb") as fh:
            if fh.read(5).lstrip().startswith(b"%PDF"):
                shutil.copy2(tmp, dest)
                (wd / f"{rec_id}__vd_{n}.reason.txt").write_text(reason + "\n", encoding="utf-8")
                return dest
    except OSError:
        pass
    return None


# ---------------------------------------------------------------- per record
def process_record(rec_id, rows, fetcher, tmpdir, lock_attempts, attempts):
    cands = choose(rows)
    base = rows[0]
    log = dict.fromkeys(LOG_FIELDS, "")
    log.update(id=rec_id, doi=base["doi"])
    if not cands:
        log.update(status="no_candidate", reason="no high-confidence open candidate")
        return log
    statuses, rej_info, last_reason = [], None, ""
    for n, c in enumerate(cands, 1):
        loc, vtype = c["url_or_path"].strip(), c["version_type"]
        tmp = Path(tmpdir) / f"{rec_id}_{n}.pdf"

        def att(outcome, reason):
            with lock_attempts:
                attempts.append({"id": rec_id, "source": c["source"], "version_type": vtype,
                                 "url_or_path": loc, "outcome": outcome, "reason": reason})

        if c["source"] == "local":
            src = ROOT / loc
            if not src.is_file():
                statuses.append("failed"); last_reason = "local file missing"; att("failed", last_reason)
                continue
            shutil.copyfile(src, tmp)  # copy, never move
        else:
            url = arxiv_pdf_url(loc)
            if fetcher.host_skipped(url):
                statuses.append("blocked"); last_reason = "host skipped after repeated blocks"
                att("blocked", last_reason)
                continue
            outcome, why = fetcher.fetch(url, tmp)
            if outcome != "ok":
                statuses.append(outcome); last_reason = why; att(outcome, why)
                continue
        ok, why, pages, sim1, text, stamped = validate(tmp, c["title"], c["doi"])
        if not ok:
            wd = reject(tmp, rec_id, n, why)
            statuses.append("rejected"); last_reason = why; att("rejected", why)
            if rej_info is None:
                rej_info = (c, why, wd, pages, sim1, tmp)
            continue
        final_type = "preprint" if (stamped or "arxiv.org" in loc) else vtype
        sha = sha256_file(tmp)
        if c["source"] == "local" and (ROOT / loc).resolve().parent in ((FT / "recovered").resolve(), (FT / "preprints").resolve()) \
                and sha == sha256_file(ROOT / loc):
            dest, note = ROOT / loc, "already in place (local copy kept as is)"
        else:
            dest, note = save_valid(tmp, rec_id, final_type, sha)
        written = write_text(dest, dest.stem, text)
        att("ok", why)
        reasons = [why]
        if final_type != vtype:
            reasons.append(f"version_type {vtype}->{final_type} (arXiv-stamped/arXiv source)")
        if final_type == "unknown":
            reasons.append("version unknown: stored in preprints/, not claimed as published")
        if note:
            reasons.append(note)
        if written:
            reasons.append("text written: " + "+".join(written))
        if n > 1:
            reasons.append(f"candidate {n}/{len(cands)}")
        log.update(chosen_source=c["source"], version_type=final_type, url_or_path=loc,
                   status="ok", reason="; ".join(reasons), saved_path=str(dest.relative_to(ROOT)).replace("\\", "/"),
                   sha256=sha, pages=pages, title_sim_page1=sim1)
        return log
    # no candidate succeeded
    if "rejected" in statuses and rej_info:
        c, why, wd, pages, sim1, _ = rej_info
        log.update(chosen_source=c["source"], version_type=c["version_type"], url_or_path=c["url_or_path"],
                   status="rejected", reason=why + f" ({statuses.count('rejected')} rejected of {len(cands)} tried)",
                   saved_path=str(wd.relative_to(ROOT)).replace("\\", "/") if wd else "",
                   pages=pages, title_sim_page1=sim1)
    else:
        status = "blocked" if "blocked" in statuses else "failed"
        c = cands[0]
        log.update(chosen_source=c["source"], version_type=c["version_type"], url_or_path=c["url_or_path"],
                   status=status, reason=f"{last_reason} ({len(cands)} candidate(s) tried)")
    return log


# ---------------------------------------------------------------- main
def write_csv(path, fields, rows):
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def summary(path, logs, date, n_targets, n_all, host_blocks):
    st = Counter(r["status"] for r in logs)
    ok = [r for r in logs if r["status"] == "ok"]
    vt = Counter(r["version_type"] for r in ok)
    lines = [f"# Version downloads ({date}, T1.11)", "",
             f"Records in candidate file: {n_all}; target set (>=1 high-confidence open candidate): {n_targets}.", "",
             "## Status", "", "| status | records |", "|---|---|"]
    for s in ("ok", "rejected", "blocked", "failed", "no_candidate"):
        lines.append(f"| {s} | {st.get(s, 0)} |")
    lines += ["", "## Version type of the ok copies", "", "| version_type | records | stored in |", "|---|---|---|"]
    for t in ("published", "accepted", "preprint", "unknown"):
        lines.append(f"| {t} | {vt.get(t, 0)} | {'recovered/' if t == 'published' else 'preprints/'} |")
    lines += ["", "Sources of ok copies: " + ", ".join(f"{k}={v}" for k, v in Counter(r["chosen_source"] for r in ok).items()),
              "", "Hosts with blocks (count): " + (", ".join(f"{h}={n}" for h, n in host_blocks.most_common(12)) or "none"), "",
              "Notes: version_type 'unknown' copies are stored in preprints/ (not claimed as published). "
              "Notes on alt copies/identical files are in the reason column. Eligibility is not judged here; "
              "record_status.csv is untouched.", "",
              "## Records still without a usable copy (library access or author request needed)", ""]
    miss = [r for r in logs if r["status"] != "ok"]
    lines.append(f"{len(miss)} records. Format: id (status: reason)")
    lines.append("")
    for r in sorted(miss, key=lambda r: r["id"]):
        lines.append(f"- {r['id']} ({r['status']}: {r['reason'][:110]})")
    lines.append("")
    lines.append("Records outside the target set (no high-confidence open candidate) are not listed here; "
                 "see version_candidates_2026-11-19_summary.md bucket C.")
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def run(date, only, workers):
    src = FT / __import__("os").environ.get("SLR_CANDIDATES", "version_candidates_2026-11-19.csv")  # later discovery runs
    with open(src, encoding="utf-8-sig", newline="") as fh:
        allrows = list(csv.DictReader(fh))
    by = {}
    for r in allrows:
        by.setdefault(r["id"], []).append(r)
    ids_all = sorted(by)
    targets = [i for i in ids_all if choose(by[i])]
    if only:
        targets = [i for i in targets if i in only]
    print(f"{len(ids_all)} records in file; {len(targets)} targets", flush=True)
    fetcher = Fetcher()
    attempts, lock = [], threading.Lock()
    logs = {}
    with tempfile.TemporaryDirectory(prefix="slr_vd_") as tmpdir:
        def work(i):
            try:
                logs[i] = process_record(i, by[i], fetcher, tmpdir, lock, attempts)
            except Exception as exc:  # keep the run going; record the failure
                lg = dict.fromkeys(LOG_FIELDS, "")
                lg.update(id=i, doi=by[i][0]["doi"], status="failed", reason=f"internal error {type(exc).__name__}: {exc}")
                logs[i] = lg
            print(i, logs[i]["status"], logs[i]["version_type"], logs[i]["reason"][:70], flush=True)
        with ThreadPoolExecutor(max_workers=workers) as ex:
            list(ex.map(work, targets))
    out_rows = [logs[i] for i in targets]
    out = FT / f"version_downloads_{date}.csv"
    write_csv(out, LOG_FIELDS, out_rows)
    write_csv(FT / f"version_downloads_{date}_attempts.csv", ATTEMPT_FIELDS, sorted(attempts, key=lambda a: a["id"]))
    summary(FT / f"version_downloads_{date}_summary.md", out_rows, date, len(targets), len(ids_all), fetcher.blocks)
    print(Counter(r["status"] for r in out_rows))


# ---------------------------------------------------------------- selftest
def selftest():
    mk = lambda s, v, sim, src="s2", conf="high", note="": {
        "id": "R1", "doi": "", "title": "T", "source": src, "version_type": v, "url_or_path": s,
        "title_sim": str(sim), "match_confidence": conf, "note": note}
    rows = [mk("u_pre", "preprint", 1.0), mk("u_pub_lo", "published", 0.96, "openalex", note="oa: True"),
            mk("u_pub_hi", "published", 0.99, "openalex", note="oa: True"), mk("u_unk", "unknown", 1.0),
            mk("u_acc", "accepted", 0.97, "openalex", note="oa: True"), mk("u_closed", "published", 1.0, "openalex", note="oa: False"),
            mk("u_med", "published", 1.0, conf="medium"), mk("data/x.pdf", "preprint", 1.0, "local"),
            mk("u_pub_hi", "published", 0.99, "openalex", note="oa: True")]
    order = [r["url_or_path"] for r in choose(rows)]
    assert order == ["u_pub_hi", "u_pub_lo", "u_acc", "data/x.pdf", "u_pre", "u_unk"], order
    assert choose([mk("u", "published", 1.0, conf="low")]) == []
    assert arxiv_pdf_url("https://arxiv.org/abs/2507.17518") == "https://arxiv.org/pdf/2507.17518"
    assert best_window_sim("Deep Learning for Phishing Detection", "intro\nDeep learning for phishing detection: a survey\nabc") == 1.0
    assert best_window_sim("Deep Learning for Phishing Detection", "Deep learnin for phising detection x") >= 0.85
    assert best_window_sim("Deep Learning for Phishing Detection", "Quantum gravity lattice models of spacetime foam") < 0.6
    try:
        import fitz
    except ImportError:
        print("selftest: chooser ok; validator PDF cases skipped (PyMuPDF missing)")
        return
    d = Path(tempfile.mkdtemp(prefix="slr_vd_self_"))
    def pdf(name, pages_text):
        doc = fitz.open()
        for t in pages_text:
            doc.new_page().insert_text((72, 100), t)
        p = d / name
        doc.save(p)
        doc.close()
        return p
    title = "Deep Learning for Phishing Detection"
    good = pdf("good.pdf", [title + " arXiv:2401.01234v1 [cs.CR]", "body two"])
    ok, why, n, sim, _, stamped = validate(good, title, "")
    assert ok and n == 2 and sim >= 0.99 and stamped, (ok, why, n, sim, stamped)
    wrong = pdf("wrong.pdf", ["Quantum gravity lattice models of spacetime foam", "other"])
    ok, why, *_ = validate(wrong, title, ""); assert not ok and "title not found" in why, why
    doi_pdf = pdf("doi.pdf", ["Something else entirely https://doi.org/10.1000/ABC.123", "x"])
    ok, why, *_ = validate(doi_pdf, title, "10.1000/abc.123"); assert ok and "doi" in why, why
    one = pdf("one.pdf", [title])
    ok, why, *_ = validate(one, title, ""); assert not ok and "page" in why, why
    html = d / "h.pdf"; html.write_bytes(b"<html>Just a moment</html>")
    ok, why, *_ = validate(html, title, ""); assert not ok and "not a pdf" in why, why
    shutil.rmtree(d, ignore_errors=True)
    print("selftest ok")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--date", default="2026-11-24")
    ap.add_argument("--ids", default="")
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    if a.selftest:
        selftest()
    else:
        run(a.date, {x.strip() for x in a.ids.split(",") if x.strip()}, a.workers)
