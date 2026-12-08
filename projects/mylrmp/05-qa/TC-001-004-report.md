# TC-001..TC-004 · QA report — PR #796 GUI revamp — **Revision 2** (static verification only)

- Role: [QA] · 2026-12-08 · node `workforce-win11`
- **Revision 2** supersedes Rev 1 (13:28). Trigger: CR r4 **APPROVE** of the widened Q3
  amendment round, re-audited here. Changed in this revision: TC-001 AC6 and TC-003 AC6
  re-graded, **[D2] re-checked and closed**, verdict and conditions re-issued.
- Delivery tree: `C:/Users/Admin/work/mylrmp2`, branch `TC-001-003/gui-revamp`,
  HEAD `4fd2bec8` + the **uncommitted 3-file round** (`resources/css/app.css`,
  `IndustriLayout.vue`, `OfficerLayout.vue`). Base: `origin/irfan_dev` = `64c153fa`.
  Nothing was staged, committed or checked out by QA; no server, no `php`, no `npm`,
  no browser. QA wrote only under `projects/mylrmp/05-qa/`.
- Inputs: `01-spec/TC-00{1,2,3}-acceptance.md`, `02-design/TC-001-003-amendment-q3.md`
  (binding §2/§3.1/§3.2), `00-brief/ruling-pr7-r3-m1-amendment-scope.md` (D3),
  `00-brief/TC-005-q3-amendment-closeout.md`, `04-cr/pr-7-review-r4.md` (APPROVE),
  `03-dev/changeset.md` + `03-dev/checks/` (re-run, not read).
- PR #796 (`gh pr view 796`): `OPEN`, `isDraft: true`, base `irfan_dev`, head `4fd2bec8`.

## VERDICT: **CONDITIONAL PASS — sign-off conditions are environment gates only**

Of 24 acceptance criteria: **17 PASS on static evidence**, **7 CONDITION** (source holds, a
named clause needs C1/C2/C5), **0 OPEN**. Both defects that blocked Rev 1 are closed:

- **[D1] 480 px tap targets (TC-001 AC6, TC-003 AC6) — CLOSED.** Both amended blocks carry
  the complete audited enumeration (11/11 industri topbar, 12/12 officer topbar, 5/5 sidebar
  in both portals), with `min-width` **and** `min-height` 44px `!important` inside
  `@media (max-width: 480px)`, and `.rvp-sidebar` on the officer `<nav>`. No source-level
  contradiction remains; both ACs re-graded **OPEN → PASS (static)**.
- **[D2] provenance artefacts — CLOSED.** Both patches are byte-identical to
  `git diff origin/irfan_dev` (sha256 `3c2c1096…`, 27735 B each), identical to each other,
  and reverse-apply on the tree with exit 0. One documentation residue is recorded as N-b
  (no artefact impact).

**Why CONDITIONAL PASS and not PASS:** AC6's own pass definition is *"0 violations in the
DOM audit"*, and five further ACs (TC-001 AC2–AC5, TC-003 AC3) are per-route rendered
checks; TC-002 AC3/AC5 need a live POST/redirect and rendered rows. Static inspection cannot produce those even with
perfect source evidence, and this node has no browser. The source gap that made AC6 **OPEN**
is gone; what remains is the environment. That is the precise difference, and it is why the
sign-off is conditional on C1/C2/C5 rather than withheld on a code defect.

Grading used below: **PASS (static)** = the criterion's claim is established from source/diff;
**CONDITION** = source evidence holds but a named clause needs an environment this node lacks;
**OPEN** = a static check already contradicts the criterion. No row is OPEN.

---

## 1. Change-set scope — **PASS**

`git diff --name-status origin/irfan_dev` lists exactly the 7 approved paths; the round
itself is exactly 3 modified files, 0 staged, 0 untracked (`git status --porcelain -uall`):

