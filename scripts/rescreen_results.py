"""T1.4 results: the author's blind re-screen against the original AI screening and the sealed Jev audit.

  py -3 -P scripts\rescreen_results.py            -> data/screening/rescreen_kappa.md + rescreen_v2_to_fulltext.csv
  py -3 -P scripts\rescreen_results.py --selftest

Metrics are the ones fixed in protocol_criteria.md (amendment 2026-11-05):
route to full text (include or maybe) vs not (exclude), Cohen's kappa per pair, three-category kappa,
the AI false-exclusion (overturn) rate with a Wilson 95% CI, and decoy recall.
"""
import csv, math, sys
from collections import Counter
from pathlib import Path
import openpyxl

ROOT = Path(__file__).resolve().parents[1]
SHEET = ROOT / "data/screening/rescreen_v2.xlsx"
KEY = ROOT / "data/screening/rescreen_v2_key.csv"
JEV = ROOT / "review/out/T1.4_jev.csv"
OUT_MD = ROOT / "data/screening/rescreen_kappa.md"
OUT_CSV = ROOT / "data/screening/rescreen_v2_to_fulltext.csv"
CATS = ("include", "maybe", "exclude")


def route(d):
    return "exclude" if d == "exclude" else "fulltext"


def kappa(a, b):
    n = len(a)
    labels = sorted(set(a) | set(b))
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[l] * cb[l] for l in labels) / n ** 2
    return po, (po - pe) / (1 - pe) if pe < 1 else float("nan")


def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return p, max(0.0, c - h), min(1.0, c + h)


def norm(v):
    return str(v).strip().lower() if v else ""


def load():
    ws = openpyxl.load_workbook(SHEET, read_only=True).active
    me = {r[1]: {"dec": norm(r[6]), "ec": str(r[7] or "").strip().upper(), "note": r[8] or "", "title": r[2]}
          for r in list(ws.iter_rows(values_only=True))[1:] if r[1]}
    with open(KEY, encoding="utf-8") as f:
        key = {r["id"]: r for r in csv.DictReader(f)}
    with open(JEV, encoding="utf-8") as f:
        jev = {r["id"]: r for r in csv.DictReader(f)}
    assert set(me) == set(key) == set(jev), "sheet, key and Jev ids differ"
    assert all(m["dec"] in CATS for m in me.values()), "every row needs include/exclude/maybe"
    return me, key, jev


