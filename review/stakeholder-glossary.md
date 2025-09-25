---
title: Phase 4 Review Narrowed Stakeholder Glossary
date: 2025-09-25
status: draft
---

## 目的（Purpose）
- 法務レビュー向けに、用語のぶれを排除するための最小限の利害関係者用語集。
- 正本は `docs/CD-01_glossary.md`（以下「メイングロッサリー」）。矛盾時はメイングロッサリーを優先。

## 法務レビュー用ラベル（Legal labels）

| もともとの記載 | 変更後 | 説明 |
|---|---|---|
| 発行企業 | 発行主体（Issuer Principal; Issuerロールの責任主体） | Issuer（既出）＋Principal(既出)の組み合わせ |
| 保持者 | 保持者（Holder） | メイングロッサリーの定義どおり |
| 検証企業 | 検証主体（Verifier Principal; Verifierロールの責任主体） |Verifier(既出)＋Principal（既出）の組み合わせ |
| 技術提供者 | サービスプロバイダー（Service Provider） | 既存用語にないため新設|

## 方針（Direction）
- 既出の用語については`docs/CD-01_glossary.md`に従う必要がある。
- 可能な限り既存用語をそのまま利用、組み合わせて対応。
- 既存の用語に従うと下記のような区分がなされている。（詳細、原文は末尾）
    - 「発行者（Issuer） / 保持者（Holder） / 検証者（Verifier）」はロール（役割）。契約主体を指す言葉ではない。
    - 「Agent」はそのロールの主体（principal）に代わって動くソフトウェア実装（digital agent）であり、契約主体ではない。
    - 「Principal」はロールの主体（法的主体／当事者）を指す。企業等の当事者が該当し、法務表記では「Issuer Principal」「Verifier Principal」を用いる。
- 「Service Provider（サービスプロバイダー）」を新設する。これは他のPrincipalから委託を受けてIssuerやVerifier機能を担うAgentを提供するPrincipalであり、契約上の当事者（受託者）である。必要であれば、組み合わせで以下のように表現できる。
    - 発行サービスプロバイダー（Issuance Service Provider） 
    - ウォレットサービスプロバイダー（Wallet Service Provider）
    - 検証サービスプロバイダー（Verification Service Provider）
- 今回の法務検討範囲として、ガバナンス機関⇔サービスプロバイダーは含まず、サービスプロバイダー⇔ユーザー（発行企業、保持者、検証企業）間の契約関係のみを検討する。

## 用語（Terms）

### Role（ロール）〔既存〕
> Definition (verbatim): A defined set of characteristics that an `entity` has in some context, such as responsibilities it may have, `actions` (behaviors) it may execute, or pieces of `knowledge` that it is expected to have in that context, which are referenced by a specific role name.

- 日本語訳: あるコンテクストにおいて、そのエンティティが有する特性の定義済み集合（たとえば、そのコンテクストで有し得る責任、実行し得るアクション（振る舞い）、または有していることが期待される知識の断片）で、特定のロール名によって参照される。

### Principal（法的主体／当事者）〔既存〕
> Definition (verbatim): The `party` for whom, or on behalf of whom, an `actor` is executing an `action` (this `actor` is then called an `agent` of that `party`).

- 日本語訳: アクターが、そのパーティのために（またはそのパーティに代わって）アクションを実行する相手方となるパーティ（このとき当該アクターはそのパーティのエージェントと呼ばれる）。

### Agent（エージェント）〔既存〕
> Definition (verbatim): An `actor` that is executing an `action` on behalf of a `party` (called the `principal` of that `actor`). In the context of decentralized digital trust infrastructure, the term “agent” is most frequently used to mean a `digital agent`.

- 日本語訳: パーティ（そのアクターのプリンシパルと呼ばれる）に代わってアクションを実行しているアクター。分散型デジタル・トラスト基盤の文脈では、一般に「エージェント」はデジタル・エージェントを意味する。

### Issuer（発行者）〔既存〕
> Definition (verbatim): A `role` an `agent` performs to package and `digitally sign` a set of `claims`, typically in the form of a `digital credential`, and transmit them to a `holder`.

- 日本語訳: エージェントが遂行する役割で、通常はデジタル・クレデンシャルの形式で一組のクレームをパッケージ化してデジタル署名し、それらをホルダーに送信する。
- 実務注: 契約・名義・鍵管理に照らし「誰が発行の主張に責任を負うか」で決まる。職歴VCのデフォルトは前職企業が Issuer。
- 法務レビュー用: 発行企業を指すときは「発行主体（Issuer Principal）」と表記し、VCの `issuer` はロールの識別子（DID）である旨を契約で対応付ける。
- 参考: `docs/CD-01_glossary.md` の `issuer` 定義。

