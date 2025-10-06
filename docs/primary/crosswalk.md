---
title: Crosswalk (vLEI / Yoma → PD & CDs)
date: 2025-09-20
status: working
---

## Scope
本ドキュメントは、外部ベンチマーク（vLEI EGF、Yoma Rules! 主要要件）をPrimary Document（PD）およびControlled Documents（CD-01〜）に写像し、適合状況およびギャップを明確化する。少なくとも2事例で10項目以上を掲載する。

凡例: Fit = Full / Partial / None（主観評価、ドラフト段階）

## Crosswalk Table
| Source | Clause/Requirement (summary) | PD/CD Reference | Fit | Notes/Gaps |
| --- | --- | --- | --- | --- |
| vLEI EGF PD | Official language; localization policy (EN, BCP47) | PD 6.3 | Full | 公式言語=ja-JP、英語版Informativeとして整備 |
| vLEI EGF PD | Governing Authority with LEI and contacts | PD 6.4 | Partial | LEIはTBD。住所/連絡先は記載済み |
| vLEI Legal Entity CF | Issuer MUST be qualified; agreements in place | PD 6.10 GR-03; CD-07; CD-09 | Partial | 監査/契約の詳細はCD-07/09で要具体化 |
| vLEI Legal Entity CF | Identity Assurance levels (e.g., IAL2) | CD-06; CD-05 | Partial | IAL準拠レベルと手順をTechnical/Riskで要定義 |
| vLEI Legal Entity CF | Multi-sig thresholds for signing | CD-06 | Partial | しきい値/手順の具体数値は未定義 |
| vLEI EGF PD | Annual review; public review for revisions | PD 6.11 | Full | 公開レビュー推奨を明記済み |
| vLEI EGF PD | DID URL identification of versions | PD 6.11/識別方針 | Full | DID URLでの識別をMUST明記 |
| vLEI EGF PD | Trust Assurance/Certification policies | CD-03 | Partial | TAFのドラフト策定が必要 |
| vLEI EGF PD | Information Trust Requirements | CD-07; CD-05 | Partial | セキュリティ/可用性/機密性の明文化が必要 |
| vLEI EGF PD | Legal Agreements as controlled docs | CD-09 | Full | CD-09を目録化。条項詳細は今後追加 |
| Yoma Rules! | Participants’ rights/responsibilities; councils | PD 6.9; CD-02/07 | Partial | 委員会/評議会の具体設計は未定義 |
| Yoma Rules! | Inclusion/equity/accessibility requirements | CD-08 (IEA) | Partial | CD-08で要件整備（KPI/SOP/付録追加）。一部は今後精緻化 |
| Yoma Rules! | Transparency and accountability | PD 6.9-2; PD 6.10 | Full | 原則/一般要件に反映済み |
| Yoma Rules! | Complaint/dispute handling | PD 6.10; CD-04 §5.5（GR-5.5.1） | Full | SLA定義済（受付3d/第一次14d/裁定30d/上訴7d） |
| SGF (Sovrin) | Master doc lists and links all Controlled Docs | PD 6.13; controlled-documents.md | Full | 目録と相互参照を整備済み |
| SGF (Sovrin) | Trust Assurance Framework for conformance | CD-03 | Partial | TAFドラフト策定・評価方法の定義要 |
| SGF (Sovrin) | Legal agreements for roles (Steward, Endorser) | CD-09 | Partial | 役割別の契約雛形と執行・罰則の明確化要 |
| SGF (Sovrin) | Governing Body and Ledger Access Policies | CD-04; CD-06 | Partial | 機関規程（CD-04）と技術/アクセス（CD-06）で整理 |
| SGF (Sovrin) | Glossary as authoritative terminology | CD-01 | Full | 用語集CDあり。運用ルールの詳細化は今後 |

