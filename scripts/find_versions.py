"""T1.11: discovery of candidate full-text versions for the not_retrieved records. DISCOVERY ONLY: downloads nothing.

  py -3 -P scripts\\find_versions.py --selftest
  py -3 -P scripts\\find_versions.py [--date 2026-11-19] [--skip arxiv,openalex,s2] [--dai704 PATH]

Sources, per record with stage == not_retrieved in data/screening/record_status.csv:
  local     files named <id>*.pdf in data/fulltext/{preprints,recovered,.}  (wrong_document/ ignored)
  arxiv     export.arxiv.org title search
  openalex  works by DOI (batched); title search when the record has no DOI; every OA location
  s2        Semantic Scholar batch by DOI: openAccessPdf and the ArXiv external id
  dai704    read-only look at the sibling project's PDFs (matched by DOI, else by exact normalised title)
No Unpaywall, no e-mail or other personal data in any request; generic User-Agent.
Network answers are cached in data/fulltext/_find_versions_cache.json so a rerun is cheap.
"""
import argparse, csv, difflib, json, re, sys, time, unicodedata
import urllib.parse, urllib.request, urllib.error
import xml.etree.ElementTree as ET
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parents[1]
UA = "slr-review-script"
COLS = ["id", "doi", "title", "year", "first_author", "source", "version_type", "url_or_path",
        "title_sim", "author_match", "year_diff", "match_confidence", "note"]
DAI = Path(r"C:\Users\Ramy85\OneDrive - Ajman University\Courses\DAI704 – Advanced Artificial Intelligence\Project")


# ---------------------------------------------------------------- scoring
def norm(s):
    s = unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", s)).strip()


def norm_doi(d):
    d = (d or "").strip().lower()
    d = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:)", "", d)
    return d


def title_sim(a, b):
    a, b = norm(a), norm(b)
    return round(difflib.SequenceMatcher(None, a, b).ratio(), 3) if a and b else 0.0


def surname(author):
    """First-author surname from 'Surname I.', 'Surname, Given' or 'Given Surname'."""
    a = unicodedata.normalize("NFKD", str(author or "")).encode("ascii", "ignore").decode().strip()
    if not a:
        return ""
    if "," in a:
        return norm(a.split(",")[0])
    parts = a.split()
    # 'Surname I.' / 'Surname IJ' (trailing initials) vs 'Given Surname'
    if len(parts) > 1 and re.fullmatch(r"([A-Z]\.?-?)+", parts[-1]):
        return norm(" ".join(parts[:-1]))
    return norm(parts[-1])


def first_author(authors):
    return re.split(r";| and ", str(authors or ""))[0].strip()


def confidence(sim, auth_ok):
    if sim >= 0.95 and auth_ok:
        return "high"
    if sim >= 0.85 or (sim >= 0.70 and auth_ok):
        return "medium"
    return "low"


def score(rec, cand_title, cand_first_author, cand_year):
    sim = title_sim(rec["title"], cand_title)
    a_ok = bool(cand_first_author) and surname(rec["first_author"]) == surname(cand_first_author)
    try:
        yd = abs(int(rec["year"]) - int(cand_year))
    except (TypeError, ValueError):
        yd = ""
    return sim, ("Y" if a_ok else "N"), yd, confidence(sim, a_ok)


def selftest():
    rec = {"title": "Agent-driven security as code for NIS2 compliance", "first_author": "Opirskyy I.", "year": 2026}
    s1 = score(rec, "Agent-Driven Security-as-Code for NIS2 Compliance", "Ivan Opirskyy", 2026)
    assert s1[3] == "high" and s1[1] == "Y" and s1[2] == 0, s1                       # same paper, different punctuation/author format
    s2 = score(rec, "Agent-driven security as code for NIS2 compliance", "Jane Smith", 2025)
    assert s2[3] == "medium" and s2[1] == "N" and s2[2] == 1, s2                      # right title, wrong first author
    s3 = score(rec, "A survey of quantum key distribution networks", "Opirskyy, Ivan", 2019)
    assert s3[3] == "low" and s3[0] < 0.5 and s3[2] == 7, s3                          # unrelated title
    assert surname("Smith, John") == "smith" and surname("John A. Smith") == "smith" and surname("Wang X.") == "wang"
    assert norm_doi("https://doi.org/10.1/ABC") == "10.1/abc"
    print("selftest OK:", s1, s2, s3)


