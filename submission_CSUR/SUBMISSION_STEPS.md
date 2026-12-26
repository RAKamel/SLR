# ACM Computing Surveys submission

## Status on 2026-12-26

- CSUR-2026-2452 was unsubmitted on 2026-12-26: the ScholarOne title did not match the title page.
- Title for both places (96 characters; the field allows 100): **Agentic AI for Cybersecurity: From Intrusion Detection to Incident Response, A Systematic Review**
- Manuscript, supplement and cover letter rebuilt with it.
- ScholarOne draft updated the same day: new title saved, three PDFs replaced.
- Resubmitted by the author on 2026-12-26. ScholarOne status: Awaiting Admin Processing.

## Earlier status, 2026-12-21

Rules (https://dl.acm.org/journal/csur/author-guidelines): long survey of at most 35 pages including references; abstract of at most 100 words; CCS concepts and keywords; an ORCID for every author; fully open access (APC, with waivers available); a rejected paper cannot be resubmitted for 12 months.

### Done

- `manuscript.pdf`: 29 pages including references, 99-word abstract, CCS concepts, keywords and both ORCIDs. No broken references.
- `supplementary_material.pdf`: S1 search strings, S2 PRISMA checklist, S3 QA scores, S4 data availability, S5 AI-tool use.
- `latex_source.zip`, plus the cover letter with its novelty paragraph accepted.
- Sections 4–8 and the abstract: AI-drafted, then approved by the author, with the flagged claims checked. The disclosure is in S5 and `review/ai_log.csv`.
- Prior-reviews table completed and placed in Section 2.

### Left for the author (as of 2026-12-21)

1. **Cover letter:** replace `[Date]` and `[email]`, and fill in or delete the optional line about reviewers you don't want.
2. **GitHub:** the cover letter and S4 point to https://github.com/RAKamel/SLR, but the `revision-1` work (64 commits) has not been pushed. Confirm that the repository is public, then approve the push.
3. **Co-author:** send the final PDF and cover letter to Ghazi Al-Naymat for written approval before you submit. The cover letter says both authors approved.
4. **AI policy:** read ACM's policy on generative AI tools and confirm the S5 statement meets it.
5. **Optional final review:** independent reviewers plus Codex and agy verdicts; ask Claude to run it.
6. **Submit** at https://mc.manuscriptcentral.com/csur:
   - choose the Long Survey article type;
   - upload `manuscript.pdf`, then `supplementary_material.pdf` as supplementary material, then the cover letter;
   - enter both ORCIDs, the CCS concepts and the keywords;
   - pay the APC or request a waiver.

Rebuild after any edit: `powershell -ExecutionPolicy Bypass -File scripts\build_submission.ps1`

Do not send this paper to Computer Science Review: COSREV-S-26-02213 is already there on a closely related topic.
