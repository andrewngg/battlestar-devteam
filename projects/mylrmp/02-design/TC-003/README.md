# TC-003 · Design notes — `/pegawai` dashboard + sidebar items (officer view)

- [Design] · 2026-12-08 · answers TC-003-spec §6 Q1–Q3
- Live targets: `resources/js/Pages/Officer/Dashboard.vue` (264 lines), `resources/js/Layouts/OfficerLayout.vue` (266 lines), `resources/css/app.css` (append-only, R3), `config/mylrmp-modules.php` (module display data only)
- R3 constraint (spec §2 + AC7/AC8): additive, reversible; existing `.portal-shell` rules byte-identical; `officerNav` prop contract unchanged.

## States (11)

| # | State | Trigger / fixture |
|---|---|---|
| S1 | "Tugasan Saya" header + `PetiTugasan` with overdue rows (overdue count + oldest-age lines) | role matrix |
| S2 | `PetiTugasan` empty (no waiting tasks) | quiet account |
| S3 | "Kerja saya" module KPI tile grid (uniform tiles, primary > secondary KPI) | any officer with modules |
| S4 | Tile with "—" muted KPIs hidden (no value rendered) | `moduleStats` null |
| S5 | e-Lesen LRMP **link tile** (arrow + "Buka"), never a KPI tile | `elesen` present |
| S6 | "Untuk rujukan" link list (observe-only modules, K-1342) | `baca === true` |
| S7 | Conditional panels per role: `mulakan` row, `PetaOperasiLangsung`, `PapanKetua`, Studio Dokumen, `PapanKemajuan` (Super Admin only) | §2 role matrix |
| S8 | Sidebar expanded, active module open (children + `.nav-kumpulan` captions highlighted) | module routes |
| S9 | Icon rail at ≥960px (folded; `lipatAwal` record/form pages start folded) | rail |
| S10 | Drawer at <960px (hamburger / backdrop / Escape — shared `sidebarPortal.ts`, unchanged) | mobile |
| S11 | "Semakan prototaip" items during a review round | `semakan[]` |

---

## §6 Q1 (index Q6) — Sidebar item density: **keep icon + name + code** (confirms spec assumption)

The officer module button is three layers (`.nav-parent` → `.nav-ic` + `.nav-dua`(`.nav-nama` + `.nav-kod`)) and children are grouped by `.nav-kumpulan` captions. Slimming to icon+code would orphan the captions' meaning (children like "e-Daftar" only make sense under their module's code) — and AC1/AC2 audit the full item set. **The revamp lever is spacing, not content.**

New additive block (namespace below, Q8) tightens the module groups ~20% vertically:

```css
/* spacing-only density (applied via .rvp-nav on the officer sidebar body) */
.rvp-nav .nav-parent { padding: 7px 12px; min-height: 40px; }          /* was ~8-9px vertical */
.rvp-nav .nav-nama   { font-size: 14px; font-weight: 600; }           /* primary */
.rvp-nav .nav-kod    { font-size: 11.5px; color: var(--text-4); }     /* secondary, truncates */
.rvp-nav .nav-sub    { gap: 2px; }
.rvp-nav .nav-child  { min-height: 30px; font-size: 13px; }
.rvp-nav .nav-kumpulan { font-size: 11px; text-transform: uppercase;
                        letter-spacing: 0.08em; color: var(--text-4); margin-top: 10px; }
.rvp-nav .nav-sec    { margin-top: 14px; }                             /* group captions tighter */
/* ≥44px tap areas at 480px (AC6) */
@media (max-width: 480px) {
  .rvp-nav :is(.nav-a, .nav-parent, .nav-child) { min-height: 44px; }
}
```

Net effect: "Kerja saya" with 5+ modules spans ~2 viewports instead of ~3 on a 1440px screen; every layer and every URL is preserved (AC1 audit = 0 changes). Rail mode (S9) already shows icons only via the existing `rel` mechanism — untouched.

## Q7 — KPI emphasis on module tiles: **no hero tile** (confirms spec assumption)

Hierarchy is owned by the K-1342 split (AC2 invariant — no cross-group moves); within that, **one defined hierarchy** (AC4) with three rules:

