# ADR-SA-003: Define a canonical finding model with explicit semantic mappings

## Status: Proposed

## Context

Different scanners describe the same weakness differently, while one advisory may affect several packages or artefacts. The system needs a stable internal representation without discarding original tool output.

The Presenter SDK demonstrates the value of a machine-readable ontology when agents and tools need to reason about entities and relationships. Its ADR-009 also records why RDF/OWL was selected for relationships rather than using JSON Schema alone.

## Decision

Define a versioned JSON Schema as the canonical interchange contract for individual findings and evidence manifests. Preserve raw scanner output separately and reference it by digest.

The initial finding model must represent: finding ID, rule/advisory identifiers, title, description, severity, confidence, affected component and version, asset/artefact, source location, evidence references, remediation, first/last observed timestamps, status, exception reference and provenance.

Use stable identifiers and explicit relationships between assets, components, findings, evidence, controls and remediation actions. Evaluate an RDF/OWL or SHACL semantic layer only when real cross-framework relationship queries justify its additional maintenance cost. Do not make an ontology a runtime prerequisite for the first release.

## Consequences

- JSON Schema validation is straightforward in CI and across languages.
- Raw tool output remains available for audit and reprocessing.
- Semantic mappings can evolve independently of scanner adapters.
- A future ontology requires validation fixtures and CI checks, following the Presenter SDK pattern.

## Alternatives considered

- **One vendor's native finding format:** rejected because it couples the contract to a scanner.
- **Free-form Markdown only:** rejected because it cannot reliably support policy evaluation.
- **RDF/OWL as the only first-version contract:** deferred because the immediate requirement is validated exchange, not a mandatory graph query engine.
