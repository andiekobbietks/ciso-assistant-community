# ADR-SA-011: Validate the assurance system with synthetic fixtures and regression tests

## Status: Proposed

## Context

Security tooling can itself produce false negatives, malformed reports, unsafe parsing or inconsistent policy decisions. A green workflow without tests of the assessor is not sufficient.

## Decision

Build a synthetic test corpus covering vulnerable and patched dependency versions, secret-like test values, malformed SARIF/SBOM/VEX documents, vulnerable and non-vulnerable container examples, unsafe deployment settings, stale exceptions, missing evidence and unavailable tools.

Test each adapter, normalisation, evidence hashing, policy evaluation, report export and workflow failure path. Add a regression test for every confirmed defect where practical. Do not use real secrets or customer artefacts as fixtures.

## Consequences

- The assurance layer's own behaviour becomes testable.
- Fixtures need maintenance as scanner formats and schemas evolve.
- Tests must cover negative cases and unavailable evidence, not only successful scans.
- Synthetic data must be clearly marked and must not be mistaken for real findings.

## Alternatives considered

- **Test only that tools launch:** rejected because it does not validate interpretation or policy.
- **Use real production secrets to test redaction:** rejected because it creates unnecessary exposure.
- **Accept scanner output without parser tests:** rejected because malformed or changed output could be misinterpreted.
