# A*A Platform Overview

This page is the detailed reference for the A*A platform.

Start with [index.md](index.md) if you are new to the repository. Use this page when you need the fuller operating model, routing guidance, and implementation conventions.

---

## What this platform is

The A*A platform packages complementary AI-assisted engineering workflows that can be dropped into a repository and used by an AI agent without turning the host repo's own `AGENTS.md` into platform doctrine.

The platform is designed to be a sidecar:

- host-agnostic
- discoverable from an index page
- explicit about which workflow should handle which kind of request
- lightweight at the routing layer and deep in the reference layer
- durable where it matters, but not over-eager to turn every repo into a platform repo

The current platform families are:

- **AEDA** - Autonomous Engineering Department Army
- **AEA** - AI Epic Army
- **APA** - AI Planning Army
- **AIA** - AI Implementation Army
- **AVA** - AI Verification Army
- **ARCA** - AI Root Cause Army
- **ATA** - AI Testing Army
- **AJA** - AI Journalling Army
- **ARA** - AI Remembering Army
- **ACEA** - AI Context Economy Army
- **AOA** - AI Onboarding Army
- **ACA** - AI Context Audit Army
- **ARRA** - AI Retrospective Refinement Army
- **ASRA** - AI SRP Refactoring Army

Together they support a practical delivery loop:

1. **AEDA** autonomously discovers and coordinates department work when a feature or outcome needs multiple capabilities.
2. **AEA** decomposes and orchestrates epics.
3. **APA** clarifies and phases selected stories.
4. **AIA** shapes and implements the selected story.
5. **AVA** verifies, challenges, and signs off the result.
6. **ATA** creates tester-facing test assurance handoffs after implementation and verification.
7. **ARCA** investigates unresolved failures and root causes discovered during or after verification/testing.
8. **AJA** records meaningful implementation context.
9. **ARA** carries explicit temporary developer reminders when requested.
10. **ACEA** keeps communication and context loading lean throughout.
11. **AJA** may verify or update memory again after review feedback.
12. **AOA** extends the platform when new tools are needed.
13. **ACA** audits the platform when its own context load becomes a problem.
14. **ARRA** retrospects completed work for improvement opportunities.
15. **ASRA** reduces future-agent context by clarifying architecture boundaries.

---

## Software Factory — requirements in, PR out

The [Software Factory](software-factory.md) is the product-specific operating layer over A*A. Its opt-in factory-setup workflow discovers the repository, interviews its owner and generates approved .factory/ configuration. Existing AEDA, AIA, AVA and other responsibilities remain unchanged. Select [factory-run](../../.agents/skills/factory-run/SKILL.md) explicitly to apply the approved contract to one requirement through human PR review.

## What these workflows are

### AEDA - Autonomous Engineering Department Army

**AEDA is:**

- an opt-in orchestrator for autonomous feature and outcome delivery
- able to discover capabilities, form bounded consultations, delegate work, and reconcile handoffs
- able to record concise context wherever the work is being coordinated
- an Engineering Department Lead whose invocation pre-authorises routine,
  scoped, reversible, non-production delivery actions through pull-request
  preparation
- autonomous through branch creation, implementation, testing, independent
  review, push, safe CI, and pull-request preparation
- activated only after its skill and complete nine-reference doctrine manifest
  have been read through end-of-file

**AEDA is not:**

- a replacement for AEA, APA, AIA, AVA, or other capability doctrine
- an implementation or self-verification provider that may silently perform managed capability work itself
- an always-on context payload for ordinary engineering tasks
- permission to perform unauthorized destructive, release, or deployment actions

Use AEDA when the question is:

- can this feature be delivered hands-off across the required engineering capabilities?
- what work must be discovered and coordinated to accomplish this outcome?
- which department capabilities or temporary council should be consulted?
- what is the current state of this autonomous department run, and what can proceed next?

### AEA - AI Epic Army

**AEA is:**

- a stateful epic decomposition and orchestration workflow
- useful for high-level business requirements, product capabilities, technical initiatives, or large repo-level changes
- designed to validate epic scope before decomposition
- able to break approved epics into ordered, incremental, testable stories
- responsible for repo-local epic delivery state under `/docs/epics/`
- able to coordinate APA, AIA, AVA, and AJA across a story execution loop

**AEA is not:**

- a single-story planner
- a code implementation workflow
- a final verification workflow
- a replacement for AJA implementation memory
- allowed to proceed on material high-level assumptions without clarification or user acceptance

Use AEA when the question is:

- how should this epic be decomposed?
- what stories belong to this initiative?
- what story should we work on next?
- what is currently in development or blocked?
- how should APA, AIA, AVA, and AJA be orchestrated across this epic?

### APA - AI Planning Army

**APA is:**

- a structured planning workflow
- useful before implementation starts
- designed to turn vague product, engineering, bug, or refactoring requests into phased delivery plans
- able to produce a first-phase AIA-ready implementation brief
- useful for surfacing goals, non-goals, dependencies, risks, tests, rollout expectations, and handoff guidance

