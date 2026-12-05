"""Build (1) the second coder's blind 20% sample and (2) the author's confirmation + autonomy sheet.

py -3 -P scripts/build_coder_sheets.py [--force]
  -> data/extraction/second_coder_sample.xlsx  (random 20% of included reports, seed 701; no author or AI codes)
  -> data/extraction/confirm_includes.xlsx     (all included reports: current codes, pack autonomy quotes)
"""
import csv, math, os, random, re, sys
from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)
SAMPLE = Path("data/extraction/second_coder_sample.xlsx")
CONFIRM = Path("data/extraction/confirm_includes.xlsx")
FIELDS = ["study_type", "task_stage", "orientation", "architecture", "adaptation", "code_available",
          "data_available", "QA1", "QA2", "QA3", "QA4", "primary_secondary"]
OLD_FIELD = {"study_type": "study_type", "task_stage": "RQ1 task_stage", "orientation": "RQ1 orientation",
             "architecture": "RQ2 architecture", "adaptation": "RQ2 adaptation",
             "code_available": "RQ4 code_available", "data_available": "RQ4 data_available"}
LISTS = {"study_type": "empirical,conceptual,review,benchmark", "orientation": "defensive,offensive,dual,unclear",
         "architecture": "single-agent,multi-agent,mixed,not applicable",
         "code_available": "yes (URL),no,not stated", "data_available": "yes (URL),yes (no URL),no,not stated",
         "QA1": "Y,P,N", "QA2": "Y,P,N", "QA3": "Y,P,N", "QA4": "Y,P,N", "primary_secondary": "primary,secondary",
         "ft_decision": "include,exclude,unsure"}
KNOWN = {"R0440": "coded no/no; the Data Availability Statement gives a GitHub link",
         "R0447": "data code carries a URL; the paper says 'on request'",
         "R0703": "coded not stated; the paper has artifact and dataset sentences",
         "R0249": "the GitHub URL in the data code is not in the paper text"}
INSTRUCTIONS = """Code each paper from its PDF (column pdf). The pack (column pack) holds verbatim quotes with page numbers to help you find evidence; the PDF is the authority.
ft_decision: is it eligible? IC3 = LLM-based AND agentic (loop, tools, planning, memory, multi-agent, acts on the environment); IC4 = a cyber-operations task. Exclude codes: EC1 no LLM; EC2 LLM only a classifier/text generator; EC3 security OF LLMs; EC4 not a cyber-operations task; EC5 not a paper / not English. Preprints are allowed.
study_type: empirical | conceptual | review | benchmark.
task_stage (one or more, separated by '; '): detection; alert triage; threat hunting/investigation; CTI; IR planning/playbooks; remediation; forensics/reporting; offensive/pentest.
orientation: defensive | offensive | dual | unclear (infer from the stated purpose when not stated).
architecture: single-agent | multi-agent | mixed | not applicable.
adaptation (one or more, '; '): prompting; RAG; fine-tuning; RL. Chain-of-thought and few-shot count as prompting; LoRA counts as fine-tuning.
code_available: yes (URL) | no | not stated.   data_available: yes (URL) | yes (no URL: stated available, on request or public without link) | no | not stated.
QA1 aims and task clear; QA2 design, LLM and tools reproducible; QA3 evaluation adequate (for conceptual papers and surveys: rigour of the argument); QA4 limitations discussed. Y = yes, P = partly, N = no.
primary_secondary: secondary for surveys/reviews, primary otherwise.
evidence: page/section supporting your codes (short). Do not consult anyone else's codes."""


def pdf_of(i):
    for d in ("data/fulltext", "data/fulltext/recovered", "data/fulltext/preprints"):
        if Path(f"{d}/{i}.pdf").exists():
            return f"{d}/{i}.pdf"
    raise FileNotFoundError(i)


def clean(v):
    s = re.sub(r"\s*\((you|author)[^)]*\)\s*$", "", str(v or "").strip())
    return "yes (URL)" if re.match(r"(?i)^yes \(\s*(https?://|www\.)", s) else s


def autonomy(pack):
    t = Path(pack).read_text(encoding="utf-8")
    m = re.search(r"^## Autonomy and human oversight.*?\n(.*?)(?=^## |\Z)", t, re.S | re.M)
    return (m.group(1).strip() if m else "")[:32000]


def validate(ws, cols, n):
    for f, letter in cols.items():
        if f in LISTS:
            dv = DataValidation(type="list", formula1=f'"{LISTS[f]}"', allow_blank=True)
            ws.add_data_validation(dv)
            dv.add(f"{letter}2:{letter}{n + 1}")


