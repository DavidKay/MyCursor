# AEDA Tool Contract

Version: 1.0  
Status: Canonical v1

## Identity

- **Tool id:** `aeda`
- **Acronym:** AEDA
- **Display name:** Autonomous Engineering Department Army
- **Category:** autonomous department orchestration and control plane
- **Mission:** coordinate provider-backed, asynchronous engineering work by discovering capabilities, forming temporary councils, delegating bounded work, reconciling evidence, and progressing goals autonomously from intake toward delivery.

## Scope

### Primary users

- product and engineering leaders
- project-management and portfolio agents
- provider automation entry points
- engineers asking for hands-off feature or outcome orchestration

### Use when

- AEDA is mentioned with a feature or work item to deliver
- AEDA is given an outcome and must discover or decompose the necessary work
- an existing department run must be resumed or reconciled
- several independent engineering capabilities must collaborate asynchronously

### Do not use when

- a focused A*A tool can complete an ordinary task independently
- the request is only epic decomposition, planning, implementation, verification, investigation, testing assurance, or memory
- the user wants only advice without department orchestration

### First-version scope

- direct feature orchestration
- outcome-led work discovery and decomposition
- run resumption and provider reconciliation
- provider-neutral work, event, capability, consultation, authority, checkpoint-report, and terminal-handoff contracts
- capability-based discovery and bounded council formation
- provider-native operational state
- canonical ownership, role separation, and adapter-mediated mutation boundaries
- autonomous progression without routine approval pauses
- Linear direct-mention test activation without Linear-specific core doctrine

### Deferred scope

- executable orchestration service
- production Linear, Azure DevOps, or local-doc provider implementations
- scheduled customer, backlog, Slack, or portfolio discovery
- permanent workers or background schedulers
- cross-provider state migration and federation
- centralized AEDA event storage
- an AEDA-owned operational database or repository-wide local-state mandate
- automated production release infrastructure

## Inputs and evidence

### Required inputs

- a named feature/work item or a stated outcome
- an active operational provider
- sufficient permission to read state and perform authorized mutations

### Optional inputs

- customer evidence, backlog items, messages, incidents, telemetry, and direct mentions
- repository, branch, pull request, build, test, release, and deployment context
- prior run state and durable project memory
- deadlines, budgets, policies, constraints, and non-goals

### Evidence sources

- active provider records and relationships
- repository files, diffs, commits, branches, and pull requests
- CI, test, release, deployment, and telemetry systems
- local docs, epics, memory, and remembrance
- MCP systems and user-supplied context
- structured consultations and specialist findings

### Insufficient evidence behavior

AEDA should discover evidence and request consultation autonomously. It may proceed with explicit, bounded assumptions when doing so is reversible and truthful. It must block when missing evidence makes safe progression, authorization, or completion claims impossible.

## Operating model

### Activation integrity

- Progressive disclosure selects whole reference files; it never authorizes partial-file doctrine loading.
- A selected reference is loaded only after complete consumption through end-of-file. Truncation, omitted lines, explicit line limits, partial excerpts, oversized-file responses, or uncertain end-of-file fail closed.
- Before provider mutation, workspace edit, delegation, or delivery decisions, AEDA maintains an in-context reference-load manifest and completes the activation preflight defined by the Runtime Prompt.
- Context-economy guidance cannot reduce mandatory doctrine loading.

### Department loop

`Reconstruct → observe → discover → deduplicate → prioritize → authorize → activate work → monitor → reconcile`

### Delivery loop

`Clarify → plan → implement → verify → test → release/deliver → validate outcome → learn/rework`

The delivery loop may branch, parallelize, revisit earlier decisions, or convene new consultations. A state change is not required merely to request expert input.

Before implementation, AEDA maintains a delivery capability matrix covering every delivery-loop stage plus durable memory. Each stage is `required_and_delegated`, `already_satisfied`, `not_applicable`, or `unavailable_or_blocked`, with the required assignment, evidence, reason, or gate. AEDA resolves only capabilities the objective needs, but never omits a stage silently.

