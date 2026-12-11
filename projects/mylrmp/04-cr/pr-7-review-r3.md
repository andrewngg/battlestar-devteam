# PR #7 — Review R3: Q3 tap-target amendment (QA D1 close-out)

- Reviewer: [CR] · 2026-12-08 14:00 (+08) · node `workforce-win11`
- PR: https://github.com/developer-unijaya/mylrmp2/pull/796 — draft, base `irfan_dev`,
  `headRefOid` `4fd2bec8` (the amendment is **not** on the PR head yet; see N4)
- Delivery tree: `C:/Users/Admin/work/mylrmp2`, branch `TC-001-003/gui-revamp`,
  HEAD `4fd2bec8` + 2 modified files uncommitted. Base `origin/irfan_dev` = `64c153fa`.
- Binding inputs: `02-design/TC-001-003-amendment-q3.md` (design amendment),
  `00-brief/ruling-pr7-scope-b1-b3.md` (ruling R1–R5), `03-dev/changeset.md`,
  `05-qa/TC-001-004-report.md` §8 item 1 [D1].
- Previous review: `04-cr/pr-7-review-r2.md` (APPROVE on the TC-004 fix round).

## VERDICT: **CHANGES REQUESTED** — 1 blocking, 2 major, 4 nits

The diff is exactly what it claims to be, and three of the four gates for this round pass
cleanly: 2 files, both hunks confined to the two 44 px `:is()` lists plus one comment block;
`!important` on `min-width`/`min-height` only, and it does beat the baseline 36×40 phone
sizing; the 03-dev artefacts are byte-exact against the tree.

One rendered topbar control is still **not** covered: the officer search button. The officer
block lists `.topbar-cari`, which is the non-interactive flex **wrapper** — the control the
user taps is `.hdr-cari`, which stays **36×40** at ≤480 px because nothing in the
`.rvp-topbar` list matches it. The industri block does list `.hdr-cari`; the officer block
does not. The binding amendment (§2 row 2, §3.2) says to target **both**, precisely so the
wrapper cannot clamp the button.

---

## 1. Diff shape — **PASS**

```
$ git diff HEAD --stat
 resources/css/app.css                   | 8 +++++---
 resources/js/Layouts/IndustriLayout.vue | 4 ++--
 2 files changed, 7 insertions(+), 5 deletions(-)
```

Exactly 2 files, 2 hunks, nothing else (`git status --porcelain -uall` = those 2 modified
paths, 0 untracked):

| File | Hunk content | Verdict |
|---|---|---|
| `resources/js/Layouts/IndustriLayout.vue:737-742` | 1 rule line replaced inside the existing `@media (max-width: 480px)` block (`:734`); no comment, no other property | in scope |
| `resources/css/app.css:8488-8493` | the 3-line comment block at `:8489-8491` rewritten to 5 lines + 1 rule line replaced; the `.rvp-nav` line `:8488` and the `.rvp-tile` line `:8494` are untouched | in scope (comment + rule only) |

No template, prop, component, `config/`, backend or Blade path changed. `git diff
origin/irfan_dev --name-status` still lists the same 7 live-path files as R2 — no new file,
no dropped file.

## 2. Control coverage at ≤480 px — **FAIL on one control (B1)**

Every selector in both lists was resolved to the element that renders, from source, not from
the selector name:

### Industri portal — `.industri-shell .topbar :is(...)` (`IndustriLayout.vue:739`)

