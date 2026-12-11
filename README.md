# BattleStar DevTeam

A 12-role delivery team that runs on opencode + hermes and coordinates through
BattleStar Hub. Work is organized **one directory per project**, not per role.
Everything in this repo is in **English** (translator *outputs* are the only
exception).

## Roles

| # | Role | Backend | Writes to |
|---|------|---------|-----------|
| 01 | Leader `[Leader]` | hermes | `projects/{slug}/00-brief/` |
| 02 | Spec `[Spec]` | hermes | `projects/{slug}/01-spec/` |
| 03 | Translator MS `[Trans-MS]` | hermes | `projects/{slug}/08-trans-ms/` |
| 04 | Translator EN `[Trans-EN]` | hermes | `projects/{slug}/09-trans-en/` |
| 05 | Translator ZH `[Trans-ZH]` | hermes | `projects/{slug}/10-trans-zh/` |
| 06 | Design `[Design]` | opencode | `projects/{slug}/02-design/` |
| 07 | Dev `[Dev]` | opencode | `projects/{slug}/03-dev/` |
| 08 | Code Review `[CR]` | hermes | `projects/{slug}/04-cr/` |
| 09 | QA `[QA]` | hermes | `projects/{slug}/05-qa/` |
| 10 | DevOps `[DevOps]` | opencode | `projects/{slug}/06-devops/` |
| 11 | Git `[Git]` | opencode | `projects/{slug}/07-git/` |
| 12 | Monitor `[Monitor]` | hermes | `projects/{slug}/11-monitor/` |

## Three-step onboarding

1. **Clone + install**

   ```powershell
   git clone <this-repo> battlestar-devteam
   cd battlestar-devteam
   .\install.ps1
   ```

2. **Join the Hub group** — set the join code in `config/hub.yaml`
   (`hub.join_code`) and confirm `hub.group_id`. Each machine gets one
   `node.identity` in the same file.

3. **Start the role you own** — e.g. Dev:

   ```powershell
   .\scripts\new-project.ps1 -Slug fsi-apk
   # then launch opencode with config/agents/07-dev.yaml
   ```

## Project layout

```
projects/{slug}/
├── 00-brief/      01-spec/       02-design/    03-dev/
├── 04-cr/         05-qa/         06-devops/    07-git/
├── 08-trans-ms/   09-trans-en/   10-trans-zh/  11-monitor/
└── log/
    ├── cli/   NN-{role}_{date}.log
    └── hub/   {date}_group.log
```

The Leader creates the project directory when the first task card is issued.
Every other role writes **only** into its own numbered subdirectory.

## Delivery rules

- **Language**: all inter-agent messages, task cards, PR descriptions, review
  comments, commit messages, CI logs and group-chat posts are in English.
  Translators write *files* in their target language and keep hand-off notes in
  English. See `config/team-rules.md`.
- **Dual-write**: every deliverable lands in three places at once — CLI stdout
  (and the CLI transcript under `log/cli/`), the Hub group chat (mirrored under
  `log/hub/`), and the project directory.
- **Isolation**: cross-role reads are fine; cross-role writes are forbidden
  (the Git agent commits on behalf of everyone).
- **Escalation**: blocked more than 2 hours → group post + CLI alert → Leader
  arbitrates.

## GitHub

The two repo-touching roles ([Git], [DevOps]) work GitHub through the `gh` CLI;
`config/github.yaml` holds the account, fork/upstream and PR policy.

```powershell
.\scripts\gh-doctor.ps1                                   # preflight: auth, identity, access
.\scripts\gh-ship.ps1 -Branch T-014/offline-cache -Title "feat(cache): offline reads" -Project fsi-apk
```

`gh-ship.ps1` pushes the task branch, opens a draft PR against the base branch,
verifies it from the API, writes the `07-git/{date}-branch-merge-tag.log`
artefact and dual-writes the line. Default model is fork-and-PR; a human merges.
Hard rules are in `config/team-rules.md` ("Git and GitHub").

Project code ships to the **project's** repository, resolved per project from
`config/github.yaml`:

```yaml
projects:
  mylrmp_repo: developer-unijaya/mylrmp2
  mylrmp_base_branch: irfan_dev
  mylrmp_workdir: C:/Users/Admin/work/mylrmp2
  mylrmp_model: direct
```

```powershell
.\scripts\gh-doctor.ps1 -Project mylrmp
.\scripts\gh-ship.ps1 -Project mylrmp -Branch TC-001-003/gui-revamp -Title "feat(ui): company dashboard revamp"
```

The team repo only receives artefacts; code changes never land here.

## Validate

```powershell
.\scripts\validate.ps1
```

Checks the agent set, required YAML keys, language policy and template layout.
Runs once and exits; no services are started.
