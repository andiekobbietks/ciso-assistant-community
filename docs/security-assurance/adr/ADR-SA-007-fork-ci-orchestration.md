# ADR-SA-007: Operate fork-owned security workflows

## Status: Proposed

## Context

The upstream container scan workflow contains a repository condition restricting execution to `intuitem/ciso-assistant-community`. That means copying the workflow into this fork does not, by itself, cause the scan to run here.

## Decision

Maintain fork-owned workflows that execute against this fork's source and images. Workflows must support pull-request, push, scheduled and manual runs; use least-privilege permissions; pin third-party actions to reviewed immutable references; and expose each check's outcome.

The workflow must not reuse upstream secrets or publish images under upstream identities. Image scans must target the fork's actual built artefacts and digests, not merely similarly named upstream tags.

## Consequences

- The fork receives independent, visible security evidence.
- Workflow maintenance becomes the fork maintainer's responsibility.
- Scheduled scans and PR checks need clear ownership and failure notifications.
- CI configuration itself becomes part of the assurance scope.

## Alternatives considered

- **Rely on upstream Actions:** rejected because upstream-only conditions and upstream artefacts do not establish fork coverage.
- **Run scans manually only:** rejected because it is not repeatable or timely.
- **Grant broad workflow permissions for convenience:** rejected because it increases blast radius.
