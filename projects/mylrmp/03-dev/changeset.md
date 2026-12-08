# Change set - TC-001..TC-005 + Q3 amendment 3.1/3.2 (for [Git])

Generated: 2026-12-08 - delivery tree `C:/Users/Admin/work/mylrmp2`,
branch `TC-001-003/gui-revamp`, HEAD `4fd2bec8` plus the **uncommitted**
Q3 amendment widening (3 files, not yet committed). Base: `origin/irfan_dev`
(`64c153fa`). [Dev] made **no commit** (task card: "No commit").
Verification: `03-dev/checks/static-check.mjs` -> ALL CHECKS PASSED
(record: `03-dev/checks/static-checks.txt`). Negative control: the same check
run with `--rev 4fd2bec8` fails on 25 Q3 assertions
(`03-dev/checks/static-checks-negative-control.txt`). No server was started.
No `app/Http`, `routes/`, `database/`, auth or middleware file is in this change
set, and no `resources/views/**` file is either (TC-004 B1).

## Q3 amendment in full (closes QA D1 - AC6 at 480 px, TC-001 + TC-003)

Source: `02-design/TC-001-003-amendment-q3.md` (binding) and the Leader ruling
`00-brief/ruling-pr7-r3-m1-amendment-scope.md` (D3, round widened to §3.1/§3.2
plus B1/N1/N3). The earlier round implemented only the two topbar rules; this
round adds the sidebar floor, the `.rvp-sidebar` hook and the 390 px space
budget, and extends the static check to the full enumeration.

| # | File:line | Change |
|---|---|---|
| 1 | `resources/js/Layouts/IndustriLayout.vue:738-744` | New sidebar rule in the existing `@media (max-width: 480px)` block: `.industri-shell .sidebar :is(.brand-anchor, .nav-a, .nav-parent, .nav-child, .sidebar-togol)` with `min-width: 44px !important` and `min-height: 44px !important` (amendment §3.1). The `sidebar-top` / `sidebar-kaki .sidebar-togol` `min-height: 48px` line is kept unchanged. |
| 2 | `resources/js/Layouts/IndustriLayout.vue:746-753` | Topbar `:is()` replaced with the full 11-control §3.1 set: `.topbar-menu`, `.topbar-cari`, `.hdr-cari`, `.hdr-oku`, `.hdr-peta`, `.hdr-soalan`, `.status-talian`, `.notif-btn`, `.topbar-right > .btn-primary`, `.topbar-right > .btn-ghost`, `.prof-akaun`; both `min-*` pinned with `!important`. `.topbar-cari` and `.status-talian` are the N1 additions. |
| 3 | `resources/js/Layouts/IndustriLayout.vue:755` | `.industri-shell .topbar-cari { margin-right: 0; }` inside the same ≤480 block (amendment §5 space budget), no `!important`. KPI lines `:735-736` unchanged. |
| 4 | `resources/js/Layouts/OfficerLayout.vue:152` | Added `rvp-sidebar` to the existing outer `<nav class="sidebar">` (one additive class; card cites `:151`, the actual `<nav>` line is 152). `id`, `aria-label`, `:inert` and every handler untouched; `rvp-nav` stays on `.sidebar-body` (`:157`). |
| 5 | `resources/css/app.css:8490-8496` | New `.rvp-sidebar :is(.brand-anchor, .nav-a, .nav-parent, .nav-child, .sidebar-togol)` block inside the `.rvp-*` banner ≤480 block, `min-width`/`min-height: 44px !important` (amendment §3.2). |
| 6 | `resources/css/app.css:8500` | **B1:** `.hdr-cari` added to the `.rvp-topbar :is()` list (next to `.topbar-cari`); the list now holds all 12 officer entries, both `min-*` `!important`. |
| 7 | `resources/css/app.css:8502` | `.rvp-topbar .topbar-cari { margin-right: 0; }` inside the same ≤480 block (§5). |
| 8 | `03-dev/checks/static-check.mjs` | **N3:** asserts the full amendment enumeration in both portals (sidebar + topbar selector by selector, both `min-*` `!important`, `rvp-sidebar` on the officer `<nav>`, `rvp-nav` byte-identical, both `margin-right: 0` lines). `--rev <sha>` reads files from a git revision; against `4fd2bec8` it fails 25 assertions, including `.hdr-cari`, `.status-talian`, the sidebar set and `rvp-sidebar`. |
| 9 | `03-dev/changeset.md` §3.3 (this file) | **N2:** specificity corrected to baseline **(0,5,0)**, industri delivered rule **(0,4,0)**, `.rvp-topbar` delivered rule **(0,3,0)**. The `!important` conclusion is unchanged. |

