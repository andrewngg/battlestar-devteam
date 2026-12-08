# TC-001..TC-004 · QA report — tracking-branch build `irfan_dev` @ `5fb318e5` — **Run 1 of 3**

- Role: [QA] · node `workforce-win11` · 2026-12-08 17:10 (+08)
- Build under test: `irfan_dev` @ **5fb318e5** (`5fb318e5ffd6695480ea3561bc69bc5dad846e53`), base `64c153fa`
- Tree: `C:/Users/Admin/work/mylrmp2` — `HEAD == origin/irfan_dev == 5fb318e5`, branch `fix/tc001-kpi-960`,
  **clean** (`git status`: only untracked `qa-evidence/` from [Dev]); 6 commits over base
  (`d553b56c`, `4fd2bec8`, `3a40ec1a`, `a93306ba`, `88b150a4`, `5fb318e5`)
- Previous FAIL record kept as `05-qa/TC-001-004-report-r0.md` (build `88b150a4`; its numbering has D3 as **F-4** —
  this report's numbering starts at F-5 so the two files never collide)
- CR state: **R7 = APPROVE** (`04-cr/pr-7-review-r7.md`) for the D3 clamp on `88b150a4` + 1 uncommitted hunk.
  **No CR review exists for `5fb318e5`** (no `-r8` in `04-cr/`): the `.rvp-*` banner move is test-verified and
  CR-unreviewed → **C-0**.
- Method: every gate re-executed in this run; **no server used** (a `php artisan serve` from 14:24 exists on this
  node, not started by QA and not touched), no build, nothing written into the delivery tree. Browser work is a
  `file://` harness that links the **shipped** stylesheets resolved from `public/build/manifest.json`, in production
  order (`app-DhgFMB-F.css` → `IndustriLayout-BIHhN6A6.css`), Chromium via CDP
  `Emulation.setDeviceMetricsOverride`, `innerWidth`/`clientWidth` read back at every sample, `mobile=true` at ≤480
  (overlay scrollbars, as on a phone).

---

## VERDICT: **CONDITIONAL PASS** — 15 PASS · 9 CONDITION · **0 FAIL** · **0 OPEN**

Both blockers the r0 FAIL named are **closed and verified on this build**:

1. **D3 / TC-001 AC3 — closed.** The clamp ships: `IndustriLayout.vue:759`
   `@media (max-width: 1240px) and (min-width: 960px)` → compiled into the chunk as
   `@media (width<=1240px) and (width>=960px){.industri-shell .kpi-row{grid-template-columns:repeat(2,minmax(0,1fr))}}`.
   Measured: **4 equal tracks above 1240**, **2 equal tracks at 1240 … 960**, labels one 21 px line, value offsets
   58/58/58/58, **no horizontal scroll at any of the 12 widths** (§4).
2. **F-2 / BingkaiTugasTest — closed.** `php artisan test --filter=BingkaiTugasTest` = **4 passed, 1 skipped,
   49 assertions**; the stylesheet ends with the 8 anchors and the `.rvp-*` banner ends **above** the first anchor
   (`app.css`: banner end 743 444 < first anchor 743 470). `5fb318e5`'s `app.css` change is a **pure block move**
   (16 insert / 15 delete; rule multiset identical, §6).

The run still does not bank, for reasons **none of which is a defect of this build**:

- **9 AC clauses are conditional** because they need the served app (render with fixtures, active state per route,
  POST→redirect→flash, drawer *handlers*). Those clauses were already conditional in r0 (C-5), and the QA mandate
  on this node is static/harness-only (`00-brief/final-report.en.md:174`).
- **C-1 — the full suite cannot be run to completion here.** It ran 40 min and was killed before Pest printed a
  summary; 49 `⨯` marks across 18 classes were seen, but **another `artisan test` process was running in the same
  tree at the same time** (`Win32_Process`: `artisan test --filter=BingkaiTugasTest` and
  `artisan test tests/Feature/EpayTest.php`, created 17:02:34, not started by this run), so those marks are
  contaminated and **not attributable** to the build.
- **C-0 — CR approval does not cover this head** (R7 approved `88b150a4` + the clamp hunk; `5fb318e5` adds the
  banner move plus the `public/build` rebuild).
- **Two classes were red before this change and are still red**: F-1 (`AgihanTeknikalTest`, order-dependent) and
  **F-5** (`IndustriNavTest`, 2 deterministic assertions — reproduced **identically on base `64c153fa`**).

Under the signoff rule (three consecutive full runs, zero OPEN **and** zero CONDITION, any fail/flake/skip resets)
this run is **1 attempted, 0 banked**; the next attempt is again r1.

---

## 1. Gate 1 — change-set verify: **PASS**

`evidence/tc-001-004-r1/run1/artefact-gates.txt`

| check | measured | verdict |
|---|---|---|
| paths in `64c153fa..5fb318e5` | 357 = **7 source + 350 `public/build`** | PASS |
| source paths (numstat) | `config/mylrmp-modules.php` +24/−22 · `resources/css/app.css` +50/−0 · `Layouts/IndustriLayout.vue` +61/−3 · `Layouts/OfficerLayout.vue` +3/−3 · `Pages/Industri/Dashboard.vue` +13/−2 · `Pages/Industri/PilihSyarikat.vue` +31/−2 · `Pages/Officer/Dashboard.vue` +9/−3 | PASS — exactly the 7 |
| added / deleted | **0 A / 0 D** (all 7 `M`) | PASS |
| `app/`, `routes/`, `database/`, `resources/views/`, `tests/`, `composer.*`, `package*.json`, `vite.config` | **0 paths** | PASS |
| legacy Blade | 135 view files at base, 135 at HEAD, `git diff --name-only … -- resources/views` = **0**; spot blob equality: `industri/dashboard.blade.php`, `layouts/industri.blade.php` byte-identical to `64c153fa` | PASS (B1 stays closed) |
| `php -l config/mylrmp-modules.php` | `No syntax errors detected` (PHP 8.3.37) | PASS |
| working tree | clean — **the tree is the build** (last round's uncommitted hunk is now committed) | PASS |

## 2. Gate 2 — PHP gates (re-executed)

`run1/php-gates.txt`, `run1/quiet-window-recheck.txt`, `run1/indusrinav-standalone.txt`,
`run1/indusrinav-base-64c153fa.txt`, `run1/bingkai-node-gate.txt`

| gate | command | result | verdict |
|---|---|---|---|
| G2a | `php artisan test --filter=Navigasi` | **6 passed, 1 skipped, 138 assertions** (45.7 s) | PASS |
| G2b | `php artisan test --filter=EjenSyarikatTest` | **7 passed, 465 assertions** (11.8 s) | PASS |
| G2c | `php artisan test --filter=BingkaiTugasTest` | **4 passed, 1 skipped, 49 assertions** (2.5 s) — **F-2 closed** | PASS |
| G2d | `php artisan test tests/Feature/AgihanTeknikalTest.php` | **5 passed, 224 assertions** alone (F-1 unchanged) | PASS (alone) |
| G2e | `php artisan test tests/Feature/IndustriNavTest.php` | **2 failed, 4 passed, 42 assertions** — `:68`, `:88` (group order) | **F-5**, identical on base |
| G2f | `php artisan test` (full order) | **not completed** — 40 min, killed before its summary; 49 `⨯`, 18 classes; foreign test process in the same tree | **C-1** |

The skipped `BingkaiTugasTest` case is a Windows artefact: the test runs `shell_exec('command -v node')`, which
under `cmd.exe` prints *"'command' is not recognized"*, so the test marks itself skipped. The gate itself was
executed directly — `node tests/rujukan/bingkai.mjs` (node v26.12.1) → **exit 0** and the exact sentence the test
asserts: *"…every item is a link or a button, a locked one stays readable, one chip, one main button."*
Recorded as **F-6** (pre-existing portability defect in the test, not in the build).

## 3. Gate 3 — shipped bundle vs source: **PASS**

`run1/artefact-gates.txt`, `run1/harness-build.txt`

| artefact | measured |
|---|---|
| `manifest.json` entries | 344; **0** entries whose file is missing on disk |
| `resources/css/app.css` | `assets/app-DhgFMB-F.css`, 629 951 B, `sha256 45d70e22bf196b3e…` |
| `_IndustriLayout-BIHhN6A6.css` | `assets/IndustriLayout-BIHhN6A6.css`, 14 553 B, `sha256 f0092749195f19be…` |
| clamp in shipped chunk | **`@media (width<=1240px) and (width>=960px)` present** (lightningcss range form of the source rule) |
| old clamp in chunk | `width<=1100px` **absent** |
| `.kpi-row` rules in chunk | base `repeat(4,1fr)`; `@media (width<=959px)` 2-up; **`@media (width<=1240px) and (width>=960px)` 2-up** |
| source | `IndustriLayout.vue:759` clamp present, 762 lines, `max-width: 1100px` **0 hits** |
| `.rvp-*` banner in shipped `app.css` | present (`.rvp-topbar`, `.rvp-sidebar`) |
| `public/build` tracked on purpose | 350 files at HEAD; `.gitignore:17` documents why (deploy host has no Node) |

The first harness draft used a bare `<input>` inside `.topbar-cari`; that is not what ships (CarianPantas renders a
`.hdr-cari` button that collapses to 36–40 px below 640 px), and it produced a false 460 px `scrollWidth` at 390.
The harness was corrected to the real control and **every figure below is from the corrected build** — which is why
the 390 sample reads `clientWidth 390 / scrollWidth 390`.

## 4. Gate 4 — rendered geometry, 12 widths: **PASS (D3 closed)**

`run1/company-measure.json`, `run1/company-<w>.png`, `run1/harness-company.html`, `run1/harness-build.py`

| viewport | tracks | card w | card h (per row) | label h / lines | value offset | h-scroll | AC3 |
|---|---|---|---|---|---|---|---|
| 1440 | 4 | 269.5 ×4 | 170.75 | 21 / 1 | 58 ×4 | no | PASS |
| **1241** | **4** | **219.75 ×4** | 191 | 21 / 1 | 58 ×4 | no | PASS |
| **1240** | **2** | **455 ×2** | 149.25 | 21 / 1 | 58 ×4 | no | PASS |
| 1200 | 2 | 435 ×2 | 149.25 | 21 / 1 | 58 ×4 | no | PASS |
| 1150 | 2 | 410 ×2 | 149.25 | 21 / 1 | 58 ×4 | no | PASS |
| **1101** | **2** | **385.5 ×2** | 149.25 | 21 / 1 | 58 ×4 | no | PASS |
| **1100** | **2** | **385 ×2** | 149.25 | 21 / 1 | 58 ×4 | no | PASS |
| **960** | **2** | **315 ×2** | 170.75 / 149.25 by row | 21 / 1 | 58 ×4 | no | PASS |
| 959 | 2 | 455.5 ×2 | 149.25 | 21 / 1 | 58 ×4 | no | PASS |
| 768 | 2 | 360 ×2 | 170.75 / 149.25 by row | 21 / 1 | 58 ×4 | no | PASS |
| 480 | 2 | 216 ×2 | 167 / 125.25 by row | 21 / 1 | 52 ×4 | no | PASS |
| 390 | 2 | 171 ×2 | 167 / 145.5 by row | **21 / 37.5** | **68.5** / 52 / 52 / 52 | no | PASS with **N-6** |

- The 960–1239 px band that failed on `88b150a4` (4 unequal tracks 147.52/145.58/149.33/145.58, labels 32/32/21/21,
  offsets 69/69/58/58) is **gone**: at every width in the band the row is 2 **equal** tracks, one label line, level
  values — with the real 242 px sidebar in flow, which is the condition CR R6 named.
- **1241 → 1240 is a clean switch**: 219.75 ×4 → 455 ×2, no intermediate 4-up band.
- Exactly one primary card: one `.kpi.kpi-utama` with `border-top: 3px rgb(79,70,229)`, the other three
  `3px rgba(0,0,0,0)`. One `PERLU TINDAKAN` chip, on card 2.
- My widths differ from the hand-off by ~2.5 px (219.75 vs 217.25 at 1241; 455 vs 450 at 1240) because the content
  box differs slightly (search control / padding), not the rule. The *pattern* — 4 equal above 1240, 2 equal inside
  the band — reproduces exactly.
- **N-6 (pre-existing):** at 390 card 1's `JUMLAH PERMOHONAN` wraps to 2 lines, so its value sits 68.5 px against
  52 px for the others (`company-390.png`). 390 is outside AC3's audited widths (1440/960/768/480).

### 4b. Off-canvas drawer — CSS half (`run1/drawer-state.json`)

| width | closed | open (`is-laci`) | backdrop | h-scroll |
|---|---|---|---|---|
| company 959 / 768 / 480 | `translateX(-242px)` | `left 0`, sidebar visible | full viewport, `rgba(6,27,49,.45)`, z 55 | none |
| officer 959 / 768 / 480 | `translateX(-264px)` | `left 0` | full viewport, same | none |

The Vue handlers (hamburger click, backdrop click, Escape) are **not executed** — C-5.

## 5. Gate 5 — officer shell (TC-003): **PASS (measured halves)**

`run1/officer-measure.json`, `run1/officer-<w>.png`

| width | tiles | module grid | sidebar | nav rows | nav min height | topbar controls | h-scroll |
|---|---|---|---|---|---|---|---|
| 1440 | 11 | 4 × 265.5 | 264 static | 16 | 24 | 40×40 (desktop size) | no |
| 960 | 11 | 2 × 305 | 264 static | 16 | 24 | 40×40 | no |
| 768 | 11 | 2 × 361 | 264 **fixed** (drawer) | 16 | 24 | 40×40 | no |
| 480 | 11 | 1 × 448 | 264 fixed | 16 | **44** | **10/10 ≥ 44×44** | no |
| 390 | 11 | 1 × 358 | 264 fixed | 16 | **44** | **10/10 ≥ 44×44** | no |

`.tile-stat-n` is 28 px at desktop and **26 px at ≤480** (the amendment's rule); two stats per tile throughout.
The amber `Dalam talian` pill in the 390 capture is `.status-talian`, which `app.css:5143` makes `position: fixed`
(a toast): it is in the 44 px list but takes no bar space, and the harness renders it unconditionally because no JS
dismisses it.

## 6. Gate 6 — F-2 (stylesheet tail): **PASS**

`run1/artefact-gates.txt` §6, `run1/bingkai-node-gate.txt`

- `app.css` 8 506 lines; ends with the eight `/* ═══ Skrin: … ═══ */` anchors, each exactly once;
  `assertStringEndsWith("\n\n" + hujung)` holds.
- Banner end marker `/* === end .rvp-* === */` at offset **743 444**, first anchor at **743 470** → banner fully above.
- `5fb318e5` vs its parent: `resources/css/app.css` **+16/−15**, and the multiset of `.rvp-*` rules/comments in the
  two blobs is **identical** (25 lines) → pure move, no rule changed. `IndustriLayout.vue` in the same commit:
  **+4/−0** (the clamp block).
- The node gate behind the skipped PHP case passes (exit 0, asserted sentence present).

## 7. Gate 7 — nav integrity (AC1): **PASS**, plus **F-5**

`run1/nav-base.txt`, `run1/nav-head.txt`, produced by `run1/nav-audit.php` (boots the clone, flattens both versions
of `config/mylrmp-modules.php` into `label | route | params | can | external | parent | elesen` tuples)

- **55 leaves / 55 distinct (label, route, params, can, external) pairs / 0 duplicates**, at base **and** at HEAD.
- `diff` of the two sorted full signatures (including parent group and the `elesen` flag): **IDENTICAL**. So
  `e-Lesen LRMP`'s five links and `e-Import`'s six are all still produced, with the same gates, `external` flags and
  parents; the `modules.php` diff (+24/−22) is a construct change, not a link change. **0 lost, 0 duplicated,
  0 url-changed.**
- `NavigasiTest`'s "every link a role is shown opens for that role" (6 passed / 138 assertions) covers reachability.

**F-5 (new, pre-existing):** `tests/Feature/IndustriNavTest.php:68` and `:88` fail **deterministically** (1.9 s /
0.3 s, 42 assertions, no DB) on the *order* of the top-level groups: expected
`[RACUN, e-Lesen LRMP, e-Iklan, i-Services, BAJA]`, actual `[RACUN, e-Iklan, e-Lesen LRMP, i-Services, BAJA]`; with
e-Lesen off, expected `e-Import` at index 4, actual last. **Same two failures, same expected/actual arrays, on base
`64c153fa`** (`run1/indusrinav-base-64c153fa.txt`, run from a `git worktree` of the base with `vendor/` junctioned):
the test's pinned order was already stale before this change. Not a fail of this build — but it means
`php artisan test` was **never green** on this repo, which is what blocks AC7's test clause (C-7).

## 8. Findings

| id | kind | severity | detail |
|---|---|---|---|
| **F-1** | pre-existing, order-dependent | record only | `tests/Feature/AgihanTeknikalTest.php:258`: **passes alone** (5 passed / 224 assertions, G2d), fails in full order. Introduced by `db25a30a`, an ancestor of `origin/irfan_dev`; this change touches no PHP, no test, no service. |
| **F-5** | pre-existing, deterministic | **blocks any "suite green" claim** | `tests/Feature/IndustriNavTest.php:68,88` — nav group order; reproduced identically on base `64c153fa` (§7). Needs an owner: either the test's pinned order is the stale artefact, or an earlier PR reordered `industri_nav`. |
| **F-6** | pre-existing, test portability | record | `BingkaiTugasTest:32` uses `shell_exec('command -v node')`, impossible under `cmd.exe`, so the node gate is **skipped** on Windows. Passes when executed directly (`node tests/rujukan/bingkai.mjs`, exit 0). Fix: `exec('node --version')` or `Process` with a resolved path. |
| **N-6** | carried observation | not blocking | 390 px: card 1 label wraps (37.5 px), value offset 68.5 vs 52. Pre-dates the change and is outside AC3's audited widths. |
| **N-7** | carried observation | cosmetic | The ≥960 band keeps the desktop 24 px row margin where ≤959 uses 20 px. |
| **N-8** | environment | record | A `php artisan serve --host=127.0.0.1 --port=8000` has been running since 14:24 against this clone (not started by QA, not used). |
| **N-9** | environment | record | A **second QA instance was writing this project tree during this run**: the r0 report reappeared at 16:36 under the `-r1` name, `evidence/tc-001-004-run1a/` and a re-sorted `evidence/tc-001-004-r0/` appeared, and two `artisan test` processes this run did not start were live at 17:02 (`Win32_Process`). The r0 FAIL record is preserved as `TC-001-004-report-r0.md`; **this run's evidence is self-contained under `evidence/tc-001-004-r1/run1/`**. Whoever owns the second instance must not overwrite r1. |

## 9. Acceptance matrix — 24 ACs: **15 PASS · 9 CONDITION · 0 FAIL · 0 OPEN**

| Task | AC | Verdict | Evidence / why |
|---|---|---|---|
| TC-001 | AC1 nav completeness | **PASS** | §7: 55-link multiset identical base↔HEAD incl. parent and gates; 0 lost / 0 duplicated / 0 url-changed; `NavigasiTest` 6 passes. F-5 is a pinned **order** assertion, equally red at base — no pair lost or changed. |
| TC-001 | AC2 active state | CONDITION (C-5) | Per-route active item needs the served app; bindings unchanged. |
| TC-001 | **AC3 KPI cards** | **PASS** | §4: 4 equal tracks above 1240, 2 equal inside 960–1240, one 21 px label line, values level at 58 (52 at ≤480), exactly one primary card, one chip. The 390 wrap is N-6 (pre-existing, width outside the AC's audit set). |
| TC-001 | AC4 no content removed | CONDITION (C-5) | Panels exist in the template; presence per fixture is a DOM check. |
| TC-001 | AC5 mobile | CONDITION (C-5) | Measured halves pass: 2 columns at 959/480/390, `scrollWidth == innerWidth` at every width, drawer open/closed CSS verified (§4b). The hamburger / backdrop / Escape handlers are unexecuted. |
| TC-001 | AC6 touch targets | **PASS** | At 480 and 390 every topbar control is **44×44** (menu, cari, `.hdr-cari`, oku, peta, soalan, notif, CTA, akaun) and every sidebar row is ≥ 44 high. The floor rule enumerates exactly the five anchor classes the template renders (`brand-anchor`, `nav-a`, `nav-parent`, `nav-child`, `sidebar-togol`) — no sidebar control class is uncovered. |
| TC-001 | AC7 backend untouched | **CONDITION (C-7)** | Diff half **PASS** (§1: 0 `app/`, `routes/`, `database/`, `views/`, `tests/` paths). Test half: the suite is **not green**, for pre-existing reasons only — F-1 and F-5 are red at base too, F-2 (this change's own regression) is **fixed**, and no failure is attributable to this change. The AC's literal "green before and after" cannot be met until F-1/F-5 have an owner. |
| TC-001 | AC8 process | **PASS** | Dual-write this turn; CR file present (`pr-7-review-r7.md`, APPROVE); this report names pass/fail per AC. **C-0** records the head gap. |
| TC-002 | AC1 listing completeness | **PASS (static)** | `PilihSyarikat.vue` row template intact: `s.nama`, SSM-or-role meta line, `Sedang digunakan` pill on `s.semasa`, one row per `syarikat`. Fixture rendering = C-5. |
| TC-002 | AC2 selection affordance | **PASS (static)** | Exactly one `<button>` per row; `:disabled="!!memilih"` (all rows disable while posting), `:aria-busy`, busy label `Sedang bertukar…` only on the clicked row, two wordings by state. Observed state machine = C-5. |
| TC-002 | AC3 selection e2e | CONDITION (C-5) | POST → redirect → flash → revisit needs the app. |
| TC-002 | AC4 sidebar matches nav model | **PASS** | Shared nav model (unchanged, §7); `pilih-syarikat` appears in **no** nav leaf or pattern (0 hits in `modules.php`) → 0 false actives by construction. |
| TC-002 | AC5 mobile | CONDITION (C-5) | Not measured this run: this page is outside the harness set. The 959-drawer and 480-no-h-scroll proofs exist for the shell (TC-001 AC5), not for this listing. |
| TC-002 | AC6 backend untouched | **PASS (executed)** | 0 backend paths in the diff; `EjenSyarikatTest` **7 passed / 465 assertions**. |
| TC-002 | AC7 process | **PASS** | As TC-001 AC8. |
| TC-003 | AC1 sidebar completeness | **PASS (static)** | `officerNav` is produced under `app/` — **0 app/ paths in the diff**, so the prop is byte-identical; the `OfficerLayout.vue` diff is +3/−3 class attributes only. |
| TC-003 | AC2 grouping semantics | **PASS (static)** | The `baca` predicate and the `Kerja saya` / `Untuk rujukan` split are untouched (no PHP change; only class attributes on the officer page). |
| TC-003 | AC3 active state | CONDITION (C-5) | Needs the served app. |
| TC-003 | AC4 KPI tiles | **PASS** | 11 `rvp-tile` rendered at all five widths, uniform per row, 2 stats per tile, `.tile-stat-n` 28 px desktop / **26 px ≤480**; the e-Lesen three-branch control is in place (`elesen.anak.length` 1 / 2+ / 0). |
| TC-003 | AC5 no panel removed | **PASS (static)** | `Officer/Dashboard.vue` diff +9/−3: class additions and the e-Lesen control branch; no panel or `v-if` removed. |
| TC-003 | AC6 mobile | CONDITION (C-5) | Measured halves pass: drawer CSS open/closed at 959/768/480, module grid 4→2→1 (no fixed 4-column overflow), **no h-scroll**, 10/10 topbar controls and 16/16 sidebar rows ≥ 44 at 480/390. The toggle handlers are unexecuted. |
| TC-003 | AC7 backend & contract | **CONDITION (C-7)** | `officerNav` shape untouched (0 app/ paths), 0 `routes/`, 0 `database/`; but the same non-green suite as TC-001 AC7. |
| TC-003 | AC8 additive & reversible | **PASS** | `app.css` is +50/−0 (a new banner) and `5fb318e5` is a pure move (§6); revert = delete the banner plus the class attributes. |
| TC-003 | AC9 process | **PASS** | As TC-001 AC8. |

## 10. Conditions

| # | Gate | State this run | Why it blocks a clean run |
|---|---|---|---|
| C-0 | CR approval on **this head** | **partial** — R7 APPROVE covers `88b150a4` + the clamp hunk; `5fb318e5`'s banner move is unreviewed | The QA trigger is CR approval **+ build**. The move is small and test-verified, but CR has not seen it. |
| C-1 | Full-order `php artisan test` | **not completed** — 40 min, killed before the summary; 49 `⨯` / 18 classes, with a foreign `artisan test` in the same tree (17:02:34) | The marks are contaminated (shared `bootstrap/cache`, `storage/framework/views`). A full-order run must complete alone on a quiet host before any sign-off counts. |
| C-5 | Served-app audit: fixtures, active state per route, POST→redirect→flash, drawer handlers, KPI values vs props, `pilih-syarikat` at 390/480 | not executable under the static/harness mandate | The 9 CONDITION rows above. **For the Leader:** a zero-CONDITION run is unreachable while C-5 is out of mandate — either authorise the served app for these clauses or rule them out of the signoff, otherwise the 3-run rule can never be satisfied. |
| C-7 | AC7 / TC-003 AC7 "test green" | not green; causes pre-existing (F-1, F-5) | Needs an owner for the two red classes before the clause can be decided. |

## 11. Sign-off state

- **Run 1** of the restarted sequence on `5fb318e5`: **0 FAIL, 0 OPEN — but 9 CONDITION.** Under the rule (zero OPEN
  **and** zero CONDITION) it **does not bank**: **0 of 3**.
- What this build establishes, and what the next run inherits: D3 and F-2 are closed and reproducible from the
  shipped bytes; the change set is still exactly 7 source files; no backend, route, database, view or test file
  moved; the nav link multiset is unchanged.
- To bank a run the remaining blockers are, in order: (a) this head reviewed by CR (C-0); (b) a **quiet host** for
  one full-suite run (C-1); (c) an owner decision on F-1/F-5 so AC7's test clause is decidable (C-7); (d) a mandate
  decision on the 9 served-app clauses (C-5).

## 12. Evidence index — `projects/mylrmp/05-qa/evidence/tc-001-004-r1/run1/`

| File | Content |
|---|---|
| `build-identity.txt` | HEAD / `origin/irfan_dev` / branch / `git status` / `php -v` / `php -l` |
| `artefact-gates.txt` | Gates 1, 3, 6, 7: scope counts, numstat, Blade equality, manifest↔files, chunk rules and sha256, `app.css` tail offsets, nav blob ids, `.gitignore` note |
| `php-gates.txt` | G2a–G2d raw tails with wall times |
| `quiet-window-recheck.txt` | sequential re-run at 17:03: `IndustriNavTest` head vs base, `BingkaiTugasTest` head |
| `indusrinav-standalone.txt`, `indusrinav-base-64c153fa.txt` | F-5: full assertion diffs at head and at base |
| `full-suite.txt`, `full-suite-start.txt` | C-1: 2 946 lines of a run killed at 40 min, with the kill note appended |
| `company-measure.json` + `company-<1440…390>.png` | the 12-width geometry and its captures |
| `officer-measure.json` + `officer-<1440|960|768|480|390>.png` | officer tiles, sidebar, topbar controls |
| `drawer-state.json` | off-canvas drawer closed/open at 959/768/480 for both portals |
| `harness-company.html`, `harness-officer.html`, `harness-build.py`, `harness-build.txt` | the harness (links the shipped CSS from the manifest) and its build log, so every number is re-runnable |
| `nav-base.txt`, `nav-head.txt`, `nav-audit.php` | the 55-leaf nav signature at base and HEAD, and the auditor |
| `bingkai-node-gate.txt` | the skipped node gate executed directly (exit 0) |

## 13. Reproduce

```bash
cd C:/Users/Admin/work/mylrmp2
git rev-parse HEAD                       # 5fb318e5…  == origin/irfan_dev
git diff --name-status 64c153fa..5fb318e5 | grep -v '^[AMD]\tpublic/build/'    # 7 paths, all M
php artisan test --filter=BingkaiTugasTest          # 4 passed, 1 skipped   (F-2 closed)
php artisan test --filter=Navigasi                  # 6 passed, 1 skipped
php artisan test tests/Feature/IndustriNavTest.php  # 2 failed              (F-5; same on 64c153fa)
php -l config/mylrmp-modules.php                    # no syntax errors
python <evidence>/harness-build.py <evidence>       # asserts the clamp is in the shipped chunk
# open harness-company.html / harness-officer.html at the §4 widths with CDP device metrics
```

---

**Run-1 result on `5fb318e5`: CONDITIONAL PASS — 15 PASS · 9 CONDITION · 0 FAIL · 0 OPEN. D3 and F-2 are closed
with evidence; the run does not bank (0/3) because 9 clauses need the served app, the full suite cannot complete on
this host, CR has not seen this head, and two pre-existing red classes (F-1, F-5) block AC7's "tests green" clause.**
