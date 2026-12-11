# TC-001..TC-004 · r1 — independent corroboration (second execution on this node)

- Role: [QA] · node `workforce-win11` · 2026-12-08 17:18 (+08)
- Graded build: `irfan_dev` @ **`5fb318e5`**, pinned in a detached worktree of the exact commit
  (`git worktree add --detach … 5fb318e5`), base `64c153fa`
- Branch head at report time: **`763795fa`** (moved 17:08, 4 PHP files — [Git] shipped it while this pass ran)
- **Status of this file:** a second, independent execution. It corroborates
  `05-qa/TC-001-004-report-r1.md`; it is **not** a new run number and it banks nothing. A run that reuses
  another run's screenshots, JSON or test output is not a run, so every number below was produced here:
  the harness was built from `git show 5fb318e5:<path>` blobs with their sha1 asserted, and every PHP gate
  was executed in the pinned worktree, not in the shared working tree.

## 1. Gates re-executed — all reproduce

`evidence/tc-001-004-r1/run1-corroboration/php-gates-5fb318e5.txt`

| gate | command | result |
|---|---|---|
| G2a | `php artisan test --filter=Navigasi` | **6 passed, 1 skipped, 138 assertions** (41.2 s) |
| G2b | `php artisan test --filter=EjenSyarikatTest` | **7 passed, 465 assertions** (9.3 s) |
| G2c | `php artisan test --filter=BingkaiTugasTest` | **4 passed, 1 skipped, 49 assertions** (1.6 s) |
| G2d | `php artisan test tests/Feature/AgihanTeknikalTest.php` | **5 passed, 224 assertions** alone (12.3 s) — F-1 |
| G2e | `php artisan test tests/Feature/IndustriNavTest.php` | **2 failed, 4 passed, 42 assertions** (3.2 s) — F-5 |
| G2f | `node tests/rujukan/bingkai.mjs` (the gate the skipped PHP case wraps) | **exit 0**, asserted sentence present |
| G2g | `php -l config/mylrmp-modules.php` | no syntax errors (PHP 8.3.37) |

The `BingkaiTugasTest` skip is the Windows defect F-6 (`shell_exec('command -v node')` under `cmd.exe`);
running the node gate directly clears the underlying check.

## 2. F-2 — the anchor assertion, four refs, framework-free

`run1-corroboration/artefact-gates.txt` (last block), `run1-corroboration/anchor-check.py`

| ref | ends with the 8 screen anchors | banner above first anchor |
|---|---|---|
| `64c153fa` (base) | **yes** | n/a (no banner) |
| `88b150a4` (r0 build) | **no** — file ends on `/* === end .rvp-* === */` | no |
| `5fb318e5` (graded) | **yes** | **yes** (banner ends 740 362 < first anchor 743 470) |
| `HEAD` = `763795fa` | **yes** | yes |

## 3. Geometry — 17 widths, harness from the build's own bytes

`run1-corroboration/company-measure.json`, `run1-corroboration/geometry-summary.txt`, `run1-corroboration/company-<w>.png`

| viewport | tracks | card width | label | value offset | h-scroll |
|---|---|---|---|---|---|
| 1440 | 4 | 267 ×4 | 21 / 1 line | 58 ×4 | none |
| **1241** | **4** | **217.25 ×4** | 21 / 1 | 58 ×4 | none |
| **1240** | **2** | **450 ×2** | 21 / 1 | 58 ×4 | none |
| 1239 | 2 | 449.5 ×2 | 21 / 1 | 58 ×4 | none |
| 1200 | 2 | 430 ×2 | 21 / 1 | 58 ×4 | none |
| 1152 | 2 | 406 ×2 | 21 / 1 | 58 ×4 | none |
| 1101 / 1100 | 2 | 380.5 / 380 ×2 | 21 / 1 | 58 ×4 | none |
| 1050 / 1001 | 2 | 355 / 330.5 ×2 | 21 / 1 | 58 ×4 | none |
| **960** | **2** | **310 ×2** | 21 / 1 | 58 ×4 | none |
| 959 | 2 | 450.5 ×2 | 21 / 1 | 58 ×4 | none |
| 768 | 2 | 355 ×2 | 21 / 1 | 58 ×4 | none |
| 480 | 2 | 211 ×2 | 21 / 1 | 52 ×4 | none |
| 390 | 2 | 166 ×2 | **21 / 32** | **63** / 52 ×3 | none |

- Equal width inside every row at every width; `scrollWidth == clientWidth` on `<html>` and
  `.main-content` at all 17 samples.
- The r0 failure state (4 unequal tracks 147.52/145.58/149.33/145.58, labels 32/32/21/21, offsets
  69/69/58/58 at 960) is **gone**: 2 equal tracks from 1240 down to 960.
- 390 keeps **N-6** — card 1's label wraps to 2 lines (32 px), its value sits 11 px lower. Pre-existing,
  outside AC3's audited widths.
- Topbar at 480: **8/8 controls 44×44** (menu, cari, oku, peta, soalan, notif, CTA, akaun 56.88×44);
  sidebar rows at 480: **0 of 65 under 44 px**.

