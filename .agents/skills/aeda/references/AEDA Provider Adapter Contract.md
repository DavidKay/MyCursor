# AEDA Provider Adapter Contract

Version: 1.0  
Status: Canonical v1

## Purpose

The active provider stores AEDA operational state. A provider may be Linear, Azure DevOps, explicitly configured local repository documents, or another work system. AJA `/docs/memory/` is durable implementation context and is not live AEDA operational state.

AEDA core uses normalized concepts. Provider-specific fields, APIs, mention semantics, and hierarchy rules belong in adapters.

All records and operation envelopes in this reference conform to `AEDA Core Record Schemas.md`. `operational_provider_id` identifies the configured operational state source. It is never a capability-registry identity; registry entries use `capability_provider_id`.

`AEDA Ownership and Mutation Boundaries.md` is canonical for semantic ownership and actor roles. The adapter is the persister and translator for AEDA-initiated active-provider operations; persistence does not make it the decision owner, evidence acceptor, lifecycle authority, or policy engine.

## Adapter boundary

An adapter MUST:

- translate canonical normalized intent to and from provider-native representations;
- construct every provider-specific mutation payload inside the adapter from validated normalized intent, adapter-owned mappings, and adapter-resolved provider context;
- enforce its current manifest, authenticated permissions, action/scope authority, compare-and-set, idempotency, claim guards, and declared reconstruction guarantees;
- preserve redacted native observations and direct/manual external edits;
- return receipts, normalized errors, or explicit ambiguity truthfully; and
- expose enough provenance and version evidence for AEDA reconciliation.

An adapter MUST NOT:

- choose delivery, prioritization, consultation, decision, approval, evidence-sufficiency, or closure policy;
- grant or broaden authority because the provider supports an operation;
- accept a participant's self-review as independent verification;
- accept caller-supplied provider-specific mutation fields or expose an adapter-private mutation payload as part of the public request contract;
- coerce provider-native status into an illegal canonical transition;
- interpret persistence success as semantic acceptance; or
- silently merge away a direct/manual provider edit.

## Provider capabilities

An adapter declares:

```yaml
provider_manifest:
  schema_version: 1
  operational_provider_id: string
  adapter_kind: string
  adapter_version: semver
  capabilities:
    read_work: boolean
    write_work: boolean
    relationships: boolean
    comments_or_events: boolean
    mentions: boolean
    search: boolean
    leases_or_claims: boolean
    attachments: boolean
    structured_fields: boolean
  supported_action_ids: CanonicalActionId[]
  supported_scope_patterns: CanonicalScopeId[]
  limits:
    max_page_size: positive integer
    max_batch_size: positive integer
  consistency: strong | read_after_write | eventual
  idempotency_support: native | marker | reconciliation_only
  concurrency_support: native_token | synthetic_token | none
  reconstruction:
    snapshot_consistency: stable_token | strong_read | best_effort
    watermark_support: monotonic | opaque | none
    incremental_completeness: complete | best_effort | none
  claim_safety:
    mode: native_atomic | adapter_serialized | advisory | none
    guarded_mutations: boolean
    atomic_expiry_takeover: boolean
    fencing_tokens: native | adapter_epoch | none
    authoritative_clock: provider | adapter | none
    max_clock_uncertainty_seconds: integer
    renewal_safety_window_seconds: positive integer
    serialization_scope: string?
  lifecycle_safety:
    mode: native_atomic | adapter_serialized | none
    generation_write_barrier: boolean
    crash_recovery: native_transaction | durable_commit_marker | none
    serialization_scope: string?
```

`capabilities` are operational adapter features and MUST NOT be registered as AEDA capability-registry capabilities. An adapter must not claim features, actions, or scopes that are unavailable in the current authenticated context. `write_work`, `relationships`, `comments_or_events`, `attachments`, and `structured_fields` describe provider transport support only; they do not authorize assignment-produced autonomous writes. Such writes are supported only when the same manifest declares `claim_safety.mode: native_atomic` or a conforming `adapter_serialized` mode and the operation is atomically guarded.

`claim_safety.mode` is a safety declaration, not a feature-equivalence label:

- `native_atomic`: the provider performs linearizable claim compare-and-set and atomically validates claim guards on assignment-produced mutations.
- `adapter_serialized`: one durable adapter coordination domain serializes claim operations and writes, maintains monotonic adapter epochs, and excludes takeover while a guarded mutation is in flight. `serialization_scope` is REQUIRED; all AEDA writers for the scope MUST use it and no external writer may bypass it.
- `advisory`: provider-visible markers can expose likely ownership, but the adapter cannot atomically exclude or fence writers.
- `none`: no claim representation is available.

`guarded_mutations: true` is valid only for `native_atomic` or `adapter_serialized`; `atomic_expiry_takeover` and ordered fencing tokens are REQUIRED in those modes. `authoritative_clock: none` is valid only for `advisory` or `none`. `leases_or_claims` is true for any mode except `none`. `native_atomic` requires native operation idempotency; `adapter_serialized` requires native idempotency or a marker committed in the same durable coordination transaction. `reconciliation_only` idempotency cannot support either safe mode. A synthetic version token alone does not establish safe claim support. In `advisory` or `none`, the adapter MUST reject every assignment-produced mutation as `capability_unsupported`, even when AEDA currently observes one process or an operator asserts single-writer ownership.

`lifecycle_safety.mode` declares whether the adapter can implement the canonical multi-record run operations. `native_atomic` requires one provider transaction. `adapter_serialized` requires one durable coordination domain, invisible staging, a generation write barrier covering every assignment writer, and deterministic recovery around one durable commit marker; `serialization_scope` is REQUIRED. Either safe mode requires `generation_write_barrier: true` and matching crash recovery. `none` requires `generation_write_barrier: false`, `crash_recovery: none`, and no serialization scope. An adapter declaring `none` may reconstruct/status-report runs but MUST reject resume, closure, and fork publication as `capability_unsupported`.

`reconstruction` declares restart guarantees:

- `stable_token` means all paged reads for one reconstruction can bind one opaque snapshot token.
- `strong_read` means a full read has one provider-consistent cut even without a reusable token.
- `best_effort` cannot by itself authorize resume, closure, takeover, or replay.
- `monotonic` watermarks are ordered only through the adapter's comparator; `opaque` watermarks can be resumed from but are not client-comparable; `none` requires full reconstruction.
- `incremental_completeness: complete` means every relevant change after the supplied watermark is returned. Any weaker value requires full reconstruction before lifecycle progression.

Valid: `{schema_version: 1, operational_provider_id: "local-repository:mycursor", adapter_kind: local-repository, adapter_version: 1.0.0, capabilities: {read_work: true, write_work: false, relationships: false, comments_or_events: true, mentions: false, search: true, leases_or_claims: false, attachments: false, structured_fields: false}, supported_action_ids: [provider.state.snapshot, provider.work.read, provider.work.search, provider.event.read], supported_scope_patterns: ["provider/local-repository:mycursor/project/mycursor/*"], limits: {max_page_size: 100, max_batch_size: 1}, consistency: strong, idempotency_support: reconciliation_only, concurrency_support: synthetic_token, reconstruction: {snapshot_consistency: strong_read, watermark_support: none, incremental_completeness: none}, claim_safety: {mode: none, guarded_mutations: false, atomic_expiry_takeover: false, fencing_tokens: none, authoritative_clock: none, max_clock_uncertainty_seconds: 0, renewal_safety_window_seconds: 30, serialization_scope: null}, lifecycle_safety: {mode: none, generation_write_barrier: false, crash_recovery: none, serialization_scope: null}}`  
Invalid: `{schema_version: 1, capability_provider_id: tool.local, adapter_version: latest, capabilities: {write_work: true}, supported_action_ids: []}` — wrong identity namespace, invalid version, incomplete feature declaration, and write claim without supported actions or limits.

## Canonical operations

Adapters implement the subset their manifest declares:

- `activation.identify`
- `state.snapshot`
- `work.get`
- `work.search`
- `event.list`
- `record.get`
- `record.list`
- `work.create`
- `work.update`
- `relationship.create`
- `record.put`
- `record.append`
- `marker.get`
- `marker.put`
- `claim.get`
- `claim.list`
- `claim.acquire`
- `claim.renew`
- `claim.expire`
- `claim.revoke`
- `claim.takeover`
- `assignment.report_checkpoint`
- `assignment.close`
- `run.resume_generation`
- `run.transition`
- `run.close`
- `run.fork_publish`
- `artifact.attach`
- `lifecycle.map`

