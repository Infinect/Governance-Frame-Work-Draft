---
title: 英語翻訳プロジェクト計画書 (English Translation Project Plan)
version: 0.1
status: Draft
owner: Project Lead
last_updated: 2025-11-05
---

## 1. 目的 / Objectives

- 最終提出に向け、既存ドキュメント一式を高品質な英語版として整備する。
- 原文の意図・法的/規範的なニュアンスを損なわず、用語・スタイルを統一する。
- 翻訳成果物の保守容易性（リンク整合性、差分管理）を確保する。
- 原文（日本語）の最終版を先にクリーン化し、翻訳の原本とする。

## 2. 成果物 / Deliverables

- 日本語クリーン最終版（PD/CD：内部メモ・レビュー記述を除去した確定版）
- 英語版 Markdown ファイル（原文と同階層に `-en.md` サフィックスで並置）
  - 例: `CD-09-Legal-Agreements.md` → `CD-09-Legal-Agreements-en.md`
- CD に含まれる付録・添付のうち最終成果物に含めるもの（`-en.md`）
- 翻訳スタイルガイド（`docs/translation/style-guide-en.md`）
- 用語集（JP→EN 対応、`docs/translation/glossary-jp-en.md`）
- 品質チェックリスト（`docs/translation/qa-checklist.md`）

## 3. 範囲 / Scope

### 3.1 翻訳対象（Must / Should）

- Must: PD と CD（最終成果物に限定）
  - PD: `docs/primary/Primary-Document.md`, `docs/primary/controlled-documents.md`
  - CD: `docs/cd/**/CD-XX-*.md` のメインファイル（CD-02〜CD-10）
- Should: なし（範囲を最終成果物に限定）

### 3.2 非対象 / Out of Scope（初期方針）

- PD 支援資料（`docs/primary/crosswalk.md`, `PD-ToIP-Compliance-Checklist.md`, `PD-ToIP-Gap-Report.md`）
- CD 付随資料（`guideline-conformance.md`, `references.md`, `guideline-extract.md`, `changelog.md`）
- `docs/guideline/terms-definitions/` の多数ファイル群：必要語のみ抽出・用語集で扱う
- `docs/templates/`, `docs/samples/`: 雛形・サンプルは原則除外
- `review/`, `plan/`: 翻訳成果物には含めず、内部作業用として維持
- `README.md`, `revised/*`: 提出物には含めない

必要に応じて範囲は段階的に拡張する（要承認）。

## 4. フォルダ構成・命名規則 / Structure & Naming

- 原文ファイルと同じディレクトリに英語版を `*-en.md` として並置
  - 例: `docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements-en.md`
- 添付・付録も同規則（例: `Consent_minimal-en.md`）
- 既存リンクは原文を維持しつつ、英語版間での相互リンクを追加（段階的に置換）
- テーブル・見出し番号は原文に合わせて整合

### 4.1 最終ディレクトリ構造（リポジトリ内）

```
docs/
  primary/
    Primary-Document.md               # JP（クリーン最終）
    Primary-Document-en.md            # EN
    controlled-documents.md           # JP（クリーン最終）
    controlled-documents-en.md        # EN

  cd/
    CD-02-Risk-Assessment-and-Mitigation/
      CD-02-Risk-Assessment-and-Mitigation.md
      CD-02-Risk-Assessment-and-Mitigation-en.md
    CD-03-Trust-Assurance-and-Certification/
      CD-03-Trust-Assurance-and-Certification.md
      CD-03-Trust-Assurance-and-Certification-en.md
    CD-04-Governance-Requirements/
      CD-04-Governance-Requirements.md
      CD-04-Governance-Requirements-en.md
    CD-05-Business-Requirements/
      CD-05-Business-Requirements.md
      CD-05-Business-Requirements-en.md
    CD-06-Technical-Requirements/
      CD-06-Technical-Requirements.md
      CD-06-Technical-Requirements-en.md
    CD-07-Information-Trust-Requirements/
      CD-07-Information-Trust-Requirements.md
      CD-07-Information-Trust-Requirements-en.md
    CD-08-Inclusion-Equitability-and-Accessibility/
      CD-08-Inclusion-Equitability-and-Accessibility.md
      CD-08-Inclusion-Equitability-and-Accessibility-en.md
    CD-09-Legal-Agreements/
      CD-09-Legal-Agreements.md
      CD-09-Legal-Agreements-en.md
      attachments/                    # 最終成果物に含める場合のみ
        Consent_minimal.md
        Consent_minimal-en.md
        DPA_minimal.md
        DPA_minimal-en.md
        SLA_minimal.md
        SLA_minimal-en.md
        CrossBorder_Checklist.md
        CrossBorder_Checklist-en.md
        ExternalTransmission_SDK_Standard.md
        ExternalTransmission_SDK_Standard-en.md
    CD-10-Extension-Guide/
      CD-10-Extension-Guide.md
      CD-10-Extension-Guide-en.md

  translation/
    style-guide-en.md
    glossary-jp-en.md
    qa-checklist.md

review/                                # 内部用（提出物から除外）
plan/                                  # 内部用（提出物から除外）
```

