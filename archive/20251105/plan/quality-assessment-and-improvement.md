---
title: 現状品質評価と改善プラン（Phase 3 完了時点）
date: 2025-09-23
status: working
---

## 1. 対象と方法
- 対象: `docs/primary`, `docs/cd`, `docs/CD-01_glossary.md`, `docs/guideline`, `plan/*`（参照素材 `docs/samples`, `trashbox`, `pdfdocs` は品質評価の母集団外）
- 根拠データ:
  - 分量（語数）: guideline ≈ 75k, cd ≈ 18k, primary ≈ 4.5k, glossary ≈ 30k, plan ≈ 3.3k
  - 未完了シグナル（TODO/TBD/任意等）: `docs/cd` 46件, `docs/primary` 58件, `docs/guideline` 4件, glossary 0件
  - 構造シグナル: `docs/cd/README.md` のチェックリスト、`primary/PD-ToIP-Compliance-Checklist.md` と `PD-ToIP-Gap-Report.md`、`primary/crosswalk.md`

## 2. 総評（Executive Summary）
- 現状品質: ドラフト後期（Alpha→Beta遷移直前）。主要CD・PDの骨格は整備済みで、相互参照とメタモデル整合の素地あり。
- 強み: 相互参照・クロスウォークの整備、BCP14の適用、JP法制（APPI/電気通信/番号法）観点の具体化、用語集の充実（未解決マーカーなし）。
- 主要ギャップ（上位）:
  - PD: 6.1/6.2の非規範化・BCP14挿入、DID/LEI/翻訳/リンクの識別子類（TBD、v1.0で確定）、6.13の各CD簡潔説明の追加。
  - CD-06: SLO/SLAの数値・測定法、Status List移行計画、WCAG適合レベルの明記、データポータビリティ手順、実装プロファイルの公開先。
  - CD-07: 第三者管理（契約整合/監査頻度）、可用性目標の数値化、越境移転の体制確認テンプレ、外部送信規律の表示/SDK管理の標準化、教育データの最小開示UX。
  - CD-09: DPA/SLA Annex具体化、準拠法/管轄/ADRの詳細、法域別付録の充実。
  - CD-05: KPI・料金・SLA・CAPA・期限通知の具体化。
  - CD-08: WCAG 2.2 AAの適合範囲・監査方法・透明性KPI・多言語/苦情チャネルの運用詳細。

## 3. 成熟度スコア（A=準備完了, B=要局所補完, C=要主要追補, D=骨子）
- PD（Primary Document）: B-（即時修正項目は軽微、識別子はv1.0前に確定要）
- CD-03（TAF）: B（枠組みはFit比率が高い。評価基準・運用証拠の具体化は継続）
- CD-04（Governance）: B（苦情/紛争SLA・上訴の詳細はPartial）
- CD-05（Business）: C+（KPI/料金/SLA/通知など数値・運用の詰め）
- CD-06（Technical）: B-（SLO数値・Status List移行・WCAG適合レベルの確定）
- CD-07（Information Trust）: B（第三者管理・越境移転テンプレ・可用性数値化）
- CD-08（IEA）: C+（WCAG適合運用/多言語/苦情チャネル/KPIの具体化）
- CD-09（Legal）: B-（DPA/SLA/ADR/法域別付録の部分的ドラフト）
- CD-10（Extension Guide）: B（承認/登録/通知の枠組みはFit）
- CD-01（Glossary）: A-（用語整備は進捗良好。運用ルールと抽出ツール連携は今後）

## 4. 根拠（抜粋）
- `primary/PD-ToIP-Compliance-Checklist.md`: 多数の[x]完了。DID/LEI/翻訳/リンクは[TBD]で許容ポリシー明記。
- `primary/PD-ToIP-Gap-Report.md`: 即時対応の編集作業が列挙（6.1/6.2/6.8/6.9/6.10/6.11/6.13 等）。
- `primary/crosswalk.md`: 各CDのFit/Partial/Gapsを明示。Wave化しやすい粒度でNext Actionsが記載。
- `docs/cd/README.md`: 進捗チェックリストに基づき CD-02/08/10 が未チェック（Crosswalk/出典）。

## 5. 改善方針（原則）
1) 先にPDの即時修正（非規範化/BCP14/目録の可読性）で基盤を安定化。
2) CD-06/07/09/05/08 の「数値・運用・テンプレ」系ギャップを優先し、Crosswalkと相互参照を同時更新。
3) 識別子（DID/LEI/URL）はv1.0直前で一括確定。暫定はTBD維持。
4) すべての修正は `docs/cd/README.md` と `primary/crosswalk.md` に反映（可視化）。

