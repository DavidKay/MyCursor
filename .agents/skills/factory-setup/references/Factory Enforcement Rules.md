# Factory Enforcement Rules

Conditional commissioning reference. Use only for explicitly approved custom
rule generation, changes to existing custom rules, or CI wiring. Existing
approved rules remain mandatory according to their configured mode. Prefer
existing build/test/lint/static analysis and CI evidence; do not generate a
rule for every policy statement merely because setup was invoked.

## Targeted rule generation

1. With owner opt-in, identify material gaps in existing checks and select the
   policy/standard statements in scope. Keep their IDs, or use
   `<file-stem>-<n>` in document order. Classify selected statements mechanical
   (two engineers would always agree on pass/fail from changed file contents)
   or judgement. Repository settings and absent thresholds are not mechanical
   code checks; record reasons, never invent a proxy. Record uncovered
   policies/standards in `enforcement.unenforced` (document-level reasons
   suffice outside the selected scope; identify unimplemented selected
   statements in the reason).
2. Before proposing a mechanical rule, use safe read-only inspection to count
   existing tracked violations; do not execute unapproved rule code. If none,
   propose a plain rule. Otherwise show the count and offer an approved
   grandfather list, record unenforced with reason/count, or remediate in a
   separate reviewed change. Never silently ignore existing violations.
   Grandfather lists live at `.factory/enforce/grandfather/<id>.txt`, one
   repository-relative path per line, `#` starts comments. A missing list
   MUST yield error/exit 2. Ignore fixtures. Create from current violators
   only; later additions require governance review; lists may shrink.
3. Propose each rule with policy reference, exact behavior, files inspected,
   mode (blocking/advisory), one passing and one failing example and any
   grandfather count/list size. Obtain explicit approval of script, fixtures
   and mode. Write only approved changes. Use the skeleton below and copy
   the trusted fixed runner asset verbatim if missing. Never silently
   replace an existing runner; review a proposed upgrade separately.
4. Read back every generated/changed script completely before execution.
   With approved permission run `Invoke-FactoryEnforcement.ps1 -Mode
   agent-preflight -SelfTest` when rules exist. Require exit 0 and valid
   passing fixture evidence for every approved rule. Fix or remove a failed
   rule only with owner approval, never ignore it. If no rules, no self-test.
5. CI wiring only when separately opted in, and generation only for GitHub
   Actions. Show exact workflow and obtain per-file approval. Use the
   candidate head SHA (not a synthetic merge commit), approved base and
   job name matching `enforcement.ci_check_name` and a required CI check.
   For other CI providers ask owner for wiring; generate nothing. Marking
   checks required in repository settings is an owner action. Do not add
   Git hooks or verifier workflows.

Unenforced means no custom runner rule; it does not remove a policy or
standard, or any applicable checks or independent review. Report strength
honestly: advisory, local, or CI (only candidate evidence can prove CI pass).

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
