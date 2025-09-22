# Guideline Extracts (MUST/SHOULD)

以下は CD-06 に反映した規範文の根拠抜粋（要約）。原文は各参照先を確認のこと。

1) RFC 2119/8174 の適用と大文字表記
- 規範用語は RFC 2119/8174 に従い、大文字で現れる場合のみ規範的（出典: `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md` §5.4）。
- 各規範文は一意識別子を付し、可能であれば機械可読参照（DID URL）を付与（同 §5）。
- 1規範文につき RFC キーワードは1つを原則（同 §5.2）。

2) オプション（MAY）に関する相互運用義務
- オプションを含まない実装は、それを含む実装と相互運用できる用意が必要（出典: `docs/guideline/ToIP-Trust-Criteria-Matrix-Companion-Guide-V10-2021-10-19_reflow.md` §1）。
- 逆に、オプションを含む実装は、含まない実装とも相互運用できる用意が必要（出典: `docs/guideline/ToIP-Trust-Assurance-and-Certification-Controlled-Document-Template-V10-2021-10-19_reflow.md` §4）。

3) リスクアセスメントとプライバシー配慮
- 規範文（MUST）はリスク緩和の手段であり、RAW/RA との往復参照が望ましい（出典: `docs/guideline/ToIP-Risk-Assessment-Companion-Guide-V10-2021-08-24_reflow.md` §2）。
- ToIP エコシステムではデータフロー感度、PbD/DPbD を考慮（同 §2）。

備考：DID Core 1.0、VC Data Model、DIDComm v2、W3C Status List 2021 は仕様参照として `references.md` に記載。
