# T1.5 recheck of the six full-text exclusions (GAP-06, GAP-26)

Status: **waiting on R**. Claude Code built this packet on 2026-11-04; it makes no decisions. Each of the six was originally excluded on a **full-text excerpt**, except R0075, which was excluded on the complete paper. Rami re-decides each one on the complete paper and records a page-anchored reason. An AI then rates the same six blind, and Rami adjudicates. That run is deferred: Codex is at its usage limit until 2026-11-10, so the brief will be written then, or for agy Opus when its quota returns around 2026-11-07.

## Versions available (no library access)

The OpenAlex lookup ran on 2026-11-04; the arXiv check covers R0057. The page count is read from the local PDF.

| id | Record DOI / venue | Local copy (`data/fulltext/<id>.pdf`) | Best open version | Original decision (verbatim note) | R decision (include / exclude ECx) | Page-anchored reason |
|---|---|---|---|---|---|---|
| R0007 | 10.1007/978-3-032-22934-2_17 (Springer, pp. 202–216) | arXiv 2507.17518v1, ~10 pp | arXiv submitted version only | EC2 — "AI-decided (Codex + agy agreement, full-text excerpt)" | | |
| R0057 | 10.1109/trustcom66490.2025.00026 (IEEE TrustCom 2025) | arXiv 2510.05605v1, ~12 pp; header: "submitted to … TrustCom 2025 and may be revised following the review process" | arXiv v1 is the only open version; the TrustCom version is paywalled. The record DOI itself shows that the paper was published at TrustCom 2025 | EC5 — "AI-decided (Codex adjudication, full-text excerpt: 'may be revised following the review process'); raters: Codex exclude EC5, agy include" | | |
| R0075 | 10.3390/electronics15091936 (MDPI Electronics) | publisher version, ~16 pp | same | EC2 — complete-paper review 2026-11-01 (GPT-6.1-Sol + agy): "one gpt-4o-mini inference pass simulates three prompt personas … no agent loop" | | |
| R0237 | 10.15587/1729-4061.2025.325251 (EEJET) | publisher version, ~9 pp | same | EC2 — "AI-decided (Codex adjudication, full-text excerpt: 'configuration checks, analysis of tool outputs, and generating recommendations'); raters: Codex uncertain, agy exclude EC2" | | |
| R0717 | 10.1016/j.inffus.2025.103347 (Information Fusion) | ~38 pp (title and authors match the published survey) | arXiv 2408.07583 (submitted version) | EC2 — "AI-decided (Codex + agy agreement, full-text excerpt)" | | |
| R0756 | 10.1007/s10922-024-09831-x (J. Netw. Syst. Manag.) | arXiv 2311.14519v1, ~26 pp | arXiv submitted version only | EC2 — "AI-decided (Codex + agy agreement, full-text excerpt)" | | |

## Points of fact for R (not decisions)

- **R0057:** EC5 in `protocol_criteria.md` covers non-peer-reviewed or non-final reports. The record carries an IEEE TrustCom 2025 DOI. The local copy is the pre-review submission, which the paper's own header labels "may be revised". The question is whether the submitted version is a valid stand-in for the published paper when that version cannot be obtained. The protocol takes no position on preprint stand-ins, so the rule should be stated before T1.8.
- R0007 and R0756 have the same issue: the local copy is a preprint of a published paper. Their exclusions were EC2 (scope), and EC2 is less sensitive to which version is used.
- **Identity check (step 4):** the earlier check (`protocol_criteria.md:112`) only confirmed that each PDF contains its record's title. A preprint passes that test. The new check is `scripts/identity_check.py`, which compares the record DOI and venue with what the PDF states and flags preprint markers. It goes to Codex in brief `T1.5_identity_check.md`.
