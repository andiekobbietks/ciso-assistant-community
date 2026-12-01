# Independent Security Assurance Layer

This directory contains the executable foundation of the independent assurance design. It is deliberately isolated from the CISO Assistant application runtime.

## Current implementation status

| Capability | Status |
|---|---|
| Independent, read-only contract validator | Implemented |
| Versioned finding and evidence-manifest JSON Schemas | Implemented |
| Evidence SHA-256 integrity and finding-reference checks | Implemented |
| POSIX/Windows path traversal and symlink rejection | Implemented |
| Synthetic regression tests | Implemented |
| Scanner adapter contract | Implemented (specification only) |
| Trivy, OSV-Scanner, Gitleaks and Semgrep adapters | Not implemented |
| Deterministic policy evaluator | Implemented (proposed baseline only) |
| Dependency, secret, SAST and container scanners | Not implemented |
| Runtime/deployment assessment | Not implemented |
| Enforced production release gate | Not implemented |
| SBOM/VEX generation | Not implemented |

## Design boundary

The validator reads a supplied bundle. It does not import Django, connect to the application, modify the repository being assessed, access production credentials or certify security. Its PASS means only that the supplied manifest, finding documents, evidence references and evidence digests satisfy these contracts.

The policy evaluator validates finding documents and applies a separate versioned policy. Its decision applies only to the findings supplied. It cannot establish scan completeness or infer that an unrun scanner found nothing. Empty input is INCONCLUSIVE. Accepted-risk findings require an exception reference.

## Run locally

From the repository root:

```bash
python -m venv .venv-assurance
. .venv-assurance/bin/activate
python -m pip install -r security-assurance/requirements.txt
python -m unittest discover -s security-assurance/tests -v
python security-assurance/validate.py
python security-assurance/policy_evaluate.py
```

On Windows PowerShell, activate with `.venv-assurance\\Scripts\\Activate.ps1`.

The example bundle and proposed policy are synthetic. The sample finding is not a real finding against this repository. `policies/proposed-baseline.json` is a demonstration threshold, not an approved production release policy.

## Contract evolution

Schemas use JSON Schema Draft 2020-12. Breaking changes require a schema version change, migration notes and compatibility tests. Raw scanner output is retained as separate evidence; normalised findings must not replace or rewrite the source observation.
