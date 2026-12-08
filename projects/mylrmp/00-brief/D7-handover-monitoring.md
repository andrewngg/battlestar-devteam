# D7 - Handover monitoring decision: mylrmp

Decision recorded by [Leader] on 2026-12-08 under `handover_monitoring`
(config/agents/01-leader.yaml) and "Monitoring and follow-up" (config/team-rules.md).
This is a closure gate: no project-closed status without a commissioned watch spec
or a recorded waiver. A commissioned watch spec exists - see section 5.

## 1. Question asked, in writing

"After handover of PR #796 (developer-unijaya/mylrmp2), do you want [Monitor]
follow-up - PR state, reviews and review comments, merge, new issues - and at what
cadence and quiet hours?"

## 2. Answer

- **Owner**: human project owner side (delivery repo `developer-unijaya/mylrmp2`).
- **Answer: YES** - [Monitor] follow-up is wanted. Recorded 2026-12-08 15:29 +08.
- **Scope set by the owner: GitHub only.** No email, no messenger, no site uptime
  watch, no tracker. [Monitor] adds no surface beyond this note.

## 3. Surfaces that actually exist (mapped, not assumed)

Verified 2026-12-08 15:29 +08 with `gh` 2.106.1, authenticated as
`andrewunijaya-ship-it` (keyring).

| Surface | Exists? | Evidence / state at decision time |
|---|---|---|
| PR #796 state, draft flag, head commit | yes | `state=OPEN`, `isDraft=true`, `headRefOid=3a40ec1ab4a87cc6914f39b44758f743ade0558e`, head `TC-001-003/gui-revamp` -> base `irfan_dev` |
| PR reviews / review decision | yes (empty) | `reviews=[]`, `reviewDecision=""` |
| PR review comments (conversation) | yes (empty) | `comments=[]` |
| PR merge state | yes | `mergeable=MERGEABLE`, `mergeStateStatus=CLEAN`, not merged |
| CI checks | yes (none configured) | `statusCheckRollup=[]`; `mergeStateStatus=CLEAN` means nothing is blocking |
| Issues on the repo | **no - disabled** | `gh repo view --json hasIssuesEnabled` -> `false`; `gh issue list` returns "the 'developer-unijaya/mylrmp2' repository has disabled issues" |
| Deployed / preview URL | no | No deploy in scope; project stays local/demo (see D6 ruling and TC-006) |
| Owner channels (email/messenger) | excluded by the owner | "GitHub only" |

The issue surface is a **conditional** surface, not a live one: the owner asked for
new issues, but the repo has issues turned off, so no issue can be opened today.
The spec therefore re-checks `hasIssuesEnabled` on every tick and only starts
polling `open` + `assigned` issues once the flag flips to `true`. Recorded here so
nobody later reads "no issues found" as "no issues exist".

## 4. Cadence, quiet hours, escalation

- **Cadence**: hourly, Monday-Friday, 09:00-18:00 +08. Outside that window the
  monitor does not poll and does not alert; the first tick of the next window
  sweeps the delta since the last seen state and reports it once. Nothing is lost,
  and the owner is not woken.
- **Quiet hours**: 18:00-09:00 +08 daily, plus all of Saturday and Sunday.
- **Escalation trigger** (report to [Leader] before any reply or action): any new
  review or review comment; PR moved to ready-for-review; new commits on the head
  branch; merged (report, then close the watch); closed without merge (escalate);
  merge conflict / blocked / dirty merge state (escalate); CI failure on the head
  commit (escalate). [Monitor] decides nothing - [Leader] decides and opens a task
  card when the item needs work.

## 5. Commission

- Watch spec (binding for [Monitor]): `projects/mylrmp/00-brief/watch-spec-mylrmp.md`
- Commissioned: [Monitor] role, backend hermes, node `workforce-win11`.
- Execution: hourly cron job `4a684a1e9695` ("mylrmp monitor - PR 796 watch"),
  `0 9-18 * * 1-5`, timezone `Asia/Kuala_Lumpur`, first fire 2026-12-08 16:00 +08,
  continuity on, delivery to the operator inbox. Each fire runs the [Monitor] role
  against the spec; see `11-monitor/` for the raw inbound and alert logs.
- Reports go [Monitor] -> [Leader] only. The owner is not contacted directly by
  [Monitor] and no inbound item is answered by [Monitor].
- Commission accepted and exercised: baseline tick ran 2026-12-08 15:30:57 +08 and
  wrote `11-monitor/2026-12-08-inbound.md`, `11-monitor/2026-12-08-alerts.md` and
  `11-monitor/watch-state.json`. Its read of PR #796 matched the spec baseline
  exactly (OPEN, draft, head `3a40ec1a`, MERGEABLE, CLEAN, 0 reviews, 0 comments),
  issues disabled, 0 alerts. Next tick 16:00 +08.

### 5.1 Rulings that came out of the commission

- **Subdir naming**: the launcher hands roles a `<role>-dir` path (here
  `projects/mylrmp/monitor-dir`). Team rules own `11-monitor` for Monitor and the
  spec section 7 names `11-monitor/`. Ruling: the numbered subdirectory is
  authoritative; `*-dir` launcher paths are context labels and nothing may be
  written there. No file was created under `monitor-dir`.
- **15:30:32 group line**: that line was the Leader's own commission dual-write,
  issued with the role flag set to `12-monitor` by mistake. It was removed from
  `log/cli/12-monitor_2026-12-08.log` and from the group mirror, and re-issued
  under `01-leader`; the Monitor's inbound note that calls it an "earlier partial
  Monitor attempt" should be read as this correction. There was exactly one
  baseline tick.
- **Nit to fix on the next tick**: `11-monitor/watch-state.json` records
  `"cadence": "... Europe/Kuala_Lumpur (Asia/Kuala_Lumpur, UTC+08)"` - the zone
  name is a typo. The authoritative cadence is cron `4a684a1e9695`
  (`0 9-18 * * 1-5`, `Asia/Kuala_Lumpur`) and spec section 4; [Monitor] corrects
  the field on its next run. Nothing reads that field programmatically.

## 6. Consequence for closure

This decision satisfies the closure gate: the owner answered YES and a watch spec
is on disk and commissioned. It does **not** close mylrmp by itself - PR #796 is
still draft and unmerged, and gates C1 (php test/lint), C2 (npm build) and C5
(rendered 390/480 px audit) remain named and unwaived (see TC-006).
