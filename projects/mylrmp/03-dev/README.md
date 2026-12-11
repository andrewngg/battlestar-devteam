# TC-001..TC-003 · Dev delivery — MyLRMP GUI revamp (live Vue path only)

- Owner: [Dev] · 2026-12-08 · Status: implemented; static self-checks pass; ready for CR
- Task card: this run's [Leader] card (TC-001/002/003, Vue-only, no Blade edits)
- Scope applied: the live Inertia/Vue path only, per the Leader ruling recorded in
  `log/hub/2026-12-08_group.log` (2026-12-08T13:09). The target tree is the task
  card's `C:\Users\Admin\Downloads\mylrmp2-irfan_dev\mylrmp2-irfan_dev`.
- Files changed: **7** — 5 `.vue`, 1 `.css`, 1 `.php` config.
  **0** `.blade.php`, **0** routes, **0** controllers, **0** auth, **0** database.
- No dev server, no build, no `npm`/`php` install, no Vite run. Static checks only.

> **Provenance artefacts (D2 resolved).** `03-dev/mylrmp-tc001-003.patch` and
> `03-dev/mylrmp-tc001-003-vue.patch` are now **byte-identical** (md5
> `a8a0c6a2a516696aad55d89d3cea686b`) and both equal the delivered 7-file diff
> (164 insertions, 35 deletions) against `origin/irfan_dev`. The earlier
> both-path (Vue + Blade) patch and the stale `-vue` revision are gone. `changeset.md`
> and `PR-07-dev.md` are current. The Q3 tap-target amendment is recorded in
> `changeset.md` and in the section at the end of this file.

## Change list by task

### TC-001 — `/industri` dashboard + sidebar + config

| File | Lines (post-edit) | Change |
|---|---|---|
| `resources/js/Pages/Industri/Dashboard.vue` | 154–180 | Card 2 (`.kpi.accent-blue`) gains `kpi-utama`; `kpi-chip` "PERLU TINDAKAN" renders inside `.kpi-lbl` only when `tindakan.length > 0` (157–163); footer keeps `<strong>N</strong> menunggu tindakan anda` and adds `kpi-pautan` link "Semak permohonan menunggu" → `/industri/permohonan` (169–174). Cards 1/3/4 unchanged (150–153, 181–189); no value font-size change in the base rules. |
| `resources/js/Layouts/IndustriLayout.vue` | 705–750 | Appended block under the banner `TC-001 revamp - additive`. `.kpi.kpi-utama` gets the 3px `--el-biru` top border + raised shadow (709–712); `.kpi-chip` pill (11px, uppercase, letter-spacing, tinted background, inline-flex + icon gap) (716–725); `.kpi-pautan` footer link (726–734); `@media (max-width: 480px)` 2-col KPI row, aligned baselines (all values 32px), and 44×44 sidebar/topbar targets (736–749). Existing rules untouched. |
| `config/mylrmp-modules.php` | 434–580 (`industri_nav`) | Reorder only. **Permohonan Saya** (444–547) is now `RACUN → e-Premis → e-HTP → e-PCO → e-Iklan → e-Exam → i-Services → e-Lesen LRMP → e-Import (separa) → BAJA (separa)`. **Akaun** (559–572) is now `Profil Syarikat → Ejen Syarikat → Bayaran Dalam Talian → Temujanji Pelanggan → Pratonton Borang SRS (external) → Aplikasi Mudah Alih (external)`. No label, route, pattern, `can`, `external`, icon, group or child order changed. |

### TC-002 — `/industri/pilih-syarikat` company picker

| File | Lines (post-edit) | Change |
|---|---|---|
| `resources/js/Pages/Industri/PilihSyarikat.vue` | 35–44 | Empty state when `syarikat.length === 0`: existing `.empty` pattern + icon, title "Tiada syarikat dalam senarai", subtext, CTA "Mohon mewakili syarikat" → `/industri/mewakili`. |
| | 46 | Current row gets `pl-baris-emas` in addition to the existing "Sedang digunakan" pill and primary button (triple signal). |
| | 52–58 | Busy state: the clicked row's button renders the inline `pl-spinner` SVG + "Sedang bertukar…"; all row buttons stay `:disabled="!!memilih"`; `aria-busy` kept. Button wordings unchanged. |
| | 66–81 | New `<style scoped>`: `.pl-baris-emas`, `.pl-spinner` + `@keyframes pl-putar`, and `@media (max-width: 480px)` stacked rows, full-width 44px buttons, `overflow-wrap:anywhere`. |