## Open Gaps
- CD-04（TAF）: 適合評価手順、保証レベル、証拠、（該当時）認証/トラストマークの定義が必要。
- CD-06（Technical）: IAL/AAL/FAL対応、マルチシグ、エンドポイント/スキーマ、テスト、可用性SLAの明文化が必要。
- CD-07（Operational）: 監査プロセス、苦情/紛争対応、オンボーディングの具体手順・SLAが必要。
- CD-09（Legal）: 適用対象、執行・責任追及メカニズム、相互参照、Glossary参照の明確化が必要。
- CD-08（IEA）: 包摂性・公平性・アクセシビリティの要求仕様（定義・測定・更新サイクル）を策定。

## Notes
- DID/LEI/URLなどの識別子はドラフト段階ではTBDを許容。PD v1.0で確定。
- 参照出典：`docs/samples/vlei/...`、`plan/phase1/benchmarks.md`。



## CD-06 Technical Requirements — Crosswalk (Fit/Gap)

| CD | 要件ID | 要件概要 | 出典（相対パス＋見出し） | 判定(Fit/Partial/Gap/N/A) | 備考 |
|----|--------|----------|---------------------------|---------------------------|------|
| CD-06 | TR-4.1 | Issuer–Holder–Verifier間でDIDComm v2を使用 | docs/cd/CD-06-Technical-Requirements/CD-06-Technical-Requirements.md §6.4 | Fit | 実装プロファイル（TR-9.1）で補足 |
| CD-06 | TR-2.1 | JWT VC（JWS）をサポート | docs/cd/CD-06-Technical-Requirements/CD-06-Technical-Requirements.md §6.2 | Fit | SD-JWTは任意（TR-2.3） |
| CD-06 | TR-2.5 | 失効確認を検証者サーバで実施 | docs/cd/CD-06-Technical-Requirements/CD-06-Technical-Requirements.md §6.2 | Fit | W3C Status Listへの移行は別途（TR-2.6） |
| CD-06 | TR-2.6 | W3C Status Listへの移行パス定義 | docs/cd/CD-06-Technical-Requirements/CD-06-Technical-Requirements.md §6.2 | Partial | 具体移行計画・期日は未定義 |
| CD-06 | TR-5.4 | APIのSLO（稼働率/遅延等）定義 | docs/cd/CD-06-Technical-Requirements/CD-06-Technical-Requirements.md §6.5 | Partial | 目標値・測定方法はPD-OBJ/運用で要確定 |
| CD-06 | TR-5.6 | ノンス付きチャレンジ/完全署名検証 | docs/cd/CD-06-Technical-Requirements/CD-06-Technical-Requirements.md §6.5 | Fit | ベンチマーク: vLEI 6.10 |
| CD-06 | TR-6.1 | 発行/提示/検証イベントの監査ログ | docs/cd/CD-06-Technical-Requirements/CD-06-Technical-Requirements.md §6.6 | Fit | 最小限PII/目的限定準拠（PD 6.10参照） |
| CD-06 | TR-7.4 | UIのWCAG適合 | docs/cd/CD-06-Technical-Requirements/CD-06-Technical-Requirements.md §6.7 | Partial | 適合レベル/対象範囲の明記が必要 |
| CD-06 | TR-8.4 | データポータビリティ提供 | docs/cd/CD-06-Technical-Requirements/CD-06-Technical-Requirements.md §6.8 | Partial | エクスポート形式/申請フローの定義要 |
| CD-06 | TR-9.1 | 実装プロファイルの公開 | docs/cd/CD-06-Technical-Requirements/CD-06-Technical-Requirements.md §7 | Partial | 公開場所/版管理（DID URL）を設定要 |

相互参照（PD/他CD）:
- PD 6.9 原則、PD 6.10 一般要件、PD 6.11 変更管理
- CD-03 Trust Assurance and Certification（適合証拠/試験）、CD-07 Information Trust Requirements（ログ/可用性/プライバシー）

## CD-07 Information Trust Requirements — Crosswalk (Fit/Gap)

