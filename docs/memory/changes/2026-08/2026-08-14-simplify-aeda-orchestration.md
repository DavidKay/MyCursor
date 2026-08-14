# 2026-08-14 — Simplify AEDA orchestration

## Date

2026-08-14

## Status

Accepted

## Affected areas

- `/docs/memory/areas/platform-tooling.md`
- `.agents/skills/aeda/`
- `.agents/commands/aeda-*.md`
- `.agents/rules/aeda.mdc`
- `docs/a-star-a-platform/overview.md`

## Intent

Keep AEDA focused on practical engineering orchestration: consult, decide,
delegate, record, reconcile, and continue.

## What changed

AEDA doctrine was reduced to concise Markdown guidance and communication
templates. Consultations, delegations, progress updates, terminal handoffs,
human requests, status, and closure now use readable records intended to give
the next agent enough context to continue.

Obsolete infrastructure-oriented contracts and their associated terminology
were removed. Commands, the routing rule, platform documentation, and current
area memory were aligned with the simplified model.

## Why it changed

The previous doctrine treated recording locations as if they were specialised
orchestration infrastructure. This obscured AEDA's actual responsibility and
could prevent otherwise valid delegation and communication.

## Behaviour notes

- AEDA remains the orchestrator.
- Substantive implementation and required independent verification remain
  delegated.
- Recording location is incidental; clear handoff context is required.
- Human action is requested only for genuine human blockers.
- Resume reads and reconciles the existing record before continuing.

## Design notes

The communication templates provide consistency without introducing a
machine-level protocol. Capability discovery remains a practical navigation
aid, and each delegated tool retains its own doctrine.

## Risks and limitations

The templates rely on agent discipline. Keep them concise and retain only fields
that help the next agent act correctly.

## Follow-up work

Observe a real AEDA run before deciding whether further consolidation is useful.

## Related memory

Area memory:

- `/docs/memory/areas/platform-tooling.md`

Decision records:

- None

Related change entries:

- None
