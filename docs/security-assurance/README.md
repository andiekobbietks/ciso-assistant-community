# Independent Security Assurance Layer

**Status:** Proposed architecture with an initial executable contract and policy prototype.  
**Scope:** Independent assessment of the CISO Assistant source, build artefacts and deployment configuration.  
**Implementation status:** Evidence contracts, validator, synthetic tests and proposed-policy evaluator implemented; scanner adapters and production enforcement remain outstanding.

## Purpose

Establish a read-only assurance system that evaluates the repository and its deployable artefacts using independently executed checks. It must produce reproducible, reviewable evidence and must not rely on the application under assessment to certify its own security.

This layer complements CISO Assistant's GRC capabilities. It is not a replacement for the product, its risk workflows, upstream security processes or a professional penetration test. It must not claim that a scan, report or passing pipeline proves a system is secure or legally compliant.

## Architecture boundary

```text
 Source repository / build pipeline / deployment evidence
                         |
                         v
              Read-only evidence collectors
                         |
                         v
          Independent analysis adapters
    SAST | SCA | secrets | IaC | images | runtime
                         |
                         v
             Normalisation and provenance
                         |
             +-----------+-----------+
             |                       |
             v                       v
       Evidence manifest       Findings store
             |                       |
             +-----------+-----------+
                         v
              Policy evaluation engine
                         |
                         v
       Reports / SARIF / SBOM / VEX / AgentSON
```

The assurance layer must not modify the application being assessed, access production secrets, or silently suppress failed and unavailable checks. Any future write-back integration must be separately designed and approved.

## Six recommendations

### 1. Establish a production configuration baseline

- Ensure production deployments set `DJANGO_DEBUG=False`; reject unsafe production configuration.
- Validate `ALLOWED_HOSTS`, HTTPS termination, secure session and CSRF cookies, trusted origins, secret handling and environment-specific settings.
- Distinguish development, test, reference and production configurations.
- Treat the current `DJANGO_DEBUG=True` values in selected compose examples as a deployment risk to resolve or clearly constrain. Do not treat the reference barebone configuration as a supported production deployment.
- Add automated configuration checks and negative tests.

### 2. Make dependency and software-supply-chain evidence reproducible

- Inventory every package manager and lockfile, including backend, frontend, CLI, automation and enterprise paths.
- Run ecosystem-appropriate dependency checks (for example OSV-Scanner, pip-audit and pnpm audit) against locked dependencies.
- Generate an SBOM for each relevant release artefact.
- Record package, version, ecosystem, direct/transitive status, advisory, fixed version and evidence timestamp.
- Do not equate a scanner match with exploitability; require documented, time-bounded VEX assessments for not-affected claims.

### 3. Scan container images and build configuration independently

- Scan every image actually built or deployed, including all supported architectures.
- Assess base images, Dockerfiles, OS packages, Python packages, frontend dependencies and runtime configuration.
- Use at least one primary scanner initially; add a second independent scanner as a cross-check after baseline noise is understood.
- Pin production base images by digest where operationally feasible.
- Retain image digests, scanner versions, raw results and SBOMs so a later review can reproduce the assessment.

### 4. Give the fork its own security pipeline

- Remove upstream-only repository conditions from fork-owned checks; do not copy upstream credentials or assume upstream workflows scan this fork.
- Run checks on pull requests, pushes to maintained branches, a scheduled cadence and manual dispatch.
- Use least-privilege workflow permissions, pinned third-party actions, bounded concurrency and explicit timeouts.
- Make missing, cancelled or failed mandatory checks visible as **inconclusive/failing**, never green.
- Keep policy thresholds explicit and configurable through reviewed policy files.

### 5. Test security boundaries, not only code quality

Build regression coverage around authentication and authorisation, OIDC identity edge cases, attachment upload/deletion/reference lifecycle, API exposure, tenant or object isolation where applicable, untrusted file parsing, unsafe rendering, configuration validation and access-control changes.

Every confirmed vulnerability should gain a regression test where practical. Tests must use synthetic fixtures and must not contain real customer data, credentials or private exports.

### 6. Protect secrets and preserve assurance provenance

- Enable GitHub secret scanning and push protection where available; add repository-level secret scanning in CI.
- Scan the current tree and review history for exposed credentials; rotate any confirmed exposed secret rather than merely deleting its current copy.
- Hash collected evidence and bind it to repository commit, image digest, tool version, policy version and collection time.
- Keep raw evidence access-controlled and minimise retention; publish sanitised summaries.
- Export portable evidence, with an AgentSON-compatible event stream as an optional provenance format rather than a runtime dependency.

## Delivery sequence

| Phase | Outcome | Exit evidence |
|---|---|---|
| 0. Baseline | Scope, assets, trust boundaries and current configuration inventory | Reviewed inventory and threat model |
| 1. Evidence contracts | Finding schema, evidence manifest, provenance and status vocabulary | Schema validation and synthetic fixtures |
| 2. Static assurance | Dependency, secret, SAST and configuration checks | Reproducible CI artefacts |
| 3. Artefact assurance | SBOM and multi-architecture container scanning | Image-digest-bound reports |
| 4. Runtime assurance | Deployment configuration and selected live checks | Explicitly scoped runtime evidence |
| 5. Policy and reporting | Gates, SARIF, SBOM/VEX and human-readable reports | Tested policy outcomes |
| 6. Operational readiness | Retention, ownership, exception review and release process | Runbook, regression suite and assurance review |

## Assurance status vocabulary

- **PASS:** required checks ran successfully and no policy-blocking finding was identified within the stated scope.
- **FAIL:** a policy-blocking finding or violated mandatory control was identified.
- **INCONCLUSIVE:** evidence is missing, stale, unavailable, incomplete or the check did not complete.
- **ACCEPTED RISK:** an authorised, time-bounded exception exists with owner, rationale and review date.
- **NOT ASSESSED:** the asset or control was outside the declared assessment scope.

A PASS is bounded by the declared scope, commit, artefact digests, tools, policies and collection time. It is not a general security certification.

## Decision records

The ADRs in [adr/](adr/) define the decisions required to complete this design. The adapter interface is specified in [SCANNER-ADAPTER-CONTRACT.md](SCANNER-ADAPTER-CONTRACT.md). All are initially **Proposed**. They become Accepted only after review and implementation planning. ADR acceptance does not imply implementation.

## Current limitations

The current branch adds the evidence contract validator, synthetic regression tests, a scanner-adapter specification and a prototype policy evaluator. It does not yet run dependency, secret, SAST, container or runtime scanners; generate SBOM/VEX; alter application settings; change GitHub security settings; or perform a penetration test. The prototype policy is not approved for production gating.
