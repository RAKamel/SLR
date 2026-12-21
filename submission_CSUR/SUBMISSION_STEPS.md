# ACM Computing Surveys submission: what is ready and what is left

Rules checked on 2026-12-21 at https://dl.acm.org/journal/csur/author-guidelines:
- A long survey must not exceed **35 pages including references** in the Surveys style. Extra material goes in an electronic supplement.
- The abstract must be **at most 100 words**. It must not use the first person, citation numbers or mathematics, and should not start with "This paper".
- You need ACM CCS concepts and keywords.
- **Every submitting author needs an ORCID.**
- ACM journals are fully open access: check the 2027 APC, waivers and discounts on the journal's Open Access page.
- If the paper is rejected, it cannot be resubmitted to CSUR for 12 months.

## Ready (in this folder)

| File | What it is |
|---|---|
| `manuscript.pdf` | Main article in `acmsmall` (CSUR) with review line numbers: 20 pages (11 pages of body text and 9 pages of references, 149 entries including all 130 included reports) |
| `supplementary_material.pdf` | S1 search strings, S2 PRISMA 2020 checklist, S3 QA scores, S4 data availability, S5 AI-tool use |
| `latex_source.zip` | `main.tex`, `supplement.tex`, sections, figures, tables, `.bib` and `.bbl` files |
| `cover_letter_template.md` | Cover letter; the `[AUTHOR]` parts are yours |

To rebuild everything after any edit, run this from the SLR folder:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\build_submission.ps1
```

## Author-only steps, in order

1. **Analysis (Sections 4–7).** Expand it from the original 60 studies to all 130 reports. Use the generated tables in `paper/tables/` (`rq_frequencies`, `task_by_year`, `task_by_autonomy`, `task_by_architecture`, `task_by_orientation`, `coded_counts`) and end each category with your critique. You have about 15 pages of room: the 35-page cap minus the current 20.
2. **Abstract.** Rewrite it to 100 words or fewer, with no "we". The current one is 180 words and still describes the Revision 1 "two-AI review / 420 code decisions / provisional" process.
3. **Conclusion.** Rewrite it to match the new analysis.
4. **Supplement S4 and S5.**
   - The data-availability text still says entries are "AI-prefilled" and that author confirmation is "in progress".
   - The AI-use statement still reads as a course log.
   - Rewrite both to match Revision 2, where all eligibility and coding judgments are yours. List each AI tool and its task, and say how you checked its output.
5. **Cover letter.** Fill in the `[AUTHOR]` parts.
6. **ORCIDs.** Get one for each author at orcid.org. Done: Rami 0000-0003-3078-2245, Ghazi 0000-0002-9661-5354, added to main.tex and the cover letter.
7. **Check the generative-AI policy.** Read ACM's policy on generative AI tools and make sure the AI-use disclosure meets it.
8. **Rebuild.** Run the command above and read the PDF once.
9. **Final review.** Ask Claude for the final peer review (independent reviewers plus Codex and agy verdicts) and fix the points it flags for you.
10. **Submit** at https://mc.manuscriptcentral.com/csur:
    - article type: Long Survey;
    - upload `manuscript.pdf`, `supplementary_material.pdf` (as supplementary material) and the cover letter;
    - enter both authors' ORCIDs and the CCS concepts and keywords, and pay or request a waiver for the APC.

Do not send this paper to Computer Science Review: your manuscript COSREV-S-26-02213 is with that journal on a closely related topic.