Read-only adapters remain valid but must prevent AEDA from claiming writes occurred.

## Operation input and output contracts

`input.normalized` and successful `data.normalized` MUST use these operation-specific shapes. Fields followed by `?` are optional; every other field is required.

- `activation.identify`
  - input: `{trigger_ref: string, request_text: string}`
  - output: `{activation: activation_attempt}`
- `state.snapshot`
  - input: `{run_id: Ref<Run>, since_watermark: string?, include_terminal_history: boolean, required_record_kinds: CanonicalRecordKind[]?}`
  - output: `{snapshot: provider_snapshot, completeness_manifest: snapshot_completeness_manifest, records: {run: run, activation_attempts: activation_attempt[], work: work[], work_relationships: work_relationship[], assignments: assignment[], assignment_attempts: assignment_attempt[], invocation_usage: invocation_usage[], run_execution_economics: run_execution_economics[], checkpoint_reports: checkpoint_report[], handoffs: handoff[], consultations: consultation[], consultation_responses: consultation_response[], decisions: decision[], human_gates: human_gate[], human_gate_resolutions: human_gate_resolution[], evidence: evidence[], artifacts: artifact[], authority_profiles: authority_profile[], budgets: budget[], registry_bindings: registry_binding[], registry_snapshots: registry_snapshot[], capability_manifests: capability_manifest[], capability_requests: capability_request[], capability_resolutions: capability_resolution[], capability_health: capability_health[], registry_tombstones: registry_tombstone[], events: event[], mutation_receipts: mutation_receipt[], operation_idempotency_results: operation_idempotency_result[], claims: claim[], provider_snapshots: provider_snapshot[], snapshot_completeness_manifests: snapshot_completeness_manifest[], reconciliations: reconciliation[], dispositions: disposition[], record_tombstones: record_tombstone[]}, native_versions: NativeVersionEvidence[]}`; pagination applies to the whole manifest-bound snapshot
- `work.get`
  - target: required
  - input: `{}`
  - output: `{work: work, relationships: [{type: relationship_type, work_id: Ref<Work>}]}` 
- `work.search`
  - input: `{query: string?, work_types: work_type[], statuses: work_status[], run_id: Ref<Run>?}`
  - output: `{work: work[]}`; pagination applies
- `event.list`
  - input: `{work_id: Ref<Work>?, event_types: event_type[], occurred_after: timestamp?}`
  - output: `{events: event[]}`; pagination applies
- `record.get`
  - input: `{record_kind: CanonicalRecordKind, record_id: string, include_tombstone: boolean}`
  - output: `{found: boolean, record_kind: CanonicalRecordKind, record: JsonObject?, native_version: NativeVersionEvidence?, tombstone: record_tombstone?}`
- `record.list`
  - input: `{record_kind: CanonicalRecordKind, run_id: Ref<Run>, work_id: Ref<Work>?, assignment_id: Ref<Assignment>?, run_generation: integer?, occurred_after: timestamp?, include_terminal_history: boolean, include_tombstones: boolean}`
  - output: `{record_kind: CanonicalRecordKind, records: [{record: JsonObject, native_version: NativeVersionEvidence}], tombstones: record_tombstone[]}`; pagination applies
- `work.create`
  - input: `{work_id: Ref<Work>, run_id: Ref<Run>, type: work_type, title: string, objective: string, status: work_status, owner: ActorRef?, required_capabilities: CapabilityId[], dependency_work_ids: Ref<Work>[], blocker_refs: string[], acceptance: string[], evidence_refs: Ref<Evidence>[], artifact_refs: Ref<Artifact>[], authority_profile_id: Ref<AuthorityProfile>?, parent_work_id: Ref<Work>?}`
  - output: `{work: work, provider_ref: ProviderRef}` plus mutation receipt
- `work.update`
  - target and expected version token: required
  - input: `{changes: JsonObject, expected_normalized_state_digest: string?}`
  - output: `{work: work, provider_ref: ProviderRef}` plus mutation receipt
- `relationship.create`
  - input: `{from: ProviderRef, to: ProviderRef, type: relationship_type}`
  - output: `{relationship: work_relationship, relationship_ref: string}` plus mutation receipt
- `record.put`
  - target and expected version token: required
  - input: `{record_kind: run | assignment | consultation | budget, record: JsonObject, expected_normalized_state_digest: string?}`
  - output: `{record_kind: run | assignment | consultation | budget, record: JsonObject, provider_ref: ProviderRef}` plus mutation receipt
- `record.append`
  - target: required
  - input: `{record_kind: activation_attempt | run | work_relationship | assignment | assignment_attempt | invocation_usage | run_execution_economics | event | evidence | artifact | consultation | consultation_response | decision | human_gate | human_gate_resolution | authority_profile | budget | registry_binding | registry_snapshot | capability_manifest | capability_request | capability_resolution | capability_health | registry_tombstone | provider_snapshot | snapshot_completeness_manifest | reconciliation | disposition, record: JsonObject}`
  - output: `{record_ref: string}` plus mutation receipt
- `marker.get`
  - input: `{marker_kind: run | assignment | idempotency | reconciliation, marker_key: string}`
  - output: `{found: boolean, marker_value: JsonObject?, version_token: string?}`
- `marker.put`
  - input: `{marker_kind: run | assignment | idempotency | reconciliation, marker_key: string, marker_value: JsonObject}`
  - output: `{marker_ref: string}` plus mutation receipt
- `claim.get`
  - target: required
  - input: `{}`
  - output: `{claim: claim, authoritative_time: timestamp}`
- `claim.list`
  - input: `{exclusivity_key: string, statuses: (active | released | completed | expired | revoked | superseded)[]}`
  - output: `{claims: claim[], authoritative_time: timestamp}`; pagination applies and results include terminal claims needed to establish fence order
- `claim.acquire`
  - input: `{claim_proposal: {claim_id: Ref<Claim>, run_id: Ref<Run>, run_generation: integer, work_id: Ref<Work>, assignment_id: Ref<Assignment>, exclusivity_key: string, capability_id: CapabilityId, capability_provider_id: string, claimant: ActorRef, idempotency_key: string}, lease_duration_seconds: positive integer, expected: {exclusivity_key: string, no_active_claim: true, run_status: active, run_generation: integer}}`
  - output: `{claim: claim, provider_ref: ProviderRef, authoritative_time: timestamp}` plus mutation receipt
- `claim.renew`
  - target: required
  - input: `{claim_id: Ref<Claim>, assignment_id: Ref<Assignment>, claimant: ActorRef, fencing_token: string, expected_claim_version_token: string, lease_duration_seconds: positive integer}`
  - output: `{claim: claim, provider_ref: ProviderRef, authoritative_time: timestamp}` plus mutation receipt
- `claim.expire`
  - target: required
  - input: `{claim_id: Ref<Claim>, expected_claim_version_token: string, expected_expires_at: timestamp}`
  - output: `{claim: claim, provider_ref: ProviderRef, authoritative_time: timestamp}` plus mutation receipt
- `claim.revoke`
  - target: required
  - input: `{claim_id: Ref<Claim>, expected_claim_version_token: string, reason: string}`
  - output: `{claim: claim, provider_ref: ProviderRef, authoritative_time: timestamp}` plus mutation receipt
- `claim.takeover`
  - input: `{predecessor_claim_id: Ref<Claim>, expected_predecessor_version_token: string, successor_claim_proposal: {claim_id: Ref<Claim>, run_id: Ref<Run>, run_generation: integer, work_id: Ref<Work>, assignment_id: Ref<Assignment>, exclusivity_key: string, capability_id: CapabilityId, capability_provider_id: string, claimant: ActorRef, idempotency_key: string}, expected: {run_status: active, run_generation: integer}, lease_duration_seconds: positive integer}`
  - output: `{predecessor_claim: claim, successor_claim: claim, provider_ref: ProviderRef, authoritative_time: timestamp}` plus mutation receipt
- `assignment.report_checkpoint`
  - target: current assignment; expected assignment version token: required
  - input: `{checkpoint_report: checkpoint_report, expected: {assignment_status: proposed | claiming | active | partial | waiting | blocked, assignment_attempt_id: Ref<AssignmentAttempt>, latest_checkpoint_number: integer?, run_status: active, run_generation: integer, generation_write_token: string, claim_id: Ref<Claim>, claim_version_token: string, fencing_token: string}, checkpoint_event: event}`
  - output: `{assignment: assignment, checkpoint_report: checkpoint_report, claim: claim, checkpoint_event: event}` plus one atomic mutation receipt
