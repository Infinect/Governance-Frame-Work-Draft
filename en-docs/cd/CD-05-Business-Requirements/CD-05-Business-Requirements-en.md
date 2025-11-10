# 1. Purpose
Define stakeholder roles and responsibilities and business MUST/SHOULD/MAY requirements to ensure sustainable operations and fair value exchange in the employment-history VC ecosystem, with examples of conformity evidence and change-management policy.

# 2. Scope
This CD applies to the Governing Authority, Issuers, Verifiers, Holders, and assurance/certification bodies. It equally applies to Service Providers (contractors/subcontractors) entrusted with role activities; obligations flow down via contracts per `CD-09`. Technical requirements: `CD-06`. Information trust requirements: `CD-07`. Conformity assessment: `CD-03`. Governance: `CD-04`. Contracts: `CD-09`.

# 3. Terms and Definitions
- The authoritative source is `CD-01_glossary.md`. Use RFC 2119/8174 normative terms (MUST/SHOULD/MAY).

# 4. Roles and Responsibilities
- Governing Authority (GA): Policy/oversight, final interpretation, appellate body for dispute resolution.
- Issuer: VC issuance based on eligibility/consent; revocation/renewal management; records management.
- Verifier: Business decisions based on VC verification; data minimization; audit cooperation.
- Holder: Consent management; presentation control; key/wallet management.
- Assurance/Certification Bodies: Conformity assessment per `CD-03`.
- Service Provider: Performs some or all work of Issuer/Verifier/Holder/GA under contract; meets principal’s requirements (SLA/SLO, KPIs, logs/audit, security/privacy) and retains/provides evidence (flow-down per `CD-09`, aligned to `CD-03`).

# 5. Requirements
This section lists normative requirements. Where possible, include sources (relative paths) alongside.

## 5.1 MUST
- [BR-5.1.1] [MUST] Value exchange clarity: Define and publish value propositions per role (Issuer/Holder/Verifier) (Source: derived from this CD / aligns with PD §9–§10).
- [BR-5.1.2] [MUST] Data minimization and retention/deletion: Document handling, retention, and deletion criteria aligned to hiring purposes (Source: derived / aligns with `CD-07`).
- [BR-5.1.3] [MUST] Audit accountability: Define audit log capture/retention/disclosure procedures and scope/frequency of internal audits (Source: derived / aligns with `CD-03`).
- [BR-5.1.4] [MUST] Business continuity (BCP/DR): Define and test key/cert rotation, failover, RTO/RPO targets (Source: derived).
- [BR-5.1.5] [MUST] Contractual alignment: Ensure alignment with Terms, DPA, SLA (including audit rights and subcontractor management) (Source: derived / aligns with `CD-09`).
- [BR-5.1.6] [MUST] Disputes and sanctions: Define violation categories, sanctions (suspend/terminate), dispute-resolution procedures/jurisdiction (Source: derived / aligns with `CD-04`, `CD-09`).
- [BR-5.1.7] [MUST] Service availability targets: Define SLA availability targets for all mandatory services (Source: vLEI Business Requirements v3.0 §3).
- [BR-5.1.8] [MUST] Sustainable funding plan: Establish financial responsibility and a sustainable funding plan (Source: vLEI Business Requirements v3.0 §§5–6).
- [BR-5.1.9] [MUST] Fee change notice: Notify fee changes at least 30 days prior; provide reasonable opt-out/migration grace for major changes (Source: derived).
- [BR-5.1.10] [MUST] Onboarding/offboarding: Define and publish workflows and role boundaries from application through data return/deletion (Source: derived).
- [BR-5.1.11] [MUST] Non-exclusivity: Do not impose exclusive arrangements for Issuers/Verifiers/Holders (Source: derived).
- [BR-5.1.12] [MUST] KPIs and reporting: Aggregate minimum KPIs (issuance success, verification success, SLA conformance, grievance SLO conformance) monthly and report quarterly to the Governing Authority Secretariat (deadline: quarter-end + 7 business days; format: defined template + DID URL) (Source: derived).
- [BR-5.1.13] [MUST] Revocation/notifications: Define criteria and notification SLAs (e.g., within 24h) (Source: derived).
- [BR-5.1.14] [MUST] Service catalog: Maintain a catalog for issuance, re-issuance, revocation, verification API, support with SLA/SLOs (Source: derived).

## 5.2 SHOULD
- [BR-5.2.1] [SHOULD] Pricing clarity: Define pricing by issuance volume/verification API/support SLAs (Source: derived / benchmarks).
- [BR-5.2.2] [SHOULD] KPI definitions: Define KPIs and corrective actions (Source: derived).
- [BR-5.2.3] [SHOULD] Decision support: Clarify that VCs are auxiliary evidence, not sole basis for hiring decisions (Source: derived).
- [BR-5.2.4] [SHOULD] Grievance SLOs and CAPA loop (Source: derived).
- [BR-5.2.5] [SHOULD] Capacity planning for demand growth (Source: derived).
- [BR-5.2.6] [SHOULD] Revocation/renewal/expiry definitions (Source: derived).
- [BR-5.2.7] [SHOULD] Interop roadmap: OID4VCI/VP, Status List, deep linking, and where useful ACDC/SAID auditability (Source: derived).
- [BR-5.2.8] [SHOULD] Guardianship features for proxy presentation (Source: Yoma Business Requirements (Interim GF v1) §§2.1, 2.3).
- [BR-5.2.9] [SHOULD] Fairness and inclusion (Source: Yoma Business Requirements (Interim GF v1) §§5.1, 6.1).
- [BR-5.2.10] [SHOULD] Service credits for SLA shortfalls (Source: derived).
- [BR-5.2.11] [SHOULD] Publish anonymized/aggregated metrics where useful for participants’ decisions (Source: derived).

