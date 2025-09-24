---
title: フェーズ3 アクションプラン（Controlled Documents ドラフト化）
date: 2025-09-20
---

## TODO（Phase 3）
- [x] ① すべてのCD：ガイドラインから該当箇所抜き出し（出典併記）
- [x] ② すべてのCD：ベンチマーク（vLEI/SGF/Yoma）該当箇所抜き出し
- [x] ③ 優先順位順の各CD草案作成
  - [x] CD-06 Technical Requirements
  - [x] CD-07 Information Trust Requirements
  - [x] CD-03 Trust Assurance and Certification
  - [x] CD-04 Governance Requirements
  - [x] CD-09 Legal Agreements
  - [x] CD-05 Business Requirements
  - [x] CD-02 Risk Assessment & Mitigation
  - [x] CD-08 Inclusion, Equitability, and Accessibility
  - [x] CD-10 Extension Guide
- [x] ④ CD間の整合性の確認（クロスウォーク更新／相互参照整備）
- [ ] 付随タスク（継続）
  - [ ] `docs/primary/controlled-documents.md` の Owner/頻度/Status 同期
  - [ ] レビューIssue/ラベル運用（CD-XX, MUST, SHOULD, Legal, Security, TAF）
  - [ ] 各CDの `references.md` へ出典URL/相対パス集約
  - [ ] PD 6.11準拠の `changelog.md` 更新と公開レビュー計画の準備

## 目的／背景
`plan/master-plan` フェーズ3の方針「全Controlled Documents（CD）のドラフト化」を、優先順位と共通メソドロジに基づき計画化する。フェーズ2で確立した PD v0.1／CD目録／クロスウォーク／テンプレ群を前提に、短サイクルでドラフト→レビュー→改訂を回す。

## 優先順位（提案）
- High（ゲーティング要素）
  - CD-06 Technical Requirements：DID/エンドポイント/スキーマ/試験。多CDの前提。
  - CD-07 Information Trust Requirements：セキュリティ/プライバシー基盤。法務/TAFの前提。
  - CD-03 Trust Assurance and Certification：適合評価レベル/証拠/（該当時）認証。06/07の基準を参照。
- Medium
  - CD-04 Governance Requirements：意思決定/苦情・紛争/規程類。
  - CD-09 Legal Agreements：適用対象/執行/責任/相互参照。06/07/04の要件と整合。
  - CD-05 Business Requirements：持続可能性/価値交換/インセンティブ。
  - CD-02 Risk Assessment & Mitigation：カテゴリ/評価/緩和。初版は早期に骨子作成→継続更新。
- Foundation/Extension
  - CD-08 Inclusion, Equitability, Accessibility（IEA）：定義/測定/更新サイクル。
  - CD-10 Extension Guide：拡張GF/CDの承認・登録手順。
  - CD-01 Glossary：常時更新（各CDの用語初出で反映）。

優先実行順（Wave）
- Wave 0（週1〜2）：CD-02（骨子）＋ CD-06/07（章立て＋要件リスト雛形）
- Wave 1（週3〜6）：CD-06 完了／CD-07 完了
- Wave 2（週7〜10）：CD-03／CD-04
- Wave 3（週11〜14）：CD-09／CD-05
- Wave 4（週15〜18）：CD-08／CD-10（IEAと拡張手順）

## 各CDの共通メソドロジ（①〜⑤の具体化）
1) フォルダ作成（雛形配置）
   - `docs/cd/CD-XX-<Name>/` を作成し、本文ファイルは `CD-XX-<Name>.md` とする（例：`CD-06-Technical-Requirements/CD-06-Technical-Requirements.md`）。
   - テンプレは CD専用テンプレ（存在すれば）を優先し、なければ共通 `docs/templates/CD-XX_template.md` を使用。テンプレ側の YAML フロントマターは除去し、本ファイルに最小フロントマター（title/date/status）を付与。
2) ガイドライン抽出（MUST/SHOULDの網羅）
   - 本書でいう「ガイドライン」は以下の内部ファイル群を指す（必要に応じ追加）。出典は相対パスで併記すること。
     - `docs/guideline/ToIP-Risk-Assessment-Companion-Guide-V10-2021-08-24_reflow.md`
     - `docs/guideline/ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V10-2021-10-19_reflow.md`
     - `docs/guideline/ToIP-Trust-Criteria-Matrix-Companion-Guide-V10-2021-10-19_reflow.md`
     - `docs/guideline/ToIP-Governance-Framework-Matrix-Companion-Guide-V10-2021-10-19_reflow.md`
     - `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md`
     - 参考（OCR版）: `trashbox/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2022-12-21_ocr.md`
   - 抽出対象は RFC 2119 の用語（MUST/SHOULD/SHALL/MAY 等）を含む規範文。原文を短く引用し、括弧で出典パスと該当見出し（分かる範囲）を付す。
   - 抽出フォーマット（例）：
     - [MUST] DID 文書は可用なサービスエンドポイントを持たねばならない（出典: `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md` 7.6）
