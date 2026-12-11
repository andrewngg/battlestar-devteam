# TC-001 · Design notes — `/industri` dashboard + sidebar (company view)

- [Design] · 2026-12-08 · answers TC-001-spec §6 Q1–Q3
- Live targets: `resources/js/Pages/Industri/Dashboard.vue` (240 lines), `resources/js/Layouts/IndustriLayout.vue` (704 lines, owns `.industri-shell` CSS), `config/mylrmp-modules.php` `industri_nav` (line 434+), `resources/js/sidebarPortal.ts` (no change)

## States (13)

| # | State | Where |
|---|---|---|
| S1 | KPI row all-zero (fixture F1: owner, 0 apps, 0 ejen) — calm row, onboarding card owns the page | Dashboard |
| S2 | KPI row normal, actions pending (F2) — primary emphasis live | Dashboard |
| S3 | Ditolak > 0 — footer "Semak sebab penolakan" | Dashboard |
| S4 | Onboarding card visible / gone after first app or agent added | Dashboard |
| S5 | "Menunggu tindakan anda" ≤ 5 rows / > 5 rows + "Dan N lagi" link | Dashboard |
| S6 | "Permohonan Terkini" with rows (status pills) | Dashboard |
| S7 | "Permohonan Terkini" empty (`.empty` block + "Buat Permohonan Baharu" CTA) | Dashboard |
| S8 | Sidebar expanded at ≥960px (248px) | Layout |
| S9 | Icon rail at ≥960px (folded, hover/focus expands; record/form pages `lipatAwal` start folded) | Layout |
| S10 | Drawer open at <960px (hamburger → off-canvas + backdrop `.sidebar-latar`) | Layout |
| S11 | Drawer closed via backdrop click / Escape | Layout |
| S12 | "Semakan prototaip" group visible during a review round (F4) | Layout |
| S13 | 480px touch layout (all tap targets ≥44×44) | Layout + page |

---

## Q1 — Primary KPI: **Dalam Proses** (2nd card, `.kpi.accent-blue`)

**Why:** it is the only KPI with an action attached. Its value drives the "Menunggu tindakan anda" card, its footer already says "N menunggu tindakan anda", and the page goal for a company is *do the waiting work*. `Jumlah` is context (no action), `Diluluskan` is an outcome, `Ditolak` is a conditional alert (footer only when > 0). Choosing "Dalam Proses" keeps the hierarchy honest when all four are zero (S1): no card shouts.

**Model (uniform sizing preserved — AC3):**

