# AEDA Authority, Budget and Autonomy Policy

Version: 1.0  
Status: Canonical v1

## Purpose

AEDA defaults to autonomous progression, but autonomy is bounded by the initiating goal, provider permissions, explicit prohibitions, evidence, and external policy.

Autonomy means the system may dynamically construct and execute the required engineering process. It does not mean unlimited authority.

Authority is role-specific under `AEDA Ownership and Mutation Boundaries.md`. Permission to propose, execute, verify, approve, or persist one effect does not imply any other role. Provider capability and adapter support are enforcement facts, not grants.

## Authority profile

The normative record types and invariants are defined in `AEDA Core Record Schemas.md`.

```yaml
authority_profile:
  schema_version: 1
  authority_profile_id:
  run_id:
  objective_scope_id:
  grants:
    - action_id:
      scope_id:
      delegable:
  prohibitions:
    - action_id:
      scope_id:
      delegable: false
  human_gate_conditions: []
  granted_by:
  granted_at:
  expires_at:
```

Free-form allowed actions and provider scopes are not conformant. Financial, release, destructive, and environment limits are expressed as canonical grants/prohibitions and budgets.

## Canonical action identifiers

Action ids are lowercase dotted identifiers. AEDA v1 defines:

- Provider reads: `provider.activation.read`, `provider.state.snapshot`, `provider.work.read`, `provider.work.search`, `provider.event.read`, `provider.record.read`, `provider.marker.read`, `provider.claim.read`.
- Provider writes: `provider.work.create`, `provider.work.update`, `provider.relationship.create`, `provider.record.append`, `provider.record.put`, `provider.marker.write`, `provider.claim.acquire`, `provider.claim.renew`, `provider.claim.expire`, `provider.claim.revoke`, `provider.claim.takeover`, `provider.assignment.report_checkpoint`, `provider.assignment.close`, `provider.artifact.attach`.
- Repository and version control: `repository.read`, `repository.write`, `vcs.branch.create`, `vcs.commit.create`, `vcs.pull-request.create`, `vcs.pull-request.update`.
- Delivery systems: `ci.read`, `ci.run`, `release.prepare`, `release.publish`, `deployment.execute`.
- Department control-plane actions: `capability.resolve`, `capability.delegate`, `consultation.request`, `decision.record`, `evidence.record`, `artifact.record`, `reconciliation.run`, `run.resume_generation`, `run.transition`, `run.close`, `run.fork_publish`.

An adapter or host MAY define extension actions under `ext.<owner>.<action>`. Unknown core or extension actions fail closed. Broad aliases such as `write`, `admin`, `do-anything`, or `release` are invalid authority grants.

## Canonical scope identifiers

Scopes are slash-delimited hierarchical identifiers with percent-encoded variable segments:

- `run/<run_id>`
- `run/<run_id>/work/<work_id>`
- `run/<run_id>/assignment/<assignment_id>`
- `provider/<operational_provider_id>/project/<project-key>`
- `provider/<operational_provider_id>/project/<project-key>/work/<native-record-id>`
- `repository/<repository-key>`
- `repository/<repository-key>/path/<path-segment>/...`
- `ci/<system-key>/pipeline/<pipeline-key>`
- `release/<system-key>/target/<target-key>`
- `deployment/<system-key>/environment/<environment-key>`

The `*` wildcard is valid only as a complete final segment and matches zero or more remaining normalized path segments. `**`, substring wildcards, `..`, empty segments, and unescaped `/` inside a variable are invalid. Scope matching is exact segment matching plus an optional final `*`; it is never raw string-prefix matching. For example, `repository/app/path/src/*` covers normalized descendants of `src`, but `repository/app` does not accidentally cover `repository/application`.

## Effective-authority intersection

Before every action, normalize the requested `(action_id, scope_id)` and evaluate these authority layers:

1. initiating user/run authority profile
2. host and authenticated operational-provider permissions
3. applicable external policy and mandatory prohibitions
4. parent assignment's effective authority, when delegated
5. current child execution envelope grants
6. expiry, budget, deadline, and human-gate constraints
7. canonical current `RunStatus: active`, exact run generation, active claim guard, and provider claim-safety mode for assignment-produced mutations

Evaluation is deterministic:

1. Reject unknown or malformed action/scope ids.
2. Remove expired grants and treat unavailable host/provider permissions as absent.
3. Form the union of all matching prohibitions. Any matching prohibition denies the action.
4. For each applicable positive-authority layer (run profile, host/provider permission set, parent delegation, child envelope, and any policy allow-list), require at least one matching grant for the exact action and a scope equal to or containing the requested scope. A prohibition-only policy layer contributes to step 3 and does not invent an empty positive allow-list.
5. The effective authority is the intersection of those positive sets, less the prohibition union.
6. Apply remaining budget, deadline, destructive/irreversible, and mandatory human-gate constraints.
7. For an assignment-produced mutation after acquisition, require the canonical run to be `active` at the exact guarded run generation plus a current active claim guard and an adapter mode that atomically validates all of them with the effect. Advisory ownership evidence is not positive authority.
8. Permit only if the requested pair remains. Otherwise return a denial naming the first restrictive layer; do not broaden scope or substitute an adjacent action.