**APA is not:**

- a code implementation workflow
- a final verification workflow
- a project-memory update workflow for ordinary planning output
- a replacement for human product or business prioritisation

Use APA when the question is:

- what should we build first?
- how should this work be phased?
- what does AIA need before implementation starts?
- what risks, dependencies, and acceptance criteria should shape the delivery plan?

### AIA - AI Implementation Army

**AIA is:**

- a structured implementation workflow
- specialist-led rather than a single informal coding pass
- useful for planning, sequencing, implementing, validating, and summarising code changes
- designed to handle companion work such as contracts, migrations, configuration, wiring, tests, rollout safety, and documentation
- able to hand off into AVA review and AJA memory updates

**AIA is not:**

- a guarantee that every specialist runs automatically
- a replacement for human engineering judgement
- a reason to skip verification

Use AIA when the question is:

- how should we implement this?
- what code should change?
- what companion work is needed?
- how should we stage or sequence this delivery?

### AVA - AI Verification Army

**AVA is:**

- a council-style review workflow
- evidence-led, with findings grounded in code, diffs, tests, tickets, or pull requests
- structured around shared severity and confidence vocabulary
- configurable in depth, from a simulated single-session council to parallel specialist subagents
- useful for formal PR-style review, risk assessment, and release confidence

**AVA is not:**

- a linter or automatic CI gate unless you add that yourself
- a guarantee that every specialist runs automatically on every message
- a replacement for tests, observability, or human sign-off

Use AVA when the question is:

- is this implementation safe, correct, and complete enough?
- what risks or defects remain?
- what specialist concerns should block or challenge this?

### ARCA - AI Root Cause Army

**ARCA is:**

- a deep investigation workflow for tracing symptoms to likely root causes
- evidence-led and static-analysis-first, with optional reversible debug instrumentation when needed
- useful when a failure remains unclear after implementation or verification
- designed to produce ranked hypotheses with confidence and explicit next-step handoffs

**ARCA is not:**

- a code-implementation workflow
- a formal release verification workflow
- a replacement for architecture planning or project memory

Use ARCA when the question is:

- why is this failing?
- what is the most likely root cause?
- what evidence supports or weakens each hypothesis?
- what should we do next: fix, test, or gather runtime proof?

### ATA - AI Testing Army

**ATA is:**

- a post-delivery test assurance workflow for human test engineers
- useful after implementation and verification evidence exists
- designed to produce a navigable Test Assurance Pack (TAP) with risk-based coverage and observability guidance
- focused on reducing tester reverse-engineering effort, not replacing tester judgement

**ATA is not:**

- an implementation workflow
- a verification/review workflow
- a test runner or generated execution framework in v1

Use ATA when the question is:

- what should QA/test engineering test for this completed delivery?
- how should risk-based coverage be prioritised?
- what observability points and automation candidates matter most?

### AJA - AI Journalling Army

**AJA is:**

- a lightweight project-memory workflow
- markdown-based and source-controlled
- designed to preserve useful implementation context under `/docs/memory/`
- useful after meaningful implementation work
- useful during review to check whether memory was updated appropriately
- intentionally much smaller than a database, vector store, graph memory, or autonomous memory framework

**AJA is not:**

- a replacement for source control
- a replacement for pull request descriptions
- a replacement for ADRs
- a replacement for tests or AVA review
- a dumping ground for every tiny change

Use AJA when the question is:

- what changed and why?
- has `/docs/memory/` been updated?
- will a future agent understand this change?
- what context should not be lost after this session?

### ARA - AI Remembering Army

**ARA is:**

- a lightweight conversational remembrance workflow
- markdown-based and repo-visible through `docs/ara/remembrance-store.md`
- designed for short-lived things the developer explicitly asked the agent to remember
- useful for temporary implementation preferences, branch assumptions, and collaboration guidance across nearby conversations
- reviewed on a two-day default cadence so stale remembrances are kept, edited, forgotten, or promoted

**ARA is not:**

- a project memory system
- an automatic memory extractor
- a task tracker
- documentation
- a rules engine
- an implementation journal
- a general knowledge base

Use ARA when the question is:

- remember this temporary instruction
- what active remembrances are shaping this work?
- should these remembered items still apply?
- should this remembered item be forgotten or promoted elsewhere?

### ACEA - AI Context Economy Army

**ACEA is:**

- a lean always-on A*A policy for efficient token usage
- useful for keeping communication, summaries, handoffs, and context loading proportional to value
- designed to prefer outcomes, risks, blockers, verification status, and user decisions over routine process narration
- intentionally small enough that its guidance costs less context than it saves

**ACEA is not:**

- an orchestrator or specialist router
- a tool editor or platform auditor (use AOA or ACA)
- a replacement for existing A*A tool doctrine
- a requirement to be cryptic or to omit material risk, evidence, or user decisions

Use ACEA when the question is:

- can this A*A workflow communicate more efficiently?
- is this summary or handoff carrying unnecessary context?
- what detail must remain for correctness, safety, or user control?

