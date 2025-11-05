
# 1. Purpose
This document defines normative requirements for the technical foundation of the employment-history VC ecosystem, including DID/VC, key management, revocation/status, interoperability, availability and performance, auditability, and privacy.

# 2. Scope
- In scope: Issuer/Verifier server APIs, Holder wallets, interoperability protocols, identifiers/keys, revocation and status, logging/audit.
- Out of scope: Business and governance decision-making (see CD-04/05), legal agreements (see CD-09).

# 3. Terms and Definitions + RFC 2119
- Authoritative glossary: `docs/CD-01_glossary.md`. English originals are provided where applicable.
- Normative language follows RFC 2119/8174 (MUST/SHOULD/MAY, etc.).
- The RFC 2119 keywords in this document are to be interpreted as described in BCP 14 ([RFC2119] and [RFC8174]) when, and only when, they appear in uppercase (Source: ToIP Governance Metamodel Specification Companion Guide V1.0 (2021-12-21) §5.4).
- Each normative statement in this CD carries a human-readable unique identifier (format [TR-x.y] herein) and, where feasible, a future machine-readable reference via DID URL (Source: §5).
- A normative statement SHOULD use only one RFC 2119 keyword (Source: §5.2).

# 4. Roles and Responsibilities
- Governing Authority: Maintains this CD; approves criteria for conformity assessment (aligned with `CD-03`).
- Issuer: Implements/operates VC issuance, key management, and revocation per this CD.
- Verifier: Implements/operates verification, revocation checking, and log preservation per this CD.
- Holder: Safely manages keys in wallets; provides consent UX at presentation.
- Audit/Certification bodies: Collect and evaluate conformance evidence (aligned with `CD-03`).

# 5. Technical Architecture
- Reference model: Issuer — Holder — Verifier. Main data flows: issuance, storage, presentation, verification.
- Identifiers: Issuers use `did:prism`; Verifiers resolve and validate signatures. Mobile connection establishment MAY use `did:peer`.
- Protocols: DIDComm v2 for OOB/IssueCredential/RequestPresentation workflows (MUST).
- Formats: VC primarily uses JWT VC (JWS) (MUST).
- Revocation/Status: Verifier-side revocation checks (MUST). Define a migration path to W3C Status List or equivalent (SHOULD).

# 6. Requirements
## 6.1 Identifiers and Key Management (DID/Keys)
- [TR-1.1] [MUST] Maintain resolvability of the Issuer’s `did:prism` DID Document.
- [TR-1.2] [MUST] Define key rotation and compromise response; Holder keys are device-managed.
- [TR-1.3] [SHOULD] Protect Issuer signing keys using KMS/HSM and apply least privilege.
- [TR-1.4] [SHOULD] Implement separation of duties for key management (operations/audit/development) and require multi-party approval for key actions.
- [TR-1.5] [MUST] Document rotation policy for Issuer signing keys (max lifetime/rotation cadence/revocation delay) and retain execution evidence.
- [TR-1.6] [SHOULD] Use HSM or cloud KMS with FIPS 140-3-equivalent certification/assurance, or apply equivalent controls.

## 6.2 Credentials and Verification (VC/VPR/Status/Revocation)
- [TR-2.1] [MUST] Support JWT VC (JWS) for issuance/storage/presentation.
- [TR-2.2] [SHOULD] Support AnonCreds presentations where applicable.
- [TR-2.3] [MAY] Support selective disclosure via SD-JWT VC.
- [TR-2.4] [SHOULD] Define accepted algorithms (e.g., EdDSA/ES256) and a standard set of claims for employment use cases.
- [TR-2.5] [MUST] Perform JWT VC revocation checks at the Verifier server.
- [TR-2.6] [SHOULD] Define a migration path to W3C Status List (or equivalent) for cross-ecosystem interoperability.
- [TR-2.7] [SHOULD] Define cache freshness and semantics for negative/positive responses.

## 6.3 Registry/Trust Registry (optional)
- [TR-3.1] [MAY] Provide a trust registry for registering Issuers/schemas/policies.

