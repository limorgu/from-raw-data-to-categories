# Job Search Resume Pipeline

This repository contains a reusable Codex skill for a two-stage job search workflow:

- Stage 1: find likely-fit roles from a resume and return links, fit estimates, strengths, and gaps
- Stage 2: adapt a resume truthfully for a chosen role and generate:
  - export-ready resume text
  - resume PDF
  - export-ready cover letter text
  - cover letter PDF

## Repository Layout

- `job-search-resume-pipeline/`
  The actual Codex skill folder.

## Install

Clone this repository, then either copy or symlink the skill into your Codex skills directory.

Example:

```bash
mkdir -p "${HOME}/.codex/skills"
ln -s "/absolute/path/to/from-raw-data-to-categories/job-search-resume-pipeline" "${HOME}/.codex/skills/job-search-resume-pipeline"
```

If you already keep your skills in another folder, copy or symlink the `job-search-resume-pipeline` directory there instead.

## Configure

Create personal working files from the templates:

```bash
cp job-search-resume-pipeline/profile/master-resume.template.txt job-search-resume-pipeline/profile/master-resume.txt
cp job-search-resume-pipeline/profile/preferences.template.md job-search-resume-pipeline/profile/preferences.md
```

Then edit:

- `job-search-resume-pipeline/profile/master-resume.txt`
- `job-search-resume-pipeline/profile/preferences.md`

## Use In Codex Chat

Do not run the skill from a normal shell prompt.

Use it from Codex chat in VS Code or the Codex app.

### Stage 1

```text
Use $job-search-resume-pipeline. find me a job
```

### Stage 2

```text
Use $job-search-resume-pipeline. adapt resume for this role
```

Then paste:

- the role link or job description
- your current resume text when asked

If you prefer the stored resume:

```text
Use $job-search-resume-pipeline. adapt resume for this role and use my stored master resume
```

## Outputs

Generated files are written to:

- `job-search-resume-pipeline/outputs/`

Typical outputs:

- `company-role-resume.txt`
- `company-role-resume.pdf`
- `company-role-cover-letter.txt`
- `company-role-cover-letter.pdf`
