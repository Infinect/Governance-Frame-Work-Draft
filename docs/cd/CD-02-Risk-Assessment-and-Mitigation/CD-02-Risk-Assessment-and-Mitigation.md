---
title: CD-02 Risk Assessment & Mitigation
date: 2025-09-20
status: draft
---

# 1. 目的（Purpose）
エコシステムにおける主要リスクを体系的に識別・分析・評価し、残余リスクを許容水準に収束させるための方針と手順を示す。

# 2. 適用範囲（Scope）
本CDはリスク評価の対象領域・ロール・プロセス・アーティファクトを定義する。
## 2.1 統治ロール
- ガバナンス機関（Governing Authority）
- 発行者（Issuer）
- 検証者（Verifier）
- 保持者（Holder）
- 監査機関/TAF（Assurance/Audit Body）

## 2.2 その他の利害関係者
- 依拠当事者（Relying Party）、サービス提供者、開発ベンダ、規制当局

## 2.3 統治プロセス
- リスクの特定→分析→評価→対応→モニタリング→レビュー（年次または変更時）

## 2.4 アーティファクト
- リスク登録簿、評価スケール、許容基準、リスクマトリクス、是正計画、レビュー記録

# 3. 用語・定義（Terms and Definitions）
- 正本は `docs/CD-01_glossary.md`。英語原語を併記。
## 3.1 規範用語
本書のキーワードは RFC 2119/8174 に従って解釈される。

## 3.2 要件ID付与規則（RA-x.y）
本CDの規範要件には識別のための要件IDを付与する。付与規則は次のとおり。
- 形式: `RA-<セクション番号>.<小節番号>.<通番>`（例: `RA-5.1.1`）
- 小節を持たない場合は `RA-<セクション番号>.<通番>` を用いる（例: `RA-7.1`）
- 原則として 1要件=1キーワード（RFC 2119/8174）。IDは当該規範文の直前に角括弧で付す（例: `[RA-5.1.1] [MUST] ...`）

# 4. 役割と責任（Roles and Responsibilities）
- ガバナンス機関: リスク方針・許容基準の設定、レビュー承認、是正計画の裁定
- 発行者: 発行業務に係るリスク識別・対応実施、登録簿更新
- 検証者: 検証プロセスのリスク管理、証跡維持、インシデント報告
- 保持者: ウォレット/鍵管理、プライバシー保護措置の実施
- 監査機関/TAF: 適合性評価の計画・実施・報告、改善勧告

# 5. リスク評価フレームワークと手法（Framework and Method）
- 参照標準（例：ISO 31000、NIST 800-30 等）
- リスク基準（許容基準、影響度/発生可能性スケール、評価マトリクス）
- プロセス（特定→分析→評価→対応→モニタリング）

## 5.1 規範要件（Normative Requirements）
- [RA-5.1.1] [MUST] データフローおよび保管の機微性は、ネットワーク全体を通じて評価に含めなければならない（Privacy by Design/Data Protection by Default）。（出典: `docs/guideline/ToIP-Risk-Assessment-Companion-Guide-V10-2021-08-24_reflow.md` §2.x）
- [RA-5.1.2] [SHOULD] 幅広いステークホルダーが潜在的リスクに関する見解を提供すべきである。（出典: `docs/guideline/ToIP-Risk-Assessment-Companion-Guide-V10-2021-08-24_reflow.md` §2.x）
- [RA-5.1.3] [SHOULD] 候補リスクは発生可能性と影響度で分析し、対応優先度を決定すべきである。（出典: `docs/guideline/ToIP-Risk-Assessment-Companion-Guide-V10-2021-08-24_reflow.md` §2.3）
- [RA-5.1.4] [MUST] 残余リスクの影響は、追加対応の費用・労力に照らして妥当性を評価しなければならない。（出典: `docs/guideline/ToIP-Risk-Assessment-Companion-Guide-V10-2021-08-24_reflow.md` §2.x）

## 5.2 評価スケール（Assessment Scales）
- 影響度（Severity）: Negligible/Minor/Moderate/Major/Critical（1〜5）
- 発生可能性（Likelihood）: Highly Unlikely/Unlikely/Possible/Likely/Highly Likely（1〜5）
- 影響度×発生可能性によりリスク影響（Impact）を算定し、Low/Low-Medium/Medium/Medium-High/High に区分する（参照: `docs/samples/Yoma/RiskAssessment_YomaRules_InterimGF_v1_Mar22docx_reflow.md` §3.1、および `docs/samples/vlei/2023-12-15_vlei-egf-v30-risk-assessment_v12-final_reflow.md`）。
 - スケール採用と閾値の根拠は `docs/cd/CD-02-Risk-Assessment-and-Mitigation/references.md` に集約する。

