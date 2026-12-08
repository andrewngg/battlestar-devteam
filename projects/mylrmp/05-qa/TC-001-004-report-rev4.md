# TC-001..TC-004 · QA report — PR #796 GUI revamp — **Revision 4** (D3 close-out, fix round 5)

- Role: [QA] · 2026-12-08 · node `workforce-win11`
- **Revision 4 supersedes Revision 3 (15:49), kept as `TC-001-004-report-rev3.md`.** Trigger: [Dev]
  fix round 5 — the 960-1100px 2-column band added after Rev 3's D3 finding.
- Delivery tree: `C:/Users/Admin/Downloads/mylrmp2-irfan_dev/mylrmp2-irfan_dev`, byte-identical
  (`cmp`) to the clone `C:/Users/Admin/work/mylrmp2` **working tree** on all 7 delivered files.
  `IndustriLayout.vue` sha256 `18ae8430` / 762 lines (Rev 3: `a02131d6` / 758).
- Clone: branch `fix/tc001-kpi-960` (from `88b150a4`), **working tree dirty** — round 5 is 4 added
  lines, not a commit (§3). `origin/irfan_dev == 88b150a4`; PR #796 `MERGED` 07:45:47Z.
- Baseline: `C:/Users/Admin/AppData/Local/Temp/pristine/mylrmp2-irfan_dev` (`64c153fa`).
- Inputs: `01-spec/TC-00{1,2,3}-acceptance.md`, `02-design/TC-001-003-amendment-q3.md`,
  `02-design/README.md`, `04-cr/pr-7-review-r5.md`, **`04-cr/pr-7-review-r6.md`** (CHANGES
  REQUESTED — B1, filed 16:00 while this audit was running), `03-dev/changeset.md` (still stale, N-5).
- QA wrote only under `projects/mylrmp/05-qa/`. No server, no `php`, no `npm run build`, no auth.
  Browser evidence is the **same static harness method as Rev 3** (Chromium, the delivery
  `app.css` + the real `IndustriLayout.vue` `<style>` block, shell with the sidebar in flow), not
  the running application. Absolute value tops are quoted from this run's JSON; the graded number
  is always the offset from the card's own top.

## Change log (Rev 3 → Rev 4)

1. **TC-001 AC3 at 960px: FAIL → PASS.** Measured 2x2, 4 × 307.00px, label heights 21/21 in both
   rows, value tops 90/90 and 273/273 (offset 58 ×4), `scrollWidth 960 == innerWidth 960`.
   The Rev 3 signature is gone. §1.
2. **TC-001 AC3 overall: still FAIL — the defect moved, it did not close.** With the new rule
   ending at 1100px, the identical wrap/misalignment reappears from **1101 to 1217px** (card 1
   label 21 → 32px, value offset 69 vs 58). Onset of the pass band measured at **1218px**. D3 stays
   OPEN, narrowed and quantified. **CR R6 reached the same finding independently (B1, 1101-1210,
   threshold 1211) — two harnesses, one defect.** §2.
3. **New: the fix is not in any artefact a browser can load.** The rule sits in a Vue SFC `<style>`
   block; `public/build/assets/IndustriLayout-CA0ylcNu.css` predates the edit (15:42:37 vs 15:50:56)
   and contains 0 occurrences of `1100px`. Measured with the shipped chunk, 960px still renders
   147.52 / 145.58 / 149.33 / 145.58, offsets 69/69/58/58. Branch not pushed, no PR. §3.
4. **390px measured for the first time: FAIL (N-6).** 2-up at 166px cards leaves 132px of content;
   card 1's label wraps and its value sits 11px low (offset 63 vs 52). Pre-existing, not caused by
   round 5; 390 is a design usability bound and a C5 width, not one of AC3's audited widths. §3.
