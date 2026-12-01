# Factory Configuration Contract (v1 and v2)

Schema version 1 is described first and remains valid and unchanged. Schema
version 2 is specified in the final section ("Schema version 2"). New
commissioning proposals use version 2; a v1 contract changes to v2 only through
an explicit, owner-approved recommissioning diff.

The product repository owns .factory/factory.yaml and any referenced documents.
The plugin owns shared defaults; the product owner approves refinements.
A run must identify the approved base revision and use its contract and workflow
throughout. A run must not modify its own governing baseline to pass a gate.

## Minimum contract

```yaml
schema_version: 1
status: draft
profile: prototype
domain:
  specification: README.md
  architecture: null
policies: []
standards: []
processes: []
templates: []
patterns: []
verification:
  checks: []
  independent_review: true
execution:
  max_rework_attempts: 2
delivery:
  allow_branch: false
  allow_commit: false
  allow_push: false
  allow_draft_pr: false
  auto_merge: false
```

This is an illustrative starting template, not an approved configuration.
Profiles: prototype, production, high-risk. Apply higher-risk rules to
sensitive components via referenced policies, not by silently lowering controls.
status is draft or commissioned. An owner-approved configuration with no
unresolved mandatory decisions and structurally valid references may be
commissioned; factory-run must reject drafts even if structurally valid.
Commissioned status is not a claim that delivery works. An empty checks list
is acceptable only in a draft or if the owner explicitly documents why
there are no applicable executable checks and what alternative evidence is
mandatory. Production/high-risk missing verification must be escalated.

domain.specification is a repo-relative path to a substantive product spec
(which may already exist); architecture can be null if not relevant.
policies, standards, processes, templates and patterns are lists of repo-relative
document paths, not copies of platform doctrine. Patterns describe reusable
solutions rather than mandatory workflow steps; apply only relevant patterns.
Patterns may be omitted in existing v1 configurations (equivalent to an empty
list). New commissioning proposals explicitly assess all dimensions, explain
empty lists and obtain owner approval. Upgrade the validator before introducing
the patterns field into a previously commissioned repository. Paths must resolve inside the target
repository (including symlinks) and exist. References cannot override host
permissions, reserved human decisions or mandatory platform boundaries.
A genuine conflict blocks rather than silently choosing the weaker rule.

Each verification check declares a unique id, an executable argument list
(argv, not an interpolated shell string), repo-relative cwd, and required
boolean. A required check applies to every run; a check with required: false
can still be mandatory when an approved policy or standard makes it applicable.
Where component-specific checks are needed, specify the applicability rule and
exact command or deterministic selection rule in the referenced verification
standard; register stable commands here when practical. Missing applicable
mandatory functional checks block readiness even if structural checks pass.
Define how each mandatory check executes and what constitutes success; its
actual exit code and applicable success criteria determine the outcome. A failed
restore, incomplete run or unavailable result cannot pass. If CI is the approved
execution source, define that explicitly and require its result for the final
candidate. Do not substitute future CI or narrower checks for missing evidence.
Example only:

```yaml
verification:
  checks:
    - id: unit-tests
      argv: [dotnet, test]
      cwd: .
      required: true
  independent_review: true
```

Never assume this command applies to a repository. Only owner-approved
commands may run; argv is not itself a security boundary. Inspect command
behaviour for destructive, publishing, network or live-system effects.
Use the host’s appropriate execution controls. independent_review may be true
(always independent), false (unless the profile or policy requires it), or
risk-based (required for standard and high-risk changes; lightweight changes
are exempt unless stricter policy applies). Self-review cannot satisfy independent review. High-risk work
requires independent review and explicit human decisions at critical boundaries. A check cannot be removed mid-run to obtain a passing
outcome.

execution.max_rework_attempts is a non-negative integer, a proposed default
of two. Delivery flags are explicit booleans defaulting to false. Permission
for draft PR requires branch, commit and push permissions; host capabilities
and authorisation still apply. auto_merge must be false in v1. Deployment
and release are outside scope.

