# Final project report — MyLRMP GUI revamp (slug `mylrmp`)

- Project: MyLRMP — revamp of the dashboard and sidebar for the company, agent and officer portals
- Slug: `mylrmp` · project dir: `projects/mylrmp/`
- Author: [Leader] · node `workforce-win11` · issued 2026-12-08 (+08)
- Delivery repository: `developer-unijaya/mylrmp2` · working tree `C:/Users/Admin/work/mylrmp2`
- Base branch: `irfan_dev` (`64c153fa`) · task branch: `TC-001-003/gui-revamp`
- Status: **delivered and shipped as a draft PR; CR approved; QA signed off conditionally on
  three environment gates; project NOT closed — translation of this report is in progress.**
- This is the English edition of the frozen source report; the source is not edited after
  issuance.

---

## 1. Scope

The engagement covered three portal views. The work changed their layout, visual hierarchy,
navigation (sidebar order, grouping and labels), KPI presentation and mobile behaviour. No
internal content page, backend logic, authentication, data model or i18n copy was in scope.

| # | Portal | Route | Layout file | Page file |
|---|---|---|---|---|
| 1 | Company | `/industri` | `resources/js/Layouts/IndustriLayout.vue` | `resources/js/Pages/Industri/Dashboard.vue` |
| 2 | Agent | `/industri/pilih-syarikat` | `resources/js/Layouts/IndustriLayout.vue` | `resources/js/Pages/Industri/PilihSyarikat.vue` |
| 3 | Officer | `/pegawai` | `resources/js/Layouts/OfficerLayout.vue` | `resources/js/Pages/Officer/Dashboard.vue` |

**In scope:** the three live Inertia/Vue layouts and pages in the table above, the shared revamp
banner in `resources/css/app.css` (`app.css:8458–8505`), and the navigation model in
`config/mylrmp-modules.php`.

**Out of scope:** every file under `resources/views/**` (a read-only content contract), `app/`,
`routes/`, `database/`, auth, middleware, `resources/js/sidebarPortal.ts`, new colour or design
tokens, i18n copy, and any production deploy or merge action.

---

## 2. Delivered change set — 7 files

Diff against `origin/irfan_dev` (`64c153fa`): **7 paths, 188 insertions, 36 deletions,
0 files added, 0 paths under `resources/views/`**.

| # | File | Lines | SHA-256 prefix | Intent |
|---|---|---|---|---|
| 1 | `config/mylrmp-modules.php` | 583 | `d2bdf0cf` | TC-001 `industri_nav` reorder only — 0 items lost, 0 duplicated, 0 URLs changed |
| 2 | `resources/css/app.css` | 8505 | `567a07dc` | TC-003 `.rvp-*` banner, TC-004 B2/M5, Q3 amendment 3.2 and B1 |
| 3 | `resources/js/Layouts/IndustriLayout.vue` | 757 | `43a65e8e` | TC-001 scoped KPI CSS, TC-004 M1, Q3 amendment 3.1 |
| 4 | `resources/js/Layouts/OfficerLayout.vue` | 266 | `e7ca0ae1` | TC-003 `rvp-nav`, TC-004 `rvp-topbar`, Q3 `rvp-sidebar` |
| 5 | `resources/js/Pages/Industri/Dashboard.vue` | 253 | `77f8d6b0` | TC-001 primary KPI, action chip, footer link |
| 6 | `resources/js/Pages/Industri/PilihSyarikat.vue` | 79 | `62ad6ee2` | TC-002 picker, TC-004 N1/N2 |
| 7 | `resources/js/Pages/Officer/Dashboard.vue` | 270 | `fdfb24a5` | TC-003 tiles, TC-004 M2 |

Insertions per file, in table order: 46 / 49 / 59 / 6 / 19 / 33 / 12. `app.css` changes in a single
hunk that only adds lines (`@@ -8454,3 +8454,52 @@`, 49 additions, 0 deletions); the baseline
phone block `app.css:7828-7834` is byte-identical to the base branch. The change is reversible:
delete the `.rvp-*` banner and remove seven `rvp-*` class attributes, and the previous rendering
returns.

### 2.1 What each view received

