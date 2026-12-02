---
name: factory-run
description: Explicitly deliver a bounded requirement (for example ticket "123") in a commissioned Software Factory repository, with mechanical gates, independent verification, CI waiting, an evidence record and human PR review.
disable-model-invocation: true
---

# Software Factory run (v2)

Read this skill and both references through end-of-file before any step:
[Factory Verifier Prompt](references/Factory%20Verifier%20Prompt.md),
[Factory Evidence Record](references/Factory%20Evidence%20Record.md).
Invoke explicitly. BLOCKED is valid. Mechanical gates decide, never the
implementer's statement. Unknown values: stop and ask. Never merge, release,
deploy, force-push or delete branches.

Run ID: `fr-<UTC yyyymmddHHmmss>-<4 lowercase hex>`. Base = SHA of the approved
commit that contains the commissioned contract. Candidate = SHA of the PR head.
Evidence is tied to the candidate; a new SHA invalidates local checks, runner,
verifier, CI and acceptance-test results (keep the old ones only under
`superseded`). Pin the trusted platform revision and approved repository base
for the entire run. All checks and review concern the committed candidate, not
uncommitted work or a different checkout.

## Steps (in order)

**0 Preflight.** Create the run ID. Identify repository, requirement and base.
Read `AGENTS.md`, `CLAUDE.md`, `README.md`. Preserve unrelated work.

**1 Commissioning gate.** Base MUST contain `.factory/factory.yaml` with
`status: commissioned`. Run
`python <A*A checkout>/scripts/validate_factory.py <repo>` on a clean checkout
of the base: exit 0 required, warnings recorded. Else BLOCKED(`commissioning`).
A v1 contract uses the defaults in the Factory Configuration Contract, listed as
`v1_defaults_applied`. `proven.state: unproven` never blocks; report it.

**2 Intake gate** (v2). Resolve the ID: full ID matching `id_template` (`{n}` as
`[0-9]+`) as-is; digits only fill `{n}`; else ask once. Tracker access: `linear`
MCP/CLI; `ado` MCP or `az boards`; `github` authenticated `gh` for `scope`;
`none` = user supplies the requirement. Configured tracker unreachable: continue
only on inline title, description and acceptance criteria (`source: supplied`,
`verified: false`, `INTAKE UNVERIFIED`); else BLOCKED(`intake-access`).
Ready iff title and description non-blank; at least one acceptance criterion
(Markdown checkbox, or a line under heading `acceptance criteria`/`acceptance`,
case-insensitive); state not Done/Closed/Cancelled/Duplicate (GitHub `closed` is
not ready); no unanswered human comment newer than the last description edit that ends with a question mark
(if not determinable, ready and `question_check: not_determinable`); plus every
item in `intake.definition_of_ready` if set. Else BLOCKED(`intake-not-ready`);
post unmet items if `evidence_comment` is in `link_back` and write access exists;
write no code.
Link-back only as listed: `pr_link_comment` → `Factory run <run-id>: PR <url>`;
`evidence_comment` → outcome and summary with run ID and candidate SHA;
`status_transition` → `status_names.in_progress` at implementation start and
`in_review` when the PR exists (missing status: skip and record
`status_transition: skipped (status not found)`). Before posting, search for a
comment beginning `Factory run <run-id>:` and edit it instead of duplicating;
if none exists, post; read back every write.
`notify.kind: slack`: one message to `target` (ticket, run ID, outcome, PR URL)
after the PR exists and at READY/BLOCKED; if the host has no Slack access,
`notify: skipped (no slack access)`. `none`: send nothing.

**3 Requirement gate.** Read domain specification, architecture, policies and
standards in full. Select applicable processes and patterns from the approved
base: use their title and optional leading "Applies when:" line to exclude
clearly irrelevant guidance; if applicability is unclear or absent, read the
document in full before deciding. Read selected documents through end-of-file.
More than one process may apply; this is work-type selection, not risk
classification. Apply relevant feature/defect templates when drafting or
clarifying requirements; do not rewrite tickets, invent acceptance criteria or
publish changes without authority. Load the ADR template only when a material
architectural decision needs recording within scope; no ADR for routine work
unless required by policy. Load the selected PR template at delivery. Do not
require separate documents solely because a template exists. Keep mandatory
policies, standards, checks and review gates unchanged. Ticket class (step 6).
Record acceptance-test mode. Identify every required check before coding.
Resolve ambiguity or stop.

