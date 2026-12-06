"""Apply the author + second-coder reconciled codes (coder_reconciliation.xlsx, column 'final_code (agreed)')
to extraction_v2.xlsx (final_codes; fulltext_qa QA1-QA4/QA_total) and confirm_includes.xlsx (confirm).

  py -3 -P -X utf8 scripts\\apply_reconciliation.py
Checks that each row's 'your_code' is still the current code (or already the agreed one) before writing.
The kappa table (corpus_analysis.py) keeps reporting pre-reconciliation agreement from the coder sheets.
"""
import sys
from pathlib import Path
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
REC = ROOT / "data/extraction/coder_reconciliation.xlsx"
EXT = ROOT / "data/extraction/extraction_v2.xlsx"
CONF = ROOT / "data/extraction/confirm_includes.xlsx"
QA = {"Y": 1, "P": 0.5, "N": 0}
QA_COL = {"QA1": 7, "QA2": 8, "QA3": 9, "QA4": 10}  # fulltext_qa 0-based cell index


def index(ws):
    hdr = [c.value for c in ws[1]]
    rows = {row[0].value: row for row in ws.iter_rows(min_row=2) if row[0].value}
    return hdr, rows


def main():
    rws = load_workbook(REC, data_only=True)["reconcile"]
    h = [c.value for c in rws[1]]
    recs = [dict(zip(h, r)) for r in rws.iter_rows(min_row=2, values_only=True) if r[0]]
    for r in recs:
        assert r["final_code (agreed)"], (r["id"], r["field"], "no agreed code")
        if r["field"].startswith("QA"):
            assert r["final_code (agreed)"] in QA, (r["id"], r["field"], r["final_code (agreed)"])

    wb = load_workbook(EXT)
    fh, fc = index(wb["final_codes"])
    _, fq = index(wb["fulltext_qa"])
    cb = load_workbook(CONF)
    ch, cf = index(cb["confirm"])
    problems, changed = [], 0
    for r in recs:
        rid, field, agreed = r["id"], r["field"], str(r["final_code (agreed)"]).strip()
        cell = fc[rid][fh.index(field)]
        if cell.value not in (r["your_code"], agreed):
            problems.append((rid, field, cell.value, r["your_code"]))
            continue
        if cell.value != agreed:
            changed += 1
        cell.value = agreed
        cf[rid][ch.index(field)].value = agreed
        tag = f"reconciled 2026-12-06 with second coder: {field} {r['your_code']} -> {agreed} ({r.get('reason (one line)') or ''})"
        for row, hdr in ((fc[rid], fh), (cf[rid], ch)):
            ncell = row[hdr.index("note")]
            if tag not in (ncell.value or ""):
                ncell.value = f"{ncell.value} | {tag}" if ncell.value else tag
        if field in QA_COL:
            fq[rid][QA_COL[field]].value = agreed
    if problems:
        print("current code differs from 'your_code'; nothing saved:", problems)
        return 1
    for rid, row in fc.items():
        qa = [row[fh.index(f"QA{i}")].value for i in range(1, 5)]
        if all(q in QA for q in qa):
            total = sum(QA[q] for q in qa)
            row[fh.index("QA_total")].value = total
            fq[rid][11].value = total
    wb.save(EXT)
    cb.save(CONF)
    print(f"{len(recs)} reconciled rows applied; {changed} codes changed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
