# TC-001..TC-004 · QA report — PR #796 GUI revamp — **Revision 3** (rendered AC3 re-audit)

- Role: [QA] · 2026-12-08 · node `workforce-win11`
- **Revision 3 supersedes Revision 2 (14:17).** Trigger: [Dev] fix rounds 3 and 4 after the
  rendered audit's two AC3 findings, re-measured here.
- Delivery tree: `C:/Users/Admin/Downloads/mylrmp2-irfan_dev/mylrmp2-irfan_dev`, byte-identical
  to the clone `C:/Users/Admin/work/mylrmp2` on all 7 delivered files. Branch
  `TC-001-003/gui-revamp`, HEAD **`88b150a4`** (parent `a93306ba`: rounds 3+4; parent `3a40ec1a`).
  `88b150a4` changes `public/build` only — `git diff a93306ba 88b150a4 -- resources/ config/` = 0
  paths — so the source bytes measured here are the shipped bytes.
- **The PR was open and draft when this audit began and was merged into `irfan_dev` during it:**
  PR #796 `state: MERGED`, `mergedAt 2026-12-08T07:45:47Z`, merge commit `88b150a4`,
  `origin/irfan_dev == origin/TC-001-003/gui-revamp == 88b150a4`. The AC3 defect below is
  therefore on `irfan_dev`, not only on a draft branch. Escalated to the group + @devops.
- Baseline for the scope check: `C:/Users/Admin/AppData/Local/Temp/pristine/mylrmp2-irfan_dev`
  (the pre-revamp `irfan_dev` `64c153fa`), because `origin/irfan_dev` now contains the change set.
- Inputs: `01-spec/TC-00{1,2,3}-acceptance.md`, `02-design/TC-001-003-amendment-q3.md`,
  `00-brief/ruling-pr7-r3-m1-amendment-scope.md`, `04-cr/pr-7-review-r4.md`,
  `04-cr/pr-7-review-r5.md` (APPROVE, F1/F2/F3), `03-dev/README.md` (fix rounds 3+4),
  `03-dev/changeset.md` (stale, see N-5).
- QA wrote only under `projects/mylrmp/05-qa/`. No server, no `php`, no `npm` build, no auth.
  The browser evidence is a **static harness** (Chromium, real `app.css` + the real
  `IndustriLayout.vue` `<style>` block and markup shape), not the running application.

## Change log (Rev 2 → Rev 3)

1. **TC-001 AC3: CONDITION → FAIL.** Measured in Chromium at 1440/960/480. 1440 and 480 pass;
   **960 fails**: unequal card widths and value rows 11px apart. New blocker **D3**, with the
   numbers, root cause and the reason Rev 2 missed it (§2).
2. **TC-001 AC6 / TC-003 AC6 re-verified PASS (static)** after rounds 3-4; the Q3 amendment
   enumeration is intact (11/11 + 5/5 industri, 12/12 + 5/5 officer) (§3).
3. **Scope re-run:** exactly 7 paths vs baseline, 0 Blade, `app.css` pure append, official tree ==
   clone. **Vue SFC compile 5/5 PASS** with `@vue/compiler-sfc` 3.5.40 (§4).
4. **D1 stays closed; D2 stays closed as a method.** The D2 artefacts are now stale after rounds
   3-4 (`changeset.md` hashes/lines and both patch files describe the pre-round tree) — **N-5**,
   documentation only (§5).
5. **Chip moved to `.kpi-foot`:** no new blocking defect, no aria regression; two observations
   (footer squeeze at 960, 36px link hit area at 480) (§6).
6. **Verdict: FAIL — sign-off withheld.** 17 PASS (static) · 6 CONDITION · 1 FAIL · 0 OPEN.

## VERDICT: **FAIL — TC-001 AC3 does not hold at 960px; sign-off withheld**

The two defects the rendered audit found (F1 border specificity, F2 chip baseline shift) are
fixed: at 1440 and 480 the four `.kpi-val` rows share one offset and one size, the primary card
carries the only indigo 3px edge, and "Diluluskan" is green again. **At 960 the criteria it is
graded against — "equal width/height, aligned baselines" — demonstrably fail:**

