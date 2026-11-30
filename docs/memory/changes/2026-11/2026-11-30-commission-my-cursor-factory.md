# 2026-11-30 — Establish MyCursor factory configuration

## Status

Owner-approved configuration proposed in a commissioning PR; status draft
pending mandatory validation and independent review.

## Intent and affected areas

Dogfood Software Factory in MyCursor before building the runtime. Add the
product-owned contract under .factory/ without duplicating the A*A skills.

## What changed

Four approved artefacts: factory.yaml, domain/specification.md,
policies/engineering.md, standards/verification.md. The existing overview
remains the detailed architecture reference. Production profile, routine
delivery through PR, independent review for substantive work, mandatory
platform validation and applicable acceptance/regression evidence, two
rework attempts, no auto-merge. Current governing baseline cannot be
weakened by a candidate change.

## Design and limitations

The v1 independent_review boolean is true for factory runs; trivial
focused workflows are exempt from independent review under the standard.
The setup is a bootstrap, not an operational factory-run. A local Git
checkout attempt could not resolve github.com, so the existing validator
could not be executed in this environment. Required independent review
was not performed. Do not promote the configuration until the required
checks and review have been demonstrated.

## Follow-up

Run baseline/candidate platform validation and independent review; approve
the commissioning configuration. Implement deterministic configuration
validation (SF-002), then verification execution/evidence (SF-003) and
factory-run integration (SF-004).

## Related memory

- [Platform tooling](../../areas/platform-tooling.md)
- [Software Factory decision](../../decisions/2026-11-30-software-factory-over-aa.md)
