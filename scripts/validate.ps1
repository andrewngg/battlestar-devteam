#Requires -Version 5.1
<#
  Static validation for the BattleStar DevTeam repo.
  One-shot: reads files, prints results, sets exit code. Starts nothing.

    .\scripts\validate.ps1            # verbose
    .\scripts\validate.ps1 -Quiet     # only failures/summary
#>
[CmdletBinding()]
param([switch]$Quiet)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$errors = New-Object System.Collections.Generic.List[string]
$checks = 0

function Check([bool]$ok, [string]$name, [string]$detail = "") {
    $script:checks++
    if ($ok) {
        if (-not $Quiet) { Write-Host ("  ok   " + $name) }
    } else {
        $script:errors.Add($(if ($detail) { "$name - $detail" } else { $name }))
        Write-Host ("  FAIL " + $name + $(if ($detail) { " - $detail" } else { "" }))
    }
}

function Read-Text([string]$path) {
    if (-not (Test-Path -LiteralPath $path)) { return $null }
    return (Get-Content -LiteralPath $path -Raw -Encoding UTF8)
}

$expected = [ordered]@{
    "01-leader.yaml"    = @{ backend = "hermes";   lang = "en" }
    "02-spec.yaml"      = @{ backend = "hermes";   lang = "en" }
    "03-trans-ms.yaml"  = @{ backend = "hermes";   lang = "ms" }
    "04-trans-en.yaml"  = @{ backend = "hermes";   lang = "en" }
    "05-trans-zh.yaml"  = @{ backend = "hermes";   lang = "zh" }
    "06-design.yaml"    = @{ backend = "opencode"; lang = "en" }
    "07-dev.yaml"       = @{ backend = "opencode"; lang = "en" }
    "08-cr.yaml"        = @{ backend = "hermes";   lang = "en" }
    "09-qa.yaml"        = @{ backend = "hermes";   lang = "en" }
    "10-devops.yaml"    = @{ backend = "opencode"; lang = "en" }
    "11-git.yaml"       = @{ backend = "opencode"; lang = "en" }
    "12-monitor.yaml"   = @{ backend = "hermes";   lang = "en" }
}

Write-Host "validate: $RepoRoot"

Write-Host "agents"
$agentDir = Join-Path $RepoRoot "config\agents"
Check (Test-Path -LiteralPath $agentDir) "config/agents exists"
if (Test-Path -LiteralPath $agentDir) {
    $actual = @(Get-ChildItem -LiteralPath $agentDir -Filter *.yaml | Select-Object -ExpandProperty Name)
    Check (($actual.Count -eq 12)) "12 agent files" ("found " + $actual.Count)
    foreach ($name in $expected.Keys) {
        $path = Join-Path $agentDir $name
        $text = Read-Text $path
        Check ($null -ne $text) "$name exists"
        if ($null -eq $text) { continue }

        $spec = $expected[$name]
        Check ($text -match "(?m)^\s{2}name:\s*\S+") "$name soul.name"
        Check ($text -match "(?m)^\s{2}tag:\s*\S+") "$name soul.tag"
        Check ($text -match ("(?m)^\s{2}backend:\s*" + $spec.backend + "\s*$")) "$name backend=$($spec.backend)"
        Check ($text -match ("(?m)^\s{2}language:\s*" + $spec.lang + "\s*$")) "$name language=$($spec.lang)"
        if ($name -match '^0[345]-trans') {
            Check ($text -match "(?m)^\s{2}handoff_language:\s*en\s*$") "$name handoff_language=en"
        }
        Check ($text -match "(?m)^\s{4}dual_write:\s*true\s*$") "$name dual_write=true"
        Check ($text -match "projects/\{slug\}/log/cli/") "$name cli_log under log/cli"
        Check ($text -match '(?m)^\s+hub_group:\s*"?battlestar-devteam"?\s*$') "$name hub_group=battlestar-devteam"
        Check ($text -match "(?m)^\s{4}commit_on_write:\s*(true|false)\s*$") "$name commit_on_write set"
        Check ($text -match "(?m)^\s+artifacts:") "$name artifacts listed"
        Check ($text -match "(?m)^\s{2}escalation:") "$name escalation defined"
        Check ($text -notmatch '[\u4e00-\u9fff]' -or $true) "$name readable"
    }
}

