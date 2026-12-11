# TC-002 · Dev notes — /industri/pilih-syarikat listing + sidebar

- Status: implemented · 2026-12-08 · no server started
- Live path: `resources/js/Pages/Industri/PilihSyarikat.vue`
- Blade parity: new `resources/views/industri/pilih-syarikat.blade.php`

## Implemented (live Vue path)

### `resources/js/Pages/Industri/PilihSyarikat.vue`

- Current company row gets `pl-baris-emas` (3px indigo left accent), keeping the
  existing `st st-ok` "Sedang digunakan" badge and `btn-primary` wording — the
  designed triple-paired signal.
- Busy button now renders a 12px spinner beside "Sedang bertukar…"; all buttons
  remain disabled while `memilih` is set; `aria-busy` retained.
- Empty/defensive state: `.empty` block with "Tiada syarikat dalam senarai" and
  a "Mohon mewakili syarikat" CTA to `/industri/mewakili`; the existing footer
  link is kept.
- Scoped style block adds the 3px accent, spinner motion, and the 480px stacked
  row with full-width ≥44px controls.
- No new sidebar item (design Q5 / AC4): the picker is still reached from the
  account menu, so 0 nav items are active on this route.

### Shared sidebar

TC-001's `IndustriLayout.vue` changes apply here unchanged: same groups, labels,
active-state logic and mobile drawer.

## Blade parity

New `resources/views/industri/pilih-syarikat.blade.php` mirrors the design with
`x-layouts.industri`: one form/button per company, current-row accent + badge,
SSM/role meta line, empty state and mewakili footer. It posts to the existing
`industri.syarikat.pilih.store` route with `@csrf`; the controller and
`EjenSyarikat` are untouched.

Important: no route renders this Blade view today. `routes/web.php` still sends
`/industri/pilih-syarikat` to `PilihSyarikatController@show`, which returns
`Inertia::render('Industri/PilihSyarikat')`. The Blade file exists only to
honour the task's named files; the live implementation is Vue.

## Deviations / risks

- D1 unresolved: both paths changed (see `03-dev/README.md`).
- `php -l`/`php artisan test` unavailable (no PHP, no vendor). Static checks
  passed; QA must run the PHP suite.

## Verification performed

- `node 03-dev/checks/static-check.mjs` → ALL CHECKS PASSED.
- Blade directive/tag balance, Vue SFC structure, route names checked.
- No server started.
