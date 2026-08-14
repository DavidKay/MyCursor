# AEDA Initial Capability Registry

Version: 1.1  
Status: Canonical v1 bootstrap seed

## Purpose

This is the canonical manual capability seed shipped with AEDA. It makes current A*A tools and specialist families deterministically discoverable before any runtime registration exists.

Load and normalize this seed using `AEDA Capability Manifest and Discovery Protocol.md`. This file is contract data, not an executable registry, orchestration engine, or provider adapter.

## Seed defaults

Unless an entry states otherwise:

- `schema_version`: `1`
- `version`: `1.0.0`
- `source.kind`: `manual`
- `source.path`: `.agents/skills/aeda/references/AEDA Initial Capability Registry.md`
- `source.contract_owner`: the entry's `capability_provider_id` unless explicitly set
- `source.seed_maintainer`: `tool.aeda`
- `source.registrar`: `aeda.initial-registry`
- `source.attestation`: `{ status: maintainer-mirrored, attested_by: null, contract_digest: null }`
- `source.mirror.seed_path`: `.agents/skills/aeda/references/AEDA Initial Capability Registry.md`
- declared availability: `available`
- observed health: `unknown`
- authority maximum: `recommend`
- external action ids: none
- platforms: provider-neutral
- specialist member version: `1.0.0`
- specialist member selector: `{ kind: agent-name, value: <member_id> }`
- specialist member authority maximum: `recommend`
- specialist member declared availability: `available`
- specialist member observed health: `unknown`
- specialist member independence: `{ can_review_own_work: false, requires_distinct_effective_instance: true, separation_tags: [] }`
- specialist member conflicts: `{ member_ids: [], actor_ids: [], conflict_keys: [] }`

For compactness, dotted keys expand to nested manifest fields and bare provider capability ids expand to capability objects with these defaults during normalization. In this manual seed, an entry's displayed `source.path` is legacy compact notation for `source.mirror.mirrored_source_path`; the normalized declaring `source.path` is always this seed file. A compact member expands `member_id` into the exact `agent-name` selector, resolves that name to exactly one `.agents/agents/*.md` frontmatter declaration, records the resolved path as `source.mirror.mirrored_source_path`, and inherits the family `contract_owner` and seed custody metadata. Zero or multiple matching frontmatter declarations reject that member.

Selectors are resolved only after a capability request succeeds. Callers request capability ids, never capability-provider ids or member names. A family may be returned by provider resolution, but dispatch is prohibited until the typed family selector chooses one eligible concrete member and the execution envelope records that member and a concrete effective instance.

## A*A tool manifests