### AOA - AI Onboarding Army

**AOA is:**

- a guided workflow for adding new A*A platform tools
- a way to turn an executive tool statement into a canonical tool contract
- useful for creating platform-conforming skills, references, commands, rules, documentation, and optional specialists
- useful for validating whether a proposed or existing tool follows AVA/AIA/AJA conventions
- intentionally interview-led before it creates artifacts

**AOA is not:**

- a replacement for AIA implementation, AVA verification, or AJA memory updates
- a blind generator that creates a new tool from one vague sentence
- a guarantee that future scaffold scripts or CI validation already exist

Use AOA when the question is:

- how do we add a new tool to this platform?
- what contract should this tool satisfy?
- does this tool conform to A*A conventions?

### ACA - AI Context Audit Army

**ACA is:**

- a platform-governance workflow for auditing platform artifacts
- useful for finding duplicated doctrine, overloaded rules, unclear boundaries, stale guidance, and unnecessary context load
- able to recommend whether material should stay in skills, move to references, become a command wrapper, become documentation, or be removed

**ACA is not:**

- ordinary implementation
- final code review
- project memory journalling
- new-tool onboarding
- a replacement for ACEA's lean always-on communication defaults

Use ACA when the question is:

- are the platform artifacts too heavy or duplicated?
- which guidance belongs in rules versus skills versus docs?
- is the platform loading more context than it needs to?

Use ACEA for day-to-day communication economy; use ACA when auditing or restructuring the platform itself.

### ARRA - AI Retrospective Refinement Army

**ARRA is:**

- a retrospective workflow for completed A*A work
- useful for identifying unnecessary context, missing context, routing friction, memory gaps, and approved platform improvements
- able to turn completed work into concrete platform learning

**ARRA is not:**

- a direct context audit of the platform itself
- codebase SRP boundary review
- broad delivery planning
- ordinary implementation

Use ARRA when the question is:

- what did a completed task teach us?
- what should the platform improve next time?
- were the right A*A tools used in the right order?

### ASRA - AI SRP Refactoring Army

**ASRA is:**

- an architecture workflow for shrinking future-agent context
- useful for reviewing codebase targets for blurred responsibilities, hidden coupling, overly broad boundaries, and unclear ownership
- able to propose single-responsibility splits and staged refactors

**ASRA is not:**

- platform context auditing
- tool onboarding
- broad delivery planning without an architecture focus
- ordinary implementation of an already approved plan

Use ASRA when the question is:

- which boundaries should become smaller or clearer?
- where is the codebase forcing unnecessary context loading?
- what integration points should be made explicit?

---

## Repository layout

The current package structure is:

| Path | Role |
|------|------|
| `.agents/skills/<tool>/SKILL.md` | Tool entry point |
| `.agents/skills/<tool>/references/` | Progressive doctrine and supporting references |
| `.agents/commands/` | Command wrappers for the workflows |
| `.agents/rules/` | Lightweight routing nudges |
| `.agents/agents/` | Specialist agent specs |
| `docs/a-star-a-platform/` | Platform documentation |
| `docs/epics/` | Epic state generated by AEA as the repository is used |
| `docs/epics/templates/` | Epic templates that are part of the platform payload |
| `docs/memory/` | Project memory |
| `docs/memory/templates/` | Memory templates that are part of the platform payload |
| `docs/ara/` | Remembrance store generated by ARA as the repository is used |

The `.agents/` convention is intentional: it keeps A*A artifacts portable
across AI agent hosts rather than coupling the platform to `.cursor/`.

The package is intentionally split so that:

- rules stay thin
- commands stay thin
- tools usually load references progressively, while AEDA deliberately loads
  its complete end-to-end doctrine at activation
- doctrine lives in skill references
- specialist agents exist only where they actually help
- documentation explains how to use the platform without forcing every host repo to absorb that detail into its own `AGENTS.md`

---

## How this maps to an AI agent host

### Rules

Rules are short instructions an AI host can attach to chats.

In this repo:

- `aeda.mdc` nudges autonomous department orchestration toward `/aeda`, `/aeda-orchestrate`, `/aeda-resume`, or `/aeda-status`
- `aea.mdc` nudges epic decomposition, epic state, and orchestration toward `/aea`, `/aea-intake`, `/aea-orchestrate`, or `/aea-status`
- `apa.mdc` nudges early-stage planning and delivery decomposition toward `/apa`, `/apa-plan`, or `/apa-plan-staged`
- `aia.mdc` nudges structured implementation toward `/aia`, `/aia-implement`, or staged AIA delivery
- `ava.mdc` nudges formal verification toward `/ava`, `/ava-review`, or `/ava-review-parallel`
- `arca.mdc` nudges deep root-cause investigation toward `/arca`
- `ata.mdc` nudges post-delivery test assurance toward `/ata`
- `aja.mdc` nudges implementation journalling and memory verification toward `/aja`, `/aja-update-memory`, or `/aja-verify-memory`
- `ara.mdc` is always-on for the remembrance-store pre-work check and nudges explicit temporary remembrance toward `/ara`
- `acea.mdc` is always-on for lean communication and context-economy defaults, and nudges explicit trim guidance toward `/acea`
- `aoa.mdc` nudges new-tool onboarding and conformance validation toward `/aoa`, `/aoa-create-tool`, or `/aoa-validate-tool`
- `aca.mdc` nudges context auditing when the platform itself becomes noisy or duplicated
- `arra.mdc` nudges retrospective refinement of completed A*A work
- `asra.mdc` nudges SRP and boundary refinement for codebase structure

