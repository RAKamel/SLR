# Adversarial referee report (CSUR), Claude

Scope: review/final_review/manuscript.txt (built 07:51) and paper/sections/*.tex. Several .tex files were edited at 07:54–07:55, after that build. Each finding below is marked **[open]** if it is still in the current source, or **[fixed in source; rebuild PDF]** if the source changed but manuscript.txt did not.

## A. Count checks against analysis_summary.md and the brief

Sections 4, 6, 7, 8 and the abstract all match analysis_summary.md: 1,197 identified, 783 screened, 411 sought, 244 not retrieved, 167 assessed, 37 excluded (EC2 21, EC4 12, EC1 3, EC5 1), 130 reports from 129 studies; task stages 64/62/42/41/40/37/27/26; orientation 66/48/16; years 77/47/6; autonomy L4 41, L3 19, L2 19, L1 30, not determinable 21; code URL 46 (35.4%), not stated 79, no 5; data 46/44/32/8; primary artifacts 42/40/0/27; QA1 128, QA2 50, QA3 74, QA4 96, QA≥3 112. Every cell of Tables 2 and 3 matches. The PRISMA flow branches reconcile (712−327=385; 71−45=26; 149−30=119; 18−7=11). The group sizes in Section 5 add up (21+38+50=109). Code URLs by group (9+10+23+4) add up to 46. The abstract is 99 words with no first person, and the PDF is 29 pp, which is within 35.

## B. Ranked problems

1. **The PDF build contradicts the final method [fixed in source; rebuild PDF].** The built text still says categories are a "provisional AI-reviewed workbook snapshot" and that "Individual author confirmation ... remain[s] incomplete" (§3.4, p.6). It also says "a categorical scale has not yet been finalized" (§2, p.2) and that autonomy will "remain descriptive until ... finalized" (§9). It reports "420 final-code cells". The human second coder (25 reports, 259/300 = 86%, κ per field) is missing. Taken together, this undermines every frequency in §4–§8. *Fix:* recompile, then check that manuscript.txt and the submitted PDF contain the new §3.4 paragraph and the reworded §9.

2. **Full-text assessment arithmetic in the build [fixed in source; rebuild PDF].** The built §3.3 gives 66 + 104 + 8 = 178, not 167, and ends with "This remains AI verification rather than independent human confirmation". That sentence contradicts the author-blind Rounds 3–4 described just before it. The current source (55 + 104 + 8 = 167; 51 + 74 + 5 = 130) reconciles. *Fix:* rebuild. Also add the 66→55 preprint reclassification step to the PRISMA notes or the supplement.

3. **Secondary reviews were coded from excerpts only [open].** §5.4 says "This account rests on page-cited excerpts, not full readings", and one report "has no evidence pack" [95]. §9 now claims every included report was "assessed and coded on its complete text". The two statements cannot both be true for the 21 reviews. *Fix:* either read the 21 reviews in full and drop the caveat, or state the exception in §3.4 and §9.

4. **Internal-workflow artefacts in the text [open].** "(no pack text available)" appears twice in §5.2 [84, 42]. "pack(s)" or "evidence pack" appears four times in §5.4. "Verified examples ..." appears in §1.1, and "verified" in the captions of Tables 4–5 and in §6.1–6.3. Line 2 of 05-analysis.tex has a "pending author approval. Draft source" comment. Readers do not know what a pack is. *Fix:* replace these with "the full text" or "the extracted excerpts", and either define "verified subset" once in §3.4 or remove it. Two reports described only by their codes add nothing, so either cite their content or drop the sentence.

5. **A claim not supported by the evidence pack (R0582_Eilertsen_2025, [35]) [open].** The text says GPT-5-mini was "0% on the benign one, labelling every benign run uncertain". The pack says the opposite on the key point: "the baseline achieved 0% accuracy on the malicious subset" and "all models tested on the benign dataset had a exceptionally low rate of incorrectly malicious verdict, with only 2 out of 400". No pack quote supports 0% benign or all-uncertain. *Fix:* check the paper's Table/Fig on p.7–8 and rewrite.

6. **Spot-checked numbers in Section 5 (20 claims checked).** Matches: CyberRAG 84.75→94.92; MaID 0.356/0.200 vs 0.986/0.988; LogRESP 99.97 and 97.37±0.57; GenTI 89.4, 8.5→2.3, 88.4 vs 87.4; SYNAPSE 99.5/70.0; teacher–student 88.4/0.91/74.2/18.5; MAD-CTI 68.01/62.56/63.52; KGAgent4CTI 92.3/81.2/86.4, 9/11, 82.7±11.7 s; intent forensics 216 runs and all six accuracies; HoneyAgents 90% and 1.47 s; Hammar 12.02/16.21 and 0.02→0.06; Remedius 280/301, 34 min, 0.15 USD; Cybench 17.5/17.5/46.8 and 11 min; Incalmo 37/40 vs 3/40 at 75 min; PenForge 12/40 vs 10%; CurriculumPT 66.7 hold-out and +18 pp; GOAD 3/5 and $1.75.
   Mismatches and selective reporting:
   - (a) ARuleCon [135]: "8.4 to 13.0%" is the DeepSeek range only. The pack also gives LLaMA "+9.7%, +10.8%, and +12.1%" and an abstract claim of "around 15%". Say "for DeepSeek" or give the range across models.
   - (b) Mohsin [92] (R0703): the text says "containment falling from 8 h to 90 min". The pack reports "MTTR from 8 hours to 90 minutes", which is response time, not containment. [92] is also the source of the L0–L4 ladder (§4). Coding the corpus with a scale taken from an included study is circular, so disclose it.
   - (c) Remedius: the pack also gives "36.34 minutes and 0.157 USD per project" across 500 projects. The source is internally inconsistent; note it, as is done for other studies.
   - (d) Not verifiable from the packs: Cochise "1.83 accounts" and "$23.28 per run" (the pack has "$11.64 per hour"); the CAGE-4 "−493±95.9 vs −2547.2±498.8"; OntoLogX "0.283→0.832"; GOAD "$21.35". Add these quotes to the packs or recheck them against the PDFs.

7. **Group assignment in §5 [open].** §5.1 is defined as "without response or offensive stages" but opens with CyberRAG [17]. CyberRAG is counted in the §5.2 list of 38, and Table 4 codes it "advisory IR". "Cyber Response Automation with Dedicated AI Agents" (R0371, [68]) sits in §5.1. *Fix:* move the CyberRAG discussion into §5.2, or mark it as cross-referenced, and recheck R0371's stage codes.

8. **Paper structure [open].** Threats to Validity is §9, after the Conclusion (§8), and the Conclusion points forward to it. The house order required by the course handout ends at §8 Conclusion. *Fix:* move Threats to §3.5 or to the end of §7.

9. **Contributions overclaim [open].** §1.4 offers "an author-confirmed taxonomy", but the L0–L4 scale is adapted from [92, 116] (see 6b). *Fix:* say "an adapted five-level evaluated-autonomy scale".

10. **Thin evidence for dual use [open].** §5.3 says "32 reports are coded dual-use ... most evaluate offensive success rather than defender benefit", but gives no count of studies that measure defender benefit. *Fix:* give that count, or soften the claim.

11. **Bibliography hygiene [open].** Seven included_studies.bib entries print "Metadata from Scopus export" (R0001, R0035, R0170, R0221, R0346, R0348, R0380). These entries lack DOI or pages, and Cybench and PentestGPT are typeset in all caps. *Fix:* delete the note field, add the DOI or URL from the retrieved record, and brace-protect sentence-case titles.

12. **Minor [check after rebuild].** "L4: 12.The" (missing space) appears in the build, but the current source has the space. "Article ." needs an article number, which the ACM template fills at production. In Table 1, "Covers 130 reports" in the Fatouros row is redundant with the last row.

## C. Verdict

**Minor revision**, provided the rebuilt PDF actually includes the source fixes made at 07:54–07:55. If the 07:51 PDF were submitted as is, the verdict would be **major revision**, because its method section calls every frequency provisional and its count of full-text assessments does not reconcile.

## Top-5 fixes before submission
1. Recompile, then confirm in the PDF the new §3.3 arithmetic (55+104+8=167), the §3.4 author-confirmation and second-coder paragraph with κ, and the reworded §2 and §9.
2. Remove every "pack", "no pack text available" and "verified examples" artefact, plus the "pending author approval" comment.
3. Make §5.4 (excerpt-only review coding) consistent with the §9 full-text claim, either by reading the 21 reviews in full or by stating the exception.
4. Correct the R0582 benign/uncertain claim. Qualify the ARuleCon range and the Mohsin MTTR wording, and disclose the circularity of the [92]-based scale.
5. Clean the seven "Metadata from Scopus export" bib entries, move CyberRAG to §5.2, and relocate Threats to Validity before the Conclusion.