# ---------------------------------------------------------------- http + cache
class Net:
    def __init__(self, cache_path):
        self.path = cache_path
        self.cache = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.exists() else {}
        self.last = {}
        self.errors = []
        self.failed = set()       # (host, record id) whose lookup gave up: "no candidate" there means "unknown", not "none"

    def save(self):
        self.path.write_text(json.dumps(self.cache, ensure_ascii=False), encoding="utf-8")

    def get(self, key, url, host, gap, data=None, tries=3, parse="json", ids=()):
        r = self._get(key, url, host, gap, data, tries, parse)
        if r is None and key not in self.cache:       # a real failure (not a cached 404)
            self.failed.update((host, i) for i in ids)
        return r

    def _get(self, key, url, host, gap, data, tries, parse):
        if key in self.cache:
            return self.cache[key]
        wait = gap
        for k in range(tries):
            dt = time.time() - self.last.get(host, 0)
            if dt < wait:
                time.sleep(wait - dt)
            self.last[host] = time.time()
            req = urllib.request.Request(url, data=data, headers={"User-Agent": UA, "Accept": "application/json"})
            if data:
                req.add_header("Content-Type", "application/json")
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    body = r.read().decode("utf-8", "replace")
                out = json.loads(body) if parse == "json" else body
                self.cache[key] = out
                return out
            except urllib.error.HTTPError as e:
                if e.code in (429, 500, 502, 503, 504):
                    wait = min(max(wait * 2, 5), 60)
                    self.errors.append(f"{host} HTTP {e.code} (retry {k + 1}, wait {wait:.0f}s)")
                    continue
                if e.code == 404:
                    self.cache[key] = None
                    return None
                self.errors.append(f"{host} HTTP {e.code} {url[:90]}")
                return None
            except Exception as e:  # network hiccup
                self.errors.append(f"{host} {type(e).__name__} {url[:90]}")
                wait = min(max(wait * 2, 5), 60)
        self.errors.append(f"{host} gave up {url[:90]}")
        return None


# ---------------------------------------------------------------- data
def load_records():
    import openpyxl
    status = {r["id"]: r for r in csv.DictReader(open(ROOT / "data/screening/record_status.csv", encoding="utf-8"))}
    want = {i for i, r in status.items() if r["stage"] == "not_retrieved"}
    ws = openpyxl.load_workbook(ROOT / "data/screening/corpus.xlsx", read_only=True)["corpus"]
    it = ws.iter_rows(values_only=True)
    h = next(it)
    out = {}
    for row in it:
        r = dict(zip(h, row))
        if r["id"] in want:
            out[r["id"]] = {"id": r["id"], "doi": norm_doi(r["doi"]), "title": r["title"] or "",
                            "year": r["year"] or "", "first_author": first_author(r["authors"]),
                            "channel": status[r["id"]]["channel"]}
    missing = want - set(out)
    if missing:
        print("WARNING: not_retrieved ids missing from corpus.xlsx:", sorted(missing), file=sys.stderr)
    return out


def row(rec, source, vtype, loc, sim, a, yd, conf, note=""):
    return {"id": rec["id"], "doi": rec["doi"], "title": rec["title"], "year": rec["year"],
            "first_author": rec["first_author"], "source": source, "version_type": vtype, "url_or_path": loc,
            "title_sim": sim, "author_match": a, "year_diff": yd, "match_confidence": conf, "note": note}


