# CR review — TC-001..TC-003 MyLRMP GUI revamp (live Vue path)

- Reviewer: [CR] · 2026-12-08 · node workforce-win11
- Tree under review: `C:/Users/Admin/Downloads/mylrmp2-irfan_dev/mylrmp2-irfan_dev`
- Baseline: rebuilt independently from the client's original `C:/Users/Admin/Downloads/mylrmp2-irfan_dev.zip`
  (the path named in the task card, `scratch/pristine/...`, no longer existed on this node — I did not
  review against another agent's copy).
- [Dev] artefacts read: `03-dev/README.md`, `03-dev/mylrmp-tc001-003-vue.patch`; spec/AC/design read for
  TC-001..003.
- Review only: no client file was edited, no build, no server, no install.

## VERDICT: **REJECT** — 1 blocking, 1 major, 2 minor, 8 advisory

The scope, the nav re-order, the busy/empty states and the additivity of both CSS blocks hold up
under inspection. Two ACs do not: the TC-001 primary KPI card has **no** visual signal at the state
the design drew it for (a CSS-specificity loss, measured in Chromium below), and the TC-003 tile
hierarchy that design Q7.2 specifies was never written. Both fixes are a few lines, not a rework.

Severity key: **blocking** = an AC fails, or the change must not ship as-is · **major** = AC clause
unmet / design not implemented, ship-blocking in practice · **minor** = user-visible defect, fix in
this round · **advisory** = note, no action required before approval. The closing group-chat line
counts every non-blocking row as "advisory".

## Findings

| id | severity | file:line | issue | required fix |
|---|---|---|---|---|
| B1 | **blocking** | `resources/js/Layouts/IndustriLayout.vue:709-712` (rule), `resources/js/Pages/Industri/Dashboard.vue:154` (card) | The primary-card emphasis never renders. `.industri-shell .kpi.kpi-utama` is specificity **(0,3,0)**; it is beaten by the e-Lesen shell rule `.portal-shell:is(.pegawai-shell, .industri-shell) .kpi-row .kpi` at `app.css:7876` = **(0,4,0)**, whose `border: 1px solid var(--el-garis)` and `box-shadow: var(--el-bayang)` set the same longhands. Measured in Chromium, in **both** source orders: `border-top-width: 1px`, `border-top-color: rgb(228,231,236)`, shadow = the plain one — identical to the other three cards. At F1/F3 (`tindakan.length === 0`) the chip and footer link are absent by design, so card 2 is indistinguishable → **TC-001 AC3 "one card … visually distinct" FAILS**, and design Q1 signal 1 (3px `--el-biru` top border) is dead code. | Change the selector to `.portal-shell.industri-shell .kpi-row .kpi.kpi-utama { … }` (0,5,0) — both declarations kept, order-independent; the minimum viable form is `.industri-shell .kpi-row .kpi.kpi-utama` (0,4,0), which relies on the layout stylesheet loading after `app.css`. Verified: either form restores `3px` / `rgb(79,70,229)` and the raised shadow while the other cards stay `1px` / grey. Apply the same fix at `C:/Users/Admin/work/mylrmp2/resources/js/Layouts/IndustriLayout.vue:729` (see A7). |
| M1 | major | `resources/css/app.css:8458-8503` (banner), base size `app.css:1334` | TC-003 design Q7.2 ("primary KPI value 28px > secondary 16px/500; labels 12px caps; identical 16px tile padding") is not implemented. The `.rvp-*` banner adds `.rvp-tile { min-width: 0; min-height: 190px }` but no `.tile-stat-n` split, so both figures in a tile render at the base 24px (`app.css:1334`) → **TC-003 AC4 "one defined visual hierarchy" FAILS**. Undisclosed: [Dev]'s deviations 1–5 do not mention dropping it. | Add, inside the same banner: `.rvp-tile { padding: 16px }`; `.rvp-tile .tile-stat:nth-child(1) .tile-stat-n { font-size: 28px }`; `.rvp-tile .tile-stat:nth-child(2) .tile-stat-n { font-size: 16px; font-weight: 500 }`; `.rvp-tile .tile-stat-lbl { font-size: 12px; letter-spacing: .04em; text-transform: uppercase }` (additive, no existing rule touched). |
| m1 | minor | `resources/js/Pages/Industri/PilihSyarikat.vue:35-44` + `:61` | The new empty state duplicates an existing prompt instead of replacing it: with `syarikat.length === 0` the page renders the empty block **and** the pre-existing `<p class="ej-meta pl-lain">Syarikat anda tiada dalam senarai? … Mohon mewakili syarikat</p>`, so two identical `Mohon mewakili syarikat` links to `/industri/mewakili` appear and the copy contradicts itself ("Tiada syarikat dalam senarai" then "Syarikat anda tiada dalam senarai?"). | `<p v-if="syarikat.length" class="ej-meta pl-lain">` — one attribute, footer keeps its meaning for the non-empty list. |
| m2 | minor | `resources/js/Pages/Industri/PilihSyarikat.vue:42` | `'Anda belum terdaftar…'` — *terdaftar* is Indonesian. The repo uses *berdaftar* everywhere (92 occurrences in `resources/js`, this is the only *terdaftar*). Client-facing Malay copy. | `'Anda belum berdaftar sebagai pemilik atau ejen mana-mana syarikat. Mohon mewakili syarikat untuk mula.'` |
| a1 | advisory | `resources/css/app.css:8497-8499` | Three rules inside the `.rvp-*` banner are anchored `.portal-shell.pegawai-shell …` rather than starting with `.rvp-` (deviation 2). **Accepted**: each carries `.rvp-topbar`, so it can only match under the new namespace, no `.portal-shell` rule is edited, and deleting the block leaves both portals unchanged. The "pure" form is measurably worse: `.rvp-topbar :is(...)` = (0,2,0) loses to `app.css:7831`'s `min-width: 36px` (0,4,0), so the 44px width would silently not apply. Record as a design exception, not a rewrite. | none — keep as delivered; [Design] to note the exception. |
| a2 | advisory | `resources/js/Pages/Industri/PilihSyarikat.vue:78-80` | `prefers-reduced-motion` sets `animation-duration: 2.4s`; the spinner still animates indefinitely, so the block does not deliver what it names. | `animation: none` (keep the static ring), or drop the block. |
| a3 | advisory | `resources/js/Layouts/IndustriLayout.vue:738`, `:748` | The 480px KPI rule repeats `repeat(2, minmax(0,1fr))` already in force at ≤959px (`IndustriLayout.vue:693`), and `padding: 0 8px` repeats `app.css:7830`'s `padding-inline: 12px` intent. Harmless, but it reads as if 480px were the first 2-col breakpoint. | optional: keep only what differs (32px values, 2.6em label, 44px targets). |
| a4 | advisory | `resources/css/app.css:8490` | `.rvp-tile { grid-column: 1 / -1 }` at 480px is redundant: `.module-grid` is already 1 column at ≤599px (`app.css:1021`). | none. |
| a5 | advisory | `resources/js/Pages/Industri/PilihSyarikat.vue:76` | The 480px full-width/44px button rule duplicates the existing ≤760px rule `.pl-senarai > li > button` (`app.css:7125`). | none. |
| a6 | advisory | delivery tree root | `node_modules/` is present in the delivered tree (untracked; `.gitignore:16` covers it). It must not be staged — it is a build artefact of the parallel Vite run, not source. | [Git]: `git add` the 7 paths only. |
| a7 | advisory | cross-tree | This tree is **not** the tree behind PR #796. `C:/Users/Admin/work/mylrmp2` (staged, approved in `pr-7-review-r2.md`) carries a different `.rvp-*` banner (`.rvp-tile { padding: 16px }` + the tile split + a `.rvp-`-first topbar rule) and already applies M1. **B1 exists in both trees** (`work/mylrmp2/…/IndustriLayout.vue:729`). Nothing states which tree ships. [QA]'s `D2` ("`mylrmp-tc001-003-vue.patch` does not match the tree") is the same split: my apply check reproduces **this** tree 7/7 from the pristine zip, so D2 must have been measured against the PR tree. | [Dev]/[Git] to state the shipping tree; B1 must be fixed in whichever ships. |
| a8 | advisory | `resources/js/Layouts/IndustriLayout.vue:740` | With the chip present, `.kpi-lbl` can wrap to two lines in the 2-col 480px layout while `min-height: 2.6em` only sets a floor, so card 2's value can sit lower than its neighbour's → AC3 "aligned baselines". Not statically decidable (font metrics). | QA: F2 fixture at 480px, compare the four `.kpi-val` top offsets. |

## Verification performed (evidence)

| # | Check | Result |
|---|---|---|
| 1 | Scope: `diff -rq` baseline vs client, whole tree | **7 files differ, 0 removed**: the 5 `.vue`, `resources/css/app.css`, `config/mylrmp-modules.php`, plus an untracked `node_modules/`. **0** `.blade.php`, 0 `app/`, `routes/`, `database/`, `bootstrap/`, `tests/`, `package.json`, `composer.json`, i18n. **PASS** |
| 2 | Patch identity: apply `03-dev/mylrmp-tc001-003-vue.patch` to the pristine zip | `git apply --check` exit 0; applied; **7/7 files byte-identical** to the delivered tree. The patch is the reviewable diff. **PASS** |
| 3 | `app.css` is a pure append | `cmp -n 744395` (baseline size) → identical prefix; 8456 → 8503 lines; 0 modified/deleted pre-existing line. **PASS** |
| 4 | `.portal-shell` rules byte-identical | provable from #3 (nothing above the append point changed). **PASS** |
| 5 | SFC validity: `@vue/compiler-sfc` 3.5.40 from the tree's own `node_modules` | 5/5 `.vue`: 0 parse errors, 0 template errors, 0 style errors, 0 duplicate attributes; 1 `<template>`, 1 `<script setup>`, expected style blocks (`IndustriLayout` 1 unscoped, `PilihSyarikat` 1 scoped). **PASS** |
| 6 | `industri_nav` re-order | line multiset of the region identical apart from 2 comment lines; module set identical; order = RACUN → e-Premis → e-HTP → e-PCO → e-Iklan → e-Exam → i-Services → e-Lesen LRMP → e-Import → BAJA (= design Q2); every moved block moved whole, so child order and every `can`/`external`/`pattern` attribute are unchanged. **0 lost / 0 dup / 0 url-changed. PASS** |
| 7 | B1 cascade | Chromium `getComputedStyle` on a minimal reproduction of both rules, in both source orders → 1px grey border and plain shadow. **FAIL** |
| 8 | Custom properties | `--el-biru`, `--el-pautan`, `--el-garis`, `--el-bayang` defined on `.portal-shell:is(.pegawai-shell,.industri-shell)` (`app.css:7669-7671`) — in scope for both portals' content; `--blue-bg` `:63`, `--stripe-shadow-sm` `:79`, `--shadow-blue` on `.industri-shell` (`IndustriLayout.vue:359`). Every `var()` used by the new code resolves; no undefined token. **PASS** |
| 9 | Specificity of the other new rules | `.rvp-tile` (0,1,0) has no competitor — base `.mod-tile` (`app.css:1025`) sets no `min-height`; `.rvp-nav .nav-a.nav-parent` (0,3,0) > `.portal-shell .nav-a` (0,2,0); 480px overrides are later at equal specificity; the industri 44px topbar rule (0,5,0) > `app.css:7831` (0,4,0). **PASS** |
| 10 | Invalid HTML / nesting | no `<Link>`/`<a>` inside `<p>` other than the pre-existing `pl-lain` line; no nested interactive element; every `<ul>` child is `<li>`; SVG inside `<p>` is phrasing content. **PASS** |
| 11 | Accessibility | `aria-current` and `aria-expanded` byte-identical (OfficerLayout template changes are class attributes only); overdue keeps `.st-rej` + clock icon + text (not colour-only); `.kpi-pautan:focus-visible` added; 44×44 at 480px covered for sidebar items, `.sidebar-togol` (already 44px, `app.css:905/909`) and topbar controls. **PASS**, except the S1 primary signal (B1) which is literally colour-only — and does not render. |
| 12 | Not verifiable on this node | no PHP, no `vendor/`: `php -l`, `php artisan test`, `npm run build` remain **QA/CI gates, not waived**. DOM-level ACs (AC5 `scrollWidth`, AC6 audit, KPI value equality, flashes) likewise need QA. | QA |

## Not raised, deliberately

- The legacy KPI tints in `IndustriLayout.vue:519-521` (`accent-blue/green/red` backgrounds) also lose
  to `app.css:7876` at the same (0,3,0) < (0,4,0) margin. That is **pre-existing** on the baseline and
  out of TC scope; it is why B1 must be fixed by raising specificity, not by reordering.
- The design's optional "alignment" sub-block (white cards, indigo numerals) was not implemented. The
  ACs do not require it and the shared file must stay byte-identical, so this is [Design]'s call, not a
  CR block.

## Hand-off to [QA]

- Blocking (one line each): **B1** — primary KPI card shows no 3px border and no raised shadow (measured), so TC-001 AC3 fails at F1/F3.
- Majors: **M1** — TC-003 tile hierarchy (28/16px split) absent, AC4 hierarchy clause fails.
- For QA once B1/M1 are fixed: TC-001 AC5/AC6 DOM audits (959/480, `scrollWidth <= innerWidth`, 44×44), KPI values vs controller props, AC3 baseline alignment with F2 at 480px (A8), TC-002 AC3 flash/redirect, TC-003 AC3 active-state sample ≥5 routes, `php artisan test` before/after, `npm run build`.

[CR] reviewed TC-001..003 revamp - REJECT (1 blocking, 11 advisory).
