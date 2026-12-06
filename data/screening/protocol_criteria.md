# Screening protocol: decision record (fixed 2026-10-29, before screening)

These criteria come from your answers on 2026-10-29. Claude Code turned your decisions into coded criteria. **[YOU] Review them and reword them in your own words before you screen.** The codes are what goes in `corpus.xlsx` → `ta_ec_code`.

**Amendment 2026-10-29:** EC7 (retracted) was added at your request, before screening started (0 records decided at that point).

## Inclusion criteria (all must hold)
| Code | Criterion | Source of the decision |
|---|---|---|
| IC1 | Published 2020–2026 | Time window 2020–2026 |
| IC2 | Peer-reviewed journal article or conference paper, in English. Any length. Surveys and reviews count | ar+cp, English; "No length limit"; "Include surveys"; "Peer-reviewed only" for snowballed records |
| IC3 | The system (or, for a survey, the systems surveyed) is **LLM / foundation-model based and agentic or autonomous**: an agent loop, tool use, multi-step planning, memory, multi-agent coordination, or acting on the environment. Conceptual frameworks without an evaluation also count | "Exclude non-agentic baseline"; "Include conceptual too" |
| IC4 | Addresses at least one in-scope task: intrusion/anomaly detection · alert triage · threat hunting / attack investigation · CTI extraction/enrichment · IR planning / playbooks · autonomous remediation (incl. RL+LLM hybrids) · forensics / post-incident reporting · offensive / pentest agents | Detection-side and response-side scope selections |

## Exclusion criteria (any one excludes)
| Code | Criterion |
|---|---|
| EC1 | No LLM / foundation-model component (e.g. RL-only or classical multi-agent systems) |
| EC2 | The LLM is used only as a classifier, detector or text generator, with no agentic behaviour (see IC3) |
| EC3 | The primary topic is the security **of** LLMs/agents themselves (prompt injection, jailbreaks, attacks on agents) |
| EC4 | Not a cybersecurity-operations task (another domain, or "anomaly detection" outside security) |
| EC5 | Not peer-reviewed or not a paper: preprint, thesis, editorial, front matter, proceedings-volume record; or not in English |
| EC6 | *(full-text stage only)* Full text not retrievable |
| EC7 | Retracted. Judged by `scripts\retraction_check.py` (OpenAlex `is_retracted`, with Crossref `updated-by` as fallback; both include the Retraction Watch database), not by reading the abstract. Applies at title/abstract **and** again at full text. **[YOU] reword** |

Title/abstract rule: if unsure, mark it `maybe` and decide at full text. Every `exclude` needs exactly one EC code. **EC7 takes precedence:** a record flagged `retracted` in the latest `retraction_check_<date>.csv` gets EC7 whatever else applies. Otherwise use the first code that applies, in the order EC1–EC6.

**Retraction check (EC7) procedure**
- Run it after the ACM merge and before the κ sample. Re-run it on the included set at full text, because a paper can be retracted after it passes screening.
- κ: EC7 is applied by script, not judged. Leave EC7 records out of the κ sample, and give rater 2 only EC1–EC6.
- The report is keyed by DOI, since R-ids change on a re-merge.
- Records with status `no_doi` or `not_found` were not checked automatically. Open each one on the publisher page and look for a retraction notice. Record what you find in `ta_note`.
- PRISMA: EC7 exclusions count in "Records excluded" (title/abstract), and at full text as their own line in `excluded_full_text_reasons`. `prisma.py` needs no change.
- **Post-ACM run 2026-10-29 (final corpus, 784 records): 0 retracted.** 757 not retracted (755 via OpenAlex, 2 via Crossref), 23 `no_doi`, 4 `not_found`: **27 to check by hand.** (The earlier pre-ACM run on 766 records also found 0.)
- The run of 2026-10-29 (pre-ACM corpus, 766 records) found **0 retracted**: 741 not retracted (739 via OpenAlex, 2 via Crossref), 21 `no_doi` and 4 `not_found`. The 25 still need your manual check.
- The references in `refs.bib` are checked separately (Tasks.md T6.3).