# ---------------------------------------------------------------- sources
def find_local(recs):
    out = []
    ident = {}
    for f in ("identity_check_2026-11-04.csv", "identity_check_2026-11-07.csv"):
        p = ROOT / "data/fulltext" / f
        if p.exists():
            for r in csv.DictReader(open(p, encoding="utf-8")):
                ident[r["id"]] = r
    prer = {}
    p = ROOT / "data/extraction/preprint_rule_applied_2026-11-06.csv"
    if p.exists():
        prer = {r["id"]: r for r in csv.DictReader(open(p, encoding="utf-8"))}
    for sub in ("preprints", "recovered", ""):
        d = ROOT / "data/fulltext" / sub
        for f in sorted(d.glob("R[0-9][0-9][0-9][0-9]*.pdf")):
            rid = f.name[:5]
            if rid not in recs or "not_the_paper" in f.name:
                continue
            rec = recs[rid]
            rel = f.relative_to(ROOT).as_posix()
            txt = ROOT / "data/fulltext/text" / (rid + ".txt")
            note, sim, conf, a = [], "", "low", ""
            if txt.exists():
                head = norm(txt.read_text(encoding="utf-8", errors="replace")[:8000])
                toks = norm(rec["title"]).split()
                sim = round(sum(t in set(head.split()) for t in toks) / max(1, len(toks)), 3)
                a = "Y" if surname(rec["first_author"]) and surname(rec["first_author"]) in head else "N"
                conf = confidence(sim if sim >= 0.95 else sim * 0.9, a == "Y")
                note.append("title_sim = share of title words found in first 8000 chars of extracted text (not edit distance)")
            elif rid in ident:
                ok = ident[rid]["title_match"] == "Y"
                sim, a, conf = (1.0, "", "medium" if ok else "low")
                note.append("identity_check title_match=" + ident[rid]["title_match"] + "; no author check (rule relaxed), so capped at medium")
            vt = "unknown"
            if rid in prer or sub == "preprints":
                vt = "preprint"
                if rid in prer:
                    note.append("preprint_rule_applied: arxiv " + prer[rid]["arxiv_id"])
            elif rid in ident and ident[rid].get("version_guess") not in (None, "", "unknown"):
                vt = ident[rid]["version_guess"]
            if rid in ident and ident[rid].get("flag") not in (None, "", "OK"):
                note.append("identity flag " + ident[rid]["flag"])
            out.append(row(rec, "local", vt, rel, sim, a, "", conf, "; ".join(note)))
    return out


def arxiv_search(net, rec):
    t = norm(rec["title"])
    queries = [f'ti:"{t}"']
    words = [w for w in t.split() if len(w) > 3][:8]
    if words:
        queries.append(" AND ".join("ti:" + w for w in words))
    out = []
    for q in queries:
        url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": q, "max_results": 3})
        xml = net.get("arxiv:" + q, url, "arxiv", 3.2, parse="text", ids=[rec["id"]])
        if not xml:
            continue
        ns = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
        for e in ET.fromstring(xml).findall("a:entry", ns):
            t2 = " ".join((e.findtext("a:title", "", ns) or "").split())
            au = [x.findtext("a:name", "", ns) for x in e.findall("a:author", ns)]
            yr = (e.findtext("a:published", "", ns) or "")[:4]
            aid = e.findtext("a:id", "", ns)
            doi2 = norm_doi(e.findtext("x:doi", "", ns))
            jr = e.findtext("x:journal_ref", "", ns) or ""
            out.append((aid, t2, au[0] if au else "", yr, doi2, jr))
        if any(title_sim(rec["title"], c[1]) >= 0.9 for c in out):
            break
    return out


def find_arxiv(net, recs):
    rows = []
    for i, rec in enumerate(recs.values()):
        for aid, t2, a1, yr, doi2, jr in arxiv_search(net, rec):
            sim, a, yd, conf = score(rec, t2, a1, yr)
            if sim < 0.6:
                continue
            note = "arXiv title: " + t2
            if doi2:
                note += f"; arXiv-declared DOI {doi2}" + (" (= record DOI)" if doi2 == rec["doi"] else "")
            if jr:
                note += "; journal_ref: " + jr
            rows.append(row(rec, "arxiv", "preprint", aid, sim, a, yd, conf, note))
        if i % 25 == 24:
            net.save()
            print(f"  arxiv {i + 1}/{len(recs)}", flush=True)
    net.save()
    return rows


OA_SEL = "id,doi,title,publication_year,authorships,best_oa_location,locations,open_access"
VMAP = {"publishedVersion": "published", "acceptedVersion": "accepted", "submittedVersion": "preprint"}


def oa_rows(rec, w, how):
    out, seen = [], set()
    a1 = ((w.get("authorships") or [{}])[0].get("author") or {}).get("display_name", "") if w.get("authorships") else ""
    sim, a, yd, conf = score(rec, w.get("title") or "", a1, w.get("publication_year"))
    best = (w.get("best_oa_location") or {}).get("landing_page_url") or ""
    for loc in (w.get("locations") or []):
        url = loc.get("pdf_url") or (loc.get("landing_page_url") if loc.get("is_oa") else "")
        if not url or url in seen:
            continue
        seen.add(url)
        src = (loc.get("source") or {}).get("display_name") or ""
        note = f"{how}; host: {src}; oa: {loc.get('is_oa')}; license: {loc.get('license')}"
        if (loc.get("landing_page_url") or "") == best and best:
            note += "; best_oa_location"
        out.append(row(rec, "openalex", VMAP.get(loc.get("version"), "unknown"), url, sim, a, yd, conf, note))
    return out


