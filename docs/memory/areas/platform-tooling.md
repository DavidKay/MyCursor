# Platform tooling

## Purpose

This area covers the A*A skills, commands, rules, references, specialists,
documentation, and memory conventions that shape agent behaviour.

## Current implementation shape

The platform uses:

- opt-in skills under `.agents/skills/`
- thin command wrappers under `.agents/commands/`
- lightweight rules under `.agents/rules/`
- optional specialist definitions under `.agents/agents/`
- durable project memory under `docs/memory/`

## Tool responsibilities

- **AEDA** orchestrates multi-capability engineering work through consultation,
  decisions, bounded delegation, readable records, and handoff reconciliation.
- **AEA** decomposes and orchestrates epics.
- **APA** prepares phased plans and implementation briefs.
- **AIA** implements changes.
- **AVA** independently verifies changes.
- **ARCA** investigates failures and root causes.
- **ATA** prepares tester-facing assurance.
- **AJA** maintains durable project memory.
- **ARA** maintains explicit short-lived remembrance.
- **ACEA** keeps communication and context proportional to value.
- **AOA** onboards and validates A*A tools.
- **ACA** audits platform context.
- **ARRA** performs retrospectives.
- **ASRA** reviews architecture boundaries.

## AEDA conventions

- AEDA is opt-in and should not load for ordinary focused work.
- AEDA observes, discovers, consults, decides, delegates, records, reconciles,
  and continues.
- AEDA does not perform substantive implementation or required independent
  verification itself.
- Capability discovery selects the smallest credible tool or specialist set.
- Consultations preserve evidence and meaningful disagreement.
- Delegations are bounded and state their expected output, evidence,
  constraints, and authority.
- Progress and terminal handoffs use the human-readable templates under
  `.agents/skills/aeda/references/AEDA Communication Templates.md`.
- The record location is incidental; the recorded context must help the next
  agent continue.
- Human action is requested only for genuine authority, credential, policy,
  destructive-action, high-impact decision, or manual-environment blockers.
- Resume means reading the existing record, reconciling it, avoiding duplicate
  work, and continuing with the next eligible action.

## Platform conventions

- Skills use lowercase ids and intentional loading.
- Heavy guidance belongs in references rather than rules or commands.
- Commands stay thin and point to the owning skill.
- Rules default to `alwaysApply: false`; ARA and ACEA are justified always-on
  exceptions.
- AEA specialists use `aea-*`.
- APA specialists use `apa-*`.
- AIA specialists use `aia-*`.
- AVA specialists use `ava-*-reviewer`.
- Human-facing summaries list specialist subagents used or state None.
- Meaningful platform changes update this area memory and one dated change
  entry.
- AEA operational state remains under `docs/epics/`; AJA memory remains under
  `docs/memory/`.

## Known constraints and risks

- Specialist subagents do not communicate directly; their parent agent merges
  outputs and makes orchestration decisions.
- Platform drift remains possible when tools duplicate responsibilities,
  commands copy doctrine, rules become heavy, or memory is not updated.
- AEDA must remain an orchestrator rather than absorbing implementation,
  verification, or human approval responsibilities.
- Communication templates should remain concise enough that future agents will
  read them.

## Recent significant changes

- `docs/memory/changes/2026-08/2026-08-14-simplify-aeda-orchestration.md`
- `docs/memory/changes/2026-05/2026-05-12-add-aoa-tool-onboarding.md`
- `docs/memory/changes/2026-05/2026-05-14-switch-aa-rules-to-intelligent-apply.md`
- `docs/memory/changes/2026-05/2026-05-14-add-ara-remembrance-tool.md`
- `docs/memory/changes/2026-05/2026-05-12-add-apa-planning-tool.md`
- `docs/memory/changes/2026-05/2026-05-12-add-aea-epic-orchestration.md`

## Guidance for future agents

Use AOA when creating or validating A*A tools. Keep AEDA focused on
multi-capability orchestration, use focused tools for focused work, and preserve
the separation between implementation, verification, memory, and approval.
