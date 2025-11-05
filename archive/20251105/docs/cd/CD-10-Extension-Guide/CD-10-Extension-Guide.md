---
title: CD-10 Extension Guide
date: 2025-09-20
status: draft
---


# 1. 目的（Purpose）
本ドキュメントは、ベースGFに対して新たに「プラグイン」される拡張GF/CDの策定・承認・登録・有効化/無効化・通知の手順と要件を定義する。ToIP Governance Metamodel §6.12 の拡張モデルに準拠し、PD 6.12（Extensions）に整合する。

# 2. 適用範囲（Scope）
- 対象：ベースGF（本エコシステム）に対して承認を必要とする拡張GF/CD（例：学歴VC GF、資格VC GF 等）。
- 本CDは拡張の作成者、審査者、登録運用者に適用され、他CD（CD-03/04/06/07/09）との整合を要求する。

# 3. 用語・定義 + RFC 2119
- 用語の正本は `docs/CD-01_glossary.md`。必要に応じ英語原語を併記する。
- 本文で用いられる RFC 2119/8174 のキーワードは大文字表記の場合に規範的に解釈される。

# 4. 役割と責任（Roles and Responsibilities）
- ガバナンス機関（Governing Authority）：拡張GFの最終承認/却下、公開、重大変更/無効化の決定。
- 運用事務局（Administering Authority）：申請の受付/トリアージ、レビュー調整、トラストレジストリ運用、通知の実施。
- 拡張提案者（Extension GF Proposer）：拡張CD/影響分析/適合証拠の提出、是正対応。
- 適合性評価主体（Conformity Assessment Body）：必要に応じて審査/評価/監査証跡の確認（CD-03 参照）。
- トラストレジストリ運用者（Trust Registry Operator）：登録/有効化/無効化の技術手続きの実行と記録。

# 5. 要件（Requirements）
本章は ToIP §6.12 および PD 6.12 に基づく拡張GFの統治要件を定義する。

## 5.1 承認要件（Approval Requirements）
- [EG-1.1] [MUST] 拡張GFの承認にあたり、承認基準（対象範囲、適用ロール、依存標準、相互運用要件、法令適合、リスク管理、運用能力）を定義する（出典: `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md` §6.12; `docs/primary/Primary-Document.md` 6.12）。
- [EG-1.2] [MUST] 拡張提案には、影響分析（既存CDへの影響、互換性/移行方針）、適合証拠、KPI/品質指標、リリース計画、撤回/ロールバック計画を含める（出典: PD 6.12、6.11）。
- [EG-1.3] [MUST] 外部標準（例：ISO、OIDF、W3C等）との整合性と差分表を提示する（付録B参照）。
- [EG-1.4] [MUST] ロールバック計画は、発動トリガ（重大欠陥/互換性破壊/法令対応）、影響範囲、切替手順、データ/鍵/レジストリ操作、コミュニケーション計画（通知チャネル/対象/メッセージ）、バックアウト窓と成功判定を含む。

## 5.2 承認プロセス（Approval Process）
- [EG-2.1] [MUST] 申請→トリアージ→レビュー→決定→公開のプロセスを定義し、責任者・SLA・判断基準を明示する（出典: PD 6.12, 6.11）。
- [EG-2.2] [MUST] 承認決定はガバナンス機関が行い、検証可能な証跡（署名/DID）を発行する（PD 6.11）。
- [EG-2.3] [SHOULD] 公開レビュー期間およびコメント処理手順を設定する。
- [EG-2.4] [MUST] プロセスSLAを次の通り設定し運用する: 受付（提出→受付記録）=3営業日以内、トリアージ=受付から3営業日以内、レビュー=14営業日以内、決定=レビュー完了から7営業日以内、公開=決定から3営業日以内、通知=公開から1営業日以内。
- [EG-2.5] [MUST] 本プロセスのRACIを定義し、公表する（下記「RACIとSLA」参照）。

### 5.2A RACIとSLA

| Activity | R (実行) | A (最終責任) | C (助言) | I (周知) | SLA |
| --- | --- | --- | --- | --- | --- |
| Proposal Intake（受付記録） | Administering Authority (AA) | AA | Proposer | GA, TRO | 3営業日以内 |
| Triage（優先度/カテゴリ付与） | AA | AA | GA, Proposer | CAB | 3営業日以内 |
| Review（レビュー調整/実施） | AA | GA | CAB, Proposer | TRO | 14営業日以内 |
| Decision（承認/却下） | GA | GA | AA, CAB | Proposer, TRO | レビュー完了から7営業日以内 |
| Publication（公開） | AA | GA | — | 全ステークホルダー | 決定から3営業日以内 |
| Registry Update（レジストリ更新） | TRO | AA | GA | — | 公開と同日 |
| Activation/Deactivation（有効化/無効化） | TRO | GA | AA | 全ステークホルダー | 公開と同日または翌営業日 |
| Notification（周知） | AA | GA | — | 全ステークホルダー | 公開から1営業日以内 |
| Rollback（ロールバック発動） | AA, TRO | GA | CAB | 全ステークホルダー | 影響評価に基づき即時～24時間以内 |

