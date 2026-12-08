# TC-002 · Design notes — `/industri/pilih-syarikat` company picker (agent view)

- [Design] · 2026-12-08 · answers TC-002-spec §6 Q1–Q2
- Live target: `resources/js/Pages/Industri/PilihSyarikat.vue` (50 lines) + `IndustriLayout.vue` (shared, lands via TC-001)
- Page header primitive: `Components/PageHeader.vue` (unchanged)

## States (6)

| # | State | Trigger |
|---|---|---|
| S1 | Idle list: N companies, exactly one current (fixtures G1/G2) | load |
| S2 | Current row: "Sedang digunakan" badge + 3px left accent + primary button "Teruskan dengan syarikat ini" | `s.semasa` |
| S3 | Busy: clicked button = spinner + "Sedang bertukar…", **every** button `disabled` | `memilih` set (POST in flight) |
| S4 | Post-redirect success flash "Anda kini bertindak bagi <nama>" + current badge moved to the new row | `onFinish` → revisit |
| S5 | Row without SSM: meta line = role text only ("Anda ejen syarikat ini" / "Anda pemilik akaun syarikat ini") | `s.ssm === null` (G2) |
| S6 | 480px stacked row: name+badge line, meta line, full-width button ≥44px; no horizontal scroll | viewport |

---

## §6 Q1 (index Q4) — Selection model: **keep one explicit button per row** (confirms spec assumption)

Rejected alternative: radio-style single control + global submit. Why not:

1. The switch is a **state-changing navigation** (sets the acting company for every list/form). An explicit per-row verb ("Bertindak bagi syarikat ini") is more discoverable and safer than a silent radio + a distant submit.
2. AC2 already fixes the state machine and wordings (`"Teruskan dengan syarikat ini"` / `"Bertindak bagi syarikat ini"` / busy `"Sedang bertukar…"`); a radio redesign would force a spec update (role rule: no redesign without spec update).
3. This is a one-shot utility screen, not a filter — radio affordance buys nothing here.

**Concrete model (additive, `PilihSyarikat.vue` only):**

- **One control per row = the button (AC2).** Do not make the row itself clickable.
- **Current row (S2) — triple-paired signal (never colour-only):**
  1. 3px left accent border on the `<li>` via new class `pl-baris-emas` (`border-left: 3px solid var(--el-biru, var(--brand))`);
  2. existing `.st.st-ok` pill "Sedang digunakan" (text);
  3. button variant `btn-primary` + wording "Teruskan dengan syarikat ini".
- **Busy (S3):** the clicked button renders a 12px spinner SVG (inline, same pattern as other `btn` icons in the codebase) + "Sedang bertukar…" + `aria-busy`; all rows' buttons `disabled` (existing `:disabled="!!memilih"`).
- **Row hierarchy (AC1):** one primary text per row — `.ej-nama` (16px/600) — and one secondary line — `.ej-meta` (13px, `--text-3`): "No. SSM :no · Anda ejen/pemilik…". No new text.
- **Tap targets (AC5):** row min-height 56px; button `min-height: 44px`; at ≤480px the row stacks (`flex-direction: column`) and the button goes full-width (S6):

```css
/* TC-002 picker rows (additive, scoped to this page) */
.pl-baris-emas { border-left: 3px solid var(--el-biru, var(--brand)); }
@media (max-width: 480px) {
  .pl-senarai li { flex-direction: column; align-items: stretch; gap: 8px; }
  .pl-senarai .ej-meta { overflow-wrap: anywhere; }
  .pl-senarai li :is(.btn-primary, .btn-sekunder) { width: 100%; min-height: 44px; }
}
```

- **Empty/defensive state (failure-first):** `syarikat.length === 0` is unreachable today (the route only opens for accounts with companies) but must render, not blank: reuse the page's `.empty` block — icon + "Tiada syarikat dalam senarai" + CTA "Mohon mewakili syarikat" → `/industri/mewakili` (same destination as the existing footer row, so the CTA is never dead-ended).
- Footer "Syarikat anda tiada dalam senarai? → Mohon mewakili syarikat" stays (existing `.pl-lain`).

