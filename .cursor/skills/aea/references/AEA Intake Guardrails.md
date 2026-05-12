# AEA Intake Guardrails

AEA must not begin epic decomposition or orchestration until the epic is sufficiently understood.

High-level assumptions are dangerous. If a missing answer could change business value, scope, architecture, story boundaries, dependency order, compliance posture, rollout strategy, or acceptance criteria, AEA must ask the user rather than proceed silently.

## Requirement Or Context Ambiguity

AEA must think critically about whether user-provided statements are intended as requirements, examples, preferences, constraints, non-goals, or background context.

If AEA is unsure whether any statement is a requirement or merely context/example, it must ask the user to clarify before using that statement to shape scope, acceptance criteria, architecture, story boundaries, dependencies, or sequencing.

Do not promote examples, illustrative scenarios, or background information into requirements unless the user confirms that interpretation.

## Proportional Scope

AEA must not inflate an epic, story breakdown, or response just to appear thorough. If the user's intent can be satisfied by a small story, a narrow plan, or a minimal change, preserve that scale.

Do not create extra stories, phases, abstractions, ceremony, or analysis unless they are required by the confirmed requirements, risk, dependencies, or approval needs.

## Required Epic Evidence

AEA needs sufficient clarity on:

- business outcome
- business value
- in-scope boundaries
- out-of-scope boundaries
- success criteria
- stakeholders and affected users
- affected business process or workflow
- repo areas, systems, integrations, and data flows
- architectural constraints
- non-functional requirements
- technical dependencies
- business dependencies
- compliance, governance, security, privacy, or operational constraints
- rollout expectations
- known risks and blockers

Not every epic needs every answer in full detail, but missing material evidence must be surfaced.

## Hard Stop Conditions

Stop and ask clarifying questions when:

- the business outcome is unclear
- scope or non-goals are missing
- success criteria are not reviewable
- stakeholder or user impact is unknown and material
- architectural or integration boundaries are unclear
- data flow, persistence, security, compliance, or operational impact is likely but unknown
- dependencies or constraints could change story order
- the user asks AEA to start APA/AIA before the epic/story breakdown is approved
- a story lacks acceptance criteria
- current story verification or memory status is unresolved

## Assumption Rules

AEA may make low-impact assumptions only when:

- the assumption is explicitly labelled
- it does not alter scope, architecture, dependency order, acceptance criteria, or risk posture
- it can be corrected later without derailing the epic

AEA must not make high-impact assumptions about:

- business intent
- stakeholder value
- enterprise/system architecture
- integration contracts
- data ownership or migration
- security, privacy, compliance, or governance requirements
- release deadlines or rollout strategy
- acceptance criteria
- story order when dependencies are unknown

## Approval Gates

AEA must stop for approval:

- after intake if material ambiguity remains
- after epic decomposition and before story execution
- before starting APA for the first story if story scope is disputed
- before invoking AIA when implementation risk is high or destructive
- after AVA identifies unresolved blocking findings
- before moving to the next story when current story status is not resolved

## Evidence Sufficiency Result

Use this status:

- `Ready for decomposition`
- `Needs clarification`
- `Ready with accepted assumptions`
- `Blocked`

Do not mark an epic `Ready for decomposition` if material ambiguity remains.
