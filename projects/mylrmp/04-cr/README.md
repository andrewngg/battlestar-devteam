# [CR] Review — TC-001..TC-003 MyLRMP GUI revamp (live Vue path)

**CURRENT VERDICT: APPROVE (R7) — B1 closed · 0 blocking**

- Latest round: **R7** — `04-cr/pr-7-review-r7.md` · 2026-12-08 16:10 (+08) · fix round 6 on
  `fix/tc001-kpi-960` @ `88b150a4` + 1 uncommitted file (`IndustriLayout.vue`, +4 / −0, one hunk).
  The clamp is now `@media (max-width: 1240px) and (min-width: 960px)`. Re-measured in a full
  shell (242px sidebar in flow): **1241 = 4 × 219.75px, every label 21px on one line, value
  offset 58/58/58/58**; **1240 / 1101 / 960 / 480 = 2×2** with equal widths and level values per
  row; **no horizontal scroll** at 1440/1241/1240/1101/960/480. The 1201-1240 band is 2×2 by
  design; card 1's label now wraps only below 1241 (probe: wraps at 1200, clean from 1201 in a
  zero-scrollbar shell — equivalent to ~1221 in the 248px-sidebar shell).
- Round history: R1 `pr-7-review.md` (REJECT) → R2 `pr-7-review-r2.md` (APPROVE, project clone) →
  R3 `-r3` (CHANGES REQUESTED) → R4 `-r4` (APPROVE, Q3 amendment) → R5 `-r5` (APPROVE) →
  R6 `-r6` (CHANGES REQUESTED, B1) → **R7 `-r7` (APPROVE, B1 closed)**.
- Still open, non-blocking: **N1** duplicate CTA on the `/industri/pilih-syarikat` empty state
  (R1 m1, carried — the fix recorded in `03-dev/README.md` fix-round-1 is not in the tree);
  **N2** the three non-primary KPI cards' top hairline now computes `3px transparent` instead of
  the design's `1px --el-garis` (design Q1 signal 1 needs a [Design] ack); N3–N6 advisories, `-r5` §6;
  new in R7: **N7** thin headroom at 1241 (~5-10px of content per card), **N8** card 2's chip+link
  footer wraps at 1241 (row 185px vs 167 — all four cards stay level), **N9** the 455→219.75px step
  at the 1240/1241 boundary. None block.
- Ship/build gate: PR **#796 is merged** at `88b150a4`; R7 is 4 uncommitted lines on top of it.
  `public/build` is from **15:42**, the source from **16:03**, and the built layout CSS contains
  **no** 960px-and-up KPI clamp at all — **build before QA**, then [Git] ships the round.

---

> **Below: R1 (2026-12-08), kept for the finding trail. Superseded by R6.** Its B1/B2 are closed by
> measurement; its minors are closed, re-stated or carried in `-r5` §6.

**R1 VERDICT: REJECT — 2 blocking, 15 non-blocking**

- Reviewer: [CR] · 2026-12-08 · node workforce-win11
- Under review: `C:/Users/Admin/Downloads/mylrmp2-irfan_dev/mylrmp2-irfan_dev` (7 files, `+187 / -40`)
- Baseline: `C:/Users/Admin/AppData/Local/Temp/pristine/mylrmp2-irfan_dev` (pristine client zip)
- Dev: `03-dev/README.md` (deviations 1–5) · patch `03-dev/mylrmp-tc001-003-vue.patch`
- Spec: `01-spec/TC-00{1,2,3}-{spec,acceptance}.md` · Design: `02-design/README.md` + `TC-00{1,2,3}/README.md`
- Prior rounds: `04-cr/pr-7-review.md` (R1), `04-cr/pr-7-review-r2.md` (R2, approved the project-clone tree
  `C:/Users/Admin/work/mylrmp2`). **This tree is not that tree** — see a6.
- Review only: no client file was edited, no build, no server, no install.
- This file supersedes the earlier same-day CR pass, preserved at `README-firstpass-2026-12-08.md`. Every row
  below was re-verified or newly measured; that pass's `a8` ("baseline alignment — not statically decidable")
  is now **B2**, decided by rendering rather than left as a question.

