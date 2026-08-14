# AEDA Capability Manifest and Discovery Protocol

Version: 1.2  
Status: Canonical v1

## Purpose

AEDA coordinates tools and agents through capabilities rather than O(n) peer relationships. Participants know how to request expertise; the registry and broker know which concrete providers can satisfy it.

This document defines the registry contract. The canonical bootstrap seed for the repository is `AEDA Initial Capability Registry.md`.

## Registry ownership and boundaries

These registry-specific rules refine the canonical responsibility matrix in `AEDA Ownership and Mutation Boundaries.md`.

- AEDA owns the normalized capability-registry view and immutable registry snapshot used by each department run.
- `source.contract_owner` owns the truthfulness, versioning, authority ceiling, capabilities, member contracts, and selector policy of a manifest. Contract ownership is semantic authority; it is not inferred from the file location, registrar, or persister.
- `source.seed_maintainer` has file custody for a manual seed or mirror and may keep it synchronized, but cannot attest for the contract owner, acquire the provider id, raise authority, or resolve a conflicting owner claim. AEDA maintainers are the seed maintainers for the shipped initial registry.
- Operational provider adapters may contribute observed health and transient reachability evidence. They do not own capability definitions and must not silently add authority.
- A registry record describes discoverability, not execution. Registration does not prove that an executable engine, provider adapter, credential, or runtime is present.
- The registry contains capability-provider ids, capability ids, and selectors. Participants continue to request capability ids and must not depend on named peers.
- A registrar or adapter persists/submits registry input only; persistence does not make it the manifest owner, routing decision owner, or policy authority.
- Owner-authored frontmatter and authenticated registration MUST carry an owner attestation over the normalized contract digest. Manual seed records carry explicit mirror provenance and MUST NOT claim owner attestation unless the named owner actually supplied it.

## Capability taxonomy

Capability ids use stable lowercase dotted names. Core and cross-cutting ids include:

- `product.signal-triage`
- `product.scope`
- `portfolio.prioritization`
- `epic.decomposition`
- `planning.delivery`
- `architecture.solution-consultation`
- `implementation.software`
- `implementation.api-contracts`
- `implementation.data-persistence`
- `implementation.integration-messaging`
- `verification.independent`
- `verification.contracts`
- `testing.assurance`
- `investigation.root-cause`
- `security.authentication-authorization`
- `security.trust-boundaries`
- `security.sensitive-data`
- `performance.scalability`
- `operability.observability-diagnostics`
- `configuration.environment-runtime`
- `domain.workflow-invariants`
- `compatibility.contract-evolution`
- `release.readiness`
- `release.management`
- `customer.outcome-validation`
- `memory.project`
- `memory.remembrance`
- `context.economy`
- `platform.tool-onboarding`
- `platform.context-audit`
- `learning.retrospective`
- `architecture.boundary-refactoring`

The taxonomy may grow without editing every participant. New capabilities should define clear boundaries and avoid synonyms for an existing capability.

## Capability manifest

```yaml
capability_manifest:
  schema_version: 1
  capability_provider_id:
  display_name:
  version:
  provider_kind: tool | specialist-family | external | unavailable
  source:
    kind: frontmatter | manual | registration
    path:
    contract_owner:
    seed_maintainer:
    registrar:
    attestation:
      status: owner-attested | maintainer-mirrored
      attested_by:
      contract_digest:
    mirror:
      seed_path:
      mirrored_source_path:
      mirrored_source_selector:
  selector:
    kind: skill | agent-family | external | none
    value:
  member_selection:
    mode: registry | owning-tool
    selector_contract:
      contract_id:
      owner_capability_provider_id:
      input_schema: SpecialistFamilySelectionInput
      output_schema: SpecialistFamilySelectionResult
      policy_path:
  capabilities:
    - id:
      intents: []
      description:
      use_when: []
      do_not_use_when: []
      required_inputs: []
      optional_inputs: []
      outputs: []
      evidence_requirements: []
      authority:
        maximum: recommend | decide | mutate
        external_action_ids: []
      consultation_modes: []
      independence:
        can_review_own_work: false
      economics:
        relative_cost:
        expected_duration:
        max_concurrency:
      availability:
        status: available | unavailable
        reason:
        expires_at:
      platforms: []
      tags: []
  members: []
```

