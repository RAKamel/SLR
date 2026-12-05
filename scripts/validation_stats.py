"""Agreement statistics reported as disclosure (not verdicts).

1. Hold-out: R's blind codes (holdout_coding.xlsx) vs the earlier AI-consensus codes (extraction.xlsx / coding_ai).
2. Round 3: R's full-text decisions and codes (ft_round3_decisions.xlsx) vs Codex and agy suggestions,
   separately for the 21 blind rows and the 83 rows where R saw the suggestions.

py -3 -P scripts/validation_stats.py            -> writes review/out/validation_2026-12-05.md
py -3 -P scripts/validation_stats.py --selftest
"""
import csv, re, sys
from collections import Counter
from pathlib import Path
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent.parent
HOLD = ROOT / "data/extraction/holdout_coding.xlsx"
EXTR = ROOT / "data/extraction/extraction.xlsx"
FT3 = ROOT / "data/extraction/ft_round3_decisions.xlsx"
RATINGS = ROOT / "data/extraction/ft_round3_ai_ratings.csv"
OUT = ROOT / "review/out/validation_2026-12-05.md"
HOLD_MAP = {"study_type": "study_type", "RQ1 task_stage": "RQ1 task_stage (multi: separate with ;)",
            "RQ1 orientation": "RQ1 orientation", "RQ2 architecture": "RQ2 architecture",
            "RQ2 adaptation": "RQ2 adaptation (multi: separate with ;)",
            "RQ4 code_available": "RQ4 code_available", "RQ4 data_available": "RQ4 data_available"}
MULTI = {"RQ1 task_stage", "RQ2 adaptation", "task_stage", "adaptation"}
FT3_FIELDS = ["study_type", "task_stage", "orientation", "architecture", "adaptation", "code_available",
              "data_available", "QA1", "QA2", "QA3", "QA4", "primary_secondary"]


def norm(v, multi):
    s = re.sub(r"\s*\((you|author)[^)]*\)\s*$", "", str(v or "").strip())  # drop "(you, date; ...)" provenance tags
    s = s.strip().lower()
    s = re.sub(r"^yes \(\s*(https?://|www\.).*\)$", "yes (url)", s)  # earlier codes stored the link itself
    return frozenset(x.strip() for x in s.split(";") if x.strip()) if multi else s


def kappa(pairs):
    """(po, Cohen's kappa) over (a, b) label pairs; kappa is nan when chance agreement is 1."""
    n = len(pairs)
    if not n:
        return float("nan"), float("nan")
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in ca) / n ** 2
    return po, ((po - pe) / (1 - pe) if pe < 1 else float("nan"))


def multi_pairs(xs, ys):
    """Expand multi-label sets into one binary (present/absent) pair per label per study."""
    labels = sorted(set().union(*xs, *ys))
    return [(l in x, l in y) for x, y in zip(xs, ys) for l in labels]


def rows_of(ws):
    it = ws.iter_rows(values_only=True)
    head = [str(h or "").strip() for h in next(it)]
    return [dict(zip(head, r)) for r in it if r and r[0]]


def holdout():
    hold = {r["id"]: r for r in rows_of(load_workbook(HOLD, read_only=True, data_only=True)["holdout"])}
    final = {(r["id"], r["field"]): r["your_final_code"]
             for r in rows_of(load_workbook(EXTR, read_only=True, data_only=True)["coding_ai"]) if r["id"] in hold}
    ids = sorted(hold)
    out = ["| Variable | Exact match | Agreement (po) | Cohen's κ | Differences (R blind / earlier code) |",
           "|---|---|---|---|---|"]
    ex_all = n_all = 0
    for f, col in HOLD_MAP.items():
        m = f in MULTI
        xa = [norm(hold[i][col], m) for i in ids]
        xb = [norm(final.get((i, f)), m) for i in ids]
        po, k = kappa(multi_pairs(xa, xb) if m else list(zip(xa, xb)))
        ex = sum(x == y for x, y in zip(xa, xb))
        ex_all += ex; n_all += len(ids)
        show = lambda v: "; ".join(sorted(v)) if m else v
        diffs = "<br>".join(f"{i}: {show(x)} / {show(y)}" for i, x, y in zip(ids, xa, xb) if x != y) or "-"
        out.append(f"| {f} | {ex}/{len(ids)} | {po:.2f} | {k:.2f} | {diffs} |")
    out.append(f"\nOverall exact match: {ex_all}/{n_all} ({ex_all / n_all:.0%}). "
               "Multi-label fields: po and κ over present/absent per label. With n = 6, κ is unstable; "
               "report it with the exact-match counts.")
    return "\n".join(out)


