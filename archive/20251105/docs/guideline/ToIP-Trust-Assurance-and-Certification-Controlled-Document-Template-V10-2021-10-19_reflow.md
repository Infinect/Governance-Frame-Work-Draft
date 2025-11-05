# PDF Content: ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V1.0-2021-10-19.pdf

#project/GF #resource #pdf-content

---

## 📄 **Document Information**

**Original File**: `ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V1.0-2021-10-19.pdf`  
**Conversion Date**: 2025-09-16  
**Converter Version**: 1.3  

---

## 📝 **Content**

Trust Assurance and Certification
Controlled Document Template
Version 1.0
19 October 2021

This publicly available template was approved by the ToIP Foundation Steering Committee on 19 October 2021.

The mission of the Trust over IP (ToIP) Foundation is to define a complete architecture for Internet-scale digital trust that combines cryptographic assurance at the machine layer with human accountability at the business, legal,  and  social  layers.  Founded  in  May  2020  as  a  non-profit  hosted  by  the  Linux  Foundation,  the  ToIP Foundation has over 300 organizational and 100 individual members from around the world.

Please see the end page for licensing information and how to get involved with the Trust Over IP Foundation.


ToIP Trust Assurance and Certification Controlled Document Template

Table of Contents Table of Contents ...................................................................................................................................... 2

Document Information ............................................................................................................................... 4

Author ..................................................................................................................................................... 4

Contributors ............................................................................................................................................ 4

Revision History ...................................................................................................................................... 4

Terms of Use .......................................................................................................................................... 4

RFC 2119 ................................................................................................................................................. 4

Executive Summary .................................................................................................................................... 6

Using this Template ................................................................................................................................... 7

Purpose ................................................................................................................................................... 7

1. Trust Assurance and Certification Sections .......................................................................................... 8

1.1 Introduction ....................................................................................................................................... 8

1.2 Purpose ............................................................................................................................................. 8

1.3 Version .............................................................................................................................................. 8

1.4 Contact .............................................................................................................................................. 9

1.5 Concepts and Terminology .............................................................................................................. 9

1.5.1 The Concept of Trust Assurance .............................................................................................. 9

1.5.2 The Interrelation between Trust Assurance and Risk ............................................................. 9

1.5.3 Key Terms .................................................................................................................................. 9

1.5.4 RFC 2119 ................................................................................................................................... 11

2. Scope .................................................................................................................................................... 13

2.1 Governed Roles .............................................................................................................................. 13

2.2 Other Relying Parties and/or Stakeholders ................................................................................. 13

2.3 Governed Processes ...................................................................................................................... 13

2.4 Artifacts .......................................................................................................................................... 13

3. Level of Assurance............................................................................................................................... 14

3.1 Authoritative Source (ISO 29115, NIST 800-63-3, DIACC, eIDAS, etc.) ................................... 14

4.1 Trust Criteria ...................................................................................................................................... 15

4.1 Governance Requirement Criteria ................................................................................................. 15

4.2 Jurisdictional Criteria ..................................................................................................................... 15

4.3 Industry Criteria ............................................................................................................................. 15

Copyright © 2021, Trust Over IP Foundation. Please see terms of use.

Page | 2


ToIP Trust Assurance and Certification Controlled Document Template

4.4 Generally Accepted Information Trust Criteria............................................................................ 15

5. Trust Assurance Processes ................................................................................................................. 16

5.1 Trust Assurance Scheme ............................................................................................................... 16

5.1 Trust Assurance Oversight Governance ....................................................................................... 16

5.2 Governed Party Processes ............................................................................................................ 16

5.3 Auditor Processes .......................................................................................................................... 16

5.4 Audit Accreditor Processes ........................................................................................................... 16

5.5 Certification Body Processes ........................................................................................................ 17

5.6 Trust Mark Processes .................................................................................................................... 17

Copyright © 2021, Trust Over IP Foundation. Please see terms of use.

Page | 3


ToIP Trust Assurance and Certification Controlled Document Template

Document Information

Author

Scott Perry — Scott S. Perry CPA, PLLC

Contributors

Line Kofoed — Bloqzone

Revision History

Version
1.0

Date Approved
19 OCTOBER 2021

Revisions
Initial Publication

Terms of Use

