# 2026-05-12 — Add AOA tool onboarding

## Date

2026-05-12

## Status

Accepted

## Affected areas

- `/docs/memory/areas/platform-tooling.md`

## Intent

Add a guided workflow for creating future A*A platform tools consistently. The goal is to prevent drift as the platform grows beyond AVA, AIA, and AJA by giving agents a repeatable interview, contract, artifact, and conformance process.

## What changed

AOA (AI Onboarding Army) was added as a new Cursor skill under `.cursor/skills/aoa/`.

The implementation added:

- an AOA skill entry point with opt-in loading
- runtime, tool contract, interview guide, conformance checklist, and artifact template references
- `/aoa-create-tool` and `/aoa-validate-tool` command wrappers
- an `aoa.mdc` lightweight rule
- README and repository overview documentation for AOA
- platform tooling memory for future agents
- strengthened artifact templates that carry contract, integration, conformance, documentation, and AJA memory expectations into future tools

## Why it changed

The A*A suite is growing, and new tools need a consistent way to be introduced. Manual convention copying is likely to create inconsistent skills, commands, rules, specialists, docs, and memory as more tools are added.

## Files, modules, or boundaries affected

- `.cursor/skills/aoa/SKILL.md`
- `.cursor/skills/aoa/references/`
- `.cursor/commands/aoa-create-tool.md`
- `.cursor/commands/aoa-validate-tool.md`
- `.cursor/rules/aoa.mdc`
- `README.md`
- `REPO_OVERVIEW.md`
- `docs/memory/index.md`
- `docs/memory/areas/platform-tooling.md`

## Behaviour notes

AOA v1 is guided and manual. It interviews the user, drafts a canonical tool brief, asks for approval, creates only agreed artifacts, runs a conformance pass, and records AJA memory when platform changes are made.

AOA does not yet generate files from a manifest schema or enforce conformance in CI.

AOA sits outside the ordinary AIA/AJA/AVA delivery loop as meta-tooling for creating or validating additional workflow tools.

## Design notes

AOA follows existing platform conventions:

- `disable-model-invocation: true` on the skill
- progressive disclosure through `references/`
- thin slash-command wrappers
- lightweight always-on rules
- explicit AIA, AVA, and AJA integration points
- AJA memory for meaningful platform changes

The tool contract is the central artifact for onboarding future tools. It records identity, scope, inputs, operating model, outputs, Cursor artifacts, integrations, and conformance expectations before files are created.

The artifact templates intentionally include platform safeguards rather than bare skeletons: contract summary, explicit integrations, conformance status, intentional deviations, documentation expectations, and AJA memory status. This is meant to prevent repeated small drift as future tools are added.

## Risks and limitations

AOA currently relies on agent discipline rather than an automated scaffold script or CI validation. Future tools may still drift if agents skip `/aoa-create-tool` or do not run `/aoa-validate-tool`.

## Follow-up work

- Consider adding a manifest schema after the guided workflow has stabilized.
- Consider adding a scaffold script that generates tool files from an approved contract.
- Consider adding automated conformance checks for skills, commands, rules, docs, and memory.

## Related memory

Area memory:

- `/docs/memory/areas/platform-tooling.md`

Decision records:

- None

Related change entries:

- None
