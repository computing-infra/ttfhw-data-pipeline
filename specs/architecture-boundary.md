# Architecture Boundary

## Inbound Interfaces

- raw step results from runner
- artifact references
- legacy report snapshots
- repository metadata from control-plane export or manifest

## Outbound Interfaces

- normalized reports
- dashboard index
- latest snapshot
- immutable archive layout
- Parquet or analytical exports

## Data Ownership

Authoritative:

- schema definitions
- migration rules
- normalized report format
- dashboard index format
- archive layout convention

Not authoritative:

- job lifecycle state
- command execution facts before validation
- dashboard UI behavior

## Boundary Tests

A change violates this boundary if it:

- launches build/test commands
- calls runner executors directly
- mutates control-plane job state
- changes dashboard UI components
- publishes unvalidated report data

## Boundary Change Rule

Do not silently redefine this boundary in implementation code. If Data Pipeline
needs to own new platform responsibilities, archive rules, or published
contracts, update `computing-infra/TTFHW` architecture docs or add an ADR before
merging the implementation.
