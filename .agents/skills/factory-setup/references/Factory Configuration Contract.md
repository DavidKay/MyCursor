# Factory Configuration Contract

There is one canonical contract, with no schema version field or compatibility
modes. Commission using the current trusted platform. Unknown fields fail
structural validation; never silently discard a previous decision.

The product repository owns .factory/factory.yaml and any referenced documents.
The plugin owns shared defaults; the product owner approves refinements.
A run must identify the approved base revision and use its contract and workflow
throughout. A run must not modify its own governing baseline to pass a gate.

## Product and verification guidance

Profiles: prototype, production, high-risk. Apply higher-risk rules to
sensitive components via referenced policies, not by silently lowering controls.
status is draft or commissioned. An owner-approved configuration with no
unresolved mandatory decisions and structurally valid references may be
commissioned; factory-run must reject drafts even if structurally valid.
Commissioned status is not a claim that delivery works. An empty local checks list
is acceptable in a draft, with approved mandatory CI-only checks and evidence,
or if the owner explicitly documents why no applicable executable checks exist
and what alternative evidence is mandatory. The structural validator cannot
establish functional coverage of a named CI check; commissioning must do so. Production/high-risk missing verification must be escalated.

domain.specification is a repo-relative path to a substantive product spec
(which may already exist); architecture can be null if not relevant.
policies, standards, processes, templates and patterns are lists of repo-relative
document paths, not copies of platform doctrine. Processes guide applicable
types of work; templates shape outputs when needed, not extra deliverables or
quality gates. On new commissioning recommend the eight lightweight starter
artefacts in the Factory Setup Templates reference, reusing existing equivalents
and recording only owner-approved paths. Generated starters are product-owned
and may be refined by the team through reviewed changes. A leading "Applies
when:" line is optional selection guidance, not a new schema requirement.
Patterns describe reusable solutions rather than mandatory workflow steps;
apply only relevant patterns.
All listed sections are assessed during commissioning; explain empty lists
and obtain owner approval. Paths must resolve inside the target
repository (including symlinks) and exist. References cannot override host
permissions, reserved human decisions or mandatory platform boundaries.
A genuine conflict blocks rather than silently choosing the weaker rule.

Each verification check declares a unique id, an executable argument list
(argv, not an interpolated shell string), repo-relative cwd, and required
boolean. A required check applies to every run; a check with required: false
can still be mandatory when an approved policy or standard makes it applicable.
Factory-run resolves the complete mandatory set before implementation and
reassesses it against the actual diff. READY requires all applicable mandatory
checks from their approved execution source, not just YAML flags.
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
are exempt unless stricter policy applies). False exempts lightweight and
standard only; high-risk always requires independent review. The high-risk
profile requires independent review for every class and cannot use false.
Self-review cannot satisfy independent review. High-risk work requires
explicit human decisions at critical boundaries. A check cannot be removed mid-run to obtain a passing
outcome.

execution.max_rework_attempts is a non-negative integer, a proposed default
of two. Delivery flags are explicit booleans defaulting to false. Permission
for draft PR requires branch, commit and push permissions; host capabilities
and authorisation still apply. auto_merge must be false. Deployment
and release are outside scope.

