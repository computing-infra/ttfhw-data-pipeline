# Contract Schemas

This directory contains executable JSON Schema definitions for TTFHW
cross-repository contracts.

## Schemas

| Contract | Schema |
| --- | --- |
| `ArtifactRef` | `artifact-ref.v1.schema.json` |
| `RunSpec` | `run-spec.v1.schema.json` |
| `StepResult` | `step-result.v1.schema.json` |
| `RunReport` | `run-report.v1.schema.json` |
| `DashboardIndex` | `dashboard-index.v1.schema.json` |

## Validation

Run:

```bash
python scripts/validate_contract_fixtures.py
```

This validates fixtures under `fixtures/contracts/valid/` against their matching
schemas.

## Versioning

- Additive optional fields may remain in the same major schema version.
- Removing fields or changing field meaning requires a new major version.
- Public payloads must include `schema_version`.
- Architecture-level contract changes must update
  `computing-infra/TTFHW/docs/architecture/data-contract.md`.
