---
title: CD-10 Guideline Conformance Checklist
date: 2025-10-06
status: draft
---

本書は `CD-10-Extension-Guide.md` の要件（EG-x.y）が、内部ガイドラインおよびサンプルと整合していることを確認するためのチェックリストである。出典は相対パスで示す。

## 1. 内部ガイドライン整合
- [ ] RFC 2119/8174 の適用（1要件=1キーワード）: `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md` §5
- [ ] 変更管理（PD 6.11）との整合: `docs/primary/Primary-Document.md` §6.11
- [ ] 拡張モデル（PD 6.12/ToIP §6.12）との整合: `docs/primary/Primary-Document.md` §6.12
- [ ] TAF/TCM 整合（証跡/証拠/結論）: `docs/guideline/ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V10-2021-10-19_reflow.md`

## 2. 外部標準 整合性/差分
- [ ] 付録Bテンプレートの使用（[EG-1.3] MUST）
- [ ] W3C VC/Status List の参照整備（必要に応じ）
- [ ] OIDF（FAPI/OAuth）等の関連標準の差分評価

## 3. プロセスSLAとRACI
- [ ] 受付=3d、トリアージ=3d、レビュー=14d、決定=+7d、公開=+3d、通知=+1d（[EG-2.4]）
- [ ] RACI表（§5.2A）が役割定義（§4）と矛盾しない（[EG-2.5]）

## 4. レジストリ登録
- [ ] 付録Aの最小フィールド固定（[EG-3.1]）
- [ ] 付録A-1の例示がフィールドを網羅（[EG-3.4]）

## 5. 通知
- [ ] 通知チャネルとSLAの明文化（§9; [EG-4.3]）

## 6. トレーサビリティ
- [ ] PD・他CDとの相互参照（`docs/primary/Primary-Document.md`、`docs/primary/crosswalk.md`）
- [ ] `changelog.md` 更新（PD 6.11）

## 参照
- GMCG: `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md`
- PD: `docs/primary/Primary-Document.md`
- TAF/TCM: `docs/guideline/ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V10-2021-10-19_reflow.md`



