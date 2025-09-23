---
title: CD-06 Technical Requirements
date: 2025-09-20
status: draft
---


# 1. 目的（Purpose）
本ドキュメントは、職歴証明VCエコシステムの技術基盤（DID/VC、鍵管理、失効/ステータス、相互運用、可用性・性能、監査可能性、プライバシー）に関する規範要件を定義する。

# 2. 適用範囲（Scope）
- 対象：発行者/検証者サーバAPI、保持者ウォレット、相互運用プロトコル、識別子/鍵、失効・ステータス、ロギング/監査。
- 範囲外：ビジネス・ガバナンス上の意思決定（CD-04/05参照）、法的合意（CD-09参照）。

# 3. 用語・定義 + RFC 2119
- 用語の正本は `docs/CD-01_glossary.md`。必要に応じ英語原語を併記。
- 規範用語は RFC 2119/8174 に従う（MUST/SHOULD/MAY 等）。
- 本文で用いられる RFC 2119 のキーワードは、BCP 14（[RFC2119] [RFC8174]）に従い、かつ大文字で現れる場合に限り規範的に解釈されるものとする（出典: `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md` §5.4）。
- 本CDの各規範文は人が読める一意の識別子を付し（本書では [TR-x.y] 形式）、可能であれば将来 DID URL により機械可読な参照を付与する（出典: 同 §5）。
- 規範文は原則として1つの RFC 2119 キーワードのみを用いる（出典: 同 §5.2）。

# 4. 役割と責任（Roles and Responsibilities）
- ガバナンス機関：本CDの維持、適合性評価基準（CD-03連携）の承認。
- 発行者：本CDに従いVC発行・鍵管理・失効管理を実装/運用。
- 検証者：本CDに従い検証/失効確認/ログ保全を実装/運用。
- 保持者：ウォレットにおける鍵の安全管理、提示時の同意UX。
- 監査/認定主体：適合証拠の収集/評価（CD-03連携）。

# 5. 技術アーキテクチャ（Architecture）
- 参照モデル：Issuer — Holder — Verifier。主要データフローは発行、保管、提示、検証。
- 識別子：発行者は `did:prism` を使用し、検証者は解決して署名検証を行う。接続確立はモバイルで `did:peer` を許容（MAY）。
- プロトコル：DIDComm v2 を用いたOOB/IssueCredential/RequestPresentation ワークフロー（MUST）。
- フォーマット：VCは主として JWT VC（JWS）を採用（MUST）。
- 失効/ステータス：現行は検証者サーバでの失効確認（MUST）。W3C Status List 等への移行方針を定義（SHOULD）。

# 6. 要件（Requirements）
## 6.1 識別子と鍵管理（DID/Keys）
- [TR-1.1] [MUST] `did:prism` の DID Document を解決可能に維持する。
- [TR-1.2] [MUST] 鍵ローテーションおよび漏えい対応を定義し、保持者鍵はデバイス管理とする。
- [TR-1.3] [SHOULD] 発行者署名鍵は KMS/HSM で保護し最小権限を適用する。

## 6.2 クレデンシャルと検証（VC/VPR/Status/Revocation）
- [TR-2.1] [MUST] VC 発行/保管/提示に JWT VC（JWS）をサポートする。
- [TR-2.2] [SHOULD] 適用可能な場合は AnonCreds 提示をサポートする。
- [TR-2.3] [MAY] SD-JWT VC による選択的開示をサポートする（発行側 SD-JWT は TBD）。
- [TR-2.4] [SHOULD] 受容アルゴリズム（例：EdDSA/ES256）と雇用用途の標準クレーム集合を定義する。
- [TR-2.5] [MUST] JWT VC の失効確認を検証者サーバで実施する。
- [TR-2.6] [SHOULD] クロスエコシステム相互運用のため W3C Status List（または同等）への移行パスを定義する。
- [TR-2.7] [SHOULD] キャッシュ鮮度や否定/肯定応答の仕様を定義する。

## 6.3 レジストリ/トラストレジストリ（任意）
- [TR-3.1] [MAY] 発行者/スキーマ/ポリシーの登録を行うトラストレジストリを用意する。

## 6.4 API/プロトコル（互換性、バージョニング）
- [TR-4.1] [MUST] Issuer–Holder–Verifier 間で DIDComm v2 を使用（OOB, IssueCredential, RequestPresentation）。
- [TR-4.2] [MUST] 検証者は発行者 `did:prism` を解決し署名検証を行う。
- [TR-4.3] [MAY] モバイル接続確立に `did:peer` を使用する。
- 注記（ベンチマーク差分）：vLEI は KERI/ACDC/SAID を必須とする一方、現行は DIDComm + JWT VC。整合は段階的に検討。

