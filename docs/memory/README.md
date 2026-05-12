# Project Memory

This folder contains lightweight implementation memory for this repository.

It is maintained by **AJA (AI Journalling Army)** and is intended to help future AI agents and human maintainers understand what has changed, where it changed, why it changed, and what context matters for future work.

Project memory is not a replacement for source control, pull request descriptions, ADRs, tests, or formal documentation. It is a small, repo-local context layer for preserving useful implementation knowledge between sessions.

## When to read this folder

Read this folder before meaningful work that touches:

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

Start with:

- `/docs/memory/index.md`

Then read any relevant files under:

- `/docs/memory/areas/`
- `/docs/memory/decisions/`
- `/docs/memory/changes/`

## When to update this folder

Update this folder after meaningful implementation work.

A memory update is usually required when work changes:

- meaningful behaviour
- architecture
- integration boundaries
- configuration
- testing strategy
- agent behaviour
- project conventions
- future implementation guidance

A memory update is usually not required for:

- trivial formatting
- typo fixes
- purely cosmetic edits
- mechanical renames with no behavioural or conceptual change
- exploratory discussion that does not change the project

## Memory areas

Area memory lives under:

- `/docs/memory/areas/`

Area memory files are durable summaries of system areas.

They should explain the current implementation shape, important intent, boundaries, constraints, risks, and guidance for future agents.

Area memory should be curated. Update stale statements instead of appending contradictory notes.

## Change entries

Change memory lives under:

- `/docs/memory/changes/YYYY-MM/`

Change entries are dated implementation journal notes.

Each change entry should describe one coherent implementation change and explain what changed, where it changed, why it changed, and what future agents need to know.

## Decision records

Decision memory lives under:

- `/docs/memory/decisions/`

Decision records are used sparingly for durable choices that future agents should respect.

Not every implementation change needs a decision record.

## Templates

Templates live under:

- `/docs/memory/templates/change-entry-template.md`
- `/docs/memory/templates/area-memory-template.md`
- `/docs/memory/templates/decision-memory-template.md`

Use these templates when creating new memory files.

## Quality standard

Memory should be:

- factual
- concise
- implementation-relevant
- scoped to this repository
- clear about intent
- clear about affected areas
- clear about behaviour or design implications
- clear about risks, constraints, and follow-up work

Memory should not be:

- marketing language
- vague status reporting
- a duplicate of the diff
- unsupported speculation
- a replacement for formal documentation
- a dumping ground for every minor code detail

## AJA commands

Use these Cursor commands when available:

- `/aja-update-memory` — update project memory after implementation work
- `/aja-verify-memory` — check whether project memory is adequate for a change

## Relationship to AIA and AVA

AJA can be used standalone.

When AIA and AJA are both installed, AIA should update memory after meaningful implementation work.

When AVA and AJA are both installed, AVA should verify memory for meaningful implementation changes.