| width | card widths (px) | `.kpi-lbl` heights | `.kpi-val` top (px) | offset from card top | value size | AC3 |
|---|---|---|---|---|---|---|
| 1440 | 265.50 × 4 | 21, 21, 21, 21 | 98, 98, 98, 98 | **58, 58, 58, 58** | 42px | **PASS** |
| 960 | **147.52 / 144.13 / 149.33 / 141.03** | **32, 32**, 21, 21 | **101, 101**, 90, 90 | **69, 69, 58, 58** | 42px | **FAIL** |
| 480 | 211 × 4 | 21, 21, 21, 21 | 80, 80 / 257, 257 | **52 × 4** | 32px | **PASS** |

- Colours are correct at all three widths: primary value `rgb(67, 56, 202)`, "Diluluskan"
  `rgb(0, 104, 55)`, primary card `border-top: 3px solid rgb(79, 70, 229)`.
- No horizontal overflow: `documentElement.scrollWidth == clientWidth` at 1440/960/480.
- Evidence: `evidence/rev3-kpi-measure.json` (raw), `rev3-kpi-measure.txt` (table),
  `rev3-kpi-1440.png`, `rev3-kpi-960.png`, `rev3-kpi-480.png`, `rev3-analysis.txt`.

## 1. What fix rounds 3-4 fixed (verified)

| Finding | Fix in the tree | QA re-measure |
|---|---|---|
| F1 (blocking) — primary 3px top edge lost to the `app.css` `border` shorthand (0,4,0) | Selector raised to `.portal-shell.industri-shell .kpi-row .kpi.kpi-utama` (0,5,0) + `border-top-width`/`border-top-color` split (`IndustriLayout.vue:723-730`) | Primary computes `3px solid rgb(79,70,229)`; other three compute `3px solid rgba(0,0,0,0)`; the 2px border-box shift is gone (all offsets 58 at 1440, 52 at 480) |
| F2 (blocking) — chip in `.kpi-lbl` pushed the primary value down 23px at 960/480 | Chip moved to the first child of `.kpi-foot` (`Dashboard.vue:157-175`); `.kpi-lbl` `flex-wrap: nowrap` + `min-height: 21px` (`IndustriLayout.vue:713`) | No chip in a label; at 960/480 the primary label height equals the other labels (21px where the text fits); no 23px shift remains |
| F3 (semantic) — "Diluluskan" and the brand dot remapped to indigo | The two remaps and three no-op rules deleted | "Diluluskan" value computes `rgb(0,104,55)`; primary stays `rgb(67,56,202)` |

## 2. D3 — TC-001 AC3 fails at 960px (blocking, on `irfan_dev`)

**Root cause.** The KPI 2-column rule and the sidebar drawer rule share the same boundary, and it
is on the wrong side of 960:

- `IndustriLayout.vue:507` — `.industri-shell .kpi-row { display:grid; grid-template-columns: repeat(4,1fr); }`
- `IndustriLayout.vue:695` — `@media (max-width: 959px)` switches to 2 columns.
- `app.css:867` — `@media (max-width: 959px)` is also where `.sidebar` becomes an off-canvas drawer.

At **960**: `matchMedia('(max-width:959px)')` is false, so the sidebar **stays in flow** (measured
248px) **and** the KPI row stays at **4 columns**. `main-content` is 712px; padding 32/36 leaves a
630px row. `repeat(4,1fr)` is `minmax(auto,1fr)`, so the auto minimum is each card's min-content
width — the four tracks come out unequal (147.52 / 144.13 / 149.33 / 141.03) rather than 4 × 157.5.

Card content is then 101.52px (card 1) and 98.13px (card 2). The label "JUMLAH PERMOHONAN" at
12.5px/700/1px letter-spacing measures **163.58px**; "DALAM PROSES" plus the 8px dot also exceeds
the card. Both wrap to two lines: the label box grows 21px → 32px. `.kpi-lbl { min-height: 21px }`
is a floor, not a cap, so the value row moves down 11px. Cards 1/2 values sit at y=101, cards 3/4 at
y=90 — offset 69 vs 58. The same squeeze wraps the primary footer to 89px (chip 30px, link 54px).