```
M config/mylrmp-modules.php
M resources/css/app.css
M resources/js/Layouts/IndustriLayout.vue
M resources/js/Layouts/OfficerLayout.vue
M resources/js/Pages/Industri/Dashboard.vue
M resources/js/Pages/Industri/PilihSyarikat.vue
M resources/js/Pages/Officer/Dashboard.vue
```

- 188 insertions / 36 deletions vs base. `app.css` is a single insertion-only hunk
  (`@@ -8454,3 +8454,52 @@`, 49 `+`, 0 `-`): the baseline 480 block (`app.css:7828-7834`) is
  byte-identical to `origin/irfan_dev`.
- 0 paths under `app/`, `routes/`, `database/`, `resources/views/`; the only `.php` file in
  the diff is `config/mylrmp-modules.php`, confined to `industri_nav`.
- `sidebarPortal.ts` and `HandleInertiaRequests.php` untouched (0-name diff), so the
  `officerNav` / `industri_nav` prop shapes are unchanged (TC-001 AC7, TC-002 AC6, TC-003 AC7).
- `git diff --name-status origin/irfan_dev...HEAD` still shows the 7 paths at the committed
  size (162/35) because the round is uncommitted; it becomes 188/36 when [Git] commits.
  That is ship gate G1, not a delivery defect.
- Evidence: `evidence/scope.txt`, `evidence/rev2-d2-patches.txt` §5.

## 2. Restored Blade files — **PASS** (re-verified; no new Blade syntax possible)

Blob-hash equality against `origin/irfan_dev`, not "modified back":

| file | origin blob | worktree blob | |
|---|---|---|---|
| `resources/views/layouts/industri.blade.php` | `b11b8318` | `b11b8318` | MATCH |
| `resources/views/components/layouts/industri.blade.php` | `cf6133bc` | `cf6133bc` | MATCH |
| `resources/views/industri/dashboard.blade.php` | `c54a2bf1` | `c54a2bf1` | MATCH |
| `resources/views/officer/dashboard.blade.php` | `42f0b39c` | `42f0b39c` | MATCH |
| `resources/views/components/layouts/officer.blade.php` | `9524afa6` | `9524afa6` | MATCH |

`resources/views/industri/pilih-syarikat.blade.php` is absent from both `origin/irfan_dev`
and the tree, and `git diff origin/irfan_dev -- resources/views/` is empty. Because the files
are byte-identical to what the base already ships, no Blade syntax can have been introduced;
`php -l` / `view:cache` add nothing here (**C1** is a formality, recorded not waived).

## 3. TC-001 — `/industri` dashboard + sidebar (8 ACs: 4 PASS · 4 CONDITION · 0 OPEN)

