# Platform tooling

## Purpose

This area covers the A*A platform: skills, commands, rules, reference doctrine, optional specialist agents, documentation, and memory conventions used to support AEDA, AEA, APA, AIA, AVA, ARCA, ATA, AJA, ARA, ACEA, AOA, ACA, ARRA, ASRA, and future tools.

Future agents should read this area before changing platform workflows because small changes to platform artifacts can alter how agents are invoked, what context is loaded, and how tool behaviour is reported to users.

## Current implementation shape

The platform is organized around opt-in skills under `.agents/skills/`, thin command wrappers under `.agents/commands/`, lightweight rules under `.agents/rules/`, and optional specialist specifications under `.agents/agents/`.

Current tool families:

- AEDA is the opt-in, provider-agnostic autonomous engineering department control plane. Its stabilized v1 contracts discover capabilities, dispatch typed specialist families, form bounded consultations, delegate claimed work through compact participation envelopes, reconstruct and reconcile provider-native state, and coordinate department and delivery loops without copying capability-provider doctrine.
- AEA decomposes epics, maintains `/docs/epics/` operational state, and orchestrates APA/AIA/AVA/AJA story execution.
- APA plans before implementation through phased delivery briefs.
- AIA builds through structured implementation workflows.
- AVA verifies through structured review workflows.
- ARCA investigates unclear failures and traces root causes with confidence-scored hypotheses.
- ATA produces post-delivery, post-verification Test Assurance Packs for test engineers.
- AJA journals durable project memory under `/docs/memory/`.
- ARA remembers short-lived, developer-requested conversational guidance in `docs/ara/remembrance-store.md` and periodically asks whether active items should be kept, edited, forgotten, or promoted.
- ACEA keeps communication, summaries, handoffs, and context loading proportional to value as a lean always-on policy.
- AOA onboards and validates new A*A tools using a guided interview, tool contract, conformance checklist, and artifact templates.
- ACA audits platform context, duplication, and routing load.
- ARRA reviews completed A*A work for improvement opportunities.
- ASRA reviews architecture boundaries to reduce future-agent context.

## Important files and locations

- `.agents/skills/aeda/`
- `.agents/skills/aia/`
- `.agents/skills/aea/`
- `.agents/skills/apa/`
- `.agents/skills/ava/`
- `.agents/skills/arca/`
- `.agents/skills/ata/`
- `.agents/skills/aja/`
- `.agents/skills/ara/`
- `.agents/skills/acea/`
- `.agents/skills/aoa/`
- `.agents/skills/aca/`
- `.agents/skills/arra/`
- `.agents/skills/asra/`
- `.agents/commands/`
- `.agents/rules/`
- `.agents/agents/`
- `docs/a-star-a-platform/index.md`
- `docs/a-star-a-platform/overview.md`
- `docs/epics/templates/`
- `docs/memory/templates/`
- `docs/ara/`
- `docs/epics/`
- `docs/memory/`

## Key conventions

