# 1. Purpose
Define a scheme that ensures accountability to governance mandates (MUST) and evaluates the effectiveness of design and operations.

# 2. Scope
Define governed roles, processes, artifacts, and stakeholders.
## 2.1 Governed Roles
Representative roles within the scope of this CD:
- Governance Authority / Scheme Owner
- Assessed Party (e.g., Issuer, Verifier, technology provider, administrative operator)
- Independent Auditor / Assessor
- Certification Body (CB)
- Accreditation Body (AB) (where applicable)
- Trust Mark Operator (where applicable)
## 2.2 Other Stakeholders (Relying Parties)
- Customers/users of verifiers, government and regulators, federated ecosystems, the general public
- These stakeholders consult evaluation results, registry information, and trust mark displays to make trust decisions.
## 2.3 Governed Processes
Key processes included in the assurance scheme:
- Scheme definition and maintenance (criteria setting, revision, publication)
- Registration (application, contracting, scoping)
- Evaluation (self-assessment, evidence submission, testing and sampling, findings)
- Certification decision (independent decision, registration/publication, certificate/record issuance)
- Surveillance (periodic or ad hoc, on major change; complaints and corrective actions)
- Renewal and withdrawal (renewal assessment, nonconformity handling, suspension/withdrawal, appeals)
- Mark operation (display rules, misuse handling, registry management)
## 2.4 Artifacts
Primary artifacts created and maintained for application and evaluation under this CD:
- Trust Criteria and the Trust Criteria Matrix (TCM)
- Self-assessment statements and conformity evidence (policies, procedures, configurations, logs, contracts/records)
- Evaluation plan, working papers, findings, nonconformities, and the CAPA ledger
- Certification decision records, registry information, certificates, trust mark issuance/withdrawal records
- Public registry (subject, scope, status, term, mark display)

# 3. Terms and Definitions
- The authoritative source for terms is `docs/CD-01_glossary.md`.
Frequently used terms in this CD (supplemental):
- Attestation: Expression of evaluation and findings by an independent auditor.
- Certification: Determination of conformity under a scheme, with registration and surveillance.
- Accreditation: Evaluation and approval of competence and impartiality of certification/inspection bodies.
- Scheme Owner: The party that defines criteria and rules and oversees operations.
- Trust Criteria: Normative requirements that serve as the basis for evaluation.
- TCM (Trust Criteria Matrix): A mapping of criteria, tests, evidence, conclusions, and related fields.
- Surveillance: Periodic or ad hoc follow-up evaluations during the validity period.
## 3.1 RFC 2119/8174
Normative keywords (MUST/SHOULD/MAY, etc.) are to be interpreted per RFC 2119 and RFC 8174.

## 3.2 Requirement Identifier Scheme (TA-x.y.z)
Normative requirements in this CD are assigned identifiers as follows.
- Format: `TA-<section>.<subsection>.<index>` (e.g., `TA-4.2.1`)
- If there is no subsection, use `TA-<section>.<index>` (e.g., `TA-7.1`)
- As a rule, express one requirement per normative keyword (RFC 2119/8174). Place the ID in brackets immediately before the normative sentence (e.g., `[TA-4.2.1] [MUST] ...`).

# 4. Level of Assurance
## 4.1 Authoritative References (ISO/IEC 29115, NIST SP 800-63-3, eIDAS Regulation, etc.)
- [INFO] In this CD, assurance refers to the level of confidence regarding governance compliance and effectiveness, distinct from identity assurance levels (NIST SP 800-63 IAL/AAL/FAL).
- [SHOULD] Scheme definitions SHOULD reference ISO/IEC 17029 (conformity assessment for statements), ISO/IEC 17065 (certification of products, processes, and services), ISO/IEC 17021 (management system certification), and related frameworks.

