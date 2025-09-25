---
title: 法務レビュー準備計画（Wave 1 完了後）
date: 2025-09-23
status: working
---

## 1. 目的
- 法務レビュー（外部/社内弁護士）を効率化するため、争点を先出しし、必要資料を最小集合で整備する。
- レビュー時間と往復回数を最小化し、結論（論点ごとの方針確定）までのリードタイムを短縮する。

## 2. 前提（Wave 1 完了後の到達点）
- PD: 6.1/6.2 の再配置（非規範化/BCP14）、6.13 の目的・範囲説明追記、リンク整合。
- Crosswalk/README: 最新化済み（Fit/Partialの反映）。
- TBD方針: DID/LEI/URL は v1.0 直前で確定、現状はTBD許容を明記。

## 3. 範囲（スコープ）
- 法的論点: 準拠法/管轄/ADR、個人情報保護（APPI）、越境移転、契約構造（本体+付属DPA/SLA）、責任制限・監査権限、紛争/苦情処理のSLA・上訴、電気通信外部送信規律、番号法（該当時）。
- 対象文書: PD 6.9/6.10/6.11/6.13、CD-04/05/06/07/08/09（特にCD-09）。

## 4. 成果物（Deliverables）
0) 弁護士向け説明資料（Overview One-Pager + Appendix）
1) 法務質問票（Counsel Question List v1）
2) CD-09 骨子（章立て/主要条項）＋ Annex プレースホルダ（DPA, SLA）
3) 越境移転 体制確認チェックリスト（テンプレ）
4) 外部送信表示・SDK審査の標準（1ページ）
5) 準拠法/管轄/ADR の選択肢案（優劣比較を1ページ）
6) レビュー用パケット（PDF/リンク集）
7) CD-07/CD-09 要件マトリクス（a/b/c 判定付き）

## 4.1 弁護士向け説明資料（①）構成案
- Executive Summary（目的/到達点/今回レビュー対象）
- エコシステム範囲と関係者（当事者・役割、信頼境界）
- データフロー概要（発行/提示/検証、法的接点：APPI・電通法・番号法）
- ポリシー基準線（PD 6.9/6.10/6.11/6.13 の要旨）
- 今回レビューの観点（a 一般要件の過不足、b 日本法の特殊要件、c DID/VC による充足/非充足）
- オープン論点一覧（Counsel Question List 抜粋）
- 変更管理/今後のマイルストン（Phase 4 完了→Phase 5 以降）
- 参照リンク（CD/PD/Crosswalk/チェックリスト/標準）

## 4.2 CD-07/CD-09 レビュー（②）観点と方法
- 対象: `docs/cd/CD-07-Information-Trust-Requirements/` と `docs/cd/CD-09-Legal-Agreements/`
- 観点:
  - a. 一般要件（ガイドライン起点）の過不足: RFC2119 用語を含む規範文の網羅性
  - b. 日本法準拠の特殊要件: APPI/越境移転/電気通信の秘密/外部送信規律/番号法 等
  - c. DID/VC により充足容易な要件 vs 追加手続・契約・UI が必要な要件
- 方法:
  - 要件マトリクスにタグ付けしてレビュー依頼
    - [GEN] ガイドライン一般要件, [JP] 日本法特殊要件
    - [DID-OK] DID/VC 実装で自動/容易に満たす, [DID-GAP] 追加対応が必要
  - マトリクス列（最小）:

```
| ID | 要件概要 | 出典(相対パス/見出し) | 種別[GEN/JP] | 充足性[DID-OK/DID-GAP] | 追加対応(契約/手続/UI/証跡) |
```

- 反映: `references.md` に出典追記、`changelog.md` に変更履歴、本文は該当 5.x/6.x 節で修正。

### 運用メモ
- レビュー体裁: 弁護士には PDF 版 + リンク集を提供。編集用は Markdown で管理し、差分はPRで可視化。
- 守秘/特権: 必要に応じて「Without prejudice」表記、弁護士秘匿の適用範囲を冒頭に明記。
- 表記: 主要用語は `docs/CD-01_glossary.md` と整合。日本語優先、必要に応じ対訳を括弧併記。

## 9. 参照
- PD: `docs/primary/Primary-Document.md`（6.9/6.10/6.11/6.13）
- Crosswalk: `docs/primary/crosswalk.md`
- Checklist/Gap: `docs/primary/PD-ToIP-Compliance-Checklist.md`, `docs/primary/PD-ToIP-Gap-Report.md`
- CDs: `docs/cd/*`（特に `CD-09-Legal-Agreements`）


