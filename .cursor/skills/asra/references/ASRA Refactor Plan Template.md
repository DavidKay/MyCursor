# ASRA Refactor Plan Template

Use this template for ASRA boundary reports, staged refactor plans, and final summaries.

## Boundary Report

```markdown
## ASRA Boundary Review

**Scope:** [Tier 1 targeted module / Tier 2 named subsystem or project / Tier 3 repository inventory and approved deepening]
**Target:** [project, subsystem, module, pipeline, workflow, folder, or boundary concern]
**Evidence reviewed:** [files, docs, tests, build files, memory, diffs, or user-provided context]
**Specialists used:** [list, or None]

### Current Responsibility Map

- **Owned responsibilities:** [summary]
- **Entry points:** [summary]
- **Integration points:** [summary]
- **Dependency direction:** [summary]
- **Tests and validation:** [summary]
- **Runtime/deployment constraints:** [summary]

### Future Agent Scope Reduction

- **Representative future tasks:** [tasks this boundary change should make cheaper or narrower]
- **Current likely agent scope:** [files/projects/folders/integration points an agent must inspect today]
- **Proposed likely agent scope:** [files/projects/folders/integration points an agent should inspect after the boundary change]
- **Rationale:** [why this reduces context without hiding necessary domain knowledge]
- **Acceptance note:** [what would indicate the future agent scope is smaller or clearer; detailed acceptance criteria may be deferred to the staged refactor plan]

### Findings

1. **[Severity] — [Finding title]**
   - **Category:** [mixed responsibility / hidden coupling / unclear ownership / unstable dependency direction / broad orchestration surface / data-contract leakage / deployment mismatch / test-boundary weakness / context-heavy navigation / missing integration contract / premature split risk]
   - **Confidence:** [High / Medium / Low]
   - **Evidence:** `[path]` and brief explanation
   - **Impact:** [why this increases context load, ambiguity, drift, or refactor risk]
   - **Recommendation:** [keep / clarify / modularize / extract / merge / invert / contract / test / defer]

### Proposed Target Boundaries

- **Boundary:** [name]
  - **Responsibility:** [what it owns]
  - **Integration contract:** [API/event/message/interface/schema/adapter]
  - **Depends on:** [dependencies]
  - **Used by:** [callers/consumers]
  - **Future agent scope:** [what future agents should inspect for tasks in this boundary]
  - **Tests:** [validation]

### Handoffs

- **AIA:** [needed / not needed, reason]
- **AVA:** [needed / not needed, reason; use AVA for final verification, not ASRA planning findings]
- **AJA:** [needed / not needed, reason]
- **APA/AEA:** [needed / not needed, reason]
- **ACA/AOA:** [needed / not needed, reason]

### Limitations

- [Evidence gaps, assumptions, or deferred questions.]
```

## Staged Refactor Plan

Use this before applying edits.

```markdown
## ASRA Refactor Plan

**Approved scope requested:** [summary]
**Target tier:** [Tier 1 / Tier 2 / Tier 3]
**Files or projects to change:** [paths]
**Files or projects intentionally not changed:** [paths or categories]

### Future Agent Scope Reduction

- **Representative future tasks:** [tasks this plan optimizes]
- **Current likely agent scope:** [current files/projects/folders]
- **Proposed likely agent scope:** [post-refactor files/projects/folders/contracts]
- **Acceptance criterion:** [how the team will know future agent scope is smaller or clearer]

### Target Architecture

- **Boundary:** [name]
  - **Owns:** [responsibilities]
  - **Exposes:** [contracts]
  - **Consumes:** [dependencies]
  - **Validation:** [tests/build/runtime checks]

### Refactor Phases

1. **[Phase title]**
   - **Action:** [clarify / modularize / extract / merge / invert / contract / test]
   - **Files:** [paths]
   - **Intent:** [why]
   - **Preserved behavior:** [what must not change]
   - **Integration impact:** [contracts/dependencies]
   - **Validation:** [tests/build/manual checks]
   - **Risk:** [risk and mitigation]

### Approval Request

Proceed with the scoped refactor plan?
```

## Final Summary After Edits

```markdown
## ASRA Result

Reviewed or changed: [summary]

Artifacts changed:

- `[path]`

Validation:

- Scope target: [Pass / Fail]
- Boundary plan followed: [Pass / Fail / Not applicable]
- Future agent scope reduction rationale: [Pass / Fail / Not applicable]
- Contracts accounted for: [Pass / Fail / Not applicable]
- Tests/build considered: [Pass / Fail / Not applicable]
- AVA review recommended: [Yes / No, reason]
- AJA memory: [Pass / Fail / Not applicable]

Specialists used: [list, or None]

AJA memory: [updated / not required / deferred, with paths]

Follow-up:

- [remaining work, or None]
```

## Compact Machine-Readable Summary

Use only when helpful.

```yaml
asra_result:
  scope:
  tier:
  target:
  evidence_reviewed:
    - path:
  specialists_used:
    - name:
  future_agent_scope_reduction:
    representative_tasks:
      - task:
    current_likely_scope:
      - path:
    proposed_likely_scope:
      - path:
    rationale:
    acceptance_note:
  current_boundaries:
    - name:
      responsibilities:
      integrations:
  findings:
    - severity:
      confidence:
      category:
      artifact:
      recommendation:
  target_boundaries:
    - name:
      owns:
      exposes:
      consumes:
  refactor_phases:
    - name:
      action:
      validation:
      risk:
  edits_applied:
    - path:
      action:
  memory:
    updated:
    paths:
  follow_up:
```
