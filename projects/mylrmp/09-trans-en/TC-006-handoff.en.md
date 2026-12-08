# Hand-off — TC-006 · [Trans-EN] → [Leader]

- Target file: `projects/mylrmp/09-trans-en/final-report.en.md`
- Language: English (editorial version for external publication); this note is in English per team rules.
- Source (frozen, read-only): `projects/mylrmp/00-brief/final-report.en.md`
  - sha256 `5bd83510cbcfa5f2c488cda11d53012030a1bb622c3227157d4a481b1accc7ee` · 18897 B · 266 lines
  - Re-hashed before and after the run: unchanged. The source was not edited, and no file outside
    `09-trans-en/` was written.
- Delivered file: sha256 `70a76692316e7e38778ec0b2c0ebed843775b70f84542befcfd8c72991da5dfc` ·
  19193 B · 268 lines · UTF-8 without BOM · LF only · newline-terminated.

## Acceptance evidence (T1–T5)

| Check | Method | Result |
|---|---|---|
| T1 exists, non-empty, UTF-8, newline-terminated | byte inspection | PASS — 19193 B, UTF-8 (no BOM), 0 CR, 268 LF, final byte `0a` |
| T2 heading outline | heading parse of both files, level and text compared as tuples | PASS — 17 headings each: 1 × h1, 9 × h2, 7 × h3; identical text, level and order (1–9, 2.1, 3.1, 3.2, 3.3, 4.1, 4.2, 4.3); no heading translated, split, merged or reordered |
| T3 tables | per-table line, row and column count, compared table by table | PASS — 12 tables at the same positions; table lines 5/9/5/5/10/6/6/5/10/10/5/13, body rows 3/7/3/3/8/4/4/3/8/8/3/11, column counts identical (5/5/3/3/3/5/5/4/2/3/2/2); every cell stays a table cell |
| T4 differential scan | token multiset comparison of both files | PASS — 494 numeric tokens, 108 distinct, 0 missing, 0 added; also identical per table, not only in total. 218 inline code spans, 153 distinct, 0 missing, 0 added. 21 hex tokens (SHA prefixes and digests) identical. 1 URL identical. `2026-12-08` × 5 on both sides. 20 list items and 18 prose blocks on both sides |
| T5 verdicts and closure | string search | PASS — `APPROVE` × 1, `CONDITIONAL PASS` × 1, `PASS (static)` × 2, `not closed` × 1; the file states the project is **not** closed |

Scan coverage in detail: acceptance-criteria counts 24 / 17 / 7 / 0; 7 files; 188 insertions and
36 deletions; per-file line counts 583, 8505, 757, 266, 253, 79, 270; per-file insertions
46 / 49 / 59 / 6 / 19 / 33 / 12; selector counts 5 / 11 / 5 / 12; specificity `(0,5,0)`,
`(0,4,0)`, `(0,3,0)`; pixel values 44, 48, 4, 390, 480, 386, 16, 28, 40, 64, 10; the 8
`!important` declarations in the amendment text; commit SHAs `d553b56c`, `4fd2bec8`, `3a40ec1a`,
`64c153fa`; digests `3c2c1096…` and `a4d426a6c97d2656416e98449995f2d3`; branch
`TC-001-003/gui-revamp`; PR link `https://github.com/developer-unijaya/mylrmp2/pull/796`.

## Editorial decisions

1. **Headings are unchanged.** The source is already English, so the section and subsection
   titles stay byte-identical; only body prose was copy-edited. This makes T2 an exact match
   rather than a judgement call.
2. **Tables are carried over as tables, with light copy-editing inside cells.** Column counts,
   row counts, positions, figures, paths, selectors, class names and commit subjects are
   unchanged. No cell was reflowed into prose.
3. **Untouched identifiers:** `mylrmp`, `developer-unijaya/mylrmp2`, `irfan_dev`,
   `TC-001-003/gui-revamp`, all commit SHAs and digests, all file paths and `file:line`
   references, all routes (`/industri`, `/industri/pilih-syarikat`, `/pegawai`), CSS selectors
   and `.rvp-*` class names, `!important`, `php`/`npm`/`npx` command lines, the PR URL, and the
   UI strings quoted from the product (`Dalam Proses`, `PERLU TINDAKAN`, `Buka`,
   `Teruskan dengan syarikat ini`, `Bertindak bagi syarikat ini`, `Sedang bertukar…`,
   `RACUN` … `BAJA`).
4. **Jargon replaced with plain English, meaning kept:** "post-image" → "already held the
   patched content"; "blob-identical" → "identical at the Git object level"; "dead-ended empty
   state" → "an empty state that offers a way forward rather than a dead end"; "revert is a
   delete" → "reverting means deleting them"; "non-dead-ended" phrasing removed. Technical terms
   that a reader needs in order to act (specificity, media query, hunk, POST, draft PR, tap
   target) are kept, because removing them would lose information.
5. **One self-referential line rewritten.** The source's opening bullet says the file "is the
   frozen English source for the three translated versions". That statement is true of
   `00-brief/final-report.en.md`, not of the English deliverable, so it now reads "This is the
   English edition of the frozen source report; the source is not edited after issuance." The
   fact ("frozen, not edited after issuance") is preserved; no new claim is added.
6. **No sentence dropped.** A sentence-level coverage check matched every source sentence to a
   target sentence (18 prose blocks and 20 list items on both sides, 1:1); the single low-similarity
   hit was a split artefact where two QA sentences were joined with "and", with both facts kept.
7. **Verdicts untouched:** CR `APPROVE`, QA `CONDITIONAL PASS` (17 PASS static / 7 CONDITION /
   0 OPEN), `project NOT closed`, and all three residual gates C1, C2, C5 with their consequences.

## Escalations

None. No contradiction inside the source, no glossary gap, no missing figure. Nothing to re-cut.

## Git

No commit and no push were made. TC-006 puts committing and pushing out of scope and reserves them
to [Git]; the role's `commit_on_write: true` is superseded here by the task card and by
`config/team-rules.md` ("Only [Git] and [DevOps] touch remotes"). Both files in `09-trans-en/` are
on disk, UTF-8, newline-terminated, and ready for [Git] to commit.
