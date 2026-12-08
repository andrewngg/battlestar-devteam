# TC-007 - V1 asset commit + fast-forward to `irfan_dev`

Issued by [Leader] 2026-12-08 under decision D8
(`00-brief/D8-version-tracking-irfan-dev.md`). Owner: **[Git]** (remote), with
**[Dev]** re-running the build. Not a new feature round: no scope change, no design
change, no CSS change.

## Scope

Delivery tree: `C:\Users\Admin\work\mylrmp2` (clone), branch
`TC-001-003/gui-revamp` at `a93306ba5d58bfde4d8301f551add3cdc2828010`.

1. [Dev]: `npm run build` in the delivery clone (no source edits; if the build is not
   reproducible, stop and report - do not hand-edit `public/build`).
2. [Git]: commit the rebuilt `public/build` on `TC-001-003/gui-revamp`:
   `public/build/manifest.json` (currently modified: 1333 insertions / 1329
   deletions) plus `public/build/assets/` (currently 349 untracked files; only the
   manifest is tracked today, so the assets must be added). `public/build` is
   intentionally tracked - `.gitignore:17-21`, `deploy.sh:62-68` (step 10).
3. [Git]: push the task branch.
4. [Git]: `git fetch origin && git checkout irfan_dev && git merge --ff-only <task head> && git push origin irfan_dev`.
   No merge commit, no `--force`, no `--force-with-lease`, no rebase of `irfan_dev`.
5. [Git]: append the V1 row to D8 section 7 (or hand the SHA to [Leader] to append).
6. [Git]: if `irfan_dev` now equals the task-branch head, record PR #796 as
   **superseded** in `07-git/{date}-branch-merge-tag.log`. Do not close it.

## Acceptance

- `gh api repos/developer-unijaya/mylrmp2/branches/irfan_dev --jq .commit.sha`
  returns the task-branch head SHA.
- `git ls-tree -r irfan_dev public/build` lists `manifest.json` **and** the
  `assets/*` files, and the manifest matches the built assets.
- `git log --oneline irfan_dev -1` shows the version commit; there is no merge
  commit from a non-fast-forward merge.
- No force-push occurred (`gh api repos/.../branches/irfan_dev` unchanged history
  for the previously seen SHA `64c153fa`).
- Ship log line written; group status posted.

## Out of scope

Any CSS/Vue change, any new review round, closing or merging PR #796, tagging a
release, touching `main`.

## Escalation

Any divergence (`behind_by > 0`, `--ff-only` refusal, rejected push) -> stop, no
force, escalate to [Leader] within the 2h SLA; [Leader] rules before any further
push (D8 section 5).

**Due**: 2026-12-09 18:00 +08.
