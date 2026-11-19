# R2 consistency audit of `paper/` (T6.2 / T7.3 input)

Generated 2026-11-19 by a Claude Code subagent (claude-sonnet-5-5). Facts and locations only; no edits made to `paper/` or `data/`. All line numbers refer to files under `paper/` as of today (branch `revision-1`). Not verified by the author.

**Current data state used for comparison** (`data/prisma_counts.json`, `data/screening/record_status.csv`, regenerated `figures/prisma_flow.tex`):
database branch 976 identified, 264 duplicates, 712 screened, 327 excluded at TA, 385 sought, 337 not retrieved, 48 assessed (FT excl: EC1 x1, EC2 x2); citation branch 221 identified, 125 + 25 removed, 71 screened, 45 excluded, 26 sought, 19 not retrieved, 7 assessed (FT excl: EC5 x1). Totals: 783 screened, 411 sought, 356 not retrieved (86.6%), 55 assessed, 4 FT exclusions, **51 reports = 50 studies included** (record_status.csv: included 51, excluded_ft 4, excluded_ta 372, not_retrieved 356, 1 duplicate; `prisma_counts.json` `included_studies` = 50).

## 0. Headline findings (read first)

1. **The four defects named in M8 are not present in `paper/` source.** Git history shows they existed only in the 2026-10-31 draft and were fixed on 2026-11-01:
   - "four EC2" and the caption note "Page numbers should be refreshed from the final rendered PDF" were added in `eb352d9` (2026-10-31) and removed in `db4d774` (2026-11-01 12:51). Current `appendix-prisma-checklist.tex:3,29` reads "PRISMA 2020 checklist mapping." and "five EC2; one EC5".
   - "Complete-paper verification and author confirmation remain in progress" was replaced in `db4d774` by "Two-AI complete-paper verification is complete; individual author confirmation remains in progress" (`data-availability.tex:2`).
   - The extraction-pilot limitation was never deleted. `git log -p --follow paper/sections/threats-to-validity.tex` shows it was **added** in `f7cea31` (2026-11-01 15:26) and is in the tag `submitted-2026-10-31` (tag commit 640d647) at `threats-to-validity.tex:16`. It is also in `SLR_Submission_Ramy_Kamel_FINAL.pdf` (text line 598) but not in `SLR_Submission_Ramy_Kamel.pdf` (12:29).
   - So the PDF the professor reviewed ("3076137154 - Rami Elsayed.pdf") matches none of the local final artifacts. The two PDFs and the Moodle zip all have "five EC2" and no caption note. His "previous vs revised" comparison cannot be reproduced from this repository. **R should check which file Moodle actually holds** before the response letter says "fixed" or "not reproducible".
2. **The EC2 count question is now superseded.** The regenerated flow has EC1 = 1, EC2 = 2, EC5 = 1 (four FT exclusions in total). Both "four EC2" and "five EC2" are wrong for the revised corpus. Appendix B item 16b must be regenerated from `prisma_counts.json`.
3. **The regenerated PRISMA figure labels the final box "Studies included in review (n = 51)"** (`figures/prisma_flow.tex`, line `\node[box] (included)`), but 51 is reports. Studies = 50 (`included_studies`). Needs a reports/studies note. This is a new inconsistency, not one the professor flagged.
4. **`paper/figures/prisma_flow.tex` is stale** (976/263/713/364/349/289/60 etc.) and `paper/tables/coded_counts.tex` is not `\input` anywhere (orphan; still says 60 studies, 49 empirical, etc.).
5. **Review internal slip:** the review gives 52/100 in section 4 and 53/100 in section 8.1.
6. The reference [60] entry (`R0025_2025`, `included_studies.bib:111`, journal Hunan University) also has name-order problems ("Akter Rokaya, Md Al Samiul Amin Rishat, Singh Sudhanshu, Abhishank Singh") and an empty author slot in the key. Not in the review, but the same kind of defect as m10.

---

## M1 / E2: non-retrieval (82%, 301 of 367) stale