## 6. 優先度付き改善プラン（Waves）

### Wave 0（1週）編集整備・一貫性
- 見出し/前付/脚注・用語/BCP14/チェックボックス表記を統一。
- 空見出し・「任意」注の位置/体裁を整理。相互参照のリンク切れ確認。
- 受け入れ条件: `docs` 直下で「空見出し=0」「未定義アンカー=0」「スタイルlint=0」。

### Wave 1（1–2週）PDの即時対応
- PD 6.1/6.2 の再配置（非規範化＋BCP14原文挿入）。6.5/6.8/6.9/6.10/6.11/6.13 の軽微追補。
- 6.13 に各CDの短い目的/範囲説明を追記。`controlled-documents.md` と整合。
- 受け入れ条件: `PD-ToIP-Gap-Report.md` の「即時対応が必要なギャップ」が全て解消。[TBD]は許容項目のみ残存。

### Wave 2（2–3週）数値と運用の確定（CD-06/07/09/05）
- CD-06: SLO目標（稼働率/P95/スループット）、測定/報告方法、Status List移行計画、実装プロファイル公開先（DID URL）。
- CD-07: 第三者管理の監査頻度・評価様式、越境移転の体制確認チェックリスト、外部送信表示・SDK審査標準、可用性目標の数値化。
- CD-09: DPA Annex（TOMs/再委託/記録）とSLA Annex（指標/測定/報告）のドラフト確定、準拠法/ADRの選択肢案。
- CD-05: KPI/料金表案、CAPA/期限通知の運用定義。
- 受け入れ条件: `primary/crosswalk.md` の該当項目がFitまたはPartial→Fitに更新、`docs/cd/README.md` チェックが前進。

### Wave 3（1–2週）アクセシビリティと透明性（CD-08/06）
- CD-08: WCAG 2.2 AA の対象範囲、監査頻度、適合宣言テンプレ、公開KPI。
- CD-06: TR-7.4 のWCAG適合レベルをCD-08にリンクし明記。
- 受け入れ条件: CD-08 Crosswalk項目がPartial→Fit、適合宣言ドラフトと監査計画が存在。

### Wave 4（1–2週）識別子と公開運用
- PDおよび各CDのDID/LEI/URL確定、版管理（DID URL）と公開先の最終決定。
- Trust Registry（任意）のスコープ・項目の最小実装。
- 受け入れ条件: PDチェックリストのDID/LEI/URL項目が[TBD]→[x]、公開レジストリ項目が定義。

### Wave 5（1–2週）レビュー/QA/法務（Phase 4ブリッジ）
- SMEクロスレビュー、用語統制（Glossaryリンク検査）、相互参照のラウンドトリップ検証。
- 法務レビュー前点検（CD-09/07/04連携項目の抜け漏れチェック）。
- 受け入れ条件: 重大/高の未解決ギャップ=0、レビュー指摘の反映率≥95%。

## 7. 計測と品質基準（Definition of Done）
- 空見出し・未解決マーカー（TODO/TBDなど）: 各Wave終了時に対象領域で0。
- 相互参照整合: `primary/crosswalk.md` と `docs/cd/README.md` のチェック更新が必須。
- 規範性検査: BCP14キーワードの使用箇所を限定（原則1文1キーワード）。
- 可観測性: SLA/SLO/KPIは「指標・目標・測定・報告先・頻度」の5点セットで定義。
- アクセシビリティ: WCAG 2.2 AAの対象・証跡（自動/手動監査ログ）・公開宣言が整備。

## 8. 役割とRACI（例）
- PD/編集整合: Editor（R）、GA代表（A）、各CD担当（C）、レビューア（I）
- CD-06/07: Tech Lead（R/A）、Security&Privacy SME（R/C）、Ops（C）、Editor（I）
- CD-09: Legal SME（R/A）、Editor（C）、GA代表（I）
- CD-05/08: Biz Lead/UX Lead（R/A）、Editor（C）、Tech Lead（I）

## 9. リスクと軽減策
- 数値・運用確定の遅延 → 先にドラフト値で回し、四半期で見直し（変更管理に準拠）。
- 法域差分の複雑化 → JP/EU から段階展開、付録のテンプレ化。
- 相互参照の劣化 → 変更時にCrosswalk/README更新を必須プロセス化。

## 10. 次アクション（直近2週間）
1) PDの即時編集（Wave 1）をコミットし、PD Checklistの「即時対応」項目を全クローズ。
2) CD-06/07/09 の数値・テンプレ素案を作成（SLO, Status List計画, DPA/SLA Annex, 体制確認CL）。
3) `docs/cd/README.md` と `primary/crosswalk.md` を更新（Fit/Partialの最新化）。