| CD | 要件ID | 要件概要 | 出典（相対パス＋見出し） | 判定(Fit/Partial/Gap/N/A) | 備考 |
|----|--------|----------|---------------------------|---------------------------|------|
| CD-07 | Sec-Policy | ITセキュリティ方針の制定・年次見直し・責任者任命 | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md §5.1 | Fit | 証憑テンプレート/公開場所の定義は今後 |
| CD-07 | Third-Party | 委託先/第三者の方針整合と管理 | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md §5.1 | Partial | 契約条項の標準化（CD-09）と監査頻度の明記要 |
| CD-07 | Access-Auth | アクセス前認証・鍵アクティベーション保護・職務分離 | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md §5.1 | Fit | 運用手順書の参照と教育記録 |
| CD-07 | Availability | 可用性目標定義・実績証跡保持 | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md §5.1 | Partial | 目標値/測定頻度はPD-OBJ/運用で要確定 |
| CD-07 | Privacy-Consent | 明示的同意取得/撤回/目的公開 | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md §5.2 | Fit | UI/ログ要件はTR/PDと整合 |
| CD-07 | Lawful-Basis | 各処理の法的根拠の定義・記録 | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md §5.2 | Fit | 法域別テンプレートをCD-09で補完 |
| CD-07 | Logging | 監査ログの生成・保持・改ざん耐性 | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md §5.3 | Fit | SIEM/保持年限の具体は運用設計で追補 |
| CD-07 | Incident | インシデント対応手順・調査計画 | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md §5.3 | Fit | 当局・本人通知の基準はPD 6.10と整合 |
| CD-07 | Retention-Deletion | 保存期間定義・満了後の安全削除 | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md §5.4 | Fit | 暗号消去等の手順書参照 |
| CD-07 | Cross-Border | 越境移転の適法化・契約・体制確認 | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md §6.2 | Partial | 監査頻度/体制確認テンプレ要 |
| CD-07 | JP-Law-APPI | APPI準拠（目的限定/記録/本人権利対応） | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md §6.1 | Fit | 台帳/ワークフローの実装依存 |
| CD-07 | Telecom-External | 外部送信規律・通信の秘密 | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md §6.5 | Partial | タグ/SDK管理と表示UXの標準化要 |
| CD-07 | MyNumber | 番号法の安全管理・分離・廃棄 | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md §6.6 | Fit | 特定個人情報の特則運用を明確化 |
| CD-07 | Education | 学歴/資格情報の真正性/差別防止 | docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md §6.7 | Partial | スキーマ整合と最小開示UIの定義要 |

相互参照（PD/他CD）:
- PD 6.9 原則、PD 6.10 一般要件、PD 6.11 変更管理
- CD-03 Trust Assurance and Certification、CD-06 Technical Requirements、CD-09 Legal Agreements

## CD-03 Trust Assurance and Certification — Crosswalk (Fit/Gap)

| CD | 要件ID | 要件概要 | 出典（相対パス＋見出し） | 判定(Fit/Partial/Gap/N/A) | 備考 |
|----|--------|----------|---------------------------|---------------------------|------|
| CD-03 | TAC-4.2 | 契約/誓約/自己宣言/アテステーション/認証/マークの方式 | docs/cd/CD-03-Trust-Assurance-and-Certification/CD-03-Trust-Assurance-and-Certification.md §4.2 | Fit | スキームで選択/併用定義（6.1連動） |
| CD-03 | TAC-4.3 | 評価・判定・決定の独立性（COI管理） | docs/cd/CD-03-Trust-Assurance-and-Certification/CD-03-Trust-Assurance-and-Certification.md §4.3 | Fit | 独立性/職務分離を要件化 |
| CD-03 | TAC-5.1 | ガバナンスMUSTからのトラスト・クリテリア導出 | docs/cd/CD-03-Trust-Assurance-and-Certification/CD-03-Trust-Assurance-and-Certification.md §5.1 | Fit | RFC 2119準拠を明記 |
| CD-03 | TAC-5.4 | TCMの証拠列を完備 | docs/cd/CD-03-Trust-Assurance-and-Certification/CD-03-Trust-Assurance-and-Certification.md §5.4 | Fit | 監査証拠と結論を対応付け |
| CD-03 | TAC-6.1 | メカニズムと水準（L0/L1/L2）を定義 | docs/cd/CD-03-Trust-Assurance-and-Certification/CD-03-Trust-Assurance-and-Certification.md §6.1 | Fit | vLEI/SGF参照で補強 |
| CD-03 | TAC-6.2 | スキーム・オーナーの公開ルール | docs/cd/CD-03-Trust-Assurance-and-Certification/CD-03-Trust-Assurance-and-Certification.md §6.2 | Fit | 異議/再評価/監視含む |
| CD-03 | TAC-6.3 | 自己評価と適合証拠の整備・提出 | docs/cd/CD-03-Trust-Assurance-and-Certification/CD-03-Trust-Assurance-and-Certification.md §6.3 | Fit | 証拠の型：ポリシー/ログ/契約等 |
| CD-03 | TAC-6.4 | 監査計画/証拠評価/TCM反映/CAPA | docs/cd/CD-03-Trust-Assurance-and-Certification/CD-03-Trust-Assurance-and-Certification.md §6.4 | Fit | TCMガイド §2.5に整合 |
| CD-03 | TAC-6.6 | 認証の判定/登録/監視/停止・撤回 | docs/cd/CD-03-Trust-Assurance-and-Certification/CD-03-Trust-Assurance-and-Certification.md §6.6 | Fit | サーベイランス頻度定義 |
| CD-03 | TAC-6.7 | トラストマーク運用・公開レジストリ | docs/cd/CD-03-Trust-Assurance-and-Certification/CD-03-Trust-Assurance-and-Certification.md §6.7 | Fit | 誤用対応/透明性の原則 |

