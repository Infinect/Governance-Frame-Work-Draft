---
title: ガバナンス・フレームワーク（ToIP準拠）リポジトリREADME
date: 2025-11-05
---

## 概要
本リポジトリは、ToIP準拠のガバナンス・フレームワーク（GF）の原文（日本語）と英語版を管理するための作業基盤です。現在は「日本語クリーン最終版」を基準文書とし、`-en.md` を付した英語版はルート直下の `en-docs/**` に集約し、日本語原文は `jp-docs/**` に配置します。

- 翻訳計画の詳細: `en-docs/translation/EN-Translation-Plan.md`
- スタイルガイド: `en-docs/translation/style-guide-en.md`
- 用語集（JP→EN）: `jp-docs/translation/glossary-jp-en.md`
- QAチェックリスト: `jp-docs/translation/qa-checklist.md`

## 対象・範囲（要点）
- 最終成果物は PD（Primary Document）と CD（Controlled Documents: CD-02〜CD-10）。
- 英語版は `en-docs/**` に配置します（ファイル名は当面 `*-en.md` を維持）。
- 付随資料（ガイドライン抽出、参考、変更履歴等）は成果物から除外します（必要時は本文に要約統合）。
- JP/EN の相互リンクはリポジトリ内で許容しますが、提出パッケージでは言語内完結を原則とします。

## ディレクトリ構造（現況）
```text
.
├─ archive/
│  └─ 20251105/               # 作業過程・レビュー関連・過去資料の固定スナップショット
├─ en-docs/
│  ├─ cd/…/CD-XX-…-en.md
│  ├─ primary/
│  │  ├─ Primary-Document-en.md
│  │  └─ controlled-documents-en.md
│  └─ translation/
│     ├─ EN-Translation-Plan.md
│     └─ style-guide-en.md
├─ jp-docs/
│  ├─ cd/
│  │  ├─ CD-01_glossary.md
│  │  ├─ CD-02-Risk-Assessment-and-Mitigation/
│  │  ├─ CD-03-Trust-Assurance-and-Certification/
│  │  ├─ CD-04-Governance-Requirements/
│  │  ├─ CD-05-Business-Requirements/
│  │  ├─ CD-06-Technical-Requirements/
│  │  ├─ CD-07-Information-Trust-Requirements/
│  │  ├─ CD-08-Inclusion-Equitability-and-Accessibility/
│  │  ├─ CD-09-Legal-Agreements/
│  │  └─ CD-10-Extension-Guide/
│  ├─ primary/
│  │  ├─ Primary-Document.md
│  │  └─ controlled-documents.md
│  └─ translation/
│     └─ glossary-jp-en.md
└─ README.md
```

- 方針: 空ディレクトリは原則作らず、必要時は同階層の `README.md` に生成手順を記載して遅延生成します。

## 提出パッケージ（生成物）
提出時は JP/EN を分離したスナップショットを `release/` に生成します（詳細は計画書 4.2 を参照）。

```text
release/
  PD-CD-final-JP/
    primary/Primary-Document.md, controlled-documents.md
    cd/CD-02-.../CD-02-....md
    ...
  PD-CD-final-EN/
    primary/Primary-Document-en.md, controlled-documents-en.md
    cd/CD-02-.../CD-02-...-en.md
    ...
```

## 運用ポリシー（抜粋）
- リンク方針: リポジトリ内では JP↔EN 相互リンク可。提出パッケージは言語内完結。
- アーカイブ: 原則 Git 履歴で追跡。特例で固定スナップショットが必要な場合のみ `archive/` を使用（計画書 4.3 参照）。
- 規範語: RFC 2119/8174（MUST/SHOULD/MAY）基準。
- 用語統一: `docs/translation/glossary-jp-en.md` を唯一の参照源とする。

## 作業手順（要約）
1) 日本語クリーン化（内部注記・作業メモの除去、リンク整合）
2) 翻訳ブランチ作成（例: `translation/en`）
3) 第1翻訳パス → QAパス1 → SME/リーガルレビュー → QAパス2
4) 最終差分確認・承認 → `release/` 生成

詳細手順・チェックリストは `en-docs/translation/EN-Translation-Plan.md` を参照してください。

## 主な参照先
- 翻訳計画: `en-docs/translation/EN-Translation-Plan.md`
- スタイルガイド: `en-docs/translation/style-guide-en.md`
- 用語集: `jp-docs/translation/glossary-jp-en.md`
- QAチェックリスト: `jp-docs/translation/qa-checklist.md`
- PD本体/一覧: `jp-docs/primary/Primary-Document.md`, `jp-docs/primary/controlled-documents.md`
- CD本体: `jp-docs/cd/**/CD-XX-*.md`

## メモ（過去計画・資料）
過去の計画・レビュー関連・参考資料は `archive/20251105/` 以下に固定保管しています（例: `plan/`, `review/`, `notes/`, `pdfdocs/` など）。翻訳成果物には含めません（必要に応じて本文へ要約統合）。