## Screening reliability (your decision, 2026-10-29)
- Primary screener: Rami Ahmed Kamel (all 784 records, title/abstract).
- Second rater on the kappa sample (>= 20%, min 50, seed 701, drawn after the ACM merge and after your screening): a **blind AI subagent** (Claude Code). It sees only IC1-IC4, EC1-EC6 and the sampled titles/abstracts, never your decisions. Disclosed in the AI-use table. Elicit was tested and cannot screen imported records. You resolve disagreements and record the rule.
- PRISMA citation-searching branch (your decision): 221 identified; 125 removed by automation tools (year/peer-review retrieval filters); 25 duplicates of database records; 71 screened.

## Amendment 2026-10-29 (your decision, after you had screened 12 records): dual blind AI screening with human adjudication
- Two independent AI raters, **Codex (OpenAI Codex CLI)** and **agy (Google Antigravity CLI)**, screen every record blind: title, abstract, keywords, venue and type, plus IC1-IC4 and EC1-EC5 verbatim. They never see your decisions or each other's, and they cannot run commands or use the internet. Each decision carries a verbatim evidence quote, checked by script against the record.
- **Agreements** (both include, or both exclude) are recorded as AI-agreed. You spot-check a random 10% (seed 701); if you overturn more than 2 in that sample, you review all of them.
- **Disagreements and any maybe** go to you, record by record, with both raters' decisions and quotes. You decide.
- **Your 12 earlier decisions (R0001-R0012):** where both AIs disagree with you, you re-adjudicate those records.
- Reported in section 3, section 4.3 and the threats to validity: Cohen's kappa between the two AI raters; their agreement with your 12 decisions; the spot-check overturn rate; and the number of records you adjudicated. Disclosed in the AI-use table. This replaces the single blind second rater planned above.
- **Rules fixed before adjudication (2026-10-30):**
  - The spot-check is **blind**. You see only the record, not the AI verdict, so the overturn rate is not anchored to the AIs.
  - An **overturn** means the record's route to full text changes: include or maybe goes to full text, exclude does not. A different EC code alone is not an overturn.
  - When both AIs exclude with different EC codes, the lower-numbered code is recorded (the "first code that applies" rule above).
  - Queue and spot-check decisions are made in `data/screening/adjudication.xlsx`. The AI briefs, raw replies, merge output and scripts are in `data/screening/ai_screening/`.
- **Results of the AI raters (2026-10-30, 784 records):**
  - Codex vs agy: kappa 0.753 over 3 categories, observed agreement 0.875. Kappa 0.824 over include/exclude only (n = 745, neither said maybe).
  - Agreements: 672 (263 include, 409 exclude). Spot-check sample: 67. Queue: 100.
  - Agreement with your 12 earlier decisions (all include): Codex 3/12, agy 3/12. Both AIs differed from you on 8.
  - You re-adjudicated those 8: 4 kept include (R0001, R0002, R0004, R0012), 2 moved to maybe (R0006, R0007), 2 moved to exclude (R0003 EC4, R0005 EC3).
  - Evidence quotes: agy 784/784 verbatim. Codex 744/784 strictly verbatim and 779/784 with all words present. Its 5 failures (R0117, R0219, R0247, R0420, R0759) are flagged in the sheet. The quote check is reported but is not a gate.
- **Spot-check result (2026-10-30):** you answered 8 of the 67 sampled agreements blind, in chat; the answers are in `data/screening/adjudication_chat.json`. Your route differed from both AIs on **5 of 8**: R0032, R0046, R0061, R0076 and R0083. Both AIs had excluded each of them, and you sent each to full text. That exceeds the threshold of 2, so the spot-check stopped early: the remaining 59 answers could not change the outcome.
- **Your decision (2026-10-30): the criteria stand as written, and you review all 772 records** (672 agreements and 100 queue) in `adjudication.xlsx`, sheet `full_review`, with both AIs' verdicts and quotes shown. The AIs are therefore advisory only, and every title/abstract decision is yours. Report in §3 and the threats to validity: the AI-AI kappa, the 5/8 spot-check overturn, and that all 784 decisions were made by you. *(Superseded by the next amendment.)*

## Amendment 2026-10-30 (your decision): disclosed AI decisions for the records you did not decide
You chose not to review the remaining 756 records yourself, and asked for Codex to decide them. Every decision stays attributed to whoever made it, in `corpus.xlsx` → `ta_note`.
- **Yours, labelled as yours:**
  - R0001-R0012;
  - your 8 blind spot-check answers;
  - R0013-R0021, decided in chat.
