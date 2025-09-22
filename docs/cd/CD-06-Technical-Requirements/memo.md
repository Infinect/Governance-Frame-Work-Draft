# CD5 — Technical Requirements
- ソースコードから自動生成したものであり、品質と内容については精査が必要です。

## TR-1 Interoperability Profile
- **MUST** use **DIDComm v2 (Aries-style workflows)** between Issuer–Holder–Verifier (OOB, IssueCredential, RequestPresentation).
- **MUST** Verifier resolves **did:prism** for issuer public keys and verifies signatures.
- **MAY** use **did:peer** for connection establishment on mobile.
- **NOTE (Benchmark gap vs vLEI)**: vLEI mandates **KERI/ACDC/SAID**; current system is **DIDComm + VC (JWT)**. Interop stack differs; plan staged alignment where feasible.

## TR-2 DID & Key Management
- **MUST** maintain resolvable DID Documents for **did:prism** identifiers.
- **MUST** define **key rotation** and **compromise response**; holder keys remain **device-controlled**.
- **SHOULD** protect issuer signing keys via **KMS/HSM** and enforce least-privilege access.

## TR-3 Credential Formats & Presentation
- **MUST** support **JWT VC (JWS)** for issuance, storage, and presentation.
- **SHOULD** support **AnonCreds** presentations where applicable.
- **MAY** support **SD-JWT VC** for **cryptographic selective disclosure**; **issuer-side SD-JWT issuance** is TBD.
- **SHOULD** define accepted algorithms (e.g., EdDSA/ES256) and canonical claim sets for hiring use-cases.

## TR-4 Revocation / Status
- **MUST** implement revocation checks for **JWT VC** on the **verifier server** (current pattern).
- **SHOULD** define a migration path to **W3C Status List** (or equivalent) for cross-ecosystem interop.
- **SHOULD** specify cache freshness windows and negative/positive revocation responses.

## TR-5 Security Controls
- **MUST** use **TLS 1.2+** in transit and encryption at rest where applicable.
- **MUST** sign credentials/presentations using **recognized JWS algorithms**; validate aud/iss/nbf/exp, prevent replay.
- **SHOULD** harden endpoints (rate-limit, CSRF/Clickjacking protection for UIs, input validation, SSRF defenses).

## TR-6 Availability & Performance SLOs
- **SHOULD** define SLOs for issuer/verifier APIs (uptime, P95 latency, throughput).
- **SHOULD** specify retry/backoff, idempotency keys, message TTLs, and degraded-mode behavior.

## TR-7 Logging & Auditability
- **MUST** log issuance/presentation/verification events **minimizing PII** and aligning with purpose limitation.
- **SHOULD** add **tamper-evidence** (hash chaining/signing) for critical audit trails.
- **SHOULD** define retention periods and time synchronization (NTP) requirements.

## TR-8 UX & Onboarding
- **MUST** support **QR** onboarding for OOB invitations/requests.
- **MAY** support **Deep Link**; if enabled, document OS-level associated domains and app link verification.
- **SHOULD** provide user-consent prompts and attribute minimization UX.

## TR-9 Specifications & Conformance Testing
- **MUST** publish an **implementation profile** (protocol choices, crypto suites, DID methods, formats).
- **SHOULD** define **conformance criteria** and an **interop test suite** (automated), with pass/fail thresholds.
- **SHOULD** schedule periodic interop exercises with external wallets/issuers/verifiers.

## TR-10 Privacy by Design
- **MUST** enforce **data minimization** and **purpose limitation**.
- **SHOULD** maintain DPIA triggers (material changes, new datasets, cross-border transfers).
- **SHOULD** use ephemeral handles where feasible and limit correlatability.