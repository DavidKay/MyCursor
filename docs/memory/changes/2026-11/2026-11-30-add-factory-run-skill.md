# 2026-11-30 — Add the Software Factory run skill

## Intent and affected area

SF-004 adds one explicit Codex entry point for a commissioned repository's
requirements-to-PR workflow. The repository owns the contract and the A*A
platform supplies the existing engineering capabilities.

## What changed

The factory-run skill keeps the approved product contract and trusted A*A
tooling fixed through implementation, checks and independent review. Changes
to a required check still need evidence for the original criteria. It uses
the existing standalone scripts for exact-revision evidence and the host's
Git and PR capabilities for authorised delivery. It records blockers and
stops at human review. Meaningful changes use the existing AJA memory.

## Limits and follow-up

The Codex metadata makes invocation explicit. The skill relies on the host
for orchestration, independent execution where required, and provider access.
SF-005 will use the merged skill to deliver a separate MyCursor requirement.

## Related memory

- [Platform tooling](../../areas/platform-tooling.md)
- [Verification execution](2026-11-30-record-factory-check-evidence.md)
