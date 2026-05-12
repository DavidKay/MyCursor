# 2026-05-12 — Adopt AJA project memory

## Date

2026-05-12

## Status

Accepted

## Context

The repository already provides Cursor-based agent packs for AVA and AIA.

AVA supports structured verification.

AIA supports structured implementation.

A recurring limitation with AI-assisted development is that useful implementation context is often lost between conversations, agent sessions, branches, or project hand-offs. Source control records what changed, but it does not reliably preserve the implementation intent, affected system areas, risks, constraints, or follow-up work in a form that future agents can easily consume.

Several heavier AI memory frameworks exist, but this repository needs a lightweight, portable, repo-local approach that can work immediately inside Cursor without requiring a database, vector store, service, or external memory framework.

## Decision

Adopt **AJA (AI Journalling Army)** as a lightweight project-memory workflow.

AJA will maintain implementation memory under `/docs/memory/`.

AJA will be packaged as a Cursor-compatible set of:

- `.cursor/rules/aja.mdc`
- `.cursor/skills/aja/SKILL.md`
- `.cursor/skills/aja/references/`
- `.cursor/commands/aja-update-memory.md`
- `.cursor/commands/aja-verify-memory.md`
- `.cursor/agents/aja-memory-journal-agent.md`
- `/docs/memory/` scaffold and templates

AJA may be used standalone.

When AIA is installed alongside AJA, AIA should update memory after meaningful implementation work.

When AVA is installed alongside AJA, AVA should verify memory for meaningful implementation changes.

## Rationale

A markdown-based memory system is sufficient for the current need.

It is:

- simple
- source-controlled
- inspectable
- portable across repositories
- compatible with Cursor
- compatible with AVA and AIA
- easy for agents to read and update
- easy for humans to correct
- less risky than hidden or autonomous memory

The goal is not to build a general-purpose AI memory framework.

The goal is to preserve enough durable implementation context that future agents can understand what changed, why it changed, and what should not be forgotten.

## Consequences

AJA introduces a small amount of process overhead after meaningful implementation work.

In return, future agents should have better continuity and less need to rediscover prior intent.

Projects using this pack should maintain `/docs/memory/` as part of ordinary implementation and verification workflows.

AJA memory should not replace:

- source control
- pull request descriptions
- ADRs
- tests
- formal documentation
- AVA review
- human judgement

AJA memory should remain lightweight. If it becomes bloated or vague, it will reduce rather than improve agent effectiveness.

## Alternatives considered

Heavier AI memory frameworks were considered, including database-backed, vector-based, graph-based, and autonomous agent-memory approaches.

These were not adopted for the initial version because they add operational complexity and may create hidden or polluted memory.

A custom markdown-based approach was chosen because the immediate need is explicit, auditable implementation journalling rather than autonomous memory retrieval.

## Affected areas

- `.cursor/rules/aja.mdc`
- `.cursor/skills/aja/SKILL.md`
- `.cursor/skills/aja/references/`
- `.cursor/commands/aja-update-memory.md`
- `.cursor/commands/aja-verify-memory.md`
- `.cursor/agents/aja-memory-journal-agent.md`
- `/docs/memory/`
- `.cursor/skills/aia/SKILL.md`
- `.cursor/skills/ava/SKILL.md`
- `.cursor/rules/aia.mdc`
- `.cursor/rules/ava.mdc`

## Follow-up work

Create an initial dated change entry for the AJA implementation.

Create initial area memory files for Cursor rules, Cursor skills, Cursor commands, agents, and project memory.

Update repository-level documentation so users understand that the pack now contains AVA, AIA, and AJA.

## Related memory

Area memory:

- `/docs/memory/areas/project-memory.md`
- `/docs/memory/areas/cursor-rules.md`
- `/docs/memory/areas/cursor-skills.md`
- `/docs/memory/areas/cursor-commands.md`
- `/docs/memory/areas/cursor-agents.md`

Related change entries:

- `/docs/memory/changes/2026-05/2026-05-12-add-aja-project-memory.md`

Related decisions:

- None