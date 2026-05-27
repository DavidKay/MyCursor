# AEA — epic intake and decomposition

Run an **AEA (AI Epic Army)** intake session for a high-level business requirement, product capability, technical initiative, or large repo-level change.

Use this command when the user wants an epic validated, decomposed into ordered stories, and persisted into repo-local epic state.

## Preferred invocation

Use the **project skill `aea`** and apply the workflow from:

- @.cursor/skills/aea/SKILL.md
- @.cursor/skills/aea/references/AEA Runtime Prompt.md
- @.cursor/skills/aea/references/AEA Tool Contract.md
- @.cursor/skills/aea/references/AEA Intake Guardrails.md
- @.cursor/skills/aea/references/AEA Epic State Model.md
- @.cursor/skills/aea/references/AEA Orchestration Model.md
- @.cursor/skills/aea/references/AEA Specialist Selection Matrix.md
- @.cursor/skills/aea/references/AEA Output Template.md

## Task

Validate epic-level evidence, ask clarifying questions for material ambiguity, decompose the approved epic into ordered stories, and prepare `/docs/epics/` state.

## Execution

1. Validate the epic against AEA intake guardrails.
2. Stop and ask questions when material ambiguity exists.
3. Use relevant AEA architecture specialists when scope, system impact, or risk warrants it.
4. Decompose the epic into small, incremental, testable stories only when the evidence bar is met.
5. Create or update `/docs/epics/` state.
6. Stop for user approval before starting APA, AIA, AVA, or AJA orchestration.
7. Report evidence sufficiency, story breakdown, state paths, blockers, and approval request.

If scope is unclear, ask for the missing business outcome, non-goals, success criteria, stakeholders, architecture context, dependencies, risks, or constraints before decomposing.
