"""T1.4: blind human re-screen of the AI title/abstract exclusions.

  py -3 -P scripts\rescreen_prep.py            -> rescreen_v2.xlsx (blind sheet) + rescreen_v2_key.csv (AI decisions)
  py -3 -P scripts\rescreen_prep.py --selftest

The AI decisions go to a separate key file, not a hidden column, so the sheet stays blind.
"""
import csv, random, sys
from pathlib import Path
import openpyxl
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "data/screening/corpus.xlsx"
SHEET = ROOT / "data/screening/rescreen_v2.xlsx"
KEY = ROOT / "data/screening/rescreen_v2_key.csv"
SEED, EXPECTED = 701, 417


def excluded(rows):
    return [r for r in rows if r["ta_decision"] == "exclude"]


def shuffled(rows, seed=SEED):
    rows = sorted(rows, key=lambda r: r["id"])
    random.Random(seed).shuffle(rows)
    return rows


def main():
    ws = openpyxl.load_workbook(CORPUS, read_only=True)["corpus"]
    it = ws.iter_rows(values_only=True)
    head = next(it)
    rows = [dict(zip(head, r)) for r in it if r[0]]
    ex = shuffled(excluded(rows))
    assert len(ex) == EXPECTED, f"expected {EXPECTED} AI exclusions, found {len(ex)}"

    wb = openpyxl.Workbook()
    s = wb.active
    s.title = "rescreen"
    s.append(["order", "id", "title", "abstract", "venue", "year",
              "decision (include/exclude/maybe)", "ec_code (EC1-EC5)", "note"])
    for i, r in enumerate(ex, 1):
        s.append([i, r["id"], r["title"], r["abstract"], r["venue"], r["year"], None, None, None])
    dv = DataValidation(type="list", formula1='"include,exclude,maybe"', allow_blank=True)
    ec = DataValidation(type="list", formula1='"EC1,EC2,EC3,EC4,EC5"', allow_blank=True)
    s.add_data_validation(dv); s.add_data_validation(ec)
    dv.add(f"G2:G{len(ex)+1}"); ec.add(f"H2:H{len(ex)+1}")
    for col, w in zip("ABCDEFGHI", (7, 8, 50, 90, 30, 6, 14, 12, 30)):
        s.column_dimensions[col].width = w
    s.freeze_panes = "C2"
    wb.save(SHEET)

    with open(KEY, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "ai_ta_decision", "ai_ta_ec_code", "ai_ta_note"])
        for r in sorted(ex, key=lambda r: r["id"]):
            w.writerow([r["id"], r["ta_decision"], r["ta_ec_code"], r["ta_note"]])
    print(f"{len(ex)} records -> {SHEET.name}, key -> {KEY.name}")


def selftest():
    rows = [{"id": f"R{i:04d}", "ta_decision": d} for i, d in enumerate(["exclude", "include", "exclude", "maybe"] * 5)]
    ex = excluded(rows)
    assert len(ex) == 10 and all(r["ta_decision"] == "exclude" for r in ex)
    a, b = shuffled(ex), shuffled(list(reversed(ex)))
    assert [r["id"] for r in a] == [r["id"] for r in b], "order must depend only on seed, not input order"
    assert [r["id"] for r in a] != sorted(r["id"] for r in a), "rows must be shuffled"
    print("selftest ok")


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