- `assignment.close`
  - target: current assignment; expected assignment version token: required
  - input: `{terminal_handoff: handoff, expected: {assignment_status: proposed | claiming | active | partial | waiting | blocked | stale, assignment_attempt_id: Ref<AssignmentAttempt>, terminal_handoff_absent: true, run_status: active, run_generation: integer, generation_write_token: string, claim_id: Ref<Claim>?, claim_version_token: string?, fencing_token: string?}, terminal_event: event}`
  - output: `{assignment: assignment, terminal_handoff: handoff, claim: claim?, terminal_event: event}` plus one atomic mutation receipt
- `run.resume_generation`
  - target and expected run version token: required
  - input: `{activation_attempt: activation_attempt, expected: {run_status: RunStatus, run_generation: integer, generation_write_token: string, provider_snapshot_id: Ref<ProviderSnapshot>, reconciliation_id: Ref<Reconciliation>, observed_state_digest: string}, resulting_generation: integer, registry_binding: registry_binding, authority_profile: authority_profile, budget: budget, assignment_dispositions: AssignmentGenerationDisposition[], claim_retirements: ClaimRetirement[], resumed_event: event}`
  - output: `{run: run, assignments: assignment[], retired_claims: claim[], activation_attempt: activation_attempt, resumed_event: event, generation_invalidated: integer}` plus one lifecycle mutation receipt
- `run.transition`
  - target and expected run version token: required
  - input: `{expected: {run_status: RunStatus, run_generation: integer, generation_write_token: string, provider_snapshot_id: Ref<ProviderSnapshot>, reconciliation_id: Ref<Reconciliation>, observed_state_digest: string}, resulting_status: RunStatus, transition_event: event}`
  - output: `{run: run, transition_event: event}` plus one lifecycle mutation receipt
- `run.close`
  - target and expected run version token: required
  - input: `{expected: {run_status: active, run_generation: integer, generation_write_token: string, provider_snapshot_id: Ref<ProviderSnapshot>, reconciliation_id: Ref<Reconciliation>, observed_state_digest: string}, resulting_status: completed | suspended | blocked | failed | cancelled, assignment_dispositions: AssignmentGenerationDisposition[], claim_retirements: ClaimRetirement[], closure_disposition: disposition, closure_event: event}`
  - output: `{run: run, assignments: assignment[], retired_claims: claim[], closure_disposition: disposition, closure_event: event, generation_invalidated: integer}` plus one lifecycle mutation receipt
- `run.fork_publish`
  - predecessor target and expected predecessor version token: required
  - input: `{expected_predecessor: {run_status: RunStatus, run_generation: integer, generation_write_token: string, provider_snapshot_id: Ref<ProviderSnapshot>, reconciliation_id: Ref<Reconciliation>, observed_state_digest: string}, fork_mode: superseding | parallel | historical, successor_run: run, successor_activation_attempt: activation_attempt, successor_registry_binding: registry_binding, successor_authority_profile: authority_profile, successor_budget: budget, successor_activation_event: event, fork_event: event, parallel_fork_intent: ParallelForkIntent?, predecessor_assignment_dispositions: AssignmentGenerationDisposition[], predecessor_claim_retirements: ClaimRetirement[], predecessor_disposition: disposition?, predecessor_superseded_event: event?}`
  - output: `{predecessor_run: run, successor_run: run, predecessor_assignments: assignment[], retired_predecessor_claims: claim[], predecessor_disposition: disposition?, predecessor_superseded_event: event?, successor_activation_event: event, fork_event: event}` plus one lifecycle mutation receipt
- `artifact.attach`
  - target: required
  - input: `{artifact: artifact}`
  - output: `{artifact: artifact, provider_ref: ProviderRef}` plus mutation receipt
- `lifecycle.map`
  - input: `{domain: run | work | assignment | consultation, native_record_type: string, native_status: string, mapping_version: string}`
  - output: `{domain: run | work | assignment | consultation, normalized_status: RunStatus | WorkStatus | AssignmentStatus | ConsultationStatus, native_status: string, mapping_version: string, native_terminal: boolean, mapping_evidence: string}`

`work_type`, `CanonicalRecordKind`, each domain-specific lifecycle enum, `event_type`, `relationship_type`, and the named record schemas are the enums/contracts in `AEDA Core Record Schemas.md` and `AEDA Work State and Event Model.md`. For `record.get`, `record.list`, `record.put`, and `record.append`, `record` MUST validate against the schema selected by `record_kind`; a generic JSON object does not weaken the selected type. A record id from another kind, a mismatched run, or an unsupported schema version fails as `invalid_request`. `checkpoint_report` and `handoff` remain readable record kinds but are writable only through the atomic assignment reporting operations or as embedded lifecycle effects. `lifecycle.map.normalized_status` MUST be validated against its named domain; adapters MUST NOT collapse all domains into one generic vocabulary. Mapping output describes native meaning but does not authorize a canonical transition. `changes` is an explicit normalized-field patch; unknown fields fail as `invalid_request`, and adapters MUST preserve unrelated native fields. Claim operations implement the exact state-machine preconditions and results in the core schemas. The adapter MUST reject an operation whose requested lease duration is outside its documented bounds.
For acquire and takeover, the proposal's `idempotency_key` MUST equal the request-envelope idempotency key. For renew, expiry, and revoke, the envelope key identifies that logical transition and is distinct from the claim's original acquisition key. Embedded claim release/completion is covered by the enclosing assignment/lifecycle operation key.

`assignment.report_checkpoint` and `assignment.close` implement the complete report/status/claim matrix. The adapter canonicalizes the report, expected assignment/attempt/version, run generation/write token, claim guard/version, event, and material referenced ids before resolving idempotency. At one commit point it validates the current active run and attempt, advances the generation-write token, appends the immutable report/event, updates the assignment projection, applies the declared claim result, and retains one receipt/idempotency result. `assignment.close` additionally proves that no terminal handoff exists and binds its disposition exactly to the resulting terminal status. Exact replay returns the same whole result; a second handoff id or changed report digest fails as `idempotency_conflict` or `precondition_failed` with no effect.

For `assignment.close`, `completed` and participant-authored `failed` require the complete active claim tuple. `cancelled` and `superseded` may omit it only when AEDA is the authorized control-plane author and reconstruction proves that no active assignment claim exists; if one exists, it MUST be included and released in the same commit. A terminal claim disposition is an internal subeffect of `assignment.close` or a canonical run lifecycle operation, never a standalone provider operation.

The four `run.*` operations implement the atomic lifecycle invariants in the core schemas. The adapter canonicalizes the complete material request—including every embedded record, expected version/status/generation, assignment disposition, claim retirement, binding, scope, and fork mode—before resolving idempotency. It MUST reject omitted or duplicate non-terminal assignments, omitted active claims, generation gaps, a disposition/event that does not exactly match the resulting status, or an event/record id already bound to different content.

Their single mutation receipt targets the provider's canonical run-coordination record (the predecessor for a fork). `version_before`/`version_after` are opaque aggregate transaction versions covering every normalized output, and `reconciliation_hint.expected_effect_digest` covers the ordered complete lifecycle result. Per-record native versions remain in reconstruction evidence; they do not turn the one lifecycle effect into independently retryable writes.

For `run.resume_generation`, `resulting_generation` MUST equal `expected.run_generation + 1`. The adapter serializes on `run_id`; it must not allocate a generation before commit. Concurrent callers reconstructed from the same generation race one status/generation/version CAS: one succeeds, all losers receive `precondition_failed` and no lifecycle, claim, assignment, current-activation binding, event, receipt, or dispatch effect. Their independently retained immutable activation attempts remain failed-attempt evidence. The adapter must not admit successor-generation assignment writes until the winning lifecycle receipt is durable and visible.

For `run.close`, the adapter closes the generation write barrier before validating quiescence. Every assignment-produced mutation either committed before that barrier and is included in the closure snapshot/receipt set, or is rejected before effect; an in-flight ambiguous mutation keeps closure ambiguous and the barrier frozen. The operation retires every active claim and classifies every non-terminal assignment in the same commit as run status, closure event, disposition, generation invalidation, receipt, and idempotency result. A closure result is invalid if any active claim survives or any assignment remains mutation-capable.

