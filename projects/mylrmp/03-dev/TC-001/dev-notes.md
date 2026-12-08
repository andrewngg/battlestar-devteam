# TC-001 · Dev notes — /industri dashboard + company sidebar

- Status: implemented · 2026-12-08 · no server started
- Live path: Inertia/Vue per `TC-001-spec.md §2`
- Blade contract: also updated because the task card names it

## Implemented (live Vue path)

### `resources/js/Pages/Industri/Dashboard.vue`

- `kpi-utama` class on the second KPI (Dalam Proses), per design Q1.
- `PERLU TINDAKAN` chip with a 12px clock icon inside the label row, only when
  `tindakan.length > 0`.
- The existing footer becomes a link to `/industri/permohonan` when actions
  exist (`kpi-pautan`, arrow icon); remains static muted text otherwise.
- Values remain 42px in one grid track; only the CSS border/chip/footer change.

### `resources/js/Layouts/IndustriLayout.vue`

- Scoped TC-001 block appended inside the layout's existing `<style>`:
  white cards + `--el-garis` hairline + indigo numerals, `kpi-utama` 3px
  `--el-biru` top border, chip/link styles, external up-right arrow.
- 480px: KPI padding/value fit (32px for all four), 44px sidebar/topbar targets.
- External sidebar items get a 12px up-right arrow and `title="Buka tab baharu"`
  (paired icon + title, not colour-only).
- `sidebarPortal.ts` not touched; the 960px drawer contract is byte-identical.

### `config/mylrmp-modules.php` (`industri_nav` only)

Reorder-only, no label/route/`can`/`external`/badge changes:

- Permohonan Saya: RACUN → e-Premis → e-HTP → e-PCO → e-Iklan → e-Exam →
  e-Lesen LRMP → i-Services → e-Import → BAJA.
- Akaun: Profil → Ejen → Bayaran → Temujanji → Pratonton SRS (external) →
  Aplikasi Mudah Alih (external).
- Rekod and Semakan prototaip unchanged.

## Blade content contract

- `resources/views/components/layouts/industri.blade.php` (the file that
  `x-layouts.industri` actually resolves to): config-order sidebar groups,
  off-canvas drawer below 960px, 44px phone targets, KPI/chip/link CSS.
- `resources/views/industri/dashboard.blade.php`: same page order as the live
  page (heading → onboarding → waiting actions → KPI → recent table); KPI 2 is
  `accent-blue kpi-utama`; values fall back through the controller prop names
  (`$dalamProses`, `$tindakan`, `$langkah`) so the contract is renderable.
- `resources/views/layouts/industri.blade.php` (orphan): refreshed as a parity
  Tailwind shell with the same groups and mobile drawer. It is not referenced
  by any route; see `03-dev/README.md`.

## Deviations / risks

1. **D1**: task says Blade, spec/design say live Vue. Both were changed; see
   `03-dev/README.md` for the consequence on AC7 file-list checks.
2. The orphan `layouts/industri.blade.php` does not receive the controller's
   data today; the refreshed shell is a parity artifact only.
3. `php -l`/`php artisan test` unavailable on this node (no PHP, no vendor).
   Static checks passed; QA must run the suite.

## Verification performed

- `node 03-dev/checks/static-check.mjs` → ALL CHECKS PASSED.
- Directive/tag balance, route-name sanity, CSS brace balance, config bracket
  balance, no `app/Http`, `routes/`, `database/` change.
- No server started.
