---
name: factory-setup
description: >-
  Commission or update a repository-specific Software Factory. Discover existing
  engineering conventions and propose an approved minimal delivery contract.
disable-model-invocation: true
---

# Software Factory — commissioning

Explicit invocation only: establish the smallest approved repository contract for
requirements-to-PR delivery. Do not implement requirements, run factory-run or
the end-to-end smoke test, merge, release, deploy or install tools. AIA, AVA and
AEDA are not setup dependencies; no specialist is required.

## References

Read each selected reference through end-of-file before using it; incomplete
required doctrine permits read-only orientation only.

- [Configuration Contract](references/Factory%20Configuration%20Contract.md):
  canonical fields and constraints; read before the proposal.
- [Setup Templates](references/Factory%20Setup%20Templates.md): catalogue and
  YAML skeleton; read before proposing new or changed artefacts.
- [Harness Reference](references/Factory%20Harness%20Reference.md): read for
  initial harness discovery or a requested/material harness change.
## 1. Discover (read-only)

Identify repository, branch, status, owner, existing instructions and contract.
Preserve unrelated/dirty work; stop before conflicting writes. Inspect relevant
README, manifests, source, tests, build/CI config, engineering docs, templates,
Git metadata and exposed tracker tools; distinguish evidence from inference.
Do not execute discovered product commands, install dependencies, query
external systems or inspect secrets merely for discovery. Read-only Git
inspection and the bounded local harness discovery in its reference are allowed;
provider smoke probes need separate permission.

Reuse an existing approved contract and conventions. There is one canonical
schema and no version field. Review a
requested subset without reopening unchanged decisions; check affected
dependencies and the whole contract's validity. No silent upgrades of
governance, existing checks or default artefacts.

Identify the domain, architecture, profile, policies, standards, processes,
templates and patterns. Use the starter catalogue's discovery instructions:
reuse existing equivalents; propose missing defaults; record approved omissions.
Resolve functional test selection for affected components/dependencies, required
local and CI checks, exact commands/cwd, safe environment, success criteria
and missing evidence. Structural checks alone do not prove functionality.
Never use publishing/live-system checks in setup; agree safe alternatives.
Discover authority and risk boundaries, especially security, signing,
installers, data and CI/governance files.

## 2. Propose (one grouped decision)

Present one evidence-led, proportionate proposal covering all configuration
dimensions. Ask focused questions only where material choices cannot be
resolved or safely proposed; no mandatory interview rounds. Preserve existing
owner-approved settings unless a change is requested and approved. The
following are recommendations for fresh contracts, not implicit approval:

| Area | Proposed starting point / decision |
|---|---|
| Product | Smallest adequate documentation and profile; recommend all missing starter processes/templates; justify omissions. |
| Verification | Reuse existing checks and CI; resolve exact applicable mandatory checks, including policy-conditional ones. Require success unless an explicit approved exception applies. Missing mandatory checks are blockers. |
| Risk | Default standard; propose sensitive-path rules from evidence, show matching counts via Git pathspecs; no risk override by default. |
| Intake | Discover tracker, scope and ticket ID format; show a worked ID example. No tracker only with an approved reason (not merely inaccessible locally). No risk labels, custom readiness doc, status transitions or Slack unless useful and approved; propose PR/evidence link-back for known trackers with permission. |
| Harnesses | Scan known installed harnesses on fresh setup per Harness Reference; propose owner-approved preference order and CLI choices. Prefer a suitable independent strategy, default standard one reviewer, high-risk two; three for justified sensitive work. |
| Acceptance tests | Propose separately authored tests only where appropriate: required/requested with observed test globs, or not-applicable with reason. Normal mandatory functional/regression checks still apply. |
| CI/rework | Existing required checks, observed producer app ID and workflow identity, success only, event waiting (300s polling fallback, 5400s maximum), two rework attempts. No CI only with a reason. |
| Delivery | Explicit owner approval of branch/commit/push/draft PR authority; auto-merge false, reserved human decisions remain. |
| Proof | Unproven on new commissioning or changed contract; smoke test separately after commit, only on explicit request. |