For `run.fork_publish`, absent explicit `fork_mode: parallel` or `historical` means superseding. Superseding uses the complete `run.close` preconditions/effect for a non-identity-terminal predecessor and publishes the successor generation-1 control records in the same commit. Parallel requires a conformant `ParallelForkIntent`, distinct authority and budget ids, adapter-proven disjoint canonical scopes and exclusivity prefixes, and no imported predecessor assignments/claims/receipts/idempotency bindings. Uncertain or overlapping scope fails closed. Historical requires an already `cancelled` or `superseded` predecessor and does not mutate it. A cross-provider superseding fork is supported only when the manifest names one durable coordination domain able to enforce atomic visibility and recovery across both provider projections.

`record.append` creates immutable records or the initial version of a mutable projection. `record.put` replaces only the current normalized projection for the listed mutable domains under compare-and-set; it never edits historical events, attempts, checkpoint reports, handoffs, gates/resolutions, decisions, evidence, artifacts, registry snapshots/bindings, receipts, idempotency results, reconciliations, dispositions, or tombstones. Both generic operations MUST reject checkpoint-report or terminal-handoff publication, terminal assignment status/refs, and claim changes reserved to `assignment.report_checkpoint` or `assignment.close`. They also MUST reject any run status, generation, activation binding, supersession link, or generation-bound registry/authority/budget change reserved to a canonical `run.*` operation. Assignment reporting events are emitted only inside their canonical assignment operation; lifecycle events and closure dispositions are emitted only inside their canonical lifecycle operation. `work.create`/`work.update`, ordinary claim operations, and `relationship.create` remain the canonical specialized write paths for their independent domains.

The adapter itself emits and durably retains `mutation_receipt` and `operation_idempotency_result` records as part of every mutation result. Those records are readable through `record.get`, `record.list`, and `state.snapshot` but MUST NOT be caller-authored with `record.append`. Generic markers are optional indexing aids only and MUST NOT substitute for any canonical record, tombstone, native version, registry binding, or idempotency result.

### Canonical reconstruction read/write coverage

| Record domain | Canonical reads | Canonical write path |
|---|---|---|
| activation attempt | `state.snapshot`, `record.get/list` | `activation.identify` result, then guarded/control-plane `record.append` retention |
| run | `state.snapshot`, `record.get/list` | initial independent run via `record.append`; resume/status/closure/fork effects only through canonical `run.resume_generation`, `run.transition`, `run.close`, or `run.fork_publish` |
| work | `state.snapshot`, `work.get/search`, `record.get/list` | `work.create` and CAS `work.update` |
| work relationship | `state.snapshot`, `work.get`, `record.get/list` | `relationship.create`; deletion is a retained `record_tombstone` |
| assignment | `state.snapshot`, `record.get/list` | initial `record.append`; ordinary current projection via CAS `record.put`; generation-bound stale/terminal classification only inside the corresponding atomic `run.*` operation |
| assignment attempt | `state.snapshot`, `record.get/list` | immutable `record.append` before dispatch/reissue |
| invocation usage | `state.snapshot`, `record.get/list` | immutable typed `record.append` after terminal observation; exact replay resolves by stable record id/idempotency key |
| run execution economics | `state.snapshot`, `record.get/list` | immutable typed `record.append` only on a mutation-capable orchestration/closure path after its referenced complete snapshot; read-only status computes but does not append |
| checkpoint report | `state.snapshot`, `record.get/list` | only atomic `assignment.report_checkpoint` or an embedded atomic lifecycle effect |
| terminal handoff | `state.snapshot`, `record.get/list` | only atomic `assignment.close` or an embedded atomic lifecycle effect |
| consultation | `state.snapshot`, `record.get/list` | initial `record.append`; current projection via CAS `record.put` |
| consultation response, decision, evidence, artifact | `state.snapshot`, `record.get/list` | typed `record.append`; `artifact.attach` remains valid for provider attachment |
| human gate and approval resolution | `state.snapshot`, `record.get/list` | separate immutable typed `record.append` operations; resolution never rewrites the gate |
| authority profile | `state.snapshot`, `record.get/list` | immutable `record.append`; replacement uses a new id at a generation boundary |
| budget | `state.snapshot`, `record.get/list` | initial `record.append`; consumption projection via CAS `record.put`; replacement uses a new id |
| registry binding and retained snapshot data/ref | `state.snapshot`, `record.get/list` | registry owner publishes through `CapabilityRegistryPort`; operational provider retains the immutable binding/snapshot copy or retrievable locator through typed `record.append` |
| capability request/resolution and retained registry records | `state.snapshot`, `record.get/list` | registry-owned publication followed by typed operational-provider retention through `record.append` |
| event | `state.snapshot`, `event.list`, `record.get/list` | immutable `record.append`, except assignment-reporting and lifecycle events reserved to their atomic operations |
| claim | `state.snapshot`, `claim.get/list`, `record.get/list` | only canonical claim state-machine operations |
| provider snapshot and completeness manifest | `state.snapshot`, `record.get/list` | adapter emits both from `state.snapshot`; typed `record.append` retains the exact emitted immutable records before they are used by reconciliation |
| reconciliation and closure disposition | `state.snapshot`, `record.get/list` | reconciliation uses immutable `record.append`; closure disposition is emitted only inside `run.close` or superseding `run.fork_publish` |
| mutation receipt and operation-idempotency result | `state.snapshot`, `record.get/list` | adapter-emitted and atomically retained by the corresponding mutation/idempotency path; never caller-authored |
| record tombstone | `state.snapshot`, `record.get/list` | adapter-emitted when a provider deletion/merge is observed; never used to erase immutable history |

An adapter that cannot provide both the read and write path required by a record domain MUST omit the corresponding action from its manifest and reject dependent mutations. A read-only adapter may reconstruct records and support a report-local economics summary but cannot claim a ledger or aggregate was persisted. A write-capable AEDA run MUST NOT rely on a domain that the active provider cannot retain and reconstruct.

## Canonical operation envelopes

Every adapter call accepts one caller-facing request envelope and returns one result envelope. The request contains canonical normalized intent only. Provider-specific request construction is adapter-private: AEDA and managed participants MUST NOT supply native mutation fields, provider SDK arguments, wire payloads, or mapping overrides. Adapter-observed native response data may appear only in redacted `data.native` evidence; it is not caller-controlled mutation input and does not transfer semantic ownership from the record-domain owner named in `AEDA Ownership and Mutation Boundaries.md`.

```yaml
provider_operation_request:
  schema_version: 1
  request_id: request:<opaque>
  operation_id: one of the canonical operation ids
  run_id: run:<opaque>
  assignment_id: assignment:<opaque> | null
  operational_provider_id: <adapter-kind>:<instance-key>
  actor:
    kind: human | agent | tool | system
    id: string
  target_ref: {record_kind: CanonicalRecordKind, record_id: string} | null
  input:
    normalized: JsonObject
  page:
    cursor: string | null
    page_size: integer | null
    snapshot_token: string | null
  concurrency:
    expected_version_token: string | null
    expected_claim_version_token: string | null
    expected_run_status: RunStatus | null
    expected_run_generation: integer | null
    claim_guard: ClaimGuard | null
  authority:
    action_id: canonical action id
    scope_id: canonical scope id
  idempotency_key: string | null
  requested_at: RFC3339 timestamp
  deadline: RFC3339 timestamp | null
```

Requirements:

