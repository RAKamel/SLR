# What R must do to finish Revision 2 (deadline 2026-12-07)

Supersedes `R_steps_5-10_2026-12-05.md`. Data work is finished and frozen; everything below needs you
(your judgement, your words, or your login). Claude Code does not write the taxonomy, critique, gaps,
synthesis, abstract or response arguments (integrity rule). After each step, send the trigger phrase in
**bold** and Claude Code checks numbers, builds the PDF and commits.

Estimated total: 9–12 hours. Suggested order: A → B → C → D → E → F → G → H → I → J.

---

## The frozen numbers (use these everywhere; never type an old number)

| Item | Database branch | Citation searching | Total |
|---|---|---|---|
| Identified | 976 (Scopus 515, IEEE 424, ACM 37) | 221 | 1197 |
| Removed before screening | 264 duplicates | 125 automation + 25 duplicates | 414 |
| Screened (title/abstract) | 712 | 71 | 783 |
| Excluded at title/abstract | 327 | 45 | 372 |
| Sought for retrieval | 385 | 26 | 411 |
| Not retrieved | 236 | 8 | 244 (59.4%) |
| Assessed in full text | 149 | 18 | 167 |
| Excluded at full text | 30 (EC1 2, EC2 17, EC4 11) | 7 (EC1 1, EC2 4, EC4 1, EC5 1) | 37 |
| **Included** | 119 | 11 | **130 reports = 129 studies** (R0712 is a companion report of R0276) |

Corpus (130 reports, `review/out/analysis_summary.md`):
- **Study type:** 94 empirical, 21 review, 8 conceptual, 7 benchmark.
- **Orientation:** 66 defensive, 48 dual, 16 offensive.
- **Architecture:** 60 multi-agent, 39 single-agent, 17 mixed, 14 not applicable.
- **Adaptation:** 128 prompting, 83 RAG, 33 fine-tuning, 15 RL.
- **Code available:** 46 with a URL.
- **Autonomy and the QA ≥ 3 subset:** in `analysis_summary.md`.
- **Second coder:** 25 reports (20%, seed 701), exact match 259/300 (86%), κ by field in `analysis_summary.md`. The κ is computed before reconciliation; 41 disagreements were reconciled and 33 codes changed.
- **Non-retrieval bias** (`data/extraction/retrieval_bias.md`): retrieved and unretrieved reports do not differ by year (p = 0.74). Retrieved reports are cited more (median 4 vs 0, p < 0.001). Say this in the threats section.

Open the files above to confirm any number before you type it.

---

## A. Check what Claude Code did for you (30 min)

1. Open `data/screening/protocol_criteria.md`, scroll to **"Amendment 2026-12-06"**. Read every bullet;
   reword it in your own words. Delete the heading phrase "recorded by Claude Code; wording to be revised by the
   author" once you have reworded it.
2. Open `paper/included_studies.bib`. Spot-check 5 of the new entries (the ones after R0200) against the
   paper PDFs: title, first author, year, venue. Tell Claude Code about any wrong one.
3. Open `data/extraction/extraction_v2.xlsx` → sheet `final_codes`. Filter column `note` for "reconciled".
   Check 3 rows show the code you and Ebraheem agreed.
4. In `review/ai_log.csv`, set `author_verified(Y/N)` to `Y` on the 2026-12-06 rows you have now checked.

Send: **"A done"** (or list problems).

## B. Fix the old numbers in the existing text (45 min)

In Overleaf (or in `paper/` here), change only numbers and the sentences that depend on them:

| File:line | Now says | Change to |
|---|---|---|
| `main.tex:44` (abstract) | 784 screened, 367 sought, 301 not retrieved, 66 assessed, 60 included | rewrite completely in step E |
| `sections/03-methodology.tex:17` | old dedup/screening counts | 783 screened (712 + 71) |
| `sections/03-methodology.tex:21` | AI-screening description | describe what actually decided: your blind title/abstract re-screens (rescreen v2/v3) + overrides; AI as second rater only |
| `sections/03-methodology.tex:25` | 349 + 18 sought, retrieval stopped after open-access pass | 385 + 26 = 411 sought; four retrieval rounds (open access, institutional, preprint / accepted-manuscript stand-ins per the 19 Nov rule, round 4); frozen 2026-12-06; 244 not retrieved |
| `sections/03-methodology.tex:27` | full-text decisions on 7000+2000-character excerpts, 65 reports | all 167 assessed on complete full texts, decided by you; Codex/agy suggestions shown after blind decisions |
| `sections/03-methodology.tex:37` (`\Description`) | 784 / 367 | 783 screened, 411 sought, 244 not retrieved, 167 assessed, 130 reports / 129 studies |
| `sections/threats-to-validity.tex:4` | 301 of 367 (82.0%) | 244 of 411 (59.4%); add the bias-test result |
| `sections/08-conclusion.tex:1` | old framing | rewrite in step E |
| `sections/ai-use-statement.tex:41,45` | "two-AI complete-paper review", unresolved verification | rewrite in step F |