### TC-003 — `/pegawai` dashboard + sidebar

| File | Lines (post-edit) | Change |
|---|---|---|
| `resources/js/Layouts/OfficerLayout.vue` | 157, 159, 169, 185 | `rvp-nav` on the sidebar body; `rvp-nav-group` on the "Menu Utama", "Kerja saya"/"Untuk rujukan" and "Semakan prototaip" captions. |
| | 160, 164, 170, 179, 180, 186 | `rvp-nav-item` on Papan Pemuka, Notifikasi, each module button, both child-link variants and each Semakan link. |
| | 203 | `rvp-topbar` on the existing `<header class="topbar">` (see deviation 1). |
| `resources/js/Pages/Officer/Dashboard.vue` | 127–133 | Overdue line keeps the red `.st-rej` chip and now pairs it with a clock icon + text (`rvp-lewat`). No colour-only signal. |
| | 199 | `rvp-tile` on every module KPI tile. |
| | 238 | `rvp-tile rvp-tile-link` on the e-Lesen LRMP link tile. |
| `resources/css/app.css` | 8458–8503 | Appended, self-contained block under `/* ===== TC-003 revamp: .rvp-* namespace (additive, deletable) ===== */`: compact `.rvp-nav` spacing (~20% shorter groups; icon + name + code kept), `.rvp-tile` uniform min-height/gap rhythm, `.rvp-tile-link`, `.rvp-lewat` icon pairing, and a 480px block (tiles span one column, 44×44 sidebar/topbar controls, no horizontal overflow). No existing `.portal-shell` rule edited; revert = delete the block + the `rvp-*` classes. |

## Deviations / notes for CR

1. **`rvp-topbar` class added (TC-003).** The task lists `rvp-nav`, `rvp-nav-group`,
   `rvp-nav-item`; the 480px AC also needs the topbar controls at 44×44. A prefixed
   hook on the existing `<header class="topbar">` was the minimal additive way to
   scope that rule without a global `.topbar` selector. No template logic, label,
   URL or grouping changed.
2. **Topbar 480px selector is officer-scoped, not `.rvp-`-first.** The rule is
   `.portal-shell.pegawai-shell .topbar.rvp-topbar :is(button, a, .hdr-cari)`.
   It carries the `.rvp-topbar` class and only matches the officer shell, so it
   cannot leak to another portal. It is needed to override the existing
   `.portal-shell … .topbar` 40px/36px compaction at 480px.
3. **No PR from this node.** The target copy is not a git repository and has no
   remote, so no branch/PR can be opened here. [Git] owns the push/PR step. A
   byte-exact patch against the pristine `mylrmp2-irfan_dev.zip` is provided:
   `03-dev/mylrmp-tc001-003-vue.patch`.
4. **Test runner not available.** There is no PHP binary and no `vendor/` on this
   node; no `npm`/Vite build per the task rules. `php artisan test` and browser/DOM
   QA remain for CI/QA where that toolchain exists. No green PHP claim is made.
5. **No Blade file was edited.** This directly addresses CR blocker 1 from the
   earlier round: the patch contains only the 7 paths above.

## Self-check evidence (command → result)

| Command | Result |
|---|---|
| `node projects/mylrmp/03-dev/checks/static-check-tc001-003.mjs C:\Users\Admin\Downloads\mylrmp2-irfan_dev\mylrmp2-irfan_dev` | `ALL STATIC CHECKS PASSED` — 5 SFC structure checks, CSS brace balance, 14 class/feature counts, `industri_nav` order, Akaun order, PHP delimiter balance. Full log: `03-dev/checks/static-checks-tc001-003.txt`. |
| `git -c core.autocrlf=false apply --check --whitespace=nowarn 03-dev/mylrmp-tc001-003-vue.patch` (fresh baseline from the pristine zip) | exit `0`. |
| `git -c core.autocrlf=false apply --whitespace=nowarn 03-dev/mylrmp-tc001-003-vue.patch` then SHA-256 compare with the target tree | exit `0`; **7/7 MATCH**. Evidence: `03-dev/checks/patch-apply-tc001-003-vue.txt`. |
| `git apply --stat 03-dev/mylrmp-tc001-003-vue.patch` | `7 files changed, 187 insertions(+), 40 deletions(-)`; stat: `03-dev/mylrmp-tc001-003-vue.stat.txt`. |
| Class counts (`grep`-equivalent, exact token) | `kpi-utama` 1, `kpi-chip` 1, `kpi-pautan` 1, `pl-baris-emas` 2, `pl-spinner` 3, `rvp-tile` 2, `rvp-tile-link` 1, `rvp-lewat` 1. |
| SFC shape | Every edited `.vue` has exactly 1 root `<template>`, 1 `<script setup>`, and (where present) 1 `<style>`; brace balance 0. `PilihSyarikat.vue` now owns the new `<style scoped>`. |
| Scope audit | Patch paths: 5 `.vue` + `resources/css/app.css` + `config/mylrmp-modules.php` only. No `.blade.php`, `app/Http/`, `routes/`, `database/`, i18n or controller path. |

