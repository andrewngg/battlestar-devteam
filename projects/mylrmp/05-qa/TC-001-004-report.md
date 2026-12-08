# TC-001..TC-004 · QA report — PR #796 GUI revamp — **Revision 5** (D3 close-out, fix round 6)

- Role: [QA] · 2026-12-08 · node `workforce-win11`
- **Revision 5 supersedes Revision 4 (16:00), kept as `TC-001-004-report-rev4.md`.** Trigger:
  [Dev] fix round 6 — the 2-up clamp's upper bound raised from 1100px to **1240px**, after CR R6
  B1 (1101-1210) and Rev 4's independent finding (1101-1217).
- Delivery tree: `C:/Users/Admin/Downloads/mylrmp2-irfan_dev/mylrmp2-irfan_dev`, byte-identical
  (`cmp`) to the clone `C:/Users/Admin/work/mylrmp2` **working tree** on all 7 delivered files.
  `IndustriLayout.vue` sha256 `946f31a0` / 762 lines (Rev 4: `18ae8430` / 762 — one rule rewritten,
  same line count).
- Clone: branch `fix/tc001-kpi-960` at `88b150a4`, **working tree dirty — round 6 is 4 added
  lines, not a commit** (§7). `origin/irfan_dev == 88b150a4`; PR #796 `MERGED` 07:45:47Z.
- Baseline: `C:/Users/Admin/AppData/Local/Temp/pristine/mylrmp2-irfan_dev` (`64c153fa`).
- Inputs: `01-spec/TC-00{1,2,3}-acceptance.md`, `02-design/TC-001-003-amendment-q3.md`,
  `02-design/README.md`, `04-cr/pr-7-review-r5.md`, `04-cr/pr-7-review-r6.md` (CHANGES REQUESTED —
  B1), **`04-cr/pr-7-review-r7.md`** (APPROVE — B1 closed, filed 16:10), `03-dev/changeset.md`
  (still stale, N-5).
- QA wrote only under `projects/mylrmp/05-qa/`. No server, no `php`, no `npm run build`, no auth.
  Browser evidence is the **full-shell static harness** (`rev5-shell.html`: Chromium, the delivery
  `app.css` + the real `IndustriLayout.vue` `<style>` block extracted by a line-anchored regex,
  242px sidebar in flow, topbar + `.main-content`, real `.kpi-row` markup) — the Rev 4 method,
  re-derived from this round's bytes, not the running application. Graded numbers are the offsets
  from each card's own top, so absolute page position does not affect a verdict.

## Change log (Rev 4 → Rev 5)

1. **D3: FAIL → CLOSED (on the delivered source).** The clamp now ends at 1240px. At the close-out
   width: **1241 → 4 columns of 217.25px, tops 172.8 ×4, labels 21px ×4 one line, value offset
   58 ×4**. The Rev 4 defect band (1101-1217) is gone — 1101 / 1150 / 1200 / 1220 all render 2×2
   with equal widths and level values per row. §1, §2.
2. **The whole band was scanned, not spot-checked.** 27 samples across 26 distinct widths from 960
   to 1440: 2 columns up to 1240, 4 columns from 1241, one label line in every card at every
   width, one value offset per row, `scrollWidth == innerWidth` throughout. **0 failing widths.** §2.
3. **Headroom quantified with the repository's own Inter TTF.** The label needs **165.53px** with
   Inter and 138.03px with the harness fallback; the content box at 1241 is 171.25px → one line
   with **5.72px spare** under the harder metric. On Inter metrics 4-up would fit from viewport
   1218.1px, so the 1240 clamp clears the wrap point by 22px of viewport. §3.
4. **Scope re-run: PASS** — exactly 7 paths vs baseline, 0 Blade, 0 backend path, `app.css` pure
   append (744,395 → 747,503 bytes), delivery == clone ×7, numstat `64c153fa..worktree` =
   190 insertions / 35 deletions (unchanged from Rev 4: round 6 rewrote the round-5 hunk's two
   lines in place, +4/−0 against HEAD). §4.
