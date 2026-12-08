#!/usr/bin/env python
"""QA run-1 (rerun) harness builder - independent of earlier runs.

Builds two static shells from the COMMITTED bytes of the build under test:
  harness-company.html  : .industri-shell + 242px sidebar + real .kpi-row markup
  harness-officer.html  : .pegawai-shell + .rvp-* nav + 11 mod-tile

CSS: resources/css/app.css is linked by absolute file:// URL (the real 8506-line
file, never a copy). The industri layout's own <style> block is extracted from
resources/js/Layouts/IndustriLayout.vue with a line-anchored regex.

The builder refuses to write a harness if:
  * the 1240px KPI clamp is missing from the extracted style block, or
  * the stale 1100px bound is still there, or
  * the style block does not start at a line that is exactly '<style>'.
"""
import re, sys, pathlib, json

ROOT = pathlib.Path(r"C:/Users/Admin/work/mylrmp2")
OUT  = pathlib.Path(r"C:/Users/Admin/battlestar-devteam/projects/mylrmp/05-qa/evidence/tc-001-004-r1/run1b")

sfc = (ROOT / "resources/js/Layouts/IndustriLayout.vue").read_text(encoding="utf-8")
lines = sfc.splitlines()
start = next(i for i, l in enumerate(lines) if l.strip() == "<style>")
end   = next(i for i, l in enumerate(lines) if l.strip() == "</style>" and i > start)
assert start == 343 and end == 761, (start, end)          # 0-based: file lines 344 and 762
style = "\n".join(lines[start + 1:end])
assert "max-width: 1240px" in style, "clamp missing from SFC style block"
assert "max-width: 1100px" not in style, "stale 1100px bound still present"
assert style.count("{") == style.count("}"), "unbalanced braces"
assert "--sidebar-w: 242px" in style

append = (ROOT / "resources/css/app.css").read_text(encoding="utf-8")
assert append.count("\u2550\u2550\u2550 Skrin:") == 8, "expected 8 Skrin anchors"

CSS_HREF = "file:///C:/Users/Admin/work/mylrmp2/resources/css/app.css"

NAV = [
    ("Papan Pemuka", True), ("Permohonan", False), ("Produk", False),
    ("E-Lesen", False), ("Pembekal", False), ("Ejen", False),
    ("Pembayaran", False), ("Laporan", False), ("Notifikasi", False),
    ("Bantuan", False), ("Profil", False), ("Tetapan", False),
    ("Arkib", False), ("Panduan", False), ("Hubungi", False), ("Log Keluar", False),
]

def nav_html(items):
    out = ['<div class="nav-sec nav-sec-utama">Menu Utama</div>']
    for i, (label, act) in enumerate(items):
        if i == 4:
            out.append('<button type="button" class="nav-a nav-parent" aria-expanded="false">'
                       '<span class="nav-ic">&#9635;</span><span>Lesen</span>'
                       '<span class="nav-chev" aria-hidden="true">&rsaquo;</span></button>')
            out.append('<div class="nav-sub" style="display:none">'
                       '<a class="nav-a nav-child" href="#">Lesen Produk</a>'
                       '<a class="nav-a nav-child" href="#">Lesen Premis</a></div>')
        cls = "nav-a active" if act else "nav-a"
        out.append(f'<a class="{cls}" href="#" title="{label}"><span class="nav-ic">&#9635;</span>'
                   f'<span>{label}</span></a>')
    return "\n".join(out)

KPI_ROW = """
<div class="kpi-row">
  <div class="kpi">
    <div class="kpi-lbl">Jumlah Permohonan</div>
    <div class="kpi-val">1,284</div>
  </div>
  <div class="kpi accent-blue kpi-utama">
    <div class="kpi-lbl">Dalam Proses</div>
    <div class="kpi-val v-blue">37</div>
    <div class="kpi-foot">
      <span class="kpi-chip">
        <svg width="12" height="12" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-12a1 1 0 10-2 0v4a1 1 0 00.293.707l2.828 2.829a1 1 0 101.415-1.415L11 9.586V6z"/></svg>
        PERLU TINDAKAN
      </span>
      <a href="#" class="kpi-pautan"><strong>5</strong>&nbsp;menunggu tindakan anda
        <svg width="12" height="12" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg>
      </a>
    </div>
  </div>
  <div class="kpi accent-brand">
    <div class="kpi-lbl">Diluluskan</div>
    <div class="kpi-val v-brand">912</div>
  </div>
  <div class="kpi accent-red">
    <div class="kpi-lbl">Ditolak</div>
    <div class="kpi-val v-red">18</div>
    <div class="kpi-foot">Semak sebab penolakan</div>
  </div>
</div>
"""

