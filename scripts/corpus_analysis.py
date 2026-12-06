"""Corpus-level counts from the author's confirmed codes (confirm_includes.xlsx) + human-human kappa.

py -3 -P scripts/corpus_analysis.py            -> paper/tables/*.tex, paper/figures/evidence_map.tex,
                                                  review/out/analysis_summary.md
py -3 -P scripts/corpus_analysis.py --selftest
Numbers only: no interpretation is written here. Rerun after any change to the confirm sheet or PRISMA.
"""
import csv, re, sys
from collections import Counter, defaultdict
from pathlib import Path
from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validation_stats import kappa, multi_pairs, norm  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CONFIRM = ROOT / "data/extraction/confirm_includes.xlsx"
EXTR = ROOT / "data/extraction/extraction_v2.xlsx"
SECOND = ROOT / "data/extraction/second_coder_sample.xlsx"
PRE_RECON = ROOT / "data/extraction/confirm_includes_pre_reconciliation.xlsx"
STATUS = ROOT / "data/screening/record_status.csv"
TABLES, FIGS = ROOT / "paper/tables", ROOT / "paper/figures"
SUMMARY = ROOT / "review/out/analysis_summary.md"
TASKS = ["detection", "alert triage", "threat hunting/investigation", "CTI", "IR planning/playbooks",
         "remediation", "forensics/reporting", "offensive/pentest"]
AUTON = ["L0", "L1", "L2", "L3", "L4", "not determinable"]
FIELDS = ["study_type", "task_stage", "orientation", "architecture", "adaptation", "code_available",
          "data_available", "autonomy_level", "primary_secondary"]
CODED = ["study_type", "task_stage", "orientation", "architecture", "adaptation", "code_available",
         "data_available", "QA1", "QA2", "QA3", "QA4", "primary_secondary"]
MULTI = {"task_stage", "adaptation"}
QA = {"Y": 1, "P": 0.5, "N": 0}


def esc(s):
    return re.sub(r"([&%$#_{}])", r"\\\1", str(s))


def labels(r, f):
    v = str(r[f] or "").strip()
    return [x.strip() for x in v.split(";") if x.strip()] if f in MULTI else [v]


def rows_of(path, sheet):
    ws = load_workbook(path, read_only=True, data_only=True)[sheet]
    it = ws.iter_rows(values_only=True)
    h = [str(x or "").strip() for x in next(it)]
    return [dict(zip(h, r)) for r in it if r and r[0]]


def load():
    with open(STATUS, encoding="utf-8") as fh:
        inc = {r["id"] for r in csv.DictReader(fh) if r["stage"] == "included"}
    rows = [r for r in rows_of(CONFIRM, "confirm") if r["id"] in inc]
    assert {r["id"] for r in rows} == inc, "confirm sheet and PRISMA includes differ"
    year = {r["id"]: r["year"] for r in rows_of(EXTR, "fulltext_qa")}
    for r in rows:
        r["year"] = year[r["id"]]
        r["QA_total"] = sum(QA[r[q]] for q in ("QA1", "QA2", "QA3", "QA4"))
    return sorted(rows, key=lambda r: r["id"])


def freq_table(rows, f, n):
    c = Counter(x for r in rows for x in labels(r, f))
    order = AUTON if f == "autonomy_level" else sorted(c, key=lambda k: (-c[k], k))
    body = [f"{esc(k)} & {c[k]} & {100 * c[k] / n:.1f}\\% \\\\" for k in order if c[k]]
    return c, body


def crosstab(rows, fa, fb):
    t = defaultdict(Counter)
    for r in rows:
        for a in labels(r, fa):
            for b in labels(r, fb):
                t[a][b] += 1
    return t


def tex_crosstab(t, rows_order, cols, caption, label, n):
    spec = "l" + "r" * len(cols)
    out = [r"\begin{table}[tbp]", r"\centering\small", f"\\caption{{{caption}}}", f"\\label{{{label}}}",
           f"\\begin{{tabular}}{{@{{}}{spec}@{{}}}}", r"\toprule",
           " & ".join(["Task stage"] + [esc(c) for c in cols]) + r" \\", r"\midrule"]
    for a in rows_order:
        out.append(" & ".join([esc(a)] + [str(t[a][c]) if t[a][c] else "--" for c in cols]) + r" \\")
    out += [r"\bottomrule", r"\end{tabular}",
            f"\\par\\smallskip\\footnotesize Counts of studies (n = {n}); a study with several task stages is counted once per stage.",
            r"\end{table}", ""]
    return "\n".join(out)


