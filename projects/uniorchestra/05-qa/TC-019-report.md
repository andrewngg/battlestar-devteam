# UniOrchestra - TC-019 QA sign-off report (final build)

`TC-019F` · [QA] · 2026-12-10 · target `C:/Users/Admin/work/uniorchestra` @ `2128d519bb302fb676d2c065b74b1f20f7bd78de`, read-only

## Verdict

**QA GATE ON THE DELIVERED ROWS: PASSED - 3/3 clean runs on build `2128d51`.** Delivered scope per Leader ruling D13: 67/67 PASS, 0 FAIL, 0 CONDITION; 47 rows OPEN (out of delivered scope).

**QA SIGN-OFF FOR THE DEFINITION OF DONE: NOT GRANTED on `2128d51`.** CR round 4
(`04-cr/2026-12-10-code-review-r4.md`) returns **CHANGES REQUIRED** on this same sha with
1 blocker (B4-1: a foreign team's stale lease refuses another team's heartbeat and stops its
own CI leases from being extended). QA reproduced that blocker independently - it is not
taken from the CR text - and it sits in lease-revival behaviour that **no row of the 114-row
matrix covers**, so the 67/67 below says nothing about it. DoD needs a CR approval; there is
none for this sha.

| Run | Report | Build | Suite observed | Delivered PASS | FAIL | CONDITION | OPEN | Verdict |
|---|---|---|---|---:|---:|---:|---:|---|
| r1 | `05-qa/2026-12-10-final-report-r1.md` | `2128d51` | 399 passed, 1 warning in 22.43s | 67 | 0 | 0 | 47 | CLEAN |
| r2 | `05-qa/2026-12-10-final-report-r2.md` | `2128d51` | 399 passed, 1 warning in 31.40s | 67 | 0 | 0 | 47 | CLEAN |
| r3 | `05-qa/2026-12-10-final-report-r3.md` | `2128d51` | 399 passed, 1 warning in 32.92s | 67 | 0 | 0 | 47 | CLEAN |

Per-AC tables (§3), the open-scope list (§5), the gates this host cannot run (§6) and the
findings (§7) are in each run report; this file is the index, not a second set of numbers.

## Which sha this sign-off covers

- **`2128d519bb302fb676d2c065b74b1f20f7bd78de`** only (`2026-12-10T17:18:51+08:00 TC-018H: revive stale leases and surface renew failures`) - the three runs above.
- The earlier `b6e938e` sequence (`report-r1..r3`) is **superseded**: TC-018H moved the tree to
  `2128d51` and changed lease/token behaviour that is inside the delivered scope. Those reports
  stay on disk as the historical record of that build; they are not evidence for this one.

| Superseded run | Report | Build | Suite observed | Verdict at that build |
|---|---|---|---|---|
| r1 | `05-qa/2026-12-10-report-r1.md` | `b6e938e` | 395 passed, 1 warning in 25.14s | CLEAN (superseded) |
| r2 | `05-qa/2026-12-10-report-r2.md` | `b6e938e` | 395 passed, 1 warning in 33.14s | CLEAN (superseded) |
| r3 | `05-qa/2026-12-10-report-r3.md` | `b6e938e` | 395 passed, 1 warning in 31.96s | CLEAN (superseded) |

## What is signed

- Build `2128d519bb302fb676d2c065b74b1f20f7bd78de` (`2026-12-10T17:18:51+08:00 TC-018H: revive stale leases and surface renew failures`) on `main`;
  `origin/main` = `2128d519bb302fb676d2c065b74b1f20f7bd78de`; `git status --porcelain` empty: True.
- Full suite observed by QA: r1: 399 passed, 1 warning in 22.43s; r2: 399 passed, 1 warning in 31.40s; r3: 399 passed, 1 warning in 32.92s - each run executed the suite itself.
- 67/67 delivered rows PASS in **each of the three runs**, with every
  check re-executed per run (r1: 115 files, r2: 115 files, r3: 115 files); the PASS set is identical across the runs.
- 47 `NOT_IMPLEMENTED` rows are `OPEN` scope under D13 - listed in each report, never `PASS`,
  never `FAIL`, and not counted as a condition.
- The three documentary defects below (DD-1..DD-3) do not change a row verdict; they are carried
  open, not fixed. QA does not edit the matrix or the gap register.

## What is NOT signed

- **CR approval for this sha: does not exist.** `2026-12-10-code-review-r4.md` (17:25) reviews
  `b6e938e..2128d51` and returns CHANGES REQUIRED - 1 BLOCKER / 0 new MAJOR / 5 new NIT. It
  closes both round-3 conditions and states that `2128d51` is *not* the sha it would approve
  for QA sign-off.
