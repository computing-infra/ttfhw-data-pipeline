# AI Agent Instructions

This repository owns TTFHW data contracts, validation, normalization, indexing,
and archive publishing.

Architecture authority: https://github.com/computing-infra/TTFHW

## Read First

Before editing, read:

1. `specs/README.md`
2. `specs/architecture-boundary.md`
3. `specs/workflows/ai-development-workflow.md`
4. `specs/foundations/quality-gates.md`
5. `specs/governance/source-of-truth.md`
6. `../TTFHW/docs/architecture/data-contract.md` when available locally
7. `../TTFHW/docs/architecture/implementation-consistency.md` before changing architecture assumptions

## Ownership

Owns:

- schemas
- validators
- normalizers
- legacy migrations
- run manifests
- dashboard index generation
- immutable archive layout
- analytical exports

Does not own:

- job scheduling
- sandbox execution
- dashboard components
- control-plane database state

## AI Delivery Rules

- Schema changes require versioning discipline.
- Normalization must be deterministic and idempotent.
- Preserve raw inputs; do not silently discard fields without a migration note.
- Add golden fixtures for new migration cases.
- Dashboard-facing output must be validated before publishing.
- If implementation changes platform architecture, repository boundaries,
  contracts, archive layout, dashboard index semantics, or security assumptions,
  update `computing-infra/TTFHW` architecture docs or ADRs in the same change set
  or a linked prerequisite.

## Local Checks

```bash
pre-commit run --all-files
```

When code exists, add schema tests, fixture tests, and migration tests.

## Evidence

Use `../TTFHW/docs/ai-templates/pr-self-check.md` for author self-checks and
`../TTFHW/docs/ai-templates/review-report.md` for independent review reports
when available locally.