**Why Revision 2 missed it.** Rev 2 graded AC3 `CONDITION` from source only and deferred the
rendered check to C5. The rendered audits that followed — the earlier one and **CR R5's own
re-measure** — used a harness without the shell: `%TEMP%/kpi-harness/r5-notrans.html` is
`.portal-shell > .main > .kpi-row` and contains **no `.sidebar` and no `.main-content`** (0
occurrences of either). Its card widths are therefore `341.5px` at 1440 and `221.5px` at 960
(`04-cr/pr-7-review-r5.md:59`); the delivered shell computes `265.5px` and `141-149px` at the same
viewports. At 221.5px the 163.58px label fits on one line, so R5 measured `58/58/58/58` at 960 and
declared F2 closed. The real 960 shell keeps the 242px sidebar in flow (the drawer rule ends at
959) and has a 4px `main-content` scrollbar, leaving 101-103px of card content. The residual label
wrap is only visible when the measurement reproduces the shell, not just the KPI row. That is the
gap in Rev 2's method, and it is why Rev 3 rebuilds the harness with the sidebar, `body{margin:0}`,
the real `main-content` padding and a tall filler that forces the scrollbar. CR R5's APPROVE is
valid for F1/F2/F3 as measured; it does not cover D3.

**Blast radius.** 960 is exactly the breakpoint edge; the 4-column layout with a 242px sidebar
persists upward until the cards can hold a 163.58px label (roughly ≥1076px viewport). A 1024px
measurement in the same harness shows the same failure (offsets 69 vs 58, label heights 32/21), so
1024-1075 laptop/tablet widths are affected too. 1280 and 1440 pass.

**Remedy (Dev/Design; QA does not prescribe the design choice):**

- **(a, smallest)** move the KPI 2-column breakpoint from `max-width: 959px` to `max-width: 1023px`
  — it then matches the sidebar drawer boundary and the officer shell's 1023 breakpoints, and the
  89px footer squeeze disappears with it; or
- **(b)** reserve two label lines for every card in the affected band
  (`.kpi-lbl { min-height: 32px }` inside a 960-1075 media query); or
- **(c)** `repeat(4, minmax(0, 1fr))` **plus** a label that cannot wrap (`nowrap` + ellipsis).
  Equal tracks alone do not fix the wrap or the 11px shift.

Re-measure 1440 / 960 / 480 and the 1024-1280 band after the fix. AC3's "values equal to the
controller props" clause is unchanged by this report (bindings `total`, `dalamProses`, `approved`,
`rejected` are untouched); the row fails on geometry regardless.

## 3. TC-001 AC6 / TC-003 AC6 — PASS (static), re-verified after rounds 3-4

Rounds 3-4 touch only the TC-001 KPI block (`IndustriLayout.vue` hunks `@@ -704,20 +704,13 @@`
and `@@ -725,8 +718,16 @@`) and `Dashboard.vue`; the AC6 rules are untouched. Independent
brace-matching parse of the delivered files:

| Block | n | missing / extra / dup | min-width 44 `!important` | min-height 44 `!important` |
|---|---|---|---|---|
| industri sidebar `IndustriLayout.vue:739-744` | 5 | none | yes | yes |
| industri topbar `IndustriLayout.vue:747-754` | 11 | none | yes | yes |
| officer sidebar `app.css:8490-8496` | 5 | none | yes | yes |
| officer topbar `app.css:8500` | 12 | none | yes | yes |

- Only `min-width`/`min-height` are forced (8 `!important` declarations across the four rules);
  no colour, type, padding or layout property is forced.
- `.rvp-sidebar` is on the officer `<nav class="sidebar rvp-sidebar">` (`OfficerLayout.vue:152`);
  `.rvp-topbar` on the officer `<header class="topbar rvp-topbar">`.