The rules are intentionally lightweight. They should steer the agent without dumping full doctrine into every chat. Most A*A rules use intelligent application (`alwaysApply: false`); ARA and ACEA are the justified always-on exceptions.

### Skills

Skills are the main orchestration entry points.

In this repo:

- `aeda` is the provider-agnostic control-plane skill for autonomous department orchestration, capability discovery, consultation, delegation, and reconciliation
- `aea` is the orchestration skill for epic decomposition and stateful delivery orchestration
- `apa` is the orchestration skill for planning and phased delivery briefs
- `aia` is the orchestration skill for implementation
- `ava` is the orchestration skill for verification
- `arca` is the orchestration skill for root-cause investigation and optional approved debug instrumentation
- `ata` is the orchestration skill for post-delivery test assurance handoffs
- `aja` is the orchestration skill for project memory and implementation journalling
- `ara` is the orchestration skill for developer-requested conversational remembrance
- `acea` is the skill for explicit communication and context-economy guidance
- `aoa` is the orchestration skill for onboarding and validating new A*A platform tools
- `aca` is the orchestration skill for platform context auditing
- `arra` is the orchestration skill for retrospective refinement
- `asra` is the orchestration skill for architecture-boundary refinement

All these tools use `disable-model-invocation: true`, so they are not automatically injected into every ordinary chat. Invoke them explicitly with their slash command or use the related command wrapper.

Doctrine lives in each skill's `references/` folder so it can be selected progressively. Progressive disclosure is file-granular: once selected, a reference must be read completely through end-of-file. Truncation, omitted lines, explicit excerpts, and uncertain end-of-file remain incomplete loads.

### Commands

Commands are Markdown snippets inserted when you type `/` and select a command.

In this repo:

- `/aeda-orchestrate` - autonomously orchestrate a feature or outcome through discovered department capabilities
- `/aeda-resume` - reconstruct provider state and continue a department run safely
- `/aeda-status` - inspect a department run without new delivery mutations
- `/aea-intake` - validate and decompose an epic into ordered stories
- `/aea-orchestrate` - continue an approved epic through APA, AIA, AVA, and AJA
- `/aea-status` - inspect repo-local epic state
- `/apa-plan` - structured APA planning brief
- `/apa-plan-staged` - staged APA planning for broad or dependency-heavy requests
- `/aia-implement` - structured AIA implementation
- `/aia-implement-staged` - staged AIA implementation for broader or riskier work
- `/ava-review` - standard AVA review
- `/ava-review-parallel` - AVA parallel council mode
- `/arca` - deep root-cause investigation with ranked hypotheses and optional reversible debug instrumentation
- `/ata` - post-delivery test assurance handoff and TAP guidance
- `/aja-update-memory` - update project memory after meaningful implementation work
- `/aja-verify-memory` - verify whether project memory is adequate for a change
- `/ara` - remember, recall, review, forget, edit, or promote explicit short-lived developer reminders
- `/acea` - lean communication and context-economy guidance
- `/aoa-create-tool` - guided creation of a new A*A platform tool
- `/aoa-validate-tool` - conformance validation for an existing or drafted tool
- `/aca-audit-platform` - audit the A*A platform for duplication, context load, and routing issues
- `/aca-trim-context` - propose or apply a scoped platform trim
- `/arra-retro-task` - retrospect on completed work and identify improvement opportunities
- `/arra-improve-platform` - turn approved retrospective findings into platform improvements
- `/asra-review-boundaries` - review a named codebase target for boundary issues
- `/asra-plan-refactor` - turn boundary findings into a staged refactor plan

### Subagents

Subagents are separate Agent tasks with their own context windows.

The parent Agent delegates work. Subagents do not chat to each other directly; only the parent sees their outputs.

In this repo:

- AEDA has no dedicated specialist family; it discovers and convenes existing A*A tools and specialists by capability
- AEA architecture specialists use `aea-*` handles
- APA planning specialists use `apa-*` handles
- AIA implementation specialists use `aia-*` handles
- AVA verification specialists use `ava-*-reviewer` handles
- AJA memory specialists use `aja-*` handles
- ARA remembrance specialists use `ara-*` handles
- ACEA has no specialist subagents in v1
- ACA specialists, if used, should be named for context-audit duties
- ARRA specialists, if used, should be named for retrospective duties
- ASRA specialists, if used, should be named for SRP/boundary duties
- ARCA and ATA may reuse existing specialist families where useful; outputs should still disclose who was used, or explicitly state none
- Future AOA-created tools should define their specialist naming convention in the tool contract

