# PR #7 — Review R7: B1 close-out (KPI 2x2 clamp raised to 1240px) — fix round 6

- Reviewer: [CR] · 2026-12-08 16:10 (+08) · node `workforce-win11`
- Under review: `C:/Users/Admin/work/mylrmp2`, branch `fix/tc001-kpi-960` at `88b150a4`,
  **1 uncommitted file**: `resources/js/Layouts/IndustriLayout.vue`,
  `git diff --numstat` = **1 file, +4 / −0**, **1 hunk** (at EOF)
- Delivery tree: `C:/Users/Admin/Downloads/mylrmp2-irfan_dev/mylrmp2-irfan_dev`
- Baseline: `C:/Users/Admin/AppData/Local/Temp/pristine/mylrmp2-irfan_dev`
- Prior rounds: `pr-7-review.md` (R1) → `-r2` → `-r3` → `-r4` → `-r5` (APPROVE) →
  `-r6` (CHANGES REQUESTED, B1)
- Review only: no client file edited, no build, no server, no commit of the clone.
  Raw evidence: `%TEMP%/kpi-harness/cr-r7-*` (harness, builder, measure JSON, PNGs).

## VERDICT: **APPROVE** — B1 **closed**

The one blocking finding of R6 was "the clamp ends 110px early". The clamp now ends at
**1240px**, and B1's own acceptance conditions hold by re-measurement in a full shell
(242px sidebar in flow, real `app.css`, real extracted `<style>`): at **1241** the row is
**4 columns**, all four labels are **one 21px line** and all four values sit at the **same
58px** offset; at **1240** the row is **2×2** with equal widths and level values per row; no
horizontal scroll at 1440 / 1241 / 1240 / 1101 / 960 / 480. The round is **2 changed lines**
vs R6 and touches nothing else (§5). Approved for QA.

---

## §1 Method

Own harness, not the Leader's: `%TEMP%/kpi-harness/cr-r7.html`, built by `cr_r7_build.py`
from the **delivery tree**:

- `app.css` linked by absolute `file:///` URL — the real 8505-line file, not a copy.
- The layout's `<style>` extracted from `IndustriLayout.vue` with a **line-anchored** regex
  (`^<style>$ … ^</style>$`); the builder asserts the `1240px` rule is **present**, the
  `1100px` bound **absent** (stale-extraction tripwire), `--sidebar-w: 242px` and
  `display: flex` present, and **braces 139/139**, 5 media queries.
- Full shell: `.portal-shell.industri-shell` with the real 242px `.sidebar` in flow (brand,
  nav groups, footer toggle), `.main` with topbar and `.main-content` (padding 32/36,
  `overflow-y: auto`, 1400px filler), and the real `.kpi-row` markup incl. card 2's chip +
  link and card 4's footer.
- Chromium (`--headless=new`) via CDP: `Emulation.setDeviceMetricsOverride`, `innerWidth`
  read back in every sample, transitions/animations disabled. Geometry from
  `getBoundingClientRect`; label line count from `Range.getClientRects()` distinct tops;
  value offset = `.kpi-val` top − card top. Two probe builds:
  **`cr-r7.html`** (round as delivered) and **`cr-r7-4col.html`** (the same file with the
  clamp upper bound forced to `0px`, so the 4-column row stays on at every width — used only
  to locate the wrap threshold when neutralising the clamp).
- Raw JSON `cr-r7-measure.json`, `cr-r7-measure2.json`, `cr-r7-4col-fine.json`;
  PNGs `cr-r7-1241.png`, `cr-r7-1240.png`, `cr-r7-1200.png`.
- Font: `app.css` does not `@font-face` Inter, so the harness renders the cascade's fallback
  on this node — the same resolution the app gets here.

## §2 Measurement — real shell, sidebar expanded (242px), clamp as delivered

Widths, label lines and value offsets are per card; card tops are the grid rows.

