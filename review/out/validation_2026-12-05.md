# Validation statistics, 2026-12-05 (disclosure only; the author decided every record)

## 1. Hold-out: R's blind codes vs earlier AI-consensus codes (6 studies, seed 701)

| Variable | Exact match | Agreement (po) | Cohen's κ | Differences (R blind / earlier code) |
|---|---|---|---|---|
| study_type | 6/6 | 1.00 | nan | - |
| RQ1 task_stage | 4/6 | 0.95 | 0.89 | R0174: alert triage; forensics/reporting; ir planning/playbooks; remediation; threat hunting/investigation / forensics/reporting; ir planning/playbooks; remediation; threat hunting/investigation<br>R0311: detection; forensics/reporting; offensive/pentest / forensics/reporting; offensive/pentest |
| RQ1 orientation | 3/6 | 0.50 | 0.31 | R0311: defensive / offensive<br>R0320: dual / offensive<br>R0701: dual / offensive |
| RQ2 architecture | 5/6 | 0.83 | 0.74 | R0197: mixed / multi-agent |
| RQ2 adaptation | 6/6 | 1.00 | 1.00 | - |
| RQ4 code_available | 6/6 | 1.00 | 1.00 | - |
| RQ4 data_available | 4/6 | 0.67 | 0.50 | R0197: yes (no url) / not stated<br>R0320: yes (no url) / not stated |

Overall exact match: 34/42 (81%). Multi-label fields: po and κ over present/absent per label. With n = 6, κ is unstable; report it with the exact-match counts.

## 2. Round-3 full texts: R vs AI second raters

R's round-3 full-text decisions: 74 include, 30 exclude (EC1 1, EC2 18, EC4 11); accept_ai_codes = Y on 62 rows.

### 21 blind rows (R decided before seeing AI)

| Comparison | Decision agreement | κ (include/exclude) | EC match when both exclude |
|---|---|---|---|
| R vs Codex | 13/19 (68%) | 0.30 | 3/3 |
| R vs agy | 17/20 (85%) | 0.69 | 6/6 |

R's decision differs from both raters: 4
- R0098 (R = exclude EC2; Codex = include -; agy = unsure -)
- R0542 (R = exclude EC4; Codex = include -; agy = include -)
- R0543 (R = exclude EC2; Codex = include -; agy = include -)
- R0757 (R = exclude EC2; Codex = include -; agy = include -)

### 83 rows (R saw AI suggestions)

| Comparison | Decision agreement | κ (include/exclude) | EC match when both exclude |
|---|---|---|---|
| R vs Codex | 73/82 (89%) | 0.63 | 10/10 |
| R vs agy | 81/81 (100%) | 1.00 | 19/19 |

R's decision differs from both raters: 0

### Code agreement on the 11 blind includes

| Field | R vs Codex exact | R vs agy exact |
|---|---|---|
| study_type | 11/11 | 11/11 |
| task_stage | 6/11 | 9/11 |
| orientation | 10/11 | 10/11 |
| architecture | 9/11 | 9/11 |
| adaptation | 10/11 | 10/11 |
| code_available | 11/11 | 11/11 |
| data_available | 10/11 | 10/11 |
| QA1 | 11/11 | 11/11 |
| QA2 | 8/11 | 8/11 |
| QA3 | 9/11 | 11/11 |
| QA4 | 10/11 | 6/11 |
| primary_secondary | 11/11 | 11/11 |
