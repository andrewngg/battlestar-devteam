# ENGAGEMENT BRIEF — TC-000 · MyLRMP GUI revamp: dashboard & sidebar

- slug: mylrmp
- status: active
- issued: 2026-12-08
- owner: [Leader]
- target: C:\Users\Admin\Downloads\mylrmp2-irfan_dev\mylrmp2-irfan_dev
- production reference: https://mylrmp.unijaya.com

## Objective
Visual/UX revamp of the dashboard and sidebar for three portal views. No changes to
internal content pages, backend logic, auth, or data models.

## Views in scope
| # | View | URL | Layout | Dashboard / page | Controller |
|---|------|-----|--------|------------------|------------|
| 1 | Company | /industri | resources/views/layouts/industri.blade.php (x-layouts.industri) | resources/views/industri/dashboard.blade.php | App\Http\Controllers\Industri\IndustriDashboardController |
| 2 | Agent | /industri/pilih-syarikat | industri sidebar + layout | industry listing page under resources/views/industri/ | App\Http\Controllers\Industri\PilihSyarikatController |
| 3 | Officer | /pegawai | x-layouts.officer (resources/views/components/layouts/officer.blade.php) | resources/views/officer/dashboard.blade.php | App\Http\Controllers\Officer\DashboardController |

## Revamp targets (per view)
Layout, visual hierarchy, navigation (sidebar order/grouping/labels), KPI card design,
and mobile behaviour (off-canvas, responsive breakpoints, touch targets).

## Out of scope
Internal content pages, backend/controller logic, auth, DB schema, i18n copy,
and any Inertia/Vue page rewrites (see Decision D1).

## Pipeline & owners
[Spec] -> [Design] -> [Dev] -> [CR] -> [QA] -> [DevOps] -> [Git].
One project dir per engagement: projects/mylrmp/. Each role writes only to its
numbered subdir; [Git] commits on behalf of all roles.

## Deadlines
- Spec (TC-001..003): 2026-12-09
- Design + Dev delivery: 2026-12-11
- CR + QA sign-off: 2026-12-12
- DevOps deploy + Git commit: 2026-12-13

## Decision record (Leader)
- D1 — Rendering path: Controllers for these routes call Inertia::render(...)
  (Industri/Dashboard, Industri/PilihSyarikat, Officer/Dashboard), but this brief
  names the Blade views as the target, and the repo's CLAUDE.md states "the Blade
  file wins" for ported pages and SRS NFR-06 commits production to Vue 3 + Inertia.
  Ruling: revamp targets the named Blade layout + view files. [Spec] MUST verify
  which path is actually live in production for all three routes before finalising
  the spec. If the live UI is the Inertia/Vue page, [Spec] escalates to [Leader]
  within 2h to rule on widening scope to the Vue pages. Least-reversible choice:
  keep the named Blade files as the source of truth per the brief.

- D2 — Scope closed (2026-12-08, supersedes D1's target): the live rendering path for all
  three routes is Inertia/Vue (`Inertia::render`, no controller returns `view('industri*')`
  or `view('officer*')` — 0 hits in `app/`). Ruling: **scope = the live Vue path only**; the
  Blade views stay a read-only content contract and are removed from the change set. B1 of
  the PR #7 review upheld, no widening. Full rationale and the B2/B3/M1-M5 dispositions:
  `00-brief/ruling-pr7-scope-b1-b3.md`; fix round `00-brief/TC-004-pr7-fix-round.md`. Delivery
  tree `C:/Users/Admin/work/mylrmp2`, branch `TC-001-003/gui-revamp`, PR #796 (draft until CR
  approval and QA sign-off).

## Risks / open questions
- R1: Blade vs Inertia path ambiguity (gated by D1).
- R2: Agent view — no Blade file confirmed for /industri/pilih-syarikat yet; [Spec]
  to locate the exact view (Blade or Vue) serving that route.
- R3: Officer layout is large (614 lines); KPI/nav changes must stay additive and
  reversible behind feature flags if possible.
