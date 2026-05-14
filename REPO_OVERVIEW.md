# AEA + APA + AIA + AJA + ARA + AVA + AOA for Cursor

This repository packages seven complementary AI-assisted engineering workflows for Cursor:

- **AEA — AI Epic Army**: a stateful epic decomposition and orchestration system for repo-level initiatives
- **APA — AI Planning Army**: a structured planning system for turning vague requests into phased delivery briefs
- **AIA — AI Implementation Army**: a structured, specialist-led implementation system for delivering code changes
- **AVA — AI Verification Army**: a structured, specialist-led verification and review system for code changes
- **AJA — AI Journalling Army**: a lightweight project-memory system for recording what changed, where it changed, why it changed, and what future agents need to know
- **ARA — AI Remembering Army**: a short-lived conversational remembrance system for explicit developer-requested reminders
- **AOA — AI Onboarding Army**: a guided workflow for creating and validating new A*A platform tools

Together, they form a practical delivery loop:

1. **AEA** decomposes and orchestrates epics
2. **APA** helps clarify and phase selected stories
3. **AIA** helps shape and implement the selected story
4. **AJA** records meaningful implementation context in project memory
5. **ARA** carries explicit temporary developer reminders when requested
6. **AVA** verifies, challenges, and signs off the result
7. **AJA** may verify or update memory again after review feedback
8. **AOA** extends the platform when new tools are needed

---

## What lives in this repo

### AEA

AEA is an epic-focused army.

Use it when you want:

- high-level business, product, technical, or repo-level initiatives validated before decomposition
- epics broken into ordered, incremental, testable stories
- repo-local story status and orchestration state under `/docs/epics/`
- APA, AIA, AVA, and AJA coordinated across a multi-story delivery lifecycle
- ambiguity, assumptions, blockers, approvals, and handoffs tracked explicitly

AEA has a high evidence bar. It should ask clarifying questions instead of proceeding on material epic-level assumptions.

### APA

APA is a planning-focused army.

Use it when you want:

- vague or early-stage requests turned into phased delivery plans
- goals, non-goals, acceptance criteria, dependencies, risks, tests, and rollout expectations clarified
- a first-phase implementation brief ready for AIA
- command routing guidance for AIA, AVA, and AJA before implementation begins

APA is advisory and planning-only. It does not modify code, perform final verification, or write ordinary project memory.

### AIA

AIA is an implementation-focused army.

Use it when you want:

- structured code delivery rather than informal coding
- specialist-led implementation planning and execution
- better handling of companion work such as contracts, migrations, config, wiring, tests, rollout safety, and docs
- clearer hand-off from implementation into verification
- implementation summaries that can feed future review and memory workflows

### AVA

AVA is a verification-focused council.

Use it when you want:

- formal PR-style review
- evidence-led specialist scrutiny
- severity/confidence-based findings
- structured deliberation across domains such as correctness, security, APIs, tests, performance, and operability
- clear review output that can identify defects, risks, and missing follow-up work

### AJA

AJA is a lightweight project-memory workflow.

Use it when you want:

- implementation journalling after meaningful code changes
- `/docs/memory/` updates that explain what changed, where, why, and with what intent
- future agents to understand prior implementation context without relying on chat history
- memory verification during review
- a simple markdown-based alternative to heavyweight AI memory frameworks

AJA is deliberately small. It is not a database, vector store, graph memory, or autonomous memory service.

### ARA

ARA is a lightweight conversational remembrance workflow.

Use it when you want:

- explicit developer-requested reminders to persist across nearby conversations
- temporary implementation preferences, branch assumptions, or collaboration guidance remembered without becoming project doctrine
- active remembered items stored in `docs/ara/remembrance-store.md`
- a two-day review cadence that asks whether items should be kept, edited, forgotten, or promoted

ARA has one job only. It is not AJA memory, automatic memory extraction, documentation, a task tracker, a rules engine, or a general knowledge base.

### AOA

AOA is a guided onboarding workflow for the A*A platform.

Use it when you want:

- a new platform tool defined from an executive statement
- a canonical tool contract before files are created
- consistent skills, references, commands, rules, docs, optional specialists, and AJA memory
- conformance validation for existing or drafted tools

AOA is deliberately guided and manual in its first version. It is not yet a scaffold script or CI validation gate.

---

## Relationship between them

These systems are designed to work together, but they are not interchangeable.

- **AEA decomposes and orchestrates epics**
- **AIA builds**
- **AJA journals**
- **ARA remembers explicit short-lived developer guidance**
- **AVA verifies**
- **AOA onboards new tools**
- **APA plans before implementation**

