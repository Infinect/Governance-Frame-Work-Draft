## PDメモ（目的・範囲・原則・基本要件）

### 目的（Purpose）
- 職歴・技能証明VCの信頼性と相互運用性の確保
- 参加者が満たすべきガバナンス/法令/技術/運用要件の統一提示
- 国内導入と国際連携（ToIP、vLEI、SGF、Yoma）を促進

### 適用範囲（Scope）
- 対象VC: 職務経歴、技能認証、在籍証明 等
- 対象プロセス: 発行申請、本人・資格確認、発行、保持、提示、検証、失効、更新
- 対象組織: Infinect、承認Issuer、Verifier、CAB、Trust Registry Operator
- 技術基盤: W3C VC DM 2.0、OID4VCI/VP、DID（did:web/did:key/did:ion 等）

### 原則（Principles）
- 合法性・規制準拠（APPI 等）
- 透明性・説明責任
- 最小開示・プライバシー保護
- 相互運用性・オープンスタンダード
- 継続的改善・保証

### 基本要件（General Requirements：候補）
- 法令遵守・証跡保持（APPI、労基法、個人番号法）
- DID登録とTrust Registry公開、鍵管理・監査ログ・レジデンシー
- 年次ガバナンスレビュー、重大インシデントの報告と72時間内の影響共有
- 苦情・紛争処理プロセス（CD-07参照）、行動規範の周知徹底

### 日本法の前提・非機能要件（抜粋）
- APPI: 利用目的特定、第三者提供・委託時の契約、越境移転の配慮
- 電子署名法: 電子署名/電子証明の有効性、署名者同定、改ざん検知
- 労働関連法: 雇用・在籍情報の取扱い、保存期間、本人アクセス権
- 非機能: 可用性SLA（発行/検証）、監査可能性、セキュリティ統制（ISO/NIST整合）

ToIP準拠ガバナンスフレームワーク事例の詳細調査

Examples of ToIP Metamodel-Compliant Governance Frameworks
The Trust over IP (ToIP) Governance Metamodel defines a standardized modular structure for digital trust governance frameworks. In a ToIP-aligned framework, a Primary Governance Document serves as the “constitution” or master document, and it is supported by multiple Controlled Documents (subordinate documents) that specify detailed policies, requirements, and agreements
trustoverip.org
trustoverip.org
. This approach ensures that governance rules are clear, maintainable, and adaptable, with each controlled document focusing on a specific domain (e.g. trust assurance, technical requirements, legal agreements, etc.). Below, we present several real-world governance frameworks – spanning finance, digital identity, health, education, and public services – that have been designed and (in most cases) implemented according to the ToIP Governance Metamodel. For each, we highlight the ToIP-compliant structure (Primary vs. Controlled documents), the use case and scope, the governing authority and legal considerations, the availability of documentation, and the status of real-world adoption. Major examples include a comparison table of their governance documents.
Sovrin Governance Framework (Global Self-Sovereign Identity Network)
Overview: The Sovrin Governance Framework (SGF) governs the Sovrin Network – a global public utility for self-sovereign identity (SSI). Sovrin was one of the early decentralized identity networks and its governance framework has served as a model for ToIP. The SGF is explicitly the “legal foundation” of the Sovrin Network
sovrin.org
. It is maintained by the non-profit Sovrin Foundation (governing authority), with a Board of Trustees approving each new version
sovrin.org
. Sovrin’s mission is to enable trustworthy digital identity for all, and the SGF sets out the policies, principles, and processes that participants (Stewards, Trustees, Transaction Endorsers, etc.) must follow to operate the Sovrin ledger and ecosystem. ToIP Alignment – Primary & Controlled Documents: Sovrin’s framework is highly aligned with the ToIP metamodel, featuring a clear primary document and numerous controlled documents. The Primary Governance Document (sometimes called the “Sovrin Governance Framework” or SGF Master Document) acts as the “constitution” – defining Sovrin’s purpose, principles, and high-level policies, and referencing all other documents
sovrin.org
. Under this primary document, Controlled Documents are organized into several categories, each maintained by the relevant governing bodies or task groups. The SGF v3.1 documentation structure (approved by Sovrin’s Board) is summarized below
sovrin.org
sovrin.org
: Sovrin Governance Framework Components (v3.1)
sovrin.org
sovrin.org
Document	Description / Role
Primary Governance Document: Sovrin Governance Framework V3.1 (Master Document)	The master “constitution” of Sovrin. Defines the network’s purpose, principles, governance model, and it lists and links to all Controlled Documents (see Appendix A of the SGF)
sovrin.org
. This primary doc ensures all participants agree to the fundamental rules.
Sovrin Glossary (Controlled Doc)	A comprehensive glossary of over 250 terms used across all Sovrin documents
sovrin.org
. By centralizing terminology, it ensures consistency in interpretation of the framework.
Trust Assurance Framework (Controlled Doc)	Defines criteria and processes for assessing conformance of Sovrin actors (e.g. Stewards, Trustees) to the policies of the SGF
sovrin.org
. This is essentially the audit and certification policy module.
Legal Agreements (Controlled Docs)	A set of six legal contracts/MOUs that governed parties must sign with the Sovrin Foundation
sovrin.org
. These include the Steward Agreement, Transaction Author Agreement, Transaction Endorser Agreement, and related Data Processing Agreements to comply with regulations like GDPR
sovrin.org
. Each legal agreement defines the rights and obligations of a specific role (e.g., Stewards operating network nodes, Transaction Endorsers writing to the ledger).
Operational Policies (Controlled Docs)	A suite of policy documents governing specific operational areas
sovrin.org
. For example: Governing Body Policies (rules for Sovrin Foundation’s own bodies)
sovrin.org
, Ledger Access Policies (rules for reading/writing Sovrin Ledger)
sovrin.org
, Steward Business Policies and Steward Technical Policies (requirements for node operation and security)
sovrin.org
, Transaction Endorser Policies, Economic Policies (fees, incentives, compliance)
sovrin.org
, and Trust Mark Policy (use of Sovrin trustmark/logo)
sovrin.org
. These controlled documents allow different aspects of network governance to be updated independently under the authority of relevant Sovrin committees.
Sovrin’s governance documents are public and open for community comment. The Sovrin Foundation hosts living documents (e.g. Google Docs versions) for each part of the SGF, allowing stakeholders to provide feedback
sovrin.org
. This transparent, inclusive approach reflects the ToIP principle of human accountability at scale. The existence of a real governing authority (Sovrin Foundation) and legal enforceability of certain policies is notable – e.g., Stewards must sign the Steward Agreement and Data Processing Agreement (addressing privacy laws like GDPR) before operating a node
sovrin.org
. Thus, the SGF not only adheres to ToIP’s structural metamodel but also demonstrates practical implementation: it has been used to onboard dozens of Stewards worldwide and to govern live network operations. The framework has evolved through several versions (incorporating lessons learned and community input), illustrating how a Primary/Controlled document architecture supports iterative governance improvement. Use and Adoption: Sovrin was one of the first decentralized identity networks to be deployed in the real world. It reached a network of Stewards across multiple continents (including banks, NGOs, companies, and government agencies) that ran the Sovrin ledger as a public utility for verifiable credentials. Pilots built on Sovrin issued credentials for self-sovereign identity use cases (e.g. digital permanent resident cards, educational certificates). The SGF’s policies (e.g. the Transaction Author Agreement) were practically invoked to manage network transactions and ensure compliance (for instance, requiring that any ledger write must be signed to indicate acceptance of Sovrin’s governance terms). In summary, Sovrin’s governance framework is a flagship example of ToIP metamodel compliance – with a clearly delineated governance architecture of primary and controlled documents, a functioning governing authority and administering authorities (the Foundation and its Stewards), publicly available documentation, and alignment to legal requirements for data protection and trust
sovrin.org
. Image: High-level document architecture of the Sovrin Governance Framework, showing the Primary Governance Document (“Sovrin Governance Framework”) at the center and various categories of Controlled Documents (legal agreements, policies, glossary, etc.) branching out
sovrin.org
sovrin.org
. This modular structure allows each piece to be managed and updated separately while all remain under the umbrella of the primary governance charter. Figure: Sovrin Governance Framework document structure (Primary & Controlled Documents)
sovrin.org
sovrin.org
.
GLEIF vLEI Ecosystem Governance Framework (Global Legal Entity ID Credentials)
Overview: The verifiable LEI (vLEI) Ecosystem Governance Framework (EGF) is a governance framework created by the Global Legal Entity Identifier Foundation (GLEIF) for a new global system of digital organizational identities. GLEIF (the body that administers the worldwide LEI system for legal entities) launched the vLEI initiative to provide a cryptographically verifiable counterpart to the traditional 20-digit LEI codes
trustoverip.org
. A vLEI is essentially a verifiable credential that represents an organization’s identity (LEI) and can also bind persons in roles to that organization (through role-based vLEI credentials)
trustoverip.org
. This system enables automated, trustable identification of companies and authorized representatives (signatories, officers, etc.) in digital interactions across industries. The vLEI ecosystem is globally scoped – involving GLEIF, accredited Qualified vLEI Issuers (e.g., trusted institutions that can issue vLEI credentials to companies), and the companies and persons who receive and use those credentials. ToIP Alignment – Primary & Controlled Documents: The vLEI Governance Framework was designed from the start to conform to the ToIP Governance Metamodel. GLEIF participated in ToIP’s Governance Stack Working Group and contributed to the development of the Governance Metamodel specification
trustoverip.org
. The resulting vLEI EGF is described by GLEIF as “created in full accordance with standards and recommendations of the Trust over IP Foundation... the most comprehensive Governance Framework developed based on the ToIP Governance Framework Metamodel.”
gleif.org
. Consistent with ToIP principles, the vLEI governance documentation is modular and extensive, comprising a Primary Document plus a suite of Controlled Documents covering general requirements, trust assurance, risk, technical specs, and multiple credential-specific governance rules. The high-level breakdown is as follows:
Primary Governance Document: “verifiable LEI (vLEI) Ecosystem Governance Framework Primary Document” – the master document of the vLEI ecosystem
gleif.org
. It outlines the scope, purpose, governance structures, and enumerates all other documents in the framework. GLEIF recommends readers start here as it provides context for how the whole ecosystem operates
gleif.org
. The Primary Doc establishes GLEIF itself as the governing authority for the vLEI ecosystem and describes the services GLEIF provides (e.g., operating the cryptographic trust infrastructure, communications platform, and the Qualification Program for issuers)
gleif.org
. It also defines at high level the roles of participants (GLEIF, Qualified vLEI Issuers, Legal Entities, persons in roles) and how the governance is administered.
Controlled Documents: The vLEI EGF has a large number of controlled documents, reflecting the complex requirements of a global multi-tier trust ecosystem. These documents are organized into logical groups, similar to layer-specific modules:
Governance Requirements & Business Requirements: Documents that lay out the policies and rules governing the ecosystem at a high level (e.g., governance principles, membership rules, business/operational processes). For vLEI, GLEIF has separate Governance Requirements and Business Requirements controlled docs, which were first published in 2022
gleif.org
gleif.org
.
Trust Assurance and Risk: A Trust Assurance Framework controlled document specifies how compliance with all the “MUST” policies in other docs will be assessed and certified
gleif.org
. In other words, it details the audits or oversight processes to ensure issuers and participants meet the required standards. A Risk Assessment document identifies and evaluates risks in the vLEI ecosystem (security risks, operational risks, etc.) and maps them to mitigation policies
gleif.org
. These allow proactive management of threats to trust.
Technical Requirements: Several technical controlled documents define the technical architecture and standards used. In vLEI’s case, there are Technical Requirements (Part 1: KERI Infrastructure, Part 2: vLEI Credentials, Part 3: Credential Schema Registry) – these cover how the underlying DID/identifier system works (vLEI uses KERI, a blockchain-less key event system), the technical specifications for credential formats and verification, and the schema registry for vLEI credential data models
gleif.org
gleif.org
. By separating technical specs, the framework can update technology details without altering the core governance policies.
Glossary: Like other ToIP GFs, vLEI has a Glossary controlled document aggregating all defined terms and abbreviations used across the framework
gleif.org
. This ensures everyone interprets the documents consistently and is particularly important in a multi-stakeholder, cross-jurisdictional context like vLEI.
Credential-Specific Frameworks: Uniquely, the vLEI governance includes individual Credential Governance Frameworks for each type of vLEI credential issued in the ecosystem
gleif.org
. Because vLEI involves a chain of credentials (from GLEIF to Qualified Issuers to Legal Entities to Persons), each with different semantics and issuers, GLEIF defined a framework document for each credential type:
The GLEIF Identifier Governance Framework (for GLEIF’s own root identifiers)
gleif.org
.
The Qualified vLEI Issuer (QVI) Credential Governance Framework (covers how QVI organizations are identified and how they issue the QVI credential proving a company is an authorized issuer)
gleif.org
.
The Legal Entity vLEI Credential Framework (policies for issuing a Legal Entity’s base credential, binding its LEI to a public key)
gleif.org
.
The Qualified vLEI Issuer Authorization Credential Framework (rules for credentials that a Legal Entity uses to authorize a QVI to issue its role credentials)
gleif.org
.
The Official Organizational Role vLEI Credential Framework (rules for credentials that certify an officer of the company – e.g., CEO, CFO – in an official role, issued by a QVI)
gleif.org
.
The Engagement Context Role vLEI Credential Framework (rules for more context-specific roles a Legal Entity can issue itself or via a QVI, for example, an employee acting in a project role)
gleif.org
.
Each of these frameworks specifies the eligibility, issuance, verification and revocation policies for that credential type, as well as the data fields and schema reference for the credential
gleif.org
gleif.org
. In effect, they are detailed controlled documents ensuring each credential in the ecosystem is governed properly. This modularization is a direct application of ToIP’s recommendation to delegate specific policies to where they fit best
trustoverip.org
 – here, credential rules are separate yet linked to the primary ecosystem governance.
Legal Agreements: To enforce the framework, vLEI includes formal legal agreements between GLEIF and the Qualified vLEI Issuers. The main one is the vLEI Issuer Qualification Agreement, which outlines the obligations of an issuer seeking to become or remain qualified
gleif.org
. Attached to it are multiple Appendices (Appendix 1: NDA, Appendix 2: Qualification Program Manual, Appendix 3: Checklist, Appendix 4: Contact Details, Appendix 5: Service Level Agreement, etc.)
gleif.org
. These documents ensure that all issuers legally commit to the trust standards and can be held accountable. There are also Terms of Use for the vLEI Trustmark (logo) and standard contract terms between a QVI and the Legal Entities they serve
gleif.org
 – further ensuring clarity in legal responsibilities.