`capability_provider_id` is a stable registry identity, not a concrete peer call or operational state provider. Existing ids such as `tool.aia` and `specialist-family.aia.implementation` retain their values. `selector` is interpreted only after provider resolution. `members` and `member_selection` are REQUIRED only for `provider_kind: specialist-family` and forbidden for other kinds. `provider_kind: unavailable` and `selector.kind: none` are required for explicit capability gaps. Field types, identity grammar, compatibility, and compact conformance examples are normative in `AEDA Core Record Schemas.md`.

### Specialist-family member contract

A specialist family is not dispatchable until one concrete member is selected. Every normalized family member conforms to `SpecialistFamilyMember`:

```yaml
SpecialistFamilyMember:
  member_id:
  version:
  selector: {kind: agent-name | agent-path | external, value: string}
  capabilities:
    - id:
      intents: []
  authority: {maximum: recommend | decide | mutate, external_action_ids: []}
  availability: {status: available | unavailable, reason: string?, expires_at: timestamp?}
  independence:
    can_review_own_work: false
    requires_distinct_effective_instance: true
    separation_tags: []
  conflicts:
    member_ids: []
    actor_ids: []
    conflict_keys: []
  source:
    kind: frontmatter | manual | registration
    path:
    contract_owner:
    seed_maintainer:
    registrar:
    attestation: {status: owner-attested | maintainer-mirrored, attested_by: string?, contract_digest: string?}
    mirror: {seed_path: string?, mirrored_source_path: string?, mirrored_source_selector: string?}
```

Member ids are immutable, globally unambiguous specialist identities and retain the existing values such as `aia-api-and-contract-implementation-engineer`. A member capability is an exact `(capability id, allowed intents)` pair; a family-level capability does not make every member eligible. The member authority maximum may be narrower than the family capability maximum and can never widen it. Manual-seed compact forms MUST normalize every omitted member default before validation.

`member_selection.mode: registry` means the broker applies the canonical ranking and returns one selected member. `mode: owning-tool` means the registry returns ordered eligible members and a typed `SpecialistFamilySelectionInput`; the named owner returns `SpecialistFamilySelectionResult`. Until that result is validated, selection is `deferred` and dispatch is forbidden. An owning tool may reorder only the supplied eligible members according to its versioned policy; it cannot add a member, alter eligibility, broaden authority, or waive independence/conflict failures.

Static A*A frontmatter or the canonical manual seed may define manifests. Dynamic runtimes may register manifests and overlay observed health, concurrency, and provider-specific data without mutating the static source.

## Deterministic bootstrap lifecycle

AEDA must bootstrap a registry before its first capability lookup in a run:

1. Read `AEDA Initial Capability Registry.md`.
2. Enumerate `.agents/skills/*/SKILL.md` and `.agents/agents/*.md` in normalized, case-insensitive path order.
3. Extract only explicit `aeda_capability_manifest` frontmatter blocks. Do not infer capabilities from prose descriptions, filenames, or tool popularity.
4. Convert manual and frontmatter records to the manifest schema, normalize ids to lowercase, normalize repository paths to `/`, expand compact member defaults, resolve every `agent-name` selector to exactly one frontmatter `name`, and validate every required field.
5. Merge records using the ownership, collision, and version rules below.
6. Overlay non-expired runtime registration and health records when a host supplies them.
7. Sort capability providers by `capability_provider_id`, sort each capability list by capability id, sort family members by `member_id` before digesting, and publish an immutable `registry_snapshot` with a content digest.
8. Bind the snapshot id to the department run. A resumed run may adopt a newer snapshot only after recording the old and new ids and reconciling changed routes.

