
# 1. Purpose
This Controlled Document systematizes governance requirements (MUST/SHOULD, etc.) for the ecosystem and specifies minimum standards and conformance evidence for roles, processes, and artifacts.

# 2. Scope
This CD applies to the Governing Authority, the Administering Authority, operators/technology providers, Issuers, Verifiers, Holders, and audit/certification bodies. It equally applies to service providers (contractors/subcontractors) that are engaged to perform duties of each role; such obligations MUST flow down via contracts (see `CD-09`) and be subject to oversight (monitoring/audit). Covered topics include decision-making, grievance and dispute handling, change management, document management, transparency, and accountability.

# 3. Terms and Definitions + RFC 2119 (optional)
- Authoritative source: `docs/CD-01_glossary.md` (glossary). English originals are provided where applicable.
- Normative keywords follow RFC 2119/8174.

# 4. Roles and Responsibilities
Primary roles and their responsibilities:
- Governing Authority: Approves the issuance and revision of this CD; establishes dispute resolution policies; oversees transparency reporting.
- Administering Authority: Operates change management processes; publishes reports; facilitates community participation; manages document versioning.
- Issuers and Verifiers: Implement the governance requirements in this CD; cooperate with grievance handling and audits; maintain conformance evidence.
- Holders: MUST have access to procedures for filing grievances and exercising rights.
- Audit/Certification (when applicable): Assess conformity of governance processes.
- Service Provider: Performs role duties under contract; MUST meet governance requirements (e.g., transparency, change management, record retention, grievance handling) and accept oversight and audit (flow-down via `CD-09`, aligned with `CD-03`).

# 5. Requirements

## 5.1 Organizational Governance (Structure, Representation, Accountability)
- [GR-5.1.1] [MUST] Document and publicly disclose roles, authorities, and delegations for the Governing Authority and the Administering Authority (Sources: Yoma §2; ToIP Metamodel).
- [GR-5.1.2] [SHOULD] Design councils/committees that ensure stakeholder representation (e.g., youth council) (Source: Yoma §2.2).
- [GR-5.1.3] [MUST] Ensure openness and transparency as a rule, and publish annual reports, plans, and budgets (Source: Yoma §3.2).
- [GR-5.1.4] [SHOULD] Reflect separation of powers (policy-making/execution/adjudication) in the design (Source: Yoma §3.3).
- [GR-5.1.5] [MUST] Provide adequate resources to governance actors (training, guidance, reasonable accommodations); consider compensation as needed (Source: Yoma §2.3).
- [GR-5.1.6] [MUST] Establish and operate a conflict-of-interest policy (disclosure, avoidance, recusal, recordkeeping).
- [GR-5.1.7] [MUST] Establish a code of conduct and an anti-harassment policy, and define actions upon violations.
- [GR-5.1.8] [SHOULD] Codify procedures for major decisions (quorum, voting methods, open/secret ballot, voting thresholds).
- [GR-5.1.9] [SHOULD] Establish a stakeholder engagement policy (calls for comment, regular dialogues, response policy).
- [GR-5.1.10] [SHOULD] Publish committee/subcommittee charters (purpose, authority, composition, terms).
- [GR-5.1.11] [MUST] Where parties delegate duties to Service Providers, contracts (see `CD-09`) MUST flow down this CD’s governance requirements (transparency, change management, grievance SLAs, record retention, etc.), and oversight (monitoring/audit/corrective actions) MUST be performed.

## 5.2 Document Management and Identifiers (Addressability)
- [GR-5.2.1] [MUST] Each policy/requirement MUST have a human-readable, addressable, unique identifier (Source: ToIP Governance Metamodel Specification Companion Guide V1.0 (2021-12-21) §5.1).
- [GR-5.2.2] [SHOULD] Provide unique numbers and titles to headings to improve referencability (Source: same).
- [GR-5.2.3] [MUST] Maintain a schedule (catalog) of all Controlled Documents under management and uniquely identify each version with a DID/DID URL, etc. Provide links and summaries where possible (Source: §6.13).
- [GR-5.2.4] [MUST] Treat the PD `controlled-documents` as the authoritative master for the document schedule; cross-reference it from each CD’s references section.
- [GR-5.2.5] [MUST] Each CD MUST indicate a DID URL in front matter or body for version identification (e.g., `did:example:...?...&relativeRef=/cd/<id>/<file>`) and update it upon revision (aligned with PD §6.11).