```yaml
providers:
  - capability_provider_id: tool.aeda
    display_name: AEDA
    provider_kind: tool
    source.path: .agents/skills/aeda/SKILL.md
    selector: { kind: skill, value: .agents/skills/aeda/SKILL.md }
    capabilities:
      - { id: department.orchestration, intents: [orchestrate-feature, pursue-outcome, resume-run, reconcile-run] }

  - capability_provider_id: tool.aea
    display_name: AEA
    provider_kind: tool
    source.path: .agents/skills/aea/SKILL.md
    selector: { kind: skill, value: .agents/skills/aea/SKILL.md }
    capabilities:
      - { id: epic.decomposition, intents: [validate-epic, decompose-epic, orchestrate-stories] }

  - capability_provider_id: tool.apa
    display_name: APA
    provider_kind: tool
    source.path: .agents/skills/apa/SKILL.md
    selector: { kind: skill, value: .agents/skills/apa/SKILL.md }
    capabilities:
      - { id: planning.delivery, intents: [plan-delivery, phase-work, prepare-implementation-brief] }
      - { id: product.scope, intents: [clarify-scope, define-goals, define-non-goals] }

  - capability_provider_id: tool.aia
    display_name: AIA
    provider_kind: tool
    source.path: .agents/skills/aia/SKILL.md
    selector: { kind: skill, value: .agents/skills/aia/SKILL.md }
    capabilities:
      - { id: implementation.software, intents: [implement-change, refactor-code, coordinate-builders] }

  - capability_provider_id: tool.ava
    display_name: AVA
    provider_kind: tool
    source.path: .agents/skills/ava/SKILL.md
    selector: { kind: skill, value: .agents/skills/ava/SKILL.md }
    capabilities:
      - { id: verification.independent, intents: [review-change, challenge-evidence, run-council], independence: { can_review_own_work: false } }

  - capability_provider_id: tool.ata
    display_name: ATA
    provider_kind: tool
    source.path: .agents/skills/ata/SKILL.md
    selector: { kind: skill, value: .agents/skills/ata/SKILL.md }
    capabilities:
      - { id: testing.assurance, intents: [prepare-test-assurance-pack, plan-risk-coverage, handoff-to-test] }

  - capability_provider_id: tool.arca
    display_name: ARCA
    provider_kind: tool
    source.path: .agents/skills/arca/SKILL.md
    selector: { kind: skill, value: .agents/skills/arca/SKILL.md }
    capabilities:
      - { id: investigation.root-cause, intents: [investigate-failure, explain-system, rank-hypotheses] }

  - capability_provider_id: tool.aja
    display_name: AJA
    provider_kind: tool
    source.path: .agents/skills/aja/SKILL.md
    selector: { kind: skill, value: .agents/skills/aja/SKILL.md }
    capabilities:
      - { id: memory.project, intents: [update-project-memory, verify-project-memory] }

  - capability_provider_id: tool.ara
    display_name: ARA
    provider_kind: tool
    source.path: .agents/skills/ara/SKILL.md
    selector: { kind: skill, value: .agents/skills/ara/SKILL.md }
    capabilities:
      - { id: memory.remembrance, intents: [remember-temporarily, recall-remembrance, review-remembrance] }

  - capability_provider_id: tool.acea
    display_name: ACEA
    provider_kind: tool
    source.path: .agents/skills/acea/SKILL.md
    selector: { kind: skill, value: .agents/skills/acea/SKILL.md }
    capabilities:
      - { id: context.economy, intents: [trim-context, review-communication-economy] }

  - capability_provider_id: tool.aoa
    display_name: AOA
    provider_kind: tool
    source.path: .agents/skills/aoa/SKILL.md
    selector: { kind: skill, value: .agents/skills/aoa/SKILL.md }
    capabilities:
      - { id: platform.tool-onboarding, intents: [create-platform-tool, validate-platform-tool] }

  - capability_provider_id: tool.aca
    display_name: ACA
    provider_kind: tool
    source.path: .agents/skills/aca/SKILL.md
    selector: { kind: skill, value: .agents/skills/aca/SKILL.md }
    capabilities:
      - { id: platform.context-audit, intents: [audit-platform-context, trim-approved-context] }

  - capability_provider_id: tool.arra
    display_name: ARRA
    provider_kind: tool
    source.path: .agents/skills/arra/SKILL.md
    selector: { kind: skill, value: .agents/skills/arra/SKILL.md }
    capabilities:
      - { id: learning.retrospective, intents: [retrospect-completed-work, propose-platform-improvement] }

  - capability_provider_id: tool.asra
    display_name: ASRA
    provider_kind: tool
    source.path: .agents/skills/asra/SKILL.md
    selector: { kind: skill, value: .agents/skills/asra/SKILL.md }
    capabilities:
      - { id: architecture.boundary-refactoring, intents: [review-boundaries, plan-srp-refactor] }
```

## Specialist-family manifests

Family records keep registry size bounded while preserving deterministic member selection. Resolution returns the family capability provider, ordered eligible members for the exact capability and intent, rejected members with reasons, and one selected member. The registry applies the owning tool's versioned policy through the typed selector contract; it cannot dispatch a family id alone. Every family below uses `member_selection.mode: registry`, so selection completes in the registry response rather than remaining deferred.

### AEA architecture family

