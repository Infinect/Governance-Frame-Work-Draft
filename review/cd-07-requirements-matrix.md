---
title: CD-07 要件マトリクス（法務レビュー用）
date: 2025-09-24
status: draft
---

## 目的
`CD-07 Information Trust Requirements` の要件を、法務レビュー観点（a/b/c）で整備し、[GEN/JP] と [DID-OK/DID-GAP] のタグで判定する。

## タグ凡例
- 種別: [GEN] ガイドライン一般要件 / [JP] 日本法特殊要件
- 充足性: [DID-OK] 実装で充足容易 / [DID-GAP] 追加の契約・手続・UI・証跡が必要

## 要件マトリクス

| ID | 要件概要 | 出典(相対パス/見出し) | 種別 | 充足性 | 追加対応 |
|---|---|---|---|---|---|
| 07-REQ-001 | ステータス確認の実施 | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md §5.x | GEN | DID-OK | 監査証跡保持 |
| 07-REQ-002 | 本人同意の取得と証跡 | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md §6.x | JP | DID-GAP | UI/ログ/保存期間 |

## 反映手順
- 本表の確定内容を `docs/cd/CD-07-Information-Trust-Requirements/references.md` に追記。
- 本文（5.x/6.x 等）へ差分反映、`changelog.md` に履歴を記録。

