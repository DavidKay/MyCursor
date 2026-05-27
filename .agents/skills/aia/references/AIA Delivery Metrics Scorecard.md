# AIA Delivery Metrics Scorecard

Version: 1.0  
Status: Optional Runtime Telemetry  
Purpose: To track AIA implementation efficiency, quality, and honesty over time.

---

## 1. Minimal Scorecard Fields

For each AIA run capture:
- `run_id`
- `tier` (1/2/3)
- `delivery_mode` (narrow|standard|broad|staged)
- `specialists_selected_count`
- `specialists_used_count`
- `companion_work_items_identified`
- `staged_delivery_used` (true/false)
- `open_risks_count`
- `ava_handoff_level` (0/1/2/3)
- `claimed_complete` (true/false)
- `explicit_partial_completion` (true/false)

Optional:
- `human_acceptance_rate`
- `follow_on_tasks_created`
- `post-implementation defect escapes`

---

## 2. Derived Quality Signals

Recommended derived metrics:
- **Specialist discipline ratio:** `specialists_used_count / specialists_selected_count`
- **Companion-work sensitivity:** `companion_work_items_identified / specialists_used_count`
- **Staging honesty rate:** `explicit_partial_completion / staged_delivery_used`
- **Risk transparency density:** `open_risks_count / specialists_used_count`

---

## 3. Guardrail Heuristics

Use these heuristics to detect drift:
- very high specialist counts on mostly Tier 1 runs: orchestration bloat
- repeated claimed-complete runs with later follow-on work: false completion bias
- very low companion-work identification on broad changes: shallow implementation framing
- low AVA handoff rate on obviously risky changes: implementation overconfidence

---

## 4. Optional Human-Facing Footer

```text
AIA Runtime Metrics
- Tier: <1|2|3>
- Delivery Mode: <mode>
- Specialists Used: <n>
- Companion Work Identified: <n>
- Open Risks: <n>
- AVA Handoff Level: <0|1|2|3>
```
