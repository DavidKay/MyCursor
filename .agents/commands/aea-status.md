# AEA — epic status

Run an **AEA (AI Epic Army)** status session for repo-local epic delivery state.

Use this command when the user wants to know which epics exist, what stories are in progress, what is blocked, and what story should be planned or implemented next.

## Preferred invocation

Use the **project skill `aea`** and apply the workflow from:

- @.cursor/skills/aea/SKILL.md
- @.cursor/skills/aea/references/AEA Epic State Model.md
- @.cursor/skills/aea/references/AEA Orchestration Model.md
- @.cursor/skills/aea/references/AEA Output Template.md

## Task

Inspect `/docs/epics/` and report epic and story delivery status.

## Execution

1. Read `/docs/epics/index.md`.
2. Read the requested epic state, or summarize all known epics if no target is specified.
3. Report current active story, next recommended story, blockers, approvals, and recent handoffs.
4. Recommend the next safe action.
5. Do not change state unless the user asks to update status or continue orchestration.

If `/docs/epics/` does not exist, explain that no AEA epic state has been created yet.