Add to methodology (new sentences you write): the second-coder procedure (Ebraheem Fawzy, 20% random
sample, seed 701, κ per field, reconciliation of 41 disagreements), the autonomy scale (from
`review/autonomy_scale.md`, your Step 6), and the primary/secondary split (21 reviews coded `secondary`).

Send: **"section 3 ready"**.

## C. Write Sections 4–7 (5–7 hours; this is the core, your own synthesis)

General rules (from the handout and the reviewer):
- Every category section ends in **critique**, not a list of papers (what is weak, what is missing, why).
- Report **corpus-level counts** per RQ (reviewer M2, E5). Count **primary studies only** for findings;
  report the 21 reviews separately (M7).
- Use QA: state each key finding for all studies **and** for the QA ≥ 3 subset (R3); give a simple certainty
  rating per key conclusion, for example high / moderate / low with one-line reason (R4).
- Cite included studies with their keys `\cite{R####_...}` (see `paper/included_studies.bib`).

Ready-made tables/figures you can insert (generated from your codes; add the line where you want it):

| What | LaTeX line |
|---|---|
| Frequencies per RQ field | `\input{tables/rq_frequencies}` |
| Task × year | `\input{tables/task_by_year}` |
| Task × architecture | `\input{tables/task_by_architecture}` |
| Task × autonomy level | `\input{tables/task_by_autonomy}` |
| Task × orientation | `\input{tables/task_by_orientation}` |
| Evidence map (R2) | `\input{figures/evidence_map}` |
| Taxonomy figure (exists) | `figures/taxonomy.tex` — update its labels to your final codebook |

**Section 4 Taxonomy** (`04-taxonomy.tex`):
1. Present your taxonomy dimensions: task stage, orientation, architecture, adaptation, autonomy level (L0–L4), action boundary (R1).
2. Give a one-line definition and coding rule for each label (m6), from your codebook / `autonomy_scale.md`.
3. Say how many studies fall in each label, using `rq_frequencies`.
4. Update `figures/taxonomy.tex` so it shows the counts.

**Section 5 Analysis by category** (`05-analysis.tex`, the core):
1. One subsection per task stage (offensive/pentest, detection, triage, threat hunting, CTI, IR planning, remediation, forensics/reporting).
2. In each: what the agents do, the autonomy level and action boundary, the evidence quality, and contrasts between studies.
3. End each subsection with your critique.
4. Keep the comparison tables (at least 2 of your own); check that the Table 1 rows align (m7).

**Section 6 Datasets, benchmarks, evaluation** (`06-datasets-benchmarks-evaluation.tex`):
1. Which datasets and environments the studies use, and which metrics.
2. Artifact availability for the whole corpus: 46 with a code URL, data counts in `analysis_summary.md` (m8).
3. Your critique of evaluation practice.

**Section 7 Open problems and agenda** (`07-open-problems-agenda.tex`):
1. The research gaps that come out of Sections 5–6, each tied to the evidence (counts, cells empty in the evidence map).
2. A concrete agenda.

Also do (in Section 2, `02-background.tex:3`): the **comparison table against prior reviews [24][27][34][65][74][76]** (m2).
- Claude Code can fill the factual columns (year, scope, years covered, number of studies, method) from the papers if you say **"fill prior-review facts"**.
- You write the "what our review adds" column.

Send: **"section 4 ready"**, **"section 5 ready"**, **"section 6 ready"**, **"section 7 ready"** (one at a time is fine).

## D. Smaller reviewer points (45 min)

| ID | What to do | Where |
|---|---|---|
| m1 | Cite a source for "regulators and SOC teams already act on their numbers", or delete it | `01-introduction.tex:10` |
| m3 | One paragraph: why 2020 start (first LLM-agent work), and the effect of adding SOC/vulnerability/exploit/CTF terms. If you did not run that test, say so as a limitation | `03-methodology.tex:5,11` |
| m4 | Explain how the 5 snowballing seed papers were chosen | `03-methodology.tex:15` |
| m5 | Title/abstract exclusion reasons by criterion (327 database, 45 citation). Ask Claude Code **"TA reasons"** for the counts by EC | `03-methodology.tex:23` |
| m9 | Included studies marked or listed separately in references | tell Claude Code **"split bibliography"** (mechanics only) |
| m11 | Already done (Funding: none; Competing interests: none) | `main.tex` |
| m12 | Decide: anonymise repository link? (yes if double-blind) | `data-availability.tex:1` |
| m13 | Your author name exactly as you want it | `main.tex:37` |
| m15 | Remove repeated process caveats from results; keep them once in threats | 04, 05, 06, 08 |
| R5 | Move the long AI log, the full QA table and the search strings to supplementary material (keep a short statement in the paper) | `main.tex:85-106` |

