# ADR-SA-001: Establish an independent, read-only assurance boundary

## Status: Proposed

## Context

CISO Assistant is itself the application under assessment. Using its own records or controls as the sole source of assurance would create a circular trust problem. The fork also inherits upstream code and deployment assumptions that may not be covered by upstream-only security workflows.

## Decision

Implement assurance as a separately executable, read-only layer. It consumes source snapshots, build artefacts and explicitly supplied deployment evidence. It does not depend on CISO Assistant being available or trusted, and it does not modify the target application.

The initial implementation may live in this repository under `security-assurance/`, but its execution environment, evidence output and policy evaluation must be separable from the application runtime.

## Consequences

- Assurance can run when the application is offline or unavailable.
- The application cannot alter or self-certify the evidence collected by the assessor.
- The layer needs its own dependencies, threat model, tests and release discipline.
- A compromised CI runner or evidence store remains a trust risk and must be documented.

## Alternatives considered

- **Use CISO Assistant controls alone:** rejected because it does not independently validate the system that hosts it.
- **Make assurance a tightly coupled application module:** rejected because compromise or outage of the target could affect the assessor.
- **External SaaS-only scanner:** deferred because it introduces provider dependence and may require source-code disclosure.
