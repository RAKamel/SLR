# DAI 701 SLR Project Workbook — Revision 2 Paste Guide (2026-12-06)

Use this guide to update `DAI701_SLR_Project_Workbook_v1.docx` directly in Microsoft Word (the `.docx` file was intentionally left untouched per instructions).

## §3.1 Corpus Summary (Frozen Revision 2 Counts)
- **Records identified:** 1,197 total — 976 database records (Scopus 515, IEEE Xplore 424, ACM DL 37) + 221 citation-searching records.
- **Removed before screening:** 414 total — 264 database duplicates + 125 citation automation exclusions + 25 citation duplicates.
- **Unique records screened (title/abstract):** 783 total (712 database + 71 citation searching).
- **Excluded at title/abstract:** 372 total (327 database + 45 citation searching).
- **Reports sought for retrieval:** 411 total (385 database + 26 citation searching).
- **Reports not retrieved:** 244 total (236 database + 8 citation searching; 59.4% of sought).
- **Reports assessed in full text:** 167 total (149 database + 18 citation searching).
- **Excluded at full text:** 37 total (30 database + 7 citation searching).
- **Included:** **130 reports = 129 studies** (119 database + 11 citation searching; `R0712` is a companion RCR report of `R0276`).
- **Publication window (included):** 2023 (1), 2024 (5), 2025 (47), 2026 (77).
- **Primary vs. secondary split:** 109 primary studies (83.8%) + 21 secondary reviews (16.2%).
- **Study type:** 94 empirical (72.3%), 21 review (16.2%), 8 conceptual (6.2%), 7 benchmark (5.4%).
- **Orientation:** 66 defensive (50.8%), 48 dual (36.9%), 16 offensive (12.3%).
- **Architecture:** 60 multi-agent (46.2%), 39 single-agent (30.0%), 17 mixed (13.1%), 14 not applicable (10.8%).
- **Adaptation (multi-label):** 128 prompting (98.5%), 83 RAG (63.8%), 33 fine-tuning (25.4%), 15 RL (11.5%).
- **Autonomy level:** L4: 41 (31.5%), L1: 30 (23.1%), L2: 19 (14.6%), L3: 19 (14.6%), not determinable: 21 (16.2%).
- **Artifact availability:** Code URL: 46/130 (35.4%); Data URL: 46/130 (35.4%), Data (no URL): 44/130 (33.8%). Among primary studies (n = 109): both code URL and data = 42, code only = 0, data only = 40, neither = 27.
- **Quality assessment:** QA ≥ 3: 112/130 (86.2%).
- **Second coder reliability:** Ebraheem Fawzy, 20% random sample (n = 25, seed 701), 259/300 (86%) exact match pre-reconciliation; 41 disagreements reconciled (33 codes changed).

## §4.4 PRISMA-2020 Flow Numbers (Reconciled Identities)
| Stage | Database Branch | Citation Searching | Total | Identity Check |
|---|---:|---:|---:|---|
| Identified | 976 | 221 | 1,197 | 515 + 424 + 37 + 221 |
| Removed before screening | 264 | 150 (125 auto + 25 dup) | 414 | — |
| Screened (title/abstract) | 712 | 71 | 783 | 1,197 − 414 = 783 |
| Excluded at title/abstract | 327 | 45 | 372 | — |
| Sought for retrieval | 385 | 26 | 411 | 783 − 372 = 411 |
| Not retrieved | 236 | 8 | 244 (59.4%) | — |
| Assessed in full text | 149 | 18 | 167 | 411 − 244 = 167 |
| Excluded at full text | 30 | 7 | 37 | — |
| **Included** | **119** | **11** | **130 reports (129 studies)** | 167 − 37 = 130 |

