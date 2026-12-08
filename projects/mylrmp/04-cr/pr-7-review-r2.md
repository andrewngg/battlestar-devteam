# PR #7 — Re-review R2: TC-004 fix round (B1/B2/B3, M1/M2/M3/M5, N1/N2)

- Reviewer: [CR] · 2026-12-08 · node workforce-win11
- PR: https://github.com/developer-unijaya/mylrmp2/pull/796 (draft, base `irfan_dev`)
- Ruling: `00-brief/ruling-pr7-scope-b1-b3.md` (binding) · task card: `00-brief/TC-004-pr7-fix-round.md`
- Delivery tree: `C:/Users/Admin/work/mylrmp2`, branch `TC-001-003/gui-revamp`,
  HEAD `d553b56` + the TC-004 fix round **staged, not committed** (11 index entries, 0 unstaged,
  0 untracked). Base `origin/irfan_dev` = `64c153fa`.
- Previous review: `04-cr/pr-7-review.md` (REQUEST CHANGES).

## VERDICT: **APPROVE** (fix-round content), conditional on two ship gates (§7)

Every blocker and every major from R1 is closed in the working tree, verified against the diff and
the files themselves rather than against Dev's artefacts. B1 is literal: 7 paths, 0 under
`resources/views/`, and the 5 Blade restores are byte-identical to `origin/irfan_dev` (blob-hash
equality, §1). B2/M5 removed both global selectors from the `.rvp-*` banner and M3's enumeration
now names the 7 real controls. M1, M2, N1, N2 are closed as specified.

Two gates remain before anyone merges, and neither is a code defect:

1. **The fix is not committed.** `d553b56` — the commit PR #796 actually points at
   (`headRefOid`, 13 changed files) — still contains the 6 Blade paths. TC-004 AC1's literal
   command (`git diff --name-status origin/irfan_dev...HEAD`) therefore still lists 13 paths
   today; it lists the approved 7 once [Git] commits the staged tree. Approving the staged
   content is the most I can do without touching the commit, which is [Git]'s job (ruling R3,
   team rules "Only [Git] and [DevOps] touch remotes").
2. **QA/CI gates are not green on this node** — no PHP binary, no `vendor/`, no `node_modules/`.
   `php -l`, `php artisan test`, `npm run build` are pending, recorded, not waived (ruling R5).

## 1. B1 — scope: exactly 7 paths, no `resources/views/**` — **PASS**

```
$ git diff origin/irfan_dev --name-status        # worktree (index == worktree)
M  config/mylrmp-modules.php
M  resources/css/app.css
M  resources/js/Layouts/IndustriLayout.vue
M  resources/js/Layouts/OfficerLayout.vue
M  resources/js/Pages/Industri/Dashboard.vue
M  resources/js/Pages/Industri/PilihSyarikat.vue
M  resources/js/Pages/Officer/Dashboard.vue
```

7 entries, **0** under `resources/views/`; `git status --porcelain -uall` shows no untracked
file either, so nothing is hiding outside the index. `git diff --cached origin/irfan_dev --
resources/views/` is empty.

The restores are content-equal to the baseline, not merely "modified back":

| file | index blob | origin/irfan_dev | |
|---|---|---|---|
| `resources/views/layouts/industri.blade.php` | `b11b8318…` | `b11b8318…` | MATCH |
| `resources/views/components/layouts/industri.blade.php` | `cf6133bc…` | `cf6133bc…` | MATCH |
| `resources/views/industri/dashboard.blade.php` | `c54a2bf1…` | `c54a2bf1…` | MATCH |
| `resources/views/officer/dashboard.blade.php` | `42f0b39c…` | `42f0b39c…` | MATCH |
| `resources/views/components/layouts/officer.blade.php` | `9524afa6…` | `9524afa6…` | MATCH |

`resources/views/industri/pilih-syarikat.blade.php` is absent from the index and from disk
(`git cat-file -e :<path>` fails), so the orphan view is deleted, not moved.