- **Company `/industri`** — the sidebar is regrouped and reordered to
  `RACUN → e-Premis → e-HTP → e-PCO → e-Iklan → e-Exam → e-Lesen LRMP → i-Services → e-Import → BAJA`,
  with the Akaun group as `Profil → Ejen → Bayaran → Temujanji → Pratonton SRS (external) →
  Aplikasi Mudah Alih (external)`. External leaves carry an `sr-only` new-tab hint instead of an
  overloaded `:title`. The view has four KPI cards, one of them primary (`Dalam Proses`: 3 px accent
  border and a `PERLU TINDAKAN` chip shown only when the count is non-zero), and a footer link to
  `/industri/permohonan`.
- **Agent `/industri/pilih-syarikat`** — one button per company row, with three wordings
  (`Teruskan dengan syarikat ini`, `Bertindak bagi syarikat ini`, `Sedang bertukar…`); a spinner
  on the clicked row only; all row buttons disabled during the POST; rows aligned by a 3 px
  transparent left border on every row; reduced-motion honoured; and an empty state that offers a
  way forward rather than a dead end.
- **Officer `/pegawai`** — `.rvp-*` namespaced tile treatment on the module tiles, uniform padding
  and a 28 px/16 px value hierarchy; one jump control per e-Lesen tile, decided by the number of
  children (1 → that child; 2+ → child buttons only, no `Buka` footer; 0 → no control); muted stat
  tiles restored to the baseline `opacity: 0.35` behaviour.
- **Both portals at ≤480 px** — a 44×44 px floor on 11 industri and 12 officer topbar controls
  and on 5 sidebar controls per portal, plus a space-budget line that removes the right margin of
  the search wrapper.

---

## 3. Decisions and rulings

All rulings are recorded under `projects/mylrmp/00-brief/` and bind the roles on this project.

| ID | Decision | Effect |
|---|---|---|
| **D1** | The revamp targets the named Blade layout and view files; [Spec] must verify the live rendering path before finalising. | Issued with the brief; superseded by D2 once the live path was measured. |
| **D2** | Scope = the live Inertia/Vue path only. B1 of the PR #7 review upheld; 5 Blade files restored to base and 1 orphan Blade file deleted; no widening. | Cut the change set from 13 paths (6 of them Blade) to the 7 live-path files. Rationale: `00-brief/ruling-pr7-scope-b1-b3.md`. |
| **D3** | The Q3 design amendment is binding in full; the fix round was widened from the two topbar rules to amendment §3.1 and §3.2 complete, plus B1, N1 and N3. AC6 was not narrowed. | Superseded the topbar-only reading of TC-004 item 2. Card `00-brief/TC-005-q3-amendment-closeout.md`; rationale `00-brief/ruling-pr7-r3-m1-amendment-scope.md`. |

### 3.1 Blocking findings and their disposition

| ID | Finding | Disposition |
|---|---|---|
| **B1** | Out-of-scope Blade rewrite: 6 `resources/views/**` paths in the change set, including a newly added orphan view. | Upheld. All 5 modified Blade files restored to `origin/irfan_dev` (identical at the Git object level: `b11b8318`, `cf6133bc`, `c54a2bf1`, `42f0b39c`, `9524afa6`) and `resources/views/industri/pilih-syarikat.blade.php` deleted. 0 Blade paths remain. |
| **B2** | TC-003 AC8 namespace breach: `.module-grid` and a topbar rule written as global selectors inside the revamp banner. | Fixed. `.module-grid` deleted, the topbar rule re-anchored on `.rvp-topbar`, `.prof-btn` (an `aria-hidden` avatar span, not a control) dropped. Every selector in the banner is now `.rvp-`-prefixed. |
| **B3** | The patch could not apply to the current tree, yet the apply evidence reported "exit 0" as a clean apply while the tree already held the patched content. | Fixed in the evidence, not in the code. `03-dev/checks/patch-apply.txt` is now a labelled two-state record (forward on a pristine baseline: exit 0; forward on the tree: exit 1; reverse on the tree: exit 0), and `changeset.md` states the tree/patch relationship explicitly. |

### 3.2 Majors and nits

