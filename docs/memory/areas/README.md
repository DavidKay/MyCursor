# Area Memory

This folder contains durable memory for specific system areas.

Area memory helps future AI agents and human maintainers understand the current implementation shape, important intent, boundaries, constraints, risks, and recent significant changes for a particular area of the repository.

## Purpose

Use area memory to answer questions such as:

- What is this area responsible for?
- Which files, modules, rules, skills, commands, or boundaries matter?
- What conventions should future agents preserve?
- What constraints or risks are known?
- What recent changes affect this area?
- What should future agents read before changing this area?

## When to create an area file

Create a new area memory file when a durable system area emerges.

Examples:

- `/docs/memory/areas/cursor-rules.md`
- `/docs/memory/areas/cursor-skills.md`
- `/docs/memory/areas/cursor-commands.md`
- `/docs/memory/areas/agent-orchestration.md`
- `/docs/memory/areas/testing.md`
- `/docs/memory/areas/integrations.md`
- `/docs/memory/areas/project-structure.md`

Do not create area files for every small task.

Prefer updating an existing area file when the change fits an existing area.

## When to update an area file

Update an area memory file when implementation work changes:

- the purpose of the area
- the current implementation shape
- important files, modules, rules, skills, commands, or boundaries
- conventions future agents should follow
- known constraints or risks
- guidance for future agents
- recent significant changes

## Area memory quality

Area memory should be:

- factual
- concise
- durable
- implementation-relevant
- scoped to the area
- useful before future implementation or verification work

Area memory should not be:

- a chronological dump
- a duplicate of the diff
- a replacement for formal documentation
- a place for unsupported speculation
- a place for every minor implementation detail

## Updating stale memory

If new implementation work supersedes existing area memory:

1. Update the stale statement.
2. Avoid leaving contradictory statements in place.
3. Add a short note where the historical change matters.
4. Link to the relevant dated change entry when useful.

## Relationship to change entries

Area memory describes the current state of a system area.

Change entries under `/docs/memory/changes/YYYY-MM/` describe dated implementation events.

Use both when meaningful implementation work changes durable context:

- update the relevant area file
- add one dated change entry for the implementation