5. **Vue SFC compile 5/5 PASS** (`@vue/compiler-sfc` 3.5.40 — parse, `compileScript`,
   `compileTemplate`, `compileStyle`). §5.
6. **AC6 / TC-003 AC6 re-verified PASS (static)** by an independent parse of the round-6 bytes
   (5 + 11 industri, 5 + 12 officer; only `min-*` forced). §6.
7. **Still not shipped — and that is now the only blocker.**
   `public/build/assets/IndustriLayout-CA0ylcNu.css` is 15:42:37 against a source of 16:03:20 and
   contains **0** occurrences of both `1100px` and `1240px`; the branch has 0 commits above
   `origin/irfan_dev` and does not exist on origin. §7.
8. **Verdict: PASS on the audited surface — D3 CLOSED, sign-off withheld.** 18 PASS (static) ·
   6 CONDITION · 0 FAIL · 0 OPEN. Conditions unchanged: C1 (php), C2 (`npm run build` + ship),
   C5 (served-app DOM audit).

## VERDICT: **PASS — D3 CLOSED on the delivered source; sign-off withheld (3 conditions)**

Every clause of the D3 close-out holds on this round's bytes: at 1241 the four labels are one
21px line with the four values at one 58px offset; at 1240 and below the row is 2×2 with equal
widths and level values per row; there is no horizontal scroll at any of the six audited widths.
The Rev 4 hole is closed by construction, not by a wider tolerance: the 2-up band now covers the
entire span in which four cards cannot hold the label.

| viewport | cols | card widths (px) | card heights | `.kpi-lbl` heights × lines | `.kpi-val` offset from card top | card tops (px) | `scrollW <= inner` | AC3 |
|---|---|---|---|---|---|---|---|---|
| 1440 | 4 | 267.00 ×4 | 167 ×4 | 21 ×4, 1 line | 58, 58, 58, 58 | 172.8 ×4 | 1440 ≤ 1440 | **PASS** |
| **1241** | **4** | **217.25 ×4** | 185 ×4 | **21 ×4, 1 line** | **58, 58, 58, 58** | **172.8 ×4** | **1241 ≤ 1241** | **PASS** |
| **1240** | **2** | **450.00 ×2 (2×2)** | 147 ×4 | 21 ×4, 1 line | 58 ×4 | **172.8 / 335.8** | **1240 ≤ 1240** | **PASS** |
| 1200 | 2 | 430.00 ×2 (2×2) | — | 21 ×4, 1 line | 58 ×4 | 172.8 / 335.8 | 1200 ≤ 1200 | PASS |
| 1150 | 2 | 405.00 ×2 (2×2) | — | 21 ×4, 1 line | 58 ×4 | 172.8 / 335.8 | 1150 ≤ 1150 | PASS |
| **1101** | **2** | **380.50 ×2 (2×2)** | 147 ×4 | 21 ×4, 1 line | 58 ×4 | 172.8 / 335.8 | 1101 ≤ 1101 | **PASS** |
| 959 | 2 | 450.50 ×2 (2×2) | 147 ×4 | 21 ×4, 1 line | 58 ×4 | 160.8 / 323.8 | 959 ≤ 959 | PASS |
| **960** | **2** | **310.00 ×2 (2×2)** | 167 / 167 / 147 / 147 | 21 ×4, 1 line | 58 ×4 | **172.8 / 355.8** | **960 ≤ 960** | **PASS** |
| 768 | 2 | 355.00 ×2 (2×2) | 167 / 167 / 147 / 147 | 21 ×4, 1 line | 58 ×4 | 160.8 / 343.8 | 768 ≤ 768 | PASS |
| **480** | **2** | **211.00 ×2 (2×2)** | 161 / 161 / 123 / 123 | 21 ×4, 1 line | 52 ×4 | **152.8 / 329.8** | **480 ≤ 480** | **PASS** |
| 390 | 2 | 166.00 ×2 (2×2) | 161 / 161 / 141 / 141 | **32**, 21, 21, 21 | **63** vs 52 | 152.8 / 329.8 | 390 ≤ 390 | **FAIL (N-6)** |