## 5.3 Change Management (Revisions)
- [GR-5.3.1] [MUST] Define processes for drafting/review/approval of revisions/edits and clarify version identification (with DID URLs) (Source: §6.11).
- [GR-5.3.2] [SHOULD NOT] Do not include other governance policies in the Primary Document’s “Revisions” section (manage such policies in separate Controlled Documents) (Source: §6.11).
- [GR-5.3.3] [SHOULD] Define procedures for intake, evaluation, communication, implementation, and release of change requests and define an intake SLA (e.g., within 7 days) (Source: Yoma §4.2).

## 5.4 Transparency and Publication (Accountability)
- [GR-5.4.1] [MUST] Publish annual reports (activities, finances, decisions, plans, budgets) (Source: Yoma §3.2).
- [GR-5.4.2] [SHOULD] Provide translations into primary languages and accessibility accommodations (Source: Yoma §3.2).
- [GR-5.4.3] [SHOULD] Publish meeting materials/minutes/decision notices/change logs to the extent possible (excluding personal or confidential information).
- [GR-5.4.4] [SHOULD] Clarify budgeting, execution, and audit processes and operate financial controls.
- [GR-5.4.5] [SHOULD] Define a minimum set of transparency indicators and reporting frequency (at least annually, quarterly where relevant), e.g., issuance/verification volumes, SLA adherence, number of grievances and SLO attainment, number of major changes/days to resolution, status of annual reviews.

## 5.5 Grievance and Dispute Resolution
- [GR-5.5.1] [MUST] Define and publish grievance channels; intake SLA (within 3 business days); first-response SLA (within 14 days); adjudication SLA (within 30 days); appeal intake SLA (within 7 days); review procedures; and mechanisms for appeals/independent review (aligned with CD-09/TAF).
- [GR-5.5.2] [SHOULD] Provide public hearings/explanations to ensure community accountability (Source: Yoma §3.7).
  - Note: For conformity assessment and sanctions/corrective measures design, see `CD-03 Trust Assurance and Certification`.
- [GR-5.5.3] [MAY] Stricter SLA thresholds than above MAY be established.

## 5.6 Ethics, AI, and Automation Governance (where applicable)
- [GR-5.6.1] [MAY] AI MAY be used for policy enforcement and decision-making.
- [GR-5.6.2] [MUST] Explain the logic and impact of automated decisions/enforcement and present them in a user-understandable UI (Source: Yoma §3.4).
- [GR-5.6.3] [SHOULD] Establish a separate governance policy aligned with relevant guidance (e.g., UNICEF AI Policy Guidance for Children) and add it as a Controlled Document (Source: Yoma §3.4).

## 5.7 Alignment with Security and Privacy
- [GR-5.7.1] [MUST] Integrate into governance processes the operational controls necessary to meet the security and privacy requirements defined in `CD-07` (Information Trust Requirements) and `CD-06` (Technical Requirements).
- [GR-5.7.2] [SHOULD] Recommend third-party audits/certifications (e.g., ISO/IEC 27001, SOC 2) where applicable.

## 5.8 Examples of Conformance Evidence
- Governance charters, delegation policies, minutes, public reports, stakeholder engagement records.
- Change management procedures, release notes, version identifiers (DID URLs), change request ledgers.
- Grievance/dispute handling procedures, counts and processing SLAs, decisions/appeal records.
- Document schedule (Controlled Documents catalog), links/summaries of each version.
- Conflict-of-interest disclosure ledgers, records of code-of-conduct violations and responses, training records, records of reasonable accommodations.
- Budgets/financial reports, independent audit reports, election/voting records (where applicable).

## 5.9 Sustainability and Interoperability
- [GR-5.9.1] [MUST] Define a long-term sustainable business model and consider environmental and social impacts (Source: Yoma §3.8).
- [GR-5.9.2] [MUST] Provide outputs under open-source/Creative Commons or royalty/license-free terms where possible and ensure interoperability (Source: Yoma §3.9).

## 5.10 Governance Records Retention
- [GR-5.10.1] [MUST] Define classification, retention periods, protection, and disposal procedures for governance-related records (minutes, decisions, election records, grievance records, change histories) and align with logging/audit requirements in `CD-07`.
- [GR-5.10.2] [SHOULD] Define criteria for public vs. non-public records and record the rationale and duration when exceptions are applied.