## 5.3 登録・有効化・無効化（Registration, Activation, Deactivation）
- [EG-3.1] [MUST] 承認済み拡張GFをトラストレジストリに登録する。登録項目の最小セットは付録Aに固定し、少なくともID、タイトル、バージョン、ステータス（申請中/承認/有効/無効）、発効日、管轄、責任者、参照URL/DID URL、関連CDを含める（出典: ToIP §6.12）。
- [EG-3.2] [MUST] 有効化/無効化の手順、判断基準、実施責任者、所要時間/通知猶予を定義する（出典: ToIP §6.12）。
- [EG-3.3] [MAY] 緊急無効化の迅速手順（セーフティバルブ）を定める。
- [EG-3.4] [SHOULD] 代表的な登録エントリの例示を付録A-1に掲載する。
 - [EG-3.5] [SHOULD] Trust Registry は ToIP Trust Registry Protocol に準拠する（実装されている場合）。準拠不可の場合は互換APIの最小要件と照会項目を定義する。
 - [EG-3.6] [MUST] Trust Registry は「どのIssuerがどのCredentialを正当に発行できるか」等の認可クエリに回答できること。

## 5.4 通知（Notification to Trust Community）
- [EG-4.1] [MUST] 拡張GFの有効化/無効化時には、対象と媒体（公式サイト、メールリスト、レジストリの変更フィード、リリースノート）、通知タイミングを定義し、信頼コミュニティへ通知する（出典: ToIP §6.12; PD 6.12）。
- [EG-4.2] [SHOULD] 影響評価と移行ガイダンスを同時に公開する。
- [EG-4.3] [MUST] 通知SLAは§9「通知チャネルとSLA」に従う。
 - [EG-4.4] [MUST] 通知は認証可能かつ信頼できる方法で実施し、証跡をアーカイブする（署名付きRSS/Atom、DID署名、通知台帳等）。

## 5.5 適合証拠の例（Evidence Examples）
- 承認基準適合チェックリスト、レビュー記録、決裁記録（署名/DID）。
- トラストレジストリの登録エントリ、公開アナウンス、リリースノート。
- 影響分析、試験結果（相互運用/セキュリティ/プライバシー）、ロールバック計画。

# 6. 監査・適合性評価（Conformity Assessment）
- CD-03（Trust Assurance and Certification）と整合し、必要に応じてスキーム/適合レベル/証拠要求を定義する。

# 7. レビュー/変更管理（Review and Change Management）
- PD 6.11（変更管理）に準拠して `changelog.md` を維持する。拡張GFの重大変更は公開レビューと周知を実施する。

# 8. 参考・相互参照（References & Cross-References）
- 詳細な出典は `docs/cd/CD-10-Extension-Guide/references.md` を参照。
- 相互参照：PD 6.11/6.12、CD-03（TAF）、CD-04（Governance Requirements）、CD-06（Technical Requirements）、CD-07（Information Trust Requirements）、CD-09（Legal Agreements）。

# 9. 通知チャネルとSLA（Notification Channels & SLAs）
- 通知チャネル（例）：公式サイト、メーリングリスト、Trust Registry 変更フィード、RSS/Atom、リリースノート。
- 通知SLA:
  - 有効化通知: 承認から3営業日以内に公開、公開から1営業日以内に通知
  - 無効化通知: 決定から24時間以内に通知、緊急時は即時
  - 事前告知（重大変更/material changes）: 少なくとも30日前に予告
  - 事前告知（非重大/非破壊の計画変更）: 少なくとも7日前に予告
  - 影響評価/移行ガイダンスの併載: 必須

# 付録A. Trust Registry 登録項目テンプレート（Appendix）
以下は拡張GFを登録する際の推奨テンプレートである（最小項目）。

| Field | Description |
| --- | --- |
| Extension ID | 一意ID（例: EG-YYYY-NNN） |
| Title | 拡張GF/CDの名称 |
| Version | 版番号（SemVer推奨） |
| Status | 申請中 / 承認 / 有効 / 無効 |
| Effective Date | 発効日 |
| Jurisdiction | 管轄法域（例: JP） |
| Owner/Contact | 責任組織・連絡先 |
| DID/DID URL | 識別子（ドラフトではTBD可） |
| Related CDs | 影響/参照するCD（例: CD-03/04/06/07/09） |
| Approval Record | 決裁記録（署名/DID）への参照 |
| Publication URL | 公開リンク（リリースノート等） |
| Change Log Ref | 変更履歴の参照 |

### 付録A-1. 登録エントリ例（Example）

| Field | Example |
| --- | --- |
| Extension ID | EG-2025-001 |
| Title | Academic Credential VC GF |
| Version | 1.0.0 |
| Status | 有効 |
| Effective Date | 2025-11-01 |
| Jurisdiction | JP |
| Owner/Contact | Example Foundation, gov@example.org |
| DID/DID URL | did:example:gf-eg-2025-001?versionId=1 |
| Related CDs | CD-03, CD-04, CD-06 |
| Approval Record | did:example:decision:0xabc#sig-2025-10-01 |
| Publication URL | https://example.org/gf/eg-2025-001/1.0.0 |
| Change Log Ref | docs/cd/CD-10-Extension-Guide/changelog.md |

## 付録B. 外部標準 整合性/差分表テンプレート（Standards Alignment & Diff Table）

外部標準との整合性/差分は以下のテンプレートで提示すること（[EG-1.3]）。

| Standard | Version/Date | Section | Alignment | Difference | Impact/Risk | Mitigation/Notes |
| --- | --- | --- | --- | --- | --- | --- |
| W3C VC Data Model | 2.0 (2023-08-28) | §x.y | Full/Partial/None | 差分の要約 | システム/相互運用への影響 | 補償策/移行方針 |
| OIDF FAPI | 1.0 | §x.y |  |  |  |  |
| ISO/IEC 27001 | 2022 | Annex A |  |  |  |  |

