# TC-002 · Agent view — industry listing page + sidebar revamp

- slug: mylrmp
- id: TC-002
- view: 2 (agent)
- url: /industri/pilih-syarikat
- owner: [Spec] (drafts spec) -> [Design] -> [Dev]
- due: spec 2026-12-09 · delivery 2026-12-11
- parent: TC-000

## Scope
Visual/UX revamp of the agent (ejen) industry-listing page and its sidebar ONLY.
- URL: /industri/pilih-syarikat (route name syarikat.pilih)
- Controller (read-only reference, no logic change): App\Http\Controllers\Industri\PilihSyarikatController
- Views: under resources/views/industri/ (exact listing view to be confirmed by [Spec])

Improvements: listing page layout and hierarchy, sidebar navigation alignment with
the company view, KPI/summary card design if present, mobile behaviour.

## Acceptance criteria
- AC1: Industry listing page presents a clear visual hierarchy; rows/cards are
  scannable; selection (pilih) affordance is unambiguous.
- AC2: Sidebar matches the company-view nav model (consistent groups, labels,
  active state) with any agent-specific items added.
- AC3: On <lg viewports the sidebar is off-canvas with a working toggle; no
  horizontal scroll; listing is responsive.
- AC4: No backend logic, routes, auth, or data-model changes.
- AC5: All three dual-writes and CR + QA sign-off recorded.

## Out of scope
Internal content pages, backend logic, auth, i18n, Inertia/Vue rewrites (D1).

## Notes / gate
- R2: No Blade file has been confirmed as the view for /industri/pilih-syarikat yet
  (the controller currently calls Inertia::render('Industri/PilihSyarikat')). [Spec]
  MUST locate the exact view serving this route (Blade or Vue) and record it, and
  resolve the D1 live-path question.
