# APA — staged planning brief

Run a broader **APA (AI Planning Army)** planning session for a complex, cross-functional, dependency-heavy, or high-ambiguity request.

Use this command when the user needs multiple delivery phases, dependency ordering, risk reduction, and clear handoff briefs before implementation begins.

## Preferred invocation

Use the **project skill `apa`** and apply the workflow from:

- @.cursor/skills/apa/SKILL.md
- @.cursor/skills/apa/references/APA Runtime Prompt.md
- @.cursor/skills/apa/references/APA Tool Contract.md
- @.cursor/skills/apa/references/APA Planning Model.md
- @.cursor/skills/apa/references/APA Specialist Selection Matrix.md
- @.cursor/skills/apa/references/APA Output Template.md

Relevant specialists may include:

- @.cursor/agents/Product Scope Planner.md
- @.cursor/agents/Technical Sequencing Planner.md
- @.cursor/agents/Risk and Test Planner.md
- @.cursor/agents/Rollout and Dependency Planner.md

## Task

Produce a staged delivery plan with small implementation-ready phases and a first-phase brief ready for AIA.

## Execution

1. Classify the planning scope and ambiguity.
2. Use the relevant APA specialists for product scope, technical sequencing, risk/testing, and rollout/dependency concerns.
3. Integrate specialist notes into one phased plan.
4. Identify blocking questions, non-blocking assumptions, and dependency order.
5. Produce the first-phase AIA-ready brief.
6. Recommend AVA review triggers and AJA memory expectations.
7. Do not modify code or start implementation unless the user explicitly asks.

If the request is actually narrow, de-escalate to the standard APA planning flow.
