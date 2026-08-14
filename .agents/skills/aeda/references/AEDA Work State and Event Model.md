# AEDA Work State and Event Model

Version: 1.0  
Status: Canonical v1

## Purpose

AEDA uses a normalized model while keeping the active provider as the operational source of truth. Linear issues, Azure DevOps work items, and explicitly configured local operational documents may represent the same department concepts. A local repository is optional; ordinary repository files, `docs/epics/`, and AJA `/docs/memory/` are not AEDA provider state merely because they exist.

`AEDA Core Record Schemas.md` is normative for required/optional fields, types, enums, identity namespaces, compatibility, examples, and cross-record invariants. The shapes below are compact model views.

`AEDA Ownership and Mutation Boundaries.md` is normative for who may author, accept, supersede, and persist each record. Provider-native facts, normalized coordination acceptance, participant output, decisions, evidence, artifacts, human gates, and AJA memory retain separate owners.

## Core entities

### Activation attempt

Every feature, outcome, or resume invocation has one immutable `activation_attempt` record containing its provider trigger, actor, target, request, mode, effective provider permissions, and requested run identity where applicable. The attempt is retained even when activation or resume fails. Events and reconciliation link the attempt to its outcome; the attempt itself is never rewritten.

### Run

A department orchestration identity spanning one feature or outcome. `resume` is an activation mode that reconstructs this identity; it is not a run mode or run status.

```yaml
run:
  schema_version: 1
  run_id:
  mode: feature | outcome
  objective:
  operational_provider_id:
  root_work_id:
  status:
  run_generation:
  current_activation_attempt_id:
  registry_snapshot_id:
  authority_profile_id:
  budget_id:
  forked_from_run_id:
  fork_mode: superseding | parallel | historical
  parallel_fork_intent:
  superseded_by_run_id:
  created_at:
  updated_at:
  reconciliation_watermark:
```

### Work

```yaml
work:
  schema_version: 1
  work_id:
  run_id:
  provider_ref:
  type: outcome | epic | feature | story | task | defect | decision | consultation
  title:
  objective:
  status:
  owner:
  required_capabilities: []
  dependency_work_ids: []
  blocker_refs: []
  acceptance: []
  evidence_refs: []
  artifact_refs: []
  authority_profile_id:
  idempotency_key:
```

### Evidence and artifact

Evidence supports a claim. An artifact is a produced object such as a plan, diff, commit, test result, PR, release, deployment, or customer outcome.

Both use first-class canonical schemas. Evidence records kind, subject, claim, provenance, timestamps, confidence, and integrity when available. Artifacts record kind, stable URI, producer, timestamp, provider reference, supersession, and integrity when available. Assignment-produced records carry `assignment_id`.

### Consultation and decision

A consultation and each response are separate first-class records. They record the question, request, capability-provider participants, independent proposals, evidence/artifacts, consolidation, and unresolved dissent.

A decision records options, evidence, decision owner, authority, selected option, dissent, rationale, and supersession history.

### Assignment and attempt

An assignment is one bounded delegation identity. An assignment attempt is one dispatch or reissue of that same unchanged delegation.

```yaml
assignment:
  assignment_id:
  run_id:
  work_id:
  capability_id:
  capability_provider_id:
  status:
  created_generation:
  current_attempt_id:
  current_attempt_number:
  latest_checkpoint_report_id:
  terminal_handoff_id:
  superseded_by_assignment_id:
```

The same attempt may continue only while its envelope remains current, its claim is retained and active, and no generation boundary or dispatch interruption occurred. Process retry, reacquisition after a released claim, takeover, restart, or resume MUST issue a new `assignment_attempt_id` while retaining `assignment_id` only if the objective, work, capability, capability provider, expected output, and effective authority boundary are unchanged and no terminal handoff exists. A material change or any work after a terminal handoff is a new assignment, not another attempt.

Each attempt is a first-class immutable `assignment_attempt` record, not only an id in the current assignment projection. It captures the exact run generation, route, registry snapshot, authority profile and delegated grants, expected output, initial claim guard, idempotency key, and normalized envelope digest. Non-terminal progress remains in checkpoint reports, events, assignment status, and reconciliation. Terminal outcome remains in exactly one terminal handoff plus the matching terminal event/status.