Heights differ between rows only because the primary card (row 1) carries the chip/link footer;
inside every row heights are equal by grid stretch. "—" = width sampled in the band scan, where
widths/tops/labels/offsets were recorded but per-card heights were not.
Colours unchanged and correct at every width: primary value `rgb(67, 56, 202)`, "Diluluskan"
`rgb(0, 104, 55)`, "Ditolak" `rgb(200, 30, 30)`, "Jumlah" `rgb(6, 27, 49)`; the primary card
carries `border-top: 3px solid rgb(79, 70, 229)`, the other three a reserved
`3px solid rgba(0,0,0,0)`.
Evidence: `evidence/rev5-kpi-measure.json` (raw), `rev5-kpi-measure.txt` (table + per-width
detail), `rev5-band-scan.json`, `rev5-font-stress.json`, `rev5-overflow.json`,
`rev5-kpi-{1440,1241,1240,1200,1150,1101,960,480}.png`.

## 1. Fix round 6 verified — the rule under test

`IndustriLayout.vue:758-761`, the only change in the round (`git diff`: 1 file, +4 lines,
0 deletions):

```css
/* 960-1240px: four KPI cards cannot hold a two-word Malay label beside the sidebar; CR R6 B1 -
   the sidebar leaves <230px cards above that, so go 2x2 early. */
@media (max-width: 1240px) and (min-width: 960px) {
  .industri-shell .kpi-row { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
```

Round 5's `max-width: 1100px` band is gone. The harness builder asserts both facts (`1240px`
present, `1100px` absent) and refuses to write a harness otherwise, so a stale tree cannot produce
a false pass.

| criterion (D3 close-out) | Rev 4 | Rev 5 (round 6) | verdict |
|---|---|---|---|
| at 1241: 4-col labels on one line | FAIL — card 1 label 32px, value offset 69 (measured at 1216) | **21px ×4, one line** (need 165.53 / content 171.25) | **PASS** |
| at 1241: value tops equal | FAIL — 69 vs 58 | **58 ×4, tops 172.8 ×4** | **PASS** |
| at ≤1240: 2×2, equal widths | PASS only from 1100; 1101-1217 was 4-up and wrapped | **450.00 / 380.50 / 310.00 / 211.00** per row, equal | **PASS** |
| at ≤1240: equal tops per row | PASS | **172.8 / 335.8** (1240, 1101), 172.8 / 355.8 (960), 152.8 / 329.8 (480) | **PASS** |
| no horizontal scroll at 1440/1241/1240/1101/960/480 | PASS | `scrollWidth == innerWidth` at all six; 0 elements past the right edge (480: 53 hits, all inside the closed drawer, `maxRight 0`) | **PASS** |

Row width 917px at 1241 (viewport − 242 sidebar − 72 padding − 10 scrollbar gutter), gap 16px,
`main-content` padding 36/36 — the same shell as Rev 4, so the comparison is like-for-like.

## 2. The band is closed end to end, not at the sampled widths

`rev5-band-scan.json` — 27 samples across 26 distinct widths, 960 → 1440 in 20px steps plus 1241:

| band | result |
|---|---|
| 960-1240 (15 widths) | 2 columns at every width; equal widths per row (310 → 450px); labels 21px / 1 line; value offset 58 ×4; no h-scroll |
| 1241-1440 (11 widths) | 4 columns at every width; equal widths per row (217.25 → 267px); labels 21px / 1 line; value offset 58 ×4; no h-scroll |
| failing widths | **none** |

The Rev 4 defect band is gone: **1101, 1150, 1200 and 1220 all render 2×2** (2 × 380.50 at 1101),
labels one line, values level per row. Rev 4's "the 4-up layout holds AC3 only from 1218px" no
longer applies — 4-up does not occur below 1241 at all, and where it occurs it passes.