- Every AEDA-initiated active-provider mutation MUST use this envelope. A managed participant may submit it only when the current execution envelope delegates the exact action and scope.
- `input` MUST contain only `normalized`. A caller-supplied `input.native`, provider-specific sibling field, SDK option, wire payload, or mapping override is an `invalid_request` with no effect; the adapter MUST NOT ignore or pass through it.
- `assignment_id` is REQUIRED for assignment-produced operations and OPTIONAL for activation, reconstruction, and run-level reconciliation.
- `target_ref` is a canonical record identity, REQUIRED for target-specific operations and OPTIONAL for create/search/list operations. The adapter resolves it to a provider-native target inside `adapter_translation_context`; callers MUST NOT select native record types or provider SDK targets.
- `authority` is REQUIRED for every operation. Read requests use the corresponding read action.
- `idempotency_key` is REQUIRED for mutations and MUST be stable across retries; it is OPTIONAL for reads.
- `concurrency.expected_version_token` is REQUIRED for `work.update` and non-claim mutations of an existing provider record. An adapter with `concurrency_support: none` MUST reject operations requiring compare-and-set as `capability_unsupported`; it MUST NOT silently perform an unconditional overwrite.
- `concurrency.claim_guard`, `expected_run_status: active`, and `expected_run_generation` are REQUIRED for every assignment-produced mutation after claim establishment, including `claim.renew` and both assignment reporting operations when an active claim exists. The expected generation MUST equal `claim_guard.run_generation`. These fields are null for reads and initial independent-run creation; lifecycle operations carry their run CAS in normalized input, while `claim.acquire` and `claim.takeover` carry the same active-generation expectation in their normalized input. The adapter MUST validate in the same atomic commit as the intended effect: the canonical run exists and is `active` at the exact expected generation, the claim is active and unexpired, and run id, generation, claim id, assignment id, and fencing token all match. Validation followed by an unguarded write is non-conformant.
- `concurrency.expected_claim_version_token` is REQUIRED for renew, expiry, revoke, and any assignment reporting operation that changes a claim, and MUST match the corresponding normalized input. Takeover carries the predecessor token in its normalized input because it atomically affects two claim records.
- Unknown operation ids or fields needed to interpret a mutation fail as `invalid_request`.
- The adapter validates transport and enforcement preconditions only. It MUST reject structurally or operationally invalid requests, but it MUST NOT repair an ownership, authority, evidence, independence, or lifecycle-policy defect by changing normalized intent.
- Before any assignment-produced mutation, the adapter MUST also reject `claim_safety.mode: advisory` or `none` as `capability_unsupported`; observing one caller or one process is not an enforcement precondition.
- `record.get`, `record.list`, and `state.snapshot` use `provider.record.read` or `provider.state.snapshot` authority as applicable. `record.put` uses `provider.record.put`; `record.append` retains `provider.record.append`. Specialized operations retain their existing action ids.

Compact valid request:

```yaml
{schema_version: 1, request_id: request:42/update, operation_id: work.update, run_id: run:42, assignment_id: assignment:42/api, operational_provider_id: "local-repository:mycursor", actor: {kind: agent, id: aia-api-and-contract-implementation-engineer}, target_ref: {record_kind: work, record_id: work:42}, input: {normalized: {title: "Canonical contracts"}}, page: {cursor: null, page_size: null, snapshot_token: null}, concurrency: {expected_version_token: "7", expected_claim_version_token: null, expected_run_status: active, expected_run_generation: 1, claim_guard: {claim_id: claim:42/api/1, run_id: run:42, run_generation: 1, assignment_id: assignment:42/api, fencing_token: "epoch:000042"}}, authority: {action_id: provider.work.update, scope_id: "provider/local-repository:mycursor/project/mycursor/work/AEDA-42"}, idempotency_key: update-42, requested_at: "2026-08-13T09:00:00Z", deadline: null}
```

Compact invalid request:

```yaml
{schema_version: 1, request_id: request:42/update, operation_id: work.update, run_id: run:42, operational_provider_id: "local-repository:mycursor", concurrency: {expected_version_token: null}, idempotency_key: null}
```

The invalid request lacks assignment, actor, target, input, authority, and timestamps and attempts an existing-record mutation without concurrency or idempotency protection.

After request validation, the adapter MAY create an internal translation context:

```yaml
adapter_translation_context: # adapter-private; never accepted from or returned to the caller
  request_id: request:<opaque>
  mapping_version: string
  resolved_target: JsonObject
  native_preconditions: JsonObject
  native_payload: JsonObject
```

This context is not a canonical AEDA record or public operation envelope. The adapter alone derives it from the normalized request, authenticated provider metadata, current mapping version, and resolved target. Callers cannot set or override any field. Logs, receipts, errors, and retained evidence MUST use redacted observations or digests rather than persist credentials, secrets, or unrestricted request payloads.

```yaml
provider_operation_result:
  schema_version: 1
  request_id: request:<opaque>
  operation_id: string
  run_id: run:<opaque>
  assignment_id: assignment:<opaque> | null
  operational_provider_id: string
  outcome: success | failure | ambiguous
  data:
    normalized: JsonObject
    native: JsonObject | null
  page:
    next_cursor: string | null
    snapshot_token: string | null
    exhausted: boolean
  mutation_receipt: mutation_receipt | null
  error: provider_error | null
  observed_at: RFC3339 timestamp
  authoritative_time: RFC3339 timestamp | null
```

Exactly one branch is valid:

- `success`: `error` is null; a mutation MUST include a conformant mutation receipt and a read MUST set it to null.
- `failure`: `error` is present, no effect is claimed, and `mutation_receipt` is null.
- `ambiguous`: error code is `ambiguous_outcome`, `mutation_receipt` is null, and the error contains reconciliation hints. Transport acceptance, timeout, or an HTTP success code without a verified effect is not mutation success.
- Non-paged operations set `page.next_cursor: null`, `page.snapshot_token: null`, and `page.exhausted: true`; `data` remains an object and may be empty.
- Claim operations MUST return `authoritative_time`; other operations MAY set it to null. `observed_at` is the adapter observation time and does not determine lease expiry.
- `data.native` is nullable adapter-observed evidence. Before return or persistence, the adapter MUST redact credentials, tokens, secrets, sensitive provider-only fields, and provider error text. AEDA and participants MUST NOT copy `data.native` into a later request or use it to bypass normalized validation, mapping, authority, or claim guards.

Compact valid result:

```yaml
{schema_version: 1, request_id: request:42/get, operation_id: work.get, run_id: run:42, assignment_id: null, operational_provider_id: "local-repository:mycursor", outcome: success, data: {normalized: {work_id: work:42}, native: {}}, page: {next_cursor: null, snapshot_token: "rev-7", exhausted: true}, mutation_receipt: null, error: null, observed_at: "2026-08-13T09:00:00Z", authoritative_time: null}
```

Compact invalid result:

```yaml
{schema_version: 1, request_id: request:42/update, operation_id: work.update, outcome: success, error: {code: timeout}}
```

The invalid result lacks operational-provider identity and observation time, reports success with an error, and omits the required mutation receipt.

## Normalized errors

```yaml
provider_error:
  code: invalid_request | idempotency_conflict | unauthenticated | forbidden | not_found | conflict | precondition_failed | stale_generation | run_not_active | stale_fence | lease_lost | split_brain | capability_unsupported | rate_limited | quota_exceeded | transient_unavailable | timeout | provider_error | ambiguous_outcome
  message: non-empty string
  retriable: boolean
  definitive: boolean
  unsupported_feature: {operation_id: string, required_feature: string} | null
  current_version_token: string | null
  retry_after: RFC3339 timestamp | null
  native_code: string | null
  correlation_ref: string | null
  reconciliation: {lookup_operation_id: string, target_ref: JsonObject, idempotency_key: string} | null
```

- `capability_unsupported` is definitive for the current manifest/authenticated context and names the unsupported operation or feature.
- An assignment-produced mutation received while `claim_safety.mode` is `advisory` or `none` returns `capability_unsupported`, `definitive: true`, `retriable: false`, and `required_feature: guarded_assignment_mutations`, with no effect. Retry is permitted only after reconstruction proves a new manifest with `native_atomic` or conforming `adapter_serialized` safety; an operator assertion of single-writer ownership is not such a change.
- A request containing caller-supplied native mutation material returns `invalid_request`, `definitive: true`, `retriable: false`, and no effect. The error MUST NOT echo the rejected payload.
- `conflict` and `precondition_failed` MUST include `current_version_token` when the provider exposes one; callers re-read and make a new decision rather than blindly retrying.
- `stale_generation` means the supplied generation does not equal the canonical current run generation. `run_not_active` means the canonical current run status is not `active`. `stale_fence` means the supplied fencing token is lower than, or does not equal, the active token for the key. `lease_lost` means the claim is terminal, missing, mismatched, or expired at commit time. All four are definitive for that request and MUST have no effect.
- `idempotency_conflict` means a key was reused with a different operation or material request digest. It is definitive and MUST NOT expose the prior payload.
- `split_brain` means more than one apparently active claim exists or token order/ownership cannot be established. It sets `definitive: false` and `retriable: false` until reconciliation.
- `rate_limited`, `transient_unavailable`, and `timeout` MAY be retriable only within policy and deadline.
- `unauthenticated`, `forbidden`, and `quota_exceeded` are definitive unless new external evidence changes credentials, authority, or quota.
- `ambiguous_outcome` MUST set `definitive: false`, `retriable: false`, and include a deterministic reconciliation lookup. It is not safe to replay until reconciled.
- Native error text MUST be redacted before persistence.