- **AI-decided (Codex + agy agreement):** records both AIs agreed on and you did not decide take the agreed decision. When the EC codes differ, the lowest code is recorded.
- **AI-decided (Codex adjudication):** queue records (a disagreement or a maybe) that you did not decide are adjudicated by a third Codex pass. It sees the record, IC1-IC4, EC1-EC5, and both raters' decisions and quotes. An adjudicator maybe goes to full text.
- This replaces "you review all 772" above. Most of the title/abstract screen is therefore AI-only, and the AI decisions were overturned on 5 of 8 in your blind spot-check, all toward inclusion. Report in §3, §4.3 and the threats to validity:
  - how many records you decided and how many the AIs decided;
  - the kappa;
  - the 5/8 overturn, and that the AI screen is probably stricter than your own reading;
  - that the adjudicator is the same model as rater 1, so it is not independent of it.

## Amendment 2026-10-30 (your decision, before full-text assessment): disclosed AI full-text eligibility
- **Retrieval:** the 367 reports sought (349 database + 18 citation searching) are listed in `data/screening/fulltext_retrieval_2026-10-30.csv`. Open-access PDFs are downloaded automatically, by your permission, into `data/fulltext/<id>.pdf` and logged in `download_log_2026-10-30.csv`. You retrieve the closed-access ones through the library. A report with no PDF at the cut-off counts as "not retrieved" (EC6).
- **Raters:** Codex and agy each judge every retrieved report blind, against IC1-IC4 and EC1-EC5. EC7 (retracted) is applied by script, and EC6 by retrieval status.
  - Both see the same excerpt of the text extracted with `pdftotext`: the first 7,000 characters (abstract, introduction and the start of the method) plus the last 2,000 (the conclusion). Each decision carries a verbatim quote, checked by script against the extracted text.
  - Full text allows no maybe. A rater that cannot decide answers `uncertain`, and the record goes to adjudication.
- **Agreements** are recorded as AI-decided (Codex + agy agreement). **Disagreements and uncertain records** are adjudicated by a third Codex pass that sees both verdicts, recorded as AI-decided (Codex adjudication).
- Report in §3 and the threats to validity:
  - that full-text eligibility was decided by AI, from an excerpt rather than the whole paper;
  - the kappa between the two AIs;
  - the adjudicated count;
  - that the adjudicator is the same model as rater 1;
  - how many reports were not retrieved.
- **Retrieval cut-off (your decision, 2026-10-30): retrieval stopped after the automatic open-access pass.** 65 PDFs were retrieved (48 at the best OA location, 17 from alternate OA copies). The other 302 count as not retrieved: database branch 290 of 349, citation-searching branch 12 of 18. They include the 227 closed-access reports, plus open-access links that were bot-blocked (HTTP 403/202) or returned HTML. Full-text assessment therefore covers 59 + 6 = 65 reports. **Threat to validity:** 82% of the reports sought were not assessed, and the included set is biased toward open-access papers.
  - *Updated later on 2026-10-30 (see "Corrections after the reference search"): R0014 retrieved, so the database branch now has 289 not retrieved and 60 assessed; 66 reports assessed in total.*
- **Full-text result (2026-10-30):** *(as first run; now 61 included after the corrections below)* 65 assessed. Codex vs agy kappa 0.220 (observed agreement 0.738); 48 agreements, 17 adjudicated by Codex. **59 included**, 6 excluded (EC2 4, EC5 2). Recorded in `data/extraction/extraction.xlsx` → `fulltext_qa`, each row labelled with who decided.

## Amendment 2026-10-30 (your decision): disclosed AI quality assessment and AI-assisted extraction
- **QA (QA1-QA4, Y/P/N, no cut-off):** Codex and agy each score every included study blind, with one verbatim quote per item, checked by script. Both see the same text: the extracted full text without its reference list, whole if it is up to 27,000 characters, otherwise the first 19,000 plus the last 8,000. Items where they differ are settled by a Codex adjudicator that sees both scores. Every score is labelled AI-scored in `fulltext_qa`.
- **Extraction:** Codex fills the factual fields from the full text (without references, up to 60,000 characters), in the paper's own terms, with a section reference. Every row is labelled "AI-extracted, to verify" and **you verify them**.
  - Because your codebook is still undefined, nothing is coded into categories. Defining the codebook and coding the categories is part of the taxonomy and stays yours.
  - `my_gap_note` and `annotated_bib` stay yours, and so do the taxonomy, critique, research gaps and synthesis.
