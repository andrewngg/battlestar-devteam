# TC-002 · Spec — Agent view: /industri/pilih-syarikat listing + sidebar revamp

- slug: mylrmp · task: TC-002 · view: 2 (agent) · url: /industri/pilih-syarikat
- status: draft (R2 resolved 2026-12-08, [Spec])
- parent: TC-000 · next: [Design] -> [Dev] -> [CR] -> [QA]

## 1. Problem

The agent (ejen) company-picker — "Bertindak bagi syarikat mana?" — is a plain single-card
list. Revamp its visual hierarchy and the selection affordance, and align its sidebar with the
company view (TC-001). No changes to backend logic, routes, auth, or data models.

## 2. R2 resolution — which view serves this route (evidence)

- `routes/web.php:297` — GET `/industri/pilih-syarikat` -> `PilihSyarikatController@show`,
  which returns `Inertia::render('Industri/PilihSyarikat', …)`; POST goes to `store`
  (validation + `EjenSyarikat::pilih` + redirect to intended, default `/industri`).
- The live view is **`resources/js/Pages/Industri/PilihSyarikat.vue`** (50 lines). No Blade view
  under `resources/views/industri/` serves this route (the brief's R2 assumption is closed:
  the listing is a Vue page, not a Blade file).
- D1 applies as ruled in TC-001-spec §2: target the live Vue page; the page reuses
  `IndustriLayout.vue`, so the sidebar revamp lands through TC-001's layout work.

## 3. Target files

| Role in UI | File |
|---|---|
| Listing page (live) | `resources/js/Pages/Industri/PilihSyarikat.vue` |
| Layout + sidebar (shared, via TC-001) | `resources/js/Layouts/IndustriLayout.vue` |
| Page header primitive | `resources/js/Components/PageHeader.vue` |
| Content contract (read-only) | `PilihSyarikatController` docblock + `EjenSyarikat` support class |

## 4. Current state (grounding)

- Header: `PageHeader` — title "Bertindak bagi syarikat mana?" + subtitle that varies on
  `dipilih` (post-sign-in vs mid-session).
- Card "Syarikat anda" with `:n syarikat` meta; one `.pl-senarai` row per company:
  company name (`ej-nama`), meta line (No. SSM + "Anda pemilik…" / "Anda ejen…"),
  "Sedang digunakan" badge on the current company, and a per-row button
  (`btn-primary` "Teruskan dengan syarikat ini" when current, `btn-sekunder`
  "Bertindak bagi syarikat ini" otherwise). Clicking posts `/industri/pilih-syarikat`;
  while one post is in flight every button is disabled and the clicked one reads
  "Sedang bertukar…" (`aria-busy`).
- Footer row: "Syarikat anda tiada dalam senarai?" → link to `/industri/mewakili`.
- Reachability: opened after sign-in (no company picked yet) and any time from the account
  menu (`MenuProfil` item "Bertindak bagi: …" when `user.syarikat.banyak`).

## 5. Out of scope

Backend selection logic (`PilihSyarikatController@store`, `EjenSyarikat`), routes, auth;
the "mewakili" application flow; TC-001's own KPI/nav work (reused, not re-specified).

## 6. Open questions (for [Design])

1. Selection model: keep one explicit button per row (current, unambiguous) or a radio-style
   single-control list? [Spec] assumption: keep the per-row button; [Design] may revise.
2. Should a persistent "acting as" switcher appear in the sidebar (agent-specific nav item)?
   [Spec] assumption: no — the account menu already owns it; adding a sidebar item must not
   duplicate the account-menu link and must carry a correct active state on this route.
