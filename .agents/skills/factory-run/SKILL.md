---
name: factory-run
description: Explicitly deliver a bounded requirement (for example ticket "123") in a commissioned Software Factory repository, with mechanical gates, independent verification, CI waiting, an evidence record and human PR review.
disable-model-invocation: true
---

# Software Factory run (v2)

Read this entire skill and both references before any step; if incomplete, stop:
[Factory Verifier Prompt](references/Factory%20Verifier%20Prompt.md),
[Factory Evidence Record](references/Factory%20Evidence%20Record.md).
Invoke explicitly. BLOCKED is a valid outcome. Mechanical gates decide, never the
implementer's statement. Unknown values, flags or behaviours: stop and ask; never
guess. Never merge, release, deploy, force-push or delete branches.

Run ID: `fr-<UTC yyyymmddHHmmss>-<4 lowercase hex>`. Base = SHA of the approved
base containing the commissioned contract. Candidate = SHA of the final commit
(the PR head). All evidence is tied to a candidate SHA; any new candidate
invalidates every earlier local check, runner result, verifier result, CI result
and acceptance-test status, which are re-obtained and the old ones kept only
under `superseded`.

## Steps (in order)

**0 Preflight.** Create the run ID. Identify repository, requirement and base.
Read `AGENTS.md`, `CLAUDE.md`, `README.md`. Preserve unrelated work.

**1 Commissioning gate.** The base MUST contain `.factory/factory.yaml` with
`status: commissioned`. Run `python <A*A checkout>/scripts/validate_factory.py <repo>`
against a clean checkout of the base: exit 0 required, warnings recorded.
Otherwise BLOCKED(`commissioning`). A v1 contract is accepted with the v1
defaults in the Factory Configuration Contract, listed as `v1_defaults_applied`.
`proven.state: unproven` never blocks; it is reported.

**2 Intake gate** (v2 contracts).
- Resolve the ID: a full ID matching `id_template` (`{n}` as `[0-9]+`) is used
  as is; digits only fill `{n}`; anything else, ask once. Never guess.
- Reach the tracker through the host: `linear` Linear MCP/CLI; `ado` Azure DevOps
  MCP or `az boards`; `github` authenticated `gh` for `scope`; `none` the user
  supplies the requirement. If a configured tracker is unreachable, continue only
  on inline requirement text (title, description, acceptance criteria) recorded as
  `source: supplied`, `verified: false`, shown as `INTAKE UNVERIFIED`; otherwise
  BLOCKED(`intake-access`).
- Ready iff: title and description non-blank; at least one acceptance criterion (a
  Markdown checkbox, or a line under a heading `acceptance criteria`/`acceptance`,
  case-insensitive); state not Done/Closed/Cancelled/Duplicate (GitHub `closed` is
  not ready); no unanswered human question comment newer than the last description
  edit (if not determinable, treat as ready and record `question_check:
  not_determinable`); and every item of `intake.definition_of_ready` if set.
  Otherwise BLOCKED(`intake-not-ready`), post the unmet items if `evidence_comment`
  is in `link_back` and write access exists, write no code.
- Link-back only as listed in `intake.link_back`: `pr_link_comment` posts
  `Factory run <run-id>: PR <url>`; `evidence_comment` posts the outcome and summary
  table with run ID and candidate SHA; `status_transition` moves to
  `status_names.in_progress` at implementation start and `in_review` when the PR
  exists (if the status is not found, skip and record `status_transition: skipped
  (status not found)`). Before posting search for an existing comment beginning
  `Factory run <run-id>:` and edit it instead; read back every write.
- `notify.kind: slack`: one message to `target` (ticket, run ID, outcome, PR URL)
  after the PR exists and at READY/BLOCKED; no access: `notify: skipped (no slack
  access)`.

**3 Requirement gate.** Read the domain specification, architecture, policies,
standards, processes, templates and patterns. Compute the ticket class (below)
and record the acceptance-test mode. Identify every required check before coding.
Resolve ambiguity or stop.

**4 Implement** within scope. Every commit ends with a blank line and
`Factory-Run: <run-id>`; before push verify every commit authored by the run in
`<BASE>..HEAD` has it (`git log --format=%B`). Never modify the governing baseline
(contract, policies, standards, rule scripts, runner, CI workflows named in the
contract) to satisfy a gate; if the requirement needs it, treat as `high-risk`, use
the highest available floor, and READY needs evidence of the ORIGINAL contract's
checks. Branch and commit style follow the repository's own instructions.

**5 Local verification.** Run every `required: true` `verification.checks` item with
its approved argv and cwd directly through the host; capture the real exit code
immediately (PASS exit 0 and criteria met; FAIL non-zero; BLOCKED could not
complete; NOT APPLICABLE only for out-of-scope optional checks). Restore failures,
skipped tests and narrower tests are not passes. Then run the enforcement runner on
the committed candidate:
`pwsh .factory/enforce/Invoke-FactoryEnforcement.ps1 -Mode agent-preflight -BaseSha <BASE> -CandidateSha <CANDIDATE>`.
Report strength per rule: `advisory`; `blocking` with `ci_ref: null` is `local` (the
implementer can skip it); `blocking` with `ci_ref` set is `ci`.

