---
title: フェーズ3 クロスウォーク更新・相互参照 整備計画
date: 2025-09-23
---

## 目的／背景
`docs/primary/crosswalk.md` の Fit/Gap 可視化と、各 Controlled Documents（CD）間および PD との相互参照を短サイクルで整備する。フェーズ3のドラフト作成に並走して、変更のたびにクロスウォークを更新し、参照の破綻を防ぐ。

## スコープ
- 対象CD: CD-02〜CD-10（全て）
- 対象参照先: PD 6.9（原則）、6.10（一般要件）、6.11（変更管理）、該当する他CD
- 付随整備: 各CD配下 `references.md` の出典集約、`docs/CD-01_glossary.md` の用語同期

## 用語/略語
- CD: Controlled Document（各トピック別の管理文書。本計画の対象）
- PD: Primary Document（全体原則/一般要件/変更管理を定める基礎文書）
- Crosswalk（クロスウォーク）: 要件ごとの適合状況（Fit/Gap）を一覧で可視化する表
- TAF: Trust Assurance Framework（CD-03 に関係。適合評価/証拠の枠組み）

## 成果物と受け入れ基準
- 成果物
  - `docs/primary/crosswalk.md` の Fit/Gap 行更新（各CDの要件ID/概要/出典/評価/備考）
  - 各CD本文の相互参照（PD/他CD）リンク整備
  - 各CDフォルダの `references.md` へ出典URL/相対パスの集約
- 受け入れ基準
  - すべての MUST/SHOULD に対し、クロスウォーク上で Fit/Gap が判定され、出典（相対パス＋見出し）が付与されている
  - 相互参照が循環/断絶なく辿れる（PD ⇄ 各CD、CD間）
  - 変更が `changelog.md`（PD 6.11）に記録されている

## 判定カテゴリ（クロスウォーク）
- Fit: 現行ドラフトで満たしている
- Partial: 条件付き/一部満たす（追補事項を備考へ記載）
- Gap: 追加の要件/実装/手続が必要
- N/A: 本エコシステムの対象外（根拠を備考へ）

## クロスウォーク記入テンプレ（例）

```markdown
| CD | 要件ID | 要件概要 | 出典（相対パス＋見出し） | 判定(Fit/Partial/Gap/N/A) | 備考 |
|----|--------|----------|---------------------------|---------------------------|------|
| CD-06 | TR-5.2 | DID解決の可用性 | docs/cd/CD-06-Technical-Requirements/CD-06-Technical-Requirements.md §5.2 | Partial | 稼働監視SLAを別途定義 |
```

## 作業手順（各CD共通）
1. 要件抽出: 当該CDの MUST/SHOULD（および SHALL/MAY 等）をリスト化（原文短縮引用＋出典）
2. クロスウォーク反映: `docs/primary/crosswalk.md` に要件行を追加/更新し Fit/Gap を判定
3. 相互参照整備: 当該CD本文に PD/他CD へのリンクを追加（逆参照が必要な場合は相手CDにも軽微追記）
4. 出典集約: `references.md` に当該変更分の出典URL/相対パスを追記
5. 記録: 各CDの `changelog.md` へ変更記録（日時/要約/関連Issue）

## 役割と頻度
- Owner: Crosswalk 更新担当（CD著者のうち1名を明確化）
- Reviewer: 各CDのメンテナ（相互参照の妥当性確認）
- 頻度: 週次レビュー＋変更トリガ（PRマージ時）で随時更新


## 優先順とスケジュール（フェーズ3に連動）
- Wave 1（週3〜6）: CD-06、CD-07 完了
- Wave 2（週7〜10）: CD-03、CD-04
- Wave 3（週11〜14）: CD-09、CD-05
- Wave 4（週15〜18）: CD-08、CD-10

## 具体タスク（チェックリスト）

### CD-06 Technical Requirements
- [x] 要件抽出（MUST/SHOULD）
- [x] クロスウォーク更新（Fit/Gap/出典/備考）
- [x] 相互参照（PD 6.9/6.10/6.11、CD-03/07）
- [x] `references.md` 追記
- [x] `changelog.md` 記録

### CD-07 Information Trust Requirements
- [x] 要件抽出（MUST/SHOULD）
- [x] クロスウォーク更新（Fit/Gap/出典/備考）
- [x] 相互参照（PD 6.9/6.10/6.11、CD-03/06/09）
- [x] `references.md` 追記
- [x] `changelog.md` 記録

### CD-03 Trust Assurance and Certification
- [x] 要件抽出（MUST/SHOULD）
- [x] クロスウォーク更新
- [x] 相互参照（PD、CD-06/07）
- [x] `references.md` 追記
- [x] `changelog.md` 記録

### CD-04 Governance Requirements
- [x] 要件抽出（MUST/SHOULD）
- [x] クロスウォーク更新
- [x] 相互参照（PD、CD-03/06/07/09）
- [x] `references.md` 追記
- [x] `changelog.md` 記録

### CD-09 Legal Agreements
- [x] 要件抽出（MUST/SHOULD）
- [x] クロスウォーク更新
- [x] 相互参照（PD、CD-03/04/06/07）
- [x] `references.md` 追記
- [x] `changelog.md` 記録

### CD-05 Business Requirements
- [x] 要件抽出（MUST/SHOULD）
- [x] クロスウォーク更新
- [x] 相互参照（PD、CD-03/04/06/07/09）
- [x] `references.md` 追記
- [x] `changelog.md` 記録

### CD-08 Inclusion, Equitability, and Accessibility
- [x] 要件抽出（MUST/SHOULD）
- [x] クロスウォーク更新
- [x] 相互参照（PD、関連CD）
- [x] `references.md` 追記
- [x] `changelog.md` 記録

### CD-10 Extension Guide
- [x] 要件抽出（MUST/SHOULD）
- [x] クロスウォーク更新
- [x] 相互参照（PD、関連CD）
- [x] `references.md` 追記
- [x] `changelog.md` 記録

## 運用・レビュー
- Issue/PR 駆動。ラベル: `CD-XX`, `Crosswalk`, `MUST`, `SHOULD`, `Legal`, `Security`, `TAF` 等
- 変更単位: 「要件のまとまり」ごとに PR を分割（レビューしやすさ優先）
- 週次: 進捗とブロッカーを確認、Glossary 差分を吸収

## 参照
- `docs/primary/crosswalk.md`
- `docs/cd/README.md`（「クロスウォークと相互参照（進捗トラッキング）」）
- 各ガイドライン（MUST/SHOULD 抽出元）: `docs/guideline/` 配下

## リスクと対策
- 相互参照の循環/断絶: 追加/変更は PR で限定し、レビューチェックリストで検知
- 法的整合の未確定部分: `備考` に保留条件を明記し、フェーズ4 法務レビューで解消
- 作業集中による遅延: Wave 単位に分割し、優先CD（06/07）を先行完了


