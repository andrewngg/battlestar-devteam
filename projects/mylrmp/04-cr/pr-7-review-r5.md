# PR #7 — Review R5: fix round 3 (F1/F2/F3) re-measure — TC-001 KPI emphasis

- Reviewer: [CR] · 2026-12-08 15:45 (+08) · node `workforce-win11`
- PR: https://github.com/developer-unijaya/mylrmp2/pull/796 — **draft**, base `irfan_dev`,
  `headRefOid` `a93306ba` (the round is **committed and pushed**, not a working-tree diff)
- Delivery tree: `C:/Users/Admin/Downloads/mylrmp2-irfan_dev/mylrmp2-irfan_dev`
- Git clone: `C:/Users/Admin/work/mylrmp2`, branch `TC-001-003/gui-revamp`,
  HEAD `a93306ba` = `3a40ec1a` + the round (`fix(ui): KPI row reserves one 3px top edge,
  chip sits under the value`); 2 files, `+19 / -20`; `origin/TC-001-003/gui-revamp` = `a93306ba`
- Baseline: `C:/Users/Admin/AppData/Local/Temp/pristine/mylrmp2-irfan_dev`
- Prior rounds: `pr-7-review.md` (R1, B1/B2), `-r2`, `-r3`, `pr-7-review-r4.md` (R4, APPROVE)
- Review only: no client file edited, no build, no server, no commit to the project repo.

## VERDICT: **APPROVE** — F1, F2, F3 closed by measurement; 2 minor and 4 notes still open

