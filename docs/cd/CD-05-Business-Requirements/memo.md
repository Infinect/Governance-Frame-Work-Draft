# CD6 — Business Requirements
-ソースコードからの自動生成物であり、内容と項目について精査が必要です。

## BR-1 Value Exchange & Roles
- **MUST** define value for each role:  
  Issuer (trusted attestations) / Holder (portable proofs) / Verifier (faster, auditable hiring decisions).
- **SHOULD** define pricing: issuance volume tiers, verification API calls, support/SLA plans.

## BR-2 Business Rules
- **MUST** document **data minimization** and **retention/deletion** rules aligned to hiring purposes.
- **SHOULD** define KPIs (issuance success rate, verification success rate, SLA adherence) and corrective actions.

## BR-3 Decision Support
- **SHOULD** document the **role of VC as evidence** (not the sole determinant) in hiring workflows.
- **SHOULD** specify risk-based additional checks (high-risk roles, regulatory obligations).

## BR-4 Accountability & Audit
- **MUST** define audit log access, disclosure procedures, periodic internal audits (scope/frequency).
- **SHOULD** define complaint handling, **SLOs**, corrective & preventive action (CAPA) loops.

## BR-5 Sustainability & BCP
- **MUST** define BCP/DR: key rotation playbooks, failover, recovery RTO/RPO targets.
- **SHOULD** plan capacity scale-up (infra, support staffing) with cost projections.

## BR-6 Contracting & Compliance
- **MUST** align with **Terms of Use**, **DPA**, **SLA**; specify audit rights and subcontractor controls.
- **SHOULD** address **APPI** (or relevant data protection laws), cross-border transfer mechanisms, and record of processing.

## BR-7 Dispute Resolution & Sanctions
- **MUST** define breach classification, sanctions (suspension/termination), dispute resolution steps and venues.

## BR-8 Revocation / Renewal / Expiry Policies
- **SHOULD** set credential **expiry**, **renewal**, and **reissuance** conditions; notify holders of expiring/revoked credentials.

## BR-9 Commercial Model
- **SHOULD** clarify fee schedules, invoicing cadence, credits/refunds, support tiers (Standard/Priority).

## BR-10 Roadmap & Interoperability
- **SHOULD** roadmap optional adoption of **OID4VCI/VP**, **Status List**, **Deep Link** hardening, and (where useful) **ACDC/SAID**-like auditability.