Scope, the nav re-order, the busy/empty states and the additivity of both CSS blocks hold up. Two things do
not, and both are in the TC-001 primary KPI card: its emphasis is computed away by a higher-specificity rule,
and the chip it gained pushes the card's value off its neighbours' baseline. The TC-003 within-tile hierarchy
that design Q7.2 specifies was never written. Every fix below is a few lines, not a rework.

Severity key — **blocking**: an AC fails · **major**: a design clause is unimplemented, ship-blocking in
practice · **minor**: user-visible defect, fix this round · **advisory**: note, no action required before
approval. The closing group-chat line counts every non-blocking row as "advisory".

---

## Findings

| id | severity | file:line | issue | required fix |
|---|---|---|---|---|
| **B1** | **blocking** | `resources/js/Layouts/IndustriLayout.vue:709-712` (rule), `resources/js/Pages/Industri/Dashboard.vue:154` (card) | The primary-card emphasis never renders. `.industri-shell .kpi.kpi-utama` is (0,3,0) and loses to `.portal-shell:is(.pegawai-shell,.industri-shell) .kpi-row .kpi` at `app.css:7876` (0,4,0), whose `border: 1px solid var(--el-garis)` and `box-shadow: var(--el-bayang)` set the same longhands. The rule **does match** the element (stylesheet scan) — it is only outranked. Measured in Chromium at 1440/960/480: primary `border-top: 1px solid rgb(228,231,236)` and the plain shadow, **identical to the other three cards**. At F1/F3 (`tindakan.length === 0`) the chip and footer link are absent by design, so card 2 is indistinguishable → **AC3 "one card … visually distinct" FAILS**, and design Q1 signal 1 (3px `--el-biru` top border) is dead code. | Raise the specificity above (0,4,0): `.portal-shell.industri-shell .kpi-row .kpi.kpi-utama { border-top: 3px solid var(--el-biru); box-shadow: 0 6px 16px -8px var(--shadow-blue, rgba(50,50,93,.25)), var(--el-bayang, var(--stripe-shadow-sm)); }` — order-independent. `.industri-shell .kpi-row .kpi.kpi-utama` (0,4,0) also works but relies on the layout stylesheet loading after `app.css`; prefer the (0,5,0) form. Verified: restores `3px` / `rgb(79,70,229)` and the raised shadow, other cards stay `1px` grey. Do **not** "fix" it by editing `app.css:7876`. Apply the same fix at `work/mylrmp2/resources/js/Layouts/IndustriLayout.vue:729` (a6). |
| **B2** | **blocking** | `resources/js/Pages/Industri/Dashboard.vue:155-163` + `Layouts/IndustriLayout.vue:713-715` | The `kpi-chip` lives inside `.kpi-lbl`, so it changes the label row height **on the primary card only**: `.kpi-lbl` has no min-height above 480px and `flex-wrap: wrap` lets the chip wrap at ≤960px. Measured value-top offsets within one grid row: **+5px @1440** (chip one line; label 21px vs 16px), **+29px @960** and **+12px @480** (chip wraps; label 45px, while the ≤480 `min-height: 2.6em` = 32.5px is below it). Fails **AC3 "aligned baselines"** and design shared rule 5 at every AC-audited width. | Move `<span class="kpi-chip">` out of `.kpi-lbl` to the start of `.kpi-foot` (that row already wraps and sits *below* the value, so it can never shift it) and drop `flex-wrap: wrap` from `.kpi.kpi-utama .kpi-lbl`. Keep the ≤480 `.kpi-lbl` min-height. |
| M1 | major | `resources/css/app.css:8458-8503` (banner), base size `app.css:1334` | TC-003 design Q7.2 ("primary KPI value 28px > secondary 16px/500, labels 12px caps, identical 16px tile padding") is not implemented. `.rvp-tile` adds `min-width: 0; min-height: 190px` and nothing else; the banner's only `.tile-stat`-related line is `.rvp-tile .tile-stats { margin-top: auto }`, so **both** figures in a tile render at the base `24px` (`app.css:1334`) and there is no padding rule. The within-tile hierarchy design Q7.2 defines is absent → AC4's "one defined visual hierarchy" clause is unmet. Undisclosed: deviations 1–5 do not mention it. | Inside the same banner, additively: `.rvp-tile { padding: 16px }`; `.rvp-tile .tile-stat:nth-child(1) .tile-stat-n { font-size: 28px }`; `.rvp-tile .tile-stat:nth-child(2) .tile-stat-n { font-size: 16px; font-weight: 500 }`; `.rvp-tile .tile-stat-lbl { font-size: 12px; letter-spacing: .04em; text-transform: uppercase }`. No existing rule touched. |
| M2 | major | `resources/js/Layouts/IndustriLayout.vue:242` | Plain-leaf external links (Akaun → "Pratonton Borang SRS", "Aplikasi Mudah Alih") carry `target="_blank"` but no new-tab affordance: `:title="rel ? item.label : undefined"`, no `sr-only` hint in this branch, no up-right-arrow icon. Design TC-001 §Q2 + shared rule 2 require icon **+** `title="Buka tab baharu"` as the paired signal; today the state is unannounced to sighted and screen-reader users alike. R2 §5 closed exactly this as M1 in the project clone — this tree does not contain the fix. | Mirror the child branch (`:227`): arrow icon after the label, `:title="rel ? item.label : t('Buka tab baharu')"`, and `<span v-if="tabBaharu(item)" class="sr-only"> ({{ t('dibuka dalam tab baharu') }})</span>`. |
| m1 | minor | `resources/js/Pages/Industri/PilihSyarikat.vue:35-44` + `:61` | The new empty state duplicates rather than replaces the existing prompt: with `syarikat.length === 0` the page renders the empty block **and** the pre-existing `<p class="ej-meta pl-lain">Syarikat anda tiada dalam senarai? … Mohon mewakili syarikat</p>` — two identical `Mohon mewakili syarikat` links to `/industri/mewakili`, and copy that contradicts itself ("Tiada syarikat dalam senarai" then "Syarikat anda tiada dalam senarai?"). | `<p v-if="syarikat.length" class="ej-meta pl-lain">` — one attribute; the footer keeps its meaning for the non-empty list. |
| m2 | minor | `resources/js/Pages/Industri/PilihSyarikat.vue:42` | `'Anda belum terdaftar…'` — *terdaftar* is Indonesian. The repo uses *berdaftar* 101× in `resources/js`; this is the only *terdaftar*. Client-facing Malay copy. | `'Anda belum berdaftar sebagai pemilik atau ejen mana-mana syarikat. Mohon mewakili syarikat untuk mula.'` |
| m3 | minor | `resources/js/Pages/Industri/PilihSyarikat.vue:68` | `.pl-baris-emas { border-left: 3px solid … }` with no matching transparent border elsewhere: the current company's row content sits **3px right** of its neighbours (measured 29px vs 32px content-left at 1440; `box-sizing: border-box` comes from `.industri-shell *`, so no overflow — a shift, not a break). R2 §7 N1 fixed this with a transparent border; absent here. | `.pl-senarai li { border-left: 3px solid transparent; }` before the accent rule. |
| m4 | minor | `resources/js/Pages/Industri/PilihSyarikat.vue:78-80` | `prefers-reduced-motion` only slows the spinner (`animation-duration: 2.4s`) — it still animates indefinitely, so the block does not deliver what it names. R2 §7 N2 required `animation: none`. | `animation: none` (keep the static ring). The "Sedang bertukar…" wording plus `aria-busy` already carry the state. |
| m5 | minor | `resources/js/Layouts/IndustriLayout.vue:715` | `align-items: flex-start` in `.kpi.kpi-utama .kpi-lbl` (0,4,0) is overridden by `app.css:7880` `.kpi:is(.accent-*) .kpi-lbl { align-items: center }` (0,5,0) — dead declaration. | Delete it, or raise the specificity if the intent was real. |
| m6 | minor | `Layouts/IndustriLayout.vue:533` + `app.css:7883` | Design TC-001 "Design-system alignment" asked for `v-brand` → `--el-biru-gelap` and the `accent-brand` label dot → `--el-biru-gelap` ("one indigo family"). Delivered: value and dot stay green (`var(--brand)`). Undisclosed. The white-card / `--el-garis` / `--el-bayang` pillars of that same block already exist at `app.css:7876-7882`, so only these two lines are outstanding. | Add the two overrides, or record the deviation in `03-dev/README.md` with [Design] sign-off. |
| a1 | advisory | `resources/css/app.css:8497-8499` | Three banner rules are anchored `.portal-shell.pegawai-shell …` rather than starting with `.rvp-` (deviation 2). **Accepted**: each carries `.rvp-topbar`, no `.portal-shell` rule is edited, and deleting the block leaves both portals unchanged. The "pure" `.rvp-topbar :is(…)` form would be (0,2,0) and lose to `app.css:7831`'s ≤480px `width/min-width: 36px` compaction (0,4,0), silently dropping the 44px width — the anchor is necessary, not sloppy. It also fixes R2's N-b: `.hdr-cari` is the real search button (`app.css:5180`), not the inert wrapper `.topbar-cari`. | none — keep as delivered; [Design] to note the exception. |
| a2 | advisory | `resources/js/Layouts/IndustriLayout.vue:738,748` | The 480px block repeats `repeat(2, minmax(0,1fr))` already in force at ≤959px (`:693`) and re-pads a bar that already has `padding-inline` (`app.css:7831` block). Harmless, but it reads as if 480px were the first 2-col breakpoint. | optional: keep only what differs (32px values, 2.6em label, 44px targets). |
| a3 | advisory | `resources/css/app.css:8490` | `.rvp-tile { grid-column: 1 / -1 }` at 480px is redundant: `.module-grid` is already 1 column at ≤599px (`app.css:1021`) — and `display: grid` on `.module-grid` does make the property valid, so it is redundancy, not a bug. | none. |
| a4 | advisory | `resources/js/Pages/Industri/PilihSyarikat.vue:76` | The 480px full-width/44px button rule duplicates the existing ≤760px `.pl-senarai > li > button` rule (`app.css:7125`). | none. |
| a5 | advisory | delivery tree root | `node_modules/` is in the delivered tree (absent from baseline, covered by `.gitignore`). It is a build artefact of the parallel Vite run, not source. | [Git]: stage the 7 paths only. |
| a6 | advisory | cross-tree | Two divergent trees exist. `C:/Users/Admin/work/mylrmp2` (staged, approved in R2) carries a different `.rvp-*` banner (`.rvp-tile { padding: 16px }`, the 28/16 tile split, a `.rvp-`-first topbar rule) and already fixes M2; **B1 exists in both** (`work/mylrmp2/…/IndustriLayout.vue:729`). Nothing states which tree ships, and Dev's deviation 3 correctly records that this copy has no remote. | [Dev]/[Git] state the shipping tree; B1 must be fixed in whichever ships. |
| a7 | advisory | `resources/js/Layouts/IndustriLayout.vue:711` | `var(--shadow-blue, rgba(50,50,93,0.25))` — `--shadow-blue` is not a global token; it is defined on `.industri-shell` at `:359` and the literal fallback duplicates that value. | optional: drop the literal. |