For clarity, the table below summarizes the key components of the vLEI Governance Framework and their ToIP-aligned roles: vLEI Ecosystem Governance Framework – Key Documents
gleif.org
gleif.org
Governance Document	Purpose / Description
Primary EGF Document (vLEI EGF v3.0)	Master governance document for the entire vLEI ecosystem
gleif.org
. Describes governance structure, roles (GLEIF, issuers, etc.), high-level policies, and references all Controlled Documents. It’s the starting point for understanding the ecosystem and is versioned (v3.0 as of Aug 2023) as the framework evolves
gleif.org
.
Glossary (Controlled Doc)	Central definitions of terms across all vLEI docs
gleif.org
 (e.g. definitions of each role, credential type, technical terms). Ensures a common vocabulary for all participants.
Governance Requirements (Controlled Doc) &
Business Requirements (Controlled Doc)	Broad policies for governance and operations of the ecosystem (e.g. principles, participant onboarding process, general rules of conduct). These were first published at v1.0 in Dec 2022
gleif.org
. They capture the non-technical, business and legal policies that apply ecosystem-wide.
Trust Assurance Framework (Controlled Doc) &
Risk Assessment (Controlled Doc)	Trust Assurance Framework specifies how compliance will be evaluated and certified for participants (audit mechanisms, conformance assessment for issuers)
gleif.org
. Risk Assessment identifies key risks (security, privacy, operational risks in vLEI ecosystem) and informs risk mitigation policies
gleif.org
.
Technical Requirements (Parts 1–3) (Controlled Docs)	Detailed technical specifications for the vLEI infrastructure. Part 1 covers the KERI decentralized identifier infrastructure that vLEI uses (autonomic identifier system)
gleif.org
. Part 2 covers vLEI credential format and cryptographic protocols. Part 3 covers the schema registry for credentials
gleif.org
. These ensure the system’s technical interoperability and security measures are well-defined.
Credential Governance Frameworks (Controlled Docs)	Separate governance specs for each credential type in the ecosystem. Examples: GLEIF AID Framework, QVI Credential Governance, Legal Entity vLEI Credential Framework, Role Credential Frameworks for Official Roles and Engagement Roles
gleif.org
gleif.org
. Each defines how that credential is issued/managed (e.g., a QVI must follow the QVI Credential Framework to issue a Legal Entity vLEI to a company)
gleif.org
gleif.org
. This modular approach is crucial due to the chain-of-trust model of vLEI credentials.
Issuer Qualification Agreement (Legal Controlled Doc) & Appendices	The primary legal agreement that a prospective Qualified vLEI Issuer signs with GLEIF
gleif.org
. It sets the contractual terms for issuers (liabilities, performance standards, trust obligations). Appendices include NDA, an operational manual for the qualification program, SLAs, etc.
gleif.org
, which are binding components of the agreement. This ensures a legally enforceable governance layer – issuers that don’t comply can lose their qualified status.
Trustmark Terms & Conditions (Legal Doc)	Rules for using the vLEI trustmark (logo) by qualified issuers
gleif.org
, and standard terms for agreements between issuers and the legal entities they issue credentials to (clarifying liabilities and roles). These protect the integrity and proper use of vLEI branding and clarify downstream legal relationships.
Real-World Implementation: The vLEI Governance Framework is not just theoretical; it has been actively implemented by GLEIF. GLEIF began piloting vLEI issuance in 2021–2022 and by 2023 had issued vLEI credentials to a group of Qualified vLEI Issuers (including accreditation bodies, digital identity vendors, etc.) as initial participants in the ecosystem. The framework’s current version history (as shown in GLEIF’s documentation) indicates iterative development and updates through April 2025
gleif.org
 – for example, new versions of credential frameworks and trust assurance docs were released as the ecosystem expanded. GLEIF serves as the Governing Authority and also the root “trust anchor” of the system (they hold the root cryptographic keys and ultimately can authorize issuers)
trustoverip.org
. This governance design allows automated yet accountable trust: any vLEI credential can be cryptographically verified back to GLEIF’s root of trust (ensuring it’s traceable to an official LEI)
trustoverip.org
, while the policies in the EGF ensure that issuers and credentials meet rigorous standards (gleaned from the established LEI system processes). From a legal and compliance perspective, the vLEI framework addresses jurisdictional trust issues: by tying into the existing LEI system, it carries recognition from financial regulators worldwide, and the controlled documents include provisions for data protection, audit, and participant vetting. GLEIF’s adoption of the ToIP governance model shows how even high-stakes financial identity systems can embrace decentralized governance: the modular controlled documents allow inclusion of new regulations or technical standards without overhauling the entire framework, and the clear assignment of roles (GLEIF vs. issuers vs. organizations) provides accountability. The vLEI EGF documentation is publicly accessible on GLEIF’s website and was released alongside press announcements and an eBook explaining the framework
gleif.org
. This transparency aligns with ToIP’s emphasis on publishability and discoverability of governance artifacts (each document even has a DID for identification per ToIP specs, and is digitally signed by GLEIF for authenticity
trustoverip.org
trustoverip.org
). In summary, the GLEIF vLEI Ecosystem Governance Framework stands as a state-of-the-art example of ToIP Metamodel compliance. It demonstrates a comprehensive, multi-layered governance stack in action – combining human governance (contracts, committees, qualification processes) with machine-readable governance (DID-based trust roots and schemas), all within a Primary/Controlled document architecture. This framework is enabling a new globally trusted system for digital business identities, showing how ToIP governance principles can meet real-world needs in the financial and regulatory domain.
Good Health Pass Ecosystem Governance Framework (Global Health/Travel Credentials)
Overview: The Good Health Pass (GHP) Ecosystem Governance Framework was developed as part of the Good Health Pass Collaborative, a cross-sector initiative launched in 2021 to restore safe international travel during the COVID-19 pandemic. The collaborative – convened by ID2020 with stakeholders from the travel industry, health sector, technology companies, and NGOs – recognized that a patchwork of digital health certificate systems was emerging worldwide, risking interoperability and privacy issues
lfph.io
lfph.io
. To address this, they created the Good Health Pass Interoperability Blueprint (published August 2021) as a comprehensive set of recommendations for globally interoperable and privacy-protective health credential systems
trustoverip.org
. This Blueprint, effectively the primary governance document for Good Health Pass, covers everything from technical standards (credential formats, protocols) to trust frameworks (how to establish cross-border trust and mutual recognition of credentials) and user experience guidelines. The GHP Blueprint’s scope is broad – it’s not one country or one system, but a template that any “digital health pass” ecosystem (air travel, event entry, etc.) could adopt to ensure their credentials could be accepted anywhere in the world. ToIP Alignment – Primary & Controlled Documents: The GHP Collaborative explicitly aligned its governance recommendations with the ToIP model. In ToIP terms, the output of the collaborative is an “Ecosystem Governance Framework” (EGF) for health passes
id2020.org
. The Primary Document of this EGF is the Good Health Pass Interoperability Blueprint v1.0.0
trustoverip.org
, which lays out the overarching problem statement (“reopening global travel”), principles, and the detailed recommendations across all relevant domains (trust registries, credential formats, security, privacy, user consent, etc.). Supporting this, the GHP EGF includes Controlled Documents such as the GHP Glossary and various addenda. For example, the GHP Glossary is explicitly labeled a controlled document of the Good Health Pass Ecosystem Governance Framework
id2020.org
. It defines terms like “Good Health Pass community,” “Good Health Pass-compliant,” etc., to ensure consistency across all Blueprint readers
id2020.org
id2020.org
. Another controlled document is the Guardianship Addendum (an extension to address how to handle scenarios where a traveler cannot manage their own credential, e.g. minors or dependent adults). This Addendum was developed to be consistent with the Blueprint and effectively serves as a controlled document focusing on that special topic
trustoverip.org
trustoverip.org
. While the Blueprint itself is a large document (160+ pages covering multi-faceted guidance), it is structured in sections that mirror governance considerations – for instance, sections on Trust Model and Governance (outlining how a governing authority and trust registries should operate), Privacy and Data Protection, User Experience, etc. In a ToIP-oriented fashion, the Blueprint suggests that any implementation following it should create a formal governance framework divided into a primary policy document and subordinate specs/policies
id2020.org
. It states: “In governance frameworks that follow the ToIP governance metamodel, a governance framework is divided into a primary document and a set of controlled documents”
id2020.org
. This guidance is aimed at governments or alliances implementing health pass systems – encouraging them to adopt the modular governance approach. The Blueprint itself thus acts as a template EGF for others. Governing Authority and Legal Considerations: As a blueprint/recommendation, the Good Health Pass EGF did not immediately create a new operational authority; however, it did propose establishing a “Good Health Pass Foundation” as the official Governing Authority to oversee the ecosystem long-term
id2020.org
. This indicates that any ecosystem adopting the GHP rules would ideally have a responsible legal entity at the helm (which could be that foundation or existing bodies like WHO or IATA in travel). The presence of a governing authority is essential for trust assurance – e.g., to run trust registries of issuers or to certify solutions as “Good Health Pass-compliant”
id2020.org
id2020.org
. The Blueprint emphasizes legal interoperability and data protection: it calls out compliance with privacy regulations (GDPR and others) and even touches on the need for reciprocal agreements or policies between jurisdictions to accept each other’s health passes. While it’s not a law itself, it provides a governance template that can be referenced in policy or procurement requirements, thus linking to legal frameworks indirectly. Adoption and Implementation: The Good Health Pass Blueprint quickly influenced real-world projects. For instance, the Linux Foundation Public Health (LFPH) leveraged the GHP recommendations in creating the Global COVID Certificate Network (GCCN) in mid-2021
lfph.io
lfph.io
. GCCN aimed to operationalize a trust registry network and governance guidance for cross-border vaccine/test certificate exchange, using GHP’s trust architecture proposals
lfph.io
lfph.io
. LFPH incorporated GHP’s governance templates (providing a “governance framework template” and implementation guides to governments)
lfph.io
lfph.io
. Additionally, existing open-source projects like Cardea and MedCreds (health credential systems) updated their designs to follow the GHP Blueprint
lfph.io
. Some national and regional efforts (like the EU Digital COVID Certificate and various country apps) aligned partly with these best practices, and the Blueprint was cited as a reference in policy discussions (e.g., by the U.S. and EU experts). It’s worth noting that because GHP was a response to an emergent crisis, it focused on broad consensus and speed. The governance metamodel helped bring clarity and structure – even if an implementing entity didn’t adopt every controlled document explicitly, the concept of having a primary policy and modular guidelines proved useful. For example, one outcome was that many COVID pass systems created “trust frameworks” or participation rules documents that mirrored the GHP’s suggestions (listing who can issue, what data standards must be followed, etc.), effectively serving as primary governance documents, with technical specs as controlled documents. Documentation and Transparency: All Good Health Pass documents were made public. The Blueprint v1.0 is freely downloadable
trustoverip.org
, and so is the Principles Paper that preceded it
lfph.io
. The Guardianship Addendum (v0.9) was approved by the ToIP Steering Committee and published openly
trustoverip.org
. This means implementers and researchers worldwide can consult the GHP EGF. The GHP Glossary and other pieces are embedded in the Blueprint. In summary, the Good Health Pass Ecosystem Governance Framework is an example of a cross-sector governance blueprint following ToIP’s modular structure. It shows the metamodel’s flexibility: an ecosystem governance framework can be created not just for a single network or product, but for interoperability across many systems. By clearly separating core principles (primary doc) from detailed controlled docs (like glossaries, technical specs, and special topics), the GHP initiative provided a roadmap for governance that multiple projects could adopt. Its legacy is seen in subsequent health credential governance efforts that prioritized trust, privacy, and accountability in a ToIP-aligned way.
Yoma Ecosystem Governance Framework (“Yoma Rules!” for Youth Empowerment)
Overview: Yoma (Youth Agency Marketplace) is a digital ecosystem aimed at empowering youth by connecting them with education, employment, and social impact opportunities. Its mission is to enable young people (especially in Africa and globally) to build their futures through skill-building experiences, internships, projects, and to earn verifiable credentials and even token rewards for their achievements
researchgate.net
researchgate.net
. The Yoma platform allows “Digital CVs” for youth – aggregating their verified accomplishments – and an opportunities marketplace where NGOs, governments, or companies can offer training, jobs, or tasks
researchgate.net
researchgate.net
. Yoma is backed by organizations like UNICEF (Generation Unlimited), GIZ, and others, and it has been piloted in countries such as South Africa. By design, Yoma is a community-driven ecosystem – youth themselves should have a voice in governing the platform’s evolution. ToIP Alignment – Primary & Controlled Documents: The Yoma governance framework (colloquially called “Yoma Rules!”) was explicitly developed using the Trust over IP Governance Metamodel
researchgate.net
. In fact, Yoma’s governance was incubated in the ToIP Ecosystem Foundry Working Group, treating governance as a core component of the product from the outset
researchgate.net
. The initial result (as of early 2022) was an Interim Ecosystem Governance Framework nicknamed “Yoma Rules!”, which is structured as follows:
Primary Document: “Yoma Rules! – Principle Document V1.0” – this is the main governance document for the Yoma community. It sets out Yoma’s Purpose, Scope, Objectives, Principles, and the Governance Model. For example, it states the purpose of the Yoma ecosystem: “to enable youth across the world to build and transform their futures by actively engaging in education, employment and impact opportunities using the Yoma platform.”
researchgate.net
. It also explains the fundamental rules of participation (rights and responsibilities of “yoma members”), how the governance will be youth-centric, and it lists all the controlled documents in a dedicated section (the Schedule of Controlled Documents)
researchgate.net
researchgate.net
. Notably, the Yoma Rules primary doc declares that it must be published openly (at the Yoma Foundation website) and that it should be revised through a change process when needed
researchgate.net
researchgate.net
. It even includes specific triggers for mandatory revision – for instance, if the Yoma Rules are found to breach any law in its jurisdiction (South Africa), if applicable laws change (like data protection law), or if new high risks are identified
researchgate.net
researchgate.net
. This integration of legal compliance triggers shows a strong real-world orientation in the governance.
Governing Authority & Administering Authority: In Yoma’s case, at the time of the interim GF, a permanent Governing Authority had not yet been established; instead, the framework notes that “in the future a governing authority SHALL be established which must vest the balance of power in youth participants.”
researchgate.net
. This implies that the ultimate decision-making body for Yoma should be youth-led (perhaps a Youth Council or foundation). Meanwhile, the framework names an Administering Authority: Reconstructed Living Labs (RLabs), a South African social enterprise, which operates the Yoma platform in practice
researchgate.net
. RLabs is responsible for day-to-day administration and ensuring the platform runs according to the Yoma Rules, acting as a steward until the formal governing authority is in place
researchgate.net
. The Yoma Rules list RLabs’ real-world identifiers (address in Cape Town, registration number, etc.) which demonstrates the existence of a real legal entity accountable to the governance framework
researchgate.net
researchgate.net
. The legal jurisdiction for Yoma is set as the Republic of South Africa
researchgate.net
, meaning the framework is anchored in a specific legal context.
Controlled Documents: Yoma Rules has a rich set of controlled documents, each covering a different aspect of governance or operations. The Schedule of Controlled Documents in the primary doc enumerates them along with who “owns” each (administering authority or platform operator) and provides links
researchgate.net
researchgate.net
. Key controlled docs include:
Glossary – definitions of Yoma-specific terms (to ensure youth and other stakeholders share the same understanding of terms in Yoma Rules)
researchgate.net
.
Risk Assessment – identifies threats and risks in the Yoma ecosystem and likely informs mitigation strategies
researchgate.net
.
Governance Requirements – detailed rules and procedures for governance (this likely contains things like how decisions are made, how the future governing authority will function, etc.)
researchgate.net
. In fact, recommendations for governing bodies (like composition of a youth council, etc.) are contained in this document and referenced from the primary doc
researchgate.net
.
Legal Agreements – presumably terms that Yoma members (youth or opportunity providers) must agree to, perhaps an overarching user/member agreement that is legally enforceable (the primary doc mentions that by June 2022, everyone in the community should have signed a legally enforceable agreement to protect privacy)
researchgate.net
. The Legal Agreements controlled doc would contain those terms
researchgate.net
.
Governing Party Policies – policies for those in governance roles (perhaps conflict of interest policies, decision-making protocols for the governing authority)
researchgate.net
.
Youth Council Charter – a specialized document outlining the formation and rules for a Youth Council that would represent youth in governance
researchgate.net
. This is a great example of tailoring controlled documents to the community’s needs (youth leadership is formalized via a charter).
Business Requirements – likely specifying requirements for the platform operator in delivering services (uptime, support, inclusion of features, etc.)
researchgate.net
.
Technical Requirements – detailing technical standards the Yoma platform must adhere to (could include interoperability standards, data formats, security requirements for the software)
researchgate.net
.
Information Trust Requirements – focusing on security, privacy, and data protection measures (ensuring the platform and processes protect user data, consistent with laws like POPIA/GDPR)
researchgate.net
.
The table below outlines the primary vs. controlled docs in Yoma’s framework: Yoma Governance Framework (“Yoma Rules!”) Components
researchgate.net
researchgate.net
Yoma Governance Document	Description & Notes
Yoma Rules! (Primary Document)	The interim “constitution” of the Yoma ecosystem
researchgate.net
. Defines Yoma’s purpose, scope, objectives, and principles (e.g. inclusion, youth agency). Explains roles (youth participants, opportunity providers, platform operator, etc.) and their rights/responsibilities
researchgate.net
researchgate.net
. Also describes how the rules can be changed (change process) and that revisions must remain ToIP-compliant
researchgate.net
. Importantly, it lists all Controlled Documents in a schedule, ensuring clarity on how the governance is modularized
researchgate.net
.
Glossary (Controlled Doc)	Definitions of Yoma-specific terms and “mental models”
researchgate.net
 (e.g., “yoma member”, “token”, etc.). Using a glossary aligns with ToIP practice and even suggests any new terms should be contributed to the ToIP Terms Wiki for consistency