Independent agreement: CR R7 (own harness `cr-r7.html`, filed 16:10) measured the same boundary —
4 columns at 1241 with `58 ×4` offsets, 2×2 at 1240 — and closed B1 as APPROVE. Two harnesses with
different scrollbar reservations (§3) agree on the verdict.

## 3. Headroom: how much margin the 1240 clamp actually has

The verdict at 1241 rests on the label fitting. Two label metrics were measured against the same
171.25px content box:

| label metric | one-line need | spare at 1241 | first viewport where 4-up would fit |
|---|---|---|---|
| harness fallback font — what this node renders; the portal never `@font-face`s Inter (that exists only in `resources/views/pdf/kemajuan.blade.php`) | 138.03px | 33.22px | 1108.1px |
| repository Inter TTF (`resources/fonts/Inter-SemiBold-portal.ttf`, forced via `@font-face` in `rev5-font-stress.json`) | **165.53px** | **5.72px** | **1218.1px** |

`card = content + 46px` (22px padding ×2 + 1px border ×2). On the harder Inter metric 4-up needs
viewport ≥1218.1 in this shell, so the 1240 clamp clears the wrap point by **22px of viewport /
5.72px of content per card** — positive, and the reason 1240 is the right number rather than the
1218 edge.

This is the one thin spot, and it is recorded rather than graded: any change that widens the
uppercase label beyond 171.25px at 1241 re-opens a one-width hole, and nothing else guards that
edge. CR R6 named 1279 for exactly this reason; CR R7 logs it as N7. Design's call whether to take
the extra 39px.

Harness deltas, stated so the numbers are comparable: my shell reserves a 10px scrollbar gutter
(cards 217.25 at 1241); CR R7's reserves none (219.75); the app styles its own scroller at
`.main-content::-webkit-scrollbar { width: 4px }` (≈219); the Leader's 248px-sidebar shell gives
213.3. The `--sidebar-w` cascade explains the last one: `app.css` sets 248px on `:root`, the SFC
sets 242px on `.industri-shell`, and a custom property declared on the element beats the inherited
`:root` value regardless of source order — so the delivered shell is 242px. **All four variants
pass at 1241**, and mine is the narrowest of the CSS-faithful ones, so the pass is conservative.

## 4. Scope, additivity, provenance — PASS

- `diff -rq -x node_modules -x .git` baseline vs delivery = **exactly 7 paths**; **0 Blade**;
  0 paths under `app/Http/`, `routes/`, `database/`, `resources/views/`.
- `resources/css/app.css`: baseline 744,395 bytes → delivery 747,503 bytes (+3,108); the delivery
  prefix is byte-identical to the baseline (`True`); append starts at the TC-003 `.rvp-*` banner —
  **pure append**, still 49 insertions / 0 deletions vs the baseline.
- Delivery tree == clone working tree, `cmp` **SAME ×7**.
- numstat vs `64c153fa` (7 delivered files): **190 insertions / 35 deletions** — 24/22, 49/0,
  **61/3** (`IndustriLayout.vue`), 3/3, 13/2, 31/2, 9/3 — identical to Rev 4, because round 6
  rewrote the round-5 hunk in place instead of appending.
- Hashes now: `IndustriLayout.vue 946f31a0 / 762` (round 6); the other six unchanged —
  `d2bdf0cf/583`, `567a07dc/8505`, `e7ca0ae1/266`, `22ee04dc/251`, `62ad6ee2/79`, `fdfb24a5/270`.
- Evidence: `evidence/rev5-scope.txt`, `evidence/rev5-ac6-audit.txt`.

## 5. Vue SFC compile — PASS 5/5

`@vue/compiler-sfc` **3.5.40**, node v26.12.1, delivery bytes:

