---
title: CD-05 Guideline Conformance Summary
date: 2025-10-03
status: working
---

## 目的
`CD-05 Business Requirements` が ToIP ガイドラインおよびベンチマーク（vLEI / Yoma / Sovrin）に整合していることを簡潔に示す。

## 適用範囲
- 対象ガイドライン:
  - ToIP Governance Metamodel Companion Guide（GMCG）
- 参照サンプル:
  - vLEI Business Requirements
  - Yoma Business Requirements（reflow）
  - Sovrin Steward Business Policies（補助）

## 結論（サマリ）
- 本CDは、サービス可用性（SLA）、持続可能な資金計画、サービスカタログ、KPI/報告、苦情SLO等の必須要素を実装した。
- RFC 2119/8174 と一意識別（BR-x.y）を導入し、変更管理・相互参照を整備した。
- ロール別ビュー（General/Issuer/Verifier/Holder）の観点整理を追加し、`CD-03/04/06/07/09` と整合付けた。

## 準拠詳細（要点別）

### 1) GMCG への整合
- 変更管理（PD 6.11）: CD-05 §9 で `changelog.md` 管理、相互参照更新を明記。
- 規範表記（RFC 2119/8174）: CD-05 §3/§5 全体で採用。
- 一意アドレス可能性: BR-<sec>.<sub> の体裁で参照可能に整理。

### 2) vLEI への整合
- 可用性SLAの要求: CD-05 §5.1（サービス可用性目標）。
- 収支責任/資金計画: CD-05 §5.1（持続可能な資金計画）。
- 料金・年次見直し/乗換え: CD-05 §5.2/§5.3 に反映。

### 3) Yoma への整合
- ガーディアンシップ/公平性: CD-05 §5.2 に反映。
- ロール別観点の補強: CD-05 §6A に反映。

## 既知の留意点（ドラフト前提）
- KPI閾値は暫定（§5.2.1）。運用実績に応じ PD 6.11 で改定。
- 料金/救済の詳細は契約（`CD-09`）で最終確定。

## 参照
- GMCG: `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md`
- vLEI Business: `docs/samples/vlei/2022-12-16_vlei-egf-v30-business-requirements_v10-final_reflow.md`
- Yoma Business (reflow): `docs/samples/Yoma/BusinessRequirements_YomaRules_InterimGF_v1_Mar22docx_reflow.md`
- Sovrin Steward Business Policies: `docs/samples/sovrin/Sovrin-Steward-Business-Policies-V2_reflow.md`


