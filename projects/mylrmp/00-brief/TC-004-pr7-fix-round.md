# TC-004 — PR #7 fix round: B1/B2/B3, M1/M2/M3/M5, N1/N2

- Issued: 2026-12-08 by [Leader] · ruling `00-brief/ruling-pr7-scope-b1-b3.md` (binding)
- Owner: [Dev] · reviewer [CR] → [QA] · ship by [Git]
- Due: **2026-12-09 18:00 (+08)**; CR re-review within 2h of the fix push
- Tree: `C:/Users/Admin/work/mylrmp2`, branch `TC-001-003/gui-revamp` (HEAD d553b56, PR #796).
  **Not** the Downloads copy — a fix that exists only there does not exist.
- **Partially superseded 2026-12-08 14:05:** CR r3 found this card's item-2 wording confined the
  diff to the two topbar rules. The remaining scope (amendment §3.1/§3.2 in full, B1, N1, N3) is
  re-issued as `00-brief/TC-005-q3-amendment-closeout.md` per ruling
  `00-brief/ruling-pr7-r3-m1-amendment-scope.md`. AC1-AC8 below stay in force as regression
  constraints.

## Scope — exactly these edits

1. **B1 — remove the Blade paths from the change set (no Blade edits at all):**
   ```
   git checkout origin/irfan_dev -- \
     resources/views/layouts/industri.blade.php \
     resources/views/components/layouts/industri.blade.php \
     resources/views/industri/dashboard.blade.php \
     resources/views/officer/dashboard.blade.php \
     resources/views/components/layouts/officer.blade.php
   git rm resources/views/industri/pilih-syarikat.blade.php
   ```
   6 paths (5 restored, 1 deleted). Scope is the live Vue path only — no widening.
2. **B2 — `app.css`, inside the `.rvp-*` banner:**
   - delete `.module-grid { grid-template-columns: minmax(0, 1fr); }` (:8494);
   - move the topbar 44px rule under `.rvp-topbar` and correct the enumeration:
     `.topbar-menu`, `.topbar-cari`, `.notif-btn`, `AlatOku`, `PetaAliran`, `SoalanButang`,
     `StatusTalian`; drop `.prof-btn` (an `aria-hidden` avatar span, not a control).
3. **M3 — `OfficerLayout.vue:203`: `<header class="topbar rvp-topbar">`** (file already in scope).
4. **M5 — `app.css`: revert `.rvp-tile .tile-stat.muted { display: none }` (:8480).** Existing
   muted behaviour (`opacity: .35`, baseline `app.css:1344`) stays; no `display: none` for
   `.tile-stat.muted` anywhere.
5. **M1 — `IndustriLayout.vue:243`:** `:title="rel ? item.label : (tabBaharu(item) ? t('Buka tab baharu') : undefined)"`
   — rail mode keeps the module name; move the new-tab hint to the `sr-only` span at `:246`.
6. **M2 — `Pages/Officer/Dashboard.vue:242-249`:** one jump control per e-Lesen tile, decided by
   `elesen.anak.length`: 1 child → that child is the `rvp-buka` control, no `.btn-sekunder` and
   no separate `Buka` row; 2+ → child buttons only, `Buka` footer removed; 0 → no control.
7. **N1/N2 — `PilihSyarikat.vue`:** `border-left: 3px solid transparent` on all rows (only the
   current row gets the accent colour); `animation: none` under `prefers-reduced-motion`
   instead of 1600ms.
8. **B3 — evidence, not code:** regenerate `03-dev/checks/patch-apply.txt` as a two-state record
   (against pristine baseline zip → exit 0; against the post-image tree → `--check` exit 1,
   `--check --reverse` exit 0) and state the relationship in one paragraph in `changeset.md`.
   Update `changeset.md` (7 files, new hashes), `mylrmp-tc001-003.stat.txt` and `PR-07-dev.md`
   (PR URL `https://github.com/developer-unijaya/mylrmp2/pull/796`, new stats, D1 resolved by
   ruling).

## Out of scope

- Any change under `resources/views/**` (read-only content contract).
- `config/mylrmp-modules.php` and `Pages/Industri/Dashboard.vue` — already correct, no edit.
- `resources/js/sidebarPortal.ts`, backend, routes, database, auth, middleware.
- Content pages, i18n copy, new colours or tokens.
- Force-push, amend, rebase of d553b56; merging PR #796 (draft until CR + QA).

## Acceptance (CR checks these literally)

- AC1 `git diff --name-status origin/irfan_dev...HEAD` lists exactly 7 paths — the 5 Vue files,
  `app.css`, `config/mylrmp-modules.php` — and **0** paths under `resources/views/`.
- AC2 Every selector in the `.rvp-*` banner is `.rvp-`-prefixed; `.module-grid` absent from the
  banner; topbar rule anchored on `.rvp-topbar` covering the 7 controls in item 2; `.prof-btn`
  absent.
- AC3 No `.tile-stat.muted { display: none }` anywhere in `app.css`; `app.css:1344`
  `opacity: .35` unchanged.
- AC4 Rail-mode `:title` still resolves to `item.label`; the new-tab hint is in the `sr-only` span.
- AC5 One control per e-Lesen tile in all three child-count cases.
- AC6 N1/N2 applied as specified.
- AC7 Apply evidence is two-state and labelled; `changeset.md` states the tree/patch relationship
  explicitly; `PR-07-dev.md` carries PR #796 and the current stats.
- AC8 `node projects/mylrmp/03-dev/checks/static-check.mjs` passes; every touched file ends with
  a newline; no `app/`, `routes/` or `database/` file in the diff.

## Evidence to hand off (to CR, then QA)

`git diff --name-status` + `--stat` output, SHA-256 prefixes of the 7 files, the `grep` output for
AC2/AC3, `checks/patch-apply.txt`, `checks/static-checks.txt`, and the fix commit SHA. Test
evidence CR cannot produce on this node (`php -l`, `php artisan test`, `npm run build`) is QA's
gate — say plainly in the hand-off that it is pending, do not imply it passed.

## Hand-off

`[Dev] fix pushed <sha> on TC-001-003/gui-revamp - B1-B3, M1/M2/M3/M5, N1/N2 closed; PR #796 updated.`
Then CR, then QA. Defects found in re-review are new blockers, not a re-negotiation of this card.
