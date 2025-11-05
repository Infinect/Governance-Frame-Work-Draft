# References

## Internal Guidelines
- `docs/guideline/ToIP-Risk-Assessment-Companion-Guide-V10-2021-08-24_reflow.md`
- `docs/guideline/ToIP-Governance-Metamodel-Specification-Companion-Guide-V10-2021-12-21_reflow.md`

## Benchmarks
- vLEI: `docs/samples/vlei/2023-12-15_vlei-egf-v30-risk-assessment_v12-final_reflow.md`
- Yoma: `docs/samples/Yoma/RiskAssessment_YomaRules_InterimGF_v1_Mar22docx_reflow.md`

## Assessment Scales and Thresholds (Centralized)
- Severity（1–5）: Negligible/Minor/Moderate/Major/Critical（主参照: Yoma §3.1、補助: vLEI Risk Assessment）
- Likelihood（1–5）: Highly Unlikely/Unlikely/Possible/Likely/Highly Likely（主参照: Yoma §3.1、補助: vLEI）
- Impact区分: Low/Low-Medium/Medium/Medium-High/High（Yoma/vLEI の区分を踏襲）
- 閾値例（推奨）:
  - High: Severity≥4 かつ Likelihood≥4、または Impact=High
  - Medium-High: Severity+Likelihood≥7 かつ いずれかが≥4
  - レビュー頻度の目安: High/Medium-High は四半期、その他は半期/年次

根拠文書に差異がある場合は、本CDの採用定義を優先する（CD-02 §5.2）。

### Worksheet Adaptation Note
- 本CDのスケール/区分は規範的ベースラインであり、各エコシステムのRAW/ワークシートに合わせた微調整（例：区分境界や命名の差異）は許容する。ただし相互運用のため、概念的対応関係（Severity/Likelihood の5段階、Impactの5区分）は維持すること。

## DPIA and Privacy Impact References
- GDPR Article 35（Data Protection Impact Assessment）
- ISO/IEC 29134:2017（Guidelines for privacy impact assessment）
- 参考: CD-07（Information Trust Requirements）および CD-09（Legal Agreements）との整合