# 1. Purpose

This Controlled Document organizes the legal relationships among the parties below and clarifies mandatory contract terms to be agreed between them:

1) Service Provider and Issuer  
2) Service Provider and Verifier  
3) Service Provider and Holder  
4) Issuer and Holder  
5) Verifier and Holder

# 2. Scope

- This CD applies to and binds the parties listed in §1.

# 3. Terminology and Definitions

- The authoritative source for terms is `CD-01_glossary.md` (Glossary). English originals are shown where applicable.
- Normative keywords follow RFC 2119/8174 (BCP 14) and are interpreted normatively only when in ALL CAPS.
- Terms and definitions for this scheme follow this CD and the Glossary.

# 4. Roles and Responsibilities

The roles and responsibilities of each party are as follows.

|  | Role | Responsibility |
| :---- | ----- | ----- |
| Service Provider | Establishes and provides the system to realize this scheme and organizes procedures and contractual relationships for issuance, delivery, and verification of VCs | Establish contractual rights/obligations enabling other parties to issue, deliver, and verify VCs appropriately; prevent tampering with VC-related information; build systems to prevent leakage of VC-related information |
| Holder | Upon a verification request from a Verifier, requests issuance from an Issuer and, at the Holder’s discretion, delivers the issued VC to the Verifier | Request issuance, obtain VC, and deliver VC |
| Issuer | Issues a VC upon a Holder’s issuance request | Do not issue a VC that is inconsistent with facts |
| Verifier | Requests presentation of a VC from a Holder and receives the VC from the Holder | Do not use a received VC beyond the stated purpose |



# 5. Contract terms between the Service Provider and Issuer

## 5.1 General contract conditions

When the contract between the Service Provider and the Issuer is organized as terms of service, it is common to include the following provisions as general terms:

1. Procedures for entering into the service use contract (the “Use Agreement” means the contract for service use concluded under the terms of service)
2. Priority between the terms of service and the Use Agreement
3. Amendments to the terms of service
4. Changes to registration information
5. Subcontracting (and, where applicable, subprocessing)
6. Changes to service content
7. Temporary suspension or interruption of the service
8. Description of service content
9. Management of credential information
10. Service fees
11. Default interest
12. Use by employees and other personnel
13. Preparation of subscriber’s equipment necessary to use the service
14. Prohibited acts
15. Confidentiality (non-disclosure)
16. Processing of personal data / handling of personal information
17. Intellectual property ownership and license terms
18. Warranties; disclaimers of warranties
19. Responsibility for third-party disputes
20. Limitation of liability (liability cap)
21. Exclusions of liability
22. Term of the contract
23. Termination for convenience (if permitted)
24. Termination for cause
25. Exclusion of antisocial forces
26. Acceleration (loss of the benefit of time)
27. Measures upon termination/expiration
28. Survival
29. Notices
30. No assignment (of rights and obligations)
31. Severability
32. Governing law
33. Jurisdiction (preferably exclusive jurisdiction)

## 5.2 Points requiring particular attention

### 5.2.1 Period to issuance by the Issuer

**Premise (issues):**

- Risk of issuance delay: After the Holder requests issuance from the Issuer, the Issuer may leave the request unattended for a long period.
- Problem with a single uniform period: Because the content of VCs can vary, prescribing a single period may impose undue burden on Issuers.

**[MUST] Issuance period**

- [LA-5.2.1.1] [MUST] Specify the VC issuance period: State, in the terms between the Service Provider and the Issuer, the period from receipt of an issuance request to issuance.

**[SHOULD] Flexible period setting**

- [SHOULD] Default period with modification clause: Set a default period for issuance, and allow modification of that period by agreement between the Issuer and the Holder.

### 5.2.2 Obligation of the Issuer to issue

**Premise (legal background):**

- No statutory obligation: There is no statutory obligation for the Issuer to issue a VC; therefore, if an issuance obligation is to be imposed, it must be prescribed by contract.
- Impact on participation: Imposing a strict issuance obligation may discourage Issuers from joining the scheme.

**[MUST] Contractual obligation**

- [LA-5.2.2.1] [MUST] If an issuance obligation is to be imposed, expressly provide for that obligation in the contract.

