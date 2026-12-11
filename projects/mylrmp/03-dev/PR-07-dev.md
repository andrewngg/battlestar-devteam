# PR - TC-001..TC-005 - MyLRMP dashboard & sidebar revamp

- Title: `feat(ui): company and officer dashboard revamp (TC-001..TC-003)`
- Author: [Dev] - 2026-12-08
- PR: https://github.com/developer-unijaya/mylrmp2/pull/796 (draft)
- Base: `irfan_dev` <- head `TC-001-003/gui-revamp`
- Delivery tree: `C:/Users/Admin/work/mylrmp2`
- Head at hand-off: `4fd2bec8` + the widened Q3 amendment (3 files, not
  committed; [Git] commits it). PR `headRefOid` is still `4fd2bec8` until that
  push.
- Status: **Q3 amendment 3.1/3.2 in full + B1/N1/N3 closed - ready for CR r4
  and QA gate C5**; PR stays draft until CR approves and QA signs off.

## Summary

Revamps the dashboard and sidebar for the three in-scope portal views on the
live Inertia/Vue path:

1. **Company `/industri`** - primary "Dalam Proses" KPI emphasis (3px indigo
   edge, `PERLU TINDAKAN` chip, action footer link), reorder-only sidebar
   regrouping, external-link arrow, 480px KPI/touch rules.
2. **Agent `/industri/pilih-syarikat`** - current-company triple signal (3px
   left accent + "Sedang digunakan" badge + primary wording), spinner + busy
   wording, defensive empty state, 480px stacked rows.
3. **Officer `/pegawai`** - spacing-only sidebar density under `.rvp-nav`,
   uniform `.rvp-tile` KPI grid with primary > secondary hierarchy, e-Lesen
   jump tile with one control per destination, 480px touch/grid guard.

No route, controller, auth, middleware or database change. No Blade file is
in the change set (TC-004 B1).

## TC-004 fix round (ruling `00-brief/ruling-pr7-scope-b1-b3.md`)

- **B1 - Blade removed from scope.** The 5 Blade files restored to
  `origin/irfan_dev`; `resources/views/industri/pilih-syarikat.blade.php`
  deleted. `git diff --name-status origin/irfan_dev` lists 7 paths, 0 under
  `resources/views/`.
- **B2 - `.rvp-*` banner scoped.** Deleted `.module-grid`; moved the 44px
  rule under `.rvp-topbar`; enumeration is `.topbar-menu, .topbar-cari,
  .notif-btn, .hdr-oku, .hdr-peta, .hdr-soalan, .status-talian` (`.prof-btn`
  dropped).
- **B3 - evidence only.** `03-dev/checks/patch-apply.txt` is now a two-state
  record: pristine baseline -> exit 0; post-image tree -> forward `--check`
  exit 1, reverse `--check` exit 0. `changeset.md` states the relationship.
- **M3** - `OfficerLayout.vue:203`: `<header class="topbar rvp-topbar">`.
- **M5** - `.rvp-tile .tile-stat.muted { display: none }` reverted; baseline
  `app.css:1344` `opacity: .35` kept.
- **M1** - `IndustriLayout.vue:243` keeps `rel ? item.label`; the new-tab hint
  moved to the `sr-only` span at `:246`.
- **M2** - `Officer/Dashboard.vue`: 1 child -> that child is the `rvp-buka`
  control; 2+ -> child buttons only, `Buka` footer removed; 0 -> no control.
- **N1/N2** - `PilihSyarikat.vue`: transparent 3px left border on all rows
  (accent only on the current row); `prefers-reduced-motion` sets
  `animation: none`.
- **D1** - resolved by the ruling: live Inertia/Vue path only, Blade files are
  the read-only content contract. No deviation remains.

## Q3 tap-target amendment - closes QA [D1] (2026-12-08)

Binding source: `02-design/TC-001-003-amendment-q3.md`. Exactly two edits,
both inside an existing `@media (max-width: 480px)` block:

- `resources/js/Layouts/IndustriLayout.vue:739` - topbar `:is()` extended with
  `.hdr-soalan`, `.topbar-right > .btn-primary`, `.topbar-right > .btn-ghost`;
  44 px `min-width`/`min-height` pinned with `!important`.