| AC | Verdict | Evidence |
|---|---|---|
| AC1 nav completeness | **PASS (static)** | Normalised, comment-stripped line multisets **473 vs 473**, 0 only-in-base, 0 only-in-current. Keys 10/10, labels 56/56, `external => true` 5/5, `can` gate multiset identical (25), (label,route) tuple set identical (38). Output order = Design Q2: `RACUN → e-Premis → e-HTP → e-PCO → e-Iklan → e-Exam → e-Lesen LRMP → i-Services → e-Import → BAJA`; Akaun: `Profil → Ejen → Bayaran → Temujanji → Pratonton SRS (external) → Aplikasi Mudah Alih (external)`. Pure reorder, 0 lost / 0 duplicated / 0 url-changed. `evidence/nav-audit.txt` |
| AC2 active state | **CONDITION (C5)** | The only template change in the nav is `:title` + an `sr-only`/`nav-luar` span on external leaves (`IndustriLayout.vue:227–228, 243, 247`); active-state logic untouched. Per-route proof needs the routes running. |
| AC3 KPI cards | **CONDITION (C5)** | Source: 4 cards (`Dashboard.vue:150, 154, 179, 183`), exactly one `.kpi-utama` on `Dalam Proses` (Design Q1), chip `PERLU TINDAKAN` only when `tindakan.length > 0` (`:157`), footer `Link` → `/industri/permohonan` (`:167`), primary rule `.industri-shell .kpi.kpi-utama { border-top: 3px solid var(--el-biru) }` (`IndustriLayout.vue:729`), value bindings unchanged (`total`, `dalamProses`, `approved`, `rejected`). Value-vs-prop equality needs the page running. |
| AC4 no content removed | **CONDITION (C5)** | The `Dashboard.vue` diff touches only the second card's label row and footer; onboarding card, action list, CiriBaharu/Soalan slots, recent table and empty state are untouched (diff hunk count: 1). Presence per fixture is a DOM check. |
| AC5 mobile | **CONDITION (C5)** | Source: KPI row 2 columns for `max-width: 959px` (`IndustriLayout.vue:695`), covers 480; the ≤480 block sets `.kpi` padding and `.kpi-val` 32px for all four cards equally (`:734–737`); drawer contract untouched (`sidebarPortal.ts` unchanged). Drawer open/close and `scrollWidth <= innerWidth` need a browser. |
| AC6 touch targets | **PASS (static)** — was OPEN [D1] | Rule `IndustriLayout.vue:737–743` (sidebar, 5/5) and `:745–753` (topbar, 11/11), both inside the existing `@media (max-width: 480px)` at `:734`, each with `min-width: 44px !important` + `min-height: 44px !important`. Full amendment set present once, 0 missing / 0 extra / 0 duplicate: topbar includes `.topbar-cari`, `.hdr-cari`, `.status-talian`, `.topbar-right > .btn-primary`, `.topbar-right > .btn-ghost`, `.prof-akaun`; sidebar includes `.brand-anchor`, `.nav-a`, `.nav-parent`, `.nav-child`, `.sidebar-togol`. Every control Rev 1 flagged is now covered where it renders (CTA 36×40, `.hdr-soalan` 40 tall, `.topbar-logo` 34 in the officer list, `.prof-akaun` 40 wide); the `!important` min-* beats the baseline (0,5,0) 36×40 rules. `.topbar-back` is `display: none` at ≤767 (`IndustriLayout.vue:704`), so it is not rendered at 480. `evidence/rev2-ac6-audit.txt` |
| AC7 backend untouched | **PASS (static)** | 0 paths under `app/Http`, `routes/`, `database/`; `config/mylrmp-modules.php` diff is confined to `industri_nav`. `php artisan test` is **C1**. |
| AC8 process | **PASS** | CR r4 approval on file, this report names pass/fail per AC, dual-write below. |

## 4. TC-002 — `/industri/pilih-syarikat` picker (7 ACs: 5 PASS · 2 CONDITION)

| AC | Verdict | Evidence |
|---|---|---|
| AC1 listing completeness | **PASS (static)** | Row template unchanged: `.ej-nama` + `.ej-meta` (SSM-conditional) at `PilihSyarikat.vue:38–39`; `Sedang digunakan` pill kept at `:41`. Only additive class `pl-baris-emas` on the current `<li>` (`:36`). |
| AC2 selection affordance | **PASS (static)** | One `<button>` per row (`:42`); wordings `Teruskan dengan syarikat ini` / `Bertindak bagi syarikat ini` / `Sedang bertukar…`; `:disabled="!!memilih"` on every row; spinner `pl-spinner` rendered only on the clicked row (`:43–45`); `aria-busy` kept. The observed state machine is **C5**. |
| AC3 selection works e2e | **CONDITION (C5)** | `router.post('/industri/pilih-syarikat', { syarikat: s.id })` unchanged (`:16–20`), `onFinish` clears `memilih`; redirect/flash/revisit need the app running. |
| AC4 sidebar matches nav model | **PASS (static)** | Shared `IndustriLayout.vue` nav model is the TC-001 one; `/industri/pilih-syarikat` is not in `industri_nav` (0 items active) and Design Q2 confirms no agent item was added. |
| AC5 mobile | **CONDITION (C5)** | Source: ≤480 rows stack, buttons full width `min-height: 44px`, meta `overflow-wrap: anywhere` (`:73–77`); current-row accent is a 3px *transparent* border on every row with colour only on `.pl-baris-emas` (`:69–70`), so rows stay aligned (N1). `scrollWidth <= innerWidth` is a rendered measurement. |
| AC6 backend untouched | **PASS (static)** | No `app/`, `routes/`, `database/` path; validation/`EjenSyarikat` flow not in the diff. `php artisan test` is **C1**. |
| AC7 process | **PASS** | as above. |

