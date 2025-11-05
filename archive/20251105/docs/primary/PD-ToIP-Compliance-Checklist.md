---
title: ToIP Metamodel Compliance Checklist for Primary Document (Sections 6.1–6.13)
date: 2025-09-20
status: working
source: docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md
---

## Scope
To be used to verify completeness and conformance of `docs/primary/Primary-Document.md` against the ToIP Governance Metamodel (sections 6.1–6.13), plus cross-cutting DID/versioning and key controlled document requirements.

Legend: [ ] unchecked, [x] done. Each item is annotated with MUST/SHOULD/MAY.

Draft stage policy: For draft (pre-v1.0), it is acceptable to mark identifiers and external links as "TBD" using sub-items with the explicit checkbox format `- [ TBD ]`. Specifically, PD/CD DIDs, DID URLs, LEI, and translation/web links MAY be marked as TBD, but MUST be finalized by PD v1.0.

## Global and Cross-Cutting
- [x] MUST: A Primary Document exists for the GF.
- [x] MUST: Include the RFC 2119/8174 interpretation paragraph in the primary document (BCP 14 text).
- [ TBD ] MUST: Primary Document is identified with a DID.
- [ TBD ] MUST: Each Controlled Document is identified with its own DID or a DID URL based on the Primary Document DID.
- [ TBD ] MUST: Each version of the Primary Document and each Controlled Document is identified with a DID URL per DID 1.0 versioning syntax.

## 6.1 Introduction
- [x] MUST NOT: Contain RFC 2119 keywords or any normative policy statements.
- [x] SHOULD: Be short (ideally a few paragraphs; not more than one page).
- [x] SHOULD: Reference explanatory materials (GF/authority website or microsite; relevant white papers).
- [x] SHOULD: Reference ToIP Foundation, the ToIP stack, and the specific governance template version (if any).
- [ ] MAY: Include an Acknowledgements section.

## 6.2 Terminology and Notation
- [x] MUST: Explicitly specify use of the ToIP Governance Glossary.
- [x] MUST: Reference a Glossary Controlled Document (if present) for all other terms.
- [ ] MAY: State that CD-specific terms are defined within the respective Controlled Document.
- [x] MUST: Specify that RFC 2119/8174 keywords used normatively are CAPITALIZED.
- [x] SHOULD: Specify other formatting/layout/notation conventions used in PD/CDs.
- [x] MUST: Include the BCP 14 paragraph text interpreting RFC 2119/8174 keywords (can be placed here or globally in PD front-matter/introduction area).

## 6.3 Localization
- [x] MUST: Specify official language(s) for the GF.
- [x] SHOULD: Use IETF BCP 47 language tags for each official language.
- [ TBD ] SHOULD: Specify and link to all official translations of the GF.
- [x] SHOULD: Specify policies/rules governing translation production and maintenance.

## 6.4 Governing Authority
- [x] MUST: Provide legal entity identification and all necessary contact information for the Governing Authority.
- [ TBD ] SHOULD: Use a Legal Entity Identifier (LEI) where applicable.
- [x] SHOULD: Provide official publication information for the GF (e.g., website/microsite, separate HTML/PDFs for PD and CDs, downloadable zip of PDFs, display/use of trust mark if applicable).

## 6.5 Administering Authority
- [ ] CONDITIONAL (if separate from GA): Provide the same legal identification and contact information as for GA.
- [x] MUST: Clearly state duties of the Administering Authority and the operational policies it must follow.
- [x] SHOULD: Clearly establish separation of roles between GA and AA.

## 6.6 Purpose
- [x] SHOULD: Provide a concise purpose statement (ideally one sentence; at most one paragraph) explaining why the GF was created.

## 6.7 Scope
- [x] SHOULD: Define what is in scope, considering roles, processes, artifacts, and trust decisions supported.
- [x] SHOULD: Explicitly state what is out of scope (helps clarify boundaries and future revisions).

## 6.8 Objectives
- [x] SHOULD: Express objectives using the SMART framework (Specific, Measurable, Achievable, Relevant, Time-Bound) with owner(s) and target dates.
- [x] MUST: Ensure objectives are consistent with the Principles (6.9).

## 6.9 Principles
- [x] MUST NOT: Use capitalized RFC 2119/8174 keywords; principles are not normative requirements. If such keywords appear, they MUST be lowercase.
- [x] SHOULD: Keep principles short, timeless, and non-overlapping; reuse existing recognized principles where possible; test principles by deriving supporting and counterexample policies.

