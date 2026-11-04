# Review brief: find the gaps in an SLR manuscript

Use your `paper-review` skill. This is **Situation 2: the author's own draft** (the author, Rami Kamel, asked for this review of his own paper). There is no confidentiality gate, no conflict-of-interest question, and you must not ask clarifying questions: you run non-interactively. Proceed, and list any assumptions you make.

## What the paper is
A PhD course midterm Systematic Literature Review (DAI 701, Ajman University) on agentic AI / LLM agents for autonomous cybersecurity (intrusion detection to incident response). It follows PRISMA 2020 and Kitchenham and Charters. It was submitted as a 30-page ACM acmart PDF.

## Files in the current directory (read-only; do not modify any of them)
- `src/latex/main.tex`, `src/latex/sections/*.tex`, `src/latex/tables/*.tex`, `src/latex/figures/*.tex`, `src/latex/*.bib`: the LaTeX source. This is the primary text. Cite locations as `file:line`.
- `paper.txt`: text extracted from the final PDF (use it for page numbers and to confirm what the reader sees).
- `handout.txt`: the assignment spec, including the grading rubric (20 points over 8 criteria), required section order, length (18 to 30 pages excluding references, about 8,000 to 12,000 words), screening and reference requirements (at least 80 references, at least 40% from the last three years), original synthesis requirements (at least one taxonomy figure, at least two author-made comparison tables, each category section ends in critique), and the submission checklist (section 13).
- `src/data/extraction.xlsx`: one row per included study (60 studies).
- `src/prisma/prisma_counts.json`, `src/prisma/prisma_flow.tex`, `src/prisma/protocol_criteria.md`, `src/prisma/appendix-prisma-checklist.tex`: PRISMA counts, flow, protocol.
- `src/disclosure/ai-use-statement.tex`: the AI-use disclosure.

## What to do
Run the skill's own-draft workflow (skeleton, ten lenses, checks, three-expert panel, scoring). Score against **two bars**:
1. The handout rubric: score each of the 8 criteria with points, and check every item of the section 13 checklist (met / partly / not met, with evidence).
2. A flagship survey venue bar (for example ACM Computing Surveys), using the skill's scale.

Look hard at: PRISMA arithmetic and reporting completeness, search and screening reproducibility, inter-rater agreement and how it is handled, quality assessment, the taxonomy's coherence and coverage, whether the analysis synthesizes and critiques or only enumerates, the comparison tables, datasets/benchmarks/evaluation coverage, the research agenda's grounding, threats to validity, reference quality and recency, internal consistency of numbers across abstract, text, tables, figures and the xlsx, and integrity / AI-use issues (how much of the critique and synthesis is disclosed as AI-drafted, and what that means under the course rules).

## Hard limits
- **Identify gaps only.** Do not write replacement taxonomy, critique, synthesis, or manuscript prose. A one-line suggested fix direction per gap is fine.
- **Never cite from memory.** If you claim the review misses important prior work, give it only with a DOI or URL you retrieved during this run; otherwise mark it "unverified, do not cite".
- Do not edit, create or delete any file except your own output. Do not commit anything.
- Writing rules: no em dashes; avoid the words delve, leverage, robust, seamless, elevate, empower, crucial, pivotal, transformative, holistic, foster, cutting-edge.

## Output (markdown, as your final answer)
1. **Verdict**: one paragraph, plus rubric score out of 20 with the per-criterion table, plus the flagship-bar score and confidence.
2. **Findings table** with columns: `id | category | severity (blocker / major / minor) | location (file:line or section/page) | evidence (short quote or number) | why it matters | already disclosed in the paper? (yes / partly / no) | fix direction (one line)`. Aim for completeness: every real gap, ranked by severity.
3. **Section 13 checklist** table.
4. The skill's private analysis (skeleton, ten lenses, panel, checks) in condensed form.
5. **What would change the verdict** (one to three lines).