def find_openalex(net, recs):
    rows, with_doi = [], [r for r in recs.values() if r["doi"]]
    for k in range(0, len(with_doi), 40):
        chunk = with_doi[k:k + 40]
        flt = "doi:" + "|".join("https://doi.org/" + r["doi"] for r in chunk)
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode({"filter": flt, "per-page": 50, "select": OA_SEL})
        res = net.get("oa:" + flt, url, "openalex", 0.3, ids=[r["id"] for r in chunk])
        by = {norm_doi(w.get("doi")): w for w in (res or {}).get("results", [])}
        for r in chunk:
            if r["doi"] in by:
                rows += oa_rows(r, by[r["doi"]], "by DOI")
    for r in recs.values():
        if r["doi"]:
            continue
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(
            {"search": r["title"], "per-page": 3, "select": OA_SEL})
        res = net.get("oa-title:" + r["title"], url, "openalex", 0.3, ids=[r["id"]])
        for w in (res or {}).get("results", []):
            if title_sim(r["title"], w.get("title")) >= 0.85:
                rows += oa_rows(r, w, "by title search (no DOI on record)")
    net.save()
    return rows


S2_F = "title,year,authors,externalIds,openAccessPdf"


def s2_rows(rec, p, how):
    a1 = (p.get("authors") or [{}])[0].get("name", "") if p.get("authors") else ""
    sim, a, yd, conf = score(rec, p.get("title") or "", a1, p.get("year"))
    out = []
    pdf = (p.get("openAccessPdf") or {}).get("url")
    ext = p.get("externalIds") or {}
    if pdf:
        vt = "preprint" if re.search(r"arxiv|biorxiv|medrxiv|ssrn|researchgate", pdf, re.I) else "unknown"
        out.append(row(rec, "s2", vt, pdf, sim, a, yd, conf, how + "; openAccessPdf (" + ((p["openAccessPdf"].get("status") or "")) + ")"))
    if ext.get("ArXiv"):
        out.append(row(rec, "s2", "preprint", "https://arxiv.org/abs/" + ext["ArXiv"], sim, a, yd, conf, how + "; externalIds.ArXiv"))
    return out


def find_s2(net, recs):
    rows, with_doi = [], [r for r in recs.values() if r["doi"]]
    for k in range(0, len(with_doi), 100):
        chunk = with_doi[k:k + 100]
        key = "s2:" + "|".join(r["doi"] for r in chunk)
        body = json.dumps({"ids": ["DOI:" + r["doi"] for r in chunk]}).encode()
        res = net.get(key, "https://api.semanticscholar.org/graph/v1/paper/batch?fields=" + S2_F,
                      "s2", 5.0, data=body, ids=[r["id"] for r in chunk])
        for r, p in zip(chunk, res or []):
            if p:
                rows += s2_rows(r, p, "by DOI")
    for r in recs.values():
        if r["doi"]:
            continue
        url = "https://api.semanticscholar.org/graph/v1/paper/search/match?" + urllib.parse.urlencode(
            {"query": r["title"], "fields": S2_F})
        res = net.get("s2-title:" + r["title"], url, "s2", 5.0, ids=[r["id"]])
        for p in (res or {}).get("data", []):
            if title_sim(r["title"], p.get("title")) >= 0.85:
                rows += s2_rows(r, p, "by title match (no DOI on record)")
    net.save()
    return rows