### Issuance（発行）〔既存〕
> Definition (verbatim): The `action` of an `issuer` producing and transmitting a `digital credential` to a `holder`. A `holder` may request issuance by submitting an `issuance request`.

- 日本語訳: 発行者がデジタル・クレデンシャルを作成してホルダーに送信する行為。ホルダーは `issuance request` を提出することで発行を要求できる。

### Holder（保持者）〔既存〕
> Definition (verbatim): A `role` an `agent` performs by serving as the `controller` of the `cryptographic keys` and `digital credentials` in a `digital wallet`. The holder makes `issuance requests` for `credentials` and responds to `presentation requests` for `credentials`. A holder is usually, but not always, a `subject` of the `credentials` they are holding.

- 日本語訳: エージェントが遂行する役割で、デジタル・ウォレット内の暗号鍵およびデジタル・クレデンシャルのコントローラとして機能する。ホルダーはクレデンシャルの発行リクエストを行い、クレデンシャルの提示リクエストに応答する。ホルダーは通常、保持しているクレデンシャルの主体だが、常にそうとは限らない。
- 法務レビュー用: 「保持者（Holder）」のまま使用。
- 参考: メイングロッサリー `holder`。

### Verifier（検証者）〔既存〕
> Definition (verbatim): A `role` an `agent` performs to perform `verification` of one or more `proofs` of the `claims` in a `digital credential` or other `verifiable data`.

- 日本語訳: エージェントが遂行する役割で、デジタル・クレデンシャルまたは他の検証可能データに含まれるクレームの証明の一つ以上を検証する。
- 法務レビュー用: 検証企業を指すときは「検証主体（Verifier Principal）」と表記。
- 参考: メイングロッサリー `verifier`。


### Verification（検証）〔既存〕
> Definition (verbatim): An `action` an `agent` (of a `principal`) performs to determine the `authenticity` of a `claim` or other data object. `Cryptographic verification` uses `cryptographic keys`.

- 日本語訳: プリンシパルのエージェントが、クレームまたは他のデータ・オブジェクトの真正性を判定するために行う行為。`cryptographic verification` は暗号鍵を用いる。


### Service Providers（サービスプロバイダー）〔新設〕
- 注記: 本レビュー用に新設した用語。メイングロッサリー（`docs/CD-01_glossary.md`）には未定義。
> Definition (review term): A `legal entity` (a `principal`) that, under a written agreement with one or more `principals` (e.g., an Issuer Principal, a Verifier Principal, or a Holder), provides technical and/or operational services that implement or support the `roles` of `issuer`, `verifier`, or `holder` via `software agents` or supporting systems. Unless expressly designated as the `principal` for a given role (e.g., by signing under its own DID and assuming liability), a service provider is not itself the `issuer`, `verifier`, or `holder`.

- 日本語訳: 1つ以上のプリンシパル（例: Issuer Principal／Verifier Principal／Holder）との契約に基づき、ソフトウェア・エージェントまたは支援システムを通じて Issuer／Verifier／Holder のロールを実装または支援する技術・運用サービスを提供する法的主体（プリンシパル）。特定のロールについて自らがプリンシパルとして明示的に指定され（例: 自社DIDで署名し責任を負う）ない限り、サービスプロバイダー自体は Issuer／Verifier／Holder ではない。

- 小区分（本レビューでは以下に限定）：
  - Issuance Service Provider（発行支援サービス提供者／発行プラットフォーム運営者）
    - 提供機能: 発行ワークフロー、鍵管理（必要に応じカストディ）、スキーマ、失効/ステータス配信、監査ログ。
    - 注意: Issuer とは区別。自社DIDで署名し主張責任を負う設計の場合のみ Issuer となる。
  - Wallet Provider（ウォレットプロバイダー）
    - 提供機能: 保持・提示UI、同意/外部送信表示、選択的開示、エクスポート/削除等。
  - Verification Service Provider（検証プラットフォーム運営者）
    - 提供機能: 提示要求、検証、ステータス確認、監査証跡、ルールエンジン。
  - Trust Registry / Status List Host（レジストリ/リストホスティング）
    - 提供機能: 発行者・スキーマ・ステータスの公開/配信、可用性・完全性の維持。

## 参照（References）
- メイングロッサリー: `../docs/CD-01_glossary.md`
- 関連: `../docs/cd/CD-09-Legal-Agreements/CD-09-Legal-Agreements.md`


