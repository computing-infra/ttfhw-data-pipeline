---
name: data-pipeline-development
description: Use when implementing or reviewing TTFHW data-pipeline changes involving schemas, validation, normalization, legacy migration, dashboard index generation, archive layout, or analytical exports.
---

# Data Pipeline Development

## Workflow

1. Read `AGENTS.md` and `specs/architecture-boundary.md`.
2. Read `specs/workflows/ai-development-workflow.md` and `specs/foundations/quality-gates.md`.
3. Check `computing-infra/TTFHW` data contract before changing schemas.
4. Add or update fixtures before changing normalization behavior.
5. Keep migrations deterministic and repeatable.
6. Validate dashboard-facing outputs.
7. Run `pre-commit run --all-files`.

## Design Rules

- Every public payload needs `schema_version`.
- Raw inputs should remain recoverable.
- Normalizers should be pure functions where practical.
- Archive publishing should be idempotent.
- Legacy compatibility belongs here, not in Dashboard.

## Review Checklist

- Is the schema version correct?
- Are old fixtures still valid or explicitly migrated?
- Is the output stable across repeated runs?
- Are large artifacts referenced rather than embedded?
