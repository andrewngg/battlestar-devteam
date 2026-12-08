# TC-001..TC-004 · QA report — PR #796 GUI revamp (static verification only)

- Role: [QA] · 2026-12-08 · node `workforce-win11`
- Delivery tree: `C:/Users/Admin/work/mylrmp2`, branch `TC-001-003/gui-revamp`,
  HEAD `d553b56` + TC-004 fix round **staged, uncommitted** (11 index entries, 0 unstaged,
  0 untracked). Base: `origin/irfan_dev` = `64c153fa`. Nothing was staged, committed or
  checked out by QA; no server, no `php`, no `npm`, no browser.
- Inputs: `01-spec/TC-00{1,2,3}-acceptance.md`, `02-design/TC-00{1,2,3}/README.md`,
  `03-dev/changeset.md` + the patches + `03-dev/checks/`, `04-cr/pr-7-review-r2.md` (APPROVE).
- Report id: `TC-001-004` (sign-off covers TC-001..TC-003 delivery + TC-004 fix round).

## VERDICT: **CONDITIONAL PASS — sign-off withheld**

Of 24 acceptance criteria: **15 verified PASS on static evidence**, **7 held as conditions**
because the remaining proof is a gate this node cannot run (value equality, computed boxes,
redirect/flash, per-route DOM), and **2 are OPEN** on a source-level gap (480px tap targets,
TC-001 AC6 and TC-003 AC6). Nothing in the 7-file code change set is wrong: scope, nav reorder,
Blade restores, hashes and the three graded surfaces hold up under independent checking. One
artefact defect ([D2]) and one spec-vs-design conflict ([D1]) must be closed before a clean PASS.

Grading rule used in the matrices below: **PASS** = the criterion's claim is fully established
from the source/diff; **CONDITION** = the row's source evidence holds but a named clause needs an
environment this node lacks; **OPEN** = a static check already contradicts the criterion.

Sign-off is not granted. PR #796 stays **draft**.

---

## 1. Change-set scope — **PASS**

`git diff --name-status origin/irfan_dev` on the worktree (index == worktree) lists exactly
the 7 paths approved by [CR]:

```
M config/mylrmp-modules.php
M resources/css/app.css
M resources/js/Layouts/IndustriLayout.vue
M resources/js/Layouts/OfficerLayout.vue
M resources/js/Pages/Industri/Dashboard.vue
M resources/js/Pages/Industri/PilihSyarikat.vue
M resources/js/Pages/Officer/Dashboard.vue
```

- 162 insertions / 35 deletions, 7 files. `git status --porcelain -uall` shows no untracked
  file; `git ls-files --others` is empty.
- 0 paths under `app/`, `routes/`, `database/`, `resources/views/`; `sidebarPortal.ts` and
  `app/Http/Middleware/HandleInertiaRequests.php` untouched, so the `officerNav` / `industri_nav`
  prop shapes are unchanged (TC-001 AC7, TC-002 AC6, TC-003 AC7).
- The staged index holds the 11 expected entries (5 Vue/CSS edits, 5 Blade restores, 1 delete);
  with the restores applied the tree no longer differs from baseline in `resources/views/`.
- Residual, expected: `git diff --name-status origin/irfan_dev...HEAD` still prints **13** paths
  because the fix round is uncommitted — that is [Git]'s ship gate G1, not a delivery defect.
- Evidence: `evidence/scope.txt`.

## 2. Restored Blade files — **PASS** (no new Blade syntax possible)

Blob-hash equality against `origin/irfan_dev`, not "modified back":

| file | index blob | baseline | |
|---|---|---|---|
| `resources/views/layouts/industri.blade.php` | `b11b8318` | `b11b8318` | MATCH |
| `resources/views/components/layouts/industri.blade.php` | `cf6133bc` | `cf6133bc` | MATCH |
| `resources/views/industri/dashboard.blade.php` | `c54a2bf1` | `c54a2bf1` | MATCH |
| `resources/views/officer/dashboard.blade.php` | `42f0b39c` | `42f0b39c` | MATCH |
| `resources/views/components/layouts/officer.blade.php` | `9524afa6` | `9524afa6` | MATCH |