相互参照（PD/他CD）:
- PD 6.9 原則（透明性・保証）、PD 6.10 一般要件（監査・SLA）、PD 6.11 変更管理
- CD-04 Governance（苦情/異議/公開/民主性）、CD-06 Technical、CD-07 Information Trust、CD-09 Legal

## CD-04 Governance Requirements — Crosswalk (Fit/Gap)

| CD | 要件ID | 要件概要 | 出典（相対パス＋見出し） | 判定(Fit/Partial/Gap/N/A) | 備考 |
|----|--------|----------|---------------------------|---------------------------|------|
| CD-04 | GR-5.1.1–5.1.10 | 役割・権限の文書化と公開 | docs/cd/CD-04-Governance-Requirements/CD-04-Governance-Requirements.md §5.1 | Fit | 評議会/委員会設計は推奨（SHOULD） |
| CD-04 | GR-5.1.6 | 利益相反管理（開示/回避/除斥/記録） | docs/cd/CD-04-Governance-Requirements/CD-04-Governance-Requirements.md §5.1 | Fit | 運用手順の整備含む |
| CD-04 | GR-5.1.7 | 行動規範とハラスメント防止 | docs/cd/CD-04-Governance-Requirements/CD-04-Governance-Requirements.md §5.1 | Fit | 違反時措置の定義 |
| CD-04 | GR-5.2.1–5.2.5 | 一意識別子/DID URLで文書管理 | docs/cd/CD-04-Governance-Requirements/CD-04-Governance-Requirements.md §5.2 | Fit | PD 6.13 と整合。スケジュール/相互参照を明記 |
| CD-04 | GR-5.3.1–5.3.3 | 変更管理（策定/承認/版識別/通知） | docs/cd/CD-04-Governance-Requirements/CD-04-Governance-Requirements.md §5.3 | Fit | 受付SLA=7日目安を規定 |
| CD-04 | GR-5.4.1–5.4.5 | 年次報告・透明性指標と頻度 | docs/cd/CD-04-Governance-Requirements/CD-04-Governance-Requirements.md §5.4 | Fit | 指標と頻度（年次/四半期）を明示 |
| CD-04 | GR-5.5.1–5.5.3 | 苦情/紛争解決（SLA/上訴/公開） | docs/cd/CD-04-Governance-Requirements/CD-04-Governance-Requirements.md §5.5 | Fit | SLA定義済（3d/14d/30d/7d）・CD-09整合 |
| CD-04 | GR-5.7.1–5.7.2 | CD-06/07要件を統治運用に組込 | docs/cd/CD-04-Governance-Requirements/CD-04-Governance-Requirements.md §5.7 | Fit | 技術/情報統制の実装連携 |
| CD-04 | GR-5.9.1–5.9.2 | 持続可能性/相互運用性/オープン提供 | docs/cd/CD-04-Governance-Requirements/CD-04-Governance-Requirements.md §5.9 | Fit | ライセンス/公開方針の整備 |
| CD-04 | GR-5.10.1–5.10.2 | 記録の分類/保存/保護/廃棄 | docs/cd/CD-04-Governance-Requirements/CD-04-Governance-Requirements.md §5.10 | Fit | 公開/非公開基準と例外管理 |