1. **Section order is the hierarchy:** "Tugasan Saya" (action, top) → "Kerja saya" KPI tile grid → e-Lesen link tile → "Untuk rujukan" link list. Confirmed, unchanged.
2. **Within a tile:** primary KPI value 28px (`.tile-stat-n`, `--font-judul`, tabular-nums) > secondary KPI 16px/500; labels 12px caps `--text-4`. Tones (amber/green/red/navy) stay on the value via existing tone classes. This size split **is** the tile-level hierarchy — no tile is enlarged, tinted hero, or moved.
3. **Kinds are separated by form, not colour:** KPI tiles (value + label) vs the e-Lesen **link tile** — link tile renders arrow icon + "Buka" text, right-aligned, with **no value area**, so it reads as "jump to system", never "measure" (no colour-only distinction: shape/content differs).

Uniformity (AC4 DOM audit): every KPI tile shares identical padding (16px) and the grid row stretches to equal height; muted/"—" tiles hide the value entirely (existing behaviour, kept). Grid reflow: 4-col → 2-col ≤1023px → 1-col at 480px (existing `.module-grid` media rules; verify no 4-col overflow at 480px, AC6).

Markup: additive classes on `Officer/Dashboard.vue` — `rvp-tile` on each KPI tile card, `rvp-tile-link` on the e-Lesen tile; no template restructuring, no panel removed (AC5).

## Amendment 2026-12-08 — Q3 tap targets (AC6)

> `../TC-001-003-amendment-q3.md` supersedes the ≤480px control enumeration: every sidebar
> and topbar control in both portals reaches 44×44 via `min-width`/`min-height`, overriding
> the baseline 36px phone sizing, with no exception list. The 7-control `.rvp-topbar` rule
> at `app.css:8491` is extended as specified there.

## Q8 — R3 additive CSS namespace: **confirmed — `.rvp-*`**

- **Namespace:** `rvp-` (reka bentuk pegawai). Verified by grep: zero existing collisions in `app.css` / Vue files.
- **Placement:** appended at the **end** of `resources/css/app.css` under a banner comment; all new rules carry the prefix. Applied only in `OfficerLayout.vue` / `Officer/Dashboard.vue` templates.
- **Zero edits** to existing `.portal-shell` rules (both portals share them) and to `.industri-shell` rules → the industri portal (TC-001/002) stays byte-identical.
- **`officerNav` prop contract unchanged:** regrouping/density happens in `config/mylrmp-modules.php` display data + template classes only; `HandleInertiaRequests::officerNav` untouched.
- **Revert (AC8 verification):** delete the banner block + drop the `rvp-*` classes from the two templates → officer portal falls back to existing `.portal-shell` rendering; QA checks (1) `git diff` on `app.css` shows additions only inside the banner, (2) revert-then-screenshot of both portals, (3) `php artisan test` green before/after.

```css
/* ═══ TC-003 R3 revamp namespace (.rvp-*): additive, revertible as a block ═══
   Delete this block + the rvp-* template classes to revert. No .portal-shell rule is edited. */
.rvp-nav { … } .rvp-tile { … } .rvp-tile-link { … }
@media (max-width: 480px) { … }
/* ═══ end .rvp-* ═══ */
```

## Failure/empty states (designed first)

| State | Behaviour |
|---|---|
| S2: no waiting tasks | "Tugasan Saya" header shows 0 + empty `PetiTugasan` line ("Tiada tugasan menunggu anda") — the dashboard falls through to the module grid; no red/amber signal |
| Overdue > 0 | Overdue count rendered as clock icon + `.st-rej` red chip (icon + text, not colour-only); oldest-age line under the header (existing) |
| S4: KPI null | "—" muted tiles hide their value cell; tile keeps its uniform size (no layout jump) |
| Role without modules | Module grid section absent; page = Tugasan Saya + panels only (panel logic unchanged, AC5) |
| S7 role gaps | `PapanKemajuan` absent below Super Admin; `mulakan`/`PetaOperasiLangsung` absent for non-penilai/ku roles — presence driven by controller props, design does not add fallbacks |

## QA screenshot expectations

| Width | What must show |
|---|---|
| 1440px | Expanded navy sidebar, tight module groups (Q6), uniform KPI tile grid with primary/secondary split + one link tile (Q7) |
| 960px | Same, 2-col tile grid at the 1023px rule |
| 480px | Drawer (S10), 1-col tile grid, ≥44px sidebar/topbar controls, `scrollWidth <= innerWidth` |