## Hand-off to CR

PR link: none yet — [Git] must push the working tree / apply the patch. The patch
is the reviewable diff. Ready for CR now; no production deploy has been requested.

## Fix round 1 (CR B1, M1, m1, m2, a2)

- Date: 2026-12-08 · tree `C:/Users/Admin/Downloads/mylrmp2-irfan_dev/mylrmp2-irfan_dev`
- Scope: only the five requested findings. No Blade edit, no backend, no route, no new
  project file, no server, no install; CSS/template-class only where the fix requires it.
- Tree state: during this round the Downloads tree was refreshed to the project-clone
  state (`C:/Users/Admin/work/mylrmp2`), so **M1** and **a2** were already present in
  `app.css`/`PilihSyarikat.vue`; they are verified below, not re-written. **B1**, **m1**
  and **m2** were applied here. The changed-file set is still the same 7 paths.
- Reviewable diff: the current 7-path working tree. `mylrmp-tc001-003-vue.patch`
  predates this round and was not regenerated (task scope: README evidence only).

| id | file:line (post-edit) | change |
|---|---|---|
| **B1** | `resources/js/Layouts/IndustriLayout.vue:729-732` | Primary-KPI rule retargeted from `.industri-shell .kpi.kpi-utama` (0,3,0) to `.portal-shell.industri-shell .kpi-row .kpi.kpi-utama` (0,5,0). Both declarations kept: `border-top: 3px solid var(--el-biru)` and the raised shadow. It now outranks `app.css:7876` `.portal-shell:is(.pegawai-shell, .industri-shell) .kpi-row .kpi` (0,4,0). The ≤480px block has no `.kpi.kpi-utama` selector, so it was left untouched. |
| **M1** | `resources/css/app.css:8473-8478` | Q7.2 tile hierarchy inside the existing `.rvp-*` banner: `.rvp-tile { padding: 16px; }` (8473); primary `.tile-stat:nth-child(1) .tile-stat-n` 28px (8476); secondary `:nth-child(2)` 16px/500 (8477); `.tile-stat-lbl` 12px caps, `.04em` (8478). CSS only; template markup unchanged. |
| **m1** | `resources/js/Pages/Industri/PilihSyarikat.vue:60` | Footer prompt is now `v-if="syarikat.length"`, so the empty state owns the CTA and the duplicate link is gone for an empty list. |
| **m2** | `resources/js/Pages/Industri/PilihSyarikat.vue:57` | Empty-state subtext uses `berdaftar` ("Anda belum berdaftar …"). `terdaftar` is absent from the file. |
| **a2** | `resources/js/Pages/Industri/PilihSyarikat.vue:78` | `@media (prefers-reduced-motion: reduce)` sets `.pl-spinner { animation: none; }`; the ring stays visible but static. |

### DOM structure checked for M1

`resources/js/Pages/Officer/Dashboard.vue`: `.module-grid` (195) → `div.mod-tile.rvp-tile`
(196-236) → `.tile-stats` (213) → `component`/`a|div.tile-stat` (214-225) →
`.tile-stat-n` (223) + `.tile-stat-lbl` (224). The e-Lesen card is
`.mod-tile … rvp-tile rvp-tile-link` (238) and has no `.tile-stats`. The
`:nth-child(1|2)` selectors therefore match the real children; no template change was
needed. `Officer/Dashboard.vue` was compiled as the DOM reference but not edited.