相互参照（PD/他CD）:
- PD 6.9 原則、PD 6.10 一般要件、PD 6.11 変更管理、PD 6.13 文書目録
- CD-03（TAF）、CD-06（技術）、CD-07（情報信頼）、CD-09（法務）

## CD-09 Legal Agreements — Crosswalk (Fit/Gap)

| CD | 要件ID | 要件概要 | 出典（相対パス＋見出し） | 判定(Fit/Partial/Gap/N/A) | 備考 |
|----|--------|----------|---------------------------|---------------------------|------|
| CD-09 | LEG-5-Parties | 当事者特定と文書構造の定義 | docs/cd/CD-09-Legal-Agreements/CD-09-Legal-Agreements.md §5 | Fit | 優先順位の定義含む |
| CD-09 | LEG-6.4-Privacy | 機密保持/データ保護/プライバシー | docs/cd/CD-09-Legal-Agreements/CD-09-Legal-Agreements.md §6.4 | Partial | DPA付属の整備途中（添付雛形あり） |
| CD-09 | LEG-DPA | DPAを付属文書として用意 | docs/cd/CD-09-Legal-Agreements/CD-09-Legal-Agreements.md §6.4; docs/cd/CD-09-Legal-Agreements/attachments/DPA_minimal.md | Partial | Annexの具体化・法域別適合要 |
| CD-09 | LEG-SLA | SLAを付属文書として用意 | docs/cd/CD-09-Legal-Agreements/CD-09-Legal-Agreements.md §7; docs/cd/CD-09-Legal-Agreements/attachments/SLA_minimal.md | Partial | 目標値/測定方法の確定要 |
| CD-09 | LEG-CB | 越境移転の体制確認チェックリスト | docs/cd/CD-09-Legal-Agreements/attachments/CrossBorder_Checklist.md | Partial | 法務レビュー後に運用確定 |
| CD-09 | LEG-EXT | 外部送信表示・SDK管理標準 | docs/cd/CD-09-Legal-Agreements/attachments/ExternalTransmission_SDK_Standard.md | Partial | 表示/同意/台帳の標準化を策定 |
| CD-09 | LEG-6.6-Audit | コンプライアンス/監査権限 | docs/cd/CD-09-Legal-Agreements/CD-09-Legal-Agreements.md §6.6 | Fit | CD-03と整合 |
| CD-09 | LEG-6.7-Change | 変更通知/終了/存続条項 | docs/cd/CD-09-Legal-Agreements/CD-09-Legal-Agreements.md §6.7 | Fit | 通知期間/離脱権定義済み |
| CD-09 | LEG-6.8-Law | 準拠法/管轄/紛争解決 | docs/cd/CD-09-Legal-Agreements/CD-09-Legal-Agreements.md §6.8 | Partial | 管轄/ADR詳細はドラフト |
| CD-09 | LEG-8-Jurisdictions | 法域準拠（共通原則/同期） | docs/cd/CD-09-Legal-Agreements/CD-09-Legal-Agreements.md §8 | Partial | 管轄別付録の充実要 |

相互参照（PD/他CD）:
- PD 6.9 原則、PD 6.10 一般要件、PD 6.11 変更管理
- CD-03（TAF）/CD-04（ガバナンス）/CD-06（技術）/CD-07（情報信頼）

## CD-05 Business Requirements — Crosswalk (Fit/Gap)

