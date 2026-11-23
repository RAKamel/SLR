"""T1.12: author decision sheet for the 104 new full texts. Author columns are empty (dropdowns only). UTF-8 I/O."""
import csv, pathlib
import openpyxl
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.styles import Font, PatternFill, Alignment

ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = {}
for r in csv.DictReader(open(ROOT / "data/fulltext/version_downloads_2026-11-24.csv", encoding="utf-8")):
    if r["status"] == "ok":
        rows[r["id"]] = r["version_type"]
for r in csv.DictReader(open(ROOT / "data/fulltext/uni_access_2026-11-24.csv", encoding="utf-8")):
    if r["status"] == "downloaded":
        rows[r["id"]] = "published"
ws0 = openpyxl.load_workbook(ROOT / "data/screening/corpus.xlsx", read_only=True)["corpus"]
it = ws0.iter_rows(values_only=True)
ix = {h: i for i, h in enumerate(next(it))}
meta = {r[ix["id"]]: (r[ix["title"]], r[ix["doi"]]) for r in it}
flags = {
    "R0319": "See identity_flags_2026-11-24.md: the arXiv copy tried earlier had title 'AutoPT: How Far Are We from the End2End Automated Web Penetration Testing?' (record title says 'Fully Automated'); the pack is built from the later university-access PDF.",
    "R0347": "See identity_flags_2026-11-24.md: PDF page 1 is an accepted-author-manuscript notice; the record title appears on PDF page 2.",
    "R0739": "See identity_flags_2026-11-24.md: the arXiv copy tried earlier had title 'From Trace to Line: LLM Agent for Real-World OSS Vulnerability Localization' (record title differs); the pack is built from the later university-access PDF.",
}
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "decisions"
hdr = ["id", "title", "DOI", "version", "pack_path", "identity_flag", "ft_decision", "ec_code", "note"]
ws.append(hdr)
for i in sorted(rows):
    pack = f"data/extraction/packs/{i}.md"
    if not (ROOT / pack).exists():
        pack = f"data/extraction/packs/{i}_ft.md"
    t, d = meta[i]
    ws.append([i, t, d or "", rows[i], pack, flags.get(i, ""), None, None, None])
for c in ws[1]:
    c.font = Font(bold=True)
    c.fill = PatternFill("solid", fgColor="DDDDDD")
for c in ws[1][6:]:
    c.fill = PatternFill("solid", fgColor="FFF2CC")
n = ws.max_row
dv1 = DataValidation(type="list", formula1='"include,exclude,unsure"', allow_blank=True)
dv2 = DataValidation(type="list", formula1='"EC1,EC2,EC3,EC4,EC5,EC7"', allow_blank=True)
ws.add_data_validation(dv1); ws.add_data_validation(dv2)
dv1.add(f"G2:G{n}"); dv2.add(f"H2:H{n}")
for col, w in zip("ABCDEFGHI", (9, 60, 30, 11, 34, 50, 13, 10, 40)):
    ws.column_dimensions[col].width = w
for row in ws.iter_rows(min_row=2):
    for c in row[:6]:
        c.alignment = Alignment(wrap_text=True, vertical="top")
ws.freeze_panes = "B2"
out = ROOT / "data/extraction/ft_round3_decisions.xlsx"
wb.save(out)
print(out, n - 1, "rows")