Before coding, resolve and record the complete mandatory check set: every
`required: true` check plus every check made mandatory by the approved policies
or standards for the intended affected components (including conditional checks
with `required: false` and approved commands defined outside YAML). Record the
applicability rule, ID, argv, cwd, execution source and success criteria.
For CI-only mandatory checks resolve the exact check name and accepted
conclusion from the approved contract; include them in the mandatory CI wait
set even if their YAML required flag is false. Unresolved mapping or applicability or a missing mandatory command blocks implementation.
Freeze the explicit acceptance criteria as a non-empty JSON array of distinct
verbatim strings, using the same list in every verifier packet. Do not invent
or silently remove criteria; if changed by an authorised owner, invalidate
affected evidence and reassess the requirement.

**4 Implement** in scope. Every commit ends with a blank line and
`Factory-Run: <run-id>`; before push, `git log --format=%B <BASE>..HEAD` must show
that trailer on every commit this run authored. Do not change the governing
baseline (contract, policies, standards, rule scripts, runner, named CI
workflows) to pass a gate; if the requirement needs that, treat as `high-risk`,
use the highest available floor, and READY still needs the ORIGINAL contract's
checks. Branch and commit style follow the repository.

**5 Local verification.** Re-evaluate conditional checks against the actual
base-to-candidate diff (including affected dependencies) before execution.
Keep checks required by the approved baseline; add newly applicable checks.
Never remove a required check merely to obtain a pass. Run all resolved local
mandatory checks, with approved argv/cwd, in a clean isolated checkout whose
HEAD is exactly CANDIDATE; check HEAD and tracked cleanliness before and after.
Capture the real exit code immediately and check the approved success criteria
(PASS = 0 and criteria met; FAIL = non-zero or criteria unmet; BLOCKED = could
not complete). NOT APPLICABLE is only for an out-of-scope optional check.
Restore failures, skipped tests and narrower tests are not passes. Approved
CI-only checks are evaluated at step 10, never substituted for a failed local
check. Missing or unknown evidence is BLOCKED(`check-failed`).

For v1, enforcement is not configured: record "no rules" and do not invoke a
runner. For v2 with no configured rules, record "no rules" and skip the local
runner; any configured required CI check still applies. For v2 with rules,
verify the candidate checkout is clean, HEAD equals CANDIDATE, and
`git diff --quiet <BASE> <CANDIDATE> -- .factory/enforce` exits 0 before running
anything under that directory. Reject untracked/ignored files there. This
precheck applies even to existing copies of the older runner. Run:
`pwsh .factory/enforce/Invoke-FactoryEnforcement.ps1 -Mode agent-preflight -BaseSha <BASE> -CandidateSha <CANDIDATE>`.
Require exit 0, exact base/candidate in JSON and one result per approved
rule ID/mode, no missing, duplicate or unexpected results. Blocking rules must
pass; advisory findings remain advisory. Recheck HEAD and cleanliness after
execution. If enforcement artefacts change, do not execute the candidate's
rules as the original baseline: report BLOCKED(`enforcement-failed`) and
permit only a separately reviewed governance draft. Do not bypass the guard
by relabelling candidate files as base files. A changed required CI workflow
cannot establish original-baseline evidence by name alone.
Strength: `advisory`; blocking + `ci_ref: null` = `local`; blocking + `ci_ref`
set = `ci`.

**6 Classification.** Effective class = highest of path class, ticket class if
present, and every verifier class (lightweight < standard < high-risk). Ignore
absent sources. The implementer is never a source.
Path class (only after a candidate exists): for each `risk.path_rules` glob,
`git diff --no-renames --name-only <BASE>...<CANDIDATE> -- ":(glob)<glob>"`; a
rule matches if any path prints. Highest matching class, else `default_class`.
Record matched rule IDs; do not write a matcher. For v1, use explicit approved
repository risk criteria where objectively applicable; otherwise use standard
(the compatibility default). Never infer lightweight from diff size. Changes
to governing artefacts are high-risk regardless of version; approved policies
may require stricter review than the general configuration.
Ticket class: label exactly equal (case-sensitive) to a `risk_labels` string;
highest if several; else `absent`.
Lowering is human only: PR comment by a login in `risk.override_by`, first line
exactly `factory-risk-override: <class> reason: <non-blank text>`, class lower
than computed. Record author, from, to, reason, URL.