### Checkpoint report and terminal handoff

A checkpoint report is an immutable non-terminal observation for one assignment attempt. It records progress, partial completion, waiting, a blocker, or no currently eligible action; it may retain a short-lived safe claim or deliberately release it according to the canonical matrix below. Multiple checkpoint reports are allowed, with monotonically increasing checkpoint numbers.

A terminal handoff is the single immutable outcome record for a terminal assignment. Its only dispositions are `completed`, `failed`, `cancelled`, and `superseded`, each exactly matching `AssignmentStatus`. It is not a work/run closure record and grants no approval, independent-verification acceptance, decision authority, or human-gate resolution.

### Human gate and approval

A `human_gate` is one precise immutable request naming the action, owner, required authority, reason/policy, evidence, and time. A `human_gate_resolution` is separate approval, denial, cancellation, supersession, or proof that the named manual action completed. Current gate status is derived from those records. Silence, deadline expiry, native status, adapter success, and AEDA inference are never approval.

### Claim or lease

A claim prevents uncontrolled duplicate execution while allowing stale work recovery:

```yaml
claim:
  schema_version: 1
  claim_id:
  run_id:
  run_generation:
  work_id:
  assignment_id:
  exclusivity_key:
  capability_id:
  capability_provider_id:
  claimant:
  claimed_at:
  expires_at:
  fencing_token:
  claim_version_token:
  idempotency_key:
  status: active | released | completed | expired | revoked | superseded
  ended_at:
  superseded_by_claim_id:
```

The core schemas define the normative transition matrix. Acquisition and takeover allocate a strictly increasing opaque fence for the exclusivity key; renewal retains that fence and advances the claim version. There is at most one active unexpired claim per key, and assignment-produced writes are valid only when the provider atomically commits them under a guard matching the canonical current `active` run id/generation, assignment, claim, fence, and lease.

## Lifecycle transition protocol

Lifecycle values are the separate canonical enums in `AEDA Core Record Schemas.md`. A transition is legal only when it appears below and its stated guard is satisfied.

Every accepted transition MUST:

1. start from a current provider snapshot and version token;
2. be explained by a `consistent` or `reconciled` reconciliation;
3. satisfy authority, budget, dependency, evidence, and claim guards;
4. use the domain's canonical compare-and-set operation rather than composing generic writes; and
5. publish its mutable projection, immutable event, receipt, and idempotency result at one operation commit point.

Run transitions have stricter specialized paths. `run.resume_generation` atomically binds the winning activation attempt, generation `N + 1`, registry/authority/budget records, complete prior-assignment dispositions, prior-generation claim retirements, generation invalidation, and `run.resumed`. `run.close` atomically binds assignment classification, claim retirement, run status, matching lifecycle event, closure disposition, generation invalidation, receipt, and idempotency result. `run.fork_publish` atomically publishes either predecessor supersession plus successor activation or one explicitly disjoint parallel successor. `run.transition` is reserved for a legal non-closing transition; it never substitutes for the other three.

The lifecycle operation owns one linearizable status/generation/version CAS. A native transaction or durable serialized commit-marker protocol may implement it, but canonical reads MUST never expose partial lifecycle state. Failure has no lifecycle effect. Ambiguity freezes the affected generation and is resolved only by the original operation/idempotency key and a complete reconstruction; generic repair writes are prohibited.

The proposing actor need not be the accepting actor. A participant, provider user, or adapter mapping may propose or expose a state change; only AEDA may accept its normalized coordination effect after applying record-domain ownership, authority, evidence, independence, claim, and reconciliation rules. Adapter persistence is not transition approval.

Any unlisted transition, cross-domain status, or transition based only on conversation memory is illegal. It MUST have no normalized lifecycle effect, return or record `invalid_request`, `conflict`, or `precondition_failed` as appropriate, and trigger reconstruction before a different request is formed. Illegal transitions never authorize side effects.

Consultation, evidence collection, and observation do not require a work-state transition unless the coordination marker itself changes.

### RunStatus transitions