- AEDA remains opt-in (`disable-model-invocation: true`, `alwaysApply: false`) so ordinary A*A tasks do not load department doctrine.
- AEDA activation fails closed before provider/workspace mutation until the Runtime Prompt and every action-triggered reference have been read completely through end-of-file. Progressive disclosure selects whole files; truncation, omitted lines, excerpts, and uncertain end-of-file are incomplete loads.
- AEDA maintains an in-context reference-load manifest and a delivery capability matrix. It delegates substantive implementation and required independent verification rather than silently acting as those providers.
- AEDA-managed tools receive a compact Department Participation Contract and may request capabilities or consultation without hard-coded knowledge of concrete peers.
- AEDA bootstraps a run-bound, immutable capability-registry snapshot deterministically from `.agents/skills/aeda/references/AEDA Initial Capability Registry.md`, explicit `aeda_capability_manifest` frontmatter, and valid runtime records. Collision and version precedence fail closed rather than depending on load order.
- AEDA owns the normalized registry view; each tool or specialist family owns its manifest; provider adapters may report expiring health but cannot redefine capability, authority, ownership, or version precedence.
- Capability requests use stable ids. The initial seed covers all shipped A*A tools and typed AEA, APA, AIA, AVA, AJA, and ARA specialist-family records while explicitly marking product signal triage, portfolio prioritization, release management, and customer outcome validation unavailable. Family dispatch applies the owning tool's versioned selector and returns an ordered eligible set, rejections, and one selected member; a family id alone is not dispatchable.
- AEDA v1 uses the active provider as operational source of truth through a normalized provider adapter contract; Linear direct mention is the initial test entry only and is not embedded in core doctrine.
- AEDA progresses autonomously within requested scope and available permissions, stopping only for completion, no eligible action, or a genuine human/manual/authority blocker.
- AEDA has no dedicated specialist family in v1; it discovers existing A*A tools and specialists by capability.
- Canonical typed schemas cover activation, run/work/assignment state, attempts, claims, reports and handoffs, provider snapshots and completeness manifests, reconciliation, ownership records, receipts, idempotency results, and lifecycle effects. A complete reconstruction must retain every required domain, tombstone/supersession, native-version proof, receipt, and idempotency result; incomplete or best-effort reconstruction cannot authorize progression.
- Mutation-capable assignments require atomic claim acquisition/renewal/takeover, authoritative expiry handling, ordered fencing, and guarded writes under `native_atomic` or conforming `adapter_serialized` safety. Advisory or absent claim safety must refuse assignment-produced writes.
- Checkpoint reports are non-terminal and sequence exactly; each bounded assignment has at most one terminal handoff. Reporting, assignment projection, claim disposition, event, receipt, and idempotency result share one atomic operation.
- Resume-generation, transition, closure, and fork publication are AEDA-only lifecycle requests persisted as indivisible adapter effects. Generation compare-and-set/write barriers, complete assignment dispositions, claim retirement, closure/fork records, events, receipts, and idempotency results must commit atomically; generic record writes cannot emulate them.
- Semantic ownership remains domain-specific. AEDA owns normalized coordination meaning and reconciliation, record producers own truthful content, the active provider owns native facts, and the adapter alone privately translates normalized intent and persists accepted effects. Callers cannot supply native mutation payloads or mapping overrides, and AJA memory cannot substitute for operational state.
- AEDA execution economics use an immutable, provider-backed ledger for every attributable invocation. Records preserve exact observed concrete model ids; unavailable model, token, or cost telemetry remains explicitly unavailable rather than being inferred, substituted, or coerced to zero.
- Run economics aggregate invocation and assignment/retry counts, cumulative execution time, available token dimensions, and measured or estimated cost by exact concrete model id. Run wall-clock elapsed time remains separate because parallel cumulative model execution can exceed wall-clock duration.
- Every AEDA status and closure output includes an execution-economics section, including read-only, zero-delegation, and unavailable-telemetry cases. Model selection and routing recommendations remain outside this reporting contract.
- Skill names use lowercase ids such as `aeda`, `aea`, `apa`, `aia`, `ava`, `arca`, `ata`, `aja`, `ara`, `acea`, `aoa`, `aca`, `arra`, and `asra`.
- Platform skills use `disable-model-invocation: true` so doctrine loads intentionally.
- Heavy doctrine lives under each skill's `references/` folder.
- A*A progressive disclosure is file-granular: select references proportionally, but completely load every selected file. Context economy never replaces required canonical doctrine with an excerpt.
- Command wrappers stay thin and point back to skill doctrine and selected references.
- A*A `.mdc` rules default to intelligent application: `alwaysApply: false`, rich `description`, and no `globs:` unless path scoping is required.
- ARA and ACEA are the always-on rule exceptions: ARA because agents must read `docs/ara/remembrance-store.md` before substantive workspace work; ACEA because lean communication/context-economy guidance must apply without an explicit invoke.
- Rules remain lightweight nudges and must not paste full doctrine into rule files.
- AEA specialist handles use `aea-*`.
- APA specialist handles use `apa-*`.
- AIA specialist handles use `aia-*`.
- AVA specialist handles use `ava-*-reviewer`.
- AJA memory specialists use `aja-*`.
- ARA remembrance specialists use `ara-*`.
- ACA specialists, if used, should be named for context-audit duties.
- ARRA specialists, if used, should be named for retrospective duties.
- ASRA specialists, if used, should be named for SRP/boundary duties.
- New tools should define their specialist naming convention in an AOA tool contract.
- Human-facing summaries should disclose which specialist subagents were used, or explicitly state that none were used.
- Meaningful changes to skills, commands, rules, agents, platform docs, or conventions require AJA memory updates.
- AOA-created tool templates should include contract summary, integration decisions, conformance result, intentional deviations, documentation expectations, and AJA memory status rather than relying on generic placeholders alone.
- AEA operational state lives under `/docs/epics/`; AJA memory remains under `/docs/memory/` and should not be replaced by epic state.
- `docs/epics/templates/` and `docs/memory/templates/` are shipped A*A platform payload.
- AEA `state-template.yaml` should keep orchestration-critical fields structured, including epic scope, evidence sufficiency, story dependencies, approvals, handoff history, blockers, decisions, deviations, related memory, and orchestration-log pointers.
- ARA Remembrance Store items should stay deliberately minimal: created date, review date, and statement. ARA must not infer memories automatically or absorb durable project memory, documentation, rules, or task tracking.
- AOA conformance docs and artifact templates encode the intelligent-rule default so new tools do not accidentally become always-on.

