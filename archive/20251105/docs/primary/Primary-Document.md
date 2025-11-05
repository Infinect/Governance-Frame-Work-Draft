---
title: Primary Document (Phase 2 Draft v0.1)
date: 2025-09-16
status: draft
---

## 1 Introduction（序文）
本Primary Document（以下、PD）は、株式会社Infinect（以下、「Infinect」）が主導する職歴証明（Verifiable Credential）エコシステムのガバナンス要件を統一的に定義する規範文書である。PDは全Controlled Document（CD）および関連ポリシーに対してメタレベルの文脈・役割・最低要求事項を提供し、ToIP Governance MetamodelおよびToIP Trust Assurance Framework（TAF）への整合性を担保する。

本節は参考（Informative）であり、ガイダンスや参照資料の提示に限定する。

対象ステークホルダーは以下を含む:
- Issuer（発行者）、Holder（保持者）、Verifier（検証者）
- Conformity Assessment Body（適合性評価機関）、Trust Registry Operator（信頼登録管理者）
- 関連省庁、産業パートナー、研究機関などの参照者

参照資料（参考）:
- docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md
- docs/guideline/ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V10-2021-10-19_reflow.md
- plan/phase1/benchmarks.md
- docs/samples/Yoma/BusinessRequirements_YomaRules_InterimGF_v1_Mar22docx_ocr.md
- pdfdocs/vlei/2023-08-30_vlei-egf-v3.0-primary-document-_v1.1-final (1).pdf

## 2 Terminology and Notation（用語と記法）
- PDおよび全CDにおける正式な用語定義は `docs/CD-01_glossary.md`（Glossary CD）に委譲する。Glossaryに未掲載の用語を使用する場合、Administering Authorityは該当用語をGlossaryに追加するか、外部標準（例: vLEI、SGF、Yoma）からの引用を明示しなければならない（MUST）。
- RFC 2119およびRFC 8174で定義されるBCP 14キーワード（例: MUST, SHALL, SHOULD, MAY）は、全て大文字で表記された場合に限り本書で規範的に解釈される。小文字で記載された場合は説明的な意味合いとみなす。
- 本エコシステム固有の略語、DID、VCタイプ識別子はGlossaryに登録し、PDでは簡潔に参照する（SHOULD）。

- 要件IDスキームは各CDで一貫して用いる（MUST）。接頭辞: RA/TA/GR/BR/TR/ITR/IEA/LA/EG（例: RA-x.y, TA-x.y, ...）。
- 1要件につきBCP 14キーワードは1つに限定する（MUST）。
- 参照表記は、内部は相対パス＋見出し、外部標準は版・日付を併記する（MUST）。
- 用語整合（Glossary反映）はCD-07およびCD-09の確定後、最終段階で一括実施する（SHOULD）。
- 本PDおよび各CDはGeneral＋Issuer/Holder/Verifierのロール別ビューを整備する（SHOULD）。

BCP 14解釈（原文）:
The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in BCP 14 [RFC2119] [RFC8174] when, and only when, they appear in all capitals, as shown here.

追補:
- 本PDは、特段の断りがない限り規範的（normative）である。
- 用語管理はToIP Governance Glossaryを用い（MUST）、必要に応じて本GFのGlossary CDと併用する（SHOULD）。
- 記法・体裁の慣習（例: 見出し階層、強調、注記、用語の初出リンク化）を本PDおよびCD全体で統一する（SHOULD）。

## 3 Localization（翻訳・地域化）
- PDおよびCDの正本（authoritative version）は日本語（言語コード: ja-JP）とし、参照用の英語版（en-US）をAdministering Authorityが提供する（SHOULD）。英語版およびその他の翻訳はInformativeとして扱う。
- 翻訳が必要な場合、Administering Authorityは翻訳責任者・レビュー担当者・承認者を記録し、翻訳版の公開前にGoverning Authorityの承認を得なければならない（MUST）。
- 翻訳版には原本のDID URLまたはコンテンツハッシュを明記し、バージョン間の差分ログを保持する（SHOULD）。
- 法令改正、用語更新、リスク評価の結果など、翻訳更新が必要となる閾値はChange Management（11）で定義するトリガーを用いる。

