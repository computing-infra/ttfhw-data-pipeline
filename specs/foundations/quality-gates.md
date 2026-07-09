# Quality Gates

## Always Required

```bash
pre-commit run --all-files
```

## Required Once Code Exists

- schema tests
- golden fixture tests
- migration tests
- archive layout tests
- dashboard index contract tests
- report redaction checks
- architecture consistency check for schema, archive, dashboard-index, and retention changes
- Bandit security scan for Python code
- secret, private-key, sensitive-path, actionlint, and YAML lint checks

## Blockers

- public payload lacks schema version
- incompatible schema change without architecture update
- normalization is non-deterministic
- raw fields are silently discarded
- dashboard-facing output is unvalidated
- data pipeline starts executing verification jobs
- implementation changes architecture assumptions without updating `TTFHW` docs or ADRs
- unredacted internal IPs, user paths, or token-like values appear in report fixtures
- secrets, credentials, or private keys are committed