## Known constraints

AEDA v1 is doctrine and contracts only. Its capability registry, schemas, atomic operation contracts, and conformance vectors are specifications, not executable services. This repository ships no orchestration engine, provider adapter, scheduler, permanent background worker, scheduled customer/backlog discovery, cross-provider state store, mutation-admission hook, or runtime certification. Prompt-level activation gates reduce risk but cannot guarantee tool admission without future executable host enforcement.

The typed conformance pack contains 81 unique canonical scenarios across four profiles: the prior 76 plus five execution-economics scenarios covering usage records, exact observed model grouping, unavailable telemetry, parallel timing, retries, and mandatory zero-delegation reporting. It maps resolved findings `AVA-F-AEDA-001` through `AVA-F-AEDA-006` plus economics finding `AEDA-F-AEDA-007`. Contract/static pack structure can be validated, but fixture/schema validity is not implementation certification. The repository claims no runtime execution, billing telemetry, or certification; `runtime-engine-v1`, `provider-adapter-v1`, and `department-end-to-end-v1` remain future and uncertified because their executable/provider-backed subjects and evidence do not exist here.

AOA v1 is guided and manual. It interviews the user, drafts a canonical brief, asks for approval, creates artifacts, and runs a conformance pass. It does not yet provide a manifest schema, scaffold script, or CI validation gate.

AOA sits outside the ordinary AIA/AJA/AVA delivery loop as meta-tooling for creating or validating additional workflow tools.

AEA has a higher evidence bar than story planning or implementation tools. It should ask clarifying questions rather than decompose or orchestrate epics from material high-level assumptions.

Specialist subagents do not communicate directly with each other. Parent agents remain responsible for orchestration, merging, and final human-facing reporting.

ARA's periodic review is workflow-driven rather than a background scheduler in v1. Agents should read `docs/ara/remembrance-store.md` before substantive workspace work so relevant active remembrances are applied, while loading full ARA doctrine only when the developer asks to manage the store.

`docs/epics/` and `docs/ara/` are generated repository state, not static platform payload. They appear as the platform is used and should not be treated as mandatory copied starter content in every consuming repository.

## Known risks

Platform drift remains a risk: new tools can become inconsistent if agents bypass AOA, duplicate doctrine in commands or rules, partially read selected references, omit memory updates, or create unclear integrations.

AEDA introduces additional risks if future implementations centralize all tool doctrine, hard-code peer relationships, let the registry drift from shipped artifacts, resolve ownership collisions by load order, weaken complete reconstruction, split atomic claim/lifecycle operations, accept caller-controlled native payloads, treat provider writes as exactly-once, fabricate unavailable model/token/cost values, conflate cumulative execution with wall-clock time, or confuse autonomous progression with unlimited authority. Preserve typed capability discovery, deterministic snapshots, fenced/idempotent mutation, provider transparency, immutable detailed usage evidence, domain ownership, and bounded authority.

## Recent significant changes

- `docs/memory/changes/2026-08/2026-08-14-harden-aeda-activation-and-delegation.md`
- `docs/memory/changes/2026-08/2026-08-13-bootstrap-aeda-capability-registry.md`
- `docs/memory/changes/2026-08/2026-08-13-add-aeda-department-orchestration.md`
- `docs/memory/changes/2026-05/2026-05-12-add-aoa-tool-onboarding.md`
- `docs/memory/changes/2026-05/2026-05-14-switch-aa-rules-to-intelligent-apply.md`
- `docs/memory/changes/2026-05/2026-05-14-add-ara-remembrance-tool.md`
- `docs/memory/changes/2026-05/2026-05-12-add-apa-planning-tool.md`
- `docs/memory/changes/2026-05/2026-05-12-add-aea-epic-orchestration.md`

## Related decisions

No related decision records.

## Guidance for future agents

Before adding or changing an A*A tool, read `.agents/skills/aoa/SKILL.md` and the AOA references. Use `/aoa-create-tool` for new tools and `/aoa-validate-tool` for conformance checks. Preserve the split between skills, references, commands, rules, docs, remembrance, epic state, and memory. Use AEDA only for autonomous provider-backed feature/outcome delivery or department-run reconciliation; keep ordinary focused work on its own tool doctrine. Use ARA only for explicit short-lived developer remembrance. Use ACEA as the lean always-on communication/context-economy default, and ACA for deeper platform context audits. Use AEA for broad epics that need decomposition and orchestration. Use APA before AIA when individual stories are ambiguous and need planning, sequencing, or dependency analysis. Use AJA whenever the work changes platform behaviour or future-agent guidance.
