#Requires -Version 5.1
<#
  Ship one task branch to GitHub for the DevTeam: push -> draft PR -> verify.
  Idempotent: re-running on the same branch updates the push and reuses the open PR.
  Reads config/github.yaml. Never force-pushes, never pushes main/master, never
  prints a token. Artifact: projects/{slug}/07-git/{date}-branch-merge-tag.log

    .\scripts\gh-ship.ps1 -Branch T-014/offline-cache -Title "feat(cache): offline reads" -Project fsi-apk
    .\scripts\gh-ship.ps1 -Branch T-014/offline-cache -NoPR            # push only
    .\scripts\gh-ship.ps1 -Branch T-014/offline-cache -Title "..." -DryRun

  Exit 0 = branch pushed (and PR open/updated when the mode requires one).
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Branch,

    [string]$Title = "",

    [string]$Body = "",
    [string]$BodyFile = "",

    [string]$Task = "",
    [string]$TaskFile = "",

    [string]$Project = "",

    [switch]$NoPR,
    [switch]$Ready,
    [switch]$Direct,
    [switch]$NoDualWrite,
    [switch]$AllowDirty,
    [switch]$DryRun,
    [switch]$Quiet
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location -LiteralPath $RepoRoot
$stamp = Get-Date -Format 'yyyy-MM-dd'

function Write-Step($msg) { Write-Host "[ship] $msg" }

if ($TaskFile) {
    if (-not (Test-Path -LiteralPath $TaskFile)) { throw "task file not found: $TaskFile" }
    $Task = (Get-Content -LiteralPath $TaskFile -Raw).Trim()
}
if ($BodyFile) {
    if (-not (Test-Path -LiteralPath $BodyFile)) { throw "body file not found: $BodyFile" }
    $Body = (Get-Content -LiteralPath $BodyFile -Raw).Trim()
}

# --- config -----------------------------------------------------------------
$cfgPath = Join-Path $RepoRoot "config\github.yaml"
if (-not (Test-Path -LiteralPath $cfgPath)) { throw "config/github.yaml missing" }
$cfgText = Get-Content -LiteralPath $cfgPath -Raw -Encoding UTF8

function Get-Key([string]$key, [string]$default = "") {
    $m = [regex]::Match($script:cfgText, "(?m)^\s*" + [regex]::Escape($key) + ":\s*(.*?)\s*$")
    if ($m.Success) {
        $v = $m.Groups[1].Value.Trim().Trim('"').Trim("'")
        if ($v) { return $v }
    }
    return $default
}

$login      = Get-Key "login"
$upstream   = Get-Key "upstream"
$fork       = Get-Key "fork"
$baseBranch = Get-Key "base_branch" "main"
$pushModel  = Get-Key "model" "fork-pr"
$prMode     = Get-Key "mode" "draft-auto"
$pushRemote = Get-Key "remote" "fork"
$reviewers  = Get-Key "reviewers" ""
if ($Direct) { $pushModel = "direct" }

# --- per-project delivery target -------------------------------------------
# A project's code ships to the project's own repository/branch, resolved from
# <slug>_repo / <slug>_base_branch / <slug>_workdir / <slug>_model. Artefacts
# still land in this repo (projects/{slug}/07-git/).
if ($Project) {
    $pRepo = Get-Key ($Project + "_repo")
    if ($pRepo) {
        $upstream   = $pRepo
        $baseBranch = Get-Key ($Project + "_base_branch") $baseBranch
        if (-not $Direct) { $pushModel = Get-Key ($Project + "_model") $pushModel }
        $pWork = Get-Key ($Project + "_workdir")
        if ($pWork) {
            $pWork = $pWork -replace '/', '\'
            if (-not (Test-Path -LiteralPath $pWork)) {
                throw "project workdir not found: $pWork (clone " + $pRepo + " there first)"
            }
            Set-Location -LiteralPath $pWork
            Write-Step "workdir: $pWork"
        }
    }
    else {
        Write-Step "no $Project entry in config/github.yaml - shipping from this repo"
    }
}

if ($pushModel -eq "direct") { $pushRepo = $upstream; $targetRemote = "origin" }
else { $pushRepo = $fork; $targetRemote = $pushRemote }
$headRef = if ($pushModel -eq "direct") { $Branch } else { $login + ":" + $Branch }

# --- guards -----------------------------------------------------------------
if ($Branch -in @("main", "master", "HEAD", $baseBranch)) { throw "refusing to ship a protected ref: $Branch (base is $baseBranch)" }
$headSha = (& git rev-parse --verify ("refs/heads/" + $Branch) 2>$null | Out-String).Trim()
if (-not $headSha) { throw "local branch not found: $Branch (create and commit it first)" }

