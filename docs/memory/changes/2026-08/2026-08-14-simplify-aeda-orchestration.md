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

AEDA invocation now explicitly pre-authorises routine, scoped, reversible,
non-production delivery actions through pull-request preparation. The default
human boundary is pull-request review, and merge remains forbidden without
explicit authority.

Human requests are posted in the active work platform with a native mention,
evidence, options, a recommendation, and the affected work. Only the affected
assignment or workstream is parked unless the issue concerns the overall
objective, authority, or safety.

AEDA also publishes lightweight department activity updates at meaningful
transitions. These supplement the conventional templates and expose current
intent, delegated ownership, material outcomes, and next actions to engineering
leadership without becoming an operational event log.

Reusable controls from a proven automation flow were incorporated with an
Engineering Manager focus: readable scope baselines, direct-evidence
reconciliation, artifact reuse, read-back verification, practical active-work
and human-attention capacity, stable keyed human requests with verified
responders, branch and safe-CI checks, current-commit pull-request readiness,
and resumable external waits.

Fixed phase enums, numeric portfolio limits, one-item-per-run rules, global
locks, hashes, leases, and provider-specific mention or orchestration protocols
were intentionally not adopted.

AEDA now uses a complete-doctrine activation manifest: mentioning or invoking
it loads `SKILL.md` and all nine references through end-of-file before
delegation or mutation. Partial and uncertain loads fail closed. Commands and
the routing rule were reduced to thin entry surfaces.

Generic work-platform integration is explicit: AEDA uses available native CRUD,
MCP, API, and repository capabilities without a dedicated adapter. Root
documentation now records AEDA and the intentional `.agents/` portability
convention.

AEDA now performs a fresh ticket-and-comment review before handovers, handoff
reconciliation, executive reports, material transitions, and pull-request
readiness. Material new human input is acknowledged and reconciled before work
continues; unchanged refreshes remain silent.

Every newly observed relevant human comment now receives one explicit,
deduplicated acknowledgement referencing the exact comment or comment set.
Acknowledgements remain brief when no work follows and explain interpretation
and response when the input materially affects delivery.

## Why it changed

The previous doctrine treated recording locations as if they were specialised
orchestration infrastructure. This obscured AEDA's actual responsibility and
could prevent otherwise valid delegation and communication.

## Behaviour notes

- AEDA remains the orchestrator.
- Substantive implementation and required independent verification remain
  delegated.
- Routine branch, edit, commit, non-force push, work-record, build, test, safe
  CI, and pull-request preparation actions do not require separate approval.
- Human requests and responses use the active work platform rather than the
  IDE.
- Department activity updates supplement rather than replace consultation,
  delegation, progress, handoff, status, and closure reports.
- Work-item status and prose do not prove delivery without current repository,
  test, pull-request, or CI evidence.
- Material platform writes are read back before success is reported.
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
