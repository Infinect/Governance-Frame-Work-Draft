
# 1. Purpose
Define principles and implementation requirements for Inclusion, Equitability, and Accessibility so that all stakeholders can access services without discrimination and can obtain a user experience based on reasonable accommodation and universal design. These requirements complement governance, legal, and technical requirements in `CD-03`, `CD-04`, `CD-06`, `CD-07`, and `CD-09`, and they sustain durable trust in the ecosystem.

# 2. Scope
- Targets: ecosystem policies/procedures, public Web/app UIs, documents (policies, agreements, notices), support and grievance handling, onboarding, issuance/verification flows.
- Roles in scope: Governing Authority, Issuers, Verifiers, Holders, Technology Providers/Processors, Auditors/Certification Bodies.
- Out of scope: details of purely technical specifications are covered by `CD-06`; details of information protection and security are covered by `CD-07`.

# 3. Terms and Definitions + RFC 2119/8174
- Authoritative source: `docs/CD-01_glossary.md`. English originals may be shown as needed.
- Normative keywords follow RFC 2119/8174. Uppercased keywords in this document MUST be interpreted as normative.

# 4. Roles and Responsibilities
- Governing Authority: establish and revise this CD, set measurement indicators, and supervise the grievance and remedy scheme.
- Issuers/Verifiers: implement and operate requirements in this CD, maintain accessibility conformance, and fulfill grievance handling.
- Holders: provide UX feedback and use grievance/remedy procedures.
- Technology Providers/Processors: design and verify UI, documents, and APIs to meet this CD.
- Audit/Certification (if applicable): evaluate conformance to this CD and verify evidence (aligned with `CD-03`).

# 5. Principles and Policies
- No Discrimination
- Equitable Access
- Reasonable Accommodation
- Universal Design and Human-centered Design
- Transparency and Accountability

# 6. Requirements

## 6.1 Accessibility (WCAG/JIS)
- [IEA-6.1.1] [MUST] Public UIs and provided documents MUST conform to WCAG 2.2 AA (or equivalent) and publish a conformance statement. For Japan-facing deliverables, conform to JIS X 8341-3 where applicable. (Sources: Yoma Technical Requirements (Interim GF v1) §4.4; WCAG/JIS)
- [IEA-6.1.2] [MUST] Meet requirements for keyboard operation, alternative text, contrast, captions/subtitles, and visible focus. (Source: WCAG 2.2 AA)
- [IEA-6.1.3] [SHOULD] Make PDFs/attachments accessible (e.g., tagging), and provide non-digital alternatives (e.g., phone, postal mail). (Source: WCAG Techniques, general)
- [IEA-6.1.4] [MUST] When making material UI changes, conduct automated and manual accessibility testing to prevent regressions and verify minimum coverage against Appendix 13.3 “Minimum Accessibility Test Checklist.” (Source: ToIP Trust Criteria Matrix Companion Guide V1.0 (2021-10-19) §1 (general principle of sustaining conformance under change))

## 6.2 Inclusive Design and Operations (language, diversity, barrier-free)
- [IEA-6.2.1] [MUST] Provide core flows (onboarding, consent, remedy) in languages understood by key stakeholders, and explain in plain language. (Source: Yoma Information Trust Requirements (Interim GF v1) §4.x)
- [IEA-6.2.2] [SHOULD] Offer lightweight UIs for low-bandwidth/low-spec environments, offline/paper alternatives, and compatibility with assistive technologies (e.g., screen readers). (Source: same §4.x)
- [IEA-6.2.3] [MUST] Provide companion-style support and alternative means (e.g., assisted presentation, service counters) for users with low digital literacy. (Source: same §4.x)
- [IEA-6.2.4] [SHOULD] Document the process for requesting, arranging, and recording reasonable accommodation, and define processing deadlines. (Source: Sovrin Governance Framework V2 Master (public) §3.x (general principles on access and equity))
- [IEA-6.2.5] [MUST] Establish SOPs for non-digital alternatives and guardianship/representation and publish an overview to the extent possible. SOPs MUST include channels (phone/post/counter), identity/delegation checks, privacy safeguards (aligned to `CD-07`), contractual/legal basis (aligned to `CD-09`), and roles/time limits (aligned to SLAs and escalation in `CD-04`). Align with guardianship policies in `CD-05`.

