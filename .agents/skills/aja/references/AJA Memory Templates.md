# AJA Memory Templates

This file defines which memory templates AJA should use and where those templates live.

The actual copyable templates should live under `/docs/memory/templates/`, not inside this reference file.

## Template locations

AJA uses these project-local templates:

- `/docs/memory/templates/change-entry-template.md`
- `/docs/memory/templates/area-memory-template.md`
- `/docs/memory/templates/decision-memory-template.md`

If these files do not exist, AJA may create them using the required structure described below.

## Change entry template

Use `/docs/memory/templates/change-entry-template.md` when creating dated implementation journal entries under `/docs/memory/changes/YYYY-MM/`.

A change entry should capture:

- date
- title
- affected area or areas
- intent
- what changed
- why it changed
- files, modules, or boundaries affected
- behaviour notes
- design notes
- risks or limitations
- follow-up work
- related area memory
- related decisions, where applicable

Use change entries for coherent implementation changes.

Do not create multiple change entries for one coherent task unless the task genuinely spans unrelated concerns.

## Area memory template

Use `/docs/memory/templates/area-memory-template.md` when creating or updating durable area summaries under `/docs/memory/areas/`.

An area memory file should capture:

- area purpose
- current implementation shape
- important files, modules, rules, skills, commands, or boundaries
- important conventions
- known constraints
- known risks
- recent significant changes
- related change entries
- related decision records
- guidance for future agents

Area memory should be curated. Update stale statements instead of appending contradictory notes.

## Decision memory template

Use `/docs/memory/templates/decision-memory-template.md` when creating durable decision notes under `/docs/memory/decisions/`.

A decision memory file should capture:

- date
- decision title
- status
- context
- decision
- rationale
- consequences
- alternatives considered, if known
- affected areas
- follow-up work
- related change entries

Use decision memory sparingly.

Not every implementation change needs a decision record.

## Naming conventions

Use lowercase kebab-case file names.

For change entries, use:

- `/docs/memory/changes/YYYY-MM/YYYY-MM-DD-short-description.md`

For area memory, use:

- `/docs/memory/areas/area-name.md`

For decisions, use:

- `/docs/memory/decisions/YYYY-MM-DD-short-decision-title.md`

## Template use rules

When creating memory:

1. Prefer existing area files when the affected area already exists.
2. Create new area files only when the change introduces a durable area.
3. Create exactly one change entry for one coherent implementation task.
4. Create decision records only for durable decisions.
5. Update `/docs/memory/index.md` when new area or decision files are introduced.
6. Keep memory concise enough for future agents to read quickly.

## Fallback behaviour

If `/docs/memory/templates/` does not exist, AJA may still create useful memory using the required structures described in this file.

If templates exist, follow them unless they conflict with AJA’s quality standard.