Residual, and expected: `git diff origin/irfan_dev...HEAD` still lists 13 paths (the 6 Blade ones
included) because the fix is uncommitted. That is ship gate G1, not a defect in the delivery.

## 2. B2 / M3 — `.rvp-*` banner scoped, topbar rule re-anchored — **PASS**

- Banner bounds: `app.css:8458` (`/* === TC-003 R3 revamp namespace (.rvp-*)`) to `:8494`
  (`/* === end .rvp-* === */`). Every non-comment line inside it starts with `.rvp-`
  (`awk` scan of 8458–8494: only comment and brace-continuation lines are non-prefixed).
- `.module-grid` inside the banner: **absent**. The four surviving occurrences —
  `app.css:1013`, `:1019`, `:1021`, `:5293` — are baseline rules; `git show
  origin/irfan_dev:resources/css/app.css | grep module-grid` returns the same four at the same
  lines, so nothing was added or left behind.
- 44px topbar rule, `app.css:8491`, anchored on the new class and enumerated with the 7 real
  controls:

  ```
  .rvp-topbar :is(.topbar-menu, .topbar-cari, .notif-btn, .hdr-oku, .hdr-peta,
                  .hdr-soalan, .status-talian) { min-width: 44px; min-height: 44px; }
  ```

  Each selector was resolved to its element, not assumed:

  | selector | element | where |
  |---|---|---|
  | `.topbar-menu` | `<button>` | `OfficerLayout.vue:204` |
  | `.topbar-cari` | `<div>` wrapper around `CarianPantas` (non-interactive) | `OfficerLayout.vue:217` |
  | `.notif-btn` | `<button>` (`:class="kelas"` on the bell root) | `OfficerLayout.vue:224` → `Components/LocengNotifikasi.vue:86` |
  | `.hdr-oku` | `<button>` (AlatOku) | `Components/AlatOku.vue:239` |
  | `.hdr-peta` | `<button>` (PetaAliran) | `Components/PetaAliran.vue:287` |
  | `.hdr-soalan` | `<Link>`/`<a>` (SoalanButang) | `Components/SoalanButang.vue:20` |
  | `.status-talian` | `<div role="status">` | `Components/StatusTalian.vue:33` |

- `.prof-btn` is gone from the banner; the remaining `.prof-btn` rules (`app.css:539, 547, 548,
  7805, 7826, 7858`) are baseline avatar styling, outside the banner. Selecting an `aria-hidden`
  span is no longer part of the 44px contract.

## 3. M3 — the class is applied — **PASS**

`resources/js/Layouts/OfficerLayout.vue:203` is `<header class="topbar rvp-topbar">`. It is the
only element carrying `rvp-topbar` (`grep -n rvp-topbar` → one CSS line, one Vue line), so the
rule reaches the officer topbar and nothing else.

## 4. M5 — muted tiles keep opacity `.35` — **PASS**

`.rvp-tile .tile-stat.muted { display: none; }` is deleted; the banner contains no `display: none`
at all. `.tile-stat.muted` now occurs only at `app.css:1344-1345`, and both lines are byte-identical
to `origin/irfan_dev` (`opacity: 0.35` + the `--text-4` value colour). The empty-stats / half-width
defect CR traced in R1 is removed by reverting to the baseline behaviour rather than worked around.

## 5. M1 — rail-mode title + sr-only hint — **PASS**

`resources/js/Layouts/IndustriLayout.vue:243`:

```
:title="rel ? item.label : (tabBaharu(item) ? t('Buka tab baharu') : undefined)"
```

`rel` is the sidebar's icon-rail flag (`IndustriLayout.vue:120`, applied as `is-rel` at `:171`),
so in rail mode the title is the module name again — the R1 defect. The new-tab hint moved to the
`sr-only` span at `:247` (`<span v-if="tabBaharu(item)" class="sr-only"> Buka tab baharu</span>`),
inside the label span, so the accessible name of an external item carries "Buka tab baharu" in
both modes. The leaf branch (`:228`) keeps its baseline sr-only wording and only gained a `title`.

