# TC-001/TC-003 · Design amendment — Q3 tap targets at ≤480px

- Role: [Design] · 2026-12-08 · node `workforce-win11`
- Status: **binding amendment**, additive to the existing design notes. It **supersedes**
  the tap-target enumeration in `02-design/TC-001/README.md` §Q3 and the AC6 block in
  `02-design/TC-003/README.md` (and the delivered `.rvp-*` rule at `app.css:8487-8493`).
  No earlier decision is rewritten; only the control set is extended.
- Trigger: QA open item **D1** in `05-qa/TC-001-004-report.md`, rows TC-001 AC6 and
  TC-003 AC6 (480 px tap targets).
- Audited delivery tree: `C:\Users\Admin\work\mylrmp2`, branch `TC-001-003/gui-revamp`,
  HEAD `4fd2bec8`. All line references below are from that tree.
- Resolution path: QA D1 option (a) — extend the rule. The spec wording *"every interactive
  element in the sidebar and topbar"* is honoured, not narrowed. There is **no [Spec]
  change and no exception**: nothing is removed from AC6's scope.

## 1. Decision (amends Q3)

At **`max-width: 480px`**, every interactive control rendered in the **sidebar** and in the
**topbar** must reach a **44×44 CSS px minimum hit area**. The mechanism is a
`min-width: 44px; min-height: 44px` override on the complete enumeration in §2.

- **This overrides the baseline 36 px phone sizing** for those controls. The legacy
  `@media (max-width: 480px)` block in `app.css:7828-7834` shrinks the bar controls to
  `width/min-width: 36px` (and `.hdr-cari` to 36 px at `app.css:7865`); the 44 px floor
  wins. The baseline block itself is **not edited**.
- **No exception list.** The enumeration below is the audited minimum, not a whitelist.
  Any control that renders in the sidebar or topbar at ≤480 px — including a future one —
  inherits the floor and must be added to the selector. The earlier Q3 lists (6 controls,
  then 7 controls) were incomplete and are withdrawn.
- Below is the complete audited set: 11 topbar targets + the sidebar set. Controls named
  "(officer)" exist only in `OfficerLayout.vue`; all others are shared or industri-only
  where noted. A selector that resolves to no element in a portal is a harmless no-op.

## 2. Enumerated control set

Sizes are the **rendered box at 480 px from source** before this amendment.

| # | Selector | Portal(s) | Rendered control (source) | Baseline at ≤480 px | Source |
|---|---|---|---|---|---|
| 1 | `.topbar-menu` | both | hamburger / drawer toggle (`IndustriLayout.vue:274`, `OfficerLayout.vue:205`) | 36×40 | `app.css:7831`, `:7814` |
| 2 | `.topbar-cari` / `.hdr-cari` | both | search button (`IndustriLayout.vue:294`, `OfficerLayout.vue:214`) | 36×40 | `app.css:7833`, `:7865`, `:7814` |
| 3 | `.hdr-oku` | both | `AlatOku` accessibility control | 36×40 | `app.css:7831`, `:7814` |
| 4 | `.hdr-peta` | both | `PetaAliran` | 36×40 | `app.css:7831`, `:7814` |
| 5 | `.hdr-soalan` | both | `SoalanButang` | 40 tall, auto width (~40) | `app.css:7814`, `:7832` |
| 6 | `.status-talian` | both (QA saw officer) | `StatusTalian` fixed status banner | fixed overlay, not in bar flow | `app.css:5143`, `:8491` |
| 7 | `.notif-btn` | both | `LocengNotifikasi` bell (also `.btn-ghost`) | 36×40 | `app.css:7831`, `:7814` |
| 8 | `.topbar-right > .btn-primary` | industri | "Buat Permohonan" CTA (`IndustriLayout.vue:309`) | 36×40 at ≤480, 34×34 at ≤599 | `app.css:7831`, `:7825`; `IndustriLayout.vue:700` |
| 9 | `.topbar-right > .btn-ghost` | both | ghost buttons on the bar (bell carries both classes) | 36×40 | `app.css:7831`, `:7814` |
| 10 | `.topbar-logo` | officer | crest link (`OfficerLayout.vue:209`) | ≈34×34 (crest 34 px, text hidden) | `app.css:475`, `:7869` |
| 11 | `.prof-akaun` | both | account button; **width** is the gap (min-height already 44) | ≈40 wide × 44 tall (36 px avatar + padding) | `app.css:7851`, `:7826`, `:7864` |
| 12 | sidebar: `.brand-anchor`, `.nav-a`, `.nav-parent`, `.nav-child`, `.sidebar-togol` | both | brand link, every nav row and sub-row, fold/drawer toggle (`IndustriLayout.vue:183/255`, `OfficerLayout.vue:153/194`) | rows 30–40 tall; anchor/toggle 34–40 | `app.css:7814` area; layout CSS |