| # | Location | Verbatim (short) | Conflicts with |
|---|---|---|---|
| 1 | `main.tex:44` (abstract) | "Of 367 reports sought, 301 were not retrieved; 66 were assessed and 60 included." | 411 sought, 356 not retrieved, 55 assessed, 51 reports / 50 studies |
| 2 | `03-methodology.tex:25` | "The database branch sought 349 reports and the citation-search branch sought 18 ... 301 of 367 ... 289 from databases and 12 from citation searching. Sixty-six reports were assessed, comprising 60 database reports and six citation-search reports. Six were excluded ... five ... one ... 60 studies, comprising 56 database studies and four citation-search studies." | 385 + 26 = 411 sought; 337 + 19 = 356 not retrieved; 48 + 7 = 55 assessed; 4 FT exclusions (EC1 1, EC2 2, EC5 1); 51 reports |
| 3 | `03-methodology.tex:27` | "final 66-report assessment count ... excluded one single-pass classifier under EC2, producing the final 60-study corpus" | 55 assessed; 51 reports = 50 studies. R0075 history is now part of the EC/exclusion tally (check against record_status.csv `excluded_ft`) |
| 4 | `03-methodology.tex:37` (\Description) | "784 records were screened, 367 reports were sought, 66 reports were assessed, and 60 studies were included." | 783 / 411 / 55 / 50 studies |
| 5 | `threats-to-validity.tex:4` | "301 of 367 sought reports, approximately 82.0\%, were not assessed ... The included 60 studies" | 356 of 411 = 86.6%; 50 studies |
| 6 | `08-conclusion.tex:1` | "The recorded search and selection process includes 60 studies" | 50 studies |
| 7 | `figures/prisma_flow.tex` (root) lines for `included` | "Studies included in review (n = 51)" | 50 studies (51 reports); see headline 3 |
| 8 | `paper/figures/prisma_flow.tex` (old) | n = 976 / 263 / 713 / 364 / 349 / 289 / 60; cit 221/125/25/71/53/18/12/6; included 60 | regenerated root `figures/prisma_flow.tex`: 264 / 712 / 327 / 385 / 337 / 48; cit 45/26/19/7; included 51. Differs on 14 numbers |
| 9 | `03-methodology.tex:17` | "976 identified records and 263 duplicates, leaving 713 ... 784 unique records entered title/abstract screening" | 264 duplicates, 712, 783 (R0697 removed as a duplicate of R0499 per the 2026-11-05 author decision; record_status.csv `duplicate` = 1) |
| 10 | `03-methodology.tex:21` | "Across 784 records, three-category agreement was 0.875 ... 745 records" | denominators were computed on 784; one record is now a recorded duplicate. Decide whether to restate or to footnote |
| 11 | `03-methodology.tex:23` | "28 decisions to the author, 657 to AI agreement, and 99 to Codex adjudication" (= 784) | T1.4 / T1.4b re-screens by R changed the decision attribution (476 + 306 author decisions per `ai_log.csv` 2026-11-05/06). Section 3.3 text no longer describes the final screening record |
| 12 | `03-methodology.tex:15` | "125 were removed ... 25 duplicated ... leaving 71" | consistent with current flow (125, 25, 71): no change needed |

Also see `appendix-search-strings.tex:8` ("96 (221 retrieved)"): unchanged and consistent with 221 identified, but the 96/221 wording should be checked against the flow caption when it is regenerated.

## M2 / E5: corpus-level numbers still say 60 studies

