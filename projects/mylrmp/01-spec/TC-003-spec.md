# TC-003 · Spec — Officer view: /pegawai dashboard + sidebar items revamp

- slug: mylrmp · task: TC-003 · view: 3 (officer / pegawai) · url: /pegawai
- status: draft (2026-12-08, [Spec])
- parent: TC-000 · next: [Design] -> [Dev] -> [CR] -> [QA]

## 1. Problem

The officer-portal dashboard and its sidebar items need a visual/UX revamp: layout, visual
hierarchy, sidebar navigation (order/grouping/labels, sidebar items), KPI/card design, and
mobile behaviour. No changes to backend logic, routes, auth, or data models.

## 2. Live-path confirmation (D1) + R3 handling

- `routes/web.php:450-451` — GET `/pegawai` -> `Officer\DashboardController@index`, which
  returns `Inertia::render('Officer/Dashboard', …)`. Per the D1 evidence in
  `TC-001-spec.md §2` (production serves the Inertia app), the live views are:
  - Dashboard page: `resources/js/Pages/Officer/Dashboard.vue` (264 lines)
  - Layout + sidebar: `resources/js/Layouts/OfficerLayout.vue` (266 lines)
  - Sidebar data: shared prop `officerNav`, server-built in
    `HandleInertiaRequests::officerNav` (app/Http/Middleware/HandleInertiaRequests.php:190)
    from `config/mylrmp-modules.php`.
- The brief's named Blade files (`resources/views/officer/dashboard.blade.php`,
  `resources/views/components/layouts/officer.blade.php`, 614 lines) are the content
  contract; the live target is Vue.
- **R3:** the officer layout is large and high-traffic. Constraint: keep KPI/nav changes
  **additive and reversible** — prefer new CSS classes/sections over editing the existing
  `.portal-shell` rules that both portals share; the `officerNav` prop contract stays
  unchanged (reorg happens in the config data and the layout template only); existing tests
  must stay green.

## 3. Target files

| Role in UI | File |
|---|---|
| Dashboard page (live) | `resources/js/Pages/Officer/Dashboard.vue` |
| Layout + sidebar + topbar (live) | `resources/js/Layouts/OfficerLayout.vue` |
| Sidebar data (server-built) | `HandleInertiaRequests::officerNav` + `config/mylrmp-modules.php` |
| Shared shell rules (both portals) | `resources/css/app.css` (`.portal-shell`) — additive rules only |
| Content contract (read-only) | `resources/views/officer/dashboard.blade.php`, `resources/views/components/layouts/officer.blade.php` |

## 4. Current state (grounding)

- **Sidebar** (`OfficerLayout.vue` + `officerNav`): section "Menu Utama" (Papan Pemuka,
  Notifikasi), then module groups split in two named sections — "Kerja saya" (modules the
  account works in, each a collapsible button with icon + code + child pages grouped by
  caption) and "Untuk rujukan" (observe-only modules as plain links, K-1342) — plus
  "Semakan prototaip" items while a review round runs. On mount, the active module's link is
  scrolled into view; record/form pages open folded to the icon rail (`lipatAwal`).
- **Dashboard** (`Officer/Dashboard.vue`): "Tugasan Saya" header (total waiting, overdue
  count, oldest-age) + `PetiTugasan` list; conditional panels: `mulakan` action row,
  `PetaOperasiLangsung`, `PapanKetua`, `Studio Dokumen` card, `PapanKemajuan` (Super Admin);
  "Kerja saya" module grid — one tile per module with up to two KPI tiles
  (`moduleStats` primary/secondary, tone classes amber/green/red/navy, muted "—" placeholders
  hidden) + an e-Lesen LRMP link tile; "Untuk rujukan" link list.
- **Mobile**: shared `sidebarPortal.ts` — off-canvas drawer below 960px; icon rail above.

## 5. Out of scope

Officer backend logic (the large `myTasks`/`peti` builders in `DashboardController`), routes,
auth, roles/permissions; other officer pages (module inboxes, settings); the industri portal
(TC-001/002); i18n copy.

## 6. Open questions (for [Design])

1. Sidebar item density: keep icon+code+caption per module button, or slim it? [Spec]
   assumption: keep all three; reordering/grouping is the revamp lever.
2. KPI emphasis: which module tiles (if any) get visual priority on `/pegawai`? [Spec]
   assumption: none — all tiles equal, hierarchy comes from the "Kerja saya" vs
   "Untuk rujukan" split (already the K-1342 model).
3. Additive-only CSS rule (R3): confirm [Design] marks any new rule set as a new, removable
   class namespace so QA can verify reversibility.