```yaml
capability_provider_id: specialist-family.aea.architecture
display_name: AEA Architecture Specialists
provider_kind: specialist-family
source.path: .agents/agents/
source.contract_owner: tool.aea
selector: { kind: agent-family, value: "name starts with aea-" }
member_selection:
  mode: registry
  contract_id: aeda.selector.aea.architecture.v1
  owner_capability_provider_id: tool.aea
  input_schema: SpecialistFamilySelectionInput
  output_schema: SpecialistFamilySelectionResult
  policy_path: .agents/skills/aea/references/AEA Specialist Selection Matrix.md
capabilities:
  - architecture.business-consultation
  - architecture.enterprise-consultation
  - architecture.solution-consultation
  - architecture.technical-consultation
  - business.outcome-definition
members:
  - { member_id: aea-senior-business-architect, capabilities: [{ id: architecture.business-consultation, intents: [validate-business-outcome] }, { id: business.outcome-definition, intents: [define-business-outcome] }] }
  - { member_id: aea-enterprise-architect, capabilities: [{ id: architecture.enterprise-consultation, intents: [validate-enterprise-fit] }] }
  - { member_id: aea-solution-architect, capabilities: [{ id: architecture.solution-consultation, intents: [shape-solution-boundaries] }] }
  - { member_id: aea-technical-architect, capabilities: [{ id: architecture.technical-consultation, intents: [validate-technical-feasibility] }] }
```

### APA planning family

```yaml
capability_provider_id: specialist-family.apa.planning
display_name: APA Planning Specialists
provider_kind: specialist-family
source.path: .agents/agents/
source.contract_owner: tool.apa
selector: { kind: agent-family, value: "name starts with apa-" }
member_selection:
  mode: registry
  contract_id: aeda.selector.apa.planning.v1
  owner_capability_provider_id: tool.apa
  input_schema: SpecialistFamilySelectionInput
  output_schema: SpecialistFamilySelectionResult
  policy_path: .agents/skills/apa/references/APA Specialist Selection Matrix.md
capabilities:
  - product.scope
  - planning.risk-test
  - planning.rollout-dependencies
  - delivery.technical-sequencing
  - release.readiness
members:
  - { member_id: apa-product-scope-planner, capabilities: [{ id: product.scope, intents: [clarify-product-scope] }] }
  - { member_id: apa-risk-test-planner, capabilities: [{ id: planning.risk-test, intents: [plan-risk-and-testing] }] }
  - { member_id: apa-rollout-dependency-planner, capabilities: [{ id: planning.rollout-dependencies, intents: [plan-rollout-dependencies] }, { id: release.readiness, intents: [plan-release-readiness] }] }
  - { member_id: apa-technical-sequencing-planner, capabilities: [{ id: delivery.technical-sequencing, intents: [sequence-implementation] }] }
```

### AIA implementation family