researchgate.net
.
Risk Assessment (Controlled Doc)	Identifies risks in the Yoma platform and ecosystem
researchgate.net
. Likely covers risks like misuse of tokens, data leaks, etc., and assesses their severity to inform governance decisions. Yoma’s primary doc explicitly ties risk findings to potential rule revisions
researchgate.net
 (if a high risk/harm is identified, the Rules must be updated).
Governance Requirements (Controlled Doc)	Detailed governance processes and role definitions
researchgate.net
. Contains recommendations for governing bodies and decision-making (the primary doc points here for specifics on how power is balanced with youth participants, etc.
researchgate.net
). This doc essentially fleshes out the governance model beyond the high-level principles.
Legal Agreements (Controlled Doc)	The legal terms that participants must agree to
researchgate.net
. Possibly includes a participant Terms of Service or Data Privacy Agreement, ensuring all members contractually commit to Yoma’s rules and privacy protection. Yoma had a goal that by June 2022 all members sign a legally enforceable agreement for privacy
researchgate.net
 – this would be part of this doc.
Governing Party Policies (Controlled Doc)	Policies for those running the governance (admin authority, future governing authority)
researchgate.net
. For example, conflict of interest policy for foundation trustees, guidelines for transparent decision-making, etc., ensuring those in charge are accountable.
Youth Council Charter (Controlled Doc)	A charter establishing a Youth Council
researchgate.net
. Likely outlines how youth representatives are selected, their mandate, and how they influence Yoma’s direction. This reflects Yoma’s emphasis on youth-driven governance, giving an official framework for youth input.
Business Requirements (Controlled Doc)	Requirements for the Yoma platform operator (RLabs) in delivering the service
researchgate.net
. Could include performance metrics, support for multi-language/local communities, open-source commitments, etc., to align the operation with Yoma’s objectives.
Technical Requirements (Controlled Doc)	Specifications and standards for the technical implementation
researchgate.net
. Ensures the platform supports verifiable credentials standards, has necessary security controls, and can interoperate with other systems (possibly following ToIP tech stack recommendations).
Information Trust Requirements (Controlled Doc)	Policies around data security, privacy, and trust (e.g., data minimization, encryption, access control)
researchgate.net
. Given youth data is sensitive, this likely ensures compliance with data protection laws and ethical data use.
Real-World Status: Yoma’s governance framework was piloted in action during its initial rollouts in Africa. RLabs in Cape Town is indeed operating the platform, and youth users have been participating under the Yoma Rules. The inclusion of real contact info and corporate details for RLabs in the governance doc
researchgate.net
 illustrates that this is not a hypothetical framework – it’s tied to actual organizations and legal accountability. The Yoma community has been growing through challenges and programs (for instance, youths earn digital certificates for completing training courses or community projects). The governance framework helped in building trust among stakeholders: feedback indicated that the very process of co-creating the rules with youth increased trust and engagement
researchgate.net
researchgate.net
. Youth were involved in defining the governance model (with final say on key policies), exemplifying inclusive governance
researchgate.net
. Yoma’s approach to versioning and extension is also notable: the primary doc explicitly states conditions for extension – new local Yoma communities can adopt the core rules and add their own extensions (extra rules) as needed, as long as they align with Yoma’s principles
researchgate.net
. This federated model allows scaling to different regions or sub-communities, much like ToIP’s extension mechanism for governance frameworks
researchgate.net
researchgate.net
. It even requires that any governing/admin authority of a Yoma community be a member of the ToIP Foundation
researchgate.net
, reflecting a commitment to keep Yoma aligned with broader ToIP standards and peer review. Legal and Regulatory Alignment: Operating in South Africa, Yoma had to consider local laws (such as the Protection of Personal Information Act, POPIA, and other youth protection regulations). The Yoma Rules’ legal triggers ensure that if any part of the framework conflicts with law, it will be updated
researchgate.net
. Also, since Yoma deals with minors (youth), special care for guardianship and consent is needed – e.g., Yoma doesn’t yet allow children to join without a guardian’s involvement, but notes it as a future possibility requiring framework changes
researchgate.net
researchgate.net
. By explicitly building in these future considerations, Yoma’s framework is adaptive and legally aware. Documentation: Yoma’s governance documents (the primary Yoma Rules and at least some controlled documents) are publicly accessible – the schedule in the document provides links (Google Docs) that were shared for transparency
researchgate.net
researchgate.net
. The Yoma Foundation intended to publish the final governance on their website and indeed commit to openness (“open and transparent to everyone in the community”)
researchgate.net
researchgate.net
. They even set objectives like having the rules widely publicized and ensuring every member knows how rules can be changed and who enforces them
researchgate.net
, underscoring the emphasis on community awareness and accountability. In essence, Yoma’s governance framework is a textbook application of the ToIP metamodel in a social impact context (education/employment). It balances innovative elements (youth tokens, digital CVs, community-led oversight) with robust governance structure (clear documents, legal groundings, risk management). It’s a pioneering example of decentralized governance beyond finance/identity, demonstrating that ToIP-compliant frameworks can be used for empowering communities and aligning diverse stakeholders (NGOs, governments, youth representatives, tech providers) around shared rules. As Yoma continues, its governance model will likely evolve (the “interim” tag suggests it may be refined), but thanks to the modular architecture, it can adapt without losing its foundational principles. This case shows that even relatively new initiatives are taking governance as seriously as technology, using ToIP’s blueprint to ensure longevity and trust.
Cardea (Indicio/SITA Health Credential Network for Travel – Aruba Pilot)
Overview: Cardea is an open-source ecosystem for health credentials, created by Indicio (a leading SSI company) and implemented in partnership with SITA (the global aviation IT provider) and the government of Aruba. It emerged during the COVID-19 pandemic as a solution to enable safe travel by allowing travelers to share certified health information (like COVID test results or vaccination status) in a privacy-preserving, digitally verifiable way
cardea.app
cardea.app
. In 2021, Aruba became a testbed for Cardea: the system was trialed such that a traveler could get a COVID test from a health provider (which issued a verifiable credential), then derive a “safe traveler” credential from it (issued by Aruba’s public health authority), and present this to enter the country without on-arrival testing
cardea.app
cardea.app
. Cardea was contributed to the Linux Foundation Public Health (LFPH) as a project, making it freely available for other jurisdictions to adopt
cardea.app
. Governance & ToIP Principles: While Cardea’s primary focus was on technology (wallet apps, credential exchange, etc.), governance was a crucial component – especially because health entry requirements differ by jurisdiction and change frequently. Instead of publishing a traditional lengthy policy document for travelers, Cardea’s approach to governance was to leverage “machine-readable governance” rules in line with ToIP concepts. In practice, this means the Aruba Public Health Department, acting as the Governing Authority, would publish a governance file (for example, a JSON policy file) encoding the rules for entry: which tests or vaccines are accepted, valid time windows (e.g., test must be within 72 hours), exemptions, etc. All Cardea software agents (the verifier at the airport, the wallet, etc.) would consume this file and automatically enforce those rules
cardea.app
cardea.app
. This governance file essentially functions as a Controlled Document in ToIP terms, albeit in code form rather than prose – it’s a “portable governance framework” that can be distributed to all parties
cardea.app
. By using decentralized identifiers (DIDs) and verifiable credentials, the governance file itself is signed and verifiable as coming from the Aruba government (so verifiers can trust its source)
cardea.app
. The Cardea whitepaper describes this as “the magic of machine readable governance” – rules can be updated quickly across the system as science or regulations change, without relying on everyone to manually catch up with policy changes
cardea.app
cardea.app
. This approach is very much in the spirit of ToIP’s goal to combine human accountability with cryptographic assurance
trustoverip.org
 – the government sets the policy (human decision) and then it’s executed in a cryptographically verifiable, automated way by software. In terms of Primary Document, Cardea did not publish a single human-readable governance charter akin to Sovrin’s; however, we can consider that Aruba’s public health protocols (and agreements between SITA/Indicio and Aruba) served as the primary policy layer, and the controlled documents are the machine-readable governance files and technical trust criteria distributed to ecosystem participants. Indicio’s implementation followed ToIP guidance: every governed Cardea ecosystem needs a governing authority that issues trust criteria (the rules that wallets/verifiers use) and a trust registry listing which issuers are authoritative
cardea.app
cardea.app
. In Aruba’s case, the trust registry would include that Aruba’s health department trusts certain labs or vaccine issuers, etc., and that was part of the Cardea governance configuration. Real Deployment: Cardea’s Aruba trials in 2021 demonstrated real-world success:
In the first pilot (April 2021), Aruba accepted health credentials issued overseas (by labs/Hospital in the US) and used them to generate a local “Trusted Traveler” credential for island entry
cardea.app
. It proved that “a credential issued by a medical provider was verifiable by the government and the government’s derivative credential could be verified by hospitality venues” on the island
cardea.app
. This established the basic trust loop: foreign lab -> Aruba government -> local verifiers, all through decentralized credentials.
A second pilot (Dec 2021) specifically focused on machine-readable governance: the system automatically assessed who could enter based on the current rules (which tests/vaccines are valid, time windows) without human decision at the border
cardea.app
. Travelers could be pre-cleared before departure by this system, which was a major efficiency gain
cardea.app
. Indeed, travelers from the US/Canada got tested before flying and arrived with all digital proofs such that Aruba didn’t need to test them on arrival
cardea.app
.
The success of this project earned SITA a KuppingerCole European Identity & Cloud Conference award in May 2022 for innovative use of verifiable credentials
cardea.app
 – showing industry recognition of this ToIP-aligned trust solution.