| From | Legal targets | Guard |
|---|---|---|
| `active` | `active`, `completed`, `suspended`, `blocked`, `failed`, `cancelled`, `superseded` | `active → active` is only a successful resume/restart generation boundary; every closure target requires a closure reconciliation and disposition |
| `completed` | `active` | same objective and operational provider; fresh evidence invalidates or extends the completed snapshot; successful reconciliation; increment generation |
| `suspended` | `active`, `cancelled`, `superseded` | resume condition is satisfied for `active`; explicit authority is required for cancellation/supersession |
| `blocked` | `active`, `suspended`, `failed`, `cancelled`, `superseded` | exact blocker is resolved for `active`; closure semantics apply to other targets |
| `failed` | `active`, `cancelled`, `superseded` | failure is recoverable and reconstruction proves a safe next action for `active` |
| `cancelled` | none | terminal; further pursuit is a new run, optionally linked by `forked_from_run_id` |
| `superseded` | none | terminal; only the named successor run may progress |

`completed`, `suspended`, `blocked`, and `failed` close one generation. Every legal transition out of one of those statuses first performs safe resume reconstruction, preserves `run_id`, increments `run_generation`, and creates a new activation attempt—even when explicit authority immediately closes the new generation as cancelled/superseded or reclassifies it as suspended/failed. Only a resulting `active` status permits work progression. `cancelled` and `superseded` never reopen. A materially different objective, provider, or objective scope always creates a new run; it does not mutate the old terminal record.

The operation mapping is mandatory: `active → active` uses `run.resume_generation`; `completed`, `suspended`, `blocked`, `failed`, and `cancelled` closure targets use `run.close`; predecessor `* → superseded` coupled to a changed-objective/provider/scope successor uses `run.fork_publish`. A generic run CAS followed by a separate event or disposition is not an accepted transition. Concurrent resume candidates for generation `N` have one winner; only that request may publish `N + 1`, and losers have no generation, assignment, claim, binding, event, receipt, or delivery effect.

### WorkStatus transitions

| From | Legal targets |
|---|---|
| `discovered` | `triaging`, `cancelled`, `superseded` |
| `triaging` | `ready`, `blocked`, `cancelled`, `superseded` |
| `ready` | `claimed`, `blocked`, `cancelled`, `superseded` |
| `claimed` | `ready`, `active`, `blocked`, `cancelled`, `superseded` |
| `active` | `triaging`, `waiting_evidence`, `waiting_consultation`, `human_gate`, `blocked`, `verifying`, `releasing`, `delivered`, `completed`, `cancelled`, `superseded` |
| `waiting_evidence` | `ready`, `active`, `human_gate`, `blocked`, `cancelled`, `superseded` |
| `waiting_consultation` | `ready`, `active`, `human_gate`, `blocked`, `cancelled`, `superseded` |
| `human_gate` | `ready`, `active`, `blocked`, `cancelled`, `superseded` |
| `blocked` | `ready`, `active`, `human_gate`, `cancelled`, `superseded` |
| `verifying` | `ready`, `active`, `waiting_evidence`, `blocked`, `releasing`, `delivered`, `completed`, `cancelled`, `superseded` |
| `releasing` | `ready`, `active`, `blocked`, `delivered`, `cancelled`, `superseded` |
| `delivered` | `active`, `blocked`, `measuring_outcome`, `completed`, `cancelled`, `superseded` |
| `measuring_outcome` | `active`, `waiting_evidence`, `blocked`, `completed`, `cancelled`, `superseded` |
| `completed` | none |
| `cancelled` | none |
| `superseded` | none |

The claim state machine separately controls whether `ready → claimed`, `claimed → active`, or release back to `ready` can occur. A terminal work record is never reopened. Rework or regression creates a new `work_id` with a `supersedes`, `derived-from`, or other truthful relationship to the terminal predecessor.

### AssignmentStatus transitions

