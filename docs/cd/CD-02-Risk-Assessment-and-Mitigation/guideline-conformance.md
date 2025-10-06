---
title: CD-02 Guideline Conformance Summary
date: 2025-10-06
status: working
---

## 目的
本サブドキュメントは、`CD-02 Risk Assessment & Mitigation` が ToIP ガイドラインおよびベンチマーク（vLEI / Yoma）に準拠していることを簡潔に示す。

## 適用範囲
- 対象ガイドライン:
  - ToIP Risk Assessment Companion Guide（RACG）
  - ToIP Governance Metamodel Companion Guide（GMCG）
- 参照サンプル: vLEI Risk Assessment、Yoma Risk Assessment

## 結論（サマリ）
- 要件IDルール（`RA-x.y`）と RFC 2119/8174 を導入し、評価スケールと受入基準を定量化した（§3.2/§5.1/§5.2/§7）。
- DPIAトリガと更新SLA（30日以内）を定義し、残余リスクのレビュー頻度（四半期/年次）を規定した（§5.3/§7）。
- リスク登録簿テンプレを強化し、責任ロール・レビュー頻度・証拠リンク・相互参照（CD-03/06/07）を追加した（§6）。

## 準拠詳細（要点別）
1) RACG 整合:
 - 規範要件の抽出（[RA-5.1.1]–[RA-5.1.4]）。
 - データ機微性、ステークホルダー参画、分析手法、残余リスク評価を明確化。
2) GMCG 整合:
 - 一意アドレス可能性（要件ID）と RFC 2119/8174 を明示（§3.1/§3.2）。
 - 変更管理（PD 6.11）に基づく `changelog.md` 運用（§8）。
3) ベンチマーク整合:
 - スケール定義・Impact区分を `references.md` に集約（Yoma/vLEI 参照）。
 - 相互参照により CD-03/06/07 の統制と往復リンク。

## 参照
- RACG: `docs/guideline/ToIP-Risk-Assessment-Companion-Guide-V10-2021-08-24_reflow.md`
- GMCG: `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md`
- vLEI: `docs/samples/vlei/2023-12-15_vlei-egf-v30-risk-assessment_v12-final_reflow.md`
- Yoma: `docs/samples/Yoma/RiskAssessment_YomaRules_InterimGF_v1_Mar22docx_reflow.md`