`resources/views/industri/pilih-syarikat.blade.php` is absent from the index and from disk
(`git cat-file -e` fails), and `git diff origin/irfan_dev -- resources/views/` is empty.
Because these files are byte-identical to what the base branch already ships, no Blade syntax
can have been introduced; `php -l` would add nothing here (**C1** is a formality, recorded not
waived). Evidence: `evidence/scope.txt`.

## 3. TC-001 — `/industri` dashboard + sidebar (8 ACs: 3 PASS · 4 CONDITION · 1 OPEN)

| AC | Verdict | Evidence |
|---|---|---|
| AC1 nav completeness | **PASS (static)** | Normalised, comment-stripped line multisets: **473 vs 473**, 0 only-in-base, 0 only-in-current. Keys 10/10, labels 56/56, `external => true` 5/5, `can` gate multiset identical (25 gates), (label,route) tuple set identical (38). Output order = Design Q2: `RACUN → e-Premis → e-HTP → e-PCO → e-Iklan → e-Exam → e-Lesen LRMP → i-Services → e-Import → BAJA`; Akaun: `Profil → Ejen → Bayaran → Temujanji → Pratonton SRS (external) → Aplikasi Mudah Alih (external)`. Pure reorder, 0 lost / 0 duplicated / 0 url-changed. `evidence/nav-audit.txt` |
| AC2 active state | **CONDITION (C2)** | The only template change in the nav is `:title` + an `sr-only`/`nav-luar` span on external leaves (`IndustriLayout.vue:227–228, 243, 247`); active-state logic untouched. Per-route proof needs the routes running. |
| AC3 KPI cards | **CONDITION (C2)** | Source: 4 cards (`Dashboard.vue:150, 154, 179, 183`), exactly one `.kpi-utama` on `Dalam Proses` (Design Q1), chip `PERLU TINDAKAN` only when `tindakan.length > 0` (`:157`), footer `Link` → `/industri/permohonan` (`:167`), primary rule `.industri-shell .kpi.kpi-utama { border-top: 3px solid var(--el-biru) }` (`IndustriLayout.vue:729`), value bindings unchanged (`total`, `dalamProses`, `approved`, `rejected`). Value-vs-prop equality needs the page running. |
| AC4 no content removed | **CONDITION (C2)** | The `Dashboard.vue` diff touches only the second card's label row and footer; onboarding card, action list, CiriBaharu/Soalan slots, recent table and empty state are untouched (diff hunk count: 1). Presence per fixture is a DOM check. |
| AC5 mobile | **CONDITION (C2)** | Source: KPI row is 2 columns for `max-width: 959px` (`IndustriLayout.vue:695`), which covers 480px; new ≤480 block sets `.kpi` padding and `.kpi-val` 32px for all four cards equally (`:734–737`); drawer contract untouched (`sidebarPortal.ts` unchanged). Drawer open/close and `scrollWidth <= innerWidth` need a browser. |
| AC6 touch targets | **OPEN [D1]** | Rule exists (`IndustriLayout.vue:739`) and matches Design Q3 verbatim, but it enumerates only 6 controls: `topbar-menu, notif-btn, hdr-oku, hdr-peta, hdr-cari, prof-akaun`. Two rendered topbar controls are outside it and measure below 44px at 480px per baseline CSS: the `Buat Permohonan` CTA `.topbar-right > .btn-primary` = **36×40** (`app.css:7825` height 40 + `app.css:7831` width 36; visible whenever `!halamanBorang && bolehMohon`), and `SoalanButang` `.hdr-soalan` = **40px tall** (`app.css:7814`). AC6 says *every* interactive element in the sidebar and topbar. `evidence/ac-source-audit.txt` |
| AC7 backend untouched | **PASS (static)** | 0 paths under `app/Http`, `routes/`, `database/`; `config/mylrmp-modules.php` diff is confined to `industri_nav`. `php artisan test` is **C1**. |
| AC8 process | **PASS** | CR approval on file (`04-cr/pr-7-review-r2.md`), this report names pass/fail per AC, dual-write below. |

## 4. TC-002 — `/industri/pilih-syarikat` picker (7 ACs: 5 PASS · 2 CONDITION)