- Evidence: `evidence/rev3-ac6-audit.txt`.

## 4. Scope, additivity, provenance — PASS

- `diff -rq -x node_modules -x .git` baseline vs delivery = **exactly 7 paths**; **0 Blade**;
  no `app/`, `routes/`, `database/`, `resources/views/` path.
- `app.css`: baseline 744,395 bytes → delivery 747,503 bytes (+3,108); the delivery prefix is
  byte-identical to the baseline (`True`) and the append starts at the TC-003 `.rvp-*` banner —
  **pure append**, 49 insertions / 0 deletions.
- Official tree == git clone (`cmp`) for all 7 delivered files: **SAME ×7**.
- 7 files vs `64c153fa`: **186 insertions / 35 deletions** (24/22, 49/0, 57/3, 3/3, 13/2, 31/2, 9/3).
- Vue SFC compile, `@vue/compiler-sfc` 3.5.40, parse + `compileScript` + `compileTemplate` +
  `compileStyle`: **PASS 5/5** (`IndustriLayout`, `OfficerLayout`, `Industri/Dashboard`,
  `PilihSyarikat`, `Officer/Dashboard`). Evidence: `evidence/rev3-sfc.txt`.
- PR #796 is **MERGED** (`88b150a4`, 07:45:47Z); the AC3 defect is on `irfan_dev`.
- Evidence: `evidence/rev3-scope.txt`.

## 5. Provenance residue — D2 closed as a method, artefacts stale (N-5)

The D2 conclusion (patches generated from `git diff`, not hand-edited) still holds, but rounds 3-4
changed two files after `changeset.md` was generated at 14:06, so the artefacts no longer describe
the delivered tree:

| file | current sha256 prefix / lines | changeset.md |
|---|---|---|
| `IndustriLayout.vue` | `a02131d6` / 758 | `43a65e8e` / 757 — **stale** |
| `Industri/Dashboard.vue` | `22ee04dc` / 251 | `77f8d6b0` / 253 — **stale** |

The other five hashes match. The two `*.patch` files and the 188/36 stat are also pre-round-3.
**Documentation only** — the delivered bytes are the tree measured here. [Dev] should regenerate
`changeset.md` + both patches from `64c153fa..88b150a4`; **[Git] must not quote the stale
hashes/stat in the PR body or a release note.**

## 6. New defect check — chip moved to `.kpi-foot` — PASS with observations

- **No aria regression.** The chip is a `<span class="kpi-chip">` whose icon is `aria-hidden` and
  whose text "PERLU TINDAKAN" is exposed; the link keeps its text and its arrow icon is
  `aria-hidden`. Reading order is chip → link, which reads correctly.
- **Footer wrap at 480:** footer 56px; chip 15px on its own line, link 36px (two lines) below.
  No overflow. Acceptable.
- **Footer at 960:** chip 30px (wraps "PERLU / TINDAKAN") and link 54px (three lines), footer 89px.
  This is a symptom of the same 4-column squeeze as D3 and clears when the breakpoint is fixed.
- **N-4 (observation, not an AC6 failure):** `.kpi-pautan` is 36px high at 480 and 18px at 1440.
  AC6's scope is the sidebar and topbar only, so this is out of scope; but it is the card's only
  new interactive control and a 44px floor would match the amendment's intent. Design call.

## 7. Acceptance matrix (24 ACs: 17 PASS static · 6 CONDITION · 1 FAIL · 0 OPEN)