def parse_ai(cell):
    m = re.match(r"\s*(include|exclude)\s*(EC\d)?", str(cell or ""))
    return (m.group(1), m.group(2) or "-") if m else (None, None)


def round3():
    rows = rows_of(load_workbook(FT3, data_only=True)["decisions"])
    out = []
    for label, sel in (("21 blind rows (R decided before seeing AI)", lambda r: r.get("blind_first") == "Y"),
                       ("83 rows (R saw AI suggestions)", lambda r: r.get("blind_first") != "Y")):
        sub = [r for r in rows if sel(r)]
        out += [f"\n### {label}\n", "| Comparison | Decision agreement | κ (include/exclude) | EC match when both exclude |",
                "|---|---|---|---|"]
        for rater, col in (("Codex", "codex_decision"), ("agy", "agy_decision")):
            pairs = [(r["ft_decision"], parse_ai(r[col])[0]) for r in sub if parse_ai(r[col])[0]]
            po, k = kappa(pairs)
            both = [(r["ec_code"], parse_ai(r[col])[1]) for r in sub
                    if r["ft_decision"] == "exclude" and parse_ai(r[col])[0] == "exclude"]
            out.append(f"| R vs {rater} | {sum(a == b for a, b in pairs)}/{len(pairs)} ({po:.0%}) | {k:.2f} | "
                       f"{sum(a == b for a, b in both)}/{len(both)} |")
        dis = [f"{r['id']} (R = {r['ft_decision']} {r['ec_code'] or ''}; Codex = {r['codex_decision']}; agy = {r['agy_decision']})"
               for r in sub if r["ft_decision"] not in (parse_ai(r["codex_decision"])[0], parse_ai(r["agy_decision"])[0])]
        out.append(f"\nR's decision differs from both raters: {len(dis)}" + "".join(f"\n- {d}" for d in dis))
    with open(RATINGS, encoding="utf-8") as fh:
        ai = {(r["id"], r["rater"]): r for r in csv.DictReader(fh)}
    blind_inc = [r for r in rows if r.get("blind_first") == "Y" and r["ft_decision"] == "include"]
    out += [f"\n### Code agreement on the {len(blind_inc)} blind includes\n",
            "| Field | R vs Codex exact | R vs agy exact |", "|---|---|---|"]
    for f in FT3_FIELDS:
        cells = []
        for rater in ("codex", "agy"):
            got = [(r[f], ai[(r["id"], rater)].get(f)) for r in blind_inc if (r["id"], rater) in ai]
            cells.append(f"{sum(norm(a, f in MULTI) == norm(b, f in MULTI) for a, b in got)}/{len(got)}")
        out.append(f"| {f} | {cells[0]} | {cells[1]} |")
    c = Counter(r["ft_decision"] for r in rows)
    ec = Counter(r["ec_code"] for r in rows if r["ft_decision"] == "exclude")
    head = (f"R's round-3 full-text decisions: {c['include']} include, {c['exclude']} exclude "
            f"({', '.join(f'{k} {v}' for k, v in sorted(ec.items()))}); accept_ai_codes = Y on "
            f"{sum(1 for r in rows if str(r.get('accept_ai_codes') or '').upper() == 'Y')} rows.")
    return head + "\n" + "\n".join(out)


def selftest():
    assert norm("prompting; RAG (you, 2026-11-01; two-reviewer consensus)", True) == frozenset({"prompting", "rag"})
    assert norm("Multi-Agent (you, 2026-11-01)", False) == "multi-agent"
    po, k = kappa([("a", "a"), ("b", "b"), ("a", "b"), ("b", "b")])
    assert abs(po - 0.75) < 1e-9 and abs(k - 0.5) < 1e-9
    assert multi_pairs([frozenset({"x"})], [frozenset({"x", "y"})]) == [(True, True), (False, True)]
    assert parse_ai("exclude EC4") == ("exclude", "EC4") and parse_ai("include -") == ("include", "-")
    print("validation_stats selftest OK")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    else:
        txt = ("# Validation statistics, 2026-12-05 (disclosure only; the author decided every record)\n\n"
               "## 1. Hold-out: R's blind codes vs earlier AI-consensus codes (6 studies, seed 701)\n\n"
               + holdout() + "\n\n## 2. Round-3 full texts: R vs AI second raters\n\n" + round3() + "\n")
        OUT.write_text(txt, encoding="utf-8")
        print(txt)
