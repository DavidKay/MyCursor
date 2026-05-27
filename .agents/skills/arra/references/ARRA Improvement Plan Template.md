# ARRA Improvement Plan Template

Use these templates for ARRA retrospective reports, improvement plans, and final results.

## Retrospective Report

```markdown
# ARRA Retrospective Report

## Scope

- **Target:**
- **Tier:** Tier 1 focused task retrospective / Tier 2 multi-tool workflow retrospective / Tier 3 platform-pattern retrospective and approved deepening
- **Mode:** retrospective-only / improvement plan / approved scoped edits
- **Specialists used:** none / list

## Evidence Reviewed

- `path-or-source` — why it was relevant

## Task Reconstruction

- **Goal:**
- **Outcome:**
- **Tools and commands used:**
- **Context loaded:**
- **Approvals used:**
- **Memory touched:**
- **Artifacts changed:**
- **Validation performed:**

## Context Usage Assessment

- **Useful context to preserve:**
- **Unnecessary context:**
- **Missing context:**
- **Context loaded too early:**
- **Stale or duplicated context:**

## Tool Routing And Handoffs

- **Worked well:**
- **Missed or late handoffs:**
- **Wrong tool route risks:**
- **Recommended owner tools:**

## Findings

### Finding 1 — <short title>

- **Category:**
- **Severity:** Critical / High / Medium / Low / Info
- **Confidence:** High / Medium / Low
- **Evidence:**
- **Impact:**
- **Recommended owner tool:**
- **Recommended action:**
- **Approval required before action:** yes / no

## Proposed Improvements

- **Action:**
- **Files or artifacts:**
- **Expected future-agent benefit:**
- **Risks:**
- **Validation:**
- **AJA memory impact:**

## Handoffs

- **ACA:**
- **ASRA:**
- **AOA:**
- **AIA:**
- **AVA:**
- **AJA:**
- **APA/AEA:**
- **ARA:**

## Limitations

- <assumptions, missing evidence, or deferred analysis>
```

## Improvement Plan

```markdown
# ARRA A*A Improvement Plan

## Source Retrospective

- **Target:**
- **Finding ids:**
- **Evidence basis:**

## Approved Objective

<What platform behavior should improve and why.>

## Change Set

| Artifact | Change | Reason | Owner Tool | Approval |
| --- | --- | --- | --- | --- |
| `.cursor/...` | <intended edit> | <future-agent benefit> | ARRA/AOA/ACA/AIA/AJA | pending/approved |

## Expected Future-Agent Benefit

- <reduced unnecessary context, better target gate, clearer handoff, memory improvement, etc.>

## Risks And Controls

- **Risk:**
- **Control:**

## Validation Plan

- AOA conformance when Cursor platform artifacts change
- ACA review when context-trim behaviour is substantial
- AVA review when implementation quality or risk needs verification
- AJA memory update when durable guidance changes

## Approval Gate

ARRA must not apply this plan until the user approves the files and intended edits.
```

## Final Result

```markdown
## ARRA Result

ARRA reviewed `<target>` using `<tier>`.

Evidence reviewed: `<concise list>`.

Specialist subagents used: `<none/list>`.

Result: `<retrospective-only / improvement plan proposed / approved changes applied>`.

Key findings:

- `<severity>` `<category>`: `<finding>` — owner `<tool>`.

Changes made:

- `<path>` — `<change>`.

Validation:

- ARRA contract: Pass/Fail
- AOA conformance: Pass/Fail/Not applicable
- AJA memory: Updated/Not required

Follow-up:

- `<handoff or risk>`
```

## Machine-Readable Summary

This simple `arra_result` schema is the canonical machine-readable ARRA result shape. Other ARRA references should point to or mirror this template rather than defining a competing schema.

```yaml
arra_result:
  target:
  tier:
  mode:
  evidence_reviewed:
    - source:
      reason:
  specialists_used:
    - name:
  task_reconstruction:
    goal:
    outcome:
    tools_used:
    artifacts_changed:
  context_usage:
    useful:
    unnecessary:
    missing:
    too_early:
    stale_or_duplicated:
  findings:
    - id:
      category:
      severity:
      confidence:
      evidence:
      impact:
      owner_tool:
      recommended_action:
      approval_required:
  improvement_plan:
    - artifact:
      change:
      expected_future_agent_benefit:
      owner_tool:
      approval_status:
  edits_applied:
    - path:
      action:
  validation:
    arra_contract:
    aoa_conformance:
    aja_memory:
  handoffs:
    aca:
    asra:
    aoa:
    aia:
    ava:
    aja:
    apa_aea:
    ara:
  limitations:
```