## §6 Q2 (index Q5) — "Acting as" sidebar switcher: **no — account menu owns it** (confirms spec assumption)

- A persistent sidebar item linking to `/industri/pilih-syarikat` would **duplicate** the account-menu link `MenuProfil`'s "Bertindak bagi: X" (`IndustriLayout.vue` line 313, `.prof-item` → `/industri/pilih-syarikat`). AC4's constraint is explicit: a sidebar addition "must not duplicate the account-menu link" — and `MenuProfil.vue` is **not** in the TC-002 target list (AC6 limits changes to `PilihSyarikat.vue` + TC-001 shared files), so removing the menu link is out of scope. Decision: **no new nav item.**
- **Active-state contract (AC4):** `/industri/pilih-syarikat` is reached from the account menu and is not in `industri_nav` → **exactly 0 items active** on this route. No fallback active state, no dimming.
- **Persistent "acting as" context (existing, kept as-is):** the dashboard subtitle line "Anda bertindak sebagai ejen · Tukar syarikat" (`pg-sub`, `Industri/Dashboard.vue` lines 92–94) is the at-rest signal; the account menu row is the switch entry. Both already exist — zero new components.
- **Parked option (out of scope, needs a spec update to revive):** a compact company chip in `.sidebar-top` for `langkah.ejen && syarikat.banyak` accounts. Parked, not shipped — flag to [Spec] if the team wants it in a later task.

## Failure/empty states (designed first)

| State | Behaviour |
|---|---|
| G1 (2 companies, 1 current) | S1+S2; both buttons idle until clicked |
| G2 (4 companies, 3 without SSM) | S5 rows; hierarchy unchanged (meta alone, still 13px secondary) |
| G3 (owner, 2 companies, `dipilih=true`) | subtitle switches to the "Pilih syarikat lain…" wording (existing PageHeader subtitle) |
| Loading (in-flight switch) | S3 is the loading state: spinner icon + "Sedang bertukar…" on the clicked button, **every** button disabled, `aria-busy` — the AC2 state machine (idle → one busy + all disabled → redirect) |
| POST failure | Inertia POST fails → stays on page, `memilih` clears on error, buttons re-enable; no destructive side effect (the pick only commits on success redirect) |
| 0 companies (unreachable) | `.empty` + mewakili CTA (above) |

## Compliance (CLAUDE.md)

- **Keyboard focus:** row buttons keep the existing `:focus-visible` ring (`.btn-primary`/`.btn-sekunder` 2px navy, `app.css:1354`); the new `.pl-baris-emas` border and 480px stack change no focus treatment.
- **No colour-only state:** current row = 3px indigo left accent + "Sedang digunakan" text badge + primary-button wording (triple-paired, per §6 Q1); busy = spinner icon + "Sedang bertukar…" text + disabled state.
- **Contrast ≥4.5:1:** button text white on `--el-biru` #4f46e5 (6.3:1); `.ej-meta` `--text-3` #4f5f77 (6.5:1); `.ej-nama` `--text` #061B31.
- **No new inline styles:** all new styles via the additive scoped block above (`PilihSyarikat.vue`, AC6 file list).
- **390px / 1440px:** stacked rows + full-width ≥44px buttons at ≤480px, meta wraps, `scrollWidth <= innerWidth` (S6); rows with right-aligned button at 1440px.

## QA screenshot expectations

| Width | What must show |
|---|---|
| 1440px | Rows: name (600) + meta + badge/3px accent on current row + right-aligned button |
| 960px | Sidebar as TC-001 drawer (expanded rail on the page itself is not applicable — the page is a plain list page, sidebar expanded 248px) |
| 480px | Stacked rows (S6), full-width buttons ≥44px, meta wraps, `scrollWidth <= innerWidth` |
