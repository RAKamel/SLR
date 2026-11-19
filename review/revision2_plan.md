# Revision 2 plan: response to the professor's review (DRAFT for R's approval)

Source: `SLR_Review_Rami_Elsayed.docx` (review dated 2026-11-12, decision **Major Revision**, 52/100).
Deadline: **second submission 2026-11-30**. Drafted 2026-11-19. Status: **draft. Nothing starts until R answers the open questions (§6).**

Tracker of record stays `review/revision1_progress.md` (T-IDs from `gaps_mit.html`). This file only maps the review onto those tasks and sets the calendar. `review/action_plan.md` (2026-11-04) is the older Revision 1 plan and predates the review.

## 1. Facts that shape the plan

- The professor reviewed the **60-study version** (82% non-retrieval). Since then Phase 1 changed the flow to 411 sought, **356 not retrieved (≈87%)**, 55 assessed, **51 reports = 50 studies included**. On M1 the paper is now *worse* than what he criticised, although every remaining decision is human. His target is **<5–10% non-retrieval**.
- The drop from 60 to 50 (published-version-only rule EC6, human re-screen) is a protocol deviation. The response letter must explain it.
- `paper/` still describes 60 studies. Most of M8 and the minor comments are cheap edits, but they depend on the final corpus, so they go **last**.
- Codex and agy quotas are exhausted until about **2026-11-25**, so there is no dual-AI rating before then. Claude subagents do the mechanical work: Haiku or Sonnet for bulk and scripts, Opus for orchestration and audits.
- R is also carrying DAI704, with a presentation on 2026-11-21. That project is separate and is not managed here.

## 2. Review comments mapped to tasks

| Review item | What it asks | Task(s) | Owner |
|---|---|---|---|
| M1 / §8.2-2 | Retrieve the non-retrieved reports; report the final rate; compare retrieved and non-retrieved | T1.2, new **T1.11 library retrieval**, T1.3 on arrivals, T1.9 bias test | R retrieves and decides; AI fetches through R's session (no challenge bypass), extracts text, builds packs |
| M3 / §8.2-3 | Human verifies every decision and code; second human double-codes 20%; human–human κ | T3.3 (hold-out + confirm), new **T3.6 second-coder sample** | R + second coder; AI computes κ |
| M4 / §8.2-4 | Ordinal autonomy/oversight scale, justified from prior frameworks, applied to all studies, with agreement reported | T4.1 | R defines; AI retrieves candidate frameworks (verified DOIs only) |
| M2 / §8.2-5 | Counts, percentages, trends, cross-tabs (task × architecture, task × autonomy); populated taxonomy | T4.2, T5.3, T5.4 | AI generates counts and tables from R-confirmed codes; R interprets |
| M7 | Separate secondary studies from primary; exclude them from counts | T3.1 | R decides each; AI builds the split |
| C5 / Rec. | Use QA in synthesis (e.g. QA ≥ 3 subset); certainty rating per conclusion | T3.5 | R |
| Rec. | Evidence map (task × orientation bubble chart) | T4.2 | AI renders, R checks |
| m2 / F | Comparison table vs prior reviews [24][27][34][65][74][76]; compare findings | T5.5 | AI fills factual columns from the papers; R writes the comparison |
| M5 / §8.2-6 | Author validates every passage; replace Appendix E with a short AI-use statement naming exact tools and versions; log moves to supplementary | T5.2–T5.5 (R rewrites), T6.3 | R writes; AI audits the disclosure |
| M6 / §8.2-7 | Retitle; abstract reports results per RQ | T5.5 | R |
| M8 / §8.2-1 | EC2 4 vs 5; verification-status contradiction; caption note; pilot limitation; **response-to-reviewers document** | T6.2, new **T7.3 response letter** | AI audit list; R writes the letter |
| m1 | Cite or soften "regulators and SOC teams already act on their numbers" | T5.5 | R |
| m3 | Justify the 2020 start; test SOC/vulnerability/exploit/CTF terms and report the effect | new **T2.4 string sensitivity** (count-only rerun, no rescreen unless R decides) | AI runs; R decides |
| m4 | How the 5 snowball seeds were chosen | T2.2 text | R |
| m5 | TA exclusion reasons by criterion | T1.8 numbers into Sec 3 | AI tabulates |
| m6 | Definitions and coding rules per taxonomy label | T4.1 | R |
| m7 | Table 1–2 alignment | T6.2 | AI |
| m8 | Artifact availability for the whole corpus | T5.4 | AI counts |
| m9 | Mark included studies; separate list | T6.1 | AI (LaTeX) |
| m10 | Malformed author in [61] | T6.1 | AI (from the record) |
| m11 | Funding and competing interests | T6.2 | R states; AI inserts |
| m12 | Anonymise the repo link if double-blind | T6.2 | R decides |
| m13 | Author name: "Rami Ahmed Kamel" vs "Rami Elsayed" | T6.2 | **R** |
| m14 | Delete the caption note | T6.2 | AI |
| m15 / I | Move caveats into Sec 9; shorten appendices | T5.7, T6.2 | R edits; AI proposes moves |
| H | Confirm all 2026 DOIs resolve; QA reflects low-standing venues | T6.1 | AI verifier |

## 3. Critical path

