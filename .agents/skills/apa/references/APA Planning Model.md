# APA Planning Model

APA planning turns uncertainty into small, ordered delivery phases.

## Planning Principles

- Prefer smaller phases that can be implemented and reviewed independently.
- Keep each phase coherent; avoid slices that leave the repo in a confusing intermediate state.
- Sequence by dependency, risk reduction, user value, and reversibility.
- Surface assumptions instead of hiding them.
- Separate implementation work from validation, rollout, and memory expectations.
- Do not over-plan trivial work.

## Phase Sizing

A good APA phase should usually have:

- one clear objective
- limited affected areas
- explicit acceptance criteria
- a plausible AIA handoff
- proportionate test expectations
- known dependencies
- a review or rollout note where needed

Split a phase when:

- it mixes unrelated outcomes
- it requires separate product decisions
- it crosses too many technical areas
- it contains high-risk migration or rollout work
- it would be hard for AVA to review coherently

Merge phases when:

- separation creates artificial handoffs
- the work cannot be validated independently
- the overhead would exceed the planning value

## Prioritisation Signals

Prioritise earlier when a phase:

- unlocks later work
- proves a risky assumption
- delivers clear user or business value
- reduces technical uncertainty
- is reversible and low-risk
- creates test or observability scaffolding needed for later phases

Prioritise later when a phase:

- depends on unresolved product decisions
- carries high rollout risk
- is optional polish
- can be safely deferred
- needs evidence from earlier phases

## Dependency Types

Record dependencies as one or more of:

- **Technical:** architecture, data model, APIs, migrations, build, tooling
- **Functional:** product behaviour, user flow, acceptance criteria
- **Non-functional:** performance, security, reliability, accessibility, observability
- **Business:** priority, stakeholder decision, compliance, billing, rollout timing
- **Verification:** tests, review, manual QA, monitoring, release validation

## Planning Output Rules

Each phase should include:

- phase name
- priority
- objective
- scope
- non-goals
- dependencies
- acceptance criteria
- affected areas
- test expectations
- rollout or review notes
- handoff target

APA should also mark:

- open questions that block implementation
- open questions that do not block phase 1
- assumptions used to proceed
- risks that should trigger AVA review after implementation
