# Decision Memory

This folder contains lightweight decision records for durable project choices.

Decision memory exists so future AI agents and human maintainers do not accidentally reverse or ignore important decisions that shaped the implementation.

Use decision memory sparingly.

Not every implementation change needs a decision record.

## Purpose

Use decision records to capture durable choices such as:

- adopting a project convention
- choosing an architectural pattern
- changing an integration approach
- establishing a memory or documentation process
- selecting a testing or verification strategy
- defining how agents, rules, skills, or commands should behave
- choosing one implementation direction over credible alternatives

Decision records should explain not only what was chosen, but why.

## When to create a decision record

Create a decision record when a choice is likely to affect future work.

Examples:

- adopting AJA for project memory
- deciding that AIA must update AJA memory when installed
- deciding that AVA must verify AJA memory when installed
- choosing to keep memory as markdown rather than using a database or vector store
- establishing a convention that future agents must preserve

Do not create decision records for:

- routine implementation details
- minor refactoring
- typo fixes
- mechanical file moves
- temporary experiments
- decisions that are already fully captured in another formal ADR

## Naming convention

Use lowercase kebab-case file names.

Use this path pattern:

- `/docs/memory/decisions/YYYY-MM-DD-short-decision-title.md`

Examples:

- `/docs/memory/decisions/2026-05-12-adopt-aja-project-memory.md`
- `/docs/memory/decisions/2026-05-12-use-markdown-memory-files.md`

## What to include

A decision record should include:

- date
- title
- status
- context
- decision
- rationale
- consequences
- alternatives considered, if known
- affected areas
- follow-up work
- related change entries

Use `/docs/memory/templates/decision-memory-template.md` when creating a new decision record.

## Status values

Use simple status values:

- `Proposed`
- `Accepted`
- `Superseded`
- `Deprecated`
- `Rejected`

Most decision records should be `Accepted`.

If a decision is replaced later, update the old record to `Superseded` and link to the new decision record.

## Quality standard

Decision memory should be:

- factual
- concise
- clear about rationale
- honest about trade-offs
- useful to future agents
- scoped to this repository

Decision memory should not be:

- speculative
- used for every task
- a duplicate of a change entry
- a replacement for formal ADRs where formal ADRs are required
- a place to hide uncertainty or unresolved disagreement

## Relationship to other memory

Decision records describe durable choices.

Area memory under `/docs/memory/areas/` describes the current state of a system area.

Change entries under `/docs/memory/changes/YYYY-MM/` describe dated implementation events.

When a decision affects an area, link the decision from the relevant area memory file.

When an implementation applies a decision, link the decision from the relevant change entry.