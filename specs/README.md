# Data Pipeline Specs

The data pipeline converts raw runner outputs into validated, archived,
dashboard-ready data.

## Scope

Primary capabilities:

- define canonical schemas
- validate raw step results
- normalize legacy reports
- produce repository reports
- produce dashboard indexes
- publish immutable run snapshots
- generate analytical exports

## Non-Goals

- scheduling verification jobs
- executing target repositories
- rendering dashboard UI
- storing authoritative job lifecycle state

## Expected Future Specs

- `schema-versioning.md`
- `legacy-migration.md`
- `archive-layout.md`
- `dashboard-index.md`

## Active Contract Schemas

Executable schemas live in `schemas/`:

- `artifact-ref.v1.schema.json`
- `run-spec.v1.schema.json`
- `step-result.v1.schema.json`
- `run-report.v1.schema.json`
- `dashboard-index.v1.schema.json`

Valid examples live in `fixtures/contracts/valid/` and are checked by
`scripts/validate_contract_fixtures.py`.

## Required Workflow Specs

- `workflows/ai-development-workflow.md`
- `foundations/quality-gates.md`
- `governance/source-of-truth.md`
