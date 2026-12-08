# D8 - Version tracking: every fixed version on `irfan_dev`

Decision recorded by [Leader] on 2026-12-08 under "Version tracking"
(config/team-rules.md) on owner instruction. **Supersedes nothing**; it adds a new
rule to the mylrmp engagement. D7 (handover monitoring) stands, amended only by the
new watch surface described in section 6.

## 1. Owner instruction (verbatim intent)

Every fixed version of `mylrmp2` must be committed and pushed to the tracking
branch `irfan_dev` (https://github.com/developer-unijaya/mylrmp2/tree/irfan_dev) so
the **branch history is the version record**. The task branch
`TC-001-003/gui-revamp` is fast-forwarded into `irfan_dev` after each verified round.
No force-push. Divergence = stop and escalate.

## 2. Verified state at decision time

Checked 2026-12-08 with `gh` 2.106.1, account `andrewunijaya-ship-it` (keyring).

| Item | Value |
|---|---|
| Repo | `developer-unijaya/mylrmp2` (private) |
| Tracking branch | `irfan_dev` |
| `irfan_dev` head | `64c153fadacfe6e0bb6de9cf4b606e2181cf2ac3` - "Merge pull request #794 from developer-unijaya/feat/super-admin-satu-klik" |
| Task branch | `TC-001-003/gui-revamp`, head `a93306ba5d58bfde4d8301f551add3cdc2828010` |
| PR #796 | OPEN, draft, base `irfan_dev`, `mergeStateStatus=CLEAN`, head = task-branch head |
| Compare `irfan_dev...task` | `status=ahead`, `ahead_by=4`, `behind_by=0`, 7 files changed |
| Fast-forward possible? | **yes** - `irfan_dev` is an ancestor of the task-branch head (`git merge-base --is-ancestor` = true, `behind_by=0`) |

The ordering matters: `irfan_dev` is the PR's base branch, so the fast-forward is a
pure fast-forward, not a merge, and it needs no PR.

## 3. The rule

1. **One verified round = one version commit.** After CR approval and QA sign-off
   for a round, the round's commits are on the task branch `TC-001-003/gui-revamp`
   (or its successor branch for a later card) and pushed to the fork/upstream as the
   team already does.
2. **Fast-forward into `irfan_dev`.** [Git] (or [DevOps]) then:

   ```bash
   git fetch origin
   git checkout irfan_dev
   git merge --ff-only <verified-task-branch-head>
   git push origin irfan_dev
   ```

   `--ff-only` is mandatory. A merge commit on `irfan_dev` is **not** a version
   record and is not permitted for this decision.
3. **No force-push, no history rewrite.** `git push --force`, `--force-with-lease`,
   rebase of a pushed `irfan_dev`, and `git reset` on the remote branch are all
   forbidden. If the push is rejected non-fast-forward, the branch has diverged:
   stop, do not retry with force, and escalate to [Leader] (section 5).
4. **The branch history is the version record.** Each new commit on `irfan_dev` is a
   numbered version (V1, V2, ...). [Leader] records the version ledger in section 7
   of this file: version, SHA, date, round/card, PR state at the time. [Git]'s ship
   log under `07-git/` remains the operational record; this table is the index.
5. **Who executes.** Only [Git] and [DevOps] touch the remote (team rules). [Leader]
   authorises the fast-forward per verified round and records it; [Leader] never
   pushes.

## 4. `public/build` is intentionally tracked - rebuilt assets ship with each version

`public/build` is **not** build output that can be ignored in this repo. Verified:

- `.gitignore` lines 17-21: the `/public/build` ignore line is **commented out** with
  the note that the directory is intentionally tracked because the Hostinger shared
  host has no Node; the instruction is to rebuild locally and
  `git add -f public/build` whenever front-end assets change, otherwise the manifest
  goes stale and Vite throws "Unable to locate file in Vite manifest:
  resources/js/app.ts".
- `deploy.sh` consumes it: the front-end build step (numbered **step 10** at
  `deploy.sh:62-68` - the owner's "step 9" is off by one in the current file; step 9
  is the SRS/SDS material copy) runs `npm run build` when npm exists and otherwise
  falls back to the committed `public/build`.

Consequences, binding for every version commit:

- A round that changes `resources/js/`, `resources/css/` or `vite.config.*` must
  have `npm run build` re-run **before** the version commit, and the rebuilt
  `public/build/manifest.json` **and** the `public/build/assets/*` files are part of
  that commit. Assets are not an afterthought and are not left in the working tree.
- A version commit without a matching rebuilt manifest is not shippable to
  Hostinger and is rejected at review.

### 4.1 Open asset gap found while writing this decision

The task-branch head `a93306ba` tracks **only** `public/build/manifest.json` - the
asset files are absent from the commit:

```
git ls-tree -r origin/TC-001-003/gui-revamp --name-only public/build
-> public/build/manifest.json   (1 file)
```

and in the delivery clone (`C:\Users\Admin\work\mylrmp2`, at `a93306ba`) a rebuild
is sitting uncommitted: `public/build/manifest.json` modified (1333 insertions /
1329 deletions) and `public/build/assets/` untracked (349 files).

Therefore V1 is **not** fast-forwardable yet: `a93306ba` is deployable only after a
commit that adds the rebuilt manifest and assets on the task branch. [Leader] opens
that as a card for the verified round (see section 8); [Git] does the commit, not
[Leader] and not this note.

## 5. Divergence = stop and escalate

Stop conditions, any one of which halts the fast-forward:

- `git merge --ff-only` refuses (the task head is not a descendant of `irfan_dev`);
- the push is rejected `non-fast-forward`;
- `irfan_dev` contains commits not in the task branch (`behind_by > 0`) - someone
  else moved the tracking branch.

On a stop: no force-push, no rebase of `irfan_dev`, no reset. [Leader] escalates in
the group within the 2h escalation SLA, records the ruling in `00-brief/`, and
decides between (a) rebasing the task branch onto the new `irfan_dev` head and
re-verifying (default), or (b) abandoning the round. The decision is written before
any push resumes.

## 6. Effect on PR #796 and on the watch

Once `irfan_dev` reaches the task-branch head, PR #796 compares nothing
(`base == head` content). Rules:

- [Monitor] reports it as **superseded**; it does **not** close the PR and does not
  call it merged. The PR is the human's to close.
- [Git] records the PR state as superseded in `07-git/{date}-branch-merge-tag.log`
  and the owner is told before anything is closed.
- The draft PR stays the review surface only while it still shows a diff.

Watch-spec amendment (same date, rev 2): `00-brief/watch-spec-mylrmp.md` gains the
`irfan_dev` head as a watched surface (section 3.5) with triggers E12 (new commit on
`irfan_dev` = new version), E13 (PR superseded - report, do not close) and E14
(`irfan_dev` diverged / force-push detected - escalate).

## 7. Version ledger

| Ver | SHA on `irfan_dev` | Date (UTC+08) | Round / card | Content | PR #796 at the time |
|---|---|---|---|---|---|
| V0 | `64c153fadacfe6e0bb6de9cf4b606e2181cf2ac3` | pre-2026-12-08 | PR #794 merge (baseline) | super-admin one-click prototype | n/a |
| V1 | - pending - | - | TC-001..TC-003 + TC-004/TC-005 fix rounds (head `a93306ba`) | dashboard/sidebar revamp, 7 files + rebuilt `public/build` | OPEN, draft, compares 4 commits / 7 files |

V1 is blocked on the asset commit in 4.1, not on approval: CR and QA verdicts for the
round are already recorded (`04-cr/`, `05-qa/`).

## 8. Cards this decision creates

- **TC-007 (V1 asset commit + fast-forward)** - card on disk:
  `00-brief/TC-007-v1-asset-commit-ff.md`. Owner [Git] (commit/push) with [Dev]
  re-running `npm run build` in `C:\Users\Admin\work\mylrmp2`; scope = rebuild,
  commit `public/build` on `TC-001-003/gui-revamp`, push, `git merge --ff-only` into
  `irfan_dev`, push `irfan_dev`, write the V1 row into section 7, mark PR #796
  superseded if the branch heads match. Acceptance = `gh api
  repos/developer-unijaya/mylrmp2/branches/irfan_dev --jq .commit.sha` returns the
  task-branch SHA, `git ls-tree -r irfan_dev public/build` lists the manifest and the
  assets, and no force-push was used. Escalation on any divergence per section 5.

## 9. Verification of this record

- `gh api repos/developer-unijaya/mylrmp2/branches/irfan_dev --jq '.commit.sha'`
  returned `64c153fadacfe6e0bb6de9cf4b606e2181cf2ac3` at 2026-12-08 (decision time).
- `gh pr view 796 --repo developer-unijaya/mylrmp2 --json state,isDraft,headRefOid`
  returned `OPEN`, `true`, `a93306ba...`.
- `git ls-files public/build` in the delivery clone listed `manifest.json` only; the
  349 asset files are untracked locally (section 4.1).
