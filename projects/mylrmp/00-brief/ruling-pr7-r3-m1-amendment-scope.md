# RULING — PR #7 / CR r3 · M1: the Q3 amendment is binding, the round is widened

- Ruled by: [Leader] · 2026-12-08 14:05 (+08) · node `workforce-win11`
- Status: **final and binding** on Dev, CR, QA and Git for TC-001..TC-003. Recorded as
  Decision **D3** in `00-brief/mylrmp-gui-revamp.md`. Consequence: task card
  `00-brief/TC-005-q3-amendment-closeout.md`.
- Inputs: `04-cr/pr-7-review-r3.md` §5 M1/M2 + §6 N1/N2/N3, `02-design/TC-001-003-amendment-q3.md`
  (binding amendment), `00-brief/TC-004-pr7-fix-round.md` (the card at issue),
  `01-spec/TC-001-acceptance.md` AC6, delivery tree `C:/Users/Admin/work/mylrmp2` @ `4fd2bec8`.

## VERDICT

**R3-M1 upheld in favour of the amendment. The round is widened to amendment §3.1 and §3.2 in
full, plus CR B1, N1 and N3, in one more Dev round (TC-005).**

- **No [Spec] change. No narrowing of AC6.** The alternative CR offered — amending AC6 to the
  audited topbar set — is **refused**.
- The sidebar clause, the `.rvp-sidebar` class, the 390 px space-budget line, B1, N1 and N3 are
  all **in scope of this round**. Nothing is deferred to a later one.
- TC-004's card was wrong, not Dev's diff: Dev implemented exactly the two rules the card named.
  The gap is mine to close, and it is closed by widening scope, not by rewriting the acceptance.

## 0. What I re-verified before ruling (from the tree, not from the reports)

| Check | Command | Result |
|---|---|---|
| Fix-round shape | `git status --porcelain -uall`, `git diff --stat` | 2 modified files only, 7 insertions / 5 deletions, HEAD `4fd2bec8` |
| Officier sidebar class set | `sed -n '151p' resources/js/Layouts/OfficerLayout.vue` | `<nav ... class="sidebar">` — **no `rvp-sidebar`** |
| Sidebar floor as delivered | `sed -n '8486,8493p' resources/css/app.css` | `.rvp-nav :is(.nav-a, .nav-parent, .nav-child) { min-height: 44px; }` — min-height only, no `min-width`, no `!important`, no `.brand-anchor`, no `.sidebar-togol` |
| Industri sidebar floor | `sed -n '738,739p' resources/js/Layouts/IndustriLayout.vue` | same shape as above, plus a `48px` sidebar-top/togol line |
| Officer search coverage | `sed -n '8493p' resources/css/app.css` | `.rvp-topbar` list has `.topbar-cari` (wrapper), **not `.hdr-cari`** |
| Space budget | `grep -n "margin-right: 0" resources/css/app.css` | 0 hits — amendment §5 line absent from both blocks |
| AC6 wording | `sed -n '30,31p' 01-spec/TC-001-acceptance.md` | *"at 480px every interactive element in the **sidebar** and topbar has a tap area ≥ 44×44 CSS px"* |
| Amendment scope | `02-design/TC-001-003-amendment-q3.md` §2 row 12, §3.1, §3.2, §5 | sidebar set (5 selectors), `rvp-sidebar` class, `margin-right: 0` — all part of one no-exception rule |

## 1. R1 — Root cause: the card narrowed a binding amendment

`TC-004` item 2 read: *"move the topbar 44px rule under `.rvp-topbar` and correct the
enumeration"* and listed seven topbar controls; its AC2 then checked only those seven. The
amendment it was executing says the opposite of a topbar-only scope:

- §2 row 12 makes the sidebar part of the **same** no-exception enumeration (5 selectors).
- §3.1/§3.2 require **both** the sidebar block and the `.rvp-sidebar` class; §6.3 requires
  `!important` on `min-*` only, in both blocks.
- §5 requires `.topbar-cari { margin-right: 0 }` at ≤480 in both portals.
- §1 states plainly: *"No exception list … nothing is removed from AC6's scope."*

So "correct the enumeration" meant *the full amendment set*, and my card's wording read it as
*the topbar set*. Dev implemented the card literally and correctly — CR §1 confirms the diff is
exactly what it claims. **This is a Leader card defect. No finding is recorded against Dev.**