Governing Authority & Legalities: The government of Aruba (especially its Department of Public Health) was the de facto governing authority for that implementation. This means Cardea had to align with Aruba’s public health regulations and data protection laws. One advantage of Cardea’s approach was privacy: health data was kept in the user’s credential wallet and not centralized, addressing data minimization principles. Also, by using verifiable credentials, only yes/no or relevant info was shared, reducing exposure of personal data to verifiers (e.g., a hotel just learned that “this credential is valid per government rules” without seeing the actual medical details). The legal agreements in this ecosystem likely included an understanding or policy between Aruba and SITA/Indicio for operating the system, and terms of use for travelers (perhaps included when obtaining the digital credential via an app). Additionally, Cardea’s open-source license (under LFPH) provides a governance baseline for any adopter. Cardea’s governance design shows a slightly different angle of ToIP compliance: it highlights the concept of “governance as code”. The trust framework was not just a static PDF; it was also encoded in metadata and software that all participants’ devices could use. In ToIP terms, this is complementary to the Governance Metamodel: you still have the Primary Document (the policy describing what the rules are) and Controlled Documents (the lists of trusted issuers, the logic rules, etc.), but you also provide a digital artifact (governance file) that implements those rules in a standardized way (e.g., a common JSON-LD format). This approach is likely a harbinger of future governance frameworks where controlled documents will have both a human-readable and machine-readable form. Documentation: Indicio published a Cardea white paper V1.0 (June 2022) which outlines the ecosystem and specifically discusses governance and trust architecture
cardea.app
cardea.app
. LFPH’s Cardea project page also links to code and documentation (though not a formal governance doc, since each deployment might differ). However, from the white paper and other sources, it’s evident Cardea used many ToIP building blocks (DID communications, trust registries in line with emerging ToIP specs, etc.). In summary, Cardea is an example of a health and travel credential framework that embraced ToIP governance principles in practice. It had a clear governing authority (a national health department) working in concert with private sector partners, it delineated roles (issuers, verifiers, holders) with a trust registry and rules, and it made those rules both human-comprehensible and machine-executable
cardea.app
. Its success in Aruba and subsequent reuse in other contexts (Cardea has since been proposed for other health credential needs) demonstrate that ToIP-aligned governance can be operationalized quickly to meet urgent needs (like pandemic response) while preserving privacy and compliance. This real-world deployment avoided being “crypto-native” for its own sake – instead, it integrated with government processes and showed a path for modernizing public health protocols through decentralized trust.
Lumedic Exchange Trust Framework (Patient-Centric Health Data in the US)
Overview: Lumedic Exchange is a coalition and network in the United States focused on patient-centric healthcare data exchange using verifiable credentials. Launched in late 2020, the Lumedic Exchange brought together healthcare providers (e.g. Providence Health), technology companies (Lumedic, which is a health tech company; Mastercard; and others), and insurance/payer organizations to create a common digital identity and trust framework for health information
cambiahealth.com
. The impetus was to streamline processes like patient check-ins, insurance verification, and sharing of test results, which are often manual and siloed, by giving patients control of their own health credentials. The Exchange’s vision is that a patient can hold verifiable credentials for things like insurance coverage, IDs, vaccination or lab results, and present them easily to any clinic or hospital – reducing administrative burdens and errors
cambiahealth.com
cambiahealth.com
. ToIP Alignment: From the outset, the Lumedic Exchange declared that it is “building on existing cross-industry collaboration on digital identity, such as the recent launch of the Trust Over IP (ToIP) Foundation and the W3C’s specifications”
cambiahealth.com
. Crucially, the founding members stated that the initiative “begins with a governance framework to ensure the ability to use common rules, regardless of the healthcare provider, payer or technology partner.”
cambiahealth.com
. This indicates that a trust framework or governance framework was the first deliverable of the coalition – a recognition that technology alone (like W3C Verifiable Credentials) needed to be underpinned by policy agreements among participants. While the full text of the Lumedic Exchange governance framework is not publicly available (it may have been an internal document or later published via the ToIP Foundation or DIACC), we know from communications that it likely followed the ToIP structure:
A Primary Document outlining the shared “digital identity principles” and governance structure of the Exchange
cambiahealth.com
. This would include principles like patient control, privacy, interoperability, and outline roles (e.g., Issuer – a hospital or lab issuing credentials; Holder – the patient; Verifier – a hospital checking credentials; plus a Governing Authority for the network). It also had to cover how members (participants) join and what rules they agree to (for trust and liability).
Several Controlled Documents or sections specifying common rules and standards: for example, credential schema requirements (to ensure one provider’s credentials can be understood by another’s systems), privacy and consent policies (given HIPAA and other laws, how data is handled is critical), and security requirements for wallets and systems. It likely also included trust assurance criteria (how to certify that a hospital’s credential issuance system is trustworthy) and legal agreements among members (perhaps a membership agreement or data sharing agreement).
The Lumedic Exchange work aligns with ToIP’s layered approach: it leverages the technical standards at ToIP’s lower half (W3C specs for VC, DIDComm messaging, etc.) and simultaneously builds the governance layer (policies allowing cross-organizational trust). For instance, Mastercard’s involvement suggests a perspective on security and possibly using their trust services experience, and Providence brings the healthcare regulatory perspective – combining these into a trust framework requires reconciling different regulations and enterprise policies, which is exactly what a governance framework does. Real-world Progress: Providence Health (a large hospital network) piloted the exchange concept by using it to deliver COVID-19 test results as verifiable credentials to patients, who could then share them for workplace or travel requirements
cambiahealth.com
. The initial use case thus overlapped with pandemic needs, but the exchange’s goals go beyond, into general patient identity management. By having this trust framework, any provider or insurer joining the Exchange agrees on how identity and health info will be managed. This prevents fragmentation (each hospital doing its own thing) and ensures mutual recognition of credentials across institutions. Governance Authority: The Lumedic Exchange is effectively a consortium governance model. Lumedic, as a company (a subsidiary of Providence at the time), provided technology and possibly acted as a secretariat. But decisions were likely governed by a steering committee of members. They openly invited more companies and non-profits to join and contribute expertise (including patient advocacy groups, etc.)
cambiahealth.com
. So the governing authority might be a multi-stakeholder council or the founding members collectively. There might not be a single legal entity as the “Exchange Authority” – or if there is, it could be Lumedic itself facilitating it under agreed bylaws. Legal and Regulatory: Healthcare data is heavily regulated (e.g., HIPAA in the U.S.). The governance framework therefore had to ensure compliance – for example, defining that credentials shared by patients are at the patient’s discretion (which is HIPAA compliant as patient-directed sharing, as opposed to hospitals exchanging data among themselves without consent). The framework’s emphasis on patient control inherently supports compliance because it gives patients agency to share or not share data
cambiahealth.com
cambiahealth.com
. However, it likely also outlines responsibilities: e.g., if a patient shares a credential, the receiver (verifier) must treat it under the same privacy protections as if it came through traditional means. Also, participants would need to ensure data security in their implementations, for which the governance might set minimum requirements. Transparency: While not a government project, the Lumedic Exchange signaled an intention to eventually publish its standards and framework openly. A podcast with Lumedic’s leaders indicated that they “intend to publish [the] trust framework and credential rules” for industry adoption
northernblock.io
. Moreover, in early 2021, the Trust Over IP Foundation announced a “Cross-Industry Coalition Advances Digital Trust Standards” which included Lumedic, Mastercard, etc., where ToIP’s dual-stack model was referenced
linuxfoundation.org
. That suggests the Lumedic Exchange governance ideas were feeding into or aligning with ToIP deliverables. It’s possible that as of 2022, parts of the framework were contributed to ToIP working groups or to DIACC (Canada’s Digital ID and Authentication Council, since Cambia (Lumedic’s parent) operates in the US/Canada). In summary, the Lumedic Exchange serves as a concrete example in the healthcare sector of a governance framework built on ToIP principles. It shows the importance of interoperability across organizations – by having a common governance framework, a hospital in one state can trust a credential issued by a clinic in another, because both followed the same ruleset (for identity proofing, credential format, etc.). It also underscores the focus on real-world implementation: the effort was tied to immediate improvements in patient experience (less paperwork, faster processing) and reducing provider workloads, not just theoretical benefits. With major companies and health providers involved, the Lumedic Exchange highlights how ToIP’s governance architecture can be applied to modernize existing systems (health IT) in a way that respects privacy, law, and user empowerment. It’s a bridge between the healthcare industry and the emerging decentralized identity world, and its governance framework is the critical layer ensuring that this bridge is trustworthy. The project continues to influence standards and likely will align with government digital identity trust frameworks as those develop, demonstrating ToIP’s relevance to public-private collaboration in sensitive domains like health.
Conclusion: The above examples – ranging from global identity networks (Sovrin, vLEI) to public health and travel systems (Good Health Pass, Cardea) to social impact platforms (Yoma) and healthcare data exchanges (Lumedic) – collectively illustrate the versatility and importance of the ToIP Governance Metamodel in real-world deployments. Each governance framework adheres to the Primary + Controlled Documents architecture, ensuring clarity in structure and the ability to update parts of the framework without breaking the whole. All have identified governing authorities or councils to enforce and evolve the rules (be it a foundation, a government agency, or a consortium board), grounding the frameworks in legal reality rather than leaving them as self-governing code. They also each handle legal and regulatory compliance within their design – from Sovrin’s GDPR-aligned agreements
sovrin.org
, to Yoma’s adaptation to South African law
researchgate.net
, to Cardea’s encoding of public health regulations
cardea.app
. Moreover, these frameworks publish their governance documents or at least key parts of them, aligning with ToIP’s emphasis on transparency and trust through openness. By examining these cases, it’s evident that ToIP-compliant governance frameworks are no longer theoretical – they are guiding real projects that involve governments, standards bodies, private sector leaders, and end-users. Whether the goal is to enable decentralized identity, improve travel safety, empower youth, or streamline healthcare, using the ToIP Governance Metamodel has provided a consistent blueprint for tackling the “human trust” layer of technology deployments. This ensures that innovations not only rely on cryptography and code, but also on clear agreements and accountabilities that make ecosystems trustworthy and sustainable. Each example continues to evolve, and as they do, the modular governance approach will allow them to integrate new requirements (like new laws, new technologies, or scaling to new regions) with relative ease. This is the power of the ToIP metamodel in action: enabling Internet-scale trust by marrying flexible governance design with real-world institutional requirements
trustoverip.org
trustoverip.org
. Sources:
Sovrin Governance Framework V3.1 – Sovrin Foundation
sovrin.org
sovrin.org
sovrin.org
ToIP Press Release on Governance Framework Specifications (Feb 2022)
trustoverip.org
trustoverip.org
GLEIF announcement – vLEI Governance Framework based on ToIP Metamodel
trustoverip.org
gleif.org
GLEIF vLEI Ecosystem Governance Framework – GLEIF documentation
gleif.org
gleif.org
Good Health Pass Interoperability Blueprint & Glossary – ToIP/ID2020
id2020.org
id2020.org
Yoma Rules! Interim Governance Framework – Yoma Foundation/ToIP
researchgate.net
researchgate.net
researchgate.net
Cardea White Paper – Indicio (LFPH Cardea Project)
cardea.app
cardea.app
Lumedic Exchange Press Release – Cambia Health (Nov 2020)
cambiahealth.com
cambiahealth.com
Linux Foundation Public Health – GCCN and Good Health Pass integration
lfph.io
lfph.io






情報源



選択されていません選択されていません
ChatGPT の回答は必ずしも正しいとは限りません。重要な情報は確認するようにしてください。

