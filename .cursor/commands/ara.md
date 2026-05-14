# ARA — AI Remembering Army

Run **ARA (AI Remembering Army)** for developer-requested, short-lived conversational remembrance.

Use this command when the developer asks the agent to remember, recall, review, forget, edit, or promote temporary conversational guidance.

## Preferred invocation

Use the **project skill `ara`** and apply the workflow from:

- @.cursor/skills/ara/SKILL.md
- @.cursor/skills/ara/references/ARA Runtime Prompt.md
- @.cursor/skills/ara/references/ARA Tool Contract.md
- @.cursor/skills/ara/references/ARA Remembrance Store.md
- @.cursor/skills/ara/references/ARA Output Template.md

Optional specialist:

- @.cursor/agents/ara-remembrance-reviewer.md

## Task

Handle the requested ARA action:

- remember a developer-requested item
- recall active remembrances
- review due remembrances
- forget or edit an item when instructed
- recommend or perform promotion to rules, AJA, docs, or another appropriate destination

## Execution

1. Read `docs/ara/remembrance-store.md` before applying or changing remembered items.
2. Store only explicit developer-requested remembrances.
3. Preserve the minimal Markdown template: created date, review date, and statement.
4. Default review dates to two days after creation unless the developer specifies otherwise.
5. Refuse or redirect content that belongs in rules, AJA memory, docs, APA, AEA, or a task tracker.
6. Report the action taken, review status, and whether specialist subagents were used.

If scope is unclear, ask for the exact statement to remember or the specific item to recall, review, forget, edit, or promote.