## 6.3 Grievance and Remedy
- [IEA-6.3.1] [MUST] Provide at least one accessible grievance intake channel (e.g., Web form, phone, email, assisted representation), and define SLAs and escalation from intake to resolution. (Source: Sovrin Governance Framework V2 Master (public) §4.x)
- [IEA-6.3.2] [MUST] Record grievances and remedies (content, actions, deadlines, outcomes) and conduct periodic reviews; protect personal data per `CD-07`. (Source: same §4.x)
- [IEA-6.3.3] [SHOULD] Consider an independent point of contact/ombuds-like mechanism, and clearly describe self-remedy methods (self-correction/re-issuance/verification). (Source: same §4.x)

## 6.4 Transparency and Accountability
- [IEA-6.4.1] [MUST] Publish the IEA policy defined by this CD, conformance status (e.g., WCAG conformance), improvement plans, and a record of material changes. (Sources: ToIP Governance Metamodel Specification Companion Guide V1.0 (2021-12-21) §7.x; PD §9/§10 general requirements)
- [IEA-6.4.2] [SHOULD] Conduct an Equity Impact Assessment for material changes and publish a summary to the extent applicable. (Source: same §7.x)
- [IEA-6.4.3] [SHOULD] Define indicators (see §7) and publish annual aggregates and improvement results. (Source: same §7.x)

# 7. Metrics and Improvement
- Indicators MUST always specify “definition / calculation formula / data source / target / measurement frequency / responsible role,” and MUST be reflected in the annual report (§6.4). Align with `CD-03` regarding evidence “review frequency” and “responsible roles.”

## 7.1 Minimum Core KPI Set
- [IEA-7.1.1] Coverage of Core Flows by Language
  - Definition: ratio of core flows (onboarding/consent/remedy) available in supported target languages
  - Formula: number of supported languages ÷ number of target languages × 100%
  - Target: ≥ 95%
  - Frequency/Responsibility: monthly / Issuer (operations); reviewed by the Governing Authority
- [IEA-7.1.2] Accessibility Regression Incidents
  - Definition: per material UI-change release, the count of newly detected non-conformities (by severity) based on the minimum checklist in Appendix 13.3
  - Target: critical = 0; minor ≤ 3 per release
  - Frequency/Responsibility: each release / Technology Provider (verification); reviewed by Audit (`CD-03`)
- [IEA-7.1.3] Grievance SLA Adherence
  - Definition: proportion of grievances processed within the SLAs defined in `CD-04` (intake → first response → adjudication)
  - Formula: number resolved within deadline ÷ total resolved × 100%
  - Target: ≥ 90% (monthly)
  - Frequency/Responsibility: monthly / Issuer (CS/grievance desk)

## 7.2 Continual Improvement
- Review KPIs quarterly and incorporate insights from stakeholder interviews and usability testing.

# 8. Risks and Controls (Alignment with `CD-02`)
- Example risks and primary controls:
  - Accessibility non-conformance → §6.1 conformance/testing, design reviews, external audits
  - Language/cultural bias → §6.2 multilingual/plain language, user testing
  - Inadequate/slow remedy → §6.3 SLAs/escalation, record-keeping/supervision
  - Insufficient transparency → §6.4 publication/impact assessments/annual reporting