- `resources/css/app.css:8493` - `.rvp-topbar` 44 px rule extended with
  `.topbar-logo`, `.prof-akaun`, `.topbar-right > .btn-primary`,
  `.topbar-right > .btn-ghost`; 44 px pinned with `!important`.

`!important` is required because the baseline bar rules are (0,4,0) and the
revamp rules are (0,3,0)/(0,2,0); without the pin the 44 px text is inert
(amendment §3.3). Nothing else changed: no sidebar rule, no `rvp-sidebar`
class, no route/controller/backend, no server. QA [D1] option (a) is now
satisfied; the rendered 480 px gate (C5) is still QA's to run.

## Files changed

See `03-dev/changeset.md` for the authoritative list and hashes. Exactly 7:

- `config/mylrmp-modules.php` (`industri_nav` reorder only)
- `resources/css/app.css`
- `resources/js/Layouts/IndustriLayout.vue`
- `resources/js/Layouts/OfficerLayout.vue`
- `resources/js/Pages/Industri/Dashboard.vue`
- `resources/js/Pages/Industri/PilihSyarikat.vue`
- `resources/js/Pages/Officer/Dashboard.vue`

## Testing / verification (this node)

- `node projects/mylrmp/03-dev/checks/static-check.mjs` -> **ALL CHECKS
  PASSED** (record: `03-dev/checks/static-checks.txt`):
  - 7 files present, Vue SFC structure, CSS brace balance, PHP bracket balance;
  - AC2: `.module-grid` absent, `.prof-btn` absent, `.rvp-topbar` rule covers
    the 7 controls;
  - AC3: no `.tile-stat.muted { display: none }`, baseline `opacity: .35`
    kept;
  - AC4/AC5/AC6: M1, M2, N1, N2 greps pass;
  - no `resources/views/`, `app/Http`, `routes/` or `database/` path;
  - every touched file ends with a newline;
  - SHA-256 list printed for the Git hand-off.
- `git diff --name-status origin/irfan_dev` -> exactly the 7 live-path files.
- Patch apply, two-state (`03-dev/checks/patch-apply.txt`): baseline exit 0;
  post-image forward exit 1, reverse exit 0.
- **Not run here:** `php -l`, `php artisan view:cache`, `php artisan test`,
  `vue-tsc`/`npm run build`. This node has no PHP binary, no `vendor/` and no
  `node_modules/`. These are QA/CI gates, recorded as pending, not passed.
- No server was started.

## Risk / rollback

- **R3 additive CSS:** TC-003 rules live in one `.rvp-*` banner at the end of
  `app.css`. Revert = delete the block and the `rvp-*` classes; no
  `.portal-shell` rule was edited.
- **Sidebar nav:** `industri_nav` is reorder-only; no label, route, `can`,
  `external` or badge attribute changed.
- **Blade:** untouched; the pre-TC-004 Blade edits were restored and the orphan
  view deleted, so the read-only content contract is byte-identical to
  `origin/irfan_dev`.
- `sidebarPortal.ts` is untouched (960px drawer contract preserved).

## Reviewer checklist

- [ ] AC1: `git diff --name-status origin/irfan_dev...HEAD` = 7 paths, none
      under `resources/views/`.
- [ ] AC2: `.rvp-*` banner has no `.module-grid`; topbar rule on
      `.rvp-topbar` covers the 7 controls; no `.prof-btn`.
- [ ] AC3: no `.tile-stat.muted { display: none }`; baseline `opacity: .35`
      unchanged.
- [ ] AC4: rail-mode `:title` resolves to `item.label`; hint in `sr-only`.
- [ ] AC5: one control per e-Lesen destination in all three child-count cases.
- [ ] AC6: N1 transparent border on all rows; N2 `animation: none`.
- [ ] AC7: apply evidence two-state; `changeset.md` / stats / this PR updated.
- [ ] AC8: static checks pass; trailing newlines; no backend file.
- [ ] QA/CI still to run: `php -l`, `php artisan test`, `npm run build`.

## Patch / PR link