**[SHOULD] Enumerated exceptions**

- [LA-5.2.2.2] [MUST] While making issuance the general rule, enumerate specific, limited grounds for refusal. Example exceptions:
  - (i) The Issuer proves it does not possess information about the Holder requesting issuance.
  - (ii) The Holder requesting issuance left the Issuer’s employment long ago.

### 5.2.3 Prohibition on issuing VCs inconsistent with facts

**Premise (system limits):**

- Scope of tamper resistance: While the scheme prevents post-issuance tampering, it cannot prevent an Issuer from issuing a VC inconsistent with facts.
- Efficacy concerns: A mere contractual prohibition may not by itself ensure efficacy in preventing false issuance.
- Negligence considerations: Sanctioning negligent mistakes may unduly burden Issuers.

**[MUST] Prohibition**

- [LA-5.2.3.1] [MUST] Include a clause prohibiting issuance of VCs inconsistent with facts.

**[SHOULD] Sanctions and limitation to intent**

- [SHOULD] Provide measures upon discovery of false issuance, such as: (i) termination, (ii) liquidated damages or contractual penalty (if enforceable under governing law).
- [SHOULD] Limit the definition to intentional false issuance (i.e., issuance with knowledge of and acceptance of inconsistency).

## 5.3 Processing of personal data

### 5.3.1 Issuance of VCs

**Premise (handling of personal data):**

- VCs may include personal data such as work history or qualifications.
- Legal arrangement: The Issuer’s issuance of a VC to the Holder, and provision to a Verifier, are not deemed “third-party provision” under APPI Article 27, because (i) issuance is at the Holder’s request, and (ii) the Holder’s own information is being provided to the Holder or per the Holder’s instructions.

### 5.3.2 Retention of underlying information

**Premise (retention considerations):**

- Need to determine whether underlying information must be retained and, if so, the retention period after a Holder leaves the Issuer’s employment.
- Under the APPI, once a Holder has left, the original purposes of use are generally achieved, and use beyond those purposes is not permitted (APPI Article 18(1)).
- Scheme viability: If underlying information is deleted, issuance often occurs after separation and the scheme may fail.

**[MUST] Contract provisions on retention**

- [LA-5.3.2.1] [MUST] In the contract between the Issuer and the Service Provider, specify: (i) whether retention of underlying information is required; and (ii) if required, the retention period after the Holder’s separation.

**[MUST] Holder consent**

- [LA-5.3.2.2] [MUST] The Service Provider MUST obtain the Holder’s consent to: (i) the Issuer retaining underlying VC information after separation to the extent necessary to achieve the purposes of issuance under this scheme, and (ii) the Issuer’s use of such information to create VCs.


# 6. Contract terms between the Service Provider and Verifier

## 6.1 General contract conditions

When organized as terms of service, include the same general provisions listed in §5.1.

## 6.2 When a company acts as both Issuer and Verifier

**Premise (overlapping roles):**

- The same company may serve as Issuer in some relationships and as Verifier in others. The benefits as Verifier may offset burdens as Issuer.

**[SHOULD] Unified contract**

- [SHOULD] Prepare a single integrated contract (single terms of service) covering both the Issuer-facing and Verifier-facing relationships for efficiency and flexibility.

## 6.3 Points requiring particular attention

### 6.3.1 Disclaimers where the Verifier may not obtain a VC

**Premise (risks):**

- The Verifier may fail to obtain a VC because: (i) the Issuer does not issue, or (ii) the Holder does not deliver the VC to the Verifier.
- If the Verifier pays fees to the Service Provider, this creates a risk of paying without receiving a VC.

**[MUST] State the risk**

- [LA-6.3.1.1] [MUST] Clearly state in the contract that a VC is not guaranteed to be presented.

**[SHOULD] Refund conditions (choose one approach)**

- [SHOULD] Method 1 (no refund): Provide that fees paid are non-refundable even if a VC is not presented. If adopted, draft the no-refund clause clearly.
- [SHOULD] Method 2 (refund): Provide for a full or partial refund if a VC is not presented.

### 6.3.2 Accuracy of VC content

**Premise (risks):**

- Holder-side tampering is controlled by the system, but the Issuer may still issue a VC inconsistent with facts.