## 6.5 セキュリティ/可用性/性能（SLO/SLA）
- [TR-5.1] [MUST] 通信は TLS 1.2+、保管時は適用可能な暗号化を用いる。
- [TR-5.2] [MUST] JWS 署名、aud/iss/nbf/exp 検証、リプレイ防止を行う。
- [TR-5.3] [SHOULD] エンドポイントのハードニング（レート制限、CSRF/クリックジャッキング対策、入力検証、SSRF 防御）。
- [TR-5.4] [SHOULD] 発行者/検証者 API の SLO（稼働率、P95 遅延、スループット）を定義。
- [TR-5.5] [SHOULD] リトライ/バックオフ、冪等性キー、メッセージTTL、縮退運転を規定。
- [TR-5.6] [MUST] チャレンジ/レスポンス検証では暗号学的ノンスを用い、応答は完全署名され、検証者はノンス一致と署名者鍵の整合を検証する（ベンチマーク: vLEI 6.10）。

## 6.6 ロギング/監視/アラート（Evidence）
- [TR-6.1] [MUST] 発行/提示/検証イベントを目的制限に整合する最小限PIIで記録。
- [TR-6.2] [SHOULD] 重要監査ログに改ざん検知（ハッシュ連鎖/署名等）を追加。
- [TR-6.3] [SHOULD] 保持期間と時刻同期（NTP）要件を定義。

## 6.7 UX & Onboarding（任意）
- [TR-7.1] [MUST] OOB 招待/要求の QR オンボーディングをサポート。
- [TR-7.2] [MAY] Deep Link を許容する場合は OS の関連ドメイン/アプリリンク検証を文書化。
- [TR-7.3] [SHOULD] ユーザー同意プロンプトと属性最小化 UX を提供。
- [TR-7.4] [MUST] UI は W3C のアクセシビリティ標準（WCAG）に適合する（ベンチマーク: Yoma 4.4）。
- [TR-7.5] [SHOULD] 包摂的・人間中心設計を適用し、低テク/非デジタルチャネルの配慮を行う（ベンチマーク: Yoma 4.1）。

## 6.8 Privacy by Design（任意）
- [TR-8.1] [MUST] データ最小化と目的制限を徹底。
- [TR-8.2] [SHOULD] 重大変更/新規データ/越境移転等のDPIAトリガを維持。
- [TR-8.3] [SHOULD] エフェメラル識別子等で相関可能性を低減。
 - [TR-8.4] [MUST] データポータビリティを提供し、保持者が自身のデータを選択先へ移転可能とする（ベンチマーク: Yoma 3）。

# 7. 相互運用性と適合性試験（Interoperability & Conformance）
- [TR-9.1] [MUST] 実装プロファイル（プロトコル/暗号スイート/DIDメソッド/フォーマット）を公開。
- [TR-9.2] [SHOULD] 適合基準と自動化された相互運用テストスイートを定義し合否基準を設定。
- [TR-9.3] [SHOULD] 外部ウォレット/発行者/検証者との相互運用演習を定期実施。
- [TR-9.4] [MUST] ある実装が特定のオプション（MAY 要件）を実装しない場合でも、そのオプションを実装する他実装と相互運用できるよう備える（出典: `docs/guideline/ToIP-Trust-Criteria-Matrix-Companion-Guide-V10-2021-10-19_reflow.md` §1; `docs/guideline/ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V10-2021-10-19_reflow.md` §4）。
- [TR-9.5] [MUST] 逆に、特定のオプションを実装する実装は、それを実装しない実装とも相互運用できるよう備える（同出典）。
- [TR-9.6] [SHOULD] ソースコードの独立監査（セキュリティ/品質）を実施し、結果を公開可能な範囲で開示する（ベンチマーク: Yoma 10.1）。

相互参照（Cross-References）:
- PD 6.9（原則）: 相互運用性、プライバシー/最小開示の原則と整合。
- PD 6.10（一般要件）: 鍵管理、監査ログ、SLA/可用性等の最低基準に準拠。
- PD 6.11（変更管理）: `changelog.md` の維持、実装プロファイルの版管理（DID URL）。
- CD-03（TAF）: 適合証拠、試験方法、基準の定義。
- CD-07（Information Trust）: 監査ログ、可用性、プライバシー/データ保護要件。

# 8. 監査・適合性評価
- 監査証跡、ログ保全、証拠収集の観点を CD-03（TAF）と整合させる。

# 9. レビュー/変更管理
- PD 6.11 に準拠して `changelog.md` で管理する。

# 10. 参考・出典（References）
- 本CDの詳細な出典・相対パスは `docs/cd/CD-06-Technical-Requirements/references.md` を参照。

# 付録（任意）