### Cascade note (N2 - corrected specificity)

The legacy phone rules are pinned with a **higher specificity than the current
revamp selectors**:

- `app.css:7814` `.portal-shell:is(.pegawai-shell, .industri-shell) .topbar :is(...)`
  sets `height/min-height: 40px` -> specificity **(0,5,0)**.
- `app.css:7831/7833` set `width/min-width: 36px` at ≤480 with the same **(0,5,0)**.
- The industri rule `.industri-shell .topbar :is(...)` is **(0,4,0)** (three
  classes + the `:is()` argument; corrected from the earlier (0,4,0)/(0,3,0)
  wording).
- The officer rule `.rvp-topbar :is(...)` is **(0,3,0)**.

Both revamp rules **lose** the cascade regardless of source order, so the 44 px
text was inert without the pin. Only `min-width`/`min-height` are forced with
`!important`; no colour, type, padding, display or layout property is forced.
The baseline 480 px block (`app.css:7828-7834`) is untouched.

## Files (7 paths, new SHA-256 prefixes)

| # | File | Lines (`wc -l`) | SHA-256 prefix | Kind / intent |
|---|---|---|---|---|
| 1 | `config/mylrmp-modules.php` | 583 | `d2bdf0cfc7fbeed2` | TC-001 `industri_nav` reorder only |
| 2 | `resources/css/app.css` | 8505 | `567a07dcdf245a85` | TC-003 `.rvp-*` banner + TC-004 B2/M5 + Q3 amendment 3.2/B1 |
| 3 | `resources/js/Layouts/IndustriLayout.vue` | 757 | `43a65e8e7c482fde` | TC-001 scoped KPI CSS + TC-004 M1 + Q3 amendment 3.1 |
| 4 | `resources/js/Layouts/OfficerLayout.vue` | 266 | `e7ca0ae16744671a` | TC-003 `rvp-nav` / TC-004 `rvp-topbar` / Q3 `rvp-sidebar` |
| 5 | `resources/js/Pages/Industri/Dashboard.vue` | 253 | `77f8d6b004c13487` | TC-001 primary KPI, chip, footer link |
| 6 | `resources/js/Pages/Industri/PilihSyarikat.vue` | 79 | `62ad6ee2158acefc` | TC-002 picker + TC-004 N1/N2 |
| 7 | `resources/js/Pages/Officer/Dashboard.vue` | 270 | `fdfb24a54f0c5c1d` | TC-003 tiles + TC-004 M2 |

The 7 paths are the whole live Inertia/Vue delivery. `git diff --name-status
origin/irfan_dev` lists exactly these 7 and nothing under `resources/views/`.
Only files 2, 3 and 4 changed in this round; their hashes moved, the other four
are unchanged. After [Git] commits the working tree, `git diff --name-status
origin/irfan_dev...HEAD` will list the same 7.

## TC-004 fix round (B1/B2/B3, M1/M2/M3/M5, N1/N2) - already in HEAD `4fd2bec8`

- **B1** - the 5 Blade files restored to `origin/irfan_dev`; the new
  `resources/views/industri/pilih-syarikat.blade.php` deleted. No Blade edit
  remains in the change set.