**[MUST] Disclaimers and limitation of warranties**

- [LA-6.3.2.1] [MUST] Disclaimers regarding VC accuracy: State that a VC may be inconsistent with facts.
- [LA-6.3.2.2] [MUST] Limit the warranty scope: Make clear that (i) the system prevents tampering by the Holder, and (ii) the Service Provider is not responsible for an Issuer’s issuance of VCs inconsistent with facts.

## 6.4 Processing of personal data

### 6.4.1 Delivery of VCs

**Premise (personal data handling):**

- VCs may contain personal data.
- Legal arrangement: The Verifier’s receipt of a VC from the Holder is treated as direct acquisition from the data subject, not a third-party provision under APPI Article 27.
- Where a VC contains special care-required personal information, the Verifier would typically need consent; however, because the information is directly obtained from the Holder, consent is deemed present.

### 6.4.2 Purposes of use

**[MUST] Notice/announcement and use within scope**

- [LA-6.4.2.1] [MUST] Notice or public announcement of purposes of use to the Holder (APPI Articles 17 and 21(1)).
- [LA-6.4.2.2] [MUST] Use within the scope of the notified/announced purposes.

### 6.4.3 Management of VCs

**Premise (need for controls):**

- VCs may contain personal or privacy-related information. The longer a Verifier retains them, the higher the leakage risk.

**[SHOULD] Contractual controls**

- [SHOULD] Specify management standards in the Service Provider–Verifier contract, e.g.: (i) manage at a standard at least equivalent to the Verifier’s trade secrets; (ii) implement security control measures required by the APPI.

**[SHOULD] Retention limits**

- [SHOULD] Provide for deletion after a defined period following receipt. As VCs are held only as part of hiring activities, delete upon decision not to hire; if hiring, set a retention period in consultation with the Holder.


# 7. Contract terms between the Service Provider and Holder

## 7.1 General contract conditions

When organized as terms of service, include the same general provisions listed in §5.1.

## 7.2 Application-related contract conditions

**Premise (duality of the contract):**

- The Service Provider–Holder contract usually covers: (i) use of services under this scheme, and (ii) use of the application (software).
- While combined terms are possible, it is preferable to separate service-use clauses and application-use clauses.

**[SHOULD] Application-use clauses**

- [SHOULD] Include clauses such as: (i) operating conditions, (ii) warranties and disclaimers for operation, (iii) responsibility for device issues arising from use, and (iv) no obligation to provide updates.

## 7.3 Points requiring particular attention

### 7.3.1 Holder’s freedom of decision regarding VCs

**Premise (Holder’s rights):**

- The Holder should have freedom to decide: (i) whether to request issuance from the Issuer upon a Verifier’s request to present a VC; and (ii) whether to deliver an issued VC to the Verifier. Given privacy interests, the Holder’s decision should be respected even if, from a service-design standpoint, unconditional issuance might be preferred.

**[MUST] Ensure decision-making freedom**

- [LA-7.3.1.1] [MUST] Ensure the Holder’s freedom to: (i) decide whether to request issuance from the Issuer, and (ii) decide whether to deliver the VC to the Verifier.

### 7.3.2 Consumer Contract Act

**Premise (applicability):**

- The Holder will often be a general consumer; the Consumer Contract Act may apply to the Service Provider–Holder contract.

**[MUST] Compliance with the Act**

- [LA-7.3.2.1] [MUST] Avoid void clauses, such as: (i) clauses fully exempting the business operator from liability for breach of contract or tort, or granting the operator discretion to determine the existence of liability (Article 8(1)); (ii) if partially exempting liability for slight negligence, make clear that the exemption is limited to slight negligence; otherwise the clause may be void in its entirety (Article 8(3)).
- [LA-7.3.2.2] [MUST] Valid scope of limitation: A clause limiting liability only where the business operator is merely slightly negligent (i.e., not willful or grossly negligent) can be valid, provided it clearly states the limitation applies only to slight negligence (Article 8(3)).

## 7.4 Processing of personal data

### 7.4.1 Relationship with the Service Provider

**Premise (legal options):**

