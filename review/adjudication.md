# Final adjudication: gap review of the DAI 701 SLR manuscript

Judge: Claude Code (Opus 5.5). Adjudication date: 2026-11-03.
Inputs: Codex review (F01-F30), agy review (G01-G18), deterministic checks, the manuscript sources and PDF text, `extraction.xlsx`, the PRISMA files, protocol and disclosure, the handout, the course workbook's AI rule, the project CLAUDE.md, and Tasks.md. Tasks.md was used only to tag each gap as new or already known.
Scope: this document identifies gaps and rules on them. It drafts no taxonomy, critique, synthesis, agenda or manuscript prose, and it cites no literature from memory. No input file was modified.

Paths are relative to `C:\Users\Ramy85\AppData\Local\Temp\claude\slrreview\`. Bare `.tex` names are in `src\latex\sections\`. `fulltext_qa!`, `extraction!` and `coding_ai!` are sheets of `src\data\extraction.xlsx`. "C1" to "C8" are the eight handout rubric criteria (§9).

---

## 1 Verdict

**Readiness: NOT SUBMITTABLE as it stands.** Resolving GAP-01 moves it to **MAJOR REVISION REQUIRED**.

GAP-01 is the blocker that decides this. The critique, the comparative synthesis, Tables 1-2 and the agenda are disclosed as AI-drafted and still awaiting the author's validation. The governing course rule does not permit AI to generate that content (ruling 5a).

| Measure | Result |
|---|---|
| Rubric (handout §9), scored on the merits | **9.0 / 20** |
| Rubric, integrity-conditional | **6.25 / 20**, if the instructor withholds credit for the AI-drafted synthesis, tables and agenda |
| Handout automatic-fail trigger | **Does not apply.** It covers only undisclosed AI content or plagiarism, and this use is disclosed |
| Flagship survey bar (CSUR-type scale, -3 to +3) | **-2 (reject), confidence 4/5** |
| Confirmed gaps | **30**: 5 blockers, 9 major, 16 minor (§4) |
| Reviewer claims rejected or corrected | Listed in §6 |

**What holds up**
- The PRISMA arithmetic reconciles: 18 of 18 equations, cross-checked by the judge.
- Appendix A gives the exact database strings, run dates and per-database counts.
- The abstract has 177 words and 5 keywords, both within spec.
- Each of the four category subsections ends in a critique paragraph.
- The six-case analysis keeps four kinds of evidence apart: advice, corrected artifacts, simulated outcomes and executed actions. It does this with specific numbers.
- Limitations and AI use are disclosed in unusual detail.

**What fails**
- The intellectual contribution is AI-drafted (GAP-01).
- Section 5 synthesizes only 6 of the 60 included studies (GAP-02).
- The taxonomy maps no studies (GAP-03).
- 82% of the reports sought were never assessed (GAP-04).
- Title/abstract screening still rests on AI decisions. They were kept after the protocol's own audit threshold had triggered (GAP-05).

**Found by the review and absent from Tasks.md**
- R0057 was excluded as "not peer-reviewed", but its own record carries an IEEE TrustCom 2025 DOI.
- R0276 and R0712 are one study counted twice.
- SatGuard is included under the same agent boundary that excluded R0075.
- The two closest prior surveys are in the corpus but are not used for positioning.
- Three items that Tasks.md marks done do not hold for the submitted PDF:
  - Tasks.md:448 says the coded-count tables are in the manuscript. The source file exists, but it is not in the rendered PDF.
  - Tasks.md:553 says the tables are referenced in the text. They are not.
  - Tasks.md:14 says the malformed metadata was repaired. The repair is incomplete: the Sharma author field survived.

---

## 2 Rubric table (handout §9, 20 points)

The judge scored from verified facts. The figures are not an average of the two reviews.

| # | Criterion | Max | Codex | agy | Judge (merits) | Judge (integrity-conditional) | Judge justification (one line) |
|---|---|---:|---:|---:|---:|---:|---|
| 1 | Search & reproducibility | 2 | 1.25 | 1.5 | **1.25** | 1.25 | Exact strings, dates, counts and a reconciling flow; but the seeds are unnamed, the counts need the R0057/R0712 corrections, and reliability is weak (full-text κ 0.220). |
| 2 | Coverage & source quality | 2 | 1.5 | 1.0 | **1.0** | 1.0 | 80 references with 74/80 recent meets the floor; but the body cites only 30 unique keys, 82% of sought reports were not assessed, and Cybench and PentestGPT were missed although open copies exist. |
| 3 | Taxonomy / classification | 3 | 1.0 | 1.0 | **1.0** | 1.0 | Two author-confirmed dimensions; the figure maps no works and gives no counts, the overlay is undefined, and the section is about 0.7 pp against 3-5. |
| 4 | Critical synthesis (core) | 5 | 2.25 | 1.5 | **2.0** | 0.5 | The six-case critique explains contradictions and divergence; but it covers 10% of the corpus, runs about 2.3 pp against 6-12, shows no trends, and is AI-drafted. |
| 5 | Research gap & agenda | 3 | 1.75 | 1.5 | **1.5** | 0.5 | The directions are concrete; but they are not derived from taxonomy cells, rest on 6-7 studies, omit contrary corpus evidence, and are AI-drafted. |
| 6 | Methodological rigor | 2 | 0.75 | 1.0 | **0.75** | 0.75 | The threats section is strong; but the protocol conflicts (61 vs 60, QA weighting not done, audit threshold waived), and there are eligibility errors and a double-counted report family. |
| 7 | Writing, structure & template | 2 | 1.25 | 1.0 | **1.0** | 1.0 | Clear prose, acmart and the correct section order; but Tables 1-2 are never cited, and the body is 4,781 words (about 11.6 pp) with Sections 4, 5 and 7 under allocation. |
| 8 | Citations & integrity | 1 | 0.75 | 0.75 | **0.5** | 0.25 | Detailed disclosure; but the contribution is AI-generated against the governing rule, two intro claims are uncited, an author field is malformed, and AI-consensus codes are labelled "(you". |
| | **Total** | **20** | **10.5** | **9.25** | **9.0** | **6.25** | |

The integrity-conditional column credits only what remains author-made. In criterion 4, that is the structure and the verified evidence base. In criterion 5, it is the author's one gap note and the framing.

---

## 3 Section 13 checklist (handout §13)

| Checklist item | Codex | agy | **Judge** | Evidence |
|---|---|---|---|---|
| Question, scope and RQs explicit and answerable | Met | Partly | **Met** | RQ1-RQ5 at `01-introduction.tex:16-20`; scope at `02-background.tex:1`. The missing corpus-level answers are a synthesis gap (GAP-09), not a checklist failure. |
| Search reproducible (strings, databases, dates, counts) | Partly | Met | **Partly** | Verbatim strings, 2026-10-29, counts 515/424/37 (Appendix A, Table 3). The five citation-search seeds are unnamed and the Scopus 473+42 update recipe is missing (GAP-18). |
| PRISMA-2020 flow with real numbers | Met | Met | **Met** | Figure 1 passes 18/18 equations. The correct counts will change after the R0057 and R0276/R0712 fixes (GAP-06, GAP-07). |
| ≥80 references, ≥40% last three years | Met | Met | **Met** | 80 unique keys; 74/80 = 92.5% are from 2024-2026. This is at the floor (target 100-150), and 50 of the 80 are cited only in Appendix C. |
| Original taxonomy figure and ≥2 original comparison tables | Partly | Partly | **Not met (as it stands)** | Figure 2 maps no works (GAP-03). Tables 1-2 cover 6 studies and are disclosed as Codex-drafted (`ai-use-statement.tex:39`). The handout requires tables that are "YOUR synthesis, not copied" (`handout.txt:143-144`). |
| Every category section ends in critique | Met (structurally) | Met | **Met (structurally)** | `05-analysis.tex:7, :13, :19, :25`. The critique text is disclosed as AI-drafted (GAP-01). |
| Defensible gaps and concrete agenda | Partly | Partly | **Partly** | Five concrete directions. They are not derived from taxonomy cells (`07-open-problems-agenda.tex:1`), rest on few cases, and omit contrary evidence (GAP-11). |
| One template; figures/tables captioned and referenced | Partly | Partly | **Partly** | acmart throughout (`main.tex:2`) with captions present. Tables 1-2 have no `\ref`, and Figure 1 is cited only from Appendix B (GAP-20). |
| BibTeX, extraction sheet, AI disclosure attached | Met | Met | **Met (in package)** | Four `.bib` files, `extraction.xlsx` (60 rows) and Appendix E are present. The Moodle upload cannot be verified. Attribution labels and blank author-only fields are covered under GAP-01. |

Note: handout §6 also names "150-300 works screened". The review screened 784. The judge treats the range as a workload guide, not a minimum quality bar, and gives no deduction. Both reviewers agree.

---

## 4 Confirmed gaps

Ranked by severity, then by impact on the grade.

**Severity**
- **Blocker:** must be fixed, or the instructor's explicit acceptance obtained, before the work can be called ready.
- **Major:** materially lowers the grade or the validity of the review.
- **Minor:** polish or provenance.

**Status vs Tasks.md**
- **New:** not recorded in Tasks.md, or Tasks.md records it as done.
- **Already known:** Tasks.md records it as an open problem.
- **Known but understated:** Tasks.md records it in weaker terms than the evidence supports.

| ID | Title | Category | Severity | Location | Evidence | Why it matters (criterion) | Source | Status vs Tasks.md | Disclosed in paper | Fix direction |
|---|---|---|---|---|---|---|---|---|---|---|
| GAP-01 | Intellectual contribution drafted by AI, which the governing rule forbids | Integrity / AI use | **blocker** | `ai-use-statement.tex:1, :36, :39, :45`; `handout.txt:143-144, :319-323`; workbook "Integrity & use of AI tools"; `coding_ai!H2:H421`; `extraction!AC2:AD61` | "AI drafted portions of the comparative interpretation, critique, research agenda, and synthesis" (`:1`). Codex drafted the abstract, the comparative analysis and tables, and the agenda (`:39`). Author validation is pending (`:45`). All 420 final-code cells are labelled "(you", and 413 of them record two-AI consensus under the standing rule. 59/60 gap notes and 60/60 annotations are blank. | C4, C5, C8 (9 pts); checklist item 5 | both (F22, G11) + judge (workbook rule, handout §6, labels) | known but understated (Tasks.md:18, :36 frame it as "validation"; Tasks.md:144 makes these items author-only) | yes | Author writes the critique, synthesis, tables and agenda (AI only stress-tests or edits clarity), or gets written instructor approval first; relabel the AI-consensus codes |
| GAP-02 | Core synthesis covers 6 of 60 included studies | Synthesis coverage | **blocker** | `05-analysis.tex:1, :27-59`; `main.tex:44`; `03-methodology.tex:49`; Appendix C | Section 5 and Tables 1-2 cover 6/60 (10%). The body cites 10 of the 60 included studies and 30 unique keys overall; 50 included studies appear only in Appendix C. The stated selection rule (two-reviewer verification) now covers all 60 (`main.tex:44`, `ai-use-statement.tex:41`), so it no longer explains why these six were chosen. | C4 (5 pts), C2, C7 | both (F03; G01, G09, G17) + judge (30-key count) | known but understated (Tasks.md:551-552 tick critique and agenda; no task for corpus-wide synthesis) | partly (`05-analysis.tex:1`) | Synthesize all 60 by category, with an explicit rule for choosing illustrative cases |
| GAP-03 | Taxonomy maps no studies; overlay undefined | Taxonomy | **blocker** | `04-taxonomy.tex:5, :10, :15`; `figures/taxonomy.tex:20`; `tables/coded_counts.tex` (no `\input` anywhere) | "Category counts are omitted until author verification is complete." The overlay is "intentionally left uncategorised." Section 4 is about 0.7 pp against 3-5. Seven coded-count tables exist but are left out, which matches the provisional stance at `03-methodology.tex:49`. | C3 (3 pts); handout §3 requires mapping works to categories; §5 treats empty cells as gaps | both (F07; G02, G08) + deterministic | known but understated (Tasks.md:28; Tasks.md:448 wrongly says the coded-count tables are in the manuscript) | yes | Author confirms the codes, defines the overlay levels, and maps all 60 studies into the figure with counts |
| GAP-04 | 82% of sought reports never assessed | Coverage / retrieval bias | **blocker** | `03-methodology.tex:25`; `threats-to-validity.tex:4`; `protocol_criteria.md:78, :89`; `fulltext_qa!A27:M27, A92:M92` | 301/367 reports are EC6 after the automated open-access pass. The planned library retrieval (protocol:78) was dropped. Cybench (R0035) and PentestGPT (R0170) are marked EC6, yet the judge fetched open PDFs of both (ICLR 2025 proceedings; USENIX Security 2024 open-access proceedings). | C2, C6; Section 6 benchmark and baseline coverage | both (F02, F13; G03) | already known for the rate (protocol:89; Tasks.md:20); new for the recoverable landmark reports | yes (rate); no (recoverability) | Recover bot-blocked and alternate open copies, use library access, and test a random sample of the 301 for systematic differences |
| GAP-05 | Title/abstract screening rests on AI decisions kept after the audit threshold triggered | Screening validity | **blocker** | `03-methodology.tex:23`; `protocol_criteria.md:45, :60-61, :63-71`; `threats-to-validity.tex:7` | The blind spot-check stopped at 8 decisions with 5 overturns; every overturn was an AI exclusion that the author sent to full text. The protocol rule (more than 2 overturns: review all) triggered and was then superseded by amendment. 756 records stayed AI-decided (657 by agreement, 99 by Codex adjudication). | C1, C6; validity of the 60 | both (F01 blocker; G05 major) | already known | yes | Human re-screen of the AI-excluded records, or a validated sample big enough to estimate the false-exclusion rate; then reconcile |
| GAP-06 | R0057 wrongly excluded; excerpt-based exclusions never rechecked | Eligibility error | major | `fulltext_qa!A39:M39` (D39), `M6, M131, M351, M361`; `03-methodology.tex:27`; `protocol_criteria.md:112` | R0057 (AutoPentester) was excluded under EC5 on the excerpt "may be revised following the review process" (Codex EC5, agy include). Its record DOI is 10.1109/trustcom66490.2025.00026, and the authors' README states acceptance at IEEE TrustCom 2025 (pp. 163-174). The identity check compared titles only, so it cannot catch a preprint copy. Complete-paper review covered inclusions only, while both known error signals point to over-exclusion. | C1 (correct flow), C6 | both (F04, F05; G06 partial) + judge (D39 DOI) | new | no (R0057); partly (asymmetry at `03-methodology.tex:27`) | Recheck all six full-text exclusions on complete publisher versions; correct R0057 and the PRISMA counts |
| GAP-07 | One study counted as two (R0276 and its RCR report R0712) | Unit of analysis / PRISMA | major | `included_studies.bib:35, :109`; `extraction!A19, A56`; `prisma_flow.tex:30`; `threats-to-validity.tex:14` | Same authors, same title stem, both TOSEM 2026; R0712 is the RCR Report companion of R0276. The two are coded and QA-scored as separate included studies (4.0 and 3.5). This contradicts the paper's own commitment to "avoiding double counting". | C1, C6; every distribution | codex (F06) + judge | new | no | Link the report family and report studies and reports separately (59 studies from 60 reports, before GAP-06 changes) |
| GAP-08 | Agent boundary applied inconsistently (SatGuard in, R0075 out) | Eligibility consistency | major | `02-background.tex:1`; `05-analysis.tex:19, :39`; `fulltext_qa!M48`; `prisma_counts.json:5`; Tasks.md:32 | The paper describes SatGuard (R0384) as a workflow "rather than an implemented software agent", with "no autonomous controller". It is still one of the six showcased cases. R0075 was excluded under EC2 for having no agent loop. Tasks.md:32 keeps R0384 under the conceptual-framework allowance, but `protocol_criteria.md:12` limits that allowance to frameworks "without an evaluation", and SatGuard reports 30 evaluated attempts. | C6, C4 | codex (F10) + judge (R0075 contrast) | known but understated (decision recorded at Tasks.md:32; inconsistency not recognized) | partly | State one rule for human-mediated workflows and apply it to R0384 and R0075 alike |
| GAP-09 | RQ1-RQ5 not answered at corpus level; Section 6 lacks an inventory | RQ answers / evaluation coverage | major | `01-introduction.tex:16-20`; `02-background.tex:7`; `06-datasets-benchmarks-evaluation.tex`; `07-open-problems-agenda.tex:30`; `extraction!P5, P11, P15, Q41` | Autonomy remains "descriptive" (RQ3), and "the extraction does not yet support a corpus-wide rate" (RQ5). Section 6 never mentions four items already in the extraction sheet: MHBench (40 environments), CyberDefBench (160 scenarios), a production scambaiting dataset, and a real-world IHEP SOC deployment. | C4, C5; handout §3 Section 6 content | codex (F11, F14) | known but understated (Tasks.md:12) | partly | Answer each RQ from the confirmed fields; add a corpus-wide inventory of datasets, environments, metrics and baselines |
| GAP-10 | Closest prior surveys not used for positioning | Positioning / novelty | major | `02-background.tex:3`; `included_studies.bib:113, :119` | R0740 (a 2026 systematic review of LLM-based agents for cybersecurity) and R0735 (a 2026 survey and taxonomy of agentic AI for IoT cybersecurity) are included studies, cited only in Appendix C. The Background compares eight other surveys instead. | Handout §3 Introduction (why existing surveys are insufficient); C4, C7 | codex (F12); agy claimed coverage was adequate | new | no | Compare explicitly with these two surveys and state the added contribution |
| GAP-11 | Agenda not derived from taxonomy cells; thin grounding | Gaps & agenda | major | `07-open-problems-agenda.tex:1, :14, :33`; `extraction!Q41` | The directions are "not inferred from unverified empty taxonomy cells" and rest on 6-7 studies. The fairness direction cites no study. The claim that the reviewed systems frequently stop at a report omits the IHEP SOC deployment that is in the corpus. | C5 (3 pts); handout §3 Section 7 | both (F23; G10) + judge (contrary evidence) | known but understated (Tasks.md:552 ticks it) | yes (`07-open-problems-agenda.tex:1`) | Derive the gaps from the populated taxonomy and corpus-wide critique; weigh contrary evidence; prioritize |
| GAP-12 | Body length and section allocations far below spec | Length / structure | major | `main.tex:54-79`; `paper.txt:25-619`; `handout.txt:73-74, :132`; handout §3 table (PDF p. 1) | Body: 4,781 words against 8,000-12,000, and about 11.6 pp against 18-30. Section 4 is about 0.7 pp (target 3-5); Section 5 about 2.3 pp including tables (6-12); Section 7 about 1.5 pp (2-3); the Introduction about 1 pp (1.5-2). Section 3 runs about 2.6 pp against 1-1.5. | C7; a symptom of GAP-02 and GAP-03 | both (F25 minor; G04 blocker) + deterministic | known but understated (Tasks.md:555 ticks it on an appendix-inclusive reading) | no | Expand Sections 4, 5 and 7 through corpus-wide content; trim Section 3 to its allocation |
| GAP-13 | Weak reliability evidence; adjudication not independent | Reliability | major | `03-methodology.tex:21-27, :45`; `threats-to-validity.tex:7` | Full-text κ = 0.220 (observed agreement 0.738), on excerpts. Codex adjudicated disagreements after acting as a rater. The final complete-paper decisions are two-AI only, with no validation reported. | C1, C6 | both (F17; G12) | already known | yes | Report disagreement matrices and an independent (human or third-model) validation of the final decisions |
| GAP-14 | Extraction mixes units of analysis | Extraction validity | major | `extraction!L61, M61`; `coding_ai!H118, H419, H420`; `protocol_criteria.md:129`; `threats-to-validity.tex:14` | R0740's llm_used field reads "Claude 3.5 Sonnet for the review's AI-assisted screening consistency check". Its adaptation field mixes its own screening prompt with the surveyed agents' techniques. Its code availability is the review's own Zenodo artifact. The protocol asks for surveys to form "a separate stratum". There is also no per-paper "problem" field (handout §5). | C6; RQ2 and RQ4 distributions | codex (F09) + judge | new | partly (`threats-to-validity.tex:14`) | Stratify primary and secondary evidence; recode the fields around one unit of analysis |
| GAP-15 | Architecture variable measures the evaluated set | Construct validity | minor | `03-methodology.tex:47`; `05-analysis.tex:23`; `extraction!K27` | CurriculumPT is coded "mixed" because a multi-agent system is compared with a non-MAS baseline. Frequencies are not yet reported, so the current impact is limited. It becomes major once they are reported. | C6 | codex (F08, major) | new | partly | Code the focal architecture and the comparator separately |
| GAP-16 | QA instrument generic and unused in the synthesis | Quality assessment | minor | `03-methodology.tex:43`; `protocol_criteria.md:121-126` | Four broad items are summed across all study types. The protocol says "The score weights the synthesis" and promises a §5 note on low-scoring evidence; neither appears. All cited cases score 3.0-4.0, so the practical effect is small. | C6 | codex (F15, F16) | new | partly (checklist item 11, "Partial proxy") | Report the QA level behind each conclusion; add scoring anchors per study type |
| GAP-17 | Narrative synthesis methods unspecified | PRISMA reporting | minor | `appendix-prisma-checklist.tex:25, :33` | Items 13a-f say only "Narrative"; items 20a-d say "Provisional". | C6 | codex (F20, major) | new | partly | Describe selection for synthesis, tabulation, heterogeneity and sensitivity, item by item |
| GAP-18 | Citation-search branch not reproducible | Search | minor | `03-methodology.tex:13, :15`; `appendix-search-strings.tex:8` | The five seeds are not named anywhere in the manuscript. The Scopus 473 + 42 update procedure is not given. | C1 | codex (F19, major) | new | partly (`threats-to-validity.tex:2`) | List the seed DOIs, traversal depth and filters, and the update and de-duplication steps |
| GAP-19 | No extraction pilot; final codebook unvalidated | Coding calibration | minor | `threats-to-validity.tex:16` | "A formal three-to-five-study extraction pilot was not completed." | C6 | both (F18; G15) | already known (Tasks.md:429) | yes | Validate the frozen codebook on an independent sample |
| GAP-20 | Tables 1-2 never cited; Figure 1 cited only from Appendix B | Template | minor | `05-analysis.tex:28, :45`; `03-methodology.tex:38`; `appendix-prisma-checklist.tex:28` | Zero `\ref` to `tab:comparison-1` or `tab:comparison-2`. The only `\ref` to `fig:prisma` is on checklist line 28. | C7; handout §7 | codex (F28) + deterministic; agy claimed the opposite | new (Tasks.md:553 marks it done) | no | Add in-text callouts |
| GAP-21 | Uncited empirical framing claims | Traceability | minor | `01-introduction.tex:10` | "early benchmarks are saturating while regulators and SOC teams already act on their numbers" carries no citation. | C8 | codex (F26) | new | no | Cite retrieved evidence or narrow the claim |
| GAP-22 | Contribution claims exceed what is delivered | Internal consistency | minor | `main.tex:44`; `01-introduction.tex:24` | The abstract says the taxonomy "organizes studies"; the contributions promise "a PRISMA-traceable evidence map". No study is mapped and no counts are shown. | C3, C7 | judge | new | partly (provisional wording) | Deliver the map or reword the claims |
| GAP-23 | Malformed author field | BibTeX | minor | `included_studies.bib:111`; `appendix-qa-scores.tex:69` | "Sharma Shria Verma, Dhananjai" parses as one author. The publisher PDF (judge-fetched) lists Dhananjai Sharma and Shria Verma. | C8 | codex (F29) | new (Tasks.md:14 reports the metadata repair as done; it is incomplete) | no | Split into two authors and regenerate |
| GAP-24 | Archived protocol stale | Provenance | minor | `protocol_criteria.md:3, :24, :99, :115` | It still says "61 included" and has no R0075 amendment. "[YOU] reword" markers remain. | C6 | codex (F27) + judge (markers) | new | no | Append the final amendment and the author's rewording |
| GAP-25 | Support and competing-interest declarations missing | Reporting | minor | `appendix-prisma-checklist.tex:43-44` | Both items read "Not reported". | C7 | both (F30; G14) | new | yes | Add both statements, stating none where true |
| GAP-26 | Full-text exclusions not cited in the manuscript | PRISMA reporting | minor | `03-methodology.tex:25`; `appendix-prisma-checklist.tex:29`; `fulltext_qa` | The six exclusions (R0007, R0057, R0075, R0237, R0717, R0756) and their codes are listed only in the spreadsheet. The checklist marks item 16b "Reported" by pointing there. | C1 | agy (G07, partly) | new | partly | Add a short table citing the six with their reasons |
| GAP-27 | Screening-level retraction check unfinished | Provenance | minor | `protocol_criteria.md:32, :34, :131`; Tasks.md:54; `ai-use-statement.tex:18` | 27 no-DOI or not-found records are "left for you" (Tasks.md:54), yet `protocol_criteria.md:131` says no-DOI records "were checked by hand". All 60 included studies have DOIs and were checked (`protocol_criteria.md:116`). | C6 (no effect on the included set) | agy (G16, partly) | already known | partly | Check the 27 by hand and correct protocol line 131 |
| GAP-28 | Submission snapshot not immutable | Reproducibility | minor | `data-availability.tex:1, :3` | The repository "may precede the latest working corrections". No tag or DOI is cited, although Tasks.md:16 records SHA-256 hashes. | C1 | codex (F21, major) | known but understated | partly | Tag a release or deposit a DOI snapshot, and cite it |
| GAP-29 | Taxonomy axes overlap | Taxonomy coherence | minor | `04-taxonomy.tex:3`; `figures/taxonomy.tex:11, :15` | The "Offensive/pentest" stage repeats the "Offensive" orientation. | C3 | codex (F24) | new | partly | Justify the axes and give rules for overlaps |
| GAP-30 | Template guidance comment left in shared source | Cosmetic | minor | `01-introduction.tex:1-3`; `04-taxonomy.tex:2` | "% Must contain: motivation; ..." and a "pending author verification" status comment. Neither renders in the PDF, but the Overleaf project is shared with the instructor. | C7 (cosmetic) | agy (cited the wrong lines) | new | n/a | Remove before sharing the Overleaf project |

---

## 5 Disagreement rulings

### (a) Is disclosed AI drafting of critique, synthesis and agenda an integrity problem?

**What each document says**
- **Handout, integrity box** (`handout.txt:319-323`). AI tools "may assist with editing, searching, or drafting" if their use is disclosed, and the student remains responsible for every citation and statement. The automatic failing grade is tied to undisclosed AI content or plagiarism.
- **Handout §6** (`handout.txt:143-144`). The two comparison tables must be "YOUR synthesis, not copied".
- **Course workbook** (`DAI701_SLR_Project_Workbook.docx`, section "Integrity & use of AI tools"). It applies the Verify-Attribute-Disclose principle. AI may help with:
  - brainstorming;
  - explaining concepts;
  - locating literature;
  - improving the clarity of the student's own prose;
  - debugging.

  The workbook states that AI "may not generate the intellectual contribution (taxonomy, critique, gaps, synthesis)". Its closing statement asks the student to confirm that taxonomy, critique, gaps and synthesis are their own work.
- **Project CLAUDE.md.** "The two documents differ on AI use, so follow the stricter workbook rule (Verify, Attribute, Disclose): Do not author the intellectual contribution."
- **Author's own rules** (Tasks.md:142-144). "Integrity rules (an integrity failure fails the midterm)". Rule 1: "The taxonomy, the critique, the research gaps and the synthesis are [YOU] only."

**What the record shows**
- `ai-use-statement.tex:1`: "AI drafted portions of the comparative interpretation, critique, research agenda, and synthesis".
- `ai-use-statement.tex:39`: Codex drafted the abstract, the comparative analysis and tables, and the agenda.
- `ai-use-statement.tex:45`: author confirmation is pending.
- The extraction sheet labels all 420 final codes "(you". 413 of them were settled by two-AI consensus under the standing rule, and the paper itself says individual author confirmation is incomplete. That label does not satisfy "Attribute".

**Which rule governs: the stricter workbook rule**
1. The project CLAUDE.md adopts it explicitly.
2. The author's own Tasks.md rule 1 adopts it.
3. The handout alone also falls short here. Handout §6 requires the tables to be the student's own synthesis, and the integrity box makes the student responsible for every statement. The disclosure says the author has not yet validated these passages.

**Consequence**
- The handout's automatic-fail trigger does not apply, because the use is disclosed.
- Under the governing rule, though, AI generation of the critique, synthesis, comparison tables and agenda is a prohibited use. Disclosure does not cure it, because the workbook treats disclosure and permitted use as separate requirements.
- This is GAP-01, a **blocker**. The author cannot truthfully sign the workbook declaration today. 9 points (C4, C5, C8) are exposed, which gives the 6.25/20 integrity-conditional score.

**Reviewers**
- Codex is upheld on "no automatic fail". It is overruled on its premise that the course permits disclosed AI drafting of the synthesis.
- agy's G11 is upgraded from major to blocker and corrected on scope (§6).

### (b) Is length a blocker? Do appendices count toward 18-30 pp?

- **The rule.** `handout.txt:132` sets 18-30 pages in the template, excluding references, or about 8,000-12,000 words. It does not mention appendices.
- **Evidence that the band measures the body:**
  - §3's per-section allocations for Sections 1-8 (1.5-2, 1-2, 1-1.5, 3-5, 6-12, 1.5-3, 2-3, 0.5 pp) sum to 16.5-29 pp, which is the same band.
  - §4 says optional sections, including appendices, should strengthen the argument, "not to inflate length" (`handout.txt:73-74`).
  - The word alternative describes prose.
- **Why the reading matters.** Counting appendices gives about 25.5 pp excluding references and about 9,660 words (4,781 body + 4,879 appendix), which would pass. That is the reading Tasks.md:555 used.
- **Ruling.** Appendices do not count, so the body fails: 4,781 words, about 11.6 pp.
- **Severity: major, not blocker.** agy G04 is downgraded and Codex F25 is upgraded. No rubric line grades length directly, and the deficit is mainly a symptom of the thin Sections 4 and 5 (GAP-02, GAP-03); fixing those fixes the length. The grade risk falls on C7 and, through the section allocations, on C3 and C4.

### (c) Flagship score: -2 or -3?

- **Codex: -2.** Its own panel scored -2/-1/-2 (`codex_review.md:99, :102-106`).
- **agy: -3.** Its own panel scored -3/-2/-2 (`agy_review.md:106-108`). The panel median is -2, so the panel does not support agy's -3 headline.
- **Ruling: -2 (reject), confidence 4/5.**
  - Selection validity (GAP-04, GAP-05), the unfinished taxonomy and the 10% synthesis justify rejection.
  - The claims are bounded and disclosed, extraction exists for all 60 studies, and every defect is recoverable. A -3 implies an unsalvageable or misleading paper, which the evidence does not show.
  - The judge's new gaps (R0057, R0712, SatGuard, positioning) add revision work but change neither the direction nor the magnitude of the score.

### (d) Rubric total

| | Score |
|---|---|
| Codex | 10.5 |
| agy | 9.25 |
| **Judge, on merits** | **9.0** |
| Judge, integrity-conditional | 6.25 |

The judge's figures come from verified facts, not an average. They differ from the reviewers on three criteria:
- **C2 coverage: 1.0 (Codex 1.5).** The body cites only 30 unique keys, and two landmark open reports were missed.
- **C4 synthesis: 2.0.** This sits between the two reviewers. The six-case critique is substantive, but it covers 10% of the corpus.
- **C8 integrity: 0.5 (both reviewers 0.75).** The use breaches the governing rule, two claims are uncited, an author field is malformed, and the attribution labels are wrong.

### (e) Other disagreements

| Point | Codex | agy | Ruling |
|---|---|---|---|
| Taxonomy severity | major | blocker | **Blocker.** C3 and handout §3 require mapping works to categories, and no work is mapped. |
| Screening-validity severity | blocker | major | **Blocker.** The protocol's own threshold triggered and was then waived after the adverse result. Both known error signals (5/8, R0057) point to over-exclusion. |
| Non-retrieval severity | blocker | blocker | **Upheld.** |
| Checklist item 1 | Met | Partly | **Met.** The questions are explicit and answerable. The missing answers are GAP-09. |
| Checklist item 2 | Partly | Met | **Partly.** Seeds are unnamed. |
| Prior-survey positioning | F12 gap | "adequately cites adjacent surveys" | **Codex upheld.** R0740 and R0735 are absent from the Background. |
| Tables referenced in text | not referenced (F28) | "captioned and referenced" | **Not referenced.** Zero `\ref` calls (deterministic check confirmed). |

---

## 6 Rejected or corrected reviewer claims

| Claim | Reviewer | Ruling | Reason |
|---|---|---|---|
| G18: the flow diagram's arrows misrepresent the database branch | agy | **Rejected** | `prisma_flow.tex:26-49` follows the PRISMA 2020 layout for new reviews that also use other methods: both branches feed one "Studies included" box. 60 assessed - 4 excluded = 56, plus 4 from citation searching = 60. The match between 60 assessed and 60 included is a coincidence. agy's suggested fix would break the template. The real flow problem is studies vs reports (GAP-07). |
| G13: Table 3 conflicts with Figure 1 on citation-search counts | agy | **Corrected (not a gap)** | 221 - 125 = 96 is the count after filtering, and 96 - 25 = 71 matches the flow. The "Hits" column puts a post-filter count next to a raw count in parentheses. That is a labelling choice, not a contradiction. A footnote is optional. |
| G17: 80 references is a boundary problem | agy | **Corrected** | 80 meets the minimum of 80. It is below the 100-150 target. The substantive issue (50 of 80 cited only in Appendix C) is folded into GAP-02. |
| G04: severity "blocker"; "~4,000 words"; targets "4-5 pp" and "8-10 pp" | agy | **Corrected** | Severity is major (ruling b). The body has 4,781 words. The handout allocates 3-5 pp to Section 4 and 6-12 pp to Section 5. |
| G05: "violates the pre-registered protocol rule"; "62.5% false-exclusion rate" | agy | **Partly confirmed** | There was no registration (checklist item 24a). The rule was superseded by a disclosed amendment (`protocol_criteria.md:61-71`). 5/8 comes from a stopped sample and is not a rate; the paper says so itself. The finding stands as GAP-05. |
| G06: excerpt screening caused near-chance κ | agy | **Partly confirmed** | The causal link is not established. What remains is the five excerpt-based exclusions that were never rechecked (GAP-06). |
| G11: AI drafted Sections 1-9 | agy | **Partly confirmed (scope corrected)** | `01-introduction.tex:5, :12-13` and `ai-use-statement.tex:1` mark the motivation, timeliness and RQs as author-written. The AI-drafted parts are the abstract, Sections 2, 3, 5 (with tables), 6, 7 and 8, the threats section and data availability (`ai-use-statement.tex:36, :39`). Upgraded to blocker (GAP-01). |
| G07: the six full-text exclusions are not listed anywhere | agy | **Partly confirmed** | They are listed with codes in `fulltext_qa` (R0007, R0057, R0075, R0237, R0717, R0756), but not cited in the manuscript (GAP-26). The exact wording of PRISMA item 16b was not re-checked by the judge. |
| G16: 27 retraction records unresolved | agy | **Partly confirmed** | Only screening-corpus records are affected. All 60 included studies have DOIs and were checked automatically (`protocol_criteria.md:116`). See GAP-27. |
| G08: coded distributions "withheld from the reader" | agy | **Partly confirmed** | Leaving them out matches the paper's provisional stance (`03-methodology.tex:49`). The real gap is unconfirmed coding, folded into GAP-03. |
| "All 80 references exist and correspond to genuine publications" | agy | **Rejected as unverifiable** | agy states it read files only, with no shell or web access, so it could not have checked existence. Codex web-checked 42 titles. Existence of all 80 remains unverified. |
| "75 of 80 (93.8%) recent" | agy | **Corrected** | 74/80 = 92.5% (deterministic check and Tasks.md:14). |
| "Figures 1-2 and Tables 1-6 are captioned and referenced" | agy | **Rejected** | Tables 1-5 have no `\ref`, and Figure 1 is cited only from Appendix B (GAP-20). |
| "The review adequately cites adjacent surveys" | agy | **Rejected** | The two closest surveys are in the corpus and unused (GAP-10). |
| "Leftover template comments (`01-introduction.tex:5`, `04-taxonomy.tex:1`)" | agy | **Partly confirmed (wrong lines)** | Those lines are dated provenance notes. The real template comment is at `01-introduction.tex:1-3` (GAP-30). |
| "Extraction sheet is linked via GitHub" | agy | **Corrected** | `src\data\extraction.xlsx` is in the package. agy skipped it. |
| "Drafted ... during a 2-hour finalization rush" | agy | **Corrected** | `ai-use-statement.tex:38` ties the two-hour window to agy's own accelerated proposal, which was not integrated verbatim. The integrated drafting is described at `:36` and `:39`. |
| Lens 3: hedging used "to conceal that the author ran out of time" | agy | **Rejected** | Speculation about intent. The limitations are disclosed, not concealed. |
| Flagship -3 | agy | **Corrected to -2** | Ruling (c). |
| Brief's caution that agy's arithmetic used numbers (349, 289) absent from the paper | coordinator | **Premise incorrect** | 349 and 289 appear at `paper.txt:172-173` and `:234`, and in `prisma_flow.tex:22-23`. Every step of agy's arithmetic line is correct. agy's real numeric errors are the ones listed in this table. |
| F22: the course permits disclosed AI drafting, so author validation is the only issue | codex | **Corrected** | It is correct that the handout's automatic fail does not apply. But the governing workbook rule forbids AI generation of the critique, gaps and synthesis, and handout §6 requires the tables to be the student's own (ruling a). |
| F07 major; F25 minor | codex | **Severity raised** | Taxonomy is a blocker (ruling e); length is major (ruling b). |
| F08, F15, F18, F19, F20, F21 major | codex | **Severity lowered to minor** | Each is real but either has a cheap fix or touches data the manuscript does not yet report. F16 is softened because all cited cases score QA 3.0-4.0. |
| F12, F13, F04 evidence | codex | **Strengthened** | For F04, the workbook's own D39 DOI shows the TrustCom version. For F13, the judge fetched both open PDFs. F12 is confirmed from the bib entries. |
| Coverage 1.5 and checklist item 5 "Partly" | codex | **Corrected** | Coverage is 1.0 (body cites 30 keys). Item 5 is "Not met as it stands", because the tables are AI-drafted. |

---

## 7 Reviewer agreement map

| Gap | Codex | agy | Deterministic | Found by |
|---|---|---|---|---|
| GAP-01 AI-drafted contribution | F22 | G11 | placeholder grep hit | both (+ judge: governing rule, labels) |
| GAP-02 Synthesis 6/60 | F03 | G01, G09, G17 | | both |
| GAP-03 Taxonomy unmapped | F07 | G02, G08 | coded_counts not `\input` | both |
| GAP-04 82% not retrieved | F02, F13 | G03 | | both |
| GAP-05 AI screening after audit | F01 | G05 | | both |
| GAP-06 R0057 and excerpt exclusions | F04, F05 | G06 (partial) | | both (agy partial) |
| GAP-07 R0276/R0712 report family | F06 | | | Codex only |
| GAP-08 SatGuard vs R0075 boundary | F10 | | | Codex only (+ judge contrast) |
| GAP-09 RQ answers and Section 6 inventory | F11, F14 | (checklist item 1 "Partly") | | Codex only |
| GAP-10 Closest surveys unused | F12 | contradicted | | Codex only |
| GAP-11 Agenda grounding | F23 | G10 | | both |
| GAP-12 Length | F25 | G04 | body words and pages | both (severity disputed) |
| GAP-13 Reliability and adjudication | F17 | G12 | | both |
| GAP-14 Mixed extraction units | F09 | | | Codex only |
| GAP-15 Architecture variable | F08 | | | Codex only |
| GAP-16 QA instrument and use | F15, F16 | | | Codex only |
| GAP-17 Narrative synthesis methods | F20 | | | Codex only |
| GAP-18 Citation-search reproducibility | F19 | | | Codex only |
| GAP-19 No pilot | F18 | G15 | | both |
| GAP-20 Uncited tables/figure | F28 | contradicted | 0 `\ref` | Codex + deterministic |
| GAP-21 Uncited framing | F26 | | | Codex only |
| GAP-22 Contribution overclaim | | | | judge only |
| GAP-23 Author field | F29 | | | Codex only |
| GAP-24 Stale protocol | F27 | | | Codex only (+ judge markers) |
| GAP-25 Declarations | F30 | G14 | | both |
| GAP-26 Exclusions not cited | | G07 | | agy only |
| GAP-27 Retraction 27 | | G16 | | agy only |
| GAP-28 Snapshot | F21 | | | Codex only |
| GAP-29 Axis overlap | F24 | | | Codex only |
| GAP-30 Template comment | | checks section | | agy only |

**Tally**

| Found by | Count | Gaps |
|---|---:|---|
| Both reviewers | 11 | GAP-01, 02, 03, 04, 05, 06 (partial), 11, 12, 13, 19, 25 |
| Codex only | 15 | GAP-07, 08, 09, 10, 14, 15, 16, 17, 18, 20, 21, 23, 24, 28, 29 |
| agy only | 3 | GAP-26, 27, 30 |
| Judge only | 1 | GAP-22 |

The judge also added material evidence to GAP-01, GAP-02, GAP-06, GAP-08 and GAP-11.

**Outcome by reviewer**
- **Codex:** all 30 findings confirmed or partly confirmed. 10 severities changed.
- **agy:** 15 of 18 confirmed or partly confirmed. G18 rejected; G13 and G17 corrected and not counted as gaps.

---

## 8 What would change the verdict

**To "major revision required"**, resolve GAP-01:
- The author writes the critique, comparative synthesis, Tables 1-2 and agenda in their own words, with AI limited to stress-testing and clarity edits of author text. Alternatively, obtain written instructor approval of the disclosed drafting before submission.
- Correct the "(you" labels on AI-consensus codes.
- Update Appendix E accordingly.

**To "ready with minor fixes"**, also close the remaining blockers and majors:
1. A corpus-wide, RQ-linked synthesis of all 60 studies with a stated rule for illustrative cases, and the Section 6 inventory (GAP-02, GAP-09).
2. Author-confirmed codes, a defined oversight overlay, and a taxonomy figure that maps all studies with counts. Gaps derived from its cells (GAP-03, GAP-11).
3. Retrieval extended through open copies and library access, plus a sample test of the remainder (GAP-04).
4. A validated re-screen of the AI exclusions, including the five excerpt-based full-text exclusions (GAP-05, GAP-06).
5. R0057 corrected, R0276/R0712 linked as one study, and one boundary rule applied to R0384 and R0075, with the PRISMA flow regenerated (GAP-06 to GAP-08).
6. Explicit positioning against R0740 and R0735 (GAP-10).

**To "ready"**, clear the minor list: table callouts, declarations, seed DOIs, the author field, the protocol amendment, the uncited claims, the template comment and an immutable snapshot.

**What would lower the verdict further:**
- any fabricated or unverifiable citation found in a full reference check, which was not done here;
- signing the workbook declaration while GAP-01 is open.

**What would not change the verdict:**
- more disclosure text;
- adding appendices to reach a page count.

---

## 9 AI-use disclosure rows for this review

Add these to the workbook's "Use of AI Tools" table and to the Appendix E log. The format follows the workbook columns. The verification column states who checked what.

| Date | Tool | Task it assisted | Output verified? (Y/N) |
|---|---|---|---|
| 2026-11-01 to 2026-11-03 | Claude Code (Opus 5.5) | Orchestrated the review run. Acted as final judge: merged and de-duplicated both reviews, checked each finding against the sources, `extraction.xlsx` and four web sources, ruled on disagreements, scored the rubric. Drafted no taxonomy, critique, gaps, synthesis or manuscript prose. | N (pending author review of this adjudication) |
| 2026-11-01 | OpenAI Codex CLI, gpt-6.1-sol, reasoning ultra | Independent gap review of the manuscript (F01-F30), rubric estimate and flagship score | N by author. The AI judge confirmed or partly confirmed all 30 findings and changed 10 severities. |
| 2026-11-01 | Google Antigravity CLI (agy), Gemini 3.8 Flash High (fallback: the Claude Opus quota in agy was exhausted) | Independent gap review (G01-G18), rubric estimate and flagship score | N by author. The AI judge confirmed or partly confirmed 15/18, rejected G18, and corrected G13, G17 and several numeric claims. |
| 2026-11-01 | Claude Haiku | Deterministic checks: body word and page counts, citation keys and recency, table and figure references, PRISMA arithmetic, placeholder grep | Y for the items the AI judge re-checked (table references, coded_counts exclusion, citation keys, PRISMA arithmetic); N by author |
| not recorded in the judge's inputs | Claude Haiku | HTML build of the review report | N (not inspected by judge) |

Under Verify-Attribute-Disclose, an AI cross-check is not author verification. Switch a row to Y only after the author has read the output and confirmed the cited evidence.

---

## 10 Method note

**Models**
- Judge: Claude Code (Opus 5.5).
- Reviewer 1: OpenAI Codex CLI with gpt-6.1-sol at reasoning ultra.
- Reviewer 2: agy with Gemini 3.8 Flash High. This was a fallback because agy's Claude Opus quota was exhausted. agy states it used no shell or web access, so its numeric and existence claims were treated as unverified until checked.
- Deterministic checks: Claude Haiku.
- The flagship scale is -3 (strong reject) to +3 (strong accept); confidence is on a 1-5 scale.

**What the judge read**
- `main.tex` and every section, figure and appendix file; `prisma_counts.json`, `prisma_flow.tex`, `protocol_criteria.md` and the disclosure; both reviews and the deterministic checks; `paper.txt`.
- The handout. The judge used `pdftotext -raw` on `SLR_Midterm_Handout.pdf` for the §3 length table, because its columns are scrambled in `handout.txt`.
- The course workbook, converted with pandoc to plain text in the session scratchpad, read only.
- The project CLAUDE.md.
- Tasks.md, used only for status tags.

**xlsx limits**
- openpyxl is not installed. The judge read all four sheets (`fulltext_qa`, `extraction`, `codebook`, `coding_ai`) with a standard-library zip and XML dump (`py -3 -I`) into the scratchpad.
- Cached cell values were read. Formulas, comments and formatting were not.

**Web checks (2026-11-03)**
- AutoPentester GitHub README.
- IJSR PDF, first page.
- Cybench ICLR 2025 PDF, first page.
- PentestGPT USENIX Security 2024 PDF, first page.

**Not verified by the judge**
- Codex's arXiv link for the RCR report. Internal bib evidence was used instead.
- The MDPI pages for R0740 and R0735. Bib entries were used.
- The IEEE Xplore record for R0057. The workbook DOI and the README were used.
- The existence and metadata of all 80 references.
- The contents of the public GitHub project repository.
- Plagiarism, and similarity to the exemplar reviews.
- Moodle submission and Overleaf sharing.

**Estimates.** Page spans per section are estimated from the running headers in `paper.txt` and are approximate to about 0.2 pp.

**Correction to the brief.** agy's PRISMA arithmetic line is correct. 349 and 289 do appear in the paper (§6).

**Deadline.** Tasks.md records the deadline as 2026-10-31 at 16:00 (UAE). Whether the paper was submitted is unknown to the judge.

**Files.** No input file was modified. Two kinds of file were written outside the session scratchpad: this adjudication, and the WebFetch tool's cached copies of the three fetched PDFs under `C:\Users\Ramy85\.claude\projects\...\tool-results\`.