AIA may recommend AVA when implementation risk, breadth, or uncertainty justifies structured review.

AIA should use AJA when meaningful implementation work has changed behaviour, architecture, integration boundaries, configuration, testing strategy, agent behaviour, project conventions, or future implementation guidance.

AVA should use AJA when meaningful implementation work should have corresponding project memory.

AJA can also be used standalone without AIA or AVA.

ARA can be used standalone when the developer explicitly asks the agent to remember something temporary. Durable implementation context should be promoted to AJA, shared standing instructions to `.cursor/rules/`, and durable knowledge to docs.

AOA should be used when the platform itself grows. AOA-created tools must define their relationships to AIA, AVA, AJA, and other future tools explicitly.

---

## Repository layout

| Path | Role |
|------|------|
| `.cursor/skills/aea/` | AEA skill entry and epic orchestration references |
| `.cursor/skills/apa/` | APA skill entry and planning workflow references |
| `.cursor/skills/aia/` | AIA skill entry and doctrine references |
| `.cursor/skills/ava/` | AVA skill entry and doctrine references |
| `.cursor/skills/aja/` | AJA skill entry and memory workflow references |
| `.cursor/skills/ara/` | ARA skill entry and remembrance workflow references |
| `.cursor/skills/aoa/` | AOA skill entry and onboarding workflow references |
| `.cursor/agents/*.md` | Specialist subagent specifications for AIA, AVA, AJA, and future tools |
| `.cursor/commands/` | Slash commands for implementation, verification, memory, and onboarding workflows |
| `.cursor/rules/` | Always-on nudges toward the intended workflows |
| `.cursor/mcp.json` | Optional MCP servers |
| `docs/ara/` | ARA Remembrance Store for explicit short-lived developer reminders |
| `docs/epics/` | Repo-local operational epic state maintained by AEA |
| `docs/memory/` | Repo-local implementation memory maintained by AJA |

---

## How this maps to Cursor

### Rules

Rules provide lightweight steering so structured implementation, verification, or memory work uses the right workflow instead of dumping full doctrine into every chat.

In this repo:

- `aea.mdc` nudges epic decomposition, epic state, and orchestration toward `/aea`, `/aea-intake`, `/aea-orchestrate`, or `/aea-status`
- `apa.mdc` nudges early-stage planning and delivery decomposition toward `/apa`, `/apa-plan`, or `/apa-plan-staged`
- `aia.mdc` nudges structured implementation toward `/aia`, `/aia-implement`, or staged AIA delivery
- `ava.mdc` nudges formal verification toward `/ava`, `/ava-review`, or `/ava-review-parallel`
- `aja.mdc` nudges implementation journalling and memory verification toward `/aja`, `/aja-update-memory`, or `/aja-verify-memory`
- `ara.mdc` nudges explicit temporary remembrance toward `/ara`
- `aoa.mdc` nudges new-tool onboarding and conformance validation toward `/aoa`, `/aoa-create-tool`, or `/aoa-validate-tool`

### Skills

Skills are the main entry points.

In this repo:

- **`aea`** is the orchestration skill for epic decomposition and stateful delivery orchestration
- **`apa`** is the orchestration skill for planning and phased delivery briefs
- **`aia`** is the orchestration skill for implementation
- **`ava`** is the orchestration skill for verification
- **`aja`** is the orchestration skill for project memory and implementation journalling
- **`ara`** is the orchestration skill for developer-requested conversational remembrance
- **`aoa`** is the orchestration skill for new-tool onboarding and conformance validation

All seven use progressive loading through `references/` rather than forcing all doctrine into every chat.

### Commands

In this repo:

- `/aea-intake` — validate and decompose an epic into ordered stories
- `/aea-orchestrate` — continue an approved epic through APA, AIA, AVA, and AJA
- `/aea-status` — inspect repo-local epic state
- `/apa-plan` — structured APA planning brief
- `/apa-plan-staged` — staged APA planning for broad or dependency-heavy requests
- `/aia-implement` — structured AIA implementation
- `/aia-implement-staged` — staged AIA implementation for broader or riskier work
- `/ava-review` — standard AVA review
- `/ava-review-parallel` — AVA parallel council mode
- `/aja-update-memory` — update project memory after meaningful implementation work
- `/aja-verify-memory` — verify whether project memory is adequate for a change
- `/ara` — remember, recall, review, forget, edit, or promote explicit short-lived developer reminders
- `/aoa-create-tool` — guided creation of a new A*A platform tool
- `/aoa-validate-tool` — conformance validation for an existing or drafted tool

