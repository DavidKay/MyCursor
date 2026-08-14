# 2026-08-13 — Add and stabilize AEDA department orchestration contracts

## Date

2026-08-13

## Status

Accepted — contract/static baseline stabilized

## Affected areas

- `/docs/memory/areas/platform-tooling.md`

## Intent

Add an opt-in A*A control-plane tool for autonomous, provider-backed engineering department orchestration, then stabilize its provider-neutral v1 contract baseline without loading department doctrine into ordinary focused tasks or coupling every A*A tool directly to every other tool.

## What changed

- Added the `aeda` skill with provider-neutral participation, capability discovery, work/event, authority/budget, provider adapter, ownership, schema, output, and conformance contracts.
- Added thin `/aeda-orchestrate`, `/aeda-resume`, and `/aeda-status` commands.
- Added an intelligently applied `aeda.mdc` routing rule.
- Updated platform documentation and platform-tooling memory.
- Resolved AVA findings `AVA-F-AEDA-001` through `AVA-F-AEDA-006` in the pre-engine contract baseline.
- Stabilized deterministic capability-registry bootstrap and typed specialist-family selection; canonical record schemas and complete provider reconstruction; atomic claims, fencing, assignment reporting, lifecycle, resume, closure, and fork publication; checkpoint versus terminal handoffs; semantic ownership and mutation boundaries; and normalized-only adapter requests with adapter-private provider translation.
- Added a typed, machine-readable conformance pack and evidence-report schema with explicit profile certification limits; the execution-economics extension increased it from 76 to 81 canonical scenarios.
- Added the execution-economics reporting contract: an immutable per-invocation usage ledger, exact observed concrete model ids, explicit unavailable model/token/cost fields, model-grouped run aggregates, and separate wall-clock versus cumulative execution time.
- Made execution economics mandatory in every AEDA status and closure output, including read-only, zero-delegation, and unavailable-telemetry cases.

## Why it changed

Existing A*A tools coordinate structured delivery well, but they normally run synchronously and know little about capabilities outside their own doctrine. AEDA provides an outer department loop for feature/outcome discovery and reconciliation plus an adaptive delivery loop where tools may request consultations and delegate bounded work asynchronously.

## Files, modules, or boundaries affected

- `.agents/skills/aeda/`
- `.agents/skills/aeda/references/aeda-conformance-scenarios.json`
- `.agents/skills/aeda/references/aeda-conformance-scenarios.schema.json`
- `.agents/skills/aeda/references/aeda-conformance-report.schema.json`
- `.agents/skills/aeda/references/AEDA Execution Economics and Reporting.md`
- `.agents/skills/aeda/references/AEDA Output Template.md`
- `.agents/skills/aeda/references/AEDA Core Record Schemas.md`
- `.agents/skills/aeda/references/AEDA Provider Adapter Contract.md`
- `.agents/skills/aeda/references/AEDA Authority Budget and Autonomy Policy.md`
- `.agents/commands/aeda-orchestrate.md`
- `.agents/commands/aeda-resume.md`
- `.agents/commands/aeda-status.md`
- `.agents/rules/aeda.mdc`
- `.cursor-plugin/plugin.json`
- `.cursor-plugin/marketplace.json`
- `docs/a-star-a-platform/index.md`
- `docs/a-star-a-platform/overview.md`
- `docs/memory/areas/platform-tooling.md`

## Behaviour notes

AEDA activates only when explicitly invoked or when department-level autonomous orchestration is requested. It can orchestrate a named feature, pursue an outcome by discovering work, or resume/reconcile provider-backed state.

Managed tools receive a compact department participation envelope and can request capabilities or consultation without knowing concrete peer names. The active provider is the operational source of truth in v1. AEDA progresses autonomously within requested scope and available permissions, opening a human gate only for genuine authority, policy, irreversible-action, high-impact decision, or manual-environment blockers.

The registry bootstrap is deterministic and binds an immutable snapshot to each run generation. Specialist families use typed member records and versioned registry selection that returns eligible and rejected members plus one selected member; the family id alone is not a dispatch target.

Provider reconstruction is authoritative only when every required canonical record domain, completeness proof, native version, tombstone/supersession, receipt, and idempotency result is present. Best-effort or incomplete snapshots support observation but not resume, takeover, lifecycle progression, ambiguous replay, or closure.

Mutation-capable assignments require atomic claim ordering and guarded writes under `native_atomic` or conforming `adapter_serialized` safety. Claims carry generation, lease/version, and fencing identity; advisory or absent safety must refuse assignment-produced writes. Checkpoints are non-terminal sequenced reports, while a bounded assignment has at most one terminal handoff. Reporting, assignment status, claim disposition, event, receipt, and idempotency result commit together.

