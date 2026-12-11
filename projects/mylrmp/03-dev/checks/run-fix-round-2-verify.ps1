# Fix round 2 verification - TC-001..TC-004 (revert of unrequested KPI overrides + dead CSS rule).
# Read-only: greps, diffs and one node SFC compile. No build, no server, no install.
$ErrorActionPreference = 'Stop'
$repo = 'C:\Users\Admin\battlestar-devteam'
$delivery = 'C:\Users\Admin\Downloads\mylrmp2-irfan_dev\mylrmp2-irfan_dev'
$baseline = 'C:\Users\Admin\work\mylrmp2-irfan-baseline'
$layout = Join-Path $delivery 'resources\js\Layouts\IndustriLayout.vue'
$appCss = Join-Path $delivery 'resources\css\app.css'
$baseCss = Join-Path $baseline 'resources\css\app.css'

$out = New-Object System.Collections.Generic.List[string]
function Add-Line([string]$s) { $out.Add($s) }

Add-Line "Fix round 2 verification - $(Get-Date -Format o)"
Add-Line "Delivery: $delivery"
Add-Line "Baseline: $baseline"
Add-Line ""

Add-Line "== 1. grep: the five deleted selectors in IndustriLayout.vue (expect no match) =="
$deleted = @(
  '.industri-shell .kpi-row .kpi { background: #fff;',
  '.industri-shell .kpi.accent-blue, .industri-shell .kpi.accent-brand, .industri-shell .kpi.accent-red {',
  '.industri-shell .kpi-val.v-blue  { color: var(--el-pautan); }',
  '.industri-shell .kpi-val.v-brand { color: var(--el-biru-gelap); }',
  '.industri-shell .kpi.accent-brand .kpi-lbl::before { background: var(--el-biru-gelap); }'
)
foreach ($sel in $deleted) {
  $hits = & grep.exe -nF -- $sel $layout 2>&1
  $code = $LASTEXITCODE
  if ($code -eq 0) {
    Add-Line "grep -nF `"$sel`" -> MATCH:"
    $hits | ForEach-Object { Add-Line "    $_" }
  } else {
    Add-Line "grep -nF `"$sel`" -> no match (grep exit 1)"
  }
}
Add-Line ""

Add-Line "== 2. grep: the kept primary-card selector (expect 1 match) =="
$keptHits = & grep.exe -nF -- '.portal-shell.industri-shell .kpi-row .kpi.kpi-utama {' $layout 2>&1
$keptHits | ForEach-Object { Add-Line "    $_" }
Add-Line "grep exit: $LASTEXITCODE"
Add-Line ""

Add-Line "== 3. grep: rvp-tile-link-kaki in app.css (expect no match) =="
$deadHits = & grep.exe -nF -- 'rvp-tile-link-kaki' $appCss 2>&1
if ($LASTEXITCODE -eq 0) {
  Add-Line "grep -nF `"rvp-tile-link-kaki`" app.css -> MATCH:"
  $deadHits | ForEach-Object { Add-Line "    $_" }
} else {
  Add-Line "grep -nF `"rvp-tile-link-kaki`" app.css -> no match (grep exit 1)"
}
Add-Line ""

Add-Line "== 4. app.css diff vs baseline is a pure append (expect removed=0) =="
$removed = (& diff.exe -u $baseCss $appCss 2>&1 | & grep.exe -c '^-' 2>&1)
$removedReal = (& diff.exe -u $baseCss $appCss 2>&1 | & grep.exe -v '^---' | & grep.exe -c '^-' 2>&1)
Add-Line "diff -u <baseline app.css> <delivery app.css> | grep '^-' | grep -v '^---' | wc -l -> removed=$removedReal"
Add-Line "baseline bytes=$((Get-Item $baseCss).Length) delivery bytes=$((Get-Item $appCss).Length) delta=+$((Get-Item $appCss).Length - (Get-Item $baseCss).Length)"
Add-Line ""

Add-Line "== 5. diff -rq vs baseline (expect exactly the same 7 paths) =="
$treeDiff = & diff.exe -rq -x node_modules $baseline $delivery 2>&1
$paths = @()
foreach ($line in $treeDiff) {
  Add-Line "    $line"
  if ($line -match '^Files .* and (.*) differ$') { $paths += $Matches[1] }
}
Add-Line "differing file count: $($paths.Count)"
Add-Line ""

Add-Line "== 6. node SFC compile + static assertions (verify-fix-round-2.mjs) =="
$nodeOut = & node.exe (Join-Path $repo 'projects\mylrmp\03-dev\checks\verify-fix-round-2.mjs') $delivery $baseline 2>&1
$nodeOut | ForEach-Object { Add-Line "    $_" }
Add-Line "node exit: $LASTEXITCODE"
Add-Line ""

Add-Line "== 7. Edited block tail (IndustriLayout.vue) =="
$layoutLines = Get-Content $layout
for ($i = 719; $i -le 745 -and $i -le $layoutLines.Count; $i++) {
  Add-Line ("{0}: {1}" -f ($i + 1), $layoutLines[$i])
}
Add-Line ""

Add-Line "== 8. Edited block tail (app.css) =="
$cssLines = Get-Content $appCss
for ($i = 8470; $i -le 8492 -and $i -le $cssLines.Count; $i++) {
  Add-Line ("{0}: {1}" -f ($i + 1), $cssLines[$i])
}
Add-Line ""

$log = Join-Path $repo 'projects\mylrmp\03-dev\checks\verify-fix-round-2.txt'
$out | Set-Content -LiteralPath $log -Encoding UTF8
$out | ForEach-Object { Write-Output $_ }
