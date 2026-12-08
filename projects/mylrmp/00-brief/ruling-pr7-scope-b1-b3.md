# RULING — PR #7 (TC-001..TC-003): D1 scope, B1, B2, B3, majors

- Ruled by: [Leader] · 2026-12-08 · node workforce-win11
- Status: **final** — binding on Dev, CR, QA and Git for this task. Recorded as Decision D2
  in `00-brief/mylrmp-gui-revamp.md`.
- Inputs: `04-cr/pr-7-review.md`, `03-dev/PR-07-dev.md`, `03-dev/changeset.md`,
  `01-spec/TC-00{1,2,3}-{spec,acceptance}.md`, `02-design/README.md`,
  `00-brief/mylrmp-gui-revamp.md`, delivery tree `C:/Users/Admin/work/mylrmp2` @ d553b56.
- Consequence: fix round `TC-004` (`00-brief/TC-004-pr7-fix-round.md`).

## 0. What I re-verified before ruling (not taken from the artefacts)

| Check | Command | Result |
|---|---|---|
| Blade liveness | `grep -rn "view('industri\|view('officer" app routes` and the `"` form | 0 hits |
| Live path for all three routes | `IndustriDashboardController.php:63`, `routes/web.php:297-298` | `Inertia::render('Industri/Dashboard')`, `Inertia::render('Industri/PilihSyarikat')`, officer `Inertia::render('Officer/Dashboard')` |
| Blade paths actually in the change set | `git show --name-status HEAD \| grep blade` | **6** paths: 5 `M` + 1 `A` (not 7 — count corrected, see R1) |
| Baseline availability of the restored files | `git cat-file -e origin/irfan_dev:<path>` | present → restore is mechanical, no content loss |
| B2 lines | `sed -n '8455,8500p' resources/css/app.css` | topbar rule :8491, `.module-grid` :8494, muted `display:none` :8480 |
| M5 baseline | `git show origin/irfan_dev:resources/css/app.css` | `app.css:1344` `.tile-stat.muted { opacity: 0.35; }` |
| Shipped state | `git status`, `git log`, `07-git/2026-12-08-branch-merge-tag.log` | clean tree, d553b56, 1 ahead of `origin/irfan_dev`, PR #796 |

## R1 — Scope (B1): **UPHELD. Live Inertia/Vue path only. No widening.**

The delivery is the 7 live-path files (5 Vue + `app.css` + `config/mylrmp-modules.php`).
Every `resources/views/**` path leaves the change set: the 5 modified files are restored to
`origin/irfan_dev`, the new `resources/views/industri/pilih-syarikat.blade.php` is deleted.

Rationale:

1. **Live-path test is decisive.** No controller in `app/` returns `view('industri*')` or
   `view('officer*')`; the three routes render Inertia pages. Blade work cannot satisfy any
   acceptance criterion about what the user actually sees, and I will not sign a scope QA
   cannot verify on the running application.
2. **The spec already closed D1 this way.** `01-spec/TC-001-spec.md:29` keeps the Blade files
   as the read-only content contract and `:46` states "Do not target the orphan file"; the
   brief's D1 delegated the widening decision to me on Spec's escalation. PR-07-dev's
   "D1 deviation" is Dev's escalation, not a ruling — CR is right about that.
3. **Duplication is a cost with no product value.**
   `resources/views/components/layouts/officer.blade.php:473+` re-implements the officer
   sidebar under generic `.sidebar` / `.app-shell` / `.nav-a` / `.topbar-menu` names, so
   widening scope buys a second implementation to keep in step with `app.css` — exactly the
   drift risk in the brief's R3.
4. **Dead code is not a deliverable.** The new Blade view is referenced by no route and no
   view; only the Inertia routes mention the path.
5. **Least-reversible-first.** Deleting unreachable views is one `git restore` away; shipping
   a divergent second UI is not.

Count correction: the review (and the escalation) say 7 Blade paths; the diff contains **6**
(5 modified + 1 new). The required fix is unchanged, but TC-004's acceptance is written
against the real diff so the check can pass literally.

## R2 — B2: **UPHELD. No design exception. Scope the rule instead.**

- `app.css:8494` `.module-grid { grid-template-columns: minmax(0,1fr) }` — **delete**. It is
  redundant with the existing `@media (max-width: 1023px)` / ≤599px rules and it leaks onto
  `Pages/Officer/Modules/Show.vue`, so AC8 fails on inspection with or without a design note.
