# TC-001/002/003 · Design index — MyLRMP GUI revamp

- Owner: [Design] · 2026-12-08 · Status: ready for [Dev]
- Specs/ACs: `01-spec/TC-001-{spec,acceptance}.md`, `01-spec/TC-002-{spec,acceptance}.md`, `01-spec/TC-003-{spec,acceptance}.md`
- Target codebase: `C:\Users\Admin\Downloads\mylrmp2-irfan_dev\mylrmp2-irfan_dev` (live Inertia/Vue path, per D1 ruling in TC-001-spec §2)
- **Amendment 2026-12-08:** `TC-001-003-amendment-q3.md` extends the ≤480px tap-target set to
  every sidebar and topbar control in both portals (44×44 floor, overriding the baseline
  36px phone sizing). It supersedes the Q3 tap-target enumerations in the TC-001 and TC-003 notes.

## Screen sets (5 screens, 30 states)

| Task | Screen set | States | Notes file |
|---|---|---|---|
| TC-001 | `/industri` dashboard (KPI row, action cards, recent table) + company sidebar (expanded / icon rail / drawer) | 13 | `TC-001/README.md` |
| TC-002 | `/industri/pilih-syarikat` company picker | 6 | `TC-002/README.md` |
| TC-003 | `/pegawai` dashboard (Tugasan Saya, module KPI tiles) + officer sidebar (Kerja saya / Untuk rujukan) | 11 | `TC-003/README.md` |

State inventories per task are listed at the top of each notes file.

## Answers to the 8 open questions (one-line summary)

| # | Task · Q | Decision |
|---|---|---|
| 1 | TC-001 · primary KPI | **Dalam Proses** is primary — emphasis via 3px `--el-biru` top border + "PERLU TINDAKAN" chip + action footer link; value size stays uniform (AC3) |
| 2 | TC-001 · nav regrouping | Reorder-only within existing groups: fully-live form modules first, e-Lesen LRMP link-set + the two `separa` modules last in "Permohonan Saya"; external new-tab items last in "Akaun". No caption reword, no group add/remove |
| 3 | TC-001 · mobile breakpoint | **Keep the 960px drawer breakpoint** (conscious decision; `sidebarPortal.ts` stays byte-identical — shared by both portals and fixed by TC-001/TC-003 ACs at 959px/480px) |
| 4 | TC-002 · selection model | **Keep one explicit button per row** (per spec assumption); no radio. Busy state keeps "Sedang bertukar…" + spinner icon; current row gets 3px left accent + badge + primary button (triple-paired signal) |
| 5 | TC-002 · "acting as" sidebar switcher | **No sidebar item** (per spec assumption): the account menu's "Bertindak bagi: X" `.prof-item` already owns it; a sidebar item would duplicate it (AC4). On `/industri/pilih-syarikat` → 0 active nav items. Sidebar-top chip parked as out-of-scope option |
| 6 | TC-003 · sidebar density | **Keep icon + name + code** (spec assumption) and the child `.nav-kumpulan` captions; slim via spacing only (padding/font steps, ~20% shorter module groups) |
| 7 | TC-003 · KPI emphasis | **No hero tile** (spec assumption): hierarchy = K-1342 "Kerja saya" vs "Untuk rujukan" split (invariant, AC2) + within-tile primary KPI (28px) > secondary KPI (16px); e-Lesen tile is a link tile (arrow + "Buka"), never a KPI tile |
| 8 | TC-003 · R3 CSS namespace | **Confirmed: `.rvp-*` namespace** appended at the end of `app.css` under a banner comment; zero edits to existing `.portal-shell` rules; revert = delete the block |

## Shared design rules (all tasks)