**6 Classification.** Effective class = highest of the path class, the ticket class
(if present) and every verifier class. Order lightweight < standard < high-risk;
absent sources are ignored. The implementer's opinion is never a source.
- Path class, computed only once a candidate exists: for each `risk.path_rules`
  rule and glob run `git diff --no-renames --name-only <BASE>...<CANDIDATE> -- ":(glob)<glob>"`;
  a rule matches if any path prints. Path class = highest matched class, else
  `default_class`. Record matched rule IDs. Do not write your own matcher.
- Ticket class: a ticket label exactly (case-sensitive) equal to a configured
  `risk_labels` string; highest if several; else `absent`.
- Lowering is human only: a PR comment by a login in `risk.override_by` whose first
  line is exactly `factory-risk-override: <class> reason: <non-blank text>` with a
  class lower than computed. Record author, from, to, reason and URL.

**7 Independent verification.** Required when the effective class requires review
(`independent_review` true: all classes; `risk-based`: standard and high-risk;
false: none). If not required record `independent_review: not required for class
<class>`.
- Harness levels: `ci-job` 4, `cloud-agent` 3, `cli-process` 2, `subagent` 1. Closed
  list. Selection (computed, not chosen): walk `harnesses.verifier_preference` in
  order and use the first harness that is available and whose level is at least
  that of `independence_floor[effective_class]`; else BLOCKED(`verifier-unavailable`)
  listing each failure. Never go below the floor. Record `harness_used`,
  `level_used`, `floor_level`, `reduced_independence` (level used below the first
  preference's level). If the class changes after a verifier ran, repeat selection
  and re-run verifiers the new class requires.
- Availability (inspect, do not infer): `ci-job` needs `harnesses.ci_job`, its
  workflow file and `gh auth status` exit 0; `cloud-agent` needs a host capability
  that starts a separate agent run on a different runtime (Cursor: a `Task` tool
  that starts cloud subagents; if unsure, not available); `cli-process` needs an
  executable from `harnesses.cli` on PATH, `<exe> --version` exit 0 and a verified
  invocation below; `subagent` needs the host's native subagent capability.
- CLI invocations (verified by running `--help`, 2026-12-01, `cursor-agent`
  2026.09.15):

| `cli` value | Non-interactive invocation (prompt in, final answer on stdout) |
|---|---|
| `codex` | UNVERIFIED - not usable (executable not installed on the verification machine) |
| `claude` | UNVERIFIED - not usable (executable not installed on the verification machine) |
| `cursor-agent` | `cursor-agent -p --mode ask "<prompt>"`. `-p/--print` and `--mode ask` ("read-only") are listed by `--help`; an end-to-end run was not completed (authentication required), so this is flag-verified only. `--help` lists no stricter read-only flag. |

  Run a CLI verifier in a clean temporary checkout of the candidate, never the
  implementer's working tree, and record the exact command line executed. A row left
  `UNVERIFIED - not usable` makes that `cli` value unavailable. `ci-job` verdict is
  the check run on the candidate: `success` PASS, `failure` FAIL, else or absent after
  `max_wait_seconds` BLOCKED(`verifier-ci-missing`); it gives no findings or class.
- Packet = [Factory Verifier Prompt](references/Factory%20Verifier%20Prompt.md) with
  all placeholders replaced by: the full ticket text (or supplied text); the text of
  `.factory/factory.yaml` and every policy and standard; the diff
  `git diff --no-renames <BASE>...<CANDIDATE>`; changed paths and path-class result;
  runner JSON and each check with exit code; the lens. Nothing else: no implementer
  summary, conversation, prior verifier output, rework history or risk belief. Any
  unreplaced `{{...}}` makes the packet invalid and the run MUST NOT proceed.
- Council: `verifier_count[class]` N separate invocations of the same harness, none
  seeing the others: 1 `general`; 2 plus `security`; 3 plus `policy-architecture`.
- Verdict is recomputed by the factory, ignoring the verifier's own opinion. One
  verifier FAIL iff a `blocker`, or a `major` with `high` confidence, or any
  acceptance criterion `covered: no`. Council FAIL iff any verifier FAIL. Merge and
  de-duplicate findings by (path, line, rule_ref). Other findings are non-blocking
  observations: list them in the PR, never rework them. An invalid `risk_class`
  rejects that output; re-run once, a second failure is BLOCKED(`verifier-invalid-output`).

**8 Rework.** On FAIL fix only the findings that caused it, commit with the trailer
and return to step 5; each cycle uses one of `execution.max_rework_attempts`.
Exhausted: BLOCKED(`rework-exhausted`); a draft `[BLOCKED]` PR is allowed.

**9 Delivery.** If `delivery` allows: non-force push and a draft PR; apply link-back
and notify. If push or draft PR is not allowed and any CI check is required:
BLOCKED(`ci-cannot-run`). For acceptance tests apply the section below.

**10 CI wait** when any `ci_checks` entry is `required: true`. Identify the PR head
SHA. Mode `event`: subscribe to GitHub check events if the host can, else fall back
to polling and record `ci_wait_mode_used: poll (event unavailable)`. Poll every
`poll_interval_seconds` with `gh api repos/<owner>/<repo>/commits/<sha>/check-runs --paginate`
(fields `check_runs[].name`, `.status`, `.conclusion`). An entry PASSED iff a check
run with exactly that `name` is `completed` with a conclusion in its
`accept_conclusions`; FAILED if completed otherwise; PENDING otherwise (including
absent). Stop when any required entry FAILED (rework, one attempt) or all PASSED.
At `max_wait_seconds` with any required PENDING: BLOCKED(`ci-timeout`) naming them.
Unreadable check runs: BLOCKED(`ci-unreadable`). Results for another SHA never count.
`required: false` entries are recorded and never affect READY. Waiting is not a
human blocker; post at most one waiting update and one result update.

**11 Readiness** by the formula below. **12 Evidence:** write the evidence record
into the PR per [Factory Evidence Record](references/Factory%20Evidence%20Record.md),
update the ticket comment, and stop for human review.

## Acceptance tests

An acceptance test file is a file in the candidate diff matching `acceptance_tests.paths`
(same `:(glob)` method). Separately authored: a commit in `<BASE>..<CANDIDATE>` that
touches one and lacks the `Factory-Run:` trailer. `not-applicable`: nothing.
`requested`: after intake record `requested: true` and, if `evidence_comment` is
linked, post once `Factory run <run-id>: separately authored acceptance tests are
requested for this change. If you have them, commit them to the working branch before
implementation.`; at readiness, if none present add `ACCEPTANCE TESTS: none
separately authored (requested)` as a warning; never blocks (`not evaluated
(lightweight)` for docs-only lightweight changes). `required`: look for separately
authored tests on the starting branch; none: BLOCKED(`acceptance-tests-missing`),
write no production code; at readiness they must be present. The run never authors
them.

## READY formula (exact)

Let `class` be the effective class after any valid override. READY iff ALL of:

1. Commissioning gate passed (step 1).
2. Intake passed, or intake was supplied inline with `verified: false` (flagged, still permitted).
3. Every `verification.checks` item with `required: true` is `PASS` for the candidate.
4. Enforcement: the local runner exited `0` for the candidate (or the contract has no rules and the evidence says `no rules`); and, if `enforcement.ci_check_name` is set, that CI check PASSED.
5. Every `verification.ci_checks` entry with `required: true` PASSED for the candidate.
6. If `class` requires review: the council verdict is `PASS` for the candidate, produced by a harness meeting the floor, with the required number of lenses.
7. Acceptance tests: `separate_author` is `required` implies `present`; otherwise no condition.
8. Rework attempts used <= `execution.max_rework_attempts`.
9. The evidence record is complete and is in the PR.

Otherwise BLOCKED with the failed or missing condition numbers and sub-codes from
the closed list in the evidence reference. PENDING is BLOCKED, never READY. READY
labels the PR evidence; it does not authorise merging. Never describe a `local` or
`advisory` rule as "enforced" or "guaranteed"; call a `ci` rule "enforced by CI" only
when its CI check succeeded in this run. List limitations honestly (for example
`factory unproven`, `INTAKE UNVERIFIED`, `reduced independence`).

## Smoke test

Only on the owner's explicit "run the smoke test" with approval to create one ticket,
one branch and one draft PR, after the commissioned contract is committed on base.
Ticket title `Factory smoke test <run-id>` with label `factory-smoke-test` (only if
the tracker supports it and the owner approved; otherwise put `[factory-smoke-test]`
in the title). Description: `Throwaway ticket to prove the Software Factory. Safe to
close. Acceptance criteria:` then the checkbox line `- [ ] File .factory/smoke/SMOKE.md
contains one new line starting with "Smoke run <run-id>".` The change appends exactly
one line `Smoke run <run-id> <UTC timestamp>` to `.factory/smoke/SMOKE.md` (the first run
creates it with the header `# Factory smoke runs`). If the tracker is `none`, supply
the requirement inline and `proven.run_ref` must say `partial: no tracker`. Pass means
READY under the formula above including CI wait; anything else FAILED and `proven` is
unchanged. Cleanup deletes nothing: close the draft PR without merging with the
comment `Smoke test complete. Closing without merge.`, leave the ticket in
`in_review` (or open) with the comment `Smoke test run <run-id>: <READY|BLOCKED>`,
leave the branch, and list closing the ticket and deleting the branch as owner
actions. After a READY smoke run prepare a SEPARATE draft PR that changes only the
`proven` section (`state: proven`, `last_run_date` UTC date, `run_ref` PR URL,
`base_sha` of the smoke base); it takes effect only after merge.