Round 3 (with the Leader's round-4 2px top-offset correction) does what it claims. In Chromium,
using the project's real `app.css` plus the layout's real `<style>`, all four `.kpi-val` tops are
**equal at 1440 / 960 / 480**, exactly one card carries a **3px `rgb(79,70,229)`** top edge plus the
raised shadow, and **"Diluluskan" is green `rgb(0,104,55)`** again while the primary value stays
indigo `rgb(67,56,202)`. The chip is out of `.kpi-lbl` and is the first child of `.kpi-foot`; the
label row is `nowrap` with a 21px floor on every card; the TC-001 block no longer sets any KPI
colour. Scope is unchanged (7 files), `app.css` is still a pure append, and both trees are
byte-identical.

One thing in the Leader's brief does **not** reproduce, and it is a design deviation, not a
regression: after fix round 4 the three non-primary cards no longer compute `1px rgb(228,231,236)`
— they compute **`3px transparent`**, i.e. their top hairline is gone (N2). It does not fail AC3,
and I do not block on it.

---

## §1 Measurement — TC-001 KPI row (Chromium, `getComputedStyle`)

Method: own harness (`%TEMP%/kpi-harness/r5-notrans.html`), not the Leader's `cur.html`. The
harness links the delivery tree's real `app.css` and injects the real `<style>` block extracted
byte-for-byte from `IndustriLayout.vue` (`awk '/^<style>$/,/^<\/style>$/'`, 413 lines) **after**
it — the production order, see N3. Element geometry/`box-shadow` read with
`getComputedStyle` + `getBoundingClientRect`; `transition` disabled at measurement time, because
the card declares `transition: box-shadow 200ms` and a throttled headless tab freezes the
interpolation mid-way, which otherwise reads back as a phantom `rgba(0,0,0,0) 0 0 0 0` layer.
Widths set with `Emulation.setDeviceMetricsOverride`; both code states rendered
(`tindakan.length > 0` with chip + link, and the S3/S1 empty state).

| width | grid | `.kpi-val` top — cards 1/2/3/4 | offset | font-size | card 2 `border-top` | cards 1/3/4 `border-top` |
|---|---|---|---|---|---|---|
| 1440 | 4 col | **58 / 58 / 58 / 58** | **0 px** | 42 / 42 / 42 / 42 | `3px solid rgb(79,70,229)` | `3px solid rgba(0,0,0,0)` |
| 960 | 4 col | **58 / 58 / 58 / 58** | **0 px** | 42 / 42 / 42 / 42 | `3px solid rgb(79,70,229)` | `3px solid rgba(0,0,0,0)` |
| 480 | 2 col (2 rows) | row 1: **52 / 52**; row 2: **229 / 229** | **0 px** in each row | 32 / 32 / 32 / 32 | `3px solid rgb(79,70,229)` | `3px solid rgba(0,0,0,0)` |

Card 2 `box-shadow` (1440/960/480, identical):
`rgba(50,50,93,0.25) 0px 6px 16px -8px, rgba(16,24,40,0.06) 0px 1px 2px 0px, rgba(16,24,40,0.08) 0px 1px 3px 0px`
— the raised layer is present; cards 1/3/4 keep only the two `--el-bayang` layers.

Colours as rendered (1440): card 1 `rgb(6,27,49)` (`--text`), card 2 `rgb(67,56,202)`
(`--el-pautan` #4338ca), card 3 **`rgb(0,104,55)`** (`--brand` #006837, green restored),
card 4 `rgb(200,30,30)`. Label dots: card 1 none, card 2 `rgb(79,70,229)`, card 3
**`rgb(0,104,55)`**, card 4 `rgb(200,30,30)`; every dot 8×8.

Layout at all three widths: cards share one track (`341.5px` each at 1440, `221.5` at 960,
`219.0` at 480), equal heights per row (167 / 185 / 161), `document.documentElement.scrollWidth`
= 1430 / 950 / 470 → no horizontal overflow inside the row. Label text never overflows
(`scrollWidth == clientWidth` on all four labels at 1440/960/480/390/360 — checked because
`nowrap` removes the wrap escape hatch).

Harness limits, stated so nobody reads more into these numbers than they carry: the static file
cannot resolve `app.css:1` `@import 'tailwindcss'` (a Vite plugin import), so Tailwind's preflight
and utility layer are absent. Preflight in Tailwind v4 sits in `@layer base` and therefore loses
to every unlayered rule here, and none of the KPI markup uses utility classes — the rules under
test are explicit `.kpi*` selectors in `app.css` and the layout — so borders, colours and the
value offset are unaffected. Text metrics are the one soft spot (the webfont is not loaded either),
which is why the wrap/overflow observations at 480 are cross-checked against `scrollWidth`, and
why AC5/AC6 in the running app stay QA's gate (§7).

> **Correction to the brief:** "[Leader] … cards 1/3/4: 1px rgb(228,231,236)" is not what a
> round-4 tree computes. `1px` was the pre-round-4 reading; the 3px transparent reservation now
> applies to all four cards. See N2.

## §2 F1 / F2 / F3 — verdicts

| id | claim | measured | verdict |
|---|---|---|---|
| **F1** | `.industri-shell .kpi.kpi-utama` (0,3,0) lost to `app.css:7876` (0,4,0); no 3px edge, no raised shadow | `.portal-shell.industri-shell .kpi-row .kpi.kpi-utama` (0,5,0) wins in the real order: `border-top: 3px solid rgb(79,70,229)` + the 3-layer shadow on card 2 only | **CLOSED** |
| **F2** | chip inside `.kpi-lbl` pushed the value down (+5/+29/+12) | chip is now the first child of `.kpi-foot`; `.kpi-lbl` computes `flex-wrap: nowrap`, `min-height: 21px`, height 21px on all four cards; value offset 0 px at 1440/960/480 | **CLOSED** |
| **F3** | "Diluluskan" recoloured indigo | card 3 value and label dot both `rgb(0,104,55)`; primary value `rgb(67,56,202)`; the five remap rules are gone from the TC-001 block | **CLOSED** |

The empty/zero state (`tindakan.length === 0`) was measured too: card 2 renders `.kpi-foot`
= "Tiada tindakan segera", no chip, and is **still** the distinct card (3px indigo + raised
shadow, same 0 px offsets) — so AC3's "one card visually distinct" holds at F1/F3 as well.

## §3 Diff audit — scope, identity, validity

Against the baseline, whole tree (`diff -rq -x node_modules`): **exactly the 7 approved paths,
0 added, 0 removed, 0 untracked source**. Against `git diff 3a40ec1a..a93306ba` (the round
itself): **2 files, `+19 / -20`**, the two SFCs only.

| File | Hunks vs baseline | Approved item | Verdict |
|---|---|---|---|
| `config/mylrmp-modules.php` | 5 | config reorder | in scope — reorder only: sorted-line multiset identical except 2 added comments + 1 reworded; `'key' =>` count 10 = baseline |
| `resources/js/Layouts/IndustriLayout.vue` | 3 (`:224`, `:239`, `:703`) | `.nav-luar` arrow; TC-001 CSS block | in scope — the two nav hunks add `:title`/`sr-only`/arrow on external leaves+parents; `:703` opens the TC-001 block, which runs to the end of the file's `<style>` |
| `resources/js/Layouts/OfficerLayout.vue` | 2 (`:149`, `:200`) | officer `rvp-*` classes | in scope — `sidebar rvp-sidebar`, `sidebar-body rvp-nav`, `topbar rvp-topbar`; no attribute or handler touched |
| `resources/js/Pages/Industri/Dashboard.vue` | 1 (`:151`) | Dashboard card 2 | in scope — card 2 only: `kpi-utama`, chip moved to `.kpi-foot`, `<strong>`+text wrapped in `.kpi-pautan` `<Link>`; cards 1/3/4 byte-identical to baseline |
| `resources/js/Pages/Industri/PilihSyarikat.vue` | 1 (`:32`) | empty/busy/accent | in scope — `v-if="syarikat.length"`, `pl-baris-emas`, spinner svg, `.empty` block, scoped `<style>` |
| `resources/js/Pages/Officer/Dashboard.vue` | 3 (`:190`, `:229`, `:238`) | officer `rvp-*` classes | in scope — `rvp-tile`, `rvp-tile-link`, the `anak.length` branches, `rvp-buka` |
| `resources/css/app.css` | 1 (banner at `:8454`) | `.rvp-*` block | in scope — **pure append**: 0 deleted/modified lines, 49 inserted, 8456 → 8505 lines; baseline file is an exact byte-prefix |

**No hunk outside the approved set** — no `app/`, `routes/`, `database/`, `resources/views/**`,
`package.json`, `composer.json` or i18n path in the change set.

| Check | Command | Result |
|---|---|---|
| Two trees byte-identical | `cmp` on all 7 paths, delivery vs clone (`a93306ba`) | **7/7 SAME** |
| `app.css` untouched this round | `git diff 3a40ec1a..a93306ba --name-only` | not listed; content identical to delivery |
| SFC validity | `@vue/compiler-sfc` (tree's own `node_modules`): `parse` + `compileTemplate` + `compileStyle` on all 5 SFCs | 5/5 **0 parse / 0 template / 0 style errors**, brace balance 0; `IndustriLayout` style **unscoped** (so no `[data-v-*]` bonus — the reason F1 is a specificity question at all), `PilihSyarikat` scoped |
| Selector anchor exists | `IndustriLayout.vue:171` `<div class="industri-shell portal-shell">` | both classes on the ancestor element → `.portal-shell.industri-shell …` matches (confirmed by the computed values) |
| Round shape | `git show --stat a93306ba` | 2 files, +19/−20, message names the 3px reservation and the chip move |

## §4 Item-3 checklist (as asked)

| Requirement | Evidence | Status |
|---|---|---|
| chip lives in `.kpi-foot`, not `.kpi-lbl` | `Dashboard.vue:159-164`; DOM probe `chipInLbl=false`, `chipInFoot=true`, `foot.firstElementChild.className == "kpi-chip"` | **PASS** |
| `.kpi-lbl` has `flex-wrap: nowrap` | `IndustriLayout.vue:713`; computed `flex-wrap: nowrap` on all four cards at 1440/960/480 | **PASS** |
| no KPI colour override remains | TC-001 block (`:703-731`) has no `.kpi-val`, `.kpi.accent-*` or `::before` colour rule; only the five pre-existing base rules at `:521-537` remain (baseline, byte-identical) | **PASS** |
| `app.css` still a pure append | 0 removed lines; byte-prefix identical | **PASS** |
| the two trees byte-identical | `cmp`, 7/7 | **PASS** |

## §5 New defects from moving the chip — checked

- **Footer wrapping @480** — `.kpi-foot` is 185px wide in a 219px card (16px padding each side),
  `scrollWidth == clientWidth` → no overflow; it wraps to two lines (chip 15px + link 36px,
  foot 56px) *below* the value, so it cannot move the value row. Same at 960 (176px foot).
  At 1440 the foot is 38px (chip 15 + link 18 on separate lines because 120.3 + 5 + 189.1 >
  295.5) — again below the value, no baseline effect. No regressions.
- **Order** — chip first, link second inside `.kpi-foot`, matching the Leader's F2 wording and
  the design's signal order (chip = "something waits", link = "go and do it"). The link's inner
  order (count, text, arrow) is unchanged from baseline.
- **aria** — chip SVG `aria-hidden="true"`, the chip text is real text (not colour-only), the
  link keeps its accessible name "5 menunggu tindakan anda"; nothing interactive nests inside a
  link or button; no `aria-*` attribute was added or removed on card 2.
- **Tap targets** — `.kpi-pautan` measures 18px tall at 1440 and 36px at 960/480 (it wraps to
  two lines). The 44×44 floor is AC6-scoped to sidebar + topbar controls only, and this footer
  link has had the same box since baseline, so this is **not** a violation and not new. Recorded
  as N6 so QA does not log it as one.

## §6 Residual findings

| id | severity | file:line | issue | required fix |
|---|---|---|---|---|
| **N1** | minor (carried from R1 **m1**) | `resources/js/Pages/Industri/PilihSyarikat.vue:58` + `:60` | With `syarikat.length === 0` the page renders the new `.empty` block **and** the pre-existing `<p class="ej-meta pl-lain">`, i.e. two identical "Mohon mewakili syarikat" links to `/industri/mewakili` and two competing sentences. `03-dev/README.md` fix-round-1 row **m1** claims `v-if="syarikat.length"` on this line; it is not in the tree and never was — `git log -S'v-if="syarikat.length" class="ej-meta pl-lain"'` finds no commit. (The round-1 `terdaftar` wording is gone, so **m2** no longer applies.) | `<p v-if="syarikat.length" class="ej-meta pl-lain">` — one attribute. Not blocking (§7 rationale below), but the fix-round-1 record must not be read as shipped. |
| **N2** | minor — design deviation | `resources/js/Layouts/IndustriLayout.vue:723-726` | The base rule gives **all four** cards `border-top-width: 3px; border-top-color: transparent` to keep the value rows level. Design TC-001 Q1 signal 1 specifies "3px `--el-biru` **vs the 1px `--el-garis` hairline** on the other three": the three now render **no top edge at all** (computed `3px solid rgba(0,0,0,0)`), and their content sits 2px lower than baseline. AC3 does not require the hairline, so this does not fail the AC — but it is a visible change to cards outside the fix's purpose and the design text no longer matches the render. | Either (a) [Design] records the 3px-transparent reservation as the accepted model (one line in `02-design/TC-001/README.md` Q1 signal 1), or (b) keep the neighbours' hairline by drawing the primary's edge without changing any box: `.kpi-utama { position: relative }` + `.kpi-utama::before { content:''; position:absolute; inset:-1px -1px auto -1px; height:3px; background:var(--el-biru); border-radius:10px 10px 0 0 }`. I do not rewrite the PR; this is a comment, not a patch. |
| **N3** | advisory | `IndustriLayout.vue:723` vs `resources/css/app.css:7876` | The new base rule is **(0,4,0)** — the same specificity as the `app.css` card rule it has to beat, so it wins on **stylesheet order only**. Probe with the order reversed (`layout <style>` before `app.css`): all four cards snap back to `1px`, the primary to `1px` indigo (the raised shadow survives, being in the (0,5,0) rule). The shipped order is deterministic — `app.css` is imported by `resources/js/app.ts` and linked in the head, the layout's CSS is a separate component chunk (`public/build/assets/IndustriLayout-*.css`) loaded afterwards; `app.css:7875`'s own comment states the same — so this is a fragility note, not a defect. | none now; if the banner is ever re-ordered, raise this rule to (0,5,0) rather than rely on order. |
| **N4** | advisory (carried R1 a7) | `IndustriLayout.vue:729` | `var(--shadow-blue, rgba(50,50,93,.25))` — `--shadow-blue` **is** defined on `.industri-shell` (`:361`) and resolves on the card (`rgba(50,50,93,0.25)`), so the literal fallback is dead weight that duplicates the token. | optional: keep `var(--shadow-blue)`. |
| **N5** | advisory | `IndustriLayout.vue:520` vs `:727` | `.industri-shell .kpi:hover` (0,2,0) can no longer restyle the primary card's shadow, because the (0,5,0) primary rule owns `box-shadow`: on hover cards 1/3/4 swap to `--stripe-shadow` while card 2 keeps its emphasis shadow. Cosmetic; the primary already reads as raised. | none. |
| **N6** | note | `resources/js/Pages/Industri/Dashboard.vue:165-171` | `.kpi-pautan` is 18px tall at 1440 / 36px at 960-480 — below 44px, but AC6 covers sidebar + topbar only and the box is unchanged from baseline. | none. |

**Counts:** 0 blocking · 1 minor carried (N1) · 1 minor design deviation (N2) · 4 advisory/notes.

Why N1 and N2 do not block: both were already open when R4 approved, neither touches an AC
(N1 is copy/link duplication in a state TC-002 already passes on; N2 is a border-weight detail
AC3 does not test), and blocking round 5 on them would ship the same KPI regression this round
just closed. Both must be closed or formally waived before the project's Definition of Done,
not before this merge.

## §7 Gates (not waived)

- **G1 — QA/CI.** `php -l`, `php artisan test`, `npm run build`/`vue-tsc` and the DOM audits of
  AC5/AC6 remain [QA]/CI. This review renders the real CSS in Chromium but does not boot Laravel.
- **G2 — merge.** PR #796 is still **draft**, base `irfan_dev`, head `a93306ba`. A human merges;
  CR does not. Do not mark it ready on this review alone — QA sign-off is still outstanding.
- **G3 — post-merge.** If `app.css` is ever consolidated or re-ordered, re-check N3 at 1440 and 480.

## Hand-off to [QA]

- **Approved for test on `a93306ba`.** F1/F2/F3 are closed by measurement, not by the dev's script.
- **Reproduce:** `getComputedStyle($0).borderTop` on the second KPI card must read
  `3px solid rgb(79,70,229)`; on the other three `3px solid rgba(0,0,0,0)`;
  `.kpi-val` tops equal within a row at 1440/960/480; `.kpi-lbl` `flex-wrap: nowrap`, height 21px;
  `Diluluskan` value `rgb(0,104,55)`.
- **Do not re-log as defects:** N1 (duplicate CTA — known, carried), N2 (three cards' top hairline
  — design note, pending [Design] ack), N6 (footer link height — out of AC6 scope).
- **Still to prove in the running app:** AC5 `scrollWidth` with the sidebar/topbar present,
  AC6 44px audit, AC1/AC2 link/nav audits, AC4 content per fixture.

[CR] R5 - APPROVE (F1 closed, F2 closed, F3 closed).