- Report in §3 and the threats to validity: QA was AI-scored (report the kappa per item), and extraction was AI-drafted and verified by you.
- **QA result (2026-10-30, 59 studies), Codex vs agy:** *(the 2 studies added later: R0014 QA_total 3.0 and R0740 3.5, with 1 differing item each settled by Codex; QA_total over all 61: 2.0 (3), 2.5 (9), 3.0 (19), 3.5 (22), 4.0 (8))*

  | Item | Observed agreement | Kappa |
  |---|---|---|
  | QA1 | 1.000 | 1.00 |
  | QA2 | 0.814 | 0.61 |
  | QA3 | 0.763 | 0.55 |
  | QA4 | 0.932 | 0.83 |

  - 29 differing items (26 papers) were settled by Codex. 471 of 472 quotes were found in the text.
  - QA_total: 2.0 (n = 3), 2.5 (9), 3.0 (18), 3.5 (21), 4.0 (8). Recorded in `fulltext_qa`, labelled AI-scored.
  - Extraction: 59 rows in the `extraction` sheet, labelled "AI-extracted (Codex), to verify". **Your verification is still pending.**
- **Corrections after the reference search (2026-10-30, your decisions):**
  - **R0740** (Fatouros 2026, J. Cybersecur. Priv.): the AI full-text exclusion (EC5) had been made on a **wrong document**, an EBA factsheet that OpenAlex listed as an alternate open-access copy. You overrode it to **include**. The correct publisher PDF was then retrieved and checked; QA and extraction were run on it. The other 65 PDFs were checked: each one's text contains its record's title.
  - **R0014** (Addis 2026, IEEE Access): open access but bot-blocked in the automatic pass; retrieved in your Chrome at your request. Codex and agy both **included** it at full text. QA and extraction done.
  - **R0433** (Berkimbayev 2026, ICCSDFAI): closed access; your Chrome session has no institutional access, so it stays **not retrieved**. You could not download it from the library either, so it is closed as not retrieved, and its citation (S12) was dropped (your decision, 2026-10-30).
  - Effect on PRISMA: database branch not retrieved 289, assessed 60, included 57; citation-searching branch excluded 2 (EC2), included 4; **61 included**. `prisma.py` reconciles.
- **Retraction re-check at full text (EC7, 2026-10-30):** `scripts\retraction_check.py` was re-run (`data/screening/retraction_check_2026-10-30.csv`). All 59 included studies have a DOI and were checked automatically: **0 retracted**. *(R0014 and R0740, added later, have DOIs and were in the same 784-record check: not retracted.)* No EC7 exclusions at full text.

## Amendment 2026-11-05 (your decision): Jev as an extra AI audit rater on the T1.4 re-screen
Fixed before any Jev call. **[YOU] reword.**
- **Role:** an extra, disclosed AI rater, run **after** you finish the blind re-screen. It does not replace or change your decisions. The primary result is still your agreement with the original AI screening; Jev is reported as a sensitivity check.
- **Model:** TypeSafe Jev, pinned `jev-1.14.0` (endpoint `POST https://api.typesafe.ai/v1/systemone`). The model name in each reply is saved.
- **Input:** for each of the 476 rows, only title, abstract, venue and year: sheet columns C–F, the same as you saw. It gets no keywords, document type, AI decisions or decoy flags. EC5 is therefore weak from these fields.
- **Questions:** one Noul (yes/no probability) question per criterion, IC3, IC4 and EC1–EC5, with the criterion text copied verbatim from the tables above (`scripts/rescreen_jev.py`, `CRITERIA`).
- **Decision rule (fixed):**
  - a year outside 2020–2026 → exclude (IC1);
  - otherwise the first EC in the order EC1–EC5 with p ≥ 0.70 → exclude with that code;
  - otherwise p(IC3) ≥ 0.70, p(IC4) ≥ 0.70 and every EC < 0.30 → include;
  - otherwise maybe.
- **Raw output:** the per-question probabilities are saved (`review/out/T1.4_jev.csv`). Any other threshold is reported as sensitivity only and does not replace the fixed rule.
- **Metrics:**
  - Primary: agreement on the route to full text (include or maybe = to full text; exclude = not), the same overturn definition as above. Cohen's κ for you vs Jev, Jev vs the original AI, and you vs the original AI.
  - Secondary: three-category κ.
  - Jev's recall on the 60 seeded decoys.