## 2. R2 — AC6 is not amended, and the audited-set alternative is refused

Amending AC6 to the audited topbar set is a **spec change**, and I will not make one at the end
of a fix round to fit a diff:

1. **The acceptance already covers the sidebar.** `TC-001-acceptance.md:30-31` says *"every
   interactive element in the sidebar and topbar"*, and the amendment §1 explicitly honours that
   wording rather than narrowing it. A topbar-only AC6 would contradict the spec text.
2. **QA [D1] cannot close without it.** The amendment's own closure condition (§6) is a rendered
   audit that includes `.brand-anchor`, `.nav-a`, `.nav-parent`, `.nav-child`, `.sidebar-togol`.
   A narrowed AC6 would leave D1 formally closed and factually open — the failure mode I refuse
   to sign.
3. **The remaining work is cheap and reversible.** ≈10 CSS lines + 2 one-line `margin-right`
   rules + 1 additive class on an existing element in a file already in the change set. The
   diff stays at 7 files; no new file, no new component, no template restructuring.
4. **Least-reversible-first.** Widening forward is one commit on top of `4fd2bec8`. Rewriting an
   acceptance criterion to match a delivery is irreversible in practice: every later review
   inherits the weaker bar.
5. **The no-exception rule exists for a reason.** §1's point is that the next control added to
   the sidebar inherits the floor. A curated topbar whitelist is exactly the enumeration drift
   that produced the 6-control, then 7-control, lists the amendment withdrew.

## 3. R3 — The widened round, item by item

Owner [Dev]; all edits on `C:/Users/Admin/work/mylrmp2`, branch `TC-001-003/gui-revamp`, on top
of `4fd2bec8`. No amend, no force-push, no rebase.

### 3.1 Industri portal — `resources/js/Layouts/IndustriLayout.vue` (≤480 block, `:734-742`)

1. Replace the sidebar line at `:738` with the amendment §3.1 sidebar block: `:is(.brand-anchor,
   .nav-a, .nav-parent, .nav-child, .sidebar-togol)`, `min-width: 44px !important` **and**
   `min-height: 44px !important`. Keep the `sidebar-top` / `sidebar-kaki .sidebar-togol`
   `min-height: 48px` line at `:739` — 48 px is stricter than the floor and is not in scope.
2. Replace the topbar `:is()` list at `:739` with the full §3.1 enumeration — 11 controls
   including **`.hdr-cari`** (already present), **`.topbar-cari`** and **`.status-talian`**
   (N1 symmetry: the officer block already lists `.status-talian` and the industri block does
   not; both portals must mirror §2 rows 1-11).
3. Add `.industri-shell .topbar-cari { margin-right: 0; }` inside the same ≤480 block (§5
   space budget). No `!important` on it.
4. KPI lines `:735-736` unchanged.

### 3.2 Officer portal — `OfficerLayout.vue` + `app.css`

5. `OfficerLayout.vue:151`: add `rvp-sidebar` to the existing `<nav class="sidebar">` — one
   additive class. Keep `id`, `aria-label`, `:inert`, and every handler untouched; keep
   `rvp-nav` on `.sidebar-body`.
6. `app.css`, inside the `.rvp-*` banner: add the `.rvp-sidebar :is(...)` block for the five
   sidebar selectors, `min-width`/`min-height: 44px !important`.
7. **B1 (blocking):** add `.hdr-cari` to the `.rvp-topbar :is()` list at `:8493`, next to
   `.topbar-cari`. The wrapper does not stretch a child with an explicit `width: 36px`; without
   this the officer search stays 36×40 and TC-003 AC6 is open.
8. Add `.rvp-topbar .topbar-cari { margin-right: 0; }` in the same block (§5).
9. **Additive-only:** the existing `.rvp-nav :is(.nav-a, .nav-parent, .nav-child) { min-height:
   44px; }` line at `:8488` stays byte-identical — `.rvp-sidebar` is on the `<nav>`,
   `.rvp-nav` is on `.sidebar-body`, so the two do not overlap. Amendment §6.2 is checked
   literally: no existing `.portal-shell` or `.rvp-*` rule is edited.

### 3.3 N3 — `03-dev/checks/static-check.mjs`

