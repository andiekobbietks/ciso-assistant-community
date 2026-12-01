# Scanner adapter contract (SA-004)

## Purpose

Adapters translate tool-specific observations into the versioned finding and evidence-manifest contracts. They do not decide release policy, mutate the assessed application, or replace source output with a normalised summary.

## Required adapter behaviour

1. **Capture scope:** record repository/asset identity, immutable commit or image digest, scan time, scanner name/version, configuration/profile and exit status.
2. **Preserve raw output:** store the original scanner output as evidence bytes; calculate SHA-256 before normalisation. Do not rewrite or redact the retained source artefact in place.
3. **Normalise separately:** emit zero or more findings conforming to `schemas/finding.schema.json`; each finding must reference evidence in the manifest.
4. **Record mapping provenance:** include adapter name/version, source JSON path or rule identifier, mapping version and any lossy/ambiguous transformation.
5. **Do not invent certainty:** unknown severity, confidence, affected version or fix status remains unknown. Do not map missing scanner data to a clean result.
6. **Represent execution state:** success, findings-present, partial, timed-out, cancelled, unsupported and error are distinct states. A missing or failed mandatory scan is INCONCLUSIVE, not PASS.
7. **Be deterministic:** identical raw input and adapter version produce byte-stable normalised output, excluding explicitly variable timestamps/run identifiers.
8. **Stay least-privileged:** adapters receive read-only source/evidence access where possible and no production credentials by default.

## Initial adapter interface

An adapter implementation should expose:

- `adapter_id` and `adapter_version`
- `supported_input_media_types`
- `normalise(raw_bytes, scan_context) -> AdapterResult`
- `AdapterResult.raw_evidence`, `findings`, `execution_status`, `diagnostics`, and `mapping_provenance`

The interface is a design contract only. No scanner-specific adapter is implemented by this change.

## Planned adapter order

| Source | Purpose | Notes |
|---|---|---|
| Trivy JSON | Container, filesystem and dependency observations | Preserve DB timestamp and scanner configuration |
| OSV-Scanner JSON | Open-source dependency advisories | Retain package URL/ecosystem and lockfile context |
| Gitleaks JSON | Secret detection | Never copy secret values into finding titles/logs; retain restricted evidence securely |
| Semgrep JSON | SAST observations | Preserve rule ID, path, line range and rule metadata |
| Syft SPDX/CycloneDX | SBOM components | Component inventory is evidence, not itself a vulnerability finding |

## Security and privacy constraints

Raw output can contain secrets, paths, internal hostnames or personal data. Evidence storage must be access-controlled and retention-limited. Hashing proves byte integrity relative to the manifest, not authenticity of the scanner or truth of its claims. Scanner binaries, databases, configuration and execution environment remain part of provenance.
