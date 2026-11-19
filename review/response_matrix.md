# Response matrix skeleton (reviewer report dated 2026-11-12, Major Revision, 52/100)

Skeleton only. Reviewer points are paraphrased (at most 20 words). The last column is for R to write; AI does not author response arguments. File:line references are to `paper/` as of 2026-11-19 (see `review/out/R2_consistency_audit.md`). Task IDs come from `review/revision2_plan.md`; "new" tasks are those the plan introduces (T1.11, T3.6, T2.4, T7.3).

| ID | Reviewer point (paraphrase) | Location in current paper (file:line) | Planned task (T-ID) | Status | Author response (to be written by R) |
|---|---|---|---|---|---|
| M1 | 82% of sought reports not retrieved; retrieve via library, ILL, authors, preprints; target under 5-10%; compare retrieved vs not | `sections/03-methodology.tex:25`; `sections/threats-to-validity.tex:4`; `main.tex:44`; `figures/prisma_flow.tex` | T1.2, T1.11, T1.3, T1.9 | open | [R] |
| M2 | RQs not answered at corpus level; add counts, trends, cross-tabs; populate taxonomy | `sections/04-taxonomy.tex:10,15`; `sections/05-analysis.tex:1`; `sections/06-datasets-benchmarks-evaluation.tex:25`; `tables/coded_counts.tex` (orphan) | T4.2, T5.3, T5.4 | open | [R] |
| M3 | Too little human work in screening, extraction, QA; need human verification and 20% double-coding with kappa | `sections/03-methodology.tex:21-23,27,45,49`; `sections/threats-to-validity.tex:7,9` | T3.3, T3.6 | open | [R] |
| M4 | Autonomy and oversight scale undefined; define ordinal levels, justify, code all studies, report agreement | `sections/02-background.tex:7`; `sections/04-taxonomy.tex:5`; `figures/taxonomy.tex:20`; `sections/threats-to-validity.tex:12` | T4.1 | open | [R] |
| M5 | AI drafted analysis not validated; validate everything, replace Appendix E with a short statement naming exact tools | `sections/ai-use-statement.tex:1,16-41,45` | T5.2, T5.3, T5.4, T5.5, T6.3 | open | [R] |
| M6 | Title overstates autonomous response; abstract reports process caveats, no results per RQ | `main.tex:35,44` | T5.5 | open | [R] |
| M7 | Surveys mixed with primary studies; separate them and exclude from counts | `sections/03-methodology.tex:5`; `sections/appendix-qa-scores.tex`; `tables/coded_counts.tex:8-11`; `sections/threats-to-validity.tex:14` | T3.1 | open | [R] |
| M8 | Revision introduced inconsistencies: EC2 count, verification status, caption note, deleted pilot; give response document | `sections/appendix-prisma-checklist.tex:3,29`; `sections/data-availability.tex:2`; `sections/threats-to-validity.tex:16`; `main.tex:44`; `sections/03-methodology.tex:25`. Source already clean; see audit headline 1 | T6.2, T7.3 | open | [R] |
| m1 | Cite or remove "regulators and SOC teams already act on their numbers" | `sections/01-introduction.tex:10` | T5.5 | open | [R] |
| m2 | Add comparison table against [24], [27], [34], [65], [74], [76] | `sections/02-background.tex:3` (prose only) | T5.5 | open | [R] |
| m3 | Justify 2020 start; test adding SOC, vulnerability, exploit, CTF terms and report effect | `sections/03-methodology.tex:5,11`; `sections/appendix-search-strings.tex:2` | T2.4 | open | [R] |
| m4 | Explain how the five snowballing seed papers were chosen | `sections/03-methodology.tex:15`; `sections/appendix-search-strings.tex:8,11` | T2.2 | open | [R] |
| m5 | Report title/abstract exclusion reasons by criterion (364 and 53) | `sections/03-methodology.tex:23,25`; `figures/prisma_flow.tex` (now 327 and 45) | T1.8 | open | [R] |
| m6 | Add definitions and coding rules for each taxonomy label | `figures/taxonomy.tex:10-19`; `sections/04-taxonomy.tex:3` | T4.1 | open | [R] |
| m7 | Table 1 rows misaligned in the PDF; check layout | `sections/05-analysis.tex:28,45`; `main.tex:19-30` | T6.2 | open | [R] |
| m8 | Report artifact availability counts for the whole corpus once verified | `sections/06-datasets-benchmarks-evaluation.tex:25`; `tables/coded_counts.tex:81-105` | T5.4 | open | [R] |
| m9 | Mark included studies in the references and list separately from background | `main.tex:83`; `included_studies.bib`, `background_refs.bib`, `selected_refs.bib` | T6.1 | open | [R] |
| m10 | Reference [61] author field "Dhananjai Sharma Shria Verma" malformed | `included_studies.bib:1` (key R0730; source fixed 2026-11-04, recompile to confirm); also [60] `included_studies.bib:111` | T6.1 | open | [R] |
| m11 | Add funding and competing-interest statements (currently "Not reported") | `sections/appendix-prisma-checklist.tex:43-44`; `main.tex` (no block) | T6.2 | open | [R] |
| m12 | Anonymise the repository link if the journal is double-blind | `sections/data-availability.tex:1` | T6.2 | open | [R] |
| m13 | Confirm author name: "Rami Ahmed Kamel" vs "Rami Elsayed" | `main.tex:37` | T6.2 | open | [R] |
| m14 | Delete "Page numbers should be refreshed from the final rendered PDF" from the caption | `sections/appendix-prisma-checklist.tex:3` (already absent in source) | T6.2 | open | [R] |
| m15 | Reduce repeated procedural caveats in results; consolidate in Section 9 | `main.tex:44`; `sections/04-taxonomy.tex:2,5,10,15`; `sections/05-analysis.tex:1`; `sections/06-datasets-benchmarks-evaluation.tex:25`; `sections/08-conclusion.tex:5` | T5.7, T6.2 | open | [R] |
| R1 | Reframe around the action-boundary construct and code every study on it | `sections/02-background.tex:5`; `sections/05-analysis.tex` (advice, artifact, executed change) | T4.1, T5.5 | open | [R] |
| R2 | Add evidence map: task stage by orientation, bubble size, shading by evaluation level | none (no figure) | T4.2 | open | [R] |
| R3 | Use QA scores in synthesis, e.g. findings for QA at least 3 | `sections/03-methodology.tex:43` ("no quality-based exclusion threshold") | T3.5 | open | [R] |
| R4 | Add GRADE-style or simple certainty rating per key conclusion | `sections/appendix-prisma-checklist.tex:27,35` (items 15, 22 "Not performed") | T3.5 | open | [R] |
| R5 | Shorten appendices; move AI log, full QA table and strings to supplementary | `main.tex:85-100`; `sections/ai-use-statement.tex`; `sections/appendix-qa-scores.tex`; `sections/appendix-search-strings.tex` | T5.7, T6.2 | open | [R] |
| E1 | Resolve revision inconsistencies: EC2 count, verification status, pilot disclosure, caption note | as M8 | T6.2, T7.3 | open | [R] |
| E2 | Retrieve non-retrieved full texts and reassess eligibility on complete papers | as M1 | T1.2, T1.11, T1.3, T1.9 | open | [R] |
| E3 | Human-verify all screening, extraction, QA, coding; double-code sample; report human-human agreement | as M3 | T3.3, T3.6 | open | [R] |
| E4 | Define autonomy/oversight scale and populate taxonomy for every study | as M4, M2 | T4.1, T4.2 | open | [R] |
| E5 | Report corpus-level results per RQ, separating primary from secondary studies | as M2, M7 | T3.1, T4.2, T5.3, T5.4 | open | [R] |
| E6 | Validate all AI-drafted text; replace AI log with compliant statement naming exact tools and versions | as M5 | T5.2, T5.3, T5.4, T5.5, T6.3 | open | [R] |
| E7 | Retitle and rewrite abstract to reflect the evidence actually found | as M6 | T5.5 | open | [R] |
