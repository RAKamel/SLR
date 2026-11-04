# Gap review plan: SLR_Submission_Ramy_Kamel_FINAL.pdf

Started 2026-11-01. Goal: an independent, judged list of gaps in the final SLR, written to `gaps.html` (single file). The action plan to close them is a separate later chat that will use `gaps.html` plus `Tasks.md`.

## Setup (done)
- `paper-review` skill v1.2.0 (github.com/RAKamel/AiAgentsSkills) is identical to repo HEAD and visible to:
  - Claude Code: `~/.claude/skills/paper-review` (junction to `~/.agents/skills/paper-review`)
  - Codex: `~/.codex/skills/paper-review` (junction added; Codex did not read `~/.agents/skills`)
  - agy: `~/.gemini/config/skills/paper-review` (already present); junctions also added under `~/.gemini/antigravity/skills` and `~/.gemini/antigravity-cli/skills`
- Each CLI confirmed the skill by name.

## Inputs (staged, read-only copy)
`%TEMP%\claude\slrreview\`: LaTeX source (`src/latex`), Moodle bundle (`src/`: bib, extraction.xlsx, prisma_counts.json, protocol, AI-use statement), `paper.txt` (PDF text), `handout.txt` (rubric). `Tasks.md` is deliberately withheld from the reviewers so the earlier "conditionally ready" verdict does not anchor them; it is used only at adjudication to tag each gap as new or already known.

## Steps
1. Independent reviews, same brief (`review/brief.md`), situation 2 (own draft), read-only:
   - agy: Claude Opus 4.6 Thinking (strongest in the agy catalog; it rejects `--effort`, the thinking variant is its top setting)
   - Codex via `codex-delegate` relay: gpt-6.1-sol, reasoning effort ultra (highest offered)
2. Deterministic checks (small model): body word count, body pages, reference count and recency, author-made comparison tables, critique endings per category, PRISMA arithmetic.
3. Adjudication (most capable Claude model, high effort): merge, de-duplicate, verify each finding against the source, rule on disagreements, give a verdict against the handout rubric and a flagship-survey bar.
4. Build `gaps.html` (small model) from the adjudicated findings. Self-contained, no CDN.
5. Update this plan with what the reviews found.

## Integrity limits for every agent
Gaps only. No replacement taxonomy, critique, synthesis or prose. Missing literature only with a DOI retrieved during the run, else "unverified, do not cite".

## Status / findings log
- [x] agy review (Gemini 3.8 Flash High fallback, file reads only, xlsx skipped): 9.25/20, flagship −3 strong reject, confidence 5. 18 findings with 4 blockers: Section 5 covers 6 of 60, taxonomy unmapped, 82% non-retrieval, body about 11.5 pages and about 4,000 words. It agrees with Codex on the core gaps. It adds: 6 full-text exclusions not listed (PRISMA 16b), `coded_counts.tex` withheld, an AI-generated text accountability risk, Codex both rater and adjudicator, a Table 3 versus Figure 1 citation-search count wording clash, and an alleged PRISMA figure arrow error. Its own PRISMA arithmetic line is garbled (it uses 349 and 289, which are not paper numbers), so G13 and G18 need source verification.

### Plan update after agy findings
- The judge must verify every claim against the source, especially agy G13, G16 and G18 and the Codex claims that rely on web retrieval (F04 AutoPentester, F06 report family, F13 Cybench/PentestGPT, F29 author field).
- Rule on the one real disagreement: does disclosed AI drafting of critique, synthesis and agenda breach course rules (agy: risk; Codex: permitted by handout §320-323; project CLAUDE.md: workbook rule is stricter, Verify/Attribute/Disclose).
- Rule on severity of length: the deterministic count (4,781 body words, about 11.6 body pages) confirms both reviewers. Treat it as a blocker unless the handout counts appendices.
- Tag each gap as new versus already known in Tasks.md (the judge may read Tasks.md; the reviewers did not).
- [x] Codex review (gpt-6.1-sol ultra, relay status completed, read-only, no files changed): 10.5/20, flagship −2 reject, confidence 4. 30 findings (3 blockers: unvalidated AI screening after 5/8 author reversals, 82% non-retrieval, Section 5 and both tables cover only 6 of 60 studies). New issues not in Tasks.md: R0057 AutoPentester wrongly excluded (EC5), R0276/R0712 are one report family, Cybench and PentestGPT open versions exist, closest surveys R0740/R0735 not compared, `coded_counts.tex` not input. Codex reads the handout as permitting disclosed AI drafting; this conflicts with the stricter workbook rule and goes to the judge.
- [x] deterministic checks (Haiku): body 4,781 words (FAIL vs 8,000 to 12,000); body about 11.6 pages before References, appendices about 14.5 pages (FAIL vs 18 to 30 excl. refs); 80 cited refs, 92.5% from 2024 to 2026 (PASS, at the minimum); 2 comparison tables but neither referenced in text, `coded_counts.tex` not input; taxonomy figure present; PRISMA 18/18 equations pass; each 5.x subsection ends in a "Critique" paragraph; `ai-use-statement.tex` states AI drafted parts of critique, agenda and synthesis
- Judge model chosen by user: Opus 5.5, max effort
- agy run 1 ended early in print mode (waited on its own subagents); resumed with `-c`, which also stopped at its first tool step. An auto-approve rerun was refused by the Claude Code safety classifier. A read-only-rules rerun hit `RESOURCE_EXHAUSTED`: the agy Claude Opus 4.6 quota resets in about 130 h. Fallback per the Tasks.md standing rule: agy Gemini 3.8 Flash High (recorded as a fallback, not the strongest agy model)
- [x] adjudication (Opus 5.5, max effort; interrupted once by the weekly limit and once by a server 500, resumed 2026-11-03): **not submittable as it stands; major revision required.** Rubric 9.0/20 on the merits (6.25/20 if the instructor withholds credit for the AI-drafted parts); flagship −2, confidence 4. 30 confirmed gaps: 5 blockers (AI-drafted critique/synthesis/tables/agenda; synthesis covers 6 of 60; taxonomy maps no studies; 82% non-retrieval; AI screening kept after the audit threshold was exceeded), 9 major, 16 minor. New major gaps not in Tasks.md: R0057 wrongly excluded (it carries a TrustCom DOI), R0276/R0712 double-counted, SatGuard inclusion conflicts with the R0075 exclusion rule, closest surveys R0740/R0735 not used for positioning. Rulings: integrity is a blocker under the stricter workbook rule; length is major (body 4,781 words, about 11.6 pp; appendices do not count); flagship −2. Rejected: agy G18 (arrows follow the PRISMA template), agy G13 (221 − 125 = 96, no conflict), agy's "all 80 references exist" (agy had no web access). The brief's claim that 349 and 289 are absent was wrong: they appear in paper.txt.
- [x] gaps.html (Haiku + pandoc, single file, 154 KB, no external resources): verdict strip, full adjudication, and the three source reports in collapsed appendices

## Next (separate chat)
Plan the action plan together, using `gaps.html` and `Tasks.md`. Start with the 5 blockers, beginning with GAP-01 (author-written critique and synthesis).

Copies of all reports: `review/adjudication.md`, `review/codex_review.md`, `review/agy_review.md`, `review/deterministic_checks.md`.
