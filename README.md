# From Raw Data To Categories

This repository contains the stable Codex skill version of the raw-data-to-categories pipeline we iterated on locally.

The pipeline is a staged book-processing workflow:

- Stage 0: initialize a timestamped run workspace
- Stage 1: build an intake library from raw book photos plus existing OCR JSON
- Stage 2: run worker extraction against the configured taxonomy
- Stage 3: run rule-based judge audit
- Stage 4: build analytics and relationship outputs
- Stage 5: generate human-facing reports and dashboards
- Stage 6: export PASS-only ground truth
- Stage 7: benchmark the worker against an alternate extractor

## Main Skill

- [raw-data-to-categories-pipeline/SKILL.md](/Users/limorkissos/Documents/from-raw-data-to-categories/raw-data-to-categories-pipeline/SKILL.md)

## Install

Copy or symlink `raw-data-to-categories-pipeline/` into your Codex skills directory.

Example:

```bash
mkdir -p "${HOME}/.codex/skills"
ln -s "/absolute/path/to/from-raw-data-to-categories/raw-data-to-categories-pipeline" "${HOME}/.codex/skills/raw-data-to-categories-pipeline"
```

## Configure

Create local config files from the templates:

```bash
cp raw-data-to-categories-pipeline/config/project_config.template.json raw-data-to-categories-pipeline/config/project_config.json
cp raw-data-to-categories-pipeline/config/domain_config.template.json raw-data-to-categories-pipeline/config/domain_config.json
```

Then edit:

- `raw-data-to-categories-pipeline/config/project_config.json`
- `raw-data-to-categories-pipeline/config/domain_config.json`

## Use In Codex

Use the skill from Codex chat, not from a plain shell prompt.

Examples:

```text
Use $raw-data-to-categories-pipeline. Run stage 0 and stage 1 for this workspace.
Use $raw-data-to-categories-pipeline. Run the full pipeline for one book.
Use $raw-data-to-categories-pipeline. Update the taxonomy and explain which outputs change.
```
