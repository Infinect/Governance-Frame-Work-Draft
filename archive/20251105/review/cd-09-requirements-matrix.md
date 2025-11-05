---
title: CD-09 要件マトリクス（法務レビュー用）
date: 2025-09-24
status: draft
---

## 目的
`CD-09 Legal Agreements` の条項・要件を、法務レビュー観点（a/b/c）で整備し、[GEN/JP] と [DID-OK/DID-GAP] のタグで判定する。

## タグ凡例
- 種別: [GEN] ガイドライン一般要件 / [JP] 日本法特殊要件
- 充足性: [DID-OK] 実装で充足容易 / [DID-GAP] 追加の契約・手続・UI・証跡が必要

## 要件マトリクス

| ID | 条項/要件概要 | 出典(相対パス/見出し) | 種別 | 充足性 | 追加対応 |
|---|---|---|---|---|---|
| 09-REQ-001 | 国際移転の体制確認 | docs/cd/CD-09-Legal-Agreements/references.md（越境） | JP | DID-GAP | DPA付録/体制確認CL |
| 09-REQ-002 | 準拠法/管轄/ADR の選択 | docs/cd/CD-09-Legal-Agreements/CD-09-Legal-Agreements.md §x | GEN | DID-GAP | 条項案/比較表 |

## 反映手順
- 本表の確定内容を `docs/cd/CD-09-Legal-Agreements/references.md` に追記。
- 本文（当事者/適用/優先/変更/監査/責任/準拠法/管轄/ADR/存続 等）へ差分反映、`changelog.md` に履歴を記録。

