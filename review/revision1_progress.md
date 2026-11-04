# Revision 1 progress

Plan: [`gaps_mit.html`](../gaps_mit.html). Branch `revision-1`; baseline tag `submitted-2026-10-31`. AI runs: [`ai_log.csv`](ai_log.csv).

Status: **done** · **in progress** · **waiting on R** (an author decision; AI must not make it) · **blocked** (waits on an earlier task) · pending.

| Task | Status | Output | Acceptance check |
|---|---|---|---|
| T0.1 Baseline, branch, v2 workbook | done | tag `submitted-2026-10-31`; branch `revision-1`; `data/extraction/extraction_v2.xlsx` | Tag present; `paper_overleaf.zip` = `paper/` (22 files, 0 diffs); v2 SHA-256 = v1 |
| T0.2 Briefs folder and AI log | done | `review/briefs/`, `review/out/`, `review/ai_log.csv` | Log exists, T0.1 logged |
| T0.3 Re-tag Tasks.md | **waiting on R** | `Tasks.md` (Revision 1 section; T4.3 and the template/`\ref` item un-ticked; References row flagged) | Rami reads and approves the change |
| T1.1 Recover open copies | pending | | |
| T1.2 Author requests | pending | | |
| T1.3 Eligibility of recovered reports | pending | | |
| T1.4 Human re-screen | pending | | |
| T1.5 Recheck six exclusions | pending | | |
| T1.6 Report families | pending | | |
| T1.7 Human-mediated rule | pending | | |
| T1.8 Regenerate PRISMA | pending | | |
| T1.9 Retrieval-bias test | pending | | |
| T1.10 Retraction hand-check | pending | | |
| T2.1–T2.3 | pending | | |
| T3.1–T3.5 | pending | | |
| T4.1–T4.3 | pending | | |
| T5.1–T5.7 | pending | | |
| T6.1–T6.4 | pending | | |
| T7.1–T7.2 | pending | | |

Notes on method changes from the plan:
- Python runs as `py -3 -P` rather than `py -3 -I`: `-I` disables user site-packages, where `openpyxl` is installed. `-P` still keeps the current directory off `sys.path`.