def pair_line(ids, a, b, name):
    po, k = kappa([route(a[i]) for i in ids], [route(b[i]) for i in ids])
    po3, k3 = kappa([a[i] for i in ids], [b[i] for i in ids])
    return f"| {name} | {len(ids)} | {po:.3f} | {k:.3f} | {po3:.3f} | {k3:.3f} |"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    me, key, jev = load()
    ids = sorted(me)
    dec = {i: key[i]["is_decoy"] == "True" for i in ids}
    R = {i: me[i]["dec"] for i in ids}
    A = {i: key[i]["ai_ta_decision"] for i in ids}
    J = {i: jev[i]["decision"] for i in ids}
    ex_ids = [i for i in ids if not dec[i]]
    de_ids = [i for i in ids if dec[i]]
    assert len(ex_ids) == 416 and len(de_ids) == 60

    over = [i for i in ex_ids if route(R[i]) == "fulltext"]
    p, lo, hi = wilson(len(over), len(ex_ids))
    jover = [i for i in ex_ids if route(J[i]) == "fulltext"]
    both_ex = [i for i in ex_ids if R[i] == "exclude"]
    ec_agree = sum(me[i]["ec"] == key[i]["ai_ta_ec_code"] for i in both_ex)

    L = ["# T1.4 results: blind human re-screen of the AI title/abstract exclusions",
         "",
         "Computed by `scripts/rescreen_results.py` (Claude Code, 2026-11-05) after all 476 author decisions were saved.",
         "The key and the Jev output were read only by the script, after that. Metrics as fixed in `protocol_criteria.md` (amendment 2026-11-05).",
         "",
         "## Author decisions",
         "",
         "| | include | maybe | exclude | total |",
         "|---|---|---|---|---|"]
    for name, grp in (("AI exclusions", ex_ids), ("decoys (AI include/maybe)", de_ids), ("all", ids)):
        c = Counter(R[i] for i in grp)
        L.append(f"| {name} | {c['include']} | {c['maybe']} | {c['exclude']} | {len(grp)} |")
    L += ["",
          "## Primary: AI false-exclusion (overturn) rate",
          "",
          f"Of the **{len(ex_ids)}** records the AI excluded at title/abstract, you sent **{len(over)}** to full text "
          f"({sum(R[i] == 'include' for i in over)} include, {sum(R[i] == 'maybe' for i in over)} maybe): "
          f"**{p:.1%}** (Wilson 95% CI {lo:.1%}–{hi:.1%}).",
          "",
          f"On the {len(both_ex)} records you also excluded, your EC code matched the AI's in {ec_agree} ({ec_agree / len(both_ex):.1%}).",
          "",
          "## Agreement (route = full text vs exclude; three-category = include / maybe / exclude)",
          "",
          "| Pair | n | route po | route κ | 3-cat po | 3-cat κ |",
          "|---|---|---|---|---|---|",
          pair_line(ids, R, A, "you vs original AI"),
          pair_line(ids, R, J, "you vs Jev"),
          pair_line(ids, J, A, "Jev vs original AI"),
          "",
          "## Decoy recall (60 records the AI sent on at title/abstract)",
          "",
          f"- You routed {sum(route(R[i]) == 'fulltext' for i in de_ids)}/60 to full text.",
          f"- Jev routed {sum(route(J[i]) == 'fulltext' for i in de_ids)}/60 to full text.",
          "",
          "Decoys you excluded (AI had sent them on; all were later *not retrieved*, none is an included study). "
          "**R decides** whether these change the PRISMA flow in T1.8: only 60 of the AI's include/maybe records had a human look, "
          "so applying this to the 6 alone is a methods choice (the plan, gaps_mit.html T1.4, covers only your includes/maybes on AI exclusions):",
          "",
          "| id | your EC | your note |",
          "|---|---|---|",
          *[f"| {i} | {me[i]['ec']} | {me[i]['note']} |" for i in de_ids if R[i] == "exclude"],
          "",
          "**Reading the κ values:** the sheet is not a random sample of the 784 screened records. It holds every AI exclusion plus 60 "
          "seeded AI inclusions, so κ here describes agreement on this enriched set, not on the full corpus. The overturn rate on the "
          "416 AI exclusions is the primary result.",
          "",
          "## Jev on the 416 AI exclusions (sensitivity only)",
          "",
          f"Jev sent {len(jover)} to full text; {len(set(jover) & set(over))} of them are among your {len(over)}.",
          f"You sent on but Jev excluded: {len(set(over) - set(jover))}. Jev sent on but you excluded: {len(set(jover) - set(over))}.",
          "",
          f"The {len(over)} overturned records are listed in `{OUT_CSV.name}`; they enter full-text retrieval (T1.1) and eligibility (T1.3).",
          ""]
    OUT_MD.write_text("\n".join(L), encoding="utf-8")
    with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "title", "author_decision", "author_note", "ai_ta_decision", "ai_ta_ec_code", "jev_decision"])
        for i in over:
            w.writerow([i, me[i]["title"], R[i], me[i]["note"], A[i], key[i]["ai_ta_ec_code"], J[i]])
    print("\n".join(L))


def selftest():
    po, k = kappa(["a"] * 25 + ["b"] * 25, ["a"] * 20 + ["b"] * 5 + ["a"] * 10 + ["b"] * 15)
    assert round(po, 3) == 0.700 and round(k, 3) == 0.400, (po, k)
    p, lo, hi = wilson(10, 100)
    assert round(lo, 4) == 0.0552 and round(hi, 4) == 0.1744, (lo, hi)
    assert route("maybe") == route("include") == "fulltext" and route("exclude") == "exclude"
    print("selftest ok")


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