Fields `unsupported_feature`, `current_version_token`, `retry_after`, `native_code`, `correlation_ref`, and `reconciliation` are REQUIRED but nullable. `unsupported_feature` is non-null only for `capability_unsupported`; `reconciliation` is non-null for `ambiguous_outcome`; other codes MAY provide it when a deterministic read is useful.

Valid: `{code: capability_unsupported, message: "Conditional update unavailable", retriable: false, definitive: true, unsupported_feature: {operation_id: work.update, required_feature: optimistic_concurrency}, current_version_token: null, retry_after: null, native_code: null, correlation_ref: null, reconciliation: null}`  
Invalid: `{code: ambiguous_outcome, message: "Timed out", retriable: true, definitive: true, unsupported_feature: null, reconciliation: null}` — an ambiguous outcome is neither definitive nor directly retriable and requires reconciliation instructions.

## Pagination

- Cursors and snapshot tokens are opaque.
- The first request uses `cursor: null`. A subsequent request MUST reuse the returned `snapshot_token` when non-null.
- `page_size` MUST be positive and no greater than the manifest limit. An adapter MAY return fewer items.
- `next_cursor: null` and `exhausted: true` mark completion. An empty page with a non-null cursor is not completion.
- If the provider cannot preserve a listing snapshot, the adapter returns `snapshot_token: null` and documents consistency. AEDA MUST deduplicate by stable normalized/native identity and reconcile external changes.
- A cursor MUST NOT be reused for a different operation, filter, operational provider, or run.

Snapshot tokens stabilize one listing; watermarks identify a restart/change position. They are not interchangeable. The adapter MUST reject a cursor, token, or watermark outside its documented operation/provider/run scope rather than silently restarting from another point.

For `state.snapshot`, every page MUST retain the same non-null snapshot token when `snapshot_consistency: stable_token`. The final `provider_snapshot.observed_state_digest` covers the normalized ordered content of all exhausted pages, native-version evidence, tombstones, and the completeness manifest. Every exhausted domain contributes one manifest entry, including complete empty domains. An incremental snapshot is valid only when `incremental_completeness: complete`, the supplied watermark is accepted without a continuity gap for every required domain, the base snapshot digest is verified, and deletions/supersessions/idempotency results/native versions are complete. Otherwise the adapter returns `capability_unsupported` or a `best_effort` snapshot; it MUST NOT mislabel a partial read as complete.

For resume or closure, the caller MUST first compare `required_record_kinds` with the exact REQUIRED resume domain set in the core schemas and reject any narrowing. It MUST also reject a snapshot when a required domain has `completeness != complete`, has mismatched tokens/watermarks, lacks tombstone or supersession completeness, lacks native-version proof, lacks operation-idempotency results, or has an invalid completeness proof/digest. A provider-native claim that a query “returned everything” is not proof unless it is represented by one of the completeness-proof methods and bound to the snapshot's token/read cut. Resume, lifecycle progression, ambiguous replay, takeover, and closure are prohibited on an incomplete snapshot.

## Optimistic concurrency

Version tokens are opaque compare-and-set tokens. Before a non-claim mutation of an existing record:

1. Read and retain its version token.
2. Put that exact token in `concurrency.expected_version_token`.
3. Let the adapter pass it through or enforce an equivalent synthetic comparison.
4. On mismatch, return `conflict` or `precondition_failed` with no claimed effect.
5. Reconstruct current provider state before forming a new request.

An absent token never means "last write wins". Provider-specific merge behavior is outside AEDA core and requires explicit adapter documentation plus authority.

For assignment-produced mutations, target-record compare-and-set, current-run status/generation CAS, and the `claim_guard` are independent preconditions. The run status/generation and guard are always REQUIRED; target CAS is additionally REQUIRED when the target already exists. The adapter MUST evaluate all applicable preconditions atomically with the mutation and against the same lifecycle serialization domain used by `run.resume_generation` and `run.close`, and every admitted assignment-produced commit MUST advance that run's opaque `generation_write_token`. Passing record-version CAS does not excuse a stale generation or fence, and passing the fence does not excuse a closed run or stale record version. Once a lifecycle generation barrier closes, a delayed request either committed before the barrier and is included in its snapshot, or fails `stale_generation`/`run_not_active`/`lease_lost` with no effect.

## Mutation receipts and ambiguous outcomes

Successful mutations return the canonical `mutation_receipt` from `AEDA Core Record Schemas.md`. A synthetic version token is permitted when it deterministically fingerprints the observed provider state.

When the provider outcome is ambiguous:

1. Return `outcome: ambiguous`; do not fabricate a receipt.
2. Search by native target, run marker, operation id, and idempotency key using the error's reconciliation hint.
3. Re-read the target and compare the intended material effect.
4. If exactly one matching effect exists, return a later successful reconciliation result with `mutation_receipt.outcome: applied` or `already_applied`.
5. If no effect is proven, a new attempt MAY occur only after reconciliation and policy permits it, using the same idempotency key.
6. If effects conflict or remain unknowable, record an indeterminate reconciliation and stop that mutation path.

Do not assume timeout means failure, and do not treat provider request acceptance as committed state.

## Operation idempotency

Every mutation has a stable key derived from run id, operation id, target identities, assignment id when applicable, and all material input. Lifecycle-operation keys additionally cover expected status/generation/version, snapshot/reconciliation, bindings, every assignment disposition and claim retirement, events/disposition, fork mode, and scope intent. Adapters MUST durably bind the key to an operation id, canonical request digest, and final result:

1. First execution performs the operation and stores its result atomically with the effect.
2. Same key and same digest returns that stored result with `mutation_receipt.outcome: already_applied`; it does not renew again, allocate another fence, or repeat a transition.
3. Same key with a different operation or digest fails as `idempotency_conflict` with no effect.
4. A definitive precondition failure may be retried only as a new logical operation with a new key after reconstruction; blind replay with a new key is forbidden.
5. An ambiguous outcome freezes the affected exclusivity key. Reconcile by operation id, idempotency key, claim id, assignment id, and target. Retry only after proving no effect, using the same key. If proof is impossible, remain indeterminate and do not take over or write.

For an ambiguous `run.resume_generation`, `run.transition`, `run.close`, or `run.fork_publish`, the freeze covers the affected run generation and every assignment/exclusivity key named by the request. Recovery looks up the original operation/key and durable commit marker, then reads a complete snapshot. A present valid commit marker returns the whole stored success; an absent marker plus intact before-images permits deterministic rollback and proof of no effect; any mixed or unknowable state is `indeterminate` and remains frozen. The caller MUST NOT repair the projection with generic writes or submit a semantically equivalent request under a new key.

## Normalized mapping

Each adapter maps:

- provider record id ↔ `work_id`
- native type ↔ normalized work type
- native status ↔ normalized lifecycle state
- hierarchy/links ↔ graph relationships
- comments/activity ↔ events and evidence
- assignee/owner ↔ ownership and claims
- labels/tags/custom fields ↔ capabilities, run markers, and policy metadata

Preserve native values, mapping version, native terminality, provider version token, and observation snapshot alongside normalized values for traceability.

### Native/normalized conflict precedence

First classify the disputed field or record by the canonical ownership matrix. Precedence is domain-bounded: provider-native authority over a current status, comment, label, relationship, or assignee does not override decision, authority, evidence, verification, human-gate, claim, or closure semantics owned by another domain.

Within the applicable domain:

1. Claim-store ordering, active guard, fencing token, authoritative time, and split-brain rules are evaluated first and fail closed.
2. Explicit prohibitions, mandatory policy, current authority, and unresolved human gates are enforced.
3. A verified mutation receipt/idempotency result tied to the current guard and provider version outranks a stale or eventually consistent read of the same effect.
4. The freshest complete provider snapshot controls current native facts and external edits.
5. Canonical schemas, domain-specific lifecycle rules, semantic-owner acceptance, evidence, independence, and supersession rules control normalized consequences.
6. Prior projections, events, and closure snapshots are historical evidence; conversation summaries are never operational authority.