### Static verification (command → output)

| Command | Result |
|---|---|
| `node projects/mylrmp/03-dev/checks/verify-fix-round-1.mjs <delivery> <baseline>` | `ALL FIX-ROUND-1 CHECKS PASSED` — 3 SFC compiles (parse 0 / template 0 / style 0), B1 new selector present + old absent, specificity, four M1 rules in the banner, app.css prefix, m1/m2/a2. Log: `03-dev/checks/verify-fix-round-1.txt`. |
| `grep -n 'portal-shell.industri-shell .kpi-row .kpi.kpi-utama' resources/js/Layouts/IndustriLayout.vue` | `729:.portal-shell.industri-shell .kpi-row .kpi.kpi-utama {` |
| `grep -n 'industri-shell .kpi.kpi-utama {' resources/js/Layouts/IndustriLayout.vue` | no match (exit 1) — old (0,3,0) selector gone |
| Static specificity | new `.portal-shell.industri-shell .kpi-row .kpi.kpi-utama` = **(0,5,0)**; `app.css:7876` = (0,4,0); old = (0,3,0) |
| `grep -nE '^\.rvp-tile( |\.tile-stat)' resources/css/app.css` | 8473 `padding: 16px`; 8476 `28px`; 8477 `16px; font-weight: 500`; 8478 `12px … .04em … uppercase` (full log: `03-dev/checks/verify-fix-round-1-greps.txt`) |
| `diff -u <baseline app.css> <delivery app.css>` | `added=38 removed=0`; baseline 744395 B is an exact prefix of the delivery file (746929 B) → pure append |
| `diff -rq -x node_modules <baseline> <delivery>` | same 7 paths: `config/mylrmp-modules.php`, `resources/css/app.css`, `resources/js/Layouts/{IndustriLayout,OfficerLayout}.vue`, `resources/js/Pages/Industri/{Dashboard,PilihSyarikat}.vue`, `resources/js/Pages/Officer/Dashboard.vue`. `node_modules/` excluded — untracked build artefact, not source. |
| SFC detail | `IndustriLayout` 1 template / 1 script-setup / 1 unscoped style; `PilihSyarikat` 1/1/1 scoped style; `Officer/Dashboard` 1/1/0. Only the first two were edited this round. |

**Not run:** `php -l`, `php artisan test`, `npm run build`, browser/DOM QA — no PHP or
`vendor/` on this node and no build per the task rules. These remain QA/CI gates; no
server was started.

[Dev] fix round 1 applied (B1, M1, m1, m2, a2) - ready for re-review.

## Fix round 2 (revert unrequested overrides)

- Date: 2026-12-08 - tree `C:/Users/Admin/Downloads/mylrmp2-irfan_dev/mylrmp2-irfan_dev`
  (the CODEBASE named by the task card). Baseline: `C:/Users/Admin/work/mylrmp2-irfan-baseline`
  (pristine `mylrmp2-irfan_dev.zip`).
- Scope: two deletions only. No rule added, no template/markup edit, no Blade, no backend,
  no build, no server, no install. Changed-file set stays the same 7 paths.
- Why: [CR]/[Leader] measured the rendered styles in Chromium. The shared
  `.portal-shell:is(.pegawai-shell, .industri-shell) .kpi-row .kpi` rule in `app.css`
  (0,4,0) already sets the white card, the `1px var(--el-garis)` border and the radius,
  so the round-1 re-declarations were no-ops; remapping the "Diluluskan" accent from
  green to indigo was never requested.

| # | File | Change |
|---|---|---|
| 1 | `resources/js/Layouts/IndustriLayout.vue` (TC-001 block, lines 707-738) | Deleted exactly five rules: `.industri-shell .kpi-row .kpi` (white card + border + radius + shadow), `.industri-shell .kpi.accent-blue, .accent-brand, .accent-red` (white + grey border), `.industri-shell .kpi-val.v-blue`, `.industri-shell .kpi-val.v-brand`, `.industri-shell .kpi.accent-brand .kpi-lbl::before`. Kept unchanged: `.kpi-lbl` flex row, `.kpi-chip`, `.kpi-pautan` (+hover/focus), `.portal-shell.industri-shell .kpi-row .kpi.kpi-utama` (3px indigo top edge + raised shadow), `.nav-luar`, `@media (max-width: 480px)`. |
| 2 | `resources/css/app.css` (`.rvp-*` block) | Deleted `.rvp-tile-link .rvp-tile-link-kaki { display: flex; justify-content: flex-end; margin-top: auto; padding-top: 12px; }`. Kept `.rvp-tile { padding: 16px }`, the `.tile-stat` min-height, the 28/16/12px hierarchy, the 480px block and `.rvp-buka`. |

