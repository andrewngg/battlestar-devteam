#Requires -Version 5.1
<#
  Dual-write a deliverable to CLI transcript + Hub group (mirrored locally).
  One-shot: never starts a service; Hub push has a short timeout and failures
  are queued instead of blocking the caller.

  Example:
    .\scripts\dual-write.ps1 -Project fsi-apk -Role Dev `
      -Message "[Dev] PR #42 opened: add offline cache - ready for CR." `
      -Artifact "projects/fsi-apk/03-dev/T-014/"
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Project,

    [Parameter(Mandatory = $true)]
    [ValidatePattern('^(01-leader|02-spec|03-trans-ms|04-trans-en|05-trans-zh|06-design|07-dev|08-cr|09-qa|10-devops|11-git|12-monitor)$')]
    [string]$Role,

    [Parameter(Mandatory = $true)]
    [string]$Message,

    [string]$Artifact = "",
    [string]$Group,
    [string]$HubUrl,
    [int]$TimeoutSec = 5,
    [switch]$SkipHub,
    [switch]$Quiet
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$ProjectDir = Join-Path $RepoRoot "projects\$Project"
if (-not (Test-Path -LiteralPath $ProjectDir)) { throw "project not found: projects/$Project" }

$configPath = Join-Path $RepoRoot "config\hub.yaml"
$config = Get-Content -LiteralPath $configPath -Raw -Encoding UTF8
if (-not $Group) {
    $m = [regex]::Match($config, '(?m)^\s{2}group_id:\s*(\S+)\s*$')
    $Group = if ($m.Success) { $m.Groups[1].Value } else { "battlestar-devteam" }
}
if (-not $HubUrl) {
    $m = [regex]::Match($config, '(?m)^\s{2}url:\s*(\S+)\s*$')
    $HubUrl = if ($m.Success) { $m.Groups[1].Value } else { "http://localhost:8080" }
}

$stamp = Get-Date -Format 'yyyy-MM-dd'
$ts = Get-Date -Format o
$cliDir = Join-Path $ProjectDir "log\cli"
$hubDir = Join-Path $ProjectDir "log\hub"
New-Item -ItemType Directory -Force -Path $cliDir, $hubDir | Out-Null

$cliLog = Join-Path $cliDir "${Role}_$stamp.log"
$hubLog = Join-Path $hubDir "${stamp}_group.log"

$status = "hub_push: skipped"
if (-not $SkipHub) {
    $payload = @{
        group   = $Group
        project = $Project
        role    = $Role
        message = $Message
        artifact = $Artifact
        sent_at = $ts
    } | ConvertTo-Json -Compress
    try {
        $uri = ($HubUrl.TrimEnd('/')) + "/groups/" + $Group + "/messages"
        Invoke-RestMethod -Uri $uri -Method Post -Body $payload -ContentType "application/json; charset=utf-8" -TimeoutSec $TimeoutSec | Out-Null
        $status = "hub_push: ok"
    } catch {
        $status = "hub_push: failed ($($_.Exception.Message))"
        $pending = Join-Path $hubDir "pending-$(Get-Date -Format 'yyyyMMdd-HHmmss').json"
        Set-Content -LiteralPath $pending -Value $payload -Encoding UTF8
    }
}

Add-Content -LiteralPath $cliLog -Value "$ts [$Role] $Message" -Encoding UTF8
if ($Artifact) {
    Add-Content -LiteralPath $cliLog -Value "$ts [$Role] artifact: $Artifact" -Encoding UTF8
}
Add-Content -LiteralPath $hubLog -Value "$ts $Message" -Encoding UTF8
Add-Content -LiteralPath $hubLog -Value "$ts [$Role] $status" -Encoding UTF8

Write-Host "[dual-write] cli=$([System.IO.Path]::GetFileName($cliLog)) hub=$([System.IO.Path]::GetFileName($hubLog)) $status"
if (-not $Quiet -and -not $SkipHub -and $status -ne "hub_push: ok") {
    Write-Warning "Hub push did not succeed; message queued under log/hub/."
}