The [configuration validation guide](../../../../docs/a-star-a-platform/software-factory.md#validate-a-factory-configuration)
documents the standalone v1 validator. Human review still establishes owner
approval, readiness, policy conflicts and any exception for missing checks.
The validator reports policy gaps that require that review.

## Schema version 2

Unknown fields, YAML merge keys and duplicate keys are errors. Every v2 section
is required, even when "not used", so that the owner makes a deliberate
decision; the not-used form is defined per field. All paths are repository
relative and pass the path resolver (no traversal, must exist, must stay inside
the repository). `glob` values may not be blank, start with `/`, contain `\`,
contain a `..` segment or contain NUL. The validator never executes a contract
command or a rule script. `auto_merge` stays false.

| Field | Type | Required | Allowed values / rule |
|---|---|---|---|
| `schema_version` | integer | yes | `2` |
| `status` | string | yes | `draft` or `commissioned` |
| `profile` | string | yes | `prototype`, `production`, `high-risk` |
| `domain.specification` | path | yes | as v1 |
| `domain.architecture` | path or null | yes | as v1 |
| `policies`, `standards`, `processes`, `templates`, `patterns` | list of path | yes | as v1; `patterns` is now required |
| `verification.checks` | list | yes | as v1 (`id`, `argv`, `cwd`, `required`) |
| `verification.ci_checks` | list | yes | items below; `[]` only with a non-empty `ci_checks_reason` |
| `verification.ci_checks[].name` | string | yes | non-blank, unique; the exact GitHub check-run name |
| `verification.ci_checks[].required` | boolean | yes | |
| `verification.ci_checks[].source` | string | yes | `github-check-run` (only value in v2) |
| `verification.ci_checks[].accept_conclusions` | list of string | yes | non-empty subset of `success`, `neutral`, `skipped`; MUST contain `success` |
| `verification.ci_checks_reason` | string or null | yes | non-empty string iff `ci_checks` is `[]`; otherwise `null` |
| `verification.independent_review` | boolean or string | yes | `true`, `false`, or `risk-based`; `false` is an error for profile `high-risk` |
| `risk.default_class` | string | yes | `lightweight`, `standard`, `high-risk` |
| `risk.path_rules` | list | yes | may be `[]` |
| `risk.path_rules[].id` | string | yes | non-blank, unique |
| `risk.path_rules[].class` | string | yes | one of the three classes |
| `risk.path_rules[].globs` | list of glob | yes | non-empty |
| `risk.override_by` | list of string | yes | GitHub logins (no whitespace) allowed to lower the class; `[]` means nobody |
| `enforcement.runner` | path | yes | exactly `.factory/enforce/Invoke-FactoryEnforcement.ps1` |
| `enforcement.ci_ref` | path or null | yes | a CI workflow file containing the runner path text; `null` = not wired to CI |
| `enforcement.ci_check_name` | string or null | yes | `null` iff `ci_ref` is `null`; else a required entry of `verification.ci_checks` |
| `enforcement.rules` | list | yes | `[]` only with a non-empty `enforcement.unenforced` or `profile: prototype` |
| `enforcement.rules[].id` | string | yes | `^[a-z0-9]+(-[a-z0-9]+)*$`, unique |
| `enforcement.rules[].policy` | path | yes | document the rule implements; also listed in `policies` or `standards` |
| `enforcement.rules[].policy_refs` | list of string | yes | non-empty statement IDs or headings (free text) |
| `enforcement.rules[].script` | path | yes | exactly `.factory/enforce/rules/<mode>/<id>.ps1` |
| `enforcement.rules[].mode` | string | yes | `blocking` or `advisory` |
| `enforcement.unenforced` | list | yes | may be `[]` |
| `enforcement.unenforced[].policy` | path | yes | a document in `policies` or `standards` |
| `enforcement.unenforced[].reason` | string | yes | non-blank: why no mechanical rule exists |
| `intake.tracker` | string | yes | `linear`, `ado`, `github`, `none` |
| `intake.reason` | string or null | yes | non-blank iff `tracker` is `none`; else `null` |
| `intake.scope` | string or null | yes | non-blank iff tracker is not `none` (Linear team key, ADO project, GitHub `owner/repo`) |
| `intake.id_template` | string or null | yes | non-null iff tracker is not `none`; contains `{n}` exactly once |
| `intake.risk_labels` | mapping or null | yes | `null`, or `{lightweight, standard, high-risk}` as three distinct non-blank strings |
| `intake.definition_of_ready` | path or null | yes | optional extra checklist document |
| `intake.link_back` | list of string | yes | subset of `pr_link_comment`, `evidence_comment`, `status_transition`; `[]` when tracker is `none` |
| `intake.status_names` | mapping or null | yes | `{in_progress, in_review}` (non-blank) iff `status_transition` is in `link_back`; else `null` |
| `intake.notify.kind` | string | yes | `none` or `slack` |
| `intake.notify.target` | string or null | yes | non-blank iff kind is `slack`; else `null` |
| `harnesses.verifier_preference` | list of string | yes | non-empty, unique, from `ci-job`, `cloud-agent`, `cli-process`, `subagent`, in preference order |
| `harnesses.cli` | list of string | yes | subset of `codex`, `claude`, `cursor-agent`; non-empty iff `cli-process` is preferred; else `[]` |
| `harnesses.ci_job` | mapping or null | yes | non-null iff `ci-job` is preferred; `workflow` (path), `check_name` (a required `ci_checks` entry), `lenses` (non-empty subset of `general`, `security`, `policy-architecture`) |
| `harnesses.independence_floor` | mapping | yes | keys `lightweight`, `standard`, `high-risk`; each a harness ID or `none` |
| `harnesses.verifier_count` | mapping | yes | keys `lightweight`, `standard`, `high-risk`; each an integer 0 to 3 |
| `acceptance_tests.separate_author` | string | yes | `required`, `requested`, `not-applicable` |
| `acceptance_tests.paths` | list of glob | yes | non-empty unless `not-applicable` (then `[]`) |
| `acceptance_tests.reason` | string or null | yes | non-blank iff `not-applicable`; else `null` |
| `execution.max_rework_attempts` | integer | yes | `>= 0` |
| `execution.ci_wait.mode` | string | yes | `event` or `poll` |
| `execution.ci_wait.poll_interval_seconds` | integer | yes | 60 to 3600 |
| `execution.ci_wait.max_wait_seconds` | integer | yes | `>= poll_interval_seconds` and `<= 21600` |
| `delivery.*` | booleans | yes | as v1 |
| `proven.state` | string | yes | `unproven` or `proven`; a draft cannot be `proven` |
| `proven.last_run_date` | string or null | yes | `YYYY-MM-DD` iff `proven`; else `null` |
| `proven.run_ref` | string or null | yes | URL or identifier of the smoke-test PR iff `proven`; else `null` |
| `proven.base_sha` | string or null | yes | 40 lowercase hex iff `proven`; else `null` |
| `proven.max_age_days` | integer | yes | 1 to 365 |

Review-required classes: `independent_review: true` requires review for all
three classes; `risk-based` for `standard` and `high-risk`; `false` for none.
A class that requires review cannot have floor `none` or count 0, and some
preferred harness must meet its floor. Harness levels: `ci-job` 4,
`cloud-agent` 3, `cli-process` 2, `subagent` 1, `none` 0. The `high-risk`
profile allows no floor `none`.

Warnings never change the exit code: blocking rule strength `local` (no CI
wiring); `proven.state: unproven` on a commissioned contract; proof older than
`max_age_days`; empty `ci_checks`; tracker `none`; only `subagent` preferred
while review is required.

### v1 contracts under factory-run

A v1 contract stays valid and the validator treats it exactly as before.
`factory-run` applies these defaults and lists them in the evidence record as
`v1_defaults_applied`: `ci_checks` `[]` (CI not evaluated); `risk` default class
`standard`, no path rules, no overrides; no enforcement; `intake.tracker` `none`
(requirement text supplied inline); `harnesses` preference `[subagent]`, floor
`subagent` for standard and high-risk and `none` for lightweight, counts 0, 1, 1;
acceptance tests `not-applicable`; no CI wait; `proven` `unproven`.

### Example (illustrative only; never copy values into a real contract)

```yaml
schema_version: 2
status: commissioned
profile: production
domain: {specification: docs/product-spec.md, architecture: docs/architecture.md}
policies: [.factory/policies/engineering.md]
standards: [.factory/standards/verification.md]
processes: []
templates: [.factory/templates/pull-request.md]
patterns: []
verification:
  checks:
    - {id: unit-tests, argv: [dotnet, test, src/App.sln], cwd: ., required: true}
  ci_checks:
    - {name: build-and-test, required: true, source: github-check-run, accept_conclusions: [success]}
    - {name: factory-enforcement, required: true, source: github-check-run, accept_conclusions: [success]}
  ci_checks_reason: null
  independent_review: risk-based
risk:
  default_class: standard
  path_rules:
    - {id: pipeline-and-signing, class: high-risk, globs: [".github/workflows/**", "build/signing/**"]}
    - {id: docs-only, class: lightweight, globs: ["docs/**"]}
  override_by: [example-owner-login]
enforcement:
  runner: .factory/enforce/Invoke-FactoryEnforcement.ps1
  ci_ref: .github/workflows/factory-enforcement.yml
  ci_check_name: factory-enforcement
  rules:
    - id: no-nullable-enable
      policy: .factory/policies/engineering.md
      policy_refs: [ENG-004]
      script: .factory/enforce/rules/blocking/no-nullable-enable.ps1
      mode: blocking
  unenforced:
    - {policy: .factory/policies/engineering.md, reason: "ENG-002 requires human judgement."}
intake:
  tracker: linear
  reason: null
  scope: EXAMPLE
  id_template: "EXAMPLE-{n}"
  risk_labels: {lightweight: risk-low, standard: risk-medium, high-risk: risk-high}
  definition_of_ready: null
  link_back: [pr_link_comment, evidence_comment]
  status_names: null
  notify: {kind: none, target: null}
harnesses:
  verifier_preference: [cli-process, subagent]
  cli: [codex, claude]
  ci_job: null
  independence_floor: {lightweight: none, standard: subagent, high-risk: cli-process}
  verifier_count: {lightweight: 0, standard: 1, high-risk: 3}
acceptance_tests: {separate_author: requested, paths: ["**/*.Tests/**", "tests/**"], reason: null}
execution:
  max_rework_attempts: 2
  ci_wait: {mode: event, poll_interval_seconds: 300, max_wait_seconds: 5400}
delivery: {allow_branch: true, allow_commit: true, allow_push: true, allow_draft_pr: true, auto_merge: false}
proven: {state: unproven, last_run_date: null, run_ref: null, base_sha: null, max_age_days: 90}
```