Patch: `03-dev/mylrmp-tc001-003.patch` and `03-dev/mylrmp-tc001-003-vue.patch`
are byte-identical (md5 `a4d426a6c97d2656416e98449995f2d3`) and byte-identical to
`git diff origin/irfan_dev`, baseline `origin/irfan_dev` -> post-image, 7 files,
188 insertions / 36 deletions.
Stat: `03-dev/mylrmp-tc001-003.stat.txt` (== `-vue.stat.txt`).
PR: https://github.com/developer-unijaya/mylrmp2/pull/796.
[Git] commits and pushes the working tree; this role does not touch remotes.

## TC-005 - Q3 amendment widened (ruling D3, 2026-12-08)

- Source: `00-brief/ruling-pr7-r3-m1-amendment-scope.md` (binding) and
  `00-brief/TC-005-q3-amendment-closeout.md`.
- Tree: `C:/Users/Admin/work/mylrmp2`, branch `TC-001-003/gui-revamp`, on top of
  `4fd2bec8`; 3 files modified, no commit, no server.
- Previous round implemented the two topbar rules only. This round implements
  amendment §3.1/§3.2 in full plus CR B1/N1/N3.

| id | File:line | Change |
|---|---|---|
| §3.1 | `IndustriLayout.vue:738-744` | Sidebar floor: `.brand-anchor`, `.nav-a`, `.nav-parent`, `.nav-child`, `.sidebar-togol`; `min-width`/`min-height: 44px !important`. Kept the 48 px `sidebar-top`/`sidebar-togol` line. |
| §3.1/N1 | `IndustriLayout.vue:746-753` | Full 11-control topbar set incl. `.topbar-cari`, `.hdr-cari`, `.status-talian`; both `min-*` `!important`. |
| §5 | `IndustriLayout.vue:755` | `.industri-shell .topbar-cari { margin-right: 0; }`, no `!important`. |
| §3.2 | `OfficerLayout.vue:152` | `rvp-sidebar` added to the outer `<nav class="sidebar">`; `rvp-nav` kept on `.sidebar-body`. |
| §3.2 | `app.css:8490-8496` | New `.rvp-sidebar :is(...)` block for the 5 sidebar selectors, both `min-*: 44px !important`. |
| B1 | `app.css:8500` | `.hdr-cari` added to `.rvp-topbar :is()`; 12-entry list. |
| §5 | `app.css:8502` | `.rvp-topbar .topbar-cari { margin-right: 0; }`. |
| N3 | `03-dev/checks/static-check.mjs` | Full-enumeration assertions plus `--rev <sha>` mode; negative control on `4fd2bec8` fails 25 checks, incl. `.hdr-cari`, `.status-talian`, the sidebar set and `rvp-sidebar`. |
| N2 | `03-dev/changeset.md` | Specificity corrected: baseline (0,5,0), industri (0,4,0), `.rvp-topbar` (0,3,0). |

### Verification

| Command | Result |
|---|---|
| `node 03-dev/checks/static-check.mjs` | `ALL CHECKS PASSED`; log `03-dev/checks/static-checks.txt`. |
| `node 03-dev/checks/static-check.mjs --rev 4fd2bec8` | exit 1, `25 CHECK(S) FAILED`; log `03-dev/checks/static-checks-negative-control.txt`. |
| `git diff --stat` | 3 files, 32 insertions / 7 deletions on top of `4fd2bec8`. |
| `git diff --name-status origin/irfan_dev` | exactly 7 paths, none under `resources/views/`. |
| `git apply --check` / `--reverse` | forward on baseline exit 0; forward on tree exit 1; reverse on tree exit 0 (`checks/patch-apply.txt`). |

**QA gate C5 still to run** on both portals at **390 px and 480 px**: amendment
§6 JS (sidebar selectors included) plus `scrollWidth <= innerWidth`. Not run
here - no server/browser on `workforce-win11`. `php -l`, `php artisan test` and
`npm run build` are also QA/CI gates (no PHP binary, no `vendor/`,
`node_modules/`).

[Dev] TC-005 widened round applied (3 files, N3 negative control recorded) - ready for CR r4 / QA C5.
