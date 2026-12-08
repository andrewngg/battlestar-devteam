# TC-003 · Officer view — dashboard + sidebar items revamp

- slug: mylrmp
- id: TC-003
- view: 3 (officer / pegawai)
- url: /pegawai
- owner: [Spec] (drafts spec) -> [Design] -> [Dev]
- due: spec 2026-12-09 · delivery 2026-12-11
- parent: TC-000

## Scope
Visual/UX revamp of the officer-portal dashboard and its sidebar items ONLY.
- Layout: x-layouts.officer -> resources/views/components/layouts/officer.blade.php
- Dashboard: resources/views/officer/dashboard.blade.php
- Controller (read-only reference, no logic change): App\Http\Controllers\Officer\DashboardController

Improvements: layout, visual hierarchy, sidebar navigation (order/grouping/labels,
sidebar items), KPI card design, mobile behaviour.

## Acceptance criteria
- AC1: Officer sidebar items are reorganised into clear groups; labels/links
  unchanged in meaning; active state visible on /pegawai routes.
- AC2: Dashboard KPI cards consistent in size/alignment with a defined hierarchy;
  no content removed.
- AC3: On <lg viewports the sidebar is off-canvas with a working toggle; no
  horizontal scroll; dashboard is responsive.
- AC4: No backend logic, routes, auth, or data-model changes.
- AC5: All three dual-writes and CR + QA sign-off recorded.

## Out of scope
Internal content pages, backend logic, auth, i18n, Inertia/Vue rewrites (D1).

## Notes / gate
- R3: Officer layout is large (~614 lines); keep KPI/nav changes additive and, where
  feasible, reversible. Gated on D1 live-path confirmation ([Spec] verifies whether
  /pegawai is served by the Blade layout or the Inertia/Vue page).
