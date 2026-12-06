# Corpus analysis summary (numbers only; regenerate with scripts/corpus_analysis.py)

Included reports: 130 (source: record_status.csv + confirm_includes.xlsx)

## study_type
- empirical: 94 (72.3%)
- review: 21 (16.2%)
- conceptual: 8 (6.2%)
- benchmark: 7 (5.4%)

## task_stage
- detection: 64 (49.2%)
- offensive/pentest: 64 (49.2%)
- forensics/reporting: 42 (32.3%)
- remediation: 41 (31.5%)
- IR planning/playbooks: 40 (30.8%)
- threat hunting/investigation: 37 (28.5%)
- alert triage: 27 (20.8%)
- CTI: 24 (18.5%)

## orientation
- defensive: 66 (50.8%)
- dual: 41 (31.5%)
- offensive: 23 (17.7%)

## architecture
- multi-agent: 59 (45.4%)
- single-agent: 38 (29.2%)
- mixed: 18 (13.8%)
- not applicable: 15 (11.5%)

## adaptation
- prompting: 128 (98.5%)
- RAG: 83 (63.8%)
- fine-tuning: 33 (25.4%)
- RL: 16 (12.3%)

## code_available
- not stated: 79 (60.8%)
- yes (URL): 45 (34.6%)
- no: 6 (4.6%)

## data_available
- yes (no URL): 44 (33.8%)
- yes (URL): 43 (33.1%)
- not stated: 33 (25.4%)
- no: 10 (7.7%)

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
| detection | 19 | 25 | 10 | 10 |
| alert triage | 6 | 9 | 5 | 7 |
| threat hunting/investigation | 11 | 11 | 7 | 8 |
| CTI | 3 | 6 | 8 | 7 |
| IR planning/playbooks | 8 | 18 | 6 | 8 |
| remediation | 8 | 18 | 8 | 7 |
| forensics/reporting | 14 | 13 | 8 | 7 |
| offensive/pentest | 16 | 30 | 9 | 9 |

## task_by_autonomy
| task | L0 | L1 | L2 | L3 | L4 | not determinable |
|---|---|---|---|---|---|---|
| detection | 0 | 21 | 9 | 7 | 12 | 15 |
| alert triage | 0 | 8 | 6 | 2 | 3 | 8 |
| threat hunting/investigation | 0 | 11 | 6 | 2 | 6 | 12 |
| CTI | 0 | 4 | 4 | 0 | 3 | 13 |
| IR planning/playbooks | 0 | 12 | 6 | 5 | 6 | 11 |
| remediation | 0 | 2 | 7 | 7 | 13 | 12 |
| forensics/reporting | 0 | 11 | 8 | 7 | 5 | 11 |
| offensive/pentest | 0 | 6 | 8 | 12 | 24 | 14 |

## task_by_orientation
| task | defensive | offensive | dual | unclear |
|---|---|---|---|---|
| detection | 45 | 2 | 17 | 0 |
| alert triage | 21 | 0 | 6 | 0 |
| threat hunting/investigation | 27 | 0 | 10 | 0 |
| CTI | 11 | 0 | 13 | 0 |
| IR planning/playbooks | 29 | 0 | 11 | 0 |
| remediation | 28 | 0 | 13 | 0 |
| forensics/reporting | 22 | 4 | 16 | 0 |
| offensive/pentest | 3 | 23 | 38 | 0 |

## Artifact availability (primary studies, n = 109)
- code (URL) and data: 40
- code only: 1
- data only: 39
- neither: 29

## Quality
- QA_total >= 3: 112 of 130 (86.2%)
- distribution: {1.5: 1, 2.0: 2, 2.5: 15, 3.0: 41, 3.5: 40, 4: 31}
- QA>=3 ids: R0001, R0014, R0025, R0035, R0039, R0040, R0043, R0044, R0057, R0068, R0077, R0092, R0095, R0097, R0099, R0107, R0115, R0139, R0154, R0156, R0162, R0170, R0171, R0174, R0197, R0210, R0214, R0223, R0249, R0255, R0276, R0284, R0289, R0295, R0300, R0302, R0309, R0311, R0315, R0319, R0320, R0322, R0340, R0345, R0346, R0347, R0348, R0359, R0363, R0364, R0365, R0369, R0371, R0380, R0381, R0384, R0409, R0421, R0427, R0428, R0439, R0440, R0447, R0448, R0451, R0452, R0456, R0463, R0466, R0469, R0479, R0480, R0481, R0484, R0485, R0489, R0503, R0519, R0527, R0528, R0538, R0541, R0544, R0549, R0558, R0565, R0572, R0576, R0581, R0582, R0594, R0600, R0619, R0621, R0691, R0698, R0699, R0701, R0702, R0703, R0704, R0707, R0712, R0713, R0729, R0734, R0735, R0744, R0746, R0749, R0765, R0772

- QA1: {'Y': 129, 'P': 1}
- QA2: {'P': 80, 'Y': 46, 'N': 4}
- QA3: {'P': 54, 'Y': 75, 'N': 1}
- QA4: {'Y': 98, 'N': 3, 'P': 29}

- autonomy in QA>=3 subset: {'L1': 28, 'L2': 17, 'L3': 15, 'L4': 34, 'not determinable': 18}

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