- **B2/M5** - `app.css` `.rvp-*` banner: deleted `.module-grid`; moved the
  44 px rule under `.rvp-topbar`; dropped `.prof-btn`; reverted
  `.rvp-tile .tile-stat.muted { display: none }` so the baseline
  `app.css:1344` `opacity: 0.35` behaviour stays.
- **M3** - `OfficerLayout.vue` header is `<header class="topbar rvp-topbar">`.
- **M1** - `IndustriLayout.vue` rail keeps `rel ? item.label`; the new-tab
  hint lives in the `sr-only` span.
- **M2** - `Officer/Dashboard.vue`: 1 child -> that child rendered as
  `rvp-buka`; 2+ -> child buttons only, no `Buka` footer; 0 -> no control.
- **N1/N2** - `PilihSyarikat.vue`: `border-left: 3px solid transparent` on all
  rows with the accent colour only on the current row;
  `prefers-reduced-motion` sets `animation: none`.

## Patch / tree relationship (B3, D2)

Both `mylrmp-tc001-003.patch` and `mylrmp-tc001-003-vue.patch` are
**byte-identical** (md5 `a4d426a6c97d2656416e98449995f2d3`, 7 files,
188 insertions, 36 deletions) and are byte-identical to
`git diff origin/irfan_dev` for the same 7 paths. They represent the pristine
baseline (`origin/irfan_dev`, `64c153fa`) -> the delivered post-image tree.
The delivery tree **is** that post-image, so `git apply --check` fails on it by
design and `git apply --check --reverse` succeeds; the patch is provenance, not
an instruction to re-apply. Two-state record: `03-dev/checks/patch-apply.txt`
(forward on baseline exit 0; forward on tree exit 1; reverse on tree exit 0).

## Git instructions for [Git]

1. Work in `C:/Users/Admin/work/mylrmp2`, branch `TC-001-003/gui-revamp`
   (HEAD `4fd2bec8`). Do not amend, rebase or force-push.
2. Commit the delivered working tree as-is: 3 modified files
   (`resources/css/app.css`, `resources/js/Layouts/IndustriLayout.vue`,
   `resources/js/Layouts/OfficerLayout.vue`) on top of `4fd2bec8`.
   `git diff --name-status origin/irfan_dev` must stay the 7 paths above.
3. Commit message (English), e.g.:

   `fix(ui): Q3 amendment 3.1/3.2 in full - sidebar floor, rvp-sidebar, B1/N1/N3`

   Body: add the 44x44 sidebar floor and `.rvp-sidebar` hook, complete both
   topbar enumerations, close B1 with `.hdr-cari`, add the 390 px space budget
   rules, and widen `static-check.mjs` to the full amendment with a recorded
   negative control; reference `projects/mylrmp/03-dev/changeset.md` and
   `02-design/TC-001-003-amendment-q3.md`.
4. Push the branch and update draft PR
   `https://github.com/developer-unijaya/mylrmp2/pull/796` (base
   `irfan_dev`). PR stays draft until CR approves and QA signs off; no merge.

## Reproduce the checks

```powershell
node C:\Users\Admin\battlestar-devteam\projects\mylrmp\03-dev\checks\static-check.mjs
node C:\Users\Admin\battlestar-devteam\projects\mylrmp\03-dev\checks\static-check.mjs --rev 4fd2bec8
```

Full outputs are saved at `03-dev/checks/static-checks.txt` (green on the new
tree) and `03-dev/checks/static-checks-negative-control.txt` (25 failures on
`4fd2bec8`; exit 1). A check that cannot fail is not evidence; this one fails on
the pre-round tree exactly where the amendment was missing.

## Environment limits recorded

- No `php` binary on `workforce-win11` -> `php -l` / `php artisan test` not run.
- No `vendor/` and no `node_modules/` in the target -> framework/type checks not
  run. QA/CI must run them.
- No server, no browser: the rendered 390/480 px gate (amendment §6, C5) remains
  a QA gate on both portals.
