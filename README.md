# TTFHW Data Pipeline

Schemas, normalization, validation, indexing, and archival pipeline for TTFHW verification data.

## Responsibility

This repository owns the verification data contract:

- canonical schemas for run manifests, step outputs, final reports, and dashboard indexes
- migration tools for legacy reports
- validators and repair tools
- batch indexing and latest-snapshot generation
- archive layout conventions
- data quality checks

It should be usable without running the backend service or dashboard.

## Recommended Stack

- Python for normalization, validation, migration, and CLI tooling
- Pydantic or JSON Schema for versioned contracts
- DuckDB for local analytical indexing over JSON/Parquet snapshots
- Parquet for compact archival datasets when report volume grows
- Object storage or a dedicated data repository as the archive target

## Boundary

Inputs: raw runner outputs from `ttfhw-runner`.

Outputs: validated report snapshots, run manifests, and dashboard-ready indexes consumed by `ttfhw-dashboard`.