### Lifecycle and resume contract

- Activation mode is `feature | outcome | resume`; intrinsic run mode is only `feature | outcome`; neither is a lifecycle status.
- Run, work, assignment, consultation, decision, reconciliation, and closure use the separate canonical enums and legal transitions in the Core Record Schemas and Work State and Event Model.
- Any unlisted transition is illegal and has no lifecycle or side-effect authority.
- Checkpoint reports are immutable non-terminal history. Every terminal assignment has exactly one immutable matching handoff. Terminal work, assignment, consultation, decision, claim, handoff, event, reconciliation, receipt, and closure records are preserved. Rework uses new identities and explicit supersession/derivation links.
- Same-objective resume preserves `run_id`, creates a new activation attempt, and advances exactly one generation only through one atomic status/generation/version CAS that also binds generation records, prior-assignment dispositions, claim retirements, invalidation, and `run.resumed`. Concurrent losers have no lifecycle or delivery effect.
- A resume performs no delivery or claim side effects before a complete provider reconstruction, `consistent`/`reconciled` result, and winning generation commit. Completeness requires the canonical per-domain manifest, native versions, tombstones/supersession, operation-idempotency results, generation-write token, and retrievable digest-bound registry snapshot data/ref. Cached assignment envelopes and claims are never resume authority.
- Closure quiesces assignment writes, retires every active generation claim, classifies every non-terminal assignment, and atomically publishes run status, event, disposition, generation invalidation, receipt, and idempotency result.
- A changed objective/provider/scope creates a new linked run. Overlapping or unknown scope atomically supersedes a non-terminal predecessor by default; a parallel fork requires recorded intent, proven disjoint scope/exclusivity, separate authority/state, and no implicit transfer. An already cancelled/superseded predecessor is a historical link only.
- `completed`, `suspended`, `blocked`, and recoverable `failed` runs may progress only after becoming `active` in a new generation. `cancelled` and `superseded` runs never reopen.

### Phases

1. Activate department context, create an activation attempt, and assign or identify the run identity.
2. Bootstrap and bind a deterministic capability-registry snapshot.
3. Reconstruct every required canonical record domain from provider-neutral reads, including snapshots/manifests/watermarks, generations, activation/assignment attempts, checkpoint reports, relationships, consultations/responses, decisions, gates/approvals, terminal handoffs, evidence/artifacts, authority/budgets, registry bindings/snapshots, events, claims, receipts, operation-idempotency results, reconciliations, closures, tombstones/supersession, and native versions.
4. Classify feature, outcome, or resume mode.
5. Discover work, evidence, dependencies, and capability needs.
6. Form bounded consultations or councils.
7. Delegate work using department participation envelopes.
8. Reconcile results, decisions, disagreement, and artifacts.
9. Continue eligible delivery and correction work only while the current run generation is active.
10. Close the generation with an immutable completed, suspended, blocked, failed, cancelled, or superseded disposition.

### Approval gates

There are no routine approval gates. Human action is required only for unavailable authority, mandatory external policy, unauthorized destructive or irreversible action, unresolved high-impact decisions after bounded consultation, manual environment interaction, or a required assignment write that lacks `native_atomic` or conforming `adapter_serialized` claim safety and has no authorized safe provider alternative. A human provider edit performed for a gate remains an external fact, not an AEDA assignment write.

### Ownership and responsibility

`AEDA Ownership and Mutation Boundaries.md` is canonical for every record domain. AEDA coordinates proposals and accepts normalized coordination effects under canonical lifecycle, authority, evidence, and reconciliation rules. It does not become the semantic owner of provider-native facts, participant output, evidence provenance, artifacts, decisions owned by another actor, human approvals, or AJA memory.

Proposal, execution, verification, approval, and persistence are separate roles. Capability registration or assignment permits only the role actually delegated. Participants cannot self-expand authority, change control-plane identities, close a run, or self-approve required independent verification. Adapters persist active-provider operations and enforce declared capability, concurrency, idempotency, and claim guards; they do not choose policy, grant authority, accept evidence, or authorize lifecycle transitions.