```yaml
capability_provider_id: specialist-family.aia.implementation
display_name: AIA Implementation Specialists
provider_kind: specialist-family
source.path: .agents/agents/
source.contract_owner: tool.aia
selector: { kind: agent-family, value: "name starts with aia-" }
member_selection:
  mode: registry
  contract_id: aeda.selector.aia.implementation.v1
  owner_capability_provider_id: tool.aia
  input_schema: SpecialistFamilySelectionInput
  output_schema: SpecialistFamilySelectionResult
  policy_path: .agents/skills/aia/references/AIA Specialist Selection Matrix.md
capabilities:
  - requirements.scope-analysis
  - architecture.solution-consultation
  - delivery.technical-sequencing
  - implementation.backend
  - implementation.frontend-ux
  - implementation.api-contracts
  - implementation.data-persistence
  - implementation.integration-messaging
  - security.authentication-authorization
  - configuration.environment-runtime
  - implementation.composition
  - implementation.async-concurrency
  - reliability.resilience
  - operability.observability-diagnostics
  - testing.automation
  - implementation.refactoring
  - performance.scalability
  - security.trust-boundaries
  - security.sensitive-data
  - compatibility.contract-evolution
  - documentation.developer-experience
  - delivery.build-ci-tooling
  - runtime.cross-platform
  - domain.workflow-invariants
  - release.readiness
members:
  - { member_id: aia-requirements-and-scope-analyst, capabilities: [{ id: requirements.scope-analysis, intents: [analyze-requirements-scope] }] }
  - { member_id: aia-solution-designer-and-architect, capabilities: [{ id: architecture.solution-consultation, intents: [shape-solution-design] }] }
  - { member_id: aia-task-decomposer-and-delivery-sequencer, capabilities: [{ id: delivery.technical-sequencing, intents: [sequence-implementation] }] }
  - { member_id: aia-backend-implementation-engineer, capabilities: [{ id: implementation.backend, intents: [implement-backend] }] }
  - { member_id: aia-frontend-and-ux-implementation-engineer, capabilities: [{ id: implementation.frontend-ux, intents: [implement-frontend-ux] }] }
  - { member_id: aia-api-and-contract-implementation-engineer, capabilities: [{ id: implementation.api-contracts, intents: [implement-api-contracts] }] }
  - { member_id: aia-data-and-persistence-implementation-engineer, capabilities: [{ id: implementation.data-persistence, intents: [implement-data-persistence] }] }
  - { member_id: aia-integration-and-messaging-engineer, capabilities: [{ id: implementation.integration-messaging, intents: [implement-integration-messaging] }] }
  - { member_id: aia-authentication-and-access-control-engineer, capabilities: [{ id: security.authentication-authorization, intents: [implement-authentication-authorization] }] }
  - { member_id: aia-configuration-and-environment-engineer, capabilities: [{ id: configuration.environment-runtime, intents: [configure-environment-runtime] }] }
  - { member_id: aia-dependency-injection-and-composition-engineer, capabilities: [{ id: implementation.composition, intents: [compose-dependencies] }] }
  - { member_id: aia-async-concurrency-and-cancellation-engineer, capabilities: [{ id: implementation.async-concurrency, intents: [implement-async-concurrency] }] }
  - { member_id: aia-error-handling-and-resilience-engineer, capabilities: [{ id: reliability.resilience, intents: [implement-resilience] }] }
  - { member_id: aia-observability-and-diagnostics-engineer, capabilities: [{ id: operability.observability-diagnostics, intents: [implement-observability-diagnostics] }] }
  - { member_id: aia-test-strategy-and-automation-engineer, capabilities: [{ id: testing.automation, intents: [design-test-automation] }] }
  - { member_id: aia-refactoring-and-code-quality-engineer, capabilities: [{ id: implementation.refactoring, intents: [refactor-code-quality] }] }
  - { member_id: aia-performance-and-scalability-engineer, capabilities: [{ id: performance.scalability, intents: [optimize-performance-scalability] }] }
  - { member_id: aia-security-hardening-engineer, capabilities: [{ id: security.trust-boundaries, intents: [harden-trust-boundaries] }, { id: security.sensitive-data, intents: [protect-sensitive-data] }] }
  - { member_id: aia-backward-compatibility-and-migration-engineer, capabilities: [{ id: compatibility.contract-evolution, intents: [preserve-backward-compatibility] }] }
  - { member_id: aia-documentation-and-developer-experience-engineer, capabilities: [{ id: documentation.developer-experience, intents: [improve-developer-experience] }] }
  - { member_id: aia-build-ci-and-tooling-engineer, capabilities: [{ id: delivery.build-ci-tooling, intents: [implement-build-ci-tooling] }] }
  - { member_id: aia-cross-platform-and-runtime-behaviour-engineer, capabilities: [{ id: runtime.cross-platform, intents: [implement-cross-platform-runtime] }] }
  - { member_id: aia-domain-workflow-and-invariants-engineer, capabilities: [{ id: domain.workflow-invariants, intents: [preserve-domain-invariants] }] }
  - { member_id: aia-release-readiness-and-change-safety-engineer, capabilities: [{ id: release.readiness, intents: [prepare-release-readiness] }] }
```

### AVA verification family

