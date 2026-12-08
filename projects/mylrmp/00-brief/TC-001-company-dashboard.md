# TC-001 · Company view — dashboard + sidebar revamp

- slug: mylrmp
- id: TC-001
- view: 1 (company)
- url: /industri
- owner: [Spec] (drafts spec) -> [Design] -> [Dev]
- due: spec 2026-12-09 · delivery 2026-12-11
- parent: TC-000

## Scope
Visual/UX revamp of the company-portal dashboard and its sidebar ONLY.
- Layout: resources/views/layouts/industri.blade.php (x-layouts.industri)
- Dashboard: resources/views/industri/dashboard.blade.php
- Controller (read-only reference, no logic change): App\Http\Controllers\Industri\IndustriDashboardController

Improvements: layout, visual hierarchy, navigation grouping/order/labels, KPI card
design, mobile behaviour (off-canvas sidebar, breakpoints, touch targets).

## Acceptance criteria
- AC1: Sidebar navigation is reorganised with clear groups; labels/links unchanged
  in meaning; active state visible on /industri routes.
- AC2: Dashboard KPI cards present with consistent size, alignment, and a defined
  visual hierarchy; no content removed.
- AC3: On <lg viewports the sidebar collapses to an off-canvas panel with a working
  hamburger toggle and no horizontal scroll.
- AC4: No backend logic, routes, auth, or data-model changes.
- AC5: All three dual-writes (CLI, hub, project dir) and CR + QA sign-off recorded.

## Out of scope
Internal content pages, backend logic, auth, i18n, Inertia/Vue rewrites (D1).

## Notes / gate
- Gated on D1 (Blade vs Inertia live path) and R2 (confirm which view serves the
  route). [Spec] verifies before finalising.
