# Independent Security Assurance ADRs

These records govern the proposed independent assurance layer. They are deliberately separate from upstream application architecture decisions.

| ADR | Decision | Initial status |
|---|---|---|
| [ADR-SA-001](ADR-SA-001-independent-boundary.md) | Independent, read-only assurance boundary | Proposed |
| [ADR-SA-002](ADR-SA-002-evidence-and-provenance.md) | Evidence manifest and provenance | Proposed |
| [ADR-SA-003](ADR-SA-003-finding-model-and-ontology.md) | Canonical finding model and semantic mapping | Proposed |
| [ADR-SA-004](ADR-SA-004-analysis-adapters.md) | Replaceable analysis adapters | Proposed |
| [ADR-SA-005](ADR-SA-005-sbom-and-vex.md) | SBOM and VEX as supply-chain evidence | Proposed |
| [ADR-SA-006](ADR-SA-006-policy-and-gating.md) | Explicit policy evaluation and gates | Proposed |
| [ADR-SA-007](ADR-SA-007-fork-ci-orchestration.md) | Fork-owned CI orchestration | Proposed |
| [ADR-SA-008](ADR-SA-008-privacy-and-retention.md) | Data minimisation and retention | Proposed |
| [ADR-SA-009](ADR-SA-009-deployment-assurance.md) | Deployment and runtime configuration checks | Proposed |
| [ADR-SA-010](ADR-SA-010-portable-reporting.md) | Portable outputs and AgentSON provenance | Proposed |
| [ADR-SA-011](ADR-SA-011-validation-and-regression.md) | Validation and regression strategy | Proposed |
| [ADR-SA-012](ADR-SA-012-assurance-status-and-governance.md) | Status vocabulary and exception governance | Proposed |

## Status policy

- **Proposed:** design written; not yet approved or implemented.
- **Accepted:** decision reviewed and approved for implementation.
- **Implemented:** code, tests and operational documentation demonstrate the decision.
- **Superseded:** replaced by a later ADR.
- **Rejected:** considered and not adopted.

A status change must be made in the ADR and this index in the same reviewed change. See the parent [assurance design](../README.md).