| Selector | Element | Source | Covered |
|---|---|---|---|
| `.topbar-menu` | `<button>` | `IndustriLayout.vue:274` | yes |
| `.hdr-cari` | `<button>` (search) | `Components/CarianPantas.vue:234` | yes |
| `.notif-btn` / `.btn-ghost` | bell `<button>` (`:class="kelas"` = `btn-ghost notif-btn`) | `Components/LocengNotifikasi.vue:86`, used at `IndustriLayout.vue:301` | yes (both) |
| `.hdr-oku` | `<button>` | `Components/AlatOku.vue:239` | yes |
| `.hdr-peta` | `<button>` | `Components/PetaAliran.vue:287` | yes |
| `.hdr-soalan` | `<a>` | `Components/SoalanButang.vue:20` | yes |
| `.prof-akaun` | `<button>` | `Components/MenuProfil.vue:49` | yes (gains the missing `min-width`, QA's 40 px-wide finding closed) |
| `.topbar-right > .btn-primary` | `Buat Permohonan` `<a>` | `IndustriLayout.vue:308` | yes |
| sidebar `.nav-a/.nav-parent/.nav-child` | nav rows | `IndustriLayout.vue:738` — `min-height: 44px` | yes (existing rule) |
| `.status-talian` | not in the list (renders as a `position: fixed` banner at `StatusTalian.vue:33`) | — | **N1** |
| `.topbar-logo` | no element in this portal | — | n/a |

`.industri-shell .topbar-right .btn-primary { width: 34px; height: 34px }`
(`IndustriLayout.vue:700`, ≤599 px) is still overridden: `width`/`height` lose to
`min-width`/`min-height` in the used-value computation, and the `!important` floor is on
`min-*` only. CTA reads 44×44. ✅

### Officer portal — `.rvp-topbar :is(...)` (`app.css:8493`)

| Selector | Element | Source | Covered |
|---|---|---|---|
| `.topbar-menu` | `<button>` | `OfficerLayout.vue:204` | yes |
| `.topbar-cari` | `<div>` wrapper — **not interactive** | `OfficerLayout.vue:217` | selector present, no effect on the tap target |
| `.hdr-cari` | `<button>` (search) | `Components/CarianPantas.vue:234` | **NO — B1** |
| `.notif-btn` | bell `<button>` (`kelas="notif-btn"`) | `OfficerLayout.vue:224` | yes |
| `.hdr-oku`, `.hdr-peta`, `.hdr-soalan` | as above | — | yes |
| `.status-talian` | `<div role="status">` fixed banner | `StatusTalian.vue:33` | yes (no-op, harmless) |
| `.topbar-logo` | crest `<Link>` (34 px `<img>` inside) | `OfficerLayout.vue:207`, `app.css:475` | yes (link grows, crest stays 34 — as the amendment requires) |
| `.prof-akaun` | `<button>` | `Components/MenuProfil.vue:49` | yes |
| `.topbar-right > .btn-primary` / `.btn-ghost` | no such element in the officer bar | — | harmless no-op |

### B1 — officer search stays 36×40 (blocking)

- `resources/css/app.css:8493` — the `.rvp-topbar` `:is()` list contains `.topbar-cari` but
  not `.hdr-cari`.
- At ≤480 px `.hdr-cari` is sized by baseline rules only:
  `app.css:7831` `width: 36px; min-width: 36px` (specificity (0,5,0)) and
  `app.css:7814` `height: 40px; min-height: 40px`; `app.css:7865` re-asserts 36 px.
- `.topbar-cari` is `display: flex; flex: 0 0 auto` with no padding — a `min-width` on the
  wrapper is **not inherited** by the child and does not stretch it (the child has an
  explicit `width: 36px`). The wrapper grows to 44 px and the button stays 36×40 inside it,
  left-aligned, with 8 px of dead space.
- Consequence: AC6 (TC-003) is **not** closed for the officer search; the amendment's own
  §2 row 2 note ("the interactive element is the `.hdr-cari` button … target both so the
  wrapper cannot clamp the button") is unmet, and the two portals are now asymmetric
  (industri lists `.hdr-cari`, officer does not).

**Required fix (one token, `app.css:8493`):** add `.hdr-cari` to the `.rvp-topbar` `:is()`
list, i.e. `…, .topbar-cari, .hdr-cari, .notif-btn, …`. Recommend the mirror on the industri
side too (`IndustriLayout.vue:739`: add `.topbar-cari` next to `.hdr-cari`), which is what
amendment §3.1 lists. After that, B1 is closed by inspection; QA re-measures at 480 px (C5).

## 3. `!important` actually beats the baseline 36 px — **PASS**

- `app.css` contains exactly **one** `min-* !important` rule in the whole file (`:8493`);
  neither layout adds another (`grep !important` → `IndustriLayout.vue:740` only,
  `OfficerLayout.vue` → 0). No competing `!important` exists on these properties, so
  specificity is irrelevant: `min-width: 44px !important` wins over `min-width: 36px` at
  (0,5,0), and `min-height: 44px !important` wins over `min-height: 40px` at (0,5,0).
- Only `min-width`/`min-height` are forced — amendment §6.3 satisfied; no colour, type,
  padding, `display` or layout property is forced, and the baseline 480 px block
  (`app.css:7828-7834`) is byte-identical to `origin/irfan_dev`.
- Effective boxes after the change (source arithmetic): menu/oku/peta/notif/CTA/account/
  soalan/search = 44 wide, ≥44 tall; `.prof-akaun` 44 wide (was ≈40, initials-only);
  `.topbar-logo` link 44×44 around the untouched 34 px crest.

## 4. 03-dev artefact consistency — **PASS**

Measured on the tree, not taken from the artefacts:

| Check | Command | Result |
|---|---|---|
| Patch == live diff | `git diff origin/irfan_dev > live.diff; sha256sum` | `daafaf779de4fd90…` for the live diff **and** both patch files — byte-identical |
| Patches identical to each other | `diff -q` | exit 0; `md5sum = a8a0c6a2a516696aad55d89d3cea686b` (matches `changeset.md` §"Patch / tree relationship") |
| Reverse-apply on the tree | `git apply --reverse --check <patch>` ×2 | exit 0, both; all 7 files checked |
| Forward-apply fails (by design, ruling R3) | `checks/patch-apply.txt` | matches the regenerated two-state record |
| `*.stat.txt` | `cat` | both = the live `git diff --stat` (7 files, 164 insertions, 35 deletions) |
| `changeset.md` file hashes / line counts | `sha256sum`, `wc -l` | all 7 match exactly: `d2bdf0cf`/583, `c1df98a9`/8496, `584c6b03`/743, `0c7af54d`/266, `77f8d6b0`/253, `62ad6ee2`/79, `fdfb24a5`/270 |
| Change-set membership | `git diff origin/irfan_dev --name-status` | 7 paths, 0 under `resources/views/`, 0 untracked |

The patch carries the uncommitted amendment (it is `diff origin/irfan_dev` → working tree),
so provenance and tree agree in this round. No other change rides along.

## 5. Majors (not blocking the two-rule fix, but they block the D1 close-out claim)

### M1 — the amendment's sidebar clause is not implemented

`02-design/TC-001-003-amendment-q3.md` is **binding** and enumerates, in §2 row 12 and
§3.1/§3.2, a sidebar floor as part of the same no-exception rule: `min-width` **and**
`min-height: 44px !important` on `.brand-anchor`, `.nav-a`, `.nav-parent`, `.nav-child`,
`.sidebar-togol`, plus a new `.rvp-sidebar` class on `OfficerLayout.vue:151` and a
`.rvp-sidebar` block in `app.css`. The delivered tree has **no sidebar change at all**:

- `IndustriLayout.vue:738` and `app.css:8488` remain `min-height: 44px` on the nav rows only —
  no `min-width`, no `!important`, no `.brand-anchor`, no `.sidebar-togol`.
- `.brand-anchor` (`app.css:675`, `:7688`) has no height floor: it is a flex link whose box is
  the 38 px `.brand-tanda` tile (`app.css:7690`) → **≈38-40 px tall at ≤480**, i.e. still
  under AC6's 44 px.
- `.sidebar-togol` is already 44×44 at ≤959 (`app.css:905`) and 100%×44 in the sidebar foot
  (`:909`), so that one is fine today; `.nav-a` rows are ≥44 tall in the drawer.

AC6's wording — and the comment on the rule itself, `app.css:8486` "every sidebar and topbar
control" — covers the sidebar, so **QA cannot sign the sidebar half of AC6 on this diff**.
The round's card confines the diff to the two topbar rules (`changeset.md`: "the task card
scopes the amendment to the two topbar rules"), so this is a card-vs-design conflict, not
Dev error. **@leader ruling required:** either widen this fix round to amendment §3.1/§3.2
(≈10 lines of CSS + 1 additive class), or amend AC6 to the audited topbar set — which is a
spec change and needs [Spec]/[Leader], not a silent scope cut. Recorded here per team rule
"Disagreement … the Leader decides; the decision and rationale are recorded in `04-cr/`".

### M2 — the amendment's 390 px space budget (§5) is not in the diff

Amendment §5 requires `.topbar-cari { margin-right: 0 }` at ≤480 in both blocks. Delivered
diff does not have it. Source arithmetic for the industri bar at 390 px now that eight
targets are 44 px: 8×44 = 352 + 5 gaps ×2 px = 10 + `padding-inline` 24 + `.topbar-cari`
`margin: 0 4px 0 auto` (`app.css:7847`) 4 + `.hdr-soalan` 1 px borders ≈ **392 px** against a
390 px viewport → zero/negative slack, i.e. `scrollWidth > innerWidth` is plausible. This is
QA gate C5 territory (needs a rendered box), so I am not calling it a defect — but the
one-liner the amendment mandates to buy the slack is missing, and it is cheaper than a QA
bounce. Add it with the B1 fix.

## 6. Nits

- **N1** — `IndustriLayout.vue:739` omits `.status-talian`, which amendment §2 row 6
  enumerates for **both** portals ("no exceptions") and §3.1 includes. Harmless in fact (the
  banner is `position: fixed`, `app.css:5143`, not a bar control), but the enumeration and the
  diff now disagree. One token.
- **N2** — `changeset.md` §3.3 states the baseline rules are (0,4,0) and the revamp rules
  (0,3,0)/(0,2,0). Measured: baseline `app.css:7814/7831` is **(0,5,0)** (`.portal-shell` +
  `:is(shell)` + `.topbar` + `:is(… .topbar-right > .btn-ghost)`), industri rule **(0,4,0)**,
  `.rvp-topbar` rule **(0,3,0)**. The conclusion (`!important` required) is unchanged; the
  numbers are off by one class and are quoted by other roles.
- **N3** — `03-dev/checks/static-check.mjs:67,86-97` asserts only the *newly added*
  selectors, so "ALL CHECKS PASSED" cannot catch B1 or N1. Asserting the full amendment
  enumeration would have failed on `.hdr-cari` — worth one line, otherwise the green check
  overstates coverage.
- **N4 — ship gate, not a code defect.** PR #796's head is still `4fd2bec8`; the amendment is
  uncommitted in the delivery tree. [Git] commits the 2 modified files unchanged (per ruling
  R3) once this review's B1 is fixed; no amend, no force-push. `gh pr view 796` verified:
  `state OPEN, isDraft true, headRefOid 4fd2bec8`.

## 7. Hand-off

- **To [Dev]:** close B1 (`.hdr-cari` in `app.css:8493`); do M2 (`.topbar-cari { margin-right: 0 }`),
  N1 (`.status-talian` / `.topbar-cari` symmetry), N3 (assertion list) in the same pass — one
  hunk each, still 2 files. Re-request review; re-review within 2 h.
- **To [Leader]:** rule on M1 (widen the round to the sidebar clause, or amend AC6 — spec
  change). Until then QA signs the topbar half of AC6 only.
- **To [QA]:** B1 is a source-level fail; C5's rendered 480 px audit should list `.hdr-cari`
  explicitly, and the 390 px overflow measurement is now the binding check for M2.
- **No code edits were made by [CR]** (`forbidden: no rewriting the PR myself`). No server
  was started. `gh` used read-only. Blocker is reproducible from source: `app.css:7814`,
  `:7831`, `:7865`, `:8493`.
