# Factory Setup Templates

Prefer existing product documentation. Only generate the subset approved
during commissioning. Use this file's schema version 2 skeleton as a starting
point, with discovered and approved values.

## Domain specification (if absent)

- Purpose and intended users
- Domain terms, boundaries and invariants
- Core behaviours and observable acceptance expectations
- Non-goals and constraints
- Sources and unresolved questions

## Engineering policy (if absent)

- Owner-approved risk profile and sensitive boundaries
- Permitted and prohibited changes
- Security/dependency constraints
- Human approval and authority boundaries
- Required verification and treatment of missing evidence

## Verification standard (if absent)

- Check ID, purpose, command, working directory, environment and success criteria
- Approved execution source (local or CI), actual exit code and required evidence
- Required functional acceptance evidence and affected-component test selection
- Independent review conditions
- Failure/rework and escalation limits
- Evidence location and known gaps

## Default processes and output templates

Recommend these eight lightweight, platform-neutral defaults for every new
factory, including prototypes. They are starting points, not additional
mandatory gates. Reuse an adequate existing equivalent instead of copying a
default. Read each proposed source and relevant existing document in full.

| Purpose | Bundled starter (under `assets/defaults/`) |
|---|---|
| Feature development | [processes/feature-development.md](../assets/defaults/processes/feature-development.md) |
| Defect resolution | [processes/defect-resolution.md](../assets/defaults/processes/defect-resolution.md) |
| Refactoring | [processes/refactoring.md](../assets/defaults/processes/refactoring.md) |
| Dependency management | [processes/dependency-management.md](../assets/defaults/processes/dependency-management.md) |
| Pull request | [templates/pull-request.md](../assets/defaults/templates/pull-request.md) |
| Feature requirement | [templates/feature-requirement.md](../assets/defaults/templates/feature-requirement.md) |
| Defect report | [templates/defect-report.md](../assets/defaults/templates/defect-report.md) |
| Architecture Decision Record | [templates/architecture-decision-record.md](../assets/defaults/templates/architecture-decision-record.md) |

Discover registered documents, engineering/contribution guides, ADR
directories and native PR/issue templates (case-insensitive names where
appropriate): root and `docs/`, `.github/PULL_REQUEST_TEMPLATE.md`,
`.github/PULL_REQUEST_TEMPLATE/`, `.github/ISSUE_TEMPLATE/` (including forms),
`.azuredevops/`, `.gitlab/merge_request_templates/` and
`.gitlab/issue_templates/`. Consider owner-provided tracker conventions;
an ADR example is not necessarily a template. Inspect purpose and content,
not just filenames. Propose reuse, generate or omit (reason) per purpose.
Resolve conflicting equivalents with the owner; if external-only, propose
a local equivalent or omission. Register each repository-relative path once.

Copy approved missing starters to the corresponding `.factory/` path,
adapting only to observed conventions or approved decisions. Never overwrite
existing files. Keep "Applies when:" in generated documents; optional for
existing ones. Teams own these ordinary Markdown files and refine them by
normal reviewed changes.

## Reusable pattern (if needed)

- Problem, applicability and constraints
- Existing implementation reference or recommended solution
- Alternatives, trade-offs and relevant verification

## Schema version 2 contract skeleton

Every field is REQUIRED unless a comment names the condition under which it is
`null`. Fill with owner-approved values only.

```yaml
schema_version: 2
status: draft                # draft | commissioned
profile: prototype           # prototype | production | high-risk
domain: {specification: <path>, architecture: null}   # architecture null if not relevant
policies: []
standards: []
processes: []
templates: []
patterns: []
verification:
  checks: []                 # id, argv, cwd, required
  ci_checks: []              # name, required, source: github-check-run, accept_conclusions (contains success)
  ci_checks_reason: null     # non-empty string iff ci_checks is []
  independent_review: risk-based   # true | false | risk-based; a class needing review cannot have floor none or count 0
risk:
  default_class: standard    # lightweight | standard | high-risk
  path_rules: []             # id, class, globs
  override_by: []            # GitHub logins; [] = nobody
enforcement:
  runner: .factory/enforce/Invoke-FactoryEnforcement.ps1
  ci_ref: null               # workflow path; null iff ci_check_name is null
  ci_check_name: null        # a required ci_checks entry when ci_ref is set
  rules: []                  # id, policy, policy_refs, script, mode
  unenforced: []             # policy, reason; record approved document-level omissions if no custom rules
intake:
  tracker: none              # linear | ado | github | none
  reason: <why none>         # non-blank iff tracker is none; else null
  scope: null                # non-null iff tracker is not none
  id_template: null          # contains {n} once iff tracker is not none
  risk_labels: null          # or {lightweight, standard, high-risk} distinct labels
  definition_of_ready: null
  link_back: []              # pr_link_comment | evidence_comment | status_transition; [] when none
  status_names: null         # {in_progress, in_review} iff status_transition listed
  notify: {kind: none, target: null}   # none | slack (target non-blank iff slack)
harnesses:
  verifier_preference: <approved ordered levels> # ci-job | cloud-agent | cli-process | subagent
  cli: []                    # ordered unique owner-approved CLI IDs; non-empty iff cli-process preferred
  ci_job: null               # {workflow, check_name, lenses} iff ci-job preferred
  independence_floor: <approved per-class floors> # see setup recommendations
  verifier_count: <approved per-class counts>
acceptance_tests: {separate_author: not-applicable, paths: [], reason: <why>}  # reason null otherwise
execution:
  max_rework_attempts: 2
  ci_wait: {mode: event, poll_interval_seconds: 300, max_wait_seconds: 5400}
delivery: {allow_branch: false, allow_commit: false, allow_push: false, allow_draft_pr: false, auto_merge: false}
proven: {state: unproven, last_run_date: null, run_ref: null, base_sha: null, max_age_days: 90}
```
