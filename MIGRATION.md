# Data Pipeline Migration

This repository migrates prototype verification data, schemas, validators,
normalizers, and dashboard indexes into an independent TTFHW data pipeline.

Architecture authority: `computing-infra/TTFHW`.

## Source Areas

Prototype source repository: `kerer-ai/ttfhw-verify-batch`.

Relevant areas:

- `json/`
- `scripts/validate_report.py`
- `scripts/migrate-legacy.py`
- `ttfhw.yml`
- dashboard data loading expectations from `lib/`

## Target Responsibilities

The data pipeline owns:

- canonical schemas
- validation
- normalization
- legacy report migration
- golden fixtures
- immutable archive layout
- latest snapshot generation
- dashboard index generation
- analytical exports

It does not own:

- job scheduling
- runner execution
- control-plane database state
- dashboard UI components

## Rewrite Strategy

Treat prototype `json/` files as legacy input snapshots. Do not preserve their
directory layout as a public contract.

Migration approach:

1. Classify current report formats.
2. Define schemas for `RunSpec`, `StepResult`, `RunReport`,
   `DashboardIndex`, and `ArtifactRef`.
3. Build deterministic normalizers.
4. Add golden fixtures for representative legacy cases.
5. Generate dashboard-ready index and report snapshots.

## Prototype Behavior To Preserve

- historical verification facts
- repository grouping and metadata
- success, failed, partial, skipped, and unknown status information
- existing normalized fields that remain useful to dashboard users

## Prototype Behavior To Drop

- ad hoc JSON shapes without `schema_version`
- dashboard-specific presentation mixed into raw reports
- unvalidated latest pointers
- unredacted local paths, private IPs, credentials, or token-like values
- silent field loss during migration

## Contract Dependencies

Reads:

- runner `StepResult`
- legacy prototype reports
- repository inventory or manifest

Writes:

- `RunReport`
- `DashboardIndex`
- immutable archive manifests
- optional analytical exports

All public payloads must include `schema_version`.

## Migration Milestones

### M1: Schema Package

- add canonical schemas
- add positive and negative fixtures
- define versioning rules

Exit criteria:

- fixtures validate locally and in CI

### M2: Legacy Import

- import representative prototype `json/` data as fixtures
- classify legacy variants
- document unsupported or ambiguous fields

Exit criteria:

- no legacy field is silently discarded

### M3: Normalization

- normalize legacy inputs into `RunReport`
- normalize runner outputs into `RunReport`
- keep transformations deterministic and idempotent

Exit criteria:

- same input produces byte-stable or semantically stable output

### M4: Dashboard Index

- generate `DashboardIndex`
- generate per-repository report snapshots
- validate publishable output redaction

Exit criteria:

- dashboard can render from generated fixtures without prototype app code

## Acceptance Criteria

- prototype report set can be migrated into versioned reports
- dashboard index validates against schema
- redaction checks pass for publishable outputs
- architecture docs and implementation are synchronized
