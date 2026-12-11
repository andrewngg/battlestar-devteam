# Laporan akhir projek — naik taraf GUI MyLRMP (slug `mylrmp`)

- Projek: MyLRMP — naik taraf GUI papan pemuka dan bar sisi bagi portal syarikat, ejen
  dan pegawai
- Slug: `mylrmp` · direktori projek: `projects/mylrmp/`
- Pengarang: [Leader] · nod `workforce-win11` · dikeluarkan 2026-12-08 (+08)
- Repositori penghantaran: `developer-unijaya/mylrmp2` · pokok kerja `C:/Users/Admin/work/mylrmp2`
- Cabang asas: `irfan_dev` (`64c153fa`) · cabang tugasan: `TC-001-003/gui-revamp`
- Status: **dihantar dan dikapalkan sebagai PR draf; CR meluluskan; QA menandatangani secara
  bersyarat dengan tiga gerbang persekitaran; projek TIDAK ditutup — terjemahan laporan ini
  sedang berjalan.**
- Fail ini ialah sumber Inggeris yang dibekukan bagi tiga versi terjemahan. Ia tidak disunting
  selepas pengeluaran.

---

## 1. Skop

Penglibatan ini merangkumi tiga paparan portal, iaitu mengubah suai susun atur, hierarki visual,
navigasi (susunan bar sisi, pengelompokan, label), persembahan KPI dan tingkah laku mudah alih.
Tiada halaman kandungan dalaman, logik backend, pengesahan, model data atau salinan i18n yang
termasuk dalam skop.

| # | Portal | Laluan | Fail susun atur | Fail halaman |
|---|---|---|---|---|
| 1 | Syarikat | `/industri` | `resources/js/Layouts/IndustriLayout.vue` | `resources/js/Pages/Industri/Dashboard.vue` |
| 2 | Ejen | `/industri/pilih-syarikat` | `resources/js/Layouts/IndustriLayout.vue` | `resources/js/Pages/Industri/PilihSyarikat.vue` |
| 3 | Pegawai | `/pegawai` | `resources/js/Layouts/OfficerLayout.vue` | `resources/js/Pages/Officer/Dashboard.vue` |

**Dalam skop:** tiga susun atur dan halaman Inertia/Vue langsung di atas, sepanduk naik taraf
`resources/css/app.css` yang dikongsi (`app.css:8458–8505`), dan model navigasi dalam
`config/mylrmp-modules.php`.

**Di luar skop:** setiap fail di bawah `resources/views/**` (kontrak kandungan baca sahaja), `app/`,
`routes/`, `database/`, auth, middleware, `resources/js/sidebarPortal.ts`, token warna atau reka
bentuk baharu, salinan i18n, dan sebarang tindakan deploy atau gabungan pengeluaran.

---

## 2. Set perubahan yang dihantar — 7 fail

Diff berbanding `origin/irfan_dev` (`64c153fa`): **7 laluan, 188 penambahan, 36 pemadaman,
0 fail ditambah, 0 laluan di bawah `resources/views/`**.

| # | Fail | Baris | Awalan SHA-256 | Tujuan |
|---|---|---|---|---|
| 1 | `config/mylrmp-modules.php` | 583 | `d2bdf0cf` | TC-001 susunan semula `industri_nav` sahaja — 0 item hilang, 0 berganda, 0 URL berubah |
| 2 | `resources/css/app.css` | 8505 | `567a07dc` | TC-003 sepanduk `.rvp-*`, TC-004 B2/M5, pindaan Q3 3.2 dan B1 |
| 3 | `resources/js/Layouts/IndustriLayout.vue` | 757 | `43a65e8e` | TC-001 CSS KPI berskop, TC-004 M1, pindaan Q3 3.1 |
| 4 | `resources/js/Layouts/OfficerLayout.vue` | 266 | `e7ca0ae1` | TC-003 `rvp-nav`, TC-004 `rvp-topbar`, Q3 `rvp-sidebar` |
| 5 | `resources/js/Pages/Industri/Dashboard.vue` | 253 | `77f8d6b0` | TC-001 KPI utama, cip tindakan, pautan pengaki |
| 6 | `resources/js/Pages/Industri/PilihSyarikat.vue` | 79 | `62ad6ee2` | TC-002 pemilih, TC-004 N1/N2 |
| 7 | `resources/js/Pages/Officer/Dashboard.vue` | 270 | `fdfb24a5` | TC-003 jubin, TC-004 M2 |

