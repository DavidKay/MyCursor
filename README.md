# AEA + APA + AIA + AJA + ARA + AVA + AOA for Cursor

This repository packages seven complementary AI-assisted engineering workflows for [Cursor](https://cursor.com):

- **AEA — AI Epic Army**: stateful epic decomposition and orchestration across stories and tools
- **APA — AI Planning Army**: structured planning for turning vague requests into phased delivery briefs
- **AIA — AI Implementation Army**: structured, specialist-led implementation for delivering code changes
- **AVA — AI Verification Army**: structured, specialist-led verification and review for code changes
- **AJA — AI Journalling Army**: lightweight project memory for recording what changed, where, why, and what future agents need to know
- **ARA — AI Remembering Army**: short-lived, developer-requested conversational remembrance
- **AOA — AI Onboarding Army**: guided onboarding for creating and validating new A*A platform tools

Together, they support a practical AI-assisted delivery loop:

1. **AEA decomposes and orchestrates epics**
2. **APA plans stories**
3. **AIA builds**
4. **AJA journals**
5. **ARA carries explicit temporary developer reminders when requested**
6. **AVA verifies**
7. **AJA confirms or updates memory after review feedback**
8. **AOA extends the platform when new tools are needed**

If you are new to Cursor’s AI features, start with [How this maps to Cursor](#how-this-maps-to-cursor), then [Quick start](#quick-start).

---

## What these workflows are

### AEA — AI Epic Army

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

### APA — AI Planning Army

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

### AIA — AI Implementation Army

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

### AVA — AI Verification Army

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

### AJA — AI Journalling Army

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

### ARA — AI Remembering Army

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

### AOA — AI Onboarding Army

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

---

## Repository layout

| Path | Role |
|------|------|
| `.cursor/skills/aea/SKILL.md` | AEA skill entry: stateful epic decomposition and orchestration workflow |
| `.cursor/skills/aea/references/` | AEA runtime, tool contract, intake guardrails, epic state, orchestration, specialist selection, and output template |
| `.cursor/skills/apa/SKILL.md` | APA skill entry: structured planning and phased delivery brief workflow |
| `.cursor/skills/apa/references/` | APA runtime, tool contract, planning model, specialist selection, and output template |
| `.cursor/skills/aia/SKILL.md` | AIA skill entry: structured implementation workflow |
| `.cursor/skills/aia/references/` | AIA doctrine and routing references |
| `.cursor/skills/ava/SKILL.md` | AVA skill entry: structured verification workflow |
| `.cursor/skills/ava/references/` | AVA doctrine, communication protocol, severity model, review tiers, selection matrix, and reporting templates |
| `.cursor/skills/aja/SKILL.md` | AJA skill entry: project-memory and implementation journalling workflow |
| `.cursor/skills/aja/references/` | AJA runtime, memory quality, templates, and integration references |
| `.cursor/skills/ara/SKILL.md` | ARA skill entry: developer-requested conversational remembrance workflow |
| `.cursor/skills/ara/references/` | ARA runtime, tool contract, Remembrance Store, and output references |
| `.cursor/skills/aoa/SKILL.md` | AOA skill entry: guided new-tool onboarding workflow |
| `.cursor/skills/aoa/references/` | AOA runtime, tool contract, interview guide, conformance checklist, and artifact templates |
| `.cursor/agents/*.md` | Cursor subagent specifications for AIA, AVA, AJA, and future tools |
| `.cursor/commands/` | Slash commands for implementation, verification, memory, and onboarding workflows |
| `.cursor/rules/` | Lightweight always-on nudges toward the intended workflows |
| `.cursor/mcp.json` | Optional MCP servers, including GitHub and Azure DevOps |
| `docs/ara/` | Repo-visible ARA Remembrance Store for explicit, short-lived developer reminders |
| `docs/epics/` | Repo-local operational epic state maintained by AEA |
| `docs/memory/` | Repo-local implementation memory maintained by AJA |

---

## How this maps to Cursor

### Rules

Rules are short instructions Cursor can attach to chats.

In this repo:

- `.cursor/rules/aea.mdc` nudges epic decomposition, epic state, and orchestration toward `/aea`, `/aea-intake`, `/aea-orchestrate`, or `/aea-status`
- `.cursor/rules/apa.mdc` nudges early-stage planning and delivery decomposition toward `/apa`, `/apa-plan`, or `/apa-plan-staged`
- `.cursor/rules/aia.mdc` nudges structured implementation toward `/aia`, `/aia-implement`, or staged AIA delivery
- `.cursor/rules/ava.mdc` nudges formal verification toward `/ava`, `/ava-review`, or `/ava-review-parallel`
- `.cursor/rules/aja.mdc` nudges implementation journalling and memory verification toward `/aja`, `/aja-update-memory`, or `/aja-verify-memory`
- `.cursor/rules/ara.mdc` nudges explicit temporary remembrance toward `/ara`
- `.cursor/rules/aoa.mdc` nudges new-tool onboarding and conformance validation toward `/aoa`, `/aoa-create-tool`, or `/aoa-validate-tool`

The rules are intentionally lightweight. They should steer the agent without dumping full doctrine into every chat.

### Skills

Skills are the main orchestration entry points.

In this repo:

- `aea` is the orchestration skill for epic decomposition and stateful delivery orchestration
- `apa` is the orchestration skill for planning and phased delivery briefs
- `aia` is the orchestration skill for implementation
- `ava` is the orchestration skill for verification
- `aja` is the orchestration skill for project memory and implementation journalling
- `ara` is the orchestration skill for developer-requested conversational remembrance
- `aoa` is the orchestration skill for onboarding and validating new A*A platform tools

All seven use `disable-model-invocation: true`, so they are not automatically injected into every ordinary chat. Invoke them explicitly with `/aea`, `/apa`, `/aia`, `/ava`, `/aja`, `/ara`, or `/aoa`, or use the related command.

Doctrine lives in each skill’s `references/` folder so it can be loaded progressively.

### Commands

Commands are Markdown snippets inserted when you type `/` and select a command.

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
- `/aoa-create-tool` — guide creation of a new A*A platform tool
- `/aoa-validate-tool` — validate a tool against A*A platform conventions

### Subagents

Subagents are separate Agent tasks with their own context windows.

The parent Agent delegates work. Subagents do not chat to each other directly; only the parent sees their outputs.

In this repo:

- AEA architecture specialists use `aea-*` handles
- APA planning specialists use `apa-*` handles
- AIA implementation specialists use `aia-*` handles
- AVA verification specialists use `ava-*-reviewer` handles
- AJA memory specialists use `aja-*` handles
- ARA remembrance specialists use `ara-*` handles
- Future AOA-created tools should define their specialist naming convention in the tool contract

Each subagent file lives under `.cursor/agents/` and includes YAML frontmatter.

### MCP

MCP lets the Agent call configured tools, such as GitHub or Azure DevOps integrations.

In this repo:

- GitHub MCP can be used for pull requests, issues, and repository context
- Azure DevOps MCP can be used for work items, pull requests, and delivery context

MCP is optional. You can still use the workflows against local files, diffs, or pasted context.

---

## Quick start

1. Open this folder as a Cursor workspace, or copy `.cursor` and `docs/memory` into your application repository.
2. Restart Cursor after changing MCP configuration.
3. Optional GitHub MCP: create a GitHub Personal Access Token and set `GITHUB_PAT` as a user or system environment variable.
4. Optional Azure DevOps MCP: ensure Node is available; first use may open a browser for sign-in.
5. Verify MCP health in Cursor under Settings → Tools & Integrations → MCP.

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

## Create a new platform tool with AOA

Use AOA when you want to add a new A*A tool or validate a proposed one.

Example:

`/aoa-create-tool I want a new tool that helps us assess release readiness from implementation, review, test, and deployment evidence.`

AOA should interview you, draft a canonical tool contract, ask for approval, then create the agreed skill, reference, command, rule, documentation, optional specialist, and AJA memory artifacts.

Use conformance validation for existing or drafted tools:

`/aoa-validate-tool Check whether @.cursor/skills/example-tool follows A*A conventions.`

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

## Suggested delivery flow

For significant implementation work, use the delivery workflows:

1. Use **AEA** to validate and decompose broad epics into ordered stories.
2. Use **APA** to clarify the selected story before implementation.
3. Use **AIA** to shape and implement the selected story.
4. Use **AJA** to record what changed, where, why, and what future agents need to know.
5. Use **AVA** to verify and challenge the implementation.
6. Use **AJA** again if review feedback changes the implementation context or creates important follow-up memory.

For smaller work, use only what is needed:

- AEA only for epic decomposition, epic status, or multi-story orchestration
- APA only for planning or delivery decomposition
- AIA only for straightforward implementation
- AVA only for review
- AJA only for memory updates
- ARA only for explicit short-lived developer remembrance
- AOA only for new-tool onboarding or conformance validation
- AJA standalone when you simply want to journal or verify project memory

For platform-growth work, use **AOA** as the meta-tooling workflow to create or validate additional A*A workflow tools before they become part of the suite.

---

## AJA integration with AIA and AVA

AJA is optional.

AIA and AVA should continue to work when AJA is not installed.

Treat AJA as installed when any of these exists:

- `.cursor/skills/aja/SKILL.md`
- `.cursor/rules/aja.mdc`
- `/docs/memory/`

When AJA is installed:

- AIA should update memory after meaningful implementation work
- AVA should verify memory during meaningful implementation reviews
- neither AIA nor AVA should claim that memory was updated or verified unless `/docs/memory/` was actually inspected or changed

AJA can still be used independently of both AIA and AVA.

---

## What to expect from AVA

AVA is defined to run in phases:

1. Orientation — understand what changed, the likely risk, and which specialists matter.
2. Independent specialist review — candidate findings per domain.
3. Deliberation — structured challenge, support, merge, or withdrawal.
4. Convergence — deduplicated, owned findings with overlap arbitration.
5. Human-facing report — what you read, not a raw transcript of agent debate.

In one Agent session, the model may simulate those phases in one answer.

In parallel council mode, Phase 2 can use multiple subagents, then the parent performs deliberation and convergence.

---

## Parallel council mode

Use `/ava-review-parallel` when you want faster wall-clock time for broad reviews and are comfortable with higher token use.

The parent Agent should launch relevant specialist subagents for independent review, then merge their outputs in the parent session.

Cursor subagents do not message each other directly. The parent is responsible for merging, challenging, deduplicating, and producing the final report.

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
| `/aea`, `/apa`, `/aia`, `/ava`, `/aja`, `/ara`, or `/aoa` does not behave as expected | Skills use `disable-model-invocation: true`; invoke the skill explicitly or use the related command. |
| Epic decomposition starts with unclear scope | Use `/aea-intake`; AEA should ask clarifying questions until material ambiguity is resolved or accepted. |
| Agent loses track of current story | Use `/aea-status` to inspect `/docs/epics/` state. |
| Agent starts implementing before planning is clear | Use `/apa-plan` or `/apa-plan-staged` to produce a phased plan and first AIA-ready brief. |
| Agent ignores structured implementation workflow | Use `/aia-implement` or attach `.cursor/skills/aia/SKILL.md`. |
| Agent ignores structured review workflow | Use `/ava-review` or `/ava-review-parallel`, or attach `.cursor/skills/ava/SKILL.md`. |
| Agent does not update memory | Use `/aja-update-memory`, or confirm `.cursor/skills/aja/SKILL.md` and `/docs/memory/` exist. |
| Agent forgets temporary developer instructions between nearby chats | Use `/ara`, or confirm `.cursor/skills/ara/SKILL.md` and `docs/ara/remembrance-store.md` exist. |
| Agent creates inconsistent new tool artifacts | Use `/aoa-create-tool` for guided onboarding or `/aoa-validate-tool` for a conformance pass. |
| Agent claims memory was updated but no files changed | Treat this as incorrect; AJA memory requires actual `/docs/memory/` changes. |
| Subagent not listed | Check the file is under `.cursor/agents/` and the frontmatter `name:` matches the family convention. |
| MCP tools missing | Check Cursor Settings → Tools & Integrations → MCP, restart Cursor, and confirm credentials are available. |
| GitHub auth errors | Confirm `GITHUB_PAT` is set and has suitable access. |
| Azure DevOps MCP fails | Confirm Node is available and complete browser sign-in if prompted. |

---

## Further reading

- [Cursor — Agent Skills](https://cursor.com/docs/context/skills)
- [Cursor — Subagents](https://cursor.com/docs/subagents)
- [Cursor — Rules](https://cursor.com/docs/context/rules)
- [Cursor — MCP](https://cursor.com/docs/context/mcp)

---

## Contributing or forking

When changing paths or invocation behaviour:

- keep one canonical source per concern
- keep command wrappers thin and point them at skill doctrine
- update README and REPO_OVERVIEW when adding or renaming workflows
- keep `.cursor/rules/*.mdc` lightweight
- keep heavyweight behaviour in `.cursor/skills/*/references/`
- keep subagent names consistent with their family convention
- update `/docs/memory/` when the change is meaningful and AJA is installed
- use AOA when adding future A*A tools so the contract, artifacts, docs, and memory stay aligned

Preferred ownership:

- AEA epic doctrine lives under `.cursor/skills/aea/`
- APA planning doctrine lives under `.cursor/skills/apa/`
- AIA implementation doctrine lives under `.cursor/skills/aia/`
- AVA verification doctrine lives under `.cursor/skills/ava/`
- AJA memory doctrine lives under `.cursor/skills/aja/`
- ARA remembrance doctrine lives under `.cursor/skills/ara/`
- AOA onboarding doctrine lives under `.cursor/skills/aoa/`
- developer-requested remembrances live under `/docs/ara/`
- epic delivery state lives under `/docs/epics/`
- project memory lives under `/docs/memory/`

Questions or improvements are welcome as pull requests or issues in your team’s process.