| AC | Verdict | Evidence |
|---|---|---|
| AC1 listing completeness | **PASS (static)** | Row template unchanged: `.ej-nama` + `.ej-meta` (SSM-conditional) at `PilihSyarikat.vue:38–39`; `Sedang digunakan` pill kept at `:41`. Only additive class `pl-baris-emas` on the current `<li>` (`:36`). |
| AC2 selection affordance | **PASS (static)** | One `<button>` per row (`:42`); wordings `Teruskan dengan syarikat ini` / `Bertindak bagi syarikat ini` / `Sedang bertukar…`; `:disabled="!!memilih"` on every row (all disabled while one is busy); spinner `pl-spinner` rendered only on the clicked row (`:43–45`); `aria-busy` kept. The observed state machine is **C2**. |
| AC3 selection works e2e | **CONDITION (C2)** | `router.post('/industri/pilih-syarikat', { syarikat: s.id })` unchanged (`:16–20`), `onFinish` clears `memilih`; redirect/flash/revisit need the app running. |
| AC4 sidebar matches nav model | **PASS (static)** | Shared `IndustriLayout.vue` nav model is the TC-001 one; `/industri/pilih-syarikat` is not in `industri_nav` (0 items active) and Design Q2 confirms no agent item was added. |
| AC5 mobile | **CONDITION (C2)** | Source: ≤480 rows stack, buttons full width `min-height: 44px`, meta `overflow-wrap: anywhere` (`:73–77`); current-row accent is a 3px *transparent* border on every row with colour only on `.pl-baris-emas` (`:69–70`), so rows stay aligned (N1). `scrollWidth <= innerWidth` is a rendered measurement (**C2**). |
| AC6 backend untouched | **PASS (static)** | No `app/`, `routes/`, `database/` path; validation/`EjenSyarikat` flow not in the diff. `php artisan test` is **C1**. |
| AC7 process | **PASS** | as above. |

Also present and correct: empty state `v-else` on `syarikat.length === 0` with icon, `Tiada syarikat dalam senarai`, sub-text and `Mohon mewakili syarikat` → `/industri/mewakili` (`:50–59`, not dead-ended), and `prefers-reduced-motion: reduce { .pl-spinner { animation: none } }` (`:78`, N2).

## 5. TC-003 — `/pegawai` dashboard + sidebar (9 ACs: 7 PASS · 1 CONDITION · 1 OPEN)

| AC | Verdict | Evidence |
|---|---|---|
| AC1 sidebar completeness | **PASS (static)** | `OfficerLayout.vue` diff is 2 lines: `rvp-nav` added to `.sidebar-body` (`:157`) and `rvp-topbar` to the header (`:203`). No item, label, url, child or caption was removed or reworded; the `officerNav` producer is untouched. |
| AC2 grouping semantics | **PASS (static)** | `Kerja saya` / `Untuk rujukan` split and the `baca` predicate are template logic that the diff does not touch. |
| AC3 active state | **CONDITION (C2)** | `:aria-current`/`active` bindings unchanged; per-route proof needs the app. |
| AC4 KPI tiles | **PASS (static)** | `.rvp-tile` on the module tiles (`Officer/Dashboard.vue:193`), uniform `padding: 16px` + `min-height: 64px` flex centre, primary `28px` > secondary `16px` (`.rvp-tile .tile-stat:nth-child(...)`, `app.css:8473–8478`), `rvp-tile-link` on e-Lesen (`:232`). Muted behaviour is the **baseline** rule, unchanged: `.tile-stat.muted { opacity: 0.35 }` at `app.css:1344` (byte-identical to baseline) and the banner contains **no** `display: none`. |
| AC5 no panel removed | **PASS (static)** | Only the e-Lesen tile changed (M2 three-way `v-if / v-else-if`: >1 children → per-child buttons, `=== 1` → single `rvp-buka` link, `0` → no control, `Officer/Dashboard.vue:241–250`). `mulakan`, `PetiTugasan`, `PetaOperasiLangsung`, `PapanKetua`, `Studio Dokumen`, `PapanKemajuan`, CiriBaharu/Soalan untouched. |
| AC6 mobile | **OPEN [D1]** | 44px rule present and anchored on the new namespace (`app.css:8491`, 7 enumerated controls — menu, cari, bell, AlatOku, PetaAliran, SoalanButang, StatusTalian), all resolvable to real elements. But two more topbar controls are outside the enumeration and below 44px: `.topbar-logo` (a `Link` wrapping a `34px`-tall crest at ≤699px, `app.css:475`; still rendered at 480 — hidden only at ≤360) and `.prof-akaun` (min-height 44 but ≈40px wide with initials only: 36px avatar `app.css:7826` + 4px padding, `app.css:7851/7864`). Grid reflow is safe: `.module-grid` 1-col at ≤599 (baseline, CR-verified absent from the banner). `evidence/ac-source-audit.txt` |
| AC7 backend & contract | **PASS (static)** | 7-path list has no `app/Http`, `routes/`, `database/`, no `HandleInertiaRequests`; `officerNav` shape unchanged. `php artisan test` is **C1**. |
| AC8 additive & reversible | **PASS (static)** | `app.css` diff is a **single hunk appended at EOF** (`@@ -8454,3 +8454,41 @@`), 38 added lines, **0 deleted lines** — so every existing `.portal-shell` rule is byte-identical. Banner `/* === TC-003 R3 revamp namespace (.rvp-*) ===` at `8458` to `/* === end .rvp-* === */` at `8494`; every non-comment, non-brace line inside starts with `.rvp-`. No `.module-grid`, no `.prof-btn`, no `display: none`. Revert = delete the banner + drop 6 `rvp-*` class attributes. |
| AC9 process | **PASS** | as above. |

