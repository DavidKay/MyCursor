# 2026-05-12 — Add APA planning tool

## Date

2026-05-12

## Status

Accepted

## Affected areas

- `/docs/memory/areas/platform-tooling.md`

## Intent

Add APA (AI Planning Army) as the planning workflow in the A*A platform. APA fills the gap before implementation by turning vague or early-stage requests into prioritised phased delivery plans and first-phase AIA-ready implementation briefs.

## What changed

The implementation added:

- an APA skill entry point with opt-in loading
- APA runtime, tool contract, planning model, specialist selection, and output template references
- `/apa-plan` and `/apa-plan-staged` command wrappers
- an `apa.mdc` lightweight rule
- four APA planning specialists under `.cursor/agents/`
- README and repository overview documentation for APA
- updated platform tooling memory

## Why it changed

The platform previously had implementation, verification, memory, and tool-onboarding workflows, but no dedicated planning workflow before AIA. APA reduces ambiguity before implementation by clarifying goals, non-goals, dependencies, acceptance criteria, test expectations, rollout considerations, and handoff guidance.

## Files, modules, or boundaries affected

- `.cursor/skills/apa/SKILL.md`
- `.cursor/skills/apa/references/`
- `.cursor/commands/apa-plan.md`
- `.cursor/commands/apa-plan-staged.md`
- `.cursor/rules/apa.mdc`
- `.cursor/agents/Product Scope Planner.md`
- `.cursor/agents/Technical Sequencing Planner.md`
- `.cursor/agents/Risk and Test Planner.md`
- `.cursor/agents/Rollout and Dependency Planner.md`
- `README.md`
- `REPO_OVERVIEW.md`
- `docs/memory/areas/platform-tooling.md`

## Behaviour notes

APA is advisory and planning-only. It should not modify production code, perform final verification, or write ordinary project memory.

APA produces a prioritised phased delivery plan, a first-phase AIA-ready implementation brief, and recommended routing commands for AIA, AVA, and AJA where useful. It must not start downstream workflows unless the user explicitly asks.

## Design notes

APA follows existing A*A platform conventions:

- `disable-model-invocation: true` on the skill
- progressive disclosure through `references/`
- thin slash-command wrappers
- lightweight always-on rules
- explicit AIA, AVA, AJA, and AOA integration points
- specialist transparency using `apa-*` handles
- AJA memory only when platform conventions or implementation memory need updating

APA sits before AIA in the delivery loop. AOA remains the meta-tooling workflow for creating or validating platform tools.

## Risks and limitations

APA depends on agent discipline to remain planning-only. There is no automated guard preventing a user from immediately asking AIA to implement the generated brief, so APA output must clearly mark assumptions, unresolved questions, and downstream approval points.

## Follow-up work

- Consider adding a future APA validation command if plan quality checks become common.
- Consider adding richer prioritisation models after real usage examples reveal patterns.

## Related memory

Area memory:

- `/docs/memory/areas/platform-tooling.md`

Decision records:

- None

Related change entries:

- `/docs/memory/changes/2026-05/2026-05-12-add-aoa-tool-onboarding.md`
