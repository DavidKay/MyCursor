# Platform docs generated-state clarification

## What changed

The A*A platform documentation now explicitly states that `docs/epics/` and `docs/ara/` are generated repository state, not static payload that must be copied into every host repository ahead of time.

## Where it changed

- `docs/platform/index.md`
- `docs/platform/overview.md`

## Why it changed

The first-pass platform onboarding text implied that every consumer should copy the full state layout up front. That was too rigid for a living repository model.

`docs/epics/` and `docs/ara/` are produced by the platform as agents use the repository. They are analogous to `docs/memory/` in that they emerge as part of normal platform operation rather than being mandatory starter content.

## What future agents need to know

- `docs/epics/` is AEA-managed operational state.
- `docs/ara/` is ARA-managed remembrance state.
- Neither directory should be treated as a static platform artifact in the same way as `.agents/`.
- Host `AGENTS.md` files should still point to `docs/platform/index.md` rather than duplicating platform doctrine.

## Risks and follow-up

The quick-start text should remain explicit that generated state may appear over time as the platform is used. Future edits should preserve the distinction between copied platform payload and repository state created by the platform itself.
