---
title: CD-03 Trust Assurance and Certification
date: 2025-09-20
status: draft
---


# Using this Template（任意）
本テンプレは CD-03（Trust Assurance and Certification）の目次雛形。必要に応じて ToIP TAC テンプレに合わせて調整。

# Document Information（任意）
- バージョン: <0.1>
- 連絡先: <email@example.org>
- 作成者/貢献者: <name(s)>

# 1. 目的（Purpose）
ガバナンスの Mandates（MUST）に対する説明責任を担保し、設計/運用有効性を評価するスキームを示す。

# 2. 適用範囲（Scope）
ガバナンスロール、プロセス、アーティファクト、利害関係者を定義。
## 2.1 統治ロール（Governed Roles）
本CDの適用対象ロール（例示）：
- ガバナンス機関（Governance Authority / Scheme Owner）
- 被評価主体（Assessed Party：発行者、検証者、技術提供者、運営事務局 等）
- 監査人（Independent Auditor / Assessor）
- 認証機関（Certification Body, CB）
- 認定機関（Accreditation Body, AB）（該当時）
- トラストマーク管理者（Trust Mark Operator）（該当時）
## 2.2 その他の利害関係者（Relying Parties）
- 検証者の顧客・利用者、行政・規制当局、連携エコシステム、一般公衆
- これらの利害関係者は、評価結果・登録情報・トラストマーク掲示等を参照して信頼判断を行う。
## 2.3 統治プロセス（Governed Processes）
アシュアランス・スキームに含まれる主要プロセス：
- スキーム定義・維持管理（基準策定、改訂、公開）
- 登録（適用申請、契約、対象境界の確定）
- 評価（自己評価、証拠提出、テスト・サンプリング、所見）
- 認証決定（判定の独立化、登録・公表、証明書/記録発行）
- 監視（サーベイランス、重大変更時の臨時審査、苦情・是正）
- 更新・撤回（更新審査、不適合対応、停止/撤回、異議申立）
- マーク運用（表示ルール、誤用対応、レジストリ管理）
## 2.4 アーティファクト（Artifacts）
本CDの適用・評価において生成・維持される主なアーティファクト：
- トラスト・クリテリアと TCM（Trust Criteria Matrix）
- 自己評価書・適合証拠（方針、手順、設定、ログ、契約・記録 等）
- 評価計画・作業記録・所見・不適合/是正処置（CAPA）台帳
- 認証決定記録・登録情報・証明書・トラストマーク付与/撤回記録
- 公開レジストリ（対象、範囲、ステータス、期間、マーク表示）

# 3. 用語・定義（Terms and Definitions）
- 正本は `docs/CD-01_glossary.md`。
本CDで頻出する用語（補足）：
- アテステーション（Attestation）：独立した監査人による評価・所見の表明。
- 認証（Certification）：スキームに基づく適合判定と登録・監視。
- 認定（Accreditation）：認証機関・検査機関等の力量と公正性の評価・承認。
- スキームオーナー（Scheme Owner）：基準・ルールを定義し運用を監督する主体。
- トラスト・クリテリア（Trust Criteria）：評価の根拠となる規範要求事項。
- TCM：Trust Criteria Matrix。クリテリア、テスト、証拠、結論等の対応表。
- サーベイランス（Surveillance）：有効期間中の定期/臨時のフォローアップ評価。
## 3.1 RFC 2119（任意）
本CDの規範的語（MUST/SHOULD/MAY 等）は RFC 2119/8174 に従う。

## 3.2 要件ID付与規則（TA-x.y.z）
本CDの規範要件には識別のための要件IDを付与する。付与規則は次のとおり。
- 形式: `TA-<セクション番号>.<小節番号>.<通番>`（例: `TA-4.2.1`）
- 小節を持たない場合は `TA-<セクション番号>.<通番>` を用いる（例: `TA-7.1`）
- 1要件=1キーワード（RFC 2119/8174）を原則とし、IDは当該規範文の直前に角括弧で付す（例: `[TA-4.2.1] [MUST] ...`）

# 4. レベル・オブ・アシュアランス（Level of Assurance）
## 4.1 権威ある参照（ISO 29115, NIST 800-63-3, eIDAS 等）
- [INFO] 本CDにおけるアシュアランスは、統治の遵守・実効性に関する保証水準を指し、身元保証のLoA（NIST 800-63 IAL/AAL/FAL）とは区別する。
- [SHOULD] スキーム定義は、ISO/IEC 17029（適合表明の評価）、ISO/IEC 17065（製品/プロセス/サービスの認証機関）、ISO/IEC 17021（マネジメントシステム認証）等の枠組みを参照する。

## 4.2 アシュアランスの方式（Assurance Modes）
- [TA-4.2.1] [MUST] 本GFのトラスト・メカニズムは、少なくとも次を選択/併用できるようにする：契約（義務化）、誓約/同意、自己宣言、第三者アテステーション（監査人による）、認証（スキーム準拠）、トラストマーク付与。（出典: `docs/guideline/ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V10-2021-10-19_reflow.md` §4）