Each subagent file lives under `.agents/agents/` and includes YAML frontmatter.

### MCP

MCP lets the Agent call configured tools, such as GitHub or Azure DevOps integrations.

In this repo:

- GitHub MCP can be used for pull requests, issues, and repository context
- Azure DevOps MCP can be used for work items, pull requests, and delivery context

MCP is optional. You can still use the workflows against local files, diffs, or pasted context.

---

## Quick start

1. Open this folder as an AI-agent workspace, or copy `.agents`, `docs/a-star-a-platform/`, `docs/memory/templates/`, and `docs/epics/templates/` into your application repository.
2. Point the host repository's `AGENTS.md` at [docs/a-star-a-platform/index.md](index.md) instead of duplicating the platform doctrine in the host file.
3. Restart the host tool after changing MCP configuration.
4. Optional GitHub MCP: create a GitHub Personal Access Token and set `GITHUB_PAT` as a user or system environment variable.
5. Optional Azure DevOps MCP: ensure Node is available; first use may open a browser for sign-in.
6. Verify MCP health in the host's tools and integrations settings.

`docs/epics/` and `docs/ara/` are generated repository state. They do not need to be copied in advance as static platform payload; they appear as the platform is used.
`docs/epics/templates/` and `docs/memory/templates/` are shipped platform payload and should be present in a fresh drop of the A*A platform.

---

## Run your first department orchestration with AEDA

Use AEDA when a feature or outcome should progress autonomously across planning, implementation, verification, testing, release, delivery, and specialist consultation.

Example:

`/aeda-orchestrate Deliver Feature X. Discover and consult the capabilities needed, delegate bounded work, record useful handoffs, continue autonomously through pull-request preparation, and stop for human review at the pull-request boundary.`

Resume an existing run from its recorded context with:

`/aeda-resume`

Inspect it without starting new work with:

`/aeda-status`

AEDA discovers capabilities using the [Capability Manifest and Discovery Protocol](../../.agents/skills/aeda/references/AEDA%20Capability%20Manifest%20and%20Discovery%20Protocol.md) and [Initial Capability Registry](../../.agents/skills/aeda/references/AEDA%20Initial%20Capability%20Registry.md). It records consultations, delegations, progress, handoffs, and human requests using the [Communication Templates](../../.agents/skills/aeda/references/AEDA%20Communication%20Templates.md).

AEDA remains opt-in. Ordinary AEA, APA, AIA, AVA, and other focused tasks should use their own doctrine without loading the full department context.

AEDA delegates substantive implementation and required independent verification
to the appropriate tools or agents. Routine scoped actions such as branch
creation, file edits, commits, non-force pushes, work-record updates, builds,
tests, safe non-publishing CI, and pull-request preparation do not require
separate approval. AEDA never merges without explicit authority.

Alongside its conventional consultation, delegation, handoff, status, and
closure records, AEDA publishes concise department activity updates at
meaningful transitions. These tell engineering leadership what is starting,
who owns delegated work, what materially completed, and what happens next,
without producing a tool-call log.

AEDA also applies lightweight Engineering Manager controls. It records the
accepted scope, reconciles platform status with direct delivery evidence,
reuses existing artifacts, reads back material platform writes, limits active
and human-attention work to practical capacity, verifies authorised human
responses, and applies pull-request readiness criteria to the current commit.
External waits remain resumable states rather than human blockers.

Before every handover, handoff reconciliation, executive report, material
transition, or pull-request-readiness decision, AEDA refreshes the active ticket
and newest comments. It acknowledges and reconciles material human input before
continuing, but produces no extra refresh message when nothing changed.

Every newly observed relevant human comment receives one explicit platform
acknowledgement referencing the exact comment or comment set. AEDA uses a simple
receipt when no action follows and a fuller explanation when the comment changes
its understanding or plan.

AEDA uses whatever native CRUD, MCP, API, repository, and work-platform
capabilities are available. It requires no dedicated adapter or orchestration
service.

When human action is required, AEDA posts the question in the active work
platform, mentions the configured human there, and waits for the response
there. Only the affected assignment or workstream is parked unless the question
concerns the overall objective, authority, or safety.

---

## Run your first epic with AEA

Use AEA when you want to validate a large initiative, decompose it into ordered stories, and manage delivery state across the toolchain.

Example:

`/aea-intake We need to deliver business requirement X. Validate the scope, ask any necessary questions, decompose it into ordered stories, and prepare /docs/epics/ state for review.`

After the epic is approved, continue orchestration with:

`/aea-orchestrate Continue the approved epic and work on the next ready story.`

To inspect current delivery state:

`/aea-status`

AEA should stop for user approval after decomposition and before story execution. It should not proceed on material high-level assumptions.

---

## Run your first plan with APA

Use APA when you want to clarify and phase work before implementation starts.

Example:

`/apa-plan Plan a staged delivery for adding retry-safe order submission. Clarify scope, dependencies, tests, rollout, and the first AIA-ready phase.`

