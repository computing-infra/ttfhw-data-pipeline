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

## Required Workflow Specs

- `workflows/ai-development-workflow.md`
- `foundations/quality-gates.md`
- `governance/source-of-truth.md`