- **Gate:** the script refuses to run until all 476 rows have your decision in column G. It opens the sheet read-only and never opens `rescreen_v2_key.csv`.
- **Amendment 2026-11-05b (your decision; before any Jev call and before any of your re-screen decisions, 0/476 decided):**
  - Jev runs **before** your re-screen instead of after it. The gate above is removed.
  - To keep your screen blind, Jev's output `review/out/T1.4_jev.csv` is **sealed**: you do not open it until all 476 of your decisions are saved. This is the same rule as for `rescreen_v2_key.csv`.
  - The run prints progress only (row count and record ID), never a decision.
  - Everything else above (model, input, questions, rule, metrics) is unchanged.

## Amendment 2026-11-06 (your decisions, after the T1.4 results): full human title/abstract screen; published versions only
Recorded by Claude Code from your chat answers. **[YOU] reword.**
- **Rest of the title/abstract screen:** you blind-screen the other 306 records the AI sent on (AI include or maybe, not on the v2 sheet; R0499 is judged in T1.3 and R0697 is a duplicate). Sheet `rescreen_v3.xlsx`, seed 701, same columns and criteria as v2; the AI decisions are in `rescreen_v3_key.csv`. After this, every title/abstract decision on the 784 records is yours. The v3 sheet has no decoys, so you know the AI sent all of them on. The blind estimate of agreement on AI inclusions comes from the 60 v2 decoys.
- **Report version:** only the published version of a report counts. A preprint (arXiv or another submitted version) of a paper with a published version does not stand in for it. A record whose published version cannot be obtained is **not retrieved (EC6)**. Records whose only version is the preprint (no other venue) are unaffected. Impact list: `data/extraction/preprint_policy_impact.md`.
- **Accepted manuscripts (your decision, 2026-11-07):** an authors' accepted manuscript (for example in an institutional repository) does **not** count as the published version. R0621 therefore stays EC6.

## Quality assessment (all full-text-assessed papers; no exclusion on quality)
| Code | Question | Score |
|---|---|---|
| QA1 | Are the research aims and the security task clearly stated? | Y = 1 · P = 0.5 · N = 0 |
| QA2 | Are the agent design, the LLM and the tools described in enough detail to reproduce? | Y / P / N |
| QA3 | Is the evaluation adequate (datasets or environment, baselines, metrics)? Conceptual papers and surveys are scored on the rigour of their argument or method instead | Y / P / N |
| QA4 | Do the authors discuss limitations, threats and risks? | Y / P / N |

The total runs from 0 to 4. **There is no cut-off.** The score weights the synthesis instead: report it per paper in the appendix and say in §5 where conclusions rest on low-scoring papers.

## Notes for §3 and the threats to validity
- Including surveys and conceptual papers as included studies is a deliberate choice. Say why in §3, and keep them as a separate stratum in the synthesis.
- The screened set exceeds the handout's 150–300 because the query was not tuned to a count (v7 decision; see `M1_Working.md` §D5).
- Threats to validity: the retraction check depends on the coverage of OpenAlex and Crossref on the check date. The 27 records it could not check by DOI (23 `no_doi`, 4 `not_found`) were followed up on 2026-11-04: 14 by scripted OpenAlex/Crossref title match and 8 by a web lookup of publisher pages run by an AI subagent (Claude Haiku), not by a person. No retraction or withdrawal notice was found. 5 remained unresolved because their publisher records could not be located (`data/screening/retraction_manual_2026-11-04.csv`, which gives the method and evidence URL for each record). [Amended 2026-11-04, T1.10; the earlier wording "checked by hand" did not match what was done. Pending author spot-check of 5 rows.]

## Amendment 2026-11-12 (author decisions, recorded by Claude Code; wording to be revised by the author in T2.1)

