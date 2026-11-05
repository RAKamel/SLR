"""T1.4 audit rater: TypeSafe Jev re-screens the same 476 rows, AFTER the author has finished.

  $env:TYPESAFE_API_KEY = "<key>"            (set in your own terminal; never stored in a file)
  py -3 -P scripts\rescreen_jev.py --selftest   no network
  py -3 -P scripts\rescreen_jev.py --smoke      one call on a synthetic record (checks the key and request shape)
  py -3 -P scripts\rescreen_jev.py              the audit run; resumes if interrupted

Pre-registered in data/screening/protocol_criteria.md (amendment 2026-11-05). Do not change MODEL,
the questions, the thresholds or the input fields after a run: report other thresholds as sensitivity
from the raw probabilities in the output file instead.

Blinding: Jev sees only title, abstract, venue and year (sheet columns C-F, what the author saw).
This script never opens rescreen_v2_key.csv and never writes to rescreen_v2.xlsx.
"""
import csv, json, os, sys, time, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHEET = ROOT / "data/screening/rescreen_v2.xlsx"
OUT = ROOT / "review/out/T1.4_jev.csv"
URL = "https://api.typesafe.ai/v1/systemone"
MODEL = "jev-1.14.0"
N_ROWS = 476
T_HI, T_LO = 0.7, 0.3
DECISIONS = {"include", "exclude", "maybe"}

# Criteria text copied verbatim from protocol_criteria.md (IC3, IC4, EC1-EC5).
CRITERIA = {
    "IC3": "The system (or, for a survey, the systems surveyed) is LLM / foundation-model based and agentic or "
           "autonomous: an agent loop, tool use, multi-step planning, memory, multi-agent coordination, or acting "
           "on the environment. Conceptual frameworks without an evaluation also count",
    "IC4": "Addresses at least one in-scope task: intrusion/anomaly detection · alert triage · threat hunting / "
           "attack investigation · CTI extraction/enrichment · IR planning / playbooks · autonomous remediation "
           "(incl. RL+LLM hybrids) · forensics / post-incident reporting · offensive / pentest agents",
    "EC1": "No LLM / foundation-model component (e.g. RL-only or classical multi-agent systems)",
    "EC2": "The LLM is used only as a classifier, detector or text generator, with no agentic behaviour (see IC3)",
    "EC3": "The primary topic is the security of LLMs/agents themselves (prompt injection, jailbreaks, attacks on agents)",
    "EC4": "Not a cybersecurity-operations task (another domain, or \"anomaly detection\" outside security)",
    "EC5": "Not peer-reviewed or not a paper: preprint, thesis, editorial, front matter, proceedings-volume record; "
           "or not in English",
}
EC_ORDER = ["EC1", "EC2", "EC3", "EC4", "EC5"]
FIELDS = ["id", "decision", "ec_code", "rule_note", "model", "input_tokens"] + [f"p_{c}" for c in CRITERIA]


def questions():
    return {c: {"type": "noul",
                "instructions": f"Judging only from this record's title, abstract, venue and year, does criterion "
                                f"{c} apply? {c}: {text}",
                "criteria": {"true": f"{c} applies to this record", "false": f"{c} does not apply to this record"}}
            for c, text in CRITERIA.items()}


def decide(p, year):
    """Pre-registered rule. p: criterion -> probability. Returns (decision, ec_code, note)."""
    try:
        y = int(year)
    except (TypeError, ValueError):
        y = None
    if y is not None and not 2020 <= y <= 2026:
        return "exclude", "", "IC1 year outside 2020-2026"
    for c in EC_ORDER:  # first code that applies, in protocol order
        if p[c] >= T_HI:
            return "exclude", c, ""
    if p["IC3"] >= T_HI and p["IC4"] >= T_HI and max(p[c] for c in EC_ORDER) < T_LO:
        return "include", "", ""
    return "maybe", "", "no EC >= 0.7 and not clearly IC3+IC4"


def load_sheet():
    import openpyxl
    try:
        ws = openpyxl.load_workbook(SHEET, read_only=True, data_only=True)["rescreen"]
    except PermissionError:
        sys.exit(f"{SHEET.name} is locked (open in Excel?). Save and close it, then re-run.")
    it = ws.iter_rows(values_only=True)
    next(it)
    return [r for r in it if r and r[1]]