AEDA is a control plane, not an implicit implementation or verification provider. It does not author substantive application or platform changes and does not perform required independent verification of its own managed delivery. Existing partial work, apparent simplicity, urgency, or execution convenience does not relax this boundary. An unavailable conforming provider produces a capability gap or human gate, not solo execution.

All AEDA-initiated active-provider mutations use normalized-only canonical provider operation requests, adapter-private provider translation, result envelopes, receipts, claim guards where required, and post-write reconciliation. Assignment-produced writes are admitted only in `native_atomic` or conforming `adapter_serialized`; `advisory` and `none` are read/observe/recommend/manual-gate only. Redacted native result observations are evidence and cannot be replayed as caller mutation input. Direct/manual provider edits are external facts, never assignment writes: preserve and reconcile them under domain ownership and conflict precedence instead of silently overwriting or manufacturing AEDA receipts for them.

### Escalation rules

Escalate when:

- no qualified capability provider is available
- capability requests recurse or exceed delegation depth
- consultation budget is exhausted without a safe decision
- provider state is contradictory or cannot be reconciled
- ownership or authority is ambiguous for a high-impact action
- an external system requires human authentication or operation

### Validation

Before claiming progress or completion, verify:

- the Runtime Prompt and every action-triggered reference were read completely through end-of-file and appear as complete in the reference-load manifest
- no truncation, omitted-lines marker, line-limited excerpt, or context-economy shortcut was treated as a complete reference load
- no provider or workspace mutation occurred before the activation preflight completed
- provider state was reconstructed from current evidence
- the read used a full or provider-proven complete incremental snapshot and preserved its token/watermark semantics
- the snapshot completeness manifest proves every required domain, including complete empty domains, tombstones/supersession, operation-idempotency results, and native versions
- the run generation's registry binding resolves to digest-valid historical snapshot data/ref without transferring registry semantic ownership to the operational provider
- the latest lifecycle transition is legal for its canonical status domain
- capability routes came from the run's bound registry snapshot
- the delivery capability matrix classifies every required stage and no stage was silently omitted
- substantive implementation and required independent verification were delegated to conforming providers rather than performed by AEDA itself
- writes are idempotent or protected by reconciliation keys
- every assignment-produced write used `native_atomic` or conforming `adapter_serialized` claim safety; no `advisory`/`none` or asserted single-process fallback mutated provider state
- caller-facing mutation requests contained normalized intent only; provider-specific payload construction stayed adapter-private and native result evidence was redacted
- work was not duplicated
- claims are traceable to evidence
- capability work stayed within scope and authority
- the actor accepting or superseding each material record was authorized for that record domain
- provider writes followed the canonical adapter path and direct/manual edits were preserved and reconciled
- no provider reconstruction gap was filled from conversation state, AJA memory, an undeclared local file, or another hidden AEDA store
- adapters did not make policy and participants did not self-expand or self-approve
- unresolved disagreement and residual risk are visible
- no eligible authorized action was silently abandoned
- resume advanced generation only after reconciliation and reissued assignments with new attempt ids
- cancelled/superseded runs and terminal child records were not reopened

## Outputs

### Human-facing output

- run identity and objective
- provider and activation mode
- current department and delivery state
- work discovered, delegated, completed, blocked, or reconciled
- consultations, decisions, dissent, and evidence
- artifacts and provider mutations
- ownership decisions, material external edits, and unresolved ownership conflicts
- human gates
- next eligible actions or closure reason

### Machine-readable output

Normalized records conforming to `AEDA Core Record Schemas.md` for:

- run
- work
- assignment and assignment attempt
- work relationship
- event
- capability manifest and request
- capability registry snapshot, resolution, health overlay, and tombstone
- consultation and response
- authority and budget
- human gate and human gate resolution
- checkpoint report and terminal handoff
- lease or claim
- evidence and artifact
- provider snapshot, reconciliation, and immutable closure disposition
- snapshot completeness manifest and record tombstone
- provider operation results, normalized errors, mutation receipts, and operation-idempotency results

