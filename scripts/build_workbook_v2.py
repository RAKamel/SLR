"""Build DAI701_SLR_Project_Workbook_v2.docx from v1 (v1 left untouched).

Updates only the count cells of sections 3.1, 3.3, 4.4 and 4.5 to the frozen Revision 2
numbers (data/prisma_counts.json, review/out/analysis_summary.md, workbook_paste_guide.md)
and appends every review/ai_log.csv row to the Use of AI Tools table. Narrative cells are not
touched. Uses python-docx (keeps styles and tables; not pandoc).
Run: py -3 -P -X utf8 scripts/build_workbook_v2.py
"""
import copy
import csv
import json
import sys
from pathlib import Path

import docx

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "DAI701_SLR_Project_Workbook_v1.docx"
OUT = ROOT / "DAI701_SLR_Project_Workbook_v2.docx"

P = json.loads((ROOT / "data/prisma_counts.json").read_text(encoding="utf-8"))
# Arithmetic guard: the workbook numbers below must equal the frozen flow.
assert sum(P["identified_by_db"].values()) == 976 and P["identified_citation_searching"] == 221
assert P["duplicates_removed"] == 264 and P["screened"] == 712 and P["excluded_title_abstract"] == 327
assert P["sought_for_retrieval"] == 385 and P["not_retrieved"] == 236 and P["assessed_full_text"] == 149
assert P["citation_searching_sought"] == 26 and P["citation_searching_not_retrieved"] == 8
assert P["citation_searching_assessed"] == 18 and P["included"] == 130 and P["included_studies"] == 129
assert sum(P["excluded_full_text_reasons"].values()) == 30 == 149 - 119
assert sum(P["citation_searching_excluded_reasons"].values()) == 7 == 18 - 11

PARA = {  # paragraph prefix -> new full text (section 4.4 diagram)
    "Duplicate records removed": "Duplicate records removed (n = 264 database records; citation-searching branch: 25 duplicates of database records)",
    "Records screened (title / abstract)": "Records screened (title / abstract) (n = 712 database records; citation-searching branch: 71; total 783)",
    "Records excluded (n = 364": "Records excluded (n = 327 database records; citation-searching branch: 45; total 372)",
    "Reports sought for retrieval": "Reports sought for retrieval (n = 385 database records; citation-searching branch: 26; total 411)",
    "Reports not retrieved": "Reports not retrieved (n = 236 database records; citation-searching branch: 8; total 244, 59.4% of sought; EC6)",
    "Reports assessed for eligibility": "Reports assessed for eligibility (full text) (n = 149 database records; citation-searching branch: 18; total 167)",
    "Reason 1:": "Reason 1: EC2: LLM used only as a classifier, detector or text generator (not agentic) (n = 17 database records; citation-searching branch: 4)",
    "Reason 2:": "Reason 2: EC4: not a cybersecurity-operations task (n = 11 database records; citation-searching branch: 1)",
    "Reason 3:": "Reason 3: EC1: no LLM / foundation-model component (n = 2 database records; citation-searching branch: 1); EC5: not peer-reviewed, not a paper, or not in English (n = 0 database records; citation-searching branch: 1). Total excluded at full text: 37",
    "Studies included in review": "Studies included in review (n = 129; R0712 is a companion report of R0276)",
    "Reports of included studies": "Reports of included studies (n = 130; database branch 119, citation-searching branch 11)",
}
CELL = {  # cell text prefix -> new text (sections 3.1, 3.3, 4.5)
    "263 among database records": "264 among database records; citation searching: 125 removed by automation tools (year/peer-review retrieval filters) + 25 duplicates of database records, leaving 71 unique",
    "784 (713": "783 (712 unique database records + 71 unique citation-searching records)",
    "61 (57 database": "130 reports = 129 studies (119 database records + 11 citation-searching records; R0712 is a companion report of R0276)",
    "60 of 61": "129 of 130 reports (99.2%; window 2024–2026: 5 in 2024, 47 in 2025, 77 in 2026; 1 from 2023)",
    "data/extraction/extraction.xlsx": "data/extraction/extraction_v2.xlsx (sheets fulltext_qa and final_codes; one row per included report)",
    "4 (database branch 2; citation-searching branch 2)": "21 (database branch 17; citation-searching branch 4)",
    "1 (database branch 1)": "1 (citation-searching branch 1)",
    "5 (database branch 3; citation-searching branch 2)": "37 (database branch 30; citation-searching branch 7)",
}