| viewport | grid | card width | labels | value offset (1/2/3/4) | card tops | card h | horizontal scroll |
|---|---|---|---|---|---|---|---|
| 1440 | 4 × **269.5** | 269.5 | 21px, 1 line ×4 | **58 / 58 / 58 / 58** | 172.8 ×4 | 167 | none (doc 1440/1440, main 1198/1198) |
| 1366 | 4 × 251.0 | 251.0 | 21, 1 ×4 | 58 ×4 | 172.8 ×4 | 167 | none |
| 1280 | 4 × 229.5 | 229.5 | 21, 1 ×4 | 58 ×4 | 172.8 ×4 | 185 | none |
| 1242 | 4 × 220.0 | 220.0 | 21, 1 ×4 | 58 ×4 | 172.8 ×4 | 185 | none |
| **1241** | **4 × 219.75** | **219.75** | **21, 1 line ×4** | **58 ×4** | **172.8 ×4** | 185 | **none** (doc 1241/1241, main 999/999) |
| **1240** | **2 × 455.0** | 455.0 | 21, 1 ×4 | 58 ×4 | **172.8 / 335.8** | 147 | **none** (doc 1240/1240, main 998/998) |
| 1211 | 2 × 440.5 | 440.5 | 21, 1 ×4 | 58 ×4 | 172.8 / 335.8 | 147 | none |
| 1200 | 2 × 435.0 | 435.0 | 21, 1 ×4 | 58 ×4 | 172.8 / 335.8 | 147 | none |
| 1152 | 2 × 411.0 | 411.0 | 21, 1 ×4 | 58 ×4 | 172.8 / 335.8 | 147 | none |
| **1101** | **2 × 385.5** | 385.5 | 21, 1 ×4 | 58 ×4 | 172.8 / 335.8 | 147 | none (doc 1101/1101, main 859/859) |
| 1100 | 2 × 385.0 | 385.0 | 21, 1 ×4 | 58 ×4 | 172.8 / 335.8 | 147 | none |
| 1000 | 2 × 335.0 | 335.0 | 21, 1 ×4 | 58 ×4 | 172.8 / 355.8 | 167 / 147 | none |
| **960** | **2 × 315.0** | 315.0 | 21, 1 ×4 | 58 ×4 | 172.8 / 355.8 | 167 / 147 | none (doc 960/960, main 718/718) |
| **480** | **2 × 216.0** | 216.0 | 21, 1 ×4 | **52 ×4** (value 32px) | 152.8 / 329.8 | 161 / 123 | none (doc 480/480; sidebar `position: fixed` drawer) |

Widths are equal inside every row (offsets exactly 0.0px); heights equal inside every row by
grid stretch. `scrollWidth == clientWidth` on both `<html>` and `.main-content` at **every**
width above — no horizontal scroll anywhere, including the 1241/1240 boundary.

Screen-read of the two boundary widths (`cr-r7-1241.png`, `cr-r7-1240.png`): 1241 is four
cards with four single-line labels and one level number row; 1240 is a clean 2×2 with the
same widths per row and level numbers. No clipping, no overflow.

## §3 Grading of the three VERIFY items

| # | check | result |
|---|---|---|
| 1a | 1241: four labels one line, four value tops equal | **pass** — 4 × 219.75, labels 21px/1 line, offset 58/58/58/58, tops 172.8 ×4 |
| 1b | 1240: 2×2, equal widths, equal tops within each row | **pass** — 455/455, tops 172.8 (row 1) and 335.8 (row 2), offsets 58 ×4 |
| 1c | no horizontal scroll at 1440/1241/1240/1101/960/480 | **pass** — doc and `.main-content` scrollWidth == clientWidth at all six |
| 2 | only the media query changed vs R6 | **pass** — 2 lines changed, proven in §5 |
| 3 | scope 7 paths, 0 Blade, app.css pure append, delivery == clone | **pass** — §6 |

## §4 Threshold and headroom (recorded, not a block)

`cr-r7-4col.html` (clamp neutralised, 4 columns forced) locates the wrap of
"JUMLAH PERMOHONAN" exactly: **2 lines (32px, offset 69) at viewport 1200 and below;
1 line (21px, offset 58) from 1201**. Card is `content + 46px` (22px padding ×2, 1px border
×2), so the label needs **≈163.6px** of content and the 4-column row needs viewport
**≥1201** in this shell.

That 1201 is the same boundary R6 reported as 1211 because R6's shell reserved a 10px
scrollbar; this run's headless shell reserves none. The app styles its own scroller at
`.main-content::-webkit-scrollbar { width: 4px }` (`app.css:633`), so the real app sits
within ~1px/card of the numbers in §2, and the Leader's 248px-sidebar shell sits ~6.5px/card
below them (their 1241 = 213.3 vs my 219.75) — i.e. their effective boundary is ~1221.

Headroom at the delivered setting: **1240 clamp → 4 columns only from 1241**, which clears
the wrap point by 40px of viewport (~10px of content per card) in this shell and by ~20px
(~5px per card) in the Leader's narrower one. Positive in all three shells measured, so B1
is closed, but the margin is thin: a wider Inter instance on the owner's machine would eat
it. R6 preferred 1279 for that reason; 1240 is the value R6 named as the measured minimum and
it passes here — recorded as observation N7, not a block.

## §5 Round diff — exactly the clamp, nothing else

Proof of "only the media query changed": the R6-era source is recoverable from R6's own
evidence artifact (`r6.html`, built 15:57 from the then-current tree, whose embedded style
block contained the `1100px` rule). Diffing that extracted style block against the style
block extracted from the current SFC gives **one hunk, +2 / −2**:

```
-/* 960-1100px: four KPI cards cannot hold a two-word Malay label beside the sidebar; go 2x2 early. */
-@media (max-width: 1100px) and (min-width: 960px) {
+/* 960-1240px: … CR R6 B1 - the sidebar leaves <230px cards above that, so go 2x2 early. */
+@media (max-width: 1240px) and (min-width: 960px) {
   .industri-shell .kpi-row { grid-template-columns: repeat(2, minmax(0, 1fr)); }
 }
```