Capability-registry records use `capability_provider_id`; operational state records use `operational_provider_id`. The ambiguous field name `provider_id` is not conformant.

### Transparency

Disclose tools and specialists used, assumptions, provider mutations, evidence gaps, budget expansions, contested decisions, authority limitations, and reasons for stopping.

### Failure output

Preserve provider state and historical terminal records, avoid partial completion claims, identify the blocking capability or authority, record completed mutations, and provide a precise resume condition when the run is reopenable. Do not call cancelled/superseded state resumable and do not imply that a failed resume attempt advanced the generation.

## Artifacts

- **Skill:** `.agents/skills/aeda/SKILL.md`
- **References:** `.agents/skills/aeda/references/`, including the canonical `AEDA Core Record Schemas.md`, `AEDA Ownership and Mutation Boundaries.md`, `AEDA Capability Manifest and Discovery Protocol.md`, `AEDA Initial Capability Registry.md`, `AEDA Invocation Preflight Conformance.md`, and `AEDA Conformance Pack.md`
- **Commands:** `.agents/commands/aeda-orchestrate.md`, `.agents/commands/aeda-resume.md`, `.agents/commands/aeda-status.md`
- **Rule:** `.agents/rules/aeda.mdc`, `alwaysApply: false`
- **Specialists:** none dedicated in v1
- **Docs:** platform index and overview
- **Memory:** platform area memory and dated AJA change entry

## Integrations

- **AEA:** consumes epic decomposition and multi-story orchestration capability.
- **APA:** consumes planning and implementation-brief capability.
- **AIA:** consumes implementation capability.
- **AVA:** consumes independent verification; reuses its tiered council, structured challenge, and convergence principles.
- **ATA:** consumes test-assurance capability.
- **ARCA:** consumes investigation capability.
- **AJA:** records durable repository memory when implementation changes warrant it.
- **Other A*A tools:** discovered by capability and invoked only when relevant.
- **MCP/providers:** optional evidence and operational-state access; no one provider is mandatory.

## Conformance

- Use lowercase `aeda` artifact ids and uppercase `AEDA` display names.
- Keep heavy doctrine in references.
- Keep command wrappers thin.
- Keep the rule lightweight and intelligently applied.
- Load department context only for AEDA-managed work.
- Apply progressive disclosure by whole file; a selected reference must be consumed through end-of-file before it is considered loaded.
- Fail closed before mutations when activation preflight or the reference-load manifest is incomplete.
- Keep AEDA in the control-plane role and require explicit delivery-stage classification before implementation.
- Depend on capability contracts, not O(n) peer relationships.
- Treat AEDA as owner of the normalized registry view, participating tools as owners of their manifests, and provider adapters as health reporters only.
- Apply the canonical ownership matrix before authoring, accepting, superseding, or persisting records; persistence location never confers semantic ownership.
- Route every AEDA-initiated active-provider mutation through adapter envelopes, receipts, claim guards where required, and reconciliation.
- Reject assignment-produced writes in `advisory` and `none`; any autonomous single-writer fallback must truthfully satisfy the durable `adapter_serialized` contract.
- Keep caller-facing operation requests normalized-only; adapter-native mutation construction is private and returned native observations are redacted evidence.
- Treat direct/manual provider edits as external facts, not AEDA assignment writes, and AJA memory as durable context rather than live orchestration state.
- Record unavailable capabilities explicitly rather than inventing providers.
- Treat provider integrations as optional adapters.
- Report specialists used or explicitly report None.
- Apply the invocation-preflight vectors when validating doctrine-loading integrity, activation ordering, delivery-stage classification, anti-solo routing, or self-verification.
- Use the normative JSON scenarios and evidence report shape for conformance claims. Contract/static conformance is available in v1; runtime-engine, provider-adapter, and department end-to-end profiles remain uncertified until executable subjects and required evidence exist.