## 4 Governing Authority（ガバナンス主体）
- 正式名称: 株式会社Infinect（Infinect, Inc.）
- 法的形態: 株式会社（Kabushiki Kaisha）
- 所在地: 〒271-0092 千葉県松戸市松戸1307-1 松戸ビル13F
- 管轄法域: 日本国（Japan）
- 登記情報: 登記番号 [TBD]、法人番号 [TBD]
- 公開連絡先: governance@infinect-inc.jp（仮、公開時に更新）（MUST）
- 公開ウェブサイト: https://infinect-inc.jp/
- 想定DID: did:web:infinect-inc.jp（登録準備中）
- PD用恒久リンク: https://infinect-inc.jp/pd/primary-document（登録予定、DID URLと整合させる）（SHOULD）
- 代表責任者: ガバナンス責任者（Chief Governance Officer または指定役員）

責務:
1. PDおよびCDの最終承認権限を保持し、公開前に電子署名またはDIDベースの認証を提供する（MUST）。
2. 政府・産業団体との対外窓口として法令・規制の変化をモニタリングし、必要な改定をChange Managementにエスカレーションする（SHOULD）。
3. DIDおよびTrust Registryの維持管理を委任し、少なくとも年1回の監査証跡を保持する（MUST）。
4. ガバナンスに関わる利害関係者のコンプライアンスに関する最終裁定を行う（SHOULD）。

5. サービスプロバイダー（委託先/再委託先）の監督責任を保持し、PD-GR-09に基づく要件フローダウン、監査権限、是正措置の履行を確認する（MUST）。

## 5 Administering Authority（運用事務局）
- 名称: 株式会社Infinect ガバナンス事務局
- 主担当部門: Trust Registry & Compliance Operations
- 連絡先: admin@infinect-inc.jp（仮、公開時に更新）（SHOULD）

主な責務:
1. PDおよびCDのドラフト作成、版管理、チケット管理システム（例: Issue Tracker）の運用（MUST）。
2. 変更要求の受付・トリアージ・レビュー調整・ステータス管理（MUST）。
3. KPI/品質指標（例: SLA準拠率、発行者監査完了率、苦情対応日数）のモニタリングおよびレポート（SHOULD）。
4. ステークホルダーへのコミュニケーション（FAQ、公開コメント、ワークショップ等）の実施と記録（SHOULD）。
5. 外部委託（翻訳、法的レビュー等）を行う場合、契約条件と成果物をCD-09（Legal Agreements）に記録し、Governing Authorityへ定期報告する（MUST）。

6. サービスプロバイダー管理を運用し、契約への要件フローダウン、SLA監視、証跡保管、定期評価、終了時のデータ返却/削除の確認を実施する（MUST）。

役割分離:
- Governing Authorityは最終承認とガバナンス監督を担い、Administering Authorityは日々の運用・調整・記録管理を担う（SHOULD）。

## 6 Purpose（目的）
- 日本国内および関連国際市場における職歴・技能証明の信頼性と相互運用性を確保する。
- エコシステム参加者が最低限満たすべきガバナンス、法令、技術、運用要件を統一的に提示する。
- ToIPおよび主要ベンチマーク（vLEI、Sovrin、Yoma等）と整合した参照モデルを提供し、国内導入と連携を促進する。
- VCエコシステムの信頼維持に不可欠なリスク管理・コンプライアンス・保証プロセスの基礎を定義する。

## 7 Scope（適用範囲）
対象:
- VCタイプ: 職歴証明VC（職務経歴、技能認証、在籍証明など）および関連メタデータ
- プロセス: 発行申請、資格確認、発行、保持、提示、検証、失効、更新
- 組織: Infinect、承認済みIssuer、Verifier、Conformity Assessment Body、Trust Registry Operator
- 技術基盤: W3C Verifiable Credentials Data Model 2.0、OID4VCI/VP、DID（did:web/did:key/did:ion等）

除外（Out of Scope）:
- 職務以外の資格・身分証明（例: 学位証明、医療資格）
- 個別プロファイルに特化した技術仕様（例: API詳細、暗号パラメータ）
- 参加者内部の運用手順や人事ポリシー

