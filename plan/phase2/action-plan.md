---
title: フェーズ2 アクションプラン（Primary Document 詳細化）
date: 2025-09-16
---

## 進捗チェックリスト（Phase 2）
- [x] 1) Primary Document v0.1 草案（6.1〜6.13 配置＋主要箇条書き）
  - [x] 6.1 非規範の明示（Informative）
  - [x] 6.2 用語・記法（ToIP Glossary参照／BCP14原文記載）
  - [x] 6.11 DID/DID URL 識別方針の明記
  - [x] 6.13 CD一覧（概要＋各CDの目的・範囲を追記）
  - [x] 6.13 IEA（Inclusion/Equitability/Accessibility）CDの行を追加（ID/DID TBD）
- [x] 2) Controlled Documents 一覧と拡張方針
  - [x] docs/primary/controlled-documents.md 初稿（CD-01〜CD-11、責任/頻度/ステータス/概要）
  - [x] PD 6.11 抜粋による拡張・変更管理ポリシーの要点を記載
  - [x] PD 6.13 との相互リンク挿入（PD→目録、目録→PD）
- [ ] 3) 目的・範囲・原則・基本要件（詳細化メモ）
  - [x] notes/research.md に各3〜5項目のメモを追記（日本法前提/APPI等・非機能要件含む）
- [x] 4) ベンチマーク対応クロスウォーク（簡易）
  - [x] docs/primary/crosswalk.md 作成（vLEI＋Yomaで≥10項目の対応付け）
  - [x] SGFの主要要件を追加（可能なら）

## 目的／背景
`plan/master-plan` のフェーズ2目標（目的・範囲・原則・基本要件の明文化、Primary Documentの作成、Controlled Documents（CD）の一覧と拡張方針の整理）を、実行可能なアクションに分解する。

- 参照: `plan/master-plan`, `plan/phase1/action-plan.md`, `plan/phase1/benchmarks.md`

## スコープ（フェーズ2）
- Primary Document（PD）の章立て策定とドラフト作成
- 目的・適用範囲・原則・基本要件の明文化
- Controlled Documents 一覧と拡張方針・変更管理ポリシーの整理
- 用語の統一（`docs/CD-01_glossary.md` との整合）と参照リンク整備

## 成果物と受け入れ基準

### 1) Primary Document v0.1（章立て＋主要セクション草案）
- 成果物
  - `docs/Primary-Document.md`（最小フロントマター付）
  - 章立て（案）：
    1. 6.1 Introduction（非規範：概要・参照資料）
    2. 6.2 Terminology and Notation（用語・記法：ToIP Governance Glossary/Glossary CD参照、RFC2119表記）
    3. 6.3 Localization（公式言語・翻訳ポリシー）
    4. 6.4 Governing Authority（管轄主体の識別・公開情報）
    5. 6.5 Administering Authority（運用主体：該当時）
    6. 6.6 Purpose（目的）
    7. 6.7 Scope（範囲／非範囲）
    8. 6.8 Objectives（SMART目標）
    9. 6.9 Principles（原則）
    10. 6.10 General Requirements（一般要件：GF全体に適用）
    11. 6.11 Revisions（版管理・改定手続／DID URL方針）
    12. 6.12 Extensions（拡張GFの承認・登録・通知）
    13. 6.13 Schedule of Controlled Documents（CD一覧：各版のDID/DID URLと説明）
- 受け入れ基準
  - 上記6.1〜6.13の全セクションを配置し、各セクションに箇条書き草案がある
  - 6.1は非規範（RFC 2119キーワード不使用）であることを明示
  - 6.2でToIP Governance GlossaryとGlossary CD（`docs/CD-01_glossary.md`）を参照し、RFC 2119句を明記
  - 6.11にDID/DID URLのバージョニング方針の雛形を記載
  - 6.13にCD一覧（仮）を掲載し、テンプレ参照（`docs/templates/CD-XX_template.md` 等）を付す
  - ベンチマーク（vLEI/SGF/Yoma）の対応箇所を脚注または注記で示す

### 2) Controlled Documents 一覧と拡張方針
- 成果物
  - `docs/primary/controlled-documents.md`（CD-01〜CD-10 目録＋拡張方針）
  - 各CDの目的・境界・変更頻度・責任者（仮）・テンプレ参照
- 受け入れ基準
  - CD-01〜10の全項目を列挙し、現在のドラフト状況をステータス化
  - 拡張の優先度（High/Med/Low）と変更管理ポリシーの草案を記載
  - 関連テンプレへのリンク（例：`docs/templates/CD-04_governance-requirements_template.md`）

### 3) 目的・範囲・原則・基本要件（詳細化メモ）
- 成果物
  - `notes/research.md` に PD用メモを追記（日本法制の前提・非機能要件を含む）
- 受け入れ基準
  - 目的・範囲・原則・基本要件のそれぞれで、少なくとも3〜5項目を列挙
  - 日本法（APPI/電子署名法/労働関連法）に関する前提の初稿あり

### 4) ベンチマーク対応クロスウォーク（簡易）
- 成果物
  - `docs/primary/crosswalk.md`（vLEI/SGF/Yoma 主要要素→PD/各CDへの写像）
- 受け入れ基準
  - 主要3事例のうち2つ以上で、少なくとも10項目の対応表を記載
  - 非対応／差分がある箇所に注記（理由または保留メモ）

## 週次スケジュール（目安：6週間）
- Week 1
  - PD章立て案作成
  - Controlled Documents 目録の初稿
- Week 2
  - PD: 目的・範囲・原則・役割の初稿
- Week 3
  - PD: ライフサイクル、基本要件、変更管理の初稿
  - CD拡張方針（優先度と変更頻度）の整理
- Week 4
  - 用語リンク挿入（Glossary連携）、内部リンク整備
  - ベンチマーク簡易クロスウォーク作成
- Week 5
  - PD v0.1 レビュー反映、図示のテキスト化（必要箇所）
- Week 6
  - 受け入れ基準レビュー、残課題の洗い出しとフェーズ3への引き継ぎ

## ファイル命名・生成ガイド（最小）
- フロントマターは最小（`title`, `date`）。`date` はPCのシステム日付を採用。
- 新規作成時は空フォルダを作らず、必要時に `README.md` へ生成手順を記載して遅延生成。
- PD関連の配置（提案）
  - Primary: `docs/primary/Primary-Document.md`
  - CD目録: `docs/primary/controlled-documents.md`
  - Crosswalk: `docs/primary/crosswalk.md`

## レビュー／更新手順（簡易）
- 変更はPRベース。Glossary参照リンクの整合性チェックを含む。
- 章立ての大幅変更はIssueで提案→合意後に反映。
- ベンチマーク対応の注記は脚注または末尾の注記セクションに集約。

## 参考コマンド（Windows/PowerShell 例）
```powershell
# PD関連の雛形ファイルを作成（存在しない場合）
New-Item -ItemType Directory -Force -Path .\docs\primary | Out-Null
@( 'Primary-Document.md', 'controlled-documents.md', 'crosswalk.md' ) | ForEach-Object {
  if (-not (Test-Path ".\docs\primary\$_")) { "---`n" + "title: $_`n" + "date: $(Get-Date -Format yyyy-MM-dd)`n" + "---`n" | Out-File -Encoding utf8 ".\docs\primary\$_" }
}
```

## フェーズ完了条件
- 本アクションプランの「成果物と受け入れ基準」を満たし、PD v0.1／CD目録／クロスウォークが揃うこと。
- フェーズ3で各CDの詳細化に着手できる状態（章立て整合、用語リンク整備、変更管理方針の初稿が完了）。