Also present and correct: empty state `v-else` on `syarikat.length === 0` with icon,
`Tiada syarikat dalam senarai`, sub-text and `Mohon mewakili syarikat` →
`/industri/mewakili` (`:50–59`, not dead-ended), and
`prefers-reduced-motion: reduce { .pl-spinner { animation: none } }` (`:78`, N2).

## 5. TC-003 — `/pegawai` dashboard + sidebar (9 ACs: 8 PASS · 1 CONDITION · 0 OPEN)

| AC | Verdict | Evidence |
|---|---|---|
| AC1 sidebar completeness | **PASS (static)** | `OfficerLayout.vue` diff is one line: `rvp-sidebar` added to the outer `<nav class="sidebar">` at `:152`. No item, label, url, child or caption removed or reworded; `rvp-nav` stays on `.sidebar-body` (`:157`); the `officerNav` producer is untouched. |
| AC2 grouping semantics | **PASS (static)** | `Kerja saya` / `Untuk rujukan` split and the `baca` predicate are template logic that the diff does not touch. |
| AC3 active state | **CONDITION (C5)** | `:aria-current`/`active` bindings unchanged; per-route proof needs the app. |
| AC4 KPI tiles | **PASS (static)** | `.rvp-tile` on the module tiles (`Officer/Dashboard.vue:193`), uniform `padding: 16px` + `min-height: 64px` flex centre, primary `28px` > secondary `16px` (`.rvp-tile .tile-stat:nth-child(...)`, `app.css:8473–8478`), `rvp-tile-link` on e-Lesen (`:232`). Muted behaviour is the **baseline** rule, unchanged: `.tile-stat.muted { opacity: 0.35 }` at `app.css:1344` (byte-identical to baseline) and the banner contains **no** `display: none`. |
| AC5 no panel removed | **PASS (static)** | Only the e-Lesen tile changed (M2 three-way `v-if / v-else-if`: >1 children → per-child buttons, `=== 1` → single `rvp-buka` link, `0` → no control, `Officer/Dashboard.vue:241–250`). `mulakan`, `PetiTugasan`, `PetaOperasiLangsung`, `PapanKetua`, `Studio Dokumen`, `PapanKemajuan`, CiriBaharu/Soalan untouched. |
| AC6 mobile | **PASS (static)** — was OPEN [D1] | `app.css:8490–8495` (sidebar, 5/5) and `:8500` (topbar, 12/12), both inside the ≤480 block at `:8487`, each with both `min-*` `!important`. `rvp-sidebar` is on the officer `<nav>` (`OfficerLayout.vue:152`); `rvp-topbar` is on the header (`:203`). Topbar includes `.hdr-cari` (B1), `.topbar-cari`, `.status-talian`, `.topbar-logo`, `.prof-akaun`, `.topbar-right > .btn-primary`, `.topbar-right > .btn-ghost`; sidebar includes all five. Rules sit inside the `.rvp-*` banner (`:8458`–`:8505`) and are `.rvp-`-prefixed. The `!important` floor beats the baseline (0,5,0) 36×40 sizing. `evidence/rev2-ac6-audit.txt` |
| AC7 backend & contract | **PASS (static)** | 7-path list has no `app/Http`, `routes/`, `database/`, no `HandleInertiaRequests`; `officerNav` shape unchanged. `php artisan test` is **C1**. |
| AC8 additive & reversible | **PASS (static)** | `app.css` diff vs base is one insertion-only hunk inside the `.rvp-*` banner; every existing `.portal-shell` rule byte-identical. Banner `/* === TC-003 R3 revamp namespace (.rvp-*) ===` at `8458` to `/* === end .rvp-* === */` at `8505`; every non-comment, non-brace line inside starts with `.rvp-`. No `.module-grid`, no `.prof-btn`, no `display: none`. Revert = delete the banner + drop 7 `rvp-*` class attributes. |
| AC9 process | **PASS** | as above. |