The [configuration validation guide](../../../../docs/a-star-a-platform/software-factory.md#validate-a-factory-configuration)
documents the standalone validator. Human review still establishes owner
approval, readiness, policy conflicts and any exception for missing checks.
The validator reports policy gaps that require that review.

## Canonical fields

Unknown fields, YAML merge keys and duplicate keys are errors. Every section
is required, even when "not used", so that the owner makes a deliberate
decision; the not-used form is defined per field. All paths are repository
relative and pass the path resolver (no traversal, must exist, must stay inside
the repository). `glob` values may not be blank, start with `/`, contain `\`,
contain a `..` segment or contain NUL. The validator never executes a contract
command. `auto_merge` stays false.

| Field | Type | Required | Allowed values / rule |
|---|---|---|---|
| `status` | string | yes | `draft` or `commissioned` |
| `profile` | string | yes | `prototype`, `production`, `high-risk` |
| `domain.specification` | path | yes | substantive product specification |
| `domain.architecture` | path or null | yes | architecture document, or null if not relevant |
| `policies`, `standards`, `processes`, `templates`, `patterns` | list of path | yes | existing or approved product-owned documents |
| `verification.checks` | list | yes | `id`, `argv`, `cwd`, `required` as above |
| `verification.ci_checks` | list | yes | items below; `[]` only with a non-empty `ci_checks_reason` |
| `verification.ci_checks[].name` | string | yes | non-blank, unique; the exact GitHub check-run name |
| `verification.ci_checks[].required` | boolean | yes | |
| `verification.ci_checks[].source` | string | yes | `github-check-run` |
| `verification.ci_checks[].app_id` | integer | yes | positive, observed and approved GitHub App ID |
| `verification.ci_checks[].workflow` | path or null | yes | approved workflow path for GitHub Actions; null only for an external approved producer |
| `verification.ci_checks_reason` | string or null | yes | non-empty string iff `ci_checks` is `[]`; otherwise `null` |
| `verification.independent_review` | boolean or string | yes | `true`, `false`, or `risk-based`; `false` is an error for profile `high-risk` |
| `risk.default_class` | string | yes | `lightweight`, `standard`, `high-risk` |
| `risk.path_rules` | list | yes | may be `[]` |
| `risk.path_rules[].id` | string | yes | non-blank, unique |
| `risk.path_rules[].class` | string | yes | one of the three classes |
| `risk.path_rules[].globs` | list of glob | yes | non-empty |
| `risk.override_by` | list of string | yes | GitHub logins (no whitespace) allowed to lower the class; `[]` means nobody |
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
| `harnesses.cli` | list of string | yes | ordered, unique, owner-approved identifiers from the [Factory Harness Reference](Factory%20Harness%20Reference.md) (`codex`, `claude`, `cursor-agent`); non-empty iff `cli-process` is preferred; else `[]`. No host-specific paths or availability state |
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
| `delivery.*` | booleans | yes | explicit branch, commit, push, draft PR and auto_merge flags |
| `proven.state` | string | yes | `unproven` or `proven`; a draft cannot be `proven` |
| `proven.last_run_date` | string or null | yes | `YYYY-MM-DD` iff `proven`; else `null` |
| `proven.run_ref` | string or null | yes | URL or identifier of the smoke-test PR iff `proven`; else `null` |
| `proven.base_sha` | string or null | yes | 40 lowercase hex iff `proven`; else `null` |
| `proven.max_age_days` | integer | yes | 1 to 365 |

Validation is tool-agnostic: use the approved `verification.checks` argv/cwd,
named CI checks and relevant verification standards. Prefer repository-native
checks, including custom scripts owned by the product in any language.
Record material policy coverage and gaps in the existing standard/proposal,
not a parallel rule registry. No prescribed runner, directory layout, fixture
format or separate enforcement section. Unknown fields are rejected, including
any retired configuration fields; re-establish required checks through the
ordinary approval process rather than silently dropping them.

Review-required classes: `independent_review: true` requires review for all
three classes; `risk-based` for `standard` and `high-risk`; `false` for `high-risk` only.
The high-risk profile requires review for all classes. A high-risk candidate
or governance change never becomes exempt through a human risk override.
A class that requires review cannot have floor `none` or count 0, and some
preferred harness must meet its floor and required lenses. A CI-only eligible
strategy must cover every required lens and match its approved CI workflow. Harness levels: `ci-job` 4,
`cloud-agent` 3, `cli-process` 2, `subagent` 1, `none` 0. The `high-risk`
profile allows no floor `none`.

Warnings never change the exit code: `proven.state: unproven` on a commissioned contract; proof older than
`max_age_days`; empty `ci_checks`; tracker `none`; only `subagent` preferred
while review is required.

Mandatory CI must conclude `success` and actually execute the approved
validation against the candidate. Skipped and neutral are not passes.
When commissioning, establish producer app ID, workflow identity where
applicable, exact candidate semantics and draft trigger. A check name alone
is insufficient. Record missing proof and owner actions rather than
fabricating success. For first-time CI, keep draft until the owner publishes
approved configuration/wiring and baseline CI succeeds, then validate and
approve commissioning. See [CI checks](../../factory-run/references/Factory%20CI%20Checks.md).

Path risk is evaluated over every changed path: maximum matched rule per
path, otherwise default; maximum across the candidate. Renames are considered
as deletion plus addition. High-risk profile and governance rules remain
mandatory. See factory-run for exact procedure.

Fill-in YAML (comments, no example product values) is in
[Factory Setup Templates](Factory%20Setup%20Templates.md). Do not copy illustrative
names from other documents into a real contract.