| # | Location | Verbatim (short) | Conflicts with |
|---|---|---|---|
| 1 | `03-methodology.tex:49` | "all 420 final-code cells were populated" (60 x 7) | 51 reports x 7 = 357 or 50 studies x 7 = 350 |
| 2 | `main.tex:44` | "420 categorical-code decisions" | same |
| 3 | `appendix-qa-scores.tex:2` | "Quality-assessment scores for the 60 included studies." | 50 studies / 51 reports; table body also needs regeneration (T6.1, `scripts`) |
| 4 | `tables/coded_counts.tex:3,18,32,51,66,81,95` | "among the 60 included studies" (49 empirical, 8 review, 2 conceptual, 1 benchmark; defensive 34 ...) | not `\input` in any file (orphan). Counts must be regenerated from confirmed codes (T4.2/T5.3) |
| 5 | `ai-use-statement.tex:41` | "All 61 provisional inclusions were reviewed; ... leaving 60 QA records and 420 final-code cells." | 51 / 50 |
| 6 | `ai-use-statement.tex:45` | "The 59 remaining gap notes and all 60 annotated-bibliography entries" | 50/51 |
| 7 | `04-taxonomy.tex:10,15` | "Category counts are omitted until author verification is complete"; "paper-to-cell mapping and all frequency statements remain provisional" | review M2/M4: no study mapping. Fig. caption itself is the item the reviewer cites (Fig. 2) |
| 8 | `05-analysis.tex:1` | "bounded to studies ... two-reviewer verification workflow ... still-provisional corpus frequencies" | M2 (about 10 of 60 studies discussed); also `06-datasets-benchmarks-evaluation.tex:25` ("corpus-wide availability percentages remain provisional") |

## M3 / E3: human involvement statements

| # | Location | Verbatim (short) | Note |
|---|---|---|---|
| 1 | `03-methodology.tex:23` | "These are not two-human-reviewer decisions." | describes the 2026-10-30 state; ai_log shows 476 + 306 author re-screen decisions since. Section 3.3 does not mention the re-screen, amendments of 2026-11-05/06/12 or the published-version rule |
| 2 | `03-methodology.tex:27` | "first 7000 and last 2000 characters ... kappa = 0.220" | historic; still true as history, but the 55 assessed reports now have complete-paper text, so this needs a "superseded by" sentence |
| 3 | `03-methodology.tex:45,49` | "AI-prefilled"; "Individual author confirmation ... remain incomplete" | state at T3.3 start: 51 evidence packs exist, no confirmations yet |
| 4 | `threats-to-validity.tex:7,9` | "Most title/abstract decisions were AI-made"; "AI cross-review does not replace individual author confirmation" | same |
| 5 | `08-conclusion.tex:5` | "incomplete human confirmation of AI-reviewed extraction and coding" | same |
| 6 | `main.tex:44` | "individual human confirmation and author-only annotations remain incomplete" | same |

## M4: autonomy and oversight scale

| # | Location | Verbatim (short) |
|---|---|---|
| 1 | `02-background.tex:7` | "Autonomy and oversight remain descriptive fields because a categorical scale has not yet been finalized." |
| 2 | `04-taxonomy.tex:5` | "The overlay is intentionally left uncategorised in Figure ... until the author defines its levels" |
| 3 | `figures/taxonomy.tex:20` | "Author-defined overlay levels and study mappings pending verification" |
| 4 | `threats-to-validity.tex:12` | "autonomy and human oversight remain descriptive until their categorical levels are finalized" |
| 5 | `main.tex:44` | "author-confirmed taxonomy ... with autonomy and human oversight as cross-cutting attributes" (taxonomy is called "author-confirmed" but the overlay is empty; the review calls this "declared author-confirmed but unpopulated") |

## M5 / E6: AI-drafted content and disclosure

| # | Location | Verbatim (short) | Note |
|---|---|---|---|
| 1 | `ai-use-statement.tex:1` | "AI drafted portions of the comparative interpretation, critique, research agenda, and synthesis ... remain subject to the author's line-by-line validation and should not be represented as unaided author work." | quoted by the reviewer |
| 2 | `ai-use-statement.tex:36,38,39` | "time-constrained finalization request"; "two-hour finalization window"; "urgent finalization request" | rows that describe AI drafting of background, methodology, evaluation, threats, data availability, conclusion, abstract, analysis, open problems |
| 3 | `ai-use-statement.tex:45` | "These limitations must remain visible unless completed before submission." | |
| 4 | `ai-use-statement.tex:16-41` (27 rows) | run-level log inside the paper | reviewer wants this in supplementary material (R5/m15) |
| 5 | `main.tex:34-35`, `01-introduction.tex:5,12-13`, `04-taxonomy.tex:1-2` | author-written-framing comments refer to `M1_Working.md` and dates | TeX comments only; check they are not rendered |