# 9. Audit and Conformity Assessment
- Example evidence: WCAG/JIS conformance results, usability test records, grievance ledger and SLA statistics, published policies and update records, records of reasonable accommodation procedures.
- Label each piece of evidence with review frequency and responsible role (e.g., a11y conformance = per release / Technology Provider; grievance SLA = monthly / Issuer).
- Conduct conformity assessment per `CD-03 (TAF)` to verify evidence against §6 requirements.

# 10. Review and Change Management
- Follow PD §11 (Change Management). Maintain change history in an internal ledger (do not include prose change logs in deliverables). Conduct at least an annual review and ad hoc revisions for material changes.

# 11. References
- ToIP Governance Metamodel Specification Companion Guide V1.0 (2021-12-21)
- ToIP Trust Criteria Matrix Companion Guide V1.0 (2021-10-19)
- Issuer Requirements Guide V001 (2024-01-30)
- Sovrin Governance Framework (public, Primary/Master)
- Yoma Information Trust Requirements (Interim GF v1, 2022-03)
- Yoma Technical Requirements (Interim GF v1, 2022-03)

# 12. Questions for Legal Review (Draft)
1. Are scope and evidence for WCAG 2.2 AA (or JIS X 8341-3) conformance for public UIs/documents appropriate (§6.1)?
2. Are core flows (onboarding, consent, remedy) provided in the languages and readability levels appropriate for target users (§6.2)?
3. Are the procedures, deadlines, and records for reasonable accommodation clearly defined? Are they consistent with applicable anti-discrimination and reasonable accommodation laws/guidelines (§6.2)?
4. Are grievance channels, deadlines, escalation, and reporting appropriate? Are self-remedy means adequate (§6.3)?
5. Are methods and frequency for publishing IEA policy/conformance status/improvement plans appropriate (§6.4, §10)?

# 13. Appendices (Optional)

## 13.1 Matrix: Achieving Requirements Using VCs

| Requirement ID | Summary | Easier with VCs (examples) | Additional Procedures/Contracts/UI Needed |
|---|---|---|---|
| 6.1-WCAG | Accessibility conformance | Use structured data to supply alt text/labels | a11y design review / automated tests |
| 6.2-Language | Multilingual / plain language | Language tags in schemas/metadata | Translation operations / glossary / proofreading |
| 6.3-Remedy | Grievance and remedy | Signed evidence of filings and timestamps | SLAs / escalation / staffed channels |
| 6.4-Transparency | Publication and accountability | Signed publication of change histories | Annual report / impact assessment / third-party review |

Note: This matrix is for navigation only and does not alter the normativity of §6.

## 13.2 Equity Impact Assessment (EIA): Minimum Template

Use the following template for material changes. Publish a summary to the extent possible (§6.4).

| Item | Guidance |
|---|---|
| Overview of change | Purpose/scope/target flows (onboarding/consent/remedy, etc.) |
| Potentially affected groups | Language/disability/age/economic background/geography, etc. |
| Nature and magnitude of impact | Access barriers, increased burden, potential bias |
| Mitigations | Alternative channels, plain language, reasonable accommodation, UI fixes |
| Stakeholder engagement | Summary of interviews/usability testing with affected parties |
| Metrics | Related KPIs (§7.1), targets, and measurement plan |
| Legal/contract alignment | Check relevant clauses in `CD-07`/`CD-09` |
| Approval | Author/review/approval (signatures and dates) |

## 13.3 Minimum Accessibility Test Checklist (Automated/Manual)

- All operations possible with keyboard only (no traps, visible focus)
- Contrast ratios meet thresholds (body text and UI elements)
- Alternatives for images/media (alt text, captions/subtitles, transcripts)
- Heading structure, landmarks, and skip links
- Forms (labels, error identification, assisted input, required markers)
- Component roles/states (correct ARIA; aligned with APG)
- Zoom/responsive/reflow (usable at 200%/400%)
- Control of motion/auto-play/flashing (pause/suppress)
- Screen reader checks for major flows (issuance/presentation/verification)
- Correct language attributes and proper language switching



