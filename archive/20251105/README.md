---
title: ガバナンス・フレームワーク（ToIP準拠）運用README
date: 2025-09-24
---

## 概要
本リポジトリは、ToIP準拠のガバナンス・フレームワーク（GF）を設計・実装するための作業基盤です。フェーズ1では、ベンチマーク/学習データ集積、CD-01 Glossary初版、運用基盤整備を中心に進めます（詳細は `plan/phase1/action-plan.md`）。

- 参照: `plan/master-plan`, `plan/phase1/action-plan.md`, `plan/phase1/benchmarks.md`

## 目的（master-plan要約）
- 職歴証明VCエコシステムにおける ToIP Governance Framework の策定と公開
- 従来の電話/メールによる参照確認に代わる、信頼性・透明性・効率性を備えた職歴証明の実現
- DID/VC 技術を活用し、日本法制下で適法かつ実務適合する仕組みを構築

## フェーズ構成（概要）
- フェーズ1：準備・基盤整備（1〜2ヶ月）
  - ToIP Governance Metamodel と既存事例（vLEI, GLEIF 等）の精査
  - ベンチマーク/学習データの集積
  - 用語集（CD-01 Glossary）初版作成
  - 作業基盤（リポジトリ/バージョン管理）構築
- フェーズ2：Primary Document の詳細化（2〜3ヶ月）
  - エコシステム全体像（ホームページ文書）の作成
  - 目的・範囲・原則・基本要件の明文化
  - Controlled Documents の一覧と拡張方針の整理
- フェーズ3：Controlled Documents の詳細化（3〜6ヶ月）
  - 全CDをドラフト化（一覧は下記）
- フェーズ4：法的レビュー・適合確認（2〜3ヶ月）
  - 対象：CD-09（Legal Agreements）、CD-07（Information Trust Requirements）
  - 内容：日本法下の制約/条件、APPI・労契法・電子署名法整合、契約/責任条項
  - 方法：弁護士レビュー→フィードバック反映

## Controlled Documents（一覧）
- CD-01 Glossary：用語定義
- CD-02 Risk Assessment：リスク評価（ISO 27005互換）
- CD-03 Trust Assurance and Certification：信頼保証レベル（TA-1〜3）
- CD-04 Governance Requirements：契約・行動規範・紛争解決
- CD-05 Business Requirements：料金モデル・持続可能性設計
- CD-06 Technical Requirements：DID/VC仕様・失効管理
- CD-07 Information Trust Requirements：情報セキュリティ・プライバシー対応
- CD-08 Inclusion, Equitability, Accessibility：公平性・アクセシビリティ要件
- CD-09 Legal Agreements：日本法準拠契約条項・責任範囲
- CD-10 Extension Guide：学歴VC・資格VC拡張手順

## ロードマップ（期間目安と提出時点の目標）
- 期間目安：
  - フェーズ1：1〜2ヶ月 / フェーズ2：2〜3ヶ月 / フェーズ3：3〜6ヶ月 / フェーズ4：2〜3ヶ月
- Catalyst提出時点：
  - フェーズ1完了
  - フェーズ2ドラフト
  - フェーズ3：全CDドラフト（可能な限り）
  - フェーズ4：レビュー計画提示（実レビューは継続可）

## ナビゲーション
- マスタープラン：`plan/master-plan`
- フェーズ1 計画：`plan/phase1/action-plan.md`
- ベンチマーク一覧：`plan/phase1/benchmarks.md`
- PD 詳細化計画：`plan/phase2/primary-document-plan.md`
- 法的レビュー準備：`plan/phase4/legal-review-prep-plan.md`
- レビュー概要：`review/legal-review-overview.md`
- 参考リンク/原典対応：`notes/links.md`

