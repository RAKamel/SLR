"""T1.12: build agy batch folders (brief.txt with full page text pasted in). UTF-8 I/O."""
import csv, io, os, sys, pathlib
import openpyxl

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data/screening/ai_screening/ft3_agy"
CSV = ROOT / os.environ.get("T112_CSV", "data/fulltext/version_downloads_2026-11-24.csv")
STATUS = os.environ.get("T112_STATUS", "ok")
CAP_CHARS = 450_000
MAX_IDS = 4


def load():
    rows = [r for r in csv.DictReader(open(CSV, encoding="utf-8")) if r["status"] == STATUS]
    wb = openpyxl.load_workbook(ROOT / "data/screening/corpus.xlsx", read_only=True)
    ws = wb["corpus"]
    it = ws.iter_rows(values_only=True)
    hdr = next(it)
    ix = {h: i for i, h in enumerate(hdr)}
    meta = {r[ix["id"]]: (r[ix["title"]], r[ix["doi"]]) for r in it}
    return rows, meta


def text_path(r):
    p = ROOT / "data/fulltext/text_reflow" / (pathlib.Path(r["saved_path"]).stem + ".txt")
    return p


def main(only=None):
    global OUT, MAX_IDS, CAP_CHARS
    rows, meta = load()
    if os.environ.get("T112_OUT"):
        OUT = ROOT / os.environ["T112_OUT"]
        CAP_CHARS = 190_000
    if only == {"--rest"}:  # smaller batches for ids whose first-round batch failed (large prompts failed headless)
        base = ROOT / "data/screening/ai_screening/ft3_agy"
        done = set()
        for d in base.glob("s??"):
            t = (d / "last.txt").read_text(encoding="utf-8") if (d / "last.txt").exists() else ""
            done |= {i for i in (d / "ids.txt").read_text().split() if f"=====END {i}=====" in t}
        rows = [r for r in rows if r["id"] not in done]
        OUT = ROOT / "data/screening/ai_screening/ft3_agy_b2"
        CAP_CHARS = 190_000
        only = None
    elif only:  # re-run mode: one folder per id under ft3_agy_rerun
        rows = [r for r in rows if r["id"] in only]
        OUT = ROOT / "data/screening/ai_screening/ft3_agy_rerun"
        MAX_IDS = 1
    brief = (ROOT / "review/briefs/T1.12_ft_packs.md").read_text(encoding="utf-8")
    items = []
    for r in rows:
        tp = text_path(r)
        txt = tp.read_text(encoding="utf-8")
        title, doi = meta.get(r["id"], ("", ""))
        npages = txt.count("=== PDF page ")
        items.append(dict(id=r["id"], title=title, doi=doi or "none", version=r.get("version_type") or "published", text=txt, pages=npages, src=tp.name))
    batches, cur, size = [], [], 0
    for it in items:
        n = len(it["text"])
        if cur and (len(cur) >= MAX_IDS or size + n > CAP_CHARS):
            batches.append(cur); cur, size = [], 0
        cur.append(it); size += n
    if cur:
        batches.append(cur)
    OUT.mkdir(parents=True, exist_ok=True)
    for i, b in enumerate(batches, 1):
        d = OUT / (b[0]["id"] if MAX_IDS == 1 else f"s{i:02d}")
        d.mkdir(exist_ok=True)
        brief_x = brief
        if MAX_IDS == 1:
            brief_x = brief + (
                "\n\n## Re-run note\nA previous attempt for this report contained quotes that could not be found verbatim on the "
                "cited page. Copy every quote exactly from ONE contiguous passage of ONE page: never join text across columns, "
                "headers, footers, watermark or stamp lines (for example 'Posted Date' lines, arXiv stamps, author-affiliation "
                "blocks), and cite the page whose marker the passage sits under. Skip a quote rather than reconstruct it.\n")
        parts = [brief_x, "\n\n# ASSIGNED REPORTS (this batch: %s)\n" % ", ".join(x["id"] for x in b)]
        for x in b:
            parts.append(
                f"\n\n######## REPORT {x['id']} ########\nid: {x['id']}\ntitle: {x['title']}\nDOI: {x['doi']}\nversion type: {x['version']}\nPDF pages: {x['pages']}\n\n--- FULL TEXT of {x['id']} ---\n{x['text']}\n--- END OF TEXT of {x['id']} ---\n"
            )
        parts.append("\nNow output the packs for: " + ", ".join(x["id"] for x in b) + ", each between its BEGIN and END marker lines, and nothing else.\n")
        (d / "brief.txt").write_text("".join(parts), encoding="utf-8")
        (d / "ids.txt").write_text("\n".join(x["id"] for x in b), encoding="utf-8")
        print(d.name, [x["id"] for x in b], sum(len(x["text"]) for x in b), [x["src"] for x in b if x["src"] != x["id"] + ".txt"])
    print(len(batches), "batches,", len(items), "reports")


if __name__ == "__main__":
    main(set(sys.argv[1:]) or None)