Absence is denial. An operational provider advertising support does not grant authority, and a capability manifest's authority maximum does not grant operational permission.

### Role separation

For every material action, identify the actor and required role:

- **Propose:** offer work, options, evidence, consultation input, or a requested transition.
- **Execute:** perform a bounded action under effective authority, budget, generation, assignment, and claim guard.
- **Verify:** evaluate execution evidence; use a distinct effective agent instance when independence is required.
- **Approve/accept:** make a decision effective, satisfy a human gate, or accept a normalized consequence under the record-domain contract.
- **Persist:** write the accepted record/effect. For the active operational provider this is performed through the adapter.

Authority is evaluated for the exact role, action id, and scope. A participant cannot self-grant, expand, or convert execution authority into verification or approval. An adapter cannot grant authority, decide policy, or treat successful persistence as approval. AEDA may accept routine normalized coordination effects only when its run-level authority and the canonical ownership rules permit; it cannot usurp a named decision owner or mandatory human approver.

## Delegation rule

A parent may delegate a grant only when:

- the exact action is in the parent's current effective authority
- the child scope is equal to or narrower than the parent's matching scope
- the parent grant has `delegable: true`
- the child authority expiry is no later than the earliest parent/profile/lease expiry; renewing a lease does not extend authority or deadline
- child mutation, cost, deadline, consultation, and concurrency budgets are no greater than the parent's remaining limits
- delegation depth remains within budget

Child prohibitions are the union of parent prohibitions and newly added restrictions. A child cannot remove a prohibition, mark a non-delegable grant delegable, or re-delegate unless the received grant remains explicitly delegable. Delegation is evaluated at issue time and again at action time so revoked provider permissions or expired authority fail closed.

## Default autonomous actions

When provider permissions permit, the user has requested AEDA orchestration, and the applicable write path meets provider claim-safety requirements, AEDA may normally:

- read provider, repository, CI, PR, test, and delivery evidence
- create or update scoped operational work records
- discover, claim, delegate, and reconcile bounded engineering work
- request consultations and form bounded councils
- invoke A*A planning, implementation, verification, testing, investigation, memory, and related capabilities
- write progress, evidence, decision, and blocker records
- continue between engineering stages without routine approval

Concrete repository, PR, CI, release, deployment, communication, or provider writes remain subject to the active authority profile and host permissions.

Every AEDA-initiated active-provider mutation also follows the canonical adapter operation path: normalized-only caller input, exact action/scope, compare-and-set and claim guard where required, stable idempotency key, result/receipt, and reconciliation. Provider-specific mutation construction is adapter-private.

Assignment-produced autonomous writes require `claim_safety.mode: native_atomic` or a conforming `adapter_serialized` domain with durable coordination, authoritative time, ordered fencing, atomic guard validation, expiry/revocation/takeover exclusion, and no bypass writer. `advisory` and `none` permit only read, observation, recommendation, and manual-gate progression; an externally asserted single process does not authorize an AEDA write or upgrade the manifest.

Direct/manual provider edits are external facts, not AEDA assignment writes or retroactive AEDA authority. A human who completes a precisely gated provider action does so under external human/provider authority; AEDA observes and reconciles the resulting fact and MUST NOT manufacture an assignment receipt, claim, or autonomous-write attribution. Any corrective AEDA write requires a new authority evaluation and a conforming write path.

Run lifecycle authority is operation-specific. `run.resume_generation` requires authority for the unchanged objective scope and cannot broaden it. `run.close` requires authority for the exact closure disposition; cancellation/supersession and mandatory approvals remain with their named owner. `run.fork_publish` requires authority over both predecessor disposition and successor objective scope. Generic provider record-write authority does not imply any lifecycle action.

For a superseding fork, overlap or uncertainty requires atomic predecessor supersession before successor work can activate. For an explicit parallel fork, the requester must hold authority for both disjoint scopes and record the parallel intent; the successor receives a distinct authority profile and budget. No grant, prohibition, delegation, budget consumption, claim, assignment, receipt, or idempotency state transfers implicitly.

## Mandatory human gates

Open a human gate only when:

- credentials, permissions, or account authority are unavailable
- policy or regulation mandates human approval
- an irreversible or destructive action lacks explicit authorization
- production release/deployment authority is absent
- a high-impact decision remains materially unresolved after bounded consultation
- financial or resource budget would be exceeded
- required manual environment interaction cannot be automated
- a required autonomous assignment write lacks `native_atomic` or conforming `adapter_serialized` claim safety and no authorized safe provider alternative exists

Do not use a human gate for ordinary planning choices, recoverable failures, low-confidence advisory concerns, or unchanged external state.

The named human, policy authority, or external system owns the required approval. AEDA owns opening a precise gate and may resolve its normalized status only after observing attributable approval, denial, or manual-action evidence from that owner. Human identity is not an unbounded override: the action must still be within the actor's provider/host authority and applicable policy. Silence, adapter success, a provider label, or AEDA inference is not approval.

## Budget model