**7 Independent verification.** Required when the class requires review
(`independent_review` true: all classes; `risk-based`: standard and high-risk;
false: none), or when required by an approved policy/standard. Governance
changes require independent review against the original baseline. Else record
`independent_review: not required for class <class>`.
Whenever review is required, a missing/none floor or missing/zero reviewer
count is BLOCKED(`verifier-unavailable`), not an empty passing council. For
baseline governance changes apply the highest configured review floor and
required lenses; never downgrade them by changing the candidate contract.
Levels (closed list): `ci-job` 4, `cloud-agent` 3, `cli-process` 2, `subagent` 1.
Walk `harnesses.verifier_preference`; skip levels below
`independence_floor[effective_class]` and use the first available approved
harness; else BLOCKED(`verifier-unavailable`) with each attempted failure.
Never go below the floor. Record `harness_used`, `level_used`, `floor_level`,
`reduced_independence` (used level below the first preference). If the class
changes after a verifier ran (for example path class rises), repeat selection
and run any verifiers the new class requires that did not run.
Available (inspect, do not infer): `ci-job` = `harnesses.ci_job`, approved
unchanged workflow, `gh auth status` exit 0, configured lenses covering every
required lens for the effective class, and authorised publication of the
candidate (if publication is forbidden, record that reason and try the next
approved eligible harness; if none exists, BLOCKED(`ci-cannot-run`)); `cloud-agent` = host can start a separate agent on a
different runtime (Cursor: cloud `Task`; if unsure, not available); `subagent`
= host native subagent. For `cli-process`, read the shared
[Factory Harness Reference](../factory-setup/references/Factory%20Harness%20Reference.md)
through end-of-file when this level is reached. Follow its runtime resolution
and invocation procedure, walking only `harnesses.cli` in owner-approved order.
If the reference cannot be loaded, CLI verification is unavailable. Do not
scan unconfigured CLIs, guess invocation flags or reproduce the setup table.
Record the actual CLI identifier, command line (no credentials) and failed
approved attempts in evidence limitations; a valid review failure is not an
availability failure. Use the next approved CLI or eligible harness level
only for unavailable capabilities as defined in the shared reference.
Run a CLI verifier in a clean temporary checkout of the candidate, never the
implementer's tree; record the exact command line. For `ci-job`, do not wait
for an unpublished candidate. Once local mandatory checks pass and delivery
permits it, perform the push/draft PR portion of step 9 first (same run ID,
same branch/PR on subsequent cycles). Verify the published PR head equals the
candidate SHA. If publication is forbidden and no other approved eligible
harness exists, BLOCKED(`ci-cannot-run`). Only an approved unchanged workflow
attesting the configured required lenses may satisfy this gate. Use the
candidate's exact configured check name and the step 10 polling/timeout
procedure; `success` PASS, completed non-success FAIL, else absent/pending
after timeout BLOCKED(`verifier-ci-missing`). Retain the check evidence and
reuse it at step 10 if the SHA is still identical; do not poll twice.
CI attestation supplies no individual findings or inferred risk class; record
the workflow, check name, candidate SHA, lenses and conclusion. Do not invent
individual verifier results. A valid CI FAIL is not unavailability; rework only
from concrete failure evidence, otherwise block. Do not lower the review floor
or switch harness to erase a valid failure.
Packet: fill every `{{...}}` in the Verifier Prompt (ticket or supplied text;
contract + policies + standards + applicable approved base processes;
`git diff --no-renames <BASE>...<CANDIDATE>`;
paths and path class; runner JSON and check exit codes; lens). Nothing else
(no implementer summary, conversation, prior verifier output, rework history or
risk belief). Include the frozen verbatim criterion list with the requirement.
Unreplaced `{{...}}` → do not proceed.
Council: N = `verifier_count[class]` separate invocations of the same harness,
none seeing the others: 1 `general`; 2 + `security`; 3 + `policy-architecture`.
Verdict for non-CI verifiers: save the exact response as UTF-8 JSON and run
`python <trusted A*A checkout>/scripts/validate_factory_verifier.py --criteria <frozen-json> --response <raw-json> --lens <lens>`.
Exit 0 = PASS, 1 = FAIL, 2 or other error = invalid/unavailable result, never
PASS. Check exit code and JSON together; retain the original response and
validated result for the candidate. Retry an invalid response once with the
same independent lens and packet; second invalid result or unavailable
validator BLOCKED(`verifier-invalid-output`). Every criterion needs one exact
entry and evidence; partial/no coverage is FAIL. Deduplicate findings by
(path, line, rule_ref). Non-FAIL findings are observations: list in the PR,
never rework. No valid FAIL can be discarded because another reviewer passes
or a subsequent response is invalid.

**8 Rework.** Fix only evidenced FAIL-causing findings or uncovered acceptance
criteria, commit with the trailer, return to step 5. Each cycle uses one of `execution.max_rework_attempts`. Exhausted:
BLOCKED(`rework-exhausted`); draft `[BLOCKED]` PR allowed.

**9 Delivery.** If `delivery` allows: non-force push and draft PR, or reuse
the existing draft from step 7 for the exact candidate (update only if the
candidate changed). Never create a duplicate PR or repeat completed link-back
writes. Use the
applicable registered PR template from the approved base (read it in full),
if any, and retain the mandatory Factory evidence. Other templates are not PR
sections. If none applies, use the Factory evidence and concise PR summary.
Link-back and notify. If push or draft PR is forbidden and any CI check is required:
BLOCKED(`ci-cannot-run`). Acceptance tests: section below.