```
PASS resources/js/Layouts/IndustriLayout.vue     parse ok | script ok | template ok | style ok bytes=20086
PASS resources/js/Layouts/OfficerLayout.vue      parse ok | script ok | template ok
PASS resources/js/Pages/Industri/Dashboard.vue   parse ok | script ok | template ok
PASS resources/js/Pages/PilihSyarikat.vue        parse ok | script ok | template ok | style ok (scoped) bytes=840
PASS resources/js/Pages/Officer/Dashboard.vue    parse ok | script ok | template ok
RESULT: 5/5 SFC compile PASS
```

Evidence: `evidence/rev5-sfc.txt`, script `evidence/rev5-sfc.js`.

## 6. AC6 / TC-003 AC6 — PASS (static), re-parsed on the round-6 bytes

| Block | n | missing / extra / dup | min-width 44 `!important` | min-height 44 `!important` |
|---|---|---|---|---|
| industri sidebar `IndustriLayout.vue` ≤480 | 5 | none | yes | yes |
| industri topbar `IndustriLayout.vue` ≤480 | 11 | none | yes | yes |
| officer sidebar `app.css` line ~8178 | 5 | none | yes | yes |
| officer topbar `app.css` line ~8185 | 12 | none | yes | yes |

- Only `min-width`/`min-height` are forced (4 `!important` declarations across the four rules);
  non-`min-*` forced properties: **none**.
- `.rvp-sidebar` on the officer `<nav class="sidebar rvp-sidebar">`; `.rvp-topbar` on
  `<header class="topbar rvp-topbar">`; industri rules scoped to `.industri-shell .sidebar` /
  `.topbar`.
- Round 6 touches only the KPI media query, so these rules are unchanged — re-parsed here, not
  assumed.
- Evidence: `evidence/rev5-ac6-audit.txt`.

## 7. The one thing still not true: the fix is not in any loadable artefact

| check | result |
|---|---|
| Where the rule lives | `IndustriLayout.vue` `<style>` → reaches a browser only through `public/build` |
| Built chunk mtime | `public/build/assets/IndustriLayout-CA0ylcNu.css` **15:42:37**, source **16:03:20** |
| `1100px` / `1240px` in the built IndustriLayout chunk | **0 / 0 occurrences** |
| `.kpi-row` rules in the built chunk | 2 — `repeat(4,1fr)` base + `repeat(2,…)` ≤959. No 960+ clamp |
| Commits on `fix/tc001-kpi-960` above `origin/irfan_dev` | **0** — round 6 is 4 uncommitted lines |
| Branch `fix/tc001-kpi-960` on origin | **absent** (`git ls-remote --heads origin 'fix/*'` → only `fix/borang-srs-jajaran`) |
| PR | PR #796 `MERGED` at `88b150a4`; no PR carries round 6 |
| Delivery tree `public/build` | `manifest.json` only, no `assets/` — the delivery carries source, not a bundle |

