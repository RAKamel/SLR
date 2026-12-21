# Author checklist for the AI-drafted text (2026-12-21)

Sections 4–8, the abstract and the cover-letter paragraph were drafted by Claude Code from your confirmed codes (`extraction_v2.xlsx`, `final_codes`) and the page-cited excerpts in `data/extraction/packs/`. Every corpus count was computed by script, and all 130 citation keys exist in the bib. Before you submit, read every sentence and check each number against the source paper. The S5 statement says you have done this.

## Claims the drafting agents flagged as uncertain

### Section 5.1, detection
- **R0077 GenTI:** the abstract reports 45%→87.4%, but p.11 reports 88.4%. Reconcile the two.
- **R0466:** "the only practitioner-judgement evidence" may overstate it. R0363 and R0558 also describe expert oversight.
- **R0447 CyberRAG:** it is cited here and in the tables. It is not in the detection group; it sits in group B or C.

### Section 5.2, response
- **R0171:** "applied the change and resolved the vulnerability" rests on a single quote from p.5.
- **Rollback:** the claim that it "is raised only as a proposal" comes from reading the packs. Confirm it, or soften it.
- **R0489:** the setting of the 1.13 vs 2.88 reward is not stated.
- **R0698:** the 20% hallucination figure has no stated denominator.
- **Code fields only:** R0254, R0481 and R0619 are described only from their code fields, because their packs are empty.

### Section 5.3, offensive
- **Same first author:** "same first author" for R0276, R0701, R0712 and the other Happe reports is inferred from the bib keys.
- **R0276:** check whether \$23.28 is per run or per hour (the pack also shows \$11.64/h).
- **ChainPen:** the claim that its baselines "appear to be borrowed" from R0057 is an inference. Delete it or confirm it.
- **R0320:** expand "RTM".
- **Code fields only:** R0043 and R0730 are described only from their code fields.

### Section 5.4, secondary studies
- **Search protocols:** seven reviews are said to show no search protocol "in the passages". Check the full texts.
- **"Windows differ by up to eight years"** is the agent's own arithmetic.
- **`paper/tables/prior_reviews.tex`:** it still has `[R]` cells and is not included in the paper. Fill it in and `\input` it, or leave it out.

## Other items
- **Cover letter:** rewrite the novelty paragraph (marked `[AI DRAFT]`) in your own words.
- **ORCID:** send me both ORCID iDs and I'll add `\orcid{}` to the paper.
- **Rebuild:** run `powershell -ExecutionPolicy Bypass -File scripts\build_submission.ps1` after any edit.
