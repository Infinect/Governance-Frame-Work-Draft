---
title: Controlled Documents Inventory and Policies
date: 2025-09-20
status: working
---

## Purpose
本ドキュメントは、Primary Document（PD）6.13「Controlled Documents一覧」の詳細版として、各Controlled Document（CD）の目的・境界、責任者、更新頻度、ステータス、参照テンプレート/現行保管場所、および拡張・変更管理の要点を一元管理する。

## Inventory (Authoritative List)
以下はPD 6.13に準拠した目録であり、DID/DID URLはPD v1.0までに確定する（TBD許容）。

| ID | Title | DID/DID URL | Owner | Update Cadence | Status | Summary/Scope | Source/Template |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CD-01 | Glossary | [TBD] | Administering Authority | Quarterly | Draft | 用語の定義・統一、ToIP Core/Governance/GF固有用語の統合管理 | docs/CD-01_glossary.md |
| CD-02 | Risk Assessment & Mitigation | [TBD] | Risk Management Lead | Semiannual | Planned | リスク識別・分析・対応策、更新サイクルと責任 | plan/phase1/benchmarks.md |
| CD-03 | Trust Assurance and Certification | [TBD] | Conformity Assessment Body | Annual | Planned | 保障/認証枠組、保証レベル、証拠、（該当時）認証/トラストマーク | docs/guideline/ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V10-2021-10-19_reflow.md |
| CD-04 | Governance Requirements | [TBD] | Governing Authority | Semiannual | Planned | ガバナンス文書群（定款/規程/ルール）、意思決定機関、苦情/紛争処理 | docs/templates/CD-04_governance-requirements_template.md |
| CD-05 | Business Requirements | [TBD] | Administering Authority | Semiannual | In Development | 業務要件・価値交換・持続可能性・インセンティブ設計の方針 | plan/phase2/action-plan.md |
| CD-06 | Technical Requirements | [TBD] | Technical Architecture Lead | Quarterly | Planned | DID、エンドポイント、スキーマ、オンボーディング、テスト等の技術要件 | （template TBD） |
| CD-07 | Information Trust Requirements | [TBD] | Security & Privacy Lead | Semiannual | Planned | セキュリティ、可用性、完全性、機密性、プライバシー要件 | （template TBD） |
| CD-08 | Inclusion, Equitability, and Accessibility Requirements | [TBD] | Administering Authority | Annual | Planned | 包摂性・公平性・アクセシビリティ要件 | （template TBD） |
| CD-09 | Legal Agreements | [TBD] | Legal Counsel | Annual | Planned | 法的合意の構成、適用対象、執行・制裁、IP/機密/競争法配慮 | （template TBD） |
| CD-10 | Extension Guide | [TBD] | Administering Authority | Annual | Draft | 拡張GF/CDの作成・承認・登録・通知の手順 | docs/cd/CD-10-Extension-Guide/CD-10-Extension-Guide.md |

備考:
- 各CDはPD 6.11の変更管理ポリシーに従いバージョン管理され、各版はDID URLで識別する（MUST）。
- Source/Templateは現行のドラフトや既存テンプレートの所在を示し、正式版公開時に恒久リンクへ置換する（SHOULD）。

## Extension & Change Policy (Extract from PD 6.11)
変更ワークフロー（要約）:
1. Proposal: 変更要求は提出者、目的、影響範囲、優先度、関連CDを明記（MUST）。
2. Triage: 7営業日以内に優先度とカテゴリ付与、レビュー体制決定（SHOULD）。
3. Review: ステークホルダー（GA、AA、Issuer代表等）によるレビューと記録（SHOULD）。
4. Approval: GAが承認/却下、承認時は署名またはDIDベースの証跡発行（MUST）。
5. Publication: 恒久リンクに公開、バージョン/日付/変更概要を更新（MUST）。
6. Notification: 影響参加者に通知（SHOULD）。

識別方針:
- 各CDの新バージョンはDID 1.0のバージョニング構文に従うDID URLで識別（MUST）。

拡張（Extensions）:
- 拡張GFや拡張CDは、PDの原則・要求事項と整合し、承認要件・審査手順・登録/有効化/無効化・通知方法を定義（MUST）。

## Governance of This Inventory
- 本目録はPD 6.13の補完資料であり、公式の一覧はPD側に保持する。
- 公式一覧は `docs/primary/Primary-Document.md` の 6.13「Controlled Documents一覧」を参照のこと（相互参照）。
- 目録の項目追加・改定はIssueで提案し、合意後に反映する。
- DID/DID URL、LEI、翻訳リンク等の識別子はドラフト段階ではTBDを許容し、PD v1.0までに確定する。