## 6. Changeset / manifest consistency — hashes **PASS**, artefact set **FAIL [D2]**

- **Hashes:** all 7 `sha256` prefixes match `03-dev/changeset.md` exactly — `d2bdf0cf`, `1b464866`,
  `24b36f10`, `0c7af54d`, `77f8d6b0`, `62ad6ee2`, `fdfb24a5`. Trailing newline on all 7.
  Dev's `checks/static-check.mjs` (the record `changeset.md` cites) re-run by QA on the delivered
  tree: **ALL CHECKS PASSED**, including `AC1: exactly 7 files`, `AC1: no resources/views path`,
  the TC-004 CSS/component assertions and the Q2 module order.
- **Line-count column:** `changeset.md` uses `wc -l + 1` for six files and `wc -l` for `app.css`
  (8494 vs 8495). Cosmetic, already logged as CR nit N-a; not a blocker.
- **[D2] The provenance set in `03-dev/` contradicts itself.** `mylrmp-tc001-003.patch`
  (7 files, 26120 bytes) **matches** the tree: `git apply --check --reverse` → **exit 0**.
  `mylrmp-tc001-003-vue.patch` (7 files, 26970 bytes) **does not**: reverse-check **exit 1**, and
  it carries classes the tree never had (`rvp-nav-item` ×7, `rvp-nav-group`) — a superseded
  pre-fix-round revision. `mylrmp-tc001-003-vue.stat.txt` (187/40) and
  `checks/static-checks-tc001-003.txt` (asserts `rvp-nav-item` ×6, `rvp-nav-group` ×3,
  `rvp-lewat` ×1, `TC-001 revamp - additive`) belong to that same stale revision — the delivered
  files contain **none** of those strings. `03-dev/README.md`'s "superseded artefacts" note is
  **inverted**: it calls `mylrmp-tc001-003.patch` superseded and `-vue.patch` current, while the
  tree matches the former. `changeset.md` itself is accurate.
  Impact: documentation only — the 7 delivered files are hash-verified — but [Git] must not
  attach the stale patch to PR #796 and the PR body must cite the hash list, not the -vue stat.
  Evidence: `evidence/changeset-integrity.txt`, `evidence/patch-provenance.txt`.

## 7. Conditions — gates this node cannot run (not failures, not waived)