```yaml
budget:
  schema_version: 1
  budget_id:
  run_id:
  consultation:
    max_requests:
    max_participants_per_council:
    max_waves:
  delegation:
    max_depth:
    max_parallel_work:
  execution:
    deadline:
    token_or_cost_limit:
    usage_basis: input_tokens | output_tokens | total_tokens | cost
    currency:
    allow_estimates:
  mutation:
    max_provider_writes:
  consumed:
  remaining:
```

Budgets control cost and coordination noise. They do not replace risk judgment.

Execution consumption follows `AEDA Execution Economics and Reporting.md`:

- consume a token-based limit only from exposed token dimensions that match the configured basis;
- consume a cost-based limit only from measured charges or an explicitly permitted estimate/reservation in the same currency and basis;
- count every retry invocation independently when compatible usage is available;
- keep measured and estimated consumption distinguishable in supporting records;
- carry prior consumption and unknown-data flags across resume; and
- never treat unavailable token or billing telemetry as zero or as proof that budget remains.

If enforcing a hard execution limit requires unavailable telemetry, AEDA MUST stop additional budgeted execution, apply a separately authorized conservative reservation, or open a precise human gate. It MUST NOT invent usage, price data, currency conversion, or host billing support.

## Risk-based consultation tiers

Use AVA's review economics as a general precedent:

### Tier 1 — narrow, low uncertainty

- 1–3 perspectives
- one wave
- concise consolidation

### Tier 2 — standard or cross-domain

- 3–6 perspectives
- up to two waves
- structured challenge for material disagreements

### Tier 3 — broad, high-risk, or high uncertainty

- typically 4–8 perspectives, maximum 10 unless explicitly expanded
- up to four waves
- full independent proposal, challenge, consolidation, and dissent handling

Stop adding waves when a full wave adds no material non-duplicate signal.

## Delegation safeguards

- Enforce delegation-depth limits.
- Detect cyclic capability requests using run, work, capability, and causation ids.
- Require bounded assignments and expected outputs.
- Prevent one agent from claiming incompatible independent roles.
- Acquire claims atomically before mutation-capable delegation; eligibility checks alone never reserve work.
- Do not delegate assignment-produced mutation authority when claim safety is `advisory` or `none`; external single-process ownership and process-local serialization do not change that prohibition.
- Bind every claim and assignment-produced write to the exact current active run generation; reject prior-generation and post-closure holders with no effect.
- Renew before the provider safety window and stop new writes while renewal is unresolved.
- Expire, revoke, release, or take over only through claim-version compare-and-set and operation idempotency.
- Reject stale fences and freeze the exclusivity key on split brain; never select a winner from client timestamps.
- Do not let a delegated tool silently expand scope.

## Decision authority

Every material decision records:

- decision owner
- required authority
- evidence
- options considered
- selected option
- dissent
- reversibility
- downstream effects

Consultants recommend unless the authority profile explicitly allows them to decide or mutate.

Consensus is not required. A qualified decision owner may choose among contested options when evidence and authority are sufficient.

The decision owner authors the effective selection or an authorized successor decision. AEDA may coordinate proposals and persist the decision through the adapter, but persistence does not make AEDA or the adapter the decision owner. A participant that authored or executed work cannot approve its own required independent verification. Native provider fields or comments count as decision evidence only when their actor and content satisfy the canonical decision and authority contracts.

## Failure and retry policy

- Retry transient technical failures within a bounded policy.
- Reconstruct provider state before retrying ambiguous writes.
- On resume, perform no delivery/claim side effect until a full or proven-complete incremental snapshot is reconciled and one `run.resume_generation` status/generation/version CAS publishes the new generation. Concurrent losers reconstruct the winner and do not retry stale intent.
- Do not treat a replacement registry snapshot, authority profile, or budget as active until the resume generation boundary; replacement budget accounting includes prior consumption.
- On closure, stop admitting assignment writes, drain or reconcile every in-flight effect, retire every active generation claim, and classify every non-terminal assignment before `run.close` atomically publishes status, event, disposition, and generation invalidation.
- Reconcile every ambiguous claim operation by its stable idempotency key before retry or takeover; a new key MUST NOT be used to escape uncertainty.
- Treat stale-fence and lease-loss responses as definitive for that request. Stop the old writer rather than retrying it.
- Use alternatives when they preserve scope and evidence quality.
- Stop after definitive authorization, quota, entitlement, or policy denial.
- Send exhausted or malformed work to a blocked/dead-letter disposition with a resumable record.

## Release and delivery

AEDA may coordinate release and delivery work autonomously, but actual production mutation requires explicit authority from the provider/host policy.

When production authority is unavailable:

- complete all eligible preparation and verification
- record the exact release artifact and evidence
- open one precise human gate
- resume from provider state after that gate is resolved

## Transparency

Human-facing status must disclose:

- authority profile or material constraints
- consultation tier and meaningful budget expansion
- external mutations
- human gates
- contested decisions
- residual risk
- execution economics grouped by exact observed concrete model, including unavailable telemetry and zero-delegation cases
- why AEDA continued, stopped, or escalated
