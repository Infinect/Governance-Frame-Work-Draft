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

- 6.1 Introduction（非規範化） — Resolved
  - 対応: 規範文言を除去しInformative明記（`docs/primary/Primary-Document.md` §1 L10）。

- 6.2 Terminology and Notation（用語・記法の強化） — Resolved
  - 対応: BCP14原文を挿入し（§2 L29–L31）、Glossary参照と体裁方針を明記（§2）。

- 6.5 Administering Authority（役割分離） — Resolved
  - 対応: GA/AAの役割分離を明記（§5「役割分離」L73–L75）。

- 6.8 Objectives（原則との整合） — Resolved
  - 対応: 目標が原則と整合する旨を明記（§8 注記 L102）。

- 6.9 Principles（非規範化） — Resolved
  - 対応: 大文字RFCキーワードを使用せず、非規範表現に統一（§9）。

- 6.10 General Requirements（行動規範） — Resolved
  - 対応: Code of Conduct要件を追加（PD-GR-07, §10 L119）。

- 6.11 Revisions（変更管理方針） — Resolved
  - 対応: DID URLでの版識別をMUSTで明記（§11 L138–L140）。公開レビュー推奨も記載（§11 L130–L132）。

- 6.13 Schedule of Controlled Documents（可読性） — Resolved
  - 対応: 各CDの目的・範囲の短文説明を追加（§13 L172–L182）。

- Controlled Documents（必須CDの不足） — Resolved（目録掲載済）
  - 対応: IEA（CD-08）を目録に含め済（§13 テーブル）。

- Legal Agreements（法的文書の必須要件） — In Progress（CD-09強化）
  - 対応: CD-09にAnnex占位（DPA/SLA/Consent）に加え、越境移転CL・外部送信/SDK標準を追加。準拠法/管轄/ADRの選択肢表を追記。
  - Next: 条項の数値/選択肢確定（Wave 2/法務レビュー）。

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


