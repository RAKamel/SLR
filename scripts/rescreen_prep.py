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
SEED, EXPECTED, N_DECOYS = 701, 416, 60
# Author decision 2026-11-05: R0697 duplicates R0499 (same AAMAS 2025 paper); removed, not re-screened.
DUPLICATES = {"R0697"}
# Records the author judges elsewhere in Revision 1 (T1.3 sheet), kept out of the decoys.
NOT_DECOYS = {"R0499"}


def excluded(rows):
    return [r for r in rows if r["ta_decision"] == "exclude" and r["id"] not in DUPLICATES]


def decoys(rows, n=N_DECOYS, seed=SEED):
    """AI include/maybe records mixed in so kappa is computable and the AI decision is not implied by the sheet."""
    pool = sorted((r for r in rows if r["ta_decision"] in ("include", "maybe") and r["id"] not in NOT_DECOYS),
                  key=lambda r: r["id"])
    return random.Random(seed).sample(pool, n)


def shuffled(rows, seed=SEED):
    rows = sorted(rows, key=lambda r: r["id"])
    random.Random(seed).shuffle(rows)
    return rows


def remaining(rows, screened):
    """Author decision 2026-11-06: blind-screen every AI include/maybe not already on the v2 sheet."""
    return [r for r in rows if r["ta_decision"] in ("include", "maybe")
            and r["id"] not in screened and r["id"] not in NOT_DECOYS and r["id"] not in DUPLICATES]


def main():
    ws = openpyxl.load_workbook(CORPUS, read_only=True)["corpus"]
    it = ws.iter_rows(values_only=True)
    head = next(it)
    rows = [dict(zip(head, r)) for r in it if r[0]]
    if "--rest" in sys.argv:
        with open(KEY, encoding="utf-8") as f:
            screened = {r["id"] for r in csv.DictReader(f)}
        rest = remaining(rows, screened)
        assert len(rest) == 306, f"expected 306 remaining AI include/maybe, found {len(rest)}"
        return write(shuffled(rest), SHEET.with_name("rescreen_v3.xlsx"), KEY.with_name("rescreen_v3_key.csv"), set())
    ex, dec = excluded(rows), decoys(rows)
    assert len(ex) == EXPECTED, f"expected {EXPECTED} AI exclusions, found {len(ex)}"
    decoy_ids = {r["id"] for r in dec}
    write(shuffled(ex + dec), SHEET, KEY, decoy_ids)


def write(ex, sheet, key, decoy_ids):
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
    wb.save(sheet)

    with open(key, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "ai_ta_decision", "ai_ta_ec_code", "ai_ta_note", "is_decoy"])
        for r in sorted(ex, key=lambda r: r["id"]):
            w.writerow([r["id"], r["ta_decision"], r["ta_ec_code"], r["ta_note"], r["id"] in decoy_ids])
    print(f"{len(ex)} records ({len(decoy_ids)} decoys) -> {sheet.name}, key -> {key.name}")


def selftest():
    rows = [{"id": f"R{i:04d}", "ta_decision": d} for i, d in enumerate(["exclude", "include", "exclude", "maybe"] * 5)]
    ex = excluded(rows)
    assert len(ex) == 10 and all(r["ta_decision"] == "exclude" for r in ex)
    a, b = shuffled(ex), shuffled(list(reversed(ex)))
    assert [r["id"] for r in a] == [r["id"] for r in b], "order must depend only on seed, not input order"
    assert [r["id"] for r in a] != sorted(r["id"] for r in a), "rows must be shuffled"
    rows.append({"id": "R0697", "ta_decision": "exclude"})
    assert "R0697" not in {r["id"] for r in excluded(rows)}, "duplicates are dropped"
    d = decoys(rows, n=5)
    assert len(d) == 5 and all(r["ta_decision"] in ("include", "maybe") for r in d)
    assert [r["id"] for r in d] == [r["id"] for r in decoys(list(reversed(rows)), n=5)], "decoys depend only on seed"
    rest = remaining(rows, {r["id"] for r in d})
    assert len(rest) == 5 and not {r["id"] for r in rest} & {r["id"] for r in d}, "rest excludes already-screened"
    print("selftest ok")


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