def gate(rows):
    """Refuse to run until every row carries the author's decision in column G."""
    done = sum(1 for r in rows if str(r[6] or "").strip().lower() in DECISIONS)
    if len(rows) != N_ROWS or done != N_ROWS:
        sys.exit(f"Gate closed: {done}/{len(rows)} rows decided (need {N_ROWS}/{N_ROWS}). Finish and save the sheet first.")


def ask(state, key, tries=6):
    body = json.dumps({"model": MODEL, "state": state, "questions": questions()}).encode()
    req = urllib.request.Request(URL, body, {"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    for i in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code not in (408, 429, 500, 502, 503, 504) or i == tries - 1:
                raise SystemExit(f"HTTP {e.code}: {e.read().decode(errors='replace')[:500]}")
        except (urllib.error.URLError, TimeoutError) as e:
            if i == tries - 1:
                raise SystemExit(f"Network error after {tries} tries: {e}. Re-run to resume.")
        time.sleep(2 ** i)


def row_out(rid, year, resp):
    p = {c: float(resp["answers"][c]["noul"]) for c in CRITERIA}
    d, ec, note = decide(p, year)
    return {"id": rid, "decision": d, "ec_code": ec, "rule_note": note, "model": resp["model"],
            "input_tokens": resp["usage"]["input_tokens"], **{f"p_{c}": round(v, 4) for c, v in p.items()}}


def api_key():
    key = os.environ.get("TYPESAFE_API_KEY")
    if not key:
        sys.exit("Set TYPESAFE_API_KEY in your terminal first.")
    return key


def main():
    rows = load_sheet()
    gate(rows)
    key = api_key()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if OUT.exists():
        with open(OUT, encoding="utf-8") as f:
            done = {r["id"] for r in csv.DictReader(f)}
    new = not OUT.exists()
    with open(OUT, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS)
        if new:
            w.writeheader()
        for r in rows:
            rid, title, abstract, venue, year = r[1], r[2], r[3], r[4], r[5]
            if rid in done:
                continue
            state = {"title": title or "", "abstract": abstract or "", "venue": venue or "", "year": year or ""}
            w.writerow(row_out(rid, year, ask(state, key)))
            f.flush()
            done.add(rid)
            print(f"{len(done)}/{N_ROWS} {rid}", flush=True)
    print(f"done -> {OUT.relative_to(ROOT)}")


def smoke():
    state = {"title": "An LLM agent that plans and executes incident-response playbooks with SOC tools",
             "abstract": "We present an autonomous agent built on a large language model that triages alerts, "
                         "calls SIEM and EDR tools, and executes containment steps. Evaluated on 200 incidents.",
             "venue": "Example Conference on Security", "year": 2025}
    print(json.dumps(row_out("SMOKE", 2025, ask(state, api_key())), indent=1))


def selftest():
    base = {c: 0.0 for c in CRITERIA}
    p = lambda **kw: {**base, **kw}
    assert decide(p(IC3=.9, IC4=.9), 2024) == ("include", "", "")
    assert decide(p(EC2=.8, EC4=.9), 2024)[:2] == ("exclude", "EC2"), "first EC in order wins"
    assert decide(p(EC1=.69, IC3=.9, IC4=.9), 2024)[0] == "maybe", "EC between bands blocks include"
    assert decide(p(IC3=.9, IC4=.5), 2024)[0] == "maybe"
    assert decide(p(EC5=.7), 2024)[:2] == ("exclude", "EC5"), "threshold is inclusive"
    assert decide(p(IC3=.9, IC4=.9), 2019)[0] == "exclude", "IC1 year window"
    assert set(questions()) == set(CRITERIA) and all(q["type"] == "noul" for q in questions().values())
    resp = {"model": MODEL, "usage": {"input_tokens": 10},
            "answers": {c: {"type": "noul", "noul": v} for c, v in p(IC3=.95, IC4=.8).items()}}
    assert row_out("R1", 2025, resp)["decision"] == "include"
    full = [(i, f"R{i}", "t", "a", "v", 2025, "exclude") for i in range(N_ROWS)]
    gate(full)
    for bad in (full[:-1], full[:-1] + [(0, "R", "t", "a", "v", 2025, None)]):
        try:
            gate(bad)
            raise AssertionError("gate must refuse an incomplete sheet")
        except SystemExit:
            pass
    print("selftest ok")


if __name__ == "__main__":
    {"--selftest": selftest, "--smoke": smoke}.get(next(iter(sys.argv[1:]), ""), main)()
