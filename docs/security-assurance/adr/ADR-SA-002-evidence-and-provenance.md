# ADR-SA-002: Bind findings to reproducible evidence and provenance

## Status: Proposed

## Context

A finding without source revision, artefact identity, tool version, policy version and collection time is difficult to reproduce. A dashboard status alone is not sufficient evidence.

AgentSON establishes a relevant project precedent: preserve source provenance, make transformations explicit and distinguish observed facts from inferred or transformed information.

## Decision

Every assurance run must create an evidence manifest containing, at minimum:

- repository identifier and commit SHA;
- assessed paths, build identifiers and image digests where applicable;
- collection timestamp and execution environment;
- tool name, version, configuration and exit status;
- policy/rule-set identifier and version;
- hashes of raw outputs and normalised reports;
- known exclusions, unavailable checks and transformation notes.

Findings must reference one or more evidence items. Evidence must be immutable within a run; corrections create a new run or superseding record rather than silently rewriting history.

## Consequences

- Results become reproducible and reviewable across CI providers.
- Evidence collection and storage require integrity controls and retention rules.
- Hashes establish integrity of collected bytes, not truth, completeness or benign origin.
- Signing attestations may be added later; signing keys must not be stored in source.

## Alternatives considered

- **Store only a pass/fail badge:** rejected because it loses scope and provenance.
- **Store only scanner JSON:** rejected because tool-specific output does not provide a stable cross-tool evidence contract.
- **Treat a hash as proof of trustworthiness:** rejected; hashes detect changes but do not validate the underlying claim.