## 8 Objectives（SMART目標）
| ID | Objective | Metric | Target Date | Owner |
| --- | --- | --- | --- | --- |
| PD-OBJ-01 | PD v1.0を公開し、DID署名済みの恒久リンクで提供する | DID URL登録、署名済みPDF/HTML公開 | 2026-03-31 | Governing Authority |
| PD-OBJ-02 | Glossary CDを含む主要CD（CD-01〜CD-06）のドラフト版を揃える | 各CDドラフト発行、レビュー記録 | 2025-12-31 | Administering Authority |
| PD-OBJ-03 | 承認Issuer向けコンプライアンス監査手順を文書化する | CD-07（Operational Policies）に監査手順追加 | 2026-06-30 | Administering Authority |
| PD-OBJ-04 | VC発行および検証の可用性SLAを定義・測定する | SLA指標定義、四半期レポート発行 | 2026-03-31 | Trust Registry Operator |

注記: 上記の目標は9の原則と整合している（MUST）。

## 9 Principles（基本原則）
1. **合法性と規制準拠**: 日本の個人情報保護法（APPI）および関連法令、ならびに適用される国際規格に従う（MUST）。
2. **透明性と説明責任**: PDおよびCD、主要な意思決定、変更履歴を公開し、関係者からの問い合わせに応答できるようにする（SHOULD）。
3. **最小開示とプライバシー保護**: VCには目的達成に必要な最小限の属性のみを含め、クリプトグラフィックなプライバシー保護を適用する（MUST）。
4. **相互運用性とオープンスタンダード**: W3C、OIDF、ISO等のオープン標準に基づく実装を優先し、ベンダーロックインを回避する（SHOULD）。
5. **継続的改善と保証**: リスク評価、監査、品質指標を継続的に実施し、エコシステムの信頼水準を維持・向上させる（SHOULD）。

## 10 General Requirements（全般要件）
- **PD-GR-01**: 参加組織はAPPI、労働基準法、個人番号法などの関連法令を遵守し、コンプライアンス証跡を保持しなければならない（MUST）。
- **PD-GR-02**: 参加組織はDIDを用いた識別子を登録し、Trust Registryで公開する。DID文書には検証可能なキー、サービスエンドポイント、リカバリ手順を含める（MUST）。
- **PD-GR-03**: 参加組織は最低年1回のガバナンスレビューを受け、結果をGoverning Authorityへ報告する（SHOULD）。
- **PD-GR-04**: VC発行・検証に使用するシステムでは、暗号鍵管理、監査ログ、データレジデンシーをCD-06（Technical Requirements）で定義する水準以上に維持する（MUST）。
- **PD-GR-05**: 重大インシデント（例: VC不正発行、鍵漏えい）は24時間以内にAdministering Authorityへ報告し、72時間以内に影響評価と暫定対策を共有する（MUST）。
- **PD-GR-06**: 利害関係者からの苦情・紛争はCD-04（Governance Requirements）で定義するプロセスに従い処理し、解決状況を追跡する（SHOULD）。

- **PD-GR-07**: 本コミュニティに適用される行動規範（Code of Conduct）を定め、すべての参加者に周知・遵守させる（MUST）。

- **PD-GR-08**: 各CDの要件には想定証拠の様式、評価頻度、責任ロールを明記し、CD-03の定義と整合させなければならない（MUST）。
- **PD-GR-09**: 委託先・再委託先などのサービスプロバイダーに対して、適用可能な要件のフローダウン、SLA、監査権限、是正措置、終了時のデータ返却/削除を契約上で明記し、遵守を監督しなければならない（MUST）。

## 11 Revisions（改訂・変更管理）
変更ワークフロー:
1. **Proposal**: 変更要求（Issue/Change Request）は提出者、目的、影響範囲、優先度、関連CDを明記する（MUST）。
2. **Triage**: Administering Authorityが7営業日以内に優先度とカテゴリを付与し、レビュー体制を決定する（SHOULD）。
3. **Review**: 該当ステークホルダー（GA、AA、Issuer代表等）がレビューを実施し、記録を残す（SHOULD）。
4. **Approval**: Governing Authorityが承認または却下を決定し、承認時は署名またはDIDベースの検証可能な証跡を発行する（MUST）。
5. **Publication**: 変更済み文書を恒久リンクに公開し、バージョン番号・日付・変更概要を更新する（MUST）。
6. **Notification**: 影響を受ける参加者に通知を行い、必要に応じて説明会やFAQを提供する（SHOULD）。

公開レビュー:
- 公開対象のGFに関しては、少なくとも1回の公開レビュー期間を設けることが望ましい（RECOMMENDED）。