Bootstrap is fail-closed per record: reject and report an invalid or colliding record, but retain valid unrelated records. AEDA must not claim deterministic discovery if the canonical seed cannot be loaded or if a collision affects a requested capability.

### Frontmatter seed contract

A tool or specialist may opt into self-registration with:

```yaml
aeda_capability_manifest:
  schema_version: 1
  capability_provider_id: tool.example
  display_name: Example Tool
  version: 1.0.0
  provider_kind: tool
  capabilities:
    - id: example.capability
      intents: [perform-example]
  selector:
    kind: skill
    value: .agents/skills/example/SKILL.md
```

Frontmatter extraction sets `source.path` to the declaring file and `source.registrar` to the frontmatter bootstrapper. It MUST NOT infer contract ownership merely from the path. The block MUST name `source.contract_owner` and include `source.attestation.status: owner-attested`, `attested_by` equal to that owner (or an authenticated delegated signer), and a digest of the normalized contract excluding source-custody fields. Existing A*A artifacts without this block remain discoverable through explicitly marked manual mirrors.

### Deterministic seed-to-frontmatter migration

Migration from the shipped manual seed to provider-owned frontmatter follows this algorithm:

1. Match only on the unchanged `capability_provider_id`; for family members also match the unchanged `member_id`. Migration never allocates replacement ids.
2. Validate that the frontmatter `contract_owner` equals the seed mirror's named contract owner and verify the owner attestation and normalized digest.
3. If normalized contract content and versions are identical, accept frontmatter as the authoritative declaration and retain the seed entry as `maintainer-mirrored` provenance. Equal content is idempotent, not a collision.
4. If contract content differs, require a strictly higher manifest version and, for each changed member, a strictly higher member version. An equal/lower-version difference is an unresolved collision.
5. Publish the owner-authored record only in a new registry snapshot. Historical snapshots and assignment routes remain unchanged.
6. A seed maintainer may update or remove the redundant mirror after the authoritative frontmatter is published, but the registry retains source-transition provenance. The maintainer cannot rewrite the owner-authored content.

Migration fails closed per affected provider/member. It never chooses by filesystem order, timestamp, or seed custody and never silently merges conflicting fields.

## Registry lifecycle semantics

### Registration

- A registration supplies a complete, valid manifest, `contract_owner`, and owner attestation.
- Repeating the same `capability_provider_id`, version, contract owner, and content digest is idempotent.
- A new capability provider becomes visible only in the next published snapshot.
- Registration cannot replace another contract owner's capability-provider id or increase authority beyond the manifest.

### Update

- Updates are full manifest replacements, not ambiguous partial merges.
- An update must name the expected registry revision and use a strictly higher semantic capability-provider version when contract content changes.
- Concurrent revision mismatch returns `conflict`; the caller must re-read before retrying.
- Health-only changes use health reporting and do not increment the capability-provider contract version.

### Removal

- Removal requires the capability-provider id, expected revision, contract owner (or an explicitly authorized registry-maintenance role), reason, and effective time.
- Removal writes a tombstone so stale dynamic records cannot reappear within the same registry lifecycle.
- In-flight assignments keep their recorded capability provider and snapshot for reconciliation; new resolutions exclude the removed capability provider.
- Durable removal of a static capability provider requires deleting or updating its owning frontmatter/manual seed. A per-run tombstone is not a claim of persistent storage.

### Health and availability

