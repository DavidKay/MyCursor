# 2026-06-02 — Add ARCA/ATA platform routing and docs coverage

## Date

2026-06-02

## Status

Accepted

## Affected areas

- `/docs/memory/areas/platform-tooling.md`

## Intent

Bring newly added ARCA and ATA tools into the documented A*A platform routing model so future agents and humans can discover when to invoke them.

Also fix command/rule path references so tool wrappers point to the repository's `.agents/` structure.

## What changed

Added ARCA and ATA across platform docs:

- Included both tools in `docs/a-star-a-platform/index.md` workflow inventory and delivery loop.
- Added ARCA/ATA family definitions, rule/skill/command references, troubleshooting command list, delivery flow placement, and ownership mapping in `docs/a-star-a-platform/overview.md`.
- Updated `docs/memory/areas/platform-tooling.md` to include ARCA/ATA in platform scope, current families, skill locations, and naming conventions.

Corrected path references for newly added wrappers:

- `.agents/commands/arca.md` now points to `.agents/skills/arca/*`.
- `.agents/commands/ata.md` now points to `.agents/skills/ata/*`.
- `.agents/rules/arca.mdc` now references `.agents/skills/arca/`.
- `.agents/rules/ata.mdc` now references `.agents/skills/ata/`.

Corrected path references inside ARCA/ATA doctrine references so skill/rule/specialist pointers also use `.agents/...` paths.

## Why it changed

ARCA and ATA artifacts were added but not yet reflected in the platform docs, which created routing/documentation drift.

In addition, path references in the new wrappers used `.cursor/skills/...` while this repository's platform structure is `.agents/skills/...`, which could mislead future edits and onboarding.

## Files, modules, or boundaries affected

- `.agents/commands/arca.md`
- `.agents/commands/ata.md`
- `.agents/rules/arca.mdc`
- `.agents/rules/ata.mdc`
- `.agents/skills/arca/SKILL.md`
- `.agents/skills/arca/references/ARCA Runtime Prompt.md`
- `.agents/skills/arca/references/ARCA Tool Contract.md`
- `.agents/skills/arca/references/ARCA Specialist Selection Matrix.md`
- `.agents/skills/ata/references/ATA Tool Contract.md`
- `docs/a-star-a-platform/index.md`
- `docs/a-star-a-platform/overview.md`
- `docs/memory/areas/platform-tooling.md`

## Behaviour notes

No runtime behaviour of ARCA/ATA changed.

This update improves invocation guidance, platform discoverability, and path correctness in documentation/routing artifacts.

## Design notes

Routing/docs were aligned to the existing A*A convention:

- thin rules/commands
- opt-in skills (`disable-model-invocation: true`)
- detailed doctrine in skill references
- durable platform changes captured in AJA memory

## Risks and limitations

The platform docs are now aligned, but additional host-facing docs (if any external mirrors exist) may still need manual synchronization.

## Follow-up work

No follow-up work recorded.

## Related memory

Area memory:

- `/docs/memory/areas/platform-tooling.md`

Decision records:

- None

Related change entries:

- `/docs/memory/changes/2026-05/2026-05-27-platform-docs-generated-state.md`
