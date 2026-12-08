# TC-001..TC-004 · QA report — tracking-branch build `irfan_dev` @ `88b150a4` — **Run 1 of 3**

- Role: [QA] · node `workforce-win11` · 2026-12-08 16:20 (+08)
- Build under test: `irfan_dev` @ **88b150a4** (`88b150a44ebad33f6bb5f900c1d824204a0be0b7`), base `64c153fa`, 5 commits
  (`d553b56c`, `4fd2bec8`, `3a40ec1a`, `a93306ba`, `88b150a4`)
- Tree: `C:/Users/Admin/work/mylrmp2` — `HEAD == origin/irfan_dev == 88b150a4`;
  `TC-001-003/gui-revamp` and `fix/tc001-kpi-960` both point at it. Checked out: `fix/tc001-kpi-960`
- PR #796 — **MERGED** (`base irfan_dev`, head `88b150a4`, `mergedAt` 2026-12-08T07:45:47Z), i.e. the
  tracking-branch auto-merge. It still reports `isDraft: true`: the review surface is dead, not closed.
- CR state: **R6 = CHANGES REQUESTED** (`04-cr/pr-7-review-r6.md`, D3 open, B1 = clamp bound)
- Method: static gates only. No server started, no `php artisan serve`, no `npm run build`, no file
  written into the delivery tree. Browser work is a `file://` harness (real `app.css` + the layout's
  real `<style>` block extracted line-anchored from the SFC), Chromium via CDP
  `Emulation.setDeviceMetricsOverride`, `innerWidth` asserted after every resize.
- **Concurrency note:** another QA process was writing `05-qa/` during this run. It filed a
  revision-based report for the *working tree* at 16:16, renamed this run's first draft to `-r0.md`,
  and at 16:28 **deleted and re-created `evidence/tc-001-004-r1/run1/`** with its own files. This run's
  artefacts were restored from their source (the harness builder, the CDP workspace JSONs and fresh
  captures) into `evidence/tc-001-004-run1a/`, a directory that process does not write to. Nothing here
  is quoted from that process, and no number here was taken from its files.

---

## Conflict note — two QA reports on the same build disagree

While this run executed, a second QA process filed `TC-001-004-report.md` (Revision 5, 16:15) claiming
**PASS, 18/24, D3 CLOSED**, and posted it to the group. It measured the *working tree* — the clone with
the uncommitted 1240px hunk — and reported the working-tree source bytes as the build. That artefact is
real, and its numbers match mine (`company-fix-measure.json`: 2-up at 960–1240, 4-up level at 1241+).
What it does not test is whether that rule is in anything a user can load.

The discriminating evidence is §5, and it is one command per row:

| artefact | clamp | how |
|---|---|---|
| source @ `88b150a4` | **0** | `git show 88b150a4:resources/js/Layouts/IndustriLayout.vue \| grep -c 'max-width: 1100px\|max-width: 1240px'` |
| shipped chunk @ `88b150a4` | **0** | `grep -c '1100px\|1240px' public/build/assets/IndustriLayout-CA0ylcNu.css` |
| working tree (uncommitted) | 1 | `grep -c 'max-width: 1240px' resources/js/Layouts/IndustriLayout.vue` |

D3 is closed **in the source the working tree holds** and open **in the build that merged and in the
bundle that ships**. A sign-off grades the build. Both reports are kept; this one is the run-1 record
under the three-run rule.

---

## VERDICT: **FAIL** — 14 PASS · 7 CONDITION · 3 FAIL

Run 1 does **not** bank a clean run. Two independent measured causes belong to this build, plus the
open CR blocker:

1. **TC-001 AC3 FAIL — the D3 defect ships in this build.** The 960–1100 `2×2` clamp that round 5
   reviewed **exists in no artefact of `88b150a4`**: not in the committed SFC (758 lines, grep
   `max-width: 1100|1240` → 0), not in the shipped chunk
   (`public/build/assets/IndustriLayout-CA0ylcNu.css` → 0). The clamp lives only as an uncommitted
   4-line hunk in the working tree (R6's 1240px form). Measured on the build: **960 px renders
   4 unequal cards** — 147.52 / 145.58 / 149.33 / 145.58, labels 32/32/21/21, value offsets
   `69/69/58/58`. Band of failure: **960–1239 px**.
2. **TC-001 AC7 + TC-003 AC7 FAIL — this change breaks a test.** `BingkaiTugasTest:48`
   (`the stylesheet ends with one empty anchor per screen in order`) **passes on the baseline
   `64c153fa` and fails on `88b150a4`**, deterministically, in 1.7 s with no DB involved: `d553b56c`
   appended the `.rvp-*` banner *after* the 8 `/* ═══ Skrin: … ═══ */` anchors that the stylesheet is
   required to end with. `php artisan test` is therefore **red for a reason this change introduced**.
   It was never caught because no earlier QA round on this node could run PHP at all
   (`evidence/runtime-gates.txt`, `rev2-runtime-gates.txt`). The brief for this run said "1 failed";
   the full-order run shows **3 failing groups** (F-1, F-2, F-3).
3. **Gate G0 unmet.** The QA trigger is "CR approval + build artifact". CR R6 is CHANGES REQUESTED;
   its own hand-off says "*do not start the D3 run yet*". This report is filed because the build is
   merged and the geometry evidence exists — but no sign-off can attach to it.

F-1 (pre-existing, order-dependent) and F-3 (host environment, outside the change set) are named
findings, **not** fails of this change; neither is a pass either.

---

## 1. Gate 1 — change-set verify: **PASS**

`evidence/tc-001-004-run1a/change-set.txt`

| check | measured | verdict |
|---|---|---|
| paths in `64c153fa..88b150a4` | 357 = **7 source + 350 `public/build`** | PASS |
| source paths | `config/mylrmp-modules.php`, `resources/css/app.css`, `Layouts/IndustriLayout.vue`, `Layouts/OfficerLayout.vue`, `Pages/Industri/Dashboard.vue`, `Pages/Industri/PilihSyarikat.vue`, `Pages/Officer/Dashboard.vue` | PASS — exactly the 7 |
| added / deleted source | **0 A / 0 D** (all 7 are `M`) | PASS |
| `app/`, `routes/`, `database/`, `resources/views/` | **0 paths** | PASS |
| Blade reverts | 5 view blobs byte-identical to `64c153fa` (`git rev-parse` equality); `resources/views/industri/pilih-syarikat.blade.php` absent on disk **and** in the tree | PASS (B1 closed) |
| build artefacts tracked on purpose | 349 added assets + `manifest.json` (deploy target has no Node — `.gitignore` comment) | PASS (expected) |
| `php -l config/mylrmp-modules.php` | `No syntax errors detected` (PHP 8.3.37) | PASS |

`git status` at report time: `M resources/js/Layouts/IndustriLayout.vue`, `?? qa-evidence/` — the
working tree is **not** the build. That hunk is R6's fix; see §5.

## 2. Gate 2 — PHP gates

`evidence/tc-001-004-run1a/php-gates.txt`

| gate | command | result |
|---|---|---|
| G2a | `php artisan test --filter=Navigasi` | **6 passed, 1 skipped, 138 assertions** (33.03 s) — as briefed |
| G2b | `php artisan test --filter=EjenSyarikatTest` | **7 passed, 465 assertions** (7.96 s) — TC-002 AC6's test clause is green |
| G2c | `php artisan test --filter=BingkaiTugasTest` | **1 failed, 1 skipped, 3 passed, 47 assertions** — F-2 |
| G2d | `php artisan test tests/Feature/AgihanTeknikalTest.php` | **5 passed, 224 assertions** alone; **1 failed** in full order — F-1 |
| G2e | `php artisan test` (full order) | started 16:08, killed 16:16 after 673 lines: **3 failing groups** (F-1, F-2, F-3); no run completes inside a 600 s foreground window — C-1 |
| G2f | `php artisan test tests/Feature/BorangSrsTest.php` | fails on this host with `ParseError … unexpected identifier "version"` — F-3; 0 of its files are in the change set |

## 3. Gate 3 — rendered geometry at 390 / 480: **evidence reproduced, PASS for the accepted slice**

`run1a/company-build-measure.json`, `run1a/officer-measure.json`, `run1a/*-build88b150a4.png`

Re-measured on an independent harness built from the **committed** bytes, no reuse of the earlier
JSON or PNGs. Every figure in the hand-off reproduces:

| portal | width | `docW`/`vw` | topbar controls | sidebar rows | KPI / tiles |
|---|---|---|---|---|---|
| company | 480 | 480/480 | 7/7 = 44×44 (menu, cari, oku, peta, notif, akaun, CTA) | 18/18 ≥ 44 (16 nav + brand + toggle) | 4 × **211** px, no h-scroll |
| company | 390 | 390/390 | 7/7 = 44×44 | 18/18 ≥ 44 | 4 × **166** px, no h-scroll |
| officer | 480 | 480/480 | 7/7 = 44×44 (menu, cari, oku, peta, notif, akaun, logo) | 16/16 ≥ 44 (14 nav + brand + toggle) | **11** `rvp-tile`, no h-scroll |
| officer | 390 | 390/390 | 7/7 = 44×44 | 16/16 ≥ 44 | 11 tiles, no h-scroll |

KPI details on the build: exactly one card carries `border-top: 3px solid rgb(79,70,229)` (card 2,
`kpi-utama`), the other three `3px solid rgba(0,0,0,0)`; chip `PERLU TINDAKAN` sits in `kpi-foot` of
card 2. Card widths are equal inside every row at both widths.

**One correction to the accepted summary.** "KPI cards equal width" is true; *"aligned baselines"*
is not, at 390. Card 1's `JUMLAH PERMOHONAN` wraps to two lines there (132 px of content against the
label's 163.6 px), so its value sits **11 px lower** than card 2's — 63 vs 52
(`company-390-build88b150a4.png`, visible). This is the pre-existing observation **N-6** from Rev 4, unchanged
by this build; it is **not** a defect of this change and not a new FAIL, but the 390 numbers must not
be quoted as "level". 480 is level (offsets 52/52/52/52).

## 4. Gate 4 — the trap band on the build (what the brief did not ask for)

`run1a/company-build-measure.json`, `company-960-build88b150a4-D3.png`, `company-1200-build88b150a4-D3.png`

The 480/390 slice is the easy half of AC3. AC3 has no width qualifier, so the desktop band was measured
too — and the build fails it:

| viewport | grid | tracks (px) | label heights | value offsets | AC3 |
|---|---|---|---|---|---|
| 1440 | 4 | 267 ×4 | 21 ×4 | 58 ×4 | pass |
| 1241 | 4 | 217.25 ×4 | 21 ×4 | 58 ×4 | pass |
| **1240** | 4 | 217 ×4 | 21 ×4 | 58 ×4 | pass |
| **1200** | 4 | 207 ×4 | **32**/21/21/21 | **69**/58/58/58 | **FAIL** |
| **1101** | 4 | 182.25 ×4 | **32**/21/21/21 | **69**/58/58/58 | **FAIL** |
| **1100** | 4 | 182 ×4 | **32**/21/21/21 | **69**/58/58/58 | **FAIL** |
| **960** | 4 | **147.52 / 145.58 / 149.33 / 145.58** | **32/32**/21/21 | **69/69**/58/58 | **FAIL** |
| 959 | 2 | 450.5 ×2 | 21 ×4 | 58 ×4 | pass |

At 960 the four tracks are not even **equal** — `repeat(4, 1fr)` lets min-content push them apart, so
AC3's "one grid track" fails on width as well as on baseline. Cards 1 and 2 both wrap, their values
drop 11 px, and the row grows to 185 px against 167 px at 1440.

This is CR R6 B1 and the Rev 3/Rev 4 D3 finding, measured again from the committed bytes. It is not a
regression of the merge — it is the round-5 fix **missing from the artefact**, §5.

## 5. Gate 5 — does the shipped bundle carry the source?

`run1a/bundle-rule-check.txt`

| artefact | clamp present | lines |
|---|---|---|
| source @ `88b150a4` (committed) | **0** | 758 |
| source, working tree (uncommitted hunk) | 1 (`max-width: 1240px`) | 762 |
| shipped chunk `IndustriLayout-CA0ylcNu.css` @ `88b150a4` | **0** (its only `.kpi-row` rules are the 4-up base and the ≤959 2-up) | 14 439 B |
| working-tree chunk vs committed blob | `git diff` empty — identical | — |

So the build cannot render 2×2 anywhere above 959 px. The uncommitted hunk *is* the R6 remedy, and it
was measured too (`run1a/company-fix-measure.json`, `company-1200-with-1240hunk.png`):

| viewport | with the uncommitted 1240 clamp |
|---|---|
| 960 | 2 × 310, labels 21, offsets 58 ×4 — **pass** |
| 1100 / 1101 / 1200 / 1240 | 2 × 380 / 380.5 / 430 / 450, offsets 58 ×4 — **pass** |
| 1241 | 4 × 217.25, labels 21, offsets 58 ×4 — **pass** |
| 390 / 480 | unchanged (166 / 211; offsets 63 / 52) |

The remedy is correct and sufficient for D3. It is simply not in the build, not committed, and not
pushed — `fix/tc001-kpi-960` has no remote and no PR, while #796 is already MERGED.

## 6. Findings

| id | kind | severity | detail |
|---|---|---|---|
| **F-1** | pre-existing, order-dependent | record only, **not** a fail of this change | `tests/Feature/AgihanTeknikalTest.php:258` (`Bahagian Unit Efikasi diambil alih daripada anda`). **Passes alone** (5 passed / 224 assertions) and **fails in full-suite order**. Introduced by `db25a30a` (2026-10-29; `git merge-base --is-ancestor` → ancestor of `origin/irfan_dev`), which created both the test file and the notification wording; this change touches no PHP, no test and no service. A flake by definition — not green, not ours. |
| **F-2** | **regression introduced by this change** | **blocking** | `tests/Feature/BingkaiTugasTest.php:48`. Baseline `64c153fa` PASS, build `88b150a4` FAIL, same assertion code run on both files. Cause: `d553b56c` appended the `.rvp-*` banner after the last `/* ═══ Skrin: Penilaian Label ═══ */` anchor (`app.css:8456`; file now 8505 lines). Remedy: move the banner above the first `Skrin:` anchor (the test's rule is "nothing may follow the last one"), rebuild, re-run the filter. One block move; no rule changes. |
| **F-3** | host environment, outside the change set | not attributable, **not proven safe** | `BorangSrsTest` (and anything rendering `resources/views/public/borang-srs/_label-svg.blade.php`) returns 500 on this host: `ParseError: syntax error, unexpected identifier "version"` raised from that view's compiled output — the view embeds `<?xml version="1.0" …?>` inside a `<script>` block and this host's `php.ini` has `short_open_tag=On`. The view is **not** in the change set (0 view paths, §1). Root cause is not closed: the class still failed under `php -d short_open_tag=0` inside a 420 s window, so it is recorded as an environment gate (C-1), not as a fail of this change, and not as a pass. |
| **F-4 (D3)** | open blocker, in the build | **blocking** | AC3 at 960–1239 px, §4. Fix exists uncommitted (§5). CR R6 B1. |
| **N-6** | carried observation | not blocking | 390 px card-1 label wrap, 11 px value offset; AC3's audited widths are 1440/960/768/480 and this predates the change. Design call (1 column, or a 32 px label reserve at ≤420). |
| **N-7** | carried observation | not blocking | The 960+ band keeps the desktop 24 px row margin where ≤959 uses 20 px — 8 px of extra space. Cosmetic. |
| **N-5** | carried documentation defect | hand-off | `03-dev/changeset.md` + patch pair still describe the pre-round-5 tree. Not reread this run; unchanged from Rev 4. |

## 7. Acceptance matrix — 24 ACs: **14 PASS · 7 CONDITION · 3 FAIL · 0 OPEN**

| Task | AC | Verdict | Evidence / why |
|---|---|---|---|
| TC-001 | AC1 nav completeness | **PASS (static)** | `config/mylrmp-modules.php` unchanged since `d553b56c`; counts identical to baseline — labels 56/56, `route` 158/158, `can` 40/40, `external` 5/5; Rev 1 `nav-audit.txt` tuple set IDENTICAL (38). No nav markup touched by `3a40ec1a`/`a93306ba` (style block only). |
| TC-001 | AC2 active state | CONDITION (C5) | Per-route active item needs the served app; bindings unchanged. |
| TC-001 | **AC3 KPI cards** | **FAIL** | §4: 960–1239 px 4-up, unequal tracks at 960, card 1 label 32 vs 21, value offsets 69 vs 58. 480/390 widths equal but 390 baselines 11 px apart (N-6). One primary card confirmed (3 px indigo, single). |
| TC-001 | AC4 no content removed | CONDITION (C5) | Panels exist in the template; presence per fixture is a DOM check. |
| TC-001 | AC5 mobile | CONDITION (C5) | 2 columns proven at 959 and 480 with no h-scroll (§3, §4); drawer open/backdrop/Escape not executable statically. |
| TC-001 | AC6 touch targets | **PASS (measured)** | 7/7 topbar = 44×44 and 18/18 sidebar rows ≥ 44 at both 480 and 390 (§3) — the AC's own "0 violations in the DOM audit" clause, on the rendered build bytes. |
| TC-001 | **AC7 backend untouched** | **FAIL** | Diff half PASS (0 `app/`, `routes/`, `database/`, `views/` paths, §1). Test half **FAIL**: `php artisan test` is red and F-2 is this change's own regression. The AC requires both. |
| TC-001 | AC8 process | PASS | Dual-write recorded this turn; CR file present (`pr-7-review-r6.md`, CHANGES REQUESTED) and this report names pass/fail per AC. |
| TC-002 | AC1 listing completeness | PASS (static) | Row template, SSM/role lines and `Sedang digunakan` pill untouched; `4fd2bec8` changed only the row border + reduced-motion animation (TC-004 item 7). |
| TC-002 | AC2 selection affordance | PASS (static) | One control per row, all disabled while posting, busy text on the clicked one; observed state is C5. |
| TC-002 | AC3 selection e2e | CONDITION (C5) | POST → redirect → flash → revisit needs the app. |
| TC-002 | AC4 sidebar matches nav model | PASS (static) | Shared nav model; no item added for `pilih-syarikat`; 0 false actives by construction. |
| TC-002 | AC5 mobile | CONDITION (C5) | Not measured this run — this page is outside the accepted 390/480 evidence set. Must be in a later run's harness. |
| TC-002 | AC6 backend untouched | **PASS (executed)** | 0 backend paths in the diff; `EjenSyarikatTest` **7 passed / 465 assertions** (G2b) — upgraded from "static" now that PHP runs here. |
| TC-002 | AC7 process | PASS | As AC8. |
| TC-003 | AC1 sidebar completeness | PASS (static) | Only `rvp-sidebar` added to the `<nav>`; `officerNav` producer untouched; 14 rendered rows at 390/480 (§3). |
| TC-003 | AC2 grouping semantics | PASS (static) | `Kerja saya` / `Untuk rujukan` split and the `baca` predicate untouched. |
| TC-003 | AC3 active state | CONDITION (C5) | Needs the served app. |
| TC-003 | AC4 KPI tiles | PASS (static) | 11 `rvp-tile` rendered at 390/480; tile values/visibility per role unchanged; e-Lesen single-control branch in place. |
| TC-003 | AC5 no panel removed | PASS (static) | Only the e-Lesen tile's three-way branch changed. |
| TC-003 | AC6 mobile | CONDITION (C5) | 480/390 half **measured PASS** (7/7 topbar, 16/16 sidebar rows, 11 tiles, no h-scroll); the 959 drawer interaction is unexecuted. |
| TC-003 | **AC7 backend & contract** | **FAIL** | Same cause as TC-001 AC7: `officerNav` shape and backend untouched, but the suite is red by this change's own regression (F-2). |
| TC-003 | AC8 additive & reversible | PASS (static) | `app.css` is a single `.rvp-*` banner; revert = delete the banner + 7 class attributes. (`+49/−0`, byte-prefix identical — which is exactly what breaks F-2; additivity and EOF placement are different questions.) |
| TC-003 | AC9 process | PASS | As AC8. |

## 8. Conditions (environment gates, not failures — but they do block a *clean* run)

| # | Gate | State this run | Why it blocks the sequence |
|---|---|---|---|
| C-0 | CR approval | **absent** (R6 CHANGES REQUESTED, D3 open) | The QA trigger is CR approval + artefact. |
| C-1 | Full-order `php artisan test` | **not completed** on this host: >600 s foreground cap; the background run was killed at 673 lines / 8 min. Observed there: F-1, F-2, F-3. The brief's "183 passed / 2358 skipped / 1 failed" is **not reproducible** here as stated — it counts neither F-2 nor F-3. | Every sign-off run needs one complete full-order transcript on a quiet host with F-1/F-2/F-3 separated. |
| C-2 | `npm run build` / `npx vue-tsc --noEmit` | not run (QA does not build; the tree is dirty) | D3's fix must be compiled by [Dev] into `public/build`, committed, and the chunk grep re-run. Status now: chunk has 0 clamps (§5). |
| C-5 | Served-app DOM audit: drawer open/backdrop/Escape at 959, active state per route, KPI values vs props, TC-002 POST/redirect/flash, `pilih-syarikat` at 390/480 | not executable statically | 7 CONDITION rows above. |

## 9. Sign-off state under the new rule

Rule: three consecutive full runs on the same build, each re-executing every gate, each with **zero
OPEN and zero CONDITION**; any fail, flake, skipped gate or unexecuted check resets to run 1.

- This is **run 1**. It has **3 FAIL** and **7 CONDITION** → it cannot count as a banked run.
- Runs 2 and 3 cannot start on this build even if they were green: `88b150a4` structurally cannot pass
  AC3 (no clamp in source or bundle) and cannot pass AC7 (F-2 is in its bytes). A green run on this
  build would be a false positive.
- Sequence restarts at r1 on the next build, after: (a) the `.rvp-*` banner moved above the `Skrin:`
  anchors, (b) the 1240 clamp committed, (c) `npm run build` + `public/build` committed, (d) branch
  pushed and a PR opened, (e) CR approval on that head, (f) one full-order suite run to completion so
  F-1/F-2/F-3 stay attributable.

## 10. Evidence index — `projects/mylrmp/05-qa/evidence/tc-001-004-r1/`

| File | Content |
|---|---|
| `run1a/change-set.txt` | Gate 1: name-status, counts, Blade blob equality, working-tree status, per-commit source list |
| `run1a/php-gates.txt` | Gate 2: `php -l`, Navigasi, EjenSyarikat (raw tails) |
| `run1a/finding-F2-appcss-anchor.txt` | F-2: the same assertion on baseline vs build + isolated run |
| `run1a/bundle-rule-check.txt` | Gate 5: `.kpi-row` rules in the chunk, clamp counts per artefact, the uncommitted hunk |
| `run1a/company-build-measure.json` | 390/480/959/960/1100/1101/1200/1240/1241/1440 — tracks, label height/line count, value offsets, borders, controls, sidebar rows |
| `run1a/company-fix-measure.json` | the same widths with the uncommitted 1240 clamp |
| `run1a/officer-measure.json` | 390/480/960 — 7 controls, 16 sidebar rows, 11 tiles |
| `run1a/harness-company-build.html`, `harness-company-fix.html`, `harness-officer.html`, `harness-build.py` | the harness and its builder, so every number is re-runnable |
| `run1a/anchor-check.php` | the F-2 assertion, framework-free |
| `run1a/company-390-build88b150a4.png`, `company-480-build88b150a4.png`, `officer-390-build88b150a4.png`, `officer-480-build88b150a4.png` | run-1 captures at the accepted widths |
| `run1a/company-960-build88b150a4-D3.png`, `company-1200-build88b150a4-D3.png` | the failure state of the build |
| `run1a/company-1200-with-1240hunk.png` | the same width with R6's fix applied (now committed as `5fb318e5`) |
| `company-geometry.json`, `officer-geometry.json`, 4 PNGs (parent dir) | the hand-off evidence, reproduced by this run and retained unchanged |

## 11. Reproduce

```bash
cd C:/Users/Admin/work/mylrmp2
git rev-parse HEAD                      # 88b150a44ebad33f6bb5f900c1d824204a0be0b7
git diff --name-status 64c153fa..88b150a4 | grep -v '^[AMD]\tpublic/build/'   # 7 paths, all M
php artisan test --filter=Navigasi       # 6 passed, 1 skipped, 138 assertions
php artisan test --filter=BingkaiTugasTest                                   # 1 failed  (F-2)
php -l config/mylrmp-modules.php         # no syntax errors
grep -c '1100px\|1240px' public/build/assets/IndustriLayout-CA0ylcNu.css     # 0  (§5)
```

Harness: `python run1a/harness-build.py`, then open `run1a/harness-company-build.html` at the widths in
§4 (CDP `Emulation.setDeviceMetricsOverride`, `mobile=False`).

## 12. Post-run state — the tree moved while this report was being written

`run1a/bundle-rule-check.txt`

At 16:19, ten minutes after this run's measurements, [Dev] committed on the same branch:

```
5fb318e5  fix(ui): 2-up KPI band 960-1240px + .rvp-* banner above screen anchors (QA run-1 F-2/D3)
```

`origin/irfan_dev` now points at `5fb318e5`; `88b150a4` is no longer the head. Verified on the new head:

| item | state on `5fb318e5` |
|---|---|
| F-2 (stylesheet anchors) | **fixed** — `app.css` ends at line 8506 with `/* ═══ Skrin: Penilaian Label ═══ */`, banner moved above the first anchor; `php artisan test --filter=BingkaiTugasTest` → **1 skipped, 4 passed, 49 assertions** (was 1 failed / 3 passed) |
| F-4/D3 (clamp) | **source fixed** — `IndustriLayout.vue` 762 lines carrying `@media (max-width: 1240px) and (min-width: 960px) { … repeat(2, minmax(0,1fr)) }` |
| bundle | **rebuilt and committed in the same commit**; `max-width:1240px` is present in the shipped `public/build/assets/app-DhgFMB-F.css` (it lands in the app chunk, not the layout chunk) |
| geometry | identical bytes to the variant this run already measured (`company-fix-measure.json`): 2 × 310/380/430/450 at 960/1100/1200/1240 with value offsets 58 ×4, 4 × 217.25 level at 1241 |
| working tree | clean apart from untracked `qa-evidence/` |

**Consequence for the sequence:** this report remains the run-1 record for the artefact it was
commissioned against (`88b150a4`) and its FAIL verdict stands for that artefact. The next bankable run
must target `5fb318e5` (or later) and must re-execute every gate — it is *not* covered by this report,
because none of §3–§5 was measured against that build. Two things travel with it: C-1 (a full-order
suite that completes) and C-5 (the served-app audit), plus the reminder that on this host two test
processes running at once corrupt each other's results — `EjenSyarikatTest` failed 2/5 at 16:33 while a
parallel role was running and passed 7/7 alone at 16:36.

---

**Run-1 result: FAIL (14 PASS · 7 CONDITION · 3 FAIL). Blocker F-4 (D3/AC3) and blocker F-2
(BingkaiTugasTest regression) both belong to this change and to build `88b150a4`. Sign-off withheld;
both were addressed in `5fb318e5`, on which a fresh three-run sequence must start at r1.**
