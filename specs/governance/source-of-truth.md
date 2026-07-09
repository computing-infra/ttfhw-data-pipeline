# Source of Truth

| Concern | Source |
| --- | --- |
| Platform architecture | `computing-infra/TTFHW/docs/architecture/*` |
| Data boundary | `specs/architecture-boundary.md` |
| AI workflow | `specs/workflows/ai-development-workflow.md` |
| Quality gates | `specs/foundations/quality-gates.md` |
| Canonical contracts | this repository schemas plus `TTFHW/docs/architecture/data-contract.md` |
| Current migration behavior | code, fixtures, and tests in this repository |

If schema evolution changes cross-layer semantics, update the architecture
repository first.