### Non-standard tool names (professor: "exact product names and versions must be given")

Names as printed in `paper/` versus the exact strings in `review/ai_log.csv`:

| Printed in paper | Count / lines | `ai_log.csv` has |
|---|---|---|
| "GPT-6.1 Sol (xhigh)" | about 18 occurrences in `ai-use-statement.tex:24-41`; "Sol" alone at `03-methodology.tex:27` | tool "Codex CLI" / "Codex CLI (relay)", model `gpt-6.1-sol`, effort xhigh (also `ultra` on 2026-11-04). **The same log also has `gpt-5.6-sol` (medium, 2026-11-05)**: the log disagrees with itself on the model number |
| "Gemini 3.8 Flash High" | 12 in `ai-use-statement.tex:25-41` | tool "agy CLI", model `gemini-3.8-flash-high` (effort high). The log also records agy running `claude-opus-4-6-thinking` (max) on 2026-11-11 |
| "agy" / "Agy" / "Google Antigravity CLI (agy; Gemini)" | `ai-use-statement.tex:20,24-41`; `03-methodology.tex:21,27` ("Codex and agy", "Sol and Agy") | tool `agy CLI` |
| "Claude Opus Thinking" | `ai-use-statement.tex:25` | `claude-opus-4-6-thinking` (agy), `claude-opus-5-5`, `claude-fable-5-2` (Claude Code), `claude-haiku-5-5`, `claude-sonnet-5-5` (subagents) |
| "Claude Code / Claude chat" | `ai-use-statement.tex:16` | no version given in the paper; log has model ids |
| "OpenAI Codex CLI" | `ai-use-statement.tex:19` | no version in paper |
| (not in the paper at all) | | "TypeSafe Jev (API)", `jev-1.14.0` (2026-11-05, T1.4 audit rater); Claude Code subagents from 2026-11-04 to 2026-11-13. These Phase 1 tools are missing from the disclosure table |

Surprising: the log's model strings (`gpt-6.1-sol`, `gemini-3.8-flash-high`) are the same non-standard labels the professor objected to, so replacing them needs product names and versions from the tools' own about/version output, not from the log.

## M6 / E7: title and abstract

| # | Location | Verbatim (short) | Note |
|---|---|---|---|
| 1 | `main.tex:35` | "...From Intrusion Detection to Autonomous Incident Response---A Systematic Literature Review" | reviewer asks for a retitle |
| 2 | `main.tex:34` | "% Title selected by the author on 2026-10-29 and recorded in M1_Working.md." | comment only; relevant to the response letter (author-chosen title) |
| 3 | `main.tex:44` | abstract has no per-RQ result; ends on "priorities for stronger evaluation" | reports process counts that are stale (see M1) |

## M7: primary versus secondary studies

| # | Location | Verbatim (short) |
|---|---|---|
| 1 | `03-methodology.tex:5` | "Surveys and conceptual frameworks were eligible" |
| 2 | `threats-to-validity.tex:14` | "avoiding double counting of reviewed experiments" |
| 3 | `tables/coded_counts.tex:8-11` | study_type counts: empirical 49, review 8, conceptual 2, benchmark 1 (60); not split from corpus counts |
| 4 | `appendix-qa-scores.tex` | secondary studies carry QA scores in the same table (reviewer cites [3], [24], [27], [54], [77]) |

## M8 / E1 (the four named items plus what is actually in the source today)