TOPBAR = """
<div class="topbar">
  <button type="button" class="topbar-menu" aria-label="Buka menu">
    <svg width="16" height="16" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M3 5a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zm0 5a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zm0 5a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1z"/></svg>
  </button>
  <span class="topbar-title">Papan Pemuka</span>
  <div class="topbar-cari">
    <button type="button" class="hdr-cari" aria-label="Cari">
      <svg width="15" height="15" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="8.75" cy="8.75" r="5.75"/><path d="m13 13 4.25 4.25"/></svg>
      <span class="hdr-cari-teks">Cari modul, halaman atau permohonan</span>
      <kbd class="cp-kekunci hdr-cari-kekunci">Ctrl K</kbd>
    </button>
  </div>
  <div class="topbar-right">
    <div class="oku"><button type="button" class="hdr-oku" aria-label="Aksesibiliti">
      <svg width="15" height="15" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M10 3a2 2 0 100 4 2 2 0 000-4zM6 8h8v2H6zM10 10v7"/></svg>
    </button></div>
    <button type="button" class="hdr-peta" aria-label="Peta aliran">
      <svg width="15" height="15" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M7 3.5 2.75 5.25v11.25L7 14.75l6 1.75 4.25-1.75V3.5L13 5.25 7 3.5Z"/></svg>
      <span class="hdr-peta-teks">Peta aliran</span>
    </button>
    <a href="#" class="hdr-soalan"><svg width="15" height="15" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M18 10a8 8 0 11-16 0 8 8 0 0116 0z"/></svg><span class="hdr-soalan-teks">Soalan</span></a>
    <div class="lnt"><button type="button" class="btn-ghost notif-btn" aria-label="Notifikasi">
      <svg width="16" height="16" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M10 2a6 6 0 00-6 6v3.586l-.707.707A1 1 0 004 14h12a1 1 0 00.707-1.707L16 11.586V8a6 6 0 00-6-6z"/></svg>
    </button></div>
    <a href="#" class="btn-primary" aria-label="Buat Permohonan">
      <svg width="12" height="12" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M10 3a1 1 0 011 1v5h5a1 1 0 110 2h-5v5a1 1 0 11-2 0v-5H4a1 1 0 110-2h5V4a1 1 0 011-1z"/></svg>
      <span class="topbar-cta-teks">Buat Permohonan</span>
    </a>
    <div class="prof-wrap"><button type="button" class="prof-akaun" aria-label="Akaun">
      <span class="prof-akaun-teks" aria-hidden="true"><span class="prof-akaun-nama">Syarikat Contoh</span><span class="prof-akaun-peranan">Pemilik</span></span>
      <span class="prof-btn" aria-hidden="true">S</span>
    </button></div>
  </div>
</div>
"""

SIDEBAR = """
<nav id="industri-sidebar" class="sidebar" aria-label="Menu portal industri">
  <div class="sidebar-top">
    <a href="#" class="brand-anchor">
      <span class="brand-tanda"><span class="brand-daun"></span></span>
      <span class="brand-teks"><span class="brand-nama">my<span>LRMP</span></span><span class="brand-jabatan">Jabatan Pertanian</span></span>
    </a>
  </div>
  <div class="sidebar-body">
    %NAV%
  </div>
  <div class="sidebar-kaki">
    <button type="button" class="sidebar-togol" aria-label="Kecilkan menu" aria-expanded="true">
      <svg width="18" height="18" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M16 5l-5 5 5 5M10 5l-5 5 5 5"/></svg>
      <span class="sidebar-togol-teks" aria-hidden="true">Kecilkan menu</span>
    </button>
  </div>
</nav>
"""

def page(title, shell_class, body_inner, extra_style=""):
    return f"""<!doctype html>
<html lang="ms"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{CSS_HREF}">
<style>
/* ==== extracted from resources/js/Layouts/IndustriLayout.vue lines 344-762 ==== */
{style}
</style>
<style>{extra_style}</style>
</head>
<body>
<div class="{shell_class}">
{body_inner}
</div>
</body></html>
"""

company = page(
    "QA harness - company",
    "industri-shell portal-shell",
    SIDEBAR.replace("%NAV%", nav_html(NAV)) + f"""
<div class="main">
{TOPBAR}
<main id="kandungan" class="main-content" tabindex="-1">
{KPI_ROW}
<div style="height:1400px"></div>
</main>
</div>""")

