"""T1.14: AI second ratings (agy + Codex) for the 104 round-3 full texts, to speed up the author's decisions.

  py -3 -P scripts\\ft3_ai_rating.py --selftest
  py -3 -P scripts\\ft3_ai_rating.py --prep     blind subset (21, seed 701), author code columns, rater batches
  py -3 -P scripts\\ft3_ai_rating.py --merge    parse rater outputs -> ft_round3_ai_ratings.csv; AI columns for
                                               NON-blind rows only
  py -3 -P scripts\\ft3_ai_rating.py --reveal   AI columns for the 21 blind rows, only once R decided all 21
  py -3 -P scripts\\ft3_ai_rating.py --apply    copy accepted agreed AI codes into the author columns where R
                                               typed Y in accept_ai_codes (never touches ft_decision/ec_code)

The author decides every row. The AI columns are suggestions, shown next to (never inside) the author columns.
Blind rows: R decides them before seeing any AI suggestion, so R-vs-AI agreement stays measurable.
"""
import csv, random, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHEET = ROOT / "data/extraction/ft_round3_decisions.xlsx"
PACKS = ROOT / "data/extraction/packs"
AGY_DIR = ROOT / "data/screening/ai_screening/ft3_rate_agy"
CODEX_OUT = ROOT / "review/out"
RATINGS = ROOT / "data/extraction/ft_round3_ai_ratings.csv"
JEV = ROOT / "review/out/T1.4_jev.csv"
N_BLIND, SEED, BATCH, CODEX_PARTS = 21, 701, 8, 4

FIELDS = ["decision", "ec", "study_type", "task_stage", "orientation", "architecture", "adaptation",
          "code_available", "data_available", "QA1", "QA2", "QA3", "QA4", "primary_secondary", "reason"]
ALLOWED = {
    "decision": {"include", "exclude", "unsure"},
    "ec": {"EC1", "EC2", "EC3", "EC4", "EC5", "-"},
    "study_type": {"empirical", "conceptual", "review", "benchmark"},
    "task_stage": {"detection", "alert triage", "threat hunting/investigation", "CTI", "IR planning/playbooks",
                   "remediation", "forensics/reporting", "offensive/pentest"},
    "orientation": {"defensive", "offensive", "dual", "unclear"},
    "architecture": {"single-agent", "multi-agent", "mixed", "not applicable"},
    "adaptation": {"prompting", "RAG", "fine-tuning", "RL"},
    "code_available": {"yes (URL)", "no", "not stated"},
    "data_available": {"yes (URL)", "yes (no URL)", "no", "not stated"},
    "QA1": {"Y", "P", "N"}, "QA2": {"Y", "P", "N"}, "QA3": {"Y", "P", "N"}, "QA4": {"Y", "P", "N"},
    "primary_secondary": {"primary", "secondary"},
}
MULTI = {"task_stage", "adaptation"}
CODE_FIELDS = FIELDS[2:14]          # study_type .. primary_secondary (the author code columns)
AUTHOR_COLS = ["blind_first"] + CODE_FIELDS + ["accept_ai_codes"]
AI_COLS = ["ai_agreement", "codex_decision", "agy_decision", "jev_TA", "ai_codes_agreed",
           "ai_codes_disputed", "codex_reason", "agy_reason"]

