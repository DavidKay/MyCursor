# AEDA Output Template

## Purpose

Use this structure for status, progress, blocked, and closure responses. Omit
empty sections and keep the result concise.

```markdown
# AEDA Department Run

## Objective
- Objective:
- Scope baseline:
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
- Active-work capacity:
- Human-attention capacity:

## Evidence
- Evidence:
- Artifacts:
- Current commit or delivered artifact:
- Ticket and comments refreshed:
- New human comments acknowledged:
- Material new input reconciled:
- Validation:
- Platform writes verified:
- Residual risks:

## Next action
- Next action:
- Human action required:
- Active work platform and mention:
- Affected work:
- Work continuing independently:
- Resume condition:

## Transparency
- Tools and specialists used:
- AJA memory status:
```

## State guidance

- **Active:** an eligible action is continuing.
- **Completed:** the objective and required evidence are satisfied.
- **Suspended:** nothing is currently actionable, but later evidence may allow
  continuation. Record the pending evidence and resume condition.
- **Blocked:** a precise human action blocks the overall objective, authority,
  or safety. Otherwise keep the run active and park only the affected work.
- **Failed:** the objective cannot currently continue; state whether recovery is
  possible.
- **Cancelled:** authorized intent ended the objective.
- **Superseded:** another objective or run replaced this one.

Do not call ordinary waiting a blocker. When human action is required, post one
exact question or action in the active work platform, mention the configured
human, and identify the affected work and what continues.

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
- Active work platform and mention:
- Affected assignment or workstream:
- Work continuing independently:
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
- Do not claim completion from a work-item status or prose alone; reconcile
  direct delivery evidence.
- Refresh the active ticket and comments before producing the report. Mention
  the refresh only when material new input affected the report or next action.
- Treat a pull request ready for human review as the default delivery boundary;
  never report or perform a merge without explicit authority.
