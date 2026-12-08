# Hand-off — TC-006 · [Trans-MS] → [Leader]

- Target file: `projects/mylrmp/08-trans-ms/final-report.ms.md`
- Language: Bahasa Melayu (standard formal, technical register); hand-off note in English per team rules.
- Source (frozen, read-only): `projects/mylrmp/00-brief/final-report.en.md`
  - sha256 `5bd83510cbcfa5f2c488cda11d53012030a1bb622c3227157d4a481b1accc7ee` · 18 897 B · 266 lines
  - Verified unchanged before and after translation; the digest matches the one quoted in
    `00-brief/TC-006-final-report-translations.md`. The source was not edited.
- Delivered file: sha256 `794609ccd23d8de21fbd5af6ccb20947740c1a9a04e59c1dd4c2a35226a8971b` · 20 314 B ·
  273 lines · UTF-8 without BOM · LF only · newline-terminated.

## Acceptance evidence (T1–T5)

| Check | Method | Result |
|---|---|---|
| T1 exists, non-empty, UTF-8, newline-terminated | byte inspection | PASS — 20 314 B, UTF-8 (no BOM), 0 CR, 273 LF, ends with LF |
| T2 heading outline | heading parse of both files | PASS — 17 headings each: 1 × h1, 9 × h2, 7 × h3, same level and same order (1–9, 2.1, 3.1, 3.2, 3.3, 4.1, 4.2, 4.3) |
| T3 tables | per-table row and column count | PASS — 12 tables, rows 5/9/5/5/10/6/6/5/10/10/5/13 and column counts identical table by table, same positions |
| T4 differential scan | token multiset comparison of both files | PASS — 304 numeric tokens, identical multiset (81 distinct, 0 under, 0 over); 5 × `2026-12-08`; 17 × 8-hex SHA prefixes identical; 1 URL identical; 181 inline code spans, identical multiset (0 missing, 0 added) |
| T5 verdicts and closure | string search | PASS — `APPROVE` ×1, `CONDITIONAL PASS` ×1, `not closed` ×1; the file states the project is **not** closed |

Scan coverage in detail: acceptance-criteria counts 24 / 17 / 7 / 0; 7 files; 188 / 36 insertions and
deletions; per-file line counts 583, 8505, 757, 266, 253, 79, 270; selector counts 5 / 11 / 5 / 12;
specificity `(0,5,0)`, `(0,4,0)`, `(0,3,0)`; pixel values 44, 48, 4, 390, 480, 386, 16, 28, 40, 64,
10; the 8 `!important` declarations; commit SHAs `d553b56c`, `4fd2bec8`, `3a40ec1a`, `64c153fa`;
digests `3c2c1096…` and `a4d426a6c97d2656416e98449995f2d3`; PR link
`https://github.com/developer-unijaya/mylrmp2/pull/796`.

## Translation decisions

1. **Untranslated, byte-identical:** product names (myLRMP, RACUN, e-Premis, e-HTP, e-PCO, e-Iklan,
   e-Exam, e-Lesen LRMP, i-Services, e-Import, BAJA), PR #796, branch names, commit SHAs, file paths,
   routes, CSS selectors, class names, command lines, hashes, and the UI strings already quoted in the
   source (`Dalam Proses`, `PERLU TINDAKAN`, `Buka`, `Teruskan dengan syarikat ini`,
   `Bertindak bagi syarikat ini`, `Sedang bertukar…`).
2. **Verdict tokens kept in English with a Malay gloss** so the literal strings survive any string
   check: `APPROVE (diluluskan)`, `CONDITIONAL PASS (lulus bersyarat)`, and `tidak ditutup (project not
   closed)` in §8.
3. **Commit subjects in §5 kept verbatim in English** — they are commit messages, which team rules
   require to be in English; translating them would misquote the repository history.
4. **Portal names translated** — Company / Agent / Officer → Syarikat / Ejen / Pegawai, matching the
   Malay route names (`/industri`, `/pegawai`) and the navigation labels in the source.
5. **Glossary applied consistently:** naik taraf GUI, bar sisi, bar atas, papan pemuka, susun atur,
   jubin, gerbang persekitaran, penemuan penyekat, pelupusan, kriteria penerimaan, tanda tangan
   (sign-off), pindaan (amendment), ketetapan (ruling), bait (byte), identik bait (byte-identical).
6. No content added, no finding dropped, no verdict softened. `M4` and the three `—` rows in §6 are
   preserved as `—`, because the source deliberately leaves those IDs blank.

## Escalations

None. No glossary gap, no ambiguous source passage, no source defect found. Nothing to report to
[Leader] for a re-cut.

## Git

No commit and no push were made: TC-006 lists committing as out of scope and reserves it to [Git].
The two files in `08-trans-ms/` are on disk and ready for [Git] to commit.