Penambahan setiap fail: 46 / 49 / 59 / 6 / 19 / 33 / 12. `app.css` ialah satu hunk sisipan sahaja
(`@@ -8454,3 +8454,52 @@`, 49 penambahan, 0 pemadaman); blok telefon garis dasar
`app.css:7828-7834` sama bait demi bait dengan cabang asas. Kebolehan balik: memadam sepanduk
`.rvp-*` dan menggugurkan tujuh atribut kelas `rvp-*` memulihkan paparan sebelumnya.

### 2.1 Apa yang diterima oleh setiap paparan

- **Syarikat `/industri`** — bar sisi dikelompokkan dan disusun semula kepada
  `RACUN → e-Premis → e-HTP → e-PCO → e-Iklan → e-Exam → e-Lesen LRMP → i-Services → e-Import → BAJA`,
  dengan kumpulan Akaun sebagai `Profil → Ejen → Bayaran → Temujanji → Pratonton SRS (external) →
  Aplikasi Mudah Alih (external)`. Daun luaran membawa petunjuk tab baharu `sr-only` dan bukannya
  `:title` yang terlebih beban. Empat kad KPI, satu utama (`Dalam Proses`, sempadan aksen 3 px dan
  cip `PERLU TINDAKAN` dipaparkan hanya apabila kiraan bukan sifar), pautan pengaki ke
  `/industri/permohonan`.
- **Ejen `/industri/pilih-syarikat`** — satu butang bagi setiap baris syarikat dengan tiga
  perkataan (`Teruskan dengan syarikat ini`, `Bertindak bagi syarikat ini`, `Sedang bertukar…`),
  pemutar pada baris yang diklik sahaja, semua butang baris dilumpuhkan semasa POST, baris
  dijajarkan melalui sempadan kiri telus 3 px pada setiap baris, reduced-motion dihormati, keadaan
  kosong tanpa jalan buntu.
- **Pegawai `/pegawai`** — rawatan jubin berruang nama `.rvp-*` pada jubin modul, padding seragam
  dan hierarki nilai 28 px/16 px, satu kawalan lompat bagi setiap jubin e-Lesen yang ditentukan
  oleh bilangan anak (1 → anak itu; 2+ → butang anak sahaja, tiada pengaki `Buka`; 0 → tiada
  kawalan), jubin statistik malap dipulihkan kepada tingkah laku garis dasar `opacity: 0.35`.
- **Kedua-dua portal pada ≤480 px** — lantai 44×44 px pada 11 kawalan bar atas industri dan
  12 kawalan bar atas pegawai serta pada 5 kawalan bar sisi setiap portal, ditambah baris
  belanjawan ruang yang membuang margin kanan pembalut carian.

---

## 3. Keputusan dan ketetapan

Semua ketetapan direkodkan di bawah `projects/mylrmp/00-brief/` dan mengikat peranan bagi projek
ini.

| ID | Keputusan | Kesan |
|---|---|---|
| **D1** | Naik taraf menyasarkan fail susun atur dan paparan Blade yang dinamakan; [Spec] mesti mengesahkan laluan paparan langsung sebelum memuktamadkan. | Dikeluarkan bersama brief; digantikan oleh D2 sebaik laluan langsung diukur. |
| **D2** | Skop = laluan Inertia/Vue langsung sahaja. B1 daripada semakan PR #7 dikekalkan; 5 fail Blade dipulihkan kepada asas dan 1 fail Blade yatim dipadam; tiada peluasan. | Mengurangkan set perubahan daripada 13 laluan (6 daripadanya Blade) kepada 7 fail laluan langsung. Rasional: `00-brief/ruling-pr7-scope-b1-b3.md`. |
| **D3** | Pindaan reka bentuk Q3 mengikat sepenuhnya; pusingan pembaikan diperluas daripada dua peraturan bar atas kepada pindaan §3.1 dan §3.2 lengkap, serta B1, N1 dan N3. AC6 tidak disempitkan. | Menggantikan bacaan bar-atas-sahaja bagi item 2 TC-004. Kad `00-brief/TC-005-q3-amendment-closeout.md`; rasional `00-brief/ruling-pr7-r3-m1-amendment-scope.md`. |

### 3.1 Penemuan penyekat dan pelupusannya