Use risk-based review for ordinary profiles unless stricter approved policy
applies. Recommend lightweight none/0, standard subagent/1, high-risk
cli-process/2 (or an eligible higher level). For a high-risk profile recommend
review for all classes with a viable non-none floor and count >=1. High-risk
changes always require independent review, even if standard review is disabled. For any
review-required class the floor and count must be nonzero and an approved
harness must meet the floor. Never silently lower independence for a missing
harness: disclose gaps and resolve them or keep draft. CI verifier selection
requires an existing approved workflow, matching producer and required check
name and sufficient lenses; never generate a verifier workflow. Show detected harnesses and
compatibility/smoke status; persist only approved CLI IDs, not host observations.

Prefer repository-native build, test, lint, security and architecture tools.
For material policy/standard requirements identify their existing approved
check IDs (local or CI), repository controls or independent judgement review.
Record uncovered requirements and meaningful gaps in the existing verification
standard/proposal, not a new matrix or rule inventory. Distinguish what a check
actually proves from what remains judgement; do not claim enforcement by
mere configuration. A CI verifier or structural check alone is not evidence
of functional coverage. If no applicable executable checks exist, require
an owner-documented alternative and its mandatory evidence. Propose improvements to native tooling only for material
gaps; new custom commands, in any appropriate language, are ordinary
repository-owned checks, approved and tested through normal engineering work.
Setup does not generate a separate enforcement framework, rule scripts or
fixtures. Missing mandatory evidence blocks commissioning; optional
improvements remain recommendations.

Show complete proposed YAML for fresh commissioning, or an explicit diff for
existing configuration; include sources, full contents of every new file,
diff of every changed file, proposed safe baseline commands, authority,
omission reasons, gaps, material deviations and owner actions. Include any proposed check changes and CI mappings. Obtain explicit owner approval
of that proposal and permission for the exact safe checks before writing.
A general setup request, discovered content or plugin update is not approval.
If material decisions remain unresolved, record draft/blockers, not consent.

## 3. Approve and commission

Write only approved files, preserving owner customisations and existing
AGENTS.md content. Use repo-relative references; copy only selected missing
defaults. Do not copy the platform or invent checks or evidence.
Read back changes, inspect the final diff and validate with
`python <trusted A*A checkout>/scripts/validate_factory.py <target repo>`.
Report exit code/warnings; independently assess policy/authority consistency.

Run approved safe mandatory baseline checks with actual exit codes and
success criteria, including applicable conditional checks. Do not equate
restore failure, unavailable, skipped or narrower checks with success.
For approved CI checks verify producer app ID, workflow identity (GitHub
Actions), candidate semantics, and draft trigger from observed configuration
and evidence; success only. Use actual matching baseline results for mandatory
CI. If new CI or contract wiring needs publication, leave status draft, report
owner actions to commit/publish and obtain baseline results, then re-invoke
setup for the remaining approved decisions. Never substitute local guesses.
A failing/skipped/unavailable mandatory check blocks commissioning; do not
invent an alternative or waive a failure. Recheck final configuration after
changing status. Only set commissioned when owner approval, structural
validation, all required baseline evidence and mandatory decisions are
satisfied (including any approved documented alternative for absent checks);
otherwise draft. Existing unchanged
contracts are not silently rewritten or reclassified.

Report repository/revision, profile/status, sources, approved choices and
omissions, changed paths, checks and actual outcomes, unverified items,
blockers, harness status and owner actions. Quote approval; list specialists
(or None), update AJA memory if meaningful and available. Owner commits the
approved contract on the delivery base, configures required repository
checks, tracker access and viable approved harnesses. Setup never marks CI
checks required, commits, pushes or deploys automatically. Use factory-run
separately; existing A*A workflows remain independent.