| From | Legal targets | Guard |
|---|---|---|
| `proposed` | `claiming`, `cancelled`, `superseded` | assignment envelope and route are valid |
| `claiming` | `active`, `blocked`, `failed`, `stale`, `cancelled`, `superseded` | `active` requires a successfully acquired/taken-over claim |
| `active` | `partial`, `waiting`, `blocked`, `stale`, `completed`, `failed`, `cancelled`, `superseded` | non-terminal report uses `assignment.report_checkpoint`; terminal result uses `assignment.close` with one handoff |
| `partial` | `active`, `waiting`, `blocked`, `claiming`, `stale`, `completed`, `failed`, `cancelled`, `superseded` | direct `active` requires a retained current claim; `claiming` is required after release |
| `waiting` | `active`, `blocked`, `claiming`, `stale`, `failed`, `cancelled`, `superseded` | direct `active` requires retained current claim; `claiming` is required after release |
| `blocked` | `claiming`, `stale`, `failed`, `cancelled`, `superseded` | blocker resolved; a new attempt and claim are required |
| `stale` | `active`, `failed`, `cancelled`, `superseded` | `active` requires successful resume reconciliation and a new attempt envelope with a proven-current claim guard |
| `completed` | none | terminal |
| `failed` | none | terminal; retrying bounded work requires a new assignment |
| `cancelled` | none | terminal |
| `superseded` | none | terminal |

Mark an assignment `stale` on restart when no terminal handoff exists and its cached envelope, run generation, authority, registry binding, provider version, or claim cannot be proven current. `stale` is non-mutation-capable, not a license to take over.

### Canonical report/status/claim matrix

This table is complete. A disposition not listed is invalid, and terminal and checkpoint dispositions MUST NOT be interchanged.

| Record | Disposition | Resulting `AssignmentStatus` | Active-claim result | Required condition |
|---|---|---|---|---|
| checkpoint report | `progress` | `active` | retain `active` | work is continuing on the same current attempt |
| checkpoint report | `partial` | `partial` | retain `active` | `next_review_at` is before the renewal-window boundary and continued possession is safe |
| checkpoint report | `partial` | `partial` | `released` | pause/re-dispatch is expected; a resume condition is recorded |
| checkpoint report | `waiting` | `waiting` | retain `active` | wait is bounded by `next_review_at` before the renewal-window boundary and needs no external authority/manual action |
| checkpoint report | `waiting` | `waiting` | `released` | wait is unbounded or crosses the renewal window; a resume condition is recorded |
| checkpoint report | `blocked` | `blocked` | `released` | exact authority/manual/evidence blocker and resume condition are recorded |
| checkpoint report | `no_action` | `waiting` | `released` | no action is currently eligible and the eligibility-changing condition is recorded |
| terminal handoff | `completed` | `completed` | `completed` | bounded acceptance is truthfully satisfied |
| terminal handoff | `failed` | `failed` | `released` | bounded assignment ended unsuccessfully; retry is a new assignment |
| terminal handoff | `cancelled` | `cancelled` | `released` | authorized intent ended this delegation without replacement |
| terminal handoff | `superseded` | `superseded` | `released` | `superseded_by_assignment_id` names the replacement assignment |

If no active claim exists, the claim-result column means no new claim transition is emitted; the assignment/report mapping still applies. `ClaimStatus: superseded` remains reserved for atomic claim takeover and is not the assignment-supersession outcome. A checkpoint release is deliberate and non-terminal for the assignment. A later continuation first creates the next immutable attempt and acquires/takes over a new claim. Terminal assignment status, handoff, claim result, event, receipt, and idempotency result are published atomically, so no claim is completed for failed/cancelled/superseded work and no assignment is terminal without its one handoff.

### ConsultationStatus transitions

| From | Legal targets |
|---|---|
| `open` | `collecting`, `consolidated`, `cancelled` |
| `collecting` | `consolidated`, `cancelled` |
| `consolidated` | none |
| `cancelled` | none |

A terminal consultation never reopens. A follow-up question or new evidence creates a new consultation id and may name the terminal predecessor.

### DecisionStatus transitions

| From | Legal targets |
|---|---|
| `effective` | `superseded` |
| `superseded` | none |

Decision status is derived without rewriting the predecessor: publishing an authorized, acyclic successor with `supersedes_decision_id` makes the predecessor `superseded`. Reconsideration creates another decision; it does not reactivate an old record.

### ReconciliationStatus and ClosureDisposition

