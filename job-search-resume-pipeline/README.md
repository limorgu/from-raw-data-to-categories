# job-search-resume-pipeline

Reusable Codex skill for:

- finding likely-fit roles from a resume
- adapting a resume truthfully to a chosen role
- generating resume and cover-letter PDFs

## Files

- `SKILL.md`
  Main skill instructions.
- `references/`
  Scoring and writing guidance.
- `scripts/resume_to_pdf.py`
  Local PDF renderer with no external dependencies.
- `profile/`
  Templates and optional local defaults.
- `outputs/`
  Generated application materials.

## Quick Start

1. Copy or symlink this folder into your Codex skills directory.
2. Create local profile files from the templates.
3. Use the skill from Codex chat, not the terminal.

## Notes

- The templates are safe to commit.
- Personal profile files and generated outputs are ignored by git.
