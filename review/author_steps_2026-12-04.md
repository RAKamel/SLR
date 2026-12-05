# What R still has to do (review of 2026-12-04)

Repo state: branch `revision-1`, HEAD `11c187e` (2026-11-24). Nothing has changed since then. The 2026-11-30 deadline has passed.

## Where things stand

| Area | State | Source |
|---|---|---|
| Professor's review | Major Revision, 52/100. 33 points mapped; **all still "open"** | `review/response_matrix.md` |
| Corpus (record level) | 783 screened → 411 sought → **356 not retrieved (87%)** → 55 assessed → **51 reports / 50 studies included** | `data/prisma_counts.json`, `data/screening/record_status.csv` |
| New full texts (Revision 2) | 104 downloaded (53 published, 51 preprint stand-ins), 104 evidence packs, quotes verified. **0 of 104 decided** | `data/extraction/ft_round3_decisions.xlsx`, `data/extraction/packs/` |
| Non-retrieval after the 104 | about **252 / 411 (61%)**. The target was under 10%. Remaining blockers: IEEE conference papers outside the subscription, ScienceDirect checks, and author requests (T1.2) never sent | `data/fulltext/uni_access_2026-11-24_summary.md` |
| Version rule (preprints allowed, 2026-11-19) | Decided, but **not yet written into the protocol** | `data/screening/protocol_criteria.md` |
| Hold-out blind coding (6 studies) | **0 cells filled** | `data/extraction/holdout_coding.xlsx` |
| Code confirmation (7 codes × included) | Not started. Four known mismatches: R0440, R0447, R0703, R0249 | `data/extraction/packs/` |
| 13 newer includes (from 2026-11-12) | No QA scores, no extraction row | `extraction_v2.xlsx` |
| Autonomy scale (M4) | Candidate frameworks found (verified DOIs). **Scale not defined** | `review/out/T4.1_autonomy_frameworks.md` |
| Second human coder (20%) | Not named | |
| Retrieval-bias sample | **0 / 50** screened | `data/fulltext/unretrieved_sample_seed701.csv` |
| Paper (`paper/`) | Still the **60-study** text of 2026-10-31. Only 3 files changed (bib fix, QA table, Appendix A) | `git diff submitted-2026-10-31 -- paper` |

## Deadline 2026-12-06: two-day triage (proposed; R decides)

The full list below needs about 25–30 h of R's time before any writing starts. That does not fit in two days. Proposed cut:

- **Corpus freeze at 51 reports / 50 studies.** The 104 full texts retrieved on 2026-11-24 are disclosed as retrieved after the cut-off and not assessed. The response letter states this openly. Steps 1–3 are dropped.
- **Second coder:** dropped and disclosed. The hold-out κ (step 4a) is reported instead.
- **Kept, in this order:**
  1. **Tonight:**
     - Email the professor for a short extension (one line, written by R).
     - Hold-out (4a, about 1 h).
     - Small items (step 8, 30 min).
  2. **5 Dec:**
     - Confirm codes and do primary/secondary for the 51 (4b–c).
     - Define the autonomy scale and code it (step 5).
     - *AI generates counts, cross-tabs, evidence map and taxonomy table the same evening.*
  3. **6 Dec:**
     - Write Sections 4–7, the title and abstract, and the response letter (steps 7, 9).
     - *AI does the LaTeX, bib and consistency audit in parallel.*
     - Sign off and submit.

## Your steps, in order

Each step unblocks the next. AI work between your steps (scripts, counts, LaTeX, audits) is shown in *italics*. That part is not yours to do.

**0. Tell me two facts (2 min).** Was anything submitted on 30 Nov? What is the new deadline? This decides whether step 2 is "push" or "freeze now".

**1. Decide the 104 new full texts (~8–9 h).** Open `data/extraction/ft_round3_decisions.xlsx`. For each row, read the pack at `pack_path`, then set `ft_decision` (include/exclude) and, if excluded, `ec_code` (EC1–EC5). Add a short `note` only when unsure. Open the PDF only when the pack is not enough. Check the three identity flags first: R0319, R0347, R0739 (`data/fulltext/identity_flags_2026-11-24.md`).
*Then AI: merge into `fulltext_qa`, rerun `build_flow.py` + `prisma.py` and `retrieval_bias.py`, write the protocol amendment text for the preprint rule as a draft for you to reword, and build packs and sheets for the new includes.*

**2. Retrieval cut-off (1 decision).** Either (a) freeze now and report about 61% non-retrieval with the bias test, or (b) one more push: send the T1.2 author emails (`data/fulltext/author_requests.csv`, template `author_request_template.md`) and an ILL request for the IEEE conference list, with a hard cut-off date. I recommend (a) plus sending the emails, with late arrivals disclosed.

**3. Screen the 50-record non-retrieval sample (~1 h).** In `data/fulltext/unretrieved_sample_seed701.csv`, fill `R_likely_eligible (Y/N/unclear)` from the title and abstract. This feeds your threats paragraph.

**4. Hold-out, then confirm codes (~1 h + ~15 min per included report).**
 a. Code the 6 rows of `data/extraction/holdout_coding.xlsx` blind, **before** opening their packs.
 b. Then confirm the 7 codes for every included report, using its pack. Start with R0440, R0447, R0703 and R0249. Also do QA (QA1–QA4) for every report without scores.
 c. Mark each included report as **primary or secondary** (M7).
*Then AI: κ for the hold-out, corpus counts, cross-tabs, evidence map, populated taxonomy table.*

**5. Define the autonomy/oversight scale (~2 h).** Read `review/out/T4.1_autonomy_frameworks.md` and write the ordinal levels, a definition for each and the coding rule (M4, m6). Then code every included study on it.
*Then AI: draw the 20% second-coder sample (seed 701) and build a blind sheet.*

**6. Second coder (their time, ~3 h).** Name a classmate or colleague. They code the sample blind. *AI computes the human–human κ.*

**7. Write (the core, yours only).** Use the generated tables:
- Sections 4–7: taxonomy, analysis by category ending in critique, datasets/evaluation, and open problems.
- The comparison against the prior reviews (m2).
- The certainty-per-conclusion and QA-subset findings (R3, R4).
- The threats paragraph.
- Then the title and the abstract, with results per RQ.
*AI: integrate into LaTeX, apply the m-fixes, split and verify the bib, run the consistency audit, the AI-use statement audit and the build.*

**8. Small author-only items (30 min).** Decide on:
- the author name (m13);
- the funding and competing-interest statements (m11);
- whether the repository link is anonymised (m12);
- which PDF Moodle holds (revision2 plan §7 item 11).

**9. Response letter (~2 h).** Fill the last column of `review/response_matrix.md` in your own words. It must explain:
- why the corpus went from 60 to 50 and then changed again;
- the two version-rule reversals.

**10. Read the full paper, sign it off, and submit** it to Moodle with the shared Overleaf project, `.bib`, extraction sheet, PRISMA diagram and checklist, and the AI-use statement.

## AI-use disclosure rows to add (workbook "Use of AI Tools")

| Tool | Task | Verified? |
|---|---|---|
| Claude Code (claude-opus-5-5) | Project status review and author step list, 2026-12-04 | Counts re-derived from repo files by script |
| Claude Code subagents (claude-sonnet-5-5), agy (gemini-3.8-flash-high) | 2026-11-24 downloads and evidence packs for 104 full texts | Quotes checked verbatim by script (3610/3610); no verdicts |