### Subagents

Each agent file is a Cursor subagent specification with YAML frontmatter.

Naming convention:

- AEA architects use `aea-<architect-role-in-kebab-case>`
- APA planners use `apa-<planner-name-in-kebab-case>`
- AIA builders use `aia-<agent-name-in-kebab-case>`
- AVA reviewers use `ava-<reviewer-kebab>-reviewer`
- AJA memory agents use `aja-<agent-name-in-kebab-case>`
- ARA remembrance specialists use `ara-<specialist-name-in-kebab-case>`
- Future AOA-created tools define their specialist naming convention in the tool contract

---

## Suggested usage flow

### Use AEA to manage epics

Use AEA when you want to validate a broad initiative, break it into ordered stories, and manage story delivery state.

Example:

`/aea-intake We need to deliver business requirement X. Validate the scope, ask any necessary questions, decompose it into ordered stories, and prepare /docs/epics/ state for review.`

Command options:

- `/aea-intake`
- `/aea-orchestrate`
- `/aea-status`

Use orchestration only after the epic/story breakdown has been approved.

### Use APA to plan

Use APA when you want to clarify and phase work before implementation starts.

Example:

`/apa-plan Plan a staged delivery for adding retry-safe order submission. Clarify scope, dependencies, tests, rollout, and the first AIA-ready phase.`

Command options:

- `/apa-plan`
- `/apa-plan-staged`

Use staged planning when the work is broad, ambiguous, or dependency-heavy.

### Use AIA to implement

Use AIA when you want to build or change code.

Example:

`/aia Implement the attached change in @src/orders. Goal: add retry-safe order submission.`

Command options:

- `/aia-implement`
- `/aia-implement-staged`

Use staged delivery when the work is too broad for one coherent pass.

### Use AJA to record memory

Use AJA after meaningful implementation work.

Example:

`/aja-update-memory Review the current changes and update /docs/memory/ with what changed, where, why, and what future agents need to know.`

Use AJA verification when reviewing whether the memory trail is adequate:

`/aja-verify-memory Check whether the current change has adequate /docs/memory/ coverage.`

### Use ARA to remember temporary guidance

Use ARA when you want an explicit short-lived developer reminder to persist across nearby conversations.

Example:

`/ara Remember to make the smallest practical code changes while working on this feature.`

ARA stores active items in `docs/ara/remembrance-store.md` and defaults each item to review after two days.

### Use AOA to create or validate tools

Use AOA when you want to add a new A*A platform tool.

Example:

`/aoa-create-tool I want a new tool that helps us assess release readiness from implementation, review, test, and deployment evidence.`

Use validation when a draft already exists:

`/aoa-validate-tool Check whether @.cursor/skills/example-tool follows A*A conventions.`

### Use AVA to verify

Use AVA when you want structured review of a code change.

Example:

`/ava Review @src/orders and related tests. Focus on retry correctness and rollout risk.`

Command options:

- `/ava-review`
- `/ava-review-parallel`

---

## Choosing between AEA, APA, AIA, AVA, AJA, ARA, and AOA

Use **AEA** when the question is:

- how should this epic be decomposed?
- what stories belong to this initiative?
- what story should we work on next?
- what is currently in development or blocked?
- how should APA, AIA, AVA, and AJA be orchestrated across this epic?

Use **APA** when the question is:

- what should we build first?
- how should this work be phased?
- what risks and dependencies shape the plan?
- what should AIA receive before implementation starts?

Use **AIA** when the question is:

- how should we implement this?
- what code should change?
- what companion work is needed?
- how should we stage or sequence this delivery?

Use **AVA** when the question is:

- is this implementation safe, correct, and complete enough?
- what risks or defects remain?
- what specialist concerns should block or challenge this?

Use **AJA** when the question is:

- what changed and why?
- has `/docs/memory/` been updated?
- will a future agent understand this change?
- what context should not be lost after this session?

Use **ARA** when the question is:

- remember this temporary instruction
- what active remembrances are shaping this work?
- should this remembered item be forgotten or promoted?

Use **AOA** when the question is:

- how do we add a new platform tool?
- what contract should this tool satisfy?
- do these tool artifacts conform to A*A conventions?

Use the delivery workflows when implementation work is significant:

- AEA to decompose broad epics into ordered stories
- APA to clarify the selected story
- AIA to shape and implement the selected story
- AJA to journal implementation context
- AVA to verify and challenge
- AJA again if review findings change the memory-worthy context

Use **AOA** separately as the meta-tooling workflow when the platform needs a new A*A tool or tool conformance review.