# TC-002 · Acceptance — Agent view /industri/pilih-syarikat listing + sidebar

Binary, QA-verifiable criteria. QA evidence: DOM audits with the fixtures in §2; screenshots at
1440px, 960px, 480px. The sidebar checks are inherited from the TC-001 revamp (same
`IndustriLayout.vue`).

## ACs

- **AC1 — Listing completeness & hierarchy (binary):** every company in the `syarikat` prop
  renders one row with: company name, SSM line when present (else the owner/agent line alone),
  the "pemilik" vs "ejen" role line, and — for the current company only — the "Sedang
  digunakan" badge. Visual hierarchy pass = one scannable primary text per row (name) and one
  secondary line (meta), no overlapping or unstyled rows. Pass = 100% of fixture rows correct.
- **AC2 — Selection affordance unambiguous (binary):** exactly one control per row can
  trigger a switch; the current company's control reads "Teruskan dengan syarikat ini",
  others read "Bertindak bagi syarikat ini" (or the [Design]-approved equivalent, one wording
  per state); clicking any row's control disables every control and shows the busy state
  "Sedang bertukar…" on the clicked one until the POST finishes. Pass = state machine observed
  in QA (idle → one busy + all disabled → redirect + success flash).
- **AC3 — Selection works end-to-end (binary):** POST `/industri/pilih-syarikat` with
  `{syarikat: id}` redirects to the intended page (default `/industri`), the success flash
  "Anda kini bertindak bagi <nama>" renders via `FlashMessages`, and the new company is
  marked current on a revisit. Pass = all three observed.
- **AC4 — Sidebar matches company-view nav model (binary):** the sidebar on this page is the
  TC-001 group/label model (same groups, same labels, same active-state logic); on
  `/industri/pilih-syarikat` no nav item is incorrectly active (the route is reached from the
  account menu, so 0 items active — unless [Design] adds an agent item, in which case exactly
  that one is active and it does not duplicate the account-menu link). Pass = 0 mismatches
  against the TC-001 nav audit.
- **AC5 — Mobile (binary):** at 959px the sidebar is an off-canvas drawer with a working
  hamburger toggle; at 480px the listing rows do not overflow the viewport (meta wraps or
  stacks; no horizontal scroll: `scrollWidth <= innerWidth`); every row control ≥ 44×44 CSS px.
  Pass = all checks true.
- **AC6 — Backend untouched (binary):** `git diff --stat` shows changes only in
  `resources/js/Pages/Industri/PilihSyarikat.vue` and TC-001's shared layout files. No changes
  under `app/Http/`, `routes/`, `database/`; the `store` validation and `EjenSyarikat` flow
  are byte-identical; `tests/Feature/EjenSyarikatTest.php` green. Pass = both true.

## §2 Fixtures

| Fixture | Data shape |
|---|---|
| G1 | ejen, 2 companies, 1 current (both buttons + "Sedang digunakan" visible) |
| G2 | ejen, 4 companies, 3 without SSM (meta line renders role text only) |
| G3 | owner with 2 companies (`dipilih=true` subtitle wording) |

## Process ACs (team Definition of Done)

- **AC7:** dual-writes recorded (CLI log, hub queue, project dir), CR approval and QA sign-off
  filed under `04-cr/` and `05-qa/`, naming pass/fail per AC.