## 4.2 Assurance Modes
- [TA-4.2.1] [MUST] Trust mechanisms in this governance framework MUST allow selection and/or combination of at least the following: contracts (mandates), pledges/consents, self-declaration, third-party attestation (by auditors), certification (scheme compliance), and trust mark issuance. (Source: ToIP Trust Assurance and Certification Controlled Document Template V1.0 (2021-10-19) §4)

## 4.3 Assurance Levels
- L0 Self-Declaration: The party declares conformity and retains evidence.
- L1 Attestation by Auditor: An independent auditor conducts evaluation and issues findings.
- L2 Certification: A certification body conducts determination, registration, and surveillance under a scheme.
- [TA-4.3.1] [MUST] Where auditors/certification are involved, ensure independence among evaluation, judgment, and decision (conflict-of-interest management, segregation of duties).

# 5. Trust Criteria
This section defines the trust criteria derived from governance mandates (MUST) and the evaluable control practices.

## 5.1 Governance Requirement Criteria
- [TA-5.1.1] [MUST] Derive trust criteria from governance MUST statements, clarifying responsibilities and accountability for each governed role. (Source: ToIP Trust Assurance and Certification Controlled Document Template V1.0 (2021-10-19) §4.1)
- [TA-5.1.2] [MUST] Express all requirements in accordance with RFC 2119/8174. (Source: ibid. §1/§4)