5. **Scope re-run: PASS** — exactly 7 paths vs baseline, 0 Blade, 0 backend path, `app.css` pure
   append (744,395 → 747,503 bytes), delivery == clone ×7, numstat `64c153fa..worktree` =
   190 insertions / 35 deletions. §4.
6. **Vue SFC compile 5/5 PASS** (`@vue/compiler-sfc` 3.5.40 — parse, `compileScript`,
   `compileTemplate`, `compileStyle`). §5.
7. **AC6 / TC-003 AC6 re-verified PASS (static)** by an independent parse of the round-5 bytes
   (5 + 11 industri, 5 + 12 officer; only `min-*` forced). §6.
8. **Verdict: FAIL — sign-off withheld.** 17 PASS (static) · 6 CONDITION · 1 FAIL · 0 OPEN.
   Conditions: C1 (php), C2 (`npm run build` — now material, §3), C5 (served-app DOM audit).

## VERDICT: **FAIL — D3 narrowed, not closed; sign-off withheld**

The 960px case Rev 3 failed is fixed, and fixed cleanly: 2x2 equal cards, one label line, one
baseline per row, no overflow. But the criterion AC3 states — "cards share one grid track (equal
width/height, aligned baselines)" — still fails on the delivered bytes between **1101 and 1217px**,
and the fixed 960 case is not in the build that ships.

| viewport | cols | card widths (px) | `.kpi-lbl` heights | `.kpi-val` offset from card top | `scrollW <= inner` | AC3 |
|---|---|---|---|---|---|---|
| 1440 | 4 | 265.50 × 4 | 21, 21, 21, 21 | 58, 58, 58, 58 | 1440 ≤ 1440 | **PASS** |
| 1280 | 4 | 225.50 × 4 | 21, 21, 21, 21 | 58, 58, 58, 58 | yes | **PASS** |
| 1218 | 4 | 210.00 × 4 | 21, 21, 21, 21 | 58, 58, 58, 58 | yes | **PASS** |
| 1216 | 4 | 209.50 × 4 | **32**, 21, 21, 21 | **69**, 58, 58, 58 | yes | **FAIL** |
| 1200 | 4 | 205.50 × 4 | **32**, 21, 21, 21 | **69**, 58, 58, 58 | yes | **FAIL** |
| 1150 | 4 | 193.00 × 4 | **32**, 21, 21, 21 | **69**, 58, 58, 58 | yes | **FAIL** |
| 1101 | 4 | 180.75 × 4 | **32**, 21, 21, 21 | **69**, 58, 58, 58 | yes | **FAIL** |
| 1100 | 2 | 377.00 × 2 (2x2) | 21 × 4 | 58 × 4 | yes | **PASS** |
| 1024 | 2 | 339.00 × 2 (2x2) | 21 × 4 | 58 × 4 | yes | **PASS** |
| **960** | **2** | **307.00 × 2 (2x2)** | **21 × 4** | **58 × 4** (tops 90/90, 273/273) | **960 ≤ 960** | **PASS** |
| 959 | 2 | 450.50 × 2 | 21 × 4 | 58 × 4 | yes | **PASS** |
| 768 | 2 | 355.00 × 2 | 21 × 4 | 58 × 4 | yes | **PASS** |
| 480 | 2 | 211.00 × 2 | 21 × 4 | 52 × 4 | yes | **PASS** |
| 390 | 2 | 166.00 × 2 | **32**, 21, 21, 21 | **63**, 52, 52, 52 | yes | **FAIL (N-6)** |

Colours are unchanged and correct at every width: primary value `rgb(67, 56, 202)`, "Diluluskan"
`rgb(0, 104, 55)`, "Ditolak" `rgb(200, 30, 30)`, "Jumlah" `rgb(6, 27, 49)`; the primary card carries
`border-top: 3px solid rgb(79, 70, 229)`, the other three a reserved `3px solid rgba(0,0,0,0)`.
Evidence: `evidence/rev4-kpi-measure.json` (raw), `rev4-kpi-measure.txt` (table),
`rev4-kpi-band-scan.json`, `rev4-kpi-band-edge.json`, `rev4-kpi-edge-widths.json`,
`rev4-kpi-{1440,1101,1100,960,959,768,480,390}.png`.