| Task | AC | Verdict | Evidence (Rev 3 unless stated) |
|---|---|---|---|
| TC-001 | AC1 nav completeness | **PASS (static)** | Rev 2 §3: 473/473 normalised lines, keys 10/10, labels 56/56, 25 gates, 38 tuples, Design Q2 order. `evidence/nav-audit.txt` |
| TC-001 | AC2 active state | CONDITION (C5) | Nav template untouched; per-route proof needs the app |
| TC-001 | **AC3 KPI cards** | **FAIL** | §2: 960px widths 147.52/144.13/149.33/141.03, label wrap 21→32, offsets 69/69/58/58. 1440 and 480 pass. `rev3-kpi-*` |
| TC-001 | AC4 no content removed | CONDITION (C5) | Only card 2 label/footer changed; presence per fixture is a DOM check |
| TC-001 | AC5 mobile | CONDITION (C5) | Source: 2 columns ≤959, `minmax(0,1fr)`; the 480 harness shows 2 × 211 and no h-scroll. Drawer + real staging still C5 |
| TC-001 | AC6 touch targets | **PASS (static)** | §3: 11/11 topbar + 5/5 sidebar, both `min-*` 44px `!important` |
| TC-001 | AC7 backend untouched | **PASS (static)** | 0 paths under `app/Http`, `routes/`, `database/`; `industri_nav` only. PHP suite C1 |
| TC-001 | AC8 process | **PASS** | CR r5 APPROVE on file (F1/F2/F3); D3 was measured after it; this report is pass/fail per AC |
| TC-002 | AC1 listing completeness | **PASS (static)** | Row template + `Sedang digunakan` pill unchanged; additive `pl-baris-emas` |
| TC-002 | AC2 selection affordance | **PASS (static)** | One button per row, disabled while posting, spinner on the clicked row; observed state is C5 |
| TC-002 | AC3 selection e2e | CONDITION (C5) | POST + redirect + flash need the app |
| TC-002 | AC4 sidebar matches nav model | **PASS (static)** | Shared nav model; no item added for `pilih-syarikat` |
| TC-002 | AC5 mobile | CONDITION (C5) | Stacked rows, full-width 44px buttons, transparent 3px current-row border; `scrollWidth` on staging is C5 |
| TC-002 | AC6 backend untouched | **PASS (static)** | No `app/`, `routes/`, `database/` path. PHP suite C1 |
| TC-002 | AC7 process | **PASS** | as above |
| TC-003 | AC1 sidebar completeness | **PASS (static)** | One additive class `rvp-sidebar`; no item/label/url removed |
| TC-003 | AC2 grouping semantics | **PASS (static)** | `Kerja saya` / `Untuk rujukan` and the `baca` predicate untouched |
| TC-003 | AC3 active state | CONDITION (C5) | `aria-current`/`active` bindings unchanged; per-route proof needs the app |
| TC-003 | AC4 KPI tiles | **PASS (static)** | `.rvp-tile` uniform 16px / 64px, primary 28px > secondary 16px, muted 0.35 baseline |
| TC-003 | AC5 no panel removed | **PASS (static)** | Only the e-Lesen tile M2 three-way branch changed |
| TC-003 | AC6 mobile | **PASS (static)** | §3: 12/12 topbar + 5/5 sidebar, both `min-*` 44px `!important`, `.rvp-sidebar` on the nav |
| TC-003 | AC7 backend & contract | **PASS (static)** | 7-path list has no backend path; `officerNav` producer untouched. PHP suite C1 |
| TC-003 | AC8 additive & reversible | **PASS (static)** | `app.css` append is one `.rvp-*` banner; revert = delete banner + 7 class attributes |
| TC-003 | AC9 process | **PASS** | as above |

## 8. Conditions — environment gates, not failures

| # | Gate | Why it cannot run here | What it would prove |
|---|---|---|---|
| C1 | `php -l config/mylrmp-modules.php`, `php artisan view:cache`, `php artisan test` | no PHP binary, no `vendor/` | TC-001 AC7, TC-002 AC6, TC-003 AC7 |
| C2 | `npm ci`, `npm run build` (`npx vue-tsc --noEmit` if wired) | no build run on this node (the `88b150a4` build is [Dev]'s artefact, not QA's) | bundle/type regressions; SFC compile is already PASS in §4 |
| C5 | Served-app audit: auth, `/industri`, `/industri/pilih-syarikat`, `/pegawai`; 480/390 tap-target DOM audit, `scrollWidth <= innerWidth`, active state, KPI values, TC-002 POST/redirect | QA's browser work here is a static harness; no server/auth on this node | AC6's own "0 violations in the DOM audit" clause and the 6 CONDITION rows |

