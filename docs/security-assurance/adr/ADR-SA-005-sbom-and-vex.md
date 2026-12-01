# ADR-SA-005: Use SBOM and VEX for software supply-chain evidence

## Status: Proposed

## Context

Scanner matches can be false positives or not applicable because vulnerable code is absent, unreachable or outside the affected version range. The upstream repository already documents image-specific assessments in `CONTAINER-SCAN-NOTES.md`, including evidence and re-check conditions.

## Decision

Generate a Software Bill of Materials for each release artefact using a documented, interoperable format (CycloneDX or SPDX, selected during implementation). Bind each SBOM to an immutable artefact digest.

Represent not-affected and affected/not-fixed assessments using a recognised VEX format where practical. Every not-affected decision must include the affected component, advisory, product/artefact, justification, evidence, assessor, assessment date and re-check condition.

An assessment expires or becomes invalid when its stated re-check condition occurs, including a package, base-image, build or runtime change. A scanner match is not automatically a confirmed vulnerability; equally, a VEX statement is not permission to ignore a real issue.

## Consequences

- Component inventories become comparable across releases.
- VEX reasoning becomes explicit, time-bounded and auditable.
- SBOM generation and VEX review become release responsibilities.
- Format and tool selection must avoid binding the project to one registry or scanner.

## Alternatives considered

- **Dismiss all scanner false positives informally:** rejected because the reasoning is not portable or reviewable.
- **Treat every scanner match as exploitable:** rejected because it produces misleading risk.
- **Keep only a package list in Markdown:** rejected because it cannot reliably bind components to artefact digests.
