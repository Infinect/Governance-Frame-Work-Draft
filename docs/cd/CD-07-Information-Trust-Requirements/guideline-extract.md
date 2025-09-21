# Guideline Extracts (MUST/SHOULD)

- [MUST] Risk assessors MUST consider sensitivity of data flow and storage across the network; ToIP ecosystems are intended to be built with Privacy by Design and data protection by default.（出典: `docs/guideline/ToIP-Risk-Assessment-Companion-Guide-V10-2021-08-24_reflow.md` §2.x）
- [SHOULD] A broader community of stakeholders SHOULD contribute perspectives on privacy/security risks (legal, privacy, security, system development, users).（出典: 同上 §2.x）
- [MUST] Users MUST authenticate to network resources prior to access; activation data for private keys MUST use biometrics or complex passwords; restoration of access MUST be segregated duties.（出典: `docs/guideline/Issuer-Requirements-Guide-V001-2024-01-30_reflow.md` §3.3.7）
- [SHOULD] Public keys SHOULD be stored in a publicly accessible repository with high availability; issuers SHOULD notify holders of PII responsibilities; issuers SHOULD adhere to enforceable privacy laws.（出典: 同上 §3.1.x）
- [MUST] Security audit logs MUST be generated for all issuer system security events; logs SHOULD be automatically collected and retained for audits.（出典: 同上 §3.3.x）
- [SHOULD] Incident response and disaster recovery plans SHOULD exist; suspected compromise SHOULD trigger independent third-party investigation.（出典: 同上 §3.7.x）

備考: CD-07本文では上記をセクション 5.x（セキュリティ/プライバシー/ログ/インシデント）に対応付け、適合証拠例（ログ、設定、手順、監査レポート等）を併記する。