For broader or dependency-heavy work:

`/apa-plan-staged`

APA should produce a prioritised phased delivery plan, a first-phase AIA-ready implementation brief, and recommended next commands for AIA, AVA, and AJA where useful.

APA is planning-only. It should not modify code or write ordinary project memory.

---

## Run your first implementation with AIA

Use AIA when you want to build or change code.

Example:

`/aia Implement the attached change in @src/orders. Goal: add retry-safe order submission.`

Or use:

`/aia-implement`

For broader or riskier work:

`/aia-implement-staged`

AIA should produce a structured implementation plan where useful, implement the change, validate coherence, and summarise what changed.

If AJA is installed and the change is meaningful, AIA should also update `/docs/memory/` before final completion.

---

## Run your first memory update with AJA

Use AJA after meaningful implementation work.

Example:

`/aja-update-memory Review the current changes and update /docs/memory/ with what changed, where, why, and what future agents need to know.`

AJA should update:

- relevant area memory under `/docs/memory/areas/`
- a dated change entry under `/docs/memory/changes/YYYY-MM/`
- decision memory under `/docs/memory/decisions/` only when a durable decision was made

Use AJA verification when reviewing whether memory is adequate:

`/aja-verify-memory Check whether the current change has adequate /docs/memory/ coverage.`

AJA memory is usually required for changes affecting behaviour, architecture, integration boundaries, configuration, testing strategy, agent behaviour, project conventions, or future implementation guidance.

AJA memory is usually not required for trivial formatting, typo fixes, cosmetic edits, or mechanical changes with no durable context.

---

## Run your first remembrance with ARA

Use ARA when you want the agent to remember a short-lived instruction across nearby conversations.

Example:

`/ara Remember to make the smallest practical code changes while working on this feature.`

ARA should store active items in `docs/ara/remembrance-store.md`, default review to two days later, and ask whether due items should be kept, edited, forgotten, or promoted.

ARA is intentionally not AJA memory, project documentation, rules, or task tracking. It should redirect durable or shared content to the appropriate destination.

---

## Run your first context-economy check with ACEA

Use ACEA when you want lean guidance on whether an A*A summary, handoff, or workflow response is carrying unnecessary context.

Example:

`/acea Review this AVA handoff summary for unnecessary narration while keeping risks, verification status, and user decisions.`

ACEA should stay advisory: it does not edit tools, choose specialists, or override other A*A doctrine. Prefer the always-on ACEA defaults for ordinary communication; use `/acea` when you want explicit trim guidance.

---

## Create a new platform tool with AOA

Use AOA when you want to add a new A*A platform tool or validate a proposed one.

Example:

`/aoa-create-tool I want a new tool that helps us assess release readiness from implementation, review, test, and deployment evidence.`

AOA should interview you, draft a canonical tool contract, ask for approval, then create the agreed skill, reference, command, rule, documentation, optional specialist, and AJA memory artifacts.

Use conformance validation for existing or drafted tools:

`/aoa-validate-tool Check whether @.agents/skills/example-tool follows A*A conventions.`

The first version of AOA is guided and manual. It does not yet provide a scaffold script or CI validation gate.

---

## Run your first review with AVA

Use AVA when you want structured review of a code change.

Example:

`/ava Review @src/orders and related tests. Focus on retry correctness and rollout risk.`

Or use:

`/ava-review`

For broader reviews where parallel specialist review is useful:

`/ava-review-parallel`

AVA should review implementation quality using relevant specialists, apply severity and confidence, and produce evidence-led findings.

If AJA is installed and the change is meaningful, AVA should also check whether `/docs/memory/` was updated appropriately.

---

## Run your first root-cause investigation with ARCA

Use ARCA when you need evidence-led diagnosis for unclear failures or to understand existing system behaviour deeply.

Example:

`/arca Investigate why order retries occasionally duplicate downstream updates. Keep parallel hypotheses with confidence and recommend instrumentation only if needed.`

ARCA should stay investigation-only: no functional fixes, no permanent refactors, and no unapproved debug edits.

---

## Run your first test assurance handoff with ATA

Use ATA after implementation and verification when test engineers need a clear, navigable testing handoff.

Example:

`/ata Build a TAP for the retry-safe order submission change using the merged implementation summary and AVA verification output.`

ATA should produce tester-oriented why/how context first, then risk-based coverage and residual risk; it should recommend automation candidates without generating executable runner artifacts in v1.

---

## Run context audits, retrospectives, and boundary reviews

Use ACA when the platform itself has become too noisy, duplicated, or hard to route.

Example:

`/aca-audit-platform Review the A*A platform docs and rules for duplicated guidance, overloaded context, and unclear boundaries.`

Use ARRA when you want to review completed A*A work and improve the platform based on that retrospective.

Example:

`/arra-retro-task Review the completed AIA and AVA flow for this feature and identify any routing or context improvements.`

Use ASRA when you want to review a codebase for SRP and boundary issues that affect future-agent context.

Example:

`/asra-review-boundaries Review @src/orders for blurred responsibilities and hidden coupling.`

---

## Suggested delivery flow

For autonomous department work, use **AEDA** as the outer control plane. AEDA discovers and delegates the capabilities below, forms consultations when needed, and reconciles results without copying their doctrine.

For significant implementation work, use the delivery workflows:

1. Use **AEA** to validate and decompose broad epics into ordered stories.
2. Use **APA** to clarify the selected story before implementation.
3. Use **AIA** to shape and implement the selected story.
4. Use **AJA** to record what changed, where, why, and what future agents need to know.
5. Use **AVA** to verify and challenge the implementation.
6. Use **ATA** when test engineers need a structured handoff and risk-based coverage pack.
7. Use **ARCA** when unresolved failures need deep diagnosis before further implementation.
8. Use **AJA** again if review, testing, or investigation feedback changes implementation context or creates important follow-up memory.
9. Keep **ACEA** defaults in mind throughout so communication and context loading stay proportional to value.

For smaller work, use only what is needed:

- AEDA only for autonomous feature/outcome delivery, capability discovery, or
  run reconciliation
- AEA only for epic decomposition, epic status, or multi-story orchestration
- APA only for planning or delivery decomposition
- AIA only for straightforward implementation
- AVA only for review
- ATA only for post-delivery tester handoff and risk-based coverage planning
- ARCA only for root-cause investigation and deep system diagnosis
- AJA only for memory updates
- ARA only for explicit short-lived developer remembrance
- ACEA as the lean always-on communication default, or `/acea` for explicit trim guidance
- AOA only for new-tool onboarding or conformance validation
- ACA only for platform context audits
- ARRA only for retrospective refinement
- ASRA only for boundary and refactor planning
- AJA standalone when you simply want to journal or verify project memory

For platform-growth work, use **AOA** as the meta-tooling workflow to create or validate additional A*A workflow tools before they become part of the suite.

---

## AJA integration with AIA and AVA

AJA is optional.

AIA and AVA should continue to work when AJA is not installed.

Treat AJA as installed when any of these exists:

- `.agents/skills/aja/SKILL.md`
- `.agents/rules/aja.mdc`
- `/docs/memory/`

When AJA is installed:

- AIA should update memory after meaningful implementation work
- AVA should verify memory during meaningful implementation reviews
- neither AIA nor AVA should claim that memory was updated or verified unless `/docs/memory/` was actually inspected or changed

AJA can still be used independently of both AIA and AVA.

---

## What to expect from AVA

AVA is defined to run in phases:

1. Orientation - understand what changed, the likely risk, and which specialists matter.
2. Independent specialist review - candidate findings per domain.
3. Deliberation - structured challenge, support, merge, or withdrawal.
4. Convergence - deduplicated, owned findings with overlap arbitration.
5. Human-facing report - what you read, not a raw transcript of agent debate.

In one Agent session, the model may simulate those phases in one answer.

In parallel council mode, Phase 2 can use multiple subagents, then the parent performs deliberation and convergence.

---

## Parallel council mode

Use `/ava-review-parallel` when you want faster wall-clock time for broad reviews and are comfortable with higher token use.

The parent Agent should launch relevant specialist subagents for independent review, then merge their outputs in the parent session.

Specialist subagents do not message each other directly. The parent is responsible for merging, challenging, deduplicating, and producing the final report.

Practical concurrency is limited. If many specialists are needed, use waves rather than trying to run every reviewer at once.

---

## Severity and confidence

AVA separates severity from confidence.

- **Severity** means: if this finding is true, how bad is the impact?
- **Confidence** means: how strong is the evidence?

A high severity, low confidence finding means the issue would be serious if true, but more evidence is needed.

A low severity, high confidence finding means the issue is probably real, but the impact is limited.

---

## Project memory

AJA stores project memory under `/docs/memory/`.

Start with:

- `/docs/memory/README.md`
- `/docs/memory/index.md`

Memory types:

- Area memory under `/docs/memory/areas/`
- Change entries under `/docs/memory/changes/YYYY-MM/`
- Decision memory under `/docs/memory/decisions/`
- Templates under `/docs/memory/templates/`

Good memory is factual, concise, implementation-relevant, and useful to future agents.

Poor memory is vague, bloated, speculative, or just a prose copy of the diff.

---

## Troubleshooting

