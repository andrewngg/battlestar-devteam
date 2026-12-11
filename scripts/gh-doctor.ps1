#Requires -Version 5.1
<#
  Preflight for the GitHub connection used by [Git] and [DevOps].
  One-shot, read-only: verifies gh install, auth, identity, credentials,
  remotes and repo access. Never pushes, never prints a token.

    .\scripts\gh-doctor.ps1
    .\scripts\gh-doctor.ps1 -Quiet

  Exit 0 = ready to push/PR. Exit 1 = at least one FAIL (details printed).
#>
[CmdletBinding()]
param(
    [string]$Project = "",
    [switch]$Quiet
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location -LiteralPath $RepoRoot

$failures = New-Object System.Collections.Generic.List[string]
$warnings = New-Object System.Collections.Generic.List[string]
$checks = 0

function Check([bool]$ok, [string]$name, [string]$detail = "") {
    $script:checks++
    if ($ok) {
        if (-not $Quiet) { Write-Host ("  ok   " + $name + $(if ($detail) { " ($detail)" } else { "" })) }
    } else {
        $script:failures.Add($(if ($detail) { "$name - $detail" } else { $name }))
        Write-Host ("  FAIL " + $name + $(if ($detail) { " - " + $detail } else { "" }))
    }
}

function Warn([bool]$ok, [string]$name, [string]$detail = "") {
    if (-not $ok) { $script:warnings.Add("$name - $detail"); Write-Host ("  warn " + $name + " - " + $detail) }
    elseif (-not $Quiet) { Write-Host ("  ok   " + $name + $(if ($detail) { " ($detail)" } else { "" })) }
}

$cfgPath = Join-Path $RepoRoot "config\github.yaml"
$cfgText = ""
if (Test-Path -LiteralPath $cfgPath) { $cfgText = Get-Content -LiteralPath $cfgPath -Raw -Encoding UTF8 }
else { $failures.Add("config/github.yaml missing"); $checks++ }

function Get-Key([string]$key, [string]$default = "") {
    if (-not $script:cfgText) { return $default }
    $m = [regex]::Match($script:cfgText, "(?m)^\s*" + [regex]::Escape($key) + ":\s*(.*?)\s*$")
    if ($m.Success) {
        $v = $m.Groups[1].Value.Trim().Trim('"').Trim("'")
        if ($v) { return $v }
    }
    return $default
}

$login       = Get-Key "login"
$pushModel   = Get-Key "model" "fork-pr"
$pushRemote  = Get-Key "remote" "fork"
$upstream    = Get-Key "upstream"
$fork        = Get-Key "fork"
$baseBranch  = Get-Key "base_branch" "main"
$prMode      = Get-Key "mode" "draft-auto"

# -Project checks a project's own delivery target instead of this repo's.
$projectRepo = ""
$projectWork = ""
if ($Project) {
    $pRepo = Get-Key ($Project + "_repo")
    if ($pRepo) {
        $projectRepo = $pRepo
        $upstream    = $pRepo
        $baseBranch  = Get-Key ($Project + "_base_branch") $baseBranch
        $pushModel   = Get-Key ($Project + "_model") "direct"
        $projectWork = (Get-Key ($Project + "_workdir")) -replace '/', '\'
    }
    else {
        Check $false "config/github.yaml has a $Project target" "no ${Project}_repo key"
    }
}
if ($projectWork) {
    Check (Test-Path -LiteralPath $projectWork) "project workdir exists" $projectWork
    if (Test-Path -LiteralPath $projectWork) { Set-Location -LiteralPath $projectWork }
}

# --- 1. gh binary -----------------------------------------------------------
$gh = $null
$cmd = Get-Command gh -ErrorAction SilentlyContinue
if ($cmd) { $gh = $cmd.Source }
elseif (Test-Path -LiteralPath "C:\Program Files\GitHub CLI\gh.exe") { $gh = "C:\Program Files\GitHub CLI\gh.exe" }
Check ($null -ne $gh) "gh CLI installed" $(if ($gh) { $gh } else { "not on PATH and not in C:\Program Files\GitHub CLI" })

if (-not $gh) {
    Write-Host ""
    Write-Host ("FAILED: " + $failures.Count + " of " + $checks + " checks")
    $failures | ForEach-Object { Write-Host ("  - " + $_) }
    exit 1
}

$prevEAP = $ErrorActionPreference
$ErrorActionPreference = "Continue"
$authOut = (& $gh auth status 2>&1 | Out-String)
$authExit = $LASTEXITCODE
$ErrorActionPreference = $prevEAP

# --- 2. auth ----------------------------------------------------------------
Check ($authExit -eq 0) "gh authenticated" $authOut.Trim()
$me = ""
if ($authExit -eq 0) {
    $ErrorActionPreference = "Continue"
    $me = (& $gh api user --jq ".login" 2>$null | Out-String).Trim()
    $ErrorActionPreference = $prevEAP
}
Check ([bool]$me) "token identifies an account" $me
Check (($login -eq "") -or ($me -eq $login)) "account matches config (login=$login)" $me

$scopeMatch = [regex]::Match($authOut, "Token scopes:\s*(.+)")
$scopes = if ($scopeMatch.Success) { $scopeMatch.Groups[1].Value } else { "" }
Check ($scopes -match "'repo'") "token has repo scope" $scopes.Trim()

# --- 3. git identity + credentials -----------------------------------------
$gitName = (& git config --global user.name 2>$null | Out-String).Trim()
$gitEmail = (& git config --global user.email 2>$null | Out-String).Trim()
Check ([bool]$gitName) "git user.name set" $gitName
Check ([bool]$gitEmail) "git user.email set" $gitEmail

$helpers = (& git config --get-all "credential.https://github.com.helper" 2>$null | Out-String).Trim()
Check ($helpers -match "gh") "git credential helper routes through gh" $helpers

# --- 4. remotes -------------------------------------------------------------
$pushRepo = if ($pushModel -eq "direct") { $upstream } else { $fork }
if ($projectRepo) {
    $origUrl = (& git remote get-url origin 2>$null | Out-String).Trim()
    Check ($origUrl -match [regex]::Escape($projectRepo)) "project clone origin -> $projectRepo" $origUrl
    $baseRef = (& git rev-parse --verify ("origin/" + $baseBranch) 2>$null | Out-String).Trim()
    Check ([bool]$baseRef) "base branch origin/$baseBranch present" $(if ($baseRef) { $baseRef.Substring(0, 7) } else { "run: git fetch origin $baseBranch" })
}
else {
    if ($pushModel -ne "direct") {
        $forkUrl = (& git remote get-url $pushRemote 2>$null | Out-String).Trim()
        Check ($forkUrl -match [regex]::Escape($fork)) "push remote '$pushRemote' -> $fork" $forkUrl
    }
    $origUrl = (& git remote get-url origin 2>$null | Out-String).Trim()
    Check ($origUrl -match [regex]::Escape($upstream)) "origin -> $upstream" $origUrl
}

# --- 5. repo permissions ----------------------------------------------------
$ErrorActionPreference = "Continue"
$pushPerm = (& $gh api "/repos/$pushRepo" --jq ".permissions.push" 2>$null | Out-String).Trim()
$upPerm = (& $gh api "/repos/$upstream" --jq ".permissions.pull" 2>$null | Out-String).Trim()
$ErrorActionPreference = $prevEAP
Check ($pushPerm -eq "true") "write access to $pushRepo" $pushPerm
Check ($upPerm -eq "true") "read access to $upstream" $upPerm

# --- 6. working tree (advisory) --------------------------------------------
$dirty = (& git status --porcelain 2>$null | Out-String).Trim()
Warn ([string]::IsNullOrWhiteSpace($dirty)) "working tree clean" $(if ($dirty) { "uncommitted changes - [Git] commits before shipping" } else { "" })

Write-Host ""
if ($failures.Count -gt 0) {
    Write-Host ("FAILED: " + $failures.Count + " of " + $checks + " checks")
    $failures | ForEach-Object { Write-Host ("  - " + $_) }
    exit 1
}
Write-Host ("PASSED: " + $checks + " checks - model=$pushModel pr=$prMode base=$upstream`:$baseBranch")
exit 0
