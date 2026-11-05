# Revision 1 progress

Plan: [`gaps_mit.html`](../gaps_mit.html). Branch `revision-1`; baseline tag `submitted-2026-10-31`. AI runs: [`ai_log.csv`](ai_log.csv).

Status: **done** · **in progress** · **waiting on R** (an author decision; AI must not make it) · **blocked** (waits on an earlier task) · pending.

| Task | Status | Output | Acceptance check |
|---|---|---|---|
| T0.1 Baseline, branch, v2 workbook | done | tag `submitted-2026-10-31`; branch `revision-1`; `data/extraction/extraction_v2.xlsx` | Tag present; `paper_overleaf.zip` = `paper/` (22 files, 0 diffs); v2 SHA-256 = v1 |
| T0.2 Briefs folder and AI log | done | `review/briefs/`, `review/out/`, `review/ai_log.csv` | Log exists, T0.1 logged |
| T0.3 Re-tag Tasks.md | done (approved by R 2026-11-05) | `Tasks.md` (Revision 1 section; T4.3 and the template/`\ref` item un-ticked; References row flagged) | Rami reads and approves the change |
| T1.1 Recover open copies | done | `scripts/recover_oa.py` (Codex; self-test passes); `data/fulltext/recovered/` (24 PDFs); `data/fulltext/oa_recovery_2026-11-04.csv` | 24 recovered of 301 (8%); the PDF count equals the `ok` rows in the CSV; R0035 ✓ and R0170 ✓. 4 came by direct fetch of the CEUR/USENIX copies found in T1.10. Of the rest, 197 were publisher bot challenges or paywalls (IEEE/ACM), 28 got 403, 13 returned HTML, 11 are still rate-limited by Semantic Scholar, and 20 had no candidate. Unpaywall and CORE were skipped (no email or API key configured) |
| T1.2 Author requests | **waiting on R** (send) | `data/fulltext/author_requests.csv` (277 rows, emails to fill from the landing pages); `author_request_template.md` | Each request logged with a date |
| T1.3 Eligibility of recovered reports | **waiting on R**. agy second rating done (24/24, Gemini 3.8 Flash High fallback). Codex rating re-run 2026-11-05 (gpt-5.6-sol, medium): 24/24 done; quotes 17/24 verbatim, 23/24 all words present | `data/extraction/ft_recovered_v2.xlsx` (24 rows for your decisions); brief `review/briefs/T1.3_blind_rating.md`; AI outputs `review/out/T1.3_codex.md` and `T1.3_agy.md`. **Decide before you open them.** | Every recovered report carries your decision; κ recorded |
| T1.4 Human re-screen | **done** (R screened 476/476, 2026-11-05; results computed by `scripts/rescreen_results.py`, self-test passes → `data/screening/rescreen_kappa.md`). **AI false-exclusion rate 77/416 = 18.5% (Wilson 95% CI 15.1–22.5%)**; you vs AI route κ = 0.475; you vs Jev 0.395; Jev vs AI 0.200; decoy recall you 54/60, Jev 53/60. The 77 overturns (21 include, 56 maybe) are in `rescreen_v2_to_fulltext.csv` and go to T1.1 retrieval → T1.3. The 6 decoys you excluded (all not retrieved, none included) move to TA-excluded in T1.8. Earlier setup: | `data/screening/rescreen_v2.xlsx` (476 rows = 416 AI exclusions + 60 seeded decoys, seed 701, blind; R0697 dropped as a duplicate; dropdowns for decision and EC code); AI key in `rescreen_v2_key.csv`, **do not open until you finish**; `scripts/rescreen_prep.py` (self-test passes). **Jev audit rater** (amendment 2026-11-05): `scripts/rescreen_jev.py` runs before your screen (amendment 2026-11-05b); output `review/out/T1.4_jev.csv` is **sealed: do not open it until you finish** | Sheet: 417 = 784 screened − 367 sought (asserted). After R: κ + false-exclusion rate (Wilson CI) |
| T1.5 Recheck six exclusions | **waiting on R** (packet ready); identity check done: `scripts/identity_check.py` (Codex; the self-test covers the preprint-vs-published case), `data/fulltext/identity_check_2026-11-04.csv`. **Finding:** 54 of 90 local PDFs are preprints, 52 of them for records that carry a non-arXiv DOI, **many of them included studies** (e.g. R0028, R0276, R0451). R0057 is correctly flagged. You need a version policy (when a preprint may stand in for the published paper), and it applies to the inclusions too, not only R0057 | `data/extraction/exclusions_recheck.md`; brief `review/briefs/T1.5_identity_check.md` | All six complete papers are local. Publisher versions of R0007, R0057, R0717 and R0756 are paywalled (preprints only); R0057's only open version is the arXiv v1 submission |
| T1.6 Report families | **waiting on R** (candidates ready) | `data/extraction/report_families.md` | 5 candidate pairs. **New finding:** R0499 and R0697 are the same AAMAS 2025 paper (dedup miss, opposite TA decisions) |
| T1.7 Human-mediated rule | **waiting on R** (rule text + decisions) | `data/extraction/boundary_candidates.md` (19 of 60 included flagged, verbatim field text; R0075 note for contrast) | There is no `agent_boundary` field; the list comes from a keyword scan of `RQ3 autonomy_level` and `RQ3 hitl` |
| T1.8 Regenerate PRISMA | blocked on T1.3–T1.7 | | |
| T1.9 Retrieval-bias test | blocked on T1.8 | | |
| T1.10 Retraction hand-check | **waiting on R** (spot-check 5 rows, look at the 5 unresolved) | `data/screening/retraction_manual_2026-11-04.csv`; `scripts/retraction_manual.py` (self-test passes); `protocol_criteria.md:131` corrected | 27/27 have a row: 22 not retracted (14 scripted, 8 manual web lookup), 0 retracted, 5 unresolved (R0073, R0082, R0244, R0268, R0700) |
| T2.1 Protocol rewrite | step 1 done; **waiting on R** to reword | stale passages in `protocol_criteria.md`: `[YOU]` markers at :3 and :24; stale counts at :90–91 ("61 included"), :99, :110 ("59 rows… verification still pending"), :115 ("61 included"). The amendments are appended after T1.8 | grep finds no `[YOU]` and no stale counts |
| T2.2 Citation search reproducible | done (Appendix A); the Section 3 text waits for your Phase 5 rewrite | `paper/sections/appendix-search-strings.tex` (seeds, depth, filters, date, Scopus 473+42 recipe, dedup rule); rerun `data/raw/*_2026-11-04.csv` | The rerun returns all 221 originals plus 4 newer forward citations (225). Note: OpenAlex now types some proceedings as `conference-paper`, which `snowball.py` filters out as not peer-reviewed. Fix the filter before any future rerun |
| T2.3 | blocked on T3.5 | | |
| T3.1–T3.5 | pending | | |
| T4.1–T4.3 | pending | | |
| T5.1–T5.7 | pending | | |
| T6.1 BibTeX | partly done (GAP-23): R0730's author field is fixed from the paper byline and the QA table regenerated. The verifier pass waits until the reference list is final | | |
| T6.2–T6.4 | pending | | |
| T7.1–T7.2 | pending | | |

Notes on method changes from the plan:
- Python runs as `py -3 -P` rather than `py -3 -I`: `-I` disables user site-packages, where `openpyxl` is installed. `-P` still keeps the current directory off `sys.path`.
