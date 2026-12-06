# Corpus analysis summary (numbers only; regenerate with scripts/corpus_analysis.py)

Included reports: 130 (source: record_status.csv + confirm_includes.xlsx)

## study_type
- empirical: 94 (72.3%)
- review: 21 (16.2%)
- conceptual: 8 (6.2%)
- benchmark: 7 (5.4%)

## task_stage
- offensive/pentest: 64 (49.2%)
- detection: 62 (47.7%)
- forensics/reporting: 42 (32.3%)
- remediation: 41 (31.5%)
- IR planning/playbooks: 40 (30.8%)
- threat hunting/investigation: 37 (28.5%)
- alert triage: 27 (20.8%)
- CTI: 26 (20.0%)

## orientation
- defensive: 66 (50.8%)
- dual: 48 (36.9%)
- offensive: 16 (12.3%)

## architecture
- multi-agent: 60 (46.2%)
- single-agent: 39 (30.0%)
- mixed: 17 (13.1%)
- not applicable: 14 (10.8%)

## adaptation
- prompting: 128 (98.5%)
- RAG: 83 (63.8%)
- fine-tuning: 33 (25.4%)
- RL: 15 (11.5%)

## code_available
- not stated: 79 (60.8%)
- yes (URL): 46 (35.4%)
- no: 5 (3.8%)

## data_available
- yes (URL): 46 (35.4%)
- yes (no URL): 44 (33.8%)
- not stated: 32 (24.6%)
- no: 8 (6.2%)

## autonomy_level
- L4: 41 (31.5%)
- L1: 30 (23.1%)
- not determinable: 21 (16.2%)
- L2: 19 (14.6%)
- L3: 19 (14.6%)

## primary_secondary
- primary: 109 (83.8%)
- secondary: 21 (16.2%)

## Studies per year
- 2023: 1
- 2024: 5
- 2025: 47
- 2026: 77

## task_by_architecture
| task | single-agent | multi-agent | mixed | not applicable |
|---|---|---|---|---|
| detection | 19 | 24 | 10 | 9 |
| alert triage | 6 | 9 | 5 | 7 |
| threat hunting/investigation | 11 | 13 | 6 | 7 |
| CTI | 3 | 8 | 8 | 7 |
| IR planning/playbooks | 8 | 20 | 5 | 7 |
| remediation | 8 | 18 | 8 | 7 |
| forensics/reporting | 14 | 14 | 8 | 6 |
| offensive/pentest | 17 | 29 | 9 | 9 |

## task_by_autonomy
| task | L0 | L1 | L2 | L3 | L4 | not determinable |
|---|---|---|---|---|---|---|
| detection | 0 | 20 | 9 | 6 | 12 | 15 |
| alert triage | 0 | 8 | 6 | 2 | 3 | 8 |
| threat hunting/investigation | 0 | 11 | 6 | 2 | 6 | 12 |
| CTI | 0 | 6 | 4 | 0 | 3 | 13 |
| IR planning/playbooks | 0 | 12 | 6 | 5 | 6 | 11 |
| remediation | 0 | 2 | 7 | 7 | 13 | 12 |
| forensics/reporting | 0 | 11 | 8 | 7 | 5 | 11 |
| offensive/pentest | 0 | 6 | 8 | 12 | 24 | 14 |

## task_by_orientation
| task | defensive | offensive | dual | unclear |
|---|---|---|---|---|
| detection | 44 | 1 | 17 | 0 |
| alert triage | 21 | 0 | 6 | 0 |
| threat hunting/investigation | 27 | 0 | 10 | 0 |
| CTI | 13 | 0 | 13 | 0 |
| IR planning/playbooks | 29 | 0 | 11 | 0 |
| remediation | 28 | 0 | 13 | 0 |
| forensics/reporting | 22 | 4 | 16 | 0 |
| offensive/pentest | 3 | 16 | 45 | 0 |

## Artifact availability (primary studies, n = 109)
- code (URL) and data: 42
- code only: 0
- data only: 40
- neither: 27

## Quality
- QA_total >= 3: 112 of 130 (86.2%)
- distribution: {1.5: 2, 2.0: 2, 2.5: 14, 3.0: 40, 3.5: 39, 4: 33}
- QA>=3 ids: R0001, R0014, R0025, R0035, R0039, R0040, R0043, R0044, R0057, R0068, R0077, R0092, R0095, R0097, R0099, R0107, R0115, R0139, R0154, R0156, R0162, R0170, R0171, R0174, R0197, R0210, R0214, R0223, R0237, R0249, R0255, R0276, R0284, R0289, R0295, R0300, R0302, R0309, R0311, R0315, R0319, R0320, R0322, R0340, R0345, R0346, R0347, R0359, R0363, R0364, R0365, R0369, R0371, R0380, R0381, R0384, R0409, R0421, R0427, R0428, R0439, R0440, R0447, R0448, R0451, R0452, R0456, R0463, R0466, R0469, R0479, R0480, R0481, R0484, R0485, R0489, R0503, R0519, R0527, R0528, R0538, R0541, R0544, R0549, R0558, R0565, R0572, R0576, R0581, R0582, R0594, R0600, R0619, R0621, R0691, R0698, R0699, R0701, R0702, R0703, R0704, R0707, R0712, R0713, R0729, R0734, R0735, R0744, R0746, R0749, R0765, R0772

- QA1: {'Y': 128, 'P': 2}
- QA2: {'P': 77, 'Y': 50, 'N': 3}
- QA3: {'P': 55, 'Y': 74, 'N': 1}
- QA4: {'Y': 96, 'N': 3, 'P': 31}

- autonomy in QA>=3 subset: {'L1': 27, 'L2': 17, 'L3': 16, 'L4': 34, 'not determinable': 18}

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
