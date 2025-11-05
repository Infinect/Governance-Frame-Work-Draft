
# 1. Purpose
This document defines the procedures and requirements for proposing, approving, registering, activating/deactivating, and notifying extensions (GF/CDs) that are “plugged into” the base Governance Framework (GF). It conforms to the ToIP Governance Metamodel §6.12 extension model and aligns with PD §6.12 (Extensions).

# 2. Scope
- Targets: extensions to the base GF that require approval (e.g., Academic Credential VC GF, Professional Qualification VC GF).
- This CD applies to extension authors, reviewers, and registry operators, and it requires alignment with other CDs (`CD-03`, `CD-04`, `CD-06`, `CD-07`, `CD-09`).

# 3. Terms and Definitions + RFC 2119/8174
- Authoritative source of terms: `docs/CD-01_glossary.md`. English originals may be included as needed.
- RFC 2119/8174 keywords in uppercase are normative in this document.

# 4. Roles and Responsibilities
- Governing Authority (GA): makes the final approval/rejection decisions for extension GFs, publishes them, and decides on material changes/deactivations.
- Administering Authority (AA): receives and triages applications, coordinates reviews, operates the trust registry, and executes notifications.
- Extension GF Proposer (Proposer): submits extension CDs, impact analyses, and conformance evidence, and undertakes corrective actions.
- Conformity Assessment Body (CAB): performs reviews/evaluations and verifies audit trails as needed (see `CD-03`).
- Trust Registry Operator (TRO): executes and records technical procedures for registration/activation/deactivation.

# 5. Requirements
This chapter defines governance requirements for extension GFs based on ToIP §6.12 and PD §6.12.

## 5.1 Approval Requirements
- [EG-1.1] [MUST] Define approval criteria for extension GFs, including scope, applicable roles, dependent standards, interoperability, legal/regulatory compliance, risk management, and operational capability. (Sources: ToIP Governance Metamodel Specification Companion Guide V1.0 (2021-12-21) §6.12; PD §6.12)
- [EG-1.2] [MUST] Extension proposals MUST include impact analysis (impacts on existing CDs, compatibility/migration policy), conformance evidence, KPIs/quality indicators, release plan, and withdrawal/rollback plans. (Sources: PD §6.12, §6.11)
- [EG-1.3] [MUST] Present alignment with, and a difference table against, relevant external standards (e.g., ISO, OIDF, W3C). (See Appendix B.)
- [EG-1.4] [MUST] Rollback plans MUST include triggers (material defect/breaking change/legal compliance), impact scope, cutover procedures, data/keys/registry operations, communication plans (channels/targets/messages), backout window, and success criteria.

## 5.2 Approval Process
- [EG-2.1] [MUST] Define an application → triage → review → decision → publication process and specify responsible roles, SLAs, and decision criteria. (Sources: PD §6.12, §6.11)
- [EG-2.2] [MUST] The approval decision is made by the Governing Authority and MUST be accompanied by verifiable evidence (signatures/DIDs). (PD §6.11)
- [EG-2.3] [SHOULD] Provide a public review period and a documented comment-resolution procedure.
- [EG-2.4] [MUST] Operate process SLAs as follows: Intake (submission → intake record) = within 3 business days; Triage = within 3 business days from intake; Review = within 14 business days; Decision = within 7 business days from review completion; Publication = within 3 business days from decision; Notification = within 1 business day from publication.
- [EG-2.5] [MUST] Define and publish the RACI for this process (see “RACI and SLAs” below).

### 5.2A RACI and SLAs

| Activity | R (Responsible) | A (Accountable) | C (Consulted) | I (Informed) | SLA |
| --- | --- | --- | --- | --- | --- |
| Proposal Intake (record) | Administering Authority (AA) | AA | Proposer | GA, TRO | within 3 business days |
| Triage (priority/category) | AA | AA | GA, Proposer | CAB | within 3 business days |
| Review (coordination/execution) | AA | GA | CAB, Proposer | TRO | within 14 business days |
| Decision (approve/reject) | GA | GA | AA, CAB | Proposer, TRO | within 7 business days from review completion |
| Publication (public release) | AA | GA | — | all stakeholders | within 3 business days from decision |
| Registry Update | TRO | AA | GA | — | same day as publication |
| Activation/Deactivation | TRO | GA | AA | all stakeholders | same day or next business day |
| Notification | AA | GA | — | all stakeholders | within 1 business day from publication |
| Rollback (triggered) | AA, TRO | GA | CAB | all stakeholders | immediate to within 24h depending on impact |

