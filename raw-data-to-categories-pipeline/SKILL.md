---
name: raw-data-to-categories-pipeline
description: Run and maintain a staged pipeline that converts raw photographed book pages into categorized quotes, judge-audited outputs, analytics dashboards, PASS-only ground truth exports, and benchmark comparisons. Use when the user wants to process raw book images, rebuild or run stages 0-7, change taxonomy or domain settings, inspect stage outputs, or package the stable raw-data-to-categories workflow into reusable scripts and documentation.
---

# Raw Data To Categories Pipeline

Use this skill for the stable `SPEC_march17`-style pipeline that turns raw page photos into audited category outputs.

## Core Workflow

1. Stage 0: initialize a timestamped run workspace
2. Stage 1: build the searchable intake library from raw photos plus existing OCR JSON
3. Stage 2: run worker extraction against the configured taxonomy
4. Stage 3: judge the worker output with rule-based audit logic
5. Stage 4: build analytics and relationship outputs
6. Stage 5: generate per-book reports, dashboards, and source-retention guidance
7. Stage 6: export PASS-only ground truth with provenance
8. Stage 7: benchmark the worker against an alternate extractor

Main entrypoint:

- [scripts/main_pipeline.py](scripts/main_pipeline.py)

## Default Files

Use these config files when present:

- [config/project_config.json](config/project_config.json)
- [config/domain_config.json](config/domain_config.json)

If they are missing, instruct the user to create them from:

- [config/project_config.template.json](config/project_config.template.json)
- [config/domain_config.template.json](config/domain_config.template.json)

## How To Operate

When the user asks to run the pipeline:

1. Read `project_config.json` and `domain_config.json`.
2. Confirm the raw source directory and legacy OCR directory exist.
3. Run the minimum required stages.
4. Prefer `run_all` only when the user wants the full pipeline.
5. For one-book debugging, use `--book-id`.
6. Report output directories clearly after each run.

Command patterns:

```bash
python3 scripts/main_pipeline.py stage0
python3 scripts/main_pipeline.py stage1
python3 scripts/main_pipeline.py stage2 --book-id <BOOK_ID>
python3 scripts/main_pipeline.py run_all --book-id <BOOK_ID>
```

## Config Expectations

`project_config.json` controls:

- where raw source images live
- where legacy OCR JSON lives
- where new run outputs are written
- stage folder naming

`domain_config.json` controls:

- domain name
- taxonomy labels
- label keywords
- judge criteria metadata
- extraction strategy metadata

When the user wants a new domain, update `domain_config.json` first.

## Resources

- Stage reference: [references/spec_march17_reference.md](references/spec_march17_reference.md)
- Earlier architecture notes: [references/legacy_pipeline_architecture.md](references/legacy_pipeline_architecture.md)

## Output Expectations

Important output roots live under the current run directory:

- `S1_Librarian_Intake_OCR/`
- `S2_Worker_Extraction/`
- `S3_Judge_Audit/`
- `S4_Analytics_Relationships/`
- `S5_Reports_Dashboards/`
- `S6_Exports_GroundTruth/`
- `S7_Model_Benchmarking/`

When summarizing results, focus on:

- books processed
- completion gaps
- quote counts
- pass/fail counts
- precision or drift metrics
- exported ground truth availability
- benchmark winner

## Safety And Truthfulness

- Do not claim the pipeline uses an LLM when the stable implementation is currently rule-based.
- Do not invent OCR completeness; report actual processed vs expected page counts.
- Treat missing OCR and missing source files as blockers and surface them early.
- If legacy OCR filler configuration is absent, say so clearly instead of pretending the gap filler can run.