## 6. Q3 amendment coverage — the AC6 evidence in one place

Method: independent brace-matching parser (not the 03-dev check); each rule located by marker,
selector read to `{`, body brace-matched, `:is()` list split on top-level commas and diffed
against the amendment's own list per portal.

| Block | n | missing / extra / dup | min-width 44 `!important` | min-height 44 `!important` | Location |
|---|---|---|---|---|---|
| industri sidebar | 5 | none | yes | yes | `IndustriLayout.vue:737–743`, inside `@media (max-width: 480px)` `:734` |
| industri topbar | 11 | none | yes | yes | `IndustriLayout.vue:745–753`, same block |
| officer sidebar | 5 | none | yes | yes | `app.css:8490–8495`, inside `@media (max-width: 480px)` `:8487` |
| officer topbar | 12 | none | yes | yes | `app.css:8500`, same block |

- Every enumerated class resolves to a rendered element (component roots included:
  `CarianPantas.vue:234` `.hdr-cari`, `AlatOku.vue:239`, `PetaAliran.vue:287`,
  `SoalanButang.vue:20`, `StatusTalian.vue:33`, `MenuProfil.vue:49` `.prof-akaun`,
  `LocengNotifikasi` root via `:class="kelas"` = `btn-ghost notif-btn` / `notif-btn`).
- Ancestry holds: the industri rule is scoped `.industri-shell .topbar`, the officer rule
  `.rvp-topbar` on `<header class="topbar rvp-topbar">`, the officer sidebar rule
  `.rvp-sidebar` on the outer `<nav>`; every target is a descendant.
- `.topbar-back` (the only other interactive control in the bar) is `display: none` at
  `max-width: 767px` (`IndustriLayout.vue:704`), so it is not rendered at 480 and is
  correctly outside the audited set. `.topbar-div`, `.topbar-title`, `.topbar-sistem`,
  `.nav-sec` are non-interactive.
- `!important` inventory: 8 declarations across the four rules, all `min-width`/`min-height`
  (industri `:741`, `:742`, `:751`, `:752`; officer `app.css:8493`, `:8494`, `:8500`);
  no colour, type, padding, display or layout property forced. No competing `!important`
  min-* exists on these elements.
- Space-budget lines present in both blocks (`IndustriLayout.vue:755`,
  `app.css:8502`), no `!important`; at ≤480 the `max-width: 1023px` rule `app.css:7847`
  is the applicable competitor (0,1,0) against the new (0,2,0) selector, so the new rule
  wins — the `min-width: 1024px` 16px rule does not apply. CR r4 §2 M2 reached the same
  cascade result; QA re-read the four rules.
- **M3 (accepted for AC6):** the new `min-height: 44px !important` on `.sidebar-togol`
  overrides the existing 48px floor on the industri footer toggle (`IndustriLayout.vue:744`),
  so that one row renders 44 instead of 48 at ≤480 (‑4px, industri only). AC6 requires
  ≥44, so it passes; the 4px difference is a Design-intent question for the rendered pass
  (C5), not a code defect. CR r4 §6 M3 records the same.

## 7. Changeset / provenance — hashes **PASS**, [D2] **CLOSED**

- **Hashes:** all 7 `sha256` prefixes and line counts match `03-dev/changeset.md`:
  `d2bdf0cf`/583, `567a07dc`/8505, `43a65e8e`/757, `e7ca0ae1`/266, `77f8d6b0`/253,
  `62ad6ee2`/79, `fdfb24a5`/270. Rev 1 nit **N-a is closed** (`app.css` now declared 8505
  and measures 8505).
