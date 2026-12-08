# TC-001 · Acceptance — Company view /industri dashboard + sidebar

Binary, QA-verifiable criteria. QA evidence: DOM audits on the deployed stage UI (and the local
dev server) with the fixture datasets named in §2; screenshots at 1440px, 960px, 768px, 480px.

## ACs

- **AC1 — Nav completeness (binary):** every `(label-meaning, url)` pair present in
  `industri_nav` today is still reachable after the revamp, with the same permission gates
  (`can`), the same external/new-tab behaviour, and the same unread badge on Notifikasi.
  Pass = the before/after link audit shows 0 lost, 0 duplicated, 0 url-changed entries
  (reordering / regrouping / rewording that preserves meaning = allowed).
- **AC2 — Active state (binary):** on `/industri` exactly one sidebar item is active
  (`Papan Pemuka`); on a sample of ≥ 5 other `/industri/*` routes the correct item (or the
  correct collapsible parent + child) is active. Pass/fail per route.
- **AC3 — KPI cards (binary):** all four KPIs (Jumlah Permohonan, Dalam Proses, Diluluskan,
  Ditolak) render with values equal to the controller props; cards share one grid track
  (equal width/height, aligned baselines); one card is designated primary by the design and
  visually distinct. Pass = 4/4 present + values match + uniform sizing observed in the DOM.
- **AC4 — No content removed (binary):** each section of the current page still renders under
  the same data conditions: onboarding card, "Menunggu tindakan anda" (5 rows + "Dan N lagi"
  link), CiriBaharu / SoalanPapan / SoalanPopup slots, "Permohonan Terkini" table (all 6
  columns, status pills), empty state. Fixture set: (a) owner + 0 apps + 0 ejen, (b) owner +
  12 actions + 5 recent apps, (c) ejen with many companies. Pass = all present in DOM per
  fixture.
- **AC5 — Mobile (binary):** at 959px width: hamburger opens the off-canvas drawer, backdrop
  click / Escape closes it; at 480px: KPI row is 2 columns; at 959px and 480px:
  `document.documentElement.scrollWidth <= window.innerWidth` (no horizontal scroll). Pass =
  all four checks true.
- **AC6 — Touch targets (binary):** at 480px every interactive element in the sidebar and
  topbar has a tap area ≥ 44×44 CSS px. Pass = 0 violations in the DOM audit.
- **AC7 — Backend untouched (binary):** `git diff --stat` shows changes only in
  `resources/js/Layouts/IndustriLayout.vue`, `resources/js/Pages/Industri/Dashboard.vue`,
  `resources/js/sidebarPortal.ts` (optional), `resources/css/app.css` (scoped rules),
  `config/mylrmp-modules.php` (`industri_nav` only). No changes under `app/Http/`, `routes/`,
  `database/`; `php artisan test` green before and after. Pass = both conditions true.

## §2 Fixture datasets (QA setup)

| Fixture | Data shape |
|---|---|
| F1 | owner, 0 applications, 0 ejen (onboarding card visible) |
| F2 | owner, 12 open actions (> 5 → "Dan N lagi" row), 5 recent applications |
| F3 | ejen acting for 2 companies ("Tukar syarikat" link visible) |
| F4 | review round on (`Semakan prototaip` section visible) |

## Process ACs (team Definition of Done)

- **AC8:** dual-writes recorded (CLI log, hub queue, project dir), CR approval and QA sign-off
  filed under `04-cr/` and `05-qa/`. Pass = artefacts exist, each naming pass/fail per AC.