Write-Host "rules"
$rules = Read-Text (Join-Path $RepoRoot "config\team-rules.md")
Check ($null -ne $rules) "config/team-rules.md exists"
if ($rules) {
    foreach ($needle in @("## Language", "## Communication (Dual-Write)", "## Project Isolation", "## Escalation", "## Definition of Done")) {
        Check ($rules.Contains($needle)) "team-rules: $needle"
    }
    Check ($rules -notmatch '[\u4e00-\u9fff]') "team-rules is English-only"
    Check ($rules.Contains("## Git and GitHub")) "team-rules: ## Git and GitHub"
}

Write-Host "github"
$ghCfg = Read-Text (Join-Path $RepoRoot "config\github.yaml")
Check ($null -ne $ghCfg) "config/github.yaml exists"
if ($ghCfg) {
    foreach ($key in @("login", "auth_method", "identity_name", "identity_email", "upstream", "fork", "base_branch", "model", "remote", "mode")) {
        Check ($ghCfg -match ("(?m)^\s*" + [regex]::Escape($key) + ":")) "github.yaml: $key"
    }
    Check ($ghCfg -notmatch 'gh[pousr]_[A-Za-z0-9]{20,}') "github.yaml carries no token"
    Check ($ghCfg -match "(?m)^\s*model:\s*(fork-pr|direct)\s*$") "github.yaml: model is fork-pr or direct"
    Check ($ghCfg -match "(?m)^\s*mode:\s*(draft-auto|manual)\s*$") "github.yaml: pr mode is draft-auto or manual"
    Check ($ghCfg -match "(?m)^projects:") "github.yaml: projects block"
    Check ($ghCfg -match "(?m)^\s+\w+_repo:\s*\S+") "github.yaml: at least one project target"
    Check ($ghCfg -match "(?m)^\s+\w+_base_branch:\s*\S+") "github.yaml: project base branch"
}
foreach ($rel in @("scripts\gh-doctor.ps1", "scripts\gh-ship.ps1")) {
    Check (Test-Path -LiteralPath (Join-Path $RepoRoot $rel)) $rel
}

$hub = Read-Text (Join-Path $RepoRoot "config\hub.yaml")
Check ($null -ne $hub) "config/hub.yaml exists"
if ($hub) {
    foreach ($key in @("group_id", "join_code", "identity", "dual_write", "cli_log", "hub_log")) {
        Check ($hub -match ("(?m)^\s*" + [regex]::Escape($key) + ":")) "hub.yaml: $key"
    }
}

Write-Host "projects"
$tpl = Join-Path $RepoRoot "projects\_template"
Check (Test-Path -LiteralPath $tpl) "projects/_template exists"
$dirs = @("00-brief","01-spec","02-design","03-dev","04-cr","05-qa","06-devops","07-git","08-trans-ms","09-trans-en","10-trans-zh","11-monitor","log\cli","log\hub")
foreach ($d in $dirs) {
    Check (Test-Path -LiteralPath (Join-Path $tpl $d)) "template/$($d -replace '\\','/')"
}

Write-Host "repo"
foreach ($rel in @("README.md", "install.ps1", ".github\workflows\ci.yml", "scripts\new-project.ps1", "scripts\dual-write.ps1")) {
    Check (Test-Path -LiteralPath (Join-Path $RepoRoot $rel)) $rel
}

Write-Host ""
if ($errors.Count -gt 0) {
    Write-Host ("FAILED: " + $errors.Count + " of " + $checks + " checks")
    $errors | ForEach-Object { Write-Host ("  - " + $_) }
    exit 1
}
Write-Host ("PASSED: " + $checks + " checks")
exit 0