- **Agent-boundary rule (T1.7).** A human-mediated or advisory workflow counts as an agent system under IC3 when the LLM runs a multi-step loop that plans or selects the next step from earlier results, even if a human executes or approves the actions. Single-pass generation is EC2. Applied: all 19 flagged studies and R0219 stay included; R0075 stays EC2 (one inference pass).
- **Preprint-only copies** stay EC6 (report not retrieved) under the 2026-11-06 rule, including the 24 arXiv copies on the Step 5 sheet, R0211 (Research Square preprint) and R0007, R0057, R0717, R0756. Accepted manuscripts do not count: R0543 is EC6, like R0621.
- **Full-text decisions (Step 5, T1.3/T1.3b).** Included: R0001, R0170, R0172, R0210, R0219, R0221, R0223, R0346, R0348, R0380, R0428, R0503, R0729, R0734. Excluded: R0396 (EC1), R0413 (EC2), R0737 (EC5, main text not in English). Disagreements with both AI raters on R0001, R0219 and R0503 were adjudicated by the author (include).
- **Recheck of earlier exclusions (T1.5):** R0237 included on the publisher version; R0075 EC2 confirmed. Record: `data/extraction/exclusions_recheck_R_2026-11-12.md` (its remark about title mismatches is not supported: the corpus titles match the DOIs).
- **A full-text judgment overrides the author's own title/abstract exclusion** for R0001, as already decided for R0210 and R0223.
- **Report families (T1.6):** R0712 is a companion report of R0276 (one study). R0028/R0169, R0223/R0255 and R0097/R0276 are separate studies. R0697 is a duplicate of R0499.
- **Retraction check (T1.10):** 0 retracted; 5 records (R0073, R0082, R0244, R0268, R0700) could not be verified; none is an included study.
- **Flow after these decisions** (`scripts/build_flow.py`, `data/screening/record_status.csv`): 783 screened (712 database + 71 citation searching), 372 excluded at title/abstract, 411 sought, 356 not retrieved, 55 assessed, 4 excluded (EC1 1, EC2 2, EC5 1), **51 reports = 50 studies included**. Published versions requested 2026-11-07 had not arrived; late arrivals are assessed in a further pass.

## Amendment 2026-12-06

- **Stand-in report version rule (adopted 2026-11-19; supersedes the 2026-11-06 version rule and the 2026-11-12 preprint clause).** Whenever the published version of record cannot be retrieved, an openly accessible preprint or accepted manuscript of the same study is assessed as a stand-in, provided it matches the indexed record by title (similarity >= 0.95) and first author. The exact version assessed is logged per report in `fulltext_qa`, `ft_round3_decisions.xlsx`, and `ft_round4_decisions.xlsx`.
- **Round 3 full-text screening (Revision 2).** I assessed 104 additional full-text reports (53 published copies and 51 stand-ins), including 74 and excluding 30 (EC2: 18, EC4: 11, EC1: 1). All eligibility and coding judgments were my own; Codex and Antigravity (`agy`) suggestions were revealed only after my blind decisions were recorded.
- **Interim flow after Round 3.** Across 411 reports sought, 252 remained unretrieved, 159 were assessed in full text, 34 were excluded, and 125 reports (124 studies; `R0712` is a companion report of `R0276`) were included.
- **Round 4 retrieval (2026-12-05) and decisions (2026-12-06).** A final open-version sweep (`version_candidates_2026-12-05.csv`) recovered eight additional full texts: `R0031` and `R0073` (published, CEUR-WS), `R0043` (arXiv), `R0254`, `R0398`, `R0481`, and `R0619` (Zenodo author copies), and `R0773` (HAL accepted manuscript). I assessed all eight in `data/extraction/ft_round4_decisions.xlsx`, including five (`R0043`, `R0254`, `R0398`, `R0481`, `R0619`) and excluding three (`R0031` EC4, `R0073` EC2, `R0773` EC1), then merged them via `scripts/merge_round4.py`.
- **Retrieval freeze (2026-12-06).** A final verification pass (`version_candidates_2026-12-06.csv`) yielded no further retrievable full texts. Remaining open copies sit behind automated bot protections (ScienceDirect, SSRN, TechRxiv, preprints.org), require manual click-through (SciTePress), or fail TLS validation (ORBilu); bot protections were not bypassed. The remaining 244 unretrieved records (predominantly IEEE conference proceedings outside institutional holdings, Springer chapters, and paywalled journals) are logged as not retrieved (`EC6`), and the non-retrieval bias analysis (`data/extraction/retrieval_bias.md`) was re-run on the frozen set.
- **Final frozen PRISMA flow.** 1,197 records identified (976 database + 221 citation searching); 414 removed before screening; 783 screened at title/abstract (712 database + 71 citation searching); 372 excluded at title/abstract (327 + 45); 411 sought for retrieval (385 + 26); 244 not retrieved (59.4%); 167 assessed in full text (149 + 18); 37 excluded at full text (EC1: 3, EC2: 21, EC4: 12, EC5: 1); **130 reports = 129 studies included** (119 database + 11 citation searching).