補足:
- ファイル名は原則原文名を保持し、英訳は `-en.md` を付与。
- 画像・図版が将来追加される場合は各ディレクトリに `assets/` を作成し `assets-en/` を並置。

### 4.2 提出パッケージ構成（生成物）

提出時には JP/EN を分離したスナップショットを作成する。

```
release/
  PD-CD-final-JP/
    primary/
      Primary-Document.md
      controlled-documents.md
    cd/
      CD-02-Risk-Assessment-and-Mitigation/CD-02-Risk-Assessment-and-Mitigation.md
      CD-03-Trust-Assurance-and-Certification/CD-03-Trust-Assurance-and-Certification.md
      CD-04-Governance-Requirements/CD-04-Governance-Requirements.md
      CD-05-Business-Requirements/CD-05-Business-Requirements.md
      CD-06-Technical-Requirements/CD-06-Technical-Requirements.md
      CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md
      CD-08-Inclusion-Equitability-and-Accessibility/CD-08-Inclusion-Equitability-and-Accessibility.md
      CD-09-Legal-Agreements/CD-09-Legal-Agreements.md
        attachments/  (必要な場合のみ)
          Consent_minimal.md
          DPA_minimal.md
          ...
      CD-10-Extension-Guide/CD-10-Extension-Guide.md

  PD-CD-final-EN/
    primary/
      Primary-Document-en.md
      controlled-documents-en.md
    cd/
      CD-02-Risk-Assessment-and-Mitigation/CD-02-Risk-Assessment-and-Mitigation-en.md
      CD-03-Trust-Assurance-and-Certification/CD-03-Trust-Assurance-and-Certification-en.md
      CD-04-Governance-Requirements/CD-04-Governance-Requirements-en.md
      CD-05-Business-Requirements/CD-05-Business-Requirements-en.md
      CD-06-Technical-Requirements/CD-06-Technical-Requirements-en.md
      CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements-en.md
      CD-08-Inclusion-Equitability-and-Accessibility/CD-08-Inclusion-Equitability-and-Accessibility-en.md
      CD-09-Legal-Agreements/CD-09-Legal-Agreements-en.md
        attachments/  (必要な場合のみ)
          Consent_minimal-en.md
          DPA_minimal-en.md
          ...
      CD-10-Extension-Guide/CD-10-Extension-Guide-en.md
```

リンク方針:
- JP パッケージ内リンクは JP のみ、EN パッケージ内リンクは EN のみに向ける（混在禁止）。
- リポジトリ内では JP↔EN の相互リンクを許容するが、提出物では言語内完結を原則とする。

### 4.3 アーカイブ方針 / Archiving Policy

- 原則: Git の履歴で十分にトレーサブル。重複コピーは作らない。
- 例外: 提出・監査要件や将来参照のために固定スナップショットが必要な場合のみ `archive/` に保存。
- 運用:

```
archive/
  2025-11-05_pre-clean/
    review/
    revised/
    plan/
    notes/
    README.md  # スナップショット理由・範囲・作成者・コミットハッシュ
```

- アーカイブ対象の例: 作業過程の参照ドキュメント、法務レビュー記述、ドラフト版、検討・比較用メモ。
- 非アーカイブ: PD/CD のクリーン最終版（`docs/` に常駐）。
- リリース ZIP は `release/` に生成し、必要に応じ `archive/` にハッシュ付で保全。

## 5. 手順 / Workflow

0) 日本語クリーン化（PD/CD）
   - 内部メモ・作業過程の参照・法務レビュー記述・TBD/要確認・ドラフト注記を除去
   - 必要なメタ情報は `review/` へ移設し、原文は公開可能な最終版に

1) ソース凍結・ブランチ作成
   - `translation/en` ブランチを作成し、対象ファイルを固定

2) 事前準備
   - 用語集ドラフト作成（既存 `CD-01_glossary.md`・ToIP用語を起点）
   - スタイルガイド策定（本計画内 8. 参照）

3) 第1翻訳パス（意味忠実・用語統一）
   - セクション単位で翻訳→セルフレビュー

4) QA パス1（機械的整合）
   - 用語・見出し・リンク・脚注・表・コードブロック・箇条書き書式の整合

5) SME/リーガルレビュー
   - 規範語（MUST/SHOULD/MAY）・法的表現・定義の正確性確認

6) QA パス2（修正反映・体裁統一）

7) 最終差分確認・承認
   - `main` へのマージ、提出パッケージ生成

## 6. 初期インベントリ / Initial Inventory（要確認）

以下は主要ターゲットの抜粋。詳細はリポジトリを参照。

### Controlled Documents（本体）

