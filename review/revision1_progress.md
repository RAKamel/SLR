# Revision 1 progress

Plan: [`gaps_mit.html`](../gaps_mit.html). Branch `revision-1`; baseline tag `submitted-2026-10-31`. AI runs: [`ai_log.csv`](ai_log.csv).

Status: **done** · **in progress** · **waiting on R** (an author decision; AI must not make it) · **blocked** (waits on an earlier task) · pending.

| Task | Status | Output | Acceptance check |
|---|---|---|---|
| T0.1 Baseline, branch, v2 workbook | done | tag `submitted-2026-10-31`; branch `revision-1`; `data/extraction/extraction_v2.xlsx` | Tag present; `paper_overleaf.zip` = `paper/` (22 files, 0 diffs); v2 SHA-256 = v1 |
| T0.2 Briefs folder and AI log | done | `review/briefs/`, `review/out/`, `review/ai_log.csv` | Log exists, T0.1 logged |
| T0.3 Re-tag Tasks.md | **waiting on R** | `Tasks.md` (Revision 1 section; T4.3 and the template/`\ref` item un-ticked; References row flagged) | Rami reads and approves the change |
| T1.1 Recover open copies | in progress (Codex writing `scripts/recover_oa.py`, brief `review/briefs/T1.1_recover_oa.md`) | | |
| T1.2 Author requests | blocked on T1.1 | | |
| T1.3 Eligibility of recovered reports | blocked on T1.1, then **R** | | |
| T1.4 Human re-screen | **waiting on R** (sheet ready) | `data/screening/rescreen_v2.xlsx` (417 rows, seed 701, blind; dropdowns for decision and EC code); AI key in `rescreen_v2_key.csv`, **do not open until you finish**; `scripts/rescreen_prep.py` (self-test passes) | Sheet: 417 = 784 screened − 367 sought (asserted). After R: κ + false-exclusion rate (Wilson CI) |
| T1.5 Recheck six exclusions | **waiting on R** (packet ready); identity-check script queued for Codex | `data/extraction/exclusions_recheck.md`; brief `review/briefs/T1.5_identity_check.md` | All six complete papers are local. Publisher versions of R0007, R0057, R0717 and R0756 are paywalled (preprints only); R0057's only open version is the arXiv v1 submission |
| T1.6 Report families | **waiting on R** (candidates ready) | `data/extraction/report_families.md` | 5 candidate pairs. **New finding:** R0499 and R0697 are the same AAMAS 2025 paper (dedup miss, opposite TA decisions) |
| T1.7 Human-mediated rule | **waiting on R** (rule text + decisions) | `data/extraction/boundary_candidates.md` (19 of 60 included flagged, verbatim field text; R0075 note for contrast) | There is no `agent_boundary` field; the list comes from a keyword scan of `RQ3 autonomy_level` and `RQ3 hitl` |
| T1.8 Regenerate PRISMA | blocked on T1.3–T1.7 | | |
| T1.9 Retrieval-bias test | blocked on T1.8 | | |
| T1.10 Retraction hand-check | **waiting on R** (spot-check 5 rows, look at the 5 unresolved) | `data/screening/retraction_manual_2026-11-04.csv`; `scripts/retraction_manual.py` (self-test passes); `protocol_criteria.md:131` corrected | 27/27 have a row: 22 not retracted (14 scripted, 8 manual web lookup), 0 retracted, 5 unresolved (R0073, R0082, R0244, R0268, R0700) |
| T2.1 Protocol rewrite | step 1 done; **waiting on R** to reword | stale passages in `protocol_criteria.md`: `[YOU]` markers at :3 and :24; stale counts at :90–91 ("61 included"), :99, :110 ("59 rows… verification still pending"), :115 ("61 included"). The amendments are appended after T1.8 | grep finds no `[YOU]` and no stale counts |
| T2.2–T2.3 | pending | | |
| T3.1–T3.5 | pending | | |
| T4.1–T4.3 | pending | | |
| T5.1–T5.7 | pending | | |
| T6.1–T6.4 | pending | | |
| T7.1–T7.2 | pending | | |

Notes on method changes from the plan:
- Python runs as `py -3 -P` rather than `py -3 -I`: `-I` disables user site-packages, where `openpyxl` is installed. `-P` still keeps the current directory off `sys.path`.