419 other lines of the block are byte-identical. Against `HEAD` (`88b150a4`) the whole file
differs by **one hunk, +4 / −0** at EOF — the rule and its comment — so no other part of the
SFC moved either. The comment was updated as B1 required ("update the `:758` comment");
line numbers are now comment `:758`, rule `:759-761`, `</style>` at `:762`.

## §6 Scope / rule-placement audit

| check | evidence | result |
|---|---|---|
| diff vs baseline = 7 source paths | `diff -rq` baseline vs delivery: `config/mylrmp-modules.php`, `resources/css/app.css`, `Layouts/IndustriLayout.vue`, `Layouts/OfficerLayout.vue`, `Pages/Industri/Dashboard.vue`, `Pages/Industri/PilihSyarikat.vue`, `Pages/Officer/Dashboard.vue` | **7/7, no extras** |
| 0 Blade | `diff -rq … | grep -ci blade` | **0** |
| non-source extras | `diff -rq` also lists `node_modules/` (only in the delivery tree) and `qa-evidence/` (untracked in the clone) | not source, not shipped |
| round shape | `git status` / `git diff --numstat` / hunk count | **1 file, +4 / −0, 1 hunk** |
| rule inside the additive TC-001 block | block banner `:707`; block runs to `</style>` `:762`; comment `:758`, media `:759-761` | **inside** |
| 959px block untouched | single hunk at EOF; `:692` (`@media (max-width: 959px)`) region unchanged | **untouched** |
| `app.css` untouched this round | clone mtime 14:04 vs source 16:03; not in `git diff` | **untouched** |
| `app.css` still a pure append | baseline 8456 → 8505 lines; **+49 / −0**; first 8456 lines byte-identical (md5 prefix match) | **pure append** |
| officer portal unaffected | selector requires an `.industri-shell` ancestor; officer root is `.pegawai-shell`; `.kpi-row` exists only in `Pages/Industri/Dashboard.vue` | **no effect** |
| delivery == clone | `md5sum` on all 7 paths | **7/7 SAME** |
| SFC validity | `@vue/compiler-sfc` parse + `compileScript` + `compileTemplate` + `compileStyle`: 5 files, 0 errors | **ALL_SFC_PASS** |

## §7 Non-blocking observations

- **N7 — thin headroom at 1241.** Clears the wrap by ~5-10px of content per card depending on
  the shell (§4). Fine as delivered; if the owner ever reports "JUMLAH PERMOHONAN" wrapping on
  a 1241-1279 viewport, the answer is the 1279 bound R6 also named, not a new bug.
- **N8 — card 2's footer wraps at 1241.** Chip + link need >174px, so at 219.75px cards the
  `PERLU TINDAKAN … menunggu tindakan anda` footer takes two lines and the row is 185px tall
  (167 at 1440, 147 from 1240 down). All four cards share the height by grid stretch, so the
  value row stays level and D3 is unaffected — cosmetic, not blocking.
- **N9 — the boundary step.** At 1240→1241 a card goes 455 → 219.75px (a 52% drop). That is
  the cost of switching 2×2→4-up, not a defect of this rule; the alternative (a shorter
  label) is a Design decision, out of this round's scope.
- R5's open items are untouched by this round and were **not re-reviewed**: N1 (duplicate CTA
  on `/industri/pilih-syarikat`), N2 (three cards' top hairline `3px transparent`, Design ack
  outstanding), N3-N6. They remain DoD items.

## §8 Gates

- **G1 — build (still open).** `public/build` in the clone is from **15:42**, the source from
  **16:03**. `IndustriLayout-CA0ylcNu.css` in the build contains **no** 960px-and-up KPI clamp
  at all (`grep` for `1240px` and `1100px`: 0 and 0) — it carries only the base 4-col and the
  ≤959 2-col rule. **Nobody can see this fix in the app until `npm run build` runs**, and the
  build output is tracked, so it must be committed with the round.
- **G2 — QA.** D3 re-run needs the rebuilt app at **1440 / 1241 / 1240 / 1101 / 960 / 480**
  with the sidebar expanded: expect 4 columns and level 58px value offsets at 1241, 2×2 and
  level per row at 1240 and below, single-line 21px labels everywhere, no horizontal scroll.
  QA Rev 4's FAIL was measured against the pre-fix tree (its own note: "fix unbuilt") — it is
  superseded, not contradicted.
- **G3 — ship.** The branch is `88b150a4` (already merged upstream as PR #796) plus these 4
  uncommitted lines: this round needs its own commit + PR (or follow-up branch) via [Git], and
  the `irfan_dev` version-tracking path per the team rules. CR does not push or merge.

## Hand-off

- **To [QD]/[QA]:** build, then run D3 at the six widths in §8/G2. The trap band is now
  **1201-1240** (2 columns — correct), not 1101-1210.
- **To [Git]:** commit `resources/js/Layouts/IndustriLayout.vue` (+ `public/build` after the
  build) on `fix/tc001-kpi-960`, then ship per `scripts/gh-ship.ps1`.
- **Not to be re-logged as new:** the 959→960 shell step, the print-hidden shell
  (`app.css:6358`), R5's N1/N2/N6, and N8/N9 above.

[CR] R7 - APPROVE (B1 closed).
