## 1 Introduction
This Primary Document (hereafter, PD) is the normative governance document that uniformly defines the governance requirements for the employment-history Verifiable Credential (VC) ecosystem led by Infinect, Inc. (hereafter, “Infinect”). The PD provides meta-level context, roles, and minimum requirements for all Controlled Documents (CDs) and related policies, and ensures alignment with the ToIP Governance Metamodel and the ToIP Trust Assurance Framework (TAF).

This section is Informative and limited to guidance and references.

Intended stakeholders include:
- Issuers, Holders, and Verifiers
- Conformity Assessment Bodies and Trust Registry Operators
- Government agencies, industry partners, and research organizations as readers


## 2 Terminology and Notation
- Formal terminology for the PD and all CDs is delegated to `docs/CD-01_glossary.md` (Glossary CD). If a term not listed in the Glossary is used, the Administering Authority MUST add the term to the Glossary or explicitly cite an external standard (e.g., vLEI, SGF, Yoma).
- The BCP 14 keywords defined by RFC 2119 and RFC 8174 (e.g., MUST, SHALL, SHOULD, MAY) are interpreted normatively in this document only when they appear in ALL CAPS. Lowercase uses are non-normative and explanatory.
- Abbreviations, DIDs, and VC type identifiers specific to this ecosystem SHOULD be registered in the Glossary and referenced succinctly in the PD.

- The requirement ID scheme MUST be used consistently across CDs. Prefixes: RA/TA/GR/BR/TR/ITR/IEA/LA/EG (e.g., RA-x.y, TA-x.y, ...).
- Each requirement MUST include at most one BCP 14 keyword.
- Reference format MUST use relative paths plus heading anchors for internal references, and include edition/date for external standards.
- The PD and each CD SHOULD provide a General view plus role-specific views for Issuer/Holder/Verifier where applicable.

BCP 14 interpretation (original text):
The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in BCP 14 [RFC2119] [RFC8174] when, and only when, they appear in all capitals, as shown here.

Addendum:
- Unless otherwise specified, this PD is normative.
- Terminology management MUST use the ToIP Governance Glossary and SHOULD be complemented by this GF’s Glossary CD as needed.
- Notation and formatting conventions (e.g., heading hierarchy, emphasis, notes, in-text links for first occurrences of terms) SHOULD be unified across the PD and CDs.

## 3 Localization
- The authoritative version of the PD and CDs is Japanese (language code: ja-JP). An English version (en-US) for reference SHOULD be provided by the Administering Authority. English and other translations are Informative.
- Where translation is needed, the Administering Authority MUST record the translation lead, reviewer(s), and approver(s), and MUST obtain approval from the Governing Authority before publication of any translation.
- Translation versions SHOULD include the DID URL or a content hash of the source, and maintain a change log across versions.
- Thresholds that trigger translation updates (e.g., law revisions, terminology updates, risk assessment outcomes) use the triggers defined in Change Management (11).

## 4 Governing Authority
- Legal name: Infinect, Inc. (株式会社Infinect)
- Legal form: Kabushiki Kaisha (Corporation)
- Address: 1307-1 Matsudo, Matsudo-shi, Chiba 271-0092, Japan — Matsudo Building 13F
- Jurisdiction: Japan
- Registration: Registration Number [TBD], Corporate Number [TBD]
- Public contact: [TBD] (MUST)
- Public website: https://infinect-inc.jp/
- Expected DID: [TBD]
- Permanent link for PD: [TBD] (SHOULD)
- Responsible officer: Chief Governance Officer or designated executive

Responsibilities:
1. MUST hold final approval authority for the PD and CDs and provide an electronic signature or DID-based attestation prior to publication.
2. SHOULD act as the external point of contact with government and industry bodies, monitor regulatory changes, and escalate required revisions to Change Management.
3. MUST delegate administration of DID and Trust Registry operations and retain at least annual audit trails.
4. SHOULD issue final determinations on stakeholder compliance matters related to governance.
5. MUST supervise service providers (contractors/subcontractors) and verify flow-down of requirements, audit rights, corrective actions, and related obligations per PD-GR-09.

## 5 Administering Authority
- Name: Infinect Governance Secretariat
- Primary department: Trust Registry & Compliance Operations
- Contact: [TBD] (SHOULD)

Key responsibilities:
1. MUST draft, version, and operate ticket management (e.g., issue tracker) for the PD and CDs.
2. MUST intake, triage, coordinate review, and manage status for change requests.
3. SHOULD monitor and report on KPIs/quality indicators (e.g., SLA conformance, issuer audit completion rate, complaint resolution days).
4. SHOULD conduct and record stakeholder communications (FAQ, public comments, workshops).
5. MUST record contract conditions and deliverables when outsourcing (translation, legal review, etc.) in CD-09 (Legal Agreements) and provide regular reports to the Governing Authority.
6. MUST operate service provider management (requirement flow-down, SLA monitoring, evidence retention, periodic evaluations, end-of-engagement data return/deletion verification).