def find_dai704(recs, dai):
    """Read-only. Returns candidate rows + the list of DAI704 PDFs examined."""
    out, root = [], dai / "stages/03-screening/output"
    if not root.exists():
        print("DAI704 folder not found; skipped", file=sys.stderr)
        return out, 0
    meta = {}  # file stem -> (title, doi, kind)
    def rd(p):
        return list(csv.DictReader(open(p, encoding="utf-8-sig"))) if p.exists() else []
    for r in rd(root / "records.csv"):
        meta[r["id"]] = (r["title"], norm_doi(r.get("doi")), "record")
    for r in rd(root / "cited_works/_work/cw_retrieval_input.csv"):
        meta.setdefault(r["id"], (r["title"], norm_doi(r.get("doi")), "cited_work"))
    for r in rd(root / "retrieval_ledger.csv"):  # ledger gives DOI + non-standard file names
        for fn in (r.get("pass2_file_name"), r.get("file_name")):
            if fn and fn.lower().endswith(".pdf") and fn[:-4] not in meta:
                meta[fn[:-4]] = (meta.get(r["id"], ("", "", ""))[0], norm_doi(r.get("doi")), "record")
    for r in rd(root / "uni_access_log.csv"):     # DOI of university-access downloads (file is <id>.pdf)
        if r.get("result") == "downloaded" and r["id"] not in meta:
            meta[r["id"]] = ("", norm_doi(r.get("doi")), "record")
    pdfs = sorted(dai.rglob("*.pdf"))              # recursive, as asked; unmapped files simply do not match
    by_doi = {r["doi"]: r for r in recs.values() if r["doi"]}
    by_title = {norm(r["title"]): r for r in recs.values()}
    for f in pdfs:
        t, doi, kind = meta.get(f.stem, ("", "", ""))
        rec = by_doi.get(doi) if doi else None
        how = "DOI"
        if rec is None and t and norm(t) in by_title:
            rec, how = by_title[norm(t)], "exact normalised title"
        if rec is None:
            continue
        head = ""
        txt = f.with_suffix(".txt")
        if txt.exists():
            head = norm(txt.read_text(encoding="utf-8", errors="replace")[:8000])
        toks = norm(rec["title"]).split()
        inpdf = round(sum(x in set(head.split()) for x in toks) / max(1, len(toks)), 3) if head else ""
        a = ("Y" if surname(rec["first_author"]) in head else "N") if head else ""
        sim = title_sim(rec["title"], t) if t else ""
        conf = confidence(sim or 0, a == "Y") if head else ("high" if how == "DOI" else "medium")
        if head and inpdf != "" and inpdf < 0.8:
            conf = "low"
        out.append(row(rec, "dai704", "unknown", str(f), sim, a, "", conf,
                       f"matched by {how} to DAI704 {kind} {f.stem}; share of title words in PDF text head: {inpdf if head else 'n/a (no .txt)'}"))
    return out, len(pdfs)


# ---------------------------------------------------------------- output
def is_open(r):
    """OA open version: local/arxiv/s2 rows are open by construction; OpenAlex rows only where the location is flagged OA."""
    if not r["url_or_path"]:
        return False
    return r["source"] in ("local", "arxiv", "s2") or (r["source"] == "openalex" and "oa: True" in r["note"])