Examples of ToIP Metamodel-Compliant Governance Frameworks
The Trust over IP (ToIP) Governance Metamodel defines a standardized modular structure for digital trust governance frameworks. In a ToIP-aligned framework, a Primary Governance Document serves as the “constitution” or master document, and it is supported by multiple Controlled Documents (subordinate documents) that specify detailed policies, requirements, and agreements
trustoverip.org
trustoverip.org
. This approach ensures that governance rules are clear, maintainable, and adaptable, with each controlled document focusing on a specific domain (e.g. trust assurance, technical requirements, legal agreements, etc.). Below, we present several real-world governance frameworks – spanning finance, digital identity, health, education, and public services – that have been designed and (in most cases) implemented according to the ToIP Governance Metamodel. For each, we highlight the ToIP-compliant structure (Primary vs. Controlled documents), the use case and scope, the governing authority and legal considerations, the availability of documentation, and the status of real-world adoption. Major examples include a comparison table of their governance documents.
Sovrin Governance Framework (Global Self-Sovereign Identity Network)
Overview: The Sovrin Governance Framework (SGF) governs the Sovrin Network – a global public utility for self-sovereign identity (SSI). Sovrin was one of the early decentralized identity networks and its governance framework has served as a model for ToIP. The SGF is explicitly the “legal foundation” of the Sovrin Network
sovrin.org
. It is maintained by the non-profit Sovrin Foundation (governing authority), with a Board of Trustees approving each new version
sovrin.org
. Sovrin’s mission is to enable trustworthy digital identity for all, and the SGF sets out the policies, principles, and processes that participants (Stewards, Trustees, Transaction Endorsers, etc.) must follow to operate the Sovrin ledger and ecosystem. ToIP Alignment – Primary & Controlled Documents: Sovrin’s framework is highly aligned with the ToIP metamodel, featuring a clear primary document and numerous controlled documents. The Primary Governance Document (sometimes called the “Sovrin Governance Framework” or SGF Master Document) acts as the “constitution” – defining Sovrin’s purpose, principles, and high-level policies, and referencing all other documents
sovrin.org
. Under this primary document, Controlled Documents are organized into several categories, each maintained by the relevant governing bodies or task groups. The SGF v3.1 documentation structure (approved by Sovrin’s Board) is summarized below
sovrin.org
sovrin.org
: Sovrin Governance Framework Components (v3.1)
sovrin.org
sovrin.org
Document	Description / Role
Primary Governance Document: Sovrin Governance Framework V3.1 (Master Document)	The master “constitution” of Sovrin. Defines the network’s purpose, principles, governance model, and it lists and links to all Controlled Documents (see Appendix A of the SGF)
sovrin.org
. This primary doc ensures all participants agree to the fundamental rules.
Sovrin Glossary (Controlled Doc)	A comprehensive glossary of over 250 terms used across all Sovrin documents
sovrin.org
. By centralizing terminology, it ensures consistency in interpretation of the framework.
Trust Assurance Framework (Controlled Doc)	Defines criteria and processes for assessing conformance of Sovrin actors (e.g. Stewards, Trustees) to the policies of the SGF
sovrin.org
. This is essentially the audit and certification policy module.
Legal Agreements (Controlled Docs)	A set of six legal contracts/MOUs that governed parties must sign with the Sovrin Foundation
sovrin.org
. These include the Steward Agreement, Transaction Author Agreement, Transaction Endorser Agreement, and related Data Processing Agreements to comply with regulations like GDPR
sovrin.org
. Each legal agreement defines the rights and obligations of a specific role (e.g., Stewards operating network nodes, Transaction Endorsers writing to the ledger).
Operational Policies (Controlled Docs)	A suite of policy documents governing specific operational areas
sovrin.org
. For example: Governing Body Policies (rules for Sovrin Foundation’s own bodies)
sovrin.org
, Ledger Access Policies (rules for reading/writing Sovrin Ledger)
sovrin.org
, Steward Business Policies and Steward Technical Policies (requirements for node operation and security)
sovrin.org
, Transaction Endorser Policies, Economic Policies (fees, incentives, compliance)
sovrin.org
, and Trust Mark Policy (use of Sovrin trustmark/logo)
sovrin.org
. These controlled documents allow different aspects of network governance to be updated independently under the authority of relevant Sovrin committees.
Sovrin’s governance documents are public and open for community comment. The Sovrin Foundation hosts living documents (e.g. Google Docs versions) for each part of the SGF, allowing stakeholders to provide feedback
sovrin.org
. This transparent, inclusive approach reflects the ToIP principle of human accountability at scale. The existence of a real governing authority (Sovrin Foundation) and legal enforceability of certain policies is notable – e.g., Stewards must sign the Steward Agreement and Data Processing Agreement (addressing privacy laws like GDPR) before operating a node
sovrin.org
. Thus, the SGF not only adheres to ToIP’s structural metamodel but also demonstrates practical implementation: it has been used to onboard dozens of Stewards worldwide and to govern live network operations. The framework has evolved through several versions (incorporating lessons learned and community input), illustrating how a Primary/Controlled document architecture supports iterative governance improvement. Use and Adoption: Sovrin was one of the first decentralized identity networks to be deployed in the real world. It reached a network of Stewards across multiple continents (including banks, NGOs, companies, and government agencies) that ran the Sovrin ledger as a public utility for verifiable credentials. Pilots built on Sovrin issued credentials for self-sovereign identity use cases (e.g. digital permanent resident cards, educational certificates). The SGF’s policies (e.g. the Transaction Author Agreement) were practically invoked to manage network transactions and ensure compliance (for instance, requiring that any ledger write must be signed to indicate acceptance of Sovrin’s governance terms). In summary, Sovrin’s governance framework is a flagship example of ToIP metamodel compliance – with a clearly delineated governance architecture of primary and controlled documents, a functioning governing authority and administering authorities (the Foundation and its Stewards), publicly available documentation, and alignment to legal requirements for data protection and trust
sovrin.org
. Image: High-level document architecture of the Sovrin Governance Framework, showing the Primary Governance Document (“Sovrin Governance Framework”) at the center and various categories of Controlled Documents (legal agreements, policies, glossary, etc.) branching out
sovrin.org
sovrin.org
. This modular structure allows each piece to be managed and updated separately while all remain under the umbrella of the primary governance charter. Figure: Sovrin Governance Framework document structure (Primary & Controlled Documents)
sovrin.org
sovrin.org
.
GLEIF vLEI Ecosystem Governance Framework (Global Legal Entity ID Credentials)
Overview: The verifiable LEI (vLEI) Ecosystem Governance Framework (EGF) is a governance framework created by the Global Legal Entity Identifier Foundation (GLEIF) for a new global system of digital organizational identities. GLEIF (the body that administers the worldwide LEI system for legal entities) launched the vLEI initiative to provide a cryptographically verifiable counterpart to the traditional 20-digit LEI codes
trustoverip.org
. A vLEI is essentially a verifiable credential that represents an organization’s identity (LEI) and can also bind persons in roles to that organization (through role-based vLEI credentials)
trustoverip.org
. This system enables automated, trustable identification of companies and authorized representatives (signatories, officers, etc.) in digital interactions across industries. The vLEI ecosystem is globally scoped – involving GLEIF, accredited Qualified vLEI Issuers (e.g., trusted institutions that can issue vLEI credentials to companies), and the companies and persons who receive and use those credentials. ToIP Alignment – Primary & Controlled Documents: The vLEI Governance Framework was designed from the start to conform to the ToIP Governance Metamodel. GLEIF participated in ToIP’s Governance Stack Working Group and contributed to the development of the Governance Metamodel specification
trustoverip.org
. The resulting vLEI EGF is described by GLEIF as “created in full accordance with standards and recommendations of the Trust over IP Foundation... the most comprehensive Governance Framework developed based on the ToIP Governance Framework Metamodel.”
gleif.org
. Consistent with ToIP principles, the vLEI governance documentation is modular and extensive, comprising a Primary Document plus a suite of Controlled Documents covering general requirements, trust assurance, risk, technical specs, and multiple credential-specific governance rules. The high-level breakdown is as follows:
Primary Governance Document: “verifiable LEI (vLEI) Ecosystem Governance Framework Primary Document” – the master document of the vLEI ecosystem
gleif.org
. It outlines the scope, purpose, governance structures, and enumerates all other documents in the framework. GLEIF recommends readers start here as it provides context for how the whole ecosystem operates
gleif.org
. The Primary Doc establishes GLEIF itself as the governing authority for the vLEI ecosystem and describes the services GLEIF provides (e.g., operating the cryptographic trust infrastructure, communications platform, and the Qualification Program for issuers)
gleif.org
. It also defines at high level the roles of participants (GLEIF, Qualified vLEI Issuers, Legal Entities, persons in roles) and how the governance is administered.
Controlled Documents: The vLEI EGF has a large number of controlled documents, reflecting the complex requirements of a global multi-tier trust ecosystem. These documents are organized into logical groups, similar to layer-specific modules:
Governance Requirements & Business Requirements: Documents that lay out the policies and rules governing the ecosystem at a high level (e.g., governance principles, membership rules, business/operational processes). For vLEI, GLEIF has separate Governance Requirements and Business Requirements controlled docs, which were first published in 2022
gleif.org
gleif.org
.
Trust Assurance and Risk: A Trust Assurance Framework controlled document specifies how compliance with all the “MUST” policies in other docs will be assessed and certified
gleif.org
. In other words, it details the audits or oversight processes to ensure issuers and participants meet the required standards. A Risk Assessment document identifies and evaluates risks in the vLEI ecosystem (security risks, operational risks, etc.) and maps them to mitigation policies
gleif.org
. These allow proactive management of threats to trust.
Technical Requirements: Several technical controlled documents define the technical architecture and standards used. In vLEI’s case, there are Technical Requirements (Part 1: KERI Infrastructure, Part 2: vLEI Credentials, Part 3: Credential Schema Registry) – these cover how the underlying DID/identifier system works (vLEI uses KERI, a blockchain-less key event system), the technical specifications for credential formats and verification, and the schema registry for vLEI credential data models
gleif.org
gleif.org
. By separating technical specs, the framework can update technology details without altering the core governance policies.
Glossary: Like other ToIP GFs, vLEI has a Glossary controlled document aggregating all defined terms and abbreviations used across the framework
gleif.org
. This ensures everyone interprets the documents consistently and is particularly important in a multi-stakeholder, cross-jurisdictional context like vLEI.
Credential-Specific Frameworks: Uniquely, the vLEI governance includes individual Credential Governance Frameworks for each type of vLEI credential issued in the ecosystem
gleif.org
. Because vLEI involves a chain of credentials (from GLEIF to Qualified Issuers to Legal Entities to Persons), each with different semantics and issuers, GLEIF defined a framework document for each credential type:
The GLEIF Identifier Governance Framework (for GLEIF’s own root identifiers)
gleif.org
.
The Qualified vLEI Issuer (QVI) Credential Governance Framework (covers how QVI organizations are identified and how they issue the QVI credential proving a company is an authorized issuer)
gleif.org
.
The Legal Entity vLEI Credential Framework (policies for issuing a Legal Entity’s base credential, binding its LEI to a public key)
gleif.org
.
The Qualified vLEI Issuer Authorization Credential Framework (rules for credentials that a Legal Entity uses to authorize a QVI to issue its role credentials)
gleif.org
.
The Official Organizational Role vLEI Credential Framework (rules for credentials that certify an officer of the company – e.g., CEO, CFO – in an official role, issued by a QVI)
gleif.org
.
The Engagement Context Role vLEI Credential Framework (rules for more context-specific roles a Legal Entity can issue itself or via a QVI, for example, an employee acting in a project role)
gleif.org
.
Each of these frameworks specifies the eligibility, issuance, verification and revocation policies for that credential type, as well as the data fields and schema reference for the credential
gleif.org
gleif.org
. In effect, they are detailed controlled documents ensuring each credential in the ecosystem is governed properly. This modularization is a direct application of ToIP’s recommendation to delegate specific policies to where they fit best
trustoverip.org
 – here, credential rules are separate yet linked to the primary ecosystem governance.
Legal Agreements: To enforce the framework, vLEI includes formal legal agreements between GLEIF and the Qualified vLEI Issuers. The main one is the vLEI Issuer Qualification Agreement, which outlines the obligations of an issuer seeking to become or remain qualified
gleif.org
. Attached to it are multiple Appendices (Appendix 1: NDA, Appendix 2: Qualification Program Manual, Appendix 3: Checklist, Appendix 4: Contact Details, Appendix 5: Service Level Agreement, etc.)
gleif.org
. These documents ensure that all issuers legally commit to the trust standards and can be held accountable. There are also Terms of Use for the vLEI Trustmark (logo) and standard contract terms between a QVI and the Legal Entities they serve
gleif.org
 – further ensuring clarity in legal responsibilities.
For clarity, the table below summarizes the key components of the vLEI Governance Framework and their ToIP-aligned roles: vLEI Ecosystem Governance Framework – Key Documents
gleif.org
gleif.org
Governance Document	Purpose / Description
Primary EGF Document (vLEI EGF v3.0)	Master governance document for the entire vLEI ecosystem
gleif.org
. Describes governance structure, roles (GLEIF, issuers, etc.), high-level policies, and references all Controlled Documents. It’s the starting point for understanding the ecosystem and is versioned (v3.0 as of Aug 2023) as the framework evolves
gleif.org
.
Glossary (Controlled Doc)	Central definitions of terms across all vLEI docs
gleif.org
 (e.g. definitions of each role, credential type, technical terms). Ensures a common vocabulary for all participants.
Governance Requirements (Controlled Doc) &
Business Requirements (Controlled Doc)	Broad policies for governance and operations of the ecosystem (e.g. principles, participant onboarding process, general rules of conduct). These were first published at v1.0 in Dec 2022
gleif.org
. They capture the non-technical, business and legal policies that apply ecosystem-wide.
Trust Assurance Framework (Controlled Doc) &
Risk Assessment (Controlled Doc)	Trust Assurance Framework specifies how compliance will be evaluated and certified for participants (audit mechanisms, conformance assessment for issuers)
gleif.org
. Risk Assessment identifies key risks (security, privacy, operational risks in vLEI ecosystem) and informs risk mitigation policies
gleif.org
.
Technical Requirements (Parts 1–3) (Controlled Docs)	Detailed technical specifications for the vLEI infrastructure. Part 1 covers the KERI decentralized identifier infrastructure that vLEI uses (autonomic identifier system)
gleif.org
. Part 2 covers vLEI credential format and cryptographic protocols. Part 3 covers the schema registry for credentials
gleif.org
. These ensure the system’s technical interoperability and security measures are well-defined.
Credential Governance Frameworks (Controlled Docs)	Separate governance specs for each credential type in the ecosystem. Examples: GLEIF AID Framework, QVI Credential Governance, Legal Entity vLEI Credential Framework, Role Credential Frameworks for Official Roles and Engagement Roles
gleif.org
gleif.org
. Each defines how that credential is issued/managed (e.g., a QVI must follow the QVI Credential Framework to issue a Legal Entity vLEI to a company)
gleif.org
gleif.org
. This modular approach is crucial due to the chain-of-trust model of vLEI credentials.
Issuer Qualification Agreement (Legal Controlled Doc) & Appendices	The primary legal agreement that a prospective Qualified vLEI Issuer signs with GLEIF
gleif.org
. It sets the contractual terms for issuers (liabilities, performance standards, trust obligations). Appendices include NDA, an operational manual for the qualification program, SLAs, etc.
gleif.org
, which are binding components of the agreement. This ensures a legally enforceable governance layer – issuers that don’t comply can lose their qualified status.
Trustmark Terms & Conditions (Legal Doc)	Rules for using the vLEI trustmark (logo) by qualified issuers
gleif.org
, and standard terms for agreements between issuers and the legal entities they issue credentials to (clarifying liabilities and roles). These protect the integrity and proper use of vLEI branding and clarify downstream legal relationships.
Real-World Implementation: The vLEI Governance Framework is not just theoretical; it has been actively implemented by GLEIF. GLEIF began piloting vLEI issuance in 2021–2022 and by 2023 had issued vLEI credentials to a group of Qualified vLEI Issuers (including accreditation bodies, digital identity vendors, etc.) as initial participants in the ecosystem. The framework’s current version history (as shown in GLEIF’s documentation) indicates iterative development and updates through April 2025
gleif.org
 – for example, new versions of credential frameworks and trust assurance docs were released as the ecosystem expanded. GLEIF serves as the Governing Authority and also the root “trust anchor” of the system (they hold the root cryptographic keys and ultimately can authorize issuers)
