# Impact of the "published version only" rule (author decision 2026-11-06)

Status: **waiting on R** (confirm before it is applied to `extraction_v2.xlsx` and PRISMA). Claude Code built this list on 2026-11-06 from `data/fulltext/identity_check_2026-11-04.csv` (column `version_guess`, an automatic guess from DOI, arXiv id and preprint markers in the PDF). The guess is not proof, so each row needs your check of the local PDF against the published record.

## Included studies (60 with a local full text)

| version_guess | n | ids | effect under the rule |
|---|---|---|---|
| published | 22 | R0014, R0025, R0044, R0156, R0174, R0197, R0210, R0284, R0295, R0309, R0311, R0322, R0363, R0371, R0384, R0427, R0440, R0485, R0730, R0735, R0740, R0759 | stay included |
| preprint | 35 | R0028, R0039, R0040, R0070, R0095, R0097, R0139, R0200, R0208, R0223, R0276, R0315, R0316, R0340, R0347, R0350, R0365, R0409, R0447, R0448, R0451, R0480, R0484, R0496, R0528, R0538, R0541, R0556, R0567, R0582, R0621, R0698, R0701, R0703, R0712 | become **not retrieved (EC6)** unless the published version is obtained |
| unknown | 3 | R0249, R0320, R0477 | you check the PDF |

So, before any recovery, the included set would fall from 60 to between 22 and 25 studies.

## The six full-text exclusions (T1.5)

| id | version_guess | effect |
|---|---|---|
| R0007, R0057, R0717, R0756 | preprint | become not retrieved (EC6); their earlier exclusion reason no longer applies |
| R0075, R0237 | published | re-decided on the complete paper as planned |

## Ways to get the published versions (all mechanical, no change to the rule)

- Ajman University library or interlibrary loan for the IEEE, ACM, Springer and Elsevier versions.
- The T1.2 author requests: add these 35 + 4 to `author_requests.csv`, asking for the published version.
- Some "preprint" copies may in fact be the accepted manuscript or the camera-ready version posted by the authors. Whether an accepted manuscript counts as the "published version" is a rule detail for you to state.

## Still to check

The 41 reports for Step 5 (24 recovered on 2026-11-04 and 17 on 2026-11-05) need the same check. The 17 new ones have not yet been run through `identity_check.py`.