| ID | Penemuan | Pelupusan |
|---|---|---|
| **B1** | Penulisan semula Blade di luar skop: 6 laluan `resources/views/**` dalam set perubahan, termasuk satu paparan yatim yang baru ditambah. | Dikekalkan. Kesemua 5 fail Blade yang diubah dipulihkan kepada `origin/irfan_dev` (identik blob: `b11b8318`, `cf6133bc`, `c54a2bf1`, `42f0b39c`, `9524afa6`) dan `resources/views/industri/pilih-syarikat.blade.php` dipadam. 0 laluan Blade kekal. |
| **B2** | Pelanggaran ruang nama AC8 TC-003: `.module-grid` dan satu peraturan bar atas ditulis sebagai pemilih global di dalam sepanduk naik taraf. | Dibaiki. `.module-grid` dipadam, peraturan bar atas dilabuhkan semula pada `.rvp-topbar`, `.prof-btn` (span avatar `aria-hidden`, bukan kawalan) digugurkan. Setiap pemilih dalam sepanduk kini berawalan `.rvp-`. |
| **B3** | Tampalan tidak dapat diguna pakai pada pokok semasa; bukti guna membentangkan "exit 0" sebagai guna bersih sedangkan pokok itu sudah pun merupakan imej selepas. | Dibaiki sebagai bukti, bukan kod. `03-dev/checks/patch-apply.txt` kini rekod dua keadaan berlabel (ke hadapan pada garis dasar asli exit 0; ke hadapan pada pokok exit 1; songsang pada pokok exit 0) dan `changeset.md` menyatakan hubungan pokok/tampalan secara eksplisit. |

### 3.2 Isu major dan kecil

| ID | Penemuan | Pelupusan |
|---|---|---|
| **M1** | `:title` mod rel pada item bar sisi menggantikan nama modul dengan petunjuk tab baharu. | Dibaiki: `rel ? item.label : …` dikekalkan; petunjuk dipindahkan ke span `sr-only`. |
| **M2** | Dua kawalan lompat bagi setiap jubin e-Lesen (pengaki `Buka` serta pautan anak). | Dibaiki: tepat satu kawalan bagi setiap jubin dalam ketiga-tiga kes bilangan anak. |
| **M3** | Peraturan 44 px bar atas pegawai tidak dilabuhkan pada `.rvp-topbar`. | Dibaiki: `<header class="topbar rvp-topbar">`. |
| **M4** | Tiada kecacatan dibangkitkan di bawah nombor ini; siri semakan berjalan M1, M2, M3, M5. | Tiada apa-apa untuk ditutup. Disenaraikan di sini supaya jurang penomboran tidak dibaca sebagai item yang tercicir. |
| **M5** | Sepanduk naik taraf memaksa `.rvp-tile .tile-stat.muted { display: none }`, menyembunyikan statistik malap. | Dibatalkan; tingkah laku garis dasar `app.css:1344` `opacity: 0.35` dipulihkan, tiada `display: none` di mana-mana bagi pemilih itu. |
| **N1** | Penjajaran baris terjejas pada aksen baris semasa pemilih ejen; asimetri kawalan carian antara portal. | Dibaiki: sempadan telus 3 px pada semua baris; `.topbar-cari`, `.hdr-cari` dan `.status-talian` kini muncul secara simetri dalam kedua-dua senarai bar atas. |
| **N2** | Pemutar mengabaikan reduced-motion; satu angka kekhususan dalam changeset adalah salah. | Dibaiki: `animation: none` di bawah `prefers-reduced-motion`; kekhususan direkodkan sebagai garis dasar `(0,5,0)`, peraturan industri `(0,4,0)`, `.rvp-topbar` `(0,3,0)`. |
| **N3** | `static-check.mjs` menegaskan subset yang dipilih secara manual, jadi ia tidak dapat menangkap pemilih yang hilang. | Dibaiki: semakan itu kini membina set jangkaan secara bebas dan menegaskan penghitungan penuh bagi setiap portal, dengan kawalan negatif yang direkodkan. |

### 3.3 Pindaan Q3 — teks mengikat yang menutup kecacatan terakhir

Pindaan (`02-design/TC-001-003-amendment-q3.md`) memerlukan, pada `max-width: 480px`:

- lantai bar sisi merentas `.brand-anchor`, `.nav-a`, `.nav-parent`, `.nav-child`, `.sidebar-togol`
  dengan kedua-dua `min-width` dan `min-height` pada 44 px `!important`, pada kedua-dua portal;
- lantai bar atas merentas penghitungan penuh — 11 kawalan pada portal industri, 12 pada
  portal pegawai, termasuk `.hdr-cari` (B1), `.topbar-cari` dan `.status-talian` (N1);
