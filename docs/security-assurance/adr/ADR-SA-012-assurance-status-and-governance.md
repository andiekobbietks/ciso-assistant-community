# ADR-SA-012: Govern assurance status, exceptions and capability claims

## Status: Proposed

## Context

A security dashboard can imply more certainty than its evidence supports. AgentSON's project charter uses conservative capability states and requires code, tests and documentation before calling a feature implemented.

## Decision

Use the status vocabulary defined in the assurance design: PASS, FAIL, INCONCLUSIVE, ACCEPTED RISK and NOT ASSESSED. Every report must state scope, revision, artefact identity, policy version, tool coverage and assessment time.

Exceptions must have an accountable owner, rationale, compensating controls, approval, expiry and review date. No finding may be silently deleted or permanently suppressed. Any change to policy thresholds or assurance scope requires a reviewed ADR or policy change record.

Claims such as "secure", "fully patched" or "compliant" must not be generated from a passing scan. Reports must state the limits of the assessment.

## Consequences

- Stakeholders can distinguish evidence gaps from clean results.
- Exceptions become reviewable lifecycle objects.
- Documentation and product language require discipline.
- Governance adds some review overhead but reduces false assurance.

## Alternatives considered

- **Binary green/red status only:** rejected because it hides missing evidence and accepted risk.
- **Permanent suppressions:** rejected because they conceal stale findings.
- **Claim compliance from scan results:** rejected because scanning does not establish legal or organisational compliance.