- **The blocker, reproduced by QA** (`harness/probe_b4_1.py` -> `evidence/blocker-b4-1/`):
  `orca/server.py:866-871` raises the foreign-heartbeat `409` inside the per-job loop, so a live
  team B gets `409` for as long as any other team's lease is stale; when the stale job is
  iterated first, team B's own active lease is not extended (frozen `expires_at`), and the
  refusal repeats. The `409` also updates team B's `last_heartbeat`, so it does not "change
  nothing".
- **No AC row covers lease revival / renew failure / foreign-heartbeat refusal.** The matrix
  predates that commit (CR M-N10, open four rounds). Those behaviours are exercised only by
  `tests/test_tc018h_orca.py` and `tests/test_docs_no_secrets.py` inside the full suite.
- **The eight gates not run** are listed in §6 of every run report (GitLab write path, real webhook
  delivery, TLS/proxy, Postgres concurrency, browser JS/geometry, real model
  calls, wall-clock calendar behaviour, load). None is implied passed.
- **`AC-P2-06` - matrix vs owner decision (open documentary defect).** Matrix says `PARTIAL`;
  `00-brief/decisions-owner-2026-12-10.md` OD-3 says the row "stays OPEN until a second distinct
  model id is configured ... recorded as a debt, not a pass". Graded `PARTIAL` under D13.
  If the Leader adopts OD-3's reading the delivered scope becomes 66 rows and this row moves
  to `OPEN`. QA has not edited the matrix.
- **`AC-P6-01` - evidence text names invariants that do not exist (open documentary defect).**
  The row says "only I14/L7/L8 of the 12 run"; the measured registry is 16 entries, 7
  executable (`I-A`..`I-G`) and 9 `NOT_APPLICABLE` (`L9`, `L10`, `L11`, `I2`, `I3`, `I4`, `I5`,
  `I9`, `I17`). Counts right, labels wrong. Graded `PASS` on the measurement; label not fixed.
- **`00-brief/gap-register.md` header is stale** - it reads `code 15311da · tests 125 passed`,
  15 commits and 274 tests behind this sha. Not fixed by QA.

## Open documentary defects (carried from the earlier index)

| Id | Item | State |
|---|---|---|
| DD-1 | `AC-P2-06`: matrix `PARTIAL` vs owner OD-3 "stays OPEN" | **OPEN** - needs a Leader ruling; graded `PARTIAL` meanwhile |
| DD-2 | `AC-P6-01`: evidence cites `I14/L7/L8`, absent from the registry | **OPEN** - matrix text is wrong; measurement recorded in every run |
| DD-3 | `gap-register.md` header `15311da / 125 passed` | **OPEN** - 15 commits / 274 tests stale |

## Evidence

| Path | Content |
|---|---|
| `05-qa/evidence/final-r1/` | 114 row logs + `000-build-and-suite.log` + `results.json` for run 1 |
| `05-qa/evidence/final-r2/` | the same, executed again for run 2 |
| `05-qa/evidence/final-r3/` | the same, executed again for run 3 |
| `05-qa/evidence/final-r{1,2,3}-stdout.txt` | the runner's stdout for each run |
| `05-qa/evidence/blocker-b4-1/probe_b4_1.log` | the B4-1 reproduction, both job orders |
| `05-qa/harness/` | `rows.py` (114 checks), `runner.py`, `exec_checks.py`, `run_one.py`, `probe_b4_1.py` |

Re-run one run (rebuilds the whole run, not a copy):

```bash
cd C:/Users/Admin/battlestar-devteam/projects/uniorchestra/05-qa
C:/Users/Admin/work/uniorchestra/.venv/Scripts/python.exe harness/runner.py \
    --run final-r1 --repo C:/Users/Admin/work/uniorchestra --out evidence/final-r1
```

Re-run one row, or the blocker probe:

```bash
C:/Users/Admin/work/uniorchestra/.venv/Scripts/python.exe harness/run_one.py AC-P4-14 --repo C:/Users/Admin/work/uniorchestra
C:/Users/Admin/work/uniorchestra/.venv/Scripts/python.exe harness/probe_b4_1.py
```

## Hand-off to [DevOps]

Pass/fail per acceptance criterion: §3 of each run report (114 rows, 67 graded).
**Do not deploy this build.** The QA row gate is met, the release gate is not: CR returns
CHANGES REQUIRED on `2128d51` (B4-1, blocker) and the defect is in a path the matrix does not
cover. Next step is a fix commit plus a CR round 5, then a fresh r1..r3 on that build - this
sequence does not carry over to a new sha.
