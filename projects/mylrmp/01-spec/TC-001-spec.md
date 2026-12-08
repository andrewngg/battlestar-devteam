# TC-001 · Spec — Company view: /industri dashboard + sidebar revamp

- slug: mylrmp · task: TC-001 · view: 1 (company) · url: /industri
- status: draft (D1/R2 resolved 2026-12-08, [Spec])
- parent: TC-000 · next: [Design] -> [Dev] -> [CR] -> [QA]

## 1. Problem

The company-portal dashboard and its sidebar need a visual/UX revamp: layout,
visual hierarchy, sidebar navigation grouping/order/labels, KPI card design, and
mobile behaviour. No changes to backend logic, routes, auth, or data models.

## 2. D1 / R2 resolution — the live rendering path (evidence)

The brief named Blade files as targets. Verified against the target codebase
(C:\Users\Admin\Downloads\mylrmp2-irfan_dev\mylrmp2-irfan_dev) and the live
production reference:

1. `routes/web.php:237` — GET `/industri` -> `IndustriDashboardController@index`, which returns
   `Inertia::render('Industri/Dashboard', …)` (app/Http/Controllers/Industri/IndustriDashboardController.php).
2. Production `https://mylrmp.unijaya.com/industri/login` serves the Inertia root document:
   `<script data-page="app" type="application/json">{"component":"Industri/Auth/Login", …}`
   plus `@vite`-compiled bundles from `/build-live/assets/`. The JSON `sharedProps` list
   (`industriNav`, `officerNav`, …) matches `HandleInertiaRequests` in this repo.
3. CLAUDE.md: "Laravel 13 + Inertia 3 + Vue 3.5 + TypeScript… SRS NFR-06 commits production to Vue 3 + Inertia."

**Ruling applied:** the live UI for all three TC routes is the Inertia/Vue page. Per D1, [Spec]
flags this to [Leader]; the spec therefore targets the live Vue pages and layouts, and keeps the
named Blade files as the read-only content contract (labels/KPI semantics). Rejected alternative
(revamp the Blade files only): those files are not rendered by any route, so the revamp would
produce zero user-visible change in production and no AC could be verified in the live UI.

## 3. Target files (Dev writes these; Design owns the visual model)

| Role in UI | File |
|---|---|
| Dashboard page (live) | `resources/js/Pages/Industri/Dashboard.vue` |
| Layout + sidebar + topbar + shell CSS (live) | `resources/js/Layouts/IndustriLayout.vue` (704 lines, includes the `.industri-shell` CSS ported from Blade) |
| Shared sidebar mechanics (drawer/rail, breakpoint) | `resources/js/sidebarPortal.ts` (drawer at `<960px`, icon rail otherwise) |
| Nav data (server-resolved shared prop `industriNav`) | `config/mylrmp-modules.php` `industri_nav` + `HandleInertiaRequests::industriNav` |
| Shared portal shell rules | `resources/css/app.css` (`.portal-shell` rules) |
| Content contract (read-only, labels/KPIs) | `resources/views/industri/dashboard.blade.php`, `resources/views/components/layouts/industri.blade.php` |

Note: `resources/views/layouts/industri.blade.php` (149 lines, Tailwind-CDN) is not referenced by
any route or view; the brief's "x-layouts.industri" actually resolves to
`resources/views/components/layouts/industri.blade.php` (681 lines). Do not target the orphan file.

## 4. Current state (grounding)

- **KPI row**: four `.kpi` cards in `.kpi-row` (grid `repeat(4, 1fr)`; 2-col at `≤959px`):
  Jumlah Permohonan (`total`), Dalam Proses (`dalamProses`, accent-blue + "menunggu tindakan anda"
  footer), Diluluskan (`approved`, accent-brand), Ditolak (`rejected`, accent-red + "Semak sebab
  penolakan" footer when > 0). Values come from `IndustriDashboardController` props.
- **Other dashboard sections**: page heading (welcome + company + ejen "Tukar syarikat" link);
  onboarding card (`langkah.pemilik && total===0 && bilEjen===0`); "Menunggu tindakan anda" card
  (first 5 of `tindakan`, "Dan N lagi" link when more); `CiriBaharu` / `SoalanPapan` /
  `SoalanPopup`; "Permohonan Terkini" table (6 columns: No. Permohonan, Produk, Kategori, Status,
  Tarikh, action) with status pills and empty state.
- **Sidebar**: server-driven sections — Menu Utama (Papan Pemuka), Permohonan Saya (collapsible
  parents: RACUN, e-Lesen LRMP, e-Premis, e-HTP, e-PCO, e-Import [separa], e-Iklan, e-Exam,
  i-Services, BAJA [separa]), Rekod (Semua Permohonan, Semua Lesen, Rekod Pemeriksaan, Notifikasi
  with unread badge), Akaun (Profil Syarikat, Ejen Syarikat, Pratonton Borang SRS [external],
  Bayaran Dalam Talian, Temujanji Pelanggan, Aplikasi Mudah Alih [external]), and
  "Semakan prototaip" (only during a review round).
- **Mobile**: `<960px` the topbar hamburger opens the sidebar as an off-canvas drawer with backdrop
  (`sidebarPortal.ts`); `≥960px` the sidebar can fold to a 64px icon rail, hover/focus expands it
  beside the page; record/form pages (`lipatAwal`) start folded.

## 5. Out of scope

Internal content pages; controller/route/auth/DB changes; the `industriNav` prop contract
(grouping/order/labeling may change **inside** `industri_nav` config + the Vue layout — the
controller and every other portal must keep working); i18n copy; the officer and public
portals (TC-003 / separate); the orphan `resources/views/layouts/industri.blade.php`.

## 6. Open questions (for [Design])

1. Primary KPI emphasis: which of the four KPIs is "primary" in the new hierarchy?
2. Nav regrouping proposal (groups, order, labels) — [Design] owns; [Spec] constrains it in ACs.
3. Mobile: keep the existing 960px drawer or align to a different breakpoint (ACs use the
   current 960px; any change must be a conscious [Design] decision, not an accident).