## 1. Fix round 5 verified at 960px — the Rev 3 failure is gone

The change under test is `IndustriLayout.vue:758-761`, the only edit in the round (`git diff`: 1
file, +4 lines, 0 deletions):

```css
/* 960-1100px: four KPI cards cannot hold a two-word Malay label beside the sidebar; go 2x2 early. */
@media (max-width: 1100px) and (min-width: 960px) {
  .industri-shell .kpi-row { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
```

Rev 3's four success criteria, re-measured at 960 with the sidebar in flow (248px) and the
scrollbar present:

| criterion | Rev 3 (failing) | Rev 4 (round 5) | verdict |
|---|---|---|---|
| 4 equal card widths in a 2x2 grid | 147.52 / 144.13 / 149.33 / 141.03 | **307.00 × 4** (`grid-template-columns: 307px 307px`) | PASS |
| `.kpi-lbl` heights equal within a row | 32, 32 / 21, 21 | **21, 21 / 21, 21** | PASS |
| `.kpi-val` tops equal within a row | 101, 101 / 90, 90 | **90, 90 / 273, 273** (offset 58 ×4) | PASS |
| no horizontal overflow | 960 ≤ 960 | **960 ≤ 960** | PASS |

Row width 630px, gap 16px, `main-content` padding 32/36px — identical to Rev 3's harness, so the
comparison is like-for-like. The `.kpi-lbl` one-line width is still 163.58px (re-probed here with an
independent nowrap span using the label's computed font); card content is now 261px, so nothing can
wrap. The footer squeeze noted in Rev 3 §6 is gone too: the primary footer is 38px at 960 (was 89px),
chip 120.3×15, link 189.13×18.

## 2. D3 is not closed — the same failure persists at 1101-1217px

The rule stops at 1100px, but the sidebar does not leave the flow until 959px. Between the two the
row is back to `repeat(4, 1fr)` (`IndustriLayout.vue:507`) in a container that cannot hold a
163.58px label:

- card content = card width − 46px (22px padding ×2 + 1px border ×2);
- pass needs content ≥ 163.58px → card ≥ 209.58px → viewport ≥ ~1217px;
- measured: **1216px → card 209.50, content 163.50 → wraps** (label 32px, offset 69);
  **1218px → card 210.00, content 164.00 → fits** (label 21px, offset 58).

So **1101-1217px** (117px of viewport) still fails AC3: card 1's label wraps 21 → 32px and its value
row sits 11px lower than cards 2-4. Track widths are equal there — the residual failure is the wrap,
not the `1fr` auto-minimum that produced Rev 3's uneven 147/144/149/141 tracks. Rev 3's blast-radius
line ("persists until roughly ≥1076px") is superseded by this measurement: the 4-up layout holds AC3
only from 1218px up.

Why it matters beyond the number: 1101-1217 is where a maximised browser on a 1280px display, a
125%/150%-scaled Windows session, split-screen and tablet landscape land.

**Independent corroboration — CR R6 (`04-cr/pr-7-review-r6.md`, filed 16:00 while this run was in
progress).** CR measured its own harness and reached the same finding as **B1, blocking**: "the clamp
is 110px too low", 4-column row at 1101-1210 gives 182.25-209.5px cards, card 1's label wraps 32 vs
21px and its value sits 69 vs 58px, threshold at viewport 1211 on their harness. Two separately built
harnesses (different DOM extraction, different label-metric probe) agree on the defect, the mechanism
and the remedy; the only difference is the exact edge — 1210/1211 on CR's font metrics vs 1217/1218 on
mine (my label probe puts the single-line need at 163.58px, CR's at 161.1px, so the pass band starts a
few pixels later here). Either number leaves the same 110px-wide hole, and CR's recommended
`max-width: 1240px` (1279 for font headroom) clears my measured edge of 1218 with margin — 1240 is
verified PASS here (cards 215.50, content 169.50).

Remedy (QA measures, Design/Dev choose; fuller text in `evidence/rev4-analysis.txt` §6):

- **(a)** extend the 2-up band's upper bound — CR R6 asks for `max-width: 1240px` (1279 for font
  headroom), which my measurements confirm: 1240 is PASS (215.50px cards), and it clears the 1218
  edge with margin; the now-redundant 959 duplicate can then be merged into one 0-1240 band;