| Record domain | Published value | Legal targets |
|---|---|---|
| Reconciliation | `consistent` | none |
| Reconciliation | `reconciled` | none |
| Reconciliation | `conflicted` | none; additional evidence creates a new reconciliation id |
| Reconciliation | `indeterminate` | none; additional evidence creates a new reconciliation id |
| Closure | `completed` | none |
| Closure | `suspended` | none |
| Closure | `blocked` | none |
| Closure | `failed` | none |
| Closure | `cancelled` | none |
| Closure | `superseded` | none |

Reconciliation records are published once with exactly one status. A conflict or indeterminate result requires a new reconciliation id after additional evidence; neither can authorize progression.

Closure dispositions are also immutable and close exactly one run generation. Reopening is represented by a new activation attempt, a new generation, and a later closure record—not by editing the old disposition.

## Events

Events are immutable observations of meaningful change:

```yaml
event:
  event_id:
  schema_version: 1
  run_id:
  work_id:
  assignment_id:
  activation_attempt_id:
  assignment_attempt_id:
  checkpoint_report_id:
  handoff_id:
  human_gate_id:
  human_gate_resolution_id:
  reconciliation_id:
  mutation_receipt_id:
  type:
  occurred_at:
  actor:
  operational_provider_id:
  correlation_id:
  causation_id:
  idempotency_key:
  payload:
  evidence_refs: []
```

`assignment_id` is REQUIRED for events produced by delegated work and for `work.delegated`. It correlates the execution envelope, claim, provider operations, evidence, artifacts, and terminal handoff. Run-level reconstruction events MAY omit it. The typed optional subject refs become REQUIRED for their matching event classes as specified by the core event schema, so attempts, handoffs, gates/resolutions, reconciliations, and mutation receipts are reconstructable without parsing free-form payloads.

Recommended event types:

- `run.activated`
- `run.resume_requested`
- `run.resumed`
- `run.forked`
- `run.status_changed`
- `run.blocked`
- `run.failed`
- `run.cancelled`
- `run.superseded`
- `work.discovered`
- `work.deduplicated`
- `work.created`
- `work.status_changed`
- `work.claimed`
- `work.delegated`
- `work.completed`
- `work.blocked`
- `work.cancelled`
- `work.superseded`
- `assignment.attempted`
- `assignment.status_changed`
- `assignment.checkpoint_reported`
- `assignment.stale`
- `assignment.completed`
- `assignment.failed`
- `assignment.cancelled`
- `assignment.superseded`
- `claim.acquired`
- `claim.renewed`
- `claim.released`
- `claim.expired`
- `claim.revoked`
- `claim.taken_over`
- `claim.stale_write_rejected`
- `claim.split_brain_detected`
- `capability.requested`
- `consultation.opened`
- `consultation.status_changed`
- `consultation.consolidated`
- `consultation.cancelled`
- `decision.recorded`
- `decision.superseded`
- `evidence.recorded`
- `artifact.produced`
- `human_gate.opened`
- `human_gate.resolved`
- `provider.mutated`
- `run.reconciled`
- `run.completed`
- `run.suspended`

## Eligibility

Work is eligible when:

- the run is `active` in the current generation and the latest required reconciliation is `consistent` or `reconciled`
- dependencies and mandatory evidence are satisfied
- no active unexpired claim exists for the work's exclusivity key, and the provider can acquire it with the required atomic safety mode
- required capability is available
- authority permits the next action
- budget and deadline permit execution
- no unresolved blocker prevents truthful progress

Eligibility may arise from a state change, new evidence, a consultation result, claim expiry, provider mutation, schedule, or explicit command. Eligibility is only a scheduling decision; it does not reserve work. Reservation occurs solely through successful `claim.acquire` or `claim.takeover`.

Eligibility is also not a write guard. Every assignment-produced mutation must atomically revalidate canonical `RunStatus: active`, exact run generation, assignment, claim, fence, lease, and target CAS at commit time. A delayed holder from a prior generation or a generation closed after scheduling fails with `stale_generation` or `run_not_active` and no effect.

No work is mutation-eligible while its run is `completed`, `suspended`, `blocked`, `failed`, `cancelled`, or `superseded`. Reopenable run statuses must first pass the resume protocol and become `active` in a new generation.

## Idempotency

External systems generally provide at-least-once behavior. AEDA must therefore:

- generate stable idempotency keys from run, action, target, and material input
- search for prior effects before writing
- record mutation receipts
- avoid replaying completed side effects
- reconcile ambiguous outcomes before retrying
- make completion markers snapshot-specific

Exactly-once execution must not be assumed across providers.

## Reconciliation

Reconciliation compares:

- normalized expected state
- current provider state
- the snapshot completeness manifest for every required canonical record domain
- active claims
- external artifacts and evidence
- prior mutation receipts
- operation-idempotency results, native versions, tombstones, and supersession links
- authority/budgets and the run generation's registry binding/snapshot
- the authoritative owner and allowed actor role for each disputed record domain

Reconciliation itself is a first-class record with operational-provider identity, observed-state digest, watermarks, conflicts, mutation receipts, resulting events, and a normalized status. Its required schema and compact examples are in `AEDA Core Record Schemas.md`.

It must detect:

- stale or expired claims
- claim operations with ambiguous outcomes
- competing active claims, incomparable fencing tokens, or receipts produced under a stale fence
- provider edits made outside AEDA
- duplicate work
- missing or superseded artifacts
- conflicting lifecycle states
- unresolved human gates
- work newly eligible after external change

### Provider snapshots, watermarks, and precedence

A provider snapshot is the immutable read basis for one reconciliation. Its snapshot token stabilizes a paged read when supported; its watermark is the adapter's opaque restart/change position when supported; its `generation_write_token` is the opaque CAS value for assignment-mutation admission in that run generation. They are different values and MUST NOT be substituted for one another. Every assignment-produced commit and lifecycle generation boundary advances the generation-write token.

Adapters declare whether a watermark is monotonic and whether an incremental read is complete. Every snapshot carries a `snapshot_completeness_manifest` with one entry for every required canonical reconstruction domain, including complete empty domains. Each entry identifies full versus incremental coverage, token/watermark continuity, counts and content/native-version digests, tombstone and supersession completeness, and provider-backed proof of completeness. The manifest also proves operation-idempotency coverage and binds the exact registry snapshot data or retrievable locator used by the run generation.

AEDA may restart incrementally only when the prior disposition stored a watermark, the adapter proves continuity from that exact watermark for every required domain, all pages share one snapshot token when supplied, the base snapshot digest is valid, and no record, deletion, supersession, idempotency result, or native version is omitted. Otherwise AEDA performs a full reconstruction. A best-effort snapshot or one incomplete required domain may support status reporting but cannot authorize resume, lifecycle progression, closure, replay, or takeover.

First classify a conflict under the ownership matrix. Precedence is domain-bounded: a current provider field cannot override authority, decision, evidence, independent-verification, human-gate, claim, or closure semantics owned by another domain.

Conflict precedence within the applicable domain is:

1. claim/fencing safety and authoritative claim-store ordering; uncertainty freezes the affected key;
2. explicit prohibitions, mandatory policy, current effective authority, and unresolved human gates;
3. verified mutation receipts and idempotency results tied to the current claim guard and provider version;
4. the freshest complete provider snapshot and its native version tokens for provider-native facts and direct/manual edits;
5. canonical schema, legal transitions, semantic-owner acceptance, evidence, independence, and supersession rules;
6. prior normalized projections, events, closure snapshots, and expected-state digests;
7. conversational summaries or cached participant state.

Provider observations win ordinary facts about current native records unless explicit evidence proves the observation stale or corrupt. Direct/manual provider edits are preserved as external facts and reconciled, never silently overwritten. Normalized lifecycle values and legal transitions remain canonical: a native state mapping that implies an illegal transition or cross-domain approval is recorded as `conflicted`, not blindly copied. Fencing safety is never weakened by provider precedence. Freeze the affected exclusivity key on split brain, reject all non-current guards, and follow the Provider Adapter Contract before resuming. Do not choose a winner by client timestamps.

## Graph relationships

The work graph may contain cycles. Rework, reopened decisions, regressions, and outcome feedback are legitimate.

Relationship types include:

- `parent-of`
- `depends-on`
- `blocks`
- `implements`
- `verifies`
- `tests`
- `releases`
- `evidences`
- `decides`
- `consults`
- `supersedes`
- `duplicates`
- `derived-from`
- `contributes-to-outcome`

