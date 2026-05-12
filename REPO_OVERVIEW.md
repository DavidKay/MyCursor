# AVA + AIA + AJA + AOA for Cursor

This repository packages four complementary AI-assisted engineering workflows for Cursor:

- **AIA — AI Implementation Army**: a structured, specialist-led implementation system for delivering code changes
- **AVA — AI Verification Army**: a structured, specialist-led verification and review system for code changes
- **AJA — AI Journalling Army**: a lightweight project-memory system for recording what changed, where it changed, why it changed, and what future agents need to know
- **AOA — AI Onboarding Army**: a guided workflow for creating and validating new A*A platform tools

Together, they form a practical delivery loop:

1. **AIA** helps shape and implement the change
2. **AJA** records meaningful implementation context in project memory
3. **AVA** verifies, challenges, and signs off the result
4. **AJA** may verify or update memory again after review feedback
5. **AOA** extends the platform when new tools are needed

---

## What lives in this repo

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

- **AIA builds**
- **AJA journals**
- **AVA verifies**
- **AOA onboards new tools**

AIA may recommend AVA when implementation risk, breadth, or uncertainty justifies structured review.

AIA should use AJA when meaningful implementation work has changed behaviour, architecture, integration boundaries, configuration, testing strategy, agent behaviour, project conventions, or future implementation guidance.

AVA should use AJA when meaningful implementation work should have corresponding project memory.

AJA can also be used standalone without AIA or AVA.

AOA should be used when the platform itself grows. AOA-created tools must define their relationships to AIA, AVA, AJA, and other future tools explicitly.

---

## Repository layout

| Path | Role |
|------|------|
| `.cursor/skills/aia/` | AIA skill entry and doctrine references |
| `.cursor/skills/ava/` | AVA skill entry and doctrine references |
| `.cursor/skills/aja/` | AJA skill entry and memory workflow references |
| `.cursor/skills/aoa/` | AOA skill entry and onboarding workflow references |
| `.cursor/agents/*.md` | Specialist subagent specifications for AIA, AVA, AJA, and future tools |
| `.cursor/commands/` | Slash commands for implementation, verification, memory, and onboarding workflows |
| `.cursor/rules/` | Always-on nudges toward the intended workflows |
| `.cursor/mcp.json` | Optional MCP servers |
| `docs/memory/` | Repo-local implementation memory maintained by AJA |

---

## How this maps to Cursor

### Rules

Rules provide lightweight steering so structured implementation, verification, or memory work uses the right workflow instead of dumping full doctrine into every chat.

In this repo:

- `aia.mdc` nudges structured implementation toward `/aia`, `/aia-implement`, or staged AIA delivery
- `ava.mdc` nudges formal verification toward `/ava`, `/ava-review`, or `/ava-review-parallel`
- `aja.mdc` nudges implementation journalling and memory verification toward `/aja`, `/aja-update-memory`, or `/aja-verify-memory`
- `aoa.mdc` nudges new-tool onboarding and conformance validation toward `/aoa`, `/aoa-create-tool`, or `/aoa-validate-tool`

### Skills

Skills are the main entry points.

In this repo:

- **`aia`** is the orchestration skill for implementation
- **`ava`** is the orchestration skill for verification
- **`aja`** is the orchestration skill for project memory and implementation journalling
- **`aoa`** is the orchestration skill for new-tool onboarding and conformance validation

All four use progressive loading through `references/` rather than forcing all doctrine into every chat.

### Commands

In this repo:

- `/aia-implement` — structured AIA implementation
- `/aia-implement-staged` — staged AIA implementation for broader or riskier work
- `/ava-review` — standard AVA review
- `/ava-review-parallel` — AVA parallel council mode
- `/aja-update-memory` — update project memory after meaningful implementation work
- `/aja-verify-memory` — verify whether project memory is adequate for a change
- `/aoa-create-tool` — guided creation of a new A*A platform tool
- `/aoa-validate-tool` — conformance validation for an existing or drafted tool

### Subagents

Each agent file is a Cursor subagent specification with YAML frontmatter.

Naming convention:

- AIA builders use `aia-<agent-name-in-kebab-case>`
- AVA reviewers use `ava-<reviewer-kebab>-reviewer`
- AJA memory agents use `aja-<agent-name-in-kebab-case>`
- Future AOA-created tools define their specialist naming convention in the tool contract

---

## Suggested usage flow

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

## Choosing between AIA, AVA, and AJA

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

Use **AOA** when the question is:

- how do we add a new platform tool?
- what contract should this tool satisfy?
- do these tool artifacts conform to A*A conventions?

Use the delivery workflows when implementation work is significant:

- AIA to shape and implement
- AJA to journal implementation context
- AVA to verify and challenge
- AJA again if review findings change the memory-worthy context

Use **AOA** separately as the meta-tooling workflow when the platform needs a new A*A tool or tool conformance review.