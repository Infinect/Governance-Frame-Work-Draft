---
title: CD Improvement Overview
date: 2025-10-06
---

## 目的
各 Controlled Document（CD-02〜CD-10）の改善ポイントを俯瞰し、短期の「Quick Wins」と中期の方針を整理する。

方針（適用範囲の明確化）:
- [ ] 本計画はまず CD-03, CD-04, CD-05, CD-06 を優先対象とする。
- [ ] CD-07, CD-09 は法務（弁護士）オーナー領域のため、現行ドラフトからの編集は行わない（レビュー連携のみ）。
- [ ] CD-08, CD-10 は現状の一般記述を維持し、精緻化は後段フェーズ。
- [ ] 各CDの改善時には、必ず内部ガイドライン（`docs/guideline/`）とサンプル（`docs/samples/` 内の `vlei/`, `sovrin/`, `Yoma/`）を照合し、規範文/根拠/用語/実装例が正しいかを個別精査する（参照と出典は `references.md` に反映）。
- [ ] 用語整合（`docs/CD-01_glossary.md` / `review/stakeholder-glossary.md`）はCD-07,09完成後の最終段階で行う。

## 実行順序（スタンドアローン）
以下の順にチェックリストを消化してください。各CDでは、役割別ビューの整備→ガイドライン/サンプル照合→出典追記→ID/RFC統一→changelog更新の順で進めます。

1) CD-03 Trust Assurance and Certification（TA）
2) CD-04 Governance Requirements（GR）
3) CD-05 Business Requirements（BR）
4) CD-06 Technical Requirements（TR）
5) 横断共通（全CD）
   - 要件ID/RFC統一／references統合／crosswalk同期／用語整合／ロール別ビューの最終整合

## 横断共通（全CD）
- [ ] 要件IDの付与/整備（例: RA-x.y/TA-x.y/GR-x.y/BR-x.y/TR-x.y/ITR-x.y/IEA-x.y/LA-x.y/EG-x.y）。
- [x] RFC 2119/8174統一（1要件=1キーワード）。
- [x] 出典統合（内部相対パス＋見出し、外部標準は版/日付併記）。
- [ ] エビデンス様式（想定証拠＋評価頻度）を各要件に追加（CD-03整合）。
- [x] 変更管理（`changelog.md`）をPD 6.11準拠で更新。
- [x] クロスウォーク同期（`docs/primary/crosswalk.md` の Fit/Gap を更新）。

- [x] ロール別著述方針（General + Issuer/Holder/Verifier の役割別ビュー）を CD-06/05/03/04 に反映。

## CD-02 Risk Assessment & Mitigation（RA）
- [x] 要件ID（RA-x.y）付与、評価/受入基準の定量化（閾値/責任者/頻度）。
- [x] リスク登録簿テンプレ（列定義/サンプル行）を本文/付録に格納、CD-03/06/07 へ双方向リンク。
- [x] DPIAトリガ（新規高リスク/越境/子ども）を明示、更新SLA設定。
- [x] 参照スケールの根拠を `references.md` に集約。
- [x] ガイドライン/サンプルの照合（`docs/guideline/ToIP-Risk-Assessment-*`, `docs/samples/vlei/*risk*`, `docs/samples/Yoma/*Risk*`）。
- [x] ガイドライン準拠サブドキュメントを `CD-02` フォルダに作成・格納。

## CD-03 Trust Assurance and Certification（TA）
- [x] 雛形文整理、要件ID（TA-x.y）付与。
- [x] TCM列仕様（基準/テスト/証拠/結論）の必須列明示。
- [x] LoAと独立性（利害相反管理）を明文化。
- [x] エビデンスに「評価頻度」「責任ロール」を追記。
- [x] 役割別TCMビュー（General/Issuer/Verifier/Holder）を維持。
- [x] ガイドライン準拠サブドキュメント（`guideline-conformance.md`）を `CD-03` フォルダに作成・格納。
- [ ] ガイドライン/サンプル照合（`ToIP-Trust-*`, `docs/samples/vlei/*trust*`, `sovrin/*TAF*`）。

## CD-04 Governance Requirements（GR）
- [x] 文書スケジュールと DID/DID URL による版管理（GR-x.y）を明確化。
- [x] 苦情/紛争SLA（受付/第一次回答/裁定）の数値規定。
- [x] 透明性指標（年次報告項目/公開範囲）を列挙。
- [x] 役割別ビュー（General/Issuer/Verifier/Holder）案の適用可否を検討。
- [x] ガイドライン/サンプル照合（ToIP Metamodel, `docs/samples/Yoma/*Governance*`, `vlei/*governance*`）。
- [x] ガイドライン準拠サブドキュメントを `CD-04` フォルダに作成・格納。
 - [x] サービスプロバイダー（委託先/再委託先）のScope/役割/フローダウン（`CD-09`/`CD-03`整合）を追記。

## CD-05 Business Requirements（BR）
- [x] KPIの数値化（発行成功率/検証成功率/SLA遵守率/苦情SLO）と報告頻度を明示。
- [x] サービスカタログ項目の固定（機能/責任/SLA/測定法/救済）。
- [x] 参照の整合（Yoma参照の `ocr`/`reflow` の混在整理）。
- [x] 役割別ビュー（General/Issuer/Verifier/Holder）の追加と要件割付。
- [ ] ガイドライン/サンプル照合（`docs/samples/Yoma/*Business*`, `vlei/*business*`）。
- [x] ガイドライン準拠サブドキュメントを `CD-05` フォルダに作成・格納。

## CD-06 Technical Requirements（TR）
- [x] 要件ID（TR-x.y）の維持と誤インデント修正（例: TR-8.4）。
- [x] 相互運用の選択肢（JWT VC, SD-JWT VC, Status List, DIDメソッド）を実装プロファイルで明確化。
- [x] 「監査・適合性評価」に想定証拠/評価頻度（TA整合）を追記。
- [x] セキュリティ項目にアルゴリズムスイートと鍵管理（ローテ/職務分離/HSM）の基準を明示。
- [x] 役割別ビュー（General/Issuer/Verifier/Holder）でTRを再配置（本文は現行番号を維持）。
- [x] ガイドライン/サンプル照合（`docs/guideline/ToIP-*`, `docs/samples/vlei/*technical*`, `Yoma/*Technical*`）。
- [x] ガイドライン準拠サブドキュメントを `CD-06` フォルダに作成・格納。

## CD-08 Inclusion, Equitability, and Accessibility（IEA）
- [x] 指標（多言語カバレッジ、a11y回帰件数、苦情SLA達成率）の定義を強化。
- [x] Equity Impact Assessment（重大変更時）の最小様式を付録で提示。
- [x] 非デジタル代替/代理提示の運用SOP参照を追加。
- [x] a11y自動/手動テストの最小チェックリスト追補。
- [x] ガイドライン準拠サブドキュメントを `CD-08` フォルダに作成・格納。

## CD-10 Extension Guide（EG）
- [x] 承認SLA（受付→決定→公開）、通知チャネル、ロールバック計画の明文化。
- [x] Trust Registry登録項目の最小セット固定と例示の整備。
- [x] 外部標準との整合性/差分表の必須化（SHOULD→MUSTへ格上げ検討）。
- [x] 承認プロセスのRACIとSLA数値（例: 受付3d/レビュー14d/決定7d）の追記。
- [x] ガイドライン準拠サブドキュメントを `CD-10` フォルダに作成・格納。