| CD | 要件ID | 要件概要 | 出典（相対パス＋見出し） | 判定(Fit/Partial/Gap/N/A) | 備考 |
|----|--------|----------|---------------------------|---------------------------|------|
| CD-05 | BR-5.1.1 | 価値命題の定義と公開 | docs/cd/CD-05-Business-Requirements/CD-05-Business-Requirements.md §5.1 | Fit | 主要ロールの価値整理 |
| CD-05 | BR-5.1.7/5.1.14 | 主要サービスのSLA定義/サービスカタログ | docs/cd/CD-05-Business-Requirements/CD-05-Business-Requirements.md §5.1, §5A | Partial | §5Aで項目定義済。目標値（可用性/応答）と測定法の具体化要 |
| CD-05 | BR-5.2.2/5.1.12 | KPI設定と報告/是正措置 | docs/cd/CD-05-Business-Requirements/CD-05-Business-Requirements.md §5.2 | Fit | 閾値/頻度/宛先/DID URL 追記済。是正措置のテンプレは今後 |
| CD-05 | BR-5.2.1/5.3.2 | 料金体系/年次見直し | docs/cd/CD-05-Business-Requirements/CD-05-Business-Requirements.md §5.2–5.3 | Partial | 年次見直し方針/通知連動（CD-09） |
| CD-05 | BR-5.1.3 | 監査ログアクセス/開示手順 | docs/cd/CD-05-Business-Requirements/CD-05-Business-Requirements.md §5.1 | Fit | CD-07/06 と整合 |
| CD-05 | BR-5.2.4 | 苦情/是正・予防（CAPA） | docs/cd/CD-05-Business-Requirements/CD-05-Business-Requirements.md §5.2 | Partial | SLA/苦情SLAの連携要 |
| CD-05 | BR-5.3.3/5.2.6/5.1.13 | 失効/更新/期限/通知 | docs/cd/CD-05-Business-Requirements/CD-05-Business-Requirements.md §5.3 | Partial | 通知UX/運用詳細の追補要 |
| CD-05 | BR-5.1.5 | DPA/SLA/規約との整合 | docs/cd/CD-05-Business-Requirements/CD-05-Business-Requirements.md §5.1 | Fit | CD-09参照で整合（Annex追補済） |

相互参照（PD/他CD）:
- PD 6.9 原則、PD 6.10 一般要件、PD 6.11 変更管理
- CD-03（TAF）/CD-04（ガバナンス）/CD-06（技術）/CD-07（情報信頼）/CD-09（法務）

## CD-08 Inclusion, Equitability, and Accessibility — Crosswalk (Fit/Gap)

