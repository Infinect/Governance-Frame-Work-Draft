---
title: CD-08 Guideline Conformance Summary
date: 2025-10-06
status: draft
---

## 目的
`CD-08 Inclusion, Equitability, and Accessibility` が内部ガイドラインおよびサンプル（Yoma/Sovrin）に整合していることを簡潔に示す。

## 対象ガイドライン/サンプル
- ToIP Governance Metamodel Companion Guide（GMCG）
- ToIP Trust Criteria Matrix Companion Guide（TCMCG）
- WCAG 2.2 AA / JIS X 8341-3, WAI-ARIA APG 1.2
- サンプル: Yoma（Information/Technical Requirements）, Sovrin（GF v2/Master）

## 結論（サマリ）
- RFC 2119/8174 の明示と一意参照（IEA-x.y は採用せず、章番号で管理）を維持。
- §6.1 にWCAG/JISの適合、重大変更時の自動/手動テスト（付録13.3に準拠）を要求。
- §6.2 に非デジタル代替/代理提示の運用SOPを追加し、`CD-07`/`CD-09`/`CD-04`/`CD-05` と整合。
- §7 にコアKPI（言語カバレッジ、a11y回帰、苦情SLA）を定義し、頻度/責任ロールを明示（`CD-03`整合）。
- 付録13.2 に EIA 最小様式を追加し、透明性（§6.4）と連動。

## 準拠詳細（要点別）
- ガバナンス・相互参照（GMCG）: §2/§3/§10/§11、年次公開（§6.4）、`changelog.md` 運用。
- 基準/証拠（TCMCG）: 証拠に「評価頻度/責任ロール」を付記（§9, §7）。
- アクセシビリティ標準: WCAG 2.2 AA + JIS、APG 1.2（付録13.3チェック項目）。
- サンプル整合: Yomaの平易言語/多言語/伴走支援、Sovrinの救済/透明性の原則。

## 参照
- `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md`
- `docs/guideline/ToIP-Trust-Criteria-Matrix-Companion-Guide-V10-2021-10-19_reflow.md`
- `docs/samples/Yoma/InformationTrustRequirements_YomaRules_InterimGF_v1_Mar22docx_reflow.md`
- `docs/samples/Yoma/TechnicalRequirements_YomaRules_InterimGF_v1_Mar22_Controlled_Docdocx_reflow.md`
- `docs/samples/sovrin/Sovrin-Governance-Framework-V2-Master-Document-V2_reflow.md`

