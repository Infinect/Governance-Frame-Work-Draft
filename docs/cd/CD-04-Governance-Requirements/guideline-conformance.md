# Guideline Conformance (CD-04)

本サブドキュメントは、CD-04 の規範要件が ToIP ガイドラインおよび参照サンプル（Yoma, vLEI）にどの程度整合しているかを追跡するためのものです。対応関係と差分、未解決事項を記録します。

## 1. 対応基準
- 参照ガイドライン:
  - `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md`
  - （補助）`docs/guideline/ToIP-Governance-Framework-Matrix-Companion-Guide-V10-2021-10-19_reflow.md`
- 参照サンプル:
  - `docs/samples/Yoma/Governance_Requirements_YomaRules_InterimGF_v1_Mar22docx_reflow.md`
  - `docs/samples/vlei/2022-12-16_vlei-egf-v30-governance-requirements_v10-final_reflow.md`

## 2. ガイドライン抽出との整合
- §5.1 アドレス可能性/識別子: [GR-5.2.1]–[GR-5.2.3] で実装。OK。
- §6.11 Revisions/変更管理: [GR-5.3.1]–[GR-5.3.3] と DID URL 明示（[GR-5.2.5]）。OK。
- §6.13 Controlled Documents スケジュール: [GR-5.2.3] と `docs/primary/controlled-documents.md` 参照（[GR-5.2.4]）。OK。
- RFC 2119/8174 表記: 全規範行でキーワード統一。OK。

## 3. サンプル整合（Yoma）
- 代表性/民主性: [GR-5.1.2], [GR-5.1.4], [GR-5.11.1] に反映。概ね整合。
- 透明性: [GR-5.4.1]–[GR-5.4.5] で項目と頻度を明示。整合。
- 資源/訓練: [GR-5.1.5] に反映。整合。

## 4. サンプル整合（vLEI）
- 文書の権威参照・公開: [GR-5.2.x], [GR-5.4.x] にて反映。概ね整合。
- 苦情/紛争: [GR-5.5.1]–[GR-5.5.3] にてSLA含め定義。整合。

## 5. 未解決/フォローアップ
- 透明性指標の具体的メトリクス定義（計測方法/データソース）: 次フェーズで補強。
- DID URL の実装ガイド（生成/署名/公開手順）: CD-10 と連携して提示予定。