## 6.4 APIs/Protocols (Compatibility, Versioning)
- [TR-4.1] [MUST] Use DIDComm v2 between Issuer–Holder–Verifier (OOB, IssueCredential, RequestPresentation).
- [TR-4.2] [MUST] Verifiers resolve Issuer `did:prism` and verify signatures.
- [TR-4.3] [MAY] Use `did:peer` for mobile connection establishment.
- Note (benchmark differences): vLEI mandates KERI/ACDC/SAID, whereas the current profile is DIDComm + JWT VC. Alignment will be considered progressively.

## 6.5 Security/Availability/Performance (SLO/SLA)
- [TR-5.1] [MUST] Use TLS 1.2+ in transit and appropriate encryption at rest.
- [TR-5.2] [MUST] Enforce JWS signatures; validate aud/iss/nbf/exp; prevent replay.
- [TR-5.3] [SHOULD] Harden endpoints (rate limiting, CSRF/clickjacking protections, input validation, SSRF defenses).
- [TR-5.4] [SHOULD] Define SLOs for Issuer/Verifier APIs (availability, P95 latency, throughput).
- [TR-5.5] [SHOULD] Specify retry/backoff, idempotency keys, message TTLs, and degraded operation.
- [TR-5.6] [MUST] For challenge/response verification, use cryptographic nonces; responses MUST be fully signed; Verifiers MUST validate nonce match and the signer’s key (Benchmark: vLEI §6.10).
- [TR-5.7] [MUST] Define accepted/deprecated algorithm suites for JWS/JWT/TLS, and implementations MUST reject deprecated suites (e.g., JWS=EdDSA(Ed25519)/ES256; hash=SHA-256+; TLS=1.2+ AEAD).
- [TR-5.8] [SHOULD] Automate key/certificate rotation and revocation; provide rollback procedures and auditable records.

## 6.6 Logging/Monitoring/Alerting (Evidence)
- [TR-6.1] [MUST] Record issuance/presentation/verification events with PII minimized and purpose-limited.
- [TR-6.2] [SHOULD] Add tamper-evidence (hash chaining/signatures) to critical audit logs.
- [TR-6.3] [SHOULD] Define retention periods and time synchronization (NTP) requirements.

## 6.7 UX & Onboarding (optional)
- [TR-7.1] [MUST] Support QR onboarding for OOB invitations/requests.
- [TR-7.2] [MAY] If Deep Links are allowed, document OS-associated domains/app link verification.
- [TR-7.3] [SHOULD] Provide consent prompts and data-minimization UX.
- [TR-7.4] [MUST] UI MUST conform to W3C accessibility standards (WCAG) (Benchmark: Yoma §4.4).
- [TR-7.5] [SHOULD] Apply inclusive, human-centered design and consider low-tech/non-digital channels (Benchmark: Yoma §4.1).

## 6.8 Privacy by Design (optional)
- [TR-8.1] [MUST] Enforce data minimization and purpose limitation.
- [TR-8.2] [SHOULD] Maintain DPIA triggers for major changes/new data/cross-border transfers.
- [TR-8.3] [SHOULD] Reduce correlatability using ephemeral identifiers and similar measures.
- [TR-8.4] [MUST] Provide data portability so the Holder can transfer their data to destinations of choice (Benchmark: Yoma §3).

## 6.9 Role-based Requirements View
This section aligns with the legal review approach (requirements per role) and reorganizes this CD’s TRs by role. Normativity and numbering follow §6.x.

### 6.9.1 General (All Roles)
- TR-5.1, TR-5.2, TR-5.3, TR-5.4, TR-5.5 (security/availability/operations)
- TR-6.1, TR-6.2, TR-6.3 (logging/monitoring/retention)
- TR-7.4 (WCAG conformance)
- TR-8.1, TR-8.2, TR-8.3 (PbD/PbDf)
- TR-9.1 (publish implementation profile)
- TR-5.7, TR-5.8 (algorithm suites/rotation operations)

### 6.9.2 Issuer
- TR-1.1 (Issuer DID resolvability)
- TR-1.3 (KMS/HSM protection and least privilege for signing keys)
- TR-2.1 (JWT VC issuance/storage/presentation)
- TR-2.4 (accepted algorithms/standard claims)
- TR-4.1 (DIDComm v2 issuance flow)
- TR-7.1 (OOB/QR onboarding)
- TR-1.4, TR-1.5, TR-1.6 (separation of duties/rotation policy/HSM assurance)