## 5.3 DPIAトリガと更新SLA（Data Protection Impact Assessment Triggers & Review SLA）
- [RA-5.3.1] [MUST] 次の場合、事前に DPIA（または同等のプライバシー影響評価）を実施しなければならない：
  - 新規の高リスク処理（大規模プロファイリング、センシティブ属性の新規取扱い 等）
  - 個人データの越境移転（新規/変更）
  - 子ども（未成年）を対象とする処理の導入/拡張
- [RA-5.3.2] [MUST] 上記トリガに該当する変更が承認された場合、リスク登録簿とコントロール対応（§6）は30日以内に更新され、責任ロールとレビュー頻度が設定されなければならない。
- [RA-5.3.3] [MUST] 年次レビューを少なくとも1回実施し、高リスク（Impact が High または Medium-High）の項目は四半期ごとに見直さなければならない。

# 6. リスク登録簿と統制対応（Risk Register and Controls Mapping）
- 主要リスク、原因、影響、既存統制、対応方針、残余リスク
- 要件（CD-04/05/06/07/08/09）への対応表（相互参照）

テンプレ（拡張最小構成）:

| Risk ID | リスク記述 | ToIP Layer | Trust Area | Severity | Likelihood | Impact | Owner | Review Frequency | Responsible Role | Evidence Link | Controls Links (CD-03/06/07) | Risk Treatment | Treatment Action | 残余リスク | Last Reviewed | Next Review |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-LE-001 | インポスターによる有効な資格情報の使用 | Credential | Security | 4 | 3 | Medium-High | Security Lead | Quarterly | Issuer | link://evidence/r-le-001 | CD-03 §5, CD-06 §7, CD-07 §4 | Mitigation | ウォレット保護・鍵ローテーション | Low | 2025-09-15 | 2025-12-15 |
| R-UT-002 | ソフトウェアの未検出バグ | Utility | Security | 5 | 3 | Medium-High | Eng Lead | Quarterly | Verifier | link://evidence/r-ut-002 | CD-03 §6, CD-06 §5 | Mitigation | セキュリティレビュー/外部監査 | Low | 2025-09-10 | 2025-12-10 |

相互参照（例）:
- CD-03 Trust Assurance and Certification（適合評価と証跡の整合）
- CD-04 Governance Requirements（苦情・紛争処理、ポリシー）
- CD-06 Technical Requirements（実装要件と試験）
- CD-07 Information Trust Requirements（セキュリティ/プライバシー統制）

# 7. 監査・適合性評価（Conformity Assessment）
評価対象、方法、頻度、責任者、エビデンス要求。必要に応じ ToIP TAF と整合。

最低要件（Acceptance Criteria の目安）:
- [RA-7.1] [MUST] リスク登録簿（本CD 6章に準拠）が最新化され、識別子・スコア・対応・残余リスク・責任ロール・レビュー頻度が記録されている。
- [RA-7.2] [MUST] 評価スケール（5.2）と許容基準が文書化され、High/Medium-High の残余リスクについては最低四半期ごとにレビューされる。
- [RA-7.3] [MUST] 重大変更（§5.3のDPIAトリガ該当）時は30日以内に登録簿と対応が更新される。
- [SHOULD] リスクと対応が CD-03/06/07 のコントロールと双方向参照されている。
- [SHOULD] 監査証跡（会議記録、承認ログ、試験結果、是正計画）が維持されている。

# 8. レビュー/変更管理（Review and Change Management）
版管理、改定トリガー、役割。

# 9. 参考・出典（References）
詳細な出典・スケール根拠は `docs/cd/CD-02-Risk-Assessment-and-Mitigation/references.md` を参照。
 - ToIP RACG: `docs/guideline/ToIP-Risk-Assessment-Companion-Guide-V10-2021-08-24_reflow.md`
 - ToIP Governance Metamodel Companion: `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md`
 - vLEIサンプル: `docs/samples/vlei/2023-12-15_vlei-egf-v30-risk-assessment_v12-final_reflow.md`
 - Yomaサンプル: `docs/samples/Yoma/RiskAssessment_YomaRules_InterimGF_v1_Mar22docx_reflow.md`

# 付録
- リスク評価マトリクス、サンプル登録簿、チェックリスト

