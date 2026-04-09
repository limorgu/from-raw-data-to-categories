# raw-data-to-categories-pipeline

Reusable Codex skill for the stable staged pipeline that converts raw photographed book pages into categorized, audited, and benchmarked outputs.

## What It Contains

- `SKILL.md`
  Instructions for Codex on how to run and evolve the pipeline.
- `scripts/`
  Stable stage implementations and the main orchestrator.
- `config/`
  Template config files for project paths and taxonomy.
- `references/`
  Architecture and stage references from the stable local implementation.
- `outputs/`
  Placeholder for committed output structure only. Real generated outputs are gitignored.

## Local Setup

1. Copy config templates:

```bash
cp config/project_config.template.json config/project_config.json
cp config/domain_config.template.json config/domain_config.json
```

2. Edit the config files for your local data paths.

3. Use the skill from Codex chat.

## Direct Script Use

The main entrypoint is:

```bash
python3 scripts/main_pipeline.py --help
```
