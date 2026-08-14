# AEDA Department Participation Contract

Version: 1.0  
Status: Canonical v1

## Purpose

This contract lets an A*A tool participate in an AEDA-managed department run without permanently loading AEDA doctrine or knowing every other tool and specialist.

A tool remains authoritative for the truthfulness of its bounded capability output. AEDA supplies department context, authority, budget, provider, and collaboration access, and remains responsible for accepting normalized coordination consequences. Owning output does not let a participant change its assignment, lifecycle, run generation, authority, claim, decision ownership, human gate, or closure.

`AEDA Ownership and Mutation Boundaries.md` is canonical for participant authorship, acceptance, supersession, persistence, and conflict handling.

## Participation modes

### Standalone

The tool runs with only its own doctrine. No AEDA obligations apply.

### Department-aware

The tool knows capability discovery and consultation are available, but it is not responsible for progressing the whole department run.

### AEDA-managed

The tool performs one bounded capability assignment inside a department run and must return either a non-terminal checkpoint report or, when the assignment ends, its one terminal handoff.

## Execution envelope

The normative field types, required/optional rules, identity namespaces, and invariants are defined by the `department_context` schema in `AEDA Core Record Schemas.md`. The compact delegation form is:

```yaml
department_context:
  schema_version: 1
  assignment_id:
  assignment_attempt_id:
  assignment_attempt_number:
  run_id:
  run_generation:
  work_id:
  parent_work_id:
  mode: department-aware | managed
  objective:
  capability_id:
  capability_provider_id:
  intent:
  expected_output:
  acceptance: []
  non_goals: []
  operational_provider_id:
  provider_record_id:
  correlation_id:
  authority_profile_id:
  delegated_authority:
    - action_id:
      scope_id:
      delegable:
  consultation_policy:
    enabled: true
    max_requests:
    max_participants:
    deadline:
    registry_snapshot_id:
    lookup_port: CapabilityRegistryPort
  required_evidence_refs: []
  supplied_evidence_refs: []
  claim_id:
  fencing_token:
  claimed_at:
  lease_expires_at:
  idempotency_key:
```

Include every REQUIRED field. Include OPTIONAL fields only when relevant to the delegated assignment. Do not attach the complete department graph or registry by default.

`assignment_id` is REQUIRED and immutable. It MUST be reused for non-terminal retries of the same bounded assignment and MUST correlate its claim, assignment-produced events, provider operations, evidence/artifacts, checkpoint reports, and terminal handoff where applicable. Every dispatch/reissue receives a unique `assignment_attempt_id` and exactly next `assignment_attempt_number`; before dispatch, AEDA persists the matching first-class `assignment_attempt` record with the envelope digest, generation, route, registry/authority bindings, and initial guard. The same attempt continues only while that envelope and retained claim remain current. Reacquisition after claim release, takeover, restart, or resume requires the next attempt. A new objective, materially changed assignment, capability-provider change, changed effective authority boundary, or any execution after terminal handoff receives a new `assignment_id`; it is not a retry.

`run_generation` identifies the safely reconstructed run generation that issued the envelope. It is also part of `ClaimGuard`. A participant MUST reject a cached envelope when its generation or attempt is not current. Generation identity does not replace claim validation, and a claim does not replace atomic proof that the canonical run remains `active` at that generation.

After resume, retaining an assignment id requires the same objective, capability, selected capability provider, expected output, and effective delegated authority. A changed registry route/provider or authority boundary is a new assignment even when the work item is unchanged.

For mutation-capable managed execution, `claim_id`, `fencing_token`, `claimed_at`, and `lease_expires_at` are supplied together after atomic acquisition or takeover in `native_atomic` or conforming `adapter_serialized` mode. They form the assignment's current claim guard. The participant MUST treat the fencing token as opaque, MUST NOT infer validity from local time, and MUST replace lease metadata only with a successful provider renewal result.

When claim safety is `advisory` or `none`, AEDA MUST NOT delegate assignment-produced mutation authority or supply a guard that purports to authorize writes. Managed and department-aware work in those modes is read/observe/recommend/manual-gate only. A visible marker, one observed worker, external single-process assurance, process-local lock, native assignee, or manual edit is not a claim guard.

## Participant obligations

An AEDA-managed tool must:

1. Stay inside the assigned capability, scope, authority, and non-goals.
2. Use supplied evidence before requesting duplicate discovery.
3. Request consultation when another capability would materially improve correctness or reduce uncertainty.
4. Express consultations as capability requests, not hard-coded peer calls.
5. Record assumptions and separate observed evidence from inference.
6. Avoid external mutations not permitted by the effective delegated action-and-scope intersection.
7. Return a structured checkpoint report for progress, partial, waiting, blocked, or no-action outcomes; return a terminal handoff only for completed, failed, cancelled, or superseded assignment outcomes.
8. Preserve idempotency and include mutation receipts where side effects occurred.
9. Report newly discovered work without silently expanding its own assignment.
10. List tools and specialists used.
11. Include the current `run_id`, `run_generation`, `claim_id`, `assignment_id`, and `fencing_token` on every assignment-produced provider mutation after acquisition, with expected `RunStatus: active`; never perform an unguarded fallback.
12. Stop starting mutations at the provider-declared renewal-window boundary. Renew through AEDA using the same claim and fence, and stop all writes on renewal ambiguity, expiry, revocation, stale-fence rejection, or lease loss.
13. Reconcile an ambiguous operation before retry. Reuse its idempotency key only for the identical material request; never use a fresh key to bypass an unknown result.
14. On resume, stop side effects and wait for AEDA to reconstruct provider state, advance the run generation, and reissue a new assignment attempt with a proven-active claim guard. A cached envelope, prior run generation, native assignee, or locally produced artifact does not restore lease authority.
15. Treat an assignment marked `stale` as non-mutation-capable. Continue only after receiving a current attempt envelope; if scope or provider changed, expect a new assignment rather than silently adopting the old one.
16. Separate proposal, execution, verification, approval, and persistence. Perform only the role delegated by the envelope; capability fit or provider access does not grant another role.
17. Never expand its own authority, budget, scope, assignment, claim, or lifecycle and never accept its own output as independent verification when separation is required.
18. Route every assignment-produced active-provider mutation through a canonical adapter request/result envelope with the exact delegated action/scope, target CAS when required, current claim guard, stable idempotency key, receipt, and reconciliation.
19. Submit normalized canonical intent only. Never supply `input.native`, provider SDK options, wire payloads, or mapping overrides. Treat redacted native response data only as adapter-observed evidence and never copy it into mutation input.
20. Refuse every assignment-produced mutation when the provider declares `advisory` or `none`, even if the participant believes it is the sole process. Request a precise manual gate or safe-provider alternative instead.
21. Treat direct/manual provider edits as external facts. Report them for AEDA reconciliation and do not silently overwrite them, encode a competing policy in native fields, or claim them as assignment side effects, receipts, checkpoints, or handoffs.
22. Treat adapter persistence as transport success only. A receipt proves the named effect; it does not approve a decision, evidence, verification, work completion, or run closure.
23. Return canonical ids for any requested human gate, but never author its approval. A gate resolution must be a separate first-class record from the authorized human/policy/system owner with exact authority and evidence.
24. On a lifecycle quiescence request or any `stale_generation`/`run_not_active` result, stop admitting new writes immediately and report every in-flight operation/idempotency key. Do not publish a handoff, release a claim, or retry after closure unless a current active-generation envelope is issued.
25. For each invocation, return the exact concrete model identifier, start/end/duration, terminal outcome, retry relation, and only the token/cost telemetry actually exposed by the host or capability provider. Mark missing values unavailable; never infer them or imply that Cursor exposes billing/token telemetry.
26. Reference every corresponding immutable `invocation_usage` record from the checkpoint or terminal handoff. Usage telemetry reports execution facts only and MUST NOT select, recommend, escalate, or automatically route a model.

## Consultation behavior

A participant does not have to perform every concern itself.

It may request:

- product or customer-outcome clarification
- solution or enterprise architecture consultation
- implementation feasibility
- independent risk challenge
- test strategy
- security, performance, operability, release, or domain expertise

A consultation request does not automatically transfer ownership or change lifecycle state. It produces evidence, proposals, or objections for the current work. A consultation response is owned by its respondent; AEDA may consolidate it but MUST preserve provenance and dissent. Only a conformant decision record accepted by its authorized `decision_owner` becomes effective.

## Checkpoint and terminal report records

The normative schemas and complete disposition/status/claim matrix are in `AEDA Core Record Schemas.md` and `AEDA Work State and Event Model.md`. Participants MUST return references to canonical records rather than untyped embedded sketches.

A checkpoint report is non-terminal:

```yaml
checkpoint_report:
  schema_version: 1
  checkpoint_report_id:
  checkpoint_number:
  run_id:
  run_generation:
  work_id:
  assignment_id:
  assignment_attempt_id:
  capability_id:
  capability_provider_id:
  disposition: progress | partial | waiting | blocked | no_action
  resulting_assignment_status: active | partial | waiting | blocked
  claim_action: retain | release
  summary:
  completed_scope: []
  remaining_scope: []
  evidence_refs: []
  artifact_refs: []
  invocation_usage_refs: []
  mutation_receipt_refs: []
  blockers: []
  resume_condition:
  next_review_at:
  reported_by:
  reported_at:
```

A terminal handoff is final for the assignment:

```yaml
handoff:
  schema_version: 1
  handoff_id:
  run_id:
  run_generation:
  work_id:
  assignment_id:
  assignment_attempt_id:
  capability_id:
  capability_provider_id:
  disposition: completed | failed | cancelled | superseded
  summary:
  evidence_refs: []
  artifact_refs: []
  decision_refs: []
  assumption_refs: []
  consultation_refs: []
  invocation_usage_refs: []
  mutation_receipt_refs: []
  newly_discovered_work_ids: []
  residual_risks: []
  blockers: []
  recommended_next_capability_ids: []
  tools_and_specialists_used: []
  authored_by:
  recorded_at:
```

Reporting invariants:

- All assignment, attempt, generation, run, work, capability, and capability-provider identities MUST match the originating current execution envelope.
- Checkpoint numbers increase by exactly one. A checkpoint does not close the assignment, cannot use a terminal disposition, and cannot create approval or closure.
- `progress` retains the active claim. `blocked` and `no_action` release it. `partial` and `waiting` may retain it only for a bounded safe wait ending before the renewal-window boundary; otherwise they release it and state the resume condition.
- One assignment produces exactly one terminal handoff whose disposition exactly matches `completed`, `failed`, `cancelled`, or `superseded` assignment status. A retry reconciles to that handoff rather than publishing a competing terminal result.
- Checkpoints and handoffs are persisted through `assignment.report_checkpoint` and `assignment.close` (or an atomic run lifecycle operation), returned by `record.get/list`, and included in every complete provider snapshot for the run; an assignment projection or event naming a missing report makes reconstruction incomplete.
- Every external mutation MUST have a referenced mutation receipt. An ambiguous operation is reported as a blocker or residual risk with reconciliation evidence, never as a completed mutation.
- Every invocation included in the reported interval MUST have a referenced usage record matching the run, assignment, attempt, capability provider, concrete member, and effective instance. Missing token or cost telemetry remains explicit in that record and does not prevent truthful assignment reporting.
- Every assignment-produced mutation receipt MUST record the current run id/generation and claim guard. A receipt under a stale generation, closed run, stale/expired/incomparable fence, or different assignment is conflicting evidence and cannot support `completed`.
- `completed` means the bounded assignment completed; it does not imply work or run completion.
- Newly discovered work is reported by id and does not silently expand the assignment.
- The participant owns the truthfulness and provenance of its report content; AEDA owns whether its proposals, evidence, artifacts, and status implications are accepted into normalized run coordination. AEDA may author cancellation or supersession handoffs when it performs the authorized control-plane transition and preserves participant output separately.
- A terminal handoff closes only the bounded assignment. It cannot approve independent verification, resolve a human gate, supersede an authorized decision, or publish run closure.

The participant submits its report through the operational provider's atomic assignment reporting path while the run remains `active` at the envelope generation and the claim remains active. `assignment.report_checkpoint` atomically persists the checkpoint, mapped non-terminal status, declared claim retain/release action, event, receipt, and idempotency result. `assignment.close` atomically persists the one terminal handoff, matching terminal status, claim `completed` for completed work or `released` otherwise, terminal event, receipt, and idempotency result. The participant MUST retain returned native versions and receipts so reconstruction can prove the exact effect. If the generation closes or the lease is lost first, local output is candidate evidence only; AEDA decides whether a current-generation successor attempt can adopt it. The stale participant MUST NOT publish a report or release another holder's claim.

Completed, failed, cancelled, and superseded assignments are terminal. A resumed run never edits or reopens their handoffs. Partial, waiting, blocked, and no-action checkpoints remain resumable only while the assignment has no terminal handoff. Further work after a terminal result uses a new assignment id and links it through the work graph or supersession metadata.

## Blocked result

A participant is blocked only when it cannot truthfully complete the assignment because required authority, evidence, capability, provider access, or manual action is unavailable.

It must publish a `blocked` checkpoint report and record:

- what completed
- exact blocker
- attempted alternatives
- state already mutated
- evidence required to resume
- recommended next capability or human action

## Independence

When independent review is required:

- use a separate agent instance and context
- do not treat an authoring agent's self-review as independent evidence
- provide the reviewer the same work scope and relevant artifacts
- preserve dissent and do not rewrite reviewer output into false agreement
- keep approval with the named decision owner or human gate owner; an independent verifier may recommend acceptance but does not acquire approval authority unless explicitly granted

The author/executor MUST NOT select a native provider field, adapter success, self-authored test, or its own handoff as a substitute for independent verification.

## Context economy

Department participation must remain lightweight:

- load only the assigned tool doctrine
- discover specialist manifests on demand
- pass evidence references instead of repeated transcripts
- return compact structured handoffs
- do not preload all department rules for ordinary standalone work