## 4.3 アシュアランスの水準（Assurance Levels）
- L0 自己宣言（Self-Declaration）：主体が自ら適合を宣言し証拠を保持。
- L1 監査人アテステーション（Attestation）：独立した監査人が評価・所見を提出。
- L2 認証（Certification）：スキームに基づき認証機関が適合判定・登録・監視を実施。
- [TA-4.3.1] [MUST] スキームが監査人/認証を含む場合、評価・判定・決定の独立性を確保する（利害相反管理、職務分離）。

# 5. トラスト・クリテリア（Trust Criteria）
本節は、ガバナンス文書の Mandates（MUST）を根拠として作成するトラスト・クリテリアと、評価可能なコントロール実務（Control Practices）を定義する。

## 5.1 ガバナンス要件クリテリア
- [TA-5.1.1] [MUST] トラスト・クリテリアは、ガバナンスのMUST命令文から導出し、統治ロールごとに責任と説明責任を明確化する。（出典: `docs/guideline/ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V10-2021-10-19_reflow.md` §4.1）
- [TA-5.1.2] [MUST] すべての要件は RFC 2119/8174 の定義に従って表現する。（出典: 同 §1/§4）

## 5.2 司法管轄クリテリア（任意）
- 注記（非規範）：本CDは「アシュアランス/認証スキーム」の内部設計・運用に主眼があり、国内法の詳細要件そのものは CD-07（Information Trust Requirements）および CD-09（Legal Agreements）で定義・管理する。本節は、評価運用上それらの遵守確認が必要な場合に限り、準拠点検の観点を取り込むための任意拡張である。
- [SHOULD] 適用司法管轄の法的義務（APPI/GDPR、越境移転、電気通信事業法 等）をクリテリアに反映し、証拠の取得・保存・秘匿要件を定義する。

## 5.3 産業クリテリア（任意）
- [SHOULD] 該当産業標準（例：ISO/IEC 27001、SOC 2、AICPA TSC）を参考に補助クリテリアを定義する。

## 5.4 TCM/GAITC（任意）
- [TA-5.4.1] [MUST] 独立監査人や認証が関与する場合、TCM（Trust Criteria Matrix）の証拠列（Column G：Evidence）および監査手続列（Column H：Audit Techniques）を各コントロール実務ごとに完備する。（出典: `docs/guideline/ToIP-Trust-Criteria-Matrix-Companion-Guide-V10-2021-10-19_reflow.md` §2.4/§2.5）
- [TA-5.4.2] [MUST] 証拠列には「評価頻度（Frequency）」および「責任ロール（Responsible Role）」を含め、評価スケジュールと説明責任を明示する。（CD-03横断整合）
- [SHOULD] テスト結果の評価とマトリクス更新プロセスを維持する。（出典: 同 §3）

# 6. トラスト・アシュアランス・プロセス（Trust Assurance Processes）
本節は、スキーム設計から評価・決定・監視・マーク運用までのプロセスを定義する。

## 6.1 スキーム定義と選択
- [TA-6.1.1] [MUST] 適用するメカニズム（契約、誓約、自己宣言、アテステーション、認証、トラストマーク）と水準（L0/L1/L2）を定義する。（出典: TAC Template §4）
- [SHOULD] スキームは評価対象のロール（発行者/検証者/保持者支援者/技術提供者/ガバナンス機関）ごとに適用範囲と境界を明確化する。

## 6.2 監督ガバナンス（Scheme Owner）
- [TA-6.2.1] [MUST] スキームオーナーは基準、評価方式、決定規準、異議申立、再評価、監視のルールを制定し公開する。
- [TA-6.2.2] [MUST] 利害相反管理（監査/認証/決定の独立性）を設計する。

## 6.3 統治される当事者（被評価主体）のプロセス
- [TA-6.3.1] [MUST] 自己評価と適合証拠（ポリシー、手順、ログ、構成、契約、記録）を整備・提出する。（出典: vLEI TAF 抜粋）
- [SHOULD] 重大変更時は臨時報告/再評価を申請する。

## 6.4 監査人プロセス（Attestation）
- [TA-6.4.1] [MUST] 監査計画（範囲、基準、サンプリング、テスト）を作成し、証拠を収集・評価・保持する。
- [TA-6.4.2] [MUST] 所見・結論をTCMに反映し、必要に応じて是正措置（CAPA）を要求する。（出典: TCM Guide §2.5）

## 6.5 認定機関プロセス（該当時）
- [SHOULD] 監査人や認証機関の力量/公正性を評価し登録する（参考：ISO/IEC 17011）。

