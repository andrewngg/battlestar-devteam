# PR #7 — Review R4 (final): Q3 amendment §3.1/§3.2 — QA D1 close-out

- Reviewer: [CR] · 2026-12-08 14:10 (+08) · node `workforce-win11`
- PR: https://github.com/developer-unijaya/mylrmp2/pull/796 — draft, base `irfan_dev`,
  `headRefOid` `4fd2bec8` (the round is **uncommitted in the delivery tree**; ship gate, see §7)
- Delivery tree: `C:/Users/Admin/work/mylrmp2`, branch `TC-001-003/gui-revamp`,
  HEAD `4fd2bec8` + **3 modified files** uncommitted. Base `origin/irfan_dev` = `64c153fa`.
- Binding inputs: `02-design/TC-001-003-amendment-q3.md` §2/§3.1/§3.2/§5/§6,
  `00-brief/ruling-pr7-r3-m1-amendment-scope.md` (ruling D3 — round widened, AC6 **not**
  narrowed), `03-dev/changeset.md`, `05-qa/TC-001-004-report.md` §8 item 1 [D1].
- Previous review: `04-cr/pr-7-review-r3.md` (CHANGES REQUESTED — B1, M1, M2, N1, N3).

## VERDICT: **APPROVE** — B1/M1/M2/N1/N3 all closed; 0 blocking, 1 recorded minor, 2 notes

The round does what ruling D3 ordered: the two topbar lists are now the full §3.1/§3.2
enumerations, both sidebar floors exist with `min-width` **and** `min-height` pinned,
the officer `<nav>` carries `rvp-sidebar`, the `.rvp-sidebar` block is in the `.rvp-*`
banner, and `margin-right: 0` is present at ≤480 in both portals. I re-derived every
selector set from the amendment with an independent parser (§2) rather than reading the
3-dev check; the four blocks match the specification exactly — 5/11/5/12, no missing
selector, no extra selector, no duplicate.

Diff shape is unchanged in character from R3: **3 files, one hunk each**, no template
restructuring, no backend/Blade/routes path, and the 03-dev artefacts are byte-exact
against `git diff origin/irfan_dev` (§5). The one thing I found that the amendment did
not foresee is a 4 px side effect on the **industri** sidebar footer toggle (§6, M3);
it does not fail AC6 and does not block this round.

---

## 1. Diff shape — **PASS**

```
$ git diff HEAD --stat
 resources/css/app.css                   | 17 ++++++++++++++---
 resources/js/Layouts/IndustriLayout.vue | 20 +++++++++++++++++---
 resources/js/Layouts/OfficerLayout.vue  |  2 +-
 3 files changed, 32 insertions(+), 7 deletions(-)
```

`git status --porcelain -uall` = exactly those 3 `M` paths, **0 untracked**.

| File | Hunk | Verdict |
|---|---|---|
| `OfficerLayout.vue:152` | `class="sidebar"` → `class="sidebar rvp-sidebar"`; 1 insertion, 1 deletion, nothing else on the line (`id`, `:aria-label`, `:inert`, every handler untouched) | in scope (§3.2) |
| `IndustriLayout.vue:737-755` | inside the existing `@media (max-width: 480px)` at `:734`: new sidebar rule `:737-743`, topbar list replaced `:745-753`, space-budget line `:755`. KPI lines `:735-736` untouched (AC5), `min-height: 48px` line `:744` untouched | in scope (§3.1 + §5) |
| `app.css:8489-8502` | inside the `.rvp-*` banner ≤480 block (`:8487`): new `.rvp-sidebar` rule `:8490-8495`, `.rvp-topbar` list `:8500` (B1 + full enumeration), space budget `:8502` (3 comment lines replaced `:8489`, `:8496-8499`). `.rvp-nav` line `:8488` and `.rvp-tile` line `:8503` byte-identical | in scope (§3.2 + §5) |

**No unrelated change.** The round diff contains no `app/`, `routes/`, `database/`,
`resources/views/**`, Blade, auth, middleware, `composer` or `package` path
(`git diff HEAD --name-only` → the 3 files only). `git diff origin/irfan_dev --name-status`
is still the same **7 paths** as R2/R3 — no file added, none dropped, 0 untracked.