# ---- officer shell: styles live in app.css only, no <style> block in the SFC ----
TILES = "\n".join(
    f'<div class="mod-tile rvp-tile{" live" if i % 3 else ""}">'
    f'<div class="mod-tile-top"><span class="mod-tile-icon">&#9635;</span><span class="mod-code">M{i:02d}</span></div>'
    f'<div class="mod-tile-name">Modul {i}</div>'
    f'<div class="mod-tile-desc">Perihalan ringkas modul {i} untuk pegawai.</div>'
    f'<div class="mod-tile-foot">Buka <span class="mod-tile-arrow">&#8594;</span></div></div>'
    for i in range(1, 12))

OFF_NAV = "\n".join(
    f'<a class="nav-a{" active" if i == 0 else ""}" href="#"><span class="nav-ic">&#9635;</span>'
    f'<span class="nav-nama">Item {i}</span></a>' for i in range(1, 15))

officer = page(
    "QA harness - officer",
    "pegawai-shell portal-shell",
    f"""
<nav id="pegawai-sidebar" class="sidebar rvp-sidebar" aria-label="Menu portal pegawai">
  <div class="sidebar-top"><a href="#" class="brand-anchor"><span class="brand-tanda"><span class="brand-daun"></span></span>
    <span class="brand-teks"><span class="brand-nama">my<span>LRMP</span></span><span class="brand-jabatan">Jabatan Pertanian</span></span></a></div>
  <div class="sidebar-body rvp-nav">
    <div class="nav-sec nav-sec-utama">Kerja saya</div>
    {OFF_NAV}
  </div>
  <div class="sidebar-kaki"><button type="button" class="sidebar-togol" aria-label="Kecilkan menu">
    <svg width="18" height="18" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M16 5l-5 5 5 5M10 5l-5 5 5 5"/></svg>
    <span class="sidebar-togol-teks" aria-hidden="true">Kecilkan menu</span></button></div>
</nav>
<div class="main">
  <div class="topbar rvp-topbar">
    <button type="button" class="topbar-menu" aria-label="Buka menu"><svg width="16" height="16" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M3 5a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1z"/></svg></button>
    <span class="topbar-title">Papan Pemuka</span>
    <div class="topbar-cari"><button type="button" class="hdr-cari" aria-label="Cari"><svg width="15" height="15" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="8.75" cy="8.75" r="5.75"/></svg><span class="hdr-cari-teks">Cari</span></button></div>
    <div class="topbar-right">
      <div class="oku"><button type="button" class="hdr-oku" aria-label="Aksesibiliti"></button></div>
      <button type="button" class="hdr-peta" aria-label="Peta aliran"><svg width="15" height="15" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M7 3.5 2.75 5.25v11.25L7 14.75l6 1.75 4.25-1.75V3.5L13 5.25 7 3.5Z"/></svg></button>
      <div class="lnt"><button type="button" class="btn-ghost notif-btn" aria-label="Notifikasi"></button></div>
      <div class="prof-wrap"><button type="button" class="prof-akaun" aria-label="Akaun"><span class="prof-btn" aria-hidden="true">P</span></button></div>
      <a href="#" class="topbar-logo" aria-label="myLRMP">LRMP</a>
    </div>
  </div>
  <main class="main-content">
    <div class="module-grid">{TILES}</div>
    <div style="height:1400px"></div>
  </main>
</div>""")

(OUT / "harness-company.html").write_text(company, encoding="utf-8")
(OUT / "harness-officer.html").write_text(officer, encoding="utf-8")

report = {
    "sfc": "resources/js/Layouts/IndustriLayout.vue",
    "style_block_lines": [start + 1, end + 1],
    "style_chars": len(style),
    "braces": [style.count("{"), style.count("}")],
    "clamp_1240": style.count("max-width: 1240px"),
    "clamp_1100": style.count("max-width: 1100px"),
    "app_css_lines": append.count("\n") + 1,
    "skrin_anchors": append.count("\u2550\u2550\u2550 Skrin:"),
    "media_queries_in_style": len(re.findall(r"@media", style)),
    "harnesses": ["harness-company.html", "harness-officer.html"],
}
(OUT / "harness-build.txt").write_text(json.dumps(report, indent=1), encoding="utf-8")
print(json.dumps(report, indent=1))
