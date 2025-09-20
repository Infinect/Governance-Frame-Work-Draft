---
title: Primary Document (Draft v0.1)
date: 2025-09-16
---

6.1 イントロダクション（非規範）
- 本節は非規範（non-normative）である。RFC 2119/8174 のキーワードは使用しない。
- 本プライマリ・ドキュメント（PD）は、日本国内で運用される「職歴証明VC」エコシステムのガバナンスを定義する。
- 想定読者は、Issuer（在籍企業）、Holder（転職者）、Verifier（採用企業）、およびガバナンス/レジストリ運営者である。
- 参照の背景には、W3C Verifiable Credentials、OID4VCI/VP、Trust Registry の実践、および関連ベンチマークがある［脚注参照］。
- 参照資料（例）:
  - docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md
  - docs/guideline/ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V10-2021-10-19_reflow.md
  - docs/samples/Yoma/BusinessRequirements_YomaRules_InterimGF_v1_Mar22docx_ocr.md

6.2 用語と記法
- 用語と定義は、ToIP Governance Glossary および本プロジェクトの Glossary Controlled Document に整合させること。
  - 参照: docs/CD-01_glossary.md
- 本ドキュメントにおける規範的キーワードは次の文に従う: "The key words \"MUST\", \"MUST NOT\", \"REQUIRED\", \"SHALL\", \"SHALL NOT\", \"SHOULD\", \"SHOULD NOT\", \"RECOMMENDED\", \"NOT RECOMMENDED\", \"MAY\", and \"OPTIONAL\" in this document are to be interpreted as described in BCP 14 [RFC2119] [RFC8174] when, and only when, they appear in all capitals, as shown here."
- RFC 2119 キーワードは規範的に用いる場合、必ず大文字表記（ALL CAPS）とする。
- 将来的に ToIP CTWG の terms wiki 等の用語管理ツールを活用し、定義語へのリンク参照を整備する方針とする（本PDでは Glossary CD を正本とする）。

6.3 ローカライゼーション
- 公式言語は日本語とする。
- 便宜のため英訳を提供する場合があるが、差異が生じた場合は日本語版を正本とする。
- 翻訳の作成・更新責任は運営主体が負う。
- 言語タグは IETF BCP 47 に従い、日本語は "ja-JP"、英語は "en-US" とする。
- 翻訳の公開・更新は可能な限り各版（PD/CD）の公開と同時に行い、遅延する場合は注記する。差異が生じた場合は日本語版（ja-JP）を正本とする。

6.4 統括主体（Governing Authority）
- 正式名称: 株式会社Infinect
- 管轄: 日本
- 所在地: 〒271-0092 千葉県松戸市松戸1307-1 松戸ビル13F（出典: https://infinect-inc.jp/）
- 公開識別子（例：DID）: [tbd]
- 正式公開URL: https://infinect-inc.jp/
- 連絡先: contact@example.com（暫定）
- 公告/開示に関する基本方針: [tbd]
- LEI（該当時）: [tbd]←金融決済事業者領域の規定の為、削除で良いか？
- 本PDのDID URL: [tbd]
- 公開方針（推奨）:
  - ガバナンス用マイクロサイトに PD/CD の HTML と PDF を併載し、一括ダウンロード（ZIP）を提供する。
  - 版ごとの CHANGELOG と過去版への不変リンク（DID URL）を提供する。

6.5 運営主体（Administering Authority）
- 運営主体: 株式会社Infinect（当面）
- 主な責務（委任）: 参加者オンボーディング、Trust Registry 運用、監査、改定管理、コミュニケーション
- 監督関係: 統括主体に対して説明責任を負い、定期報告とレビューを行う。
- 役割分離: 統括主体は方針決定・承認、運営主体は日次運用・実装・報告を担う。相互の利害対立がある場合のエスカレーション経路を定める。
- 報告・監督: KPI/監査結果・インシデントを定期報告し、是正措置とフォローアップを追跡する。

6.6 目的（Purpose）
- 職歴確認プロセスのデジタル化・標準化により、リードタイム短縮と信頼性向上を実現する。
- 採用プロセスにおいて、信頼可能でプライバシー配慮かつ相互運用可能なVCを提供する。
- 透明性の高いガバナンスを確立し、企業および公的セクターでの採用を促進する。