## 6. M2 — one jump control per e-Lesen tile — **PASS**

`resources/js/Pages/Officer/Dashboard.vue:241-249` is a strict three-way `v-if / v-else-if` chain:

| `elesen.anak.length` | rendered | controls |
|---|---|---|
| `> 1` | `.papan-elesen-pautan` with one `.btn-sekunder` per child | one per destination, **no** `Buka` footer |
| `=== 1` | `.rvp-tile-link-kaki` with a single `.rvp-buka` link labelled with the child's label | exactly one, in the `rvp-buka` style, no `.btn-sekunder` |
| `0` | nothing | none |

The old `Buka` footer that duplicated `anak[0]` (`rvp-buka` → `t('Buka')` + `elesen.anak[0]`) is
gone, so design Q7 rule 3 sees one jump per tile and every destination stays reachable.

Correctness check Dev did not provide: the new code reads `elesen.anak.length` unconditionally,
where the old code only touched `elesen.anak[0]` and a `v-for`. `anak` is always an array —
`HandleInertiaRequests.php:281-289` builds the `elesen` group only when `$elesenLuar->isNotEmpty()`
and ships `anak` as `->values()->all()` — and `elesen` itself is `null` otherwise, guarded by the
tile's `v-if="elesen"` (`:232`). No null dereference, and the 1-child branch is the live path.

## 7. N1 / N2 — picker row alignment and reduced motion — **PASS**

`resources/js/Pages/Industri/PilihSyarikat.vue:69-70`: `.pl-senarai li { border-left: 3px solid
transparent; }` with the accent only on `.pl-baris-emas` (`:70`), so the current row no longer sits
3px right of its neighbours; the 480px stack rule at `:74` does not reset the border.
`:78`: `@media (prefers-reduced-motion: reduce) { .pl-spinner { animation: none; } }` — the 1600ms
compromise is gone; the busy wording and `aria-busy` still carry the state.

## 8. Earlier PASS items re-verified on the current tree

| Item | Check | Result |
|---|---|---|
| Nav reorder loss-free | Normalised, comment-stripped line multisets of `config/mylrmp-modules.php`, baseline vs current | **473 vs 473 lines, 0 lines only-in-base, 0 only-in-current** → pure reorder. 10 `key`s and 55 `label`s on both sides, 0 lost, 0 added, no new duplicate. `e-Premis…e-Exam, e-Lesen LRMP, i-Services, e-Import, BAJA` and the account leaf order still match design Q2. |
| No backend files | 7-path list | no `app/**`, `routes/**`, `database/**`, no `HandleInertiaRequests` edit → `officerNav` shape unchanged. |
| Tokens | added lines matching `#hex` / `--token:` | none new: only `#fff` (already used) and `var(--el-biru|--el-biru-gelap|--el-pautan|--el-garis|--el-bayang)`, all defined at `app.css:7670-7671` in the baseline. No new colour. |
| `sidebarPortal.ts` | file list | untouched → 960px drawer contract intact. |
| AC8 static checks | `node 03-dev/checks/static-check.mjs` (re-run by me) | **ALL CHECKS PASSED** |
| Trailing newline | `tail -c 1` on all 7 files | all 7 end with `\n`. |
| AC7 apply evidence | Rebuilt a throwaway worktree at `origin/irfan_dev` (`64c153fa`) and ran the patch against both states | baseline `git apply --check` → **exit 0**; post-image forward → **exit 1** (all 7 files, as documented); post-image `--check --reverse` → **exit 0**. Patch contains exactly the 7 files. `changeset.md` states the tree/patch relationship in one paragraph. |
| Hash parity | `sha256sum` on all 7 files | all 7 prefixes match `changeset.md` and `static-checks.txt`. |
| PR facts | `gh pr view 796` | OPEN, draft, base `irfan_dev`, head `TC-001-003/gui-revamp` @ `d553b56`, 13 changed files, 1 commit — confirms nothing has been pushed since the fix. |