- **(b)** let the row decide instead of the viewport: `repeat(auto-fit, minmax(210px, 1fr))` on
  `.kpi-row`, so the column count follows the space the sidebar leaves;
- **(c)** stop-gap only: `.kpi-lbl { min-height: 32px }` in the 4-up band, so all four cards reserve
  two label lines and the baselines realign (the wrap itself remains).

Re-measure after the fix: 390 / 480 / 768 / 959 / 960 / 1100 / 1101 / 1217 / 1218 / 1440.

## 3. The 960 fix is not in any loadable artefact (build + git)

| check | result |
|---|---|
| Where the rule lives | `IndustriLayout.vue` `<style>` → reaches a browser only through `public/build` |
| Built chunk mtime | `public/build/assets/IndustriLayout-CA0ylcNu.css` **15:42:37**, source **15:50:56** |
| `1100px` in the built IndustriLayout chunk | **0 occurrences** |
| `.kpi-row` rules in the built chunk | 2 — `repeat(4,1fr)` base + `repeat(2,…)` ≤959. No 960-1100 band |
| Geometry with the built chunk (same DOM, `rev4-harness-shipped.html`) | 960px: **147.52 / 145.58 / 149.33 / 145.58**, labels 32/32/21/21, offsets 69/69/58/58 → FAIL; 1101px: card 1 label 32, offset 69; 1440 PASS |
| Branch `fix/tc001-kpi-960` on origin | **absent** (`git ls-remote --heads origin 'fix/*'` → only `fix/borang-srs-jajaran`) |
| PR for round 5 | none; PR #796 `MERGED` at `88b150a4`, `origin/irfan_dev == 88b150a4` |
| Delivery tree `public/build` | `manifest.json` only, no `assets/` — the delivery carries source, not a rebuilt bundle |

Consequence: the 960 pass is a property of the **delivered source bytes**, not of anything a user can
load today. Round 5 must be committed, built and shipped before D3 can be called closed in the field;
`npm run build` (C2) is now a blocking step, not a formality.

**390px (N-6).** 2 columns of 166px at 390 → 132px of content; card 1's label wraps 21 → 32px, value
offset 63 vs 52 on card 2. 480px passes (177px content). Not introduced by round 5 and not one of
AC3's audited widths (1440/960/768/480), but 390 is a design usability bound (`02-design/README.md:38`,
`02-design/TC-001/README.md:123`) and a C5 gate width, so it is recorded and handed to Design.

## 4. Scope, additivity, provenance — PASS

- `diff -rq -x node_modules -x .git` baseline vs delivery = **exactly 7 paths**; **0 Blade**;
  0 paths under `app/Http/`, `routes/`, `database/`, `resources/views/`.
- `resources/css/app.css`: baseline 744,395 bytes → delivery 747,503 bytes (+3,108); the delivery
  prefix is byte-identical to the baseline (`True`); append starts at the TC-003 `.rvp-*` banner —
  **pure append**, still 49 insertions / 0 deletions vs the baseline.
- Delivery tree == clone working tree, `cmp` **SAME ×7**.
- numstat vs `64c153fa` (7 delivered files): **190 insertions / 35 deletions** — 24/22, 49/0,
  **61/3** (`IndustriLayout.vue`; was 57/3 before round 5), 3/3, 13/2, 31/2, 9/3.