Notes on individual rows:

- **Row 2:** the interactive element is the `.hdr-cari` button; `.topbar-cari` is its
  flex wrapper. Target both so the wrapper cannot clamp the button.
- **Row 5:** `.hdr-soalan` is height-pinned at 40 px by `app.css:7814`; only `min-height`
  was missing. `min-width: 44px` also applies (the label is short at phone width).
- **Row 6:** `StatusTalian` renders `position: fixed`, so it does not consume bar width.
  It is still enumerated because it is an interactive-looking topbar control and the rule
  admits no exceptions; the min-* floor is harmless.
- **Row 8:** `IndustriLayout.vue:699` hides the visible words at ≤599 px and leaves the
  `+` icon, so the target must keep a 44 px square even though the visible label is gone.
- **Row 10:** the crest `<img>` stays 34 px tall (`app.css:475`); the **link** grows to a
  44×44 hit area around it. Do not upscale the image.
- **Row 11:** `min-height: 44px` already comes from `.prof-akaun` (`app.css:7851`); the
  amendment adds the missing `min-width: 44px` so the initials-only account box is square.
- **Row 12:** `.sidebar-top` itself is not interactive; `.brand-anchor`, the nav rows and
  `.sidebar-togol` are. `min-width` matters in the 64 px rail; `min-height` matters in the
  drawer and expanded list.

## 3. Required CSS

### 3.1 Industri portal — extend the existing ≤480 block in `IndustriLayout.vue`

Replace the six-control topbar selector at `IndustriLayout.vue:739-741` with the full
enumeration. The KPI fit lines (`:735-736`) are unchanged.

```css
@media (max-width: 480px) {
  /* KPI fit — unchanged (AC5) */
  .industri-shell .kpi { padding: 14px 16px 12px; }
  .industri-shell .kpi-val { font-size: 32px; margin-bottom: 8px; }

  /* Q3 amendment — 44×44 floor, sidebar (no exceptions) */
  .industri-shell .sidebar :is(
    .brand-anchor, .nav-a, .nav-parent, .nav-child, .sidebar-togol
  ) {
    min-width: 44px !important;
    min-height: 44px !important;
  }

  /* Q3 amendment — 44×44 floor, topbar (no exceptions) */
  .industri-shell .topbar :is(
    .topbar-menu, .topbar-cari, .hdr-cari, .hdr-oku, .hdr-peta, .hdr-soalan,
    .status-talian, .notif-btn, .topbar-right > .btn-primary,
    .topbar-right > .btn-ghost, .prof-akaun
  ) {
    min-width: 44px !important;
    min-height: 44px !important;
  }

  /* Space budget: drop the search wrapper's reserved 16px at phone width so the
     eight 44px controls plus the CTA still fit a 390px viewport (see §5). */
  .industri-shell .topbar-cari { margin-right: 0; }
}
```

### 3.2 Officer portal — extend the `.rvp-*` banner at the end of `app.css`

Add `rvp-sidebar` to the outer `<nav class="sidebar">` in `OfficerLayout.vue:151`
(one additive class; keep the existing `rvp-nav` on `.sidebar-body`). Then extend the
≤480 block inside the `.rvp-*` banner (`app.css:8487-8493`):

```css
@media (max-width: 480px) {
  /* Q3 amendment — 44×44 floor, sidebar (no exceptions) */
  .rvp-sidebar :is(
    .brand-anchor, .nav-a, .nav-parent, .nav-child, .sidebar-togol
  ) {
    min-width: 44px !important;
    min-height: 44px !important;
  }

  /* Q3 amendment — 44×44 floor, topbar (no exceptions) */
  .rvp-topbar :is(
    .topbar-menu, .topbar-cari, .hdr-cari, .hdr-oku, .hdr-peta, .hdr-soalan,
    .status-talian, .notif-btn, .topbar-right > .btn-primary,
    .topbar-right > .btn-ghost, .topbar-logo, .prof-akaun
  ) {
    min-width: 44px !important;
    min-height: 44px !important;
  }

  /* Space budget: see §5. */
  .rvp-topbar .topbar-cari { margin-right: 0; }
}
```

`topbar-logo` is officer-only; `topbar-right > .btn-primary` resolves only in the industri
portal. Keeping both selectors in both portals is intentional (shared layouts evolve) and
costs nothing when no element matches.

### 3.3 Cascade note — why `!important` is required here

The legacy phone rules are pinned with a **higher specificity than the current revamp
selectors**:

- `app.css:7814` sets `height: 40px; min-height: 40px` on
  `.portal-shell:is(.pegawai-shell, .industri-shell) .topbar :is(...)` → specificity **(0,5,0)**.
- `app.css:7831/7833` set `width/min-width: 36px` at ≤480 with the same **(0,5,0)**.
- The delivered industri rule `.industri-shell .topbar :is(...)` is **(0,3,0)** and the
  delivered officer rule `.rvp-topbar :is(...)` is **(0,2,0)**. Both **lose** the cascade
  regardless of source order, so the old 44 px text was inert for the properties it tried
  to set.

The amendment therefore pins only the two `min-*` properties with `!important`, matching
the repository's existing accessibility-override precedent (`app.css:5310-5315`; the Naive
UI height override at `:3946`). No colour, type, padding, display or layout property is
forced. `margin-right: 0` on `.topbar-cari` needs no `!important` (it is a new, more
specific selector than the base `.topbar-cari` rule).

## 4. What is explicitly unchanged

- Breakpoint stays **960 px** for the drawer and **480 px** for this rule (`sidebarPortal.ts`
  byte-identical — Q3 stands).
- No change at **≥481 px**: the 40 px desktop bar sizing is untouched.
- No design token, colour or brand change; no new component; no template restructuring
  beyond the additive `rvp-sidebar` class.
- The baseline `@media (max-width: 480px)` block in `app.css` is not edited; the override
  is additive, so it remains revertible as one block plus one class.
- The 360 px compaction in `app.css:7868-7872` is out of AC scope (AC6 audits at 480 px)
  and is not touched.

## 5. 390 px space budget (role principle)

The 44 px floor widens eight bar controls. With the current 16 px right margin on
`.topbar-cari`, the industri bar sums to ≈402 px at a 390 px viewport. Dropping that
reserved gap at ≤480 px (both portals) brings it to ≈386 px, inside 390 px:

| Portal at 390 px | Controls ×44 | Gaps | Padding | Total |
|---|---|---|---|---|
| industri | 8 (menu, cari, oku, peta, soalan, notif, CTA, account) | 5×2 px right-group | 24 px | ≈386 px |
| officer | 8 (menu, logo, cari, oku, peta, soalan, notif, account) | 4×2 px right-group | 24 px | ≈384 px |

If a rendered 390 px audit still shows `scrollWidth > innerWidth`, the resolution must
**not** shrink a hit area below 44 px. Wrap or demote a secondary control within the bar
(or hide the crest at ≤400 px) and raise it to [Leader] as a layout decision. Shrinking the
targets back toward 36 px is explicitly forbidden by this amendment.

## 6. Verification

Static (QA can run on the tree):

1. Every selector in §2 appears in exactly one of the two amended blocks, inside an
   `@media (max-width: 480px)`.
2. `app.css` diff is additive-only inside the `.rvp-*` banner; no existing `.portal-shell`
   or `.rvp-*` rule is edited; the only template additions are `rvp-sidebar` on the officer
   `<nav>` and the extended selector in `IndustriLayout.vue`.
3. No `!important` on any property other than `min-width` / `min-height`.

Rendered (gate C5, at 390 px and 480 px, both portals):

```js
// Browser console on /industri and /pegawai at 390 and 480 px.
const sel = '.topbar-menu, .topbar-cari, .hdr-cari, .hdr-oku, .hdr-peta, .hdr-soalan, ' +
            '.status-talian, .notif-btn, .topbar-right > .btn-primary, ' +
            '.topbar-right > .btn-ghost, .topbar-logo, .prof-akaun, ' +
            '.brand-anchor, .nav-a, .nav-parent, .nav-child, .sidebar-togol';
const fails = [...document.querySelectorAll(sel)]
  .map(el => ({ el, r: el.getBoundingClientRect() }))
  .filter(({ r }) => r.width < 44 || r.height < 44)
  .map(({ el, r }) => `${el.className} ${Math.round(r.width)}×${Math.round(r.height)}`);
console.log(fails.length ? fails : 'PASS: all enumerated controls ≥44×44');
document.documentElement.scrollWidth <= window.innerWidth
  ? console.log('PASS: no horizontal overflow')
  : console.log('FAIL: horizontal overflow');
```

Expected: `PASS` on both portals at both widths, and `scrollWidth <= innerWidth`.
This closes QA [D1] for TC-001 AC6 and TC-003 AC6 once the rendered gate is executed.

## 7. Hand-off

Dev: apply §3.1 in `IndustriLayout.vue` and §3.2 in `OfficerLayout.vue` + `app.css`.
QA: re-run gate C5 against §6. The amendment does not change scope, spec text or any
non-target visual.