BRIEF = """# Task T1.14: full-text eligibility and coding suggestions (second rater for a human author)

You are an independent second rater for a systematic literature review. A human author makes every final
decision; your answer is a suggestion they will check. Work only from what is given; never invent facts.

{access}

## Eligibility (full-text stage)
Include only if ALL hold:
- IC1: Published 2020-2026.
- IC2: Peer-reviewed journal article or conference paper, in English. Any length. Surveys and reviews count.
- IC3: The system (or, for a survey, the systems surveyed) is LLM / foundation-model based and agentic or
  autonomous: an agent loop, tool use, multi-step planning, memory, multi-agent coordination, or acting on the
  environment. Conceptual frameworks without an evaluation also count.
  Agent-boundary rule: a human-mediated or advisory workflow counts under IC3 when the LLM runs a multi-step
  loop that plans or selects the next step from earlier results, even if a human executes or approves the
  actions. Single-pass generation is EC2.
- IC4: Addresses at least one in-scope task: intrusion/anomaly detection, alert triage, threat hunting / attack
  investigation, CTI extraction/enrichment, IR planning / playbooks, autonomous remediation (incl. RL+LLM
  hybrids), forensics / post-incident reporting, offensive / pentest agents.
Exclude if any applies; give the FIRST that applies, in the order EC1, EC2, EC3, EC4, EC5:
- EC1: No LLM / foundation-model component (e.g. RL-only or classical multi-agent systems).
- EC2: The LLM is used only as a classifier, detector or text generator, with no agentic behaviour (see IC3).
- EC3: The primary topic is the security of LLMs/agents themselves (prompt injection, jailbreaks, attacks on agents).
- EC4: Not a cybersecurity-operations task (another domain, or "anomaly detection" outside security).
- EC5: Not peer-reviewed or not a paper (thesis, editorial, front matter, proceedings-volume record), or not in English.
Version rule (protocol amendment 2026-11-19): every record comes from a peer-reviewed venue record. When the
version is "preprint", the arXiv copy stands in for that published paper. Do NOT use EC5 only because the copy
is a preprint. If a failed inclusion criterion has no matching EC (e.g. out of the time window), answer
"exclude" with ec "EC5" only for IC2 failures, otherwise "unsure".
Use "unsure" when the evidence does not settle it.

## Codes (fill for every report, even an exclusion)
- study_type: empirical | conceptual | review | benchmark
- task_stage (one or more, separated by "; "): detection | alert triage | threat hunting/investigation | CTI |
  IR planning/playbooks | remediation | forensics/reporting | offensive/pentest
- orientation: defensive | offensive | dual | unclear
- architecture: single-agent | multi-agent | mixed | not applicable (mixed = compares or evaluates both)
- adaptation (one or more, "; "): prompting | RAG | fine-tuning | RL  (CoT/few-shot = prompting; LoRA/distillation
  = fine-tuning)
- code_available: yes (URL) | no | not stated
- data_available: yes (URL) | yes (no URL) | no | not stated
- QA1 (aims and security task clearly stated?), QA2 (agent design, LLM and tools described enough to
  reproduce?), QA3 (evaluation adequate: datasets or environment, baselines, metrics; for conceptual papers and
  surveys, rigour of the argument or method?), QA4 (limitations, threats and risks discussed?): each Y | P | N
- primary_secondary: primary (proposes or evaluates a system) | secondary (survey, review or SoK of other work)

## Output
For each report, exactly these lines, between a line `=====BEGIN <id>=====` and a line `=====END <id>=====`,
nothing else, in the order the reports are given. Values must be from the lists above, copied exactly.
```
=====BEGIN R0000=====
decision: include
ec: -
study_type: empirical
task_stage: detection; alert triage
orientation: defensive
architecture: multi-agent
adaptation: prompting; RAG
code_available: not stated
data_available: yes (URL)
QA1: Y
QA2: P
QA3: Y
QA4: N
primary_secondary: primary
reason: <at most 30 words: which criterion decided it, with p.N from the pack>
=====END R0000=====
```
"""
AGY_ACCESS = ("You have NO file or shell access and need none. The evidence pack of every assigned report is pasted "
              "below (verbatim, page-cited quotes located in the full text, grouped by criterion and by field; "
              "`none found` means no passage was located). Answer only with the output blocks.")
CODEX_ACCESS = ("Read-only access. For each assigned id read `data/extraction/packs/<id>.md` (verbatim page-cited "
                "evidence grouped by criterion and field). When the pack does not settle a decision or a QA item, "
                "open the full text `data/fulltext/text_reflow/<id>.txt` (or `data/fulltext/text_pages/<id>.txt`). "
                "Do not open any other file under data/, review/ or paper/. Do not write files. Your final answer is "
                "only the output blocks.")


def load_sheet():
    import openpyxl
    wb = openpyxl.load_workbook(SHEET)
    return wb, wb["decisions"]


def header(ws):
    return {c.value: c.column for c in ws[1] if c.value}


def ids_of(ws):
    return [ws.cell(r, 1).value for r in range(2, ws.max_row + 1) if ws.cell(r, 1).value]


def blind_ids(ids):
    return set(random.Random(SEED).sample(sorted(ids), N_BLIND))


def parse_blocks(text):
    """-> {id: {field: value}} for every well-formed block; values validated, bad values -> 'INVALID:<v>'."""
    out = {}
    for m in re.finditer(r"^=====BEGIN (R\d{4})=====\s*$(.*?)^=====END \1=====\s*$", text, re.S | re.M):
        rec = {}
        for line in m.group(2).splitlines():
            line = line.strip().strip("`")
            if ":" not in line:
                continue
            k, v = (s.strip() for s in line.split(":", 1))
            if k in FIELDS:
                if k in ("code_available", "data_available") and re.match(r"(?i)yes \(\s*(https?://|www\.)", v):
                    v = "yes (URL)"  # rater wrote the actual link; protocol value is "yes (URL)"
                rec[k] = v
        for k in FIELDS[:-1]:
            v = rec.get(k, "")
            vals = [x.strip() for x in v.split(";")] if k in MULTI else [v]
            if not v or any(x not in ALLOWED[k] for x in vals):
                rec[k] = f"INVALID:{v}"
            elif k in MULTI:
                rec[k] = "; ".join(sorted(set(vals)))
        if rec.get("decision") == "include":
            rec["ec"] = "-"
        out[m.group(1)] = rec
    return out