| Item | In `paper/` today | History |
|---|---|---|
| EC2 four vs five | `appendix-prisma-checklist.tex:29` "five EC2; one EC5"; `03-methodology.tex:25` "five for non-agentic use ... one for an ineligible publication type"; old `paper/figures/prisma_flow.tex` EC2 3 + 2 | "four EC2" added in `eb352d9`, fixed in `db4d774`. **After the T1.8 regeneration the correct values are EC1 1, EC2 2, EC5 1**, so text, Appendix B and Fig. 1 all need regenerating from `prisma_counts.json` |
| Verification status contradiction | `main.tex:44` and `03-methodology.tex:49` "two-AI ... completed ... individual human confirmation ... incomplete"; `data-availability.tex:2` "Two-AI complete-paper verification is complete; individual author confirmation remains in progress" (consistent) | contradiction existed in `edf5658`..`eb352d9`, removed in `db4d774` |
| Table 4 caption note | `appendix-prisma-checklist.tex:3` clean | added `eb352d9`, removed `db4d774`. Reviewer calls it "Table 4" (the PRISMA checklist table; 4th table in his numbering) |
| Extraction-pilot limitation | `threats-to-validity.tex:16` present ("A formal three-to-five-study extraction pilot was not completed ...") | added `f7cea31` (2026-11-01), present in tag `submitted-2026-10-31` and in `SLR_Submission_Ramy_Kamel_FINAL.pdf`; absent from `SLR_Submission_Ramy_Kamel.pdf`. Never deleted. `review/adjudication.md:125`, `agy_review.md:52` and `codex_review.md:46` record it as GAP-19 |

Other places that restate verification status and must be reconciled in one pass: `main.tex:44`, `03-methodology.tex:27,49`, `threats-to-validity.tex:9,19`, `08-conclusion.tex:5`, `data-availability.tex:2`, `ai-use-statement.tex:41,45`, `appendix-prisma-checklist.tex:30,32,33` (status "Partial verification", "Verified subset", "Provisional").

Other stale items in the same checklist (`appendix-prisma-checklist.tex`): line 15 "Certainty assessment ... Not performed" and 35 (R4), line 40 "Not registered", lines 43-44 (m11).

## m1: uncited claim

`01-introduction.tex:10`: "...early benchmarks are saturating while regulators and SOC teams already act on their numbers." No `\cite` in the sentence or in the paragraph.

## m2: no prior-review comparison table

`02-background.tex:3` cites `S1_Xu_2025, S8_Hasanov_2024, S2_Habibzadeh_2026, S3_Srinivas_2025, S5_Xu_2026, S9_He_2025, S6_Chen_2024, S7_Kheddar_2025` in prose only. No comparison table; `01-introduction.tex:2` template comment still says "optionally a table comparing prior surveys".

## m3 / m4: search

- 2020 start: `03-methodology.tex:5` "published during 2020--2026" and `appendix-search-strings.tex:2` give no reason. No SOC/vulnerability/exploit/CTF sensitivity test anywhere.
- Seeds: `03-methodology.tex:15` "five selected seed papers" and `appendix-search-strings.tex:8,11` say how, not why; `threats-to-validity.tex:2` "may also favour established or highly cited research".

## m5: TA exclusions by criterion

`03-methodology.tex:23,25` and the figure give 364 and 53 (now 327 and 45) with no per-criterion breakdown.

## m6: taxonomy definitions

`figures/taxonomy.tex:10-19` labels only; `04-taxonomy.tex:3` lists labels. No definitions or coding rules (the codebook exists per `03-methodology.tex:47` but is not in the paper).

## m7: Table 1-2 layout

`05-analysis.tex:28` (`tab:comparison-1`) and `:45` (`tab:comparison-2`) via the `\comparisontable` macro (`main.tex:19-30`, `tabular` without width control). Needs a rendered-PDF check; not verifiable from source.

## m8: artifact availability

`06-datasets-benchmarks-evaluation.tex:25` "corpus-wide availability percentages remain provisional". `tables/coded_counts.tex:81-105` has code/data availability counts, but the table is orphaned and counts 60 studies.

## m9: included-study marking

`main.tex:83` `\bibliography{refs,included_studies,background_refs,selected_refs}` (four .bib files, no asterisk or separate list; `refs.bib` is 135 bytes, a stub). Output is one merged list.

## m10: reference [61]

