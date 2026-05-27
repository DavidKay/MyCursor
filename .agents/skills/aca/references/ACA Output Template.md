# ACA Output Template

Use this template for ACA audit reports, trim plans, and final summaries.

## Audit Report

```markdown
## ACA Audit

**Scope:** [Tier 1 targeted artifact / Tier 2 named tool / Tier 3 platform inventory and approved deepening]
**Evidence reviewed:** [files, docs, memory, diffs, or user-provided context]
**Specialists used:** [list, or None]

### Findings

1. **[Severity] — [Finding title]**
   - **Category:** [duplication / contradiction / overloaded rule / misplaced doctrine / unclear trigger / boundary overlap / stale guidance / unnecessary always-on load / missing routing / missing preservation context]
   - **Confidence:** [High / Medium / Low]
   - **Evidence:** `[path]` and brief explanation
   - **Impact:** [why this increases context load, ambiguity, drift, or risk]
   - **Recommendation:** [keep / shorten / move / merge / remove / clarify / defer]

### Preservation Notes

- [Useful context that should remain and where it should live.]

### Recommended Trim Plan

- [Concrete next action.]

### Handoffs

- **AOA:** [needed / not needed, reason]
- **AIA:** [needed / not needed, reason]
- **AVA:** [needed / not needed, reason]
- **AJA:** [needed / not needed, reason]
- **ARA:** [needed / not needed, reason]

### Limitations

- [Evidence gaps, assumptions, or deferred questions.]
```

## Trim Plan

Use this before applying edits.

```markdown
## ACA Trim Plan

**Approved scope requested:** [summary]
**Files to change:** [paths]
**Files intentionally not changed:** [paths or categories]

### Planned Changes

1. `[path]`
   - **Action:** [shorten / move / merge / remove / clarify]
   - **Intent:** [why]
   - **Preserved context:** [what remains and where]
   - **Expected behavior change:** [none / clearer routing / reduced rule load / etc.]
   - **Risk:** [risk and mitigation]

### Validation

- [AOA conformance checks]
- [ACA rubric checks]
- [AJA memory update requirement]

### Approval Request

Proceed with the scoped trim plan?
```

## Final Summary After Edits

```markdown
## ACA Result

Onboarded or changed: [summary]

Artifacts changed:

- `[path]`

Validation:

- Skill: [Pass / Fail / Not applicable]
- References: [Pass / Fail / Not applicable]
- Commands: [Pass / Fail / Not applicable]
- Rules: [Pass / Fail / Not applicable]
- Specialists: [Pass / Fail / Not applicable]
- Integrations: [Pass / Fail / Not applicable]
- Documentation: [Pass / Fail / Not applicable]
- AJA memory: [Pass / Fail / Not applicable]

Specialists used: [list, or None]

AJA memory: [updated / not required / deferred, with paths]

Follow-up:

- [remaining work, or None]
```

## Compact Machine-Readable Summary

Use only when helpful.

```yaml
aca_result:
  scope:
  evidence_reviewed:
    - path:
  specialists_used:
    - name:
  findings:
    - severity:
      confidence:
      category:
      artifact:
      recommendation:
  edits_applied:
    - path:
      action:
  validation:
    skill:
    references:
    commands:
    rules:
    specialists:
    integrations:
    documentation:
    aja_memory:
  memory:
    updated:
    paths:
  follow_up:
```