- docs/cd/CD-02-Risk-Assessment-and-Mitigation/CD-02-Risk-Assessment-and-Mitigation.md
- docs/cd/CD-03-Trust-Assurance-and-Certification/CD-03-Trust-Assurance-and-Certification.md
- docs/cd/CD-04-Governance-Requirements/CD-04-Governance-Requirements.md
- docs/cd/CD-05-Business-Requirements/CD-05-Business-Requirements.md
- docs/cd/CD-06-Technical-Requirements/CD-06-Technical-Requirements.md
- docs/cd/CD-07-Information-Trust-Requirements/CD-07-Information-Trust-Requirements.md
- docs/cd/CD-08-Inclusion-Equitability-and-Accessibility/CD-08-Inclusion-Equitability-and-Accessibility.md
- docs/cd/CD-09-Legal-Agreements/CD-09-Legal-Agreements.md
- docs/cd/CD-10-Extension-Guide/CD-10-Extension-Guide.md

### Primary Document（必須）

- docs/primary/Primary-Document.md
- docs/primary/controlled-documents.md

### CD-09 添付（最終成果物に含まれる場合のみ）

- docs/cd/CD-09-Legal-Agreements/attachments/Consent_minimal.md
- docs/cd/CD-09-Legal-Agreements/attachments/DPA_minimal.md
- docs/cd/CD-09-Legal-Agreements/attachments/SLA_minimal.md
- docs/cd/CD-09-Legal-Agreements/attachments/CrossBorder_Checklist.md
- docs/cd/CD-09-Legal-Agreements/attachments/ExternalTransmission_SDK_Standard.md

### 参考（要検討）

- README.md
- revised/cd7.md, revised/cd9.md（英訳の反映・整合）
- review/*（提出物には含めない想定）

## 7. スケジュール / Schedule（ドラフト）

| フェーズ | タスク | 期間(目安) | 責任 | 出口基準 |
|---|---|---:|---|---|
| JPクリーン | PD/CD のクリーン化 | 2–4日 | Lead | 内部記述0/リンク整合 |
| 準備 | 用語集/スタイルガイド初版 | 2–3日 | Lead | 承認済みドラフト |
| 翻訳1 | CD-02〜CD-05 本体 | 5–7日 | 翻訳者A | セルフレビュー済み |
| 翻訳2 | CD-06〜CD-10 本体 | 5–7日 | 翻訳者B | セルフレビュー済み |
| PD | Primary-Document/controlled-documents | 2–3日 | 翻訳者 | セルフレビュー済み |
| QA1 | 機械的整合/リンク修正 | 2–3日 | QA | 重大指摘0 |
| SME | 専門レビュー/リーガル | 3–5日 | SME/Legal | ブロッカー解消 |
| QA2 | 再修正/最終整形 | 2–3日 | QA | DOD満たす |

実日程は提出期限に合わせて調整。

## 8. スタイルガイド（要点） / Style Guide

- 言語: 英語（US）
- 見出し: 原文の階層・番号を保持
- 規範語: RFC2119/8174（MUST/SHOULD/MAY 等）を正確に
- 用語: ToIP/SSI 固有語は用語集に基づき一貫
- 法的文言: 日本法/国際標準の表現に留意し直訳を避ける
- 箇条書き: 箇条書きレベルと句読点の統一（末尾ピリオド方針など）
- 表・コードブロック: 書式崩れ防止。幅・改行を調整
- 引用・注記: 原文ニュアンスを保持、訳注は必要最小限

## 9. 用語管理 / Terminology

- `docs/translation/glossary-jp-en.md` を単一のソース・オブ・トゥルースに。
- 原文の `CD-01_glossary.md`・ToIP資料・既存レビューから初期収集。
- 新出語は翻訳前に用語集へ追記・合意形成。

## 10. 品質保証 / Quality Assurance

チェックポイント（抜粋）:

- 内部メモ・レビュー記述・TBD/要確認・ドラフト注記の排除（0件）
- 用語の一貫性（用語集準拠）
- 見出し・番号・参照の整合
- 表・箇条書きの体裁/改行
- 相互リンク/外部リンクの有効性
- 規範語・法的表現の適切性
- 誤字脱字・不自然な語順の解消
- メタデータ（タイトル、バージョン、日付）の更新

## 11. レビュー・承認フロー / Review & Approval

1) 翻訳者セルフチェック → 2) QA チェック → 3) SME/リーガル承認 → 4) 最終承認

承認は PR レビューで記録し、指摘は Issue に紐付けて可視化。

## 12. リスクと対策 / Risks & Mitigations

- 用語ばらつき → 初期用語集の確立と強制適用
- 規範・法的ニュアンス欠落 → SME/リーガルの早期関与
- スケジュール遅延 → 並行実施と優先順位づけ、範囲段階化
- リンク崩れ → CI/スクリプトによるリンク検査、相対パス統一

## 13. 完了の定義 / Definition of Done

- 対象ファイルに `-en.md` が揃い、全項目 QA 合格
- 承認フロー完了（レビュー記録あり）
- 目次・相互リンク・外部参照が有効
- 提出パッケージが要求仕様を満たす
- 日本語基準文書（PD/CD）がクリーン化済みである

## 14. 次アクション / Next Actions

- 用語集・スタイルガイド雛形を作成
- 範囲確定（PD + CD のみ）
- PD/CD の日本語クリーン化を先行
- CD-09, CD-07 から翻訳着手（重要度・公開性が高いため）
- 翻訳ブランチ作成と対象ファイルの列挙確定


