---
title: ベンチマーク対象一覧（ToIP準拠GF）
date: 2025-09-09
---

## 目的
フェーズ1成果物として、ToIP Governance Metamodel準拠の代表的既存GFを精査し、職歴証明VC（日本法対応）に最も有用なベンチマーク対象を優先度付きで整理する。

## 選定基準（要約）
- ToIPメタモデル準拠と公開性
- 実運用・監査・法務の成熟度
- 職歴・雇用・役職VCへの適用可能性
- 日本法（APPI等）検討へ示唆が得られること

## 優先度A（中核ベンチマーク）
- GLEIF vLEI Ecosystem Governance Framework（vLEI EGF）
  - 用途/範囲: 組織IDと役職VCのグローバル基盤。ToIP準拠・実運用。
  - 注目点: Primary + 多数のControlled Docs（Governance/Business/Trust Assurance/Risk/Technical/各Credential GF/Legal）。
  - 主要リンク: https://www.gleif.org/en/organizational-identity/introducing-the-verifiable-lei-vlei/introducing-the-vlei-ecosystem-governance-framework
  - 適用観点: 役職証明の発行・失効・監査、資格連鎖モデル、TAF/リスク管理の構造。
  - サブ・ベンチマーク（主要Controlled Docs）
    - Governance Requirements / Business Requirements（v1.0 以降）
    - Trust Assurance Framework（コンフォーマンス評価、監査）
    - Risk Assessment（リスク同定と緩和方針）
    - Technical Requirements Part 1: KERI Infrastructure
    - Technical Requirements Part 2: vLEI Credentials
    - Technical Requirements Part 3: Credential Schema Registry
    - Credential Governance Frameworks：
      - GLEIF Identifier Governance Framework（ルート識別子）
      - Qualified vLEI Issuer（QVI）Credential Governance Framework
      - Legal Entity vLEI Credential Framework
      - QVI Authorization Credential Framework
      - Official Organizational Role vLEI Credential Framework
      - Engagement Context Role vLEI Credential Framework
    - Legal: Issuer Qualification Agreement（付属書: NDA/Qualification Manual/Checklist/SLA等）

- Sovrin Governance Framework（SGF）
  - 用途/範囲: グローバルSSIネットワークのGF。公開性と成熟度が高い。
  - 注目点: Master + Glossary + Trust Assurance + Legal + Operational Policies の体系。
  - 主要リンク: https://sovrin.org/library/sovrin-governance-framework/
  - 適用観点: 参加規約、TAF、トラストマーク/ロゴ使用、運用ポリシー群。
  - サブ・ベンチマーク（主要Controlled Docs）
    - Sovrin Glossary（用語集）
    - Trust Assurance Framework（適合評価・監査）
    - Legal Agreements：Steward Agreement／Transaction Author Agreement／Transaction Endorser Agreement／DPA 等
    - Operational Policies：Governing Body Policies／Ledger Access Policies／Steward Business/Technical Policies／Transaction Endorser Policies／Economic Policies／Trust Mark Policy

- Yoma Rules!（Interim EGF）
  - 用途/範囲: 学習/就業機会のコミュニティ型エコシステム。参加者中心設計。
  - 注目点: PrimaryとControlled Docsの公開的管理、権利・責任、拡張/分権ガイド。
  - 主要リンク: https://www.researchgate.net/publication/370060044_Yoma_Rules_Principal_Document_The_Interim_Governance_Framework_for_the_Yoma_Community
  - 適用観点: 参加者権利・責任、評議会/委員会設計、包摂性・拡張メカニズム。
  - サブ・ベンチマーク（主要Controlled Docs）
    - Glossary（用語集）
    - Risk Assessment（リスク同定・更新トリガ）
    - Governance Requirements（意思決定・機関設計）
    - Legal Agreements（コミュニティ同意・プライバシー保護義務）
    - Governing Party Policies（利害相反・透明性）
    - Youth Council Charter（評議会憲章）
    - Business Requirements／Technical Requirements／Information Trust Requirements

## 優先度B（ドメイン参考）
- Lumedic Exchange Trust Framework（ヘルスケア）
  - 用途/範囲: 医療データの患者主導VC交換。コンソーシアム型ガバナンス。
  - 主要リンク: https://www.cambiahealth.com/news-and-stories/news-releases/lumedic-exchange-advance-digital-identity-standards-give-patients
  - 適用観点: 共同運営・参加契約、プライバシー/同意、相互運用の共通ルール設計。
  - サブ・ベンチマーク（観点）
    - 参加資格・加入/脱退ルール（コンソーシアム合意）
    - HIPAA等に準拠した同意・プライバシーポリシー設計
    - 共通スキーマ/ルールの定義と公開方針

## 優先度C（補助参考）
- Good Health Pass Ecosystem Governance（Blueprint）
  - 用途/範囲: 健康パスの相互運用指針（大規模連携の設計雛形）。
  - 主要リンク: https://www.id2020.org/assets/pdf/GHP_Interoperability_Blueprint-v1.0.0.pdf
  - 適用観点: 相互運用/トラストレジストリ/UX/プライバシー総覧の構成法。
  - サブ・ベンチマーク（主要ドキュメント）
    - GHP Glossary（Controlled Doc）
    - Guardianship Addendum（依存/未成年対応の補遺）

