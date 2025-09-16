---
title: Controlled Documents テンプレート作成 計画（フェーズ1）
date: 2025-09-16
---

## 目的
フェーズ1において、Controlled Documents（以下「CD」）の共通テンプレートおよび各CDの目次雛形を準備する。以降フェーズ2で本文を拡充できるよう、参照順序・作成ルール・受け入れ基準を明確化する。

## 対象範囲（CD）
- CD-02 Risk Assessment
- CD-03 Trust Assurance and Certification
- CD-04 Governance Requirements
- CD-05 Business Requirements
- CD-06 Technical Requirements
- CD-07 Information Trust Requirements
- CD-08 Inclusion, Equitability, Accessibility
- CD-09 Legal Agreements

## 参照優先順位（出典ポリシー）
1) `docs/guideline/` に明示的テンプレートや作成ガイダンスがある場合はそれに従う（章立て・用語の優先適用）
2) 1) が無い場合、`docs/samples/vlei/`（vLEI EGFの該当CD）を一次参照
3) それでも不足する場合は `docs/samples/sovrin/` および `docs/samples/Yoma/` を補完参照

- 出典は各テンプレートの末尾「参考・出典」に相対パスで明記する
- 用語は `docs/CD-01_glossary.md` を正とし、初出時に注釈（和訳・原語・出典）を付す

## 成果物（フェーズ1）
- 共通テンプレート: `docs/templates/CD-XX_template.md`
- 個別CDの目次雛形（本文は骨子のみ）
  - `docs/templates/CD-02_risk-assessment_template.md`
  - `docs/templates/CD-03_trust-assurance_template.md`
  - `docs/templates/CD-04_governance-requirements_template.md`
  - `docs/templates/CD-05_business-requirements_template.md`
  - `docs/templates/CD-06_technical-requirements_template.md`
  - `docs/templates/CD-07_information-trust-requirements_template.md`
  - `docs/templates/CD-08_inclusion-equitability-accessibility_template.md`
  - `docs/templates/CD-09_legal-agreements_template.md`

## 受け入れ基準
- すべてに最小フロントマター（title/date）を付与
- 章立ては優先出典（guideline → vLEI → その他）と整合
- 共通セクションを保持（目的、適用範囲、用語・定義、役割と責任、要件、監査/適合性、リスク/統制、レビュー/変更管理、付録/参考・出典）
- `plan/phase1/benchmarks.md` の「優先度A」参照とズレがない

## 作成方針（骨子）
- 共通テンプレ（`CD-XX_template.md`）
  - 目的 / 適用範囲
  - 用語・定義（`CD-01_glossary.md` 参照）
  - 役割と責任（ロール定義は ToIP Metamodel と整合）
  - 要件（必須/推奨の区分、適合証拠の例）
  - リスクと統制（該当する場合）
  - 監査・適合性評価（TAF/Assurance Levels へのブリッジ）
  - レビュー/変更管理（版管理、改定トリガー）
  - 付録 / 参考・出典（相対パスとセクション番号で引用）

## 作業ステップ（フェーズ1）
1. 出典抽出と章立て比較
   - 各対象CDについて、優先順位に従い章立てを抜粋
   - 抜け/差分を洗い、共通テンプレに反映
2. 共通テンプレ v0 作成（CD-XX）
   - 章の順序・語句の統一（英日併記の方針を適用）
3. 個別CD 目次雛形 v0 作成
   - 最小セクションのみ配置し、本文はプレースホルダ
4. クロスチェック
   - `benchmarks.md` の A 優先参照を確認
   - 相互参照（例：CD-03 と CD-07 の監査観点）をリンク

## チェックリスト（進捗管理）
- [ ] 共通テンプレ（CD-XX）
- [ ] CD-02 Risk Assessment 目次雛形
- [ ] CD-03 Trust Assurance and Certification 目次雛形
- [ ] CD-04 Governance Requirements 目次雛形
- [ ] CD-05 Business Requirements 目次雛形
- [ ] CD-06 Technical Requirements 目次雛形
- [ ] CD-07 Information Trust Requirements 目次雛形
- [ ] CD-08 Inclusion, Equitability, Accessibility 目次雛形
- [ ] CD-09 Legal Agreements 目次雛形

## 主要参照（相対パス）
- ガイドライン
  - `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md`
  - `docs/guideline/ToIP-Governance-Framework-Matrix-Companion-Guide-V10-2021-10-19_reflow.md`
  - `docs/guideline/ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V10-2021-10-19_reflow.md`
  - `docs/guideline/ToIP-Trust-Criteria-Matrix-Companion-Guide-V10-2021-10-19_reflow.md`
  - `docs/guideline/ToIP-Risk-Assessment-Companion-Guide-V10-2021-08-24_reflow.md`
- vLEI（一次参照）
  - CD-02: `docs/samples/vlei/2023-12-15_vlei-egf-v30-risk-assessment_v12-final_reflow.md`
  - CD-03: `docs/samples/vlei/2025-04-16_vlei-egf-v30-trust-assurance-framework_v15_final_reflow.md`
  - CD-04: `docs/samples/vlei/2022-12-16_vlei-egf-v30-governance-requirements_v10-final_reflow.md`
  - CD-05: `docs/samples/vlei/2022-12-16_vlei-egf-v30-business-requirements_v10-final_reflow.md`
  - CD-06: `docs/samples/vlei/2025-04-16_vlei-egf-v30-technical-requirements-part-1-keri-infrastructure-2024_v13_final_reflow.md`
  - CD-07: `docs/samples/vlei/2025-04-16_vlei-egf-v30-vlei-ecosystem-information-trust-policies-2024_v12_final_reflow.md`
  - CD-08: （該当一次参照未確認。まずは guideline、なければ Sovrin/Yoma を補完参照）
  - 参考: `docs/samples/vlei/2025-04-16_vlei-egf-v30-legal-entity-*.md`（ロール/識別子の定義整合）
- その他サンプル（補完参照）
  - Sovrin: `docs/samples/sovrin/`（Master、TAF、各ポリシー）
  - Yoma: `docs/samples/Yoma/BusinessRequirements_YomaRules_InterimGF_v1_Mar22docx_ocr.md`

## 付記（整合・表記）
- 章番号は出典の原則を尊重しつつ、リポジトリ内での一貫性を優先
- 日本法に関する注記（個人情報、同意、署名等）はプレースホルダを用意し、フェーズ2で具体化
- 英語原語は括弧併記（例：適合性評価（Conformity Assessment））


