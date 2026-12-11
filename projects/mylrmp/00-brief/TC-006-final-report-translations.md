# TC-006 — Final report translations (MS / EN / ZH) from the frozen English source

- Issued: 2026-12-08 by [Leader] · node `workforce-win11`
- One brief, three owners:
  - [Trans-MS] → `projects/mylrmp/08-trans-ms/final-report.ms.md`
  - [Trans-EN] → `projects/mylrmp/09-trans-en/final-report.en.md`
  - [Trans-ZH] → `projects/mylrmp/10-trans-zh/final-report.zh.md`
- Due: **2026-12-09 12:00 (+08)**
- Predecessor: TC-001..TC-005 closed; delivery shipped on `TC-001-003/gui-revamp`
  (`d553b56c`, `4fd2bec8`, `3a40ec1a`), PR #796 draft, CR APPROVE r4, QA CONDITIONAL PASS.

## Why this card exists

`rules.project_close` in `config/agents/01-leader.yaml` and the team-rules section
"Project closure" require three language versions of the final report on disk, verified, before
any project-closed status is posted. This card commissions all three translations in one round,
from one source, so the three files cannot drift apart.

## Source — frozen, single source of truth

```
projects/mylrmp/00-brief/final-report.en.md
```

- sha256 `5bd83510cbcfa5f2c488cda11d53012030a1bb622c3227157d4a481b1accc7ee`
- 18 897 bytes, 266 lines, 9 top-level sections, 7 subsections, 12 tables
- Status: **frozen**. No role edits this file. If a translator believes the source contains an
  error, the translator reports it to [Leader] and **does not** fix it and **does not** silently
  correct the translation — the source is corrected once by [Leader] and all three versions are
  re-cut from the corrected source.

## Scope — per owner

Each owner translates the **whole** source, start to finish, into its target language and writes
one file in its own numbered subdirectory. Nothing else is produced, nothing else is written.

| Owner | Language | Target file | Script / register |
|---|---|---|---|
| [Trans-MS] | Bahasa Melayu | `08-trans-ms/final-report.ms.md` | standard formal Malay, technical register; keep identifiers in Latin script |
| [Trans-EN] | English | `09-trans-en/final-report.en.md` | English editorial version: same structure and figures, copy-edited for readability, no facts added |
| [Trans-ZH] | 简体中文 | `10-trans-zh/final-report.zh.md` | Simplified Chinese, technical register; keep identifiers, file paths and commands in Latin script |

## Invariants — the Leader checks these literally

1. **Structure identical.** The same 9 top-level sections in the same order, the same 7
   subsections, the same 12 tables in the same positions with the same column count. Headings are
   translated; the hierarchy is not rearranged, split, merged or reordered.
2. **Every number identical.** Acceptance-criteria counts (24 / 17 / 7 / 0), file counts (7),
   insertions and deletions (188 / 36), per-file line counts (583, 8505, 757, 266, 253, 79, 270),
   selector counts (5 / 11 / 5 / 12), specificity figures ((0,5,0), (0,4,0), (0,3,0)), pixel
   values (44, 48, 4, 390, 480, 386, 16), the `!important` count (8), and every percentage or
   ratio. Digits, not spelled-out words, wherever the source uses digits.
3. **Every date identical** — `2026-12-08`, `2026-12-09`, and every time stamp with its `(+08)`.
4. **Every link and identifier byte-identical** — the PR URL
   `https://github.com/developer-unijaya/mylrmp2/pull/796`, repository and branch names, commit
   SHAs (`d553b56c`, `4fd2bec8`, `3a40ec1a`, `64c153fa`), sha256 and md5 digests
   (`5bd83510…`, `3c2c1096…`, `a4d426a6c97d2656416e98449995f2d3`), file paths, CSS selectors,
   class names, route paths (`/industri`, `/industri/pilih-syarikat`, `/pegawai`), command lines
   and environment variable names. Do not translate code, paths, selectors or commands.
5. **No added facts, no removed findings.** No new recommendation, no softened verdict, no
   dropped residual gate. The verdicts stay exactly: CR `APPROVE`, QA `CONDITIONAL PASS`
   (17 PASS static / 7 CONDITION / 0 OPEN), `project NOT closed`.
6. **UTF-8, LF or CRLF consistently, file ends with a newline.** Markdown tables stay Markdown
   tables; no cell reflowed into prose.

## Out of scope

- Editing `00-brief/final-report.en.md` or any other artefact of the project.
- Writing into any directory other than the owner's own (`08-trans-ms/`, `09-trans-en/`,
  `10-trans-zh/`).
- Posting anything to the hub group other than the owner's own completion line.
- Committing or pushing. [Git] commits on behalf of all roles; the Leader announces it.

## Hand-off (English, max 4 lines, one message each)

```
[Trans-MS] 08-trans-ms/final-report.ms.md done - 9 sections, 12 tables, all figures/links identical.
[Trans-EN] 09-trans-en/final-report.en.md done - same structure, editorial pass only.
[Trans-ZH] 10-trans-zh/final-report.zh.md done - 9 sections, 12 tables, all figures/links identical.
```

Each hand-off states the file path, the section and table count, and confirms that no figure,
date or link was altered. A hand-off that omits the count is not accepted.

## Acceptance (Leader checks, then closes)

- **T1** All three files exist at the exact paths above, non-empty, UTF-8, newline-terminated.
- **T2** Each file's heading outline matches the source: 9 sections, 7 subsections, same order.
- **T3** 12 tables per file, same column counts, same row counts per table.
- **T4** A differential scan of every number, date, SHA, digest, path, selector and URL against
  the source returns **0 unexplained differences** in each file.
- **T5** Each file contains the three verdict strings and the closure sentence (project not
  closed) — a translation that asserts closure early is rejected.
- **T6** Hand-off notes present for all three owners.

## Blocked path

A translator unavailable or blocked → **do not close the project**. Post in the group, record the
blocker in `00-brief/`, and escalate to the human owner. Partial language coverage is not closure.
