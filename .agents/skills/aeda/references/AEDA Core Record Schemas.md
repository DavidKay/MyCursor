# AEDA Core Record Schemas

Version: 1.1  
Status: Canonical v1

## Purpose and conformance

This reference defines the normative, provider-neutral YAML contracts used by AEDA v1. It is doctrine and contract data, not an executable schema library, state store, or provider adapter.

The keywords **MUST**, **MUST NOT**, **REQUIRED**, **OPTIONAL**, and **MAY** are normative. A record is conformant only when every required field is present, field types and enums are valid, identifiers use the correct namespace, and all stated invariants hold.

`AEDA Ownership and Mutation Boundaries.md` is normative for which actor may author, accept, supersede, and persist these records. Schema validity or successful persistence does not by itself confer semantic ownership, authority, approval, evidence acceptance, lifecycle effect, or closure.

## Common scalar and collection rules

- `schema_version`: integer; REQUIRED and exactly `1` on every first-class record.
- `*_at`: RFC 3339 UTC timestamp string with an explicit `Z` or numeric offset.
- `*_id`: non-empty string in the identity namespace stated below. IDs are immutable after publication.
- `*_generation` and `*_attempt_number`: positive integers starting at `1`; they never decrease or get reused within their stated parent identity.
- `*_ids` and `*_refs`: arrays of unique strings; empty arrays are valid unless a record says otherwise.
- Booleans are YAML booleans, not `"true"` or `"false"` strings.
- Counts, limits, and page sizes are non-negative integers. A required positive limit MUST be at least `1`.
- Free text is a non-empty UTF-8 string after trimming unless explicitly OPTIONAL.
- Maps MUST NOT contain duplicate keys. Secret values, credentials, tokens, and unredacted sensitive payloads MUST NOT be persisted.
- A field marked `T?` is OPTIONAL; all other fields in a schema signature are REQUIRED.
- `Ref<T>` is the immutable id of a `T` record. Embedded copies do not replace canonical referenced records.
- `JsonObject` is a map with string keys and values recursively limited to null, boolean, finite number, string, array, or `JsonObject`.

## Identity namespaces

Core record ids use `<namespace>:<opaque>` and MUST match `^[a-z][a-z0-9-]{1,31}:[A-Za-z0-9._~/-]{1,240}$`. Reserved namespaces are:

- `run:`, `work:`, `relationship:`, `assignment:`, `attempt:`, `usage:`, `economics:`, `checkpoint:`, `handoff:`, `event:`, `evidence:`, `artifact:`, `consultation:`, `response:`, `decision:`, `gate:`, `gate-resolution:`, `claim:`, `reconciliation:`, `disposition:`, `receipt:`, `idempotency-result:`, `request:`, `profile:`, `budget:`, `snapshot:`, `snapshot-manifest:`, `registry-binding:`, and `tombstone:`.
- `correlation_id` and `causation_id` use `correlation:` and `event:` respectively.
- Native provider ids remain in `provider_ref.native_record_id`; they MUST NOT be reused as an AEDA core id without a namespace.

Capability-provider and operational-provider identities are intentionally different:

- `capability_provider_id` identifies a capability-registry entry and preserves the existing lowercase dotted ids such as `tool.aia`, `specialist-family.aia.implementation`, and `unavailable.release-management`. It MUST match `^[a-z][a-z0-9-]*(\.[a-z0-9][a-z0-9-]*)+$`.
- `operational_provider_id` identifies one configured operational state source, not a capability. It uses `<adapter-kind>:<instance-key>`, for example `linear:workspace-acme` or `local-repository:mycursor`, and MUST match `^[a-z][a-z0-9-]{1,31}:[A-Za-z0-9._~-]{1,120}$`.
- The ambiguous field name `provider_id` MUST NOT appear in a conformant v1 core, registry, activation, or adapter record.
- `CapabilityId` is a lowercase dotted identifier matching `^[a-z][a-z0-9-]*(\.[a-z0-9][a-z0-9-]*)+$`.
- `semver` is a Semantic Versioning 2.0.0 string. Registry precedence compares semantic versions, never lexical strings.

## Versioning and compatibility

1. Writers MUST emit canonical v1 names and MUST NOT emit deprecated aliases.
2. Readers MUST reject unsupported `schema_version` values; they MUST NOT silently downgrade them.
3. Within schema version `1`, a producer MAY add OPTIONAL fields. Readers MUST preserve unknown record/evidence fields when round-tripping and MAY ignore them for decisions. This extension rule does not permit native or provider-specific fields in a caller-facing mutation request: unknown request fields that could influence target resolution, adapter translation, authority, concurrency, or the provider payload MUST fail as `invalid_request`.
4. Adding a required field, changing a field type or meaning, narrowing an enum, or weakening an invariant requires a new schema version.
5. Unknown enum values MAY be retained as evidence but MUST fail closed for routing, authority, lifecycle mutation, or completion decisions.
6. A compatibility layer MAY ingest a legacy, context-unambiguous `provider_id`, but it MUST map it explicitly to either `capability_provider_id` or `operational_provider_id`, emit a diagnostic, and write only the canonical field. Ambiguous legacy values are invalid.
7. Redacted provider-native observations MAY be retained under `provider_ref` or `native` extension maps for evidence; they MUST NOT replace normalized fields, enter caller-facing mutation input, or bypass adapter-owned translation.
8. The claim fields and operation invariants completed by AVA-F-AEDA-003 are part of the pre-engine v1 baseline, not a compatible extension to an already deployed writer. Earlier draft claim records explicitly deferred these semantics; readers MAY retain them as legacy evidence, but they are not active-claim authority and MUST be reconciled into a fully fenced claim before autonomous writes.
9. The lifecycle, resume-generation, assignment-attempt, provider-snapshot, and closure fields completed by AVA-F-AEDA-004 are likewise part of the pre-engine v1 baseline. Earlier draft records MAY be retained as historical evidence, but a writer MUST reconstruct them into this canonical model before autonomous progression.
10. The ownership, role-separation, canonical mutation-path, direct-edit reconciliation, local-provider, and AJA-memory boundaries completed by AVA-F-AEDA-005 are also part of the pre-engine v1 baseline. Earlier records or native fields MAY be retained as evidence, but they do not gain cross-domain authority and MUST be reconciled under the canonical ownership matrix before progression.
11. The canonical reconstruction domains, first-class attempt/gate/idempotency records, registry binding, record tombstones, and snapshot completeness manifest are part of the pre-engine v1 stabilization baseline. Earlier draft snapshots remain historical evidence, but their missing domains MUST be classified as incomplete and they MUST NOT authorize resume, lifecycle progression, replay, takeover, or closure.
12. The atomic lifecycle operations, run-generation claim guard, generation-write token, closure quiescence, and explicit fork modes completed by the merged lifecycle stabilization findings are also pre-engine v1 baseline requirements. Earlier drafts remain evidence only and MUST NOT authorize assignment writes, resume, closure, or fork publication until reconstructed behind these fences.
13. The checkpoint-report/terminal-handoff split, complete assignment/claim outcome matrix, and atomic assignment reporting operations are pre-engine v1 baseline requirements. Earlier `partial`, `blocked`, or `no_action` handoffs are checkpoint evidence, not terminal handoffs; they MUST be reconstructed as checkpoint reports before resume or closure.
14. The normalized-only caller operation request and `advisory`/`none` assignment-write prohibition are pre-engine v1 provider-boundary baseline requirements. Earlier requests containing caller-supplied native mutation input are invalid rather than compatible extensions, and externally asserted single-writer ownership does not activate assignment mutation authority.
15. Typed specialist-family members, concrete member dispatch, deterministic independence metadata, and split contract-owner/seed-custody provenance are pre-engine v1 registry stabilization requirements. Earlier family routes that name only a family provider are incomplete dispatch evidence and MUST be re-resolved against their historical registry snapshot before execution; stable provider, capability, and member id values are unchanged.
16. Execution-economics records, exact observed model identity, explicit unavailable telemetry, retry links, model-grouped aggregation, and separate wall-clock/cumulative execution time are pre-engine v1 reporting requirements. Earlier summaries without the detailed ledger remain historical narrative only and MUST NOT be reconstructed by inventing token, model, or billing values.

## Shared embedded objects

```yaml
ProviderRef:
  operational_provider_id: string
  native_record_id: string
  native_record_type: string
  native_version_token: string?
  native_url: string?
  native_status: string?

ActorRef:
  kind: human | agent | tool | system
  id: string
  display_name: string?

AuthorityRequirement:
  action_id: CanonicalActionId
  scope_id: CanonicalScopeId

EvidenceProvenance:
  kind: operational_provider | repository | user | system | external
  source_id: string
  provider_ref: ProviderRef?
  uri: string?

ClaimGuard:
  claim_id: Ref<Claim>
  run_id: Ref<Run>
  run_generation: integer
  assignment_id: Ref<Assignment>
  fencing_token: string

NativeVersionEvidence:
  record_kind: CanonicalRecordKind
  record_id: string
  native_record_id: string
  native_record_type: string
  native_version_token: string
  observed_at: timestamp

AssignmentGenerationDisposition:
  assignment_id: Ref<Assignment>
  expected_assignment_version_token: string
  prior_status: AssignmentStatus
  resulting_status: AssignmentStatus
  reason_code: string
  terminal_handoff: handoff?
  superseded_by_assignment_id: Ref<Assignment>?

ClaimRetirement:
  claim_id: Ref<Claim>
  expected_claim_version_token: string
  fencing_token: string
  resulting_status: completed | released | revoked

ParallelForkIntent:
  requested_by: ActorRef
  reason: string
  predecessor_scope_id: CanonicalScopeId
  successor_scope_id: CanonicalScopeId
  predecessor_exclusivity_prefixes: string[]
  successor_exclusivity_prefixes: string[]
  recorded_at: timestamp

CapabilityDispatchTarget:
  capability_provider_id: string
  specialist_family_member_id: string?
  effective_instance_id: string?
  selector_contract_id: string?

IndependenceEvaluation:
  requirement: advisory | independent | none
  result: passed | not_required | failed | pending_instance
  compared_author_actor_ids: string[]
  compared_executor_actor_ids: string[]
  compared_prior_member_ids: string[]
  compared_prior_effective_instance_ids: string[]
  matched_conflict_keys: string[]
  required_separation_tags: string[]
  rationale: string
```

`ProviderRef.operational_provider_id` MUST equal the run's operational provider unless the run explicitly authorizes an alternative provider. A native version token is opaque and MUST be compared, not interpreted.
`EvidenceProvenance.provider_ref` is REQUIRED only for `kind: operational_provider` and invalid for other kinds. Other kinds require a stable `source_id`; `uri` is OPTIONAL.
`ClaimGuard.fencing_token` is opaque to AEDA but strictly ordered by the adapter within one claim `exclusivity_key`. AEDA MUST use the adapter's comparison semantics and MUST NOT parse or compare token strings lexically. The guard is valid only while the referenced claim is active, unexpired according to the adapter's authoritative clock, bound to the same run, run generation, and assignment, and the canonical current run projection is `active` at exactly that generation. Every assignment-produced mutation atomically validates all of those facts with its intended effect.
`AssignmentGenerationDisposition` is used only inside an atomic run lifecycle operation. Every non-terminal assignment in the affected generation occurs exactly once. A terminal `resulting_status` requires one conformant embedded `terminal_handoff` whose disposition exactly equals that status; a non-terminal result forbids it. A `superseded` result also requires `superseded_by_assignment_id`; every other result forbids that link. The lifecycle commit appends the embedded handoff and updates the assignment projection indivisibly.
`ClaimRetirement` is used only inside an atomic generation boundary. It covers every active claim in the affected generation and is applied under claim-version CAS. A lifecycle operation never creates or names a successor active claim before its generation commit; later work acquires a new claim under the new run/generation.
When both entries name the same assignment, their outcomes MUST follow the canonical matrix: terminal `completed` requires claim `completed`; terminal `failed`, `cancelled`, or `superseded` requires claim `released`; non-terminal `stale` requires claim `released` or, only for an authority/safety retirement, `revoked`. No lifecycle operation may leave an active claim for a classified assignment.
`ParallelForkIntent` is valid only for an explicit parallel fork. Both scope ids and both exclusivity-prefix sets MUST be non-overlapping under canonical scope/exclusivity matching, the two arrays MUST be non-empty, and the request actor MUST hold authority to create both disjoint coordination domains. Textual claims of disjointness are not proof.
`NativeVersionEvidence` is returned by provider reconstruction reads for every retained canonical record. The tuple `(record_kind, record_id)` is unique within one snapshot. Its native identity and version token are opaque provider facts; records that the provider can prove immutable still require a stable immutable version token or deterministic content token.
`CapabilityDispatchTarget.specialist_family_member_id` is REQUIRED exactly when `capability_provider_id` identifies a specialist family. `effective_instance_id` is REQUIRED on an execution envelope and consultation participant route, and MUST identify the concrete runtime instance rather than the reusable member definition. `selector_contract_id` is present when an owning-tool selector completed the member choice. A family id without a concrete member is a resolution result only; it is never a dispatch target.
`IndependenceEvaluation` is computed from the request context, member metadata, and concrete effective instance. `pending_instance` is allowed during resolution only when every static check passed and a fresh instance remains to be allocated; dispatch requires `passed` or `not_required`.

