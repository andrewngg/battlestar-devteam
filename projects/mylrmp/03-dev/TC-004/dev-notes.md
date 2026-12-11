# TC-004 - PR #796 fix round (Dev notes)

- Date: 2026-12-08
- Owner: [Dev]
- Tree: `C:/Users/Admin/work/mylrmp2`
- Branch: `TC-001-003/gui-revamp`
- HEAD: `d553b56` + the TC-004 fix (staged, uncommitted; [Git] commits)
- Ruling: `00-brief/ruling-pr7-scope-b1-b3.md` (binding)

## Done

| Item | Change |
|---|---|
| B1 | 5 Blade files restored to `origin/irfan_dev`; `resources/views/industri/pilih-syarikat.blade.php` deleted |
| B2 | `.module-grid` removed from the `.rvp-*` banner; 44px rule moved under `.rvp-topbar`; enumeration fixed, `.prof-btn` dropped |
| B3 | `checks/patch-apply.txt` regenerated two-state; patch regenerated to 7 files vs `origin/irfan_dev` |
| M3 | `OfficerLayout.vue:203` -> `<header class="topbar rvp-topbar">` |
| M5 | `.rvp-tile .tile-stat.muted { display: none }` reverted; baseline `opacity: .35` kept |
| M1 | `IndustriLayout.vue:243` keeps `rel ? item.label`; hint in `sr-only` span `:246` |
| M2 | `Officer/Dashboard.vue`: 1 child -> `rvp-buka`; 2+ -> child buttons only; 0 -> no control |
| N1 | `PilihSyarikat.vue`: transparent 3px left border on all rows, accent only on current |
| N2 | `PilihSyarikat.vue`: `prefers-reduced-motion` -> `animation: none` |

## Evidence

- `03-dev/changeset.md` - 7 files, hashes, patch/tree relationship.
- `03-dev/mylrmp-tc001-003.patch` + `.stat.txt` - baseline -> post-image, 7 files.
- `03-dev/PR-07-dev.md` - PR #796, tree/branch/HEAD, fix-round section.
- `03-dev/checks/static-checks.txt` - `static-check.mjs` -> ALL CHECKS PASSED.
- `03-dev/checks/patch-apply.txt` - baseline exit 0; post-image forward exit 1,
  reverse exit 0.

## Not run here (QA/CI gates)

`php -l`, `php artisan view:cache`, `php artisan test`, `vue-tsc`,
`npm run build`: no PHP binary, no `vendor/`, no `node_modules/` on
`workforce-win11`. Recorded as pending, not passed. No server was started.

## Hand-off

Not committed by design: the working tree is left for [Git]. PR #796 stays
draft until CR approves and QA signs off.