def evidence_map(t, n):
    """TikZ bubble grid: task stage (rows) x autonomy level (columns); area ~ count."""
    out = [r"\begin{figure}[tbp]", r"\centering", r"\begin{tikzpicture}[x=1.55cm,y=0.62cm]"]
    for j, c in enumerate(AUTON):
        out.append(f"\\node[font=\\scriptsize,align=center] at ({j + 1},0.9) {{{'not det.' if c == 'not determinable' else c}}};")
    mx = max(v for a in t.values() for v in a.values())
    for i, a in enumerate(TASKS):
        y = -i
        out.append(f"\\node[font=\\scriptsize,anchor=east] at (0.45,{y}) {{{esc(a)}}};")
        for j, c in enumerate(AUTON):
            v = t[a][c]
            if v:
                rad = 0.06 + 0.24 * (v / mx) ** 0.5
                out.append(f"\\fill[black!45] ({j + 1},{y}) circle[radius={rad * 0.62:.3f}cm];")  # absolute cm: round, not elliptical
                out.append(f"\\node[font=\\tiny,anchor=west] at ({j + 1 + rad * 0.4 + 0.03:.3f},{y}) {{{v}}};")
    out += [r"\end{tikzpicture}",
            f"\\caption{{Evidence map: included studies (n = {n}) by task stage and autonomy level. "
            r"Circle area is proportional to the number of studies; a study with several task stages appears in each.}",
            r"\label{fig:evidence-map}", r"\end{figure}", ""]
    return "\n".join(out)


def second_coder(rows):
    sc = rows_of(SECOND, "coding")
    # Agreement is reported BEFORE reconciliation: the author's codes as frozen on 2026-12-06,
    # before coder_reconciliation.xlsx was applied (scripts/apply_reconciliation.py).
    mine = {r["id"]: r for r in rows_of(PRE_RECON, "confirm")} if PRE_RECON.exists() else {r["id"]: r for r in rows}
    out = ["| Field | n | Exact match | po | κ |", "|---|---|---|---|---|"]
    allex = alln = 0
    for f in CODED:
        m = f in MULTI
        pairs = [(norm(mine[s["id"]][f], m), norm(s[f], m)) for s in sc if s["id"] in mine and s.get(f)]
        a, b = [p[0] for p in pairs], [p[1] for p in pairs]
        po, k = kappa(multi_pairs(a, b) if m else pairs)
        ex = sum(x == y for x, y in pairs)
        allex += ex; alln += len(pairs)
        out.append(f"| {f} | {len(pairs)} | {ex}/{len(pairs)} | {po:.2f} | {k:.2f} |")
    dec = Counter(s["ft_decision"] for s in sc)
    out.append(f"\nInclusion: second coder include {dec.get('include', 0)}/{len(sc)} of the author's includes. "
               f"Overall exact match {allex}/{alln} ({allex / alln:.0%}). Multi-label fields: κ over present/absent per label.")
    return "\n".join(out)