- **Patches (the D2 test):** `git diff origin/irfan_dev` → sha256
  `3c2c109621cd57bf…`, 27735 B. Both `mylrmp-tc001-003.patch` and
  `mylrmp-tc001-003-vue.patch` have the **same sha256 and size** (byte-identical, `diff -q`
  exit 0), md5 `a4d426a6c97d2656416e98449995f2d3` — matches `changeset.md` and CR r4 §5.
  `git apply --check --reverse` → **exit 0** for both; forward on the tree → exit 1 for both
  (expected: the tree is the post-image). The stale pre-fix `-vue` revision Rev 1 flagged is
  gone; `*.stat.txt` now carry the live counts (46/49/59/6/19/33/12, 188/36).
- **Static check:** QA re-ran `node 03-dev/checks/static-check.mjs` on the tree →
  `ALL CHECKS PASSED`, exit 0; `--rev 4fd2bec8` → 25 failures, exit 1 (negative control
  fails exactly on `.hdr-cari`, `.status-talian`, the sidebar set and `rvp-sidebar`).
- **Residue (N-b, documentation only):** the "Provenance artefacts (D2 resolved)" note at
  the top of `03-dev/README.md` (`:12–18`) still cites the superseded round's md5
  `a8a0c6a2…` and "164 insertions, 35 deletions"; the accurate record is the TC-005 section
  at `:224–256`. The two legacy files `checks/static-check-tc001-003.mjs` /
  `checks/static-checks-tc001-003.txt` are also unlabelled. Neither touches the delivered
  bytes; they must not be quoted in the PR body. Evidence: `evidence/rev2-d2-patches.txt`.

## 8. Conditions — gates this node cannot run (not failures, not waived)

| # | Gate | Why it cannot run here | Consequence if it fails |
|---|---|---|---|
| C1 | `php -l config/mylrmp-modules.php`, `php artisan view:cache`, `php artisan test` | no PHP binary, no `vendor/` | TC-001 AC7, TC-002 AC6, TC-003 AC7 cannot be signed green; the Blade-byte argument stays an argument |
| C2 | `npm ci`, `npm run build` (or `npx vue-tsc --noEmit`) | no `node_modules/` | SFC/template/type regressions would surface only in CI |
| C5 | Rendered audit in a browser: 480/390 tap targets both portals, `scrollWidth <= innerWidth`, per-route active state/KPI values, TC-002 POST state machine | QA mandate is static-only; no server is started on this node | AC6's own DOM-audit clause and the 7 ACs graded CONDITION stay unproven |

**What QA would run on a CI/browser host** (full command list in
`evidence/rev2-runtime-gates.txt`):

1. **C1, PHP host:** `composer install --no-interaction --prefer-dist`;
   `php -l config/mylrmp-modules.php`; `php artisan view:cache` (compiles the 5 restored
   Blade views); `php artisan test` (full suite, at minimum the industrial/pegawai features).
   Expect 0 syntax errors, Blade compile OK, suite green.
2. **C2, Node host:** `npm ci`; `npm run build` (Vite compiles all 7 changed files);
   `npx vue-tsc --noEmit` if wired. Expect exit 0 for all three.
3. **C5, browser host:** serve the app, log in as company and officer, open `/industri`,
   `/industri/pilih-syarikat`, `/pegawai` at 1440/960/768/480/390; at **480 and 390** run the
   amendment §6 snippet verbatim (all 16 selectors) and assert **0 elements under 44×44**
   and `document.documentElement.scrollWidth <= window.innerWidth` on both portals.
   On the same runs: active nav per route (TC-001 AC2, TC-003 AC3), KPI values equal props
   (AC3), no panel/content lost (AC4), drawer open/close (AC5), company-row click → all row
   buttons disabled, spinner only on the clicked row, POST `/industri/pilih-syarikat`,
   redirect + flash (TC-002 AC3/AC5). Capture a PNG per AC/width plus the console text under
   `05-qa/evidence/`. Measure `.sidebar-kaki .sidebar-togol` at 480 to confirm the M3 44px
   result and ask Design whether the 48px footer row was intended.