| CD | 要件ID | 要件概要 | 出典（相対パス＋見出し） | 判定(Fit/Partial/Gap/N/A) | 備考 |
|----|--------|----------|---------------------------|---------------------------|------|
| CD-08 | IEA-6.1.1 | 公開UI/文書のWCAG 2.2 AA（JIS相当）適合 | docs/cd/CD-08-Inclusion-Equitability-and-Accessibility/CD-08-Inclusion-Equitability-and-Accessibility.md §6.1 | Partial | 適合宣言/監査手順の整備要 |
| CD-08 | IEA-6.2.1 | 中核フローの多言語/平易表現 | docs/cd/CD-08-Inclusion-Equitability-and-Accessibility/CD-08-Inclusion-Equitability-and-Accessibility.md §6.2 | Partial | 言語範囲/更新SLAの確定要 |
| CD-08 | IEA-6.2.2 | 低帯域/支援技術/オフライン代替 | docs/cd/CD-08-Inclusion-Equitability-and-Accessibility/CD-08-Inclusion-Equitability-and-Accessibility.md §6.2 | Fit | 実装方針ドラフトあり |
| CD-08 | IEA-6.2.5 | 非デジタル代替/代理提示（ガーディアンシップ）SOPの整備/公開 | docs/cd/CD-08-Inclusion-Equitability-and-Accessibility/CD-08-Inclusion-Equitability-and-Accessibility.md §6.2 | Fit | `CD-04` SLA, `CD-05` ガーディアン, `CD-07/09` と整合 |
| CD-08 | IEA-6.3.1 | アクセシブルな苦情受付とSLA | docs/cd/CD-08-Inclusion-Equitability-and-Accessibility/CD-08-Inclusion-Equitability-and-Accessibility.md §6.3 | Partial | チャネル/エスカレーション詳細要 |
| CD-08 | IEA-6.4.1 | IEAポリシー/適合/改善計画の公開 | docs/cd/CD-08-Inclusion-Equitability-and-Accessibility/CD-08-Inclusion-Equitability-and-Accessibility.md §6.4 | Partial | KPI/公開頻度の確定要 |
| CD-08 | IEA-7.1.1 | KPI: 多言語カバレッジ（定義/式/目標≥95%/月次/責任） | docs/cd/CD-08-Inclusion-Equitability-and-Accessibility/CD-08-Inclusion-Equitability-and-Accessibility.md §7.1 | Fit | 年次公開（§6.4）連動 |
| CD-08 | IEA-7.1.2 | KPI: a11y回帰（重大=0, 軽微≤3/リリース） | docs/cd/CD-08-Inclusion-Equitability-and-Accessibility/CD-08-Inclusion-Equitability-and-Accessibility.md §7.1 | Fit | 付録13.3チェック準拠 |
| CD-08 | IEA-7.1.3 | KPI: 苦情SLA達成率（≥90%） | docs/cd/CD-08-Inclusion-Equitability-and-Accessibility/CD-08-Inclusion-Equitability-and-Accessibility.md §7.1 | Fit | `CD-04`のSLAと連動 |
| CD-08 | IEA-13.2-EIA | 付録: Equity Impact Assessment 最小様式 | docs/cd/CD-08-Inclusion-Equitability-and-Accessibility/CD-08-Inclusion-Equitability-and-Accessibility.md §13.2 | Fit | 重大変更時に実施/要旨公開（§6.4） |
| CD-08 | IEA-13.3-A11yChecklist | 付録: a11y自動/手動 最小チェックリスト | docs/cd/CD-08-Inclusion-Equitability-and-Accessibility/CD-08-Inclusion-Equitability-and-Accessibility.md §13.3 | Fit | 重大変更時のテストに使用（§6.1） |

相互参照（PD/他CD）:
- PD 6.9 原則、PD 6.10 一般要件、PD 6.11 変更管理
- CD-04（ガバナンス: 苦情/透明性/SLA）、CD-05（ビジネス: ガーディアン/サービス）、CD-06（UI技術/アクセシビリティ）、CD-07（個人情報/ログ）、CD-09（法務: 契約/SLA/DPA）

## CD-10 Extension Guide — Crosswalk (Fit/Gap)

| CD | 要件ID | 要件概要 | 出典（相対パス＋見出し） | 判定(Fit/Partial/Gap/N/A) | 備考 |
|----|--------|----------|---------------------------|---------------------------|------|
| CD-10 | EG-1.1 | 承認要件の定義 | docs/cd/CD-10-Extension-Guide/CD-10-Extension-Guide.md §5.1 | Fit | 基準項目網羅済み |
| CD-10 | EG-2.1 | 承認プロセス（体制/手順/基準/SLA） | docs/cd/CD-10-Extension-Guide/CD-10-Extension-Guide.md §5.2 | Fit | 公開レビューは推奨 |
| CD-10 | EG-3.1 | 登録項目（ID/版/状態/発効/管轄/URL） | docs/cd/CD-10-Extension-Guide/CD-10-Extension-Guide.md §5.3 | Fit | Trust Registryに登録 |
| CD-10 | EG-3.2 | 有効化/無効化の手順と通知猶予 | docs/cd/CD-10-Extension-Guide/CD-10-Extension-Guide.md §5.3 | Fit | 緊急無効化（MAY）定義 |
| CD-10 | EG-4.1 | 通知（対象/媒体/タイミング） | docs/cd/CD-10-Extension-Guide/CD-10-Extension-Guide.md §5.4 | Fit | PD 6.12/6.11 と整合 |
| CD-10 | EG-3.5 | TRプロトコル準拠（検討/代替API要件） | docs/cd/CD-10-Extension-Guide/CD-10-Extension-Guide.md §5.3 | Partial | 実装時にプロトコル選定/互換API仕様化が必要 |
| CD-10 | EG-3.6 | 認可クエリ回答能力（Issuer×Credential） | docs/cd/CD-10-Extension-Guide/CD-10-Extension-Guide.md §5.3 | Fit | Yomaベンチマークと整合 |
| CD-10 | EG-4.4 | 認証済み通知と証跡アーカイブ | docs/cd/CD-10-Extension-Guide/CD-10-Extension-Guide.md §5.4 | Partial | 署名方式（DID/RSS署名）と保管SLAの定義要 |
| CD-10 | §9 | 事前告知の段階化（30d/7d） | docs/cd/CD-10-Extension-Guide/CD-10-Extension-Guide.md §9 | Fit | Sovrin慣行と整合（重大変更=30d） |