def set_par(par, text):
    runs = par.runs
    if not runs:
        par.add_run(text)
        return
    runs[0].text = text
    for r in runs[1:]:
        r._r.getparent().remove(r._r)


def set_cell(cell, text):
    pars = cell.paragraphs
    set_par(pars[0], text)
    for p in pars[1:]:
        p._p.getparent().remove(p._p)


def blank(text):
    return "".join(text.split()) == "[]"


def all_tables(container):
    for t in container.tables:
        yield t
        for row in t.rows:
            for c in row.cells:
                yield from all_tables(c)


doc = docx.Document(str(SRC))
hits = {k: 0 for k in list(PARA) + list(CELL) + ["bib", "4.5 rows"]}
seen = set()
for t in all_tables(doc):
    for row in t.rows:
        for c in row.cells:
            if c._tc in seen:  # keep the element itself: id() of lxml proxies is reused
                continue
            seen.add(c._tc)
            txt = c.text.strip()
            for k, v in CELL.items():
                if txt.startswith(k):
                    set_cell(c, v)
                    hits[k] += 1
                    break
            else:
                for p in c.paragraphs:
                    pt = p.text.strip()
                    for k, v in PARA.items():
                        if pt.startswith(k):
                            set_par(p, v)
                            hits[k] += 1
                            break

# 3.3 BibTeX cell, and 4.5 empty row -> EC4 plus a new EC1 row
for t in all_tables(doc):
    for row in t.rows:
        cells = row.cells
        if len(cells) >= 2 and cells[0].text.strip() == "BibTeX file name / link" and blank(cells[1].text):
            set_cell(cells[1], "paper/included_studies.bib (included studies, keys R####_…); paper/background_refs.bib; paper/selected_refs.bib; paper/refs.bib")
            hits["bib"] = 1
    first = t.rows[0].cells[0].text.strip() if t.rows else ""
    if first.startswith("Reason (linked to an exclusion criterion)"):
        for row in t.rows:
            if blank(row.cells[0].text):
                ec1 = copy.deepcopy(row._tr)
                set_cell(row.cells[0], "EC4: not a cybersecurity-operations task")
                set_cell(row.cells[1], "12 (database branch 11; citation-searching branch 1)")
                row._tr.addnext(ec1)
                new = [r for r in t.rows if r._tr is ec1][0]
                set_cell(new.cells[0], "EC1: no LLM / foundation-model component")
                set_cell(new.cells[1], "3 (database branch 2; citation-searching branch 1)")
                hits["4.5 rows"] = 1
                break

# Use of AI Tools: append every ai_log.csv row
ai_table = None
for t in doc.tables:
    if t.rows and t.rows[0].cells[0].text.strip() == "Tool" and "Output verified" in t.rows[0].cells[-1].text:
        ai_table = t
assert ai_table is not None, "AI table not found"
template = ai_table.rows[-1]._tr
with open(ROOT / "review/ai_log.csv", encoding="utf-8-sig", newline="") as fh:
    log = list(csv.DictReader(fh))
for r in log:
    tr = copy.deepcopy(template)
    ai_table._tbl.append(tr)
    row = ai_table.rows[-1]
    model = r["model"].strip()
    tool = f"{r['tool'].strip()} ({model})" if model else r["tool"].strip()
    task = f"{r['date']}: {r['task_id']}: {r['note'].strip()} [output: {r['output_path'].strip()}]"
    ver = r["author_verified(Y/N)"].strip() or "N"
    set_cell(row.cells[0], tool)
    set_cell(row.cells[1], task)
    set_cell(row.cells[2], ver)
hits["ai rows"] = len(log)

missing = [k for k, v in hits.items() if not v]
print("hits:", hits)
if missing:
    sys.exit(f"NOT FOUND: {missing}")
doc.save(str(OUT))
print("wrote", OUT)
