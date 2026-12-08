#Requires -Version 5.1
<#
  Create a project workspace from projects/_template.
  One project = one directory; only the Leader runs this.

  Example:
    .\scripts\new-project.ps1 -Slug fsi-apk -Title "FSI Android app" -Owner Leader
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidatePattern('^[a-z0-9][a-z0-9-]{1,48}$')]
    [string]$Slug,

    [string]$Title = "",

    [string]$Owner = "Leader",

    [switch]$Force
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$Template = Join-Path $RepoRoot "projects\_template"
$Target = Join-Path $RepoRoot "projects\$Slug"

if (-not (Test-Path -LiteralPath $Template)) { throw "template missing: $Template" }

if (Test-Path -LiteralPath $Target) {
    if (-not $Force) { throw "project already exists: projects/$Slug (use -Force to add missing dirs)" }
    $existing = $true
} else {
    New-Item -ItemType Directory -Force -Path $Target | Out-Null
    $existing = $false
}

$dirs = @(
    "00-brief", "01-spec", "02-design", "03-dev", "04-cr", "05-qa",
    "06-devops", "07-git", "08-trans-ms", "09-trans-en", "10-trans-zh",
    "11-monitor", "log\cli", "log\hub"
)
$created = @()
foreach ($d in $dirs) {
    $p = Join-Path $Target $d
    if (-not (Test-Path -LiteralPath $p)) {
        New-Item -ItemType Directory -Force -Path $p | Out-Null
        $created += $d
    }
}

$meta = Join-Path $Target "project.yaml"
if (-not (Test-Path -LiteralPath $meta)) {
    $lines = @(
        "slug: $Slug",
        ("title: " + ($(if ($Title) { $Title } else { $Slug }))),
        "owner: $Owner",
        "created: $(Get-Date -Format 'yyyy-MM-dd')",
        "status: active"
    )
    Set-Content -LiteralPath $meta -Value $lines -Encoding UTF8
}

Write-Host "project: projects/$Slug"
Write-Host "created: $(if ($created.Count) { $created -join ', ' } else { 'nothing (already complete)' })"

$stamp = Get-Date -Format 'yyyy-MM-dd'
$cliLog = Join-Path $Target "log\cli\01-leader_$stamp.log"
$hubLog = Join-Path $Target "log\hub\${stamp}_group.log"
$msg = "[Leader] Project created: projects/$Slug - owner $Owner. Workspace ready."
Add-Content -LiteralPath $cliLog -Value "$(Get-Date -Format o) [Leader] $msg" -Encoding UTF8
Add-Content -LiteralPath $hubLog -Value "$(Get-Date -Format o) $msg" -Encoding UTF8
Write-Host "logged: $msg"