## 6.6 認証機関プロセス（Certification）
- [TA-6.6.1] [MUST] 評価報告に基づき適合判定を行い、決定と登録・公開を実施する（決定は評価から独立）。
- [TA-6.6.2] [MUST] サーベイランス（定期/臨時）と更新審査の頻度・基準を定義する。
- [TA-6.6.3] [MUST] 不適合・是正処置・認証停止/撤回の基準と手続きを定義する。

# 6A. 役割別クリテリア・マッピング（Role-based Criteria Mapping）
本節は、評価対象のロールごとに、クリテリア/テスト/証拠（TCMの主要列）を簡易に対応付けるビューである。本文の規範性/番号は §5.x/§6.x に従う。

## 6A.1 General（全ロール共通）
- クリテリア: RFC 2119適合、ログ/証跡、変更管理（PD 6.11）
- テスト: 文書レビュー/サンプリング/追跡（要求→変更→公開）
- 証拠: 方針/手順/記録、`changelog.md`、公開レジストリ、評価頻度、責任ロール

## 6A.2 Issuer（発行者）
- クリテリア: 署名/鍵管理、失効/ステータスSLA、発行プロファイル（CD-06）
- テスト: 設定・ログのサンプリング、発行フローのテスト、失効確認
- 証拠: 鍵管理手順、署名設定、ステータス配信ログ、SLAレポート

## 6A.3 Verifier（検証者）
- クリテリア: 署名検証、否定応答/キャッシュ鮮度、最小属性/保存最小化（CD-07整合）
- テスト: 提示要求→検証→ログの追跡、Status List/失効確認のテスト
- 証拠: 検証設定、監査ログ、保存方針/台帳、テスト結果

## 6A.4 Holder（保持者）
- クリテリア: 同意/提示制御、データポータビリティ、権利行使の実装（CD-07整合）
- テスト: 同意ログ/撤回、エクスポート/削除の確認
- 証拠: 画面設計/ログ、ポリシー、リリースノート

## 6.7 トラストマークの運用
- [TA-6.7.1] [MUST] マーク付与・掲示・失効/撤回のルール、誤用防止、公開レジストリを運用する。
- [SHOULD] 透明性のため、評価結果の要約・登録情報を公開する（機密/個人情報を除く）。

# 7. レビュー/変更管理
PD 6.11（変更管理）に準拠し、`changelog.md` を維持する。
- [TA-7.1] [MUST] 少なくとも年1回、本CDとスキームの見直しを実施し、法令・標準・関連CDの改定時には臨時改訂を行う。
- [SHOULD] `docs/primary/crosswalk.md` の Fit/Gap を更新し、他CD（CD-02/04/06/07/09）との整合を確認する。

相互参照（Cross-References）:
- PD 9（原則）: 透明性・保証の原則と整合。
- PD 10（一般要件）: 監査可能性、SLA、鍵/セキュリティ統制に関する最低基準と整合。
- PD 11（変更管理）: スキーム/プロファイル/TCMの版管理、公開、通知。
- CD-04（Governance）: 苦情/異議/公開/民主性の要件。
- CD-06（Technical）/CD-07（Information Trust）: 証拠（ログ/設定/契約等）の技術・運用要件の根拠。
- CD-09（Legal）: 契約・同意・越境移転等の法的根拠と条項。

# 8. 参考・出典（References）
- ガイドライン抽出: `docs/cd/CD-03-Trust-Assurance-and-Certification/guideline-extract.md`
- TAC Template: `docs/guideline/ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V10-2021-10-19_reflow.md`
- TCM Companion Guide: `docs/guideline/ToIP-Trust-Criteria-Matrix-Companion-Guide-V10-2021-10-19_reflow.md`
- ToIP Governance Metamodel Companion: `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md`
- vLEI TAF: `docs/samples/vlei/2025-04-16_vlei-egf-v30-trust-assurance-framework_v15_final_reflow.md`
- Sovrin TAF: `docs/samples/sovrin/Sovrin-Trust-Assurance-Framework-V1_reflow.md`
 - Sovrin Trust Mark Policies: `docs/samples/sovrin/Sovrin-Trust-Mark-Policies-V1_reflow.md`

# 9. 法務レビューのための問い（Draft）
1. スキームの契約・誓約・自己宣言・認証・マークの各メカニズムにおける義務・責任・救済は明確か。利害相反管理と独立性は担保されているか。（4.2/6章）
2. 証拠（ログ、設定、契約、個人データを含み得る）の取得・保存・開示は、APPI/GDPR等の法的要件に適合しているか。目的限定/保存期間/越境移転の管理は十分か。（5.2/6章）
3. 監査人・認証機関・認定機関の役割と責任、責任分配（責任制限・賠償）が契約上明確か。（6.4–6.6）
4. トラストマークの表示・撤回・誤用対応は、消費者保護/不正表示防止の観点から適切か。（6.7）
5. 異議申立・紛争解決の手続（内部審査、第三者調停/仲裁、裁判管轄）は定義されているか。（6.2）

# 付録（任意）

