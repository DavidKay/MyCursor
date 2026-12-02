# 2026-11-30 — Establish MyCursor factory configuration

## Status

The owner-approved candidate in [PR #5](https://github.com/DavidKay/MyCursor/pull/5)
set status to commissioned at that time. This historical dogfood contract
has since been decommissioned; it no longer grants delivery authority.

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

The original setting `independent_review: true` applies to every factory run. The
exemption covers trivial focused workflows outside factory runs.

On Windows with Python 3.11.9 and PyYAML 6.0.3,
`python scripts/validate_platform.py` exited 0 with zero errors on the base
(`5ded918`, 112 checks) and initial draft (`a5f28ca`, 118 checks). A separate
reviewer reproduced those results and checked the approved contract before
promotion. The targeted YAML assertions verified the required fields, types,
unique check ID, approved authority and budget, and containment of all five
file references. PR #5 records validation and independent review of the final
revision.

The validator covers structural integrity. Host installation and workflow
behaviour were outside this validation. Deterministic contract enforcement
and the factory-run runtime are planned work.

## Follow-up

Human review and merge are the SF-001 boundary. Start SF-002, deterministic
configuration validation, only after SF-001 is resolved and the owner
authorises it separately.

## Related memory

- [Platform tooling](../../areas/platform-tooling.md)
- [Software Factory decision](../../decisions/2026-11-30-software-factory-over-aa.md)
