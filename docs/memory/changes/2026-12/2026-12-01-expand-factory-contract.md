# 2026-12-01 — Expand the Software Factory contract

## Intent and affected area

Let an owner say "implement ticket 123" and receive a PR whose evidence shows the
owner's governance was followed, with the strength of each claim reported
honestly. Affects the Software Factory skills, validator and docs; the A*A
repository's own dogfood contract was unchanged at the time. It has since
been decommissioned. This entry describes the historical experiment.

## What changed

- `scripts/validate_factory.py` expanded configuration validation to CI checks, risk, enforcement, intake,
  harnesses, acceptance tests, CI wait and proven, with earlier compatibility.
- `Invoke-FactoryEnforcement.ps1` (a fixed asset under factory-setup) runs
  generated PowerShell rule scripts over a base..candidate diff, with a fixture
  self-test and strength reporting (`advisory`, `local`, `ci`).
- `factory-run` has a 12-step flow: intake, risk classification, harness
  selection with a verifier packet and council, CI waiting on the candidate SHA,
  a READY formula and an evidence record. New references: Factory Verifier Prompt
  and Factory Evidence Record.
- `factory-setup` references gain interview rounds R1-R8, rule generation,
  templates and the smoke test; the contract reference documents every expanded field.
- Tests: expanded validator cases per rule ID and warning, and the twelve runner scenarios
  (skipped without `pwsh` and `git`).

## Decisions and constraints

Decisions D1-D15 of the approved proposal were followed. No git hooks, verifier
workflow generation, acceptance-test authoring or evidence validator. Unknown
tracker tools, CLI flags and GitHub fields are not guessed.

## Limits and follow-up

Only `cursor-agent` flags were checked with `--help` (end-to-end run needs
authentication); `codex` and `claude` are marked `UNVERIFIED - not usable`.
No expanded contract has been commissioned or smoke-tested in a real repository, so
`proven` is untested. `docs/memory/areas/platform-tooling.md` was not updated
because the approved file list excluded it.

## Related memory

- [Platform tooling](../../areas/platform-tooling.md)
- [Simplify Software Factory](../2026-11/2026-11-30-simplify-software-factory.md)
