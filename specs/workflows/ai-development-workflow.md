# AI Development Workflow

Follow the platform workflow in `computing-infra/TTFHW/spec/workflows/ai-development-workflow.md`.

This repository adds data-pipeline-specific gates.

## Required Sequence

```text
intake
-> schema boundary check
-> fixture/migration plan
-> implementation
-> deterministic validation
-> self-check
-> independent review
```

## Schema Boundary Check

Before editing, state:

- schema version affected
- whether change is backward-compatible
- fixtures required
- migration impact
- dashboard index impact
- architecture impact, including whether `TTFHW` docs or ADRs must be updated

If implementation requires changing schema ownership, archive layout,
dashboard-facing contracts, or data governance assumptions, stop broad
implementation work and update `computing-infra/TTFHW` architecture docs or ADRs
before continuing.

## Determinism Rule

Normalization and indexing must be repeatable. The same immutable input should
produce the same output.

## Validation Evidence

Until code exists, provide spec-only evidence. Once code exists:

```bash
pre-commit run --all-files
pytest
```

Future gates:

- schema validation tests
- golden fixture tests
- legacy migration tests
- dashboard index validation

## Architecture Consistency

Implementation and architecture must agree before review. Changes to public
schemas, archive layout, migration policy, dashboard indexes, retention, or
security assumptions require a synchronized `TTFHW` architecture document or ADR.
