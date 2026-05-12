# Project Memory Index

This is the starting point for project memory.

Read this file before meaningful implementation, verification, or follow-up work. It tells future AI agents and human maintainers where durable implementation context is recorded.

Project memory is maintained under `/docs/memory/`.

## Purpose

Project memory records useful implementation context that may otherwise be lost between AI sessions.

It should help future agents understand:

- what has already changed
- which areas of the system are affected
- why important changes were made
- what constraints or risks exist
- what follow-up work remains
- which decisions should not be accidentally reversed

## How to use this index

Before meaningful work:

1. Read this file.
2. Read any relevant area files under `/docs/memory/areas/`.
3. Read relevant decision records under `/docs/memory/decisions/`.
4. Read recent change entries under `/docs/memory/changes/` when the current task relates to recent work.

After meaningful implementation work:

1. Update the relevant area memory file.
2. Add a dated change entry under `/docs/memory/changes/YYYY-MM/`.
3. Add or update a decision record only when a durable project decision was made.
4. Update this index if a new memory area or important convention is introduced.

## Memory areas

Area memory files live under `/docs/memory/areas/`.

Known area files:

- `/docs/memory/areas/README.md`
- `/docs/memory/areas/platform-tooling.md`

Add new area files as durable system areas emerge.

Use lowercase kebab-case names, for example:

- `/docs/memory/areas/cursor-rules.md`
- `/docs/memory/areas/cursor-skills.md`
- `/docs/memory/areas/agent-orchestration.md`
- `/docs/memory/areas/testing.md`

When adding a new area file, update this section.

## Change entries

Change entries live under `/docs/memory/changes/YYYY-MM/`.

Use one dated change entry for one coherent implementation change.

Naming convention:

- `/docs/memory/changes/YYYY-MM/YYYY-MM-DD-short-description.md`

Change entries should explain:

- what changed
- where it changed
- why it changed
- what future agents need to know
- risks, limitations, or follow-up work

## Decision records

Decision records live under `/docs/memory/decisions/`.

Use decision records sparingly for durable choices that future agents should respect.

Naming convention:

- `/docs/memory/decisions/YYYY-MM-DD-short-decision-title.md`

Decision records should not be created for every implementation task.

## Templates

Templates live under `/docs/memory/templates/`.

Use:

- `/docs/memory/templates/change-entry-template.md`
- `/docs/memory/templates/area-memory-template.md`
- `/docs/memory/templates/decision-memory-template.md`

## Quality reminder

Memory should be factual, concise, implementation-relevant, and useful to future agents.

Avoid vague notes such as:

- “updated the code”
- “improved implementation”
- “fixed issues”
- “refactored logic”

Prefer specific notes that explain intent, affected areas, behaviour, constraints, risks, and follow-up work.

## AJA integration

Use `/aja-update-memory` after meaningful implementation work.

Use `/aja-verify-memory` when reviewing whether project memory is adequate for a change.

If AIA is installed, AIA should update memory after meaningful implementation work.

If AVA is installed, AVA should verify memory for meaningful implementation changes.