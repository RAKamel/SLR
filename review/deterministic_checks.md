# Deterministic factual checks: SLR manuscript

Scope: facts and arithmetic only. No input file was modified. Script used: `C:\Users\Ramy85\AppData\Local\Temp\claude\C--Users-Ramy85-OneDrive---Ajman-University-Courses-DAI701---Research-Methodologies-in-AI-SLR\370bb20d-90a6-4621-a521-6b727dfe0f04\scratchpad\slr_checks.py` (run with `py -3 -I`). Line numbers are 1-based. Source paths are relative to `C:\Users\Ramy85\AppData\Local\Temp\claude\slrreview\`.

## Summary table

| # | Check | Result | Verdict vs handout |
|---|---|---|---|
| 1 | Body words (01-08 + threats, LaTeX-stripped) | 4,245 (01-08) / 4,760 (incl. threats) / 4,781 (incl. section headings) | FAIL (target 8,000-12,000) |
| 2 | Body pages before References | about 11.6 (pp. 1-11 full, p. 12 partial) | FAIL (target 18-30) |
| 3 | Unique cited keys / in .bib / 2024-2026 share | 80 / 80 / 92.5% (74 of 80) | PASS (>=80; >=40%) |
| 4 | Comparison tables / taxonomy figure | 2 comparison tables / 1 taxonomy figure | PASS on count; FAIL on "referenced in text" for both tables |
| 5 | Section order / abstract / keywords | Order matches, Threats placed after Conclusion; abstract 177 words; 5 keywords | PASS (order note) |
| 6 | Category subsections end in critique | All 4 end with a Critique-labelled paragraph | Factual, see section 6 |
| 7 | PRISMA arithmetic | 18 equations, all PASS | PASS |
| 8 | extraction.xlsx | Skipped: openpyxl not installed | Not checked |
| 9 | Placeholder grep | 0 hits for the listed tokens, 1 hit for "AI drafted" | Factual, see section 9 |

## 1. Body word count

Method: comments removed; `\cite`, `\ref`, `\label`, `\input`, `\url`, `\Description` arguments dropped; `\begin`/`\end` lines, tabular column specs, inline math and LaTeX command names removed; argument text of `\textbf`, `\caption`, `\paragraph` etc. kept. A word is any whitespace-separated token containing a letter or digit. Table cell text is included because it sits inline in 05-analysis.tex. Figure files (`figures/*.tex`) are not expanded, so figure label text is not counted.

Order follows `main.tex` `\input` order before `\appendix` (line 85).

| File (main.tex line) | Words |
|---|---|
| sections/01-introduction (55) | 363 |
| sections/02-background (58) | 313 |
| sections/03-methodology (61) | 978 |
| sections/04-taxonomy (64) | 207 |
| sections/05-analysis (67) | 1,032 |
| sections/06-datasets-benchmarks-evaluation (70) | 562 |
| sections/07-open-problems-agenda (73) | 644 |
| sections/08-conclusion (76) | 146 |
| **Subtotal 01-08** | **4,245** |
| sections/threats-to-validity (79) | 515 |
| **Body total incl. threats** | **4,760** |
| `\section` headings (9 headings) | 21 |
| **Body total incl. headings** | **4,781** |

Notes:
- `sections/data-availability.tex` is `\input` after `\appendix` (main.tex line 97), so it is an appendix in the manuscript. Its count is 139 words. It is not in the body total.
- Appendix counts for reference: search strings 2,367; PRISMA checklist 307; QA scores 515; AI-use statement 1,551.
- Cross-check from `paper.txt`: text from the abstract (line 6) to the REFERENCES heading (line 619), with running headers and footers removed, gives 5,332 whitespace tokens. That count includes numeric citation tokens such as `[37,`, table cell text, keywords and the CCS line, so it is an upper bound and is not directly comparable.
- Verdict: 4,245 to 4,781 words against the 8,000 to 12,000 target. FAIL.

## 2. Page count

- Final PDF `src\final\SLR_Submission_Ramy_Kamel_FINAL.pdf`: 30 pages (30 form-feed separators from `pdftotext -layout`). `paper.txt` also ends at page 30 (running header at line 1918).
- Page boundaries are taken from running headers (even pages carry "N Rami Ahmed Kamel"; odd pages carry the title line). Page 12 starts at line 586 and page 13 at line 647.
- REFERENCES heading: `paper.txt` line 619, on page 12.
- Body before the References heading: pages 1-11 in full, plus about 33 of roughly 60 lines on page 12, which is about 11.6 pages.
- References: page 12 (from line 619) to page 16 (before line 921), about 4.5 pages.
- Appendices: start at line 921 ("A SEARCH STRINGS", page 16) and run to page 30, about 14.5 pages.
- Verdict: about 11.6 pages excluding references against the 18-30 target. FAIL.

## 3. References

Method: all `\cite*` commands in `src/latex/**/*.tex` (comments stripped), comma lists split. Keys checked against the four `.bib` files in `src/latex/`. The `.bib` files are byte-identical (MD5) to the copies in `src/bibliography/`.

- `\cite` commands: 108. Unique keys cited: 80. Keys cited but missing from every .bib: 0. Keys in .bib but never cited: 0. The `.bib` files define 80 keys in total, with no key defined in two files.
- Keys defined per file: `included_studies.bib` 60 (all 60 cited); `selected_refs.bib` 12; `background_refs.bib` 8; `refs.bib` 0 (135-byte file).
- Year distribution of the 80 cited keys: 2007 1; 2014 1; 2015 1; 2021 2; 2023 1; 2024 5; 2025 32; 2026 37.
- 2024-2026: 74 of 80 = 92.5%. Handout requires at least 40%. PASS.
- Count: 80 exactly. Handout minimum is 80 (target 100-150). PASS on minimum; below the stated target.
- PDF reference list: entries [1] to [80], 80 entries. Consistent with the 80 cited keys.

## 4. Tables and figures

Source inventory (`file:line`, reachable from `main.tex` unless stated):

| Item | Location | Caption line | Type | In-text reference (`\ref`) |
|---|---|---|---|---|
| Figure 1, `fig:prisma` (PRISMA flow) | sections/03-methodology.tex:31-39 (input of figures/prisma_flow.tex) | 36 | flow diagram | Only from appendix-prisma-checklist.tex:28. Not referenced from the body text. |
| Figure 2, `fig:taxonomy` | sections/04-taxonomy.tex:7-13 (input of figures/taxonomy.tex) | 10 | taxonomy figure | 04-taxonomy.tex:5 (rendered "Figure 2", paper.txt line 262) |
| Table 1, `tab:comparison-1` | sections/05-analysis.tex:27-42 (table*) | 28 | comparison across 6 studies (task, architecture, operational boundary) | 0 references |
| Table 2, `tab:comparison-2` | sections/05-analysis.tex:44-59 (table*) | 45 | comparison across 6 studies (evaluation unit, finding, qualification) | 0 references |
| Table 3, `tab:search-hits` | sections/appendix-search-strings.tex:3 | 3 | database hits (not a cross-study comparison) | 0 references |
| Table 4, `tab:prisma-checklist` | sections/appendix-prisma-checklist.tex:3 | not checked | PRISMA checklist mapping | 0 references |
| Table 5, `tab:qa-scores` | sections/appendix-qa-scores.tex:2 | not checked | QA scores per study | 0 references |
| Table 6, `tab:ai-use` | sections/ai-use-statement.tex:5 | not checked | AI tool roles | 1 reference (ai-use-statement.tex:1) |

Not part of the manuscript:
- `tables/coded_counts.tex` contains seven frequency tables (study type, orientation, task stage, architecture, adaptation, code availability, data availability). It is not `\input` from `main.tex` and does not appear in the PDF.
- `main.tex:20` is the `\comparisontable` macro definition, not a table.

Counts against handout (at least 2 comparison tables and 1 taxonomy figure):
- Comparison tables: 2 (Tables 1 and 2). PASS on count. Neither is referenced in the text (`\ref` count 0). The handout requires tables to be referenced in the text. FAIL on that point.
- Taxonomy figure: 1 (Figure 2), referenced at 04-taxonomy.tex:5. PASS.
- Figure 1 (PRISMA) is not referenced from the body text. Its only reference is in the appendix checklist.

## 5. Section order, abstract, keywords

Order in `main.tex` and in the PDF (paper.txt line of heading):
1. Title and abstract (abstract: paper.txt lines 6-18; no "Abstract" heading in ACM format)
2. Introduction (paper.txt line 25)
3. Background (line 76)
4. Review Methodology (line 113)
5. Taxonomy (line 252)
6. Analysis by Category (line 288)
7. Datasets, Benchmarks and Evaluation (line 360)
8. Open Problems and Research Agenda (line 468)
9. Conclusion (line 550)
10. Threats to Validity (line 567; numbered 9 in the PDF, after Conclusion)
11. References (line 619)
12. Appendices A-E (from line 921)

Match against handout order (Title/abstract, 1 to 8, References): PASS. Threats to Validity is an optional section (handout section 4) placed between Conclusion and References. It is not in the handout's required list.

Abstract: 177 words, from `main.tex` abstract environment and independently from paper.txt. Handout range 150-250. PASS.

Keywords: 5 (`\keywords` in main.tex line 50): Agentic AI; large language models; intrusion detection; incident response; systematic literature review. Handout range 4-6. PASS.

## 6. Category subsections in sections/05-analysis.tex

Each subsection's last prose paragraph contains a "Critique" label. Last sentence, quoted exactly:

- 5.1 Detection, Triage, Investigation, and Reporting (prose lines 5-7; Critique label line 7): line 7: "The verified evidence remains dominated by controlled payloads, curated logs, and offline scoring." (preceded on the same line by "**Critique:** accuracy or graph-quality improvements do not by themselves establish...")
- 5.2 Incident Response, Compliance, and Remediation (lines 11-13; Critique label line 13): line 13: "Corrected text and simulated rewards are useful intermediate evidence, but they should not be reported as demonstrated production remediation."
- 5.3 Offensive and Penetration-Testing Workflows (lines 17-19; Critique label line 19): line 19: "Otherwise a score can obscure whether the model completed a chain autonomously or helped a human complete it."
- 5.4 Cross-Cutting Architecture and Evaluation Patterns (lines 23-25; Critique label line 25): line 25: "**Critique:** cross-paper ranking is not defensible until denominators, stopping rules, human interventions, model versions, costs, and artifact scope are reported consistently."

Each subsection's last prose line is the Critique-labelled paragraph. Note that for 5.1 the Critique label is not at the start of the paragraph; it is at the start of the second sentence of line 7.

## 7. PRISMA arithmetic

Inputs: `src/prisma/prisma_counts.json`, cross-checked against `src/latex/figures/prisma_flow.tex` (n values) and the abstract and methodology text.

| Equation | Values | Result |
|---|---|---|
| Identified, databases = Scopus + IEEE + ACM | 515 + 424 + 37 = 976 | PASS |
| Identified total = databases + citation searching | 976 + 221 = 1,197 | PASS |
| Removed before screening | 263 dup + 0 other + 125 automation + 25 dup = 413 | derived |
| Screened (total) = identified - removed | 1,197 - 413 = 784 | PASS |
| Screened DB = identified DB - duplicates | 976 - 263 = 713 | PASS |
| Screened citation = 221 - 125 - 25 | 71 | PASS |
| Excluded at T/A: DB 364 + citation 53 = 417 | 784 - 417 = 367 sought | PASS |
| Sought DB = screened DB - excluded T/A | 713 - 364 = 349 | PASS |
| Sought citation = 71 - 53 | 18 | PASS |
| Not retrieved: DB 289 + citation 12 = 301 | 367 - 301 = 66 assessed | PASS |
| Assessed DB = sought DB - not retrieved | 349 - 289 = 60 | PASS |
| Assessed citation = sought - not retrieved | 18 - 12 = 6 | PASS |
| Full-text exclusions: DB 3 EC2 + 1 EC5 = 4; citation 2 EC2 = 2; total 6 | 66 - 60 = 6 | PASS |
| Included DB = assessed DB - DB exclusions | 60 - 4 = 56 | PASS |
| Included citation = 6 - 2 | 4 | PASS |
| Included total = assessed total - FT exclusions | 66 - 6 = 60 = JSON `included` | PASS |
| Title/abstract decisions 28 + 657 + 99 = screened | 784 | PASS |

Cross-references in text: abstract gives 784, 367, 301, 66, 60 (main.tex:44), matching the JSON. Methodology gives 784, 515/424/37, 349, 18, 289, 12, 60, 6, 56 and 4 (03-methodology.tex lines 11-27), matching the JSON. Flow figure n values (713, 364, 349, 289, 60, 3, 1; 221, 125, 25, 71, 53, 18, 12, 6, 2) match the JSON. PASS.

Note: the JSON `excluded_full_text_reasons` (3 EC2, 1 EC5) belongs to the database branch and `citation_searching_excluded_reasons` (2 EC2) to the citation branch. The sum of reasons (6) equals the full-text exclusions (6).

## 8. extraction.xlsx

Skipped. `py -3 -I -c "import openpyxl"` raised `ModuleNotFoundError`. No row count, column, blank-cell or study-count checks were run.

## 9. Placeholder grep (all .tex under src/latex, including comments)

Tokens: TODO, ??, XXX, [pending], YOU, placeholder, AI-drafted, AI drafted, drafted by.

- TODO: 0. ??: 0. XXX: 0. [pending]: 0. YOU: 0. placeholder: 0. AI-drafted: 0. drafted by: 0.
- AI drafted: 1 hit, `sections/ai-use-statement.tex:1`. Text: "During finalization, AI drafted portions of the comparative interpretation, critique, research agenda, and synthesis from the verified subset; these passages remain subject to the author's line-by-line validation and should not be represented as unaided author work."

Outside the listed tokens, the phrase "pending" appears in visible text in `figures/taxonomy.tex` (overlay box: "Author-defined overlay levels and study mappings pending verification") and in comments in `sections/04-taxonomy.tex` lines 2 and 15 ("remain provisional", "pending author verification" in line 2 comment).

## Items not checked

- extraction.xlsx (openpyxl missing).
- Table 4 to Table 6 caption line numbers were not extracted (they are in appendix files; the tables are not counted in section 4's caption check).
- Figure internal text (TikZ) not counted in word totals.
