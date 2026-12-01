# ADR-SA-008: Minimise sensitive data in assurance evidence

## Status: Proposed

## Context

Source code, configuration, scanner output, logs and runtime evidence may contain secrets, personal data, customer identifiers or sensitive infrastructure details. Assurance must not create a second uncontrolled data repository.

## Decision

Collect the minimum evidence needed to support each finding. Never collect production secret values as part of routine assurance. Redact tokens, credentials, personal data and sensitive values before reports are published. Use synthetic fixtures in tests.

Define separate retention and access rules for raw scanner output, normalised findings, public summaries and any authorised runtime evidence. Keep raw artefacts access-controlled; publish only sanitised results. A secret finding should identify location and type without echoing the secret value.

## Consequences

- Reports are safer to share and retain.
- Redaction must be tested to avoid leaking values through logs or error output.
- Some evidence will require restricted storage rather than public workflow artefacts.
- Retention periods and access roles must be agreed before collecting production evidence.

## Alternatives considered

- **Upload all raw logs as public workflow artefacts:** rejected because they may expose secrets or personal data.
- **Collect full production configuration by default:** rejected because it violates data minimisation.
- **Store no evidence:** rejected because findings would not be reproducible.
