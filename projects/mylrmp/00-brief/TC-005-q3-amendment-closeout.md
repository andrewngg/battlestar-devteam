# TC-005 — PR #7 close-out: Q3 amendment §3.1/§3.2 in full + B1/N1/N3

- Issued: 2026-12-08 14:05 (+08) by [Leader] · ruling `00-brief/ruling-pr7-r3-m1-amendment-scope.md` (binding, Decision D3)
- Owner: [Dev] · reviewer [CR] (r4) → [QA] gate C5 · ship by [Git]
- Due: **2026-12-09 14:00 (+08)**; CR re-review within 2 h of the fix push
- Tree: `C:/Users/Admin/work/mylrmp2`, branch `TC-001-003/gui-revamp`, on top of `4fd2bec8`
  (+ the 2 uncommitted files already there). **Not** the Downloads copy.
- Supersedes the remaining items of the r3 review round. TC-004 AC1-AC8 stay in force as
  regression constraints; they are not re-issued.

## Why this card exists

The r3 review found that the binding design amendment's sidebar clause and 390 px space-budget
line were never implemented — because TC-004 confined the diff to the two topbar rules. That
confinement was the card's error, not Dev's. The amendment is binding and AC6 is **not**
narrowed, so the round is widened. Superseded alternative: amending AC6 to a topbar-only list —
**refused** (spec change, reopens QA [D1]).

## Scope — exactly these edits

1. **`IndustriLayout.vue`** (inside the existing `@media (max-width: 480px)` at `:734`):
   - replace `:738` with the amendment §3.1 sidebar block — `:is(.brand-anchor, .nav-a,
     .nav-parent, .nav-child, .sidebar-togol)`, `min-width: 44px !important`,
     `min-height: 44px !important`;
   - keep the `sidebar-top` / `sidebar-kaki .sidebar-togol` `min-height: 48px` line (`:739`);
   - replace the topbar `:is()` list with the full §3.1 enumeration — 11 controls, both
     `.topbar-cari` and `.hdr-cari`, and **`.status-talian`** (N1 symmetry with the officer list);
   - add `.industri-shell .topbar-cari { margin-right: 0; }` (§5 budget), no `!important`;
   - KPI lines `:735-736` unchanged.
2. **`OfficerLayout.vue:151`** — add `rvp-sidebar` to the existing `<nav class="sidebar">`
   (one additive class; `id`, `aria-label`, `:inert`, handlers untouched; keep `rvp-nav` on
   `.sidebar-body`).
3. **`app.css`, inside the `.rvp-*` banner** (≤480 block):
   - add the `.rvp-sidebar :is(.brand-anchor, .nav-a, .nav-parent, .nav-child, .sidebar-togol)`
     block with `min-width`/`min-height: 44px !important`;
   - **B1:** add `.hdr-cari` to the `.rvp-topbar :is()` list (`:8493`) — the officer search is
     the blocking finding;
   - add `.rvp-topbar .topbar-cari { margin-right: 0; }`;
   - **do not edit** the existing `.rvp-nav :is(...) { min-height: 44px; }` line (`:8488`) —
     `.rvp-sidebar` is on the `<nav>`, `.rvp-nav` on `.sidebar-body`; additive-only per
     amendment §6.2.
4. **N3 — `03-dev/checks/static-check.mjs`:** assert the full amendment enumeration in both
   blocks (all §3.1 + §3.2 selectors, both `min-*` with `!important`, `rvp-sidebar` on the
   officer `<nav>`, both `margin-right: 0` lines). Record the **negative control**: the same
   assertions run against `4fd2bec8` must fail on `.hdr-cari`, `.status-talian`, the sidebar set
   and `rvp-sidebar`. A check that cannot fail is not evidence.
5. **N2 (documentation only)** — `03-dev/changeset.md` §3.3: specificity corrected to baseline
   **(0,5,0)**, industri **(0,4,0)**, `.rvp-topbar` **(0,3,0)**. Fold into the regeneration.