- Hashes now: `IndustriLayout.vue 18ae8430 / 762` (round 5), other six unchanged —
  `d2bdf0cf/583`, `567a07dc/8505`, `e7ca0ae1/266`, `22ee04dc/251`, `62ad6ee2/79`, `fdfb24a5/270`.
- Evidence: `evidence/rev4-scope.txt`, `evidence/rev4-ac6-audit.txt`.

## 5. Vue SFC compile — PASS 5/5

`@vue/compiler-sfc` **3.5.40**, node v26.12.1, delivery bytes:

```
PASS resources/js/Layouts/IndustriLayout.vue     parse ok | script ok | template ok | style ok bytes=20028
PASS resources/js/Layouts/OfficerLayout.vue      parse ok | script ok | template ok
PASS resources/js/Pages/Industri/Dashboard.vue   parse ok | script ok | template ok
PASS resources/js/Pages/PilihSyarikat.vue        parse ok | script ok | template ok | style ok (scoped) bytes=840
PASS resources/js/Pages/Officer/Dashboard.vue    parse ok | script ok | template ok
RESULT: 5/5 SFC compile PASS
```

Evidence: `evidence/rev4-sfc.txt`, script `evidence/rev4-sfc.js`.

## 6. AC6 / TC-003 AC6 — PASS (static), re-parsed on the round-5 bytes

| Block | n | missing / extra / dup | min-width 44 `!important` | min-height 44 `!important` |
|---|---|---|---|---|
| industri sidebar `IndustriLayout.vue` ≤480 | 5 | none | yes | yes |
| industri topbar `IndustriLayout.vue` ≤480 | 11 | none | yes | yes |
| officer sidebar `app.css:8490` | 5 | none | yes | yes |
| officer topbar `app.css:8500` | 12 | none | yes | yes |

- Only `min-width`/`min-height` are forced (4 `!important` declarations across the four rules);
  non-`min-*` forced properties: **none**.
- `.rvp-sidebar` on the officer `<nav class="sidebar rvp-sidebar">`; `.rvp-topbar` on
  `<header class="topbar rvp-topbar">`; industri rules scoped to `.industri-shell .sidebar` / `.topbar`.
- Round 5 touches only the KPI block, so these rules are unchanged — re-parsed here, not assumed.
- Evidence: `evidence/rev4-ac6-audit.txt`.

## 7. Acceptance matrix (24 ACs: 17 PASS static · 6 CONDITION · 1 FAIL · 0 OPEN)

| Task | AC | Verdict | Evidence |
|---|---|---|---|
| TC-001 | AC1 nav completeness | **PASS (static)** | `evidence/nav-audit.txt` (473/473 lines, keys 10/10, labels 56/56, 25 gates, Design Q2 order); nav template untouched by round 5 |
| TC-001 | AC2 active state | CONDITION (C5) | Nav template untouched; per-route proof needs the app |
| TC-001 | **AC3 KPI cards** | **FAIL** | §1 960 PASS (307.00 ×4, offsets 58 ×4); §2 **1101-1217 FAIL** (209.50 at 1216, label 32, offset 69); §3 390 FAIL. `rev4-kpi-*` |
| TC-001 | AC4 no content removed | CONDITION (C5) | Only card 2 label/footer changed; presence per fixture is a DOM check |
| TC-001 | AC5 mobile | CONDITION (C5) | 2 columns measured at 959/768/480/390 with no h-scroll; drawer open/close, backdrop, Escape need the app |
| TC-001 | AC6 touch targets | **PASS (static)** | §6: 11/11 topbar + 5/5 sidebar, `min-*` 44px `!important` |
| TC-001 | AC7 backend untouched | **PASS (static)** | 0 paths under `app/Http`, `routes/`, `database/`, `resources/views/`; `industri_nav` only. PHP suite C1 |
| TC-001 | AC8 process | **PASS** | CR r5 APPROVE on file (F1/F2/F3) and **CR r6 CHANGES REQUESTED (B1 — the same residual band) on file**; D3 measured after both; this report is pass/fail per AC |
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
| TC-003 | AC6 mobile | **PASS (static)** | §6: 12/12 topbar + 5/5 sidebar, `min-*` 44px `!important`, `.rvp-sidebar` on the nav |
| TC-003 | AC7 backend & contract | **PASS (static)** | 7-path list has no backend path; `officerNav` producer untouched. PHP suite C1 |
| TC-003 | AC8 additive & reversible | **PASS (static)** | `app.css` append is one `.rvp-*` banner; revert = delete banner + 7 class attributes |
| TC-003 | AC9 process | **PASS** | as above |