Do not force the department into a DAG when the real delivery system contains feedback loops.

## Closure and reopening

Before any closure, perform a closure reconciliation from a full or proven-complete incremental provider snapshot, verify receipts and active fences, then invoke `run.close`. The operation acquires the generation write barrier, stops admission of new assignment-produced writes, drains every admitted write to a definitive receipt/failure, and rejects or remains ambiguous if any effect cannot be established. It then retires every active claim in the closing generation under claim-version CAS and classifies every non-terminal assignment before one atomic publication.

At the closure commit point there are no active unretired claims and no in-flight or ambiguous assignment-produced mutations for the generation. For `completed`, `cancelled`, and `superseded`, all assignments are terminal and each has its one terminal handoff. For `suspended`, `blocked`, and `failed`, residual non-terminal assignments are `stale`, never active/claiming/partial/waiting/blocked, and receive no terminal handoff. Run status, matching lifecycle event, immutable disposition, assignment classifications and any newly required terminal handoffs, claim retirements, generation invalidation, mutation receipt, and idempotency result become visible together. Separate generic writes cannot constitute closure.

If any CAS, quiescence, completeness, or authority precondition fails, closure has no effect and the caller reconstructs before forming another request. If the operation result is ambiguous, the generation remains frozen. Recovery uses the original operation id and idempotency key plus the durable commit marker and a complete snapshot; it returns the stored whole result, proves no effect before retrying the same key, or remains `indeterminate`. It never patches a missing event/disposition/status independently.

A participant may publish checkpoint reports and its terminal assignment handoff only through the atomic assignment reporting operations. AEDA accepts and persists a run closure only after applying closure ownership, evidence, authority, human-gate, and reconciliation rules. A provider-native terminal status or adapter mapping is an observed fact, not sufficient closure authority by itself.

| Disposition | Meaning | May the same run progress again? |
|---|---|---|
| `completed` | objective and required evidence were satisfied at the closure snapshot | yes, only in a new generation when fresh provider evidence shows in-scope regression, invalidated evidence, or newly eligible work for the unchanged objective |
| `suspended` | no action is currently eligible, but a named future event/evidence condition may change eligibility | yes, in a new generation after that condition is observed |
| `blocked` | one precise human/manual/authority action is required | yes, in a new generation after the blocker is resolved |
| `failed` | the generation could not continue safely; completed effects and recovery condition are recorded | yes, in a new generation only when the failure is recoverable and the recovery condition is satisfied |
| `cancelled` | authorized intent ended pursuit of the objective | no; renewed pursuit creates a new run |
| `superseded` | a named successor run replaced this run | no; only the successor progresses |

Resume of a same run never reopens terminal work, assignment, consultation, decision, claim, handoff, event, reconciliation, receipt, or disposition records. Checkpoint reports remain immutable history for their non-terminal assignment. New work supersedes/derives from terminal work; new assignments follow terminal handoffs; decisions and consultations use successor ids; expired claims are expired or taken over under the claim state machine.

### Resume identity and generation

An invocation uses `ActivationMode: resume` only to request reconstruction.

- **Same run:** objective, operational provider, and objective authority scope are materially unchanged. Preserve `run_id` and intrinsic `RunMode`, create a new activation attempt id, and increment `run_generation` only at the successful `run.resume_generation` commit.
- **Superseding fork/new run (default):** objective, operational provider, or objective scope changes materially while the predecessor is not identity-terminal. Create a new `run_id` linked by `forked_from_run_id`. Whenever scopes or exclusivity domains overlap or are unknown, `run.fork_publish` MUST atomically close the predecessor as `superseded` and publish the successor generation 1; no predecessor claim, assignment, authority, budget, registry binding, receipt, or idempotency state transfers.
- **Explicit parallel fork:** only an authorized `fork_mode: parallel` request with a retained `ParallelForkIntent` may leave the predecessor active. The provider must prove disjoint canonical objective scopes and exclusivity prefixes, distinct authority and budget, and no shared mutation target lacking external serialization. The successor receives new control-plane and assignment state. Unknown or overlapping scope fails with no effect.
- **Historical fork:** an already `cancelled` or `superseded` predecessor remains terminal and unchanged. `fork_mode: historical` publishes only the linked successor and transfers no mutable state; it cannot be used for a non-terminal predecessor.
- **Failed resume attempt:** preserve the attempt and reconciliation evidence, do not increment generation, and perform no assignment-produced side effect.