| ID | Finding | Disposition |
|---|---|---|
| **M1** | Rail-mode `:title` on sidebar items replaced the module name with a new-tab hint. | Fixed: `rel ? item.label : …` kept; the hint moved to the `sr-only` span. |
| **M2** | Two jump controls per e-Lesen tile (a `Buka` footer plus child links). | Fixed: exactly one control per tile in all three child-count cases. |
| **M3** | Officer topbar 44 px rule not anchored on `.rvp-topbar`. | Fixed: `<header class="topbar rvp-topbar">`. |
| **M4** | No defect was raised under this number; the review series runs M1, M2, M3, M5. | Nothing to close. Listed here so the numbering gap is not read as a dropped item. |
| **M5** | Revamp banner forced `.rvp-tile .tile-stat.muted { display: none }`, hiding muted stats. | Reverted; the baseline `app.css:1344` `opacity: 0.35` behaviour is restored, and no `display: none` applies to that selector anywhere. |
| **N1** | Row alignment broke on the agent picker's current-row accent; search control asymmetry between portals. | Fixed: 3 px transparent border on all rows; `.topbar-cari`, `.hdr-cari` and `.status-talian` now appear symmetrically in both topbar lists. |
| **N2** | Spinner ignored reduced-motion; a specificity figure in the changeset was wrong. | Fixed: `animation: none` under `prefers-reduced-motion`; specificity recorded as baseline `(0,5,0)`, industri rule `(0,4,0)`, `.rvp-topbar` `(0,3,0)`. |
| **N3** | `static-check.mjs` asserted a hand-picked subset, so it could not catch a missing selector. | Fixed: the check now builds the expected set independently and asserts the full enumeration per portal, with a recorded negative control. |

### 3.3 Q3 amendment — the binding text that closed the last defect

The amendment (`02-design/TC-001-003-amendment-q3.md`) requires, at `max-width: 480px`:

- a sidebar floor over `.brand-anchor`, `.nav-a`, `.nav-parent`, `.nav-child`, `.sidebar-togol`
  with both `min-width` and `min-height` at 44 px `!important`, on both portals;
- a topbar floor over the full enumerations — 11 controls on the industri portal, 12 on the
  officer portal, including `.hdr-cari` (B1), `.topbar-cari` and `.status-talian` (N1);
- `.rvp-sidebar` on the officer outer `<nav>`, keeping `rvp-nav` on `.sidebar-body`;
- a 390 px space budget via `.topbar-cari { margin-right: 0 }` in both portals, without
  `!important` (it wins on specificity);
- `!important` on `min-width`/`min-height` only — 8 declarations across the four rules, with no
  colour, type, padding, display or layout property forced.

Delivered coverage, verified independently by both [CR] and [QA]:

| Block | Selectors | Missing / extra / duplicate | Both `min-*` at 44 px `!important` | Location |
|---|---|---|---|---|
| industri sidebar | 5 | none | yes | `IndustriLayout.vue:738-743` |
| industri topbar | 11 | none | yes | `IndustriLayout.vue:745-753` |
| officer sidebar | 5 | none | yes | `app.css:8490-8495` |
| officer topbar | 12 | none | yes | `app.css:8500` |

---

## 4. Review and QA verdicts

### 4.1 Code review — [CR], round 4, 2026-12-08 14:10

**Verdict: APPROVE.** B1, M1, M2, N1 and N3 are all closed: 0 blocking findings, 1 recorded minor,
2 notes. [CR] re-derived every selector set from the amendment with an independent parser rather
than reading the developer's own check, and the four blocks match exactly (5/11/5/12), with no
missing, extra or duplicate selector. The artefacts are byte-exact against `git diff origin/irfan_dev`
(sha256 `3c2c1096…`, 27735 B, md5 `a4d426a6c97d2656416e98449995f2d3`), both patch files are
identical to each other and to the live diff, and the reverse apply exits 0. The `!important`
discipline holds.
Report: `04-cr/pr-7-review-r4.md`.

### 4.2 Quality assurance — [QA], revision 2, 2026-12-08

**Verdict: CONDITIONAL PASS.** Of 24 acceptance criteria: **17 PASS on static evidence,
7 CONDITION, 0 OPEN.** Both defects that blocked revision 1 are closed: D1 (480 px tap targets)
is now PASS (static) on TC-001 AC6 and TC-003 AC6, and D2 (patch provenance) is closed with
byte-identical patches and a reverse apply that exits 0.