Provider-native state is operationally authoritative without becoming a lifecycle bypass. If a fresh native value maps to a legal transition, reconcile and apply it. If it maps across domains, maps to an unknown value, or implies an illegal terminal reopening, return or record `conflicted`, preserve the native observation, and make no normalized lifecycle mutation. The adapter MUST NOT coerce an unsupported native state to the nearest convenient canonical status.

Provider/native precedence never weakens claim safety. A current-looking native assignee or status cannot validate an expired claim, stale fence, incomparable token, or unreceipted assignment mutation.

### Direct/manual edits

Writes made directly by a human, provider automation, or another integration do not use an AEDA request envelope, but they remain authoritative observations of current native facts. The adapter MUST return them in the next complete snapshot with native actor/version/time evidence when available. AEDA then classifies and reconciles them under the ownership matrix.

Such edits are external facts, not AEDA assignment-produced writes. They do not retroactively create a request, delegated authority, active claim, fence, idempotency result, mutation receipt, checkpoint, or terminal handoff. A manual gate may ask an authorized human to perform a named provider action, but observing that action still enters AEDA through snapshot evidence and reconciliation; AEDA MUST NOT relabel it as an autonomous assignment effect.

The adapter MUST NOT automatically reverse an external edit, hide it with a normalized default, or elevate it across domains. A native “approved”, “verified”, “done”, owner, or decision-like field is not by itself a conformant authority grant, independent verification, decision, human approval, or closure disposition. A corrective AEDA write requires a fresh decision, current authority, expected version token, safe claim mode when assignment-produced, receipt, and reconciliation.

## Operational source of truth

In v1, the active provider is authoritative for operational state.

AEDA may hold an in-memory normalized projection during a run, but it must:

- reconstruct from a full or proven-complete incremental provider snapshot before acting
- persist meaningful state through the provider
- require the complete canonical reconstruction-domain manifest, including checkpoint reports, terminal handoffs, attempts, invocation usage and published economics snapshots, gates/approvals, registry bindings, idempotency results, tombstones, and native versions
- reconcile external edits
- retain snapshot ids, digests, mapping versions, native version tokens, and watermarks used for lifecycle decisions
- avoid relying on conversation memory as durable state
- avoid introducing a hidden central state store

Operational authority is limited to provider-native facts and conformant records persisted there. Storage does not let provider fields override semantic domains they do not own.

Repository project memory may hold durable implementation knowledge, but it does not replace provider run state.

### Local-document provider behavior

A local repository is an optional operational provider only when explicitly selected for the run and represented by a truthful adapter manifest. The existence of a repository, `docs/epics/`, or `/docs/memory/` MUST NOT activate local-provider behavior implicitly.

- The adapter declares the exact configured operational-state paths and native mapping.
- Local files outside those paths are external evidence or artifacts, not provider records by default.
- Human or tool edits to configured paths outside an AEDA adapter request are direct/manual external edits and must be observed and reconciled; they are never assignment-write receipts.
- Read-only, `advisory`, `none`, or otherwise concurrency-limited local adapters must report that degradation and refuse every assignment-produced autonomous write.
- `/docs/memory/` remains AJA-owned durable context even when another configured repository path serves as provider state.
- No host repository is required to use or create local operational records, and v1 ships doctrine rather than a production local-document adapter.

## Activation

Provider activation may come from:

- a direct mention of AEDA on a feature/work item
- a direct mention containing an outcome request
- an explicit resume/reconcile command

The adapter returns an `activation_attempt` record:

```yaml
activation_attempt:
  schema_version: 1
  activation_attempt_id: Ref<ActivationAttempt>
  operational_provider_id: string
  trigger_id: string
  actor: ActorRef
  target_ref: ProviderRef
  request_text: string
  received_at: RFC3339 timestamp
  requested_mode: feature | outcome | resume
  requested_run_id: Ref<Run>?
  effective_permissions:
    action_ids: CanonicalActionId[]
    scope_ids: CanonicalScopeId[]
```

The `activation.identify` output field remains `{activation: activation_attempt}` for compatibility. Activation output MUST satisfy the identity, timestamp, actor, action, and scope rules in the core schemas and authority policy. `activation_attempt_id` is unique for every invocation. `requested_run_id` is REQUIRED for `resume` and invalid unless the caller has read authority for that run; it is OPTIONAL otherwise. A capability-provider identity is invalid in `operational_provider_id`.

Valid: `{schema_version: 1, activation_attempt_id: attempt:42/activation/1, operational_provider_id: "local-repository:mycursor", trigger_id: trigger-42, actor: {kind: human, id: user:owner}, target_ref: {operational_provider_id: "local-repository:mycursor", native_record_id: AEDA-42, native_record_type: issue, native_version_token: "7"}, request_text: "Run AEDA", received_at: "2026-08-13T09:00:00Z", requested_mode: feature, effective_permissions: {action_ids: [provider.work.read], scope_ids: ["provider/local-repository:mycursor/project/mycursor/work/AEDA-42"]}}`  
Invalid: `{schema_version: 1, operational_provider_id: tool.aeda, requested_mode: automatic, permissions: ["all"]}` — capability-provider identity, invalid mode, free-form permission, and missing activation evidence.

Linear direct mention is the initial activation test entry only; v1 defines no Linear-specific field names, API calls, webhook behavior, or production adapter.

## Idempotency and writes

Before a write:

1. Resolve the record-domain owner and verify that the request actor holds the intended proposal, execution, verification, approval, or supersession role.
2. Calculate the action idempotency key.
3. Search provider state for an existing effect or receipt.
4. Validate current authority, lifecycle legality, independence, human gates, claim guard, and record version.
5. Perform the smallest coherent mutation through one canonical operation envelope.
6. Capture operational-provider id, version token, timestamp, native link, and receipt.
7. Re-read when success is ambiguous and reconcile every accepted effect.

The canonical operation result controls retry behavior. Reconcile an `ambiguous` outcome before retry.

## Claims and leases

Claims follow the core state machine and these additional requirements:

1. **Atomic acquisition.** `claim.acquire` conditionally creates the claim only when the canonical run is `active` at the exact proposed generation and no active unexpired claim exists for the `exclusivity_key`. Run status/generation validation, exclusivity check, fencing-token allocation, claim write, idempotency binding, and receipt are one atomic effect. The claim event is appended idempotently from that receipt and cannot authorize work independently.
2. **Renewal.** Renew before `expires_at - renewal_safety_window_seconds`. Once that window begins, the participant MUST start no new mutation until renewal succeeds. Renewal uses the current claim version and guard, retains the fence, and computes the new expiry from authoritative commit time. A timeout is ambiguous, not permission to keep writing.
3. **Release/completion.** There is no standalone provider `claim.release` operation. Claim `released`/`completed` is valid only as an atomic subeffect of `assignment.report_checkpoint`, `assignment.close`, or a run lifecycle operation. Checkpoint release produces `released`; completed assignment produces `completed`; failed/cancelled/superseded assignment produces `released`; stale generation retirement produces `released` or authority/safety `revoked`. Callers MUST NOT separately append a report, release a claim, and patch assignment status. Failure of the atomic effect cannot be hidden by locally marking the assignment unclaimed.
4. **Expiry.** Only the authoritative clock determines expiry. Expiry may be materialized lazily, but every guarded mutation and takeover MUST treat `authoritative_time >= expires_at` as expired. Client clock observation alone cannot expire a claim.
5. **Revoke.** Revoke requires separate `provider.claim.revoke` authority, reason evidence, and claim-version CAS. It does not authorize immediate takeover until the revocation is observed through the atomic claim store.
6. **Takeover.** Takeover atomically validates the predecessor and its terminal/expired condition, supersedes it, creates the successor, and allocates a strictly greater fence. It never reuses the predecessor's claim id, operation key, or fence. Early takeover requires a prior authorized revoke.
7. **Stale writer rejection.** Every assignment-produced mutation is committed only if its guard identifies the canonical current `active` run generation and the current active unexpired claim. A prior/unknown generation returns `stale_generation`; a closed run returns `run_not_active`; a lower, unknown, terminal, expired, or assignment-mismatched guard returns `stale_fence` or `lease_lost`. Each has no effect. Adapters must retain enough generation and fence history to reject delayed requests after resume, closure, or takeover.

