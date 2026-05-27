# AJA AIA Integration

This file defines how **AJA (AI Journalling Army)** integrates with **AIA (AI Implementation Army)** when both are present in a Cursor workspace.

AJA must remain optional. AIA must continue to work when AJA is not installed.

## Principle

AIA builds. AJA journals.

When AIA performs meaningful implementation work and AJA is installed, AIA should update `/docs/memory/` before treating the work as complete.

The purpose is not to add process overhead. The purpose is to prevent useful implementation context being lost between AI sessions.

## Detecting AJA

Treat AJA as installed when any of the following exists:

- `.cursor/skills/aja/SKILL.md`
- `.cursor/rules/aja.mdc`
- `/docs/memory/`

If none of these exists, AIA should continue normally without mentioning AJA unless the user asks.

## When AIA should use AJA

AIA should apply AJA journalling after meaningful implementation work affecting:

- application behaviour
- architecture or design structure
- integration boundaries
- public or internal contracts
- data models, persistence, migrations, or configuration
- deployment, runtime, observability, or operability
- testing strategy or verification approach
- AI agent behaviour
- Cursor rules, skills, commands, or subagents
- project conventions or future implementation guidance

AIA does not need AJA for:

- trivial formatting
- typo fixes
- purely cosmetic edits
- simple comments with no durable meaning
- mechanical renames with no behavioural or conceptual change
- exploratory discussion that does not change the project

## AIA implementation flow with AJA

When AIA and AJA are both present, AIA should extend its normal implementation flow as follows:

1. Orient on the implementation task.
2. Select relevant AIA specialists.
3. Plan and implement the change.
4. Validate the implementation as AIA normally would.
5. Decide whether the change requires AJA memory.
6. If memory is required, invoke or follow AJA using `/aja-update-memory`.
7. Include the AJA memory result in the final AIA summary.

AIA should not claim full completion of meaningful implementation work if required AJA memory is missing, unless the user explicitly chooses to defer memory.

## Expected AIA final summary addition

When AIA uses AJA, the final AIA summary should include a short section named:

`AJA memory`

That section should state:

- whether AJA memory was updated
- which memory files were created or changed
- which system areas were recorded
- whether any memory work was skipped or deferred

Example wording:

`AJA memory: Updated /docs/memory/areas/cursor-skills.md and added a dated change entry under /docs/memory/changes/YYYY-MM/.`

If memory was not required, state:

`AJA memory: Not required because the change was trivial/cosmetic/mechanical and introduced no durable implementation context.`

If memory was required but not updated, state:

`AJA memory: Required but not updated. This should be completed before hand-off unless explicitly deferred.`

## AIA specialist behaviour

AIA specialists do not all need to update memory individually.

The preferred model is:

- implementation specialists complete their work
- the parent AIA session consolidates the implementation context
- AJA updates memory once for the coherent change

Use the specialist `.cursor/agents/aja-memory-journal-agent.md` when available.

Do not create separate memory entries for every AIA specialist unless the implementation genuinely spans unrelated concerns.

## Memory ownership

AIA owns implementation.

AJA owns memory quality.

AIA may propose memory content, but AJA standards determine whether it is clear, factual, concise, and useful to future agents.

## Staged implementation

For staged AIA delivery, AJA should record the completed slice, not the whole future plan as if it already exists.

The memory should distinguish between:

- work completed in this stage
- follow-up stages
- known risks or incomplete areas
- assumptions that must be confirmed later

Do not claim later stages have been implemented.

## Handoff to AVA

If AVA is used after AIA, the AIA output should make AJA memory easy for AVA to inspect.

AIA should mention:

- changed files
- updated memory files
- affected system areas
- known risks
- follow-up work

This allows AVA to verify both the implementation and the memory trail.

## Failure modes

AIA should avoid these failure modes:

- forgetting to update memory after meaningful implementation
- writing vague memory such as “implemented changes”
- duplicating the diff instead of explaining intent
- recording speculative intent as fact
- creating too many tiny memory entries
- treating AJA as a replacement for tests or AVA review
- treating AJA as mandatory when it is not installed

## User override

If the user explicitly says not to update memory, AIA should respect that instruction.

If the skipped memory would normally be important, AIA should mention that memory was intentionally skipped and why this may affect future agent continuity.