**The amendment's additivity rule (§4, §6.2) holds:** `git diff origin/irfan_dev --
resources/css/app.css` is a **single hunk at `:8454`, insertion-only** (49 `+` lines, 0 `-`
lines). The baseline phone block `app.css:7828-7834` is byte-identical to `origin/irfan_dev`;
nothing outside the `.rvp-*` banner changed.

## 2. Control coverage at ≤480 px — **PASS, all 5 items closed**

Method: I parsed each amended block out of the delivered sources and compared its `:is()`
list to the amendment's own list, per portal — not to the 03-dev assertions.

```
industri sidebar   n= 5 missing=[] extra=[] dup=[] pins(minW,minH)=[true,true]
industri topbar    n=11 missing=[] extra=[] dup=[] pins(minW,minH)=[true,true]
officer sidebar    n= 5 missing=[] extra=[] dup=[] pins(minW,minH)=[true,true]
officer topbar     n=12 missing=[] extra=[] dup=[] pins(minW,minH)=[true,true]
IndustriLayout.vue: rule starts line 738, inside `@media (max-width: 480px)`
app.css:            rule starts line 8490, inside `@media (max-width: 480px)`
```

### B1 — officer search — **CLOSED**

`app.css:8500` now reads `…, .topbar-cari, .hdr-cari, .notif-btn, …`. The officer list
holds **both** the flex wrapper and the interactive `CarianPantas.vue:234` button, which is
what §2 row 2 ("target both so the wrapper cannot clamp the button") requires.

Effective box, source arithmetic: `.hdr-cari` is sized at `width/min-width: 36px` by
`app.css:7831`, re-asserted at `:7833` and `:7865`, all (0,5,0), and `height: 40px;
min-height: 40px` by `:7814`. The new `min-width/min-height: 44px !important` beats every
one of them (an `!important` min-* always wins over a non-important min-* regardless of
specificity). `width: 36` survives as a declared width but the **used** width is
`max(36, min-width 44) = 44`. **44×44.** The two portals are symmetric again.

### M1 — sidebar floor on both portals — **CLOSED**

| Requirement (§2 row 12, §3.1, §3.2) | Delivered | Status |
|---|---|---|
| industri sidebar rule | `IndustriLayout.vue:738-743` `.industri-shell .sidebar :is(.brand-anchor, .nav-a, .nav-parent, .nav-child, .sidebar-togol)` | ✅ 5/5 |
| officer sidebar rule | `app.css:8490-8495` `.rvp-sidebar :is(<same 5>)` | ✅ 5/5 |
| `min-width` **and** `min-height` **44px `!important`**, both blocks | `:741-742`, `:751-752`, `:8493-8494`, `:8500` | ✅ |
| `.rvp-sidebar` on the officer `<nav>` | `OfficerLayout.vue:152` `class="sidebar rvp-sidebar"` | ✅ one additive class |
| existing `rvp-nav` kept on `.sidebar-body` | `OfficerLayout.vue:157` unchanged | ✅ |
| existing `.rvp-nav` floor line untouched | `app.css:8488` byte-identical | ✅ |

`.brand-anchor` — the R3 blocker for AC6's sidebar half — is now covered on both portals:
the link box gets a 44 px floor around the untouched 38 px `.brand-tanda` tile
(no image upscale, as §2 row 10 requires). `.sidebar-togol` and the `.nav-*` rows are
covered too, including the 64 px rail (`app.css:7724` sets `40×40` on the rail rows; the
`!important` floor lifts them to 44×44 in a 64 px rail, leaving 10 px of centring margin —
this is what §2 row 12 asks for, "min-width matters in the 64 px rail").

### M2 — 390 px space budget — **CLOSED, and it actually lands**

`IndustriLayout.vue:755` `.industri-shell .topbar-cari { margin-right: 0; }` and
`app.css:8502` `.rvp-topbar .topbar-cari { margin-right: 0; }`, both inside their ≤480 block,
neither with `!important`.

I checked the cascade rather than the declaration, because R3 flagged the specificity of the
`.topbar-cari` base rules:

| Rule | Media | Specificity | At ≤480 |
|---|---|---|---|
| `app.css:7837` `.topbar-cari { margin-right: 16px }` | none | (0,1,0) | applies |
| `app.css:7847` `.topbar-cari { margin: 0 4px 0 auto }` | `max-width: 1023px` | (0,1,0) | applies, later in source → wins over `:7837` |
| `app.css:7841` `… .topbar .topbar-cari { margin: 0 16px 0 0 }` | **`min-width: 1024px`** | (0,4,0) | **does not apply** |
| `IndustriLayout.vue:755` / `app.css:8502` | `max-width: 480px` | (0,2,0) | applies, highest specificity → **wins** |

So `margin-right: 0` is effective in both portals, and it needs no `!important` — the
amendment's §3.3 call is correct. See §6 note (b) on §5's arithmetic.

### N1 — `.topbar-cari` / `.hdr-cari` / `.status-talian` symmetry — **CLOSED**

All three now appear in **both** topbar lists (`:747-749` and `:8500`), plus `.topbar-logo`
in the officer list and `.topbar-right > .btn-primary` / `.btn-ghost` in both, exactly as
§3.1/§3.2 write them. Industri keeps `.prof-akaun` and correctly omits `.topbar-logo`
(officer-only per §2 row 10), matching §3.1's block verbatim.

### N3 — `static-check.mjs` asserts the full enumeration — **CLOSED**

`03-dev/checks/static-check.mjs:97-155` builds the expected set **independently** of the
files (`SIDEBAR` 5, `TOPBAR_COMMON` 10, then `INDUSTRI_TOPBAR = COMMON + .prof-akaun`,
`OFFICER_TOPBAR = COMMON + .topbar-logo + .prof-akaun`), locates each rule by marker,
extracts the whole rule (brace-matched) and asserts, per selector, coverage + both
`min-* !important` pins + both `margin-right: 0` lines + `rvp-sidebar` on the officer `<nav>`
+ the `.rvp-nav` line byte-identical. That is the enumeration-driven check R3 N3 asked for:
it would have failed on R3's tree at `.hdr-cari`.

Re-run by me on the delivered tree (not taken from the record):

```
$ node 03-dev/checks/static-check.mjs      # cwd = C:/Users/Admin/work/mylrmp2
…
ALL CHECKS PASSED      (exit 0)
```

Sensitivity is demonstrated by the negative control (`static-checks-negative-control.txt`):
the same script against `4fd2bec8` fails **25** checks, including `.hdr-cari`,
`.status-talian`, the sidebar set and `rvp-sidebar`. A green run therefore means something.

Also verified independently: the N2 correction in `changeset.md` §3.3 now states baseline
**(0,5,0)**, industri rule **(0,4,0)**, `.rvp-topbar` **(0,3,0)** — matches my measurement.

## 3. `!important` discipline (§6.3) — **PASS**

Both amended blocks contain exactly four `!important` declarations each, and every one of them
is on `min-width`/`min-height`:

```
industri 480 block: ["min-width: 44px !important","min-height: 44px !important",
                     "min-width: 44px !important","min-height: 44px !important"]
