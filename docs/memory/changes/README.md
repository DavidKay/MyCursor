# Change Memory

This folder contains dated implementation journal entries.

Change memory records meaningful implementation changes so future AI agents and human maintainers can understand what changed, where it changed, why it changed, and what context matters for future work.

## Purpose

Use change entries to record one coherent implementation change.

A change entry should help future agents answer:

- What changed?
- Which system area or areas were affected?
- Why was the change made?
- What intent shaped the implementation?
- Which files, modules, rules, skills, commands, or boundaries were affected?
- What behaviour, constraints, risks, or follow-up work should not be forgotten?

## Folder structure

Create change entries under a year-month folder.

Use this path pattern:

- `/docs/memory/changes/YYYY-MM/YYYY-MM-DD-short-description.md`

Examples:

- `/docs/memory/changes/2026-05/2026-05-12-add-aja-cursor-skill.md`
- `/docs/memory/changes/2026-05/2026-05-12-update-aia-aja-integration.md`

Use lowercase kebab-case file names.

## When to create a change entry

Create a change entry after meaningful implementation work that affects:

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

Do not create change entries for:

- trivial formatting
- typo fixes
- purely cosmetic edits
- simple comments with no durable meaning
- mechanical renames with no behavioural or conceptual change
- exploratory discussion that does not change the project

## One entry per coherent change

Create one change entry for one coherent implementation task.

Do not create separate entries for every file unless the work genuinely spans unrelated concerns.

If a task affects multiple areas, create one change entry and link it to each relevant area memory file.

## What to include

A change entry should include:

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

Use `/docs/memory/templates/change-entry-template.md` when creating a new entry.

## Quality standard

Change memory should be:

- factual
- concise
- implementation-relevant
- clear about intent
- clear about affected areas
- useful to future agents

Change memory should not be:

- a duplicate of the diff
- a generic status update
- unsupported speculation
- a replacement for pull request descriptions
- a claim that work is complete when completion has not been verified

## Relationship to area memory

Change entries describe dated implementation events.

Area memory under `/docs/memory/areas/` describes the current state of a durable system area.

After meaningful implementation work, normally update both:

- the relevant area memory file
- one dated change entry