$dirtyRaw = (& git status --porcelain --untracked-files=no 2>$null | Out-String).Trim()
# Node-local config and runtime transcripts are not code: config/hub.yaml carries
# per-node identity, projects/*/log/ is appended live by the other roles.
$dirty = (@($dirtyRaw -split "`n") | Where-Object { $_.Trim() -and $_ -notmatch 'config/hub\.yaml' -and $_ -notmatch 'projects/[^/]+/log/' }) -join "`n"
if ($dirty -and -not $AllowDirty) {
    throw "working tree has uncommitted tracked changes - [Git] commits first, or pass -AllowDirty. Uncommitted:`n$dirty"
}

# --- gh ---------------------------------------------------------------------
$gh = $null
$cmd = Get-Command gh -ErrorAction SilentlyContinue
if ($cmd) { $gh = $cmd.Source }
elseif (Test-Path -LiteralPath "C:\Program Files\GitHub CLI\gh.exe") { $gh = "C:\Program Files\GitHub CLI\gh.exe" }
if (-not $gh) { throw "gh CLI not found (see scripts/gh-doctor.ps1)" }

$prevEAP = $ErrorActionPreference
$ErrorActionPreference = "Continue"
$authExit = 0
& $gh auth status *> $null
$authExit = $LASTEXITCODE
$ErrorActionPreference = $prevEAP
if ($authExit -ne 0) { throw "gh not authenticated - run scripts/gh-doctor.ps1" }

# --- remote ----------------------------------------------------------------
if ($pushModel -ne "direct") {
    $url = (& git remote get-url $targetRemote 2>$null | Out-String).Trim()
    $wantUrl = "https://github.com/" + $fork + ".git"
    if (-not $url) {
        if ($DryRun) { Write-Step "would add remote $targetRemote -> $wantUrl" }
        else {
            & git remote add $targetRemote $wantUrl
            if ($LASTEXITCODE -ne 0) { throw "could not add remote $targetRemote" }
            Write-Step "added remote $targetRemote -> $wantUrl"
        }
    }
    elseif ($url -notmatch [regex]::Escape($fork)) {
        throw "remote '$targetRemote' points at $url, expected $fork (fix config/github.yaml or the remote)"
    }
}
else {
    $origUrl = (& git remote get-url origin 2>$null | Out-String).Trim()
    if ($origUrl -notmatch [regex]::Escape($upstream)) {
        throw "origin points at $origUrl, expected $upstream - run this from the project's clone"
    }
}

# --- ahead-of-base check ---------------------------------------------------
$ErrorActionPreference = "Continue"
& git fetch origin $baseBranch --quiet 2>$null
$ErrorActionPreference = $prevEAP
$ahead = (& git rev-list --count ("origin/" + $baseBranch + ".." + $Branch) 2>$null | Out-String).Trim()
if (-not $ahead) { $ahead = "0" }
if ([int]$ahead -eq 0) { throw "$Branch has no commits ahead of origin/$baseBranch - nothing to ship" }
$commitLog = (& git log --oneline ("origin/" + $baseBranch + ".." + $Branch) | Out-String).Trim()
Write-Step "branch=$Branch ahead=$ahead remote=$targetRemote repo=$pushRepo"

# --- push ------------------------------------------------------------------
$pushSpec = $Branch + ":refs/heads/" + $Branch
if ($DryRun) {
    Write-Step "would run: git push $targetRemote $pushSpec"
}
else {
    $prevEAP = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    $pushOut = (& git push $targetRemote $pushSpec 2>&1 | Out-String)
    $pushExit = $LASTEXITCODE
    $ErrorActionPreference = $prevEAP
    if ($pushExit -ne 0) {
        throw ("git push failed (exit $pushExit):`n" + $pushOut.Trim())
    }
    Write-Step "pushed $Branch -> $pushRepo"
}

# --- pull request ----------------------------------------------------------
$prUrl = ""
$shouldPr = (-not $NoPR) -and ($prMode -eq "draft-auto" -or $Ready)

