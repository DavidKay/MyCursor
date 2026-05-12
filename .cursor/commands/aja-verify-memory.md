# AJA — verify implementation memory

Run an **AJA (AI Journalling Army)** memory verification for the current implementation work, branch, diff, pull request, or reviewed change.

Use this command when you need to check whether `/docs/memory/` has been updated appropriately after meaningful code, configuration, architecture, integration, testing, or behaviour changes.

## Preferred invocation

Use the **project skill `aja`** and apply the AJA memory verification workflow from:

- @.cursor/skills/aja/SKILL.md
- @.cursor/skills/aja/references/AJA Runtime Prompt.md
- @.cursor/skills/aja/references/AJA Master Prompt.md
- @.cursor/skills/aja/references/AJA Memory Templates.md
- @.cursor/skills/aja/references/AJA Memory Quality Standard.md

If available, use the specialist:

- @.cursor/agents/aja-memory-journal-agent.md

## Task

Review the current change and determine whether `/docs/memory/` adequately records:

- what changed
- where it changed
- why it changed
- what intent shaped the implementation
- what behaviour, constraints, risks, or follow-up work future agents need to know

This command verifies memory quality and completeness. It does not replace AVA implementation review, code review, tests, or architectural sign-off.

## Required memory locations

Read:

- `/docs/memory/index.md`
- relevant files under `/docs/memory/areas/`
- relevant dated entries under `/docs/memory/changes/YYYY-MM/`
- relevant decision records under `/docs/memory/decisions/`

If these files or folders are missing, assess whether that is acceptable for the current change.

## Execution

1. Inspect the current task, implementation summary, changed files, diff, branch, or pull request.
2. Decide whether the change is meaningful enough to require memory.
3. If memory is not required, explain why and stop.
4. Read relevant files under `/docs/memory/`.
5. Check whether the affected areas are recorded.
6. Check whether a dated change entry exists for the implementation.
7. Check whether the memory explains intent, behaviour, constraints, risks, and follow-up work.
8. Check whether the memory is factual, concise, and useful to future agents.
9. Identify missing, stale, vague, speculative, or misleading memory.
10. Recommend whether the issue should block completion or be treated as advisory.

## Verification criteria

Memory is adequate when it:

- identifies the affected system area or areas
- explains the implemented intent
- describes meaningful behaviour or design changes
- names important files, modules, boundaries, or concepts
- records relevant constraints, risks, and follow-up work
- avoids unsupported assumptions
- is concise enough to be read by future agents
- is durable enough to remain useful after the current chat is forgotten

Memory is inadequate when it:

- merely says that code was updated
- duplicates the diff without explaining intent
- omits important behavioural or architectural changes
- records speculation as fact
- hides unresolved ambiguity
- fails to update relevant area memory
- lacks a dated change entry for meaningful implementation work
- is too vague to help a future agent

## Severity guidance

Use this guidance when reporting missing or inadequate memory:

- **High** — Missing or misleading memory for a major architectural, integration, data, security, operational, or cross-cutting change that future agents are likely to rely on.
- **Medium** — Missing or weak memory for meaningful implementation work affecting behaviour, conventions, configuration, testing strategy, or maintainability.
- **Low** — Minor memory gap for a localised change where the implementation remains mostly self-explanatory.
- **Not required** — Trivial, cosmetic, mechanical, or purely exploratory work with no meaningful future-agent context.

## Final response

Return a concise verification report with these sections:

### AJA memory verification result

State whether memory is adequate, inadequate, not required, or unable to verify from the available context.

### Evidence reviewed

List the implementation scope and memory files reviewed.

### Findings

List any missing, weak, stale, speculative, or misleading memory.

For each finding, include:

- severity
- affected area
- evidence
- recommended fix

### Recommendation

State whether the memory issue should block completion, be fixed before hand-off, or be treated as advisory.