| Task | Criteria | PASS (static) | CONDITION | OPEN |
|---|---|---|---|---|
| TC-001 company `/industri` | 8 | 4 | 4 (AC2, AC3, AC4, AC5) | 0 |
| TC-002 agent `/industri/pilih-syarikat` | 7 | 5 | 2 (AC3, AC5) | 0 |
| TC-003 officer `/pegawai` | 9 | 8 | 1 (AC3) | 0 |
| **Total** | **24** | **17** | **7** | **0** |

The seven CONDITION rows are per-route checks on rendered pages — active nav state, KPI value
equal to prop, no panel content lost, drawer behaviour, the company-row POST/redirect state
machine — which static inspection cannot produce. They are environment gates, not code defects.
Report: `05-qa/TC-001-004-report.md`.

### 4.3 Residual gates (named, not waived)

| # | Gate | Why it is still open | Consequence if it fails |
|---|---|---|---|
| **C1** | `php -l config/mylrmp-modules.php`, `php artisan view:cache`, `php artisan test` | No PHP binary and no `vendor/` on the delivery node | TC-001 AC7, TC-002 AC6, TC-003 AC7 cannot be signed green |
| **C2** | `npm ci` and `npm run build` (optionally `npx vue-tsc --noEmit`) | No `node_modules/` on the delivery node | A template or type regression would surface only in CI |
| **C5** | Rendered audit in a browser at 390 px and 480 px on both portals | QA mandate is static-only; no server is started on this node | AC6's own DOM-audit clause and the 7 CONDITION rows stay unproven |

---

## 5. Ship state