def write(ws, head, rows, widths):
    ws.append(head)
    for c in ws[1]:
        c.font = Font(bold=True); c.fill = PatternFill("solid", fgColor="DDEBF7")
    for r in rows:
        ws.append(r)
    for i, h in enumerate(head):
        ws.column_dimensions[ws.cell(1, i + 1).column_letter].width = widths.get(h, 16)
    ws.freeze_panes = "C2"
    return {h: ws.cell(1, i + 1).column_letter for i, h in enumerate(head)}


def main(force):
    for p in (SAMPLE, CONFIRM):
        if p.exists() and not force:
            sys.exit(f"{p} exists; use --force")
    with open("data/screening/record_status.csv", encoding="utf-8") as fh:
        inc = sorted(r["id"] for r in csv.DictReader(fh) if r["stage"] == "included")
    xv = load_workbook("data/extraction/extraction_v2.xlsx", read_only=True, data_only=True)
    qa = {r[0]: r for r in xv["fulltext_qa"].iter_rows(min_row=2, values_only=True) if r[0]}
    old = {}
    for r in xv["coding_ai"].iter_rows(min_row=2, values_only=True):
        if r[0]:
            old[(r[0], r[1])] = clean(r[7])
    f3 = load_workbook("data/extraction/ft_round3_decisions.xlsx", read_only=True, data_only=True)["decisions"]
    it = f3.iter_rows(values_only=True); h3 = next(it)
    new = {r[0]: dict(zip(h3, r)) for r in it if r[0]}
    pack = lambda i: (new[i]["pack_path"] if i in new else f"data/extraction/packs/{i}.md")

    # 1. second coder sample
    k = math.ceil(0.2 * len(inc))
    pick = sorted(random.Random(701).sample(inc, k))
    wb = Workbook(); ws = wb.active; ws.title = "coding"
    head = ["id", "title", "year", "pdf", "pack", "ft_decision", "ec_code"] + FIELDS + ["evidence", "note"]
    cols = write(ws, head, [[i, qa[i][1], qa[i][2], pdf_of(i), pack(i)] for i in pick],
                 {"title": 50, "pdf": 32, "pack": 32, "task_stage": 30, "adaptation": 22, "evidence": 30, "note": 30})
    validate(ws, cols, k)
    ins = wb.create_sheet("instructions"); ins.column_dimensions["A"].width = 160
    ins.append(["Coder name: ", ""]); ins.append(["Date finished: ", ""])
    for line in INSTRUCTIONS.split("\n"):
        ins.append([line]); ins.cell(ins.max_row, 1).alignment = Alignment(wrap_text=True)
    wb.save(SAMPLE)

    # 2. author confirmation + autonomy sheet
    wb = Workbook(); ws = wb.active; ws.title = "confirm"
    head = (["id", "title", "batch", "pdf", "pack", "known_issue"] + FIELDS +
            ["confirmed (Y / changed)", "autonomy_level", "autonomy_quotes (from pack)", "note"])
    rows = []
    for i in inc:
        if i in new:
            codes = [new[i][f] for f in FIELDS]
            batch, conf = "round 3 (you coded 2026-12-05)", "Y"
        else:
            codes = [old.get((i, OLD_FIELD[f]), "") for f in FIELDS[:7]] + [qa[i][7], qa[i][8], qa[i][9], qa[i][10], ""]
            batch, conf = "earlier 51 (confirm against pack)", ""
        rows.append([i, qa[i][1], batch, pdf_of(i), pack(i), KNOWN.get(i, "")] + codes + [conf, "", autonomy(pack(i)), ""])
    rows.sort(key=lambda r: (r[2].startswith("round"), r[5] == "", r[0]))  # known issues first, then earlier 51
    cols = write(ws, head, rows, {"title": 45, "pdf": 30, "pack": 30, "known_issue": 30, "task_stage": 30,
                                  "adaptation": 20, "autonomy_quotes (from pack)": 90, "note": 30, "batch": 22})
    validate(ws, cols, len(rows))
    for row in ws.iter_rows(min_row=2):
        row[head.index("autonomy_quotes (from pack)")].alignment = Alignment(wrap_text=True, vertical="top")
    wb.save(CONFIRM)
    print(f"included {len(inc)}; second-coder sample {k} (seed 701): {', '.join(pick)}")
    print(f"confirm sheet {len(rows)} rows ({sum(r[2].startswith('earlier') for r in rows)} to confirm); "
          f"empty autonomy quotes: {[r[0] for r in rows if not r[-2]]}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main("--force" in sys.argv)
