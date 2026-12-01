# ADR-SA-009: Assess deployment configuration separately from source code

## Status: Proposed

## Context

Secure source code can still be deployed unsafely. The current repository contains configuration examples with `DJANGO_DEBUG=True`, while other paths set debug false. A configuration example is not proof of the settings used in a live deployment.

## Decision

Create a deployment-assurance profile that evaluates supported deployment paths separately: Compose, Helm and generated configuration. Check debug mode, allowed hosts, trusted origins, HTTPS assumptions, secure cookies, secret injection, exposed ports, container privileges, read-only filesystems and network boundaries.

Where live runtime checks are introduced, they must be explicitly authorised, non-destructive and scoped to a named environment. The report must identify whether evidence came from static configuration, rendered manifests, a running deployment or operator attestation.

## Consequences

- Deployment findings are not confused with source-code findings.
- Different deployment methods require separate fixtures and test coverage.
- Runtime claims require stronger evidence than static file inspection.
- Development and reference configurations can remain useful if clearly labelled and prevented from being mistaken for production defaults.

## Alternatives considered

- **Treat a passing source scan as deployment assurance:** rejected.
- **Assume all Compose examples are production configurations:** rejected.
- **Probe production without explicit scope and authorisation:** rejected.