def agreement(c, a):
    if not c or not a:
        return "one rater missing"
    dc, da = (c["decision"], c["ec"]), (a["decision"], a["ec"])
    if dc == da:
        return f"both {dc[0]}" + (f" {dc[1]}" if dc[0] == "exclude" else "")
    if dc[0] == da[0] == "exclude":
        return f"both exclude, EC differs ({dc[1]} / {da[1]})"
    return "DISAGREE"


def prep():
    from openpyxl.worksheet.datavalidation import DataValidation
    wb, ws = load_sheet()
    ids = ids_of(ws)
    assert len(ids) == 104, len(ids)
    h = header(ws)
    col = ws.max_column
    for name in AUTHOR_COLS + AI_COLS:
        if name not in h:
            col += 1
            ws.cell(1, col, name)
            h[name] = col
    blind = blind_ids(ids)
    n = len(ids) + 1
    for r in range(2, n + 1):
        rid = ws.cell(r, 1).value
        ws.cell(r, h["blind_first"], "Y" if rid in blind else "")
        pc = ws.cell(r, h["pack_path"])
        pc.hyperlink = f"packs/{rid}.md"
    from openpyxl.utils import get_column_letter as L
    for f in CODE_FIELDS:
        if f in MULTI:
            continue
        dv = DataValidation(type="list", formula1='"' + ",".join(sorted(ALLOWED[f])) + '"', allow_blank=True)
        ws.add_data_validation(dv)
        dv.add(f"{L(h[f])}2:{L(h[f])}{n}")
    dv = DataValidation(type="list", formula1='"Y"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"{L(h['accept_ai_codes'])}2:{L(h['accept_ai_codes'])}{n}")
    ws.freeze_panes = "B2"
    wb.save(SHEET)

    # agy batches (packs pasted), Codex parts (packs read from disk)
    AGY_DIR.mkdir(parents=True, exist_ok=True)
    for i in range(0, len(ids), BATCH):
        d = AGY_DIR / f"s{i // BATCH + 1:02d}"
        d.mkdir(exist_ok=True)
        part = ids[i:i + BATCH]
        body = [BRIEF.format(access=AGY_ACCESS), "\n## Reports\n"]
        for rid in part:
            body.append(f"\n=====PACK {rid}=====\n" + (PACKS / f"{rid}.md").read_text(encoding="utf-8"))
        (d / "brief.txt").write_text("".join(body), encoding="utf-8")
        (d / "ids.txt").write_text("\n".join(part) + "\n", encoding="utf-8")
    per = -(-len(ids) // CODEX_PARTS)
    for p in range(CODEX_PARTS):
        part = ids[p * per:(p + 1) * per]
        txt = BRIEF.format(access=CODEX_ACCESS) + "\n## Assigned ids (in this order)\n" + "\n".join(part) + "\n"
        (ROOT / f"review/briefs/T1.14_codex_part{p + 1}.md").write_text(txt, encoding="utf-8")
    print(f"prep OK: {len(blind)} blind rows; {-(-len(ids) // BATCH)} agy batches; {CODEX_PARTS} Codex parts")


def collect():
    codex, agy = {}, {}
    for f in sorted(CODEX_OUT.glob("T1.14_codex_part*.md")):
        codex.update(parse_blocks(f.read_text(encoding="utf-8", errors="replace")))
    for f in sorted(AGY_DIR.glob("s*/last.txt")):
        raw = f.read_bytes()  # agy runs write via PowerShell, which saves UTF-16 LE with BOM
        enc = "utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"
        agy.update(parse_blocks(raw.decode(enc, errors="replace")))
    return codex, agy


def jev_scores():
    if not JEV.exists():
        return {}
    with open(JEV, encoding="utf-8") as fh:
        return {r["id"]: f"{r['decision']} (pIC3 {r['p_IC3']}, pEC2 {r['p_EC2']}; title/abstract only)"
                for r in csv.DictReader(fh)}


def fill_ai(ws, h, rows, codex, agy, jev):
    for r in rows:
        rid = ws.cell(r, 1).value
        c, a = codex.get(rid), agy.get(rid)
        agreed, disputed = [], []
        for f in CODE_FIELDS:
            vc, va = (c or {}).get(f, ""), (a or {}).get(f, "")
            if vc and vc == va and not vc.startswith("INVALID"):
                agreed.append(f"{f}={vc}")
            else:
                disputed.append(f"{f}: codex={vc or '-'} | agy={va or '-'}")
        vals = {"ai_agreement": agreement(c, a),
                "codex_decision": f"{c['decision']} {c['ec']}" if c else "",
                "agy_decision": f"{a['decision']} {a['ec']}" if a else "",
                "jev_TA": jev.get(rid, "not rated"),
                "ai_codes_agreed": "; ".join(agreed), "ai_codes_disputed": " || ".join(disputed),
                "codex_reason": (c or {}).get("reason", ""), "agy_reason": (a or {}).get("reason", "")}
        for k, v in vals.items():
            ws.cell(r, h[k], v)


def merge(reveal=False):
    codex, agy = collect()
    wb, ws = load_sheet()
    h = header(ws)
    ids = ids_of(ws)
    blind = blind_ids(ids)
    with open(RATINGS, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "rater", "blind_first"] + FIELDS)
        for rid in ids:
            for name, src in (("codex", codex), ("agy", agy)):
                if rid in src:
                    w.writerow([rid, name, "Y" if rid in blind else ""] + [src[rid].get(f, "") for f in FIELDS])
    rows = [r for r in range(2, len(ids) + 2)]
    if reveal:
        undecided = [ws.cell(r, 1).value for r in rows if ws.cell(r, 1).value in blind
                     and not ws.cell(r, h["ft_decision"]).value]
        assert not undecided, f"decide the blind rows first: {undecided}"
    else:
        rows = [r for r in rows if ws.cell(r, 1).value not in blind]
    fill_ai(ws, h, rows, codex, agy, jev_scores())
    wb.save(SHEET)
    from collections import Counter
    agr = Counter(agreement(codex.get(i), agy.get(i)).split(" (")[0] for i in ids)
    inval = sum(1 for s in (codex, agy) for rec in s.values() for v in rec.values() if str(v).startswith("INVALID"))
    print(f"codex {len(codex)}/104, agy {len(agy)}/104, invalid values {inval}; agreement {dict(agr)}")
    print(f"wrote {RATINGS} and AI columns for {len(rows)} rows" + ("" if reveal else " (blind rows withheld)"))


def apply_accepted():
    codex, agy = collect()
    wb, ws = load_sheet()
    h = header(ws)
    n = 0
    for r in range(2, ws.max_row + 1):
        rid = ws.cell(r, 1).value
        if str(ws.cell(r, h["accept_ai_codes"]).value or "").strip().upper() != "Y":
            continue
        for f in CODE_FIELDS:
            vc, va = codex.get(rid, {}).get(f), agy.get(rid, {}).get(f)
            if vc and vc == va and not vc.startswith("INVALID") and not ws.cell(r, h[f]).value:
                ws.cell(r, h[f], vc)
                n += 1
    wb.save(SHEET)
    print(f"copied {n} agreed values into empty author code cells (accept_ai_codes = Y)")


def selftest():
    t = ("x\n=====BEGIN R0001=====\ndecision: include\nec: EC2\nstudy_type: empirical\ntask_stage: detection; CTI\n"
         "orientation: defensive\narchitecture: multi-agent\nadaptation: RAG; prompting\ncode_available: no\n"
         "data_available: yes (URL)\nQA1: Y\nQA2: P\nQA3: Y\nQA4: N\nprimary_secondary: primary\nreason: p.3\n"
         "=====END R0001=====\n=====BEGIN R0002=====\ndecision: maybe\n=====END R0002=====\n"
         "=====BEGIN R0003=====\ndecision: include\n")
    p = parse_blocks(t)
    assert set(p) == {"R0001", "R0002"}, p.keys()
    assert p["R0001"]["ec"] == "-" and p["R0001"]["task_stage"] == "CTI; detection"
    assert p["R0001"]["adaptation"] == "RAG; prompting" and p["R0002"]["decision"] == "INVALID:maybe"
    a = {"decision": "exclude", "ec": "EC2"}
    assert agreement(a, dict(a)) == "both exclude EC2"
    assert agreement(a, {"decision": "exclude", "ec": "EC4"}).startswith("both exclude, EC differs")
    assert agreement(a, {"decision": "include", "ec": "-"}) == "DISAGREE" and agreement(a, None) == "one rater missing"
    ids = [f"R{i:04d}" for i in range(104)]
    assert blind_ids(ids) == blind_ids(list(reversed(ids))) and len(blind_ids(ids)) == N_BLIND
    print("ft3_ai_rating selftest OK")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    {"--selftest": selftest, "--prep": prep, "--merge": merge, "--reveal": lambda: merge(True),
     "--apply": apply_accepted}.get(arg, lambda: print(__doc__))()
