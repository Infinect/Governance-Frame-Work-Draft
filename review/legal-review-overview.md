---
title: 弁護士向け 概要説明資料（Phase 4 レビュー用 One-Pager）
date: 2025-09-23
status: draft
---

## 1. 目的と今回レビューのゴール（Executive Summary）
- 本資料は、職歴証明VCエコシステムのガバナンス文書（PD/CD）全体像と、Phase 4 で法務レビューいただきたい要点を1ドキュメントで提示するためのものです。
- 今回のレビュー対象は主に `CD-07 Information Trust Requirements` と `CD-09 Legal Agreements`。以下の観点でご確認をお願いします。
  - a. 一般要件（他ガイドライン等から抽出）の過不足
  - b. 日本法準拠のための特殊要件の明確化
  - c. DID/VC 実装により容易に満たせる特殊要件／追加手続が必要な特殊要件の識別（例：VCによりサービスプロバイダーが個人情報を扱わなくなることで緩和される点など。）
- レビューの成果は、該当CD本文・`references.md`・`changelog.md` に反映し、[docs/primary/crosswalk.md](https://github.com/JarrySand/governance-framework/blob/main/docs/primary/crosswalk.md) の Fit/Gap に同期します。

## 2. エコシステムの範囲と関係者
- 想定関係者と役割（主体とサービス提供者を区分）
  - 主体（Principals）
    - Issuer（発行者）: 事業者。職歴情報の真正性担保。
    - Holder（保有者）: 個人。自己の職歴VCを保持し、提示の管理を行う。
    - Verifier（検証者）: 採用企業等。提示VCの検証を行う。
    - Governance Authority（運営主体）: 本GFの策定・変更・監督。初期段階では Infinect が暫定的に担う。中長期的には分権化を前提。
  - サービスプロバイダー（Service Providers／委託先）:
    - 現段階では Infinect が一括提供（暫定）。将来的な複数プロバイダー参入を前提に GF を設計。
        - 例：学歴VC発行プラットフォーム、資格VC発行プラットフォーム、Wallet SDKベンダー、Verification as a Service、Trust Registry/Status Listホスティング 等。
    - 発行プラットフォーム（Issuer Platform）: Issuerの委託先。発行ワークフロー/鍵管理/スキーマ/失効・ステータス配信の実装を提供。
    - ウォレットプロバイダー（Wallet Provider）: Holderの委託先。保管/UI/同意・選択的開示/外部送信UI等を提供。
    - 検証プラットフォーム（Verification Platform）: Verifierの委託先。検証/ステータス確認/監査証跡/ルールエンジン等を提供。
- 信頼境界：主体-委託先（アウトソース）境界、発行・提示・検証の各インターフェース、登録簿/レジストリ（DID URL/Trust Registry）、監査・紛争対応の導線。

## 3. データフロー概要（発行/提示/検証）
- 発行: 事実確認→署名付きVCの発行→Holderへ送付（DIDベースの識別/鍵運用）。
- 提示: Holderが選択的開示/ゼロ知識等を用いてVerifierへ提示。
- 検証: スキーマ/発行者/失効状態/ステータスリストの確認、監査証跡の保持。
- 法的接点例：個人データ取扱（APPI）、越境移転、電気通信の秘密・外部送信規律、番号法（該当時）。

## 4. ポリシー基準線（Policy Baseline）
Primary Document内で各CDの必須要綱を設定する必要があり、抜粋を記載いたします。
- 原則
  - 法令遵守・公平性・透明性・説明責任（Accountability）
  - 目的限定・データ最小化・保存期間の制限（Retention）
  - 安全管理（技術/組織）・鍵管理・監査可能性
  - 相互運用性・検証可能性・ベンダーロックイン回避
- 一般要件（発行/提示/検証/ガバナンス）
  - 発行: 事実確認、発行者識別、署名、スキーマ適合、失効/ステータス運用
  - 提示: 選択的開示/最小化、同意管理、提示時のメタデータ最小化
  - 検証: ステータス確認、時刻検証、トラストレジストリ参照、監査証跡の保持
  - ガバナンス: 変更管理、バージョニング、公開レジストリの透明性、苦情・紛争対応の導線

- 参照（相対パス）
  - PD: [docs/primary/Primary-Document.md](https://github.com/JarrySand/governance-framework/blob/main/docs/primary/Primary-Document.md)（6.9/6.10/6.11/6.13）
  - CD-07: [docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md](https://github.com/JarrySand/governance-framework/blob/main/docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md)
  - CD-09: [docs/cd/CD-09-Legal-Agreements/CD-09-Legal-Agreements.md](https://github.com/JarrySand/governance-framework/blob/main/docs/cd/CD-09-Legal-Agreements/CD-09-Legal-Agreements.md)

## 5. 対象CDと全体における位置づけ
- 対象CDの位置づけ
  - 図（法務観点でのControlled Documentの位置づけ）
  
  ![Controlled Documents relationship (legal view)](../images/CDs-relationship.png)
  
  - CD-07（Information Trust Requirements）: 情報の信頼確保に関する一般要件（セキュリティ/プライバシー/監査）を、発行・提示・検証プロセスに沿って規定。
  - CD-09（Legal Agreements）: エコシステムにおける契約・規約の骨子および法的要件（責任、準拠法/管轄、監査権限、紛争対応など）を整理。

## 6. 今回レビューの観点（a/b/c）
- a. 一般要件の過不足
  - ToIP各種ガイドラインから抽出した規範文（MUST/SHOULD/SHALL等）の網羅性・整合性の確認。
- b. 日本法準拠の特殊要件
  - APPI/越境移転、電気通信の秘密・外部送信規律、番号法、電子署名・契約法理、苦情/紛争処理のSLA/上訴等。
- c. DID/VC による充足容易／追加対応が必要な要件
  - 例：発行者検証・失効/ステータス確認は実装で担保可能（DID-OK）。本人同意の適法性表示、外部送信のUI/記録は運用・契約対応が必要（DID-GAP）。
- 具体的な要件一覧と判定は、各CDの要件マトリクスで提示します（付録B参照）。

## 7. オープン論点サマリー（質問票ダイジェスト）
- 準拠法・管轄・ADRの組み合わせと条項骨子（裁判/仲裁/調停の選択と基準）。
- 責任制限（直接/間接、上限、除外：データ侵害、故意重過失）。
- 監査権限（頻度・通知・範囲・第三者監査・費用負担）。
- 個人データの国際移転の適法化根拠（DPA/付録、体制確認の頻度・証明方法）。
- 外部送信規律（SDK/タグの審査・表示・同意・オプトアウト、台帳要件）。
- 電気通信の秘密（ログ/メタデータの最小化、例外処理の統制）。
- 番号法（該当時の分離/保存/廃棄・委託管理・記録保持）。
- 透明性/レジストリ公開範囲と機密情報の扱い。
- 詳細版：[plan/phase4/legal-review-prep-plan.md](https://github.com/JarrySand/governance-framework/blob/main/plan/phase4/legal-review-prep-plan.md) の「法務質問票」を参照。

## 8. 参照資料（相対パス）
- PD/交差表：[docs/primary/Primary-Document.md](https://github.com/JarrySand/governance-framework/blob/main/docs/primary/Primary-Document.md)、[docs/primary/crosswalk.md](https://github.com/JarrySand/governance-framework/blob/main/docs/primary/crosswalk.md)
- CD: [docs/cd/CD-07-Information-Trust-Requirements/](https://github.com/JarrySand/governance-framework/tree/main/docs/cd/CD-07-Information-Trust-Requirements/)、[docs/cd/CD-09-Legal-Agreements/](https://github.com/JarrySand/governance-framework/tree/main/docs/cd/CD-09-Legal-Agreements/)
- 付随テンプレ（例）：
  - 越境移転チェックリスト: [docs/cd/CD-09-Legal-Agreements/attachments/CrossBorder_Checklist.md](https://github.com/JarrySand/governance-framework/blob/main/docs/cd/CD-09-Legal-Agreements/attachments/CrossBorder_Checklist.md)
  - 外部送信・SDK標準: [docs/cd/CD-09-Legal-Agreements/attachments/ExternalTransmission_SDK_Standard.md](https://github.com/JarrySand/governance-framework/blob/main/docs/cd/CD-09-Legal-Agreements/attachments/ExternalTransmission_SDK_Standard.md)




