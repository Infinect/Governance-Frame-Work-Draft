---
title: Primary Document ギャップレポート（ToIP準拠）
date: 2025-09-20
status: draft
sources:
  - docs/primary/Primary-Document.md
  - docs/primary/PD-ToIP-Compliance-Checklist.md
---

本レポートは、`docs/primary/Primary-Document.md` とチェックリストの照合に基づき、TBDでの保留を許容しない（=今すぐ編集すべき）ギャップに特化して日本語で整理したものです。DID/DID URL、LEI、翻訳や各CDのWebリンク等の識別子/URLはドラフト段階では「- [ TBD ]」を許容し、v1.0で確定します。

## 即時対応が必要なギャップ（TBD除外）

- 6.1 Introduction（非規範化）
  - [MUST NOT] 序文から規範的な文言を除去し、6.2（または前付）へ移動する。
  - アクション: 6.1の「本書は規範的」「BCP14の扱い」等を削除し、参考情報のみ残す。

- 6.2 Terminology and Notation（用語・記法の強化）
  - [MUST] BCP 14（RFC 2119/8174）の解釈段落を原文で挿入する。
  - [MUST] ToIP Governance Glossary を明示参照（Glossary CDと併記）。
  - [SHOULD] 記法・体裁（例: 見出し階層、強調、注記、表記統一）を一文で明示する。

- 6.5 Administering Authority（役割分離の明記）
  - [SHOULD] GA（Governing Authority）とAA（Administering Authority）の役割分離を明示する一文を追加する。

- 6.8 Objectives（原則との整合）
  - [MUST] 目標が6.9の原則と整合する旨を明示する一文を追加する。

- 6.9 Principles（非規範化）
  - [MUST NOT] 原則内のRFCキーワード（MUST/SHOULDなど大文字）を小文字化、または非規範表現へリライトする。

- 6.10 General Requirements（行動規範）
  - [MUST] 行動規範（Code of Conduct）を本節で簡潔に提示、または該当CDの参照を明記する。

- 6.11 Revisions（変更管理方針の明確化）
  - [MUST] 「全ての新バージョンはDID URLで識別する」旨を明示する。
  - [RECOMMENDED] 公開レビュー期間の実施方針を一文追加する。

- 6.13 Schedule of Controlled Documents（可読性向上）
  - [SHOULD] 各CDに短い目的・範囲の説明を追加（列追加または脚注）。

- Controlled Documents（必須CDの不足）
  - - [ TBD ] REQUIRED: Inclusion, Equitability, and Accessibility Requirements CD を目録（6.13）に追加（ID/URLはTBD）。

- Legal Agreements（法的文書の必須要件）
  - [MUST] 該当CDにて、適用対象（governed parties）、責任追及・執行メカニズム、Glossary参照、関連要件の相互参照を明示する編集予定を設定。

## 参考（TBDとして許容中の項目：ギャップ扱いしない）

- - [ TBD ] MUST: Primary Document is identified with a DID.
- - [ TBD ] MUST: Each Controlled Document is identified with its own DID or a DID URL based on the Primary Document DID.
- - [ TBD ] MUST: Each version of the Primary Document and each Controlled Document is identified with a DID URL per DID 1.0 versioning syntax.
- - [ TBD ] SHOULD: Specify and link to all official translations of the GF.
- - [ TBD ] SHOULD: Use a Legal Entity Identifier (LEI) where applicable.
- - [ TBD ] SHOULD: Include a web link to each CD (for the web version of the GF).

## 実装メモ（編集単位の提案）

- 6.1/6.2の入れ替え編集（序文の非規範化＋BCP14原文の6.2挿入）
- 6.5に役割分離の1文追加
- 6.8に「原則との整合」1文追加
- 6.9の大文字RFCキーワードの非規範化（小文字化または言い換え）
- 6.10に行動規範（要点のみ）追加
- 6.11にDID URL識別方針と公開レビュー推奨を追加
- 6.13に各CDの目的・範囲の短文説明を追加
- 6.13にInclusion/Eq./Accessibility CDを追加