## §4.5 Reasons for Full-Text Exclusion (n = 37)
| Criterion | Database Branch | Citation Searching | Total |
|---|---:|---:|---:|
| EC1 (No LLM / foundation model) | 2 | 1 | 3 |
| EC2 (LLM used only as classifier / text generator, non-agentic) | 17 | 4 | 21 |
| EC4 (Not a cybersecurity-operations task) | 11 | 1 | 12 |
| EC5 (Ineligible publication type or non-English) | 0 | 1 | 1 |
| **Total Excluded at Full Text** | **30** | **7** | **37** |

## Use of AI Tools Table (Compiled from `ai_log.csv`, n = 54 logged runs)
| Date | Tool (Model) | Task & Role | Author Verified |
|---|---|---|---|
| 2026-11-04 | Claude Code (claude-opus-5-5) | T0.1: Tagged baseline 640d647, created branch, verified paper_overleaf.zip == paper/ (22 files, 0 diffs), copied ext | N |
| 2026-11-04 | Claude Code (claude-opus-5-5) | T0.2: Created briefs/out folders and this log | N |
| 2026-11-04 | Claude Code (claude-opus-5-5) | T0.3: Added Revision 1 section; un-ticked Tasks.md:448 and :553; flagged :14 retraction claim | N |
| 2026-11-04 | Claude Code (claude-opus-5-5) | T1.4: Built blind 417-row re-screen sheet (seed 701); AI decisions in separate key file. No screening decisions made | N |
| 2026-11-04 | Codex CLI (relay) (gpt-6.1-sol) | T1.1: Wrote OA recovery script; Claude Code reviewed, re-ran selftest (ok) and smoke test (R0035 ok via OpenAlex; R0 | N |
| 2026-11-04 | Claude Code (claude-opus-5-5) | T1.10: Scripted OpenAlex/Crossref title match for 27 no-DOI/not-found records: 14 resolved not retracted | N |
| 2026-11-04 | Claude Code subagent (claude-haiku-5-5) | T1.10: Manual web lookup of 13 remaining: 8 not retracted, 5 unresolved. Agent reported OpenAlex returned no results  | N |
| 2026-11-04 | Claude Code (claude-opus-5-5) | T1.10: Corrected wording to state what was actually done | N |
| 2026-11-04 | Claude Code (claude-opus-5-5) | T1.5/T1.6/T1.7: Prepared author work packets (facts and candidates only; no eligibility decisions) | N |
| 2026-11-04 | Claude Code (claude-opus-5-5) | T2.2: Reran snowball.py (225 retrieved: all 221 originals + 4 new forward); added reproduction recipe to Appendix A | N |
| 2026-11-04 | Claude Code (claude-opus-5-5) | T6.1 (part): GAP-23: split malformed R0730 author field into Sharma, Dhananjai and Verma, Shria from the paper byline (Cros | N |
| 2026-11-04 | Codex CLI (relay) (gpt-6.1-sol) | T1.3: FAILED: Codex usage limit reached mid-run (resets 2026-11-10 02:37); no ratings produced. Rerun after reset | N |
| 2026-11-04 | agy CLI (gemini-3.8-flash-high) | T1.3: Blind second-rater full-text eligibility for 24 recovered reports (24/24 rows). Fallback model: Opus quota not | N |
| 2026-11-05 | Claude Code (claude-opus-5-5) | T1.4: Author chose decoys: rebuilt sheet = 416 AI exclusions + 60 seeded AI include/maybe decoys (476, seed 701); R0 | N |
| 2026-11-05 | Claude Code (claude-opus-5-5) | T0.3: Author read and approved the Tasks.md change | Y |
| 2026-11-05 | Claude Code (claude-opus-5-5) | T1.4: Prepared, not run: Jev (TypeSafe jev-1.14.0) audit-rater script and pre-registration; selftest passes; gate bl | N |
| 2026-11-05 | Claude Code (claude-opus-5-5) | T1.4: Author decision: Jev runs before the author re-screen; human-first gate removed; Jev output sealed until autho | N |
| 2026-11-05 | TypeSafe Jev (API) (jev-1.14.0) | T1.4: Audit-rater run by author (amendment 2026-11-05b): 476/476 rows, 476 unique ids, model jev-1.14.0, 603716 inpu | N |
| 2026-11-05 | Codex CLI (gpt-5.6-sol) | T1.3: Re-run of failed rating, read-only sandbox; 1st attempt stopped (no read tool; log T1.3_codex_FAILED_no_read_t | N |
| 2026-11-05 | Claude Code (claude-opus-5-5) | T1.4: computed kappa/overturn rate/Wilson CI from author's 476 decisions vs key and sealed Jev output; no decisions  | N |
| 2026-11-05 | Claude Code (claude-opus-5-5) | T1.1: open-access retrieval of the 77 T1.4 overturns: 17 recovered | N |
| 2026-11-06 | Claude Code (claude-opus-5-5) | T1.4b;T1.5a: built blind sheet of 306 remaining AI includes; recorded author decisions; listed preprint impact from identit | N |
| 2026-11-06 | Claude Code (claude-opus-5-5) | T1.5a: applied author's published-version-only rule to 39 records flagged preprint by identity_check (mechanical; old | N |
| 2026-11-07 | Claude Code subagent (Claude in Chrome) (claude-opus-5-5) | T1.5a: downloaded 12 open publisher PDFs (no challenge bypass); Claude Code verified DOI on first page and restored 1 | N |
| 2026-11-07 | Claude Code (claude-opus-5-5) | T1.5a: verified R's R0447 publisher PDF and restored it; recorded R decision that accepted manuscripts do not count | N |
| 2026-11-07 | Claude Code (claude-opus-5-5) | T1.5a: recorded R's check that R0249/R0320/R0477 are published versions | N |
| 2026-11-07 | Claude Code (claude-opus-5-5) | T1.4b: computed exclusion rate/Wilson CI/3-cat kappa from author's 306 decisions vs key; no decisions made | N |
| 2026-11-07 | Claude Code (claude-opus-5-5) | T1.3: added R0210/R0223 and 17 new recovered reports to Step 5 sheet; flagged 24 arXiv-stamped copies as not eligibl | N |
| 2026-11-11 | Codex CLI (gpt-6.1-sol) | T1.3b: Blind second rating of the 10 ready Step 5 reports not rated before (read-only staging); 10/10 rows; R0223 re- | N |
| 2026-11-11 | agy CLI (claude-opus-4-6-thinking) | T1.3b: Blind second rating, same brief; 1st attempt aborted (shell read); 2nd 10/10 rows but quota ran out during anc | N |
| 2026-11-11 | Codex CLI (gpt-6.1-sol) | T1.9;T1.5;T2.2: New retrieval-bias script (numbers only, no interpretation) + 50-record sample (seed 701); identity_check now  | N |
| 2026-11-12 | Claude Code (claude-fable-5-2) | T1.3;T1.5;T1.6;T1.7;T1.10: Asked the author each pending decision one at a time and recorded the answers; flagged factual conflicts (R073 | N |
| 2026-11-12 | Claude Code (claude-fable-5-2) | T1.8: Derived PRISMA counts from record-level data; prisma.py reconciles: 51 reports / 50 studies included | N |
| 2026-11-13 | Claude Code subagents (claude-sonnet-5-5) | T3.3: Evidence packs for the 51 included reports: verbatim quotes with page numbers per coded field, no interpretati | N |
| 2026-11-19 | Claude Code subagent (claude-sonnet-5-5) | T1.11: Discovery only (no downloads): candidate full-text versions for the 356 not_retrieved records from local files | N |
| 2026-11-19 | Claude Code subagent (claude-sonnet-5-5) | T4.1: Prior autonomy/oversight-level frameworks found and resolved by DOI/arXiv (OpenAlex) with level names read fro | N |
| 2026-11-19 | Claude Code subagent (claude-sonnet-5-5) | T6.2;T7.3: Consistency audit of paper/ against review items and current flow data; response matrix skeleton (response col | N |
| 2026-11-24 | Claude Code subagent (claude-sonnet-5-5) | T1.11: Downloaded open full-text versions (178 target records) with identity validation (%PDF, >=2 pages, title/DOI o | N |
| 2026-11-24 | Claude Code subagent (Claude in Chrome) (claude-sonnet-5-5) | T1.13: Browser download of full texts via the author's institutional access (Ajman University); 48 of 300 records sav | N |
| 2026-11-24 | Antigravity CLI (agy) (gemini-3.8-flash-high) | T1.12: Located verbatim eligibility (IC1-IC4, EC1-EC5) and field evidence quotes for 56 full-text reports; no verdict | N |
| 2026-11-24 | Claude Code subagent (claude-sonnet-5-5) | T1.12: Orchestration of agy packs and scripted quote check (whitespace/hyphenation-normalised match on the cited page | N |
| 2026-11-24 | Antigravity CLI (agy) (gemini-3.8-flash-high) | T1.12: Round 2 of T1.12: 48 reports in 31 small batches (all ok on high, no fallback). 36 reports re-run once for fai | N |
| 2026-11-24 | Claude Code subagent (claude-sonnet-5-5) | T1.12: Orchestration of round 2 and scripted quote check; built the author decision sheet for 104 full texts with emp | N |
| 2026-12-04 | OpenAI Codex CLI (relay) (gpt-6.1-sol) | T1.14: Second-rater suggestions (decision, EC, 7 codes, QA1-4, primary/secondary) for the 104 round-3 full texts, fro | N |
| 2026-12-04 | Antigravity CLI (agy) (gemini-3.8-flash-high) | T1.14: Second-rater suggestions for the same 104 reports from the evidence packs only (packs pasted, no file access); | N |
| 2026-12-04 | Claude Code (claude-opus-5-5) | T1.14: Orchestration: blind subset, rater briefs, merge of AI suggestions and Jev title/abstract scores (T1.4) next t | N |
| 2026-12-05 | Claude Code (claude-opus-5-5) | T1.14/T3.3/T3.6: Copied the author's 104 round-3 decisions into fulltext_qa unchanged; regenerated PRISMA (125 reports/124 stud | N |
| 2026-12-05 | Claude Code (claude-opus-5-5) | T3.3/T3.6/T4.2/T5.4: Counts and cross-tabs computed from the author's confirmed codes and autonomy levels; human-human kappa vs sec | N |
| 2026-12-05 | Claude Code (claude-opus-5-5) | T1.11 (round 4): Fresh open-version discovery for the 252 not-retrieved records; 8 open copies downloaded and title-checked (R0 | N |
| 2026-12-06 | Claude Code (claude-opus-5-5) | T1.11 freeze / PRISMA fix: Rediscovery found no new retrievable copies; browser route tried for ACM/TechRxiv/ScienceDirect (ScienceDirect | Y |
| 2026-12-06 | Claude Code (claude-opus-5-5) | T1.11 round-4 merge / bib / QA appendix: Merged the author's round-4 decisions (5 include, 3 exclude) without changing them; reran build_flow/prisma/re | Y |
| 2026-12-06 | Claude Code (claude-opus-5-5) | Step 7 reconciliation applied: Applied the 41 codes agreed by the author and the second coder (33 changed) without altering them; kappa kept  | Y |
| 2026-12-06 | Claude Code (claude-opus-5-5) | m2 prior-review table (factual columns): Factual columns (method, period, sources, n, scope) for reviewer refs [24][27][34][65][74][76] read from the r | Y |
| 2026-12-06 | Claude Code (claude-opus-5-5) | m9 duplicate reference: Author chose R0699_Xu_2026; removed duplicate S1_Xu_2025 entry (same DOI 10.1145/3769676) and repointed its tw | Y |
