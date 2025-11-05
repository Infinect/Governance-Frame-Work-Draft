# 1. Purpose
This Controlled Document defines policies and procedures to systematically identify, analyze, evaluate, and treat key risks in the ecosystem so that residual risk is reduced to an acceptable level.

# 2. Scope
This document defines the target areas, governed roles, processes, and artifacts for risk assessment.
## 2.1 Governed Roles
- Governing Authority
- Issuer
- Verifier
- Holder
- Assurance/Audit Body (TAF)

## 2.2 Other Stakeholders
- Relying Parties, service providers, development vendors, regulators

## 2.3 Governed Processes
- Risk identification → analysis → evaluation → treatment → monitoring → review (annually or upon change)

## 2.4 Artifacts
- Risk register, assessment scales, acceptance criteria, risk matrix, corrective action plans, review records

# 3. Terms and Definitions
- The authoritative source for terms is `docs/CD-01_glossary.md`. English terms are used throughout.
## 3.1 Normative Keywords
The keywords MUST, MUST NOT, SHOULD, SHOULD NOT, and MAY are to be interpreted as described in RFC 2119 and RFC 8174.

## 3.2 Requirement Identifier Scheme (RA-x.y)
Normative requirements in this CD are assigned identifiers as follows.
- Format: `RA-<section>.<subsection>.<index>` (e.g., `RA-5.1.1`)
- If there is no subsection, use `RA-<section>.<index>` (e.g., `RA-7.1`)
- As a rule, express one requirement per normative keyword (RFC 2119/8174). Place the ID in brackets immediately before the normative sentence (e.g., `[RA-5.1.1] [MUST] ...`).

# 4. Roles and Responsibilities
- Governing Authority: Set risk policy and acceptance criteria, approve reviews, arbitrate corrective plans
- Issuer: Identify and treat risks related to issuance operations, update the register
- Verifier: Manage risks in verification processes, maintain evidence, report incidents
- Holder: Manage wallet/keys and implement privacy safeguards
- Assurance/Audit Body (TAF): Plan, conduct, and report conformity assessments; recommend improvements

# 5. Framework and Method
- Reference standards (e.g., ISO 31000, NIST SP 800-30)
- Risk criteria (acceptance criteria, impact/likelihood scales, evaluation matrix)
- Process (identify → analyze → evaluate → treat → monitor)

## 5.1 Normative Requirements
- [RA-5.1.1] [MUST] Assess the sensitivity of data flows and storage across the entire network as part of the evaluation (Privacy by Design / Data Protection by Default). (Source: ToIP Risk Assessment Companion Guide V1.0 (2021-08-24) §2.x)
- [RA-5.1.2] [SHOULD] Solicit perspectives from a broad set of stakeholders on potential risks. (Source: ToIP Risk Assessment Companion Guide V1.0 (2021-08-24) §2.x)
- [RA-5.1.3] [SHOULD] Analyze candidate risks by likelihood and impact and determine treatment priority. (Source: ToIP Risk Assessment Companion Guide V1.0 (2021-08-24) §2.3)
- [RA-5.1.4] [MUST] Evaluate the reasonableness of residual risk in light of the cost and effort of additional treatments. (Source: ToIP Risk Assessment Companion Guide V1.0 (2021-08-24) §2.x)

## 5.2 Assessment Scales
- Impact (Severity): Negligible / Minor / Moderate / Major / Critical (1–5)
- Likelihood: Highly Unlikely / Unlikely / Possible / Likely / Highly Likely (1–5)
- Compute overall Impact by combining severity and likelihood, and categorize as Low, Low-Medium, Medium, Medium-High, or High (reference: Yoma Risk Assessment Rules (Interim GF v1, 2022-03) §3.1; vLEI Risk Assessment v3.0 (2023-12-15)).
- Document the rationale for adopted scales and thresholds in §9 (References).

## 5.3 DPIA Triggers & Review SLA
- [RA-5.3.1] [MUST] Conduct a DPIA (or equivalent privacy impact assessment) before the following:
  - New high-risk processing (e.g., large-scale profiling; new handling of sensitive attributes)
  - Cross-border transfers of personal data (new or changed)
  - Introducing or expanding processing targeting children (minors)
- [RA-5.3.2] [MUST] When a change meeting the above triggers is approved, update the risk register and control mappings (§6) within 30 days, and set responsible roles and review frequency.
- [RA-5.3.3] [MUST] Conduct at least one annual review, and review items with High or Medium-High impact quarterly.

# 6. Risk Register and Controls Mapping
- Major risks, causes, impacts, existing controls, treatment policy, residual risk
- Cross-reference mappings to requirements (CD-04/05/06/07/08/09)

Template (minimum extended structure):

| Risk ID | Risk Description | ToIP Layer | Trust Area | Severity | Likelihood | Impact | Owner | Review Frequency | Responsible Role | Evidence Link | Controls Links (CD-03/06/07) | Risk Treatment | Treatment Action | Residual Risk | Last Reviewed | Next Review |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-LE-001 | Use of valid credentials by an impostor | Credential | Security | 4 | 3 | Medium-High | Security Lead | Quarterly | Issuer | link://evidence/r-le-001 | CD-03 §5, CD-06 §7, CD-07 §4 | Mitigation | Wallet protection; key rotation | Low | 2025-09-15 | 2025-12-15 |
| R-UT-002 | Undetected software bug | Utility | Security | 5 | 3 | Medium-High | Engineering Lead | Quarterly | Verifier | link://evidence/r-ut-002 | CD-03 §6, CD-06 §5 | Mitigation | Security review; external audit | Low | 2025-09-10 | 2025-12-10 |

Cross-references (examples):
- CD-03 Trust Assurance and Certification (alignment of conformity assessment and evidence)
- CD-04 Governance Requirements (complaints, dispute resolution, policy)
- CD-06 Technical Requirements (implementation requirements and tests)
- CD-07 Information Trust Requirements (security/privacy controls)

# 7. Conformity Assessment
Define scope, methods, frequency, responsible parties, and evidence requirements. Align with ToIP TAF where applicable.

Minimum acceptance criteria:
- [RA-7.1] [MUST] The risk register (per §6) is kept current and records identifiers, scores, treatments, residual risk, responsible roles, and review frequency.
- [RA-7.2] [MUST] Assessment scales (§5.2) and acceptance criteria are documented, and residual risks rated High or Medium-High are reviewed at least quarterly.
- [RA-7.3] [MUST] Upon a major change (DPIA trigger in §5.3), update the register and treatments within 30 days.
- [SHOULD] Risks and treatments are bidirectionally cross-referenced to controls in CD-03/06/07.
- [SHOULD] Audit trails (meeting minutes, approval logs, test results, corrective plans) are maintained.

# 8. Review and Change Management
Version control, revision triggers, and roles.

# 9. References
Document detailed sources and the rationale for scales here.
- ToIP Risk Assessment Companion Guide V1.0 (2021-08-24)
- ToIP Governance Metamodel Specification Companion Guide V1.0 (2021-12-21)
- vLEI Risk Assessment v3.0 (2023-12-15)
- Yoma Risk Assessment Rules (Interim GF v1, 2022-03)

# Appendix
- Risk assessment matrix, sample register, checklist


