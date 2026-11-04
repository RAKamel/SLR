# Action plan: closing the 30 gaps in the DAI 701 SLR

Built 2026-11-04 from `gaps.html` (Opus 5.5 adjudication, 2026-11-03) and `Tasks.md`.

**Settings you chose:**

| Setting | Your choice |
|---|---|
| Deadline | None fixed. Work is ordered by dependency and priority, with effort estimates. |
| GAP-01 | You write the critique, synthesis, tables and agenda yourself. |
| Library access | None. GAP-04 is handled through open copies plus a sample-based bias test. |

**Target:**
- Move the verdict from *not submittable* (9.0/20; 6.25/20 if credit for the AI-drafted parts is withheld) to *ready with minor fixes*, with no blocker and no major gap open.
- Confirm the result with a second Codex + agy + Claude review run against the same brief (Phase 7).

---

## 1. Ground rules (apply to every task)

**Integrity boundary**

This plan follows the workbook rule: Verify, Attribute, Disclose.

| Who | What they may do |
|---|---|
| **AI tools** | Search and retrieve literature. Run scripts and do arithmetic. Build LaTeX and BibTeX. Extract facts **with page-anchored quotes**. Act as a second rater beside you. Stress-test your text. Edit **your** prose for clarity when you ask. |
| **AI tools must never** | Write critique, synthesis, comparison-table judgments, taxonomy decisions, research gaps or agenda items. |
| **Only you (Rami)** | Every row marked **R** in the owner column. |

**Rules for running the work**
1. **Data before prose.** Fix the corpus (Phases 1–3) before rewriting anything (Phase 5). Otherwise the counts change under your text.
2. **One writer per file.** Codex edits scripts and data. Claude Code edits LaTeX mechanics. You edit prose. Two tools never edit the same file at the same time.
3. **Every AI run is logged** in Appendix E and in the workbook "Use of AI Tools" table: date, tool, model, task, and whether you verified the output. A row turns to **Y** only after you have checked it.
4. **Every AI output gets a check before it lands.** Where possible, a deterministic re-check (Haiku or a script). Otherwise, your read-through.
5. **Windows only.** PowerShell for every command. Quote paths: the folder name contains spaces and an en dash. Python runs as `py -3 -I`.

### Owner and tool legend

| Code | Who / what | Model and effort | Used for |
|---|---|---|---|
| **R** | Rami (author) | n/a | All intellectual work and all final decisions |
| **CC** | Claude Code, orchestrator | Opus 5.5, high effort (max for judging) | Plan tracking, LaTeX/BibTeX mechanics, task briefs, reviewing Codex diffs, commits |
| **CC-S** | Claude Code subagent | Sonnet 5.5, medium | Evidence packs: facts and quotes per study, with no interpretation |
| **CC-H** | Claude Code subagent | Haiku 5.5 | Deterministic checks, counts, rebuilding HTML and PDF reports |
| **CX** | Codex CLI via the `codex-delegate` relay | gpt-6.1-sol: `xhigh` for code, `ultra` for review | Script and data changes (it never commits), independent second rater, adversarial review, reference verification |
| **AG** | agy CLI | `claude-opus-4-6-thinking` once its quota resets (about 2026-11-07); `gemini-3.8-flash-high` until then | Independent second rater and cross-review. Read-only: in print mode it can only read files. Shell, subagents and approvals abort the run. |

### Command templates (PowerShell)

**Codex task, write-capable.** Claude Code reviews the diff and commits.

```powershell
node "$HOME\.claude\skills\codex-delegate\scripts\relay.mjs" --brief "review\briefs\<task>.md" --cd "<repo>" --model "gpt-6.1-sol -c model_reasoning_effort=xhigh"
```

**Codex review or second rater, read-only.**

```powershell
node "$HOME\.claude\skills\codex-delegate\scripts\relay.mjs" --brief "review\briefs\<task>.md" --cd "<staging>" --read-only --skip-git-repo-check --model "gpt-6.1-sol -c model_reasoning_effort=ultra"
```

**agy second rater or review.**
- Run it on a staging copy of the inputs.
- Add these lines to the brief: "Use ONLY your file-reading tool, no shell, no subagents, final answer = full report".

```powershell
agy -p (Get-Content "review\briefs\<task>.md" -Raw) --model claude-opus-4-6-thinking --print-timeout 3600s | Out-File -Encoding utf8 "review\out\<task>_agy.md"
```

If agy returns `RESOURCE_EXHAUSTED`, rerun with `--model gemini-3.8-flash-high` and record the fallback.

### Effort scale

| Size | Author time |
|---|---|
| S | under 2 h |
| M | 2–6 h |
| L | 6–15 h |
| XL | over 15 h |

All estimates are your own time, since the AI time runs in parallel.