## 5.11 Standards for Democratic Procedures (where applicable)
- [GR-5.11.1] [SHOULD] Design elections/voting and similar democratic processes to align with international election standards (e.g., Venice Commission 2007 standards) (Source: Yoma §3.5).

## 5A. Role-based View
This section reorganizes §5 requirements by role (General/Issuer/Verifier/Holder). Normativity and numbering follow §5.x.

### 5A.1 General (All Roles)
- Transparency ([GR-5.4.1]–[GR-5.4.5]); Change Management ([GR-5.3.1]–[GR-5.3.3]); Records Retention ([GR-5.10.1]–[GR-5.10.2]).

### 5A.2 Issuer
- Organizational governance ([GR-5.1.x]); Cooperation with grievance handling ([GR-5.5.x]); Integration of security/privacy controls ([GR-5.7.x]).

### 5A.3 Verifier
- Transparency and presentation of records ([GR-5.4.x], [GR-5.10.x]); Grievance handling ([GR-5.5.x]).

### 5A.4 Holder
- Accessibility and accountability ([GR-5.4.2], [GR-5.6.2]); Access to grievance procedures ([GR-5.5.1]).

### 5A.5 Service Provider
- Compliance with contract flow-down and acceptance of oversight ([GR-5.1.11], [GR-5.3.x], [GR-5.4.x], [GR-5.10.x]).

# 6. Risks and Controls (Mapping)
Map this CD’s requirements to risk categories managed in `CD-02` (Risk Assessment & Mitigation). Examples:
- Opaque governance/conflicts of interest → Transparency requirements, public reporting, independent review/appeals.
- Document version drift/reference inconsistency → Version identification via DID URL, document schedules, change management.
- Unhandled grievances/prolonged disputes → Grievance SLAs, dispute procedures, records/publication.

# 7. Audit and Conformity Assessment
Example assessment methods: document review; process audits; sample traceability (change request → version → publication); community transparency checks.

# 8. Review and Change Management
Follow PD §6.11 (Change Management). Maintain change history in internal ledgers (do not include the history text in deliverables). Operate public review procedures (call for comments/period/response log) for major revisions.

Cross-References:
- PD §9 (Principles): transparency, representation, minimal disclosure, assurance.
- PD §10 (General Requirements): code of conduct, auditability, incident notification, SLA references.
- PD §11 (Change Management): version management, publication, notifications, maintenance of cross-references.
- PD §13 (Document Catalog): Controlled Documents list and identifier management.
- `CD-03` (TAF): grievances/sanctions/corrective actions; alignment for conformity assessment and mark operations.
- `CD-06/07` (Technical/Information Trust): security/privacy controls that governance processes MUST incorporate.
- `CD-09` (Legal): contracts, consent, cross-border transfer, outsourcing/sub-outsourcing clauses.

# 9. References
- ToIP Governance Metamodel Specification Companion Guide V1.0 (2021-12-21)
- vLEI Governance Requirements v3.0 (2022-12-16)
- Yoma Governance Requirements (Interim GF v1, 2022-03)

# 10. Questions for Legal Review
1. Are authorities, responsibilities, and delegations for governing/administering bodies clear? Is stakeholder representation ensured? (5.1)
2. Are the document schedule and version identification (DID/DID URL) appropriately designed and operated? (5.2, 5.3)
3. Are SLAs for change intake, notifications, and public review appropriately designed? (5.3, 8)
4. Are grievance/dispute procedures, appeals, independence, and publication policies sufficient? Do they avoid infringing privacy or confidentiality of communications? (5.5)
5. Are transparency provisions (finances/decisions/plans), frequencies, and exceptions defined appropriately? (5.4)
6. Are explanations and standards for AI and automation governance sufficient? (5.6)
7. Are cross-references (CD-02/03/06/07/09, PD §6.11) consistent?

# 11. Annex (optional)

## 11.1 Example Matrix: Achieving Governance via VCs

| Requirement ID | Summary | Easier with VC/DID | Additional Procedures/Contracts/UI |
|---|---|---|---|
| 5.2 - Identifiers | Unique identification of documents/requirements | Versioning via DID/DID URL | Document schedule; publication process |
| 5.3 - Change Mgmt | Revision process and publication | Signed releases/histories | Review SLAs/response logs; public calls for comment |
| 5.5 - Grievance | Records of filing/adjudication | Signed decisions/evidence | Appeals/independence design; publication criteria |
| 5.4 - Transparency | Annual reporting/publication | Public VCs/signed reports | Translation/accessibility; public summaries |


