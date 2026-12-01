# ADR-SA-004: Use replaceable analysis adapters

## Status: Proposed

## Context

The repository includes multiple dependency ecosystems, container images, workflows and deployment configurations. No single scanner covers all relevant classes of risk, and tools change over time.

## Decision

Introduce a small adapter contract for independent analysis tools. Each adapter declares its inputs, supported asset types, tool/version, configuration, output format, exit status and known coverage limitations.

Initial coverage should include:

- dependency and advisory analysis for Python and JavaScript lockfiles;
- secret detection across current files and, through a separately authorised process, repository history;
- static application security testing;
- container and OS package scanning for each built image and supported architecture;
- infrastructure and deployment configuration checks.

Start with a limited, maintainable toolset. OSV-Scanner, pip-audit, pnpm audit, Gitleaks, Semgrep and Trivy/Grype are candidate tools, not mandatory commitments. Tool selection must be confirmed against licence, maintenance, false-positive behaviour, offline operation and output support.

## Consequences

- Individual tools can be replaced without changing the canonical finding model.
- The adapter layer must preserve raw outputs and report unsupported inputs.
- Running multiple overlapping scanners can increase noise and cost; duplication must have a documented purpose.
- A tool's successful exit is not equivalent to a clean assessment.

## Alternatives considered

- **One all-in-one scanner:** rejected as a coverage assumption.
- **Hard-code every scanner into one workflow:** rejected because it makes replacement and testing harder.
- **Run every available scanner:** rejected because volume is not assurance quality.