def summarise(recs, rows, date, n_dai_pdfs, errors, failed=frozenset()):
    import collections
    C = collections.Counter
    ids = list(recs)
    ids_of = lambda f: {r["id"] for r in rows if f(r)}
    lines = [f"# Version candidates for the not_retrieved records ({date})", "",
             f"Records examined: {len(ids)} (stage = not_retrieved in record_status.csv). Candidate rows: {len(rows)}. "
             f"DAI704 PDFs found under the project folder (recursive, read-only): {n_dai_pdfs}.", "",
             "## Candidate rows per source and confidence", "",
             "| source | high | medium | low | total | records with >=1 row |", "|---|---|---|---|---|---|"]
    for s in ("local", "arxiv", "openalex", "s2", "dai704"):
        rs = [r for r in rows if r["source"] == s]
        c = C(r["match_confidence"] for r in rs)
        lines.append(f"| {s} | {c['high']} | {c['medium']} | {c['low']} | {len(rs)} | {len({r['id'] for r in rs})} |")
    oa = [r for r in rows if r["source"] == "openalex"]
    lines += ["", f"OpenAlex rows: {sum(is_open(r) for r in oa)} at locations flagged open access, "
                  f"{sum(not is_open(r) for r in oa)} at locations not flagged open access (publisher copies; kept in the CSV, "
                  "not counted as open anywhere below)."]
    # three mutually exclusive buckets
    A = ids_of(lambda r: is_open(r) and r["match_confidence"] == "high")
    B = ids_of(lambda r: r["source"] == "dai704" and r["match_confidence"] in ("high", "medium")) - A
    N = set(ids) - A - B
    assert len(A) + len(B) + len(N) == len(ids)
    lines += ["", "## Partition of the records (mutually exclusive, sums to the total)", "",
              f"- A. At least one high-confidence OPEN version (local, arxiv, s2, or an OpenAlex location flagged open access): {len(A)}",
              f"- B. Not A, but a medium/high-confidence DAI704 PDF: {len(B)}",
              f"- C. Neither (need library access or an author request): {len(N)}",
              f"- Check: A + B + C = {len(A) + len(B) + len(N)} of {len(ids)}", ""]
    hv = lambda k: len(ids_of(lambda r: is_open(r) and r["match_confidence"] == "high" and r["version_type"] == k))
    lines += ["Version type of the high-confidence open rows (records with >=1 row of that type; a record can appear in several): "
              + ", ".join(f"{k}={hv(k)}" for k in ("published", "accepted", "preprint", "unknown")),
              "A records with a preprint/accepted-type row but no published-type open row: "
              f"{len(ids_of(lambda r: r['id'] in A and is_open(r) and r['match_confidence'] == 'high' and r['version_type'] in ('preprint', 'accepted')) - ids_of(lambda r: is_open(r) and r['match_confidence'] == 'high' and r['version_type'] == 'published'))}",
              "A records whose only high-confidence open rows are version_type unknown: "
              f"{len(A - ids_of(lambda r: is_open(r) and r['match_confidence'] == 'high' and r['version_type'] != 'unknown'))}",
              "", "High-confidence records per source (not exclusive): " + ", ".join(
                  f"{s}={len(ids_of(lambda r, s=s: r['source'] == s and r['match_confidence'] == 'high' and (s == 'dai704' or is_open(r))))}"
                  for s in ("local", "arxiv", "openalex", "s2", "dai704")),
              f"Records with a low- or medium-only open row that did not reach A (not counted anywhere above): "
              f"{len(ids_of(lambda r: is_open(r)) - A)}",
              "", "## Lookup failures (rate limits / network)", ""]
    for h in ("arxiv", "openalex", "s2"):
        fh = {i for hh, i in failed if hh == h}
        lines.append(f"- {h}: lookups that gave up for {len(fh)} records; of these, in bucket C: {len(fh & N)}")
    anyf = {i for _, i in failed}
    lines.append(f"- Bucket C records with at least one failed lookup (their 'nothing' is unknown rather than none): {len(anyf & N)} of {len(N)}")
    lines += ["", "## Network log", ""]
    ec = C(re.sub(r"\(retry.*", "", e).strip() for e in errors)
    lines += [f"- {k}: {v}" for k, v in sorted(ec.items())] or ["- none"]
    lines += ["", "Scoring: title_sim = difflib ratio on accent-stripped, punctuation-stripped lower-case titles; high = sim >= 0.95 and "
              "first-author surname match; medium = sim >= 0.85, or sim >= 0.70 with author match; otherwise low. "
              "By-DOI OpenAlex/S2 rows compare the record title with the database's own title for that DOI, so 'high' there means the DOI "
              "resolved to the same work, not that a usable copy was checked. Local and dai704 rows use the extracted text where a .txt exists (see note)."]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--date", default="2026-11-19")
    ap.add_argument("--skip", default="", help="comma list of: local,arxiv,openalex,s2,dai704")
    ap.add_argument("--dai704", default=str(DAI))
    ap.add_argument("--limit", type=int, default=0, help="debug: first N records only")
    a = ap.parse_args()
    if a.selftest:
        selftest()
        return
    skip = set(filter(None, a.skip.split(",")))
    recs = load_records()
    if a.limit:
        recs = dict(list(recs.items())[:a.limit])
    print(f"{len(recs)} not_retrieved records ({sum(1 for r in recs.values() if r['doi'])} with DOI)", flush=True)
    net = Net(ROOT / "data/fulltext/_find_versions_cache.json")
    rows, ndai = [], 0
    if "local" not in skip:
        rows += find_local(recs); print("local", len(rows), flush=True)
    if "openalex" not in skip:
        rows += find_openalex(net, recs); print("openalex done", len(rows), flush=True)
    if "s2" not in skip:
        rows += find_s2(net, recs); print("s2 done", len(rows), flush=True)
    if "arxiv" not in skip:
        rows += find_arxiv(net, recs); print("arxiv done", len(rows), flush=True)
    if "dai704" not in skip:
        r, ndai = find_dai704(recs, Path(a.dai704)); rows += r
    for h, i in sorted(net.failed):                # lookups that gave up after 3 tries: say so, do not pretend "none"
        if h in ("arxiv", "openalex", "s2") and i in recs:
            rows.append(row(recs[i], h, "unknown", "", "", "", "", "low", "rate_limited: lookup gave up after 3 tries; result unknown"))
    order = {"high": 0, "medium": 1, "low": 2}
    rows.sort(key=lambda r: (r["id"], order[r["match_confidence"]], r["source"]))
    out = ROOT / f"data/fulltext/version_candidates_{a.date}.csv"
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, COLS)
        w.writeheader()
        w.writerows(rows)
    md = summarise(recs, rows, a.date, ndai, net.errors, net.failed)
    (ROOT / f"data/fulltext/version_candidates_{a.date}_summary.md").write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    main()