Consequence: **D3 is closed on the delivered source bytes and still live for every current user.**
A browser loading today's build renders the old geometry at 960px and at 1101-1217px. `npm run
build`, commit of `public/build`, push and PR is a [Dev]/[Git]/[DevOps] gate (C2) — not a QA
re-measure.

## 8. Acceptance matrix (24 ACs: 18 PASS static · 6 CONDITION · 0 FAIL · 0 OPEN)

| Task | AC | Verdict | Evidence |
|---|---|---|---|
| TC-001 | AC1 nav completeness | **PASS (static)** | `evidence/nav-audit.txt` (473/473 lines, keys 10/10, labels 56/56, 25 gates, Design Q2 order); nav template untouched by rounds 5/6 |
| TC-001 | AC2 active state | CONDITION (C5) | nav template untouched; per-route proof needs the app |
| TC-001 | **AC3 KPI cards** | **PASS — D3 CLOSED** | §1 1241: 4 × 217.25, labels 21 ×4 one line, offset 58 ×4; §1/§2 1240/1101/960/480 2×2, equal widths, level values; §2 scan of 26 widths, 0 failing; §3 headroom 5.72px on Inter metrics. `rev5-kpi-*` |
| TC-001 | AC4 no content removed | CONDITION (C5) | only card 2's label/footer changed; presence per fixture is a DOM check |
| TC-001 | AC5 mobile | CONDITION (C5) | 2 columns measured at 959/768/480/390 with no h-scroll; drawer open/close, backdrop, Escape need the app |
| TC-001 | AC6 touch targets | **PASS (static)** | §6: 11/11 topbar + 5/5 sidebar, `min-*` 44px `!important` |
| TC-001 | AC7 backend untouched | **PASS (static)** | 0 paths under `app/Http`, `routes/`, `database/`, `resources/views/`; `industri_nav` only. PHP suite C1 |
| TC-001 | AC8 process | **PASS** | CR r5 APPROVE, CR r6 CHANGES REQUESTED (B1), **CR r7 APPROVE (B1 closed)** on file; D3 measured independently after r7; pass/fail per AC here |
| TC-002 | AC1 listing completeness | **PASS (static)** | row template + `Sedang digunakan` pill unchanged; additive `pl-baris-emas` |
| TC-002 | AC2 selection affordance | **PASS (static)** | one button per row, disabled while posting, spinner on the clicked row; observed state is C5 |
| TC-002 | AC3 selection e2e | CONDITION (C5) | POST + redirect + flash need the app |
| TC-002 | AC4 sidebar matches nav model | **PASS (static)** | shared nav model; no item added for `pilih-syarikat` |
| TC-002 | AC5 mobile | CONDITION (C5) | stacked rows, full-width 44px buttons, transparent 3px current-row border; `scrollWidth` on staging is C5 |
| TC-002 | AC6 backend untouched | **PASS (static)** | no `app/`, `routes/`, `database/` path. PHP suite C1 |
| TC-002 | AC7 process | **PASS** | as above |
| TC-003 | AC1 sidebar completeness | **PASS (static)** | one additive class `rvp-sidebar`; no item/label/url removed |
| TC-003 | AC2 grouping semantics | **PASS (static)** | `Kerja saya` / `Untuk rujukan` and the `baca` predicate untouched |
| TC-003 | AC3 active state | CONDITION (C5) | `aria-current`/`active` bindings unchanged; per-route proof needs the app |
| TC-003 | AC4 KPI tiles | **PASS (static)** | `.rvp-tile` uniform 16px / 64px, primary 28px > secondary 16px, muted 0.35 baseline |
| TC-003 | AC5 no panel removed | **PASS (static)** | only the e-Lesen tile M2 three-way branch changed |
| TC-003 | AC6 mobile | **PASS (static)** | §6: 12/12 topbar + 5/5 sidebar, `min-*` 44px `!important`, `.rvp-sidebar` on the nav |
| TC-003 | AC7 backend & contract | **PASS (static)** | 7-path list has no backend path; `officerNav` producer untouched. PHP suite C1 |
| TC-003 | AC8 additive & reversible | **PASS (static)** | `app.css` append is one `.rvp-*` banner; revert = delete banner + 7 class attributes |
| TC-003 | AC9 process | **PASS** | as above |

## 9. Conditions — environment gates, not failures (unchanged from Rev 4)

| # | Gate | Why it cannot run here | What it would prove |
|---|---|---|---|
| C1 | `php -l config/mylrmp-modules.php`, `php artisan view:cache`, `php artisan test` | no PHP run in this role's lane (static audit only) | TC-001 AC7, TC-002 AC6, TC-003 AC7 |
| C2 | `npm run build` (+ `npx vue-tsc --noEmit` if wired) **and shipping the bundle** | no build executed for this round; `public/build` predates the source and holds neither clamp (§7) | that the fix reaches the bundle; SFC compile is already PASS (§5) |
| C5 | Served-app audit: auth, `/industri`, `/industri/pilih-syarikat`, `/pegawai`; 390/480 DOM audit, `scrollWidth`, drawer open/close, active state, KPI values, TC-002 POST/redirect | static harness only; no server/auth in this role's lane | AC6's "0 violations in the DOM audit" clause and the 6 CONDITION rows |

C5's KPI-geometry slice is executed here in the static harness (§1-§3). What remains unproven is
the real app: auth, routes, the drawer interactions and the full DOM audit. Under the role's own
sign-off rule (three consecutive full runs, zero OPEN **and** zero CONDITION), **Revision 5 is not
a sign-off** — it is a pass on everything measurable on this node, with the three gates named.

## 10. Open items / hand-offs

1. **D3 — CLOSED on the delivered source** (1241 4-up one line; ≤1240 2×2; no h-scroll; 26-width
   scan clean). Not closed in the field until C2 runs (§7).
2. **Blocking gate for [Dev]/[Git]/[DevOps]:** commit round 6 on `fix/tc001-kpi-960`, run
   `npm run build`, commit `public/build`, push the branch, open the PR against `irfan_dev` (the
   version-tracking branch per the team rules). A source-only hand-off leaves the defect live at
   960px and 1101-1217px for every current user.
3. **N-5 (documentation):** `03-dev/changeset.md` and both patch files still describe the
   pre-round-5 tree (`a02131d6/758`, stat 186/35; now `946f31a0/762`, 190/35). Regenerate before
   quoting hashes or the stat anywhere, including the PR body.
4. **N-6 (observation):** 390px 2-up leaves 132px of card content (padding drops to 16px at ≤480,
   so content = card − 34) → label wraps to 32px, value 11px low. 480 passes (177px content
   against a 165.53px Inter need). Pre-existing; a C5 width, not one of AC3's audited widths.
   Design call (1 column, or a 32px label reserve, at ≤420 would clear it).
5. **N-7 (observation, carried):** the 960-1240 band does not repeat the ≤959 block's
   `margin-bottom: var(--ruang-blok, 20px)`, so the row keeps the desktop spacing. Cosmetic.
6. **N-8 (observation, new — same as CR R7's N8):** the primary card's footer link wraps while the
   4-up band is narrow — `.kpi-foot` is 51px at 1241-1340 and 35px from ~1360 up. Grid stretch
   keeps all four cards the same height (180 vs 164), so AC3 is unaffected; the 1241-1355 band
   shows a two-line footer. Cosmetic, Design call.
7. **N-9 (observation, new — CR R7's N9):** at 1240 → 1241 a card drops 450 → 217.25px (52%). The
   cost of switching 2×2 → 4-up, not a defect of this rule.
8. **Headroom advisory:** 5.72px of label slack at 1241 on Inter metrics. If the owner ever
   reports "JUMLAH PERMOHONAN" wrapping at 1241-1279, the answer is the 1279 bound CR R6 named —
   not a new bug.
9. **N-4 / M3 / N-1 (carried, unchanged):** `.kpi-pautan` 36px hit area at 480 (out of AC6 scope,
   Design call); the 44px `!important` floor on `.sidebar-togol` overriding the 48px footer row at
   ≤480 (AC6 requires ≥44, passes — confirm intent in C5); cards 1/3/4 keep a reserved 3px
   transparent top edge, which is what keeps the baselines equal (do not "fix" it with a 1px
   border).
10. D1 (tap targets) and D2 (patch provenance) remain closed. No other blockers.

## 11. Evidence index (`projects/mylrmp/05-qa/evidence/`)

| File | Content |
|---|---|
| `rev5-kpi-measure.json` | Raw `getBoundingClientRect`/`getComputedStyle` at 1440/1241/1240/1200/1150/1101/960/959/768/480/390 plus the font-stress samples: widths, heights, label heights + line count + one-line probe, value tops/offsets, colours, borders, scroll widths |
| `rev5-kpi-measure.txt` | Readable table, per-width detail, the 26-width band scan, per-width verdicts |
| `rev5-band-scan.json` | 960 → 1440 in 20px steps plus 1240/1241 (27 samples, 26 distinct widths): rows, widths, labels, offsets, scroll |
| `rev5-font-stress.json` | 1241/1240/1101/1245 with the repository's Inter TTF forced: label need 165.53px vs 171.25px content |
| `rev5-overflow.json` | Per-width element scan for anything past the viewport edge (480: 53 hits, all inside the closed drawer, `maxRight 0`) |
| `rev5-foot.json` | `.kpi-foot` height by width (N-8): 51px at 1241-1340, 35px from 1360 |
| `rev5-kpi-{1440,1241,1240,1200,1150,1101,960,480}.png` | Chromium screenshots at each width |
| `rev5-shell.html`, `rev5-harness-build.py`, `rev5-harness-build.txt` | The harness and its generator (delivery `app.css` + line-anchored extraction of the layout `<style>`, with the 1240-present / 1100-absent assertions) |
| `rev5-analysis.txt` | Band arithmetic, threshold, font-stress reading, harness deltas, observations, the shipping gap |
| `rev5-scope.txt` | git/PR/bundle provenance, round-6 diff, 7-path diff, `app.css` append, delivery == clone, numstat, hashes |
| `rev5-ac6-audit.txt`, `rev5-ac6-audit.py` | Independent AC6 parse + scope re-run on the round-6 bytes |
| `rev5-sfc.txt`, `rev5-sfc.js` | `@vue/compiler-sfc` 3.5.40 parse/script/template/style, 5/5 PASS |
| `rev5-measure-summary.py` | Script that renders `rev5-kpi-measure.json` / `.txt` from the raw per-call JSON |
| `TC-001-004-report-rev3.md`, `TC-001-004-report-rev4.md` | Superseded revisions, kept for the audit trail |

## 12. Sign-off

```
[QA] Rev 5 - D3 CLOSED on the delivered source; sign-off withheld (D3 closed, 3 conditions).
     24 ACs: 18 PASS (static) - 6 CONDITION - 0 FAIL - 0 OPEN.
     D3 close-out: 1241 -> 4 cols 217.25 x4, tops 172.8 x4, labels 21px x4 ONE LINE,
         value offset 58 x4, scrollWidth 1241 == innerWidth 1241.
       1240 -> 2 cols 450.00 x2 (2x2), tops 172.8/335.8, labels 21, offset 58 x4.
       1101 / 1150 / 1200 / 1220 -> 2x2: the Rev 4 hole (1101-1217) is gone.
       960 -> 2 cols 310.00 x2; 480 -> 2 cols 211.00 x2; 0 elements past the right edge.
       Band scan 960..1440 (26 distinct widths, 27 samples): 0 failing widths.
     Headroom: label needs 165.53px on the repo Inter TTF against 171.25px of content at 1241
         (5.72px spare); 138.03px on the harness fallback (33.22px). 4-up would fit from
         viewport 1218.1px - the 1240 clamp clears that by 22px of viewport.
     Scope PASS (7 paths, 0 Blade, 0 backend, app.css pure append +3108, delivery == clone x7),
         SFC 5/5 PASS, AC6 PASS, CR R7 APPROVE (B1 closed) on file.
     STILL NOT SHIPPED: round 6 is 4 uncommitted lines; fix/tc001-kpi-960 is absent from origin;
         public/build (15:42:37 vs source 16:03:20) holds 0 occurrences of 1100px and 1240px.
         Users on today's build still see the old geometry. C2 is the gate.
     Next: build -> commit public/build -> push -> PR, then re-measure 1241/1240/1101/960/480
         against the served app (C5).
     Signed: [QA] - 2026-12-08 - node workforce-win11 - full-shell static harness + source
         verification, no server run.
```

[QA] Rev 5 - D3 closed on the delivered source, sign-off withheld pending C1/C2/C5 (D3 closed, 3 conditions).
