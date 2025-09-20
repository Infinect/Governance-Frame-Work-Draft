---
title: CD-10 Extension Guide
date: 2025-09-20
status: draft
---


# Using this Template（テンプレの使い方）
本テンプレは ToIP ガイドラインに準拠し、あらゆる CD に一般化して利用できるよう設計している。以下は「任意/該当時のみ」のセクションを含む（必要に応じて削除可）。
- 角括弧 <こうしたフィールド> は記入・置換する
- 「（任意）」表記のセクションは対象CDに応じて採用する

# Document Information（任意）
- バージョン: <0.1>
- 連絡先（Contact）: <email@example.org>
- 作成者（Author）: <name>
- 貢献者（Contributors）: <name(s)>

# 1. 目的（Purpose）
この文書は ToIP メタモデルに準拠した Controlled Document（CD）の共通テンプレートである。各 CD（例：CD-02/03/04/05/06/07/08/09）の目次雛形作成および本文整備の基盤として用いる。

# 2. 適用範囲（Scope）
本テンプレートは当該エコシステムにおける CD 全般へ適用される。個別 CD で追加・削除が必要なセクションは、整合性を維持しつつ調整すること。

## 2.1 統治ロール（Governed Roles）（任意）
当該 CD により統治されるロールを列挙する。

## 2.2 その他の利害関係者（Other Relying Parties）（任意）
トランジティブ・トラスト等、関連する利害関係者を列挙する。

## 2.3 統治プロセス（Governed Processes）（任意）
当該 CD の対象となる主要プロセスを列挙する。

## 2.4 アーティファクト（Artifacts）（任意）
関連するクレデンシャル型、レジストリ、レポジトリ等を列挙する。

# 3. 用語・定義（Terms and Definitions）
- 用語の正は `docs/CD-01_glossary.md` とし、初出時に英語原語を括弧併記する（例：適合性評価（Conformity Assessment））。
- 外部規格に由来する用語は出典を明記する（例：ToIP、vLEI、Sovrin、法令等）。

## 3.1 RFC 2119（任意／適用時に記載）
本ドキュメントにおけるキーワード「MUST」「MUST NOT」「REQUIRED」「SHALL」「SHALL NOT」「SHOULD」「SHOULD NOT」「RECOMMENDED」「MAY」「OPTIONAL」は RFC 2119 に従って解釈される。

# 4. 役割と責任（Roles and Responsibilities）
この CD に関与する主要ロールと責任を定義する。ロール名称は ToIP Metamodel の概念と整合させる。
- 例：ガバナンス機関（Governing Authority）
- 例：発行者（Issuer）
- 例：検証者（Verifier）
- 例：保持者（Holder）
- 例：監査機関（Conformity Assessment Body）

# 5. 要件（Requirements）
当該 CD が規定する要求事項を列挙する。優先度/拘束力ごとに区分する。
## 5.1 必須要件（Mandatory Requirements）
- [REQ-001] ...
- [REQ-002] ...
## 5.2 推奨要件（Recommended Requirements）
- [REC-001] ...
## 5.3 適合証拠の例（Evidence Examples）
- 例：運用記録、署名付きポリシー、システムログ、第三者報告書 等

# 6. レベル・オブ・アシュアランス（Level of Assurance）（任意）
LOA を採用する場合、適用レベルと権威ある参照元を記載する。
## 6.1 権威ある参照（Authoritative Source）（任意）
ISO 29115、NIST 800-63-3、DIACC、eIDAS 等の参照元と適用方法を記述する。

# 7. トラスト・クリテリア（Trust Criteria）（任意）
ガバナンスの MUST（Mandates）から導出される評価可能な基準の体系を記載する。
## 7.1 ガバナンス要件クリテリア（Governance Requirement Criteria）（任意）
## 7.2 司法管轄クリテリア（Jurisdictional Criteria）（任意）
## 7.3 産業クリテリア（Industry Criteria）（任意）
## 7.4 一般的情報信頼クリテリア（GAITC）（任意）

# 8. 監査・適合性評価（Conformity Assessment）
適合性評価の対象、評価方法、頻度、責任者、エビデンス要求を記載する。必要に応じて ToIP TAF/Assurance Levels とブリッジする。

# 9. トラスト・アシュアランス・プロセス（Trust Assurance Processes）（任意）
スキームの選択とプロセスを必要に応じて定義する。
## 9.1 スキーム（Scheme）
契約/合意、誓約、自己宣言、監査人アテステーション、認証、トラストマーク等
## 9.2 監督ガバナンス（Oversight Governance）
## 9.3 統治される当事者のプロセス（Governed Party Processes）
## 9.4 監査人プロセス（Auditor Processes）
## 9.5 認定機関プロセス（Audit Accreditor Processes）
## 9.6 認証機関プロセス（Certification Body Processes）
## 9.7 トラストマークのプロセス（Trust Mark Processes）

# 10. リスクと統制（Risks and Controls）
適用範囲に関わる主要リスク、影響、緩和策/統制をマッピングする。
- リスク識別子、リスクの説明、影響度/発生可能性、対応統制（要件との対応表が望ましい）

# 11. レビュー/変更管理（Review and Change Management）
版管理、改定トリガー、レビュー責任を定める。以下は例。

| バージョン | 日付       | 作成/改定者 | 変更概要 |
|------------|------------|-------------|----------|
| 0.1        | 2025-09-16 | TBD         | 初版（テンプレート適用） |

# 12. 参考・出典（References）
- ToIP Governance Metamodel（Companion Guide 含む）: `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md`
- ToIP TAF/TCM 関連: `docs/guideline/ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V10-2021-10-19_reflow.md`
- vLEI EGF 関連（一次参照がある場合）: `docs/samples/vlei/`
- 補完参照：`docs/samples/sovrin/`, `docs/samples/Yoma/`

# 13. 付録（Appendices）（任意）
必要に応じて、テンプレート表、対応表、詳細手順などを付録として配置する。