10. Assert the **full** amendment enumeration, not only the newly added selectors: every
    selector in §3.1 and §3.2 present in its block, both `min-*` with `!important`,
    `rvp-sidebar` present on the officer `<nav>`, and both `margin-right: 0` lines present.
    The assertions must be capable of failing on today's tree — record the negative control
    (the same check run against `4fd2bec8`) showing it fails on `.hdr-cari`, `.status-talian`,
    the sidebar set and `rvp-sidebar`. A green check that cannot fail is not evidence.

### 3.4 N2 — documentation only, no code

11. `03-dev/changeset.md` §3.3: correct the specificity numbers to baseline **(0,5,0)**,
    industri **(0,4,0)**, `.rvp-topbar` **(0,3,0)**. The conclusion (`!important` required) is
    unchanged; the numbers are quoted by other roles and must not stay wrong. Fold it into the
    artefact regeneration Dev already owes.

### 3.5 Regression constraints (TC-004 AC1-AC8 stay in force)

- Still **7 live-path files**, 0 under `resources/views/`, 0 new files, `sidebarPortal.ts`
  untouched. Widening adds no file: `OfficerLayout.vue` is already in the change set.
- `!important` on `min-width`/`min-height` only, anywhere in the diff.
- Baseline `@media (max-width: 480px)` block in `app.css:7828-7834` byte-identical to
  `origin/irfan_dev`; breakpoints stay 960 / 480 px; no colour, token, type or padding change.
- `.rvp-sidebar` rules live inside the `.rvp-*` banner and are `.rvp-`-prefixed (TC-004 AC2).
- `main` untouched, PR #796 stays **draft**, no merge by any role.

## 4. R4 — 390 px overflow: targets do not shrink

If the rendered 390 px audit still shows `scrollWidth > innerWidth` after §5's `margin-right: 0`
lands, the resolution is **not** a smaller hit area. Amendment §5 already fixes the order:
wrap or demote a secondary control in the bar, or hide the crest at ≤400 px, then **escalate to
[Leader] as a layout decision**. I will answer within 2 h, decide once, and record the rationale
here. Shrinking a target back toward 36 px is forbidden by the amendment and will be treated as
an out-of-scope deviation, not a fix.

## 5. Card, gates and ownership

- `TC-005-q3-amendment-closeout.md` — owner [Dev], due **2026-12-09 14:00 (+08)**.
- CR re-reviews the fix commit within 2 h (r4), checking B1, N1, N3, M1 and M2 as closed and the
  regression constraints above literally. QA then runs gate **C5** at **390 px and 480 px on both
  portals** (amendment §6 JS, which already names the sidebar selectors) plus
  `scrollWidth <= innerWidth` at both widths. QA signs TC-001 AC6 and TC-003 AC6 only when both
  halves pass.
- [Git] ships on Dev's behalf: normal commits on `TC-001-003/gui-revamp`, PR #796 updated, still
  draft until CR approves and QA signs off. No amend, no force-push, no self-merge.

## 6. Definition of Done for the widened round

1. Diff still 7 live-path files, 0 under `resources/views/`, 0 new files, `OfficerLayout.vue`
   and `app.css` and `IndustriLayout.vue` only in this round.
2. Industri ≤480 block: sidebar set (incl. `.brand-anchor`, `.sidebar-togol`) with both `min-*`
   pinned; topbar set complete (`.hdr-cari` + `.topbar-cari` + `.status-talian`);
   `.topbar-cari { margin-right: 0 }`.
3. Officer: `rvp-sidebar` on the `<nav>`; `.rvp-sidebar` block with both `min-*` pinned;
   `.hdr-cari` in the `.rvp-topbar` list; `.rvp-topbar .topbar-cari { margin-right: 0 }`;
   existing `.rvp-nav` line untouched.
4. `!important` on `min-*` only; baseline 480 block byte-identical.
5. `static-check.mjs` asserts the full enumeration and its negative control is recorded.
6. `changeset.md` (7 files, new hashes, corrected specificity, tree/patch relationship),
   patch pairs, `*.stat.txt`, `PR-07-dev.md` regenerated and consistent with the tree.
7. CR approval (r4) and QA gate C5 green at 390 and 480 px, both portals, sidebar included.
8. Artefacts committed by [Git], status posted to `battlestar-devteam`, PR body carries the
   evidence.

## 7. Authority

Binding on Dev, CR, QA and Git for this task. Any objection is raised as a new finding in
`04-cr/`, not as a re-negotiation of this ruling. A disagreeing role may escalate once; I decide
within 2 h and the rationale is appended here.