**10 CI wait** if any CI check is mandatory (YAML required checks, conditional
CI-only mandatory checks resolved above, or a selected CI verifier). Use the
PR head SHA, verified equal to CANDIDATE. Reuse terminal matching check results
already observed at step 7; never reuse results for a different SHA.
Mode `event`: subscribe if the host can; else poll and record
`ci_wait_mode_used: poll (event unavailable)`. Poll every
`poll_interval_seconds`:
`gh api repos/<owner>/<repo>/commits/<sha>/check-runs --paginate`
(`name`, `status`, `conclusion`). PASSED = that exact `name` is `completed` with
a conclusion in `accept_conclusions`; FAILED = completed otherwise; PENDING =
else (including absent). Stop on any mandatory FAILED (rework, one attempt) or
all mandatory PASSED. A selected CI verifier requires `success` regardless
of a broader accepted-conclusion list for the same CI check. Timeout with mandatory PENDING: BLOCKED(`ci-timeout`).
Unreadable: BLOCKED(`ci-unreadable`). Other SHAs never count. `required: false`
is recorded only unless an approved condition makes it mandatory. Waiting is not a human blocker; at most one waiting update
and one result update.

**11 Readiness** by the formula below. **12 Evidence:** write the record into the
PR per the Evidence Record, update the ticket comment, stop for human review.

## Acceptance tests

A matching file is one in the candidate diff on `acceptance_tests.paths` (same
`:(glob)` method). Separately authored: a commit in `<BASE>..<CANDIDATE>` that
touches one and has no `Factory-Run:` trailer. `not-applicable`: skip.
`requested`: after intake record `requested: true`; if `evidence_comment` is
linked, post once `Factory run <run-id>: separately authored acceptance tests are
requested for this change. If you have them, commit them to the working branch
before implementation.`; at readiness, if none, warn
`ACCEPTANCE TESTS: none separately authored (requested)` (never blocks;
docs-only lightweight: `not evaluated (lightweight)`). `required`: none on the
starting branch → BLOCKED(`acceptance-tests-missing`), no production code; at
readiness they must be `present`. This run never authors them.

## READY formula (exact)

`class` = effective class after any valid override. READY iff ALL of:

1. Commissioning gate passed (step 1).
2. Intake passed, or supplied inline with `verified: false` (flagged, permitted).
3. Every applicable mandatory check resolved in steps 3 and 5 (including
   conditional checks required by policy/standards) is PASS for the candidate
   from its approved execution source.
4. Local runner exited `0` with complete matching results against the original
   baseline (or no rules and evidence says `no rules`); and if
   `enforcement.ci_check_name` is set, that CI check PASSED.
5. Every mandatory CI check resolved in steps 3, 5, 7 and 10 PASSED for the
   candidate, with original-baseline evidence where governance has changed.
6. If review is required by the class or approved governance: validated council
   PASS on the candidate or valid CI attestation, harness meeting the floor,
   and all required lenses covered. No valid unresolved FAIL.
7. `separate_author: required` implies acceptance tests `present`; else no condition.
8. Rework attempts used ≤ `execution.max_rework_attempts`.
9. Evidence record complete and in the PR.

Otherwise BLOCKED with those condition numbers and the closed sub-codes in the
Evidence Record. PENDING is BLOCKED. READY does not authorise merging. Strength
wording: Evidence Record. List limitations (`factory unproven`, `INTAKE UNVERIFIED`,
`reduced independence`).

## Smoke test

Only on explicit owner request "run the smoke test" plus approval of one ticket,
one branch and one draft PR, after the commissioned contract is on base.
Title `Factory smoke test <run-id>`; label `factory-smoke-test` if the tracker
supports it and the owner approved, else `[factory-smoke-test]` in the title.
Description: `Throwaway ticket to prove the Software Factory. Safe to close.
Acceptance criteria:` then `- [ ] File .factory/smoke/SMOKE.md contains one new
line starting with "Smoke run <run-id>".` Change: append exactly
`Smoke run <run-id> <UTC timestamp>` to `.factory/smoke/SMOKE.md` (create with
header `# Factory smoke runs` if needed). Tracker `none`: supply inline;
`proven.run_ref` must say `partial: no tracker`. Pass = READY including CI wait;
else FAILED and `proven` unchanged. Cleanup deletes nothing: close the draft PR
without merge (`Smoke test complete. Closing without merge.`), leave the ticket
in `in_review` or open (`Smoke test run <run-id>: <READY|BLOCKED>`), leave the
branch, list close/delete as owner actions. After READY, a separate draft PR
updates only `proven` (`state: proven`, `last_run_date` UTC date, `run_ref` PR
URL, `base_sha` of the smoke base); it applies after merge.
