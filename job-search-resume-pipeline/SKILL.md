---
name: job-search-resume-pipeline
description: Evaluate resume-to-role fit, find current job postings, identify strengths and gaps against each role, and adapt a resume truthfully into a concise one-page PDF plus cover letter. Use when the user says things like "find me a job", "match my resume to roles", "where am I a fit", "tailor my resume for this job", "adapt resume for this role", or when the input is resume text plus a target role or job link.
---

# Job Search Resume Pipeline

Use this skill as a two-stage workflow:

- Stage 1: take resume text and return current role links with fit estimates, strengths, and gaps.
- Stage 2: take the current resume text plus a chosen role and produce a truthful, tighter, one-page resume, a matching cover letter, and PDF exports for review.

Always optimize for hiring-manager credibility, not maximal embellishment.

- Keep claims close to source evidence.
- Prefer "built", "designed", "improved", "led", "evaluated", "shipped" over inflated labels.
- Never invent scope, titles, dates, tools, metrics, or expertise.
- If something is a likely fit but the resume does not prove it, call it a gap rather than rewriting around it.

## Default Working Files

Use these files as the default source of truth when they exist:

- [profile/master-resume.txt](profile/master-resume.txt)
- [profile/preferences.md](profile/preferences.md)

Behavior:

- If the user says `find me a job` and does not paste a resume, load `profile/master-resume.txt`.
- If the user says `adapt resume` or `adapt resume for this role` and does not paste a resume, ask for the current resume text unless the user explicitly says to use `profile/master-resume.txt`.
- If `profile/preferences.md` exists, apply those preferences automatically unless the user overrides them in the current message.
- Save outputs to `outputs/` by default.

## Quick Intake

At the start of a new pipeline, ask only the minimum clarifying questions needed. Keep it short.

Default questions:

- What job families should be included or excluded?
- What locations are acceptable?
- What work setup is acceptable?
- Which values matter most?
- Which interests or strengths should get extra weight?

Ask follow-up questions only if a missing detail changes ranking materially.

## Stage 1: Find Roles and Score Fit

When the user asks to find jobs or evaluate fit:

1. If the user did not paste resume text, load it from `profile/master-resume.txt`.
2. Read the resume text carefully and extract:
- seniority
- likely target functions
- strongest evidence by domain, product area, tooling, and outcomes
- hard constraints or preferences
- any missing or weakly supported claims
3. Search for current job postings and prioritize live listings. Use web browsing when available because listings change often.
4. Favor roles that match the user's explicit preferences.
5. Score each role using the rubric in [references/stage1-fit-rubric.md](references/stage1-fit-rubric.md). Round to whole percentages.
6. Return the top matches in a compact table. Include:
- role title
- company
- location and work model if available
- direct link
- fit %
- 2-4 strengths from the current resume
- 2-4 gaps or missing proof points
- one-sentence rationale
7. Add a short pattern summary after the table:
- strongest recurring strengths
- biggest recurring gaps
- which role families appear most natural
- where the resume is underselling the user

If browsing is unavailable, say so plainly and do an offline fit analysis against likely role families instead of fabricating links.

### Stage 1 Short Command

Preferred user command:

- `find me a job`

## Stage 2: Tailor Resume and Create Exports

When the user chooses a role to pursue:

1. Ask for the target role link or pasted job description if not already present.
2. If the user did not paste resume text in the current thread, ask for it directly.
3. Only load `profile/master-resume.txt` when the user explicitly asks to use the stored resume.
4. Re-read the current resume text and map evidence against the target job.
5. Adapt truthfully using the guidance in [references/resume-adaptation-guidelines.md](references/resume-adaptation-guidelines.md).
6. Keep the adapted resume close to the source. Improve clarity, ordering, specificity, and relevance before adding any new wording.
7. Target one page by default. If the source content cannot fit without harming clarity or truthfulness, say so explicitly before compressing further.
8. Review the stage 2 text before generating PDFs. Check:
- section order is clean and intentional
- dates and headings are consistent
- bullets render with plain ASCII `-` markers
- unsupported symbols are removed
- wording is concise enough for one page
- no claim exceeds the source evidence
9. Produce all four output files:
- an export-ready plain-text resume
- a resume PDF written with `scripts/resume_to_pdf.py`
- an export-ready plain-text cover letter
- a cover-letter PDF written with `scripts/resume_to_pdf.py`

Recommended output path pattern:

- `outputs/<company>-<role>-resume.txt`
- `outputs/<company>-<role>-resume.pdf`
- `outputs/<company>-<role>-cover-letter.txt`
- `outputs/<company>-<role>-cover-letter.pdf`

### Stage 2 Short Command

Preferred user commands:

- `adapt resume for this role`
- `adapt resume for this role and I will paste my current resume`

If the role description is not already in the thread, ask only for the role link or pasted description.
If the current resume is not already in the thread, ask for the resume text next.

## Export-Ready Text Format

The saved `.txt` outputs must be easy to review, easy to edit, and easy to convert to PDF.

For both resume and cover letter:

- Use plain ASCII only.
- Use a single blank line between sections.
- Use `- ` for bullets.
- Keep one logical sentence per line when possible.
- Do not use decorative symbols, smart quotes, tabs, or uneven indentation.
- Keep headings short and consistent.
- Keep contact details on one line.

For resumes:

- Use this order unless the role strongly requires a different one:
  name
  contact line
  target headline
  summary
  skills
  experience
  selected projects if needed
  education

For cover letters:

- Use this order:
  name
  contact line
  date
  company line
  greeting
  3 short body paragraphs
  short closing

## Resume Writing Rules

- Lead with the most relevant work, not the most recent line item if relevance differs.
- Keep bullets concrete and outcome-oriented.
- Remove repetition, filler adjectives, and generic summaries.
- Use selective keywords from the job description only when they are already supported by experience.
- Never rewrite a weakly supported claim into a strong one.
- If the role requests something missing from the resume, preserve the gap and avoid inventing proxy evidence.
- Prefer a compact one-page layout over decorative styling.
- Use plain ASCII punctuation in the final export files to avoid PDF font-encoding issues.

## Cover Letter Rules

- Keep the letter truthful and specific to the role.
- Do not flatter generically or repeat the company mission language without adding substance.
- Connect 2-3 role needs to direct evidence from the resume.
- Name real gaps only if they can be framed honestly as adjacent experience or strong motivation to learn.
- End with a short, direct closing.

## PDF Generation

Use the local script:

- [scripts/resume_to_pdf.py](scripts/resume_to_pdf.py)

Usage:

```bash
python3 scripts/resume_to_pdf.py --input /absolute/path/to/file.txt --output /absolute/path/to/file.pdf
```

The source `.txt` files should be treated as the canonical export-ready versions.
