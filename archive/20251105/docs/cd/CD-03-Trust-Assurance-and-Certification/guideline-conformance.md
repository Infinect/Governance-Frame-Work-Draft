---
title: CD-03 Guideline Conformance Summary
date: 2025-10-03
status: working
---

## 目的
本サブドキュメントは、`CD-03 Trust Assurance and Certification` が ToIP ガイドラインおよびベンチマーク（vLEI / Sovrin）に準拠していることを簡潔に示す。

## 適用範囲
- 対象ガイドライン: 
  - ToIP TAC Template（Trust Assurance and Certification Controlled Document Template）
  - ToIP Trust Criteria Matrix Companion Guide（TCMCG）
  - ToIP Governance Metamodel Companion Guide（GMCG）
- 参照サンプル: vLEI TAF、Sovrin TAF/Trust Mark Policies

## 結論（サマリ）
- 本CDは、TAC Template の必須セクション（目的/範囲/LoA/クリテリア/プロセス/トラストマーク）を実装し、役割別ビューとTCM列仕様（Evidence/Audit Techniques）を明示した。
- RFC 2119/8174 と一意識別（TA-x.y.z）を導入し、変更管理・相互参照を整備した。
- vLEI/Sovrin の主要論点（独立性/COI、トラストマーク、証拠要求）に整合する。

## 準拠詳細（要点別）

### 1) TAC Template への整合
- スコープ/ロール/アーティファクト: CD-03 §2（2.1–2.4）
- LoA: CD-03 §4.1–4.3（[TA-4.3.1], 適用基準 [TA-4.3.2]）
- 独立性・COI: CD-03 §4.4（[TA-4.4.1]–[TA-4.4.4]）
- トラスト・クリテリア: CD-03 §5.1（[TA-5.1.1]–[TA-5.1.2]）
- プロセス群（スキーム/監督/被評価主体/監査/認証/マーク）: CD-03 §6.1–6.7（[TA-6.x.y] 付与）
- 役割別ビュー: CD-03 §6A（General/Issuer/Verifier/Holder）

### 2) TCMCG（TCM/GAITC）への整合
- TCM列の明示: CD-03 §5.4（Column G=Evidence, Column H=Audit Techniques）
- 証拠欄の強化: 「評価頻度（Frequency）」/「責任ロール（Responsible Role）」の付記（[TA-5.4.2]）
- クリテリア導出/ロール割付/テスト更新: §5.1/§6A/§5.4（運用更新の推奨）

### 3) Governance Metamodel（GMCG）への整合
- RFC 2119/8174の明示: CD-03 §3.1
- 一意アドレス可能性/ID付与: CD-03 §3.2（`TA-<sec>.<sub>.<n>`）
- 変更管理/相互参照: CD-03 §7（[TA-7.1]）、相互参照ブロック

## ベンチマーク整合
- vLEI TAF: スキーム方式（契約/誓約/アテステーション/認証/マーク）、証拠の型、独立性要件に整合（CD-03 §4.2/§6.4/§6.6/§6.7）
- Sovrin TAF/Trust Mark Policies: 監査・認証・マーク運用、公開レジストリ/透明性の原則に整合（CD-03 §6.6/§6.7）

## 既知の留意点（ドラフト前提）
- 司法管轄クリテリア（§5.2）は任意範囲。詳細は `CD-07`/`CD-09` の成熟に合わせて拡張。
- TCMの実体（スプレッドシート）は別管理。列仕様/頻度/責任ロールのガイドは本CDに明記済み。

## 適合の前提と優先順位（Precedence & Conflict Resolution）
- 優先順位（規範の源泉）:
  1) 本CDの規範文（`TA-x.y.z`）
  2) ToIPガイド（TAC Template / TCMCG / GMCG）の規範・推奨
  3) サンプル（vLEI / Sovrin / Yoma）は参考（Informative）。
- 既知の相違と解決:
  - 技術スタック（vLEIのKERI/ACDC/SAID vs 本GFのDIDComm+JWT）: 技術は `CD-06` に委譲。本CDは方式を列挙（§4.2/§6.1）し、実装はプロファイルで選択（相互運用はTRで担保）。
  - LoAの解釈（ISO 29115/NIST 800-63/vLEIの粒度差）: 本CDはL0/L1/L2の抽象レベル（§4.3）を採用し、外部LoAはマッピング参照のみ。
  - トラストマーク運用（Sovrinの詳細運用差）: 本CDは必須原則（レジストリ公開/誤用防止）を要求（§6.7）。詳細手順は運用規程で上書き可能。
  - 監査人の独立性/COI: 本CDは厳格化（§4.4）。サンプルが緩い場合でも本CDの要件が優先。
  - TCM列仕様: 本CDはTCMCG準拠（Evidence=G / Audit Techniques=H）を明記（§5.4）。
- 方針: サンプル間に差異がある場合は、本CDの規範文を優先し、差分は実装プロファイル（`CD-06`）/契約（`CD-09`）で吸収する。

## 変更管理と運用
- `changelog.md` に主要変更を記録（PD 6.11）。
- 年次レビュー（[TA-7.1]）と `docs/primary/crosswalk.md` のFit/Gap更新を運用。

## 参照
- ToIP TAC Template: `docs/guideline/ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V10-2021-10-19_reflow.md`
- ToIP TCM Companion Guide: `docs/guideline/ToIP-Trust-Criteria-Matrix-Companion-Guide-V10-2021-10-19_reflow.md`
- ToIP Governance Metamodel Companion: `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md`
- vLEI TAF: `docs/samples/vlei/2025-04-16_vlei-egf-v30-trust-assurance-framework_v15_final_reflow.md`
- Sovrin TAF: `docs/samples/sovrin/Sovrin-Trust-Assurance-Framework-V1_reflow.md`
- Sovrin Trust Mark Policies: `docs/samples/sovrin/Sovrin-Trust-Mark-Policies-V1_reflow.md`


