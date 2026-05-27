# Platform template payload clarification

## What changed

The A*A platform documentation now explicitly treats `docs/epics/templates/` and `docs/memory/templates/` as shipped platform payload.

## Where it changed

- `docs/a-star-a-platform/index.md`
- `docs/a-star-a-platform/overview.md`
- `docs/memory/areas/platform-tooling.md`

## Why it changed

The onboarding guidance now needs to distinguish between:

- generated repository state such as `docs/epics/` and `docs/ara/`
- shipped payload such as template folders that should be present in a fresh platform drop

The template folders are part of the platform package because they define the canonical scaffolding for AEA epics and AJA memory.

## What future agents need to know

- `docs/epics/templates/` is part of the platform payload.
- `docs/memory/templates/` is part of the platform payload.
- `docs/epics/` and `docs/ara/` are still generated repository state.
- Host `AGENTS.md` files should continue to point at `docs/a-star-a-platform/index.md`.

## Risks and follow-up

Future platform docs must preserve the payload/state split so new consumers do not mistake generated folders for mandatory copied payload or vice versa.