相互参照（PD/他CD）:
- PD 6.11/6.12（変更・拡張）、CD-03/04/06/07/09

## Gap Summary（Actionable）

- CD-06 Technical
  - TR-2.6 Status List 移行パス（Partial）
    - Next: 採用版（2021/2023）選定、発行/検証API変更点ドラフト、移行マイルストーン設定
  - TR-5.4 API SLO 指標/目標（Partial）
    - Next: 稼働率/P95/スループットの目標値と測定法をPD-OBJと整合、四半期レポート様式定義
  - TR-7.4 WCAG 適合レベル明記（Partial）
    - Next: 適合範囲（対象UI/文書）と監査方法（自動/手動）をCD-08にリンクして明記
  - TR-8.4 データポータビリティ実装（Partial）
    - Next: エクスポート形式（JSON/JWT/ZIP）と申請フロー定義
  - TR-9.1 実装プロファイル公開先（Partial）
    - Next: リポジトリ/恒久リンク（DID URL）決定、版管理運用

- CD-07 Information Trust
  - Third-Party 管理の契約整合/監査頻度（Partial）
    - Next: CD-09のDPA/SLA条項に標準監査頻度を追加
  - 可用性目標の数値化（Partial）
    - Next: 主要サービスごとに目標値/測定頻度を確定（CD-05/06連動）
  - 越境移転の体制確認テンプレ（Partial）
    - Next: 体制確認チェックリスト/台帳テンプレ作成
  - 外部送信規律の表示/SDK管理標準化（Partial）
    - Next: タグ/SDK審査手順と外部送信表示テンプレ作成
  - 教育/資格データのUI最小開示定義（Partial）
    - Next: 最小属性セットとUIパターンをCD-06/UXに追補

- CD-04 Governance
  - Resolved 2025-10-03: 苦情/紛争SLA・上訴詳細は [GR-5.5.1–5.5.3] で明文化（CD-09連動）

- CD-09 Legal
  - DPA 添付の具体化（Partial）
    - Next: Annex A（TOMs）、B（Sub-processors）草案作成、法域別差分
  - SLA 目標値/測定方法（Partial）
    - Next: 可用性/応答/復旧SLOと測定・報告手順確定（CD-05/06連動）
  - 準拠法/ADR 詳細（Partial）
    - Next: 管轄/仲裁条項の選択肢案を法務レビューへ付議
  - 法域別付録の充実（Partial）
    - Next: JP/EU から順次作成、更新運用定義

- CD-05 Business
  - SLA/料金/苦情CAPA/期限通知（Partial）
    - Resolved (KPI): 閾値/頻度/宛先/DID URL を明記（§5.2）
    - Next: 料金表案・年次見直し方針、失効/更新通知UX・運用の具体化、SLA目標値と測定方法の確定（§5A連動）

- CD-08 IEA
  - Resolved 2025-10-06: KPI定義（§7.1: 言語≥95%, 回帰0/≤3, 苦情SLA≥90%）, SOP要求（§6.2 非デジタル/代理提示）, 付録追加（§13.2 EIA, §13.3 a11y）
  - WCAG 2.2 AA 適合運用（Partial）
    - Next: 適合宣言、監査頻度、対象範囲、エビデンス保管
  - 多言語/平易文・苦情チャネル・透明性KPI（Partial）
    - Next: 言語範囲/SLA、苦情チャネル詳細、公開指標と年次公表スケジュール