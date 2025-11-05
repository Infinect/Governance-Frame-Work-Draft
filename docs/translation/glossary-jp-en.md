---
title: JP↔EN Terminology Crosswalk (Single Source of Truth)
version: 0.1
status: Draft
last_updated: 2025-11-05
owner: Translation Lead
---

目的: 翻訳全体で用語の対応関係（日本語↔英語）を単一ソースで管理し、規範的定義は `docs/CD-01_glossary.md` の該当項目に委ねる。

運用ポリシー:
- 定義は `CD-01_glossary.md`（ToIP準拠）を正とする（本文定義の重複は避ける）。
- 本ファイルは「推奨表記」「同義語」「出典」「注記」を管理する。
- 翻訳時は本クロスウォークの「推奨表記（preferred）」を強制適用する。

凡例:
- preferred_en / preferred_jp: それぞれの推奨用語（本文の見出しや初出に使用）
- synonyms_*: 文中で許容される同義語（なるべく使用を抑制）
- anchor: `CD-01_glossary.md` 内の定義見出しアンカー

| id | preferred_en | preferred_jp | synonyms_en | synonyms_jp | source | anchor | notes |
|---|---|---|---|---|---|---|---|
| service-provider | service provider | サービスプロバイダー | issuance service provider; wallet provider; verification service provider | 発行サービスプロバイダー; ウォレットプロバイダー; 検証サービスプロバイダー | stakeholder-glossary | docs/CD-01_glossary.md#service-provider | 原則、Issuer/Verifier/Holder とは区別。自社DIDで責任を負う場合のみ当該ロールのPrincipalになりうる |
| issuer | issuer | 発行者 | issuers |  | CD-01 | docs/CD-01_glossary.md#issuer | 法務文脈で契約主体を指す場合は「Issuer Principal」を使用 |
| issuer-principal | Issuer Principal | 発行主体 |  |  | stakeholder-glossary |  | `issuer` + `principal` の組合せ概念（表記ルール） |
| holder | holder | 保持者 | holders |  | CD-01 | docs/CD-01_glossary.md#holder |  |
| verifier | verifier | 検証者 | verifiers |  | CD-01 | docs/CD-01_glossary.md#verifier | 契約主体は「Verifier Principal」 |
| verifier-principal | Verifier Principal | 検証主体 |  |  | stakeholder-glossary |  | `verifier` + `principal` の組合せ概念（表記ルール） |
| principal | principal | 法的主体／当事者 | principals |  | CD-01 | docs/CD-01_glossary.md#principal |  |
| agent | agent | エージェント | agents; digital agent (contextual) | デジタル・エージェント | CD-01 | docs/CD-01_glossary.md#agent | `digital agent` は必要に応じ区別 |
| wallet-provider | wallet provider | ウォレットプロバイダー | wallet service provider |  | stakeholder-glossary | docs/CD-01_glossary.md#service-provider | service provider の下位区分（参考） |

| appi | Act on the Protection of Personal Information (APPI) | 個人情報の保護に関する法律 |  |  | CD-07/CD-09 |  |  |
| special-care-personal-info | special care-required personal information | 要配慮個人情報 | sensitive personal information |  | PPC/APPI |  | PPC英訳に準拠（実務では “sensitive” も併記可） |
| security-control-measures | security control measures | 安全管理措置 |  |  | APPI |  |  |
| retained-personal-data | retained personal data | 保有個人データ |  |  | APPI |  |  |
| cloud-exception | cloud exception (APPI Guidelines) | クラウド例外 |  |  | APPI Q&A Q7-53 |  | 契約上のアクセス禁止＋適切なアクセス制御が条件 |
| telecom-act | Telecommunications Business Act | 電気通信事業法 |  |  | CD-07 |  |  |
| external-transmission-rules | external transmission rules | 外部送信規律 |  |  | Telecom Act |  |  |
| employment-security-act | Employment Security Act | 職業安定法 |  |  | CD-07 |  |  |
| e-signatures-act | Act on Electronic Signatures and Certification Business | 電子署名及び認証業務に関する法律 | Electronic Signatures Act |  | CD-07 |  |  |
| antimonopoly-act | Antimonopoly Act | 独占禁止法 |  |  | CD-07/CD-09 |  |  |
| abuse-superior-bargaining | abuse of superior bargaining position | 優越的地位の濫用 |  |  | JFTC |  |  |
| confidentiality | confidentiality (non-disclosure) | 秘密保持 | non-disclosure |  | CD-09 |  |  |
| subcontracting | subcontracting | 再委託 |  |  | CD-09 |  | 個人データ処理に限定する場合は subprocessing |
| subprocessing | subprocessing | 再委託（個人データ処理） |  |  | GDPR |  |  |
| dpa | Data Processing Agreement (DPA) | 個人データ取扱いの委託契約 |  |  | GDPR |  |  |
| sla | Service Level Agreement (SLA) | サービスレベル合意 |  |  | CD-09 |  |  |
| slo | Service Level Objective (SLO) | サービスレベル目標 |  |  | CD-09 |  |  |
| limitation-of-liability | limitation of liability | 損害賠償の上限 | liability cap |  | CD-09 |  |  |
| exclusions-of-liability | exclusions of liability | 免責 | disclaimer |  | CD-09 |  |  |
| termination-for-convenience | termination for convenience | 解約（任意解約） |  |  | CD-09 |  |  |
| termination-for-cause | termination for cause | 契約解除（債務不履行等） |  |  | CD-09 |  |  |
| antisocial-forces | exclusion of antisocial forces | 反社会的勢力の排除 |  |  | CD-09 |  |  |
| acceleration | acceleration (loss of the benefit of time) | 期限の利益喪失 |  |  | CD-09 |  |  |
| survival | survival | 存続条項 |  |  | CD-09 |  |  |
| notices | notices | 通知（連絡） |  |  | CD-09 |  |  |
| no-assignment | no assignment | 権利義務の移転禁止 |  |  | CD-09 |  |  |
| severability | severability | 分離可能性 |  |  | CD-09 |  |  |
| governing-law | governing law | 準拠法 |  |  | CD-09 |  |  |
| jurisdiction | jurisdiction | 管轄 | exclusive jurisdiction |  | CD-09 |  |  |

| gdpr | General Data Protection Regulation (GDPR) | EU一般データ保護規則 |  |  | CD-03/CD-07 |  |  |
| eidas | eIDAS Regulation (electronic IDentification, Authentication and trust Services) | eIDAS規則 |  |  | CD-03 |  |  |
| wcag | Web Content Accessibility Guidelines (WCAG) | ウェブコンテンツアクセシビリティガイドライン |  |  | CD-08 |  |  |
| jis-x-8341-3 | JIS X 8341-3 | JIS X 8341-3 |  |  | CD-08 |  | WebアクセシビリティJIS |

備考:
- 用語の追加・変更はPRでレビュー。CD-01の定義改変が必要な場合は別PRで先に反映。
- 翻訳者は本文に英語・日本語どちらを主要言語としても、対となる語が本表に存在することを確認すること。