- Cardea（機械可読ガバナンス実装例）
  - 用途/範囲: 政策をJSON等で配布する「ガバナンスの機械可読化」実践。
  - 主要リンク: https://cardea.app/attachments/Cardea-White-Paper-V1.0.pdf
  - 適用観点: 信頼レジストリ/ポリシー署名配布、ルール更新の即時伝播設計。
  - サブ・ベンチマーク（観点）
    - 機械可読ポリシーの署名・配布・検証（DID/VC連携）
    - Verifier/Wallet/Issuer間でのルール同期プロセス

## 次アクション（抽出項目）
- Primary Documentの章立て雛形と改変指針
- Controlled Documentsの目次テンプレート（Glossary/TAF/Risk/Technical/Legal 等）
- ロール/権限/責任の定義と入退会・資格喪失プロセス
- 監査/保証レベル（TAレベル）と適合評価フロー
- リスクカテゴリと緩和策マッピング
- 日本法向け法務条項スコープ（APPI/電子署名/労働契約/責任制限）

## その他参考フレームワーク（ToIP非準拠）
- UK Digital Identity and Attributes Trust Framework（DIATF）
  - 用途/範囲: 公的TF。Right to Work/Right to Rentに適用、IDSP認定基盤。
  - 主要リンク: https://www.gov.uk/guidance/digital-identity-and-attributes-trust-framework
  - 適用観点: 雇用時KYC/本人確認、監査・認定、属性検証の手順設計。

- DIACC Pan-Canadian Trust Framework（PCTF）
  - 用途/範囲: モジュール型TF（Verified Person/Org、Notice & Consent、Credential Lifecycle等）。
  - 主要リンク: https://diacc.ca/trust-framework/
  - 適用観点: 同意管理、発行/提示/失効のライフサイクル、組織VCの統治。

- Australia Trusted Digital Identity Framework（TDIF）
  - 用途/範囲: 認定/適合性評価が詳細な国家TF。
  - 主要リンク: https://www.digitalidentity.gov.au/
  - 適用観点: 認定プログラム、プライバシー影響評価、運用監査チェックリスト。

- New Zealand Digital Identity Services Trust Framework Act（DISTF）
  - 用途/範囲: 法制化されたTFと認定制度の基盤。
  - 主要リンク: https://www.legislation.govt.nz/act/public/2024/0011/
  - 適用観点: 法定TFの設計例、ルール制定・執行の法的根拠の整理。

- EU EUDI Wallet Architecture & Reference Framework（eIDAS 2.0）
  - 用途/範囲: ウォレットのガバナンス/適合・試験の参照枠。
  - 主要リンク: https://digital-strategy.ec.europa.eu/en/library/eu-digital-identity-wallet-architecture-and-reference-framework
  - 適用観点: ウォレット相互運用、検証ルール配布、適合試験の仕組み。

- ESSIF/EBSI Governance（EU）
  - 用途/範囲: 公共サービス向けSSIのガバナンス/トラストリスト/発行者登録。
  - 主要リンク: https://ec.europa.eu/digital-building-blocks/wikis/display/EBSI/Home
  - 適用観点: トラストリスト/発行者レジストリ運用、相互信頼の確立方法。

- Kantara Identity Assurance Framework（IAF）
  - 用途/範囲: 独立系のアシュアランス枠組み（評価/認定メソドロジ）。
  - 主要リンク: https://kantarainitiative.org/download/kantara-iaf/
  - 適用観点: 監査・保証レベル設定、第三者評価プロセスの雛形。

- NIST SP 800-63-3（IAL/AAL/FAL）
  - 用途/範囲: デジタルIDアシュアランスの事実上標準。
  - 主要リンク: https://pages.nist.gov/800-63-3/
  - 適用観点: IAL/AAL/FALの対応付け、本人確認強度と連携保証の整合。

- Velocity Network Foundation（Workforce Credentials）
  - 用途/範囲: 雇用・人材領域のVCネットワークのガバナンス/参加ルール。
  - 主要リンク: https://www.velocitynetwork.foundation/
  - 適用観点: 職歴/スキルVCの相互運用、雇用者・発行者の参加要件。

- IDunion（EU/Germany SSI Consortium）
  - 用途/範囲: 分散型IDエコシステムのガバナンス/ロール/トラストレジストリ。
  - 主要リンク: https://idunion.org/en/documents/
  - 適用観点: 役割定義、合意形成、分散型トラストレジストリ運用。

- BC Digital Trust（Government of British Columbia）
  - 用途/範囲: 政府主導のVCトラストモデル（個人/組織）。
  - 主要リンク: https://digital.gov.bc.ca/digital-trust/
  - 適用観点: 公共部門での発行者運用、組織IDと役職VCの設計示唆。