1. **Fail/empty states first.** Empty KPI row (all zeros) is calm: no fabricated urgency, onboarding card carries the page. Empty table → existing `.empty` block (icon + title + sub + CTA). Picker list empty → `.empty` + "Mohon mewakili syarikat" CTA.
2. **No colour-only state changes.** Every state signal pairs colour with icon or text (e.g. overdue = clock icon + red chip; separa = `.nav-titik` dot + `.nav-kunci` legend "Belum siap dalam prototaip"; external = up-right-arrow icon + title "Buka tab baharu").
3. **Tokens in use (existing, no new colours):** `--brand #006837` (industri green), `--navy #0a2440` (officer sidebar), `--el-pautan`/`--el-biru` (portal link blue), `--el-garis`, `--el-bayang`, `--amber`, `--red`, `--text-2/3/4`, `--border`, `--border-2`, `--surface`, `--stripe-shadow(-sm)`, `--ruang-blok 28px`, `--sidebar-w 248px`, `--topbar-h 58px`, `--font` (Inter), `--font-judul` (display numerals incl. `.kpi-val`, `.tile-stat-n`).
4. **Usability bounds:** every screen usable at 390px and 1440px (role-card principle); AC-audited widths are 1440 / 960 / 768 / 480 (TC-001) and 1440 / 960 / 480 (TC-002/003). ≥44×44 CSS px tap areas everywhere at 480px.
5. **KPI value uniformity (AC3/AC4):** equal card width/height, aligned baselines — emphasis comes from border weight, chips and footers, never from value font size.
6. **Additive-only code changes:** TC-001 scoped rules inside `IndustriLayout.vue`'s CSS + config reorder; TC-002 class additions in `PilihSyarikat.vue`; TC-003 strictly under `.rvp-*` (R3).

## AC mapping (design → QA criteria)

| Design decision | AC it satisfies |
|---|---|
| KPI primary model (Q1) | TC-001 AC3 (4/4 KPIs, uniform sizing, one distinct primary) |
| Nav regrouping (Q2) | TC-001 AC1 (0 lost/dup/changed pairs) + AC2 (active states) |
| 960px drawer kept (Q3) | TC-001 AC5 + TC-003 AC6 (959px drawer behaviour, 480px KPI 2-col) |
| Touch-target media rule | TC-001 AC6, TC-002 AC5, TC-003 AC6 |
| Per-row button model (Q4) | TC-002 AC2 (one control, fixed wordings, busy state machine) + AC5 (44px rows) |
| No sidebar switcher (Q5) | TC-002 AC4 (0 active items, no duplication of account-menu link) |
| Density spacing block (Q6) | TC-003 AC1/AC2 (items + split unchanged) |
| No-hero KPI hierarchy (Q7) | TC-003 AC4 (uniform tiles, one defined hierarchy) |
| `.rvp-*` namespace (Q8) | TC-003 AC7/AC8 (additive, byte-identical shared rules, deletable revert) |

## Dev implementation map

| File (target codebase) | Change kind | Task |
|---|---|---|
| `resources/js/Pages/Industri/Dashboard.vue` | `kpi-utama` class + chip element + footer link on card 2; 480px KPI overrides (scoped in layout) | TC-001 |
| `resources/js/Layouts/IndustriLayout.vue` | scoped CSS: `.kpi.kpi-utama`, 480px touch targets, external-item icon | TC-001 |
| `config/mylrmp-modules.php` `industri_nav` | reorder-only (no label/route/can/external changes) | TC-001 |
| `resources/js/Pages/Industri/PilihSyarikat.vue` | `pl-baris-emas` class, spinner icon, empty-state block, 480px stacked rows | TC-002 |
| `resources/js/Layouts/OfficerLayout.vue` | additive `.rvp-nav` classes on existing nav markup | TC-003 |
| `resources/js/Pages/Officer/Dashboard.vue` | additive `.rvp-tile` / `.rvp-tile-link` classes, overdue icon pairing | TC-003 |
| `resources/css/app.css` | append `.rvp-*` block under banner (R3) | TC-003 |

`resources/js/sidebarPortal.ts` — **no change** (breakpoint decision Q3).

## Hand-off note

D1 (Blade → Inertia/Vue scope widening) was flagged to @leader by [Spec] at 2026-12-08T12:08; design targets the Vue live path as ruled in the specs. If @leader reverses D1, these notes re-anchor to the Blade content contract with the same decisions — only the target files change.
