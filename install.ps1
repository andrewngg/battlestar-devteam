#Requires -Version 5.1
<#
  BattleStar DevTeam - Win11 one-shot installer.
  Verifies toolchain, validates repo config, and stamps this machine.
  Idempotent. Does not start any service.
#>
[CmdletBinding()]
param(
    [string]$NodeIdentity = "",
    [switch]$Quiet
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location -LiteralPath $RepoRoot

function Write-Step($msg) { if (-not $Quiet) { Write-Host "[install] $msg" } }

Write-Step "repo: $RepoRoot"

foreach ($tool in @("git", "node", "pwsh")) {
    if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) {
        throw "Missing required tool: $tool"
    }
    Write-Step "ok: $tool"
}

$required = @(
    "config\hub.yaml",
    "config\team-rules.md",
    "projects\_template",
    "scripts\new-project.ps1",
    "scripts\dual-write.ps1",
    "scripts\validate.ps1"
)
foreach ($rel in $required) {
    if (-not (Test-Path -LiteralPath (Join-Path $RepoRoot $rel))) {
        throw "Missing required path: $rel"
    }
}
Write-Step "config + scripts present"

$hub = Join-Path $RepoRoot "config\hub.yaml"
if (Select-String -LiteralPath $hub -Pattern "CHANGE-ME" -Quiet) {
    Write-Warning "config/hub.yaml still has join_code: CHANGE-ME - set it before joining the Hub group."
}

if ($NodeIdentity) {
    $stamp = Join-Path $RepoRoot ".install-stamp"
    "node_identity=$NodeIdentity`ninstalled_at=$(Get-Date -Format o)`n" | Set-Content -LiteralPath $stamp -Encoding UTF8
    Write-Step "node identity stamped: $NodeIdentity"
}

& (Join-Path $RepoRoot "scripts\validate.ps1") -Quiet
Write-Step "install complete"
