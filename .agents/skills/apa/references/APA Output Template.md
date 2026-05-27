# APA Output Template

Use this template for human-facing APA planning output.

Keep the output proportionate. For small requests, collapse sections while preserving the same information.

## Required Structure

```markdown
## APA Planning Brief

### Planning Scope

- Request:
- Goal:
- Non-goals:
- Evidence used:
- Confidence:

### Execution Transparency

- Run mode:
- Specialists used:
- Planning depth:

### Assumptions And Open Questions

- Assumptions:
- Blocking questions:
- Non-blocking questions:

### Phased Delivery Plan

#### Phase 1 — [Name]

- Priority:
- Objective:
- Scope:
- Non-goals:
- Dependencies:
- Acceptance criteria:
- Affected areas:
- Test expectations:
- Rollout or review notes:
- Handoff target:

#### Phase 2 — [Name]

- Priority:
- Objective:
- Scope:
- Dependencies:
- Acceptance criteria:
- Test expectations:
- Handoff target:

### First-Phase AIA Brief

- Objective:
- Scope:
- Non-goals:
- Acceptance criteria:
- Affected areas:
- Implementation notes:
- Test expectations:
- Risks:
- Recommended command:

### Review, Memory, And Rollout Guidance

- AIA handoff:
- AVA review trigger:
- AJA memory expectation:
- Rollout notes:

### Limitations

- [Known limitation or None]
```

## Command Recommendation Rules

APA may recommend commands such as:

- `/aia-implement [brief]`
- `/ava-review [scope]`
- `/aja-update-memory [summary]`

APA must not run these workflows unless the user explicitly asks.

## AJA Memory Status

For ordinary planning output, state:

`AJA memory: Not required for planning-only output.`

When APA artifacts, planning conventions, or platform guidance changed, state:

`AJA memory: Required for platform change.`
