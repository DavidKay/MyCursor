# AIA — structured implementation

Run a structured **AIA (AI Implementation Army)** implementation session for the task, ticket, files, or repo area the user indicates.

## Preferred invocation

Use the **project skill `aia`** (type `/aia` in Agent chat, or ensure `.cursor/skills/aia/SKILL.md` and its `references/` are in context).

## Required context

If the skill is not auto-attached, include these reference files:

- @.cursor/skills/aia/references/AIA Runtime Prompt.md
- @.cursor/skills/aia/references/AIA Master Prompt.md
- @.cursor/skills/aia/references/AIA Specialist Selection Matrix.md
- @.cursor/skills/aia/references/AIA Delivery Modes and Escalation Rules.md

Optional navigation:
- @.cursor/skills/aia/references/AIA Master Index.md

Specialist behaviour is defined under `.cursor/agents/`. Pull in only the specialist specs that match the change. Do not load every specialist by default.

## Execution

1. Follow the **AIA Runtime Prompt** for session flow and final output shape.
2. Obey the **Master Prompt** for identity, implementation doctrine, and reporting rules.
3. Select specialists deterministically using **AIA Specialist Selection Matrix**.
4. Choose delivery mode using **AIA Delivery Modes and Escalation Rules**.
5. Produce a compact implementation plan before coding when the task warrants it.
6. Implement and then run a coherence pass for obvious omissions and follow-on work.
7. In the human-facing final output, include **AIA execution** transparency by listing which `aia-*` specialists were used, or state explicitly that specialist subagents were not invoked.

If scope is unclear, ask what to implement, which files are involved, or what the intended outcome should be.