- Declared availability is contract data: `available` or `unavailable`.
- Observed health is an overlay: `healthy`, `degraded`, `unhealthy`, or `unknown`, with `observed_at`, `expires_at`, and evidence.
- Expired health becomes `unknown`; it never deletes a manifest.
- `unavailable` capability providers are never selected. `unhealthy` capability providers are excluded from new assignments. `degraded` or `unknown` capability providers may be selected only when the request permits it and the selection rationale records the risk.
- An operational provider adapter may report capability-provider health but cannot change capability ids, authority, ownership, or version precedence.
- Family and member health are distinct overlays. A family `unhealthy` excludes every member. A member `unhealthy` excludes only that member. `degraded` or `unknown` at either level is selectable only when the request permits it and the risk is recorded. A healthy member never overrides an unavailable/unhealthy family, and member health never changes contract fields.
- A family with no eligible healthy/permitted member is not selectable even when its declared availability is `available`; the resolution records `no_eligible_member`.

## Lookup and mutation port

The provider-neutral `CapabilityRegistryPort` contract is:

```yaml
CapabilityRegistryPort:
  bootstrap:
    input: [run_id, static_seed_paths, runtime_records]
    output: registry_snapshot
  get_capability_provider:
    input: [snapshot_id, capability_provider_id]
    output: capability_provider | not_found
  list_capability_providers:
    input: [snapshot_id, capability_id?, provider_kind?, availability?]
    output: capability_providers
  resolve:
    input: [snapshot_id, capability_request]
    output: resolution
  complete_member_selection:
    input: [snapshot_id, capability_request, family_resolution, specialist_family_selection_result]
    output: completed_resolution | invalid | stale_snapshot | selector_conflict
  register:
    input: [manifest, source_owner]
    output: accepted | unchanged | invalid | collision
  update:
    input: [manifest, source_owner, expected_revision]
    output: accepted | unchanged | invalid | collision | conflict
  remove:
    input: [capability_provider_id, source_owner, expected_revision, reason, effective_at]
    output: accepted | not_found | owner_mismatch | conflict
  report_health:
    input: [capability_provider_id, member_id?, status, observed_at, expires_at, evidence]
    output: accepted | not_found | invalid
```

`registry_snapshot` contains `schema_version`, `snapshot_id`, `created_at`, `content_digest`, accepted capability-provider ids, rejected-record diagnostics, and tombstones. `resolution` contains the exact requested capability id, ordered provider candidates, rejected candidates with reasons, selected capability-provider id when any, ordered eligible family members, rejected members, member-selection status, selected member when completed, and snapshot id. `complete_member_selection` accepts only a typed result from the selector contract named in the resolution and cannot alter the eligible set. The complete field contracts are in `AEDA Core Record Schemas.md`.

This is a doctrine-level port, not an assertion that AEDA v1 ships an executable registry service.

## Collision and version precedence

1. A `capability_provider_id` has one `contract_owner`. `source.registrar` and `source.seed_maintainer` record submission and custody only. A different contract owner claiming the id is a collision and neither claimant may silently replace the established owner.
2. For the same contract owner and capability-provider id, the highest valid semantic manifest `version` wins.
3. At the same version and owner, owner-attested `registration` and `frontmatter` outrank an identical maintainer mirror. Different content at the same version is a collision; source kind never silently resolves it.
4. Equal-precedence records with different content digests are an unresolved collision and are rejected.
5. Runtime health overlays static availability only under the health rules; they never win contract-field precedence.
6. A higher manifest schema version unsupported by the current contract is rejected, not downgraded.
7. Member identity collisions are evaluated independently of family collisions. The same `member_id` under two families, two selectors for the same member/version, or equal-version member records with different digests reject the affected family member and make the family non-routable for capabilities that have no other eligible member.
8. A changed member contract requires both a strictly higher member `version` and a strictly higher containing family manifest `version`. Removing a member follows family versioning and does not rewrite historical routes.
9. Ties in provider routing are ordered by exact intent fit, authority and independence fit, health, relative cost, expected duration, then lexical `capability_provider_id`. Historical effectiveness may be inserted before lexical order only when trustworthy comparable telemetry exists.
10. Eligible family members are ordered by exact capability-and-intent fit, authority fit, deterministic independence/conflict result, effective family/member health, then lexical `member_id`, unless a validated owning-tool selector contract supplies a complete ordering of that same eligible set.

