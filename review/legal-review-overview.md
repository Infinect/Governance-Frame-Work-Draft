---
title: 弁護士向け 概要説明資料（Phase 4 レビュー用 One-Pager）
date: 2025-09-23
status: draft
---

## 1. 目的と今回のゴール（Executive Summary）
- 本資料は、職歴証明VCエコシステムのガバナンス文書（PD/CD）全体像と、Phase 4 で法務レビューいただきたい要点を1ドキュメントで提示するためのものです。
- 今回のレビュー対象は主に `CD-07 Information Trust Requirements` と `CD-09 Legal Agreements`。以下の観点でご確認をお願いします。
  - a. 一般要件（他ガイドライン等から抽出）の過不足
  - b. 日本法準拠のための特殊要件の明確化
  - c. DID/VC 実装により容易に満たせる特殊要件／追加手続が必要な特殊要件の識別（例：VCによりサービスプロバイダーが個人情報を扱わなくなることで緩和される点など。）
- レビューの成果は、該当CD本文・`references.md`・`changelog.md` に反映し、[docs/primary/crosswalk.md](https://github.com/JarrySand/governance-framework/blob/main/docs/primary/crosswalk.md) の Fit/Gap に同期します。

## 2. エコシステムの範囲と関係者
- 想定関係者と役割（主体とサービス提供者を区分）
  - 用語の定義は本レビュー用簡易グロッサリーを参照: `review/stakeholder-glossary.md`
  - 主体（Principals）
    - Issuer（発行者）: 事業者。職歴情報の真正性担保。
    - Holder（保有者）: 個人。自己の職歴VCを保持し、提示の管理を行う。
    - Verifier（検証者）: 採用企業等。提示VCの検証を行う。
    - Governance Authority（運営主体）: 本GFの策定・変更・監督。初期段階では Infinect が暫定的に担う。中長期的には分権化を前提。
  - サービスプロバイダー（Service Providers／委託先）:
    - 現段階では Infinect が一括提供（暫定）。将来的な複数プロバイダー参入を前提に GF を設計。
        - 例：学歴VC発行プラットフォーム、資格VC発行プラットフォーム、Wallet SDKベンダー、Verification as a Service、Trust Registry/Status Listホスティング 等。
    - 発行プラットフォーム運営者（Issuance Service Provider）: Issuerの委託先。発行ワークフロー/鍵管理/スキーマ/失効・ステータス配信の実装を提供。
    - ウォレットプロバイダー（Wallet Provider）: Holderの委託先。保管/UI/同意・選択的開示/外部送信UI等を提供。
    - 検証プラットフォーム運営者（Verification Service Provider）: Verifierの委託先。検証/ステータス確認/監査証跡/ルールエンジン等を提供。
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
  - PD: [docs/primary/Primary-Document.md](https://github.com/JarrySand/governance-framework/blob/main/docs/primary/Primary-Document.md)（§9/§10/§11/§13）


## 5. 対象CDと全体における位置づけ
- 対象CD
  - CD-07（Information Trust Requirements）: 情報の信頼確保に関する一般要件（セキュリティ/プライバシー/監査）を、発行・提示・検証プロセスに沿って規定。
  - CD-09（Legal Agreements）: エコシステムにおける契約・規約の骨子および法的要件（責任、準拠法/管轄、監査権限、紛争対応など）を整理。
- 対象CDの位置づけ
  - 図（法務観点でのControlled Documentの位置づけ）
  
  ![Controlled Documents relationship (legal view)](../images/CDs-relationship.png)
  - 図で示す通り、国内法への直接的な準拠が必要なCD-07,09の作成及びレビューをお願いしたく存じます。他のCDについては、Cd-07,09に規定される形で今後精査していく予定です。
- 備考: 各CDの目的・範囲（概要）:
    - CD-01 Glossary: 用語の定義・統一、ToIP Core/Governance/GF固有用語の統合管理。
    - CD-02 Risk Assessment & Mitigation: リスク識別・分析・対応策、更新サイクルと責任。
    - CD-03 Trust Assurance and Certification: 保障/認証枠組、保証レベル、証拠、（該当時）認証/トラストマーク。
    - CD-04 Governance Requirements: ガバナンス文書群（定款/規程/ルール）、意思決定機関、苦情/紛争処理。
    - CD-05 Business Requirements: 業務要件・価値交換・持続可能性・インセンティブ設計の方針。
    - CD-06 Technical Requirements: 技術的相互運用要件（DID、エンドポイント、スキーマ、テスト等）。
    - CD-07 Information Trust Requirements: 情報セキュリティ、可用性、完全性、機密性、プライバシー要件。
    - CD-08 Inclusion, Equitability, and Accessibility Requirements: 包摂性・公平性・アクセシビリティ要件。
    - CD-09 Legal Agreements: 法的合意文書の構成、適用対象、執行・制裁、IP/機密/競争法配慮。
    - CD-10 Extension Guide: 学歴VC・資格VCなど拡張GF/CDの作成・承認手順。


## 6. 今回レビューの観点（a/b/c）
- 現状、以下の通り既存のガイドラインをもとにCD-07,09の枠組みを作成しています。
     - [docs/cd/CD-07-Information-Trust-Requirements/](https://github.com/JarrySand/governance-framework/tree/main/docs/cd/CD-07-Information-Trust-Requirements/)
     - [docs/cd/CD-09-Legal-Agreements/](https://github.com/JarrySand/governance-framework/tree/main/docs/cd/CD-09-Legal-Agreements/)
     - 注：全体の枠組みを調整するために仮作成したものであり、必要に応じて抜本的な変更をお願いいたします。
     - 仮作成のものは以下の構成で作成しています。
        - a. 一般要件
            - ToIP各種ガイドラインから抽出した規範文（MUST/SHOULD/SHALL等）
        - b. 日本法準拠の特殊要件
            - 構成例示のため仮入れ。APPI/越境移転、電気通信の秘密・外部送信規律、番号法、電子署名・契約法理、苦情/紛争処理のSLA/上訴等。
        - c. DID/VC（別資料で解説する弊社の技術的要素）による充足容易／追加対応が必要な要件
            - 構成例示のため仮入れ。例：発行者検証・失効/ステータス確認は実装で担保可能（DID-OK）。本人同意の適法性表示、外部送信のUI/記録は運用・契約対応が必要（DID-GAP）。
- a,b,cそれぞれに関して法務観点での作成と追記をお願いいたします。
- 現状の仮作成物は既存のフレームワークをもとに作成していますが、[ToIPガイドライン](https://trustoverip.org/wp-content/uploads/ToIP-Governance-Metamodel-Specification-Companion-Guide-V1.0-2022-12-21.pdf)を満たす内容であれば形式に制限はありません。

 ## 7. 参照資料（URL）
  - PD/交差表：
    - [docs/primary/Primary-Document.md](https://github.com/JarrySand/governance-framework/blob/main/docs/primary/Primary-Document.md)
    - [docs/primary/crosswalk.md](https://github.com/JarrySand/governance-framework/blob/main/docs/primary/crosswalk.md)
  - CD ディレクトリ：
    - [docs/cd/CD-02-Risk-Assessment-and-Mitigation/](https://github.com/JarrySand/governance-framework/tree/main/docs/cd/CD-02-Risk-Assessment-and-Mitigation/)
    - [docs/cd/CD-03-Trust-Assurance-and-Certification/](https://github.com/JarrySand/governance-framework/tree/main/docs/cd/CD-03-Trust-Assurance-and-Certification/)
    - [docs/cd/CD-04-Governance-Requirements/](https://github.com/JarrySand/governance-framework/tree/main/docs/cd/CD-04-Governance-Requirements/)
    - [docs/cd/CD-05-Business-Requirements/](https://github.com/JarrySand/governance-framework/tree/main/docs/cd/CD-05-Business-Requirements/)
    - [docs/cd/CD-06-Technical-Requirements/](https://github.com/JarrySand/governance-framework/tree/main/docs/cd/CD-06-Technical-Requirements/)
    - [docs/cd/CD-07-Information-Trust-Requirements/](https://github.com/JarrySand/governance-framework/tree/main/docs/cd/CD-07-Information-Trust-Requirements/)
    - [docs/cd/CD-08-Inclusion-Equitability-and-Accessibility/](https://github.com/JarrySand/governance-framework/tree/main/docs/cd/CD-08-Inclusion-Equitability-and-Accessibility/)
    - [docs/cd/CD-09-Legal-Agreements/](https://github.com/JarrySand/governance-framework/tree/main/docs/cd/CD-09-Legal-Agreements/)
    - [docs/cd/CD-10-Extension-Guide/](https://github.com/JarrySand/governance-framework/tree/main/docs/cd/CD-10-Extension-Guide/)