**Counts:** 2 blocking; 15 advisory = major 2 + minor 6 + advisory 7.

---

## §1 Scope, patch identity, and what could not be verified

| # | Check | Result |
|---|---|---|
| 1 | Scope — `diff -rq` baseline vs client, whole tree | **7 files, 0 added, 0 removed**: 5 `.vue` + `resources/css/app.css` + `config/mylrmp-modules.php`; the only other node is `node_modules/` (a5). **0** `.blade.php`, 0 `app/`, `routes/`, `database/`, `bootstrap/`, `tests/`, `package.json`, `composer.json`, i18n. `sidebarPortal.ts` untouched. **PASS** |
| 2 | Patch identity | `git apply --check` exit 0 against the pristine zip; applied; **7/7 files `cmp`-identical** to the delivered tree. The patch is the reviewable diff. **PASS** |
| 3 | `app.css` is a pure append | `diff -u \| grep '^-' \| grep -v '^---'` → **0** removed/modified lines; 8456 → 8503 lines; the baseline byte-prefix is unchanged. `.portal-shell` rules byte-identical follows from this. **PASS** |
| 4 | SFC validity — `@vue/compiler-sfc` from the tree's own `node_modules` | 5/5 `.vue`: **0 parse, 0 template, 0 style errors, 0 duplicate attributes**; brace balance 0; 1 `<template>` + 1 `<script setup>` each; `PilihSyarikat` 0→1 style block (scoped), `IndustriLayout` stays 1 (**unscoped**, so no `[data-v-*]` specificity bonus — which is what makes B1 a cascade loss rather than a tie). **PASS** |
| 5 | `industri_nav` re-order | Bracket-aware parse of both files: **23 entries, 0 lost, 0 added, 0 duplicated**; every module's `elesen/code/key/icon/status` identical; **all child label sequences identical** (racun 6, epremis 6, ehtp 3, epco 3, eimport 6, eiklan 4, eexam 2, iservices 3, baja 4); only two section orders changed — `RACUN → e-Premis → e-HTP → e-PCO → e-Iklan → e-Exam → i-Services → e-Lesen LRMP → e-Import → BAJA` (= design Q2) and the Akaun external pair last. **PASS** |
| 6 | Cascade / computed values | Minimal harness built from the **real** `app.css` + the layout's **real** `<style>`, rendered in Chromium; `getComputedStyle` plus a stylesheet match scan. B1 and B2 measured (§2). **FAIL** |
| 7 | Custom properties | `--el-biru`, `--el-biru-gelap`, `--el-pautan`, `--el-garis`, `--el-bayang` defined `app.css:7670-7671` on `.portal-shell:is(.pegawai-shell,.industri-shell)`; `--blue-bg` `:63`; `--stripe-shadow-sm` `:79`; `--shadow-blue` on `.industri-shell` (`IndustriLayout.vue:359`); sidebar `--text-4` at `:7677`. Every `var()` in the new code resolves; no undefined token. **PASS** |
| 8 | Specificity of the other new rules | `.rvp-tile` (0,1,0) has no competitor (base `.mod-tile` at `app.css:1025` sets no `min-height`); `.rvp-nav .nav-a.nav-parent` (0,3,0) > `.portal-shell .nav-a` (0,2,0); 480px overrides are later at equal specificity; the industri 44px topbar rule (0,5,0) > `app.css:7831`'s 36px (0,4,0). **PASS** |
| 9 | Rail mode — no regression | A/B harness, identical DOM with and without `rvp-*` in `is-rel`, at 1440 and 480: **no delta**. `.portal-shell.is-rel:is(…) .sidebar :is(.nav-a,.nav-parent)` (0,5,0) still beats `.rvp-nav .nav-a.nav-parent` (0,3,0) → padding 0, 40×40 preserved. The rail concern did not reproduce and is not raised. **PASS** |
| 10 | HTML validity / nesting | No `<a>`/`<Link>` inside `<p>` other than the pre-existing `pl-lain` line; no nested interactive element; every `<ul>` child is `<li>`; SVG inside `<p>` is phrasing content; `<Link>` in the empty block sits in a `<div>`. **PASS** |
| 11 | Accessibility | `aria-current` / `aria-expanded` byte-identical (OfficerLayout template changes are class-only); overdue pairs `.st-rej` + clock icon + text; `.kpi-pautan:focus-visible` added; 44×44 at 480px covered for sidebar items, `.sidebar-togol` (already 44px, `app.css:905`, `:909`) and topbar controls. **PASS**, except the S1 primary signal (B1) — border/colour-only, and it does not render. |
| 12 | Not verifiable on this node | No PHP binary, no `vendor/`: `php -l`, `php artisan test`, `npm run build` / `vue-tsc` remain **QA/CI gates, not waived**. DOM ACs (AC5 `scrollWidth`, AC6 audits, value equality, flash/redirect) also need QA. |

