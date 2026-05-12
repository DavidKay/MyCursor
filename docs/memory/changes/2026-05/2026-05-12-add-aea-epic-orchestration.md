# 2026-05-12 — Add AEA epic orchestration

## Date

2026-05-12

## Status

Accepted

## Affected areas

- `/docs/memory/areas/platform-tooling.md`

## Intent

Add AEA (AI Epic Army) as the stateful epic decomposition and orchestration workflow in the A*A platform. AEA fills the gap above APA by validating high-level epic intent, decomposing approved epics into ordered stories, maintaining repo-local epic state, and coordinating APA, AIA, AVA, and AJA across story execution.

## What changed

The implementation added:

- an AEA skill entry point with opt-in loading
- AEA runtime, tool contract, intake guardrail, epic state, orchestration, specialist selection, and output template references
- `/aea-intake`, `/aea-orchestrate`, and `/aea-status` command wrappers
- an `aea.mdc` lightweight rule
- four AEA architecture specialists under `.cursor/agents/`
- `/docs/epics/` operational state scaffold and templates
- enriched `state-template.yaml` with structured orchestration-critical fields for epic scope, evidence sufficiency, stories, dependencies, approvals, handoffs, blockers, decisions, deviations, related memory, and orchestration log pointers
- README and repository overview documentation for AEA
- updated platform tooling memory

## Why it changed

The platform needed a tool above APA to handle high-level epics, where assumptions are much riskier than story-level or implementation-level assumptions. AEA introduces a higher evidence bar, explicit clarification guardrails, user approval gates, repo-local epic state, and orchestration across APA, AIA, AVA, and AJA.

## Files, modules, or boundaries affected

- `.cursor/skills/aea/SKILL.md`
- `.cursor/skills/aea/references/`
- `.cursor/commands/aea-intake.md`
- `.cursor/commands/aea-orchestrate.md`
- `.cursor/commands/aea-status.md`
- `.cursor/rules/aea.mdc`
- `.cursor/agents/Senior Business Architect.md`
- `.cursor/agents/Enterprise Architect.md`
- `.cursor/agents/Solution Architect.md`
- `.cursor/agents/Technical Architect.md`
- `docs/epics/`
- `README.md`
- `REPO_OVERVIEW.md`
- `docs/memory/areas/platform-tooling.md`

## Behaviour notes

AEA is semi-autonomous but approval-gated. It validates epic-level evidence, asks clarifying questions for material ambiguity, decomposes approved epics into ordered stories, persists epic state, and coordinates downstream tools only within user-approved boundaries.

AEA owns operational epic delivery state under `/docs/epics/`. AJA remains responsible for durable implementation memory under `/docs/memory/`.

The AEA state YAML template is intentionally structured rather than prose-only so AEA can safely resume orchestration, identify the current and next story, determine readiness, and avoid relying on ambiguous narrative state.

## Design notes

AEA follows existing A*A platform conventions:

- `disable-model-invocation: true` on the skill
- progressive disclosure through `references/`
- thin slash-command wrappers
- lightweight always-on rules
- explicit AOA, APA, AIA, AVA, and AJA integration points
- specialist transparency using `aea-*` handles
- AJA memory for meaningful platform changes

The AEA evidence bar is intentionally stricter than APA or AIA because incorrect epic-level assumptions can derail the entire delivery.

The `/docs/epics/templates/state-template.yaml` file should remain aligned with `AEA Epic State Model.md`; orchestration-critical fields should be represented in structured YAML even when detailed narrative context also exists in `epic.md` or story files.

## Risks and limitations

AEA relies on agent discipline to maintain approval gates and update `/docs/epics/` consistently. There is no automated external project-management synchronization in v1.

## Follow-up work

- Consider adding automated consistency checks for `/docs/epics/` state files.
- Consider adding integration with external work item systems after the repo-local state model stabilizes.

## Related memory

Area memory:

- `/docs/memory/areas/platform-tooling.md`

Decision records:

- None

Related change entries:

- `/docs/memory/changes/2026-05/2026-05-12-add-aoa-tool-onboarding.md`
- `/docs/memory/changes/2026-05/2026-05-12-add-apa-planning-tool.md`