## 現況のディレクトリ構造
```text
.
├─ converted/
├─ docs/
│  ├─ cd/
│  │  ├─ CD-02-Risk-Assessment-and-Mitigation/
│  │  ├─ CD-03-Trust-Assurance-and-Certification/
│  │  ├─ CD-04-Governance-Requirements/
│  │  ├─ CD-05-Business-Requirements/
│  │  ├─ CD-06-Technical-Requirements/
│  │  ├─ CD-07-Information-Trust-Requirements/
│  │  ├─ CD-08-Inclusion-Equitability-and-Accessibility/
│  │  ├─ CD-09-Legal-Agreements/
│  │  └─ CD-10-Extension-Guide/
│  │
│  │  (各CD配下に `*-guideline-extract.md`, `references.md`, `changelog.md` 等)
│  │
│  │  README: `docs/cd/README.md`
│  ├─ CD-01_glossary.md
│  ├─ guideline/
│  │  ├─ terms-definitions/
│  │  ├─ ToIP-* reflow MD
│  │  └─ Issuer Requirements reflow MD
│  ├─ primary/
│  │  ├─ Primary-Document.md
│  │  ├─ controlled-documents.md
│  │  ├─ crosswalk.md
│  │  ├─ PD-ToIP-Compliance-Checklist.md
│  │  └─ PD-ToIP-Gap-Report.md
│  ├─ Primary-Document.md
│  ├─ samples/
│  │  ├─ sovrin/
│  │  ├─ vlei/
│  │  └─ Yoma/
│  └─ templates/
│     ├─ CD-02_risk-assessment_template.md
│     ├─ CD-03_trust-assurance_template.md
│     ├─ CD-04_governance-requirements_template.md
│     ├─ CD-05_business-requirements_template.md
│     ├─ CD-06_technical-requirements_template.md
│     ├─ CD-07_information-trust-requirements_template.md
│     ├─ CD-08_inclusion-equitability-accessibility_template.md
│     ├─ CD-09_legal-agreements_template.md
│     └─ CD-XX_template.md
├─ images/
│  └─ CDs-relationship.png
├─ notes/
│  ├─ links.md
│  ├─ research.md
│  └─ 職歴証明VC_エコシステム全体像.md
├─ pdfdocs/
│  ├─ sorvin/
│  ├─ ToIPdoc/
│  ├─ vlei/
│  └─ Yoma/
├─ plan/
│  ├─ master-plan
│  ├─ phase1/
│  │  ├─ action-plan.md
│  │  ├─ benchmarks.md
│  │  └─ controlled-docs-templates-plan.md
│  ├─ phase2/
│  │  ├─ action-plan.md
│  │  ├─ pd-detailing-plan.md
│  │  ├─ pd-requirements-checklist.md
│  │  ├─ pd-service-info-list.md
│  │  └─ primary-document-plan.md
│  ├─ phase3/
│  │  ├─ action-plan.md
│  │  └─ crosswalk-plan.md
│  └─ phase4/
│     └─ legal-review-prep-plan.md
├─ review/
│  ├─ cd-07-requirements-matrix.md
│  ├─ cd-09-requirements-matrix.md
│  └─ legal-review-overview.md
├─ scripts/
│  ├─ glossary_compile.py
│  └─ pdf_to_markdown_converter.py
├─ LICENSE
└─ README.md
```

- 方針: 空ディレクトリは原則作らず、必要時は同階層の `README.md` に生成手順を記載して遅延生成します。

## ファイル命名・生成ガイド（最小）
- フロントマターは最小（`title`, `date`）。`date` はPCのシステム日付を採用。
- PDFなどの一次資料は `docs/` 以下に保存し、必要に応じて `converted/` にMarkdown（reflow）を生成。
- 命名例:
  - テンプレ: `docs/templates/CD-XX_template.md`
  - 用語集: `docs/CD-01_glossary.md`
  - 変換Markdown: `converted/YYYY-MM-DD_<source>_reflow.md`

### 新規ドキュメント作成時の最小フロントマター例
```markdown
---
title: ドキュメントの題名
date: 2025-09-09
---
```

## Windows/PowerShell ワークフロー（PDF→Markdown）
- 目的: ToIP/関連PDFを `converted/` に reflow 付きMarkdownへ変換
- 前提: Python環境、必要ライブラリ（pdfminer等）が導入済み

### 例1: ガイドラインPDFの変換
```powershell
# 入力: pdfdocs\ToIPdoc\*.pdf → 出力: converted\*_reflow.md（.txtも併産）
python .\scripts\pdf_to_markdown_converter.py "pdfdocs\ToIPdoc\ToIP-Governance-Metamodel-Specification-Companion-Guide-V1.0-2021-12-21.pdf" "converted" --project=GF --engine=pdfminer --reflow --suffix reflow
```

### 例2: サンプルPDFの変換
```powershell
python .\scripts\pdf_to_markdown_converter.py "pdfdocs\vlei\2023-08-30_vlei-egf-v3.0-primary-document-_v1.1-final (1).pdf" "converted" --project=GF --engine=pdfminer --reflow --suffix reflow
```

- 変換後: `converted/` に `*_reflow.md`（および `.txt`）が生成されます。
- 出典管理: 原典URLと変換ファイルの対応は `notes/links.md` に追記。

## レビュー／更新手順（簡易）
- 変更はPRベース。`plan/phase1/benchmarks.md` の参照リンク切れチェックを含む。
- 各成果物が「受け入れ基準」を満たしたらフェーズ1完了とします。

## 参照
- `plan/phase1/action-plan.md`（タスク/受け入れ基準）
- `plan/phase1/benchmarks.md`（優先度A/B/C、抽出項目）
- `plan/phase2/primary-document-plan.md`（PD詳細化の進め方）
- `review/legal-review-overview.md`（法的レビューの概要）
- `notes/links.md`（原典URL・変換ファイル対応表）

## Snapshot metadata
- Snapshot date: 2025-11-05
- Commit: 67b4c1d
- Scope: User-created snapshot under `archive/20251105/`