Officer (`run1-corroboration/officer-measure.json`): **11 tiles** at 1440/1240/960/768/480/390, module grid
4 → 4 → 2 → 2 → 1 → 1, one width per breakpoint, **no h-scroll**, 8/8 topbar controls 44×44 at 480,
14 sidebar rows all ≥ 44 at ≤959.

## 4. Artefacts — the bundle carries the source

`run1-corroboration/artefact-gates.txt`

| check | measured |
|---|---|
| manifest entries / missing files | 344 / **0** |
| `public/build` blobs vs working tree | **350 checked, 0 mismatches** |
| layout chunk `.kpi-row` | `@media (width<=1240px) and (width>=960px){…repeat(2,minmax(0,1fr))}` |
| stale clamp in layout chunk | `1100px` **0 hits** |
| change set `64c153fa..5fb318e5` | 357 paths = **7 source (all M) + 350 `public/build`**; 0 A / 0 D source |
| `app/ routes/ database/ resources/views/ tests/ composer*/package*/vite.config*` | **0 paths** |
| 5 legacy Blade views | blob-identical to `64c153fa`; `pilih-syarikat.blade.php` absent |
| source sha256 (16) | `IndustriLayout.vue 946f31a091d64dcc`, `app.css b3afb7637b1fb53c`, `config d2bdf0cfc7fbeed2`, `Officer/Dashboard fdfb24a54f0c5c1d` |

## 5. F-5 is pre-existing — executed on the base, not inferred

`run1-corroboration/indusrinavt-base-64c153fa.txt` (worktree `qa-r1/base-wt` at `64c153fa`, `vendor/` junctioned,
`APP_KEY` from `.env`):

```
64c153fa  php artisan test tests/Feature/IndustriNavTest.php
  ⨯ each e lesen module opens there from its own link        expected [RACUN, e-Lesen LRMP, e-Iklan, i-Services, BAJA]
  ⨯ without e lesen the portal s own licence screens come back   actual  [RACUN, e-Iklan, e-Lesen LRMP, i-Services, BAJA]
  Tests: 2 failed, 4 passed (42 assertions)
```

The same two assertions, the same arrays, on base and on the build. `IndustriNavTest` was **already red
before this change**; the config reordering in `d553b56c` is not what breaks it (the prop transform orders
groups independently of the config array order). It still blocks AC7's "tests green" clause — as a
condition, not as a failure of this change.

## 6. Full-order suite

`run1-corroboration/full-suite-5fb318e5.txt` — started 17:13 in the pinned worktree (own `storage/`, so the
shared compiled-view cache that corrupted the earlier attempt cannot affect it), restarted 17:21 after a
collision in the evidence directory; the transcript is appended live. At hand-off it is **still running with
0 failure marks**. C-1 stays a condition either way: the suite does not finish inside a 600 s window on this
host, and the r1 report records a 40-minute attempt that had to be stopped.

## 7. Verdict — unchanged, and why

- Matrix, computed independently: **15 PASS · 9 CONDITION · 0 FAIL · 0 OPEN** of 24 ACs — identical to
  `TC-001-004-report-r1.md`. D3 and F-2 are closed on `5fb318e5` in source, in the shipped chunk and in the
  rendered geometry.
- The run still **does not bank** (0 of 3): nine clauses need the served app (C-5), the full suite does not
  complete (C-1), CR has not reviewed the banner move (C-0), and two classes are pre-existing red (F-1, F-5)
  so AC7's test clause is undecidable (C-7).
- **`763795fa` is not covered by this report.** Its 4 PHP files are outside the UI change set and its
  frontend bytes are identical to `5fb318e5`, so §3–§4 describe what it renders — but it is a new build with
  an unreviewed backend change, and the three-run sequence must restart on it.

## 8. Evidence — `projects/mylrmp/05-qa/evidence/tc-001-004-r1/run1-corroboration/`

| file | content |
|---|---|
| `build-identity.txt` | head at 17:14, both refs, `git log`, the move note |
| `change-set.txt` | counts, numstat, forbidden trees, Blade blobs, source sha256 |
| `php-gates.txt` | filters executed on `763795fa` (after the move) — identical numbers |
| `php-gates-5fb318e5.txt` | the same gates in the pinned worktree — the graded build |
| `artefact-gates.txt` | manifest, blob parity, chunk rules, anchor check at 4 refs |
| `company-measure.json`, `officer-measure.json`, `geometry-summary.txt` | the 17-width and officer tables |
| `company-<1440…390>.png`, `officer-<1440…390>.png` | captures |
| `harness-build.py`, `harness-company.html`, `harness-officer.html` | the harness and its builder (blob-sha asserted) |
| `anchor-check.py`, `compare-nav.py`, `panel-presence.py`, `group-order.py` | the framework-free checks |
| `industri-nav.json`, `nav-base.json`, `nav-head.json` | 55-leaf nav dump at base and build |
| `bingkai-node-gate.txt` | the node gate the PHP case skips |
| `full-suite-5fb318e5.txt` | the full-order transcript, appended live |