3) ベンチマーク参照
   - vLEI/SGF/Yoma の該当CD（または相当）から、章・要件・証拠例を差分比較して採否方針を決定。
4) 独自項目の検討
   - 日本法（APPI/電子署名/労働関連法）および本エコシステム特性（職歴VC）に基づき、新規/上書き要件を検討。
   - PD 6.9 原則、6.10 一般要件との整合を確認。
5) CD本文ドラフトの作成
   - MUST/SHOULD を明確化し、適合証拠/監査観点（TAF連携）を記載。
   - 変更管理（PD 6.11準拠）、Glossary参照、相互参照（他CD/PD）を付す。
6) クロスチェックとレビュー
   - `docs/primary/crosswalk.md` の Fit/Gap を更新。Issueベースでレビュー→反映。

## 共通作業指示（CD-07方式の適用）
- ① 一般要件の作成（ガイドライン/ベンチマーク統合）
  - ToIP系ガイドラインの規範文（MUST/SHOULD）を抽出し、各CDの 5.x（要件）に統合。
  - 参照例（CD-07）: `docs/cd/CD-07-Information-Trust-Requirements/guideline-extract.md`、`CD-07（vLEI）.md`、`CD-07（Yoma）.md`
- ② 日本法整合の拡充（重点チェック項目）
  - 当該CDに関係する日本法の論点を章として明示（CD-07では第6章）。
  - 参照例（CD-07 第6章）: APPI、越境移転、電子署名法、労働関連法、電気通信事業法（外部送信/通信の秘密）、番号法、学歴・資格情報。
  - `docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md` の第6章構成を雛形として流用し、各CDの文脈に合わせて調整。
- ③ 弁護士レビュー用の問い集（レビュー観点の標準化）
  - 法務レビューで確認すべき質問を「法務レビューのための問い」節として整備（CD-07では第11章）。
  - 参照例（CD-07 第11章）: APPI・越境移転・電通法・番号法・学歴/資格等に対応する問いの粒度と書式。
- 付録（任意）
  - VC活用により充足容易な要件と、追加の手続/契約/UIが必要な要件のマトリクスを付録に整理（CD-07 第12章 12.1）。
  - 参照例: `docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md` の付録マトリクスの列構成（要件ID/概要/VCで充足容易/追加手続など）。

## ディレクトリ構成（提案）
```
docs/
  cd/
    CD-06-Technical-Requirements/
      CD-06-Technical-Requirements.md
      references.md   # 出典の相対パスと適用箇所
      changelog.md    # 変更履歴（PD 6.11準拠）
    CD-07-Information-Trust-Requirements/
      CD-07-Information-Trust-Requirements.md
      references.md
      changelog.md
    ...
```

## 成果物と受け入れ基準（各CD共通）
- 成果物：`docs/cd/CD-XX-<Name>/CD-XX-<Name>.md`（最小フロントマター、本文、参考/出典、変更履歴）
- 受け入れ基準：
  - 章立てがテンプレに準拠し、MUST/SHOULD が識別され、各規範文に出典（相対パス＋見出し）が併記されている。
  - 適合証拠/評価方法（該当時）が示され、CD-03（TAF）と整合。
  - 用語は `docs/CD-01_glossary.md` を参照し、初出リンク/注記がある。
  - 相互参照（PD該当節、他CD）と変更管理（PD 6.11）を明記。
  - 識別子（DID/DID URL/LEI/Webリンク）はドラフト段階では TBD 許容（PD v1.0で確定）。

## 出典と参照規範（このアクションプランが依拠する資料）
- RFC 2119/8174 に基づく規範用語の解釈（本リポジトリの ToIP 文書に準拠）
- ToIP Governance Metamodel Companion Guide（参照）：
  - `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md`
  - OCR 版（参照用）: `trashbox/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2022-12-21_ocr.md`
- その他の参照ガイドラインは「2) ガイドライン抽出」に列挙。

