# 2026-08-14 — Harden AEDA activation and delegation

## Date

2026-08-14

## Status

Accepted

## Affected areas

- `/docs/memory/areas/platform-tooling.md`

## Intent

Prevent AEDA from beginning provider-backed or workspace-mutating work after reading only part of its required doctrine, and prevent the department control plane from silently collapsing into solo implementation or self-verification.

## What changed

- Defined progressive disclosure as whole-file selection rather than partial-file reading.
- Added a fail-closed AEDA activation preflight and in-context reference-load manifest.
- Required action-triggered references to be read completely through end-of-file before provider/workspace mutations, delegation, or delivery decisions.
- Added a delivery capability matrix covering clarification through outcome validation and memory.
- Prohibited AEDA from directly performing substantive implementation or required independent verification.
- Added seven invocation-preflight conformance vectors for truncation, mutation ordering, context-economy conflicts, anti-solo routing, stage classification, and verification independence.
- Updated AEDA commands, routing guidance, AOA contracts/templates, platform documentation, and memory.

## Why it changed

An AEDA invocation treated the first 120 lines of the Runtime Prompt as sufficient, proceeded despite an omitted-lines marker, and directly implemented feature work without routing planning, implementation, or independent verification capabilities. Existing doctrine described progressive loading and delegation but did not define end-of-file completion or enforce a pre-mutation activation gate.

## Files, modules, or boundaries affected

- `.agents/skills/aeda/SKILL.md`
- `.agents/skills/aeda/references/AEDA Runtime Prompt.md`
- `.agents/skills/aeda/references/AEDA Tool Contract.md`
- `.agents/skills/aeda/references/AEDA Output Template.md`
- `.agents/skills/aeda/references/AEDA Invocation Preflight Conformance.md`
- `.agents/skills/aeda/references/AEDA Conformance Pack.md`
- `.agents/commands/aeda-orchestrate.md`
- `.agents/commands/aeda-resume.md`
- `.agents/commands/aeda-status.md`
- `.agents/rules/aeda.mdc`
- `.agents/skills/aoa/references/AOA Tool Contract.md`
- `.agents/skills/aoa/references/AOA Conformance Checklist.md`
- `.agents/skills/aoa/references/AOA Artifact Templates.md`
- `docs/a-star-a-platform/index.md`
- `docs/a-star-a-platform/overview.md`

## Behaviour notes

AEDA may perform only doctrine loading and read-only orientation until activation preflight passes. Urgent or real-time provider updates do not bypass the gate. Selected references are incomplete when output is truncated, excerpted, line-limited, oversized, or lacks a confirmed end-of-file.

AEDA must explicitly classify delivery stages and delegate substantive implementation and required independent verification. It does not mechanically invoke every A*A tool; already-satisfied and not-applicable stages remain valid when supported by evidence or a reason.

## Design notes

The activation kernel is present in `AEDA/SKILL.md` because the skill entry point is the most reliable content attached during explicit invocation. Detailed behavior remains in the Runtime Prompt and Tool Contract.

The new invocation-preflight vectors are normative prompt-runtime acceptance criteria but are intentionally separate from the existing 81 machine-readable provider-neutral scenarios. Runtime prevention still requires a future executable host hook, SDK wrapper, or orchestration engine capable of blocking mutation tools.

AOA templates now carry the whole-file progressive-loading convention forward to future A*A tools.

## Risks and limitations

Prompt-level instructions cannot guarantee mutation admission. A non-conforming agent may still ignore the activation gate until executable host enforcement exists.

The reference-load manifest is in-context in v1 and is not a new provider-backed record type.

## Follow-up work

- Consider implementing a Cursor hook, SDK wrapper, or orchestration engine that blocks mutation tools until activation and capability-routing invariants are evidenced.
- Consider adding machine-readable invocation-preflight scenarios and a dedicated transcript-evidence report profile when an executable evaluator exists.

## Related memory

Area memory:

- `/docs/memory/areas/platform-tooling.md`

Decision records:

- None

Related change entries:

- `/docs/memory/changes/2026-08/2026-08-13-add-aeda-department-orchestration.md`
- `/docs/memory/changes/2026-08/2026-08-13-bootstrap-aeda-capability-registry.md`
