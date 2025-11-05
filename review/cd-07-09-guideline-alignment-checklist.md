---
title: CD-07/CD-09 ガイドライン整合チェックリスト
date: 2025-10-07
status: draft
---

## 目的
`CD-07 Information Trust Requirements` と `CD-09 Legal Agreements` が ToIP ガイドラインに整合しているかを網羅的に点検するためのチェックリスト。

## 使い方
- 各項目に対して: [OK] 充足 / [GAP] 不足 / [N/A] 非該当 を記録し、出典と証跡をリンクする。
- 出典は `@guideline/` 該当節、および `docs/cd/` の該当章節を相互参照する。

## 凡例
- 証跡: 設計/方針/手順/ログ/契約/監査報告 等
- 出典: ガイドライン原典（相対パスとセクション）と CD 本文（相対パスと章節）

---

### A. 横断: リスク・アシュアランス・証拠設計（CD-07/09 共通）
1. リスクアセスメントが実施され、残余リスク許容水準が定義済みか（ISO 31000/NIST 800-30 参照）。
   - 出典: @guideline/ToIP-Risk-Assessment-Companion-Guide (リスク定義/手順)；@guideline/ToIP-Trust-Assurance-and-Certification-... (1.5.2)
   - 証跡: リスク登録簿、評価方法、見直し記録
2. MUST 要件が明確化され、MUST/SHOULD/MAY の区別が一貫して適用されているか（RFC 2119）。
   - 出典: @guideline/ToIP-Trust-Criteria-Matrix-Companion-Guide（MUST原則）
   - 証跡: 要件カタログ、タグ付けポリシー
3. トラストアシュアランス枠組み（評価レベル、役割、監査/認証の関与）が定義されているか。
   - 出典: @guideline/ToIP-Trust-Assurance-and-Certification-...（スキーム定義）
   - 証跡: スキーム記述、責任分担、年度サイクル
4. 証拠種別（十分性/適切性/説得性）と収集・保持・提示プロセスが定義されているか。
   - 出典: @guideline/ToIP-Trust-Criteria-Matrix-Companion-Guide（Evidence列の要件）
   - 証跡: 証跡カタログ、監査用リポジトリ設計

---

### B. CD-07 整合（Information Trust Requirements）
5. 情報信頼5要素（可用性/セキュリティ/処理完全性/機密性/プライバシー）を包含する内部統制が定義されているか。
   - 出典: @guideline/ToIP-Governance-Metamodel-Specification-...（Information Trust Requirements 節）
   - 証跡: ポリシー群、統制点マップ
6. プライバシー・バイ・デザインとデフォルトのデータ保護が組み込まれているか（同意/通知/保有期間/削除/開示/訂正/可搬性）。
   - 出典: @guideline/ToIP-Risk-Assessment-Companion-Guide（Privacy by Design 言及）
   - 証跡: 同意管理仕様、データ主体権利手順、保持スケジュール
7. ログ/監査証跡の要件が定義され、改ざん耐性と可監査性が確保されているか。
   - 出典: @guideline/ToIP-Trust-Criteria-Matrix-Companion-Guide（Evidence/Techniques）
   - 証跡: ログ設計、署名/ハッシュ、保持期間
8. リスク評価結果が CD-07 の統制要求（MUST）にトレースされているか。
   - 出典: @guideline/ToIP-Trust-Assurance-and-Certification-...（リスクと統制の連関）
   - 証跡: リスク→統制トレーサビリティ、影響度閾値
9. 関係者（CISO/CPO 等）と責任分掌が明確化されているか。
   - 出典: @guideline/ToIP-Governance-Metamodel-Specification-...（役割/責任）
   - 証跡: RACI、委任文書

---

### C. CD-09 整合（Legal Agreements）
10. 契約/合意の構成要素（当事者/定義/適用範囲/優先順位/変更/監査/責任/保証/免責/存続）が体系化されているか。
    - 出典: @guideline/ToIP-Governance-Framework-Matrix-Companion-Guide（法的コントロール参照）
    - 証跡: 契約テンプレート、条項対照表
11. 準拠法・管轄・紛争解決（ADR）方針が定義され、越境データ移転の体制と DPA/標準条項等の付録が整備されているか。
    - 出典: @guideline/ToIP-Trust-Assurance-and-Certification-...（Jurisdictional Criteria）
    - 証跡: DPA/ SCC/ BCR 等、移転影響評価
12. 監査権・証憑提示義務・改善要求/是正手続が条項化され、トラストアシュアランス・スキームと整合しているか。
    - 出典: @guideline/ToIP-Trust-Criteria-Matrix-Companion-Guide（監査技法/証拠）、Trust Assurance Template
    - 証跡: 監査条項、監査計画/頻度、是正期限
13. 責任制限・補償（Indemnity）・保険等のリスク配分が、リスク評価と釣り合っているか。
    - 出典: ガイドラインのリスク/コントロール連関記述
    - 証跡: 責任上限設計、保険付保証跡

---

### D. 運用・継続的改善
14. トラストクリテリア・マトリクス（TCMT）が CD の MUST 要件を反映し、列構成（Mandate/Control Practice/Evidence/Audit Techniques 等）が充足しているか。
    - 出典: @guideline/ToIP-Trust-Criteria-Matrix-Companion-Guide
    - 証跡: 最新 TCMT、変更履歴
15. 年次/定期の見直し（リスク・要件・証拠・契約）のサイクルとトリガーが定義されているか。
    - 出典: Trust Assurance Template（運用有効性）
    - 証跡: 年次計画、レビュー記録
16. 役割ごとの教育/周知・エビデンス生成の自動化（CAAT/データ分析等）の方針があるか。
    - 出典: TCMC Guide（CAAT/監査サンプリング）
    - 証跡: 教育計画、ツール設定、ダッシュボード

---

### 参考（相対パス）
- @guideline/ToIP-Risk-Assessment-Companion-Guide-V10-2021-08-24_reflow.md
- @guideline/ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V10-2021-10-19_reflow.md
- @guideline/ToIP-Trust-Criteria-Matrix-Companion-Guide-V10-2021-10-19_reflow.md
- @guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md
- @guideline/ToIP-Governance-Framework-Matrix-Companion-Guide-V10-2021-10-19_ocr.md