---

## 2. Phase map and critical path

| Phase | Goal | Gaps closed | Depends on | Author effort |
|---|---|---|---|---|
| **0** Set-up | Freeze the baseline, branch, AI log and briefs folder | n/a | n/a | S |
| **1** Corpus correctness | Get the right set of included studies | 04, 05, 06, 07, 08, 13 (screening part), 26, 27 | 0 | XL |
| **2** Protocol and provenance | Make the method reproducible and honest | 17, 18, 24, 28 (prep) | 1 | M |
| **3** Extraction and coding | Author-confirmed codes on one unit of analysis | 01 (labels), 13 (extraction part), 14, 15, 16, 19 | 1 | L |
| **4** Taxonomy | Mapped, counted, author-defined taxonomy | 03, 22, 29 | 3 | M |
| **5** Synthesis and writing (author) | Author-written contribution across all studies | 01, 02, 09, 10, 11, 12, 21 | 4 | XL |
| **6** Polish and build | Template, BibTeX, declarations, snapshot | 20, 23, 25, 28, 30 | 5 | S |
| **7** Re-review and sign-off | Independent confirmation that the blockers are closed | all | 6 | S |

**Critical path:** 0 → 1.4 (re-screen) → 1.8 (PRISMA regen) → 3.3 (code confirmation) → 4.2 (taxonomy) → 5.x (writing) → 6 → 7.

**What can run in parallel during Phase 1**
- The Phase 1 retrieval work (1.1, 1.2), which is AI-heavy.
- Your human re-screen (1.4).

---

## 3. Task list

Each task gives: gap(s) · owner · tool/model · steps · output · acceptance check · effort · depends on.

### Phase 0. Set-up

