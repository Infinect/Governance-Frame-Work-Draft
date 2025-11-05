# 1. Purpose

This Controlled Document clarifies the legal and operational matters that MUST or SHOULD be observed among the Service Provider, Issuers, Verifiers, and Holders. Contractual conditions are specified separately; see CD-09 (Legal Agreements).

# 2. Scope

- This CD applies to, and is binding upon, the Service Provider, Issuers, Verifiers, and Holders.
- It may also apply to third parties who have a legal relationship with these parties and may bind such third parties.
- Unlike CD-09 (which binds contracting parties via contractual rights and obligations), obligations established by laws and regulations in this CD may bind a party even if there is no contract.

# 3. Terminology and Definitions

- The authoritative source for terms is `CD-01_glossary.md` (Glossary). English originals are shown where applicable.
- Normative keywords follow RFC 2119/8174 (BCP 14) and are interpreted normatively only when in ALL CAPS.
- Terms and definitions for this scheme follow this CD and the Glossary.

# 4. Requirements

Note: The following requirements primarily apply to the Service Provider who operates the overall system; however, requirements concerning data may also apply to Issuers and Verifiers.

## 4.1 Security (confidentiality, integrity, availability; access control; encryption)

### [MUST] Organizational foundations

- [ITR-4.1.1] [MUST] Security policy: Document information security rules and publish them (e.g., on the website). Review them at least annually and make them binding on all employees. Designate a person responsible for information security.
- [ITR-4.1.2] [MUST] Responsible roles: Appoint roles responsible for security decision-making and oversight (e.g., Information Security Manager).

### [MUST] Management of external services

- [ITR-4.1.3] [MUST] Third-party service due diligence: When using cloud services or external vendors, confirm that the provider maintains security at a level equal to or higher than your own security requirements.

### [SHOULD] Evidence of trustworthiness

- [SHOULD] Third-party audits/certifications: Obtain certifications such as ISO/IEC 27001 and SOC 2, retain the certificates, and be prepared to present them to counterparties upon request.

### [MUST] Access management and authentication

- [ITR-4.1.5] [MUST] Strong authentication: Verify user identity before granting access to systems or networks.
- [ITR-4.1.6] [MUST] Private key protection: Protect private keys (e.g., for digital signatures) using biometrics or strong passwords.
- [ITR-4.1.7] [MUST] Separation of duties in recovery: Require multi-person approval for critical operations (e.g., account recovery).

### [MUST] Reliable system operations

- [ITR-4.1.8] [MUST] Availability objectives: Define targets for system uptime (e.g., 99.9% annually) and retain records. Targets MAY be treated as objectives (not contractual SLAs) so that failure to meet a target does not automatically constitute breach.

### [MUST] Technical measures for data protection

- [ITR-4.1.9] [MUST] Encryption: Encrypt sensitive data at rest and in transit.
- [ITR-4.1.10] [MUST] Key management: Protect cryptographic keys against unauthorized access.
- [ITR-4.1.11] [MUST] Separation of authority: Ensure critical operations require checks by more than one person.
- [ITR-4.1.12] [MUST] Vulnerability management: Periodically assess and remediate vulnerabilities. Third-party assessments are not mandatory but are recommended periodically.

### [MUST] Personnel security

- [ITR-4.1.13] [MUST] Vetting: For roles handling confidential information, perform identity checks, reference checks, and (where lawful and appropriate) criminal record checks.

### [SHOULD] Secure development lifecycle

- [SHOULD] Secure SDLC: Implement, at minimum: threat modeling; third-party component governance; code review; automated security testing; signed releases.

### [SHOULD] Emergency preparedness

- [SHOULD] Business Continuity Plan (BCP): Document BCP procedures and conduct at least annual exercises.

## 4.2 Privacy rights and data protection

### [MUST] Legal compliance baseline

