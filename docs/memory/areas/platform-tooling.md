# Platform tooling

## Purpose

This area covers the A*A Cursor platform: skills, commands, rules, reference doctrine, optional specialist agents, documentation, and memory conventions used to support AEA, APA, AIA, AJA, ARA, AVA, AOA, and future tools.

Future agents should read this area before changing platform workflows because small changes to Cursor artifacts can alter how agents are invoked, what context is loaded, and how tool behaviour is reported to users.

## Current implementation shape

The platform is organized around opt-in Cursor skills under `.cursor/skills/`, thin slash-command wrappers under `.cursor/commands/`, lightweight Cursor rules under `.cursor/rules/`, and optional specialist specifications under `.cursor/agents/`.

Current tool families:

- AEA decomposes epics, maintains `/docs/epics/` operational state, and orchestrates APA/AIA/AVA/AJA story execution.
- APA plans before implementation through phased delivery briefs.
- AIA builds through structured implementation workflows.
- AVA verifies through structured review workflows.
- AJA journals durable project memory under `/docs/memory/`.
- ARA remembers short-lived, developer-requested conversational guidance in `docs/ara/remembrance-store.md` and periodically asks whether active items should be kept, edited, forgotten, or promoted.
- AOA onboards and validates new A*A tools using a guided interview, tool contract, conformance checklist, and artifact templates. Its templates carry platform safeguards by default so future tools include explicit integrations, conformance reporting, documentation updates, and AJA memory expectations.

## Important files and locations

- `.cursor/skills/aia/`
- `.cursor/skills/aea/`
- `.cursor/skills/apa/`
- `.cursor/skills/ava/`
- `.cursor/skills/aja/`
- `.cursor/skills/ara/`
- `.cursor/skills/aoa/`
- `.cursor/commands/`
- `.cursor/rules/`
- `.cursor/agents/`
- `README.md`
- `REPO_OVERVIEW.md`
- `docs/ara/`
- `docs/epics/`
- `docs/memory/`

## Key conventions

- Skill names use lowercase ids such as `aea`, `apa`, `aia`, `ava`, `aja`, `ara`, and `aoa`.
- Platform skills use `disable-model-invocation: true` so doctrine loads intentionally.
- Heavy doctrine lives under each skill's `references/` folder.
- Command wrappers stay thin and point back to skill doctrine and selected references.
- A*A `.mdc` rules default to intelligent application: `alwaysApply: false`, rich `description`, and no `globs:` unless path scoping is required.
- ARA is the always-on rule exception because agents must read `docs/ara/remembrance-store.md` before substantive workspace work.
- Rules remain lightweight nudges and must not paste full doctrine into rule files.
- AEA specialist handles use `aea-*`.
- APA specialist handles use `apa-*`.
- AIA specialist handles use `aia-*`.
- AVA specialist handles use `ava-*-reviewer`.
- AJA memory specialists use `aja-*`.
- ARA remembrance specialists use `ara-*`.
- New tools should define their specialist naming convention in an AOA tool contract.
- Human-facing summaries should disclose which specialist subagents were used, or explicitly state that none were used.
- Meaningful changes to skills, commands, rules, agents, platform docs, or conventions require AJA memory updates.
- AOA-created tool templates should include contract summary, integration decisions, conformance result, intentional deviations, documentation expectations, and AJA memory status rather than relying on generic placeholders alone.
- AEA operational state lives under `/docs/epics/`; AJA memory remains under `/docs/memory/` and should not be replaced by epic state.
- AEA `state-template.yaml` should keep orchestration-critical fields structured, including epic scope, evidence sufficiency, story dependencies, approvals, handoff history, blockers, decisions, deviations, related memory, and orchestration-log pointers.
- ARA Remembrance Store items should stay deliberately minimal: created date, review date, and statement. ARA must not infer memories automatically or absorb durable project memory, documentation, rules, or task tracking.
- AOA conformance docs and artifact templates encode the intelligent-rule default so new tools do not accidentally become always-on.

## Known constraints

AOA v1 is guided and manual. It interviews the user, drafts a canonical brief, asks for approval, creates artifacts, and runs a conformance pass. It does not yet provide a manifest schema, scaffold script, or CI validation gate.

AOA sits outside the ordinary AIA/AJA/AVA delivery loop as meta-tooling for creating or validating additional workflow tools.

AEA has a higher evidence bar than story planning or implementation tools. It should ask clarifying questions rather than decompose or orchestrate epics from material high-level assumptions.

Cursor subagents do not communicate directly with each other. Parent agents remain responsible for orchestration, merging, and final human-facing reporting.

ARA's periodic review is workflow-driven rather than a background scheduler in v1. Agents should read `docs/ara/remembrance-store.md` before substantive workspace work so relevant active remembrances are applied, while loading full ARA doctrine only when the developer asks to manage the store.

## Known risks

Platform drift is the main risk: new tools can become inconsistent if agents bypass AOA, duplicate doctrine in commands or rules, omit memory updates, or create unclear integrations with AVA, AIA, and AJA.

## Recent significant changes

- `docs/memory/changes/2026-05/2026-05-12-add-aoa-tool-onboarding.md`
- `docs/memory/changes/2026-05/2026-05-14-switch-aa-rules-to-intelligent-apply.md`
- `docs/memory/changes/2026-05/2026-05-14-add-ara-remembrance-tool.md`
- `docs/memory/changes/2026-05/2026-05-12-add-apa-planning-tool.md`
- `docs/memory/changes/2026-05/2026-05-12-add-aea-epic-orchestration.md`

## Related decisions

No related decision records.

## Guidance for future agents

Before adding or changing an A*A tool, read `.cursor/skills/aoa/SKILL.md` and the AOA references. Use `/aoa-create-tool` for new tools and `/aoa-validate-tool` for conformance checks. Preserve the split between skills, references, commands, rules, docs, remembrance, epic state, and memory. Use ARA only for explicit short-lived developer remembrance. Use AEA for broad epics that need decomposition and orchestration. Use APA before AIA when individual stories are ambiguous and need planning, sequencing, or dependency analysis. Use AJA whenever the work changes platform behaviour or future-agent guidance.