## §2 Measurement — TC-001 KPI row (Chromium, the project's real CSS)

| width | primary card | row-mates | value offset | primary `border-top` |
|---|---|---|---|---|
| 1440 | label 21px, value y=64 | label 16px, value y=59 | **+5px** | `1px solid rgb(228,231,236)` |
| 960 | label 45px (chip wrapped), value y=88 | label 16px, value y=59 | **+29px** | `1px solid rgb(228,231,236)` |
| 480 | label 45px, value y=76 | label 33px, value y=64 | **+12px** | `1px solid rgb(228,231,236)` |

At 480px the grid is 2 columns (`221px 221px`), all four values are 32px, `scrollWidth 470 ≤ 480` — **AC5 and
AC6 pass**; it is only AC3 that fails. All four card backgrounds compute to `#fff` (the legacy `accent-*` tints
at `IndustriLayout.vue:519-521` lose to `app.css:7876` too), so the chip's `--blue-bg` pill does render —
B1/B2 are the card's *emphasis* and *alignment*, not its fill.

## §3 Per-task verdicts

| Task | Verdict | Blocking | Detail |
|---|---|---|---|
| TC-001 `/industri` + sidebar + nav | **REJECT** | B1, B2 | `04-cr/TC-001.md` |
| TC-002 `/industri/pilih-syarikat` | **PASS with minors** (m1–m4) | none | `04-cr/TC-002.md` |
| TC-003 `/pegawai` + sidebar | **FAIL on AC4** (M1), otherwise PASS | M1 | `04-cr/TC-003.md` |
| Shared rules / DoD (AC7/AC8/AC9) | **PASS** on scope and auditability; QA sign-off outstanding | — | this file, §4 |