6.7 適用範囲（Scope）
- 対象: VC の発行・提示・検証・失効/一時停止、Trust Registry の管理、監査プロセス
- 対象外（当面）: 給与明細、学歴VC、資格VC（将来拡張の可能性あり）
- 前提/依存: 個人情報保護法（APPI）等の日本法遵守、W3C VC の採用.OID4VCI/VPの採用[tbd]　
- 主要ロール: Issuer, Verifier, Holder/Wallet（Agent）Provider, Trust Registry Operator, Auditor
- 主要アーティファクト: DID/DID Document, Credential/Presentation プロファイル, Schema/Trust Registry エントリ, 監査ログ/証跡

6.8 目標（Objectives）

| 指標 | 目標値 | 測定方法 | 測定頻度 | 所管 |
|---|---|---|---|---|
| 職歴確認リードタイム | 初年度に50%以上短縮 | プロセス計測（開始→完了） | 月次 | 運営主体 |
| 検証成功率（初回） | 95%以上 | Verifier ログ | 月次 | 運営主体 |
| 再発行率 | 5%以下 | 発行/再発行記録 | 月次 | 運営主体 |
| Issuerオンボーディング期間 | 10営業日以内 | チケットSLA | 四半期 | 運営主体 |
| 可用性（営業時間帯） | 99.5%以上 | 監視メトリクス | 月次 | 運営主体 |
| インシデント初動 | SLO内に対応 | IR記録 | 月次 | 運営主体 |

- 測定期間と基準: ローンチ（月）を起点とし、各指標は初年度（12か月）を主たる評価期間とする。
6.9 原則（Principles）
- 本人同意と目的限定
- プライバシー・バイ・デザインとデータ最小化
- 相互運用性（W3C VCの活用。OID4VCI/VPの活用[tbd]）
- 透明性とアカウンタビリティ
- セキュリティ・バイ・デザインと相応の安全対策
- 参考: Principles of SSI（ToIP承認原則）

6.10 一般要件（General Requirements）

- 総則（Responsible Use と規制遵守）
  - 本エコシステムのインフラ・ポリシー・プロセスの利用は、責任ある利用の原則に従うものとし、MUST 安全性・公正性・説明可能性を確保する。
  - 関連法令（例: 個人情報保護法（APPI）、電子署名法、労働関連法）および適用ガイドラインの遵守を MUST 宣言し、該当要件を各CDで具体化する。

- 同意管理
  - Issuer/Verifier はデータ主体の明示的同意を取得し、MUST 記録・証跡化する。
  - 同意の撤回要求があった場合、SHALL 遅滞なく停止/削除等の措置を講じる。
  - 目的外利用は MUST NOT 行う。

- データ最小化と保持
  - 発行/検証に必要最小限の属性のみを MUST 収集・処理する。
  - 属性の必須/任意区分と保持期間を SHOULD 文書化し、公表する。
  - 期間満了後の削除/匿名化を MUST 実施する。

- セキュリティ
  - 秘密鍵管理、暗号化、脆弱性管理、インシデント対応SOPを MUST 整備・運用する。
  - 重大インシデント発生時は関係者への通知を SHOULD 行い、事後報告を MUST 残す。

- 監査可能性
  - 改ざん検知可能な監査ログを MUST 取得・保全し、アクセス統制を実装する。
  - 監査ログの保持年限と開示手続を SHOULD 規定する。

- 透明性
  - ガバナンス文書、方針、変更履歴を SHOULD 公開する。

- 参加者コンフォーマンス
  - Issuer/Verifier/Wallet/Trust Registry の最小実装要件を SHOULD 公表し、遵守を求める。

- 行動規範（Code of Conduct）
  - 参加者はハラスメント防止、利益相反管理、反競争的行為の禁止等を含む行動規範に MUST 同意し遵守する。
  - 行動規範違反の受付・調査・是正・再発防止の手順を SHOULD 文書化し公開する。

6.11 改定（Revisions）