officer  480 block: ["min-width: 44px !important","min-height: 44px !important",
                     "min-width: 44px !important","min-height: 44px !important"]
```

No colour, type, padding, `display` or layout property is forced. `margin-right: 0` is not
forced — correctly, since it wins on specificity (§2 M2). `!important` is required and
sufficient against the baseline (0,5,0) phone rules; no competing `!important` exists on
these properties.

## 4. Spec conformance (§6.1, §6.2) — **PASS**

1. Every selector of §2 appears in the relevant ≤480 block of the relevant portal, once —
   confirmed by parsing, `missing=[] extra=[] dup=[]` on all four blocks (§2).
2. `app.css` diff is additive-only inside the `.rvp-*` banner; the only template additions are
   `rvp-sidebar` on the officer `<nav>` and the extended industri selector (§1).
3. `!important` only on `min-*` (§3).

## 5. 03-dev artefacts vs the tree — **PASS, byte-exact**

Measured on the tree, not read from the reports:

| Check | Command | Result |
|---|---|---|
| Patch == live diff | `git diff origin/irfan_dev > live.diff; sha256sum` | `3c2c109621cd57bf…` for the live diff **and both** patch files — byte-identical, 27735 B each |
| Patches identical to each other | `diff -q` | exit 0 |
| Patch md5 matches `changeset.md` §"Patch / tree relationship" | `md5sum` | `a4d426a6c97d2656416e98449995f2d3` ✅ |
| Reverse-apply on the tree | `git apply --reverse --check <patch>` | exit 0 (all 7 files) |
| Forward-apply fails (by design, ruling R3) | `git apply --check <patch>` | exit 1 — matches `checks/patch-apply.txt` |
| `*.stat.txt` | `cat` | both = live `git diff --stat` (7 files, 188 insertions, 36 deletions) |
| File hashes / line counts | `sha256sum`, `wc -l` | all 7 match `changeset.md` and `static-checks.txt`: `d2bdf0cf`/583, `567a07dc`/8505, `43a65e8e`/757, `e7ca0ae1`/266, `77f8d6b0`/253, `62ad6ee2`/79, `fdfb24a5`/270 |
| Change-set membership | `git diff origin/irfan_dev --name-status` | 7 paths, 0 under `resources/views/`, 0 untracked |

The patch is `origin/irfan_dev` → working tree, so provenance and tree agree in this round.

## 6. Recorded minor and notes (non-blocking)

**M3 — industri sidebar footer toggle shrinks 48 → 44 px at ≤480 (`IndustriLayout.vue:744` vs `:742`).**
`app.css:909` gives `.sidebar-kaki .sidebar-togol` `height: 44px`; `IndustriLayout.vue:744`
gives it `min-height: 48px` at ≤480, so it renders **48** today (used height =
`max(44, min-height 48)`). The new floor at `:742` is `min-height: 44px !important`, which
beats the non-important 48 px on the same element and drops the used height to **44**.
Effect: 4 px, industri portal only, ≤480 only; the `.sidebar-top` row stays at 48, so the
top and foot rows now differ by 4 px where they matched. **AC6 still passes** (44 ≥ 44) and
the amendment does enumerate `.sidebar-togol` with `min-height: 44px !important`, so this is
a consequence of the binding text, not a Dev error — hence a minor, not a block.
If Design wants the 48 px row kept, the one-line remedy is
`.industri-shell .sidebar-kaki .sidebar-togol { min-height: 48px !important; }` at `:744`
(or keep `.sidebar-togol` out of the sidebar floor, which §3.1 currently forbids). Note that
`changeset.md` row 1 records `:744` as "kept unchanged" — the line is unchanged, its effect
is not. **@Design / @QA: confirm intent in the rendered C5 pass.**

**(a) Rail rows grow 40 → 44** (`app.css:7724` `40×40` → 44×44 under the `!important` floor):
intended by §2 row 12, fits the 64 px rail. Recorded so QA does not read it as a regression.

**(b) Amendment §5's 16 px premise does not hold at ≤480.** §5 budgets against a 16 px
`.topbar-cari` right margin, but at ≤480 the applicable rule is `app.css:7847`
(`max-width: 1023px`) at `margin: 0 4px 0 auto`; the 16 px rule (`:7841`) is `min-width:
1024px` only. The realised saving is therefore 4 px, not 16 px — the industri bar lands at
≈390 − 4 = **≈386 px**, which is the figure §5's table promises anyway, so nothing is lost.
It does mean the pre-change bar was already at ≈390 px, i.e. the slack this round buys is
thin; the rendered C5 measurement (`scrollWidth <= innerWidth`) remains the authoritative
gate and QA should run it at **390 and 480 px on both portals**.

## 7. Ship gate (not a code defect)

PR #796 is still `state OPEN, isDraft true, baseRefName irfan_dev, headRefOid 4fd2bec8`
(`gh pr view 796`, read-only). The approved round is **uncommitted** in the delivery tree.
[Git]: commit the 3 modified files as delivered (`changeset.md` §"Git instructions"), branch
`TC-001-003/gui-revamp`, no amend, no rebase, no force-push, PR stays draft, human merges.
No new file, no path outside the 7 already on the PR.

## 8. Hand-off

- **To [Git]:** ship the 3-file round unchanged (sha256 of the diff `3c2c1096…`, md5
  `a4d426a6…`); this review is the approval of record. PR #796 stays draft.
- **To [QA]:** gate C5 (rendered) is the only thing left for D1 — 390 px and 480 px, both
  portals, §6's console snippet. Include `.hdr-cari` (officer) and `.brand-anchor`
  explicitly, and check `document.documentElement.scrollWidth <= window.innerWidth`.
  Confirm M3 (industri footer toggle 48 → 44) is acceptable, or raise it to [Design].
- **To [Design]:** M3 only — no amendment text change requested; say whether the 48 px
  footer row was intentional.
- **To [Leader]:** D3 is satisfied. Nothing escalated; no disagreement to arbitrate.
- **No code edits were made by [CR]** (`forbidden: no rewriting the PR myself`). **No server
  was started.** `gh` used read-only. Every claim above is reproducible from source:
  `OfficerLayout.vue:152`, `IndustriLayout.vue:734-756`, `app.css:8487-8504`, `:7837`,
  `:7847`, `:7814`, `:7831`, `:7865`, `:7724`, `:909`.
