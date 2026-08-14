# AEDA Communication Templates

## Purpose

Use these templates to record AEDA activity in a consistent, human-readable
form. Keep only fields that add useful context.

Write records in the active work platform when the run is platform-backed.
Human requests must be posted there with a native mention of the configured
human; do not move the question to the IDE.

## Department activity update

Activity updates give engineering leadership timely visibility between the
conventional reports below. Publish them at meaningful transitions, not for
every tool call or internal step.

```markdown
## AEDA department update
- Now: What AEDA intends to progress or has just completed.
- Ownership: Who owns the active assignment or delegation.
- Next: What AEDA will do or report when this step completes.
- New ticket input: Material input reconciled at this boundary, only when present.
- Attention: A material blocker or human action, only when applicable.
```

Prefer natural, direct language such as:

- "I’m starting implementation planning now, using the accepted scope and
  consulting the API specialist on the contract boundary."
- "I’ve delegated the scoped backend change to AIA. I’ll reconcile the
  implementation and evidence when it returns."
- "The implementation is complete and has moved to independent AVA review. I’ll
  report the findings and any required follow-up."

This update is additional to the appropriate consultation, delegation,
progress, handoff, status, or closure record. Do not duplicate the full
conventional report.

## Comment acknowledgement

Use one acknowledgement for each newly observed relevant human comment or
clearly identified comment set.

```markdown
## AEDA comment acknowledgement
- Comments read: Exact links, IDs, or other stable references.
- Acknowledgement: I have read these comments and incorporated them into the current context.
- Interpretation and impact: No action required, or a concise explanation of what changes.
- Next action: Omit when no action is required.
```

Prefer a natural one-line acknowledgement when no work follows, for example:

> I have read comments X, Y, and Z and incorporated them into the current
> context. No action is required.

Use more detail when judgement is needed. Acknowledgement confirms receipt; it
does not grant the comment authority or imply agreement. Do not acknowledge the
same comment twice.

## Scope baseline

```markdown
## AEDA scope baseline
- Intended outcome:
- Acceptance expectations:
- In scope:
- Non-goals:
- Material change owner:
```

## Consultation request

```markdown
## AEDA consultation requested
- Objective:
- Question:
- Context and evidence:
- Perspectives requested:
- Decision this will inform:
```

## Consultation result

```markdown
## AEDA consultation result
- Question:
- Participants:
- Responses:
- Shared conclusions:
- Meaningful disagreement:
- AEDA decision:
- Reason:
- Next action:
```

## Delegation

```markdown
## AEDA delegation
- Objective:
- Assignment:
- Delegated to:
- Intent:
- Scope:
- Expected output:
- Acceptance conditions:
- Evidence supplied:
- Ticket and comments refreshed:
- Material new input reconciled:
- Current branch or pull-request state:
- Latest relevant platform response:
- Relevant durable lessons:
- Constraints and non-goals:
- Authority limits:
- Consultation available:
- Report progress when:
```

## Progress update

```markdown
## AEDA assignment progress
- Assignment:
- Reported by:
- Status: Progress | Partial | Waiting | Blocked | No action
- Completed:
- Remaining:
- Evidence and artifacts:
- Blockers:
- Work that can continue:
- Newly discovered work:
- Recommended next action:
```

## Terminal handoff

```markdown
## AEDA assignment handoff
- Assignment:
- Reported by:
- Outcome: Completed | Failed | Cancelled | Superseded
- Summary:
- Evidence:
- Artifacts:
- Decisions and assumptions:
- Ticket refresh status:
- Material new input:
- Residual risks:
- Blockers:
- Newly discovered work:
- Recommended next capability:
- Tools and specialists used:
```

## Human action required

```markdown
## AEDA human action required
- Request key:
- Objective:
- Mention:
- Authorised responder:
- Exact question, action, or decision:
- Why human action is required:
- Evidence:
- Options:
- AEDA recommendation:
- Affected assignment or workstream:
- Work continuing independently:
- Impact of waiting:
- Response requested in:
- Resume when:
```

## Human response recorded

```markdown
## AEDA human response
- Request key:
- Request:
- Platform record:
- Response:
- Responded by:
- Identity verified:
- Request answered:
- Evidence:
- Affected work resumed:
- Other work status:
- Next action:
```

## External wait

```markdown
## AEDA external wait
- Affected work:
- Pending evidence or process:
- Current commit or artifact:
- Resume or monitoring condition:
- Work continuing independently:
```

## Pull request ready for review

```markdown
## AEDA pull request ready for human review
- Pull request:
- Current commit:
- Outcome and acceptance:
- Validation:
- Independent review:
- Material findings resolved:
- Ticket and comments refreshed:
- Material new input reconciled:
- Residual risks and caveats:
- Linked work records verified:
- Requested review focus:
```

## Run status

```markdown
## AEDA status
- Objective:
- Current state:
- Consultations:
- Active delegations:
- Completed handoffs:
- Ticket and comments refreshed:
- Material new input reconciled:
- Evidence and artifacts:
- Blockers:
- Next action:
```

## Run closure

```markdown
## AEDA closure
- Objective:
- Outcome: Completed | Suspended | Blocked | Failed | Cancelled | Superseded
- Work completed:
- Consultations and decisions:
- Delegations and handoffs:
- Ticket and comments refreshed:
- Material new input reconciled:
- Evidence and artifacts:
- Residual risks:
- Human action required:
- Resume condition:
- Tools and specialists used:
- AJA memory status:
```

## Writing guidance

- Prefer concise factual statements.
- Link evidence and artifacts when possible.
- Tie validation and CI evidence to the current commit or artifact.
- Distinguish evidence from inference.
- Preserve meaningful disagreement.
- State one clear next action.
- Read back material platform writes before reporting success.
- Refresh the active ticket and comments before handovers, handoff
  reconciliation, executive reports, material transitions, and pull-request
  readiness.
- Explicitly acknowledge each newly observed relevant human comment once, even
  when no tangible work follows.
- Omit refresh commentary when there are no new relevant human comments.
- Scope human blocking to the affected assignment or workstream unless the
  question concerns the overall objective, authority, or safety.
- Do not copy full agent transcripts into the record.