## Canonical lifecycle vocabulary

The following enums are distinct. A provider adapter MUST NOT reuse a value from one domain merely because its spelling appears similar in another domain.

```yaml
ActivationMode: feature | outcome | resume
RunMode: feature | outcome
RunStatus: active | completed | suspended | blocked | failed | cancelled | superseded
WorkStatus: discovered | triaging | ready | claimed | active | waiting_evidence | waiting_consultation | human_gate | blocked | verifying | releasing | delivered | measuring_outcome | completed | cancelled | superseded
AssignmentStatus: proposed | claiming | active | partial | waiting | blocked | stale | completed | failed | cancelled | superseded
ConsultationStatus: open | collecting | consolidated | cancelled
DecisionStatus: effective | superseded
ReconciliationStatus: consistent | reconciled | conflicted | indeterminate
ClosureDisposition: completed | suspended | blocked | failed | cancelled | superseded
HumanGateStatus: open | approved | denied | completed | cancelled | superseded
HumanGateResolution: approved | denied | manual_action_completed | cancelled | superseded
```

`ActivationMode` describes why an invocation occurred; it is not a lifecycle state. A resumed run retains its intrinsic `RunMode`. `DecisionStatus` is derived: a decision is `effective` until exactly one acyclic successor names it in `supersedes_decision_id`, after which it is `superseded`; the predecessor decision record remains immutable. Reconciliation records are immutable completed attempts, so their status does not transition after publication. Closure dispositions are immutable snapshots and are never `active`.

Terminality is domain-specific:

- Run `active` is non-terminal. `completed`, `suspended`, `blocked`, and `failed` are generation-terminal but identity-reopenable under the resume rules. `cancelled` and `superseded` are identity-terminal.
- Work `completed`, `cancelled`, and `superseded` are terminal.
- Assignment `completed`, `failed`, `cancelled`, and `superseded` are terminal.
- Consultation `consolidated` and `cancelled` are terminal.
- Decision `superseded` is terminal for that immutable decision record.
- Every reconciliation and closure record is terminal at publication.

`ActivationAttempt` and `AssignmentAttempt` are immutable identifier types carried by activation records, run projections, execution envelopes, and events. They do not create another mutable lifecycle domain: activation success/failure is represented by reconciliation plus run events; non-terminal assignment progress is represented by immutable checkpoint reports; and a terminal assignment outcome is represented by exactly one terminal handoff plus its terminal event/status.

`HumanGateStatus` is derived from one immutable gate opening and its terminal resolution. A gate is `open` until exactly one valid resolution is accepted. Resolution `approved`, `denied`, `manual_action_completed`, `cancelled`, or `superseded` derives the corresponding gate status, with `manual_action_completed` deriving `completed`. A resolution is approval evidence only for its exact gate, action, scope, and named authority.

The legal transition matrices, conditional reopening rules, and illegal-transition behavior are normative in `AEDA Work State and Event Model.md`. Any transition not listed there is invalid. Unknown or cross-domain values fail closed under the compatibility rules above.

## Core operational records

### Activation attempt

An activation attempt is the immutable provider observation that identified one invocation. It preserves every activation or resume request even when the requested run cannot safely progress.

```yaml
activation_attempt:
  schema_version: 1
  activation_attempt_id: Ref<ActivationAttempt>
  operational_provider_id: string
  trigger_id: string
  actor: ActorRef
  target_ref: ProviderRef
  request_text: string
  received_at: timestamp
  requested_mode: ActivationMode
  requested_run_id: Ref<Run>?
  effective_permissions:
    action_ids: CanonicalActionId[]
    scope_ids: CanonicalScopeId[]
```

Invariants: `activation_attempt_id` is unique per invocation and never reused; `target_ref.operational_provider_id` equals `operational_provider_id`; `requested_run_id` is REQUIRED for `requested_mode: resume` and OPTIONAL otherwise; effective permissions are the observed provider/host permissions and do not grant semantic authority. Activation success, rejection, and resume outcome are linked by events and reconciliation records rather than by editing the attempt.

Valid: `{schema_version: 1, activation_attempt_id: attempt:42/activation/2, operational_provider_id: "local-repository:mycursor", trigger_id: trigger-42-resume, actor: {kind: human, id: user:owner}, target_ref: {operational_provider_id: "local-repository:mycursor", native_record_id: AEDA-42, native_record_type: issue, native_version_token: "9"}, request_text: "Resume AEDA", received_at: "2026-08-13T10:00:00Z", requested_mode: resume, requested_run_id: run:42, effective_permissions: {action_ids: [provider.state.snapshot], scope_ids: ["run/run:42"]}}`
Invalid: `{schema_version: 1, activation_attempt_id: attempt:42/activation/2, operational_provider_id: tool.aeda, requested_mode: resume}` — wrong provider namespace and missing trigger, actor, target, request, run, time, and permissions.

### Run

```yaml
run:
  schema_version: 1
  run_id: Ref<Run>
  mode: feature | outcome
  objective: string
  operational_provider_id: string
  root_work_id: Ref<Work>
  status: RunStatus
  run_generation: integer
  current_activation_attempt_id: Ref<ActivationAttempt>
  registry_snapshot_id: Ref<RegistrySnapshot>
  authority_profile_id: Ref<AuthorityProfile>
  budget_id: Ref<Budget>
  forked_from_run_id: Ref<Run>?
  fork_mode: superseding | parallel | historical?
  parallel_fork_intent: ParallelForkIntent?
  superseded_by_run_id: Ref<Run>?
  created_at: timestamp
  updated_at: timestamp
  reconciliation_watermark: string?
```

Invariants: `updated_at >= created_at`; `run_generation` starts at `1` and advances only at the commit point of `run.resume_generation`; `current_activation_attempt_id` identifies the invocation that established the current generation. `resume` is an activation mode and MUST NOT be stored as `Run.mode`. A same-objective resume preserves `run_id`. A materially changed objective, provider, or objective scope creates a new run through `run.fork_publish`; generic record operations MUST NOT publish that successor. When `forked_from_run_id` is absent, `fork_mode` and `parallel_fork_intent` are absent. A superseding fork requires `fork_mode: superseding`, forbids `parallel_fork_intent`, and atomically sets a non-identity-terminal predecessor to `superseded` with `superseded_by_run_id` naming this run. A parallel fork requires `fork_mode: parallel`, requires a conformant `parallel_fork_intent`, leaves the predecessor unsuperseded, and uses distinct authority, budget, registry binding, assignment, claim, and idempotency domains. A historical fork requires `fork_mode: historical`, an already `cancelled` or `superseded` predecessor, and no predecessor mutation. No fork transfers predecessor state implicitly. `superseded_by_run_id` is present if and only if status is `superseded`, and the successor MUST name this run as its predecessor. The bound registry, authority profile, and budget ids are fixed within a generation; changing any of them requires a completed reconciliation and a successful atomic generation boundary. Historical closure, event, assignment, decision, handoff, receipt, and reconciliation records are never rewritten.

Valid: `{schema_version: 1, run_id: run:42, mode: feature, objective: "Deliver export", operational_provider_id: "local-repository:mycursor", root_work_id: work:42, status: active, run_generation: 1, current_activation_attempt_id: attempt:42/activation/1, registry_snapshot_id: snapshot:abc, authority_profile_id: profile:42, budget_id: budget:42, created_at: "2026-08-13T09:00:00Z", updated_at: "2026-08-13T09:00:00Z"}`  
Invalid: `{schema_version: 1, run_id: run:42, provider_id: tool.aia, status: done}` — ambiguous provider field, missing required fields, and invalid status.

### Work

```yaml
work:
  schema_version: 1
  work_id: Ref<Work>
  run_id: Ref<Run>
  provider_ref: ProviderRef
  type: outcome | epic | feature | story | task | defect | decision | consultation
  title: string
  objective: string
  status: WorkStatus
  owner: ActorRef?
  required_capabilities: CapabilityId[]
  dependency_work_ids: Ref<Work>[]
  blocker_refs: string[]
  acceptance: string[]
  evidence_refs: Ref<Evidence>[]
  artifact_refs: Ref<Artifact>[]
  authority_profile_id: Ref<AuthorityProfile>?
  idempotency_key: string?
```

Invariants: all referenced records belong to the same run unless explicitly imported as external evidence; a work item MUST NOT depend on itself. `acceptance` contains bounded criteria for that work record; provider-neutral AEDA compatibility scenarios are defined separately by `AEDA Conformance Pack.md` and `aeda-conformance-scenarios.json`.

Valid: `{schema_version: 1, work_id: work:42/api, run_id: run:42, provider_ref: {operational_provider_id: "local-repository:mycursor", native_record_id: "AEDA-42", native_record_type: issue}, type: feature, title: "Export", objective: "Deliver export", status: ready, required_capabilities: [implementation.api-contracts], dependency_work_ids: [], blocker_refs: [], acceptance: [], evidence_refs: [], artifact_refs: []}`  
Invalid: `{schema_version: 1, work_id: work:42/api, run_id: run:42, type: feature, status: pending}` — missing provider/title/objective and invalid status.

### Work relationship

```yaml
work_relationship:
  schema_version: 1
  relationship_id: Ref<WorkRelationship>
  run_id: Ref<Run>
  from_work_id: Ref<Work>
  to_work_id: Ref<Work>
  type: parent-of | depends-on | blocks | implements | verifies | tests | releases | evidences | decides | consults | supersedes | duplicates | derived-from | contributes-to-outcome
  provider_ref: ProviderRef
  created_at: timestamp
  created_by: ActorRef
```

Invariants: both work records belong to `run_id`; `from_work_id != to_work_id`; relationships are immutable; removing or correcting one requires a provider-observed tombstone and, when applicable, a new relationship. Graph cycles are permitted.

Valid: `{schema_version: 1, relationship_id: relationship:42/api-verifies, run_id: run:42, from_work_id: work:42/review, to_work_id: work:42/api, type: verifies, provider_ref: {operational_provider_id: "local-repository:mycursor", native_record_id: rel-42, native_record_type: relationship, native_version_token: "1"}, created_at: "2026-08-13T09:10:00Z", created_by: {kind: tool, id: aeda}}`
Invalid: `{schema_version: 1, relationship_id: relationship:42/self, run_id: run:42, from_work_id: work:42/api, to_work_id: work:42/api, type: related}` — self-reference and invalid relationship type.

### Assignment

An assignment is the durable normalized projection of one bounded delegation. Dispatch or process retries use distinct attempt ids while preserving the assignment id only when the objective, work, capability, capability provider, expected output, and authority boundary remain materially identical.

```yaml
assignment:
  schema_version: 1
  assignment_id: Ref<Assignment>
  run_id: Ref<Run>
  work_id: Ref<Work>
  capability_id: CapabilityId
  capability_provider_id: string
  specialist_family_member_id: string?
  status: AssignmentStatus
  created_generation: integer
  current_attempt_id: Ref<AssignmentAttempt>
  current_attempt_number: integer
  latest_checkpoint_report_id: Ref<CheckpointReport>?
  terminal_handoff_id: Ref<Handoff>?
  superseded_by_assignment_id: Ref<Assignment>?
  updated_at: timestamp
```

Invariants: attempt numbers increase by exactly one for each reissued envelope and are never reused; `current_attempt_id` is unique and corresponds to `current_attempt_number`. `specialist_family_member_id` is REQUIRED exactly for a specialist-family provider. `latest_checkpoint_report_id`, when present, identifies the highest accepted checkpoint number for this assignment and never points to another assignment. A retry before terminal handoff preserves `assignment_id`; a material envelope change, including a changed provider or concrete family member, or any work after a terminal handoff requires a new assignment id. `terminal_handoff_id` is REQUIRED exactly for every terminal status (`completed`, `failed`, `cancelled`, or `superseded`) and its handoff disposition MUST exactly equal the status. `superseded_by_assignment_id` is REQUIRED exactly for `superseded`. A `stale` assignment cannot authorize mutation and can return to `active` only after successful reconstruction and reissue with a proven-current claim guard.

Valid: `{schema_version: 1, assignment_id: assignment:42/api, run_id: run:42, work_id: work:42/api, capability_id: implementation.api-contracts, capability_provider_id: specialist-family.aia.implementation, specialist_family_member_id: aia-api-and-contract-implementation-engineer, status: active, created_generation: 1, current_attempt_id: attempt:42/api/1, current_attempt_number: 1, updated_at: "2026-08-13T09:05:00Z"}`  
Invalid: `{schema_version: 1, assignment_id: assignment:42/api, run_id: run:42, status: completed}` — missing work/capability/attempt data and a completed assignment requires its terminal handoff.

### Assignment attempt

An assignment attempt is the immutable dispatch/reissue record for one materially unchanged assignment. It preserves the exact generation, route, expected output, authority, registry binding, and initial claim guard supplied to that attempt.

