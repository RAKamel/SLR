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


def read_sheet(path):
    ws = openpyxl.load_workbook(path, read_only=True).active
    return {r[1]: {"dec": norm(r[6]), "ec": str(r[7] or "").strip().upper(), "note": r[8] or "", "title": r[2]}
            for r in list(ws.iter_rows(values_only=True))[1:] if r[1]}


def read_key(path):
    with open(path, encoding="utf-8") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def v3():
    """T1.4b: author's blind screen of the 306 remaining AI include/maybe records, plus the 784-record tally."""
    sys.stdout.reconfigure(encoding="utf-8")
    me3, k3 = read_sheet(SHEET.with_name("rescreen_v3.xlsx")), read_key(KEY.with_name("rescreen_v3_key.csv"))
    me2, k2 = read_sheet(SHEET), read_key(KEY)
    assert set(me3) == set(k3) and len(me3) == 306 and not set(me3) & set(me2)
    assert all(m["dec"] in CATS for m in me3.values())
    wb = openpyxl.load_workbook(ROOT / "data/extraction/extraction_v2.xlsx", read_only=True)
    rows = list(wb["fulltext_qa"].iter_rows(values_only=True))
    ft = {r[0]: ("included" if r[5] == "include" else f"excluded at full text ({r[6]})" if r[5] == "exclude"
                 else f"not retrieved ({r[6] or 'EC6'})") for r in rows[1:] if r[0]}

    ids = sorted(me3)
    R, A = {i: me3[i]["dec"] for i in ids}, {i: k3[i]["ai_ta_decision"] for i in ids}
    ex = [i for i in ids if R[i] == "exclude"]
    p, lo, hi = wilson(len(ex), len(ids))
    decoys = [i for i in k2 if k2[i]["is_decoy"] == "True"]
    ex_all = ex + [i for i in decoys if me2[i]["dec"] == "exclude"]
    pa, loa, hia = wilson(len(ex_all), len(ids) + len(decoys))
    po3, k3c = kappa([R[i] for i in ids], [A[i] for i in ids])
    by_ft = Counter(ft.get(i, "?") for i in ex)

    human = {i: me2[i]["dec"] for i in me2} | R
    on = [i for i in human if route(human[i]) == "fulltext"]
    L = ["# T1.4b results: blind human screen of the remaining AI-included records",
         "",
         "Computed by `scripts/rescreen_results.py --v3` (Claude Code, 2026-11-07) after all 306 author decisions were saved.",
         "",
         "## Author decisions on the 306",
         "",
         f"include {sum(R[i] == 'include' for i in ids)}, maybe {sum(R[i] == 'maybe' for i in ids)}, exclude {len(ex)}.",
         "",
         "## AI false-inclusion rate (AI sent on, you exclude)",
         "",
         f"- On this sheet: **{len(ex)}/{len(ids)} = {p:.1%}** (Wilson 95% CI {lo:.1%}–{hi:.1%}). Not blind to the AI's route: every row was an AI include/maybe.",
         f"- Blind estimate from the 60 v2 decoys: 6/60. Both sets together: {len(ex_all)}/{len(ids) + len(decoys)} = {pa:.1%} (CI {loa:.1%}–{hia:.1%}).",
         f"- Three-category agreement with the AI on the 306: po = {po3:.3f}, κ = {k3c:.3f}. Route κ is undefined here, because the AI routed every row to full text.",
         "",
         f"## Where the {len(ex)} you excluded stand now",
         "",
         "| full-text status | n |",
         "|---|---|",
         *[f"| {s} | {n} |" for s, n in sorted(by_ft.items())],
         "",
         "**R decides** what an exclusion at title/abstract means for a record that was already *included* at full text (see the list in "
         "`rescreen_v3_excluded.csv`). Under the protocol a title/abstract exclusion ends the record, but these were judged on the full paper.",
         "",
         "## All 784 screened records now carry a human title/abstract decision",
         "",
         f"- v2 sheet {len(me2)} + v3 sheet {len(me3)} = {len(human)}; plus R0499 (decided in T1.3) and R0697 (duplicate, removed) = {len(human) + 2}.",
         f"- You route **{len(on)}** to full text ({sum(human[i] == 'include' for i in on)} include, {sum(human[i] == 'maybe' for i in on)} maybe), plus R0499.",
         "- The original AI screen sought 367. Applied in T1.8.",
         ""]
    (ROOT / "data/screening/rescreen_v3_results.md").write_text("\n".join(L), encoding="utf-8")
    with open(ROOT / "data/screening/rescreen_v3_excluded.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "title", "author_ec", "author_note", "ai_ta_decision", "ft_status"])
        for i in sorted(ex, key=lambda i: (ft.get(i, ""), i)):
            w.writerow([i, me3[i]["title"], me3[i]["ec"], me3[i]["note"], A[i], ft.get(i, "?")])
    print("\n".join(L))


def selftest():
    po, k = kappa(["a"] * 25 + ["b"] * 25, ["a"] * 20 + ["b"] * 5 + ["a"] * 10 + ["b"] * 15)
    assert round(po, 3) == 0.700 and round(k, 3) == 0.400, (po, k)
    p, lo, hi = wilson(10, 100)
    assert round(lo, 4) == 0.0552 and round(hi, 4) == 0.1744, (lo, hi)
    assert route("maybe") == route("include") == "fulltext" and route("exclude") == "exclude"
    print("selftest ok")


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else v3() if "--v3" in sys.argv else main()
