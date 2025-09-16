---
title: フェーズ1 アクションプラン（ToIP準拠GF）
date: 2025-09-09
---

## 目的／背景
`plan/master-plan` のフェーズ1目標（ToIPメタモデルおよび既存事例の精査、ベンチマーク/学習データ集積、CD-01 Glossary初版、作業基盤構築）を、実行可能なアクションに分解して整理する。

- 参照: `plan/master-plan`, `plan/phase1/benchmarks.md`

## 現在の進捗（チェックリスト）
- [x] ベンチマーク対象一覧の作成と優先度付け（`benchmarks.md` 完了）
- [x] CD-01 Glossary 初版の作成（語彙抽出、定義、出典）（`docs/CD-01_glossary.md` 504語、ToIP準拠）
- [x] 作業基盤の整備（命名規則／ディレクトリ方針／生成手順のドキュメント化）
- [x] Controlled Documents テンプレート群（目次・雛形）の準備
- [x] ToIP公式ガイドライン／雛形の収集とmd化
- [x] 優先度Aベンチマーク資料の収集とmd化

## スコープ（フェーズ1）
- ToIP準拠のGF事例の精査と学習データの構造化
- 職歴証明VCエコシステムに適用可能な要素の抽出
- 初版用語集（CD-01）の作成
- 作業基盤（運用ルールと生成手順）の整備

## 主要タスクと成果物・受け入れ基準

### 1) 既存事例精査／学習データ構造化
- 成果物
  - `plan/phase1/benchmarks.md`（優先度A/B/Cと「次アクション（抽出項目）」の明確化）
  - 抽出マッピング（概念→適用観点→対象CD）: `notes/research.md` に追記
- 受け入れ基準
  - 優先度A（vLEI/SGF/Yoma）の主要Controlled Docsへ参照が張られている
  - 次アクション項目（Primary章立て雛形、CD目次テンプレ、ロール/権限/責任、TA/監査、リスク、日本法条項）が網羅

### 2) CD-01 Glossary 初版作成
- 成果物
  - `docs/CD-01_glossary.md`（用語、定義、出典、原語、適用注記）
- 受け入れ基準
  - 最低100語以上（ToIP/VC/DID/雇用・役職領域の基礎語彙を含む）
  - すべての定義に出典（vLEI/SGF/ToIP/MM/法令等）がある
  - 日本法絡みの語（個人情報、同意、署名、記名押印等）に初版注記

### 3) 作業基盤整備（命名／生成手順／運用）
- 成果物
  - `README.md` に「ファイル命名・生成ガイド」セクションを追記
  - `notes/links.md` に参照URL・PDF出典を集約
- 受け入れ基準
  - 生成手順がWindows/PowerShell前提で再現可能
  - 新規ドキュメントの最小フロントマター（title/date）運用が統一
  - 空ディレクトリを作らず、必要時にREADMEで生成手順を案内

### 4) Controlled Documents テンプレート群
- 成果物（雛形のみ。本文はフェーズ2以降で詳細化）
  - `docs/templates/CD-XX_template.md`（共通：目的、適用範囲、役割、要件、監査/更新）
  - 個別目次雛形:
    - CD-02 Risk Assessment
    - CD-03 Trust Assurance and Certification
    - CD-04 Governance Requirements
    - CD-05 Business Requirements
    - CD-06 Technical Requirements
    - CD-07 Information Trust Requirements
    - CD-09 Legal Agreements
- 受け入れ基準
  - すべて最小フロントマター付き
  - 章立ては `benchmarks.md` の優先度A参照と整合

## 週次スケジュール（目安：4週間）
- Week 1
  - 完了: ベンチマーク一覧（優先度/抽出項目）
  - 完了: リポジトリ運用方針ドラフト（命名・生成・レビュー）
- Week 2
  - Glossary v0.1（50語）作成、出典付与、英日対訳整備
  - テンプレート共通枠（CD-XX）とCD-02/03/04の目次雛形
- Week 3
  - Glossary v0.2（100語）に拡張
  - リスクカテゴリと緩和策マッピング（`notes/research.md`）
- Week 4
  - 情報信頼（CD-07）と法務（CD-09）の目次雛形
  - フェーズ1レビュー：受け入れ基準満足の確認と残課題の洗い出し

## ファイル命名・生成ガイド（最小）
- フロントマターは最小（`title`, `date`）。`date` はPCのシステム日付を採用。
- 新規作成時は空フォルダを作らず、必要時に `README.md` へ生成手順を記載して遅延生成。
- PDF等の一次資料は `docs/` 以下に保持し、必要に応じて `pdf_to_markdown_converter.py` で `converted/` に変換して参照。
- 命名例
  - テンプレ: `docs/templates/CD-XX_template.md`
  - 用語集: `docs/CD-01_glossary.md`
  - 変換Markdown: `converted/YYYY-MM-DD_<source>_reflow.md`

## レビュー／更新手順（簡易）
- 変更はPRベース。`benchmarks.md` 参照リンク切れチェックを含む。
- 各成果物は「受け入れ基準」を満たしたら `phase1` 完了とする。

## 追加タスク：資料ダウンロードとMarkdown化

### A) ToIP公式ガイドライン／雛形の収集とmd化
- 対象（例）
  - ToIP Governance Metamodel Specification（本体＋Companion Guide）
  - Sovrin Governance Framework（Master/Glossary/TAF/Legal/Operational Policies）
  - vLEI EGF（Primary + Controlled Docs 概観。入手可能範囲）
- 手順（Windows/PowerShell）
  - PDF取得（例）
    - ブラウザ保存 or PowerShell `Invoke-WebRequest` で `docs/guideline/` へ保存
  - md化（`pdf_to_markdown_converter.py` 使用）
```powershell
# PowerShell: ToIP/関連PDFを converted/ にmd化（pdfminer + reflow 推奨）
python .\pdf_to_markdown_converter.py "docs\guideline\ToIP-Governance-Metamodel-Specification-Companion-Guide-V1.0-2022-12-21.pdf" "converted" --project=GF --engine=pdfminer --reflow --suffix reflow
```
- 成果物
  - `converted/` に `*_reflow.md`（および `.txt`）が生成
  - `docs/guideline/` に元PDFを保存
- 受け入れ基準
  - 主要資料（メタモデル本体/ガイド、SGF主要文書、vLEI主要文書のうち公開入手可能なもの）がmd化されている
  - ファイル名規則と日付は本リポの方針（最小フロントマターは必要時に追加）に従う

### B) 優先度Aベンチマーク資料の収集とmd化
- 対象（`benchmarks.md` 優先度A）
  - GLEIF vLEI EGF（Primary + 主要Controlled Docs）
  - Sovrin GF（Master/Glossary/TAF/Legal/Policies）
  - Yoma Rules! Interim EGF（Primary + 主要Controlled Docs）
- 手順（Windows/PowerShell）
```powershell
# 例: 既に samples/ に保存したPDFをmd化
python .\pdf_to_markdown_converter.py "docs\samples\2023-08-30_vlei-egf-v3.0-primary-document-_v1.1-final (1).pdf" "converted" --project=GF --engine=pdfminer --reflow --suffix reflow
```
- 成果物
  - `converted/` に各資料の reflow.md を保存
  - `notes/links.md` に原典URLと対応する変換ファイルパスを追記
- 受け入れ基準
  - `benchmarks.md` の優先度A3件について、少なくとも各1件以上の中核文書がmd化
  - 変換が困難なものは対象外理由（アクセス不可、画像主体でOCR要）を `notes/research.md` に記録