| Item | Value |
|---|---|
| Repository | `developer-unijaya/mylrmp2` (fork) |
| Base branch | `irfan_dev` at `64c153fa` |
| Task branch | `TC-001-003/gui-revamp` at `3a40ec1a` (pushed, remote ref verified) |
| Pull request | [#796](https://github.com/developer-unijaya/mylrmp2/pull/796) — **OPEN, draft**, base `irfan_dev`, 7 changed files, +188 / −36 |
| Commits | `d553b56c` feat(ui): company and officer dashboard revamp (TC-001..TC-003) → `4fd2bec8` fix(ui): TC-004 — Blade paths out of scope, `.rvp-*` namespace fixes, KPI/tile polish → `3a40ec1a` fix(ui): complete Q3 44px tap-target floor — topbar and sidebar, ≤480 px |
| Preflight | `scripts/gh-doctor.ps1 -Project mylrmp` PASSED 13/13 before both pushes |
| Ship method | `scripts/gh-ship.ps1` — push, then PR body updated with scope, CR and QA status |
| History safety | No amend, no rebase, no force-push, no merge. Merging is a human action. |

Commit trail: `07-git/2026-12-08-branch-merge-tag.log`.

---

## 6. Risks and recorded side effects

| # | Item | Status |
|---|---|---|
| R1 | Blade-versus-Inertia ambiguity in the original brief | **Closed** by D2 — live path measured, scope reduced to 7 files. |
| R2 | The agent picker's view was not confirmed in the brief | **Closed** — `resources/js/Pages/Industri/PilihSyarikat.vue`. |
| R3 | The officer layout is large; changes must stay additive | **Held** — one additive class plus a namespaced banner; reverting means deleting them. |
| M3 | The industri sidebar footer toggle renders 44 px instead of 48 px at ≤480 px (−4 px, industri only) | **Accepted** for AC6 (44 ≥ 44). It follows from the binding amendment text, not from a developer error. Design intent is to be confirmed in the rendered C5 pass; the one-line remedy is `.industri-shell .sidebar-kaki .sidebar-togol { min-height: 48px !important }`. |
| — | Sidebar rail rows grow from 40×40 to 44×44 | **Intended** by amendment §2 row 12; fits the 64 px rail with 10 px of centring margin. Recorded so it is not read as a regression. |
| — | Amendment §5 budgets against a 16 px search margin that does not apply at ≤480 px (the applicable rule is `margin: 0 4px 0 auto`), so the realised saving is 4 px, not 16 px | **Recorded** — the industri bar lands at approximately 386 px, which is the figure the amendment's table promises anyway. The rendered `scrollWidth <= innerWidth` measurement remains the authoritative gate. |
| N-b | `03-dev/README.md:12-18` still cites the superseded round's md5 and statistics; the accurate record is its TC-005 section and `changeset.md` | **Documentation residue** with no effect on delivered bytes. Those lines must not be quoted in the PR body. |
| — | No deploy was performed and `06-devops/` holds no record | **Open** — merge, deploy and post-deploy smoke remain with the human owner after C1, C2 and C5 are green. |

---

## 7. What a CI or browser host must still run

1. **C1, PHP host:** `composer install --no-interaction --prefer-dist`;
   `php -l config/mylrmp-modules.php`; `php artisan view:cache`; `php artisan test`
   (at minimum the industrial and pegawai feature suites). Expected: 0 syntax errors, Blade
   compiles, suite green.
2. **C2, Node host:** `npm ci`; `npm run build`; `npx vue-tsc --noEmit` if wired. Expected:
   exit 0 for all three.
3. **C5, browser host:** serve the application, sign in as a company and as an officer, and open
   `/industri`, `/industri/pilih-syarikat` and `/pegawai` at 1440, 960, 768, 480 and 390 px.
   At **480 px and 390 px** run the amendment §6 console snippet verbatim over all 16 selectors
   and assert **0 elements under 44×44 px** and
   `document.documentElement.scrollWidth <= window.innerWidth` on both portals. On the same runs,
   verify: active nav item per route (TC-001 AC2, TC-003 AC3), KPI values equal their props
   (AC3), no panel or content lost (AC4), drawer open and close (AC5), company-row click →
   every row button disabled, spinner only on the clicked row, POST to `/industri/pilih-syarikat`,
   redirect and flash message (TC-002 AC3/AC5). Capture one PNG per criterion and width plus the
   console text under `05-qa/evidence/`. Measure `.sidebar-kaki .sidebar-togol` at 480 px to
   confirm the M3 result and ask Design whether the 48 px footer row was intended.
4. **After green:** the human owner reviews and merges PR #796 into `irfan_dev`, then deploys and
   runs a post-deploy smoke pass on `/industri`, `/industri/pilih-syarikat` and `/pegawai`.

---

## 8. Closure status

The delivery is shipped, reviewed and conditionally signed off, and the three residual gates are
environment gates that this node cannot execute. Translation of this report is commissioned under
task card `00-brief/TC-006-final-report-translations.md`, one brief with three owners:

| Role | Target file |
|---|---|
| [Trans-MS] | `08-trans-ms/final-report.ms.md` |
| [Trans-EN] | `09-trans-en/final-report.en.md` |
| [Trans-ZH] | `10-trans-zh/final-report.zh.md` |

The project is **not closed**. The project-closed status will be posted only after all three
files exist on disk, are complete, and are verified mutually consistent with this source in
structure, tables, headings, figures, dates and links.

---

## 9. Artefact index

| Artefact | Path |
|---|---|
| Engagement brief and decision record | `00-brief/mylrmp-gui-revamp.md` |
| Scope ruling (D2, B1-B3, M1-M5) | `00-brief/ruling-pr7-scope-b1-b3.md` |
| Amendment-scope ruling (D3) | `00-brief/ruling-pr7-r3-m1-amendment-scope.md` |
| Task cards | `00-brief/TC-001-company-dashboard.md`, `TC-002-agent-industry-listing.md`, `TC-003-officer-dashboard.md`, `TC-004-pr7-fix-round.md`, `TC-005-q3-amendment-closeout.md`, `TC-006-final-report-translations.md` |
| Specs and acceptance criteria | `01-spec/TC-00{1,2,3}-{spec,acceptance}.md` |
| Design notes and binding amendment | `02-design/README.md`, `02-design/TC-001-003-amendment-q3.md` |
| Change set and evidence | `03-dev/changeset.md`, `03-dev/PR-07-dev.md`, `03-dev/checks/` |
| Code review rounds | `04-cr/pr-7-review.md`, `-r2.md`, `-r3.md`, `-r4.md` |
| QA report and evidence | `05-qa/TC-001-004-report.md`, `05-qa/evidence/` |
| Ship log | `07-git/2026-12-08-branch-merge-tag.log` |
| Frozen English source of this report | `00-brief/final-report.en.md` |