### 6.9.3 Verifier
- TR-2.5 (perform revocation checks)
- TR-2.6, TR-2.7 (migration to Status List/cache freshness)
- TR-4.2 (resolve Issuer DID and verify signatures)
- TR-5.6 (nonce verification for challenge/response)
- TR-9.4, TR-9.5 (interoperability obligations across optional features)
- TR-5.7 (accept/reject algorithm suites policy)

### 6.9.4 Holder
- TR-1.2 (device-managed Holder keys)
- TR-7.2, TR-7.3 (Deep Link/consent UX/data minimization)
- TR-8.4 (data portability)

# 7. Interoperability and Conformance
- [TR-9.1] [MUST] Publish an implementation profile (protocols/crypto suites/DID methods/formats).
- [TR-9.2] [SHOULD] Define conformance criteria and an automated interoperability test suite with pass/fail criteria.
- [TR-9.3] [SHOULD] Conduct regular interoperability exercises with external wallets/Issuers/Verifiers.
- [TR-9.4] [MUST] An implementation that does not implement a given option (MAY requirement) MUST still interoperate with implementations that do (Sources: ToIP Trust Criteria Matrix Companion Guide V1.0 (2021-10-19) §1; ToIP Trust Assurance and Certification Controlled Document Template V1.0 (2021-10-19) §4).
- [TR-9.5] [MUST] Conversely, an implementation that implements a given option MUST interoperate with implementations that do not (same sources).
- [TR-9.6] [SHOULD] Undergo independent source code audits (security/quality) and disclose results to the extent feasible (Benchmark: Yoma §10.1).

## 7.1 Example Items for an Implementation Profile
- Protocols: DIDComm v2 (OOB/IssueCredential/RequestPresentation)
- Formats: JWT VC (JWS) [MUST], SD-JWT VC [MAY]
- Status/Revocation: Current = Verifier-side checks [MUST]; Planned = migration to W3C Status List 2021 [SHOULD]
- DID Methods: Issuer=`did:prism` [MUST]; Connections=`did:peer` [MAY]
- Accepted JWS alg: EdDSA(Ed25519), ES256 (reject deprecated)
- Hash: SHA-256+
- TLS: 1.2+ AEAD suites
- Resolvers/Endpoints: Issuer DID resolution endpoint; status retrieval endpoint
- Test/Conformance docs: URLs for interop test procedures and pass/fail criteria

Cross-References:
- PD §9 (Principles): align with interoperability, privacy/minimal disclosure principles.
- PD §10 (General Requirements): comply with minimum baselines for key management, audit logs, SLA/availability.
- PD §11 (Change Management): internal ledgering of change history; versioning of implementation profiles (DID URL).
- `CD-03` (TAF): define evidence, test methods, and criteria.
- `CD-07` (Information Trust): logging, availability, privacy/data protection requirements.

# 8. Audit and Conformity Assessment
- Align audit trails, log preservation, and evidence collection with `CD-03` (TAF).

## 8.1 Expected Evidence and Evaluation Cadence (examples)
- Key management (TR-1.x): rotation execution logs; key ledgers; access audit records (cadence: monthly review; immediate on major events)
- Signing/verification (TR-5.2, TR-5.7): signature verification logs; records of rejected deprecated algorithms (cadence: quarterly)
- Revocation/status (TR-2.5–2.7): audit samples of revocation request/response; cache freshness metrics (cadence: monthly)
- Logging (TR-6.x): tamper-detection settings; retention settings; time sync evidence (cadence: semiannual)
- Availability (TR-5.4): reports on uptime/P95 latency/throughput (cadence: monthly)

Evaluation methods MUST follow the TCM columns (criteria/tests/evidence/findings) in `CD-03` and be traceable to this CD’s TRs.

# 9. Review and Change Management
Follow PD §11 and manage change history in internal ledgers (do not include the history text in deliverables).

# 10. References
- ToIP Governance Metamodel Specification Companion Guide V1.0 (2021-12-21)
- ToIP Trust Criteria Matrix Companion Guide V1.0 (2021-10-19)
- ToIP Trust Assurance and Certification Controlled Document Template V1.0 (2021-10-19)
- ToIP Risk Assessment Companion Guide V1.0 (2021-08-24)
- vLEI Technical Requirements (public version; include date)
- Yoma Technical Requirements (Interim GF v1, 2022-03)

# Annex (optional)