## 6.10 General Requirements
- [x] SHOULD: Reserve this section for policies that apply generally to the entire GF and do not naturally belong in a specific Controlled Document.
- [x] MUST: Include responsible use policies that apply generally to infrastructure governed by the GF.
- [x] MUST: Include regulatory compliance policies not specified within particular Controlled Documents.
- [x] MUST (if applicable and not included under Legal Agreements): Include a Code of Conduct applying to trust community members.

## 6.11 Revisions (Change Management)
- [x] SHOULD: Include policies governing how revisions/amendments are developed, reviewed, approved, and published.
- [x] MUST: Specify how all new versions will be identified with a DID URL.
- [x] RECOMMENDED: Hold at least one public review period for any GF made publicly available.
- [x] SHOULD NOT: Contain other GA policies unrelated to revisions (place those under 6.10 or appropriate CDs).

## 6.12 Extensions
- [x] CONDITIONAL (if base GF accepts extension GFs requiring explicit approval):
  - [x] MUST: Define requirements an extension GF must meet for approval.
  - [x] MUST: Define the approval process for extension GFs.
  - [x] MUST: Define how to register, activate, and deactivate an approved extension GF.
  - [x] MUST: Define how the trust community will be notified of activation/deactivation of an extension GF.

## 6.13 Schedule of Controlled Documents
- [x] MUST: Include authoritative references to all Controlled Documents in the GF.
- [ TBD ] MUST: Identify the exact version of each CD with a unique, permanent DID or DID URL.
- [ TBD ] SHOULD: Include a web link to each CD (for the web version of the GF).
- [x] SHOULD: Include a brief description of the purpose and scope of each CD.

## Controlled Documents Cross-Checks (for 6.13 and CD drafting)
- [ TBD ] SHOULD: A Glossary CD exists as a separate controlled document, or equivalent authoritative glossary is provided.
  - [ TBD ] SHOULD: Include ToIP core terms, ToIP governance terms, and GF-specific terms (combined into one glossary if tooling permits).
  - [ TBD ] SHOULD: Consider CTWG terms wiki tooling for glossary generation and maintenance.
- [ TBD ] STRONGLY RECOMMENDED: A Risk Assessment CD exists and follows ToIP Risk Assessment Worksheet Template and Companion Guide.
  - [ TBD ] SHOULD: Identify methodology (e.g., ISO 27005-compatible), scope, threats, and mitigations.
  - [ TBD ] SHOULD: Specify update cadence and ownership.
- [ TBD ] RECOMMENDED: A Trust Assurance and Certification CD exists defining TAF, assurance levels, evidence, and (if applicable) certification program and trust mark policies.
- [ TBD ] RECOMMENDED: A Technical Requirements CD exists where GF-specific technical requirements are needed.
  - [ TBD ] SHOULD: Specify trust anchors/registry DIDs, DID document requirements, endpoints, onboarding, agent/wallet requirements, schemas, UI/UX constraints, testing.
  - [ TBD ] STRONGLY RECOMMENDED: Ensure all technical terms are defined in the GF glossary.
- [ TBD ] RECOMMENDED: An Information Trust Requirements CD exists (security, availability, integrity, confidentiality, privacy).
  - [ TBD ] RECOMMENDED: Reuse standards/best practices; follow inheritance hierarchy (ToIP → regulatory/industry → GF policies → GF rules → member policies → member rules).
- [ TBD ] REQUIRED: An Inclusion, Equitability, and Accessibility Requirements CD exists.
  - [ TBD ] RECOMMENDED: Reference recognized best practices; consider Principles of SSI; consult relevant professionals.
- [ TBD ] Legal Agreements (if any are specified by the GF):
  - [ TBD ] MUST: Include legal agreements as Controlled Documents.
  - [ TBD ] SHOULD: Reference the GF Glossary for all terms not defined internally in the agreement.
  - [ TBD ] MUST: Clearly state the governed parties to whom the agreements apply.
  - [ TBD ] MUST: Define or reference accountability and enforcement mechanisms.
  - [ TBD ] SHOULD: Cross-reference other relevant requirements elsewhere in the GF.

## Notes
- Items marked CONDITIONAL apply only if the stated condition is true for the GF.
- Where this checklist says MUST/SHOULD/MAY, it mirrors the ToIP Companion Guide and Metamodel intent. Use this list to drive edits to `docs/primary/Primary-Document.md` and corresponding CDs.