```yaml
assignment_attempt:
  schema_version: 1
  assignment_attempt_id: Ref<AssignmentAttempt>
  assignment_id: Ref<Assignment>
  assignment_attempt_number: integer
  run_id: Ref<Run>
  run_generation: integer
  work_id: Ref<Work>
  capability_id: CapabilityId
  capability_provider_id: string
  specialist_family_member_id: string?
  effective_instance_id: string
  independence_evaluation: IndependenceEvaluation
  expected_output: string
  authority_profile_id: Ref<AuthorityProfile>
  delegated_authority: AuthorityGrant[]
  registry_snapshot_id: Ref<RegistrySnapshot>
  claim_guard: ClaimGuard?
  idempotency_key: string
  envelope_digest: string
  issued_by: ActorRef
  issued_at: timestamp
  supersedes_assignment_attempt_id: Ref<AssignmentAttempt>?
```

Invariants: assignment, run, work, capability, capability provider, and concrete member match the parent assignment; attempt numbers start at `1` and increase by exactly one; `supersedes_assignment_attempt_id` is absent for attempt `1` and identifies the immediately preceding attempt otherwise; `run_generation` is the issuing generation; `envelope_digest` covers the normalized execution envelope excluding refreshed lease expiry; a claim guard, when present, matches the assignment. A specialist-family attempt requires its selected member and a concrete effective instance. Independent dispatch requires `independence_evaluation.result: passed`; static non-conflict with no allocated instance is only `pending_instance` and cannot be issued. Dispatch failure or later outcome is represented by attributable events, assignment status, checkpoint reports, reconciliation, and—only for a terminal outcome—the terminal handoff, never by rewriting this record.

Valid: `{schema_version: 1, assignment_attempt_id: attempt:42/api/2, assignment_id: assignment:42/api, assignment_attempt_number: 2, run_id: run:42, run_generation: 2, work_id: work:42/api, capability_id: implementation.api-contracts, capability_provider_id: specialist-family.aia.implementation, specialist_family_member_id: aia-api-and-contract-implementation-engineer, effective_instance_id: instance:aia-api/2, independence_evaluation: {requirement: none, result: not_required, compared_author_actor_ids: [], compared_executor_actor_ids: [], compared_prior_member_ids: [], compared_prior_effective_instance_ids: [], matched_conflict_keys: [], required_separation_tags: [], rationale: "No separation requested"}, expected_output: "Canonical contracts", authority_profile_id: profile:42, delegated_authority: [], registry_snapshot_id: snapshot:abc, claim_guard: {claim_id: claim:42/api/2, run_id: run:42, run_generation: 2, assignment_id: assignment:42/api, fencing_token: "epoch:000043"}, idempotency_key: dispatch-42-api-2, envelope_digest: sha256-envelope, issued_by: {kind: tool, id: aeda}, issued_at: "2026-08-13T10:05:00Z", supersedes_assignment_attempt_id: attempt:42/api/1}`
Invalid: `{schema_version: 1, assignment_attempt_id: attempt:42/api/2, assignment_id: assignment:42/api, assignment_attempt_number: 1, run_generation: 2}` — inconsistent attempt number and missing reconstruction-critical binding data.

### Execution economics

`AEDA Execution Economics and Reporting.md` is canonical for collection, aggregation, budget interpretation, and human reporting.

```yaml
invocation_usage:
  schema_version: 1
  invocation_usage_id: Ref<InvocationUsage>
  run_id: Ref<Run>
  assignment_id: Ref<Assignment>?
  assignment_attempt_id: Ref<AssignmentAttempt>?
  capability_id: CapabilityId?
  capability_provider_id: string
  specialist_family_member_id: string?
  effective_instance_id: string
  concrete_model_id: string | null
  invocation_ordinal: integer
  started_at: timestamp
  ended_at: timestamp
  elapsed_milliseconds: integer
  terminal_outcome: succeeded | failed | cancelled | timed_out | interrupted | ambiguous | unknown
  retry_of_invocation_usage_id: Ref<InvocationUsage>?
  telemetry:
    source: host | capability_provider | operational_provider | user | other
    source_ref: string
    availability: measured | partial | unavailable
    confidence: high | medium | low | unavailable
  tokens: {input: integer | null, output: integer | null, other: integer | null}
  cost:
    availability: measured | estimated | unavailable
    amount: number | null
    currency: string | null
    basis: string
    source: string
  recorded_at: timestamp

run_execution_economics:
  schema_version: 1
  run_execution_economics_id: Ref<RunExecutionEconomics>
  run_id: Ref<Run>
  provider_snapshot_id: Ref<ProviderSnapshot>
  observed_state_digest: string
  period_started_at: timestamp
  period_ended_at: timestamp
  run_wall_clock_elapsed_milliseconds: integer
  delegation_count: integer
  invocation_count: integer
  model_aggregates:
    - concrete_model_id: string
      invocation_count: integer
      distinct_assignment_count: integer
      retry_count: integer
      cumulative_execution_milliseconds: integer
      available_tokens: {input: integer, output: integer, other: integer}
      unavailable_token_counts: {input: integer, output: integer, other: integer}
      measured_cost_totals: [{amount: number, currency: string}]
      estimated_cost_totals: [{amount: number, currency: string}]
      unavailable_cost_count: integer
  unavailable_model_identifier_count: integer
  recorded_at: timestamp
```

Invariants: both record kinds are immutable and belong to one run. Delegated invocation usage supplies assignment and attempt together; undelegated control-plane usage supplies neither. Route identity, concrete model field, ordinal, time, outcome, retry relation, telemetry provenance, all token dimensions, and cost availability are REQUIRED. A non-null model id is copied exactly from attributable telemetry; unavailable model identity is null and counted, never replaced by a family name, `"unknown"`, or recommendation. Nullable token/cost values mean unavailable and MUST NOT be coerced to zero. Measured or estimated cost requires amount and uppercase ISO 4217 currency; unavailable cost requires both null. Retry links are acyclic and preserve run and delegated assignment identity. Aggregate records are derived from the complete retained usage ledger at the referenced provider snapshot, group by exact non-null concrete model id, separate measured from estimated cost and currencies, and count every unavailable value. Cumulative execution time is the sum of invocation elapsed time and MAY exceed run wall-clock elapsed under parallelism. Status may compute the same shape without persisting it and remains read-only.

Valid usage: `{schema_version: 1, invocation_usage_id: usage:42/api/1, run_id: run:42, assignment_id: assignment:42/api, assignment_attempt_id: attempt:42/api/1, capability_id: implementation.api-contracts, capability_provider_id: specialist-family.aia.implementation, specialist_family_member_id: aia-api-and-contract-implementation-engineer, effective_instance_id: instance:aia-api/1, concrete_model_id: "vendor/model-2026-08-01", invocation_ordinal: 1, started_at: "2026-08-13T09:05:00Z", ended_at: "2026-08-13T09:05:02Z", elapsed_milliseconds: 2000, terminal_outcome: succeeded, telemetry: {source: host, source_ref: execution:42/api/1, availability: partial, confidence: high}, tokens: {input: 1200, output: 300, other: null}, cost: {availability: unavailable, amount: null, currency: null, basis: "Host exposed no billing telemetry", source: execution:42/api/1}, recorded_at: "2026-08-13T09:05:03Z"}`  
Invalid usage: `{schema_version: 1, invocation_usage_id: usage:42/api/1, run_id: run:42, concrete_model_id: "recommended-model", tokens: {input: 0}, cost: {availability: unavailable, amount: 0}}` — the route, timing, outcome, telemetry, and remaining dimensions are missing, the model is not an observed concrete id, and unavailable cost cannot be zero.

### Assignment execution envelope

```yaml
department_context:
  schema_version: 1
  assignment_id: Ref<Assignment>
  assignment_attempt_id: Ref<AssignmentAttempt>
  assignment_attempt_number: integer
  run_id: Ref<Run>
  run_generation: integer
  work_id: Ref<Work>
  parent_work_id: Ref<Work>?
  mode: department-aware | managed
  objective: string
  capability_id: CapabilityId
  capability_provider_id: string?
  specialist_family_member_id: string?
  effective_instance_id: string?
  selector_contract_id: string?
  independence_evaluation: IndependenceEvaluation?
  intent: string
  expected_output: string
  acceptance: string[]
  non_goals: string[]
  operational_provider_id: string
  provider_record_id: string
  correlation_id: string
  authority_profile_id: Ref<AuthorityProfile>
  delegated_authority: AuthorityGrant[]
  consultation_policy:
    enabled: boolean
    max_requests: integer
    max_participants: integer
    deadline: timestamp?
    registry_snapshot_id: Ref<RegistrySnapshot>
    lookup_port: CapabilityRegistryPort
  required_evidence_refs: Ref<Evidence>[]
  supplied_evidence_refs: Ref<Evidence>[]
  claim_id: Ref<Claim>?
  fencing_token: string?
  claimed_at: timestamp?
  lease_expires_at: timestamp?
  idempotency_key: string
```

Invariants: `assignment_id` is stable across non-terminal retries and handoff; `assignment_attempt_id` is unique per dispatch/reissue and its number increases monotonically; `run_generation` MUST equal the run generation that issued the envelope. A managed assignment MUST name one capability and one `capability_provider_id`; a department-aware envelope MAY omit the provider before resolution. A managed specialist-family dispatch MUST also name `specialist_family_member_id`, `effective_instance_id`, any completing `selector_contract_id`, and a passed/not-required `independence_evaluation`; family-only or selection-deferred envelopes are invalid. Any named provider/member MUST occur in the completed resolution from the registry snapshot bound to this run generation. Delegated authority is a subset of the caller's effective authority and no greater than both family and member maxima; `lease_expires_at > claimed_at` when both exist. `claim_id`, `fencing_token`, `claimed_at`, and `lease_expires_at` are all present or all absent. A managed participant MUST receive all four before any assignment-produced mutation other than the `claim.acquire` or `claim.takeover` that establishes them. A refreshed envelope after renewal retains assignment and attempt ids, route, claim id, and fencing token and updates the expiry. A resume reissues a new assignment attempt envelope before side effects; cached prior-generation envelopes never authorize writes.

Valid: `{schema_version: 1, assignment_id: assignment:42/api, assignment_attempt_id: attempt:42/api/1, assignment_attempt_number: 1, run_id: run:42, run_generation: 1, work_id: work:42/api, mode: managed, objective: "Define API", capability_id: implementation.api-contracts, capability_provider_id: specialist-family.aia.implementation, specialist_family_member_id: aia-api-and-contract-implementation-engineer, effective_instance_id: instance:aia-api/1, selector_contract_id: aeda.selector.aia.implementation.v1, independence_evaluation: {requirement: none, result: not_required, compared_author_actor_ids: [], compared_executor_actor_ids: [], compared_prior_member_ids: [], compared_prior_effective_instance_ids: [], matched_conflict_keys: [], required_separation_tags: [], rationale: "No separation requested"}, intent: implement-contract, expected_output: "Contract docs", acceptance: [], non_goals: [], operational_provider_id: "local-repository:mycursor", provider_record_id: AEDA-42, correlation_id: correlation:42/api, authority_profile_id: profile:42, delegated_authority: [], consultation_policy: {enabled: true, max_requests: 2, max_participants: 3, registry_snapshot_id: snapshot:abc, lookup_port: CapabilityRegistryPort}, required_evidence_refs: [], supplied_evidence_refs: [], claim_id: claim:42/api/1, fencing_token: "epoch:000042", claimed_at: "2026-08-13T09:00:00Z", lease_expires_at: "2026-08-13T10:00:00Z", idempotency_key: "run:42|assignment:42/api"}`  
Invalid: `{schema_version: 1, run_id: run:42, work_id: work:42/api, mode: managed, capability_id: implementation.api-contracts}` — no stable assignment id, provider correlation, authority, or idempotency key.

### Event

```yaml
event:
  schema_version: 1
  event_id: Ref<Event>
  run_id: Ref<Run>
  work_id: Ref<Work>?
  assignment_id: Ref<Assignment>?
  activation_attempt_id: Ref<ActivationAttempt>?
  assignment_attempt_id: Ref<AssignmentAttempt>?
  checkpoint_report_id: Ref<CheckpointReport>?
  handoff_id: Ref<Handoff>?
  human_gate_id: Ref<HumanGate>?
  human_gate_resolution_id: Ref<HumanGateResolution>?
  reconciliation_id: Ref<Reconciliation>?
  mutation_receipt_id: Ref<MutationReceipt>?
  type: run.activated | run.resume_requested | run.resumed | run.forked | run.status_changed | run.completed | run.suspended | run.blocked | run.failed | run.cancelled | run.superseded | work.discovered | work.deduplicated | work.created | work.status_changed | work.claimed | work.delegated | work.completed | work.blocked | work.cancelled | work.superseded | assignment.attempted | assignment.status_changed | assignment.checkpoint_reported | assignment.stale | assignment.completed | assignment.failed | assignment.cancelled | assignment.superseded | claim.acquired | claim.renewed | claim.released | claim.expired | claim.revoked | claim.taken_over | claim.stale_write_rejected | claim.split_brain_detected | capability.requested | consultation.opened | consultation.status_changed | consultation.consolidated | consultation.cancelled | decision.recorded | decision.superseded | evidence.recorded | artifact.produced | human_gate.opened | human_gate.resolved | provider.mutated | run.reconciled
  occurred_at: timestamp
  actor: ActorRef
  operational_provider_id: string
  correlation_id: string
  causation_id: Ref<Event>?
  idempotency_key: string
  payload: JsonObject
  evidence_refs: Ref<Evidence>[]
```