- `app.css:8491` topbar rule — **move under a `.rvp-topbar` class**, added to the officer
  topbar element `<header class="topbar">` at `OfficerLayout.vue:203`. That file is already in
  the approved change set (it carries `rvp-nav`), so this is not a scope change and needs no
  exception.
- The enumeration is corrected in the same rule (this is M3, same line): `.topbar-menu`,
  `.topbar-cari`, `.notif-btn`, plus the four controls in `.topbar-right` — `AlatOku`,
  `PetaAliran`, `SoalanButang`, `StatusTalian` (`OfficerLayout.vue:219-224`). **Drop
  `.prof-btn`**: it is an `aria-hidden` avatar span in `Components/MenuProfil.vue:51`, not a
  control. Hiding a broken selector behind an exception is not a fix.

## R3 — B3: **SHIP THE WORKING TREE AS-IS. No reset to baseline.**

Decision: [Git] commits the working tree as delivered. The tree is the delivery; the patch is
provenance.

- Reset-to-baseline would discard the only verified state and re-derive it from a 129 KB
  patch — more risk, zero gain. The tree has already shipped: **d553b56** on
  `TC-001-003/gui-revamp`, pushed, draft PR **developer-unijaya/mylrmp2#796** → `irfan_dev`.
  This ruling confirms that shipment; **no history rewrite, no force-push, no amend**.
- Dev must regenerate `03-dev/checks/patch-apply.txt` as a **two-state** record and state the
  relationship in one paragraph in `changeset.md`: patch = pristine-baseline → post-image;
  the tree = post-image; therefore `git apply --check` fails on the tree by design and
  `--check --reverse` succeeds. Evidence that describes the baseline is kept, not deleted —
  it is labelled.
- The fix round lands as normal commits on the same branch.
- **Single delivery tree:** `C:/Users/Admin/work/mylrmp2`, branch `TC-001-003/gui-revamp`. The
  Downloads copy is not a delivery target; no fix may exist only there.

## R4 — Majors: M1, M2, M3, M5 **approved as CR listed**, with fixes made deterministic

- **M1** — keep `rel ? item.label` in `:title`; move the new-tab hint to the existing
  `sr-only` span (`IndustriLayout.vue:246`). Rail mode must keep the module name.
- **M2** — exactly one jump control per e-Lesen tile, decided by the child count
  (`elesen.anak`, one entry per external module):
  - 1 child → that child **is** the control, rendered in the `rvp-buka` style; no
    `.btn-sekunder` and no separate `Buka` row;
  - 2+ children → the child buttons are the only controls; **drop** the `Buka` footer
    entirely (it duplicates `anak[0]`);
  - 0 children → no control.
  This keeps every destination reachable and gives Q7 rule 3 one jump per tile.
- **M3** — as R2.
- **M5** — **revert** `app.css:8480` `.rvp-tile .tile-stat.muted { display: none }`. Existing
  muted behaviour is `opacity: .35` (baseline `app.css:1344`) and it stays. This removes the
  empty-stats / half-width defect CR traced rather than working around it, and makes the
  design note's "existing behaviour kept" true — no design exception required. [Design] gets a
  one-line corrective note in `02-design/TC-003/`, non-blocking.

## R5 — Nits and gates

- **N1, N2** — fix in this round: `PilihSyarikat.vue` is already in scope and both are
  one-liners (`border-left: 3px solid transparent` on all rows; `animation: none` under
  `prefers-reduced-motion`).
- **N3** — resolved by the restore (Blade) and by regenerating every touched file with a
  trailing newline.
- **N4** — no action; the banner is already unique.
- **N5** — QA check at 480px, not a code change.
- **Gate evidence** (`php -l`, `php artisan test`, `npm run build`): not runnable on
  workforce-win11 — no PHP binary, no `vendor/`, no `node_modules/`. These are **QA/CI gates,
  not CR blockers** for the fix round. CR may approve on diff inspection once R1–R4 are in;
  QA sign-off and any merge recommendation still require them green. Recorded, not waived.

## Fix round contract

`TC-004` — owner [Dev], due **2026-12-09 18:00 (+08)**; CR re-review within 2h of the fix push,
on the fix commit only; QA picks up after CR approval. PR #796 **stays draft** until CR
approves and QA signs off — no merge by any role.

## DoD for the fix round

Diff contains only the 7 live-path files (0 under `resources/views/`), B1/B2/B3 and M1/M2/M3/M5
closed with the evidence in TC-004, static checks pass, apply evidence regenerated and
labelled, PR body updated, status posted to the group, artefacts committed by [Git].