Separation of roles:
- The Governing Authority SHOULD perform final approval and oversight; the Administering Authority SHOULD conduct day-to-day operations, coordination, and record-keeping.

## 6 Purpose
- Ensure the reliability and interoperability of employment history and skills attestations in Japan and relevant international markets.
- Present unified governance, legal, technical, and operational requirements that ecosystem participants must at minimum satisfy.
- Provide a reference model aligned with ToIP and primary benchmarks (vLEI, Sovrin, Yoma, etc.) to promote domestic adoption and collaboration.
- Define the foundations for risk management, compliance, and assurance processes essential to maintaining trust in the VC ecosystem.

## 7 Scope
In scope:
- VC types: Employment-history VCs (e.g., work history, skills certifications, proof of employment) and related metadata
- Processes: Application, eligibility checks, issuance, holding, presentation, verification, revocation, renewal
- Organizations: Infinect, approved Issuers, Verifiers, Conformity Assessment Bodies, Trust Registry Operators
- Technical basis: W3C Verifiable Credentials Data Model 2.0, OID4VCI/VP, DIDs (e.g., did:web/did:key/did:ion)

Out of scope:
- Credentials unrelated to employment (e.g., academic degrees, medical qualifications)
- Technology profiles specific to individual implementations (e.g., API details, cryptographic parameters)
- Internal operating procedures and HR policies of participants

## 8 Objectives
| ID | Objective | Metric | Target Date | Owner |
| --- | --- | --- | --- | --- |
| PD-OBJ-01 | Publish PD v1.0 with a DID-signed permanent link | DID URL registered; signed PDF/HTML published | 2026-03-31 | Governing Authority |
| PD-OBJ-02 | Complete draft CDs including Glossary CD (CD-01–CD-06) | Drafts issued; review records | 2025-12-31 | Administering Authority |
| PD-OBJ-03 | Document compliance audit procedures for approved Issuers | Add audit procedures to CD-07 (Information Trust Requirements) | 2026-06-30 | Administering Authority |
| PD-OBJ-04 | Define and measure SLA for VC issuance and verification availability | SLA metrics defined; quarterly reports published | 2026-03-31 | Trust Registry Operator |

Note: The above objectives MUST align with the principles in §9.

## 9 Principles
1. Legality and Regulatory Compliance: MUST comply with Japan’s APPI and related laws, and applicable international standards.
2. Transparency and Accountability: SHOULD publish the PD/CDs, major decisions, and change histories, and respond to stakeholder inquiries.
3. Data Minimization and Privacy: MUST include only attributes necessary to achieve purposes in VCs and apply cryptographic privacy protections.
4. Interoperability and Open Standards: SHOULD prioritize implementations based on open standards (W3C, OIDF, ISO, etc.) and avoid vendor lock-in.
5. Continuous Improvement and Assurance: SHOULD conduct ongoing risk assessments, audits, and quality measurements to maintain and improve ecosystem trust levels.

## 10 General Requirements
- PD-GR-01: Participants MUST comply with applicable laws (e.g., APPI, Labor Standards Act, My Number Act) and retain compliance evidence.
- PD-GR-02: Participants MUST register identifiers using DIDs and publish them in the Trust Registry. DID documents MUST include verification keys, service endpoints, and recovery procedures.
- PD-GR-03: Participants SHOULD undergo at least annual governance reviews and report results to the Governing Authority.
- PD-GR-04: Systems used for VC issuance and verification MUST maintain key management, audit logs, and data residency at or above the levels defined in CD-06 (Technical Requirements).
- PD-GR-05: Major incidents (e.g., fraudulent VC issuance, key compromise) MUST be reported to the Administering Authority within 24 hours, with impact assessment and interim countermeasures shared within 72 hours.
- PD-GR-06: Complaints and disputes from stakeholders SHOULD be handled per the process defined in CD-04 (Governance Requirements) with resolution tracked.
- PD-GR-07: A Code of Conduct applicable to this community MUST be established and communicated to all participants for adherence.
- PD-GR-08: Requirements in each CD MUST specify expected evidence forms, evaluation cadence, and responsible roles, aligned with definitions in CD-03.
- PD-GR-09: Contracts with service providers (contractors/subcontractors) MUST specify applicable requirement flow-down, SLAs, audit rights, corrective actions, and end-of-engagement data return/deletion, and compliance MUST be supervised.

