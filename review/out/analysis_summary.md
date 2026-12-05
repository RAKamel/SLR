# Corpus analysis summary (numbers only; regenerate with scripts/corpus_analysis.py)

Included reports: 125 (source: record_status.csv + confirm_includes.xlsx)

## study_type
- empirical: 91 (72.8%)
- review: 20 (16.0%)
- benchmark: 7 (5.6%)
- conceptual: 7 (5.6%)

## task_stage
- offensive/pentest: 62 (49.6%)
- detection: 61 (48.8%)
- forensics/reporting: 41 (32.8%)
- remediation: 39 (31.2%)
- IR planning/playbooks: 37 (29.6%)
- threat hunting/investigation: 36 (28.8%)
- alert triage: 26 (20.8%)
- CTI: 24 (19.2%)

## orientation
- defensive: 63 (50.4%)
- dual: 39 (31.2%)
- offensive: 23 (18.4%)

## architecture
- multi-agent: 57 (45.6%)
- single-agent: 36 (28.8%)
- mixed: 18 (14.4%)
- not applicable: 14 (11.2%)

## adaptation
- prompting: 123 (98.4%)
- RAG: 79 (63.2%)
- fine-tuning: 31 (24.8%)
- RL: 15 (12.0%)

## code_available
- not stated: 75 (60.0%)
- yes (URL): 44 (35.2%)
- no: 6 (4.8%)

## data_available
- yes (no URL): 43 (34.4%)
- yes (URL): 41 (32.8%)
- not stated: 31 (24.8%)
- no: 10 (8.0%)

## autonomy_level
- L4: 41 (32.8%)
- L1: 28 (22.4%)
- not determinable: 20 (16.0%)
- L2: 18 (14.4%)
- L3: 18 (14.4%)

## primary_secondary
- primary: 105 (84.0%)
- secondary: 20 (16.0%)

## Studies per year
- 2023: 1
- 2024: 4
- 2025: 45
- 2026: 75

## task_by_architecture
| task | single-agent | multi-agent | mixed | not applicable |
|---|---|---|---|---|
| detection | 18 | 24 | 10 | 9 |
| alert triage | 6 | 9 | 5 | 6 |
| threat hunting/investigation | 10 | 11 | 7 | 8 |
| CTI | 3 | 6 | 8 | 7 |
| IR planning/playbooks | 6 | 17 | 6 | 8 |
| remediation | 7 | 18 | 8 | 6 |
| forensics/reporting | 13 | 13 | 8 | 7 |
| offensive/pentest | 16 | 29 | 9 | 8 |

## task_by_autonomy
| task | L0 | L1 | L2 | L3 | L4 | not determinable |
|---|---|---|---|---|---|---|
| detection | 0 | 19 | 9 | 7 | 12 | 14 |
| alert triage | 0 | 8 | 6 | 2 | 3 | 7 |
| threat hunting/investigation | 0 | 11 | 5 | 2 | 6 | 12 |
| CTI | 0 | 4 | 4 | 0 | 3 | 13 |
| IR planning/playbooks | 0 | 10 | 5 | 5 | 6 | 11 |
| remediation | 0 | 2 | 6 | 7 | 13 | 11 |
| forensics/reporting | 0 | 10 | 8 | 7 | 5 | 11 |
| offensive/pentest | 0 | 6 | 8 | 11 | 24 | 13 |

## task_by_orientation
| task | defensive | offensive | dual | unclear |
|---|---|---|---|---|
| detection | 43 | 2 | 16 | 0 |
| alert triage | 21 | 0 | 5 | 0 |
| threat hunting/investigation | 26 | 0 | 10 | 0 |
| CTI | 11 | 0 | 13 | 0 |
| IR planning/playbooks | 26 | 0 | 11 | 0 |
| remediation | 27 | 0 | 12 | 0 |
| forensics/reporting | 21 | 4 | 16 | 0 |
| offensive/pentest | 3 | 23 | 36 | 0 |

## Artifact availability (primary studies, n = 105)
- code (URL) and data: 39
- code only: 1
- data only: 37
- neither: 28

## Quality
- QA_total >= 3: 109 of 125 (87.2%)
- distribution: {2.0: 2, 2.5: 14, 3.0: 40, 3.5: 39, 4: 30}
- QA>=3 ids: R0001, R0014, R0025, R0035, R0039, R0040, R0044, R0057, R0068, R0077, R0092, R0095, R0097, R0099, R0107, R0115, R0139, R0154, R0156, R0162, R0170, R0171, R0174, R0197, R0210, R0214, R0223, R0249, R0255, R0276, R0284, R0289, R0295, R0300, R0302, R0309, R0311, R0315, R0319, R0320, R0322, R0340, R0345, R0346, R0347, R0348, R0359, R0363, R0364, R0365, R0369, R0371, R0380, R0381, R0384, R0409, R0421, R0427, R0428, R0439, R0440, R0447, R0448, R0451, R0452, R0456, R0463, R0466, R0469, R0479, R0480, R0484, R0485, R0489, R0503, R0519, R0527, R0528, R0538, R0541, R0544, R0549, R0558, R0565, R0572, R0576, R0581, R0582, R0594, R0600, R0621, R0691, R0698, R0699, R0701, R0702, R0703, R0704, R0707, R0712, R0713, R0729, R0734, R0735, R0744, R0746, R0749, R0765, R0772

- QA1: {'Y': 125}
- QA2: {'P': 78, 'Y': 44, 'N': 3}
- QA3: {'P': 51, 'Y': 73, 'N': 1}
- QA4: {'Y': 96, 'N': 3, 'P': 26}

- autonomy in QA>=3 subset: {'L1': 27, 'L2': 16, 'L3': 14, 'L4': 34, 'not determinable': 18}

## Second coder (human-human, 20% sample, seed 701)
| Field | n | Exact match | po | κ |
|---|---|---|---|---|
| study_type | 25 | 25/25 | 1.00 | 1.00 |
| task_stage | 25 | 22/25 | 0.98 | 0.94 |
| orientation | 25 | 18/25 | 0.72 | 0.58 |
| architecture | 25 | 20/25 | 0.80 | 0.64 |
| adaptation | 25 | 24/25 | 0.99 | 0.98 |
| code_available | 25 | 24/25 | 0.96 | 0.93 |
| data_available | 25 | 20/25 | 0.80 | 0.69 |
| QA1 | 25 | 24/25 | 0.96 | 0.00 |
| QA2 | 25 | 17/25 | 0.68 | 0.42 |
| QA3 | 25 | 21/25 | 0.84 | 0.67 |
| QA4 | 25 | 19/25 | 0.76 | 0.45 |
| primary_secondary | 25 | 25/25 | 1.00 | 1.00 |

Inclusion: second coder include 25/25 of the author's includes. Overall exact match 259/300 (86%). Multi-label fields: κ over present/absent per label.
