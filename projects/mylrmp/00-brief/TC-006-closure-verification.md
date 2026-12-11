# TC-006 closure verification — three language versions of the final report

- Verified: 2026-12-08 by [Leader] · node `workforce-win11` (+08)
- Task card: `00-brief/TC-006-final-report-translations.md`
- Frozen source: `00-brief/final-report.en.md` — sha256
  `5bd83510cbcfa5f2c488cda11d53012030a1bb622c3227157d4a481b1accc7ee`, 18 897 B, 266 lines.
  Re-hashed at verification time and before/after each read: unchanged, 0 bytes of drift.
- Method: independent re-derivation on this node (sha256sum, heading parse, per-table row and column
  count, numeric-token multiset diff, hex-token and URL comparison, code-span coverage). The
  translator hand-off tables were **not** taken as evidence; every figure below was measured again
  from the files on disk.

## Verdict: PASS — all three files verified complete and mutually consistent. Project closed.

| # | Path | sha256 | Bytes | Lines | Verdict |
|---|---|---|---|---|---|
| 1 | `projects/mylrmp/08-trans-ms/final-report.ms.md` | `794609ccd23d8de21fbd5af6ccb20947740c1a9a04e59c1dd4c2a35226a8971b` | 20 314 | 273 | PASS |
| 2 | `projects/mylrmp/09-trans-en/final-report.en.md` | `70a76692316e7e38778ec0b2c0ebed843775b70f84542befcfd8c72991da5dfc` | 19 193 | 268 | PASS |
| 3 | `projects/mylrmp/10-trans-zh/final-report.zh.md` | `c15fad327a3744c7bce14faa3ca28d1037cd6a5e94692d9727cdaba5c0db300c` | 19 661 | 256 | PASS |

## Checks run (task-card acceptance T1–T6)

| Check | What was measured | Source | MS | EN | ZH | Result |
|---|---|---|---|---|---|---|
| **T1** exists, non-empty, UTF-8, LF, newline-terminated | byte inspection: BOM, CR count, final byte, iconv round-trip | 18 897 B, 0 CR, `0a`, no BOM | 20 314 B, 0 CR, `0a`, no BOM | 19 193 B, 0 CR, `0a`, no BOM | 19 661 B, 0 CR, `0a`, no BOM | PASS ×3 |
| **T2** heading outline | heading parse, level + order: 1 × h1, 9 × h2, 7 × h3 | 17 headings | 17, same order | 17, same order | 17, same order | PASS ×3 |
| **T3** tables | per-table row count and column count, table by table (12 tables) | rows 5/9/5/5/10/6/6/5/10/10/5/13; 89 table lines, 12 separators | identical | identical | identical | PASS ×3 |
| **T4** differential scan | numeric-token multiset (digits with separators), 8-hex tokens, URLs, inline code spans | 17 distinct 8-hex tokens, 1 URL, 153 distinct code spans | numeric multiset diff empty; 17 hex tokens identical; 1 URL identical; 153/153 spans present | same | same | PASS ×3, 0 unexplained differences |
| **T5** verdicts and closure sentence | string search | `APPROVE` ×1, `CONDITIONAL PASS` ×1, `not closed` | ×1 / ×1 / `tidak ditutup (project not closed)` | ×1 / ×1 / `not closed` | ×1 / ×1 / `尚未关闭（not closed）` | PASS ×3 |
| **T6** hand-off notes | file presence | — | `08-trans-ms/TC-006-handoff.en.md` | `09-trans-en/TC-006-handoff.en.md` | `10-trans-zh/TC-006-handoff.en.md` | PASS |

## Structure and figures pin-checked in all three files

- **9 top-level sections** — 1 Scope, 2 Delivered change set, 3 Decisions and rulings, 4 Review and
  QA verdicts, 5 Ship state, 6 Risks and recorded side effects, 7 What a CI or browser host must
  still run, 8 Closure status, 9 Artefact index — same order in all four files.
- **7 subsections** — 2.1, 3.1, 3.2, 3.3, 4.1, 4.2, 4.3 — same level, same order.
- **12 tables**, same positions, same row counts (3/7/3/3/8/4/4/3/8/8/3/11 body rows) and same
  column counts (5/5/3/3/3/5/5/4/2/3/2/2) per table.
- **Ship state figures identical in all three**: branch `TC-001-003/gui-revamp` @ `3a40ec1a`
  (×2 occurrences), `4fd2bec8`, `d553b56c`, base `irfan_dev` @ `64c153fa` (×3), PR
  [#796](https://github.com/developer-unijaya/mylrmp2/pull/796) — OPEN, draft, 7 changed files,
  +188 / −36, commits in order `d553b56c` → `4fd2bec8` → `3a40ec1a`, `gh-doctor` 13/13.
- **7-file change set** — the section 2 table with all 7 paths, line counts (583, 8505, 757, 266,
  253, 79, 270), SHA-256 prefixes (`d2bdf0cf`, `567a07dc`, `43a65e8e`, `e7ca0ae1`, `77f8d6b0`,
  `62ad6ee2`, `fdfb24a5`) and per-file insertions (46 / 49 / 59 / 6 / 19 / 33 / 12) present and
  identical in all three.
- **QA and CR figures** — 24 / 17 / 7 / 0 acceptance criteria, selector coverage 5 / 11 / 5 / 12,
  specificity (0,5,0) / (0,4,0) / (0,3,0), digests `3c2c1096…` and
  `a4d426a6c97d2656416e98449995f2d3`, 27735 B — identical multisets, no missing or extra token.
- **Dates** — `2026-12-08` ×5 in every file; no date differs.
- **Links** — exactly one URL per file and it is the same URL.

## Deviations examined and accepted (no action)

1. **Divergent wrap points.** The MS and ZH files wrap prose differently, so one source code span
   (`… Aplikasi Mudah Alih (external)` run) is not byte-contiguous with the source. Both files carry
   the same content — `Aplikasi Mudah Alih (external)` and `sr-only` ×2 each. Not a defect.
2. **Self-referential opening bullet.** The source says of itself that it "is the frozen English
   source for the three translated versions". The EN deliverable reads "the English edition of the
   frozen source report" and the ZH file names the source as the origin. The fact (frozen, not
   edited after issuance) is preserved; no claim added. Accepted — the sentence would be false if
   copied verbatim into a derivative.
3. **Section 8 of every version states the project is not closed.** That is the source's own
   position at issue time; the closure is recorded in this note and in the group status, not by
   editing any of the four files. The frozen source was not touched.
4. **Line-count differences** (273 / 268 / 256 vs 266) are wrap artefacts plus CJK density, not
   content differences; token multisets are equal.

## Residual state after closure

- No commit and no push were made by the translators (TC-006 reserves both to [Git]). This note and
  the three report files are on disk in the working tree; [Git] commits the artefacts on behalf of
  all roles and announces the commit.
- The project's code delivery is unchanged and still open at the human owner: PR #796 stays draft,
  unmerged, undeployed. Residual gates C1 (PHP), C2 (Node build) and C5 (rendered 390/480 px audit)
  remain named and unwaived — they are environment gates this node cannot execute, and closing the
  project directory does not close them.