Invariants: events are immutable; `causation_id != event_id`; assignment-produced events MUST carry `assignment_id`; `work.delegated` MUST carry both `work_id` and `assignment_id`; retries of one logical effect use the same idempotency key. `run.activated`, `run.resume_requested`, and `run.resumed` carry `activation_attempt_id`; `assignment.attempted` carries `assignment_id` and `assignment_attempt_id`; `assignment.checkpoint_reported` carries `assignment_id`, `assignment_attempt_id`, and `checkpoint_report_id`; assignment terminal events carry `assignment_id`, `assignment_attempt_id`, and `handoff_id`; human-gate events carry `human_gate_id`, and `human_gate.resolved` also carries `human_gate_resolution_id`; `run.reconciled` carries `reconciliation_id`; `provider.mutated` carries `mutation_receipt_id`. Every lifecycle-transition event payload MUST carry the canonical domain, prior status, resulting status, run generation, transition reason, lifecycle operation idempotency key, mutation receipt id, and provider snapshot or reconciliation reference that authorized it. `run.resumed` additionally carries previous and resulting generation plus the complete assignment-disposition and claim-retirement summaries. `run.forked` carries predecessor/successor run ids, fork mode, both objective scopes, and the predecessor disposition reference for a superseding fork or the recorded parallel intent for a parallel fork. Claim-transition events MUST carry the affected `claim_id`, prior and resulting status, fencing token, claim version token, and authoritative operation time in `payload`; `claim.taken_over` additionally carries the predecessor and successor claim ids. A stale-write or split-brain event is system-produced evidence and MUST NOT be used as proof that the rejected mutation occurred.

Valid: `{schema_version: 1, event_id: event:42/delegated, run_id: run:42, work_id: work:42/api, assignment_id: assignment:42/api, type: work.delegated, occurred_at: "2026-08-13T09:05:00Z", actor: {kind: tool, id: aeda}, operational_provider_id: "local-repository:mycursor", correlation_id: correlation:42/api, idempotency_key: delegate-42-api, payload: {}, evidence_refs: []}`  
Invalid: `{schema_version: 1, event_id: event:42/delegated, run_id: run:42, type: work.delegated, occurred_at: yesterday}` — delegation lacks work/assignment correlation and timestamp is invalid.

### Evidence

```yaml
evidence:
  schema_version: 1
  evidence_id: Ref<Evidence>
  run_id: Ref<Run>
  work_id: Ref<Work>?
  assignment_id: Ref<Assignment>?
  kind: observation | test_result | review_finding | provider_state | user_statement | metric | log | policy | external_reference
  subject: string
  claim: string
  provenance: EvidenceProvenance
  observed_at: timestamp
  recorded_at: timestamp
  integrity: {algorithm: string, digest: string}?
  artifact_refs: Ref<Artifact>[]
  confidence: high | medium | low | unknown
```

Invariants: provenance MUST identify a retrievable source or explicitly identify user-supplied/in-memory evidence; inference MUST NOT be recorded as observation; an integrity digest MUST name its algorithm.

Valid: `{schema_version: 1, evidence_id: evidence:42/test, run_id: run:42, work_id: work:42/api, kind: test_result, subject: "Schema validation", claim: "Examples validated", provenance: {kind: system, source_id: local-test}, observed_at: "2026-08-13T09:10:00Z", recorded_at: "2026-08-13T09:10:01Z", artifact_refs: [artifact:42/report], confidence: high}`  
Invalid: `{schema_version: 1, evidence_id: evidence:42/test, run_id: run:42, kind: fact, claim: "passed"}` — invalid kind and missing subject, provenance, timestamps, artifacts, and confidence.

### Artifact

```yaml
artifact:
  schema_version: 1
  artifact_id: Ref<Artifact>
  run_id: Ref<Run>
  work_id: Ref<Work>?
  assignment_id: Ref<Assignment>?
  kind: plan | document | diff | commit | branch | pull_request | build | test_report | release | deployment | telemetry_snapshot | outcome_report | other
  name: string
  uri: string
  produced_at: timestamp
  produced_by: ActorRef
  provider_ref: ProviderRef?
  integrity: {algorithm: string, digest: string}?
  media_type: string?
  supersedes_artifact_id: Ref<Artifact>?
```

Invariants: `uri` MUST be a stable retrievable reference, not embedded secret material; `supersedes_artifact_id != artifact_id`; release/deployment/outcome artifacts alone do not prove successful acceptance.

Valid: `{schema_version: 1, artifact_id: artifact:42/diff, run_id: run:42, assignment_id: assignment:42/api, kind: diff, name: "AEDA schema diff", uri: "repo://mycursor/.agents/skills/aeda", produced_at: "2026-08-13T09:15:00Z", produced_by: {kind: agent, id: aia-api-and-contract-implementation-engineer}}`  
Invalid: `{schema_version: 1, artifact_id: artifact:42/diff, run_id: run:42, kind: patch, name: "", uri: ""}` — invalid kind and empty identity fields.

### Consultation and response

```yaml
consultation:
  schema_version: 1
  consultation_id: Ref<Consultation>
  run_id: Ref<Run>
  work_id: Ref<Work>
  assignment_id: Ref<Assignment>?
  request_id: Ref<CapabilityRequest>
  question: string
  participant_routes: CapabilityDispatchTarget[]
  mode: advisory | independent | council
  status: ConsultationStatus
  response_refs: Ref<ConsultationResponse>[]
  opened_at: timestamp
  deadline: timestamp?
  consolidated_decision_id: Ref<Decision>?
  unresolved_dissent: string[]
  supersedes_consultation_id: Ref<Consultation>?

consultation_response:
  schema_version: 1
  response_id: Ref<ConsultationResponse>
  consultation_id: Ref<Consultation>
  capability_provider_id: string
  specialist_family_member_id: string?
  effective_instance_id: string
  assignment_id: Ref<Assignment>?
  stance: support | challenge | contextualise | defer | jointly-own | merge | withdraw | propose
  proposal: string
  evidence_refs: Ref<Evidence>[]
  artifact_refs: Ref<Artifact>[]
  conflicts_or_independence_limits: string[]
  responded_at: timestamp
```

Invariants: every participant route MUST be a completed dispatch target from the bound registry snapshot. A specialist-family route requires its concrete member and effective instance; family-only and deferred routes are invalid. Independent mode MUST use an effective instance distinct from every author/executor/prior instance named by the capability request and satisfy the selected member's conflict metadata. A response route MUST match one participant route exactly. Consolidation MUST preserve unresolved dissent. Ownership/lifecycle effects are not implied by consultation. Consolidated and cancelled consultations are terminal; a later question uses a new consultation id and MAY identify the terminal predecessor in `supersedes_consultation_id`.

Valid consultation: `{schema_version: 1, consultation_id: consultation:42/security, run_id: run:42, work_id: work:42/api, request_id: request:42/security, question: "Is the contract safe?", participant_routes: [{capability_provider_id: specialist-family.ava.verification, specialist_family_member_id: ava-security-and-trust-boundaries-reviewer, effective_instance_id: instance:ava-security/1, selector_contract_id: aeda.selector.ava.verification.v1}], mode: independent, status: open, response_refs: [], opened_at: "2026-08-13T09:20:00Z", unresolved_dissent: []}`  
Invalid consultation: `{schema_version: 1, consultation_id: consultation:42/security, run_id: run:42, mode: vote, status: done}` — missing work/request/question/participants and invalid enums.  
Valid response: `{schema_version: 1, response_id: response:42/security/1, consultation_id: consultation:42/security, capability_provider_id: specialist-family.ava.verification, specialist_family_member_id: ava-security-and-trust-boundaries-reviewer, effective_instance_id: instance:ava-security/1, stance: challenge, proposal: "Require opaque concurrency tokens", evidence_refs: [], artifact_refs: [], conflicts_or_independence_limits: [], responded_at: "2026-08-13T09:25:00Z"}`  
Invalid response: `{schema_version: 1, response_id: response:42/security/1, consultation_id: consultation:42/security, operational_provider_id: "linear:acme", stance: agree}` — wrong provider identity and invalid stance.

### Decision

```yaml
decision:
  schema_version: 1
  decision_id: Ref<Decision>
  run_id: Ref<Run>
  work_id: Ref<Work>
  assignment_id: Ref<Assignment>?
  question: string
  options: [{option_id: string, summary: string}]
  selected_option_id: string
  rationale: string
  decision_owner: ActorRef
  required_authority: AuthorityRequirement
  evidence_refs: Ref<Evidence>[]
  consultation_refs: Ref<Consultation>[]
  dissent: string[]
  reversibility: reversible | conditionally_reversible | irreversible
  decided_at: timestamp
  supersedes_decision_id: Ref<Decision>?
```

Invariants: selected option MUST exist in `options`; the owner's effective authority MUST satisfy `required_authority`; supersession MUST retain history and MUST NOT create a cycle.

Valid: `{schema_version: 1, decision_id: decision:42/schema, run_id: run:42, work_id: work:42/api, question: "How identify providers?", options: [{option_id: split, summary: "Split identities"}], selected_option_id: split, rationale: "Avoid collision", decision_owner: {kind: agent, id: aeda}, required_authority: {action_id: decision.record, scope_id: "run/run:42/work/work:42%2Fapi"}, evidence_refs: [], consultation_refs: [], dissent: [], reversibility: reversible, decided_at: "2026-08-13T09:30:00Z"}`  
Invalid: `{schema_version: 1, decision_id: decision:42/schema, run_id: run:42, work_id: work:42/api, options: [], selected_option_id: split}` — selected option does not exist and authority/evidence metadata is absent.

### Human gate and approval resolution

Human gates are precise immutable requests. Approval, denial, or completion of a manual action is a separate immutable resolution record; a provider status, comment, silence, elapsed deadline, adapter receipt, or AEDA inference is not approval.

```yaml
human_gate:
  schema_version: 1
  human_gate_id: Ref<HumanGate>
  run_id: Ref<Run>
  work_id: Ref<Work>?
  assignment_id: Ref<Assignment>?
  kind: authority | credentials | external_policy | destructive_or_irreversible | high_impact_decision | manual_environment | claim_safety
  question: string
  required_action: string
  required_authority: AuthorityRequirement
  gate_owner: ActorRef
  opened_by: ActorRef
  policy_refs: string[]
  evidence_refs: Ref<Evidence>[]
  opened_at: timestamp
  deadline: timestamp?

human_gate_resolution:
  schema_version: 1
  human_gate_resolution_id: Ref<HumanGateResolution>
  human_gate_id: Ref<HumanGate>
  run_id: Ref<Run>
  outcome: HumanGateResolution
  resolved_by: ActorRef
  exercised_authority: AuthorityRequirement
  decision_id: Ref<Decision>?
  evidence_refs: Ref<Evidence>[]
  resolution_text: string
  resolved_at: timestamp
  supersedes_human_gate_resolution_id: Ref<HumanGateResolution>?
```

Invariants: the gate owner is the named human, policy authority, or external system able to satisfy the gate; `deadline > opened_at` when present; a gate is open until a conformant resolution exists. The resolver and exercised authority MUST satisfy the gate's exact owner/action/scope requirement. `approved` requires explicit approval evidence; `manual_action_completed` requires evidence of the named action; `denied` does not authorize the action. At most one effective resolution exists. A correction never edits a resolution: an authorized successor names the predecessor, preserves all evidence, and cannot broaden the original gate's action or scope. Resolution does not itself perform the gated provider mutation.

Valid gate: `{schema_version: 1, human_gate_id: gate:42/release, run_id: run:42, work_id: work:42/release, kind: destructive_or_irreversible, question: "Approve production publication?", required_action: "Approve the production release", required_authority: {action_id: release.publish, scope_id: "release/acme/target/production"}, gate_owner: {kind: human, id: user:release-owner}, opened_by: {kind: tool, id: aeda}, policy_refs: [policy:production-approval], evidence_refs: [], opened_at: "2026-08-13T09:30:00Z"}`
Valid resolution: `{schema_version: 1, human_gate_resolution_id: gate-resolution:42/release/1, human_gate_id: gate:42/release, run_id: run:42, outcome: approved, resolved_by: {kind: human, id: user:release-owner}, exercised_authority: {action_id: release.publish, scope_id: "release/acme/target/production"}, evidence_refs: [evidence:42/release-approval], resolution_text: "Approved for this target", resolved_at: "2026-08-13T09:35:00Z"}`
Invalid resolution: `{schema_version: 1, human_gate_resolution_id: gate-resolution:42/release/1, human_gate_id: gate:42/release, run_id: run:42, outcome: approved, resolved_by: {kind: agent, id: aeda}, evidence_refs: []}` — AEDA self-approval lacks the required owner, authority, and evidence.

### Claim