## スケジュール（目安：18週間 ≒ 4.5ヶ月）
- 週1〜2：Wave 0（CD-02骨子、CD-06/07雛形）
- 週3〜6：Wave 1（CD-06, CD-07 完了）
- 週7〜10：Wave 2（CD-03, CD-04）
- 週11〜14：Wave 3（CD-09, CD-05）
- 週15〜18：Wave 4（CD-08, CD-10）

## 実行用コマンド（Windows/PowerShell 例）
```powershell
# CDフォルダを作成し、テンプレから本文を初期化（CD-XX-Name/CD-XX-Name.md）
$cds = @('CD-02','CD-03','CD-04','CD-05','CD-06','CD-07','CD-08','CD-09','CD-10')
$slugMap = @{
  'CD-02' = 'Risk-Assessment-and-Mitigation'
  'CD-03' = 'Trust-Assurance-and-Certification'
  'CD-04' = 'Governance-Requirements'
  'CD-05' = 'Business-Requirements'
  'CD-06' = 'Technical-Requirements'
  'CD-07' = 'Information-Trust-Requirements'
  'CD-08' = 'Inclusion-Equitability-and-Accessibility'
  'CD-09' = 'Legal-Agreements'
  'CD-10' = 'Extension-Guide'
}
$titleMap = @{
  'CD-02'='Risk Assessment & Mitigation'
  'CD-03'='Trust Assurance and Certification'
  'CD-04'='Governance Requirements'
  'CD-05'='Business Requirements'
  'CD-06'='Technical Requirements'
  'CD-07'='Information Trust Requirements'
  'CD-08'='Inclusion, Equitability, and Accessibility'
  'CD-09'='Legal Agreements'
  'CD-10'='Extension Guide'
}
$templateMap = @{
  'CD-02' = '.\docs\templates\CD-02_risk-assessment_template.md'
  'CD-03' = '.\docs\templates\CD-03_trust-assurance_template.md'
  'CD-04' = '.\docs\templates\CD-04_governance-requirements_template.md'
  'CD-05' = '.\docs\templates\CD-05_business-requirements_template.md'
  'CD-06' = '.\docs\templates\CD-06_technical-requirements_template.md'
  'CD-07' = '.\docs\templates\CD-07_information-trust-requirements_template.md'
  'CD-08' = '.\docs\templates\CD-08_inclusion-equitability-accessibility_template.md'
  'CD-09' = '.\docs\templates\CD-09_legal-agreements_template.md'
  'CD-10' = '.\docs\templates\CD-XX_template.md'
}

New-Item -ItemType Directory -Force -Path .\docs\cd | Out-Null
foreach ($cd in $cds) {
  $slug = $slugMap[$cd]
  $dir = ".\docs\cd\$cd-$slug"
  New-Item -ItemType Directory -Force -Path $dir | Out-Null

  $title = $titleMap[$cd]
  $front = "---`n" + "title: $cd $title`n" + "date: $(Get-Date -Format yyyy-MM-dd)`n" + "status: draft`n" + "---`n"

  $tplPath = $templateMap[$cd]
  $tmpl = Get-Content $tplPath -Raw
  # テンプレ側の YAML フロントマターを除去
  $tmplNoFront = [regex]::Replace($tmpl, '^---\r?\n[\s\S]*?\r?\n---\r?\n', '', 'Singleline')

  # 本文ファイルの出力
  ($front + "`n" + $tmplNoFront) | Out-File -Encoding utf8 -Force "$dir\$cd-$slug.md"

  # 付随ファイル
  "# References`n" | Out-File -Encoding utf8 -Force "$dir\references.md"
  "# Changelog`n`n- $(Get-Date -Format yyyy-MM-dd): Draft initialized" | Out-File -Encoding utf8 -Force "$dir\changelog.md"
}
```

## トラッキングとレビュー
- Issue/Projectで各CDをカード化：ラベル（CD-XX, MUST, SHOULD, Legal, Security, TAF など）で管理。
- PRベースでレビュー。`docs/primary/crosswalk.md` の Fit/Gap を更新して可視化。
- 週次チェックポイント：進捗、ブロッカー、Glossary差分の吸収。

## リスクと対策
- 法的整合の不確実性：フェーズ4で弁護士レビューを計画済。ドラフトでは条項の適用対象/執行/責任を明確化し、注記で保留範囲を限定。
- 標準整合（NIST IAL/AAL/FAL、OID4VCI/VP 等）：CD-06/07で準拠水準を先に固定し、TAF設計に反映。
- 相互参照の破綻：テンプレ段階で必須セクションを固定し、変更はIssue経由で管理。


