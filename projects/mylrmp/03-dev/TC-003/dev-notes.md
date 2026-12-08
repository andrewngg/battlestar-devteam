# TC-003 · Dev notes — /pegawai dashboard + officer sidebar

- Status: implemented · 2026-12-08 · no server started
- Live path: `resources/js/Layouts/OfficerLayout.vue`,
  `resources/js/Pages/Officer/Dashboard.vue`, `resources/css/app.css`
- Blade contract: `resources/views/officer/dashboard.blade.php`,
  `resources/views/components/layouts/officer.blade.php`

## Implemented (live Vue path)

### `resources/js/Layouts/OfficerLayout.vue`

- Added `rvp-nav` to the existing `.sidebar-body`; no item, label, URL, child
  group or K-1342 split changed.
- `officerNav` contract untouched (`HandleInertiaRequests::officerNav` not
  edited).

### `resources/js/Pages/Officer/Dashboard.vue`

- Added `rvp-tile` to each module KPI tile and `rvp-tile-link` to the e-Lesen
  LRMP tile.
- e-Lesen tile gets a right-aligned "Buka" link with an arrow, so it reads as a
  jump link, not a KPI measurement (design Q7/S5).
- No panel or section removed; PetiTugasan, mulakan, PetaOperasiLangsung,
  PapanKetua, Studio Dokumen, PapanKemajuan and Ciri/Soalan remain.

### `resources/css/app.css`

- One new banner block appended at the end: `.rvp-*` only (Q8).
- Sidebar density is spacing/font-only (`rvp-nav`), no content removal.
- KPI tiles: uniform 16px padding, primary 28px > secondary 16px, muted/dash
  hidden, e-Lesen link-tile footer, 480px 44px controls and a 1-col guard.
- Existing `.portal-shell` rules are byte-identical; revert = delete the block
  and the `rvp-*` classes.

## Blade contract

- `resources/views/components/layouts/officer.blade.php`: added a config-driven
  navy sidebar with "Menu Utama", "Kerja saya" (modules + submodules this
  officer can open), "Semakan prototaip" when the round is on, and the
  off-canvas drawer/Hamburger at ≤959px. `rvp-nav` density is included.
- `resources/views/officer/dashboard.blade.php`: Tugasan Saya header, Peti
  Tugasan table (or the `$myTasks` fallback), Kerja saya module grid with
  `rvp-tile` + `rvp-tile-link` e-Lesen tile, and "Untuk rujukan" list from
  `$officerNav` when provided.
- The Blade officer layout had no sidebar at all before; this is a larger
  structural addition than the Vue change, documented in `03-dev/README.md`.

## Deviations / risks

- D1 unresolved: both paths changed (see `03-dev/README.md`). AC7's file list
  cannot be satisfied literally when both the task's Blade files and the spec's
  Vue files change.
- The Blade officer dashboard reads optional `$peti`, `$moduleStats`,
  `$officerNav` shapes from the controller; it is a content contract, not the
  route-rendered page.
- `php -l`/`php artisan test` unavailable (no PHP, no vendor). Static checks
  passed; QA must run the PHP suite.

## Verification performed

- `node 03-dev/checks/static-check.mjs` → ALL CHECKS PASSED.
- Directive/tag balance, Vue SFC structure, CSS braces, config brackets, route
  names, no backend-file change.
- No server started.
