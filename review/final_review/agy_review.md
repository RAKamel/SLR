### Summary of Count & CSUR Compliance Checks
- **Reconciled PRISMA counts:** Identified 1,197 (515+424+37+221), removed 414, screened 783 (712+71), sought 411 (385+26), not retrieved 244 (236+8; 59.4%), assessed 167 (149+18), excluded 37 (3 EC1, 21 EC2, 12 EC4, 1 EC5), included 130 reports / 129 studies. Autonomy totals reconcile (L4: 41, L3: 19, L2: 19, L1: 30, ND: 21; all Table 2/3 row sums match). Code URLs sum to 46 across §5.1–§5.4 (9+10+23+4).
- **CSUR compliance:** **29 pp.** including references (≤35 pp., pass). **Abstract: 99 words** (100 if `penetration-testing` splits as two words), no first person (pass, but trim 4–5 words for safety).

---

### Critical Issues

1. **Unfinished manuscript / contradictory autonomy-scale status** — *§2 (p. 2), §3.4 (p. 6), §9 (p. 21) vs. Abstract, §4, Fig. 2, Table 3, §8* **(1, 4)**
   - *Problem:* §2 and §9 state that autonomy and oversight remain descriptive because *"a categorical scale has not yet been finalized,"* contradicting §4's five-level L0–L4 scale and counts. §3.4 and §9 also label all category frequencies *"provisional"* because individual author confirmation is *"incomplete,"* yet the abstract, tables, and conclusion report them as findings.
   - *Fix:* Complete author verification before submission, delete the stale "not yet finalized" sentences in §2 and §9, and remove "provisional" / "incomplete" status language (reporting only finalized counts and an honest limitations statement).

2. **Full-text assessment counts do not reconcile (178 ≠ 167)** — *§3.3 (p. 5)* **(1)**
   - *Problem:* Text gives a 66-report initial count, plus 104 reports (Round 3) and 8 (Round 4), yielding **178**, not 167. It also says the author assessed Rounds 3–4 blind, then immediately adds *"This remains AI verification rather than independent human confirmation."*
   - *Fix:* Reconcile the 11-report overlap/re-assessment gap explicitly (e.g., show unique vs. re-checked counts summing to 167) and clarify whether Rounds 3–4 were human-blind or AI-assisted.

3. **Code/data availability contradiction (0 vs. 6 "code-only" primary studies)** — *§6.3 (p. 18) vs. §5.3 (p. 12)* **(1)**
   - *Problem:* §6.3 states that among 109 primary reports, *"42 provide both code and data, 40 provide data only, none provides code only, and 27 provide neither."* Yet §5.3 reports 23 link code, 21 link data, and 17 link both—meaning **6 link code without linking data**. §6.3 silently mixes *linked* data (46/130) with *named-without-link* data (44/130).
   - *Fix:* Report linked-only and named-or-linked matrices separately for primary reports (n=109) and total reports (n=130), and reconcile code/data totals across §5.1–§5.4 (also explicitly note the 1 "unavailable" report omitted from §5.2's 10+27 and §5.4's 4+16/8+12 tallies).

4. **Severe unquantified screening/access validity risks** — *§3.3 (pp. 4–5), §9 (pp. 20–21)* **(4)**
   - *Problem:* 59.4% non-retrieval (244/411), κ = 0.220 on initial full-text excerpt screening, and 5/8 (62.5%) author spot-check reversals toward retrieval heavily threaten recall and selection validity; §9 lacks any breakdown of non-retrieved papers by publisher/venue/year.
   - *Fix:* Add a table of the 244 unretrieved reports by venue/publisher/year, explain remediation of the low κ with a larger human-verified audit sample, and explicitly bound all corpus percentages to retrieved reports.

---

### Major Issues

5. **Missing RQ2 synthesis, missing RQ5 section, and no master study table** — *§1.3 (pp. 1–2), §5 (pp. 8–16), §7.4 (p. 19)* **(4)**
   - *Problem:* RQ2 (architectures, LLMs, adaptation) has no corpus-wide table or figure (§5.2 omits both counts). RQ5 (safety/reliability/misuse risks and mitigations) has no synthesis subsection—only four sentences in §7.4. There is no complete table/appendix listing all 130 included studies (nor any URL to the supplementary material referenced in §3.2 as *"Section S1"*).
   - *Fix:* Add a corpus-wide RQ2 summary table/chart, a dedicated RQ5 subsection (with guardrail/risk counts), and a public persistent URL (DOI/Zenodo/OSF) hosting Section S1, protocol, codebook, and the full 130-study matrix; identify which citations are companion pair R0276/R0712.

