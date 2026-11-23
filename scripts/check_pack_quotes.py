"""Check that every quote line in evidence packs appears on its cited page of the source text.

Usage:
  py -3 -P scripts/check_pack_quotes.py --selftest
  py -3 -P scripts/check_pack_quotes.py [--packs DIR_OR_FILES...] [--text-dir DIR] [--fix] [--report CSV]
Quote lines look like:  > p.12: "verbatim text"
A quote passes if, after normalisation (NFKC, quotes/dashes unified, de-hyphenation of line-break hyphens, whitespace
collapsed, case-insensitive), it occurs on page N of the text file (or, with --adjacent, N-1..N+1 reported separately).
--fix replaces failing quote lines by `[quote removed: not verbatim]`.
"""
import argparse, csv, pathlib, re, sys, unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
QRE = re.compile(r'^>\s*p\.(\d+):\s*"(.*)"\s*$')
PAGE = re.compile(r"^=== PDF page (\d+) ===\s*$", re.M)
REMOVED = "[quote removed: not verbatim]"


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("­", "")
    s = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", s)  # line-break hyphenation
    s = re.sub(r"[‘’‚′`]", "'", s)
    s = re.sub(r"[“”„″]", '"', s)
    s = re.sub(r"[‐-―−]", "-", s)
    s = re.sub(r"\s+", " ", s).strip().lower()
    return s


def squash(s: str) -> str:
    """Looser form used only as a secondary check: drop all spaces and hyphens (pdf wrap/hyphen artefacts)."""
    return re.sub(r"[\s\-]", "", s)


def pages(text: str):
    parts = PAGE.split(text)
    return {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}


def check_quote(pg: dict, n: int, q: str):
    nq = norm(q)
    if n in pg and nq and nq in norm(pg[n]):
        return "ok"
    if n in pg and nq and squash(nq) in squash(norm(pg[n])):
        return "ok"  # whitespace/hyphenation only
    for m in (n - 1, n + 1):
        if m in pg and squash(nq) in squash(norm(pg[m])):
            return "wrong_page"
    return "fail"


def text_for(pack: pathlib.Path, text_dir: pathlib.Path, override=None):
    """All candidate source texts: the layout text (text_pages) and the reflowed text (text_reflow, same page markers)."""
    stem = pack.stem
    base = stem[:-3] if stem.endswith("_ft") else stem
    out = []
    for d in (text_dir, text_dir.parent / "text_reflow"):
        p = d / f"{base}.txt"
        if not p.exists():
            alts = sorted(d.glob(f"{base}_alt_*.txt"))
            p = alts[0] if alts else p
        if override and base in override:
            p = d / override[base].name
        if p.exists():
            out.append(p)
    return out


def process(pack, text_dir, fix, override, rows, fixpages=False):
    nfix = 0
    lines = pack.read_text(encoding="utf-8").split("\n")
    tps = text_for(pack, text_dir, override)
    if not tps:
        print("NO TEXT", pack.name)
        return 0, 0, 0
    pgs = [pages(t.read_text(encoding="utf-8")) for t in tps]
    nok = nfail = 0
    for i, ln in enumerate(lines):
        m = QRE.match(ln)
        if not m:
            continue
        sts = [check_quote(pg, int(m.group(1)), m.group(2)) for pg in pgs]
        st = "ok" if "ok" in sts else ("wrong_page" if "wrong_page" in sts else "fail")
        if st == "ok" and sts[0] != "ok":
            st = "ok"  # found only in the reflowed extraction of the same PDF page
            rows.append((pack.stem, i + 1, m.group(1), "note:reflow_only", ""))
        rows.append((pack.stem, i + 1, m.group(1), st, m.group(2)[:120]))
        if st == "ok":
            nok += 1
        else:
            nfail += 1
            if fixpages and st == "wrong_page":
                for pgd in pgs:
                    for mm in (int(m.group(1)) - 1, int(m.group(1)) + 1):
                        if mm in pgd and squash(norm(m.group(2))) in squash(norm(pgd[mm])):
                            lines[i] = f'> p.{mm}: "{m.group(2)}"'
                            nfix += 1
                            break
                    else:
                        continue
                    break
                else:
                    if fix:
                        lines[i] = REMOVED
            elif fix:
                lines[i] = REMOVED
    if (fix or fixpages) and (nfail or nfix):
        pack.write_text("\n".join(lines), encoding="utf-8")
    return nok, nfail, nfix


def selftest():
    txt = "=== PDF page 1 ===\nThe agent uses a multi-\nstep planner and\nRAG tools.\n=== PDF page 2 ===\nOther “quoted” text here.\n"
    pg = pages(txt)
    assert check_quote(pg, 1, "The agent uses a multi-step planner and RAG tools.") == "ok"
    assert check_quote(pg, 1, "the agent uses a multistep planner and rag tools.") == "ok"
    assert check_quote(pg, 2, 'Other "quoted" text here.') == "ok"
    assert check_quote(pg, 2, "The agent uses a multi-step planner") == "wrong_page"
    assert check_quote(pg, 1, "The agent uses a completely different planner") == "fail"
    assert QRE.match('> p.3: "abc def"') and not QRE.match("> none found")
    print("selftest ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--packs", nargs="*")
    ap.add_argument("--text-dir", default=str(ROOT / "data/fulltext/text_pages"))
    ap.add_argument("--fix", action="store_true")
    ap.add_argument("--report")
    ap.add_argument("--fix-pages", action="store_true", help="relocate quotes found verbatim on an adjacent page")
    ap.add_argument("--override", nargs="*", default=[], help="stem=textfile pairs (e.g. R0543=R0543_alt_xxx.txt)")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    td = pathlib.Path(a.text_dir)
    ov = {k: td / v for k, v in (x.split("=", 1) for x in a.override)}
    files = []
    for p in a.packs or []:
        pp = pathlib.Path(p)
        files += sorted(pp.glob("*.md")) if pp.is_dir() else [pp]
    rows, tot_ok, tot_fail, tot_fix = [], 0, 0, 0
    for f in files:
        ok, fail, nfix = process(f, td, a.fix, ov, rows, a.fix_pages)
        tot_ok += ok; tot_fail += fail; tot_fix += nfix
        if fail:
            print(f"{f.name}: {ok} ok, {fail} failing")
    print(f"page numbers relocated: {tot_fix}")
    print(f"quotes: {tot_ok + tot_fail}, pass {tot_ok}, fail {tot_fail}, pass rate {tot_ok / max(1, tot_ok + tot_fail):.4f}")
    if a.report:
        with open(a.report, "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh); w.writerow(["pack", "line", "page", "status", "quote_start"]); w.writerows(rows)


if __name__ == "__main__":
    main()
