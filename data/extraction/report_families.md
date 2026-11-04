# T1.6 report families: candidates for author confirmation

Status: **waiting on R**. AI produced this candidate list (Claude Code, 2026-11-04) by pairwise title similarity (difflib on the pre-colon title stem) and author-surname overlap over all 784 screened records, keeping pairs with at least one included record. Rami confirms or rejects each row; only confirmed families get a shared `study_id`.

A **report family** = several reports of one study (same system/experiment). An extension paper that runs new experiments on a new system is a separate study.

| # | Reports | Evidence | Current state | Suggested? | R decision |
|---|---|---|---|---|---|
| 1 | R0276 (TOSEM 2026, "Can LLMs Hack Enterprise Networks? Autonomous Assumed Breach…") + R0712 (TOSEM 2026, "…— RCR Report") | Same authors (Happe, Cito), same title stem, same journal; R0712 is the Replicated Computational Results companion | Both included and coded separately (QA 4.0 and 3.5) — GAP-07 | family (R0276 primary) | |
| 2 | R0499 + R0697 ("Personality-Driven Decision(-)Making in LLM-Based Autonomous Agents", AAMAS 2025) | Same authors (Newsham, Prince), same title, same venue; neither has a DOI | **Undetected duplicate**: R0499 TA = include, R0697 TA = exclude EC4. This is a de-duplication miss, not a family: one record should be removed as a duplicate and the PRISMA "duplicates removed" count corrected in T1.8 | duplicate | **2026-11-05 R: same paper; keep R0499, remove R0697 as a duplicate** (PRISMA duplicates +1 in T1.8) |
| 3 | R0028 (AutoBnB-RAG, ICDMW 2025) + R0169 (AutoBnB, ISDFS 2025) | Same first author (Liu Z.); R0028 extends the R0169 system with retrieval | R0028 included; R0169 TA include, not retrieved (EC6) | probably separate studies (new experiments); R decides | |
| 4 | R0223 (RulePilot, ICSE 2026) + R0255 (ARuleCon, WWW 2026) | Six shared authors | R0223 included; R0255 TA include, EC6 | separate systems; R decides | |
| 5 | R0097 (LLMs as Hackers, EMSE 2026) + R0276/R0712 | Shared authors (Happe, Cito) | All included | different studies (privilege escalation vs. enterprise network); R decides | |

Pairs flagged by the heuristic but with different systems and no shared authors were dropped (for example R0347/R0538, which share only the "SoK:" prefix).

After confirmation, Codex adds `study_id` to `extraction_v2.xlsx` (T1.6 step 1) and `prisma.py` reports both reports and studies (T1.8).