```yaml
capability_provider_id: specialist-family.ava.verification
display_name: AVA Verification Specialists
provider_kind: specialist-family
source.path: .agents/agents/
source.contract_owner: tool.ava
selector: { kind: agent-family, value: "name starts with ava-" }
member_selection:
  mode: registry
  contract_id: aeda.selector.ava.verification.v1
  owner_capability_provider_id: tool.ava
  input_schema: SpecialistFamilySelectionInput
  output_schema: SpecialistFamilySelectionResult
  policy_path: .agents/skills/ava/references/AVA Specialist Selection Matrix.md
capabilities:
  - verification.design-cohesion
  - architecture.boundaries-review
  - verification.composition
  - verification.encapsulation
  - verification.contracts
  - verification.code-quality
  - verification.correctness
  - verification.state-transitions
  - verification.failure-paths
  - verification.resource-lifetime
  - verification.concurrency
  - verification.async-cancellation
  - security.trust-boundaries
  - security.authentication-authorization
  - security.sensitive-data
  - security.input-validation
  - domain.workflow-invariants
  - verification.transaction-consistency
  - configuration.environment-runtime
  - compatibility.contract-evolution
  - operability.observability-diagnostics
  - performance.scalability
  - verification.test-quality
  - runtime.cross-platform
members:
  - { member_id: ava-responsibility-and-cohesion-reviewer, capabilities: [{ id: verification.design-cohesion, intents: [review-design-cohesion] }] }
  - { member_id: ava-architecture-and-boundaries-reviewer, capabilities: [{ id: architecture.boundaries-review, intents: [review-architecture-boundaries] }] }
  - { member_id: ava-dependency-injection-and-composition-reviewer, capabilities: [{ id: verification.composition, intents: [review-dependency-composition] }] }
  - { member_id: ava-abstractions-and-encapsulation-reviewer, capabilities: [{ id: verification.encapsulation, intents: [review-encapsulation] }] }
  - { member_id: ava-api-and-contract-design-reviewer, capabilities: [{ id: verification.contracts, intents: [review-api-contracts] }] }
  - { member_id: ava-anti-patterns-and-code-smells-reviewer, capabilities: [{ id: verification.code-quality, intents: [review-code-quality] }] }
  - { member_id: ava-correctness-and-logic-reviewer, capabilities: [{ id: verification.correctness, intents: [review-correctness] }] }
  - { member_id: ava-edge-cases-and-state-transitions-reviewer, capabilities: [{ id: verification.state-transitions, intents: [review-state-transitions] }] }
  - { member_id: ava-error-handling-and-failure-paths-reviewer, capabilities: [{ id: verification.failure-paths, intents: [review-failure-paths] }] }
  - { member_id: ava-resource-lifetime-and-disposal-reviewer, capabilities: [{ id: verification.resource-lifetime, intents: [review-resource-lifetime] }] }
  - { member_id: ava-thread-safety-and-concurrency-reviewer, capabilities: [{ id: verification.concurrency, intents: [review-thread-safety] }] }
  - { member_id: ava-async-and-cancellation-reviewer, capabilities: [{ id: verification.async-cancellation, intents: [review-async-cancellation] }] }
  - { member_id: ava-security-and-trust-boundaries-reviewer, capabilities: [{ id: security.trust-boundaries, intents: [review-trust-boundaries] }] }
  - { member_id: ava-authentication-and-authorisation-reviewer, capabilities: [{ id: security.authentication-authorization, intents: [review-authentication-authorization] }] }
  - { member_id: ava-secrets-sensitive-data-and-telemetry-exposure-reviewer, capabilities: [{ id: security.sensitive-data, intents: [review-sensitive-data-exposure] }] }
  - { member_id: ava-input-handling-and-validation-reviewer, capabilities: [{ id: security.input-validation, intents: [review-input-validation] }] }
  - { member_id: ava-domain-integrity-and-invariants-reviewer, capabilities: [{ id: domain.workflow-invariants, intents: [review-domain-invariants] }] }
  - { member_id: ava-persistence-and-transaction-consistency-reviewer, capabilities: [{ id: verification.transaction-consistency, intents: [review-transaction-consistency] }] }
  - { member_id: ava-configuration-and-hot-reload-safety-reviewer, capabilities: [{ id: configuration.environment-runtime, intents: [review-configuration-safety] }] }
  - { member_id: ava-backward-compatibility-and-contract-evolution-reviewer, capabilities: [{ id: compatibility.contract-evolution, intents: [review-contract-compatibility] }] }
  - { member_id: ava-observability-and-diagnostics-reviewer, capabilities: [{ id: operability.observability-diagnostics, intents: [review-observability-diagnostics] }] }
  - { member_id: ava-performance-and-scalability-reviewer, capabilities: [{ id: performance.scalability, intents: [review-performance-scalability] }] }
  - { member_id: ava-test-quality-and-coverage-reviewer, capabilities: [{ id: verification.test-quality, intents: [review-test-quality] }] }
  - { member_id: ava-cross-platform-and-environment-assumptions-reviewer, capabilities: [{ id: runtime.cross-platform, intents: [review-cross-platform-assumptions] }] }
```