- Markup: add class `kpi-utama` to the existing `.kpi.accent-blue` card in `Dashboard.vue` (template-only change).
- Visual distinction — three paired signals, no new colour, no value-size change:
  1. **Border:** 3px top border in `--el-biru` vs the 1px `--el-garis` hairline on the other three (the e-Lesen card rule, `app.css:7876`). One step heavier, same family. No green fallback: `--el-biru` is defined on the shell by the e-Lesen token block (`app.css:7669`), and every KPI card renders inside `.portal-shell`.
  2. **Chip:** in the `.kpi-lbl` row, a 11px-caps chip `PERLU TINDAKAN` (font-weight 700, letter-spacing 0.06em, colour `--el-pautan` #4338ca, 7.4:1 on white) with a 12px clock icon — renders **only when `tindakan.length > 0`** (icon + text, not colour-only). At S1 the chip is absent: the 3px border is the sole primary signal.
  3. **Action footer:** when `tindakan.length > 0`, the existing footer "N menunggu tindakan anda" becomes a `Link` to `/industri/permohonan` in the `.card-link` style (indigo + arrow icon, both already in the codebase). When 0, footer stays static "Tiada tindakan segera" in muted `--text-4` (5.4:1).
- Value font stays **42px on all four cards** (`.kpi-val`, `--font-judul`, tabular-nums) → equal baselines, equal card heights via grid stretch. AC3 "visually distinct" is satisfied by 1–3.
- Placement of the rules: inside `IndustriLayout.vue`'s existing CSS block (it loads after `app.css` — see the comment at `app.css:7875`), so nothing in the shared file moves:

```css
/* TC-001 revamp: primary KPI emphasis + e-Lesen indigo alignment
   (additive, scoped to the industri portal; tokens from app.css:7669) */
/* alignment: white cards, indigo numerals/dots (see decision record below) */
.industri-shell .kpi-row .kpi { background: #fff; border: 1px solid var(--el-garis); border-radius: 10px;
  box-shadow: var(--el-bayang); }
.industri-shell .kpi.accent-blue, .industri-shell .kpi.accent-brand, .industri-shell .kpi.accent-red {
  background: #fff; border-color: var(--el-garis); }
.industri-shell .kpi-val.v-blue  { color: var(--el-pautan); }      /* was --blue */
.industri-shell .kpi-val.v-brand { color: var(--el-biru-gelap); }  /* was green --brand */
.industri-shell .kpi.accent-brand .kpi-lbl::before { background: var(--el-biru-gelap); }
/* primary emphasis */
.industri-shell .kpi.kpi-utama { border-top: 3px solid var(--el-biru); }
.industri-shell .kpi.kpi-utama .kpi-chip { display: inline-flex; align-items: center; gap: 5px;
  font-size: 11px; font-weight: 700; letter-spacing: 0.06em; color: var(--el-pautan); }
/* ≤480px: KPI row fits 2 columns without overflow (AC5) */
@media (max-width: 480px) {
  .industri-shell .kpi { padding: 14px 16px 12px; }
  .industri-shell .kpi-val { font-size: 32px; margin-bottom: 8px; }
}
```

  Note: the 480px value shrink (42→32px) applies to **all four** cards equally — baselines stay aligned; it is a fit rule, not emphasis.

**Design-system alignment — legacy tints overridden (flag for CR).** Today the KPI row renders in the legacy tints of the Blade-era port in `IndustriLayout.vue` (lines 510–535: `var(--accent-bg)` card background; green `accent-brand` card `var(--brand-light)` + `#bbf7d0` border; blue `--blue-bg`; red `--red-bg`; green `v-brand` value `var(--brand)` #006837). Those rules load *after* `app.css` and win over the e-Lesen rule (`.portal-shell .kpi-row .kpi`, white card, `app.css:7876`; the conflict is noted in the comment at `app.css:7875`). Decision (K-1214/K-1264, one indigo family): the alignment block above **overrides** (does not delete) those tints with the e-Lesen tokens — white card, `--el-garis` hairline, indigo numeral and label dot; red is reserved for `Ditolak` only (semantic alert colour, `--red` kept on its value and dot). No green token is introduced, shared `app.css` rules stay byte-identical, and AC3/AC4 (value and section checks) are unaffected. The other cards' label dots (`.kpi-lbl::before`, `app.css:7880–7884`) and the `v-red` value are kept as the paired signals.

## Q2 — Nav regrouping (lever: `industri_nav` in `config/mylrmp-modules.php` + `IndustriLayout.vue` template)

**Principle: reorder-only.** No caption reword, no groups added/removed, no item lost (AC1 audit must show 0 lost / 0 dup / 0 url-changed). All `can`, `external`, `badge` attributes and child lists stay byte-identical per item.

| Group | Decision |
|---|---|
| (no cap → rendered "Menu Utama") | Unchanged: `Papan Pemuka` |
| **Permohonan Saya** — new order | `RACUN` → `e-Premis` → `e-HTP` → `e-PCO` → `e-Iklan` → `e-Exam` → `e-Lesen LRMP` (pautan link-set) → `i-Services` → `e-Import` (separa) → `BAJA` (separa) |
| **Rekod** | Unchanged order: Semua Permohonan, Semua Lesen, Rekod Pemeriksaan, Notifikasi (unread badge last — the badge is the hook) |
| **Akaun** — new order | Profil Syarikat → Ejen Syarikat (`can: urus-ejen`) → Bayaran Dalam Talian → Temujanji Pelanggan → Pratonton Borang SRS (external) → Aplikasi Mudah Alih (external) |
| **Semakan prototaip** | Unchanged, conditional on review round (S12) |

**Rationale (Permohonan Saya):** the user's top tasks are *starting* applications (form modules) and *finding* them. Fully-live form modules lead in usage order (product registration → premises renewal/stock → HTP → PCO → advertising → exam); the `e-Lesen LRMP` "pautan" group is a jump-to-another-system link set, so it demotes below the live forms; the two `separa` modules (`e-Import`, `BAJA`) go last — their existing `.nav-titik` status dot + the `.nav-kunci` legend "Belum siap dalam prototaip" already say "not fully live" (no new affordance added).

**Rationale (Akaun):** own-account items first; the two `external: true` new-tab links go last and get a 12px up-right-arrow icon after the label + `title="Buka tab baharu"` (template-only, additive; icon + title = paired signal).

**Visual/motion:** collapsible module parents keep the existing `.nav-parent`/`.nav-sub`/`.nav-chev` mechanism (children expand under the code, e.g. `RACUN`'s e-Daftar/e-Perawis/… list). Rail mode (S9): module buttons show the 15px icon only; the code is already exposed via the existing `title` attribute in `rel` mode — no change. Group captions (`.nav-sec`) stay 12px caps.

## Q3 — Mobile: **keep the 960px drawer breakpoint** (conscious decision, Q3 answer)

> **Amended 2026-12-08:** the ≤480px touch-target control set is extended by
> `../TC-001-003-amendment-q3.md` (all sidebar and topbar controls, 44×44, overrides the
> baseline 36px phone sizing). The six-control selector below is superseded by that file.

- `sidebarPortal.ts` stays **byte-identical** (it is shared with the officer portal; TC-003 AC6 and TC-001 AC5 are both written against 959px/480px). Changing it would re-baseline acceptance in two tasks — forbidden ("no redesign without a spec update").
- Behaviour contract QA expects: `<960px` → off-canvas drawer + backdrop (hamburger opens; backdrop click and Escape close — S10/S11); `≥960px` → 248px expanded sidebar, foldable to the 64px icon rail; record/form pages (`lipatAwal`) start folded on the rail (S8–S9).
- **Touch targets (AC6, audited at 480px):** add one scoped media rule in `IndustriLayout.vue`:

```css
@media (max-width: 480px) {
  .sidebar :is(.nav-a, .nav-parent, .nav-child) { min-height: 44px; }
  .sidebar-top, .sidebar-kaki .sidebar-togol { min-height: 48px; }
  .topbar :is(.topbar-menu, .notif-btn, .hdr-oku, .hdr-peta, .hdr-cari, .prof-akaun) {
    min-width: 44px; min-height: 44px;
  }
}
```

  (The existing global 360px topbar compaction in `app.css:7871` is out of AC scope — AC6 audits at 480px only; do not touch the shared rule.)

## Failure/empty states (designed first)

| State | Behaviour |
|---|---|
| F1: owner, 0 apps, 0 ejen | Onboarding card (S4) owns the viewport top; KPI row renders zeros calmly (no chip, muted footers); recent table shows `.empty` (S7) with "Buat Permohonan Baharu" CTA |
| F2: 12 actions | Action card shows first 5 + "Dan 7 lagi." → `/industri/permohonan` (S5); primary KPI chip + footer link live |
| 0 unread notifications | Notifikasi item renders without `.nav-badge` (existing) |
| Review round off | "Semakan prototaip" group absent (S12 inverse) |
| Network/POST failure on any CTA | Out of design scope (no backend change); page keeps server-rendered state, Inertia retry = existing framework behaviour |
| Loading | Server-rendered Inertia page: no client-side loading state on first paint; the only async interactions are CTA links (no in-page fetch) — nothing to design |

## Compliance (CLAUDE.md)

- **Keyboard focus:** the chip, footer link and nav items are ordinary elements; the existing `:focus-visible` rings apply (2px ring, `app.css:1354` pattern; white ring on the dark bar/sidebar, `app.css:7741`/`app.css:7859`). No new class suppresses an outline.
- **No colour-only state changes:** primary card = 3px border + `PERLU TINDAKAN` chip + footer link (three paired signals); Ditolak alert = "Semak sebab penolakan" footer text; separa module = `.nav-titik` dot + `.nav-kunci` legend text; external item = up-right-arrow icon + `title`.
- **Contrast ≥4.5:1:** `--el-biru` #4f46e5 on white 6.3:1; `--el-pautan`/`--el-biru-gelap` #4338ca 7.4:1; `--red` on white (existing, unchanged); muted text `--text-4` 5.4:1.
- **No new inline styles:** all new styles via the scoped block above (AC7 file list).
- **390px / 1440px:** drawer + 2-col KPI (32px values) and ≥44×44 targets at ≤480px with `scrollWidth <= innerWidth` (S10, S13); 4-col KPI row + 248px expanded sidebar at 1440px.

## QA screenshot expectations

| Width | What must show |
|---|---|
| 1440px | Expanded 248px sidebar, 4-col KPI row, primary card with chip+footer link (S2) |
| 960px | Expanded sidebar (dashboard is not `lipatAwal`) + 2-col KPI row; rail + hover-expand on a sample form page |
| 480px | Drawer (S10), 2-col KPI row at 32px values, all tap targets ≥44px (S13) |