The registry must report collisions and rejected records. It must not select a winner based on filesystem enumeration order.

## Capability request

```yaml
capability_request:
  schema_version: 1
  request_id:
  run_id:
  work_id:
  assignment_id:
  capability_id:
  intent:
  subject:
  question:
  expected_output:
  evidence_required: []
  evidence_supplied_refs: []
  independence: advisory | independent | none
  independence_context:
    author_actor_ids: []
    executor_actor_ids: []
    prior_member_ids: []
    prior_effective_instance_ids: []
    required_separation_tags: []
  requested_authority: recommend | decide | mutate
  budget:
    max_candidates:
    max_participants:
    deadline:
  constraints: []
  requested_at:
```

Requests should describe the needed outcome, not merely say "review this" when the required perspective or decision can be made explicit.

## Discovery modes

### Deterministic routing

Use when one capability provider is the obvious qualified owner and no independence or diversity requirement exists.

### Brokered selection

Use when several providers can satisfy the request. Rank by:

- capability and intent fit
- evidence and platform compatibility
- authority
- independence
- availability and concurrency
- cost and deadline
- historical effectiveness when trustworthy telemetry exists

### Bounded open call

Use for novel or high-uncertainty work where a fixed route may miss useful perspectives. Qualified providers return a compact participation offer:

```yaml
participation_offer:
  request_id:
  capability_provider_id:
  fit:
  proposed_perspective:
  evidence_needed:
  expected_output:
  cost:
  duration:
  conflicts_or_independence_limits: []
```

The broker selects within the stated budget. Do not accept every offer.

## Consultation council formation

Use AVA's council economics as the precedent:

1. Set a risk/uncertainty tier.
2. Select the minimum set of materially distinct perspectives.
3. Give participants the same question and relevant evidence.
4. Require independent proposals before synthesis.
5. Use structured responses:
   - `support`
   - `challenge`
   - `contextualise`
   - `defer`
   - `jointly-own`
   - `merge`
   - `withdraw`
6. Stop adding participants or waves when no material non-duplicate signal appears.
7. Consolidate proposals, evidence, dissent, ownership, and decision requirements.

Councils are not limited to verification. They may deliberate on product scope, architecture, planning, release, or operational decisions.

## Selection safeguards

- Do not let an author select only agreeable reviewers.
- Enforce separate instances for independent review.
- Detect recursive requests and repeated equivalent consultations.
- Apply request TTLs, delegation-depth limits, and participant caps.
- Prefer capability fit over agent popularity.
- Treat self-declared expertise as metadata, not proof.
- Record why providers were selected or rejected.
- For a specialist family, record why every member was eligible or rejected and never dispatch the family id alone.
- For `independent` requests, reject members whose metadata conflicts with the author/executor context. A selected member requiring a distinct effective instance remains dispatch-ineligible until the execution envelope names a fresh `effective_instance_id` not present in `prior_effective_instance_ids`.

## Discovery failure

If no capability provider matches:

1. Broaden only non-essential constraints.
2. Search adjacent capability ids only when the registry declares the relationship and the request permits broadening.
3. Ask whether a bounded generalist consultation is acceptable.
4. Escalate with the missing capability, required evidence, registry snapshot id, and impact.

Do not silently assign specialized authority to an unqualified capability provider.

## Coupling rule

Tools may document important capability relationships, but must not require named peers when a capability contract is sufficient.

The registry changes when providers are added, removed, or renamed. Existing participants should continue to issue the same stable capability requests.

The canonical initial registry deliberately records known product-signal, portfolio-prioritization, release-management, and customer-outcome-validation gaps as unavailable. AEDA must surface those gaps instead of inventing providers or treating adjacent engineering capabilities as equivalent.