## 9. Open items / hand-offs

1. **[Git] G1 — commit the 3-file round as delivered** on `TC-001-003/gui-revamp` on top of
   `4fd2bec8`; no amend, no rebase, no force-push; PR #796 stays draft, human merges. The
   acceptance fingerprint is the 7 hashes in §7. This is a ship gate, not a QA condition.
2. **N-b — `03-dev/README.md` top provenance note** still cites the pre-widening md5/stat.
   Correct it (or date it as superseded) before [Git] quotes the README in the PR body; the
   TC-005 section and `changeset.md` are accurate.
3. **M3 — 44 vs 48px on the industri sidebar footer toggle**: confirm intent in the C5
   rendered pass; if 48 was intended, the one-line remedy is
   `.industri-shell .sidebar-kaki .sidebar-togol { min-height: 48px !important; }` at
   `IndustriLayout.vue:744`. Does not fail AC6 either way.
4. **Observation, no action** — Design Q7 rule 3 words the link-tile control as "Buka"; the
   M2 fix labels it with the child's destination instead. CR approved this; recorded so it is
   not re-litigated.
5. **No blockers; nothing escalated.** D1 and D2 are closed; CR r4 approved the round.

## 10. Evidence index (`projects/mylrmp/05-qa/evidence/`)

| File | Content |
|---|---|
| `scope.txt` | Rev 1 name-status/stat vs `origin/irfan_dev`, `status -uall`, backend-path grep, Blade blob equality, orphan view absence |
| `nav-audit.txt` | 473/473 normalised line multisets, keys/labels/external/can counts, gate + tuple diffs, resulting order, PHP delimiter balance |
| `ac-source-audit.txt` | Rev 1 KPI/AC source audit, topbar enumeration vs rendered controls, TC-002 signals, TC-003 `rvp-*` usage, muted `.35`, banner bounds |
| `changeset-integrity.txt` | Rev 1 sha256 vs `changeset.md`, line counts, patch comparison, stale static-check record |
| `patch-provenance.txt` | Rev 1 `git apply --check --reverse` exit codes per patch |
| `runtime-gates.txt` | Rev 1 toolchain probe and static substitutes |
| `rev2-ac6-audit.txt` | **Rev 2**: independent `:is()` parse of the four amended blocks (missing/extra/dup), `!important` inventory, element resolution + ancestry, hidden `.topbar-back`, cascade table, M3 |
| `rev2-d2-patches.txt` | **Rev 2**: live-diff/patch sha256 + md5, reverse/forward apply exits, stat and hash tables vs changeset, tree shape, static-check green + negative control, N-b residue |
| `rev2-runtime-gates.txt` | **Rev 2**: C1/C2/C5 probes and the exact command list a CI/browser host should run |

## 11. Sign-off

```
[QA] CONDITIONAL PASS — TC-001..TC-004 / PR #796 (Rev 2, Q3 amendment re-audit)
     24 ACs: 17 PASS (static) · 7 CONDITION (C1 PHP, C2 build, C5 rendered) · 0 OPEN
     D1 CLOSED: TC-001 AC6 and TC-003 AC6 PASS (static) — 11/11 and 12/12 topbar,
                5/5 sidebar in both portals, both min-* 44px !important, .rvp-sidebar on nav.
     D2 CLOSED: both patches == git diff origin/irfan_dev (sha256 3c2c1096…), reverse-apply exit 0.
     Sign-off is conditional on the three environment gates only; no code defect is open.
     PR #796 stays draft until C1/C2/C5 are green and [Git] commits the 3-file round.
     Signed: [QA] · 2026-12-08 · node workforce-win11 · static verification only, no server run.
```