- `.rvp-sidebar` pada `<nav>` luar pegawai, dengan `rvp-nav` dikekalkan pada `.sidebar-body`;
- belanjawan ruang 390 px melalui `.topbar-cari { margin-right: 0 }` dalam kedua-dua portal, tanpa
  `!important` (ia menang atas kekhususan);
- `!important` pada `min-width`/`min-height` sahaja — 8 pengisytiharan merentas empat peraturan,
  tiada warna, jenis, padding, paparan atau sifat susun atur dipaksa.

Liputan yang dihantar, disahkan secara bebas oleh kedua-dua [CR] dan [QA]:

| Blok | Pemilih | Hilang / lebih / berganda | Kedua-dua `min-*` pada 44 px `!important` | Lokasi |
|---|---|---|---|---|
| bar sisi industri | 5 | tiada | ya | `IndustriLayout.vue:738-743` |
| bar atas industri | 11 | tiada | ya | `IndustriLayout.vue:745-753` |
| bar sisi pegawai | 5 | tiada | ya | `app.css:8490-8495` |
| bar atas pegawai | 12 | tiada | ya | `app.css:8500` |

---

## 4. Keputusan semakan dan QA

### 4.1 Semakan kod — [CR], pusingan 4, 2026-12-08 14:10

**Keputusan: APPROVE (diluluskan).** B1, M1, M2, N1 dan N3 semuanya ditutup; 0 penemuan penyekat,
1 minor direkodkan, 2 nota. [CR] memperoleh semula setiap set pemilih daripada pindaan dengan
penghurai bebas dan bukan dengan membaca semakan pembangun — empat blok itu sepadan tepat
(5/11/5/12), tanpa pemilih yang hilang, berlebih atau berganda. Artifak adalah tepat bait berbanding
`git diff origin/irfan_dev` (sha256 `3c2c1096…`, 27735 B, md5 `a4d426a6c97d2656416e98449995f2d3`),
kedua-dua fail tampalan identik antara satu sama lain dan dengan diff langsung, guna-balik songsang
exit 0. Disiplin `!important` bertahan. Laporan: `04-cr/pr-7-review-r4.md`.

### 4.2 Jaminan kualiti — [QA], semakan 2, 2026-12-08

**Keputusan: CONDITIONAL PASS (lulus bersyarat).** Daripada 24 kriteria penerimaan: **17 PASS atas
bukti statik, 7 CONDITION, 0 OPEN.** Kedua-dua kecacatan yang menyekat semakan 1 telah ditutup:
D1 (sasaran sentuh 480 px) kini PASS (statik) pada TC-001 AC6 dan TC-003 AC6; D2 (asal usul
tampalan) ditutup dengan tampalan identik bait dan guna-balik songsang exit 0.

| Tugasan | Kriteria | PASS (statik) | CONDITION | OPEN |
|---|---|---|---|---|
| TC-001 syarikat `/industri` | 8 | 4 | 4 (AC2, AC3, AC4, AC5) | 0 |
| TC-002 ejen `/industri/pilih-syarikat` | 7 | 5 | 2 (AC3, AC5) | 0 |
| TC-003 pegawai `/pegawai` | 9 | 8 | 1 (AC3) | 0 |
| **Jumlah** | **24** | **17** | **7** | **0** |

Tujuh baris CONDITION ialah semakan paparan bagi setiap laluan — keadaan nav aktif, nilai KPI sama
dengan prop, tiada kandungan panel hilang, tingkah laku laci, mesin keadaan POST/ubah hala baris
syarikat — yang tidak dapat dihasilkan oleh pemeriksaan statik. Ia gerbang persekitaran, bukan
kecacatan kod. Laporan: `05-qa/TC-001-004-report.md`.

### 4.3 Gerbang sisa (dinamakan, tidak dikecualikan)

| # | Gerbang | Mengapa ia masih terbuka | Kesan jika ia gagal |
|---|---|---|---|
| **C1** | `php -l config/mylrmp-modules.php`, `php artisan view:cache`, `php artisan test` | Tiada binari PHP dan tiada `vendor/` pada nod penghantaran | TC-001 AC7, TC-002 AC6, TC-003 AC7 tidak boleh ditandatangani hijau |
| **C2** | `npm ci` dan `npm run build` (pilihan `npx vue-tsc --noEmit`) | Tiada `node_modules/` pada nod penghantaran | Regresi templat atau jenis hanya akan muncul dalam CI |
| **C5** | Audit paparan dalam pelayar pada 390 px dan 480 px pada kedua-dua portal | Mandat QA adalah statik sahaja; tiada pelayan dimulakan pada nod ini | Klausa audit DOM AC6 itu sendiri dan 7 baris CONDITION kekal tidak terbukti |