trustoverip.org
. This governance design allows automated yet accountable trust: any vLEI credential can be cryptographically verified back to GLEIF’s root of trust (ensuring it’s traceable to an official LEI)
trustoverip.org
, while the policies in the EGF ensure that issuers and credentials meet rigorous standards (gleaned from the established LEI system processes). From a legal and compliance perspective, the vLEI framework addresses jurisdictional trust issues: by tying into the existing LEI system, it carries recognition from financial regulators worldwide, and the controlled documents include provisions for data protection, audit, and participant vetting. GLEIF’s adoption of the ToIP governance model shows how even high-stakes financial identity systems can embrace decentralized governance: the modular controlled documents allow inclusion of new regulations or technical standards without overhauling the entire framework, and the clear assignment of roles (GLEIF vs. issuers vs. organizations) provides accountability. The vLEI EGF documentation is publicly accessible on GLEIF’s website and was released alongside press announcements and an eBook explaining the framework
gleif.org
. This transparency aligns with ToIP’s emphasis on publishability and discoverability of governance artifacts (each document even has a DID for identification per ToIP specs, and is digitally signed by GLEIF for authenticity
trustoverip.org
trustoverip.org
). In summary, the GLEIF vLEI Ecosystem Governance Framework stands as a state-of-the-art example of ToIP Metamodel compliance. It demonstrates a comprehensive, multi-layered governance stack in action – combining human governance (contracts, committees, qualification processes) with machine-readable governance (DID-based trust roots and schemas), all within a Primary/Controlled document architecture. This framework is enabling a new globally trusted system for digital business identities, showing how ToIP governance principles can meet real-world needs in the financial and regulatory domain.
Good Health Pass Ecosystem Governance Framework (Global Health/Travel Credentials)
Overview: The Good Health Pass (GHP) Ecosystem Governance Framework was developed as part of the Good Health Pass Collaborative, a cross-sector initiative launched in 2021 to restore safe international travel during the COVID-19 pandemic. The collaborative – convened by ID2020 with stakeholders from the travel industry, health sector, technology companies, and NGOs – recognized that a patchwork of digital health certificate systems was emerging worldwide, risking interoperability and privacy issues
lfph.io
lfph.io
. To address this, they created the Good Health Pass Interoperability Blueprint (published August 2021) as a comprehensive set of recommendations for globally interoperable and privacy-protective health credential systems
trustoverip.org
. This Blueprint, effectively the primary governance document for Good Health Pass, covers everything from technical standards (credential formats, protocols) to trust frameworks (how to establish cross-border trust and mutual recognition of credentials) and user experience guidelines. The GHP Blueprint’s scope is broad – it’s not one country or one system, but a template that any “digital health pass” ecosystem (air travel, event entry, etc.) could adopt to ensure their credentials could be accepted anywhere in the world. ToIP Alignment – Primary & Controlled Documents: The GHP Collaborative explicitly aligned its governance recommendations with the ToIP model. In ToIP terms, the output of the collaborative is an “Ecosystem Governance Framework” (EGF) for health passes
id2020.org
. The Primary Document of this EGF is the Good Health Pass Interoperability Blueprint v1.0.0
trustoverip.org
, which lays out the overarching problem statement (“reopening global travel”), principles, and the detailed recommendations across all relevant domains (trust registries, credential formats, security, privacy, user consent, etc.). Supporting this, the GHP EGF includes Controlled Documents such as the GHP Glossary and various addenda. For example, the GHP Glossary is explicitly labeled a controlled document of the Good Health Pass Ecosystem Governance Framework
id2020.org
. It defines terms like “Good Health Pass community,” “Good Health Pass-compliant,” etc., to ensure consistency across all Blueprint readers
id2020.org
id2020.org
. Another controlled document is the Guardianship Addendum (an extension to address how to handle scenarios where a traveler cannot manage their own credential, e.g. minors or dependent adults). This Addendum was developed to be consistent with the Blueprint and effectively serves as a controlled document focusing on that special topic
trustoverip.org
trustoverip.org
. While the Blueprint itself is a large document (160+ pages covering multi-faceted guidance), it is structured in sections that mirror governance considerations – for instance, sections on Trust Model and Governance (outlining how a governing authority and trust registries should operate), Privacy and Data Protection, User Experience, etc. In a ToIP-oriented fashion, the Blueprint suggests that any implementation following it should create a formal governance framework divided into a primary policy document and subordinate specs/policies
id2020.org
. It states: “In governance frameworks that follow the ToIP governance metamodel, a governance framework is divided into a primary document and a set of controlled documents”
id2020.org
. This guidance is aimed at governments or alliances implementing health pass systems – encouraging them to adopt the modular governance approach. The Blueprint itself thus acts as a template EGF for others. Governing Authority and Legal Considerations: As a blueprint/recommendation, the Good Health Pass EGF did not immediately create a new operational authority; however, it did propose establishing a “Good Health Pass Foundation” as the official Governing Authority to oversee the ecosystem long-term
id2020.org
. This indicates that any ecosystem adopting the GHP rules would ideally have a responsible legal entity at the helm (which could be that foundation or existing bodies like WHO or IATA in travel). The presence of a governing authority is essential for trust assurance – e.g., to run trust registries of issuers or to certify solutions as “Good Health Pass-compliant”
id2020.org
id2020.org
. The Blueprint emphasizes legal interoperability and data protection: it calls out compliance with privacy regulations (GDPR and others) and even touches on the need for reciprocal agreements or policies between jurisdictions to accept each other’s health passes. While it’s not a law itself, it provides a governance template that can be referenced in policy or procurement requirements, thus linking to legal frameworks indirectly. Adoption and Implementation: The Good Health Pass Blueprint quickly influenced real-world projects. For instance, the Linux Foundation Public Health (LFPH) leveraged the GHP recommendations in creating the Global COVID Certificate Network (GCCN) in mid-2021
lfph.io
lfph.io
. GCCN aimed to operationalize a trust registry network and governance guidance for cross-border vaccine/test certificate exchange, using GHP’s trust architecture proposals
lfph.io
lfph.io
. LFPH incorporated GHP’s governance templates (providing a “governance framework template” and implementation guides to governments)
lfph.io
lfph.io
. Additionally, existing open-source projects like Cardea and MedCreds (health credential systems) updated their designs to follow the GHP Blueprint
lfph.io
. Some national and regional efforts (like the EU Digital COVID Certificate and various country apps) aligned partly with these best practices, and the Blueprint was cited as a reference in policy discussions (e.g., by the U.S. and EU experts). It’s worth noting that because GHP was a response to an emergent crisis, it focused on broad consensus and speed. The governance metamodel helped bring clarity and structure – even if an implementing entity didn’t adopt every controlled document explicitly, the concept of having a primary policy and modular guidelines proved useful. For example, one outcome was that many COVID pass systems created “trust frameworks” or participation rules documents that mirrored the GHP’s suggestions (listing who can issue, what data standards must be followed, etc.), effectively serving as primary governance documents, with technical specs as controlled documents. Documentation and Transparency: All Good Health Pass documents were made public. The Blueprint v1.0 is freely downloadable
trustoverip.org
, and so is the Principles Paper that preceded it
lfph.io
. The Guardianship Addendum (v0.9) was approved by the ToIP Steering Committee and published openly
trustoverip.org
. This means implementers and researchers worldwide can consult the GHP EGF. The GHP Glossary and other pieces are embedded in the Blueprint. In summary, the Good Health Pass Ecosystem Governance Framework is an example of a cross-sector governance blueprint following ToIP’s modular structure. It shows the metamodel’s flexibility: an ecosystem governance framework can be created not just for a single network or product, but for interoperability across many systems. By clearly separating core principles (primary doc) from detailed controlled docs (like glossaries, technical specs, and special topics), the GHP initiative provided a roadmap for governance that multiple projects could adopt. Its legacy is seen in subsequent health credential governance efforts that prioritized trust, privacy, and accountability in a ToIP-aligned way.
Yoma Ecosystem Governance Framework (“Yoma Rules!” for Youth Empowerment)
Overview: Yoma (Youth Agency Marketplace) is a digital ecosystem aimed at empowering youth by connecting them with education, employment, and social impact opportunities. Its mission is to enable young people (especially in Africa and globally) to build their futures through skill-building experiences, internships, projects, and to earn verifiable credentials and even token rewards for their achievements
researchgate.net
researchgate.net
. The Yoma platform allows “Digital CVs” for youth – aggregating their verified accomplishments – and an opportunities marketplace where NGOs, governments, or companies can offer training, jobs, or tasks
researchgate.net
researchgate.net
. Yoma is backed by organizations like UNICEF (Generation Unlimited), GIZ, and others, and it has been piloted in countries such as South Africa. By design, Yoma is a community-driven ecosystem – youth themselves should have a voice in governing the platform’s evolution. ToIP Alignment – Primary & Controlled Documents: The Yoma governance framework (colloquially called “Yoma Rules!”) was explicitly developed using the Trust over IP Governance Metamodel
researchgate.net
. In fact, Yoma’s governance was incubated in the ToIP Ecosystem Foundry Working Group, treating governance as a core component of the product from the outset
researchgate.net
. The initial result (as of early 2022) was an Interim Ecosystem Governance Framework nicknamed “Yoma Rules!”, which is structured as follows:
Primary Document: “Yoma Rules! – Principle Document V1.0” – this is the main governance document for the Yoma community. It sets out Yoma’s Purpose, Scope, Objectives, Principles, and the Governance Model. For example, it states the purpose of the Yoma ecosystem: “to enable youth across the world to build and transform their futures by actively engaging in education, employment and impact opportunities using the Yoma platform.”
researchgate.net
. It also explains the fundamental rules of participation (rights and responsibilities of “yoma members”), how the governance will be youth-centric, and it lists all the controlled documents in a dedicated section (the Schedule of Controlled Documents)
researchgate.net
researchgate.net
. Notably, the Yoma Rules primary doc declares that it must be published openly (at the Yoma Foundation website) and that it should be revised through a change process when needed
researchgate.net
researchgate.net
. It even includes specific triggers for mandatory revision – for instance, if the Yoma Rules are found to breach any law in its jurisdiction (South Africa), if applicable laws change (like data protection law), or if new high risks are identified
researchgate.net
researchgate.net
. This integration of legal compliance triggers shows a strong real-world orientation in the governance.
Governing Authority & Administering Authority: In Yoma’s case, at the time of the interim GF, a permanent Governing Authority had not yet been established; instead, the framework notes that “in the future a governing authority SHALL be established which must vest the balance of power in youth participants.”
researchgate.net
. This implies that the ultimate decision-making body for Yoma should be youth-led (perhaps a Youth Council or foundation). Meanwhile, the framework names an Administering Authority: Reconstructed Living Labs (RLabs), a South African social enterprise, which operates the Yoma platform in practice
researchgate.net
. RLabs is responsible for day-to-day administration and ensuring the platform runs according to the Yoma Rules, acting as a steward until the formal governing authority is in place
researchgate.net
. The Yoma Rules list RLabs’ real-world identifiers (address in Cape Town, registration number, etc.) which demonstrates the existence of a real legal entity accountable to the governance framework
researchgate.net
researchgate.net
. The legal jurisdiction for Yoma is set as the Republic of South Africa
researchgate.net
, meaning the framework is anchored in a specific legal context.
Controlled Documents: Yoma Rules has a rich set of controlled documents, each covering a different aspect of governance or operations. The Schedule of Controlled Documents in the primary doc enumerates them along with who “owns” each (administering authority or platform operator) and provides links
researchgate.net
researchgate.net
. Key controlled docs include:
Glossary – definitions of Yoma-specific terms (to ensure youth and other stakeholders share the same understanding of terms in Yoma Rules)
researchgate.net
.
Risk Assessment – identifies threats and risks in the Yoma ecosystem and likely informs mitigation strategies
researchgate.net
.
Governance Requirements – detailed rules and procedures for governance (this likely contains things like how decisions are made, how the future governing authority will function, etc.)
researchgate.net
. In fact, recommendations for governing bodies (like composition of a youth council, etc.) are contained in this document and referenced from the primary doc
researchgate.net
.
Legal Agreements – presumably terms that Yoma members (youth or opportunity providers) must agree to, perhaps an overarching user/member agreement that is legally enforceable (the primary doc mentions that by June 2022, everyone in the community should have signed a legally enforceable agreement to protect privacy)
researchgate.net
. The Legal Agreements controlled doc would contain those terms
researchgate.net
.
Governing Party Policies – policies for those in governance roles (perhaps conflict of interest policies, decision-making protocols for the governing authority)
researchgate.net
.
Youth Council Charter – a specialized document outlining the formation and rules for a Youth Council that would represent youth in governance
researchgate.net
. This is a great example of tailoring controlled documents to the community’s needs (youth leadership is formalized via a charter).
Business Requirements – likely specifying requirements for the platform operator in delivering services (uptime, support, inclusion of features, etc.)
researchgate.net
.
Technical Requirements – detailing technical standards the Yoma platform must adhere to (could include interoperability standards, data formats, security requirements for the software)
researchgate.net
.
Information Trust Requirements – focusing on security, privacy, and data protection measures (ensuring the platform and processes protect user data, consistent with laws like POPIA/GDPR)
researchgate.net
.
The table below outlines the primary vs. controlled docs in Yoma’s framework: Yoma Governance Framework (“Yoma Rules!”) Components
researchgate.net
researchgate.net
Yoma Governance Document	Description & Notes
Yoma Rules! (Primary Document)	The interim “constitution” of the Yoma ecosystem
researchgate.net
. Defines Yoma’s purpose, scope, objectives, and principles (e.g. inclusion, youth agency). Explains roles (youth participants, opportunity providers, platform operator, etc.) and their rights/responsibilities
researchgate.net
researchgate.net
. Also describes how the rules can be changed (change process) and that revisions must remain ToIP-compliant
researchgate.net
. Importantly, it lists all Controlled Documents in a schedule, ensuring clarity on how the governance is modularized
researchgate.net
.
Glossary (Controlled Doc)	Definitions of Yoma-specific terms and “mental models”
researchgate.net
 (e.g., “yoma member”, “token”, etc.). Using a glossary aligns with ToIP practice and even suggests any new terms should be contributed to the ToIP Terms Wiki for consistency
researchgate.net
.
Risk Assessment (Controlled Doc)	Identifies risks in the Yoma platform and ecosystem
researchgate.net
. Likely covers risks like misuse of tokens, data leaks, etc., and assesses their severity to inform governance decisions. Yoma’s primary doc explicitly ties risk findings to potential rule revisions
researchgate.net
 (if a high risk/harm is identified, the Rules must be updated).
Governance Requirements (Controlled Doc)	Detailed governance processes and role definitions
researchgate.net
. Contains recommendations for governing bodies and decision-making (the primary doc points here for specifics on how power is balanced with youth participants, etc.
researchgate.net
). This doc essentially fleshes out the governance model beyond the high-level principles.
Legal Agreements (Controlled Doc)	The legal terms that participants must agree to
researchgate.net
. Possibly includes a participant Terms of Service or Data Privacy Agreement, ensuring all members contractually commit to Yoma’s rules and privacy protection. Yoma had a goal that by June 2022 all members sign a legally enforceable agreement for privacy
researchgate.net
 – this would be part of this doc.
