# Prior-review facts (reviewer point m2): where each cell in `paper/tables/prior_reviews.tex` comes from

Filled by Claude Code on 2026-12-06 from each review's own text; no value is from memory.
Reviewer numbers refer to the reference list of the PDF the reviewer read (`SLR_Submission_Ramy_Kamel_FINAL.pdf`).
Check each row against the source before you rely on it; the last column of the table ("What this review adds") is yours.

| Reviewer ref | Key | Source read | Facts and location |
|---|---|---|---|
| [34] | `S8_Hasanov_2024` (10.1109/access.2024.3505983) | local PDF `data/fulltext/recovered/R0098.pdf` | 177 articles, 2018–2024 (abstract p.1); "simplified adaptation" of Kitchenham + PRISMA; sources arXiv, IEEE Xplore, ResearchGate, Scopus, Google Scholar, ScienceDirect, SpringerLink, ACM DL (p.3); 3 RQs (p.2) |
| [74] | `S1_Xu_2025` (10.1145/3769676) | local arXiv v5 (22 Sep 2025) `data/fulltext/recovered/R0699.pdf` | 185 papers (abstract); year filter 2019–2025; ACM DL, IEEE Xplore, ScienceDirect, Web of Science, Springer, Wiley, arXiv; forward/backward snowballing (p.7); fine-grained quality assessment QAC#1… (p.8); 4 RQs (p.5). The published TOSEM version may differ slightly. |
| [65] | `S3_Srinivas_2025` (10.3390/jcp5040095) | MDPI open-access HTML | 2022–2025, last searched 15 Jul 2025; IEEE Xplore [their ref 7], arXiv, ACM DL + NDSS / USENIX Security / CCS / S&P archives; >600 initial pool, 510 after preliminary screening; "Each of the 105 papers was independently reviewed by four authors"; PRISMA-style flow (Fig. 1) and PRISMA 2020 checklist (Table S1); eight SOC tasks. Check Fig. 1 if you want the exact final number. |
| [27] | `S2_Habibzadeh_2026` (10.1155/jece/3383674) | Wiley open-access HTML | Kitchenham guidelines; ScienceDirect, SpringerLink, IEEE Xplore, ACM DL, arXiv + Google Scholar; 2021–2025; 216 articles; 5 RQs; NIST CSF + MITRE ATT&CK; TRL framework |
| [76] | `S5_Xu_2026` (10.1007/s10462-026-11563-0) | Springer HTML | "structured literature review"; Web of Science, Google Scholar, arXiv, SpringerLink, ACM DL, IEEE Xplore, ACL Anthology; 2022–2025; 4 RQs; **no total number of reviewed papers found in the text** (shown as "not stated"; check the PDF) |
| [24] | `R0740_Fatouros_2026` (10.3390/jcp6050159) | local PDF `data/fulltext/R0740.pdf` (also `jcp-06-00159-v2.pdf`) | PRISMA 2020; 59 structured web-search queries + citation chaining; Jan 2022–Apr 2026; 59 primary studies; five dimensions incl. HITL posture and E1–E4 evaluation rigor (abstract p.1; flow p.12); coverage check on six databases (p.9) |

## Issues for you

1. **Duplicate entry:** the TOSEM review by Xu et al. ([74]) exists twice, as `S1_Xu_2025` in `selected_refs.bib` and as `R0699_Xu_2026` in `included_studies.bib` (same DOI). It is both a background reference and an included (secondary) study, so the reference list prints it twice. Decide which key to keep; Claude Code can then merge the two (mechanics only).
2. **Fatouros [24] is also an included study** (R0740, secondary). Your text should say that two of the six compared reviews are also in the corpus (R0699, R0740).
3. `S6_Chen_2024`, `S7_Kheddar_2025`, `S9_He_2025` are cited in `02-background.tex` but were not among the reviewer's six; add rows for them only if you want.

## How to use the table

Add `\input{tables/prior_reviews}` in `paper/sections/02-background.tex` after the paragraph on existing reviews, and replace each `[R]` in the last column with your own sentence.