```yaml
claim:
  schema_version: 1
  claim_id: Ref<Claim>
  run_id: Ref<Run>
  work_id: Ref<Work>
  assignment_id: Ref<Assignment>
  run_generation: integer
  exclusivity_key: string
  capability_id: CapabilityId
  capability_provider_id: string
  specialist_family_member_id: string?
  claimant: ActorRef
  claimed_at: timestamp
  expires_at: timestamp
  fencing_token: string
  claim_version_token: string
  idempotency_key: string
  status: active | released | completed | expired | revoked | superseded
  ended_at: timestamp?
  superseded_by_claim_id: Ref<Claim>?
```

`exclusivity_key` identifies the unit that MUST have at most one active writer, normally the normalized run/work/capability mutation scope. It is stable across retries and takeover and MUST NOT contain provider-native identity without the operational-provider namespace.

Invariants:

- `expires_at > claimed_at`; run generation, assignment, work, capability, capability provider, and concrete family member MUST match the delegation envelope.
- `claim_version_token` is the opaque compare-and-set revision of this claim record. It changes after every successful state transition, including renewal.
- `fencing_token` identifies one active lease generation. It remains unchanged by renewal. Every acquire or takeover on an `exclusivity_key` MUST allocate a token strictly greater than every token previously issued for that key, including released, expired, revoked, or superseded claims.
- `active` requires `ended_at` and `superseded_by_claim_id` to be absent. Every other status requires `ended_at`. Only `superseded` may set `superseded_by_claim_id`, and that successor MUST have the same `exclusivity_key`.
- A conforming operational view contains at most one `active` claim per `exclusivity_key`. An active claim whose `expires_at` is at or before the adapter's authoritative commit-time clock is not mutation-eligible even before an expiry event is appended. A claim from any generation other than the canonical current active run generation is not mutation-eligible and MUST be retired at the next successful resume or closure boundary.
- Claims created before this completed contract that lack `exclusivity_key`, `fencing_token`, or `claim_version_token` MAY be retained as legacy evidence, but MUST be treated as unfenced and MUST NOT authorize autonomous assignment-produced writes.

### Claim state machine

All transitions are single linearizable compare-and-set operations over the `exclusivity_key` and affected claim record(s). “No effect” means no claim, work-state, event, or assignment mutation may be partially committed. The adapter resolves the operation idempotency key before evaluating the state preconditions: an exact replay returns its stored result, while the table applies to the first execution of a logical operation.

| Operation | Legal source | Required preconditions at authoritative commit time | Result |
|---|---|---|---|
| acquire | no claim exists for the proposed `claim_id` | canonical run is `active` at proposed `run_generation`; no active unexpired claim exists for `exclusivity_key`; proposed ids and envelope match; operation idempotency key is unused or matches the same request digest | create `active`; allocate a new fencing token greater than all prior tokens for the key; return new claim version |
| renew | `active` | canonical run is `active` at claim `run_generation`; expected claim version, assignment, claimant, claim id, and fencing token all match; lease has not expired; requested expiry is later and within provider limits | remain `active`; retain fencing token; advance expiry and claim version |
| release | `active` | canonical run is `active` at claim `run_generation`; expected claim version, assignment, claimant, claim id, and fencing token match; lease has not expired | `terminal_completed` becomes `completed`; `checkpoint_release`, `terminal_failed`, `terminal_cancelled`, or `terminal_superseded` becomes `released`; set `ended_at`; advance claim version |
| expiry | `active` | expected claim version and expiry match; authoritative clock is at or after `expires_at` | become `expired`; set `ended_at`; advance claim version |
| revoke | `active` | expected claim version matches and caller has `provider.claim.revoke` authority; reason is recorded | become `revoked`; set `ended_at`; advance claim version |
| takeover | `expired`, `revoked`, or `released`, or an `active` predecessor expired at commit time | canonical run is `active` at successor `run_generation`; predecessor version/status/expiry match; no other active unexpired claim exists for the key; successor claim and assignment are valid; idempotency key is unused or matches the same request digest | atomically terminalize predecessor as `superseded`, create successor `active`, link `superseded_by_claim_id`, and allocate a strictly greater fencing token |

`completed` and `superseded` are terminal. A released claim may be taken over only when the assignment has no terminal handoff; a terminal assignment can never acquire or take over another claim. An early takeover of an unexpired active claim is forbidden; revoke it first under separate authority, then take over. A failed precondition returns no effect. Repeating the same operation with the same idempotency key and material request returns the original result; reusing that key with different material input is invalid.

The release transition is not a caller-visible standalone provider operation. `checkpoint_release` is applied only inside `assignment.report_checkpoint`; `terminal_completed`, `terminal_failed`, `terminal_cancelled`, and `terminal_superseded` are applied only inside `assignment.close` or an atomic run lifecycle operation. Claim outcome therefore cannot be published separately from the corresponding checkpoint or terminal assignment status and handoff.

The table governs ordinary claim operations while a generation is active. `run.resume_generation`, `run.close`, and superseding `run.fork_publish` may retire the complete expected set of active generation claims through `ClaimRetirement` entries under the lifecycle operation's stronger atomic status/generation barrier. They MUST NOT use generic claim writes, omit an active claim, or create a successor active claim in that same commit.

A takeover that resumes or transfers the same bounded assignment MUST preserve `assignment_id` even when `claimant` changes. A successor may use a new assignment id only when the execution envelope materially changes; that is reassignment, not retry. When takeover supersedes an already terminal predecessor, its existing `ended_at` is preserved; when it supersedes an active-but-expired predecessor, `ended_at` is the authoritative takeover time.

Valid: `{schema_version: 1, claim_id: claim:42/api/1, run_id: run:42, run_generation: 1, work_id: work:42/api, assignment_id: assignment:42/api, exclusivity_key: "run/run:42/work/work:42%2Fapi/capability/implementation.api-contracts", capability_id: implementation.api-contracts, capability_provider_id: specialist-family.aia.implementation, specialist_family_member_id: aia-api-and-contract-implementation-engineer, claimant: {kind: agent, id: aia-api-and-contract-implementation-engineer}, claimed_at: "2026-08-13T09:00:00Z", expires_at: "2026-08-13T10:00:00Z", fencing_token: "epoch:000042", claim_version_token: "claim-rev:1", idempotency_key: claim-42-api, status: active}`  
Invalid: `{schema_version: 1, claim_id: claim:42/api, run_id: run:42, work_id: work:42/api, expires_at: "2026-08-13T08:00:00Z", status: held}` — no assignment correlation and invalid status/timing.

### Checkpoint report

A checkpoint report is an immutable non-terminal progress observation. It never closes an assignment and never substitutes for a terminal handoff.

```yaml
checkpoint_report:
  schema_version: 1
  checkpoint_report_id: Ref<CheckpointReport>
  checkpoint_number: integer
  run_id: Ref<Run>
  run_generation: integer
  work_id: Ref<Work>
  assignment_id: Ref<Assignment>
  assignment_attempt_id: Ref<AssignmentAttempt>
  capability_id: CapabilityId
  capability_provider_id: string
  specialist_family_member_id: string?
  disposition: progress | partial | waiting | blocked | no_action
  resulting_assignment_status: active | partial | waiting | blocked
  claim_action: retain | release
  summary: string
  completed_scope: string[]
  remaining_scope: string[]
  evidence_refs: Ref<Evidence>[]
  artifact_refs: Ref<Artifact>[]
  invocation_usage_refs: Ref<InvocationUsage>[]
  mutation_receipt_refs: Ref<MutationReceipt>[]
  blockers: string[]
  resume_condition: string?
  next_review_at: timestamp?
  reported_by: ActorRef
  reported_at: timestamp
```

Invariants: checkpoint numbers start at `1`, increase by exactly one per assignment, and are never reused; all identity, capability-provider, and concrete-member fields match the current assignment and attempt. `invocation_usage_refs` names every invocation included in this reported execution interval; each referenced record matches the run, assignment, attempt, route, and concrete member. The disposition/status mapping is exact: `progress → active`, `partial → partial`, `waiting → waiting`, `blocked → blocked`, and `no_action → waiting`. `blocked` and `no_action` require `claim_action: release` and a precise `resume_condition`; `progress` requires `retain`; `partial` and `waiting` may retain only when `next_review_at` is present, precedes the provider renewal-window boundary, and the participant can continue safely without external authority or manual action. Otherwise they require `release` and a resume condition. `retain` requires the same active claim/attempt to remain current; `release` terminalizes only the claim as `released`, not the assignment. Each external mutation is receipted. Checkpoint publication, assignment status, optional claim release, event, receipt, and idempotency result are one `assignment.report_checkpoint` effect.

### Terminal handoff

```yaml
handoff:
  schema_version: 1
  handoff_id: Ref<Handoff>
  run_id: Ref<Run>
  run_generation: integer
  work_id: Ref<Work>
  assignment_id: Ref<Assignment>
  assignment_attempt_id: Ref<AssignmentAttempt>
  capability_id: CapabilityId
  capability_provider_id: string
  specialist_family_member_id: string?
  disposition: completed | failed | cancelled | superseded
  summary: string
  evidence_refs: Ref<Evidence>[]
  artifact_refs: Ref<Artifact>[]
  decision_refs: Ref<Decision>[]
  assumption_refs: string[]
  consultation_refs: Ref<Consultation>[]
  invocation_usage_refs: Ref<InvocationUsage>[]
  mutation_receipt_refs: Ref<MutationReceipt>[]
  newly_discovered_work_ids: Ref<Work>[]
  residual_risks: string[]
  blockers: string[]
  recommended_next_capability_ids: CapabilityId[]
  tools_and_specialists_used: string[]
  authored_by: ActorRef
  recorded_at: timestamp
```

Invariants: the handoff MUST match exactly one delegation envelope and attempt; run/generation/work/capability/provider/concrete-member MUST match. `invocation_usage_refs` names every invocation included in the terminal execution interval; each referenced record matches the run, assignment, attempt, route, and concrete member. Its disposition MUST exactly equal the assignment's terminal status. Each side effect MUST have a mutation receipt; `completed` requires no unresolved assignment blocker and maps the active claim to `completed`; `failed`, `cancelled`, and `superseded` map the active claim to `released`. A `superseded` handoff requires the assignment projection's named successor. One assignment produces exactly one terminal handoff, immutable after publication. `assignment.close` or an atomic run lifecycle operation publishes the handoff, terminal assignment projection, claim terminalization, terminal event, receipt, and idempotency result together. Exact retry returns that same effect; a competing handoff id/content is an idempotency conflict. A terminal handoff closes only the assignment and grants no work/run closure, decision, verification acceptance, approval, or human-gate resolution.

Valid: `{schema_version: 1, handoff_id: handoff:42/api, run_id: run:42, run_generation: 1, work_id: work:42/api, assignment_id: assignment:42/api, assignment_attempt_id: attempt:42/api/1, capability_id: implementation.api-contracts, capability_provider_id: specialist-family.aia.implementation, specialist_family_member_id: aia-api-and-contract-implementation-engineer, disposition: completed, summary: "Contracts defined", evidence_refs: [], artifact_refs: [artifact:42/diff], decision_refs: [], assumption_refs: [], consultation_refs: [], invocation_usage_refs: [usage:42/api/1], mutation_receipt_refs: [], newly_discovered_work_ids: [], residual_risks: [], blockers: [], recommended_next_capability_ids: [verification.contracts], tools_and_specialists_used: [aia-api-and-contract-implementation-engineer], authored_by: {kind: agent, id: aia-api-and-contract-implementation-engineer}, recorded_at: "2026-08-13T09:40:00Z"}`  
Invalid: `{schema_version: 1, handoff_id: handoff:other, run_id: run:42, work_id: work:42/api, assignment_id: assignment:99, disposition: completed}` — assignment mismatch and missing required traceability.

### Reconciliation and disposition

```yaml
reconciliation:
  schema_version: 1
  reconciliation_id: Ref<Reconciliation>
  run_id: Ref<Run>
  operational_provider_id: string
  reason: activation | resume | pre_mutation | ambiguous_mutation | external_change | closure
  provider_snapshot_id: Ref<ProviderSnapshot>
  expected_state_digest: string?
  observed_state_digest: string
  watermark_before: string?
  watermark_after: string?
  conflict_refs: string[]
  mutation_receipt_refs: Ref<MutationReceipt>[]
  resulting_event_refs: Ref<Event>[]
  status: ReconciliationStatus
  reconciled_at: timestamp

disposition:
  schema_version: 1
  disposition_id: Ref<Disposition>
  run_id: Ref<Run>
  run_generation: integer
  work_id: Ref<Work>?
  assignment_id: Ref<Assignment>?
  disposition: ClosureDisposition
  reconciliation_id: Ref<Reconciliation>
  provider_snapshot_id: Ref<ProviderSnapshot>
  observed_state_digest: string
  reconciliation_watermark: string?
  reason_code: string
  summary: string
  evidence_refs: Ref<Evidence>[]
  blocker_refs: string[]
  next_eligible_action: AuthorityRequirement?
  resume_condition: string?
  recorded_at: timestamp
```

`ProviderSnapshot` is:

```yaml
provider_snapshot:
  schema_version: 1
  snapshot_id: Ref<ProviderSnapshot>
  run_id: Ref<Run>
  operational_provider_id: string
  capture_kind: full | incremental | best_effort
  snapshot_token: string?
  watermark: string?
  generation_write_token: string
  observed_state_digest: string
  completeness_manifest_id: Ref<SnapshotCompletenessManifest>
  captured_at: timestamp

snapshot_completeness_manifest:
  schema_version: 1
  completeness_manifest_id: Ref<SnapshotCompletenessManifest>
  snapshot_id: Ref<ProviderSnapshot>
  run_id: Ref<Run>
  operational_provider_id: string
  capture_kind: full | incremental | best_effort
  base_snapshot_id: Ref<ProviderSnapshot>?
  required_record_kinds: CanonicalRecordKind[]
  domain_coverage:
    - record_kind: CanonicalRecordKind
      coverage: full | incremental
      completeness: complete | best_effort | omitted
      snapshot_token: string?
      watermark_before: string?
      watermark_after: string?
      record_count: integer
      tombstone_count: integer
      content_digest: string
      native_version_digest: string
      tombstones_complete: boolean
      supersession_links_complete: boolean
      completeness_proof:
        method: stable_snapshot_token | strong_read | complete_change_feed | adapter_enumeration
        proof_ref: string
        proof_digest: string
  operation_idempotency_results_complete: boolean
  native_versions_complete: boolean
  manifest_digest: string
  generated_at: timestamp
```

`CanonicalRecordKind` is:

```yaml
CanonicalRecordKind: activation_attempt | run | work | work_relationship | assignment | assignment_attempt | invocation_usage | run_execution_economics | checkpoint_report | handoff | consultation | consultation_response | decision | human_gate | human_gate_resolution | evidence | artifact | authority_profile | budget | registry_binding | registry_snapshot | capability_manifest | capability_request | capability_resolution | capability_health | registry_tombstone | event | mutation_receipt | operation_idempotency_result | claim | provider_snapshot | snapshot_completeness_manifest | reconciliation | disposition | record_tombstone
```

The REQUIRED resume domain set is every value above except `capability_manifest`, `capability_health`, and `registry_tombstone`, whose historical data is retrieved and digest-verified through the required `registry_binding` and `registry_snapshot` domains. For resume or closure, `required_record_kinds` MUST equal this set exactly; a request may add optional registry domains but neither caller nor adapter may narrow the required set. A domain remains required even when it contains zero records; its coverage entry then has `record_count: 0` and still carries completeness proof. `invocation_usage` is the detailed reconstructable ledger; `run_execution_economics` contains immutable published snapshots and may be recomputed report-locally from a complete ledger without mutation. `provider_snapshot` and `snapshot_completeness_manifest` coverage include all prior records but exclude the snapshot and manifest currently being constructed to avoid self-reference.

Valid provider snapshot: `{schema_version: 1, snapshot_id: snapshot:provider/42/close, run_id: run:42, operational_provider_id: "local-repository:mycursor", capture_kind: full, snapshot_token: "snapshot-rev:9", watermark: "change:120", generation_write_token: "generation-write:42/1/19", observed_state_digest: sha256-abc, completeness_manifest_id: snapshot-manifest:provider/42/close, captured_at: "2026-08-13T09:45:00Z"}`  
Invalid provider snapshot: `{schema_version: 1, snapshot_id: snapshot:provider/42/close, run_id: run:42, capture_kind: incremental}` — missing provider identity, watermark, generation-write token, digest, and capture time.

Invariants: a reconciliation and its provider snapshot belong to the same run/provider and have the same observed-state digest. `generation_write_token` is an opaque adapter CAS token for the run's assignment-mutation admission domain; every admitted assignment-produced mutation and every successful lifecycle generation boundary advances it. A lifecycle operation compares the snapshot token under its generation barrier and fails with no effect if any assignment mutation committed after the snapshot cut. The completeness manifest belongs to that same snapshot/run/provider, contains exactly one coverage entry for every value in `required_record_kinds`, and its `manifest_digest` covers normalized ordered coverage entries. A full snapshot requires `coverage: full`, `completeness: complete`, complete tombstones/supersession links, complete native versions, and complete operation-idempotency results for every required domain. An `incremental` snapshot requires a non-empty watermark, a complete change feed for every required domain, exact continuity from the accepted base snapshot/watermark, complete tombstones and supersession changes, and a digest-verified base snapshot; its materialized result after applying deltas MUST be equivalent to a full snapshot. Snapshot tokens, watermarks, and generation-write tokens are never interchangeable. A `best_effort` or any `omitted`/`best_effort` required domain MUST produce `conflicted` or `indeterminate`; it cannot support resume, lifecycle mutation, ambiguous replay, takeover, or closure. AEDA MUST reject resume before generation advance when any required domain, idempotency result, native version, tombstone, supersession link, registry binding, or completeness proof is absent, unresolved, stale, or digest-invalid. `consistent` means observed and expected normalized state already agree; `reconciled` means a fully explained legal transition produced agreement; `conflicted` means contradictory but identifiable evidence remains; `indeterminate` means the effect or ordering cannot be established. Neither `conflicted` nor `indeterminate` authorizes lifecycle progression, ambiguous-mutation replay, takeover, or affected assignment-produced writes. Provider observations control current native facts unless proven stale/corrupt, but they do not bypass canonical transition legality. Provider observation never overrides fencing safety: competing active claims, an incomparable token, or a mutation attributed to a stale fence requires `conflicted` or `indeterminate`, freezes assignment-produced writes for the affected key, and invokes the split-brain procedure in the Provider Adapter Contract.

Dispositions are immutable closure snapshots for exactly one run generation. They MUST reference a closure reconciliation and its provider snapshot. The disposition value MUST exactly equal the run status and lifecycle event published in the same `run.close` or superseding `run.fork_publish` commit. `completed`, `cancelled`, and `superseded` require no `resume_condition`; `suspended`, `blocked`, and `failed` require a precise `resume_condition`. Recording or reopening a later generation never edits or supersedes an earlier disposition.

Valid reconciliation: `{schema_version: 1, reconciliation_id: reconciliation:42/close, run_id: run:42, operational_provider_id: "local-repository:mycursor", reason: closure, provider_snapshot_id: snapshot:provider/42/close, observed_state_digest: sha256-abc, conflict_refs: [], mutation_receipt_refs: [], resulting_event_refs: [], status: consistent, reconciled_at: "2026-08-13T09:45:00Z"}`  
Invalid reconciliation: `{schema_version: 1, reconciliation_id: reconciliation:42/close, run_id: run:42, reason: retry, status: ok}` — invalid enums and no observed provider state.  
Valid disposition: `{schema_version: 1, disposition_id: disposition:42/1, run_id: run:42, run_generation: 1, disposition: suspended, reconciliation_id: reconciliation:42/close, provider_snapshot_id: snapshot:provider/42/close, observed_state_digest: sha256-abc, reason_code: waiting_external_evidence, summary: "No action currently eligible", evidence_refs: [], blocker_refs: [], resume_condition: "A new provider event supplies the required evidence", recorded_at: "2026-08-13T09:46:00Z"}`  
Invalid disposition: `{schema_version: 1, disposition_id: disposition:42, run_id: run:42, disposition: waiting, summary: "Later"}` — invalid disposition and missing generation/snapshot/evidence metadata.

## Capability-registry records

The `AEDA Capability Manifest and Discovery Protocol.md` remains authoritative for bootstrap, ownership, collision, precedence, health, tombstone, and routing semantics. These signatures fix the v1 field types and identity names without changing those semantics.

```yaml
capability_manifest:
  schema_version: 1
  capability_provider_id: string
  display_name: string
  version: semver
  provider_kind: tool | specialist-family | external | unavailable
  source: ManifestSource
  selector: {kind: skill | agent-family | external | none, value: string?}
  capabilities: CapabilityDefinition[]
  member_selection: SpecialistFamilySelectorContract?
  members: SpecialistFamilyMember[]?

ManifestSource:
  kind: frontmatter | manual | registration
  path: string
  contract_owner: string
  seed_maintainer: string?
  registrar: string
  attestation:
    status: owner-attested | maintainer-mirrored
    attested_by: string?
    contract_digest: string?
  mirror:
    seed_path: string?
    mirrored_source_path: string?
    mirrored_source_selector: string?

CapabilityDefinition:
  id: CapabilityId
  intents: string[]
  description: string?
  use_when: string[]
  do_not_use_when: string[]
  required_inputs: string[]
  optional_inputs: string[]
  outputs: string[]
  evidence_requirements: string[]
  authority: {maximum: recommend | decide | mutate, external_action_ids: CanonicalActionId[]}
  consultation_modes: (advisory | independent | council)[]
  independence: {can_review_own_work: boolean}
  economics: {relative_cost: low | medium | high | unknown, expected_duration: string?, max_concurrency: integer?}
  availability: {status: available | unavailable, reason: string?, expires_at: timestamp?}
  platforms: string[]
  tags: string[]

SpecialistFamilySelectorContract:
  mode: registry | owning-tool
  contract_id: string
  owner_capability_provider_id: string
  input_schema: SpecialistFamilySelectionInput
  output_schema: SpecialistFamilySelectionResult
  policy_path: string?

SpecialistFamilyMember:
  member_id: string
  version: semver
  selector: {kind: agent-name | agent-path | external, value: string}
  capabilities: MemberCapability[]
  authority: {maximum: recommend | decide | mutate, external_action_ids: CanonicalActionId[]}
  availability: {status: available | unavailable, reason: string?, expires_at: timestamp?}
  independence:
    can_review_own_work: boolean
    requires_distinct_effective_instance: boolean
    separation_tags: string[]
  conflicts:
    member_ids: string[]
    actor_ids: string[]
    conflict_keys: string[]
  source: ManifestSource

MemberCapability:
  id: CapabilityId
  intents: string[]

SpecialistFamilySelectionInput:
  schema_version: 1
  selector_contract_id: string
  request_id: Ref<CapabilityRequest>
  snapshot_id: Ref<RegistrySnapshot>
  family_capability_provider_id: string
  ordered_eligible_member_ids: string[]
  rejected_members: MemberRejection[]
  independence_context: IndependenceContext

SpecialistFamilySelectionResult:
  schema_version: 1
  selector_contract_id: string
  request_id: Ref<CapabilityRequest>
  snapshot_id: Ref<RegistrySnapshot>
  family_capability_provider_id: string
  ordered_eligible_member_ids: string[]
  selected_member_id: string
  rationale: string
  selected_by: ActorRef

IndependenceContext:
  author_actor_ids: string[]
  executor_actor_ids: string[]
  prior_member_ids: string[]
  prior_effective_instance_ids: string[]
  required_separation_tags: string[]

MemberCandidate:
  member_id: string
  member_version: semver
  effective_health: healthy | degraded | unhealthy | unknown
  independence_evaluation: IndependenceEvaluation
  rank: integer

MemberRejection:
  member_id: string
  reasons: string[]

capability_request:
  schema_version: 1
  request_id: Ref<CapabilityRequest>
  run_id: Ref<Run>
  work_id: Ref<Work>
  assignment_id: Ref<Assignment>?
  capability_id: CapabilityId
  intent: string
  subject: string
  question: string
  expected_output: string
  evidence_required: string[]
  evidence_supplied_refs: Ref<Evidence>[]
  independence: advisory | independent | none
  independence_context: IndependenceContext
  requested_authority: recommend | decide | mutate
  budget: {max_candidates: integer, max_participants: integer, deadline: timestamp?}
  constraints: string[]
  requested_at: timestamp

registry_snapshot:
  schema_version: 1
  snapshot_id: Ref<RegistrySnapshot>
  created_at: timestamp
  content_digest: string
  capability_provider_ids: string[]
  rejected_record_diagnostics: RegistryDiagnostic[]
  tombstone_refs: Ref<RegistryTombstone>[]

capability_resolution:
  schema_version: 1
  request_id: Ref<CapabilityRequest>
  snapshot_id: Ref<RegistrySnapshot>
  capability_id: CapabilityId
  ordered_candidate_capability_provider_ids: string[]
  rejected_candidates: [{capability_provider_id: string, reason: string}]
  selected_capability_provider_id: string?
  family_member_resolution:
    family_capability_provider_id: string
    ordered_eligible_members: MemberCandidate[]
    rejected_members: MemberRejection[]
    selection_status: not_applicable | selected | deferred | no_eligible_member
    selected_member_id: string?
    selector_contract: SpecialistFamilySelectorContract?
    independence_evaluation: IndependenceEvaluation?
  rationale: string

registry_binding:
  schema_version: 1
  registry_binding_id: Ref<RegistryBinding>
  run_id: Ref<Run>
  run_generation: integer
  registry_snapshot_id: Ref<RegistrySnapshot>
  registry_snapshot_content_digest: string
  snapshot_locator:
    kind: operational_provider_record | registry_port | uri
    provider_ref: ProviderRef?
    registry_port_ref: string?
    uri: string?
  bound_by: ActorRef
  bound_at: timestamp

capability_health:
  schema_version: 1
  capability_provider_id: string
  member_id: string?
  status: healthy | degraded | unhealthy | unknown
  observed_at: timestamp
  expires_at: timestamp
  evidence_refs: Ref<Evidence>[]

registry_tombstone:
  schema_version: 1
  tombstone_id: Ref<RegistryTombstone>
  capability_provider_id: string
  contract_owner: string
  reason: string
  effective_at: timestamp
  registry_revision: string

RegistryDiagnostic:
  source_path: string
  capability_provider_id: string?
  code: invalid | collision | unsupported_schema | owner_mismatch
  message: string
```