Governing Party Policies (Controlled Doc)	Policies for those running the governance (admin authority, future governing authority)
researchgate.net
. For example, conflict of interest policy for foundation trustees, guidelines for transparent decision-making, etc., ensuring those in charge are accountable.
Youth Council Charter (Controlled Doc)	A charter establishing a Youth Council
researchgate.net
. Likely outlines how youth representatives are selected, their mandate, and how they influence Yoma’s direction. This reflects Yoma’s emphasis on youth-driven governance, giving an official framework for youth input.
Business Requirements (Controlled Doc)	Requirements for the Yoma platform operator (RLabs) in delivering the service
researchgate.net
. Could include performance metrics, support for multi-language/local communities, open-source commitments, etc., to align the operation with Yoma’s objectives.
Technical Requirements (Controlled Doc)	Specifications and standards for the technical implementation
researchgate.net
. Ensures the platform supports verifiable credentials standards, has necessary security controls, and can interoperate with other systems (possibly following ToIP tech stack recommendations).
Information Trust Requirements (Controlled Doc)	Policies around data security, privacy, and trust (e.g., data minimization, encryption, access control)
researchgate.net
. Given youth data is sensitive, this likely ensures compliance with data protection laws and ethical data use.
Real-World Status: Yoma’s governance framework was piloted in action during its initial rollouts in Africa. RLabs in Cape Town is indeed operating the platform, and youth users have been participating under the Yoma Rules. The inclusion of real contact info and corporate details for RLabs in the governance doc
researchgate.net
 illustrates that this is not a hypothetical framework – it’s tied to actual organizations and legal accountability. The Yoma community has been growing through challenges and programs (for instance, youths earn digital certificates for completing training courses or community projects). The governance framework helped in building trust among stakeholders: feedback indicated that the very process of co-creating the rules with youth increased trust and engagement
researchgate.net
researchgate.net
. Youth were involved in defining the governance model (with final say on key policies), exemplifying inclusive governance
researchgate.net
. Yoma’s approach to versioning and extension is also notable: the primary doc explicitly states conditions for extension – new local Yoma communities can adopt the core rules and add their own extensions (extra rules) as needed, as long as they align with Yoma’s principles
researchgate.net
. This federated model allows scaling to different regions or sub-communities, much like ToIP’s extension mechanism for governance frameworks
researchgate.net
researchgate.net
. It even requires that any governing/admin authority of a Yoma community be a member of the ToIP Foundation
researchgate.net
, reflecting a commitment to keep Yoma aligned with broader ToIP standards and peer review. Legal and Regulatory Alignment: Operating in South Africa, Yoma had to consider local laws (such as the Protection of Personal Information Act, POPIA, and other youth protection regulations). The Yoma Rules’ legal triggers ensure that if any part of the framework conflicts with law, it will be updated
researchgate.net
. Also, since Yoma deals with minors (youth), special care for guardianship and consent is needed – e.g., Yoma doesn’t yet allow children to join without a guardian’s involvement, but notes it as a future possibility requiring framework changes
researchgate.net
researchgate.net
. By explicitly building in these future considerations, Yoma’s framework is adaptive and legally aware. Documentation: Yoma’s governance documents (the primary Yoma Rules and at least some controlled documents) are publicly accessible – the schedule in the document provides links (Google Docs) that were shared for transparency
researchgate.net
researchgate.net
. The Yoma Foundation intended to publish the final governance on their website and indeed commit to openness (“open and transparent to everyone in the community”)
researchgate.net
researchgate.net
. They even set objectives like having the rules widely publicized and ensuring every member knows how rules can be changed and who enforces them
researchgate.net
, underscoring the emphasis on community awareness and accountability. In essence, Yoma’s governance framework is a textbook application of the ToIP metamodel in a social impact context (education/employment). It balances innovative elements (youth tokens, digital CVs, community-led oversight) with robust governance structure (clear documents, legal groundings, risk management). It’s a pioneering example of decentralized governance beyond finance/identity, demonstrating that ToIP-compliant frameworks can be used for empowering communities and aligning diverse stakeholders (NGOs, governments, youth representatives, tech providers) around shared rules. As Yoma continues, its governance model will likely evolve (the “interim” tag suggests it may be refined), but thanks to the modular architecture, it can adapt without losing its foundational principles. This case shows that even relatively new initiatives are taking governance as seriously as technology, using ToIP’s blueprint to ensure longevity and trust.
Cardea (Indicio/SITA Health Credential Network for Travel – Aruba Pilot)
Overview: Cardea is an open-source ecosystem for health credentials, created by Indicio (a leading SSI company) and implemented in partnership with SITA (the global aviation IT provider) and the government of Aruba. It emerged during the COVID-19 pandemic as a solution to enable safe travel by allowing travelers to share certified health information (like COVID test results or vaccination status) in a privacy-preserving, digitally verifiable way
cardea.app
cardea.app
. In 2021, Aruba became a testbed for Cardea: the system was trialed such that a traveler could get a COVID test from a health provider (which issued a verifiable credential), then derive a “safe traveler” credential from it (issued by Aruba’s public health authority), and present this to enter the country without on-arrival testing
cardea.app
cardea.app
. Cardea was contributed to the Linux Foundation Public Health (LFPH) as a project, making it freely available for other jurisdictions to adopt
cardea.app
. Governance & ToIP Principles: While Cardea’s primary focus was on technology (wallet apps, credential exchange, etc.), governance was a crucial component – especially because health entry requirements differ by jurisdiction and change frequently. Instead of publishing a traditional lengthy policy document for travelers, Cardea’s approach to governance was to leverage “machine-readable governance” rules in line with ToIP concepts. In practice, this means the Aruba Public Health Department, acting as the Governing Authority, would publish a governance file (for example, a JSON policy file) encoding the rules for entry: which tests or vaccines are accepted, valid time windows (e.g., test must be within 72 hours), exemptions, etc. All Cardea software agents (the verifier at the airport, the wallet, etc.) would consume this file and automatically enforce those rules
cardea.app
cardea.app
. This governance file essentially functions as a Controlled Document in ToIP terms, albeit in code form rather than prose – it’s a “portable governance framework” that can be distributed to all parties
cardea.app
. By using decentralized identifiers (DIDs) and verifiable credentials, the governance file itself is signed and verifiable as coming from the Aruba government (so verifiers can trust its source)
cardea.app
. The Cardea whitepaper describes this as “the magic of machine readable governance” – rules can be updated quickly across the system as science or regulations change, without relying on everyone to manually catch up with policy changes
cardea.app
cardea.app
. This approach is very much in the spirit of ToIP’s goal to combine human accountability with cryptographic assurance
trustoverip.org
 – the government sets the policy (human decision) and then it’s executed in a cryptographically verifiable, automated way by software. In terms of Primary Document, Cardea did not publish a single human-readable governance charter akin to Sovrin’s; however, we can consider that Aruba’s public health protocols (and agreements between SITA/Indicio and Aruba) served as the primary policy layer, and the controlled documents are the machine-readable governance files and technical trust criteria distributed to ecosystem participants. Indicio’s implementation followed ToIP guidance: every governed Cardea ecosystem needs a governing authority that issues trust criteria (the rules that wallets/verifiers use) and a trust registry listing which issuers are authoritative
cardea.app
cardea.app
. In Aruba’s case, the trust registry would include that Aruba’s health department trusts certain labs or vaccine issuers, etc., and that was part of the Cardea governance configuration. Real Deployment: Cardea’s Aruba trials in 2021 demonstrated real-world success:
In the first pilot (April 2021), Aruba accepted health credentials issued overseas (by labs/Hospital in the US) and used them to generate a local “Trusted Traveler” credential for island entry
cardea.app
. It proved that “a credential issued by a medical provider was verifiable by the government and the government’s derivative credential could be verified by hospitality venues” on the island
cardea.app
. This established the basic trust loop: foreign lab -> Aruba government -> local verifiers, all through decentralized credentials.
A second pilot (Dec 2021) specifically focused on machine-readable governance: the system automatically assessed who could enter based on the current rules (which tests/vaccines are valid, time windows) without human decision at the border
cardea.app
. Travelers could be pre-cleared before departure by this system, which was a major efficiency gain
cardea.app
. Indeed, travelers from the US/Canada got tested before flying and arrived with all digital proofs such that Aruba didn’t need to test them on arrival
cardea.app
.
The success of this project earned SITA a KuppingerCole European Identity & Cloud Conference award in May 2022 for innovative use of verifiable credentials
cardea.app
 – showing industry recognition of this ToIP-aligned trust solution.
Governing Authority & Legalities: The government of Aruba (especially its Department of Public Health) was the de facto governing authority for that implementation. This means Cardea had to align with Aruba’s public health regulations and data protection laws. One advantage of Cardea’s approach was privacy: health data was kept in the user’s credential wallet and not centralized, addressing data minimization principles. Also, by using verifiable credentials, only yes/no or relevant info was shared, reducing exposure of personal data to verifiers (e.g., a hotel just learned that “this credential is valid per government rules” without seeing the actual medical details). The legal agreements in this ecosystem likely included an understanding or policy between Aruba and SITA/Indicio for operating the system, and terms of use for travelers (perhaps included when obtaining the digital credential via an app). Additionally, Cardea’s open-source license (under LFPH) provides a governance baseline for any adopter. Cardea’s governance design shows a slightly different angle of ToIP compliance: it highlights the concept of “governance as code”. The trust framework was not just a static PDF; it was also encoded in metadata and software that all participants’ devices could use. In ToIP terms, this is complementary to the Governance Metamodel: you still have the Primary Document (the policy describing what the rules are) and Controlled Documents (the lists of trusted issuers, the logic rules, etc.), but you also provide a digital artifact (governance file) that implements those rules in a standardized way (e.g., a common JSON-LD format). This approach is likely a harbinger of future governance frameworks where controlled documents will have both a human-readable and machine-readable form. Documentation: Indicio published a Cardea white paper V1.0 (June 2022) which outlines the ecosystem and specifically discusses governance and trust architecture
cardea.app
cardea.app
. LFPH’s Cardea project page also links to code and documentation (though not a formal governance doc, since each deployment might differ). However, from the white paper and other sources, it’s evident Cardea used many ToIP building blocks (DID communications, trust registries in line with emerging ToIP specs, etc.). In summary, Cardea is an example of a health and travel credential framework that embraced ToIP governance principles in practice. It had a clear governing authority (a national health department) working in concert with private sector partners, it delineated roles (issuers, verifiers, holders) with a trust registry and rules, and it made those rules both human-comprehensible and machine-executable
cardea.app
. Its success in Aruba and subsequent reuse in other contexts (Cardea has since been proposed for other health credential needs) demonstrate that ToIP-aligned governance can be operationalized quickly to meet urgent needs (like pandemic response) while preserving privacy and compliance. This real-world deployment avoided being “crypto-native” for its own sake – instead, it integrated with government processes and showed a path for modernizing public health protocols through decentralized trust.
Lumedic Exchange Trust Framework (Patient-Centric Health Data in the US)
Overview: Lumedic Exchange is a coalition and network in the United States focused on patient-centric healthcare data exchange using verifiable credentials. Launched in late 2020, the Lumedic Exchange brought together healthcare providers (e.g. Providence Health), technology companies (Lumedic, which is a health tech company; Mastercard; and others), and insurance/payer organizations to create a common digital identity and trust framework for health information
cambiahealth.com
. The impetus was to streamline processes like patient check-ins, insurance verification, and sharing of test results, which are often manual and siloed, by giving patients control of their own health credentials. The Exchange’s vision is that a patient can hold verifiable credentials for things like insurance coverage, IDs, vaccination or lab results, and present them easily to any clinic or hospital – reducing administrative burdens and errors
cambiahealth.com
cambiahealth.com
. ToIP Alignment: From the outset, the Lumedic Exchange declared that it is “building on existing cross-industry collaboration on digital identity, such as the recent launch of the Trust Over IP (ToIP) Foundation and the W3C’s specifications”
cambiahealth.com
. Crucially, the founding members stated that the initiative “begins with a governance framework to ensure the ability to use common rules, regardless of the healthcare provider, payer or technology partner.”
cambiahealth.com
. This indicates that a trust framework or governance framework was the first deliverable of the coalition – a recognition that technology alone (like W3C Verifiable Credentials) needed to be underpinned by policy agreements among participants. While the full text of the Lumedic Exchange governance framework is not publicly available (it may have been an internal document or later published via the ToIP Foundation or DIACC), we know from communications that it likely followed the ToIP structure:
A Primary Document outlining the shared “digital identity principles” and governance structure of the Exchange
cambiahealth.com
. This would include principles like patient control, privacy, interoperability, and outline roles (e.g., Issuer – a hospital or lab issuing credentials; Holder – the patient; Verifier – a hospital checking credentials; plus a Governing Authority for the network). It also had to cover how members (participants) join and what rules they agree to (for trust and liability).
Several Controlled Documents or sections specifying common rules and standards: for example, credential schema requirements (to ensure one provider’s credentials can be understood by another’s systems), privacy and consent policies (given HIPAA and other laws, how data is handled is critical), and security requirements for wallets and systems. It likely also included trust assurance criteria (how to certify that a hospital’s credential issuance system is trustworthy) and legal agreements among members (perhaps a membership agreement or data sharing agreement).
The Lumedic Exchange work aligns with ToIP’s layered approach: it leverages the technical standards at ToIP’s lower half (W3C specs for VC, DIDComm messaging, etc.) and simultaneously builds the governance layer (policies allowing cross-organizational trust). For instance, Mastercard’s involvement suggests a perspective on security and possibly using their trust services experience, and Providence brings the healthcare regulatory perspective – combining these into a trust framework requires reconciling different regulations and enterprise policies, which is exactly what a governance framework does. Real-world Progress: Providence Health (a large hospital network) piloted the exchange concept by using it to deliver COVID-19 test results as verifiable credentials to patients, who could then share them for workplace or travel requirements
cambiahealth.com
. The initial use case thus overlapped with pandemic needs, but the exchange’s goals go beyond, into general patient identity management. By having this trust framework, any provider or insurer joining the Exchange agrees on how identity and health info will be managed. This prevents fragmentation (each hospital doing its own thing) and ensures mutual recognition of credentials across institutions. Governance Authority: The Lumedic Exchange is effectively a consortium governance model. Lumedic, as a company (a subsidiary of Providence at the time), provided technology and possibly acted as a secretariat. But decisions were likely governed by a steering committee of members. They openly invited more companies and non-profits to join and contribute expertise (including patient advocacy groups, etc.)
cambiahealth.com
. So the governing authority might be a multi-stakeholder council or the founding members collectively. There might not be a single legal entity as the “Exchange Authority” – or if there is, it could be Lumedic itself facilitating it under agreed bylaws. Legal and Regulatory: Healthcare data is heavily regulated (e.g., HIPAA in the U.S.). The governance framework therefore had to ensure compliance – for example, defining that credentials shared by patients are at the patient’s discretion (which is HIPAA compliant as patient-directed sharing, as opposed to hospitals exchanging data among themselves without consent). The framework’s emphasis on patient control inherently supports compliance because it gives patients agency to share or not share data
cambiahealth.com
cambiahealth.com
. However, it likely also outlines responsibilities: e.g., if a patient shares a credential, the receiver (verifier) must treat it under the same privacy protections as if it came through traditional means. Also, participants would need to ensure data security in their implementations, for which the governance might set minimum requirements. Transparency: While not a government project, the Lumedic Exchange signaled an intention to eventually publish its standards and framework openly. A podcast with Lumedic’s leaders indicated that they “intend to publish [the] trust framework and credential rules” for industry adoption
northernblock.io
. Moreover, in early 2021, the Trust Over IP Foundation announced a “Cross-Industry Coalition Advances Digital Trust Standards” which included Lumedic, Mastercard, etc., where ToIP’s dual-stack model was referenced
linuxfoundation.org
. That suggests the Lumedic Exchange governance ideas were feeding into or aligning with ToIP deliverables. It’s possible that as of 2022, parts of the framework were contributed to ToIP working groups or to DIACC (Canada’s Digital ID and Authentication Council, since Cambia (Lumedic’s parent) operates in the US/Canada). In summary, the Lumedic Exchange serves as a concrete example in the healthcare sector of a governance framework built on ToIP principles. It shows the importance of interoperability across organizations – by having a common governance framework, a hospital in one state can trust a credential issued by a clinic in another, because both followed the same ruleset (for identity proofing, credential format, etc.). It also underscores the focus on real-world implementation: the effort was tied to immediate improvements in patient experience (less paperwork, faster processing) and reducing provider workloads, not just theoretical benefits. With major companies and health providers involved, the Lumedic Exchange highlights how ToIP’s governance architecture can be applied to modernize existing systems (health IT) in a way that respects privacy, law, and user empowerment. It’s a bridge between the healthcare industry and the emerging decentralized identity world, and its governance framework is the critical layer ensuring that this bridge is trustworthy. The project continues to influence standards and likely will align with government digital identity trust frameworks as those develop, demonstrating ToIP’s relevance to public-private collaboration in sensitive domains like health.
Conclusion: The above examples – ranging from global identity networks (Sovrin, vLEI) to public health and travel systems (Good Health Pass, Cardea) to social impact platforms (Yoma) and healthcare data exchanges (Lumedic) – collectively illustrate the versatility and importance of the ToIP Governance Metamodel in real-world deployments. Each governance framework adheres to the Primary + Controlled Documents architecture, ensuring clarity in structure and the ability to update parts of the framework without breaking the whole. All have identified governing authorities or councils to enforce and evolve the rules (be it a foundation, a government agency, or a consortium board), grounding the frameworks in legal reality rather than leaving them as self-governing code. They also each handle legal and regulatory compliance within their design – from Sovrin’s GDPR-aligned agreements
sovrin.org
, to Yoma’s adaptation to South African law
researchgate.net
, to Cardea’s encoding of public health regulations
cardea.app
. Moreover, these frameworks publish their governance documents or at least key parts of them, aligning with ToIP’s emphasis on transparency and trust through openness. By examining these cases, it’s evident that ToIP-compliant governance frameworks are no longer theoretical – they are guiding real projects that involve governments, standards bodies, private sector leaders, and end-users. Whether the goal is to enable decentralized identity, improve travel safety, empower youth, or streamline healthcare, using the ToIP Governance Metamodel has provided a consistent blueprint for tackling the “human trust” layer of technology deployments. This ensures that innovations not only rely on cryptography and code, but also on clear agreements and accountabilities that make ecosystems trustworthy and sustainable. Each example continues to evolve, and as they do, the modular governance approach will allow them to integrate new requirements (like new laws, new technologies, or scaling to new regions) with relative ease. This is the power of the ToIP metamodel in action: enabling Internet-scale trust by marrying flexible governance design with real-world institutional requirements
trustoverip.org
trustoverip.org
. Sources:
Sovrin Governance Framework V3.1 – Sovrin Foundation
sovrin.org
sovrin.org
sovrin.org
ToIP Press Release on Governance Framework Specifications (Feb 2022)
trustoverip.org
trustoverip.org
GLEIF announcement – vLEI Governance Framework based on ToIP Metamodel
trustoverip.org
gleif.org
GLEIF vLEI Ecosystem Governance Framework – GLEIF documentation
gleif.org
gleif.org
Good Health Pass Interoperability Blueprint & Glossary – ToIP/ID2020
id2020.org
id2020.org
Yoma Rules! Interim Governance Framework – Yoma Foundation/ToIP
researchgate.net
researchgate.net
researchgate.net
Cardea White Paper – Indicio (LFPH Cardea Project)
cardea.app
cardea.app
Lumedic Exchange Press Release – Cambia Health (Nov 2020)
cambiahealth.com
cambiahealth.com
Linux Foundation Public Health – GCCN and Good Health Pass integration
lfph.io
lfph.io
引用

