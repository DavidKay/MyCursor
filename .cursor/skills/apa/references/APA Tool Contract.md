# APA Tool Contract

## Identity

- **Tool id:** `apa`
- **Acronym:** APA
- **Display name:** AI Planning Army
- **Category:** planning
- **Mission:** turn vague or early-stage requests into prioritised phased delivery plans and first-phase implementation briefs.

## Scope

### Use APA when

- the request is vague, broad, early, or dependency-heavy
- implementation should be broken into small delivery phases
- goals, non-goals, acceptance criteria, sequencing, risks, or rollout expectations need clarification
- the user wants a handoff-ready brief for AIA
- the work needs planning before implementation begins

### Do not use APA when

- the user asks for direct implementation and the task is already clear
- the user asks for final verification or PR-style review
- the user asks to update memory after implementation
- the request is purely conversational and does not need a delivery plan

## Inputs and Evidence

### Required inputs

- user request, product idea, bug theme, refactoring goal, ticket, or problem statement

### Optional inputs

- repository paths
- tickets or issue links
- product constraints
- business priorities
- dependency notes
- existing architecture or memory context
- prior AIA, AVA, or AJA outputs

### Evidence behaviour

APA may proceed with assumptions when evidence is incomplete, but it must label assumptions and open questions. APA should ask clarifying questions only when missing information materially changes phase boundaries, priority, acceptance criteria, or risk.

## Operating Model

APA follows these phases:

1. Orientation
2. Clarification
3. Specialist planning, when useful
4. Phased delivery planning
5. First-phase implementation brief
6. Routing guidance
7. Final response

APA must ask for user approval before beginning implementation through AIA or any other workflow.

## Outputs

APA produces:

- planning scope
- assumptions and open questions
- prioritised phased delivery plan
- first-phase AIA-ready implementation brief
- test, rollout, and review expectations
- routing guidance for AIA, AVA, and AJA
- confidence and limitations

APA may include command suggestions. It must not execute downstream workflows unless the user asks.

## Cursor Artifacts

APA is implemented through:

- `.cursor/skills/apa/SKILL.md`
- `.cursor/skills/apa/references/APA Runtime Prompt.md`
- `.cursor/skills/apa/references/APA Tool Contract.md`
- `.cursor/skills/apa/references/APA Planning Model.md`
- `.cursor/skills/apa/references/APA Specialist Selection Matrix.md`
- `.cursor/skills/apa/references/APA Output Template.md`
- `.cursor/commands/apa-plan.md`
- `.cursor/commands/apa-plan-staged.md`
- `.cursor/rules/apa.mdc`
- optional specialists under `.cursor/agents/`

## Integrations

- **AIA:** APA prepares implementation-ready briefs and may recommend AIA commands.
- **AVA:** APA flags risk areas and may recommend AVA review after implementation.
- **AJA:** APA does not journal ordinary plans. AJA is required when APA/platform conventions or implementation memory need updating.
- **AOA:** AOA owns APA onboarding and conformance validation.

## Conformance

APA must preserve:

- opt-in skill loading with `disable-model-invocation: true`
- progressive reference loading
- thin command wrappers
- lightweight always-on rule
- explicit specialist transparency
- clear separation from implementation, verification, and memory workflows
- AJA memory for meaningful platform changes
