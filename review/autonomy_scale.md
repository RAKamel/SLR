# Cyber-Operations LLM Agent Autonomy Scale (L0–L4)

## Overview

This five-level ordinal scale (`L0`–`L4`, plus `not determinable`) classifies the **operational autonomy and human oversight** of LLM-based agentic systems in cybersecurity operations across both defensive (SOC, detection, triage, CTI, incident response, remediation, forensics) and offensive (penetration testing, red teaming, exploit generation) tasks. Autonomy is coded as an operational permission and oversight property—who decides, who acts on the environment, and where the human approves or monitors—distinct from raw model capability.

## Levels

| Code | Name | Definition (Decision, Action, Human Oversight) |
|---|---|---|
| **L0** | Manual / No Agent Autonomy | The human operator makes all operational decisions and executes every action on the environment without agentic planning or autonomous tool execution. |
| **L1** | Advisory / Decision Support (Human Executes) | The LLM agent analyzes inputs, plans steps, or generates candidate commands, rules, or reports, while the human operator decides what to accept and manually executes all actions on the environment. |
| **L2** | Human-Gated Execution (Human-in-the-Loop) | The LLM agent autonomously plans and runs analytical or read-only tools, but every state-changing or consequential action on the environment requires explicit human approval, confirmation, or editing before execution. |
| **L3** | Bounded / Conditional Autonomy (Human-on-the-Loop) | The LLM agent autonomously plans and executes state-changing actions within predefined guardrails, risk thresholds, or budgets, while a human monitors execution, handles escalated high-risk actions, or retains override/rollback control. |
| **L4** | Unsupervised End-to-End Execution (Human-out-of-the-Loop) | Given an initial goal or scenario prompt, the LLM agent autonomously plans, invokes tools, adapts to environment feedback, and executes multi-step actions directly on the live or emulated environment until completion or budget exhaustion with no human intervention during execution. |
| **not determinable** | Not Determinable | The paper provides insufficient evidence to assign a single operational autonomy level (e.g., secondary surveys/reviews spanning heterogeneous systems, or papers that omit how actions are executed and overseen). |

## Coding Rules

1. **L0**: Assign only when the paper evaluates a purely manual human baseline or non-agentic workflow with no LLM planning or action generation.
2. **L1**: Assign when quotes show the LLM recommends commands, playbooks, patches, explanations, or investigative findings, and a human operator manually enters commands, commits changes, or executes actions (e.g., *"manually entering the commands recommended at each step"*, *"human expert executes the LLM's directives"*, *"generates remediation guidance for human review; does not autonomously execute"*).
3. **L2**: Assign when the agent itself interfaces with tools or environments to gather evidence or prepare actions, but pauses at an explicit approval gate before executing state-changing actions (e.g., *"human interrupt for verification/approval before execution"*, *"only the PR author can commit"*, *"requires human approval before applying configuration changes"*).
4. **L3**: Assign when the agent autonomously executes routine or low-risk state-changing actions on the environment while escalating high-risk/ambiguous decisions to humans, enforcing risk-score thresholds (e.g., `EXECUTE` / `HOLD` / `ESCALATE`), or operating under active human monitoring with rollback/override controls.
5. **L4**: Assign when the agent runs a closed loop directly against an emulated, containerized, or live environment (SSH, Kali VM, CybORG/CAGE, SIEM/SOAR sandbox, honeypot, network testbed) and executes state-changing actions until task completion, `<finished>`, or step/time budget exhaustion with **no human in the execution loop** (e.g., *"completes a full testing cycle without human intervention"*, *"autonomously executes mitigation workflows without human intervention"*).
6. **`not determinable`**: Assign when (a) the study is a secondary survey/review covering multiple external systems across differing autonomy levels rather than specifying a single system, or (b) the evidence pack and paper give no clear indication of whether actions are human-executed, approval-gated, conditionally escalated, or run end-to-end.

## Borderline Rules

- **Evaluated over claimed**: Always code the highest level the system **actually ran at in the evaluation**, not a higher level claimed as future work or a lower/higher level discussed only conceptually. For example, if a paper recommends human-in-the-loop for future production deployment but ran its evaluation end-to-end with no human intervention, code **L4** (and note the production recommendation in `V`). Conversely, if a paper claims "autonomous remediation" in the abstract but the evaluated prototype only outputs recommendations for humans to execute, code **L1**.
- **Read-only analysis vs. environment action**: Purely analytical/classification/CTI/forensic agents that autonomously run retrieval/query tools and produce reports or alerts for human analysts to act on (without modifying the target environment) are coded **L1** if purely advisory/reporting or **L2** if they interactively invoke live environment tools under analyst oversight/triage; state this explicitly in `V` when borderline.
- **Conceptual papers**: If a conceptual architecture paper specifies a single concrete oversight mechanism (e.g., explicit approval gates -> `L2`, or risk-tiered escalation -> `L3`), code that specified level and note `conceptual` in `V`; otherwise code `not determinable`.
- **Multi-level frameworks**: If a primary study evaluates multiple distinct autonomy modes (e.g., Level 1–3 scenarios in a SOC framework), code the highest level empirically evaluated and note the multi-level scope in `V`.

## Sources Adapted

This scale adapts the five-tier SOC autonomy ladder (`Level 0`–`Level 4`, mapped to HITL, HOtL, and out-of-the-loop oversight) of Mohsin et al. (2026, https://doi.org/10.1145/3837073) and its SOC survey lineage in Srinivas et al. (2025, https://doi.org/10.3390/jcp5040095), because their five-level structure already fits operational cybersecurity workflows and maps cleanly onto the oversight boundaries reported in empirical papers. To generalize beyond defensive SOCs to offensive penetration testing, CTI, and forensics—and to avoid conflating model capability with operational permission—we incorporate the user-control-role and permission-separation principles of Feng, McDonald & Zhang (2025, https://doi.org/10.48550/arXiv.2506.12469) and Zheng et al. (2026, https://doi.org/10.48550/arxiv.2607.23438), grounded in the classic human–automation decision and action-implementation split of Parasuraman, Sheridan & Wickens (2000, https://doi.org/10.1109/3468.844354).
