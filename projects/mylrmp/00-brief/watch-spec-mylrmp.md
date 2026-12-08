# Watch spec - mylrmp handover follow-up ([Monitor])

Issued by [Leader] on 2026-12-08 under `handover_monitoring`. Decision record:
`00-brief/D7-handover-monitoring.md`. The owner answered YES; scope is **GitHub
only** (PR #796 + issues, when issues exist). [Monitor] watches exactly these
surfaces and adds none on its own.

## 1. Target

| Item | Value |
|---|---|
| Repo | `developer-unijaya/mylrmp2` (private) |
| PR | **#796** - "feat(ui): company and officer dashboard revamp (TC-001..TC-003)" |
| Head branch | `TC-001-003/gui-revamp` |
| Base branch | `irfan_dev` |
| URL | https://github.com/developer-unijaya/mylrmp2/pull/796 |
| Owner of the watch | [Leader] (`00-brief/`); [Monitor] writes only `11-monitor/` |
| Answering party | human project owner side |

## 2. Tool path and auth

- `gh` executable: `C:\Program Files\GitHub CLI\gh.exe`
  (bash form: `"/c/Program Files/GitHub CLI/gh.exe"`).
- Auth: OS keyring, account `andrewunijaya-ship-it`. Never print the token, never
  pass `--with-token`, never fall back to an env var. If `gh auth status` does not
  report that account logged in, that is an alert to [Leader] (auth-gap), not a
  silent skip.
- Read-only usage: `pr view`, `pr list`, `repo view`, `issue list`. **No** `pr
  edit`, `pr merge`, `gh api -X POST/PATCH/DELETE`, no `git push`, no comment, no
  review, no label. [Monitor] never acts on a PR.

## 3. Surfaces and the exact checks

Run all of these each tick; the whole tick is read-only.

### 3.1 PR #796 - state, draft, head, merge

```bash
GH="/c/Program Files/GitHub CLI/gh.exe"
"$GH" pr view 796 --repo developer-unijaya/mylrmp2 --json \
  number,state,isDraft,headRefOid,headRefName,baseRefName,reviewDecision,\
mergeable,mergeStateStatus,mergedAt,updatedAt,url
```

Watch for: `state` (OPEN/CLOSED/MERGED), `isDraft` (true->false = ready for
review), `headRefOid` (new commits), `reviewDecision` (APPROVED /
CHANGES_REQUESTED / REVIEW_REQUIRED / ""), `mergeable` and `mergeStateStatus`
(CLEAN / BLOCKED / DIRTY / BEHIND / UNSTABLE), `mergedAt`.

### 3.2 PR #796 - reviews and review comments

```bash
"$GH" pr view 796 --repo developer-unijaya/mylrmp2 --json reviews,comments
"$GH" pr view 796 --repo developer-unijaya/mylrmp2 --comments
```

`reviews[]` entries carry `id`, `author.login`, `state`, `submittedAt`.
`comments[]` entries carry `id`, `author.login`, `createdAt`, `body`.
Any entry whose `id` is not in `11-monitor/watch-state.json` is **new** and is an
escalation trigger (see 5). Body text is quoted verbatim in the inbound log,
shortened to 400 chars, never paraphrased into a decision.

### 3.3 Issues (conditional surface)

```bash
"$GH" repo view developer-unijaya/mylrmp2 --json hasIssuesEnabled
"$GH" issue list --repo developer-unijaya/mylrmp2 --state open \
  --json number,title,state,assignees,createdAt,updatedAt,url --limit 50
```

- Verified 2026-12-08: `hasIssuesEnabled=false` and `gh issue list` errors with
  "repository has disabled issues". While it is false, **skip** `issue list`
  (the error is expected, not an alert); record `issues: disabled` in the tick
  line and re-check the flag next tick.
- When it flips to `true`, the surface is live: report every open issue and every
  issue assigned to `andrewunijaya-ship-it` / the repo owner, and add new numbers
  to the state file. Also report the flip itself once - the owner asked for issues
  and should know the channel opened.

### 3.4 Not watched (explicitly out of scope)

No deploy/preview URL (none exists), no email, no WhatsApp/Telegram/Slack/Teams,
no owner tracker, no other repository, no other PR. If something outside this
list appears to matter, [Monitor] reports the observation to [Leader] and adds
nothing to the watch.

## 4. Cadence and quiet hours

| Window | Behaviour |
|---|---|
| Mon-Fri 09:00-18:00 +08 | poll every hour on the hour |
| Mon-Fri 18:00-09:00 +08 | quiet - no poll, no alert, no message |
| Sat + Sun (all day) | quiet - no poll, no alert, no message |

- Scheduler: cron `0 9-18 * * 1-5`, timezone `Asia/Kuala_Lumpur` (UTC+08, no DST).
  Job `4a684a1e9695` ("mylrmp monitor - PR 796 watch"), continuity on, delivery to
  the operator inbox. It runs the [Monitor] role against this spec once per hour
  inside the window; nothing fires outside it.
- "Otherwise queue" means: changes that land in a quiet window are not polled and
  not pushed; the first tick of the next window compares against
  `watch-state.json` and reports the whole delta in one message. No catch-up storm,
  no repeated alerts.
- If a tick cannot run (gh missing, auth expired, network), that is itself one
  alert to [Leader] with `channel=cron`, and the state file is **not** advanced -
  the next successful tick reports the accumulated delta once.

## 5. Escalation triggers -> [Leader]

| # | Trigger | Action |
|---|---|---|
| E1 | New review (`reviews[].id` unseen) | report immediately, `proposed action: ack` or `fix` per content |
| E2 | New review comment / conversation comment (`comments[].id` unseen) | report immediately, no reply |
| E3 | `isDraft` true -> false (ready for review) | report, `proposed action: escalate` (CR/QA gate decision is [Leader]'s) |
| E4 | `headRefOid` changed (new commits pushed) | report, name old/new SHA, `proposed action: fix` (re-review needed) |
| E5 | `state=MERGED` | report once, then **close the watch** (final message; cron job paused/removed, recorded in `00-brief/`) |
| E6 | `state=CLOSED` and `mergedAt` empty | escalate at once - the delivery was dropped without merge; [Leader] decides reopen vs abandon |
| E7 | `mergeable=CONFLICTING` / `mergeStateStatus=DIRTY` or `BLOCKED` | escalate - merge is blocked; name the blocking reason from the JSON |
| E8 | CI failure on the head commit (`statusCheckRollup` failing conclusion) | escalate, quote check name and conclusion |
| E9 | `hasIssuesEnabled` flipped to true | report once (channel opened), then watch issues per 3.3 |
| E10 | gh/auth/network failure at tick time | report `channel=cron`, `proposed action: escalate`; do not advance state |
| E11 | Anything outside the mapped surfaces that looks material | report as observation; no scope growth without a [Leader] card |

`proposed action:` is only a proposal - `none|ack|fix|escalate`. [Leader] owns the
decision and opens task cards; [Monitor] never replies to a reviewer, never edits
the PR, never pushes.

## 6. Report format (binding)

Every report, alert or status line goes to [Leader] in this shape:

```
[Monitor] -> [Leader] {time} {channel} {source} {summary} - proposed action: none|ack|fix|escalate.
```

- `time` - ISO-8601 with offset, e.g. `2026-12-08T16:00:12+08:00`.
- `channel` - `cron` (scheduled tick), `hub` (group message), or the inbound
  channel if one ever exists.
- `source` - `pr#796`, `pr#796/reviews`, `pr#796/comments`, `issues`,
  `repo/config`, `tooling`.
- `summary` - facts only: what changed, old -> new, author and id where relevant.
  No speculation, no root cause, no recommendation framed as a decision.
- Dual-write every line: CLI (`projects/mylrmp/log/cli/12-monitor_{date}.log`),
  hub group `battlestar-devteam`, and the artifact files below. A line is not
  delivered until all three succeed; a hub 404 queues and is retried next turn.

## 7. Files [Monitor] owns

| Path | Content |
|---|---|
| `projects/mylrmp/11-monitor/{date}-inbound.md` | raw inbound items, one block per item: time, source, author, id, verbatim body (<=400 chars), link |
| `projects/mylrmp/11-monitor/{date}-alerts.md` | alerts raised that day: trigger id (E1..E11), time, state before/after, proposed action |
| `projects/mylrmp/11-monitor/watch-state.json` | last seen `headRefOid`, `state`, `isDraft`, `mergeStateStatus`, seen review ids, seen comment ids, seen issue numbers, `hasIssuesEnabled`, `last_ok_tick` |

`watch-state.json` is the dedupe ledger: an item is reported **once**, on the tick
that first sees its id. Re-reading it must be idempotent - same state in, zero
messages out.

Baseline (2026-12-08 15:29 +08, to be written by the commissioned run):
`state=OPEN`, `isDraft=true`, `headRefOid=3a40ec1ab4a87cc6914f39b44758f743ade0558e`,
`reviewDecision=""`, `reviews=0`, `comments=0`, `mergeable=MERGEABLE`,
`mergeStateStatus=CLEAN`, `hasIssuesEnabled=false`. Baseline itself is **not** an
alert - it is written to `11-monitor/2026-12-08-inbound.md` as the opening frame.

## 8. Close-watch condition

The watch closes only on `state=MERGED` (E5) or on a recorded [Leader] decision
(the owner withdraws, or the PR is abandoned). On close: final report line, raw log
kept, cron job paused and the pause recorded in `00-brief/D7-handover-monitoring.md`.
Silence is never a close condition.