These materials are made available under and are subject to the Creative Commons Attribution 4.0 International license (http://creativecommons.org/licenses/by/4.0/legalcode).

THESE MATERIALS ARE PROVIDED “AS IS.” The Trust Over IP Foundation, established as the Joint Development Foundation Projects, LLC, Trust Over IP Foundation Series ("ToIP"), and its members and contributors (each of ToIP, its members and contributors, a "ToIP Party") expressly disclaim any warranties  (express,  implied,  or  otherwise),  including  implied  warranties  of  merchantability,  non infringement, fitness for a particular purpose, or title, related to the materials. The entire risk as to implementing or otherwise using the materials is assumed by the implementer and user.

IN NO EVENT WILL ANY ToIP PARTY BE LIABLE TO ANY OTHER PARTY FOR LOST PROFITS OR
ANY  FORM  OF  INDIRECT,  SPECIAL,  INCIDENTAL,  OR  CONSEQUENTIAL  DAMAGES  OF  ANY CHARACTER  FROM  ANY  CAUSES  OF  ACTION  OF  ANY  KIND  WITH  RESPECT  TO  THESE
MATERIALS, ANY DELIVERABLE OR THE ToIP GOVERNING AGREEMENT, WHETHER BASED ON
BREACH OF CONTRACT, TORT (INCLUDING NEGLIGENCE), OR OTHERWISE, AND WHETHER OR
NOT THE OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

RFC 2119

The  Internet  Engineering  Task  Force  (IETF)  is  a  large  open  international  community  of  network designers,  operators,  vendors,  and  researchers  concerned  with  the  evolution  of  the  Internet architecture and to ensure maximal efficiency in operation. IETF has been operating since the advent of  the  Internet  using  a  Request  for  Comments  (RFC)  to  convey  “current  best  practice”  to  those organizations seeking its guidance for conformance purposes.

Copyright © 2021, Trust Over IP Foundation. Please see terms of use.

Page | 4


ToIP Trust Assurance and Certification Controlled Document Template

The IETF uses RFC 2119 to define keywords for use in RFC documents; these keywords are used to signify applicability requirements.  ToIP has adapted the IETF RFC 2119 for use in the <name of this document>, and therefore its applicable use in ToIP-compliant governance frameworks.

The RFC 21191 keyword definitions and interpretation have been adopted. Those users who follow these guidelines SHOULD incorporate the following phrase near the beginning of their document:

The  key  words  "MUST",  "MUST  NOT",  "REQUIRED",  "SHALL",  "SHALL  NOT",  "SHOULD", "SHOULD NOT", "RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in RFC 2119.

RFC 2119 defines these keywords as follows:

MUST: This word, or the terms "REQUIRED" or "SHALL", mean that the definition is an absolute

requirement of the specification.

MUST NOT: This phrase, or the phrase "SHALL NOT", means that the definition is an absolute

prohibition of the specification.

SHOULD: This word, or the adjective "RECOMMENDED", means that there MAY exist valid reasons in particular circumstances to ignore a particular item, but the full implications MUST be understood and carefully weighed before choosing a different course.

SHOULD  NOT:  This  phrase,  or the phrase  "NOT  RECOMMENDED" means that  there  MAY exist valid reasons in particular circumstances when the particular behavior is acceptable or even useful, but the full implications SHOULD be understood, and the case carefully weighed before implementing any behavior described with this label.

MAY:  This  word,  or  the  adjective  "OPTIONAL",  means  that  an  item  is  truly  optional.   One vendor  MAY  choose  to  include  the  item  because  a  particular  marketplace  requires  it  or because the vendor feels that it enhances the product while another vendor MAY omit the same item.

Requirements  include  any  combination  of  Machine-Testable  Requirements  and  Human-Auditable Requirements. Unless otherwise stated, all Requirements MUST be expressed as defined in RFC 2119.

Mandates are Requirements that use a MUST, MUST NOT, SHALL, SHALL NOT or REQUIRED

keyword.

Recommendations are Requirements that use a SHOULD, SHOULD NOT, or RECOMMENDED

keyword.

Options are Requirements that use a MAY or OPTIONAL keyword.

An implementation which does not include a particular option MUST be prepared to interoperate with other implementations which include the option, recognizing the potential for reduced functionality. As well, implementations which include a particular option MUST be prepared to interoperate with implementations  which  do  not  include  the  option  and  the  subsequent  lack  of  function  the  feature provides.

1  https://datatracker.ietf.org/doc/html/rfc2119. Accessed June 2021.

Copyright © 2021, Trust Over IP Foundation. Please see terms of use.

Page | 5


ToIP Trust Assurance and Certification Controlled Document Template

Executive Summary

The  ToIP  Trust  Assurance  and  Certification  (TAC)  Controlled  Document  Template  is  intended  to provide  a standardized structure to the  Trust Assurance  and  Certification  Controlled  Document,  a RECOMMENDED controlled document as specified by the ToIP Governance Metamodel Specification. The document provides RECOMMENDATIONS on what and where and when sections need to be completed as part of the controlled document section of a governance framework document.  It is to be  used  in  conjunction  with  the  ToIP  Trust  Assurance  Companion  Guide  which  provides  detailed guidance explaining each section and tips and techniques on their contents.

Copyright © 2021, Trust Over IP Foundation. Please see terms of use.

Page | 6


ToIP Trust Assurance and Certification Controlled Document Template

Using this Template

This  document  is  designed  to  be  used  as  a  template  and  guide  for  writing  a  TAC  or  a  specific governance framework. While most material in this document should be appropriate for a wide range of governance frameworks, each governance authority will need to tailor the specific content. This may involve adding and removing material from this template as needed to accommodate the needs and constraints for their particular governance framework.

To help guide the writer, there are three types of information in this Template: suggested text, fill-in fields, and instructions. A section may contain any or all these types of information.

Suggested text (plain text): Most of the document is of this type. This text has been written to use without  alteration.  The  requirements  reflect  best  business  practice.  However,  the  author  must consider  his  own  organization's  needs,  resources,  and  capabilities  carefully  to  ensure  that  all  the requirements, both those on the Issuer and on the organization itself, are adequate and can be met. Where  appropriate,  the  suggested  text  can  be  altered,  or  can  be  replaced  using  the  existing suggested text as an example.

Fill-in  fields  <in  brackets>:  Some sections  of  the  document  contain  fields where  choices must  be made by the writer, to tailor it for the intended purpose. These fields are denoted by <angle brackets>, and  will  contain  an  indication  of  the  type  of  information  that  is  to  be  filled  in.  In  some  cases,  the brackets will also contain a suggestion for the value to be filled in. The information supplied by the writer is intended to replace the fill-in field, including angle brackets.

Instruction (in italics): There are a few areas of the TAC that cannot be predicted and do not lend themselves to suggesting a generalized best practices requirement and require commentary. In this case, a paragraph will be supplied, that begins with an Instruction: tag and is in italic typeface. The instruction will give the writer information about how to complete the section, or by creating other documents that will be referenced. These paragraphs are intended to be removed once the TAC is completed.

Purpose

This template is intended to be used by governance architects and/or trust assurance specialists that are devising a trust assurance scheme for a governance framework.  Completed documents using this template  will  be  used  by  all  stakeholders  of  a  governance  framework  to  establish  and  assess accountability over governance framework requirements.

Copyright © 2021, Trust Over IP Foundation. Please see terms of use.

Page | 7


ToIP Trust Assurance and Certification Controlled Document Template

1. Trust Assurance and Certification Sections

1.1 Introduction

The  risk  assessment  process  documented  in  the  Risk  Assessment  Controlled  Document  helps  to identify, analyze and treat risks germane to the governance domain.  It also assesses the residual risk remaining after risk treatment.

Mandates (MUST statements) within a governance framework are intended to mitigate risk (one of the possible risk treatment options).  The Trust Assurance and Certification Controlled Document is intended to convey a scheme (or framework as the terms are often used interchangeably) that holds governed parties within a governance framework accountable to its mandates.  It also (depending on the  rigor  of  the  scheme)  is  intended  to  evaluate  the  design  and  operational  effectiveness  of  the Governance Framework’s mandates.

This document contains requirements for the following:

1.  The Governance Framework Roles that assert and rely upon Trust
2.  The set of defined Trust Criteria used in the evaluation of trust in the network
3.  The Level of Assurance Relying Parties can take in the conformance of Governed Parties for

processes defined within the scope of a Governance Framework

4.  Types of Trust Evidence that Governed Parties produce to create assurance regarding their

trust assertions

5.  The Trust Assurance Process Roles that evaluate, opine, accredit and certify Trust Criteria

assertion made by Governed Parties

6.  Trust Assurance processes performed by Trust Assurance Process Roles.

If  a  Trust  Assurance  scheme  mandates  certification,  consideration  for  the  use  of  Trust  Marks  is included in this Controlled Document.

1.2 Purpose

The purpose of this document is to communicate a framework whereby stakeholders of a governance framework are held accountable to the degree warranted in mitigated risk to an acceptable residual level.    Mitigation  requirements  are  conveyed  in  the  form of  “Mandates”  (MUST  statements  in  the governance  framework).    This  document  conveys  the  blueprint  in  which  governed  parties provide accountability to these mandates both in design of their operations and the operational effectiveness over time.

1.3 Version

Instruction: Provide a version history of this document in this section.

Copyright © 2021, Trust Over IP Foundation. Please see terms of use.

Page | 8


ToIP Trust Assurance and Certification Controlled Document Template

1.4 Contact

Instruction: Provide contact information to the actor responsible for this document.

1.5 Concepts and Terminology

1.5.1 The Concept of Trust Assurance

Within the scope of this governance framework a complete risk assessment has been completed that considers  threats  to  the  objectives  of  the  governance  framework  and  analyzes  the  likelihood  and severity that will generate a qualitative impact if those threats are realized.  The mandates that appear on this governance framework are required mitigations needed to reduce the risk to an acceptable level.  However, risk mitigation can only occur if mandates are designed correctly, stakeholders are accountable to those mandates to the degree warranted and mitigations must be operating effectively over time.

Trust  assurance  in  this  context  is  a  quality  control  measure  intended  to  operationalize  that accountability and provide a governing authority with the information needed to evaluate the design and operational effectiveness of its risk mitigation requirements.  Given the numerous risks and the variety of risk mitigation controls to mitigate them, each trust assurance scheme is different.

1.5.2 The Interrelation between Trust Assurance and Risk

All governance frameworks operate within a milieu of risk.  The risk assessment process is intended to  consider  all  relevant  risks  and  systematically  analyze  and  triage  them  into  a  manageable  set. Whereas there are a variety of risk treatment options, the main purpose of a governance framework is to convey risk mitigation requirements to reduce risk to an acceptable level (mitigations are not intended to eliminate all risk).

Relying parties of a governance framework depend on the governance framework participant’s ability to mitigate risk.  This is especially important for other ecosystems depending on the reliability of this governance framework to meet its stated objectives as part of a transitive trust scheme.  The ability of  a  governance  framework  to  hold  itself  accountable  to  its  own  objectives  at  its  stated  level  of assurance is embodied within this document.

1.5.3 Key Terms

Instruction: Use and amend as appropriate:

●  Risk can be defined both conceptually and operationally. ISO 31000 defines risk as the “effect of  uncertainty  on  objectives”2,  and  for  organizations,  it  is  the  deviation  from  expected a  more outcomes

(whether  positive  or  negative).

(NIST  800-30)

adopts

2https://www.iso.org/news/ref2263.html#:~:text=Risk%20is%20now%20defined%20as,on%20an%20organi zation's%20decision%20making. Accessed June 2021

Copyright © 2021, Trust Over IP Foundation. Please see terms of use.

Page | 9


ToIP Trust Assurance and Certification Controlled Document Template

traditional/operational  definition  of  risk  “a  measure  of  the  extent  to  which  an  entity  is threatened by a potential circumstance or event3. The NIST definition is more traditional and typically a function of: (i) the adverse impacts that would arise if the circumstance or event occurs;  and  (ii)  the  likelihood  of  occurrence.  Information  security  risks  are  those  risks  that arise  from  the  loss  of  confidentiality,  integrity,  or  availability  of  information  or  information systems  and  reflect  the  potential  adverse  impacts  to  governing  authority  operations  (i.e., mission,  functions,  image,  or  reputation),  governance  assets,  governed  parties,  other organizations, and relying parties.

●  Governing Authorities are organizations responsible for the trust of the ecosystem.  They can empower governing entities to manage the ecosystem and certifying entities to convey trust. ●  Governing  Parties  are  organizations  that  define  trust  criteria  derived  from  governance framework  requirements  that  mitigate  risk  dealing  with  the  security,  confidentiality, availability, processing integrity and privacy of transactions.  They set minimum standards for varying  levels of  assurance  of  assets  that  are  transacted  in the  ecosystem.  They  recognize Auditor  Accreditors  (and  issue  Audit  Accreditor  Credentials  placing  them  on  a  Credential Registry) that set rules for the qualification of auditors and audits to hold ecosystem actors accountable  for  these  minimum  standards  for  levels  of  assurance.  They  review  governed party’s performance audits and accredit them as meeting minimum standards for varying levels of assurance and issue credentials and place them on a Credential Registry so relying parties have assurance that they were issued by the stated governing party.

●  Certifying Party-is an organization empowered to certify governed parties against a set of trust criteria.  They demonstrate compliance by listing the governed party in a trust registry and/or issue them a trust mark.

●  Governed  Parties  which  desire  to  play  a  recognized  role  in  an  ecosystem  evaluate  the auditable  requirements  (trust  criteria)  from  Governing  Parties  and  implement  manual, technical infrastructure and rules engine controls and credential formats to demonstrate its posture that it is compliant with that criterion.  They hold themselves out to a trust assurance scheme  which  evaluates  their  criteria  conformance  resulting  in  auditor  compliance  reports used for continuous improvement or actions taken by governing parties to withdraw a party’s right to participate in their ecosystem.

●  Audit  Accreditors  develop  audit  standards  and  criteria  out  of  governance  framework requirements  developed  from  Governing  Parties.  They  evaluate  applicant  auditors  for  their competence, independence and quality control measures and approve them to attest to audit criteria of governed party practices.  They issue compliance credentials if approved auditors can  attest  to  audit  criteria  without  qualification  and  place  those  credentials  on  credential registries.

●  Auditors  are  independent  professionals  that  are  trained  in  evaluating  technology-based evidence  provided  from  governed  parties  asserting  that  they  are  in  compliance  with  audit criteria set forth by Audit Accreditors.  They issue reports attesting to their opinions which enables Governing Parties to issue compliance credentials to Governed Parties and place them on Credential Registries and add their entry to the Trust Registry.

3 https://csrc.nist.gov/glossary/term/risk. Accessed June 2021

Copyright © 2021, Trust Over IP Foundation. Please see terms of use.

Page | 10


ToIP Trust Assurance and Certification Controlled Document Template

●  Trust Registries are repositories of Governed Parties that are recognized by a Governing Party of an Ecosystem as compliant to the trust criteria of its Governance Framework for reliance within and outside of ecosystem boundaries.

●  Credential  Registries are publicly accessible repositories of credentials issued by parties in and accessed by Verifiers during the process of validating trust. They applied Trust Assurance Criteria to the protection of Credentials in the Registry subject to audit. A Credential Registry is an optional component of the Ecosystem.

1.5.4 RFC 2119

The  Internet  Engineering  Task  Force  (IETF)  is  a  large  open  international  community  of  network designers,  operators,  vendors,  and  researchers  concerned  with  the  evolution  of  the  Internet architecture and the smooth operation of the Internet. It has been operating since the advent of the Internet.  The  IETF  uses  Request  for  Comments  (RFC)  to  convey  “current  best  practice”  to  those organizations seeking its guidance for conformance purposes.

The IETF uses RFC 2119 to define keywords in their own RFCs to indicate variations in requirements. ToIP  has  adapted  the  IETF  RFC  2119  for  use  in  the  Governance  Metamodel,  and  therefore  its applicable use in ToIP-compliant governance frameworks.

RFC 2119 defines keywords as they should be interpreted in the Governance Metamodel.  Users of the Governance Metamodel who follow these guidelines should incorporate the following phrase near the beginning of their document:

The  key  words  "MUST",  "MUST  NOT",  "REQUIRED",  "SHALL",  "SHALL  NOT",  "SHOULD", "SHOULD NOT", "RECOMMENDED",  "MAY", and "OPTIONAL" in this document are to be interpreted as described in RFC 2119.

RFC 2119 defines these keywords as follows:

●  MUST:    This  word,  or  the  terms  "REQUIRED"  or  "SHALL",  mean  that  the  definition  is  an

absolute requirement of the specification.

●  MUST NOT:  This phrase, or the phrase "SHALL NOT", means that the definition is an absolute

prohibition of the specification.

●  SHOULD:  This word, or the adjective "RECOMMENDED", means that there may exist valid reasons in particular circumstances to ignore a particular item, but the full implications must be understood and carefully weighed before choosing a different course.

●  SHOULD  NOT:  This phrase, or the phrase "NOT  RECOMMENDED" means that there may exist valid reasons in particular circumstances when the particular behavior is acceptable or even useful, but the full implications should be understood, and the case carefully weighed before implementing any behavior described with this label.

●  MAY:  This word, or the adjective "OPTIONAL", means that an item is truly optional.  One vendor may choose to include the item because a particular marketplace requires it or because the vendor feels that it enhances the product while another vendor may omit the same item.

Copyright © 2021, Trust Over IP Foundation. Please see terms of use.

Page | 11


ToIP Trust Assurance and Certification Controlled Document Template

Requirements  include  any  combination  of  Machine-Testable  Requirements  and  Human-Auditable Requirements. Unless otherwise stated, all Requirements MUST be expressed as defined in RFC 2119.

●  Mandates are Requirements that use a MUST, MUST NOT, SHALL, SHALL NOT or REQUIRED

keyword.

●  Recommendations are Requirements that use a SHOULD, SHOULD NOT, or RECOMMENDED

keyword.

●  Options are Requirements that use a MAY or OPTIONAL keyword.

An implementation which does not include a particular option MUST be prepared to interoperate with another implementation which does include the option, though perhaps with reduced functionality. In the  same  vein  an  implementation  which  does  include  a  particular  option  MUST  be  prepared  to interoperate with another implementation which does not include the option (except, of course, for the feature the option provides.)

Copyright © 2021, Trust Over IP Foundation. Please see terms of use.

Page | 12


ToIP Trust Assurance and Certification Controlled Document Template

2. Scope

2.1 Governed Roles

Instruction: List the Roles (see scope section of the Governance Framework Scope section) of the Roles that are accountable parties to the mandates of the governance framework.

2.2 Other Relying Parties and/or Stakeholders

Instruction: List other stakeholders or other relying parties (including other ecosystems relying on transitive trust) that have a stake in this trust assurance scheme. Please see the ToIP Governance Metamodel Companion Guide for examples.

2.3 Governed Processes

Instruction: List the high level processes that will be in scope of this trust assurance scheme.  Please see the ToIP Governance Metamodel Companion Guide for examples.

2.4 Artifacts

Instruction: List key components of the governance framework such as credential types, repositories and other artifacts germane to this trust assurance framework.

Copyright © 2021, Trust Over IP Foundation. Please see terms of use.

Page | 13


ToIP Trust Assurance and Certification Controlled Document Template

3. Level of Assurance

Instruction: Indicate whether and what level(s) of assurance is to be included in this trust assurance scheme.  If levels are to be adopted from generally accepted standards, cite the standard(s) below.

3.1 Authoritative Source (ISO 29115, NIST 800-63-3, DIACC, eIDAS, etc.)

Instruction:    Identify  the  source(s)  of  level  of  assurance  used  in  the  trust  assurance  framework. Describe how this source is used in this context.

Copyright © 2021, Trust Over IP Foundation. Please see terms of use.

Page | 14


ToIP Trust Assurance and Certification Controlled Document Template

4.1 Trust Criteria

Trust criteria is the set of mandates within a governance framework which are ascribed by governed roles within the governance framework.  They comprised the set included in section 4.1 <augmented by either jurisdictional criteria (section 4.2) and/or industry criteria (section 4.3) and/or generally accepted information trust criteria (section 4.4).>

4.1 Governance Requirement Criteria

The  set  of  governance  criteria  is  derived  from  all  governance  framework  mandates  (MUST statements).  It has been compiled into a workable set of assessable criteria in the accompanying Trust Criteria Matrix <provide link to the separate Trust Criteria Matrix worksheet>.

4.2 Jurisdictional Criteria

Instruction: Provide link or detail if there are jurisdictional criteria that are part of this trust assurance framework.

4.3 Industry Criteria

Instruction: Provide link or detail if there are industry criteria that are part of this trust assurance framework.

4.4 Generally Accepted Information Trust Criteria

Instruction: Provide link or detail if there are other generally accepted information trust criteria that are part of this trust assurance framework.

Copyright © 2021, Trust Over IP Foundation. Please see terms of use.

Page | 15


ToIP Trust Assurance and Certification Controlled Document Template

5. Trust Assurance Processes

5.1 Trust Assurance Scheme

Based on <include justification for scheme>, the following are trust scheme(s) are operating within this trust assurance framework to assure trust:

Instruction: Select from the follow (or choose another):

Contracts and Agreements
Pledges
Self-Assertion
Auditor Attestation
Certification
Use of Trustmarks

Describe the processes used to implement the scheme in this section or refer to sections within this chapter.

5.1 Trust Assurance Oversight Governance

Instruction: Describe the oversight processes that the governing or administering authority uses to ensure  accountability  of  this  trust  assurance  scheme.    See  the  ToIP  Trust  Assurance  Companion Guide for examples.

5.2 Governed Party Processes

Instruction: Describe the assertion and/or attestation processes that each set of governed parties use  to  ensure  accountability  of  this  trust  assurance  scheme.  See  the  ToIP  Trust  Assurance Companion Guide for examples.

5.3 Auditor Processes

Instruction:  Describe  the  assessment  and/or  attestation  processes  that  auditors  use  to  ensure accountability of this trust assurance scheme. See the ToIP Trust Assurance Companion Guide for examples.

5.4 Audit Accreditor Processes

Instruction: Describe the accreditation processes that audit accreditors use to ensure accountability of this trust assurance scheme. See the ToIP Trust Assurance Companion Guide for examples.

Copyright © 2021, Trust Over IP Foundation. Please see terms of use.

Page | 16


ToIP Trust Assurance and Certification Controlled Document Template

5.5 Certification Body Processes

Instruction: Describe the certification processes that certification bodies use to ensure accountability of this trust assurance scheme. See the ToIP Trust Assurance Companion Guide for examples.

5.6 Trust Mark Processes

Instruction: Describe the set of trust mark processes that enable the use of trust marks within this trust assurance scheme. See the ToIP Trust Assurance Companion Guide for examples.

Copyright © 2021, Trust Over IP Foundation. Please see terms of use.

Page | 17


ToIP Trust Assurance and Certification Controlled Document Template

The Trust Over IP Foundation (ToIP) is hosted by the Linux Foundation under its Joint Development Foundation legal structure. We produce a wide range of tools and deliverables organized into five categories:

  Specifications to be implemented in code   Recommendations to be followed in practice   Guides to be executed in operation   White Papers to assist in decision making   Glossaries to be incorporated in other documents

ToIP is a membership organization with three classes—Contributor, General, and Steering.

The work of the Foundation all takes place in Working Groups, within which there are Task Forces self-organized  around  specific  interests.  All  ToIP  members  regardless  of  membership  class  may participate in all ToIP Working Groups and Task Forces.

When  you  join  ToIP,  you  are  joining  a  community  of  individuals  and  organizations  committed  to solving  the  toughest  technical  and  human  centric  problems  of  digital  trust.   Your  involvement  will shape the future of how trust is managed across the Internet, in commerce, and throughout our digital lives. The benefits of joining our collaborative community are that together we can tackle issues that no single organization, governmental jurisdiction, or project ecosystem can solve by themselves. The results  are  lower  costs  for  security,  privacy,  and  compliance;  dramatically  improved  customer experience, accelerated digital transformation, and simplified cross-system integration.

To learn more about the Trust Over IP Foundation please visit our website, https://trustoverip.org.

Licensing Information:
All Trust Over IP Foundation deliverables are published under the following licenses:

Copyright mode: Creative Commons Attribution 4.0 International licenses http://creativecommons.org/licenses/by/4.0/legalcode

Patent mode: W3C Mode (based on the W3C Patent Policy) http://www.w3.org/Consortium/Patent-Policy-20040205

Source code: Apache 2.0. http://www.apache.org/licenses/LICENSE-2.0.htm

Copyright © 2021, Trust Over IP Foundation. Please see terms of use.

Page | 18



---

## 🔗 **Navigation**

- [📁 Back to Resources](../Resources/)
- [📁 Back to Project](../)

---

*This document was automatically converted from PDF format using the Universal PDF to Markdown Converter*
