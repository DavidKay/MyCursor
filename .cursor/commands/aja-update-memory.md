# AJA — update implementation memory

Run an **AJA (AI Journalling Army)** memory update for the current implementation work.

Use this command after meaningful code, configuration, architecture, integration, testing, or behaviour changes have been made.

## Preferred invocation

Use the **project skill `aja`** and apply the AJA memory update workflow from:

- @.cursor/skills/aja/SKILL.md
- @.cursor/skills/aja/references/AJA Runtime Prompt.md
- @.cursor/skills/aja/references/AJA Master Prompt.md
- @.cursor/skills/aja/references/AJA Memory Templates.md
- @.cursor/skills/aja/references/AJA Memory Quality Standard.md

If available, use the specialist:

- @.cursor/agents/aja-memory-journal-agent.md

## Task

Review the current implementation changes and update `/docs/memory/` so future agents and human maintainers can understand:

- what changed
- where it changed
- why it changed
- what intent shaped the implementation
- what behaviour, constraints, risks, or follow-up work future agents need to know

## Required memory locations

Read first:

- `/docs/memory/index.md`
- any relevant files under `/docs/memory/areas/`

Update or create as needed:

- relevant files under `/docs/memory/areas/`
- a dated change entry under `/docs/memory/changes/YYYY-MM/`

Use templates from:

- `/docs/memory/templates/change-entry-template.md`
- `/docs/memory/templates/area-memory-template.md`
- `/docs/memory/templates/decision-memory-template.md`

If the templates do not exist yet, use the formats defined in `@.cursor/skills/aja/references/AJA Memory Templates.md`.

## Execution

1. Inspect the current task, implementation summary, changed files, or diff.
2. Decide whether the change is meaningful enough to require memory.
3. If no memory update is required, explain why and stop.
4. Read existing `/docs/memory/index.md` and relevant area memory files.
5. Identify the affected system area or areas.
6. Update relevant area memory files with current, durable context.
7. Add a dated change entry under `/docs/memory/changes/YYYY-MM/`.
8. Record any follow-up work, open risks, constraints, or future-agent guidance.
9. Avoid speculative claims. If intent is unclear, say so rather than inventing it.
10. Report which memory files were created or updated.

## Memory update rules

Memory must be:

- factual
- concise
- implementation-relevant
- written for future agents and maintainers
- clear about intent and behaviour
- clear about risks and follow-up work
- scoped to the repository and affected system area

Memory must not be:

- marketing language
- vague status reporting
- a duplicate of the commit diff
- a replacement for ADRs or formal documentation
- a place to store unsupported assumptions
- a place to claim work was completed if it was not verified

## Final response

Return a concise summary with these sections:

### AJA memory update result

State whether memory was updated.

### Files updated

List each memory file created or changed.

### Areas affected

List the system areas recorded.

### Notes

Mention unresolved ambiguity, skipped memory updates, risks, or follow-up work.