if ($shouldPr) {
    if (-not $Title) { throw "-Title is required when a PR is opened (or pass -NoPR)" }
    if (-not $Body) {
        $Body = @(
            "## Task",
            $(if ($Task) { $Task } else { "(see task card)" }),
            "",
            "## Branch",
            "``$Branch`` -> ``${upstream}:$baseBranch`` (from ``$pushRepo``)",
            "",
            "## Commits",
            "``````",
            $commitLog,
            "``````",
            "",
            "## Evidence",
            "- [ ] local tests: paste output / log path",
            "- [ ] CR: pending",
            "- [ ] QA: pending",
            "",
            "_Opened by [Git] (DevTeam node workforce-win11)._"
        ) -join "`n"
    }

    # Existing-PR lookup: `gh pr list --head owner:branch` returns nothing for
    # fork PRs, so filter by plain branch name and match the head repo owner here.
    $prevEAP = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    $listJson = (& $gh pr list --repo $upstream --head $Branch --state open --json url,headRefName,headRepositoryOwner 2>$null | Out-String).Trim()
    $ErrorActionPreference = $prevEAP
    $existing = ""
    if ($listJson) {
        $prs = $listJson | ConvertFrom-Json
        foreach ($p in @($prs)) {
            if ($p.headRefName -ne $Branch) { continue }
            if ($pushModel -eq "direct" -or $p.headRepositoryOwner.login -eq $login) { $existing = $p.url; break }
        }
    }

    if ($existing) {
        $prUrl = $existing
        Write-Step "PR already open: $prUrl"
    }
    elseif ($DryRun) {
        Write-Step "would run: gh pr create --repo $upstream --base $baseBranch --head $headRef --title `"$Title`""
        $prUrl = "(dry-run)"
    }
    else {
        $prArgs = @("pr", "create",
            "--repo", $upstream,
            "--base", $baseBranch,
            "--head", $headRef,
            "--title", $Title,
            "--body", $Body)
        if (-not $Ready) { $prArgs += "--draft" }
        if ($reviewers) { $prArgs += @("--reviewer", $reviewers) }

        $prevEAP = $ErrorActionPreference
        $ErrorActionPreference = "Continue"
        $createOut = (& $gh @prArgs 2>&1 | Out-String).Trim()
        $createExit = $LASTEXITCODE
        $ErrorActionPreference = $prevEAP

        if ($createExit -ne 0) {
            # Tolerate a lost race: reuse the PR gh refused to duplicate.
            $dup = [regex]::Match($createOut, "https://github\.com/\S+/pull/\d+")
            if (($createOut -match "already exists") -and $dup.Success) {
                $prUrl = $dup.Value
                Write-Step "PR already exists, reusing: $prUrl"
            }
            else {
                throw ("gh pr create failed (exit $createExit):`n" + $createOut)
            }
        }
        else {
            $prUrl = ($createOut -split "`n" | Where-Object { $_ -match "^https://" } | Select-Object -Last 1)
            if (-not $prUrl) { $prUrl = $createOut }
            Write-Step "PR opened: $prUrl"
        }
    }

    # verify from the remote, never from the command's own narration
    if ($prUrl -match "^https://" ) {
        $prevEAP = $ErrorActionPreference
        $ErrorActionPreference = "Continue"
        $jq = '.url + " draft=" + (.isDraft|tostring) + " state=" + .state'
        $verify = (& $gh pr view $prUrl --json url,isDraft,state --jq $jq 2>$null | Out-String).Trim()
        $ErrorActionPreference = $prevEAP
        if ($verify) { Write-Step "verified: $verify" }
        else { Write-Step "WARNING: could not verify PR state for $prUrl" }
    }
}

# --- artifact + dual-write -------------------------------------------------
$summary = if ($prUrl) { "$Branch pushed to $pushRepo; PR $prUrl" } else { "$Branch pushed to $pushRepo; no PR" }
$logDir = if ($Project) { Join-Path $RepoRoot ("projects\" + $Project + "\07-git") } else { Join-Path $RepoRoot "log" }
if ($DryRun) { Write-Step "dry-run: no artifact written" }
else {
    New-Item -ItemType Directory -Force -Path $logDir | Out-Null
    $logPath = Join-Path $logDir ("$stamp-branch-merge-tag.log")
    $ts = Get-Date -Format o
    Add-Content -LiteralPath $logPath -Value "$ts [Git] ship branch=$Branch sha=$headSha remote=$targetRemote repo=$pushRepo pr=$prUrl" -Encoding UTF8
    Add-Content -LiteralPath $logPath -Value "$ts [Git] commits ahead of origin/$baseBranch = $ahead" -Encoding UTF8
    Write-Step "artifact: $logPath"
}

if ($Project -and -not $NoDualWrite -and -not $DryRun) {
    $dw = Join-Path $RepoRoot "scripts\dual-write.ps1"
    $msg = "[Git] shipped $Branch - $summary"
    if ($msg.Length -gt 300) { $msg = $msg.Substring(0, 297) + "..." }
    & $dw -Project $Project -Role "11-git" -Message $msg -Quiet | Out-Null
    Write-Step "dual-write posted"
}

if ($DryRun) { Write-Step "DRY-RUN complete"; exit 0 }
if ($prUrl) { Write-Host "SHIPPED $prUrl" } else { Write-Host "SHIPPED $pushRepo/$Branch" }
exit 0