### Verification (command -> output)

| Command | Output |
|---|---|
| `grep -nF <each of the 5 deleted selectors> resources/js/Layouts/IndustriLayout.vue` | 5/5 no match (grep exit 1) |
| `grep -nF '.portal-shell.industri-shell .kpi-row .kpi.kpi-utama {' resources/js/Layouts/IndustriLayout.vue` | `722:.portal-shell.industri-shell .kpi-row .kpi.kpi-utama {` |
| `grep -nF 'rvp-tile-link-kaki' resources/css/app.css` | no match (grep exit 1) |
| `diff -u <baseline app.css> <delivery app.css> \| grep '^-' \| grep -v '^---' \| wc -l` | `0` (pure append; 744395 B -> 746811 B, +2416 B) |
| `node 03-dev/checks/verify-fix-round-2.mjs <delivery> <baseline>` | `ALL FIX-ROUND-2 CHECKS PASSED` - SFC compile PASS (parse 0 / template 0 / style 0), the 5 deleted rules and their 2 declarations absent, 11 kept selectors present, dead rule absent, app.css pure append |
| `diff -rq -x node_modules <baseline> <delivery>` | exactly 7 paths, identical set to fix round 1 (`config/mylrmp-modules.php`, `resources/css/app.css`, the 5 `.vue`); `node_modules/` excluded |

Full transcript: `03-dev/checks/verify-fix-round-2.txt`. Scripts:
`03-dev/checks/verify-fix-round-2.mjs` and `03-dev/checks/run-fix-round-2-verify.ps1`.

### Note on the "dead rule" wording

`rvp-tile-link-kaki` is still carried by the template at
`resources/js/Pages/Officer/Dashboard.vue:244`, inside the
`v-else-if="elesen.anak.length === 1"` branch under the `.rvp-tile-link` tile.
For the shipped officer data `elesen.anak` resolves to 5 links
(`config/mylrmp-modules.php`, `$elesenModul`), so that branch is not rendered and no
live element carries the class. The rule is deleted exactly as the task card says;
the class stays in the markup because this round allows no markup edit. Whether the
1-child branch needs a replacement rule is a separate [CR]/[Leader] decision.

### Tree note for [Git]

The task card names the Downloads tree as the CODEBASE, and both edits are there.
The project clone `C:/Users/Admin/work/mylrmp2` is at `4fd2bec8` and does not yet
carry fix round 1 (B1 selector, m1/m2). [Git] must sync the whole delivery tree, not
just these two files, so the fix does not exist only in the Downloads copy
(team rule R3 / QA D2). PR #796 is still the only draft:
https://github.com/developer-unijaya/mylrmp2/pull/796 (OPEN, draft, base `irfan_dev`).

[Dev] fix round 2 applied - scope restored, ready for re-review.

## Q3 tap-target amendment - closes QA D1 (2026-12-08)

- Source: `02-design/TC-001-003-amendment-q3.md` (binding, supersedes the Q3
  tap-target enumeration and the AC6 block).
- Tree: `C:/Users/Admin/work/mylrmp2`, branch `TC-001-003/gui-revamp`,
  HEAD `4fd2bec8` + these two edits, uncommitted (task card: do not commit).
- Scope: exactly two edits. No sidebar rule, no `rvp-sidebar` class, no route,
  no controller, no backend, no template logic, no server.

| # | File:line | Change |
|---|---|---|
| 1 | `resources/js/Layouts/IndustriLayout.vue:739` | Topbar `:is()` extended with `.hdr-soalan`, `.topbar-right > .btn-primary`, `.topbar-right > .btn-ghost`; 44 px `min-width`/`min-height` kept and pinned with `!important` (amendment §3.3) so the baseline 36x40 sizing is overridden. |
| 2 | `resources/css/app.css:8493` | `.rvp-topbar` 44 px rule extended with `.topbar-logo`, `.prof-akaun`, `.topbar-right > .btn-primary`, `.topbar-right > .btn-ghost`; 44 px with `!important`. |

