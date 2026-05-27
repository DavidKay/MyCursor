# AEA Tool Contract

## Identity

- **Tool id:** `aea`
- **Acronym:** AEA
- **Display name:** AI Epic Army
- **Category:** epic decomposition and orchestration
- **Mission:** validate high-level epic intent, decompose approved epics into ordered stories, persist epic delivery state, and orchestrate APA, AIA, AVA, and AJA across story execution.

## Scope

### Use AEA when

- a business requirement, product capability, technical initiative, or repo-level change is too large for one story
- an epic needs decomposition into small implementation stories
- story dependencies, delivery order, MVP boundaries, rollout, and validation strategy matter
- the user wants stateful orchestration across multiple stories
- an existing epic needs status review, next-story selection, or blocker handling

### Do not use AEA when

- the request is a single story suitable for APA
- the user asks for direct implementation without epic decomposition
- the user asks for final verification
- the user asks only for implementation memory
- material epic-level ambiguity remains unresolved and the user has not accepted it

## Inputs and Evidence

AEA requires enough evidence to understand:

- business outcome
- scope and non-goals
- success criteria
- stakeholders and affected users
- architectural context
- systems, integrations, data flows, and repo areas
- dependencies and constraints
- risks and non-functional requirements
- compliance, governance, operational, or rollout expectations

AEA must ask questions rather than proceed on material high-level assumptions.

## Operating Model

AEA follows these phases:

1. Epic intake
2. Architecture analysis
3. Epic decomposition
4. Epic state setup
5. User review gate
6. Story orchestration loop
7. Final response

AEA may recommend or invoke downstream tools only within user-approved boundaries.

## Outputs

AEA produces:

- evidence sufficiency result
- assumptions, decisions, blockers, and approval status
- ordered story breakdown
- story dependencies and statuses
- repo-local epic state under `/docs/epics/`
- current active story and next recommended story
- APA/AIA/AVA/AJA handoff plan
- orchestration progress report

## Cursor Artifacts

AEA is implemented through:

- `.cursor/skills/aea/SKILL.md`
- `.cursor/skills/aea/references/AEA Runtime Prompt.md`
- `.cursor/skills/aea/references/AEA Tool Contract.md`
- `.cursor/skills/aea/references/AEA Intake Guardrails.md`
- `.cursor/skills/aea/references/AEA Epic State Model.md`
- `.cursor/skills/aea/references/AEA Orchestration Model.md`
- `.cursor/skills/aea/references/AEA Specialist Selection Matrix.md`
- `.cursor/skills/aea/references/AEA Output Template.md`
- `.cursor/commands/aea-intake.md`
- `.cursor/commands/aea-orchestrate.md`
- `.cursor/commands/aea-status.md`
- `.cursor/rules/aea.mdc`
- AEA specialists under `.cursor/agents/`
- epic state scaffold under `/docs/epics/`

## Integrations

- **AOA:** creates and validates AEA as a tool.
- **APA:** plans individual stories into AIA-ready briefs.
- **AIA:** implements approved story briefs.
- **AVA:** reviews implementation and drives iterative fixes.
- **AJA:** journals meaningful implementation or platform memory; AEA owns operational epic state.

## Conformance

AEA must preserve:

- opt-in skill loading with `disable-model-invocation: true`
- progressive reference loading
- thin command wrappers
- lightweight always-on rule
- specialist transparency using `aea-*` handles
- strict approval gates
- separation between `/docs/epics/` operational state and `/docs/memory/` implementation memory
- AJA memory for meaningful platform changes
