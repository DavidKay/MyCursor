# 2026-11-30 — Simplify Software Factory (SF-006)

## Intent and changes

The first operational run succeeded but incurred disproportionate overhead.
Factory-run now classifies changes as lightweight, standard or high-risk,
loads applicable context, runs approved checks through the host and records
outcomes in the PR. Independent review is required for high-risk changes and
used for standard work when warranted. Human merge control remains.

The configuration validator accepts `independent_review: risk-based` alongside
existing booleans. MyCursor adopts this setting. The bespoke snapshot, process
wrapper and evidence runner and their dedicated tests were removed; Git and
host capabilities provide the ordinary workflow. See the factory-run skill,
configuration contract, verification standard and Software Factory guide.

## Limitations and follow-up

This trades automated evidence binding and custom process controls for simpler
host-led execution. Checks and review must cover the final change; report any
gaps. Governance changes remain subject to the previously approved baseline
and human approval before governing later runs. The owner reviewed SF-006 before PR creation; human merge approval remains required.

Related area: [Platform tooling](../../areas/platform-tooling.md).