- [ITR-4.2.1] [MUST] Applicable laws: Comply with data protection laws in relevant jurisdictions (e.g., GDPR, Japan's Act on the Protection of Personal Information (APPI), California Consumer Privacy Act (CCPA)).
- [ITR-4.2.2] [MUST] Minimum standard: Where no applicable local law exists, apply GDPR as a minimum standard to ensure a globally consistent protection level.

### [SHOULD] Privacy policy

- [SHOULD] Clear policy: Specify whose data, what data, and for what purposes; clarify roles (data provider, processor, controller) and protections per role.
- [SHOULD] Substantive safeguards: Ensure the policy meaningfully protects individual rights, not merely formalities.

### [MUST] Identification of protected information

- [ITR-4.2.5] [MUST] Define scope: Define and document which data in the credentialing system constitute protected personal data.

### [MUST] Consent mechanisms

- [ITR-4.2.6] [MUST] Explicit consent: Provide mechanisms to obtain informed, explicit consent where required by law; do not require consent where law does not require it.
- [ITR-4.2.7] [MUST] Transaction-level notice: Disclose what data will be used and for what purpose for each transaction.
- [ITR-4.2.8] [MUST] Proxy consent: Implement support for consent by guardians or legal representatives where the data subject cannot consent.

### [MUST] Response to privacy violations

- [ITR-4.2.9] [MUST] Notification: Promptly notify relevant parties of suspected privacy incidents.
- [ITR-4.2.10] [MUST] Prevention: Analyze root causes and implement corrective actions.
- [ITR-4.2.11] [MUST] Recordkeeping: Retain incident reports.

### [MUST] Data handling principles

- [ITR-4.2.12] [MUST] Purpose limitation: Use personal data only for declared purposes; obtain consent for secondary uses.
- [ITR-4.2.13] [MUST] Data minimization: Collect and retain only what is necessary.
- [ITR-4.2.14] [MUST] Storage limitation: Retain data only as long as necessary and securely delete thereafter.

### [MUST] Legal basis

- [ITR-4.2.15] [MUST] Lawful basis record: Under GDPR, define and record the lawful basis for processing (consent, contract, legal obligation, etc.).

### [SHOULD] Transparency

- [SHOULD] Publish policy: Make the privacy policy publicly available.
- [SHOULD] Notify changes: Notify or publish changes; where consent is legally required, obtain consent rather than relying solely on notice.

### [SHOULD] User-centric data control

- [SHOULD] Holder control: Design so that Holders can control their own data.
- [SHOULD] Selective disclosure: Prefer mechanisms that enable disclosure of the minimum necessary data.
- [SHOULD] Verifier restraint: Verifiers SHOULD request only what is necessary and, if storing, SHOULD declare purpose, retention, and legal basis.

## 4.3 Logging, monitoring, and incident response

#### [MUST] Audit log recording

- [ITR-4.3.1] [MUST] Record security events: Record all security-related events (e.g., login attempts, data access, configuration changes) as audit logs.
- [ITR-4.3.2] [MUST] Automated collection and retention: Establish mechanisms to automatically collect and retain logs to reduce the risk of omissions and tampering.

#### [MUST] Incident response procedures

- [ITR-4.3.3] [MUST] Document procedures: Establish documented procedures for responding to security incidents (e.g., unauthorized access, data leakage).
- [ITR-4.3.4] [MUST] Investigation and response plan: Define investigation methods, response flows, and contact chains in advance, and follow the plan during actual incidents.
- [ITR-4.3.5] [MUST] Contractual references: Where applicable, review service level agreements/objectives (SLA/SLO) and related documents to fulfill contractual obligations.

#### [SHOULD] Independent investigation

- [SHOULD] Independent third-party investigation: For suspected serious violations, commission an investigation by an independent expert organization to ensure fairness and credibility.

#### [MUST] Protection and management of logs

- [ITR-4.3.7] [MUST] Retention period: Define how long logs are retained (e.g., three years).
- [ITR-4.3.8] [MUST] Access restrictions: Limit who can view or edit logs to prevent unauthorized access and tampering.
- [ITR-4.3.9] [MUST] Anti-tampering techniques: Use techniques such as Write Once Read Many (WORM) storage, hash chains, and trusted timestamps to prevent or detect post-hoc modification.

#### [SHOULD] Integrated monitoring

- [SHOULD] Use of SIEM: Implement a Security Information and Event Management (SIEM) system to centrally monitor logs collected from multiple systems.
- [SHOULD] Automated detection and alerting: Automatically detect important security events (e.g., repeated login failures, anomalous access patterns) and notify relevant parties.

## 4.4 Complaint handling

#### [MUST] Establishment of contact point

- [ITR-4.4.1] [MUST] Establish and publicize a complaints contact: Set up a dedicated point of contact for complaints from customers and counterparties, and clearly state the contact information (e.g., phone number, email address) on the website and in contracts.
- [ITR-4.4.2] [MUST] Designate a responsible person: Designate a person responsible for overseeing the complaints handling process end to end.

#### [MUST] Handling and recordkeeping

- [ITR-4.4.3] [MUST] Response timeframes: Set reasonable timeframes (e.g., initial response within three business days; final response within 30 days).
- [ITR-4.4.4] [MUST] Recordkeeping: Record receipt date/time, content, handling history, and outcome for all complaints, and retain for a defined period (e.g., three years).
- [ITR-4.4.5] [MUST] Prohibition of retaliation: Prohibit any adverse treatment of a complainant because they filed a complaint, and communicate this to all employees.

#### [SHOULD] Continuous improvement

- [SHOULD] Analysis and improvement: Periodically analyze complaints and implement process improvements and preventive measures. Consider providing an external, independent channel as appropriate.

## 4.5 Data retention, deletion, and cross-border transfer

#### [MUST] Retention period management

- [ITR-4.5.1] [MUST] Define retention periods: Define how long different categories of data are retained.
- [ITR-4.5.2] [MUST] Deletion after expiry: When the retention period ends, securely delete data so it cannot be restored (beyond simple file deletion; ensure it cannot be recovered by data recovery tools).

#### [MUST] Management of cross-border transfers

- [ITR-4.5.3] [MUST] Legal and contractual checks: When storing personal data on servers abroad or outsourcing processing overseas, confirm applicable laws (e.g., GDPR adequacy decisions; APPI cross-border transfer rules) and contractual constraints. In principle, the data subject’s consent is required for third-party provision (APPI Article 27(1)).
- [ITR-4.5.4] [MUST] Transfer records: Record at least (i) destination country/region, (ii) information about the processor or service provider, and (iii) technical measures to protect data (e.g., encryption).

#### [SHOULD] Documentation of data location

- [SHOULD] Clarify storage location: Document where data is stored (country/region) and under which jurisdiction’s laws it falls.
- [SHOULD] Track processors: Record information about processors (e.g., cloud providers) handling the data.
- [SHOULD] Manage subprocessing: If a processor engages sub-processors, identify and document them as well.
- [SHOULD] Periodic review: Review and update this information periodically (e.g., annually).

#### [SHOULD] Long-term preservation of audit trails

- [SHOULD] Retention for required period: Retain logs and records required for audits and compliance for the periods mandated by laws and internal policies.
- [SHOULD] Secure deletion methods: When retention ends, use secure deletion methods such as crypto erase (destroying encryption keys), physical destruction, or multi-pass data overwriting.

# 5. Statutory requirements under Japanese law

## 5.1 Act on the Protection of Personal Information (APPI)

#### [MUST] Compliance with the APPI

- [ITR-5.1.1] [MUST] Notice or public announcement of purposes of use: When obtaining personal information from a Holder, unless the purposes have already been publicly announced, promptly notify the data subject of, or publicly announce, the purposes of use (APPI Article 21(1)).
- [ITR-5.1.2] [MUST] Specification of the purposes of use: The purposes notified or announced must be as specific as reasonably possible (APPI Article 17(1)). Broad statements such as “for provision of services” may be deemed insufficiently specific.
- [ITR-5.1.3] [MUST] Use within scope: Personal information must not be used beyond the scope necessary to achieve the notified/announced purposes (APPI Article 18(1)).
- [ITR-5.1.4] [MUST] Special care-required personal information: Where personal information to be obtained includes special care-required personal information, consent of the data subject is generally required for acquisition (APPI Article 20(2)).
- [ITR-5.1.5] [MUST] Security control measures and supervision: A business handling personal information MUST take necessary and appropriate security control measures to prevent leakage, loss, or damage of personal data (APPI Article 23) and MUST supervise employees and entrusted processors (APPI Articles 24 and 25).
- [ITR-5.1.6] [MUST] Reporting of personal data breaches: Where a personal data breach is likely to cause significant harm to individual rights and interests, report the breach to the Personal Information Protection Commission (PPC) (APPI Article 26).
- [ITR-5.1.7] [MUST] Restrictions on third-party provision: In principle, consent of the data subject is required to provide personal data to a third party (APPI Article 27(1)).
- [ITR-5.1.8] [MUST] Cross-border transfers: To provide personal data to a third party located in a foreign country, take one of the procedures specified in APPI Article 28, such as: (i) obtaining the data subject’s consent; (ii) provision to a recipient in a country designated as having a system recognized as equivalent (currently, GDPR-applied countries); or (iii) ensuring the recipient has a system that continuously implements measures equivalent to those required under the APPI (meeting PPC criteria).
- [ITR-5.1.9] [MUST] Retained personal data: Respond to requests for disclosure, correction, and suspension of use regarding retained personal data to the extent the APPI’s requirements are met (APPI Articles 33–39).

## 5.2 Telecommunications Business Act

#### [MUST] Compliance with external transmission rules

- [ITR-5.2.1] [MUST] Overview: Service providers of the services listed below that transmit communications instructing a user’s terminal to transmit information recorded on the terminal to the outside MUST implement one of the following: (i) notice or public announcement (making the information readily accessible) of the information content and purposes of use, (ii) obtaining user consent, or (iii) providing an opt-out measure (Telecommunications Business Act Article 27-12). Services include, for example: (a) inter-user message mediation (email, direct messaging), (b) SNS, bulletin boards, video sharing, online marketplaces, (c) online search, and (d) online provision of information (news, weather, video, maps).
- [ITR-5.2.2] [MUST] Exclusions: The following information is excluded from the external transmission rules: (i) OS, display, language, and browser information necessary for service provision; (ii) information that is truly necessary for service provision; (iii) information necessary to redisplay information that the user previously entered; and (iv) identifiers sent by the provider to the user (first-party cookies).
- [ITR-5.2.3] [MUST] Applicability: Although it is not highly likely that the Service Provider will fall under a telecommunications carrier or a “Category III service” subject to the external transmission rules, if it does, one of the measures (i)–(iii) above MUST be implemented.

## 5.3 Employment Security Act

#### [Premise]

- Requirements for employment placement to be deemed established include: (i) receiving applications from employers or job seekers, (ii) intervening between them, (iii) providing services toward establishing an employment relationship, and (iv) adding some assistance. In this scheme, the Service Provider does not receive applications for job postings from Verifiers nor job applications from Holders; nor does it facilitate the establishment of employment relationships. Therefore, it is considered not to constitute employment placement.

#### [MUST] Compliance

- [ITR-5.3.1] [MUST] Applicability: While the scheme is considered not to constitute employment placement as described above, if the Service Provider’s activities come to satisfy requirements (i)–(iv), it may constitute employment placement.
- [ITR-5.3.2] [MUST] If applicable: If it constitutes employment placement, a license from the Minister of Health, Labour and Welfare is required for paid or unpaid employment placement services.

## 5.4 Act on Electronic Signatures and Certification Business

#### [SHOULD]

- [SHOULD] Presumption of authenticity under the “witnessed (operator) signature model”: If, based on the Holder’s instructions, the Service Provider applies an electronic signature using its own signing key, and there is no room for the Service Provider’s intent to intervene in the establishment of a VC, the authenticity of the establishment is presumed under Article 3 of the Electronic Signatures Act (see the Ministry of Internal Affairs and Communications Q&A dated 2020-07-17). The Service Provider SHOULD consider adopting a configuration similar to such electronic contract services.

## 5.5 Antimonopoly Act

#### [MUST] Compliance

- [ITR-5.5.1] [MUST] Restricting use of other platforms: The Service Provider may include a clause with Issuers or Verifiers prohibiting issuing VCs via other platforms.
- [ITR-5.5.2] [MUST] Risk under the Antimonopoly Act: Depending on the content and the parties’ relative positions, such a clause may constitute an abuse of superior bargaining position and violate the Antimonopoly Act. Carefully consider necessity, scope, and duration.