- Where VCs contain personal data, the relationship may be characterized as either: (i) the Service Provider as an entrusted processor of the Holder’s personal data; or (ii) the “cloud exception” where the Service Provider does not handle the Holder’s personal data.
- Determination depends on whether the Service Provider handles the Holder’s personal data (see APPI Guidelines Q&A Q7-53).

**Premise (legal effects):**

- Entrusted-processor scheme: The Service Provider handles the Holder’s personal data on the Holder’s behalf and MUST implement security control measures under the APPI.
- Cloud-exception scheme: The Service Provider is deemed not to receive personal data; obligations as an entrusted processor do not arise, though contractual data management obligations typically apply.

**Premise (conditions for the cloud exception):**

- Both of the following are required: (i) technical access controls preventing the Service Provider’s access to the Holder’s personal data; and (ii) contractual prohibition on such access (see Q&A Q7-53: contractual prohibition and appropriate access control).

**Adopted scheme:**

- This scheme adopts the cloud-exception model. Note that the Service Provider still holds Holder account information for the service; it merely does not handle the personal data contained in VCs.

**[MUST] Contractual prohibition**

- [LA-7.4.1.1] [MUST] Include a clause prohibiting the Service Provider from accessing the Holder’s personal data contained in VCs to satisfy the legal conditions for the cloud exception.

### 7.4.2 Relationship with the Issuer

**Premise (post-separation retention):**

- The Holder requests issuance of a VC from the Issuer, often after separation; retention of underlying information by the Issuer may otherwise exceed the original purposes of use.

**[SHOULD] Consent obtained by the Service Provider**

- [SHOULD] The Service Provider SHOULD obtain the Holder’s consent on behalf of the Issuer for: (i) the Issuer’s retention of underlying VC information after separation, and (ii) the Issuer’s use of such information for VC creation.

### 7.4.3 Relationship with the Verifier

**Premise (delivery process):**

- The Holder delivers to the Verifier a VC issued by the Issuer using the Service Provider’s system; legally, the Holder provides the personal data directly to the Verifier, while the Service Provider does not handle the personal data contained in VCs.


# 8. Common matters

## 8.1 Governing law

While the parties can designate different governing laws across relationships, doing so can impair unified, consistent dispute resolution. The governing law SHOULD be the same across relationships. Note: Even if the contracts designate Japanese law, GDPR will still apply in contexts where GDPR applies; the choice of Japanese governing law does not displace GDPR.

## 8.2 Data Processing Agreement (DPA)

**Premise (overview):**

- A DPA is a legally binding agreement between a data controller and a data processor regarding processing performed on behalf of the controller. Under Japanese law, provision of personal data accompanying entrustment is not a third-party provision (APPI Article 27(5)(i)); the “DPA” label is not required if the substance of entrustment is captured in contract clauses.

**[MUST] Under GDPR**

- [LA-8.2.1.1] [MUST] GDPR Article 28 requires a DPA when a controller entrusts processing to a processor.

**[SHOULD] DPA contents (GDPR)**

- [SHOULD] Include at least: (i) subject matter, nature, purposes, and duration of processing; (ii) types of personal data and categories of data subjects; (iii) duty to act on controller’s documented instructions; (iv) confidentiality; (v) security measures; (vi) subprocessing; (vii) cooperation for data subject rights; (viii) deletion or return upon termination.

## 8.3 Service Level Agreement (SLA)

**Premise (overview):**

- An SLA defines service quality commitments and typically forms part of the service contract. Failure to meet an SLA standard may constitute breach. Alternatively, Service Level Objectives (SLOs) MAY be used to set targets that do not automatically trigger breach, depending on clause drafting and the nature of the shortfall.

**[SHOULD] SLA contents**

- [SHOULD] Include: scope of services; availability, response and resolution time targets; reporting obligations; remedies for shortfalls (service credits, refunds); and exclusions (force majeure, customer-caused incidents).

## 8.4 Subcontractors (service providers)

**[MUST] Management of outsourcing**

- [LA-8.4.1.1] [MUST] Each of the Service Provider, Issuer, and Verifier MAY outsource all or part of its activities to third parties.
- [LA-8.4.1.2] [MUST] Impose obligations on subcontractors equivalent to those of the outsourcing party, and select subcontractors with the capability to perform those obligations.