変更閾値:
- 規範的要求の追加・削除、主要プロセスの変更、ポリシーの大幅な見直しはメジャーリリース（例: 1.x）とする。
- タイポ修正、一貫性調整など軽微な変更はパッチリリース（例: 0.1.1）とし、月次または必要に応じてまとめて公開する。
- DIDまたは公開エンドポイントの変更は重大変更と見なし、事前に関係者合意を得る（MUST）。

識別方針:
- 本PDおよび各CDの新バージョンは、DID 1.0のバージョニング構文に従うDID URLで識別しなければならない（MUST）。

- 変更履歴（`changelog.md`）は本節の要件に従い維持し、版番号・日付・概要を一貫形式で管理しなければならない（MUST）。

改訂履歴（参考）:
| Version | Date | Author | Summary |
| --- | --- | --- | --- |
| 0.1 | 2025-09-16 | Administering Authority | Phase 2向けドラフト版（新規作成） |

## 12 Extensions（拡張）
- エコシステムに新たなユースケースやロールが追加される場合、本PDの原則および要求事項と整合する拡張CDを策定しなければならない（MUST）。
- 拡張GFが承認を受けるために満たすべき要件（approval requirements）を定義しなければならない（MUST）。
- 拡張GFの承認プロセス（審査体制・手順・判断基準）を定義しなければならない（MUST）。
- 承認済み拡張GFの登録・有効化・無効化の手順を定義しなければならない（MUST）。
- 拡張GFの有効化/無効化時の通知方法（対象・媒体・タイミング）を定義し、信頼コミュニティへ通知しなければならない（MUST）。
- 拡張CDは対象範囲、追加要件、既存CDへの影響分析、リリース計画を含める（SHOULD）。
- 外部標準（例: ISO 18013-5、Kantara IAF）を取り込む場合、参照部分を明確にし、相違点を比較表で記録する（SHOULD）。
- 拡張CDの承認および公開は11の変更ワークフローに従う（MUST）。

## 13 Schedule of Controlled Documents（Controlled Documents一覧）
| ID | タイトル | 現行（保管場所） | DID URL | 管理責任 | 更新頻度 | ステータス |
| --- | --- | --- | --- | --- | --- | --- |
| CD-01 | Glossary | docs/CD-01_glossary.md | [TBD] | Administering Authority | 四半期ごと | Draft |
| CD-02 | Risk Assessment & Mitigation | docs/cd/CD-02-Risk-Assessment-and-Mitigation/CD-02-Risk-Assessment-and-Mitigation.md | [TBD] | Risk Management Lead | 半期ごと | Draft |
| CD-03 | Trust Assurance and Certification | docs/cd/CD-03-Trust-Assurance-and-Certification/CD-03-Trust-Assurance-and-Certification.md | [TBD] | Conformity Assessment Body | 年次 | Draft |
| CD-04 | Governance Requirements | docs/cd/CD-04-Governance-Requirements/CD-04-Governance-Requirements.md | [TBD] | Governing Authority | 半期ごと | Draft |
| CD-05 | Business Requirements | docs/cd/CD-05-Business-Requirements/CD-05-Business-Requirements.md | [TBD] | Administering Authority | 半期ごと | Draft |
| CD-06 | Technical Requirements | docs/cd/CD-06-Technical-Requirements/CD-06-Technical-Requirements.md | [TBD] | Technical Architecture Lead | 四半期ごと | Draft |
| CD-07 | Information Trust Requirements | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md | [TBD] | Security & Privacy Lead | 半期ごと | Draft |
| CD-08 | Inclusion, Equitability, and Accessibility Requirements | docs/cd/CD-08-Inclusion-Equitability-and-Accessibility/CD-08-Inclusion-Equitability-and-Accessibility.md | [TBD] | Administering Authority | 年次 | Draft |
| CD-09 | Legal Agreements | docs/cd/CD-09-Legal-Agreements/CD-09-Legal-Agreements.md | [TBD] | Legal Counsel | 年次 | Draft |
| CD-10 | Extension Guide | docs/cd/CD-10-Extension-Guide/CD-10-Extension-Guide.md | [TBD] | Administering Authority | 年次 | Draft |

備考: DID URL欄はPD v1.0公開時に一括で登録し、各CDの恒久リンクをGoverning Authorityが管理する。詳細目録・拡張方針は `docs/primary/controlled-documents.md` を参照。

各CDの目的・範囲（概要）:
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