Registry invariants: ids preserve existing seed values; manifests contain at least one capability; semantic versions are valid; normalized capability definitions and members contain all non-optional arrays/objects (compact manual-seed defaults expand before validation); snapshots are immutable and digest ordered normalized content; selected providers occur in the ordered provider list; selected members occur in the ordered eligible-member list; health expiry is after observation; tombstones do not rewrite in-flight assignment snapshots. `selector.value` is null only for `selector.kind: none`; unavailable manifests require `provider_kind: unavailable`, `selector.kind: none`, and `availability.status: unavailable`.

`source.contract_owner` is the semantic contract owner. `seed_maintainer` is REQUIRED for `kind: manual`, OPTIONAL otherwise, and never grants contract ownership. `attestation.status: owner-attested` requires non-null `attested_by` and `contract_digest`, and the attester MUST be the contract owner or an authenticated delegated signer. `maintainer-mirrored` requires `seed_maintainer`, at least one mirror locator, and null owner-attestation fields. `source.owner` is a legacy alias only: a compatibility reader may map it to `contract_owner` with a diagnostic when unambiguous, but canonical writers MUST NOT emit it.

`member_selection` and non-empty `members` are REQUIRED exactly for `provider_kind: specialist-family`. Every member id is immutable and unique across the snapshot; its selector resolves exactly one executable artifact. Every member capability id occurs in the family capability set, has a non-empty exact intent set, and the member's authority maximum is no greater than the matched family capability maximum. A family/member declaration at the same owner/version with a different normalized digest is a collision. Member contract changes require a higher member version and higher family manifest version. A family-level unavailable/unhealthy state excludes all members; member-level unavailable/unhealthy excludes only that member.

For a non-family selected provider, `family_member_resolution.selection_status` is `not_applicable` and all family-specific collections/selections are empty or null. For a family, candidates are included only when capability, exact intent, authority, availability/health, and static independence/conflict checks pass. `selected` requires exactly one `selected_member_id`; `deferred` requires an owning-tool selector contract and no selected member; `no_eligible_member` requires an empty eligible list. A typed selector result MUST repeat the exact snapshot, request, family, contract id, and ordered eligible set; it may select only one member from that set. Dispatch is forbidden until selection is completed and any required fresh effective instance makes independence `passed`.

`capability_health.member_id` is null for a provider/family observation and REQUIRED for a member observation; the member MUST belong to the named family. Health observations never alter declared availability, ownership, selectors, capabilities, versions, or authority.

Registry-binding invariants: exactly one locator branch is present; `operational_provider_record` uses `provider_ref`, `registry_port` uses `registry_port_ref`, and `uri` uses a stable retrievable `uri`. Retrieval MUST return the immutable registry snapshot and its historical content with a digest equal to `registry_snapshot_content_digest`. The binding is operational-provider-retained reconstruction state, but the registry contract remains the semantic owner of snapshots, manifests, resolutions, health, and tombstones. A new generation publishes a new binding; it never edits a historical one.

Valid binding: `{schema_version: 1, registry_binding_id: registry-binding:42/1, run_id: run:42, run_generation: 1, registry_snapshot_id: snapshot:abc, registry_snapshot_content_digest: sha256-abc, snapshot_locator: {kind: registry_port, registry_port_ref: "CapabilityRegistryPort/snapshots/snapshot:abc"}, bound_by: {kind: tool, id: aeda}, bound_at: "2026-08-13T09:00:00Z"}`
Invalid binding: `{schema_version: 1, registry_binding_id: registry-binding:42/1, run_id: run:42, run_generation: 1, registry_snapshot_id: snapshot:abc, snapshot_locator: {kind: uri}}` — missing digest, retrievable locator, actor, and time.

Valid manifest: `{schema_version: 1, capability_provider_id: tool.aia, display_name: AIA, version: 1.0.0, provider_kind: tool, source: {kind: manual, path: ".agents/skills/aeda/references/AEDA Initial Capability Registry.md", contract_owner: tool.aia, seed_maintainer: tool.aeda, registrar: aeda.initial-registry, attestation: {status: maintainer-mirrored, attested_by: null, contract_digest: null}, mirror: {seed_path: ".agents/skills/aeda/references/AEDA Initial Capability Registry.md", mirrored_source_path: ".agents/skills/aia/SKILL.md", mirrored_source_selector: null}}, selector: {kind: skill, value: ".agents/skills/aia/SKILL.md"}, capabilities: [{id: implementation.software, intents: [implement-change], use_when: [], do_not_use_when: [], required_inputs: [], optional_inputs: [], outputs: [], evidence_requirements: [], authority: {maximum: recommend, external_action_ids: []}, consultation_modes: [advisory], independence: {can_review_own_work: true}, economics: {relative_cost: unknown}, availability: {status: available}, platforms: [provider-neutral], tags: []}]}`  
Invalid manifest: `{schema_version: 1, operational_provider_id: tool.aia, version: latest, provider_kind: service, capabilities: []}` — wrong identity, invalid version/kind, and no capability.  
Valid request: `{schema_version: 1, request_id: request:42/api, run_id: run:42, work_id: work:42/api, capability_id: implementation.api-contracts, intent: implement-contract, subject: "AEDA records", question: "Define v1 schemas", expected_output: "Canonical contracts", evidence_required: [], evidence_supplied_refs: [], independence: none, independence_context: {author_actor_ids: [], executor_actor_ids: [], prior_member_ids: [], prior_effective_instance_ids: [], required_separation_tags: []}, requested_authority: recommend, budget: {max_candidates: 3, max_participants: 1}, constraints: [], requested_at: "2026-08-13T09:00:00Z"}`  
Invalid request: `{schema_version: 1, request_id: request:42/api, capability: implementation.api-contracts, authority: root}` — legacy field names, invalid authority, and missing run/work context.  
Valid snapshot: `{schema_version: 1, snapshot_id: snapshot:abc, created_at: "2026-08-13T09:00:00Z", content_digest: sha256-abc, capability_provider_ids: [tool.aia], rejected_record_diagnostics: [], tombstone_refs: []}`  
Invalid snapshot: `{schema_version: 1, snapshot_id: snapshot:abc, providers: [tool.aia]}` — missing digest/timestamp and non-canonical field.  
Valid resolution: `{schema_version: 1, request_id: request:42/api, snapshot_id: snapshot:abc, capability_id: implementation.api-contracts, ordered_candidate_capability_provider_ids: [specialist-family.aia.implementation], rejected_candidates: [], selected_capability_provider_id: specialist-family.aia.implementation, family_member_resolution: {family_capability_provider_id: specialist-family.aia.implementation, ordered_eligible_members: [{member_id: aia-api-and-contract-implementation-engineer, member_version: 1.0.0, effective_health: unknown, independence_evaluation: {requirement: none, result: not_required, compared_author_actor_ids: [], compared_executor_actor_ids: [], compared_prior_member_ids: [], compared_prior_effective_instance_ids: [], matched_conflict_keys: [], required_separation_tags: [], rationale: "No separation requested"}, rank: 1}], rejected_members: [], selection_status: selected, selected_member_id: aia-api-and-contract-implementation-engineer, selector_contract: {mode: registry, contract_id: aeda.selector.aia.implementation.v1, owner_capability_provider_id: tool.aia, input_schema: SpecialistFamilySelectionInput, output_schema: SpecialistFamilySelectionResult, policy_path: ".agents/skills/aia/references/AIA Specialist Selection Matrix.md"}, independence_evaluation: {requirement: none, result: not_required, compared_author_actor_ids: [], compared_executor_actor_ids: [], compared_prior_member_ids: [], compared_prior_effective_instance_ids: [], matched_conflict_keys: [], required_separation_tags: [], rationale: "No separation requested"}}, rationale: "Exact family and member intent fit"}`  
Invalid resolution: `{schema_version: 1, request_id: request:42/api, snapshot_id: snapshot:abc, selected_capability_provider_id: tool.unknown}` — selected provider is not a listed candidate and capability is absent.  
Valid health: `{schema_version: 1, capability_provider_id: tool.aia, status: healthy, observed_at: "2026-08-13T09:00:00Z", expires_at: "2026-08-13T09:05:00Z", evidence_refs: []}`  
Invalid health: `{schema_version: 1, capability_provider_id: tool.aia, status: available, observed_at: "2026-08-13T09:05:00Z", expires_at: "2026-08-13T09:00:00Z"}` — declared availability is not observed health and expiry precedes observation.  
Valid tombstone: `{schema_version: 1, tombstone_id: tombstone:tool-old/1, capability_provider_id: tool.old, contract_owner: tool.old, reason: removed, effective_at: "2026-08-13T09:00:00Z", registry_revision: "12"}`  
Invalid tombstone: `{schema_version: 1, tombstone_id: tombstone:tool-old/1, operational_provider_id: tool.old}` — wrong identity and missing ownership/revision.

## Authority and budget records

Canonical authority evaluation is defined in `AEDA Authority Budget and Autonomy Policy.md`. The records are:

```yaml
authority_profile:
  schema_version: 1
  authority_profile_id: Ref<AuthorityProfile>
  run_id: Ref<Run>
  objective_scope_id: CanonicalScopeId
  grants: AuthorityGrant[]
  prohibitions: AuthorityGrant[]
  human_gate_conditions: string[]
  granted_by: ActorRef
  granted_at: timestamp
  expires_at: timestamp?

AuthorityGrant:
  action_id: CanonicalActionId
  scope_id: CanonicalScopeId
  delegable: boolean

BudgetUsage:
  consultation_requests: integer
  consultation_participants: integer
  consultation_waves: integer
  delegation_depth: integer
  parallel_work: integer
  token_or_cost: number | null
  provider_writes: integer

budget:
  schema_version: 1
  budget_id: Ref<Budget>
  run_id: Ref<Run>
  consultation: {max_requests: integer, max_participants_per_council: integer, max_waves: integer}
  delegation: {max_depth: integer, max_parallel_work: integer}
  execution: {deadline: timestamp?, token_or_cost_limit: number?, usage_basis: (input_tokens | output_tokens | total_tokens | cost)?, currency: string?, allow_estimates: boolean?}
  mutation: {max_provider_writes: integer}
  consumed: BudgetUsage
  remaining: BudgetUsage
```

Invariants: prohibitions override grants; profile expiry cannot exceed its parent delegation expiry; consumed and remaining MUST be internally consistent with configured maxima; `token_or_cost` is null only when no corresponding limit exists; financial, release, and destructive limits are represented by canonical grants/prohibitions, not free-form authority strings. `usage_basis` is REQUIRED exactly when `token_or_cost_limit` is present. `currency` is REQUIRED exactly for `usage_basis: cost` and MUST be an uppercase ISO 4217 code; it is absent for token bases. `allow_estimates` defaults to false and never authorizes an estimate without an attributable basis/source. `token_or_cost` is a configured budget basis, not a fabricated usage value: only compatible measured facts or policy-authorized estimates/reservations consume it. Unavailable telemetry never becomes zero and cannot prove remaining budget.

Valid authority: `{schema_version: 1, authority_profile_id: profile:42, run_id: run:42, objective_scope_id: "run/run:42", grants: [{action_id: provider.work.read, scope_id: "provider/local-repository:mycursor/project/mycursor/work/*", delegable: true}], prohibitions: [{action_id: release.publish, scope_id: "run/run:42", delegable: false}], human_gate_conditions: [], granted_by: {kind: human, id: user:owner}, granted_at: "2026-08-13T09:00:00Z"}`  
Invalid authority: `{schema_version: 1, authority_profile_id: profile:42, run_id: run:42, allowed_actions: [do-anything], provider_scopes: ["*"]}` — free-form actions/scopes are prohibited.  
Valid budget: `{schema_version: 1, budget_id: budget:42, run_id: run:42, consultation: {max_requests: 3, max_participants_per_council: 4, max_waves: 2}, delegation: {max_depth: 2, max_parallel_work: 3}, execution: {}, mutation: {max_provider_writes: 10}, consumed: {consultation_requests: 0, consultation_participants: 0, consultation_waves: 0, delegation_depth: 0, parallel_work: 0, token_or_cost: 0, provider_writes: 0}, remaining: {consultation_requests: 3, consultation_participants: 4, consultation_waves: 2, delegation_depth: 2, parallel_work: 3, token_or_cost: null, provider_writes: 10}}`  
Invalid budget: `{schema_version: 1, budget_id: budget:42, run_id: run:42, consultation: {max_requests: -1}}` — negative and incomplete limits.

## Canonical atomic assignment reporting operations

Checkpoint and terminal reporting are not generic appends or independent assignment/claim updates:

- `assignment.report_checkpoint` atomically appends one checkpoint report, updates `latest_checkpoint_report_id` and the mapped non-terminal assignment status, retains or releases the claim exactly as declared, appends `assignment.checkpoint_reported`, and emits one receipt/idempotency result.
- `assignment.close` atomically appends exactly one terminal handoff, updates the assignment to the exactly matching terminal status, completes or releases the active claim according to the matrix, appends the matching terminal event, and emits one receipt/idempotency result.

Both operations compare the current assignment/attempt/version, active run/generation, generation-write token, claim version/fence, and stable operation idempotency key at one commit point. `assignment.report_checkpoint` is invalid after a terminal handoff. `assignment.close` is invalid when any terminal handoff already exists except that an exact replay returns the stored whole result. No generic `record.append`, `record.put`, claim operation, or event append may emulate either effect.

## Canonical atomic run lifecycle operations

Run generation and closure are not generic record updates. A conforming writer MUST use exactly one of these canonical operations:

- `run.resume_generation` publishes a same-identity generation boundary;
- `run.transition` publishes a legal run status transition that does not close a generation;
- `run.close` closes one generation and publishes its immutable disposition; and
- `run.fork_publish` publishes a changed-objective/provider/scope successor, with either atomic predecessor supersession or an explicitly disjoint parallel intent.

`run.transition` is reserved for future legal non-closing run transitions and current adapter mappings that preserve `active` without changing generation. In canonical v1, `active → active` generation advance MUST use `run.resume_generation`; transitions to `completed`, `suspended`, `blocked`, `failed`, or `cancelled` MUST use `run.close`; and `superseded` MUST use the superseding branch of `run.fork_publish` so the successor link is indivisible. Generic `record.put`, `record.append`, native status update, event append, or disposition append MUST NOT claim any of those effects.

Every lifecycle operation has one linearizable commit point over its entire material effect. At that point the adapter MUST atomically:

1. resolve `(operational_provider_id, idempotency_key)` and canonical request digest;
2. compare the expected run version, status, and generation;
3. validate the referenced complete snapshot, successful reconciliation, snapshot `generation_write_token`, current authority, bindings, assignment versions, claim versions/fences, and operation-specific preconditions;
4. acquire a generation write barrier that excludes new assignment-produced writes and drain or resolve every write already admitted for the affected generation;
5. update all named mutable projections;
6. append all required immutable activation, checkpoint/handoff, event, disposition, and fork-intent evidence;
7. invalidate mutation eligibility for the predecessor generation when the operation resumes, closes, or supersedes it;
8. emit and retain one mutation receipt and one operation-idempotency result for the whole lifecycle effect; and
9. make all results visible together.

The barrier is part of the operation's concurrency control, not a separately visible successful lifecycle mutation. A failed precondition has no effect: no status, generation, binding, assignment, claim, event, disposition, receipt, or idempotency-success record may be partially published. An exact retry returns the stored result. Reuse of the key with different material input returns `idempotency_conflict`.

An adapter MAY implement the commit point with a native multi-record transaction or one durable serialized transaction domain. A serialized implementation MUST persist an operation intent and before-images before provider I/O, hide uncommitted staged records from canonical reads, admit no assignment mutation after the generation barrier, and recover by deterministic rollback before commit or roll-forward after one durable commit marker. It MUST NOT expose a mixed projection. If the adapter cannot supply either implementation, these operations are `capability_unsupported`; composing generic operations is non-conformant.

### Resume-generation effect

`run.resume_generation` compares status and generation `N`, then atomically publishes exactly generation `N + 1`; no other value is legal. Its material request binds:

- the unique resume activation attempt;
- the complete provider snapshot and `consistent`/`reconciled` reconciliation authorizing the boundary;
- the expected run version, status, and generation `N`;
- the new registry binding/snapshot, authority profile, and budget;
- one `AssignmentGenerationDisposition` for every non-terminal assignment visible in generation `N`;
- one `ClaimRetirement` for every active claim in generation `N`; and
- the resulting run projection and one `run.resumed` event.

No prior-generation assignment remains mutation-capable after commit. An adoptable assignment is first published as `stale`; after the winning commit it may receive a new generation-`N + 1` attempt and newly acquired claim. The resume operation itself MUST NOT acquire/take over a successor claim, dispatch an attempt, create delivery work, or perform any assignment-produced side effect.

Concurrent requests that both reconstruct generation `N` race on the same status/generation/version CAS. Exactly one may win. The winner publishes `N + 1`; every loser receives `precondition_failed` with no material effect, reconstructs the winner's generation, and MUST NOT retry the stale request under a new idempotency key. Generation numbers are monotonic, contiguous for successful resumes, never reused, and never advanced by a failed or ambiguous request. An ambiguous result freezes run-level lifecycle and assignment-produced writes until lookup of the original idempotency key proves the committed whole effect or proves no effect.

### Closure effect

`run.close` first quiesces the closing generation. At its commit point:

- no assignment-produced mutation is in flight or ambiguous;
- no active unretired claim exists for that run and generation;
- every claim that was active when the barrier was acquired is named in `ClaimRetirement` and terminalized;
- every non-terminal assignment is named once in `AssignmentGenerationDisposition`; and
- assignment classification, run status, the matching lifecycle event, one immutable closure disposition, generation invalidation, receipt, and idempotency result become visible together.

For `completed` and `cancelled`, every assignment is terminal after commit. For `suspended`, `blocked`, and `failed`, a non-terminal assignment may become `stale`; it cannot remain `claiming`, `active`, `partial`, `waiting`, or `blocked`. Superseding closure follows the same terminal-assignment rule but occurs only inside `run.fork_publish`. Every assignment terminalized by the lifecycle operation receives its one truthful embedded terminal handoff in that same commit; existing terminal assignments already have theirs and are not rewritten. A `stale` assignment can progress only after a later successful resume and new attempt/claim. If quiescence cannot prove the outcome of an admitted mutation or cannot retire a claim under CAS, closure fails or is ambiguous as a whole; it MUST NOT publish status, event, handoff, or disposition separately. Recovery uses the lifecycle operation id and original idempotency key, retains the generation barrier while ambiguity exists, and reconciles from a complete snapshot before either returning the stored result or proving no effect.

### Fork-publication effect

`run.fork_publish` creates a generation-1 successor and records `forked_from_run_id` plus `fork_mode`.

- `superseding` is the default and is REQUIRED whenever predecessor and successor objective scopes or exclusivity domains overlap. The operation applies the full predecessor closure protocol and atomically publishes predecessor `superseded`, `superseded_by_run_id`, its event/disposition/claim retirements/assignment classifications, and the successor generation-1 run plus activation event. Neither run is independently visible in the overlap before this commit.
- `parallel` is valid only when explicitly requested with `ParallelForkIntent`. The operation proves disjoint canonical objective scopes and disjoint exclusivity prefixes at commit, records that intent on the successor, leaves the predecessor unchanged, and publishes the successor with a distinct authority profile and budget. Its assignments, claims, registry binding, receipts, idempotency keys, and mutable projections are new; predecessor records may be cited only as external evidence. Any overlap, unknown scope relation, shared exclusivity key, shared mutation target without external serialization, or missing authority fails with no effect.
- `historical` is valid only when the predecessor is already `cancelled` or `superseded`. It publishes the successor without editing that terminal predecessor and still transfers no mutable state. It is not a way to leave a non-terminal predecessor active.

A cross-provider superseding fork requires one declared durable coordination domain that can enforce the same atomic visibility and idempotency rules across both run projections. Without it, `run.fork_publish` is unsupported; AEDA MUST NOT activate overlapping successor work and later “best effort” supersede the predecessor.

## Provider mutation receipt

Provider operation envelopes and error semantics are defined in `AEDA Provider Adapter Contract.md`.

```yaml
mutation_receipt:
  schema_version: 1
  receipt_id: Ref<MutationReceipt>
  request_id: string
  run_id: Ref<Run>
  assignment_id: Ref<Assignment>?
  operational_provider_id: string
  operation_id: string
  action_id: CanonicalActionId
  scope_id: CanonicalScopeId
  idempotency_key: string
  claim_guard: ClaimGuard?
  target_ref: ProviderRef
  outcome: applied | already_applied
  version_before: string?
  version_after: string
  committed_at: timestamp
  reconciliation_hint:
    lookup_operation_id: string
    target_ref: ProviderRef
    expected_effect_digest: string
```

Invariants: every successful provider mutation returns exactly one receipt; `version_after` is REQUIRED even when the provider represents it with a synthetic adapter token; a receipt is evidence of the named effect only; timeout or transport acceptance is not a receipt. `claim_guard` is REQUIRED for every assignment-produced mutation after claim establishment, including renewal and release, and MUST equal the guard atomically validated at commit. That validation includes exact run id/generation and canonical `RunStatus: active`, so a receipt from a stale generation or closed run is non-conformant even when its claim id/fence once matched. The guard is absent only for reads, run-level/control-plane mutations, `claim.acquire`, and `claim.takeover`.

Valid: `{schema_version: 1, receipt_id: receipt:42/update, request_id: request:42/update, run_id: run:42, assignment_id: assignment:42/api, operational_provider_id: "local-repository:mycursor", operation_id: work.update, action_id: provider.work.update, scope_id: "provider/local-repository:mycursor/project/mycursor/work/AEDA-42", idempotency_key: update-42, claim_guard: {claim_id: claim:42/api/1, run_id: run:42, run_generation: 1, assignment_id: assignment:42/api, fencing_token: "epoch:000042"}, target_ref: {operational_provider_id: "local-repository:mycursor", native_record_id: AEDA-42, native_record_type: issue, native_version_token: "8"}, outcome: applied, version_before: "7", version_after: "8", committed_at: "2026-08-13T09:50:00Z", reconciliation_hint: {lookup_operation_id: work.get, target_ref: {operational_provider_id: "local-repository:mycursor", native_record_id: AEDA-42, native_record_type: issue, native_version_token: "8"}, expected_effect_digest: sha256-abc}}`  
Invalid: `{schema_version: 1, receipt_id: receipt:42/update, provider_id: local, outcome: maybe}` — ambiguous provider identity, invalid outcome, and no attributable mutation details.

## Operation idempotency result and record tombstone

```yaml
operation_idempotency_result:
  schema_version: 1
  idempotency_result_id: Ref<OperationIdempotencyResult>
  run_id: Ref<Run>
  assignment_id: Ref<Assignment>?
  operational_provider_id: string
  operation_id: string
  idempotency_key: string
  canonical_request_digest: string
  outcome: applied | already_applied | definitive_failure | ambiguous
  result_digest: string
  mutation_receipt_id: Ref<MutationReceipt>?
  error_code: string?
  reconciliation_id: Ref<Reconciliation>?
  supersedes_idempotency_result_id: Ref<OperationIdempotencyResult>?
  target_ref: ProviderRef?
  native_version_token: string
  recorded_at: timestamp

record_tombstone:
  schema_version: 1
  tombstone_id: Ref<RecordTombstone>
  run_id: Ref<Run>
  record_kind: CanonicalRecordKind
  record_id: string
  operational_provider_id: string
  native_record_id: string
  native_record_type: string
  native_version_token: string
  reason: deleted | merged | provider_retention | corrected
  superseded_by_record_id: string?
  deleted_by: ActorRef?
  deleted_at: timestamp
```

Idempotency-result invariants: the provider/adapter durably binds `(operational_provider_id, idempotency_key)` to exactly one operation id and canonical request digest. `applied`/`already_applied` require `mutation_receipt_id` and no `error_code`; `definitive_failure` requires `error_code` and no receipt; `ambiguous` requires `error_code: ambiguous_outcome`, no receipt, and remains non-replayable until a later reconciliation proves an effect or no effect. A later resolved observation never edits the ambiguous predecessor: it appends a successor with the same operation/key/request digest, names `supersedes_idempotency_result_id`, and links the resolving `reconciliation_id`. No other multi-record chain is valid, and exactly one latest result controls replay. The adapter emits and persists these records as part of operation-idempotency handling; callers MUST NOT fabricate or independently append them.

Tombstone invariants: a tombstone preserves the last native identity/version for a canonical record no longer returned as live; `superseded_by_record_id` is REQUIRED for `merged` and OPTIONAL otherwise. Tombstones never erase immutable canonical history. A provider retention deletion that prevents complete reconstruction makes the affected domain incomplete regardless of the tombstone.

Valid idempotency result: `{schema_version: 1, idempotency_result_id: idempotency-result:42/update, run_id: run:42, assignment_id: assignment:42/api, operational_provider_id: "local-repository:mycursor", operation_id: work.update, idempotency_key: update-42, canonical_request_digest: sha256-request, outcome: applied, result_digest: sha256-result, mutation_receipt_id: receipt:42/update, target_ref: {operational_provider_id: "local-repository:mycursor", native_record_id: AEDA-42, native_record_type: issue, native_version_token: "8"}, native_version_token: "idempotency-rev:1", recorded_at: "2026-08-13T09:50:00Z"}`
Invalid idempotency result: `{schema_version: 1, idempotency_result_id: idempotency-result:42/update, run_id: run:42, operation_id: work.update, idempotency_key: update-42, outcome: applied}` — missing provider, digests, version, time, and required receipt.