## 9. Nits — non-blocking, no round trip required for them

- **N-a (cosmetic, artefacts).** `changeset.md` lists `app.css` as 8494 lines while
  `static-checks.txt` reports 8495 and the other six entries use the `wc -l + 1` convention.
  Hashes and the file list are correct; only the count column for `app.css` is off by one.
  [Git] can carry it as-is; [Dev] may correct it in the next touch of the file.
- **N-b (QA scope).** The 44px rule anchors `.topbar-cari`, which is the wrapper `<div>`, not the
  search input inside `CarianPantas`. This is exactly the enumeration ruling R2 mandated, so it is
  not a defect — but the AC6 audit at 480px should measure the input's hit area, not the wrapper's
  box.
- **N-c (QA scope).** `.hdr-soalan` renders only when `belum` is not null (`SoalanButang.vue:17`)
  and `.status-talian` only when offline or failing (`StatusTalian.vue:33`), so those two rules are
  inert in the default logged-in online state. QA should exercise 480px with a pending-question
  account and with the connection down, otherwise AC6 is asserted on 5 of 7 controls.
- **N-d (observation, no action).** On a non-rail external item the phrase "Buka tab baharu" now
  appears twice in the accessibility layer — once as `title` (description) and once in the
  `sr-only` span (name). That is what ruling R4 asked for; recorded so a later reviewer does not
  log it as a new defect.

## 10. Ship gates

- **G1 — [Git] commits the staged tree unmodified** and pushes to `TC-001-003/gui-revamp`
  (no amend/rebase/force, ruling R3). After the commit,
  `git diff --name-status origin/irfan_dev...HEAD` must print the 7 paths of §1 and nothing under
  `resources/views/`, and the 7 SHA-256 prefixes must still match `changeset.md`
  (`d2bdf0cf`, `1b464866`, `24b36f10`, `0c7af54d`, `77f8d6b0`, `62ad6ee2`, `fdfb24a5`). Any drift
  in the commit is a new review, not an approval under this one.
- **G2 — QA gates** `php -l config/mylrmp-modules.php`, `php artisan test`, `npm run build` (or
  `vue-tsc`), plus the DOM audits in §9 N-b/N-c. Pending on this node; not waived.
- PR #796 **stays draft** until G1 is in and QA signs off. CR does not merge.

## Hand-off to [QA]

- **Blocking issues:** none in the fix-round content. G1 (commit) is [Git]'s; AC1's literal command
  passes on `HEAD` only after that commit.
- **Approved on diff inspection:** B1 (7 paths, 0 views, restores hash-equal), B2/M3 (no
  `.module-grid`, rule on `.rvp-topbar`, 7 controls, no `.prof-btn`), M1, M2, M3, M5, N1, N2.
- **For QA:** `php -l` / `php artisan test` / `npm run build`; 480px audits for TC-001 AC6,
  TC-002 AC5, TC-003 AC6 (with a pending-question account and offline); KPI value equality against
  controller props; the e-Lesen 1-child tile is the live case, 0- and 2-child are config-dependent.

[CR] PR #7 approved: B1-B3, M1/M2/M3/M5, N1/N2 verified closed on the staged tree — 7 paths, 0 Blade, restores hash-equal to baseline.
[CR] Two gates before merge, neither a code defect: [Git] must commit the staged tree unchanged (AC1 passes on HEAD only then), and QA must run php/npm gates — PR #796 stays draft.
[CR] Report: `projects/mylrmp/04-cr/pr-7-review-r2.md`. Residual nits N-a..N-d are cosmetic/QA-scope only.