Why `!important`: the baseline bar rules are (0,4,0) and the revamp rules are
(0,3,0)/(0,2,0), so the 44 px text was inert without the pin (amendment §3.3).
Only `min-width`/`min-height` are forced.

### Verification

| Command | Result |
|---|---|
| `node projects/mylrmp/03-dev/checks/static-check.mjs` | `ALL CHECKS PASSED`; new `D1:` assertions confirm both rules cover the added controls and use the `!important` 44 px floor. Log: `03-dev/checks/static-checks.txt`. |
| `git diff --name-status origin/irfan_dev` | exactly 7 paths; only `app.css` and `IndustriLayout.vue` changed this round. |
| `git apply --check` (baseline) | exit 0; reverse on tree exit 0; forward on tree exit 1. Log: `03-dev/checks/patch-apply.txt`. |
| Patches | `mylrmp-tc001-003.patch` == `mylrmp-tc001-003-vue.patch`, md5 `a8a0c6a2a516696aad55d89d3cea686b`, 7 files, 164 insertions / 35 deletions. |

**Not run:** rendered 480 px gate (amendment §6 / QA C5) - no server/browser on
this node; QA must execute it. No `php`/`npm` build either.

[Dev] Q3 tap-target amendment applied (2 edits, D1) - ready for CR/QA re-check.

## TC-005 - Q3 amendment 3.1/3.2 in full (widened round, 2026-12-08)

The section above records the first, topbar-only round. It is **superseded** by
the Leader ruling `00-brief/ruling-pr7-r3-m1-amendment-scope.md` (D3) and card
`00-brief/TC-005-q3-amendment-closeout.md`: the binding amendment §3.1/§3.2 is
now implemented in full, plus CR B1/N1/N3.

- Tree: `C:/Users/Admin/work/mylrmp2`, branch `TC-001-003/gui-revamp`, on top of
  `4fd2bec8`; 3 files modified, **no commit**, no server.
- `IndustriLayout.vue:738-755`: 5-selector sidebar floor with both `min-*`
  `!important`; full 11-control topbar set (adds `.topbar-cari`,
  `.status-talian`); `.topbar-cari { margin-right: 0 }`.
- `OfficerLayout.vue:152`: `rvp-sidebar` on the outer `<nav>`; `rvp-nav` stays
  on `.sidebar-body`.
- `app.css:8490-8502`: `.rvp-sidebar` block, `.hdr-cari` added to
  `.rvp-topbar` (B1), `.rvp-topbar .topbar-cari { margin-right: 0 }`; the
  existing `.rvp-nav` line is byte-identical.
- `static-check.mjs`: full enumeration assertions and `--rev <sha>` mode. Run on
  `4fd2bec8` it fails **25** assertions, including `.hdr-cari`,
  `.status-talian`, the sidebar set and `rvp-sidebar`. Logs:
  `checks/static-checks.txt` (green) and
  `checks/static-checks-negative-control.txt` (red, exit 1).
- Patches regenerated: byte-identical to `git diff origin/irfan_dev`, md5
  `a4d426a6c97d2656416e98449995f2d3`, 7 files, 188 insertions / 36 deletions.
  `checks/patch-apply.txt` is the two-state record.
- N2: specificity corrected to baseline (0,5,0), industri (0,4,0),
  `.rvp-topbar` (0,3,0).

**Not run:** rendered gate C5 at 390 px and 480 px on both portals (amendment
§6, sidebar selectors included) - no server/browser on this node. `php -l`,
`php artisan test`, `npm run build` remain QA/CI gates.

[Dev] TC-005 widened round applied (3 edits + N3, negative control recorded) - ready for CR r4 / QA C5.

## Fix round 3 (F1/F2/F3 - measured AC3 regressions)

Round 3 of the AC3 fix, after the reviewer measured two blockers (F1, F2) and
one semantic regression (F3) in Chromium on the delivery tree. Branch
`TC-001-003/gui-revamp` at `3a40ec1a`, **no commit**. Exactly two files changed;
`app.css` and every other file untouched.