**T0.1 Freeze the baseline and branch**
- **Gaps:** n/a
- **Owner:** CC
- **Steps:**
  1. Tag the current commit `submitted-2026-10-31`.
  2. Create branch `revision-1`.
  3. Unzip `paper_overleaf.zip` into `paper\` as the working source, if it is not already the same.
  4. Copy `extraction.xlsx` to `data\extraction\extraction_v2.xlsx`. All edits happen in v2.
- **Output:** the tag, the branch, and the v2 workbook.
- **Accept when:** `git tag` shows the tag, and a diff of v1 and v2 shows no changes.
- **Effort:** S

**T0.2 Briefs folder and AI log**
- **Gaps:** 01 (Attribute)
- **Owner:** CC
- **Steps:**
  1. Create `review\briefs\` and `review\out\`.
  2. Add an `ai_log.csv` with columns `date, tool, model, effort, task_id, output_path, author_verified(Y/N), note`.
  3. Every later AI run appends a row.
- **Accept when:** the file exists, and T0.1 is logged in it.
- **Effort:** S

**T0.3 Re-tag Tasks.md**
- **Gaps:** n/a
- **Owner:** CC, with R approving
- **Steps:**
  1. Add a "Revision 1" section that links to this plan.
  2. Un-tick the three items the review showed were wrong: Tasks.md:448, :553 and :14.
- **Accept when:** you have read the change and approved it.
- **Effort:** S

### Phase 1. Corpus correctness

**T1.1 Recover open copies of the 301 non-retrieved reports**
- **Gaps:** 04
- **Owner:** CX writes the script; CC-H re-checks
- **Tool/model:** Codex gpt-6.1-sol, xhigh
- **Steps:**
  1. Codex adds `scripts\recover_oa.py`. For each EC6 record in `fulltext_qa` it queries, in order:
     - the OpenAlex `best_oa_location` and all `locations`;
     - Unpaywall;
     - arXiv, matched by title and DOI;
     - the Semantic Scholar `openAccessPdf`;
     - the CORE API;
     - the publisher's open-access proceedings (USENIX, NDSS, ICLR/OpenReview, ACL Anthology, MDPI).
  2. It retries bot-blocked downloads with a browser user agent and backoff, and validates each file as a PDF (`%PDF` header, more than 2 pages).
  3. It writes `data\fulltext\recovered\` and `data\fulltext\oa_recovery_<date>.csv` with columns `record_id, doi, source, url, status`.
  4. It includes an assert-based self-test.
- **Output:** the recovery CSV and the PDFs.
- **Accept when:**
  - CC-H recounts the files and every recovered file opens.
  - **R0035 (Cybench) and R0170 (PentestGPT) are among them.** The judge already found open PDFs of both.
- **Effort:** S (author)
- **Depends on:** 0

**T1.2 Ask the authors for copies of the remaining reports**
- **Gaps:** 04
- **Owner:** R, with CC drafting
- **Steps:**
  1. CC drafts one short, polite template email and a list: the reports still missing after T1.1 that have a corresponding-author email.
  2. **You send the emails** yourself, from your university address.
  3. You log replies in a `request_status` column.
- **Output:** `data\fulltext\author_requests.csv`
- **Accept when:** every request is logged with a date. Replies that arrive before T1.8 are assessed in T1.3.
- **Effort:** S
- **Depends on:** 1.1

**T1.3 Full-text eligibility of the newly recovered reports**
- **Gaps:** 04, 05
- **Owner:** **R** decides; CX and AG are independent second raters
- **Tool/model:** Codex ultra (read-only) and agy Opus
- **Steps:**
  1. You read each **complete** paper and record IC/EC with a page-anchored reason. Use the EC codes in `protocol_criteria.md`.
  2. Codex and agy each rate the same papers blind, from the same brief, and write their decisions to `review\out\`.
  3. CC computes Cohen's κ for you against each AI, using `scripts\kappa.py`. CC lists the disagreements.
  4. **You adjudicate every disagreement.** Your decision is final.
- **Output:** new `fulltext_qa` rows, a κ report, and an adjudication log.
- **Accept when:** every recovered report has your decision, and the κ values are recorded.
- **Effort:** L (about 15–25 min per paper)
- **Depends on:** 1.1

**T1.4 Human re-screen of the AI title/abstract exclusions**
- **Gaps:** 05, 13
- **Owner:** **R** screens; CC prepares the sheet
- **Steps:**
  1. CC exports every record the AIs excluded at title/abstract (screened 784 minus the 367 sought, about 417) into `data\screening\rescreen_v2.xlsx`.
     - Columns: id, title, abstract, venue, year, plus a hidden AI decision.
     - Rows in random order.
  2. **You screen them blind**, recording `include / exclude / maybe` plus an EC code. At about 45–60 s per record this is roughly 6–7 h, so split it into 4 sittings.
  3. CC un-hides the AI decisions. It computes κ and the AI false-exclusion rate with a 95% CI, using `kappa.py` plus a Wilson interval.
  4. Your includes and maybes move to "sought" (they enter T1.1 retrieval, then T1.3).
- **Output:** the re-screen sheet, `rescreen_kappa.md`, and the list of newly sought records.
- **Accept when:**
  - all of about 417 records carry a human decision;
  - the false-exclusion rate and its CI are reported;
  - this replaces the stopped 8-record spot-check.
- **Effort:** L
- **Depends on:** 0
- **Runs in parallel with** T1.1.

**T1.5 Recheck the six full-text exclusions on complete papers (R0057 first)**
- **Gaps:** 06, 26
- **Owner:** **R** decides; CX is the second rater
- **Steps:**
  1. Fetch the complete publisher or accepted versions of R0007, R0057, R0075, R0237, R0717 and R0756. For R0057 that is the IEEE TrustCom 2025 version, DOI 10.1109/trustcom66490.2025.00026.
  2. You re-decide each one on the complete paper and record the page-anchored reason.
  3. Codex rates the same six blind; you adjudicate.
  4. Add an identity check that compares DOI and venue, not only titles: Codex patches the script.
- **Output:** updated `fulltext_qa` rows and an `exclusions_recheck.md`.
- **Accept when:**
  - R0057's status is decided on the TrustCom version;
  - each exclusion has a reason with a page reference;
  - the script self-test covers the case of a preprint vs. its published version.
- **Effort:** M
- **Depends on:** 0

**T1.6 Merge report families (R0276 + R0712)**
- **Gaps:** 07
- **Owner:** CX scripts; **R** confirms the families
- **Steps:**
  1. Codex adds a `study_id` column to `extraction_v2`: a report family shares one study_id.
  2. CC-H lists candidate families across all included and new records, with Codex flagging same-author / same-title-stem pairs. You confirm each one.
  3. R0712 (the RCR report) becomes a companion report of R0276.
  4. Its unique evidence is merged into the R0276 row. You decide which fields.
  5. The QA score is taken once per study.
- **Output:** the study_id mapping and `report_families.md`.
- **Accept when:**
  - the PRISMA flow reports both "N reports" and "M studies";
  - no distribution counts a study twice (CC-H check: group by study_id).
- **Effort:** S
- **Depends on:** 1.5

**T1.7 One rule for human-mediated workflows (R0384 SatGuard vs R0075)**
- **Gaps:** 08
- **Owner:** **R** writes the rule; CC checks it is applied consistently
- **Steps:**
  1. You write one operational rule into `protocol_criteria.md`. It must say whether a human-mediated or advisory workflow with an evaluation counts as an "agent system" under IC/EC2.
  2. CC lists every included or excluded record whose `agent_boundary` field says human-mediated, advisory, or no autonomous controller.
  3. You apply the rule to each one, starting with R0384 and R0075.
  4. If SatGuard leaves the corpus, it also leaves the Section 5 showcase. That feeds Phase 5.
- **Output:** a protocol amendment and the decisions.
- **Accept when:** CC-H confirms that no record's decision contradicts the rule.
- **Effort:** S
- **Depends on:** 1.5

**T1.8 Regenerate PRISMA and the counts**
- **Gaps:** 04, 05, 06, 07, 26
- **Owner:** CX scripts; CC-H re-checks
- **Steps:**
  1. Re-run `scripts\prisma.py` with the new numbers: re-screen includes, recovered reports, the recheck results, report families and the boundary decisions.
  2. Regenerate `prisma_counts.json`, `prisma_flow.tex` and the abstract and methodology numbers.
  3. Add Table "Reports excluded at full text", which cites each excluded report with its EC reason (GAP-26).
- **Output:** the regenerated files.
- **Accept when:**
  - every PRISMA equation passes (CC-H re-runs the 18 checks plus a new reports-vs-studies check);
  - the abstract, Section 3, the figure and the JSON agree.
- **Effort:** S
- **Depends on:** 1.3–1.7

**T1.9 Retrieval-bias test on reports that stay unretrieved**
- **Gaps:** 04
- **Owner:** CX scripts; **R** interprets
- **Steps:**
  1. Codex compares retrieved vs. still-unretrieved records on: year, publisher, venue type, citation count (OpenAlex), and the task keywords in the abstract. It reports a chi-square or Mann-Whitney test per variable.
  2. You screen the **abstracts** of a random sample of 50 still-unretrieved records (seed 701) to estimate how many would probably be eligible.
  3. You write the threats paragraph yourself.
- **Output:** `retrieval_bias.md`
- **Accept when:** the threats section reports the residual non-retrieval rate, the test results and the estimated number of eligible reports missed.
- **Effort:** M
- **Depends on:** 1.8

**T1.10 Hand-check the 27 records for retraction**
- **Gaps:** 27
- **Owner:** CC-H prepares; R confirms
- **Steps:**
  1. CC-H looks up the 27 no-DOI or not-found records on Retraction Watch, Crossref and the publisher pages, and records the evidence URL for each.
  2. You spot-check 5 of them.
  3. Correct `protocol_criteria.md:131` so it matches what was actually done.
- **Accept when:** all 27 are resolved, and the protocol wording is accurate.
- **Effort:** S

### Phase 2. Protocol and provenance

**T2.1 Rewrite the protocol and close the amendments**
- **Gaps:** 24
- **Owner:** **R** rewords; CC lists the changes
- **Steps:**
  1. CC lists every `[YOU]` marker and every stale number (for example "61") in `protocol_criteria.md`.
  2. You reword those passages.
  3. Append dated amendments for: R0075, the re-screen (T1.4), the R0057 recheck, report families, the boundary rule, and the QA anchors (T3.5).
- **Accept when:** a grep finds no `[YOU]` and no stale counts.
- **Effort:** S

**T2.2 Make the citation search reproducible**
- **Gaps:** 18
- **Owner:** CC
- **Steps:**
  1. Add the five seed DOIs, the traversal direction and depth, the filters, and the date to Section 3 and Appendix A.
  2. Write down the Scopus 473 + 42 update and de-duplication recipe.
  3. Take all of this from `data\raw\snowball_*.csv` and `M1_Working.md`.
- **Accept when:** you can rerun `snowball.py` from the documented values and get 221 again. CC-H checks this.
- **Effort:** S

**T2.3 Specify the narrative-synthesis methods (PRISMA items 13a–f and 20a–d)**
- **Gaps:** 17
- **Owner:** **R** decides the method; CC fills the checklist mechanics
- **Steps:**
  1. You decide how studies are grouped for synthesis, how they are tabulated, how heterogeneity is described, and which sensitivity check you run. For example: "conclusions re-stated excluding QA < 2.5".
  2. CC updates `appendix-prisma-checklist.tex` item by item, with section pointers.
- **Accept when:** no checklist item reads only "Narrative" or "Provisional".
- **Effort:** S
- **Depends on:** 3.5

### Phase 3. Extraction and coding

**T3.1 Separate primary studies from surveys and frameworks**
- **Gaps:** 14
- **Owner:** CX scripts; **R** confirms the strata
- **Steps:**
  1. Add a `stratum` column: primary-empirical / survey-SLR / conceptual-framework.
  2. In survey rows, any field about the survey's own tooling must describe what the *surveyed* systems do. Examples: R0740's "Claude 3.5 Sonnet for screening" and its own Zenodo artifact. You recode those cells.
  3. Add the missing `problem` field (handout §5).
  4. Every distribution reports primary and secondary studies separately.
- **Accept when:** CC-H confirms that no survey row's `llm_used` or `code_availability` cell describes the review's own tooling.
- **Effort:** M
- **Depends on:** 1.8

**T3.2 Split the architecture variable**
- **Gaps:** 15
- **Owner:** **R** decides; CX does the mechanics
- **Steps:**
  1. Replace `architecture` with `focal_architecture` and `comparator_architecture`.
  2. Recode the "mixed" rows, starting with CurriculumPT (R0320), R0484 and R0322.
- **Accept when:** CC-H confirms that no row is coded "mixed" only because of its baseline.
- **Effort:** S
- **Depends on:** 3.1

**T3.3 Confirm all 420+ final codes yourself, with evidence packs**
- **Gaps:** 01, 13, 19
- **Owner:** **R** confirms; CC-S prepares the packs
- **Steps:**
  1. CC-S (Sonnet) builds one evidence pack per study, `data\extraction\packs\<study_id>.md`. For each of the 7 codes it gives the current value and 1–3 **verbatim quotes with page numbers** from the full text. **It gives facts only, no interpretation.**
  2. CC-H spot-checks that 10% of the quotes really appear at the cited page.
  3. You confirm, change or reject each code, and set `coded_by = author` or `author (changed from AI)`. The old "(you" label is removed from every cell you did not confirm (GAP-01, Attribute).
  4. Hold-out validation (GAP-19):
     - Before opening any pack, you **blind-code 6 random studies** (seed 701) from the full text alone.
     - CC computes κ for you against the AI codes per variable.
     - If κ < 0.6 on any variable, you refine that definition in the codebook and re-check the affected studies.
- **Output:** the packs, the confirmed codes in `extraction_v2`, and `codebook_validation.md`.
- **Accept when:**
  - 100% of the code cells say `coded_by = author*`;
  - the κ per variable is reported;
  - the codebook is frozen with a date.
- **Effort:** L (about 10–15 min per study)
- **Depends on:** 3.1, 3.2

**T3.4 Gap notes and annotated bibliography (author only)**
- **Gaps:** 01, 11
- **Owner:** **R**
- **Steps:**
  1. Fill `my_gap_note` for the 59 empty rows and `annotated_bib` for all 60 rows (2–3 lines each).
  2. You will use these later as the raw material for Section 7.
  3. AI may only check spelling, on request.
- **Accept when:** no blank cells remain. CC-H counts them.
- **Effort:** L

**T3.5 QA anchors per study type, and how QA is used**
- **Gaps:** 16
- **Owner:** **R** defines the anchors; CX re-scores the arithmetic
- **Steps:**
  1. Write Y/P/N anchors for each of the 4 QA items, separately for each stratum.
  2. Re-score where the anchors change a judgment.
  3. Decide how QA enters the synthesis. For example, every claim in Section 5 states the QA range of its evidence, plus the sensitivity check from T2.3.
- **Accept when:** the protocol holds the anchors, and `make_tables.py` regenerates the QA table.
- **Effort:** M
- **Depends on:** 3.1

### Phase 4. Taxonomy

**T4.1 Define the overlay levels and the axis rules**
- **Gaps:** 03, 29
- **Owner:** **R**
- **Steps:**
  1. You define the autonomy/oversight overlay levels: names, an operational definition for each, and a decision rule per level.
  2. You state how a stage that is inherently offensive, such as offensive/pentest, relates to the orientation axis, and give multi-label rules.
  3. Then you code the overlay level for every study, using the T3.3 packs as evidence.
  4. AI can only stress-test the definitions (T4.3).
- **Accept when:** the codebook contains the levels, and every study has an overlay code with `coded_by = author`.
- **Effort:** M
- **Depends on:** 3.3

**T4.2 Generate the mapped taxonomy figure and count tables**
- **Gaps:** 03, 22
- **Owner:** CX scripts; CC wires the LaTeX
- **Steps:**
  1. Extend `make_tables.py` to emit a TikZ taxonomy that puts study counts and citation keys in each cell (stage × orientation, overlay shown as a marker), plus `coded_counts.tex` regenerated from the confirmed codes.
  2. CC adds `\input{tables/coded_counts}` and the figure. **The empty cells are listed explicitly** as input to T5.4.
  3. Generating this is mechanical, because all the content comes from your confirmed codes.
- **Accept when:**
  - the cell counts sum to the number of studies, counting multi-labels as stated;
  - CC-H re-checks the counts against the xlsx;
  - the abstract and contributions now match what is delivered (GAP-22).
- **Effort:** S (author)
- **Depends on:** 4.1

**T4.3 Adversarial test of the taxonomy**
- **Gaps:** 03, 29
- **Owner:** CX and AG, read-only; **R** responds
- **Steps:**
  1. Both models get the codebook, the figure and 10 random packs. They try to break the taxonomy: studies that fit no cell, studies that fit two, overlapping definitions.
  2. They report problems only. They do not propose a replacement taxonomy.
  3. You decide what to change.
- **Accept when:** every reported issue has your written disposition.
- **Effort:** S
- **Depends on:** 4.2

### Phase 5. Synthesis and writing (author-written)

> The rule for this phase: **you write the text.**
> - The AI prepares evidence (5.1).
> - It critiques your drafts (5.6).
> - It edits for clarity only on request, in tracked changes you accept line by line (5.7).
>
> Every AI-drafted passage in the current manuscript is **deleted, not edited**:
> - Section 2 (except the parts you wrote), Sections 3, 5 and 6, the Tables 1–2 judgments, Section 7, Section 8, the threats section, data availability and the abstract;
> - `ai-use-statement.tex:36,:39` lists them.
>
> You rewrite each one from your own notes. This is what clears GAP-01.

**T5.1 Category evidence dossiers**
- **Gaps:** 02, 09
- **Owner:** CC-S builds; CC-H checks
- **Steps:**
  1. For each taxonomy category, CC-S assembles a dossier from the **confirmed** codes and packs:
     - the studies in that category, with their stratum and QA;
     - the reported metrics with verbatim numbers and page references;
     - the datasets, environments and baselines;
     - the contradictions **between reported numbers**, quoted side by side;
     - the evidence type (advice / corrected artifact / simulated outcome / executed action).
  2. **No conclusions, no "this suggests".**
  3. CC-H verifies every number against the source.
- **Accept when:** every included study appears in at least one dossier, and every number has a page reference.
- **Effort:** S (author)
- **Depends on:** 4.2

**T5.2 Rewrite Section 5, category by category**
- **Gaps:** 01, 02, 12
- **Owner:** **R**
- **Steps:**
  1. For each category:
     - write a subsection that covers *all* its studies (grouped, not listed one by one);
     - state the trends, compare the approaches, and explain the contradictions;
     - end with your critique;
     - state the rule you used to pick the illustrative cases you discuss in depth.
  2. Target 6–12 pp in total.
- **Accept when:**
  - CC-H confirms that every included study is cited in Section 5 or 6;
  - the section is between 6 and 12 pp;
  - each subsection ends in critique.
- **Effort:** XL
- **Depends on:** 5.1

**T5.3 Rebuild the comparison tables (Tables 1–2+)**
- **Gaps:** 01, 02, 20
- **Owner:** **R** designs the tables and makes the judgments; CC does the LaTeX
- **Steps:**
  1. You choose the comparison dimensions and fill in the judgment cells, for example strengths and limitations.
  2. CC can pre-fill only factual columns from the confirmed codes, such as model, environment and metric.
  3. Every table is cited in the text with `\ref` (GAP-20).
- **Accept when:**
  - the tables cover the corpus (all studies, or every category with an explicit rule);
  - CC-H finds a `\ref` for each table and figure.
- **Effort:** L
- **Depends on:** 5.1

**T5.4 Rewrite Sections 6 and 7 from the corpus**
- **Gaps:** 01, 09, 11
- **Owner:** **R**; CC-S builds the inventory
- **Steps:**
  1. Section 6. CC-S builds a factual inventory table of datasets, environments, metrics and baselines across all studies. It must include MHBench, CyberDefBench, the scambaiting dataset and the IHEP SOC deployment. You write the analysis around it.
  2. Section 7. You derive each gap from:
     - the empty and thin taxonomy cells (T4.2);
     - your critiques in Section 5;
     - your gap notes (T3.4).
  3. Give each gap its supporting and its **contrary** evidence (for example the IHEP deployment), and a priority. Ground or drop the fairness direction.
  4. Answer RQ1–RQ5 explicitly from the confirmed fields (GAP-09).
- **Accept when:**
  - each agenda item cites at least 2 studies, or a named empty cell;
  - each RQ has an explicit answer paragraph;
  - Section 7 is 2–3 pp.
- **Effort:** L
- **Depends on:** 5.2

**T5.5 Positioning, the introduction, and the remaining sections**
- **Gaps:** 01, 10, 21, 12
- **Owner:** **R**
- **Steps:**
  1. Background. Compare explicitly against R0740 (the 2026 SLR of LLM agents for cybersecurity) and R0735 (the agentic-AI IoT survey). State what this review adds, against both.
  2. Cite the "benchmarks saturating / regulators act on numbers" claim, or narrow it. CC searches Scite/Consensus for candidate evidence **with DOIs**, and you choose.
  3. Rewrite Sections 2, 3 (trimmed to 1–1.5 pp), 8, threats and data availability, and the abstract last.
- **Accept when:**
  - the body is between 8,000 and 12,000 words and between 18 and 30 pp, excluding references and appendices (CC-H measures this);
  - the per-section allocations are met.
- **Effort:** L
- **Depends on:** 5.2–5.4

**T5.6 Adversarial review of your draft**
- **Gaps:** 02, 09, 11
- **Owner:** CX (ultra) and AG, read-only; **R** responds
- **Steps:**
  1. Both models get your Sections 4–7 and the dossiers. They hunt for:
     - claims the evidence does not support;
     - misquoted numbers;
     - missing studies;
     - overclaiming.
  2. They report problems only, with no rewritten text.
  3. You fix the text yourself.
- **Accept when:** every issue has your disposition (fixed / rejected, with reason).
- **Effort:** M
- **Depends on:** 5.5

**T5.7 Clarity edit (optional)**
- **Gaps:** 12
- **Owner:** CC, only on your request
- **Steps:**
  1. Copy-edit for grammar and clarity, as tracked changes, a diff per section.
  2. No new claims, citations or arguments.
  3. You accept or reject each change.
- **Accept when:** a diff review shows no added claim (CC-H flags any new `\cite` or any new number).
- **Effort:** S

### Phase 6. Polish and build

**T6.1 BibTeX and references**
- **Gaps:** 23
- **Owner:** CX; CC-H
- **Steps:**
  1. Split the Sharma/Verma author field.
  2. Run the reference verifier (`verify_bibtex`, or Codex web checks) on **all** cited entries: title, authors, year, venue and DOI.
  3. Correct any mismatch from the retrieved record only.
  4. Expect more than 80 references once all studies are cited in the body. Target 100+.
- **Accept when:** 100% of entries are verified or flagged with a reason, and the recency share is reported.
- **Effort:** S

**T6.2 Declarations, template and cleanup**
- **Gaps:** 25, 30, 20
- **Owner:** **R** writes the declarations; CC does the mechanics
- **Steps:**
  1. Add the Funding/Support and Competing-interests statements (state "none" where true).
  2. Remove the template guidance comments and the stale status comments from all `.tex` files.
  3. Make sure every figure and table is cited in the body.
- **Accept when:** a grep for `% Must contain` and `pending author` finds nothing, and PRISMA checklist items 25 and 26 are filled.
- **Effort:** S

**T6.3 Update the AI-use disclosure**
- **Gaps:** 01
- **Owner:** **R** writes; CC compiles `ai_log.csv` into a table
- **Steps:**
  1. Rewrite Appendix E so it truthfully says the critique, synthesis, tables and agenda are author-written.
  2. List each AI task in this revision from the log.
  3. Fill the workbook "Use of AI Tools" table, including the review-run rows from `gaps.html` §9.
- **Accept when:**
  - every `ai_log` row appears;
  - no row says "Y" without your check;
  - you can sign the workbook declaration truthfully.
- **Effort:** S

**T6.4 Build, snapshot, package**
- **Gaps:** 28
- **Owner:** CC; CC-H
- **Steps:**
  1. Compile the PDF and run the full set of deterministic checks (word and page counts, refs, PRISMA, `\ref`s, placeholders).
  2. Tag `revision-1-final`, and optionally deposit on Zenodo for a DOI.
  3. Cite the tag or DOI in the data-availability statement.
  4. Rebuild the Overleaf zip and the Moodle bundle with SHA-256 hashes.
- **Accept when:** every check passes, and the snapshot reference in the PDF resolves.
- **Effort:** S

### Phase 7. Re-review and sign-off

**T7.1 Independent re-review**
- **Gaps:** all
- **Owner:** CX (ultra) and AG (Opus), then a CC (Opus max) judge
- **Steps:**
  1. Rerun `review\brief.md` unchanged on the new PDF and source. It stays blind to this plan and to Tasks.md.
  2. The judge adjudicates and writes `gaps_v2.html`, with a diff against the 30 gaps here.
- **Accept when:**
  - no blocker and no major gap remains open;
  - the rubric estimate is 15/20 or higher;
  - the flagship score is −1 or better.
- **Effort:** S
- **Depends on:** 6

**T7.2 Author sign-off**
- **Gaps:** 01
- **Owner:** **R**
- **Steps:**
  1. Read the final PDF in full.
  2. Mark the `ai_log` rows as verified.
  3. Sign the workbook declaration.
  4. Submit, or share with Prof. Al-Naymat.
- **Effort:** M

---

## 4. Traceability: every gap → task

| Gap | Severity | Title | Tasks | Owner of the decisive step |
|---|---|---|---|---|
| GAP-01 | blocker | AI-drafted intellectual contribution | T3.3, T3.4, T5.2–T5.5, T6.3, T7.2 | R |
| GAP-02 | blocker | Synthesis covers 6 of 60 | T5.1, T5.2, T5.3 | R |
| GAP-03 | blocker | Taxonomy unmapped, overlay undefined | T4.1, T4.2, T4.3 | R |
| GAP-04 | blocker | 82% not retrieved | T1.1, T1.2, T1.3, T1.8, T1.9 | CX + R |
| GAP-05 | blocker | AI screening kept after the audit threshold | T1.4, T1.3 | R |
| GAP-06 | major | R0057 and the excerpt-based exclusions | T1.5, T1.8 | R |
| GAP-07 | major | R0276/R0712 double count | T1.6, T1.8 | R + CX |
| GAP-08 | major | SatGuard vs R0075 boundary | T1.7 | R |
| GAP-09 | major | RQs unanswered; no Section 6 inventory | T5.1, T5.4 | R |
| GAP-10 | major | Closest surveys unused | T5.5 | R |
| GAP-11 | major | Agenda not taxonomy-derived | T3.4, T4.2, T5.4 | R |
| GAP-12 | major | Body length | T5.2–T5.5, T5.7 | R |
| GAP-13 | major | Reliability and adjudication | T1.3, T1.4, T3.3 | R |
| GAP-14 | major | Mixed units of analysis | T3.1 | R + CX |
| GAP-15 | minor | Architecture variable | T3.2 | R |
| GAP-16 | minor | QA generic and unused | T3.5, T2.3 | R |
| GAP-17 | minor | Narrative-synthesis methods | T2.3 | R + CC |
| GAP-18 | minor | Citation search not reproducible | T2.2 | CC |
| GAP-19 | minor | No pilot / codebook unvalidated | T3.3 (hold-out) | R |
| GAP-20 | minor | Tables and figure not cited | T5.3, T6.2 | CC |
| GAP-21 | minor | Uncited framing claims | T5.5 | R |
| GAP-22 | minor | Contributions overclaimed | T4.2, T5.5 | R |
| GAP-23 | minor | Malformed author field | T6.1 | CX |
| GAP-24 | minor | Stale protocol | T2.1 | R |
| GAP-25 | minor | Declarations missing | T6.2 | R |
| GAP-26 | minor | Full-text exclusions not cited | T1.5, T1.8 | CC |
| GAP-27 | minor | 27 retraction records | T1.10 | CC-H + R |
| GAP-28 | minor | Snapshot not immutable | T6.4 | CC |
| GAP-29 | minor | Axis overlap | T4.1, T4.3 | R |
| GAP-30 | minor | Template comments | T6.2 | CC |

---

## 5. Effort summary (author time)

| Phase | Author hours (estimate) |
|---|---|
| 0 Set-up | 0.5 |
| 1 Corpus correctness | 25–40 (re-screen about 7, full-text eligibility of recovered papers about 10–20, rechecks and rules about 5) |
| 2 Protocol and provenance | 3–5 |
| 3 Extraction and coding | 20–30 (code confirmation about 12–15, gap notes and annotations about 6–8, QA anchors about 3) |
| 4 Taxonomy | 4–6 |
| 5 Synthesis and writing | 35–55 |
| 6 Polish and build | 3–4 |
| 7 Re-review and sign-off | 3–4 |
| **Total** | **about 95–145 author hours** |

The AI runs add wall-clock time but not your time. Phase 1 retrieval and your re-screen run in parallel.

---

## 6. Risks and their mitigation

| Risk | Mitigation |
|---|---|
| The re-screen or recovery adds many new includes, which inflates the Phase 3 and 5 workload | Set a cut-off date for new records after T1.8. Anything later goes to a "studies awaiting classification" list, which PRISMA allows. |
| agy's Opus quota is exhausted again | Fall back to Gemini 3.8 Flash High and record it. For decisive second-rater work, prefer Codex ultra. |
| agy print mode aborts on a tool approval | Read-only briefs only. Stage the inputs as plain text, and never ask it to run shell commands or spawn subagents. |
| Tools write to the same file | One writer per file (rule 2). Codex only via the relay, which never commits. Claude Code reviews and commits. |
| AI text creeps back into the manuscript | T5.7 diff check for new claims. T6.3 disclosure audit. T7.1 blind re-review. |
| Many studies remain unretrieved, even with no library access | Quantify the bias (T1.9) and state the residual limitation plainly. Do not claim coverage that has not been achieved. |
| Instructor rules change | Before Phase 5, confirm with Prof. Al-Naymat that the revision path is accepted (optional email; you send it). |

---

## 7. Use of AI Tools rows for this plan

| Date | Tool | Task | Verified? |
|---|---|---|---|
| 2026-11-04 | Claude Code (Opus 5.5) | Built this action plan from the adjudicated gaps; makes no intellectual decisions on the paper | N (pending author review) |