Resume-generation, lifecycle transition, closure, and fork publication are atomic AEDA-only operations. Their generation compare-and-set/write barrier, assignment dispositions, claim retirement, binding changes, lifecycle event/disposition, receipt, and idempotency result cannot be decomposed into generic record writes.

Each attributable invocation produces an immutable usage record in the detailed provider-backed ledger. Concrete model identity is copied exactly from observed telemetry; when model, token, or cost data is unavailable, the contract records that absence explicitly and does not substitute a family, recommendation, `"unknown"`, or zero.

Run economics are derived from the complete retained ledger and grouped by exact observed concrete model id. Aggregates separate invocation count from distinct assignments, first attempts from retries, wall-clock run elapsed time from cumulative model execution time, available token dimensions from unavailable counts, and measured cost from estimated cost by currency. Parallel work can make cumulative execution exceed wall-clock elapsed time.

Every status and closure report includes the economics section even when the status operation is read-only, no delegations occurred, no conformant invocation records exist, or token and cost telemetry is unavailable.

## Design notes

AEDA is a control plane, not a super-agent. Capability providers retain their own doctrine. Capability manifests, discovery requests, structured handoffs, coarse work states, events, idempotency keys, leases, budgets, and provider adapters create loose coupling.

Ownership is domain-specific: AEDA owns normalized coordination meaning and reconciliation; participants own truthful report/evidence content; the active provider owns provider-native facts; and the adapter persists accepted effects without becoming the policy, lifecycle, evidence, or decision owner. All caller-facing mutations contain normalized intent only. Provider-native targets, SDK arguments, fields, payloads, mappings, and preconditions remain adapter-private, and caller-supplied native mutation material is refused.

AVA's tiered council economics, independent perspectives, structured challenge, consolidation, and dissent preservation informed AEDA consultation design.

Linear direct mention is the initial test entry only, and no Linear-specific API or field behavior is embedded in AEDA core doctrine.

Execution economics report observed execution facts; they do not choose models or recommend routing. The contract defines provider-backed recording and reporting requirements but does not claim that this doctrine repository supplies runtime execution, billing telemetry, or certification.

## Risks and limitations

AEDA v1 is doctrine and contracts only. It does not ship an executable orchestration engine, provider adapter, scheduler, scheduled signal discovery, permanent worker, cross-provider state migration, or certified runtime.

The conformance pack has 81 unique canonical scenarios across four profiles and covers `AVA-F-AEDA-001` through `AVA-F-AEDA-006` plus economics finding `AEDA-F-AEDA-007`. Scenarios `AEDA-CV1-077` through `AEDA-CV1-081` cover detailed usage records, exact model grouping and unavailable telemetry, parallel timing, retries, and mandatory zero-delegation reporting. The pack and its schemas provide contract/static validation targets; their structural validity does not certify an implementation. No runtime or billing telemetry is supplied or claimed. `runtime-engine-v1`, `provider-adapter-v1`, and `department-end-to-end-v1` are future and currently not certified because no executable/provider-backed subject and evidence exist in this repository.

Future implementations must avoid centralizing all tool doctrine, hard-coded peer relationships, exactly-once assumptions, unbounded delegation, reviewer self-selection, and conflating autonomy with unlimited external authority.

## Follow-up work

- Implement an orchestration engine and a concrete provider adapter outside the A*A doctrine bundle, preserving the canonical schemas and atomic operation boundaries.
- Run the applicable conformance scenarios against executable engine and provider-backed subjects; retain attributable reports, receipts, logs, snapshots, and reconciliation evidence before claiming runtime, adapter, or end-to-end certification.
- Exercise direct activation, feature, outcome, resume, closure, and fork behavior against the initial provider only after its adapter truthfully declares and proves reconstruction, claim, lifecycle, idempotency, and concurrency guarantees.
- Add scheduled signal/portfolio discovery only after direct invocation and reconciliation behavior is proven.
- Implement provider-backed collection for the immutable invocation ledger and prove model/token/cost availability semantics before relying on execution-economics totals.
- Keep model selection outside the reporting layer; introduce any future routing policy through a separately reviewed contract.

## Related memory

Area memory:

- `/docs/memory/areas/platform-tooling.md`

Decision records:

- None

Related change entries:

- `/docs/memory/changes/2026-08/2026-08-13-bootstrap-aeda-capability-registry.md`