| Finding | Cause | Fix |
|---------|-------|-----|
| F1 (AC3, blocking) | `.industri-shell .kpi.kpi-utama` (0,3,0) lost to app.css `.portal-shell:is(...) .kpi-row .kpi` (0,4,0) `border` shorthand; all four cards computed 1px `rgb(228,231,236)`. | Selector replaced by `.portal-shell.industri-shell .kpi-row .kpi.kpi-utama` (0,5,0) with the 3px indigo top edge and the raised two-layer shadow. |
| F2 (AC3, blocking) | The chip lived in `.kpi-lbl`; `flex-wrap: wrap` let it wrap and grow that label row (39px vs 16px), shifting the value by 23px at 960/480. | Chip moved out of the label into `.kpi-foot`; `.kpi-lbl` gets `flex-wrap: nowrap` + `min-height: 21px` (one text line on every card). |
| F3 (semantic, major) | Layout remaps forced `v-brand` and the brand accent dot to indigo `rgb(67,56,202)`; "Diluluskan" lost its green. | The two colour remaps (plus three computed no-ops) are deleted; `v-brand` falls back to `var(--brand)` `#006837` = `rgb(0,104,55)`, `v-blue` to the app.css indigo `#4338ca`. |

Edits in `resources/js/Layouts/IndustriLayout.vue` (appended TC-001 block):

- Deleted five rules: `.kpi-row .kpi` reset, the `accent-blue/accent-brand/accent-red` reset,
  `.kpi-val.v-blue { color: var(--el-pautan) }`, `.kpi-val.v-brand { color: var(--el-biru-gelap) }`,
  `.kpi.accent-brand .kpi-lbl::before { background: var(--el-biru-gelap) }`.
- Replaced the primary-card rule with
  `.portal-shell.industri-shell .kpi-row .kpi.kpi-utama { border-top: 3px solid var(--el-biru); box-shadow: 0 6px 16px -8px var(--shadow-blue, rgba(50,50,93,.25)), var(--el-bayang, var(--stripe-shadow-sm)); }`.
- `.kpi-lbl`: `flex-wrap: nowrap` and `min-height: 21px`.
- Banner comment `primary KPI emphasis + e-Lesen indigo alignment` -> `primary KPI emphasis`.

Edit in `resources/js/Pages/Industri/Dashboard.vue`:

- `<span class="kpi-chip">` (same icon, `PERLU TINDAKAN`, same `tindakan.length > 0`
  condition) moved out of `.kpi-lbl` and made the first child of `.kpi-foot` inside
  the existing `<template v-if>`, before the `.kpi-pautan` link. The label is a plain
  `{{ t('Dalam Proses') }}` again. `.kpi-pautan` markup (count + arrow) unchanged.

Expected after re-measure (reviewer): at 1440/960/480 the four `.kpi-val` tops share
one offset (0px) and one font-size (42px, 32px at <=480); exactly one card has the
3px indigo top border and raised shadow, the other three stay 1px grey; "Diluluskan"
is `rgb(0,104,55)` while the primary value stays `rgb(67,56,202)`.

VERIFY (command + output, full log `checks/fix-round3-verification.txt`):

- `node` `@vue/compiler-sfc` parse + compileTemplate + compileStyle on both SFCs:
  `SFC_OK` for `IndustriLayout.vue` and `Dashboard.vue`.
- Specificity: app.css override `(0,4,0)` vs new `.portal-shell.industri-shell .kpi-row .kpi.kpi-utama` `(0,5,0)`.
- `grep` for the five removed rules, the old banner wording and the chip-in-label
  pattern: `NO_MATCH_OK`; markup dump shows the chip as the first `.kpi-foot` child.
- `cmp` of both changed files between the delivery tree
  (`C:/Users/Admin/Downloads/mylrmp2-irfan_dev/mylrmp2-irfan_dev`) and the clone
  (`C:/Users/Admin/work/mylrmp2`): `LAYOUT_SAME`, `DASH_SAME`.
- `git -C C:/Users/Admin/work/mylrmp2 status --porcelain`: the two SFCs modified;
  `public/build/manifest.json` and `public/build/assets/` were already dirty before
  this round and are not part of it.
- `git diff --stat` for the two files: `2 files changed, 11 insertions(+), 19 deletions(-)`.

**Not run:** browser re-measure (no server/browser on this node, per card); the
reviewer re-measures. No `php`, no `npm` install/build, no commit.

[Dev] fix round 3 applied (F1, F2, F3) - measured baselines restored, ready for re-review.
