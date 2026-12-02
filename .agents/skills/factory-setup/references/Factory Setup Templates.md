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

For missing purposes, propose the bundled starter at the matching path under
`.factory/` (drop `assets/defaults/`). Include its content in the commissioning
proposal; adapt only to observed repository conventions or approved decisions.
Register generated or reused repository-relative paths in `processes` or
`templates` respectively, once per path. Never overwrite an existing file or
copy an equivalent just to fill the list. Keep the leading "Applies when:"
line in generated documents for lightweight selection; it is optional for
existing documents. After approval, copy only the agreed missing defaults.
Teams may refine these ordinary product-owned Markdown files through reviewed
changes; no extra skill or platform update is required.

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
  unenforced: []             # policy, reason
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
  verifier_preference: [subagent]      # ci-job | cloud-agent | cli-process | subagent
  cli: []                    # ordered unique owner-approved CLI IDs; non-empty iff cli-process preferred
  ci_job: null               # {workflow, check_name, lenses} iff ci-job preferred
  independence_floor: {lightweight: none, standard: subagent, high-risk: subagent}
  verifier_count: {lightweight: 0, standard: 1, high-risk: 1}
acceptance_tests: {separate_author: not-applicable, paths: [], reason: <why>}  # reason null otherwise
execution:
  max_rework_attempts: 2
  ci_wait: {mode: event, poll_interval_seconds: 300, max_wait_seconds: 5400}
delivery: {allow_branch: false, allow_commit: false, allow_push: false, allow_draft_pr: false, auto_merge: false}
proven: {state: unproven, last_run_date: null, run_ref: null, base_sha: null, max_age_days: 90}
```

## Enforcement rule script skeleton

Every generated rule satisfies: `#requires -Version 7.0` (PowerShell 7+ only);
parameters exactly `-RepositoryRoot` and `-ChangedFilesPath` (both mandatory; the
file is UTF-8, LF, one repository-relative forward-slash path per line, deleted
paths may appear and are skipped); checks only the listed files; read-only, no
network, no other programs, no secrets; deterministic; under 120 seconds; exactly
one compact JSON object on stdout `{"rule_id","status":"pass|fail|error","violations":[{"path","line","message"}],"message"}`
(`violations` is `[]` on pass, `line` 0 when not applicable, `message` only on
error); exit `0` pass, `1` fail, `2` error, agreeing with status (an error is
never a pass); `rule_id` equals the file name stem and the contract `id`; every
violation message names the policy statement; `Set-StrictMode -Version Latest` and
`$ErrorActionPreference = 'Stop'`.
A rule that reads files containing text it prohibits (for example a fixture)
MUST skip paths under `.factory/enforce/fixtures/`. A rule with a grandfather
list MUST return status `error` (exit 2) when the list file is missing.

```powershell
#requires -Version 7.0
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$RepositoryRoot,
    [Parameter(Mandatory)][string]$ChangedFilesPath
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$ruleId = '<rule-id>'
try {
    $changed = @(Get-Content -LiteralPath $ChangedFilesPath | Where-Object { $_ -match '<file pattern>' })
    $violations = @()
    foreach ($relative in $changed) {
        $full = Join-Path $RepositoryRoot $relative
        if ($relative -replace '\\','/' -like '.factory/enforce/fixtures/*') { continue }
        if (-not (Test-Path -LiteralPath $full)) { continue }   # deleted file: skip
        $lineNumber = 0
        foreach ($line in Get-Content -LiteralPath $full) {
            $lineNumber++
            if ($line -match '<violation pattern>') {
                $violations += [ordered]@{ path = $relative; line = $lineNumber; message = '<what is prohibited> (<policy statement ID>).' }
            }
        }
    }
    $status = if ($violations.Count -eq 0) { 'pass' } else { 'fail' }
    [ordered]@{ rule_id = $ruleId; status = $status; violations = $violations } | ConvertTo-Json -Depth 5 -Compress
    exit $(if ($violations.Count -eq 0) { 0 } else { 1 })
}
catch {
    [ordered]@{ rule_id = $ruleId; status = 'error'; violations = @(); message = $_.Exception.Message } | ConvertTo-Json -Depth 5 -Compress
    exit 2
}
```

## Enforcement fixtures layout

```text
.factory/enforce/
  Invoke-FactoryEnforcement.ps1        # copied verbatim from assets/
  rules/blocking/<rule-id>.ps1         # a failure blocks READY
  rules/advisory/<rule-id>.ps1         # reported, never blocks
  fixtures/<rule-id>/pass/             # at least one file the rule MUST accept
  fixtures/<rule-id>/fail/             # at least one file the rule MUST reject
  grandfather/<rule-id>.txt            # optional; existing violators this rule must not fail on
```

## Evidence block (PR description)

Use the marker lines and required keys defined in the factory-run skill's
`Factory Evidence Record.md`; do not copy the schema here.

## Setup report

Repository / revision; discovery sources; profile and reasons; approved
contract and authority; included/omitted dimensions and reasons; changed paths; checks actually executed and results;
unverified checks; unresolved decisions; status; AJA memory; specialists or None.
For v2 also: tracker and scope; ID template worked example; risk table; rules with
strength; unenforced list; harness detection table for this machine; acceptance-test
mode; CI checks and wait settings; owner actions; smoke-test status.
