# AVA Review Metrics Scorecard
Version: 1.0  
Status: Optional Runtime Telemetry  
Purpose: To track AVA review efficiency and quality over time.

---

## 1. Minimal Scorecard Fields

For each review session capture:
- `review_id`
- `tier` (1/2/3)
- `specialists_invoked_count`
- `parallel_waves`
- `candidate_findings_count`
- `merged_count`
- `withdrawn_count`
- `contested_count`
- `final_findings_count`
- `duplicate_survival_count` (target: 0)
- `high_or_critical_final_count`
- `review_duration_minutes`

Optional:
- `human_acceptance_rate`
- `post-merge defect escape count` (if known later)

---

## 2. Derived Quality Signals

Recommended derived metrics:
- **Convergence ratio:** `final_findings_count / candidate_findings_count`
- **Merge efficiency:** `merged_count / candidate_findings_count`
- **Noise ratio:** `(withdrawn_count + duplicate_survival_count) / candidate_findings_count`
- **Risk density:** `high_or_critical_final_count / final_findings_count`

---

## 3. Guardrail Thresholds

Use these heuristics to detect drift:
- duplicate survival > 0: convergence failure
- final findings above tier hard cap without reasons: scope/economy failure
- very high noise ratio repeatedly: selection matrix needs tuning
- very low risk density with high volume: likely advisory clutter

---

## 4. Review Footer Template

Optional footer for human-facing output:

```text
AVA Runtime Metrics
- Tier: <1|2|3>
- Specialists Invoked: <n>
- Candidate Findings: <n>
- Final Findings: <n>
- Merged: <n>
- Withdrawn: <n>
- Contested: <n>
- Duplicate Survival: <n>
```
