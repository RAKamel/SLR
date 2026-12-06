"""Merge the author's round-4 full-text decisions (ft_round4_decisions.xlsx, 8 reports retrieved 2026-12-05/06)
into extraction_v2.xlsx (fulltext_qa, final_codes) and confirm_includes.xlsx (confirm).

  py -3 -P -X utf8 scripts\\merge_round4.py
Idempotent: rows already marked as round 4 are overwritten, final_codes/confirm rows are not duplicated.
Then run build_flow.py, prisma.py, retrieval_bias.py --offline, corpus_analysis.py, make_tables.py.
"""
from pathlib import Path
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
R4 = ROOT / "data/extraction/ft_round4_decisions.xlsx"
EXT = ROOT / "data/extraction/extraction_v2.xlsx"
CONF = ROOT / "data/extraction/confirm_includes.xlsx"
QA = {"Y": 1, "P": 0.5, "N": 0}
SRC = "ft_round4_decisions.xlsx (author, 2026-12-06)"
CODE_COLS = ["study_type", "task_stage", "orientation", "architecture", "adaptation", "code_available",
             "data_available", "QA1", "QA2", "QA3", "QA4", "primary_secondary", "autonomy_level"]


def main():
    ws = load_workbook(R4, data_only=True)["decisions"]
    hdr = [c.value for c in ws[1]]
    rows = [dict(zip(hdr, r)) for r in ws.iter_rows(min_row=2, values_only=True) if r[0]]
    assert len(rows) == 8, len(rows)
    for r in rows:
        assert r["ft_decision"] in ("include", "exclude"), r["id"]
        if r["ft_decision"] == "exclude":
            assert r["ec_code"] in ("EC1", "EC2", "EC3", "EC4", "EC5"), r["id"]
        else:
            missing = [k for k in CODE_COLS if not r.get(k)]
            assert not missing, (r["id"], missing)

    wb = load_workbook(EXT)
    fq = wb["fulltext_qa"]
    pos = {row[0].value: row for row in fq.iter_rows(min_row=2) if row[0].value}
    for r in rows:
        cells = pos[r["id"]]
        prev = cells[12].value or ""
        if not prev.startswith("2026-12-06 round 4"):
            prev_note = prev
        else:
            prev_note = prev.split("Before: ", 1)[1] if "Before: " in prev else ""
        cells[4].value = "Y"
        cells[5].value = r["ft_decision"]
        if r["ft_decision"] == "include":
            cells[6].value = None
            qa = [r[f"QA{i}"] for i in range(1, 5)]
            for j, q in enumerate(qa):
                cells[7 + j].value = q
            cells[11].value = sum(QA[q] for q in qa)
        else:
            cells[6].value = r["ec_code"]
            for j in range(4):
                cells[7 + j].value = None
            cells[11].value = None
        cells[12].value = (f"2026-12-06 round 4 (author decision, full text, {r['version']}; stand-ins allowed per "
                           f"2026-11-19 rule; retrieved 2026-12-05/06, frozen 2026-12-06). {r.get('note') or ''} "
                           f"Before: {prev_note}").strip()

    fc = wb["final_codes"]
    fhdr = [c.value for c in fc[1]]
    have = {row[0].value for row in fc.iter_rows(min_row=2) if row[0].value}
    inc = [r for r in rows if r["ft_decision"] == "include"]
    for r in inc:
        if r["id"] in have:
            continue
        vals = {k: r[k] for k in CODE_COLS}
        vals.update(id=r["id"], QA_total=sum(QA[r[f"QA{i}"]] for i in range(1, 5)),
                    **{"confirmed (Y / changed)": "Y", "note": r.get("note"), "source": SRC})
        fc.append([vals.get(h) for h in fhdr])
    wb.save(EXT)

    cb = load_workbook(CONF)
    cw = cb["confirm"]
    chdr = [c.value for c in cw[1]]
    have = {row[0].value for row in cw.iter_rows(min_row=2) if row[0].value}
    for r in inc:
        if r["id"] in have:
            continue
        vals = {k: r[k] for k in CODE_COLS}
        vals.update(id=r["id"], title=r["title"], batch="round 4 (2026-12-06)", pdf=r["pdf"],
                    **{"confirmed (Y / changed)": "Y", "autonomy_quotes (from pack)": r.get("evidence (page/section)"),
                       "note": r.get("note")})
        cw.append([vals.get(h) for h in chdr])
    cb.save(CONF)
    print(f"merged {len(rows)}: {len(inc)} include, {len(rows) - len(inc)} exclude")


if __name__ == "__main__":
    main()
