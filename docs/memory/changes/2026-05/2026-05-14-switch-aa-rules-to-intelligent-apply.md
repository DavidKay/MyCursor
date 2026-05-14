# 2026-05-14 - Switch A*A rules to intelligent apply

## Date

2026-05-14

## Status

Accepted

## Affected areas

- `/docs/memory/areas/platform-tooling.md`

## Intent

Align A*A `.mdc` rule loading with Cursor's project-rule model: only ARA should stay always-on, while other A*A tool rules should apply intelligently from rich frontmatter descriptions.

## What changed

The rule frontmatter for AEA, AIA, AJA, AOA, APA, and AVA now uses `alwaysApply: false` with expanded descriptions that include slash commands, tool names, common developer wording, relevant paths, and negative-scope hints.

The ARA rule remains `alwaysApply: true` and now documents why it is the exception: agents must read `docs/ara/remembrance-store.md` before substantive workspace work so active developer-requested remembrances are not missed.

AOA guidance was updated so future tools inherit the convention:

- AOA conformance checklist now expects intelligent `.mdc` rules by default.
- AOA artifact templates generate `alwaysApply: false` rule stubs with rich descriptions.
- AOA interview, tool contract, runtime prompt, and commands document the ARA-style exception path.

## Files, modules, or boundaries affected

- `.cursor/rules/aea.mdc`
- `.cursor/rules/aia.mdc`
- `.cursor/rules/aja.mdc`
- `.cursor/rules/aoa.mdc`
- `.cursor/rules/apa.mdc`
- `.cursor/rules/ara.mdc`
- `.cursor/rules/ava.mdc`
- `.cursor/skills/aoa/references/AOA Conformance Checklist.md`
- `.cursor/skills/aoa/references/AOA Artifact Templates.md`
- `.cursor/skills/aoa/references/AOA Interview Guide.md`
- `.cursor/skills/aoa/references/AOA Runtime Prompt.md`
- `.cursor/skills/aoa/references/AOA Tool Contract.md`
- `.cursor/commands/aoa-create-tool.md`
- `.cursor/commands/aoa-validate-tool.md`
- `docs/memory/areas/platform-tooling.md`

## Behaviour notes

For non-ARA A*A tools, the rule `description` is now the primary routing signal for Cursor's Apply Intelligently behaviour. Descriptions should stay rich and retrieval-oriented; if future tool wording changes, update the rule description as well as the skill and commands.

Do not add `globs:` to A*A tool rules by default. Use globs only when the rule is intentionally scoped to file patterns.

Do not make future A*A rules always-on unless the tool has an explicit ARA-style pre-work obligation that would be unsafe to miss.

## Design notes

This change reduces always-injected rule context while preserving tool discoverability through developer-speak triggers such as slash commands, tool acronyms, workflow names, common task phrasing, and platform paths.

AOA is the source of truth for new-tool conformance, so its checklist, templates, contract, runtime prompt, and commands were updated alongside the existing rules to prevent convention drift.

## Risks and limitations

Apply Intelligently is description-driven. Weak or stale descriptions may cause Cursor not to load the intended rule. Future changes to tool names, commands, or common invocation language should update descriptions promptly.

ARA remains always-on; keep its body lightweight because it is included in every chat session.

## Follow-up work

- Consider a future platform audit/lint tool if rule, skill, command, and specialist metadata continue to drift.

## Related memory

Area memory:

- `/docs/memory/areas/platform-tooling.md`

Decision records:

- None

Related change entries:

- `/docs/memory/changes/2026-05/2026-05-14-add-ara-remembrance-tool.md`
- `/docs/memory/changes/2026-05/2026-05-12-add-aoa-tool-onboarding.md`
