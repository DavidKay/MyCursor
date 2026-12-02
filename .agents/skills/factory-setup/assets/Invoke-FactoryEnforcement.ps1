#requires -Version 7.0
# factory-runner-version: 1
<#
.SYNOPSIS
Runs every Software Factory enforcement rule over the files changed between two commits.

.DESCRIPTION
Fixed asset shipped by the A*A repository and copied verbatim into a target repository at
.factory/enforce/Invoke-FactoryEnforcement.ps1. Do not edit the copy. Standard output carries exactly one
compact JSON object; human-readable log lines go to standard error.
Exit codes: 0 = no blocking failure, 1 = a blocking rule failed, 2 = error (never a pass).
#>
[CmdletBinding()]
param(
    [string]$Mode,
    [string]$BaseSha,
    [string]$CandidateSha,
    [string]$RepositoryRoot,
    [switch]$SelfTest
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$RuleTimeoutMilliseconds = 120000

function Write-Log([string]$Text) { [Console]::Error.WriteLine($Text) }

function Write-Json($Value) {
    [Console]::Out.WriteLine(($Value | ConvertTo-Json -Depth 8 -Compress))
}

function Stop-WithError([string]$Message) {
    Write-Log "error: $Message"
    Write-Json ([ordered]@{ runner_version = 1; status = 'error'; message = $Message })
    exit 2
}

function Get-RuleScripts([string]$Root, [string]$Directory) {
    $path = Join-Path $Root ".factory/enforce/rules/$Directory"
    if (-not (Test-Path -LiteralPath $path -PathType Container)) { return @() }
    $names = [string[]]@(Get-ChildItem -LiteralPath $path -Filter '*.ps1' -File | ForEach-Object { $_.Name })
    [Array]::Sort($names, [StringComparer]::Ordinal)
    return @($names | ForEach-Object { Join-Path $path $_ })
}

function New-ErrorResult([string]$Message) {
    return [pscustomobject]@{ status = 'error'; violations = @(); message = $Message }
}

# Runs one rule script and applies the strict result contract (never returns a pass on a doubt).
function Invoke-Rule([string]$Script, [string]$Root, [string]$ChangedFilesPath) {
    $stem = [IO.Path]::GetFileNameWithoutExtension($Script)
    $info = [Diagnostics.ProcessStartInfo]::new()
    $info.FileName = [Diagnostics.Process]::GetCurrentProcess().MainModule.FileName
    foreach ($argument in @('-NoProfile', '-NonInteractive', '-File', $Script,
            '-RepositoryRoot', $Root, '-ChangedFilesPath', $ChangedFilesPath)) {
        $info.ArgumentList.Add($argument)
    }
    $info.RedirectStandardOutput = $true
    $info.RedirectStandardError = $true
    $info.UseShellExecute = $false
    $process = [Diagnostics.Process]::new()
    $process.StartInfo = $info
    try {
        [void]$process.Start()
        $stdoutTask = $process.StandardOutput.ReadToEndAsync()
        $stderrTask = $process.StandardError.ReadToEndAsync()
        if (-not $process.WaitForExit($RuleTimeoutMilliseconds)) {
            try { $process.Kill($true) } catch { }
            return New-ErrorResult 'timeout'
        }
        $process.WaitForExit()
        $stdout = $stdoutTask.GetAwaiter().GetResult()
        [void]$stderrTask.GetAwaiter().GetResult()
        $exitCode = $process.ExitCode
    }
    catch {
        return New-ErrorResult "could not run rule: $($_.Exception.Message)"
    }
    finally {
        $process.Dispose()
    }

    $lines = @($stdout -split "`r?`n" | Where-Object { $_.Trim() -ne '' })
    if ($lines.Count -ne 1) { return New-ErrorResult 'stdout is not exactly one JSON object' }
    try { $parsed = $lines[0] | ConvertFrom-Json -ErrorAction Stop }
    catch { return New-ErrorResult 'stdout is not valid JSON' }
    if ($parsed -isnot [pscustomobject]) { return New-ErrorResult 'stdout is not a JSON object' }
    $names = @($parsed.PSObject.Properties.Name)
    if (-not ($names -contains 'rule_id') -or -not ($names -contains 'status')) {
        return New-ErrorResult 'JSON object lacks rule_id or status'
    }
    if ($parsed.rule_id -isnot [string] -or $parsed.rule_id -cne $stem) {
        return New-ErrorResult "rule_id '$($parsed.rule_id)' does not match file name '$stem'"
    }
    $expectedExit = $null
    if ($parsed.status -is [string]) {
        $expectedExit = switch -CaseSensitive ($parsed.status) { 'pass' { 0 } 'fail' { 1 } 'error' { 2 } default { $null } }
    }
    if ($null -eq $expectedExit) { return New-ErrorResult "invalid status '$($parsed.status)'" }
    if ($exitCode -notin 0, 1, 2) { return New-ErrorResult "unexpected exit code $exitCode" }
    if ($exitCode -ne $expectedExit) { return New-ErrorResult "exit code $exitCode disagrees with status '$($parsed.status)'" }
    $violations = @()
    if ($names -contains 'violations' -and $null -ne $parsed.violations) { $violations = @($parsed.violations) }
    $message = if ($names -contains 'message') { $parsed.message } else { $null }
    return [pscustomobject]@{ status = $parsed.status; violations = $violations; message = $message }
}

function Write-ChangedFiles([string[]]$Paths) {
    $file = [IO.Path]::GetTempFileName()
    $text = if ($Paths.Count -gt 0) { ($Paths -join "`n") + "`n" } else { '' }
    [IO.File]::WriteAllText($file, $text, [Text.UTF8Encoding]::new($false))
    return $file
}

function Invoke-SelfTest([string]$Root) {
    $entries = @()
    $overall = 'pass'
    $erroredRule = $false
    foreach ($directory in 'blocking', 'advisory') {
        foreach ($script in Get-RuleScripts $Root $directory) {
            $id = [IO.Path]::GetFileNameWithoutExtension($script)
            $fixtures = Join-Path $Root ".factory/enforce/fixtures/$id"
            $outcomes = @{}
            foreach ($kind in 'pass', 'fail') {
                $folder = Join-Path $fixtures $kind
                $files = @(if (Test-Path -LiteralPath $folder -PathType Container) {
                        Get-ChildItem -LiteralPath $folder -Recurse -File
                    })
                if ($files.Count -eq 0) {
                    Write-Log "error: rule $id has no fixtures in $kind/"
                    $outcomes[$kind] = $null
                    continue
                }
                $relative = @($files | ForEach-Object {
                        [IO.Path]::GetRelativePath($folder, $_.FullName).Replace('\', '/')
                    })
                $list = Write-ChangedFiles $relative
                try { $result = Invoke-Rule $script $folder $list } finally { Remove-Item -LiteralPath $list -Force -ErrorAction SilentlyContinue }
                $outcomes[$kind] = if ($kind -eq 'pass') { $result.status -eq 'pass' }
                else { $result.status -eq 'fail' -and $result.violations.Count -ge 1 }
                if ($result.status -eq 'error') {
                    $erroredRule = $true
                    if ($result.message) { Write-Log "rule ${id}: $($result.message)" }
                }
            }
            if ($null -eq $outcomes['pass'] -or $null -eq $outcomes['fail']) {
                $overall = 'error'
                $outcomes['pass'] = [bool]$outcomes['pass']
                $outcomes['fail'] = [bool]$outcomes['fail']
            }
            elseif (-not ($outcomes['pass'] -and $outcomes['fail']) -and $overall -ne 'error') { $overall = 'fail' }
            $entries += [ordered]@{ rule_id = $id; pass_ok = [bool]$outcomes['pass']; fail_ok = [bool]$outcomes['fail'] }
        }
    }
    if ($erroredRule) { $overall = 'error' }
    Write-Json ([ordered]@{ runner_version = 1; self_test = @($entries); status = $overall })
    exit $(switch ($overall) { 'pass' { 0 } 'fail' { 1 } default { 2 } })
}

try {
    if ($Mode -cnotin 'agent-preflight', 'ci') { Stop-WithError "-Mode must be agent-preflight or ci" }
    if (-not $RepositoryRoot) {
        $RepositoryRoot = (& git rev-parse --show-toplevel 2>$null)
        if ($LASTEXITCODE -ne 0 -or -not $RepositoryRoot) { Stop-WithError 'not inside a git repository' }
    }
    $RepositoryRoot = (Resolve-Path -LiteralPath $RepositoryRoot).Path

    if ($SelfTest) { Invoke-SelfTest $RepositoryRoot }

    if (-not $BaseSha -or -not $CandidateSha) { Stop-WithError 'BaseSha and CandidateSha are required unless -SelfTest is used' }
    foreach ($sha in $BaseSha, $CandidateSha) {
        if ($sha -notmatch '^[0-9a-fA-F]{40}$') { Stop-WithError "invalid SHA '$sha'" }
        & git -C $RepositoryRoot rev-parse --verify --quiet "$sha^{commit}" *> $null
        if ($LASTEXITCODE -ne 0) { Stop-WithError "commit not found: $sha" }
    }

    $head = (& git -C $RepositoryRoot rev-parse HEAD)
    if ($LASTEXITCODE -ne 0 -or $head -ine $CandidateSha) {
        Stop-WithError 'checkout HEAD does not match CandidateSha'
    }
    & git -C $RepositoryRoot merge-base --is-ancestor $BaseSha $CandidateSha
    if ($LASTEXITCODE -ne 0) { Stop-WithError 'BaseSha is not an ancestor of CandidateSha' }
    $dirty = @(& git -C $RepositoryRoot status --porcelain --untracked-files=no)
    if ($LASTEXITCODE -ne 0) { Stop-WithError 'git status failed' }
    if ($dirty.Count -gt 0) { Stop-WithError 'working tree has uncommitted tracked changes' }

    # Never let a candidate replace, remove or introduce governing enforcement
    # scripts or grandfather data and then claim original-baseline compliance.
    & git -C $RepositoryRoot diff --quiet $BaseSha $CandidateSha -- .factory/enforce
    if ($LASTEXITCODE -ne 0) { Stop-WithError 'enforcement artefacts differ from approved base or git diff failed' }
    $enforcementDirty = @(& git -C $RepositoryRoot status --porcelain --untracked-files=all --ignored -- .factory/enforce)
    if ($LASTEXITCODE -ne 0 -or $enforcementDirty.Count -gt 0) {
        Stop-WithError 'enforcement directory has uncommitted, untracked or ignored files'
    }

    $changed = @(& git -C $RepositoryRoot diff --no-renames --name-only "$BaseSha...$CandidateSha")
    if ($LASTEXITCODE -ne 0) { Stop-WithError 'git diff failed' }
    $changedFile = Write-ChangedFiles ([string[]]$changed)

    $results = @()
    $summary = [ordered]@{ blocking_failed = 0; blocking_errors = 0; advisory_failed = 0; advisory_errors = 0 }
    try {
        foreach ($directory in 'blocking', 'advisory') {
            foreach ($script in Get-RuleScripts $RepositoryRoot $directory) {
                $id = [IO.Path]::GetFileNameWithoutExtension($script)
                Write-Log "running $directory rule $id"
                $result = Invoke-Rule $script $RepositoryRoot $changedFile
                if ($result.status -eq 'fail') { $summary["${directory}_failed"] += 1 }
                if ($result.status -eq 'error') { $summary["${directory}_errors"] += 1 }
                $results += [ordered]@{
                    rule_id = $id; mode = $directory; status = $result.status
                    violations = @($result.violations); message = $result.message
                }
            }
        }
    }
    finally {
        Remove-Item -LiteralPath $changedFile -Force -ErrorAction SilentlyContinue
    }

    $headAfter = (& git -C $RepositoryRoot rev-parse HEAD)
    if ($LASTEXITCODE -ne 0 -or $headAfter -ine $CandidateSha) {
        Stop-WithError 'checkout HEAD changed during enforcement'
    }
    $dirtyAfter = @(& git -C $RepositoryRoot status --porcelain --untracked-files=no)
    if ($LASTEXITCODE -ne 0 -or $dirtyAfter.Count -gt 0) {
        Stop-WithError 'working tree changed during enforcement'
    }
    $enforcementDirtyAfter = @(& git -C $RepositoryRoot status --porcelain --untracked-files=all --ignored -- .factory/enforce)
    if ($LASTEXITCODE -ne 0 -or $enforcementDirtyAfter.Count -gt 0) {
        Stop-WithError 'enforcement directory changed during enforcement'
    }

    Write-Json ([ordered]@{
            runner_version = 1; mode = $Mode; base_sha = $BaseSha; candidate_sha = $CandidateSha
            results = @($results); summary = $summary
        })
    if ($summary.blocking_errors -gt 0) { exit 2 }
    if ($summary.blocking_failed -gt 0) { exit 1 }
    exit 0
}
catch {
    Stop-WithError $_.Exception.Message
}