- 版管理と識別
  - PD および各CDには Semantic Versioning（MAJOR.MINOR.PATCH）を MUST 適用する。
  - PD は DID で MUST 識別される（DID はローンチ時点で [tbd]）。
  - 各版は DID URL で MUST 識別される（W3C DID 1.0 のバージョニング構文に従う）。
  - 各承認版には不変の DID URL を SHOULD 付与する（安定版の参照用）。
  - 各版の CHANGELOG を MUST 作成し、相互参照可能に保守する。
  - 各改定には連番のリビジョン番号（整数）を MUST 付与する（内部管理用途）。

- DID/DID URL 方針（雛形）
  - 各リリースは DID ドキュメントに係留し、版別アーティファクトは DID URL のパス/クエリで解決可能とする。[tbd]
  - 安定版 DID URL は最新承認版に解決し、版別 DID URL は不変の履歴スナップショットに解決する。

- 変更管理フロー
  1) 提案（Proposal）: 変更案は目的/影響/互換性を含む書式で提出する（MUST）。
  2) レビュー（Review）: セキュリティ/プライバシー/相互運用性/ガバナンスの観点で評価（SHOULD）。
  3) 承認（Approval）: 最低2名の承認により可決（MUST）。
  4) 公開（Publication）: 版付与・DID URL更新・CHANGELOG反映（MUST）。
  5) 通知（Notification）: 影響範囲の関係者に周知（SHOULD）。

- 公開レビュー
  - 公開版に先立ち、少なくとも15日間の公開レビューを SHOULD 実施する。
  - 公開レビューの記録（コメント、回答、反映内容）を SHOULD 保存し、要約を公開する。

- 定期レビュー
  - PD および各CDは少なくとも年1回 MUST レビューされる。

- 緊急対応
  - 重大不具合は緊急修正を MAY 実施し、事後レビューと記録を MUST 行う。

6.12 拡張（Extensions）

- 申請要件
  - 拡張提案は目的、範囲、影響評価（セキュリティ/プライバシー/実装）、互換性方針を MUST 含む。

- 審査基準
  - セキュリティ、プライバシー、相互運用性、ガバナンスの適合性を SHOULD 評価する。

- 承認と公開
  - 承認済み拡張には版識別子を MUST 付与し、PD/CD との整合文書を SHOULD 添付する。
  - 公開後は DID URL または正本URLから一意に参照可能とする（SHOULD）。

- 通知と移行
  - 利害関係者への発効日・移行パス・非推奨/廃止予定の通知を SHOULD 行う。
  - 破壊的変更には適切な移行期間を SHOULD 設ける。
  - 承認済み拡張は Trust Registry/レジストリに MUST 登録し、発効/停止の状態を管理する。登録情報は DID/DID URL と整合すること。

6.13 コントロールド・ドキュメント目録（Schedule of Controlled Documents）

| ID | タイトル | 所在（リンク） | DID URL | 所管 | 変更頻度 | ステータス |
|---|---|---|---|---|---|---|
| CD-01 | Glossary | docs/CD-01_glossary.md | [tbd] | 運営主体 | Low | Draft |
| CD-02 | [tbd] | [link tbd] | [tbd] | [tbd] | [tbd] | [tbd] |
| CD-03 | [tbd] | [link tbd] | [tbd] | [tbd] | [tbd] | [tbd] |
| CD-04 | Governance Requirements | docs/templates/CD-04_governance-requirements_template.md | [tbd] | 運営主体 | Med | Template |
| CD-05 | [tbd] | [link tbd] | [tbd] | [tbd] | [tbd] | [tbd] |
| CD-06 | [tbd] | [link tbd] | [tbd] | [tbd] | [tbd] | [tbd] |
| CD-07 | [tbd] | [link tbd] | [tbd] | [tbd] | [tbd] | [tbd] |
| CD-08 | [tbd] | [link tbd] | [tbd] | [tbd] | [tbd] | [tbd] |
| CD-09 | [tbd] | [link tbd] | [tbd] | [tbd] | [tbd] | [tbd] |
| CD-10 | [tbd] | [link tbd] | [tbd] | [tbd] | [tbd] | [tbd] |

注: 体裁と適合はテンプレート `docs/templates/CD-XX_template.md` に従うこと。

[^benchmarks]: 参考ベンチマークには vLEI、SGF、Yoma の資料が含まれる。対応関係はドラフト進捗に応じて PD/CD の各節に注記する。