## §4 Gates (not waived)

- **G1 — ship.** The corrected tree must land on `TC-001-003/gui-revamp` in the project clone
  (`work/mylrmp2`), `node_modules/` excluded, shipped by [Git] via `scripts/gh-ship.ps1`, with this review in
  the PR body. A Downloads tree is not a delivery (team rules; a6).
- **G2 — QA/CI.** `php -l`, `php artisan test`, `npm run build`, plus the DOM audits of §1 row 12.
- **G3 — re-review.** B1/B2 + M1/M2 + the two R2 regressions (m3, m4) verified on the corrected tree at
  1440/960/480. Re-review SLA 2h.

## Not raised, deliberately

- The legacy KPI tints (`IndustriLayout.vue:519-521`) also lose to `app.css:7876` on the same
  (0,3,0) < (0,4,0) margin. That is **pre-existing** and out of TC scope — and it is exactly why B1 must be
  fixed by raising specificity, never by reordering the stylesheets.
- `.rvp-nav .nav-a.nav-parent` vs the rail rule, and `.rvp-tile` vs `.mod-tile`, were checked as cascade
  risks and are clean (§1 rows 8–9). Recorded so a later reviewer does not re-raise them.

## Hand-off to [QA]

- **Blocking, one line each:** B1 — the primary KPI card renders no 3px border and no raised shadow
  (measured), so TC-001 AC3 fails at F1/F3. B2 — its value sits +5/+29/+12px below its row-mates at
  1440/960/480, so AC3's "aligned baselines" fails too.
- **Major:** M1 — TC-003 within-tile 28/16px hierarchy absent (AC4 hierarchy clause); M2 — external Akaun
  links open a new tab with no icon/title/sr-only hint.
- **Safe to test now:** TC-002 and the TC-003 panels/grouping/active states. Do not double-log m1, m3, a3, a4
  — they are known and listed.
- **Reproduce:** `getComputedStyle($0).borderTop` on the primary card must read `3px solid rgb(79,70,229)`;
  `.kpi-val` tops must be equal within a row at 1440/960/480.

[CR] reviewed TC-001..003 revamp - REJECT (2 blocking, 15 advisory).