Each successful resume may bind a new immutable registry snapshot, authority profile, or budget only at the generation boundary. Registry changes do not rewrite old resolutions or envelopes. Authority cannot be broadened without a current grant; expiry fails closed. Budget consumption and prior provider writes carry forward, and a replacement budget must account for already-consumed amounts rather than resetting them.

A changed-provider superseding fork is allowed only when one declared durable coordination domain can enforce atomic predecessor/successor visibility and idempotent crash recovery across both projections. Otherwise fork publication is unsupported; overlapping successor work must not activate while the predecessor can still write.

An old assignment is adoptable only when it has no terminal handoff and its objective, capability, selected capability provider, expected output, and effective delegated authority remain unchanged and valid under the new generation's bindings. Its checkpoint history is reconstructed to determine completed scope, remaining scope, blockers, and resume condition; receipted effects are not replayed and unreceipted candidate output is not assumed committed. An unrelated registry change may permit a new attempt of that assignment; a changed route/provider or authority boundary supersedes it with a truthful terminal handoff and creates a new assignment id.

### Resume reconstruction sequence

The following order is mandatory:

1. identify the requested run and create an activation attempt id;
2. perform reads only: reconstruct every required domain in the canonical completeness manifest, including activation/assignment attempts, checkpoint reports, work/relationships, consultations/responses, decisions, gates/approvals, terminal handoffs, operation-idempotency results, claims/fences, receipts, authority/budget, registry binding/snapshot data or locator, evidence/artifacts, events, reconciliations, closures, tombstones/supersession, native versions, and external changes;
3. establish a full or proven-complete incremental provider snapshot, verify every per-domain completeness proof and digest, and reconcile from the prior watermark;
4. reject resume while any required domain or proof is incomplete, registry snapshot data/ref is not retrievable and digest-valid, reconciliation is `conflicted` or `indeterminate`, an ambiguous mutation remains, or required authority/claim safety is unavailable;
5. after a `consistent` or `reconciled` result, classify every prior non-terminal assignment and active prior-generation claim without mutating them;
6. submit one `run.resume_generation` operation with expected run status/generation/version; the winning commit retires all prior-generation active claims, makes adoptable assignments `stale`, binds the new registry/authority/budget, advances exactly `N → N + 1`, invalidates generation `N`, and appends `run.resumed`; then use the latest checkpoint plus immutable receipts to calculate remaining work, acquire new-generation claims, and reissue each adoptable assignment with a new attempt id and proven-current guard; and
7. only then evaluate eligibility and permit side effects.

No provider mutation other than control-plane records needed to preserve the resume attempt and reconciliation evidence may occur before safe reconstruction. No claim expiry, renewal, release, takeover, dispatch, work creation, delegation, or delivery replay occurs before the generation-CAS winner commits. Two callers reconstructing generation `N` cannot both publish `N + 1`: exactly one CAS wins, and each loser preserves only its failed activation/reconciliation evidence, reconstructs the winner, and performs no stale-request side effect. Generation values are contiguous across successful same-run resumes and are never reserved or reused by failures.

### Doctrine examples

- A process restarts while `run:42` is `active`. Reconciliation proves the provider snapshot and claim current. AEDA keeps `run:42`, advances generation `3 → 4`, reissues `assignment:42/api` as attempt `2`, and only then continues.
- A completed export run receives evidence that its delivered artifact regressed. The objective is unchanged, so the run may resume in a new generation; the completed work item remains terminal and a new corrective work item links to it.
- A cancelled export run receives the same request again. Cancellation does not reopen. A new run is created and may name the cancelled run in `forked_from_run_id`.
- A native provider state maps a completed work item directly to `active`. Because terminal work cannot reopen, reconciliation records a conflict and creates no lifecycle effect; authorized corrective work requires a new work id.

These examples are normative illustrations of the transition rules, not executable acceptance-scenario fixtures. Provider-neutral normative test vectors are defined by `AEDA Conformance Pack.md` and `aeda-conformance-scenarios.json`.