- Rendered PDFs (`SLR_Submission_Ramy_Kamel*.pdf`, `[61]`): "Dhananjai Sharma Shria Verma. 2024. Automated Penetration Testing using Large Language Models. IJSR ..."
- Source fixed: `included_studies.bib:1`, key `R0730_Sharma_Shria_Verma_2024`: `author={Sharma, Dhananjai and Verma, Shria}` (GAP-23, commit `f1f0a19`, ai_log 2026-11-04). The same fix is in `data/extraction/included_studies.bib`. The BibTeX key still carries "Sharma_Shria_Verma"; harmless, but any `\cite` text is unaffected.
- Not yet verified by compiling: whether the new PDF prints "Dhananjai Sharma and Shria Verma" (Crossref itself carries the malformed name per the ai_log).
- Similar defect: `[60]` / `R0025_2025` (`included_studies.bib:111`) with `author={Akter Rokaya and Md Al Samiul Amin Rishat and Singh Sudhanshu and Abhishank Singh and Bian Naizheng}`.

## m11: funding and competing interests

`appendix-prisma-checklist.tex:43-44` items 25-26: "No support declaration appears in the current manuscript" / "No competing-interest declaration ..."; `main.tex` has no acknowledgements or funding block.

## m12: double-blind repository link

`data-availability.tex:1`: `\url{https://github.com/RAKamel/SLR}`. The GitHub owner handle (RAKamel) reveals the author. Also `data-availability.tex:1` names paths that changed in Revision 1: `data/extraction/extraction.xlsx` (now `extraction_v2.xlsx`, per `review/ai_log.csv`); `data/screening/corpus.xlsx`.

## m13: author name

| Where | Name |
|---|---|
| `main.tex:37` `\author{...}` | "Rami Ahmed Kamel" |
| PDFs' running head and author address | "RAMI AHMED KAMEL" / "Rami Ahmed Kamel" |
| `SLR_Submission_Ramy_Kamel*.pdf`, `SLR_Moodle_Submission_Ramy_Kamel.zip` filenames | "Ramy_Kamel" (spelling "Ramy") |
| Professor's file label | "3076137154 - Rami Elsayed.pdf"; review file `SLR_Review_Rami_Elsayed.docx` |
| `data-availability.tex:1` | GitHub handle "RAKamel" |
| git user | "RAKamel" |

"Rami Elsayed" does not occur anywhere in `paper/`. Three spellings of the given name/surname are in circulation (Rami Ahmed Kamel / Ramy Kamel / Rami Elsayed); plan section 7 item 5 is still open.

## m14: caption note

`appendix-prisma-checklist.tex:3` is already clean (see M8). Nothing to delete in source.

## m15 / R5: repeated procedural caveats outside Section 9

Provisional/verification caveats appear in: `main.tex:44`; `02-background.tex:7`; `04-taxonomy.tex:2,5,10,15`; `05-analysis.tex:1`; `06-datasets-benchmarks-evaluation.tex:25`; `08-conclusion.tex:5`; `figures/taxonomy.tex:20`; `data-availability.tex:2`; `ai-use-statement.tex:45`; `appendix-prisma-checklist.tex:30-33`. Section 9 (`threats-to-validity.tex`) is the intended home.

## R-items (section 7 recommendations)

- R3 / E5 related: QA scores are not used in the synthesis (`03-methodology.tex:43` "no quality-based exclusion threshold").
- R4: `appendix-prisma-checklist.tex:27,35` items 15 and 22 "Not performed".
- R5: appendices (A search strings, B checklist, C QA table, D data availability, E AI table) are inside `main.tex:85-100`.

## Housekeeping observed

- `paper/figures/prisma_flow.tex` header says it is GENERATED by `scripts/prisma.py` and copied by `scripts/make_overleaf_zip.ps1`; the root `figures/prisma_flow.tex` is the regenerated one and has not been copied (SHA-256 prefixes: root 21AAFDB2, paper 0F21AB39).
- `paper_overleaf.zip` and the Moodle zip are dated 2026-11-01 and contain the old figure.
- `data/prisma_counts.json` retains `_status_2026-11-01` text ("66 assessed, 6 excluded (5 EC2 and 1 EC5), 60 included") next to the new numbers, which is correct as history but could be copied by mistake.