## E. Title, abstract, keywords, conclusion (1 hour)

1. **Title** (M6, E7): drop "autonomous incident response" unless your evidence shows it. Match it to what the 130 studies actually show.
2. **Abstract** (`main.tex:44`):
   - 150–250 words.
   - Structure: background → method (databases, dates, 783 screened, 167 assessed, 130 reports / 129 studies, second coder, κ) → one result sentence per RQ with numbers → main gap → conclusion.
   - No process caveats beyond one clause.
3. **Keywords**: 4–6 (`main.tex:50`).
4. **Conclusion** (`08-conclusion.tex`): answer each RQ in one or two sentences with numbers; limitations in one sentence; agenda in one sentence.

Send: **"abstract ready"**.

## F. Threats to validity and AI-use statement (45 min)

1. `threats-to-validity.tex`:
   - non-retrieval (244/411, the bias test: citations differ, year does not);
   - stand-in versions (preprints / accepted manuscripts);
   - single first-author screening with a 20% second coder;
   - κ lowest for orientation (0.58), QA2 (0.42) and QA4 (0.45);
   - QA1 κ = 0.00 despite 24/25 agreement (prevalence paradox);
   - search terms;
   - AI assistance.
2. `ai-use-statement.tex` (M5, E6): replace the long log with a short statement in your words:
   - which tools and versions (Codex / GPT, Antigravity / Gemini, Claude Code, Claude Opus 5.5);
   - what for (second rater, code suggestions shown after your blind decisions, scripts, BibTeX retrieval, LaTeX mechanics);
   - that you made all decisions and verified everything;
   - where the full log is (`review/ai_log.csv`, supplementary).

Send: **"threats ready"**, **"ai statement ready"**.

## G. Response letter (1.5 hours)

1. Open `review/response_matrix.md`.
2. For each row (M1–M8, m1–m15, R1–R5, E1–E7), replace `[R]` with your response:
   - what you changed;
   - where (section and page in the new PDF);
   - for points you did not fully meet (for example M1's 5–10% target: you reached 59.4% not retrieved), why, and what you did instead (four retrieval rounds, stand-in rule, bias test).
3. Set `Status` to `done` / `partly` / `not done`.

Send: **"letter ready"**. Claude Code then checks every file:line and number against the final PDF, and turns the matrix into a LaTeX/PDF letter (formatting only).

## H. Workbook (Word, by hand, 45 min)

Open `DAI701_SLR_Project_Workbook.docx` in Word (do not let any script rewrite it):
1. Fill §3 corpus counts and §4.4 PRISMA flow with the frozen numbers above. They must match: screened = identified − removed; included = assessed − excluded.
2. Fill §4.5 exclusion reasons: EC1 3, EC2 21, EC4 12, EC5 1 = 37.
3. Fill the **"Use of AI Tools"** table from `review/ai_log.csv`: one row per tool/task, with the verified column.

Send: **"workbook done"** (Claude Code re-checks the arithmetic by reading it).

## I. Final build and bundle (Claude Code, after you send "build final")

Claude Code will:
1. Check every number in the PDF against `prisma_counts.json` and `analysis_summary.md`.
2. Build the final PDF and `paper_overleaf.zip`.
3. Update `scripts/make_moodle_bundle.ps1`, which still lists the old `extraction.xlsx`: it will take `extraction_v2.xlsx`, `record_status.csv`, `retrieval_bias.md`, the response letter and the PRISMA checklist.
4. Build the bundle, then show you the file list and checksums.

## J. Submit (you, 20 min)

1. Upload the Overleaf project, or replace its files with `paper_overleaf.zip`. Recompile there and check the PDF looks the same.
2. Share the Overleaf project with Prof. Al-Naymat (Share → his email).
3. On Moodle upload:
   - the final PDF;
   - the `.bib` files;
   - the extraction spreadsheet (`extraction_v2.xlsx`);
   - the PRISMA diagram and checklist;
   - the AI-use disclosure;
   - the response letter.

   Use the bundle zip if Moodle accepts one file.
4. Send **"submitted"**.
