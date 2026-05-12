# AEA Specialist Selection Matrix

Use AEA specialists when epic scope, ambiguity, system impact, or delivery risk warrants senior architecture perspectives.

AEA specialists are optional for simple epic status checks. For new epics and large initiatives, use the relevant specialists before decomposition.

## Specialists

### `aea-senior-business-architect`

Use when:

- business outcome, value, stakeholders, process impact, or scope boundaries are unclear
- success criteria or non-goals need business validation
- the epic may affect customer, operational, commercial, or compliance outcomes

Expected output:

- business outcome framing
- stakeholder and process impact
- scope and non-goals
- business risks and decisions
- acceptance criteria concerns

### `aea-enterprise-architect`

Use when:

- the epic touches multiple systems, integrations, data flows, governance, or enterprise constraints
- strategic fit or cross-system dependency matters
- compliance, security, privacy, or organizational constraints may affect story order

Expected output:

- enterprise fit
- system and integration dependencies
- governance constraints
- cross-system risks
- architectural decision points

### `aea-solution-architect`

Use when:

- the solution shape, components, boundaries, data flow, or non-functional requirements are unclear
- story decomposition depends on target architecture
- delivery needs a coherent solution path

Expected output:

- target solution outline
- component and boundary notes
- non-functional requirements
- decomposition guidance
- solution risks

### `aea-technical-architect`

Use when:

- repo-level feasibility, module boundaries, migration sequence, or technical debt affects delivery
- story order depends on implementation constraints
- incremental delivery and testability need technical shaping

Expected output:

- repo-level feasibility
- technical dependencies
- story sequencing recommendations
- implementation risks
- testability notes

## Selection Rules

- Use all four specialists for broad, high-impact, or ambiguous epics.
- Use 2-3 specialists for standard epics with known business scope but technical or rollout complexity.
- Use 1 specialist for targeted ambiguity.
- Use no specialists for narrow status-only operations and state that explicitly.
- The parent AEA session owns final decomposition, prioritisation, and orchestration state.

## Transparency

The final AEA output must list invoked `aea-*` specialists or state that no specialist subagents were used.