| # | Gate | Why it cannot run here | Consequence if it fails |
|---|---|---|---|
| C1 | `php -l config/mylrmp-modules.php`, `php artisan test`, Blade compile | no PHP binary, no `vendor/` | TC-001 AC7, TC-002 AC6, TC-003 AC7 cannot be signed green |
| C2 | `npm run build` (or `npx vue-tsc --noEmit`) | no `node_modules/` | SFC/type regressions would surface only in CI |
| C3 | Runtime DOM audit at 1440/960/768/480 with the §2 fixtures | QA mandate is static-only; no server started | AC2/AC4/AC5 and the value-equality halves of AC3/AC4 stay unproven |
| C4 | TC-002 state machine (idle → one busy + all disabled → redirect + flash) | needs the POST route live | AC2/AC3 of TC-002 remain source-level only |
| C5 | 480px tap-area audit for the controls named in [D1] | needs rendered boxes | If the audit confirms 36×40 and 34/40px boxes, AC6 fails on both portals |
| C6 | [Git] commits the staged tree unmodified (ruling R3) | not QA's remit | `git diff --name-status origin/irfan_dev...HEAD` keeps printing 13 paths until that commit lands (7 after it); any drift = new review |

## 8. Open items for [Leader] / [Dev] / [Git]

1. **[D1] 480px tap targets (AC6, TC-001 + TC-003).** Design Q3's enumeration (and CR ruling R2)
   covers the icon buttons, not the CTA/logo/account boxes. Either
   (a) extend the rule — add `.topbar-right > .btn-primary` and `.hdr-soalan` to
   `IndustriLayout.vue:739`, and `.topbar-logo` (+ `.prof-akaun` width) to `app.css:8491` — or
   (b) **[Spec]/[Design] amend AC6** to name the audited control set, which is a spec change
   [Leader] must rule on (team rule: no redesign without a spec update). One-line CSS fix each;
   no other file is involved. Until one of these lands, AC6 is not signed.
2. **[D2] Stale provenance artefacts** (above) — delete or mark superseded before [Git] opens the
   PR body / attaches evidence.
3. **Nit N-a** — `app.css` line count column in `changeset.md` (8494 vs 8495). Cosmetic.
4. **Observation, no action** — Design Q7 rule 3 words the link tile control as "Buka"; the M2 fix
   labels it with the child's destination instead. CR approved this (one jump per tile, label names
   the target); recorded so it is not re-litigated.
5. **[Git] G1** — HEAD is still `d553b56` (13 files in `...HEAD`). QA's PASS-on-content assumes the
   staged tree is committed unmodified; the 7 hashes in §6 are the acceptance fingerprint.

## 9. Evidence index (`projects/mylrmp/05-qa/evidence/`)

| File | Content |
|---|---|
| `scope.txt` | name-status/stat vs `origin/irfan_dev`, `status -uall`, backend-path grep, Blade blob equality, orphan view absence |
| `nav-audit.txt` | 473/473 normalised line multisets, keys/labels/external/can counts, gate + tuple diffs, resulting order, PHP delimiter balance |
| `ac-source-audit.txt` | KPI cards and primary-emphasis lines, 480px rules, topbar enumeration vs rendered controls with baseline box sizes, TC-002 triple signal/spinner/empty state, TC-003 `rvp-*` usage, muted `.35`, banner bounds, additive-only proof |
| `changeset-integrity.txt` | sha256 vs `changeset.md`, declared vs actual line counts, patch comparison, stale static-check record, `static-check.mjs` re-run |
| `patch-provenance.txt` | `git apply --check --reverse` exit codes per patch (direct, not via a pipeline) |
| `runtime-gates.txt` | toolchain probe (php/composer absent, node v26.12.1, no vendor/node_modules), what was run instead, the Blade-byte-equality argument |

## 10. Sign-off

```
[QA] CONDITIONAL PASS — SIGN-OFF WITHHELD for TC-001..TC-004 / PR #796
     24 ACs: 15 PASS (static) · 7 CONDITION (C1-C6) · 2 OPEN ([D1] AC6 at 480px, both portals)
     Code change set: 7 files, hashes verified, 0 backend/Blade paths — no defect found in it.
     Blocking before a clean PASS: [D1] spec-or-CSS decision, C1/C2 gates green, [Git] G1 commit.
     Signed: [QA] · 2026-12-08 · node workforce-win11 · static verification only, no server run.
```