Fencing-token order is scoped to one `operational_provider_id` and `exclusivity_key`; tokens are not globally comparable. Native integer generations, transactional sequence values, or adapter epochs are valid if the adapter exposes an opaque strict-order comparator and never reissues a lower/equal generation after terminal history cleanup.

### Clock and recovery

- The manifest declares whether provider or adapter time is authoritative and its maximum uncertainty. Local agent time is advisory only.
- Lease duration MUST exceed `renewal_safety_window_seconds + max_clock_uncertainty_seconds`; otherwise acquisition fails.
- A participant stops new writes at the renewal-window boundary, stops all writes immediately on lease loss, and treats an in-flight timeout as ambiguous until the provider proves whether its guarded commit occurred.
- After process restart or resume, AEDA reconstructs claim state before dispatch: read by exclusivity key, reconcile the last operation key and receipts, compare authoritative time, renew only a proven active claim, and take over only through the atomic operation.
- If a participant returns after its lease expired, its evidence and artifacts may be retained as untrusted candidates, but none of its unreceipted mutations or terminal handoff may win over the active fence.

### Resume and restart

On restart or explicit resume:

1. create a new activation attempt and identify the requested run;
2. perform only reconstruction reads plus control-plane writes needed to preserve activation/reconciliation evidence;
3. resume incrementally only when watermark continuity and completeness are proven; otherwise read full state;
4. validate the snapshot completeness manifest and reconstruct every required record domain, including native versions, tombstones/supersession, attempts, invocation usage and published economics snapshots, checkpoint reports, terminal handoffs, gates/approvals, registry bindings/snapshots, authority/budgets, events, idempotency results, receipts, dispositions, assignments, claims, and authoritative time;
5. do not mutate claims, create/delegate work, or replay delivery effects while reconciliation is conflicted/indeterminate or any ambiguous operation remains;
6. after a consistent/reconciled result, classify every cached non-terminal assignment and every active prior-generation claim without mutating them; and
7. submit one `run.resume_generation` CAS that atomically retires prior-generation active claims, marks every adoptable assignment `stale` (or terminalizes it), binds the new registry/authority/budget, publishes exactly generation `N + 1`, and appends `run.resumed`; only the winning caller may then acquire new-generation claims and reissue adopted assignments with new attempt ids.

A registry snapshot, authority profile, or budget may change only at that generation boundary. Old assignment resolutions remain bound to their historical registry snapshot. Expired authority is absent; replacement budgets account for prior consumption. An adapter MUST NOT treat restart as a reason to reset write counts, idempotency history, claim fence history, or terminal records. No claim expiry, renewal, release, takeover, dispatch, or delivery mutation occurs before the resume winner commits. A concurrent loser's immutable activation attempt remains failed-attempt evidence, but it is never bound as `current_activation_attempt_id`; the loser reconstructs the winner and produces no generation, assignment, claim, lifecycle event, receipt, or delivery effect from its stale lifecycle request.

### Split-brain handling

Competing active claims, equal/incomparable fences, a mutation receipt under a non-active fence, or disagreement between the claim store and mutation store is split brain. AEDA MUST immediately freeze assignment-produced writes for that key, emit `claim.split_brain_detected`, and reconcile from authoritative provider evidence. If one highest active fence can be established and atomically revalidated, lower fences are rejected and terminalized. Otherwise AEDA MUST restore a proven `native_atomic` or conforming `adapter_serialized` path, open one precise human gate, or refuse autonomous writes. It MUST NOT choose a winner from timestamps, conversation history, actor identity, or apparent progress.

### Synthetic and advisory representations

Only `native_atomic` and conforming `adapter_serialized` modes may implement the canonical claim mutation operations or return an `active` claim that authorizes writes. An advisory provider MAY expose an already observed visible marker containing run id, work id, exclusivity key, stable assignment id, claimant, capability id, capability-provider id, observed claim/expiry times, and idempotency key. AEDA treats that marker as read-only coordination evidence: it carries no fencing token, cannot move work to `claimed`, cannot authorize an assignment-produced mutation, and is not itself an AEDA write target in advisory mode.

An autonomous single-writer fallback is conformant only as `adapter_serialized`. It may synthesize claim records and monotonically ordered adapter epochs only when its durable coordination domain covers the full declared serialization scope. It MUST persist claim state, idempotency results, fence history, expiry/revocation state, and in-flight mutation barriers durably enough to survive process restart; provide an authoritative adapter clock with declared uncertainty; route every AEDA writer through the domain with no bypass; atomically validate the current run generation and claim guard with each mutation; and atomically exclude expiry, revocation, or takeover while provider I/O is in flight. If durability, authoritative time, exclusive routing, atomic guards, or reconciliation is lost, the mode degrades to `advisory` immediately and affected keys freeze.

## Provider degradation

| Declared mode | Autonomous assignment writes | Required AEDA behavior |
|---|---|---|
| `native_atomic` | allowed within authority/budget | normal parallel orchestration with guarded commits |
| `adapter_serialized` | allowed only inside the declared closed coordination domain; not equivalent outside it | route every writer through the durable domain; enforce authoritative time, ordered fences, atomic guards, expiry/revocation/takeover exclusion, idempotency, and in-flight recovery; refuse if any writer can bypass the domain |
| `advisory` | prohibited | read/observe/recommend only; treat visible markers as non-authorizing observations, open a precise manual gate, use an authorized safe provider alternative, or refuse |
| `none` | prohibited | read/observe/recommend only; open a precise manual gate, use an authorized safe provider alternative, or refuse |

Synthetic/advisory claims do not become safe because AEDA currently observes one worker or a human guarantees one process. If the provider cannot atomically guard the target mutation, AEDA MUST assume a delayed or external writer can bypass the marker. Autonomous serialization is permitted only after the manifest truthfully declares a conforming `adapter_serialized` durable coordination domain covering all AEDA writers, with authoritative time, ordered fencing, atomic guard validation, durable expiry/revocation state, in-flight takeover exclusion, and no bypass path. Process-local mutexes, timestamps, comments, labels, conversation memory, and external single-process assurances are advisory only.

When capability degrades during an active lease, stop starting mutations, reconcile in-flight results, and release or revoke only if the provider can do so safely. Do not migrate claims to another provider: v1 cross-provider fencing/federation is deferred.

## Adapter conformance

An adapter is conformant when:

- normalized mappings are documented
- lifecycle mappings are domain-specific, versioned, preserve native state, and reject illegal transitions
- full/incremental snapshot and watermark guarantees match the declared reconstruction mode
- permission and capability discovery is truthful
- all successful writes return receipts; ambiguous writes return reconciliation instructions instead
- idempotency and ambiguous-result reconciliation are implemented
- the declared claim-safety mode is proven by adapter behavior; claim operations satisfy state-machine CAS, clock, fencing, and operation-idempotency rules
- every assignment-produced mutation is rejected in `advisory` and `none`; in `native_atomic` or conforming `adapter_serialized`, it atomically validates current active run id/generation plus claim/fence or is rejected with no effect
- checkpoint reports and terminal handoffs are fully reconstructable and published only through their atomic assignment/lifecycle operations; terminal assignment status, handoff, claim result, event, receipt, and idempotency result never split
- exactly one immutable terminal handoff exists for every terminal assignment, its disposition exactly matches assignment status, and replay cannot create a competing result
- the declared lifecycle-safety mode is proven by one atomic or durably serialized commit point; resume, closure, and fork publication never compose generic partial writes
- closure quiesces admitted assignment writes, retires all generation claims, classifies all non-terminal assignments, and publishes status/event/disposition/invalidation together
- concurrent resume requests have one generation-CAS winner, contiguous generation advance, and side-effect-free losers
- parallel forks retain explicit disjoint-scope intent and isolated authority/state; overlapping forks atomically supersede the predecessor or are rejected
- external edits are preserved
- direct/manual edits are surfaced for ownership-aware reconciliation and never silently overwritten
- adapter behavior remains translation and enforcement, not policy, approval, evidence acceptance, or lifecycle authorization
- caller-facing requests contain normalized intent only; native mutation payloads are adapter-private, and returned native observations are redacted evidence that cannot be replayed as caller input
- local-document state is explicit and scoped, and AJA memory is never treated as live orchestration state
- native links and identities remain traceable
- invocation usage and published execution-economics snapshots are retained and reconstructable without fabricating unavailable model, token, or cost telemetry; read-only status performs no append
- secrets are never persisted in work records
- provider-specific behavior does not leak into AEDA core doctrine
