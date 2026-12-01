# Independent Security Assurance Layer

This directory contains the first executable foundation of the independent assurance design. It is deliberately isolated from the CISO Assistant application runtime.

## Current implementation status

| Capability | Status |
|---|---|
| Independent, read-only contract validator | Implemented |
| Versioned finding JSON Schema | Implemented |
| Versioned evidence-manifest JSON Schema | Implemented |
| Evidence SHA-256 integrity verification | Implemented |
| Finding-to-evidence reference validation | Implemented |
| Path traversal and symlink rejection for evidence files | Implemented |
| Synthetic regression tests | Implemented |
| Scanner adapter contract | Implemented (specification only) |\n| Trivy, OSV-Scanner, Gitleaks and Semgrep adapters | Not implemented |\n| Deterministic policy evaluator | Implemented (proposed baseline only) |\n| Dependency, secret, SAST and container scanners | Not implemented |
| Runtime/deployment assessment | Not implemented |
| Policy engine and release gate | Not implemented |
| SBOM/VEX generation | Not implemented |

## Design boundary

The validator reads a supplied bundle. It does not import Django, connect to the application, modify the repository being assessed, access production credentials or certify security. Its PASS means only that the supplied manifest, finding documents, evidence references and evidence digests satisfy these contracts.

## Run locally

From the repository root:

```bash
python -m venv .venv-assurance
. .venv-assurance/bin/activate
python -m pip install -r security-assurance/requirements.txt
python -m unittest discover -s security-assurance/tests -v
python security-assurance/validate.py
```

On Windows PowerShell, activate with `.venv-assurance\\Scripts\\Activate.ps1`.

The example bundle is synthetic. Its sample finding is not a real finding against this repository. The policy in `policies/proposed-baseline.json` is a demonstration threshold, not an approved production release policy. `policy_evaluate.py` evaluates only normalised findings supplied to it; it does not run scanners or establish that all required checks were performed.

## Contract evolution

Schemas use JSON Schema Draft 2020-12. Breaking changes require a schema version change, migration notes and compatibility tests. Raw scanner output is retained as separate evidence; normalised findings must not replace or rewrite the source observation.
