# TC-003 · Acceptance — Officer view /pegawai dashboard + sidebar items

Binary, QA-verifiable criteria. QA evidence: DOM audits with the role matrix in §2; screenshots
at 1440px, 960px, 480px; the full test suite before/after.

## ACs

- **AC1 — Sidebar completeness (binary):** for every role in the §2 matrix, the revamped
  sidebar contains every item `officerNav` provides today — `papan` (Papan Pemuka),
  `notifikasi`, each `modul[]` with all its `anak` child links, `elesen` when present, and
  the `semakan[]` items while a review round runs — with labels and urls unchanged in
  meaning. Pass = 0 missing, 0 duplicated, 0 url-changed items per role, before/after
  DOM audit.
- **AC2 — Grouping semantics kept (binary):** the "Kerja saya" vs "Untuk rujukan" split
  matches K-1342 exactly: a module appears in "Untuk rujukan" if and only if its
  `officerNav.modul[].baca` is true; e-Lesen sits in "Kerja saya". Reordering within or
  between the groups is allowed; moving an item across the split is not. Pass = set
  equality per role.
- **AC3 — Active state (binary):** on `/pegawai` exactly `papan` is active; on a sample of ≥ 5
  module routes (e.g. `/pegawai/permohonan`, a spec inbox, `/pegawai/kemajuan`) the matching
  module button carries its active marker and its children highlight correctly; 0 false
  actives. Pass/fail per route.
- **AC4 — KPI tiles (binary):** every `moduleStats` tile renders with the same values and
  target urls as the controller's props for the role's fixtures; "—" placeholders and
  `muted` tiles stay hidden; tiles are uniform in size/alignment with one defined visual
  hierarchy (per the [Design] model). Pass = value/visibility audit 100% + hierarchy
  observed.
- **AC5 — No panel removed (binary):** each conditional dashboard panel renders under the
  same data conditions as today: `mulakan` row, `PetiTugasan` (incl. overdue + oldest-age
  lines), `PetaOperasiLangsung`, `PapanKetua`, `Studio Dokumen`, `PapanKemajuan`
  (Super Admin only), CiriBaharu/Soalan slots. Pass = panel presence matches fixture
  expectation per role.
- **AC6 — Mobile (binary):** at 959px: hamburger opens the off-canvas drawer, backdrop/Escape
  closes it; at 480px: module grid reflows (no fixed 4-column overflow), no horizontal
  scroll (`scrollWidth <= innerWidth`), every sidebar/topbar control ≥ 44×44 CSS px.
  Pass = all checks true.
- **AC7 — Backend & contract untouched (binary):** `git diff --stat` shows changes only in
  `resources/js/Layouts/OfficerLayout.vue`, `resources/js/Pages/Officer/Dashboard.vue`,
  `resources/css/app.css` (new rules under a new class namespace), and
  `config/mylrmp-modules.php` (module display data only). The `officerNav` prop shape is
  byte-identical; nothing under `app/Http/`, `routes/`, `database/` changed; `php artisan
  test` green before and after. Pass = all four true.
- **AC8 — Additive & reversible (R3):** all new visual rules live under a new, named class
  namespace; the existing `.portal-shell` shared rules (used by the industri portal too) are
  byte-identical; reverting = deleting the new namespace. Pass = diff inspection +
  reverting the PR's CSS leaves both portals' existing styles unchanged.

## §2 Role matrix (QA accounts)

| Role | Panels the fixtures must exercise |
|---|---|
| Super Admin | PapanKemajuan + Studio Dokumen + full module set |
| Pendaftar | PetiTugasan with keputusan rows; module grid |
| Penilai Teknikal | PetiTugasan with technical-evaluation rows |
| Ketua Seksyen Penguatkuasaan | mulakan row + PetaOperasiLangsung |
| Pegawai KU Negeri | state-scoped counts (K-1100 observe split) |

## Process ACs (team Definition of Done)

- **AC9:** dual-writes recorded (CLI log, hub queue, project dir), CR approval and QA
  sign-off filed under `04-cr/` and `05-qa/`, naming pass/fail per AC.