## 5.3 Registration, Activation, and Deactivation
- [EG-3.1] [MUST] Register approved extension GFs in the trust registry. Fix the minimum registration fields as in Appendix A; at minimum include ID, title, version, status (submitted/approved/active/inactive), effective date, jurisdiction, owner, reference URL/DID URL, and related CDs. (Source: ToIP §6.12)
- [EG-3.2] [MUST] Define procedures, decision criteria, responsible parties, and time/notice requirements for activation/deactivation. (Source: ToIP §6.12)
- [EG-3.3] [MAY] Establish a rapid procedure (safety valve) for emergency deactivation.
- [EG-3.4] [SHOULD] Provide a representative example of a registry entry in Appendix A-1.
- [EG-3.5] [SHOULD] The trust registry SHOULD conform to the ToIP Trust Registry Protocol where implemented. If conformance is not feasible, define minimum requirements for a compatible API and query set.
- [EG-3.6] [MUST] The trust registry MUST answer authorization queries such as “which Issuer is authorized to issue which Credential.”

## 5.4 Notification to the Trust Community
- [EG-4.1] [MUST] For activation/deactivation, define targets and media (official site, mailing lists, registry change feeds, release notes), notification timing, and notify the trust community. (Sources: ToIP §6.12; PD §6.12)
- [EG-4.2] [SHOULD] Publish impact assessments and migration guidance concurrently.
- [EG-4.3] [MUST] Follow the notification SLAs in §9.
- [EG-4.4] [MUST] Notifications MUST be executed in a verifiable and trustworthy manner and archived (e.g., signed RSS/Atom, DID signatures, notification ledger).

## 5.5 Examples of Conformance Evidence
- Approval criteria checklists, review records, and decision records (signatures/DIDs).
- Trust registry entries, public announcements, and release notes.
- Impact analyses, test results (interoperability/security/privacy), and rollback plans.

# 6. Conformity Assessment
- Align with `CD-03 (Trust Assurance and Certification)` and define schemes/assurance levels/evidence requirements as needed.

# 7. Review and Change Management
- Follow PD §6.11 (Change Management). Maintain change history in an internal ledger (do not include prose change logs in deliverables). Conduct public review and notifications for material changes to extension GFs.

# 8. References and Cross-References
- Cross-references: PD §6.11/§6.12; `CD-03` (TAF), `CD-04` (Governance Requirements), `CD-06` (Technical Requirements), `CD-07` (Information Trust Requirements), `CD-09` (Legal Agreements).

# 9. Notification Channels and SLAs
- Notification channels (examples): official site, mailing lists, trust registry change feeds, RSS/Atom, release notes.
- Notification SLAs:
  - Activation: publish within 3 business days of approval; notify within 1 business day of publication
  - Deactivation: notify within 24 hours of decision; immediate in emergencies
  - Advance notice (material changes): at least 30 days in advance
  - Advance notice (non-material/non-breaking planned changes): at least 7 days in advance
  - Co-publish impact assessment and migration guidance: REQUIRED

# Appendix A. Trust Registry Registration Fields (Minimum Template)
The following is a recommended minimum template for registering extension GFs in the trust registry.

| Field | Description |
| --- | --- |
| Extension ID | Unique ID (e.g., EG-YYYY-NNN) |
| Title | Name of the extension GF/CD |
| Version | Version (SemVer recommended) |
| Status | Submitted / Approved / Active / Inactive |
| Effective Date | Effective date |
| Jurisdiction | Jurisdiction (e.g., JP) |
| Owner/Contact | Responsible organization and contact |
| DID/DID URL | Identifier |
| Related CDs | CDs impacted/referenced (e.g., `CD-03`/`CD-04`/`CD-06`/`CD-07`/`CD-09`) |
| Approval Record | Reference to decision record (signatures/DIDs) |
| Publication URL | Public link (e.g., release notes) |
| Change Log Ref | Reference to internal change ledger |

## Appendix A-1. Example Registry Entry

| Field | Example |
| --- | --- |
| Extension ID | EG-2025-001 |
| Title | Academic Credential VC GF |
| Version | 1.0.0 |
| Status | Active |
| Effective Date | 2025-11-01 |
| Jurisdiction | JP |
| Owner/Contact | Example Foundation, gov@example.org |
| DID/DID URL | did:example:gf-eg-2025-001?versionId=1 |
| Related CDs | `CD-03`, `CD-04`, `CD-06` |
| Approval Record | did:example:decision:0xabc#sig-2025-10-01 |
| Publication URL | https://example.org/gf/eg-2025-001/1.0.0 |
| Change Log Ref | internal ledger reference |

## Appendix B. Standards Alignment and Difference Table

Provide alignment and differences against external standards per [EG-1.3].

| Standard | Version/Date | Section | Alignment | Difference | Impact/Risk | Mitigation/Notes |
| --- | --- | --- | --- | --- | --- | --- |
| W3C VC Data Model | 2.0 (2023-08-28) | §x.y | Full/Partial/None | Summary of differences | Impact on systems/interoperability | Compensations/migration |
| OIDF FAPI | 1.0 | §x.y |  |  |  |  |
| ISO/IEC 27001 | 2022 | Annex A |  |  |  |  |