### 5.2.1 Minimum KPI set (provisional)
Provisional targets/thresholds/reporting cadence; update via PD §6.11. Include for each KPI: definition; denominator/numerator; data source; exclusions; corrective actions.
- Issuance success rate: ≥ 99.0% (monthly/quarterly)
- Verification success rate: ≥ 99.5% (monthly/quarterly)
- SLA conformance rate: ≥ 99.9% (monthly/quarterly)
- Grievance SLO conformance: ≥ 95% (monthly/quarterly)

Reporting: To the Governing Authority Secretariat. Quarterly reports due by quarter-end + 7 business days; publish anonymized annual statistics. Provide persistent references via DID URL.

## 5.3 MAY
- [BR-5.3.1] [MAY] Ancillary services beyond issuance/verification/revocation (Source: vLEI Business Requirements v3.0 §2).
- [BR-5.3.2] [MAY] Annual fee schedule review (Source: vLEI Business Requirements v3.0 §4).
- [BR-5.3.3] [MAY] Issuer switching per contract (Source: vLEI Business Requirements v3.0 §8).
- [BR-5.3.4] [MAY] Targeting for equity where socially justified (Source: Yoma Business Requirements (Interim GF v1) §§6.2–6.3).

## 5.4 Examples of Evidence
- SLA document (availability targets; measurement/reporting methods)
- Fee schedule/policy; annual review records
- KPI definitions and periodic reports; CAPA records
- Grievance process; SLOs; CAPA records
- BCP/DR plans; exercise reports; key rotation records
- Audit log retention policy; access/disclosure procedures; internal audit plan

# 5A. Minimum service catalog items (normative)
Implements §5.1 service-catalog requirement for Issuance/Re-issuance/Revocation-Suspend-Resume/Verification API/Support-Helpdesk.

- Required per service:
  - Name/description/scope
  - Responsible role (owner); contacts/escalation path
  - SLA targets (e.g., availability, response SLA, RTO/RPO)
  - SLOs and metrics (definitions/thresholds)
  - Measurement (data sources/aggregation; audit-log retention)
  - Reporting cadence (ops: monthly; report: quarterly)
  - Remedies/service credits (conditions, calculation, exclusions)
  - Planned maintenance window and notice lead time (e.g., 7 days)
  - Dependencies and DR exercise cadence (e.g., semiannual)
  - Publication method (Web/DID URL persistence)

Source: vLEI Business Requirements (SLA/fees/switching), ToIP GMCG (change mgmt), this CD §5.1/§5.2.

# 6. Business processes/use cases (informative)
- Issuance: consent → attribute checks → VC issuance → notification
- Verification: request → presentation → verification → decision → record
- Revocation/renewal: revoke event → notification → re-issue (if needed)
- Onboarding: application → eligibility review → contract → technical onboarding → testing → go-live
- Offboarding: notice → data return/deletion → contract termination → key/cert revocation

# 6A. Role-based view
This view organizes §5 requirements by role; numbering is normative per §5.x.

## 6A.1 General
- MUST: Audit accountability (log capture/retention/disclosure) [§5.1/5.4/5.2]
- MUST: BCP/DR (RTO/RPO) [§5.1]
- SHOULD: KPI setup and annual review [§5.2]

## 6A.2 Issuer
- MUST: Consent/retention/deletion; revocation/re-issuance SLAs [§5.1, §5.2]
- MUST: Service catalog (issuance/re-issuance/revocation) and SLA publication [§5.1]
- SHOULD: Interop roadmap (OID4VCI/Status List, etc.) [§5.2]

## 6A.3 Verifier
- MUST: Minimal-attribute principle; storage minimization; record decision basis [§5.1]
- MUST: Revocation/notification SLAs; grievance SLOs [§5.1]
- SHOULD: Public metrics (verification success/SLA conformance) [§5.2]

## 6A.4 Holder
- MUST: Consent management/presentation control/data portability [§5.1]
- SHOULD: Support and guidance at onboarding/offboarding [§5.2]

# 7. Risk/controls (informative)
See `CD-02 Risk Assessment & Mitigation`. Map this CD’s requirements into controls.

# 8. Audit and conformity assessment (informative)
See `CD-03 Trust Assurance and Certification` for assurance levels, procedures, and evidence.

# 9. Review/change management
Conform to PD §6.11. Maintain change logs in internal ledgers (do not embed history text in deliverables). Update cross-references as needed.

# 11. Questions for legal review (informative)
- Are fee-change notice periods and participant termination rights sufficient (`CD-09` alignment)?
- Are remedies for SLA shortfalls clear (credits/refunds/termination) (`CD-09` alignment)?
- Do retention/deletion requirements align with APPI and related laws (`CD-07` alignment)?
- Are data return/deletion obligations at onboarding/offboarding explicit in contracts (`CD-09` alignment)?
- Are grievance/dispute procedures and jurisdiction reasonable and transparent (`CD-04`/`CD-09` alignment)?

# 10. References
- ToIP Governance Metamodel Specification Companion Guide V1.0 (2021-12-21)
- vLEI Business Requirements v3.0 (2022-12-16)
- Yoma Business Requirements (Interim GF v1, 2022-03)

# Appendix (informative)


