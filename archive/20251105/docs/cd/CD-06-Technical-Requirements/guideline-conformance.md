---
title: CD-06 Guideline Conformance Checklist
date: 2025-10-03
status: draft
---

本書は `CD-06-Technical-Requirements.md` の要件（TR-x.y）が、内部ガイドラインおよびサンプル実装と整合していることを確認するためのチェックリストである。記載の出典は相対パスで示す。

## 1. 内部ガイドライン整合
- [ ] RFC 2119/8174 の適用（1要件=1キーワード）: `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md` §5
- [ ] 相互運用義務（オプション未実装間の互換）: `docs/guideline/ToIP-Trust-Criteria-Matrix-Companion-Guide-V10-2021-10-19_reflow.md` §1
- [ ] TAF/TCM（基準/テスト/証拠/結論）整合: `docs/guideline/ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V10-2021-10-19_reflow.md` §4
- [ ] リスク・監査関連の整合: `docs/guideline/ToIP-Risk-Assessment-Companion-Guide-V10-2021-08-24_reflow.md`

## 2. 実装プロファイル（TR-9.1）
- [ ] プロトコル: DIDComm v2（OOB/IssueCredential/RequestPresentation）
- [ ] フォーマット: JWT VC（JWS）[MUST], SD-JWT VC [MAY]
- [ ] ステータス/失効: 現行=検証者サーバで確認, 移行=W3C Status List 2021
- [ ] DIDメソッド: 発行者=`did:prism`, 接続=`did:peer`
- [ ] アルゴリズムスイート: JWS=EdDSA(Ed25519)/ES256; Hash=SHA-256 以上; TLS=1.2+ AEAD
- [ ] テスト/適合文書: 相互運用テスト手順/合否基準の参照を公開

## 3. 証拠と評価頻度（CD-03整合）
- [ ] 鍵管理（TR-1.x）: ローテーション実行ログ/鍵台帳/アクセス監査（頻度: 月次）
- [ ] 署名/検証（TR-5.2, TR-5.7）: 検証ログ/非推奨alg拒否記録（四半期）
- [ ] 失効/ステータス（TR-2.5–2.7）: 確認リクエスト/応答サンプル、キャッシュ鮮度（月次）
- [ ] ロギング（TR-6.x）: 改ざん検知/保持/時刻同期（半期）
- [ ] 可用性（TR-5.4）: 稼働率/P95/スループットのレポート（月次）

## 4. サンプルとの照合
- [ ] vLEI: `docs/samples/vlei/*technical*` との差分評価（KERI/ACDC/SAID vs DIDComm/JWT VC）
- [ ] Yoma: `docs/samples/Yoma/*Technical*` のベンチマーク整合（WCAG, 監査, コード監査）
- [ ] Sovrin: `docs/samples/sovrin/*TAF*` の適用可能箇所の参照

## 5. トレーサビリティ
- [ ] TR と PD の相互参照（`docs/primary/Primary-Document.md` §6.9–6.11）
- [ ] Crosswalk の Fit/Gap 同期（`docs/primary/crosswalk.md`）
- [ ] 変更は `changelog.md` に追記し DID URL 等で版管理


