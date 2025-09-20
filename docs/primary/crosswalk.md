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
| Yoma Rules! | Inclusion/equity/accessibility requirements | CD-11 (IEA) | Partial | 新設CD-11として目録化。要件定義が必要 |
| Yoma Rules! | Transparency and accountability | PD 6.9-2; PD 6.10 | Full | 原則/一般要件に反映済み |
| Yoma Rules! | Complaint/dispute handling | PD 6.10 GR-06; CD-04 | Partial | 具体的SLA/手順はCD-04で定義要 |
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
- CD-11（IEA）: 包摂性・公平性・アクセシビリティの要求仕様（定義・測定・更新サイクル）を策定。

## Notes
- DID/LEI/URLなどの識別子はドラフト段階ではTBDを許容。PD v1.0で確定。
- 参照出典：`docs/samples/vlei/...`、`plan/phase1/benchmarks.md`。