## 11 Revisions (Change Management)
Change workflow:
1. Proposal: Change requests MUST specify submitter, purpose, impact scope, priority, and related CDs.
2. Triage: The Administering Authority SHOULD set priority and category within seven business days and determine the review structure.
3. Review: Relevant stakeholders (GA, AA, issuer representatives, etc.) SHOULD review and record the results.
4. Approval: The Governing Authority MUST approve or reject; upon approval, it MUST issue a signature or DID-based verifiable attestation.
5. Publication: The changed document MUST be published at a permanent link, with version, date, and change summary updated.
6. Notification: Affected participants SHOULD be notified; briefings or FAQs SHOULD be provided as needed.

Public review:
- A public review period for GF documents is RECOMMENDED at least once.

Change thresholds:
- Adding or removing normative requirements, altering major processes, or substantially revising policies constitutes a major release (e.g., 1.x).
- Minor changes (e.g., typos, consistency edits) constitute a patch release (e.g., 0.1.1) and MAY be batched monthly or as needed.
- Changes to DIDs or public endpoints are major and MUST be agreed in advance by relevant parties.

Identification policy:
- New versions of the PD and CDs MUST be identified by a DID URL conforming to DID 1.0 versioning syntax.
- The change history (`changelog.md`) MUST be maintained per this section’s requirements with consistent format for version, date, and summary.

Revision history (Informative):
| Version | Date | Author | Summary |
| --- | --- | --- | --- |
| 0.1 | 2025-09-16 | Administering Authority | Phase 2 draft (initial creation) |

## 12 Extensions
- When new use cases or roles are added to the ecosystem, extension CDs MUST be developed consistent with this PD’s principles and requirements.
- Approval requirements for extension GFs MUST be defined.
- The approval process for extension GFs (review bodies, procedures, decision criteria) MUST be defined.
- Procedures for registration, activation, and deactivation of approved extension GFs MUST be defined.
- Notification methods (audience, medium, timing) for activation/deactivation of extension GFs MUST be defined and communicated to the trust community.
- Extension CDs SHOULD include scope, additional requirements, impact analysis to existing CDs, and a release plan.
- When incorporating external standards (e.g., ISO 18013-5, Kantara IAF), referenced portions SHOULD be made explicit and differences recorded in comparison tables.
- Approval and publication of extension CDs MUST follow the change workflow in §11.

## 13 Schedule of Controlled Documents
| ID | Title | Current (Location) | DID URL | Owner | Update Cadence | Status |
| --- | --- | --- | --- | --- | --- | --- |
| CD-01 | Glossary | docs/CD-01_glossary.md | [TBD] | Administering Authority | Quarterly | Draft |
| CD-02 | Risk Assessment & Mitigation | docs/cd/CD-02-Risk-Assessment-and-Mitigation/CD-02-Risk-Assessment-and-Mitigation.md | [TBD] | Risk Management Lead | Semiannual | Draft |
| CD-03 | Trust Assurance and Certification | docs/cd/CD-03-Trust-Assurance-and-Certification/CD-03-Trust-Assurance-and-Certification.md | [TBD] | Conformity Assessment Body | Annual | Draft |
| CD-04 | Governance Requirements | docs/cd/CD-04-Governance-Requirements/CD-04-Governance-Requirements.md | [TBD] | Governing Authority | Semiannual | Draft |
| CD-05 | Business Requirements | docs/cd/CD-05-Business-Requirements/CD-05-Business-Requirements.md | [TBD] | Administering Authority | Semiannual | Draft |
| CD-06 | Technical Requirements | docs/cd/CD-06-Technical-Requirements/CD-06-Technical-Requirements.md | [TBD] | Technical Architecture Lead | Quarterly | Draft |
| CD-07 | Information Trust Requirements | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md | [TBD] | Security & Privacy Lead | Semiannual | Draft |
| CD-08 | Inclusion, Equitability, and Accessibility Requirements | docs/cd/CD-08-Inclusion-Equitability-and-Accessibility/CD-08-Inclusion-Equitability-and-Accessibility.md | [TBD] | Administering Authority | Annual | Draft |
| CD-09 | Legal Agreements | docs/cd/CD-09-Legal-Agreements/CD-09-Legal-Agreements.md | [TBD] | Legal Counsel | Annual | Draft |
| CD-10 | Extension Guide | docs/cd/CD-10-Extension-Guide/CD-10-Extension-Guide.md | [TBD] | Administering Authority | Annual | Draft |

Note: DID URLs will be registered collectively upon PD v1.0 publication, and the Governing Authority will manage permanent links for each CD. For a detailed catalog and extension policy, see `docs/primary/controlled-documents-en.md`.


