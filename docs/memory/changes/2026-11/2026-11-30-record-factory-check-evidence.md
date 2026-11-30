# 2026-11-30 — Record deterministic Software Factory check evidence

## Intent and affected area

SF-003 executes explicitly approved checks from the pinned governing
contract against isolated snapshots of an exact candidate revision.

## What changed

The standalone runner binds each selected check to explicit trusted tools
and checks its working directory. It records five outcomes, UTC timestamps,
exit codes, an executable fingerprint and fully redacted output. The evidence verifier compares both
commit IDs, the governing configuration digest and check descriptors. A
required check with any outcome other than pass blocks this gate.

## Limits and follow-up

Snapshots contain portable regular files and use Git blobs to retain exact
committed content. Checkout verification compares index entries and file
bytes without invoking Git clean filters. The runner limits child lifetime
and ambient environment.
Owner approval and host isolation still govern execution. Evidence is local
and unsigned. SF-004 remains the workflow integration slice.

## Related memory

- [Platform tooling](../../areas/platform-tooling.md)
- [Configuration validation](2026-11-30-validate-factory-configuration.md)
