# AEDA Output Template

## Purpose

Use this structure for status, progress, blocked, and closure responses. Omit
empty sections and keep the result concise.

```markdown
# AEDA Department Run

## Objective
- Objective:
- Current state: Active | Completed | Suspended | Blocked | Failed | Cancelled | Superseded

## Delivery view
- Clarification:
- Planning:
- Implementation:
- Verification:
- Testing:
- Release or delivery:
- Outcome validation:
- Durable memory:

## Consultation and decisions
- Consultations:
- Decisions:
- Meaningful dissent:

## Delegations and handoffs
- Active delegations:
- Progress updates:
- Completed handoffs:
- Newly discovered work:

## Evidence
- Evidence:
- Artifacts:
- Validation:
- Residual risks:

## Next action
- Next action:
- Human action required:
- Resume condition:

## Transparency
- Tools and specialists used:
- AJA memory status:
```

## State guidance

- **Active:** an eligible action is continuing.
- **Completed:** the objective and required evidence are satisfied.
- **Suspended:** nothing is currently actionable, but later evidence may allow
  continuation.
- **Blocked:** a precise human action is required.
- **Failed:** the objective cannot currently continue; state whether recovery is
  possible.
- **Cancelled:** authorized intent ended the objective.
- **Superseded:** another objective or run replaced this one.

Do not call ordinary waiting a blocker. When human action is required, state one
exact question or action.

## Compact progress update

```markdown
## AEDA progress
- Completed:
- Current:
- Evidence:
- Blocker:
- Next action:
```

## Blocked result

```markdown
## AEDA blocked
- Completed:
- Exact blocker:
- Alternatives attempted:
- Human action or evidence required:
- Continue when:
```

## Reporting rules

- Distinguish progress updates from terminal handoffs.
- A terminal assignment handoff does not close the overall run.
- Link evidence and artifacts where possible.
- Preserve meaningful disagreement.
- List tools and specialists used, or state None.
- State AJA memory status when repository implementation changed.