6. **Cross-category misfiling and pack-based gaps** — *§5.1 (p. 8), §5.2 (p. 10), §5.4 (p. 15)* **(1, 2, 4)**
   - *Problem:* CyberRAG [17] is listed inside §5.2's 38 citations (and Table 4 calls it *"advisory IR"*), yet it is primarily analyzed inside §5.1 (*"without response or offensive stages"*). Three included studies [42, 84, 95] are summarized only as *"no pack text available"*, and §5.4 draws negative conclusions from excerpts rather than full papers.
   - *Fix:* Move CyberRAG's primary analysis to §5.2 (cross-referencing from §5.1), read the retrieved full texts of [42, 84, 95] and §5.4 reviews directly, and list exact citation sets for §5.1 and §5.3 as done in §5.2.

7. **Unsupported claims & uncontextualized denominators** — *§1.2 (p. 1), §5.3 (p. 13), §6.3 (p. 18)* **(2)**
   - *Problem:* §1.2 claims *"early benchmarks are saturating while regulators and SOC teams already act on their numbers"* with no citations. §6.3's headline *"46 of 130 (35.4%)"* code-URL rate includes 21 secondary reviews (primary-only is 42/109 = 38.5%). PentestAgent [112] cites *"74.2% vs. 60.6%"* without stating metric or denominator.
   - *Fix:* Cite evidence for §1.2 or soften it; report primary-only denominators (n=109) alongside n=130 for code/data/QA2; specify PentestAgent's exact metric and denominator.

8. **Undefined internal jargon & missing AI-use disclosure** — *§3.3–§3.4 (pp. 4–6), §5.2, §5.4* **(4)**
   - *Problem:* Terms like `Codex`, `agy`/`Agy`, `Sol`, `pack`, `Revision 2`, `Rounds 3–4`, and `420 final-code cells` (not divisible by 130 or 109) read like internal workflow notes. No ACM-compliant AI-use disclosure is included.
   - *Fix:* Define or remove internal labels, explain the exact meaning of 420 cells (or delete), standardize tool naming/casing, and add a dedicated AI-use disclosure section.

---

### Minor Issues & Artefacts **(5)**
- **§5.2 (p. 11):** `104 times faster` → likely dropped superscript (`10^4`×). Verify against [22] and restore math mode.
- **§5.2 (p. 10):** Missing space in `L4: 12.The evidence`.
- **§5.3 (p. 13):** *"AutoPentester above [43]"* points *backward*, but AutoPentester [43] appears later on the same page → change to *"below"* or reorder.
- **§5.3 (p. 12):** `19 of 20 tasks and one model's run only 2 of 10` — clarify why denominators differ (20 vs. 10).
- **§5.2 (p. 11):** `Agentic RAG raises task accuracy...` omits explicit reference `[24]` at the start of the sentence.
- **§3.3 (p. 4):** Reconcile initial 784 T/A decisions (28+657+99) explicitly with the final 783 by noting which merged duplicate was removed.
- **§5.1–§5.4 Critique labels & Table 2:** Inconsistent capitalization after `Critique:`; Table 2 uses `dual` vs. `dual-use`.
- **References:** Remove scraper artefact *"Metadata from Scopus export."* ([5, 34, 36, 41, 59, 64, 67]); fix inverted author names in those entries; add missing venue/book titles ([23, 83]) and pages ([50]); normalize `CYBENCH` title case ([5]), `ALBEEZ` ([9]), `Autosecagent` ([6]), `Comput. Surveys` → `ACM Comput. Surv.` ([54]), and duplicate `ISGC2025` ([121]).
- **Abstract (p. 1):** Trim 4–5 words so it stays comfortably below CSUR's 100-word limit regardless of hyphen counting.

---

### Verdict & Top 5 Fixes
**Verdict: Major revision.** The taxonomy and critical skepticism toward benchmark comparability are strong, timely contributions, but the manuscript currently reads like a pre-finalization draft with irreconcilable counts and missing synthesis sections.

1. **Finalize verification and purge stale draft text** (resolve "not yet finalized" in §2/§9 and "provisional/incomplete" status in §3.4/§9).
2. **Reconcile §3.3 full-text counts** (66+104+8=178 vs. 167) and clarify human vs. AI attribution.
3. **Fix the §6.3 vs. §5.3 code/data contradiction** (linked vs. named-without-link) and report n=109 denominators alongside n=130.
4. **Add RQ2 corpus-wide synthesis, a dedicated RQ5 section, and a linked supplementary package** (full 130-study table, Section S1 search strings, publisher breakdown of the 244 unretrieved reports, AI-use disclosure).
5. **Clean technical/editorial errors** (CyberRAG [17] §5.1/§5.2 overlap, `104`→`10^4`, `AutoPentester above`, missing full-text reads for [42, 84, 95], and Scopus-export bibliography artefacts).