## 8. Conditions — environment gates, not failures

| # | Gate | Why it cannot run here | What it would prove |
|---|---|---|---|
| C1 | `php -l config/mylrmp-modules.php`, `php artisan view:cache`, `php artisan test` | no PHP binary, no `vendor/` on this node | TC-001 AC7, TC-002 AC6, TC-003 AC7 |
| C2 | `npm run build` (+ `npx vue-tsc --noEmit` if wired) | no build executed on this node — and the current `public/build` predates round 5 (§3) | that the fix reaches the bundle; SFC compile is already PASS (§5) |
| C5 | Served-app audit: auth, `/industri`, `/industri/pilih-syarikat`, `/pegawai`; 390/480 DOM audit, `scrollWidth`, drawer open/close, active state, KPI values, TC-002 POST/redirect | static harness only; no server/auth on this node | AC6's own "0 violations in the DOM audit" clause and the 6 CONDITION rows |

C5's KPI-geometry slice is executed here in the static harness (§1-§3). What remains unproven is the
real app: auth, routes, the drawer interactions and the full DOM audit.

## 9. Open items / hand-offs

1. **D3 (blocking) — OPEN, narrowed to 1101-1217px, and still not shipped.** Round 5 closed the
   960px case and nothing else: 1101-1217 keeps the label wrap and the 11px value offset. CR R6 B1
   is the same defect and asks for the bound at 1240px (1279 preferred). Also uncommitted, unbuilt
   and unpushed (§3). Candidate fixes in §2 / `rev4-analysis.txt` §6.
2. **Blocking gate for [Dev]/[Git]/[DevOps]:** before this can be called closed — commit round 5 on
   `fix/tc001-kpi-960`, re-run `npm run build`, commit `public/build`, push the branch, open the PR
   against `irfan_dev`. A source-only hand-off leaves the defect live at 960px for every current
   user.
3. **N-5 (documentation):** `03-dev/changeset.md` and both patch files describe the pre-round-5 tree
   (`a02131d6/758`, stat 186/35; now `18ae8430/762`, 190/35). Regenerate before quoting hashes or
   the stat anywhere, including the PR body.
4. **N-6 (observation, new):** 390px 2-up leaves 132px of card content → label wrap, value 11px low.
   Pre-existing; design usability bound and C5 width. Design call (1 column, or a 32px label reserve,
   at ≤420 would clear it).
5. **N-7 (observation, new):** the 960-1100 band does not repeat the ≤959 block's
   `margin-bottom: var(--ruang-blok, 20px)`, so the row keeps the desktop 24px — 8px more space under
   the KPI row in that band than at ≤959. Cosmetic, no AC.
6. **N-4 / M3 / N-1 (carried, unchanged):** `.kpi-pautan` 36px hit area at 480 (out of AC6 scope,
   Design call); the 44px `!important` floor on `.sidebar-togol` overriding the 48px footer row at
   ≤480 (AC6 requires ≥44, passes — confirm intent in C5); cards 1/3/4 keep a reserved 3px
   transparent top edge, which is what keeps the baselines equal (do not "fix" it with a 1px border).