1. **Retrieval (M1)**, then full-text eligibility on each arrival (R).
2. Corpus freeze, PRISMA regenerated, retrieval-bias rerun (T1.8, T1.9).
3. QA + extraction + 7 codes per included study confirmed by R (T3.3), including the 13 new ones and every new arrival; primary/secondary split (T3.1).
4. Autonomy scale (T4.1), then all studies coded on it, then a 20% second-coder sample with κ (T3.6).
5. Counts, cross-tabs, evidence map, populated taxonomy (T4.2, T5.3–T5.4): generated by script.
6. R writes Secs 4–7, title, abstract and the prior-review comparison (T5.2–T5.5).
7. Consistency (M8), minor comments, AI-use statement, bib, build (T6.x); adversarial re-review (T7.1); response letter (T7.3); R sign-off (T7.2).

The bottleneck is **R's hours**, not AI capacity. Every full-text decision, code confirmation and all synthesis prose are R's.

## 4. Calendar (proposed; to be fixed after §6 answers)

| Date | R | AI (model) |
|---|---|---|
| Thu 19 | Answer §6; approve the plan | Response matrix skeleton; M8 audit list (Sonnet) |
| Fri 20 | Library retrieval session 1 | Fetch via R's session; DOI overlap with DAI704's retrieved PDFs (if approved); text extraction + packs per arrival (Haiku/Sonnet) |
| Sat 21 | DAI704 presentation; light SLR work | Retrieval continues; candidate autonomy frameworks with verified DOIs (Sonnet) |
| Sun 22 | Full-text decisions on arrivals; T3.3 hold-out (6 blind) | Packs for the 13 new + arrivals |
| Mon 23 | Full-text decisions; confirm codes; primary/secondary split | Pack checks; retrieval-bias rerun |
| Tue 24 | **Retrieval cut-off and corpus freeze**; autonomy scale defined | PRISMA regenerated; second-coder sample drawn (seed 701) |
| Wed 25 | Code autonomy for all; finish code confirmation | Count/cross-tab/evidence-map scripts on confirmed codes; Codex returns: independent audit |
| Thu 26 | Second coder does the 20% sample; R writes Secs 4–5 | κ; taxonomy figure + mapping table; T2.4 string sensitivity |
| Fri 27 | Write Secs 6–7, prior-review comparison | LaTeX integration; m-fixes; bib split and DOI verification |
| Sat 28 | Title, abstract, intro, Sec 9 consolidation | M8 consistency audit; AI-use statement audit; build |
| Sun 29 | Response letter; read-through | Adversarial re-review (Codex/agy if renewed, else Opus subagent); package |
| Mon 30 | **Sign-off and submit** | Final build, checksums, Moodle bundle |

## 5. Working rules

- **Integrity** (CLAUDE.md): AI does not write taxonomy, critique, gaps or synthesis prose. This is exactly what M5 flagged. AI does retrieval, text extraction, evidence packs, counts, tables, LaTeX, consistency audits and DOI verification. Every AI run is logged in `review/ai_log.csv`.
- **Orchestration:** the PM session ("PM: DAI701 SLR Revision 2", pinned) and the 9 earlier DAI701 chats are filed under the sidebar group **"DAI701 SLR (PM)"** (2026-11-19). Existing chats cannot be re-parented. From now on all SLR work starts from this session as subagents (for results needed now) or linked sessions (for long work R may want to watch). Old DAI701 sessions are archived only if R says so.
- **Models:** Haiku for bulk extraction and checks; Sonnet for scripts, packs and audits; Opus for orchestration and the final re-review. Codex/agy only from about 25 Nov, for independent audits.

## 6. R's decisions (2026-11-19)

1. **Version rule: allow preprints, linked.** When the published version cannot be obtained, the arXiv or accepted version stands in. A version link is recorded per study, and the change is logged as a protocol amendment and explained in the response letter. The 39 EC6 records return to full-text assessment.
2. **Retrieval: full push, target <10% non-retrieval** (≤ 41 of 411 not retrieved).
3. **Second coder: a classmate or colleague** double-codes a random 20% sample blind.
4. **R's time: 6+ h/day** until 30 Nov.

Consequence: up to about 300 new full texts may need R's full-text decision and, if included, coding. To keep that feasible, Claude builds an evidence pack per arrival (page-cited quotes for each IC/EC and code; no verdict) so that R decides from the pack and opens the PDF only when needed. The retrieval cut-off moves to **Mon 23 Nov**; arrivals after that are assessed only if time allows, and are disclosed.

## 7. Still open

5. Author name on the paper (m13).
6. What 30 Nov delivers: Moodle bundle + shared Overleaf + response letter?
7. Reuse of DAI704 retrieved PDFs for overlapping records: allowed?
8. Second coder's name, and whether they can code about 10–12 studies around 26 Nov.
9. Was T1.2 (author requests) or the 2026-11-07 request via Prof. Al-Naymat answered?
11. **Which PDF does Moodle hold?** The review quotes "four EC2" and the caption note. Both exist only in commit `eb352d9` and were fixed in `db4d774`. The pilot limitation is present in the tag `submitted-2026-10-31` (`threats-to-validity.tex:16`). The reviewed file ("3076137154 - Rami Elsayed.pdf") matches no local PDF. Check before the response letter calls these "fixed" (audit: `review/out/R2_consistency_audit.md`).
10. Archive the stale DAI701 sessions (8 listed) so that all SLR work runs through this session?