def main():
    rows = load()
    n = len(rows)
    TABLES.mkdir(parents=True, exist_ok=True)
    summ = [f"# Corpus analysis summary (numbers only; regenerate with scripts/corpus_analysis.py)\n",
            f"Included reports: {n} (source: record_status.csv + confirm_includes.xlsx)\n"]
    tex = []
    for f in FIELDS:
        c, body = freq_table(rows, f, n)
        tex += [r"\begin{table}[tbp]", r"\centering\small",
                f"\\caption{{Included studies by {esc(f.replace('_', ' '))} (n = {n}).}}",
                f"\\label{{tab:freq-{f.replace('_', '-')}}}", r"\begin{tabular}{@{}lrr@{}}", r"\toprule",
                r"Category & Studies & \% \\", r"\midrule"] + body + [r"\bottomrule", r"\end{tabular}"]
        if f in MULTI:
            tex.append(r"\par\smallskip\footnotesize Multi-label: percentages can sum to more than 100\%.")
        tex += [r"\end{table}", ""]
        summ.append(f"## {f}\n" + "\n".join(f"- {k}: {v} ({100 * v / n:.1f}%)" for k, v in
                                               sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))) + "\n")
    (TABLES / "rq_frequencies.tex").write_text("\n".join(tex), encoding="utf-8")

    yrs = sorted({r["year"] for r in rows})
    ty = crosstab([dict(r, y=str(r["year"])) for r in rows], "task_stage", "y")
    summ.append("## Studies per year\n" + "\n".join(f"- {y}: {sum(1 for r in rows if r['year'] == y)}" for y in yrs) + "\n")
    (TABLES / "task_by_year.tex").write_text(tex_crosstab(ty, TASKS, [str(y) for y in yrs],
        "Included studies by task stage and publication year.", "tab:task-year", n), encoding="utf-8")

    archs = ["single-agent", "multi-agent", "mixed", "not applicable"]
    oris = ["defensive", "offensive", "dual", "unclear"]
    tau = crosstab(rows, "task_stage", "autonomy_level")
    for name, fb, cols, cap, lab in (
            ("task_by_architecture", "architecture", archs, "Included studies by task stage and agent architecture.", "tab:task-arch"),
            ("task_by_autonomy", "autonomy_level", AUTON, "Included studies by task stage and autonomy level.", "tab:task-autonomy"),
            ("task_by_orientation", "orientation", oris, "Included studies by task stage and orientation.", "tab:task-orientation")):
        t = crosstab(rows, "task_stage", fb)
        (TABLES / f"{name}.tex").write_text(tex_crosstab(t, TASKS, cols, cap, lab, n), encoding="utf-8")
        summ.append(f"## {name}\n| task | " + " | ".join(cols) + " |\n|" + "---|" * (len(cols) + 1) + "\n" +
                    "\n".join(f"| {a} | " + " | ".join(str(t[a][c]) for c in cols) + " |" for a in TASKS) + "\n")
    (FIGS / "evidence_map.tex").write_text(evidence_map(tau, n), encoding="utf-8")

    prim = [r for r in rows if r["primary_secondary"] == "primary"]
    art = Counter((r["code_available"] == "yes (URL)", r["data_available"] in ("yes (URL)", "yes (no URL)")) for r in prim)
    summ.append(f"## Artifact availability (primary studies, n = {len(prim)})\n"
                f"- code (URL) and data: {art[(True, True)]}\n- code only: {art[(True, False)]}\n"
                f"- data only: {art[(False, True)]}\n- neither: {art[(False, False)]}\n")
    hi = [r for r in rows if r["QA_total"] >= 3]
    summ.append(f"## Quality\n- QA_total >= 3: {len(hi)} of {n} ({100 * len(hi) / n:.1f}%)\n"
                f"- distribution: {dict(sorted(Counter(r['QA_total'] for r in rows).items()))}\n"
                f"- QA>=3 ids: {', '.join(r['id'] for r in hi)}\n")
    for q in ("QA1", "QA2", "QA3", "QA4"):
        summ.append(f"- {q}: {dict(Counter(r[q] for r in rows))}")
    summ.append(f"\n- autonomy in QA>=3 subset: {dict(sorted(Counter(r['autonomy_level'] for r in hi).items()))}\n")
    summ.append("## Second coder (human-human, 20% sample, seed 701)\n" + second_coder(rows) + "\n")
    SUMMARY.write_text("\n".join(summ), encoding="utf-8")
    print("\n".join(summ))


def selftest():
    r = {"task_stage": "CTI; detection", "autonomy_level": "L2"}
    assert labels(r, "task_stage") == ["CTI", "detection"] and labels(r, "autonomy_level") == ["L2"]
    t = crosstab([r, {"task_stage": "CTI", "autonomy_level": "L4"}], "task_stage", "autonomy_level")
    assert t["CTI"]["L2"] == 1 and t["CTI"]["L4"] == 1 and t["detection"]["L2"] == 1
    assert esc("a_b & c%") == r"a\_b \& c\%"
    print("corpus_analysis selftest OK")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    selftest() if sys.argv[1:] == ["--selftest"] else main()
