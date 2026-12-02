---
name: factory-run
description: Deliver one bounded requirement in a commissioned Software Factory repository through approved checks, independent review and a draft PR.
disable-model-invocation: true
---

# Software Factory — delivery

Explicit invocation only. Follow six phases; never merge, release, deploy,
force-push or delete branches. BLOCKED is valid. Use the host's existing
capabilities; do not launch a department, create extra documents or delegate
routine work. Preserve unrelated changes, host permissions and human decisions.

Pin the trusted A*A revision and approved repository base (BASE). Create
`fr-<UTC yyyymmddHHmmss>-<4 lowercase hex>`. CANDIDATE is the committed change
and, after publication, the exact PR head. Keep one run record in context:
requirement/criteria, resolved checks, classification, results, review,
rework count, PR and limitations. Reuse loaded unchanged base guidance.
Every new candidate SHA invalidates its local, review, CI and
acceptance-test evidence; retain prior results only as superseded. Never claim
PASS from a different checkout, a summary or an unexecuted command.

Read this skill in full. Load these references in full only when triggered;
missing required guidance blocks the affected gate:

| Reference | Trigger |
|---|---|
| [Tracker integration](references/Factory%20Tracker%20Integration.md) | configured tracker, notification or link-back |
| [Independent review](references/Factory%20Independent%20Review.md) | required independent review |
| [CI checks](references/Factory%20CI%20Checks.md) | mandatory CI checks or selected CI verifier |
| [Evidence record](references/Factory%20Evidence%20Record.md) | conclude or prepare a draft PR |
| [Smoke test](references/Factory%20Smoke%20Test.md) | explicit smoke-test request only |

## 1. Prepare

Identify repository, branch, scope and approved base; read applicable
repository instructions (AGENTS.md, CLAUDE.md, README.md where present).
BASE must contain `.factory/factory.yaml` with status commissioned. In a clean
base checkout run `python <trusted A*A checkout>/scripts/validate_factory.py <repo>`;
exit 0 required; record warnings. Otherwise BLOCKED(commissioning).
Unproven status is a limitation, not a block.

For an explicitly requested smoke test, load Smoke Test now to establish its
approved requirement and scope, then apply the normal gates.
Resolve configured ticket using Tracker Integration, or supplied requirement
when tracker is none (source supplied, verified false). If configured access fails, only proceed with inline
title, description and acceptance criteria; mark INTAKE UNVERIFIED.
Require nonblank title/description and explicit acceptance criteria
(Markdown checkboxes or lines under Acceptance/Acceptance Criteria headings).
For tracker requirements also satisfy tracker state/comment readiness; apply
any configured definition of ready in full, including to supplied fallback. If not ready, BLOCKED(intake-not-ready);
if missing required access and no complete inline input, BLOCKED(intake-access).
Write no code before readiness. Freeze criteria as a non-empty JSON list of
distinct verbatim strings. Owner-approved changes invalidate affected evidence;
never invent or silently remove criteria.

Read base domain, architecture (if present), policies and standards in full.
Select relevant processes/patterns by title and optional "Applies when:" line;
read in full if unclear/absent, and read selected files completely. More than
one can apply. Use feature/defect templates only to draft/clarify a requirement,
ADR only for material decisions within scope or if policy requires. No
unauthorised ticket edits. Mandatory policies are not subject to filtering.

Resolve all mandatory checks before coding: YAML required checks plus
policy/standard-mandated checks (including conditional or outside-YAML checks).
Record ID, applicability, approved argv/cwd, source and success criteria; for
CI-only checks resolve exact approved name, app ID and workflow identity;
mandatory CI accepts success only. Identify material check
definitions (scripts, test selection, analyser/config files and workflows)
from BASE so candidate changes cannot weaken them. Missing command, mapping
or unresolved applicability blocks implementation. No future CI substitution
for a local check. Assess affected components and dependencies. Prefer existing
approved native tooling; do not invent validation commands or new rule systems.
An empty mandatory check set is not an automatic pass: require an approved,
documented alternative with verifiable candidate evidence, or block.

Separately authored acceptance tests: `not-applicable` skip; `requested` record
request and post once if evidence_comment permitted (see tracker reference).
`required` must exist on starting branch before production code; else
BLOCKED(acceptance-tests-missing). Match files in BASE...CANDIDATE using
`:(glob)` on configured paths; a commit touching one in BASE..CANDIDATE without
a Factory-Run trailer is only a provenance hint, not independent authorship.
Require explicit owner or independent reviewer attestation of author identity,
test scope and presence before production implementation; record commit/path
evidence. Re-evaluate at readiness; this run never authors those tests. Do not confuse them with
ordinary required functional/regression tests.

## 2. Implement

Implement only the approved requirement using applicable guidance. Honour
branch/commit authority; all commits authored by this run end with a blank
line and `Factory-Run: <run-id>`. Check trailers in
`git log --format=%B <BASE>..HEAD` before publishing. Preserve original
governance (contract, policies, standards, governing check definitions and CI
workflows); changes to it are high-risk and reviewed against original gates.
Ordinary regression-test additions are not automatically governance changes;
changes to the criteria, required coverage or test-selection rules are. Follow repository branch/commit style.
Perform only configured implementation-start integration writes.

## 3. Verify