C5's KPI-geometry slice **has now been executed** in the static harness (§2) — that is what
produced D3. The remaining C5 work is the real app, auth, routes and the full DOM audit.

## 9. Open items / hand-offs

1. **D3 (blocking, shipped): TC-001 AC3 at 960px.** Fix round 5 required. Candidate fixes in §2.
   On `irfan_dev` at `88b150a4`; QA sign-off withheld. Group + @devops alerted.
2. **N-5 (documentation):** `03-dev/changeset.md` and both patch files are stale after rounds 3-4;
   regenerate from `64c153fa..88b150a4` before quoting hashes/stat anywhere.
3. **N-4 (observation):** `.kpi-pautan` hit area 36px at 480 — out of AC6 scope; Design call.
4. **M3 (carried):** the `min-height: 44px !important` floor on `.sidebar-togol` overrides the
   48px footer row at ≤480 (industri only). AC6 requires ≥44, so it passes; confirm intent in C5.
5. **N-1 (observation):** cards 1/3/4 compute a 3px **transparent** top border (no 1px grey top
   hairline; the other three sides stay 1px `rgb(228,231,236)`). This is what round 4 delivered and
   it is what keeps the baselines equal. The task brief's "cards 1/3/4 1px" expectation does not
   match the rule; no action unless Design wants a hairline (then use an inset shadow, not a 1px
   border, or the 2px offset returns).
6. D1 (tap targets) and D2 (patch provenance) remain closed; no other blockers.

## 10. Evidence index (`projects/mylrmp/05-qa/evidence/`)

| File | Content |
|---|---|
| `rev3-kpi-measure.json` | Raw getBoundingClientRect/getComputedStyle output, 1440/960/480 (widths, heights, offsets, borders, colours, footer, chip, link) |
| `rev3-kpi-measure.txt` | Readable table + per-width verdict + border note |
| `rev3-kpi-1440.png`, `rev3-kpi-960.png`, `rev3-kpi-480.png` | Chromium screenshots of the harness at the three widths |
| `rev3-analysis.txt` | D3 root cause with source line references, why Rev 2 missed it, remedy options |
| `rev3-ac6-audit.txt` | Independent `:is()` parse of the four AC6 blocks, `!important` inventory, ancestry; scope re-run |
| `rev3-scope.txt` | 7-path diff, 0 Blade, `app.css` prefix equality, official==clone, git/PR state, hashes vs changeset |
| `rev3-sfc.txt` | `@vue/compiler-sfc` 3.5.40 parse/script/template/style results, 5/5 PASS |
| `rev3-harness.html`, `rev3-harness-build.py` | The exact harness and its generator (loads the delivery `app.css` + the real layout `<style>`) |
| `rev3-r5-harness.html` | CR R5's `r5-notrans.html` as measured (`.portal-shell > .main > .kpi-row`, no `.sidebar` / `.main-content`), kept to document the 960 gap |
| `TC-001-004-report-rev2.md` | The superseded Revision 2, kept for the audit trail |

## 11. Sign-off

```
[QA] Rev 3 - FAIL, sign-off withheld (TC-001 AC3 FAIL, 3 conditions).
     24 ACs: 17 PASS (static) · 6 CONDITION (C1 PHP, C2 build, C5 rendered) · 1 FAIL · 0 OPEN
     D3: at 960px the 242px in-flow sidebar + 4-column repeat(4,1fr) leave unequal tracks
         (147.52/144.13/149.33/141.03); card 1/2 labels wrap (21->32px) and their values
         sit 11px lower (offset 69 vs 58). 1440 and 480 pass (58/58/58/58; 52/52/52/52).
     State: PR #796 MERGED to irfan_dev at 07:45:47Z, merge commit 88b150a4.
     Fix round 5 required; re-measure 1440/960/480 + the 1024-1280 band.
     Signed: [QA] · 2026-12-08 · node workforce-win11 · static harness + source verification, no server run.
```