## 5.2 Jurisdictional Criteria (Optional)
- Non-normative note: This CD focuses on the internal design and operation of “assurance/certification schemes.” Detailed legal obligations under domestic laws are defined and managed in CD-07 (Information Trust Requirements) and CD-09 (Legal Agreements). Include jurisdictional checks here only if needed to support evaluation operations.
- [SHOULD] Reflect applicable legal obligations (e.g., Japan's Act on the Protection of Personal Information (APPI), EU General Data Protection Regulation (GDPR), cross-border transfer rules, and telecommunications regulations) in criteria, and define requirements for evidence collection, retention, and confidentiality.

## 5.3 Industry Criteria (Optional)
- [SHOULD] Define supplemental criteria referencing applicable industry standards (e.g., ISO/IEC 27001, SOC 2, AICPA TSC).

## 5.4 TCM/GAITC (Optional)
- [TA-5.4.1] [MUST] Where independent auditors or certification are involved, complete the Evidence column (Column G) and Audit Techniques column (Column H) of the TCM for each control practice. (Source: ToIP Trust Criteria Matrix Companion Guide V1.0 (2021-10-19) §2.4/§2.5)
- [TA-5.4.2] [MUST] Include “Frequency” and “Responsible Role” in the evidence column to make evaluation cadence and accountability explicit. (Cross-consistency within CD-03)
- [SHOULD] Maintain a process to evaluate test results and update the matrix. (Source: ibid. §3)

# 6. Trust Assurance Processes
Define processes from scheme design through evaluation, decision, surveillance, and mark operations.

## 6.1 Scheme Definition and Selection
- [TA-6.1.1] [MUST] Define the mechanisms to be applied (contracts, pledges, self-declaration, attestation, certification, trust marks) and assurance levels (L0/L1/L2). (Source: TAC Template §4)
- [SHOULD] Clarify scope and boundaries for each role (Issuer/Verifier/Holder-support/technology provider/Governing Authority).

## 6.2 Supervisory Governance (Scheme Owner)
- [TA-6.2.1] [MUST] Establish and publish rules for criteria, evaluation methods, decision criteria, appeals, re-evaluation, and surveillance.
- [TA-6.2.2] [MUST] Design conflict-of-interest management (independence among audit/certification/decision).

## 6.3 Processes for the Governed (Assessed Parties)
- [TA-6.3.1] [MUST] Prepare and submit self-assessment and conformity evidence (policies, procedures, logs, configurations, contracts, records). (Source: vLEI TAF excerpts)
- [SHOULD] On major changes, submit ad hoc reports/requests for re-evaluation.

## 6.4 Auditor Processes (Attestation)
- [TA-6.4.1] [MUST] Develop an audit plan (scope, criteria, sampling, testing) and collect, evaluate, and retain evidence.
- [TA-6.4.2] [MUST] Reflect findings and conclusions in the TCM, and require corrective actions (CAPA) where appropriate. (Source: TCM Guide §2.5)

## 6.5 Accreditation Body Processes (Where Applicable)
- [SHOULD] Evaluate and register the competence and impartiality of auditors and certification bodies (reference: ISO/IEC 17011).

## 6.6 Certification Body Processes (Certification)
- [TA-6.6.1] [MUST] Make conformity determinations based on evaluation reports, and conduct decision-making, registration, and publication (decisions are independent from evaluations).
- [TA-6.6.2] [MUST] Define the frequency and criteria for surveillance (periodic/ad hoc) and renewal assessments.
- [TA-6.6.3] [MUST] Define criteria and procedures for nonconformities, corrective actions, suspension/withdrawal.

## 6A. Role-based Criteria Mapping
This section provides a simplified view mapping criteria/tests/evidence (major TCM columns) by role. Normative content and numbering follow §5.x/§6.x.

### 6A.1 General (All Roles)
- Criteria: RFC 2119 conformity, logging/evidence, change management (PD §6.11)
- Tests: Document review, sampling, traceability (requirement → change → publication)
- Evidence: Policies/procedures/records, change history (internal register), public registry, evaluation frequency, responsible role

### 6A.2 Issuer
- Criteria: Signing/key management, revocation/status SLAs, issuance profiles (CD-06)
- Tests: Sampling of configurations/logs, issuance flow tests, revocation checks
- Evidence: Key management procedures, signing configurations, status delivery logs, SLA reports

### 6A.3 Verifier
- Criteria: Signature verification, negative responses/cache freshness, data minimization/retention minimization (align with CD-07)
- Tests: Trace presentation request → verification → logs; test Status List/revocation checks
- Evidence: Verification configurations, audit logs, retention policy/register, test results

### 6A.4 Holder
- Criteria: Consent/presentation control, data portability, rights enablement (align with CD-07)
- Tests: Consent logs/withdrawal, export/deletion confirmations
- Evidence: UI design/logs, policies, release notes

## 6.7 Trust Mark Operations
- [TA-6.7.1] [MUST] Operate rules for mark issuance, display, expiration/withdrawal, misuse prevention, and a public registry.
- [SHOULD] To support transparency, publish summaries of evaluation results and registry information (excluding confidential or personal information).

# 7. Review and Change Management
Comply with PD §6.11 (Change Management). Maintain change history in an internal ledger (do not include history text in the deliverable).
- [TA-7.1] [MUST] Review this CD and the scheme at least annually, and conduct interim revisions upon changes to laws, standards, or related CDs.
- [SHOULD] Update Fit/Gap (crosswalk) registers and verify consistency with other CDs (CD-02/04/06/07/09) (internal management).

Cross-References:
- PD §9 (Principles): Align with principles of transparency and assurance.
- PD §10 (General Requirements): Align with minimum baselines for auditability, SLAs, and key/security controls.
- PD §11 (Change Management): Versioning, publication, and notification for scheme/profiles/TCM.
- CD-04 (Governance): Requirements for complaints, appeals, publication, and democratic process.
- CD-06 (Technical) / CD-07 (Information Trust): Technical and operational requirements that ground evidence (logs/configurations/contracts, etc.).
- CD-09 (Legal): Legal bases and clauses for contracts, consents, and cross-border transfers.

# 8. References
- ToIP Trust Assurance and Certification Controlled Document Template V1.0 (2021-10-19)
- ToIP Trust Criteria Matrix Companion Guide V1.0 (2021-10-19)
- ToIP Governance Metamodel Specification Companion Guide V1.0 (2021-12-21)
- vLEI Trust Assurance Framework v3.0 (public edition; see publication date)
- Sovrin Trust Assurance Framework V1 (public edition)
- Sovrin Trust Mark Policies V1 (public edition)

# Appendix (Optional)


