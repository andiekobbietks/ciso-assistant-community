# ADR-SA-006: Separate policy evaluation from scanner execution

## Status: Proposed

## Context

Scanner severity labels and exit codes vary. A single tool's defaults should not determine whether a release is accepted. The current upstream container workflow reports multiple severities but only fails on fixable CRITICAL findings; that threshold is an upstream design choice, not an automatically suitable policy for this fork.

## Decision

Evaluate normalised findings against a version-controlled policy independent of scanner adapters. The policy must define severity, confidence, exploitability context, asset criticality, fix availability, exception rules and required evidence.

Mandatory checks must produce one of PASS, FAIL or INCONCLUSIVE. A missing, cancelled, timed-out or unsupported mandatory check must never be treated as PASS. Exceptions require a named owner, rationale, compensating controls, expiry/review date and approval record.

Initial thresholds must be conservative and explicitly labelled as proposed until validated against baseline results. Do not silently downgrade findings to make CI green.

## Consequences

- Policy can evolve without replacing scanners.
- Teams can explain why a finding blocks or does not block a release.
- False-positive triage needs accountable review and expiry.
- Baseline noise must be measured before strict enforcement is enabled.

## Alternatives considered

- **Trust each scanner's exit code:** rejected because tools use different semantics.
- **Fail on every low-confidence alert:** rejected as an unreviewed operational burden.
- **Allow indefinite suppressions:** rejected because stale exceptions become invisible risk.
