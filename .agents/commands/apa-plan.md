# APA — planning brief

Run an **APA (AI Planning Army)** planning session for a product, engineering, bug, or refactoring request before implementation begins.

Use this command when the user wants a prioritised phased delivery plan and first-phase AIA-ready implementation brief.

## Preferred invocation

Use the **project skill `apa`** and apply the workflow from:

- @.cursor/skills/apa/SKILL.md
- @.cursor/skills/apa/references/APA Runtime Prompt.md
- @.cursor/skills/apa/references/APA Tool Contract.md
- @.cursor/skills/apa/references/APA Planning Model.md
- @.cursor/skills/apa/references/APA Specialist Selection Matrix.md
- @.cursor/skills/apa/references/APA Output Template.md

Specialist behaviour is defined under `.cursor/agents/`. Pull in only the APA specialists that match the planning request. Do not load every specialist for narrow planning work.

## Task

Clarify the request, identify assumptions and dependencies, produce a phased delivery plan, and prepare the first-phase brief for AIA.

## Execution

1. Orient on the user request, available evidence, ambiguity, and likely affected areas.
2. Select APA specialists only when planning breadth or risk warrants it.
3. Clarify goals, non-goals, acceptance criteria, assumptions, dependencies, risks, test expectations, and rollout considerations.
4. Break the work into small prioritised phases.
5. Produce a first-phase AIA-ready implementation brief.
6. Recommend next commands for AIA, AVA, and AJA where useful.
7. Do not modify code or start implementation unless the user explicitly asks.
8. State whether AJA memory is required.

If scope is unclear, ask only the questions that materially affect the plan.