### Memory and remembrance families

```yaml
- capability_provider_id: specialist-family.aja.memory
  display_name: AJA Memory Specialists
  provider_kind: specialist-family
  source.path: .agents/agents/aja-memory-journal-agent.md
  source.contract_owner: tool.aja
  selector: { kind: agent-family, value: "name starts with aja-" }
  member_selection:
    mode: registry
    contract_id: aeda.selector.aja.memory.v1
    owner_capability_provider_id: tool.aja
    input_schema: SpecialistFamilySelectionInput
    output_schema: SpecialistFamilySelectionResult
  capabilities: [memory.project]
  members:
    - { member_id: aja-memory-journal-agent, capabilities: [{ id: memory.project, intents: [update-project-memory, verify-project-memory] }] }

- capability_provider_id: specialist-family.ara.remembrance
  display_name: ARA Remembrance Specialists
  provider_kind: specialist-family
  source.path: .agents/agents/ara-remembrance-reviewer.md
  source.contract_owner: tool.ara
  selector: { kind: agent-family, value: "name starts with ara-" }
  member_selection:
    mode: registry
    contract_id: aeda.selector.ara.remembrance.v1
    owner_capability_provider_id: tool.ara
    input_schema: SpecialistFamilySelectionInput
    output_schema: SpecialistFamilySelectionResult
  capabilities: [memory.remembrance-review]
  members:
    - { member_id: ara-remembrance-reviewer, capabilities: [{ id: memory.remembrance-review, intents: [review-remembrance] }] }
```

No dedicated AEDA specialist family exists in v1. ACA, ACEA, AOA, ARCA, ARRA, ASRA, and ATA also have no shipped dedicated specialist family in this registry.

## Explicitly unavailable capability manifests

These entries prevent an adjacent capability provider from being mistaken for a capability that the current platform does not supply.

```yaml
unavailable:
  - capability_provider_id: unavailable.product-signal-triage
    display_name: Product Signal Triage — unavailable
    provider_kind: unavailable
    source.path: .agents/skills/aeda/references/AEDA Initial Capability Registry.md
    selector: { kind: none, value: null }
    availability: { status: unavailable, reason: No product-signal ingestion or triage provider is shipped in AEDA v1. }
    capabilities: [product.signal-triage]

  - capability_provider_id: unavailable.portfolio-prioritization
    display_name: Portfolio Prioritization — unavailable
    provider_kind: unavailable
    source.path: .agents/skills/aeda/references/AEDA Initial Capability Registry.md
    selector: { kind: none, value: null }
    availability: { status: unavailable, reason: No portfolio authority or prioritization provider is shipped in AEDA v1. }
    capabilities: [portfolio.prioritization]

  - capability_provider_id: unavailable.release-management
    display_name: Release Management — unavailable
    provider_kind: unavailable
    source.path: .agents/skills/aeda/references/AEDA Initial Capability Registry.md
    selector: { kind: none, value: null }
    availability: { status: unavailable, reason: Release-readiness advice exists, but no release execution or management provider is shipped in AEDA v1. }
    capabilities: [release.management]

  - capability_provider_id: unavailable.customer-outcome-validation
    display_name: Customer Outcome Validation — unavailable
    provider_kind: unavailable
    source.path: .agents/skills/aeda/references/AEDA Initial Capability Registry.md
    selector: { kind: none, value: null }
    availability: { status: unavailable, reason: Business outcome definition exists, but no customer telemetry or outcome-validation provider is shipped in AEDA v1. }
    capabilities: [customer.outcome-validation]
```

Product scope is available through APA, and business outcome definition is available through AEA architecture consultation. Neither is a substitute for signal triage, portfolio prioritization, or measured customer-outcome validation.

Linear direct mention is the initial test entry only. Linear is an operational-provider candidate, not a capability provider in this seed, and this registry makes no Linear runtime or adapter claim.
