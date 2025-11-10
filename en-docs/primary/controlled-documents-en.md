## Purpose
This document serves as the detailed inventory for PD §13 “Schedule of Controlled Documents”, centrally managing for each Controlled Document (CD) its purpose/boundary, owner, update cadence, status, source template/current storage, and key points for extension/change management.

## Inventory (Authoritative List)
The following catalog conforms to PD §13. DID/DID URL entries will be finalized by PD v1.0 (TBD permitted until then).

| ID | Title | DID/DID URL | Owner | Update Cadence | Status | Summary/Scope | Source/Template |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CD-01 | Glossary | [TBD] | Administering Authority | Quarterly | Draft | Definitions and harmonization of terms; integration of ToIP Core/Governance/GF-specific terminology | docs/CD-01_glossary.md |
| CD-02 | Risk Assessment & Mitigation | [TBD] | Risk Management Lead | Semiannual | Planned | Risk identification, analysis, and mitigation; update cycle and responsibilities | plan/phase1/benchmarks.md |
| CD-03 | Trust Assurance and Certification | [TBD] | Conformity Assessment Body | Annual | Planned | Assurance/certification framework, assurance levels, evidence, and (if applicable) certification/trust marks | docs/guideline/ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V10-2021-10-19_reflow.md |
| CD-04 | Governance Requirements | [TBD] | Governing Authority | Semiannual | Planned | Governance documents (charters/regulations/rules), decision-making bodies, complaints/dispute resolution | docs/templates/CD-04_governance-requirements_template.md |
| CD-05 | Business Requirements | [TBD] | Administering Authority | Semiannual | In Development | Business requirements; value exchange; sustainability; incentive design policies | plan/phase2/action-plan.md |
| CD-06 | Technical Requirements | [TBD] | Technical Architecture Lead | Quarterly | Planned | Technical interoperability requirements (DID, endpoints, schemas, onboarding, testing, etc.) | (template TBD) |
| CD-07 | Information Trust Requirements | [TBD] | Security & Privacy Lead | Semiannual | Planned | Security, availability, integrity, confidentiality, and privacy requirements | (template TBD) |
| CD-08 | Inclusion, Equitability, and Accessibility Requirements | [TBD] | Administering Authority | Annual | Planned | Inclusion, equity, and accessibility requirements | (template TBD) |
| CD-09 | Legal Agreements | [TBD] | Legal Counsel | Annual | Planned | Structure of legal agreements, scope of applicability, enforcement/sanctions, IP/confidentiality/competition-law considerations | (template TBD) |
| CD-10 | Extension Guide | [TBD] | Administering Authority | Annual | Draft | Procedures for creating/approving/registering/notifying extension GFs/CDs | docs/cd/CD-10-Extension-Guide/CD-10-Extension-Guide.md |

Notes:
- Each CD MUST be versioned per PD §11 (Change Management), with each version identified by a DID URL.
- Source/Template points to current drafts or templates and SHOULD be replaced by permanent links upon official release.

## Extension & Change Policy (Extract from PD §11)
Change workflow (summary):
1. Proposal: Change requests MUST specify submitter, purpose, impact scope, priority, and related CDs.
2. Triage: Priority and category SHOULD be assigned within seven business days, and the review structure determined.
3. Review: Stakeholders (GA, AA, issuer representatives, etc.) SHOULD review and record outcomes.
4. Approval: GA MUST approve/reject; upon approval, a signature or DID-based attestation MUST be issued.
5. Publication: Updated document MUST be published at a permanent link; version/date/change summary MUST be updated.
6. Notification: Affected participants SHOULD be notified.

Identification policy:
- New versions of each CD MUST be identified by a DID URL conforming to DID 1.0 versioning syntax.

Extensions:
- Extension GFs and CDs MUST align with the PD’s principles and requirements, and MUST define approval requirements, review procedures, registration/activation/deactivation, and notification methods.

## Governance of This Inventory
- This inventory complements PD §13; the official list is maintained in the PD.
- For the official list, see `docs/primary/Primary-Document-en.md` §13 (cross-reference).
- Propose additions/updates via issues and reflect them after agreement.
- Identifiers such as DID/DID URL, LEI, and translation links MAY remain [TBD] during draft stages and MUST be finalized by PD v1.0.