6. **Artefacts** — regenerate `changeset.md` (7 files, new hashes, tree/patch relationship kept),
   the patch pair + `*.stat.txt`, and `PR-07-dev.md` (new head SHA, widened-round note, D1 status).
   `03-dev/checks/patch-apply.txt` stays a labelled two-state record (ruling R3 of D2).

## Out of scope

- Any change under `resources/views/**`; any Blade file.
- `app/`, `routes/`, `database/`, auth, middleware, `resources/js/sidebarPortal.ts`.
- Breakpoint changes (960 drawer / 480 rule), colour/token/type/padding changes.
- Editing the baseline `@media (max-width: 480px)` block (`app.css:7828-7834`).
- Shrinking any hit area below 44 px to buy space — forbidden by amendment §5; escalate instead.
- Amend, rebase, force-push, or merging PR #796.

## Acceptance (CR checks these literally)

- **A1** `git diff --name-status origin/irfan_dev...HEAD` = exactly 7 paths, **0** under
  `resources/views/`, 0 added files; this round touches only `IndustriLayout.vue`,
  `OfficerLayout.vue`, `app.css`.
- **A2** Industri ≤480 block: sidebar `:is()` contains `.brand-anchor`, `.nav-a`, `.nav-parent`,
  `.nav-child`, `.sidebar-togol` with `min-width: 44px !important` **and**
  `min-height: 44px !important`; topbar `:is()` contains all §2 rows 1-11 incl. `.hdr-cari`,
  `.topbar-cari`, `.status-talian`; `.industri-shell .topbar-cari { margin-right: 0; }` present.
- **A3** `OfficerLayout.vue:151` `<nav>` carries `rvp-sidebar` (additive class, everything else
  unchanged); `.rvp-sidebar` block covers the 5 sidebar selectors with both `min-* !important`;
  `.rvp-topbar` list contains `.hdr-cari`; `.rvp-topbar .topbar-cari { margin-right: 0; }`
  present; `.rvp-nav` line byte-identical to `4fd2bec8`.
- **A4** `!important` appears on `min-width`/`min-height` only across the whole diff; baseline
  480 block byte-identical to `origin/irfan_dev`; all `.rvp-sidebar` rules inside the `.rvp-*`
  banner and `.rvp-`-prefixed.
- **A5** `node projects/mylrmp/03-dev/checks/static-check.mjs` passes on the new tree **and**
  the recorded negative control fails on `4fd2bec8`; both transcripts in `checks/`.
- **A6** `changeset.md` hash/line-count table matches the tree; §3.3 specificity corrected;
  patches byte-identical to `git diff origin/irfan_dev`; reverse-apply exit 0.
- **A7** Every touched file ends with a newline; no `app/`, `routes/`, `database/`,
  `resources/views/` path in the diff; `sidebarPortal.ts` unchanged.
- **A8** Hand-off names the fix commit SHA and states plainly which gates are still QA's
  (`php -l`, `php artisan test`, `npm run build` are not runnable on `workforce-win11`).

## Evidence to hand off (to CR, then QA)

`git diff --name-status` + `--stat`, the greps behind A2/A3/A4, `checks/static-checks.txt` with
the negative-control transcript, patch hashes and reverse-apply output, the fix commit SHA, and
the rendered gate C5 plan for QA: amendment §6 JS at **390 px and 480 px on both portals**,
`scrollWidth <= innerWidth` at both widths, sidebar selectors included in the audit.

## Hand-off

`[Dev] fix pushed <sha> on TC-001-003/gui-revamp - Q3 amendment 3.1/3.2 in full, B1/N1/N3 closed, PR #796 updated.`

Then [CR] r4 (within 2 h), then [QA] gate C5. PR #796 stays draft until CR approves and QA signs
off. Findings in re-review are new blockers, not a re-negotiation of this card.
