# T1.4 results: blind human re-screen of the AI title/abstract exclusions

Computed by `scripts/rescreen_results.py` (Claude Code, 2026-11-05) after all 476 author decisions were saved.
The key and the Jev output were read only by the script, after that. Metrics as fixed in `protocol_criteria.md` (amendment 2026-11-05).

## Author decisions

| | include | maybe | exclude | total |
|---|---|---|---|---|
| AI exclusions | 21 | 56 | 339 | 416 |
| decoys (AI include/maybe) | 42 | 12 | 6 | 60 |
| all | 63 | 68 | 345 | 476 |

## Primary: AI false-exclusion (overturn) rate

Of the **416** records the AI excluded at title/abstract, you sent **77** to full text (21 include, 56 maybe): **18.5%** (Wilson 95% CI 15.1%–22.5%).

On the 339 records you also excluded, your EC code matched the AI's in 273 (80.5%).

## Agreement (route = full text vs exclude; three-category = include / maybe / exclude)

| Pair | n | route po | route κ | 3-cat po | 3-cat κ |
|---|---|---|---|---|---|
| you vs original AI | 476 | 0.826 | 0.475 | 0.815 | 0.471 |
| you vs Jev | 476 | 0.700 | 0.395 | 0.601 | 0.289 |
| Jev vs original AI | 476 | 0.605 | 0.200 | 0.534 | 0.141 |

## Decoy recall (60 records the AI sent on at title/abstract)

- You routed 54/60 to full text.
- Jev routed 53/60 to full text.

Decoys you excluded (AI had sent them on; all were later *not retrieved*, none is an included study). **R decides** whether these change the PRISMA flow in T1.8: only 60 of the AI's include/maybe records had a human look, so applying this to the 6 alone is a methods choice (the plan, gaps_mit.html T1.4, covers only your includes/maybes on AI exclusions):

| id | your EC | your note |
|---|---|---|
| R0002 | EC2 | Reviews testing LLMs, not LLM-based agentic operations. |
| R0046 | EC4 | UAV decision accountability and audit logging, not cybersecurity incident forensics. |
| R0149 | EC1 |  |
| R0226 | EC2 | Specialized LLM classifiers feed an evaluator; no planning, tools, memory, or action loop is described. |
| R0259 | EC2 | Telemetry extraction and output orchestration do not establish an LLM agent loop. |
| R0402 | EC4 | Autonomous outage recovery; no cybersecurity incident-response task is established. |

**Reading the κ values:** the sheet is not a random sample of the 784 screened records. It holds every AI exclusion plus 60 seeded AI inclusions, so κ here describes agreement on this enriched set, not on the full corpus. The overturn rate on the 416 AI exclusions is the primary result.

## Jev on the 416 AI exclusions (sensitivity only)

Jev sent 181 to full text; 61 of them are among your 77.
You sent on but Jev excluded: 16. Jev sent on but you excluded: 120.

The 77 overturned records are listed in `rescreen_v2_to_fulltext.csv`; they enter full-text retrieval (T1.1) and eligibility (T1.3).