The ToIP Foundation Releases its First Official Governance Specifications - Trust Over IP

https://trustoverip.org/news/2022/02/01/the-toip-foundation-releases-its-first-official-governance-specifications/

The ToIP Foundation Releases its First Official Governance Specifications - Trust Over IP

https://trustoverip.org/news/2022/02/01/the-toip-foundation-releases-its-first-official-governance-specifications/

Sovrin Governance Framework - Sovrin

https://sovrin.org/library/sovrin-governance-framework/

Sovrin Governance Framework - Sovrin

https://sovrin.org/library/sovrin-governance-framework/

Sovrin Governance Framework - Sovrin

https://sovrin.org/library/sovrin-governance-framework/

Sovrin Governance Framework - Sovrin

https://sovrin.org/library/sovrin-governance-framework/

Sovrin Governance Framework - Sovrin

https://sovrin.org/library/sovrin-governance-framework/

Sovrin Governance Framework - Sovrin

https://sovrin.org/library/sovrin-governance-framework/

Sovrin Governance Framework - Sovrin

https://sovrin.org/library/sovrin-governance-framework/

Sovrin Governance Framework - Sovrin

https://sovrin.org/library/sovrin-governance-framework/

Sovrin Governance Framework - Sovrin

https://sovrin.org/library/sovrin-governance-framework/

Sovrin Governance Framework - Sovrin

https://sovrin.org/library/sovrin-governance-framework/

Sovrin Governance Framework - Sovrin

https://sovrin.org/library/sovrin-governance-framework/

Sovrin Governance Framework - Sovrin

https://sovrin.org/library/sovrin-governance-framework/

Sovrin Governance Framework - Sovrin

https://sovrin.org/library/sovrin-governance-framework/

Sovrin Governance Framework - Sovrin

https://sovrin.org/library/sovrin-governance-framework/

Sovrin Governance Framework - Sovrin

https://sovrin.org/library/sovrin-governance-framework/

News Archives - Trust Over IP

https://trustoverip.org/category/news/

News Archives - Trust Over IP

https://trustoverip.org/category/news/

News Archives - Trust Over IP

https://trustoverip.org/category/news/

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

The ToIP Foundation Releases its First Official Governance Specifications - Trust Over IP

https://trustoverip.org/news/2022/02/01/the-toip-foundation-releases-its-first-official-governance-specifications/

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

News Archives - Trust Over IP

https://trustoverip.org/category/news/

The ToIP Foundation Releases its First Official Governance Specifications - Trust Over IP

https://trustoverip.org/news/2022/02/01/the-toip-foundation-releases-its-first-official-governance-specifications/

The ToIP Foundation Releases its First Official Governance Specifications - Trust Over IP

https://trustoverip.org/news/2022/02/01/the-toip-foundation-releases-its-first-official-governance-specifications/

Introducing the Global COVID Certificate Network (GCCN)

https://www.lfph.io/2021/06/08/gccn/

Introducing the Global COVID Certificate Network (GCCN)

https://www.lfph.io/2021/06/08/gccn/

https://trustoverip.org/wp-content/uploads/The-Good-Health-Pass-Interoperability-Blueprint-Guardianship-Addendum-V0.9-2021-10-11.pdf

https://www.id2020.org/assets/pdf/GHP_Interoperability_Blueprint-v1.0.0.pdf

https://www.id2020.org/assets/pdf/GHP_Interoperability_Blueprint-v1.0.0.pdf

https://trustoverip.org/wp-content/uploads/The-Good-Health-Pass-Interoperability-Blueprint-Guardianship-Addendum-V0.9-2021-10-11.pdf

https://trustoverip.org/wp-content/uploads/The-Good-Health-Pass-Interoperability-Blueprint-Guardianship-Addendum-V0.9-2021-10-11.pdf

https://www.id2020.org/assets/pdf/GHP_Interoperability_Blueprint-v1.0.0.pdf

https://www.id2020.org/assets/pdf/GHP_Interoperability_Blueprint-v1.0.0.pdf

https://www.id2020.org/assets/pdf/GHP_Interoperability_Blueprint-v1.0.0.pdf

https://www.id2020.org/assets/pdf/GHP_Interoperability_Blueprint-v1.0.0.pdf

Introducing the Global COVID Certificate Network (GCCN)

https://www.lfph.io/2021/06/08/gccn/

Introducing the Global COVID Certificate Network (GCCN)

https://www.lfph.io/2021/06/08/gccn/

Introducing the Global COVID Certificate Network (GCCN)

https://www.lfph.io/2021/06/08/gccn/

Introducing the Global COVID Certificate Network (GCCN)

https://www.lfph.io/2021/06/08/gccn/

Introducing the Global COVID Certificate Network (GCCN)

https://www.lfph.io/2021/06/08/gccn/

Introducing the Global COVID Certificate Network (GCCN)

https://www.lfph.io/2021/06/08/gccn/

Introducing the Global COVID Certificate Network (GCCN)

https://www.lfph.io/2021/06/08/gccn/

https://trustoverip.org/wp-content/uploads/The-Good-Health-Pass-Interoperability-Blueprint-Guardianship-Addendum-V0.9-2021-10-11.pdf

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community

(PDF) Yoma Rules! Principal Document The Interim Governance Framework for the Yoma Community

https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf

https://trustoverip.org/wp-content/uploads/The-Good-Health-Pass-Interoperability-Blueprint-Guardianship-Addendum-V0.9-2021-10-11.pdf
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
Lumedic Exchange to Advance Digital Identity Standards, Give Patients Greater Control of Their Health Data | Cambia Health Solutions

https://www.cambiahealth.com/news-and-stories/news-releases/lumedic-exchange-advance-digital-identity-standards-give-patients
Lumedic Exchange to Advance Digital Identity Standards, Give Patients Greater Control of Their Health Data | Cambia Health Solutions

https://www.cambiahealth.com/news-and-stories/news-releases/lumedic-exchange-advance-digital-identity-standards-give-patients
Lumedic Exchange to Advance Digital Identity Standards, Give Patients Greater Control of Their Health Data | Cambia Health Solutions

https://www.cambiahealth.com/news-and-stories/news-releases/lumedic-exchange-advance-digital-identity-standards-give-patients
Lumedic Exchange to Advance Digital Identity Standards, Give Patients Greater Control of Their Health Data | Cambia Health Solutions

https://www.cambiahealth.com/news-and-stories/news-releases/lumedic-exchange-advance-digital-identity-standards-give-patients
Lumedic Exchange to Advance Digital Identity Standards, Give Patients Greater Control of Their Health Data | Cambia Health Solutions

https://www.cambiahealth.com/news-and-stories/news-releases/lumedic-exchange-advance-digital-identity-standards-give-patients
Lumedic Exchange to Advance Digital Identity Standards, Give Patients Greater Control of Their Health Data | Cambia Health Solutions

https://www.cambiahealth.com/news-and-stories/news-releases/lumedic-exchange-advance-digital-identity-standards-give-patients
Lumedic Exchange to Advance Digital Identity Standards, Give Patients Greater Control of Their Health Data | Cambia Health Solutions

https://www.cambiahealth.com/news-and-stories/news-releases/lumedic-exchange-advance-digital-identity-standards-give-patients
Lumedic Exchange to Advance Digital Identity Standards, Give Patients Greater Control of Their Health Data | Cambia Health Solutions

https://www.cambiahealth.com/news-and-stories/news-releases/lumedic-exchange-advance-digital-identity-standards-give-patients
Lumedic Exchange to Advance Digital Identity Standards, Give Patients Greater Control of Their Health Data | Cambia Health Solutions

https://www.cambiahealth.com/news-and-stories/news-releases/lumedic-exchange-advance-digital-identity-standards-give-patients
Lumedic Exchange to Advance Digital Identity Standards, Give Patients Greater Control of Their Health Data | Cambia Health Solutions

https://www.cambiahealth.com/news-and-stories/news-releases/lumedic-exchange-advance-digital-identity-standards-give-patients

Patient-Centric Identity Management for Healthcare | Podcast

https://northernblock.io/podcasts/patient-centric-identity-management-for-healthcare

Cross-Industry Coalition Advances Digital Trust Standards

https://www.linuxfoundation.org/press/press-release/cross-industry-coalition-advances-digital-trust-standards

The ToIP Foundation Releases its First Official Governance Specifications - Trust Over IP

https://trustoverip.org/news/2022/02/01/the-toip-foundation-releases-its-first-official-governance-specifications/

The ToIP Foundation Releases its First Official Governance Specifications - Trust Over IP

https://trustoverip.org/news/2022/02/01/the-toip-foundation-releases-its-first-official-governance-specifications/

The ToIP Foundation Releases its First Official Governance Specifications - Trust Over IP

https://trustoverip.org/news/2022/02/01/the-toip-foundation-releases-its-first-official-governance-specifications/

The ToIP Foundation Releases its First Official Governance Specifications - Trust Over IP

https://trustoverip.org/news/2022/02/01/the-toip-foundation-releases-its-first-official-governance-specifications/

Introducing the vLEI Ecosystem Governance Framework - Digital Identification and Verification using LEIs – verifiable LEI (vLEI) - Organizational Identity – GLEIF

https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework

https://www.id2020.org/assets/pdf/GHP_Interoperability_Blueprint-v1.0.0.pdf
https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
すべての情報源

trustoverip

sovrin

gleif

lfph

id2020

researchgate
cardea
cambiahealth

northernblock

linuxfoundation