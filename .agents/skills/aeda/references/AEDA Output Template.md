# AEDA Output Template

Version: 1.0  
Status: Canonical v1

## Purpose

Use this template for AEDA status and completed, suspended, blocked, failed, cancelled, or superseded closure responses. Keep human output concise; persist detailed operational state through the active provider.

## Required structure

```markdown
# AEDA Department Run

## Run
- Run id:
- Activation mode: Feature | Outcome | Resume
- Intrinsic run mode: Feature | Outcome
- Run generation:
- Activation attempt:
- Objective:
- Operational provider:
- Root work:
- Run status: Active | Completed | Suspended | Blocked | Failed | Cancelled | Superseded
- Closure disposition: None | Completed | Suspended | Blocked | Failed | Cancelled | Superseded

## Department status
- Current department loop state:
- Current delivery loop state:
- Work discovered:
- Work active:
- Work completed:
- Assignments stale/superseded:
- Assignment checkpoints:
- Assignment terminal handoffs:
- Work awaiting reconciliation:

## Capability activity
- Delegations:
- Consultations/councils:
- Decisions:
- Meaningful dissent:
- Tools and specialists used:

## Ownership and authority
- Material record owners/acceptors:
- Proposal/execution/verification/approval separation:
- Authority or independence limits:
- Ownership conflicts:

## Evidence and artifacts
- Evidence status:
- Artifacts produced:
- Validation performed:
- Residual risks or gaps:

## Provider activity
- Mutations:
- Mutation actors/receipts:
- Idempotency/reconciliation:
- Provider snapshot/watermark:
- External changes observed:
- External changes accepted, superseded, or conflicted:

## Next action
- Next eligible action:
- Human gate:
- Resume condition:

## Memory
- AJA memory status:

## Conformance
- Profile:
- Pack:
- Scenario results: Passed | Failed | Not run | Not applicable
- Evidence report:
- Certification status:
- Residual conformance limits:
```

## Section guidance

### Run

Identify the stable run, intrinsic mode, current generation, activation attempt, and operational-provider record. `Resume` is an activation mode, never a run status or intrinsic mode. Link the provider work item when available. Use `capability_provider_id` only for capability routing/delegation and `operational_provider_id` for provider-backed state.

If the invocation forked because objective/provider/scope changed, report both run ids and the fork reason. If resume failed before safe reconstruction, report that the generation did not advance and no delivery side effect was authorized.

### Department status

Summarize meaningful work state, not every internal event. Distinguish non-terminal assignment checkpoints (`progress`, `partial`, `waiting`, `blocked`, `no_action`) from terminal handoffs (`completed`, `failed`, `cancelled`, `superseded`). Distinguish work that is blocked from work that is simply waiting for external change.

### Capability activity

List invoked A*A tools and specialist agents. Report None when no specialists were used.

For consultations, state:

- question
- perspectives selected
- consultation tier/budget when material
- consolidated decision or unresolved dissent

### Ownership and authority

Report material ownership decisions rather than restating the full matrix. Identify:

- who proposed, executed, independently verified when required, approved/accepted, and persisted material effects;
- the authorized decision owner or human gate owner for contested/high-impact choices;
- any participant output retained only as candidate evidence;
- any ownership conflict that froze progression.

Do not imply that AEDA, an adapter, a provider field, or a participant acquired semantic authority merely by coordinating, persisting, or producing output.

### Evidence and artifacts

Separate:

- directly verified evidence
- inferred claims
- unavailable external acceptance

Do not claim delivery, release, deployment, or outcome validation without the corresponding artifact or provider evidence.

### Provider activity

List externally visible writes, actors, adapter operations, and their receipts or links. State when the run was read-only. Every AEDA-initiated active-provider mutation must use the canonical request/result path; do not report adapter persistence as policy approval.

For assignment reporting, name `assignment.report_checkpoint` or `assignment.close`, the resulting assignment status, and whether the claim was retained, released, or completed. Do not describe a checkpoint as a terminal handoff. Exactly one terminal handoff must be shown for each terminal assignment; it closes neither work nor run and grants no approval.

State whether reconstruction used a full, complete incremental, or best-effort snapshot; include the reconciliation status and opaque watermark when available. Preserve direct/manual provider edits as external facts and state whether each material edit was accepted, explicitly superseded through an authorized write, or left conflicted. A best-effort, conflicted, or indeterminate view MUST NOT be described as safely resumed.

### Next action

Use exactly one primary disposition:

- **Active:** an eligible action is continuing.
- **Completed:** objective and required evidence are satisfied.
- **Suspended:** no action is currently eligible, but future evidence/events may resume the run.
- **Blocked:** a specific human/manual/authority action is required.
- **Failed:** the generation cannot continue safely; say whether the recorded failure is recoverable.
- **Cancelled:** authorized intent ended the objective; the run cannot reopen.
- **Superseded:** a named successor run replaced this run; only the successor may progress.

If a human gate exists, state the exact question or action. Do not ask broad "what next?" questions.

Completed, suspended, blocked, and recoverable failed runs may progress only through safe reconstruction into a new generation. Cancelled and superseded runs require/identify a different run. Never imply that terminal work, assignments, consultations, decisions, claims, handoffs, receipts, reconciliations, or closure records were reopened.

A partial, waiting, blocked, or no-action assignment checkpoint may resume under the same assignment only when no terminal handoff exists and the bounded objective, work, capability provider, expected output, and authority boundary remain unchanged. State whether the current claim was retained; after claim release, restart, or resume, continuation requires a new assignment attempt and current claim. Any work after a terminal handoff requires a new assignment.

### Memory

State one:

- `AJA memory: Updated.`
- `AJA memory: Adequate.`
- `AJA memory: Not required.`
- `AJA memory: Unable to verify.`

AJA memory is durable repository context. Never report it as the source of live run, assignment, claim, authority, reconciliation, watermark, or closure state. A configured local-document provider remains separate from `/docs/memory/`.

### Conformance

Include this section only when conformance is being evaluated or reported. Use `AEDA Conformance Pack.md` and the machine-readable report schema.

- Name exactly one profile.
- Distinguish pack-validation evidence from subject-conformance evidence.
- Report future runtime, provider-adapter, and department end-to-end profiles as `Not certified` unless their required executable evidence exists.
- Link or identify the evidence-bearing report; do not infer a pass from prose review, fixture parseability, or provider transport success.
- State scenario counts and any scenario not run.

AEDA v1 ships doctrine and contracts only. The presence of normative fixtures does not certify a runtime engine or provider adapter.

## Compact progress update

For an intermediate provider update, use:

```markdown
## AEDA progress
- Run:
- Completed:
- Current:
- Evidence:
- Blocker/human gate:
- Next eligible action:
```

## Blocked or failed result

Add:

```markdown
## Recovery
- Last successful action:
- Mutations already made:
- Last complete snapshot/watermark:
- Current run generation:
- Resume keeps run or requires fork:
- Stale assignments/claims:
- Latest assignment checkpoints:
- Terminal assignment handoffs:
- Exact blocker:
- Alternatives attempted:
- Evidence or authority required:
- Resume instruction:
```

Never hide partial provider mutations or imply rollback without evidence.
