# ADR-SA-010: Produce portable assurance reports and provenance events

## Status: Proposed

## Context

Assurance results should remain usable if a scanner, CI provider, registry or hosting platform changes. The user's AgentSON work is specifically concerned with portable records, provenance and explicit transformations.

## Decision

Support portable outputs where the relevant tools and consumers allow them:

- SARIF for code-scanning findings;
- SPDX or CycloneDX for SBOMs;
- OpenVEX-compatible statements for vulnerability applicability;
- a human-readable Markdown/HTML summary;
- a versioned evidence manifest and canonical finding JSON.

Provide an optional AgentSON export adapter to record assurance lifecycle events (assessment started, tool executed, evidence collected, finding created/updated, exception approved, report emitted). AgentSON is an export/interchange target, not a dependency of the assurance engine and not proof that the assessment is complete or correct.

## Consequences

- Results can be consumed by GitHub and other compatible tools.
- The internal model remains independent of external report formats.
- Export adapters must document lossy transformations.
- The AgentSON mapping must distinguish observed tool output from assessor interpretation.

## Alternatives considered

- **Store reports only in GitHub UI:** rejected because it creates platform lock-in.
- **Make AgentSON mandatory at runtime:** rejected because the assurance layer should remain independently operable.
- **Treat signed or hashed output as proof of correctness:** rejected; integrity is not truth.