| Symptom | Things to check |
|--------|------------------|
| `/aeda`, `/aea`, `/apa`, `/aia`, `/ava`, `/arca`, `/ata`, `/aja`, `/ara`, `/acea`, `/aoa`, `/aca`, `/arra`, or `/asra` does not behave as expected | Skills use `disable-model-invocation: true`; invoke the skill explicitly or use the related command. |
| A tool tries to solve every concern itself during department work | Confirm AEDA attached the Department Participation Contract and that capability discovery/consultation is enabled. |
| AEDA acts after reading only a reference excerpt | Stop before mutations. Progressive disclosure selects whole files; continue reading by offset until end-of-file and complete the activation manifest. |
| AEDA starts coding directly instead of delegating | Check the delivery capability matrix and current implementation assignment. AEDA is the control plane; unavailable implementation capability must become a gap or gate. |
| AEDA loads for an ordinary standalone task | AEDA is opt-in; use the focused AEA, APA, AIA, AVA, or other tool without department context. |
| AEDA asks permission for branch creation, scoped edits, commits, push, tests, safe CI, or pull-request preparation | These routine, reversible, non-production actions are pre-authorised by invocation. Continue to the pull-request review boundary. |
| AEDA asks a platform-backed human question through the IDE | Post it in the active work platform, use a native mention, and park only the affected work where possible. |
| Epic decomposition starts with unclear scope | Use `/aea-intake`; AEA should ask clarifying questions until material ambiguity is resolved or accepted. |
| Agent loses track of current story | Use `/aea-status` to inspect `/docs/epics/` state. |
| Agent starts implementing before planning is clear | Use `/apa-plan` or `/apa-plan-staged` to produce a phased plan and first AIA-ready brief. |
| Agent ignores structured implementation workflow | Use `/aia-implement` or attach `.agents/skills/aia/SKILL.md`. |
| Agent ignores structured review workflow | Use `/ava-review` or `/ava-review-parallel`, or attach `.agents/skills/ava/SKILL.md`. |
| Agent does not update memory | Use `/aja-update-memory`, or confirm `.agents/skills/aja/SKILL.md` and `/docs/memory/` exist. |
| Agent forgets temporary developer instructions between nearby chats | Use `/ara`, or confirm `.agents/skills/ara/SKILL.md` and `docs/ara/remembrance-store.md` exist. |
| Agent responses are bloated with low-value narration | Use `/acea`, or confirm `.agents/skills/acea/SKILL.md` and `.agents/rules/acea.mdc` exist. |
| Agent creates inconsistent new tool artifacts | Use `/aoa-create-tool` for guided onboarding or `/aoa-validate-tool` for a conformance pass. |
| Agent claims memory was updated but no files changed | Treat this as incorrect; AJA memory requires actual `/docs/memory/` changes. |
| Subagent not listed | Check the file is under `.agents/agents/` and the frontmatter `name:` matches the family convention. |
| MCP tools missing | Check the host's tools and integrations settings, restart the host, and confirm credentials are available. |
| GitHub auth errors | Confirm `GITHUB_PAT` is set and has suitable access. |
| Azure DevOps MCP fails | Confirm Node is available and complete browser sign-in if prompted. |

---

## Further reading

- [docs/a-star-a-platform/index.md](index.md)
- [docs/memory/index.md](../memory/index.md)
- [docs/memory/README.md](../memory/README.md)
- [docs/epics/index.md](../epics/index.md)
- [docs/epics/README.md](../epics/README.md)

You can also read the individual skill entry points under `.agents/skills/` and their `references/` folders for full doctrine.

Relevant host documentation:

- [Cursor - Agent Skills](https://cursor.com/docs/context/skills)
- [Cursor - Subagents](https://cursor.com/docs/subagents)
- [Cursor - Rules](https://cursor.com/docs/context/rules)
- [Cursor - MCP](https://cursor.com/docs/context/mcp)

---

## Contributing or forking

When changing paths or invocation behaviour:

- keep one canonical source per concern
- keep command wrappers thin and point them at skill doctrine
- update the platform docs when adding or renaming workflows
- keep `.agents/rules/*.mdc` lightweight
- keep heavyweight behaviour in `.agents/skills/*/references/`
- define progressive disclosure as whole-file selection and fail closed when a selected reference has not been read through end-of-file
- keep subagent names consistent with their family convention
- update `/docs/memory/` when the change is meaningful and AJA is installed
- use AOA when adding future A*A tools so the contract, artifacts, docs, and memory stay aligned

Preferred ownership:

- AEDA department-orchestration doctrine lives under `.agents/skills/aeda/`
- AEA epic doctrine lives under `.agents/skills/aea/`
- APA planning doctrine lives under `.agents/skills/apa/`
- AIA implementation doctrine lives under `.agents/skills/aia/`
- AVA verification doctrine lives under `.agents/skills/ava/`
- ARCA investigation doctrine lives under `.agents/skills/arca/`
- ATA test-assurance doctrine lives under `.agents/skills/ata/`
- AJA memory doctrine lives under `.agents/skills/aja/`
- ARA remembrance doctrine lives under `.agents/skills/ara/`
- ACEA context-economy doctrine lives under `.agents/skills/acea/`
- AOA onboarding doctrine lives under `.agents/skills/aoa/`
- ACA context-audit doctrine lives under `.agents/skills/aca/`
- ARRA retrospective doctrine lives under `.agents/skills/arra/`
- ASRA boundary doctrine lives under `.agents/skills/asra/`
- developer-requested remembrances live under `/docs/ara/`
- epic delivery state lives under `/docs/epics/`
- project memory lives under `/docs/memory/`

Questions or improvements are welcome as pull requests or issues in your team's process.