7. D1 (tap targets) and D2 (patch provenance) remain closed. No other blockers.

## 10. Evidence index (`projects/mylrmp/05-qa/evidence/`)

| File | Content |
|---|---|
| `rev4-kpi-measure.json` | Raw `getBoundingClientRect`/`getComputedStyle` at 1440/1280/1101/1100/1024/960/480/390 — widths, heights, label heights + one-line probe, value tops/offsets, fonts, colours, borders, footer/chip/link |
| `rev4-kpi-measure.txt` | Readable table, per-width detail, per-width verdicts |
| `rev4-kpi-band-scan.json` | 1101-1280 in 10-40px steps: where 4-up starts holding AC3 |
| `rev4-kpi-band-edge.json` | 1210/1214/1216/1218/1220 — the exact pass/fail edge |
| `rev4-kpi-edge-widths.json` | 959 and 768 (AC5 / spec-audited widths) |
| `rev4-kpi-shipped-bundle.json` | Geometry with the **built** chunk instead of the SFC style (960/1101/1440) |
| `rev4-kpi-{1440,1101,1100,960,959,768,480,390}.png` | Chromium screenshots at each width |
| `rev4-harness.html`, `rev4-harness-build.py` | The harness and its generator (delivery `app.css` + real layout `<style>`) |
| `rev4-harness-shipped.html` | Same DOM against `public/build/assets/IndustriLayout-CA0ylcNu.css` |
| `rev4-analysis.txt` | D3 residual-band analysis with the arithmetic, shipping gap, remedy options, observations |
| `rev4-scope.txt` | git/PR/bundle provenance, 7-path diff, `app.css` append, delivery==clone, numstat |
| `rev4-ac6-audit.txt`, `rev4-ac6-audit.py` | Independent AC6 parse + scope re-run |
| `rev4-sfc.txt`, `rev4-sfc.js` | `@vue/compiler-sfc` 3.5.40 parse/script/template/style, 5/5 PASS |
| `rev4-measure-summary.py` | Script that renders `rev4-kpi-measure.txt` from the JSON |
| `TC-001-004-report-rev3.md` | The superseded Revision 3, kept for the audit trail |

## 11. Sign-off

```
[QA] Rev 4 - FAIL, sign-off withheld (D3 open, 3 conditions).
     24 ACs: 17 PASS (static) · 6 CONDITION (C1 PHP, C2 build, C5 rendered) · 1 FAIL · 0 OPEN
     960px (the Rev 3 finding): PASS - 2x2, 4 x 307.00, labels 21/21 per row,
         value tops 90/90 and 273/273 (offset 58 x4), scrollWidth 960 == innerWidth 960.
     D3 OPEN: the rule ends at 1100px and the sidebar stays in flow to 959, so 1101-1217px
         still fails - at 1216px card content is 163.50px against a 163.58px label: label
         21->32px, value offset 69 vs 58. The pass band starts at 1218px (content 164.00).
     390px (N-6): FAIL - 166px cards / 132px content, label wraps, value 11px low. Pre-existing.
     Not shipped: round 5 is uncommitted on fix/tc001-kpi-960 (absent from origin), public/build
         is from 15:42:37 vs source 15:50:56 and holds 0 occurrences of the 1100px rule; with the
         built chunk 960px still measures 147.52/145.58/149.33/145.58, offsets 69/69/58/58.
     Scope PASS (7 paths, 0 Blade, app.css pure append, delivery==clone), SFC 5/5 PASS, AC6 PASS.
     Next: widen or replace the breakpoint (rev4-analysis.txt §6), rebuild, push, then re-measure
         390/480/768/959/960/1100/1101/1217/1218/1440.
     Signed: [QA] · 2026-12-08 · node workforce-win11 · static harness + source verification, no server run.
```