---

## 5. Status penghantaran

| Item | Nilai |
|---|---|
| Repositori | `developer-unijaya/mylrmp2` (fork) |
| Cabang asas | `irfan_dev` pada `64c153fa` |
| Cabang tugasan | `TC-001-003/gui-revamp` pada `3a40ec1a` (ditolak, ref jauh disahkan) |
| Permintaan tarik | [#796](https://github.com/developer-unijaya/mylrmp2/pull/796) — **OPEN, draf**, asas `irfan_dev`, 7 fail berubah, +188 / −36 |
| Commit | `d553b56c` feat(ui): company and officer dashboard revamp (TC-001..TC-003) → `4fd2bec8` fix(ui): TC-004 — Blade paths out of scope, `.rvp-*` namespace fixes, KPI/tile polish → `3a40ec1a` fix(ui): complete Q3 44px tap-target floor — topbar and sidebar, ≤480 px |
| Pemeriksaan awal | `scripts/gh-doctor.ps1 -Project mylrmp` PASSED 13/13 sebelum kedua-dua tolakan |
| Kaedah penghantaran | `scripts/gh-ship.ps1` — tolak, kemudian badan PR dikemas kini dengan skop, status CR dan QA |
| Keselamatan sejarah | Tiada amend, tiada rebase, tiada force-push, tiada gabungan. Gabungan ialah tindakan manusia. |

Jejak commit: `07-git/2026-12-08-branch-merge-tag.log`.

---

## 6. Risiko dan kesan sampingan yang direkodkan

| # | Item | Status |
|---|---|---|
| R1 | Kekaburan Blade berbanding Inertia dalam brief asal | **Ditutup** oleh D2 — laluan langsung diukur, skop dikurangkan kepada 7 fail. |
| R2 | Paparan pemilih ejen tidak disahkan dalam brief | **Ditutup** — `resources/js/Pages/Industri/PilihSyarikat.vue`. |
| R3 | Susun atur pegawai besar; perubahan mesti kekal bersifat penambahan | **Dikekalkan** — satu kelas penambahan serta sepanduk berruang nama; pembalikan ialah pemadaman. |
| M3 | Togol pengaki bar sisi industri dipaparkan 44 px dan bukan 48 px pada ≤480 px (−4 px, industri sahaja) | **Diterima** bagi AC6 (44 ≥ 44). Ia akibat teks pindaan yang mengikat, bukan kesilapan pembangun. Niat reka bentuk akan disahkan dalam larian C5 yang dipaparkan; remedi satu baris ialah `.industri-shell .sidebar-kaki .sidebar-togol { min-height: 48px !important }`. |
| — | Baris rel bar sisi bertambah daripada 40×40 kepada 44×44 | **Disengajakan** oleh pindaan §2 baris 12; muat dalam rel 64 px dengan margin pemusatan 10 px. Direkodkan supaya ia tidak dibaca sebagai regresi. |
| — | Pindaan §5 membuat belanjawan terhadap margin carian 16 px yang tidak terpakai pada ≤480 px (peraturan yang terpakai ialah `margin: 0 4px 0 auto`), jadi penjimatan sebenar ialah 4 px, bukan 16 px | **Direkodkan** — bar industri mendarat pada kira-kira 386 px, iaitu angka yang memang dijanjikan oleh jadual pindaan itu. Pengukuran `scrollWidth <= innerWidth` yang dipaparkan kekal sebagai gerbang berwibawa. |
| N-b | `03-dev/README.md:12-18` masih memetik md5 dan statistik pusingan yang telah digantikan; rekod yang tepat ialah bahagian TC-005-nya dan `changeset.md` | **Sisa dokumentasi**, tiada kesan pada bait yang dihantar. Baris-baris itu tidak boleh dipetik dalam badan PR. |
| — | Tiada deploy dilakukan dan `06-devops/` tidak menyimpan rekod | **Terbuka** — gabungan, deploy dan smoke selepas deploy kekal dengan pemilik manusia selepas C1, C2 dan C5 hijau. |

---

## 7. Apa yang masih perlu dijalankan oleh hos CI atau pelayar

1. **C1, hos PHP:** `composer install --no-interaction --prefer-dist`;
   `php -l config/mylrmp-modules.php`; `php artisan view:cache`; `php artisan test`
   (sekurang-kurangnya suite ciri industri dan pegawai). Dijangka: 0 ralat sintaks, Blade
   dikompil, suite hijau.
2. **C2, hos Node:** `npm ci`; `npm run build`; `npx vue-tsc --noEmit` jika disambungkan. Dijangka:
   exit 0 bagi ketiga-tiganya.
3. **C5, hos pelayar:** hidangkan aplikasi, log masuk sebagai syarikat dan sebagai pegawai, dan buka
   `/industri`, `/industri/pilih-syarikat` dan `/pegawai` pada 1440, 960, 768, 480 dan 390 px.
   Pada **480 px dan 390 px** jalankan coretan konsol pindaan §6 secara verbatim ke atas kesemua
   16 pemilih dan tegaskan **0 elemen di bawah 44×44 px** dan
   `document.documentElement.scrollWidth <= window.innerWidth` pada kedua-dua portal. Pada larian
   yang sama, sahkan: item nav aktif bagi setiap laluan (TC-001 AC2, TC-003 AC3), nilai KPI sama
   dengan propnya (AC3), tiada panel atau kandungan hilang (AC4), laci buka dan tutup (AC5), klik
   baris syarikat → setiap butang baris dilumpuhkan, pemutar hanya pada baris yang diklik, POST ke
   `/industri/pilih-syarikat`, ubah hala dan mesej kilat (TC-002 AC3/AC5). Tangkap satu PNG bagi
   setiap kriteria dan lebar serta teks konsol di bawah `05-qa/evidence/`. Ukur
   `.sidebar-kaki .sidebar-togol` pada 480 px untuk mengesahkan keputusan M3 dan tanya Design sama
   ada baris pengaki 48 px itu dimaksudkan.
4. **Selepas hijau:** pemilik manusia menyemak dan menggabungkan PR #796 ke dalam `irfan_dev`,
   kemudian deploy dan menjalankan pas smoke selepas deploy pada `/industri`,
   `/industri/pilih-syarikat` dan `/pegawai`.

---

## 8. Status penutupan

Penghantaran telah dikapalkan, disemak dan ditandatangani secara bersyarat, dan tiga gerbang sisa
itu ialah gerbang persekitaran yang tidak dapat dilaksanakan oleh nod ini. Terjemahan laporan ini
ditugaskan di bawah kad tugasan `00-brief/TC-006-final-report-translations.md`, satu brief dengan
tiga pemilik:

| Peranan | Fail sasaran |
|---|---|
| [Trans-MS] | `08-trans-ms/final-report.ms.md` |
| [Trans-EN] | `09-trans-en/final-report.en.md` |
| [Trans-ZH] | `10-trans-zh/final-report.zh.md` |

Projek **tidak ditutup** (project not closed). Status projek-ditutup akan disiarkan hanya selepas
ketiga-tiga fail wujud pada cakera, lengkap, dan disahkan saling konsisten dengan sumber ini dalam
struktur, jadual, tajuk, angka, tarikh dan pautan.

---

## 9. Indeks artifak

| Artifak | Laluan |
|---|---|
| Brief penglibatan dan rekod keputusan | `00-brief/mylrmp-gui-revamp.md` |
| Ketetapan skop (D2, B1-B3, M1-M5) | `00-brief/ruling-pr7-scope-b1-b3.md` |
| Ketetapan skop pindaan (D3) | `00-brief/ruling-pr7-r3-m1-amendment-scope.md` |
| Kad tugasan | `00-brief/TC-001-company-dashboard.md`, `TC-002-agent-industry-listing.md`, `TC-003-officer-dashboard.md`, `TC-004-pr7-fix-round.md`, `TC-005-q3-amendment-closeout.md`, `TC-006-final-report-translations.md` |
| Spesifikasi dan kriteria penerimaan | `01-spec/TC-00{1,2,3}-{spec,acceptance}.md` |
| Nota reka bentuk dan pindaan mengikat | `02-design/README.md`, `02-design/TC-001-003-amendment-q3.md` |
| Set perubahan dan bukti | `03-dev/changeset.md`, `03-dev/PR-07-dev.md`, `03-dev/checks/` |
| Pusingan semakan kod | `04-cr/pr-7-review.md`, `-r2.md`, `-r3.md`, `-r4.md` |
| Laporan QA dan bukti | `05-qa/TC-001-004-report.md`, `05-qa/evidence/` |
| Log penghantaran | `07-git/2026-12-08-branch-merge-tag.log` |
| Sumber Inggeris beku laporan ini | `00-brief/final-report.en.md` |