Require BASE to be an ancestor of CANDIDATE (`git merge-base --is-ancestor
<BASE> <CANDIDATE>` exit 0); otherwise block. For the actual committed diff,
resolve newly applicable mandatory checks
(including dependencies); never drop a required check to pass. Inspect any
changed check definitions before execution for altered scope, unsafe side
effects or weakened criteria; never execute an unapproved replacement.
Run each local check once per candidate in a clean isolated checkout at CANDIDATE, verifying
HEAD and tracked cleanliness before/after. Capture real exit code immediately:
PASS only exit 0 and approved criteria met; FAIL nonzero or criteria unmet;
BLOCKED unavailable/incomplete; NOT APPLICABLE only out-of-scope optional
checks. Restore failures, skipped/narrower tests or unknown evidence cannot
pass. CI-only checks are evaluated in Deliver. Unknown or missing mandatory
check evidence is BLOCKED(check-failed).

If a candidate changes a mandatory check or its configuration/test selection,
verify the original approved criteria against the candidate using the trusted
BASE check where feasible, without overwriting the committed candidate.
Preserve original-baseline evidence and inspect any new check separately. If equivalence
or original coverage cannot be established, BLOCKED(check-failed); only a
separately reviewed governance draft is allowed. A matching CI check name or
exit 0 from a weakened test/analyser cannot certify the original criteria.
Do not execute unapproved commands or silently substitute a weaker check.

Classify from highest of path, ticket and independent reviewer classes
(lightweight < standard < high-risk), ignoring absent sources; implementer
opinion is not a source. Enumerate ALL changed paths using
`git diff --no-renames --name-only -z <BASE>...<CANDIDATE> --`.
For each configured rule glob run the same command with `:(glob)<glob>`
as the pathspec. Compare NUL-delimited paths exactly; for each changed path
take the maximum matching rule class, or default_class when unmatched.
Then take the maximum over all changed paths (empty diff: default).
Do not use only the highest matched rule across the entire diff.
Record matched rule IDs and whether unmatched paths contributed the default.
Any failed Git command, unreadable diff or invalid glob blocks classification;
never assume lightweight. Ticket risk label exact case-sensitive match;
highest if multiple, else absent. Governance changes are high-risk; approved
policy may be stricter. Lowering only by authorised risk.override_by login's
PR comment first line `factory-risk-override: <class> reason: <non-blank text>`;
record author/from/to/reason/URL; never downgrade high-risk or weaken a
mandatory governance gate.
Retain valid higher reviewer classifications; reassess after new candidate
and before concluding.

## 4. Review

Complete mandatory local verification before starting paid review; handle
failed or unavailable checks through bounded rework or BLOCKED, without
claiming successful review. Required for high-risk changes and every class in the high-risk profile;
otherwise by independent_review (true all; risk-based standard/high-risk;
false high-risk only), or stricter approved policy. Governance changes always
require independent review against BASE. Otherwise record not required for class;
do not load review doctrine or probe harnesses. If required, follow
Independent Review for approved floor/count/lenses, deterministic validation
and fallback. CI verifier needs authorised draft publication first (Deliver),
then CI Checks; use same draft thereafter. Valid FAIL cannot be erased by
another harness, a passing reviewer or malformed output.

## 5. Deliver

Publish only if branch/commit/push/draft authority permits: non-force push
and create one draft PR, or update existing run draft for a changed candidate.
Verify exact PR head SHA. Use applicable registered PR template in full from
BASE and mandatory Evidence Record; no unrelated templates. Pending draft
must not claim READY. Check authority and unresolved local/review failures
before publication; if publishing a blocked candidate is authorised, use a
[BLOCKED] draft and truthful evidence, never a passing delivery. If required CI cannot be triggered, BLOCKED(ci-cannot-run).
Perform only configured link-back/status/notification writes; deduplicate.

When any CI check is mandatory (YAML, policy-conditional or selected CI verifier), follow CI Checks for candidate-bound results. Otherwise
no CI polling. Reuse matching terminal CI evidence already obtained for the
same candidate. Never reuse a result from another SHA or a superseded check.

**Rework (applies to Verify, Review and Deliver):** only evidenced FAIL
findings, uncovered criteria or failed mandatory checks within scope. Return
to Implement/Verify with a new committed candidate, invalidating prior
candidate evidence. Each cycle consumes one configured rework attempt (respect any stricter
approved policy budget); stop when exhausted (BLOCKED(rework-exhausted)) or when evidence/authority
is unavailable. A CI failure permits at most one evidenced rework attempt
within that same total budget. Do not rework non-blocking observations or
retry valid failures hoping for a pass.

## 6. Conclude

READY iff ALL eight conditions:
1. Approved commissioned BASE validated.
2. Intake ready (or permitted complete inline fallback, flagged unverified).
3. All applicable mandatory checks (including conditional) PASS from their
   approved source on CANDIDATE; any approved alternative evidence required
   instead of executable checks is present and satisfies its criteria.
4. Every mandatory CI check PASSED on CANDIDATE; all changed mandatory
   check definitions have original-baseline coverage/evidence.
5. Required independent review PASS for CANDIDATE with approved floor and
   all required lenses, validated council or valid CI attestation; no
   unresolved valid FAIL.
6. Required separately authored acceptance tests present.
7. Rework attempts within approved budget.
8. Complete evidence record in PR for its exact head.

Otherwise BLOCKED; give unmet condition numbers and closed codes from Evidence
Record. Pending/unavailable evidence is not a pass. Requested separately
authored tests absent: warn (not a blocker; docs-only lightweight not evaluated).
Report actual checks and limitations (unproven, unverified intake, reduced
independence, missing tests). Use one authoritative evidence record and concise
PR/check summary, not duplicate reports. Update authorised ticket/evidence and
notifications once for the final outcome. If publication forbidden or impossible,
report BLOCKED and available evidence in the conversation; do not fabricate a
PR. Label authorised blocked drafts [BLOCKED]. Stop at human review.
