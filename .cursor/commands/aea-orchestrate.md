# AEA — orchestrate epic delivery

Run an **AEA (AI Epic Army)** orchestration session for an approved epic under `/docs/epics/`.

Use this command when the user wants AEA to continue an epic lifecycle by selecting the next ready story, coordinating APA, AIA, AVA, and AJA handoffs, and updating epic state.

## Preferred invocation

Use the **project skill `aea`** and apply the workflow from:

- @.cursor/skills/aea/SKILL.md
- @.cursor/skills/aea/references/AEA Runtime Prompt.md
- @.cursor/skills/aea/references/AEA Epic State Model.md
- @.cursor/skills/aea/references/AEA Orchestration Model.md
- @.cursor/skills/aea/references/AEA Output Template.md

## Task

Resume or continue an approved epic, select the next ready story, coordinate downstream tools, and update operational epic state.

## Execution

1. Read `/docs/epics/index.md` and the target epic state.
2. Identify current active story, next recommended story, blockers, and approvals.
3. Stop if the epic or story lacks required approval or acceptance criteria.
4. Recommend or invoke APA for story planning when approved.
5. Recommend or invoke AIA for implementation when an AIA-ready brief exists.
6. Recommend or invoke AVA for review after implementation.
7. Recommend or invoke AJA after meaningful implementation work.
8. Update story status and orchestration log after each handoff.
9. Stop on unresolved blockers, material ambiguity, or user approval points.

If no target epic is specified, ask which epic under `/docs/epics/` should be orchestrated.
