# Hand-off — TC-006 · [Trans-ZH] → [Leader]

- Target file: `projects/mylrmp/10-trans-zh/final-report.zh.md`
- Language: Simplified Chinese, technical register; this note is in English per team rules.
- Source (frozen, read-only): `projects/mylrmp/00-brief/final-report.en.md`
  - sha256 `5bd83510cbcfa5f2c488cda11d53012030a1bb622c3227157d4a481b1accc7ee` · 18897 B · 266 lines
  - Re-hashed after the run: unchanged. The source was not edited, and no file outside
    `10-trans-zh/` was written.
- Delivered file: sha256 `c15fad327a3744c7bce14faa3ca28d1037cd6a5e94692d9727cdaba5c0db300c` ·
  19661 B · 256 lines · UTF-8 without BOM · LF only · newline-terminated.

## Acceptance evidence (T1–T5)

| Check | Method | Result |
|---|---|---|
| T1 exists, non-empty, UTF-8, newline-terminated | byte inspection | PASS — 19661 B, UTF-8 (no BOM), 0 CR, 256 LF, final byte `0a` |
| T2 heading outline | heading parse of both files, level and numbering compared as tuples | PASS — 17 headings each: 1 × h1, 9 × h2, 7 × h3; identical level and order (1–9, 2.1, 3.1, 3.2, 3.3, 4.1, 4.2, 4.3); headings translated, hierarchy not split, merged or reordered |
| T3 tables | per-table body rows and column count, compared table by table | PASS — 12 tables at the same positions; body rows 3/7/3/3/8/4/4/3/8/8/3/11, column counts 5/5/3/3/3/5/5/4/2/3/2/2, identical per table; every cell stays a table cell |
| T4 differential scan | token multiset comparison against the source | PASS — 517 numeric tokens, 97 distinct, 0 missing, 0 added; 219 inline code spans (whitespace-normalised), 153 distinct, 0 missing, 0 added; 18 hex tokens identical; 1 URL identical; `2026-12-08` × 5 both sides; 16 list items both sides |
| T5 verdicts and closure | string search | PASS — `APPROVE` × 1, `CONDITIONAL PASS` × 1, `PASS (static)` present, `not closed` × 1; the file states the project is **not** closed |

Scan coverage in detail: acceptance-criteria counts 24 / 17 / 7 / 0; 7 files; 188 insertions and
36 deletions; per-file line counts 583, 8505, 757, 266, 253, 79, 270; per-file insertions
46 / 49 / 59 / 6 / 19 / 33 / 12; selector counts 5 / 11 / 5 / 12; specificity `(0,5,0)`,
`(0,4,0)`, `(0,3,0)`; pixel values 44, 48, 4, 390, 480, 386, 16, 28, 40, 64, 10, 3; the 8
`!important` declarations; commit SHAs `d553b56c`, `4fd2bec8`, `3a40ec1a`, `64c153fa`; digests
`3c2c1096…` and `a4d426a6c97d2656416e98449995f2d3`; branch `TC-001-003/gui-revamp`; PR link
`https://github.com/developer-unijaya/mylrmp2/pull/796`. Pixel-with-unit patterns were compared
as their own multiset (`3 px` × 3, `480 px` × 8, `44 px` × 6, `390 px` × 4, …): identical.

## Translation decisions

1. **Product and system names stay in Latin script:** `MyLRMP`, `mylrmp`, `RACUN`, `BAJA`,
   `e-Lesen LRMP`, `i-Services`, `e-Premis`, `e-HTP`, `e-PCO`, `e-Iklan`, `e-Exam`, `e-Import`,
   `Akaun`, `Profil`, `Ejen`, `Bayaran`, `Temujanji`, `Pratonton SRS`, `Aplikasi Mudah Alih`,
   `Dalam Proses`, `PERLU TINDAKAN`, `Buka`, `Teruskan dengan syarikat ini`,
   `Bertindak bagi syarikat ini`, `Sedang bertukar…`, PR #796, all branch names, commit SHAs,
   digests, file paths, `file:line` references, routes, CSS selectors, `.rvp-*` class names,
   `!important`, and every command line. These are quoted verbatim, not transliterated.
2. **Status and verdict tokens are bilingual, never replaced:** `APPROVE（批准）`,
   `CONDITIONAL PASS（有条件通过）`, and the QA column headers `PASS (static)`, `CONDITION`,
   `OPEN` keep their ASCII form so a reader can diff them against the English source and against
   the QA report. `not closed` is carried in the sentence `项目**尚未关闭**（not closed）`.
3. **Headings are translated, structure is not touched.** Section numbers (1–9, 2.1, 3.1, 3.2,
   3.3, 4.1, 4.2, 4.3), their order and their level are byte-identical to the source. The
   em-dash separator in section titles is rendered as the Chinese `——`, as is normal typography.
4. **Terminology, held consistently across all 12 tables:** scope 范围, in scope 范围内,
   out of scope 不在范围内, dashboard 仪表板, sidebar 侧边栏, topbar 顶部栏, portal 门户,
   layout 布局, tile 磁贴, blocking finding 阻塞性问题, disposition 处理, residual gate
   残留门禁, environment gate 环境门禁, refusal to waive 未豁免, additive 增量式.
5. **`gate` is rendered as 门禁, not 闸门**, because the team's own English usage treats a gate as
   a pass/fail check that is either run or named; 门禁 carries that sense and keeps C1/C2/C5
   readable as IDs.
6. **One referent corrected, no fact changed.** The source's opening bullet says "This file is the
   frozen English source for the three translated versions". In the Chinese file that sentence
   would describe itself falsely, so it reads "本报告的英文源文件为冻结版本，三份译文均自该源产出；
   源文件在发布后不再编辑" — same fact (frozen source, not edited after issuance), correct
   referent. No path token was added; the numeric and code-span scans confirm 0 additions.
7. **Inline code spans are never line-wrapped** in the deliverable, so every span is one
   contiguous string. The source wraps one long menu enumeration across two lines; the Chinese
   file keeps it on one line. Content is unchanged.
8. **Verdicts and residual gates untouched:** CR `APPROVE` (0 blocking, 1 minor, 2 notes),
   QA `CONDITIONAL PASS` (17 PASS static / 7 CONDITION / 0 OPEN), C1/C2/C5 with their
   consequences, `project NOT closed`, and the M3 44 px side effect all survive verbatim in meaning.

## Escalations

None. No glossary gap, no ambiguous source sentence, no missing figure, no internal contradiction.
Nothing to re-cut.

## Git

No commit and no push were made. TC-006 puts committing and pushing out of scope and reserves them
to [Git]; the role's `commit_on_write: true` is superseded here by the task card and by
`config/team-rules.md` ("Only [Git] and [DevOps] touch remotes"). Both files in `10-trans-zh/` are
on disk, UTF-8, newline-terminated, and ready for [Git] to commit.

## Terminal one-liner for the Leader's closure check

```
sha256sum projects/mylrmp/10-trans-zh/final-report.zh.md
# c15fad327a3744c7bce14faa3ca28d1037cd6a5e94692d9727cdaba5c0db300c
```
