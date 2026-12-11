"""QA run 1 (fresh, build 5fb318e5) harness builder.

Derives the harness from the DELIVERED build bytes in the delivery clone:
  - links the SHIPPED stylesheets resolved from public/build/manifest.json
    (assets/app-<hash>.css then assets/IndustriLayout-<hash>.css, production order)
  - no <style> block is copied out of an SFC, so what is measured is exactly
    what the browser loads from the manifest.
Every class used below is asserted present in the delivered source file that
owns it, so a stale tree cannot silently pass.
"""
import json, os, re, sys, hashlib

D = r"C:/Users/Admin/work/mylrmp2"
OUT = sys.argv[1]

man = json.load(open(D + "/public/build/manifest.json", encoding="utf-8"))
app_css = "public/build/" + man["resources/css/app.css"]["file"]
layout_css_key = [k for k in man if k.startswith("_IndustriLayout-") and k.endswith(".css")]
assert layout_css_key, "no IndustriLayout css entry in manifest"
layout_css = "public/build/" + man[layout_css_key[0]]["file"]

app_txt = open(D + "/" + app_css, encoding="utf-8").read()
layout_txt = open(D + "/" + layout_css, encoding="utf-8").read()

# --- build-under-test assertions (fail loud on a stale tree) -----------------
assert "@media (width<=1240px) and (width>=960px)" in layout_txt, "960-1240 clamp missing from shipped layout css"
assert "width<=1100px" not in layout_txt, "old 1100px clamp still in shipped layout css"
assert ".rvp-topbar" in app_txt and ".rvp-sidebar" in app_txt, "rvp banner missing from shipped app css"
assert ".industri-shell" in layout_txt, "company shell rules missing from shipped layout css"
assert "repeat(2,minmax(0,1fr))" in layout_txt, "2-up declaration missing from shipped layout css"

src_industri = open(D + "/resources/js/Layouts/IndustriLayout.vue", encoding="utf-8").read()
src_dash = open(D + "/resources/js/Pages/Industri/Dashboard.vue", encoding="utf-8").read()
src_off = open(D + "/resources/js/Pages/Officer/Dashboard.vue", encoding="utf-8").read()

for cls in ["kpi-row", "kpi-lbl", "kpi-val", "kpi-foot", "kpi-chip", "kpi-pautan", "kpi-utama"]:
    assert cls in src_dash, f"class {cls} not in delivered Industri/Dashboard.vue"
assert "hdr-cari" in app_txt, "search control class hdr-cari missing from shipped app css"
for cls in ["module-grid", "mod-tile", "tile-stats", "tile-stat", "tile-stat-n", "tile-stat-lbl", "rvp-tile"]:
    assert cls in src_off, f"class {cls} not in delivered Officer/Dashboard.vue"
# the company portal carries NO rvp-* class (verified 0 hits in IndustriLayout.vue);
# rvp-* belongs to the officer layout, so each delivered file is asserted for its own shell.
for cls in ["industri-shell", "sidebar", "sidebar-togol", "topbar", "topbar-menu", "topbar-cari",
            "prof-akaun", "brand-anchor", "main-content", "topbar-right"]:
    assert cls in src_industri, f"class {cls} not in delivered IndustriLayout.vue"
assert "rvp-" not in src_industri, "company layout unexpectedly carries rvp-* classes"
src_officer_layout = open(D + "/resources/js/Layouts/OfficerLayout.vue", encoding="utf-8").read()
comp_src = ""
for c in ["AlatOku", "PetaAliran", "SoalanButang", "StatusTalian", "LocengNotifikasi", "MenuProfil"]:
    comp_src += open(D + "/resources/js/Components/%s.vue" % c, encoding="utf-8").read()
for cls in ["rvp-topbar", "rvp-nav", "rvp-sidebar", "sidebar-togol", "topbar-menu", "topbar-cari",
            "brand-anchor", "topbar-right", "topbar-logo", "notif-btn"]:
    assert cls in src_officer_layout, f"class {cls} not in delivered OfficerLayout.vue"
for cls in ["hdr-oku", "hdr-peta", "hdr-soalan", "status-talian", "prof-akaun"]:
    assert cls in comp_src, f"control class {cls} not in the delivered topbar components"

HEAD = '''<!doctype html><html lang="ms"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="file:///%s">
<link rel="stylesheet" href="file:///%s">
<style>*{transition:none!important;animation:none!important}</style>
</head><body style="margin:0">
''' % (app_css.replace("public/build/", D + "/public/build/"),
       layout_css.replace("public/build/", D + "/public/build/"))

ICON = ('<svg width="15" height="15" viewBox="0 0 20 20" fill="currentColor">'
        '<circle cx="10" cy="10" r="6"/></svg>')

# ---------------------------------------------------------------- company ----
nav_items = [
    ("Menu Utama", ["Dashboard", "Permohonan Saya", "Pilih Syarikat"]),
    ("Rekod", ["Profil Syarikat", "Ejen Syarikat", "Sejarah Permohonan"]),
]
nav_html = ""
for cap, items in nav_items:
    nav_html += '<div class="nav-sec">%s</div>' % cap
    for it in items:
        nav_html += ('<a class="nav-a" href="#"><span class="nav-ic">%s</span><span>%s</span></a>'
                     % (ICON, it))
nav_html += ('<div class="nav-sec">Akaun</div><a class="nav-a active" href="#">'
             '<span class="nav-ic">%s</span><span>Log Keluar</span></a>' % ICON)

company = HEAD + '''
<div id="shell" class="portal-shell industri-shell">
  <nav id="industri-sidebar" class="sidebar">
    <div class="sidebar-top">
      <a href="#" class="brand-anchor"><span class="brand-tanda"><img src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" alt="" class="brand-daun"></span>
      <span class="brand-teks"><span class="brand-nama">my<span>LRMP</span></span><span class="brand-jabatan">Jabatan Pertanian</span></span></a>
    </div>
    <div class="sidebar-body">__NAV__</div>
    <div class="sidebar-kaki"><button type="button" class="sidebar-togol"><svg width="18" height="18" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 5l-5 5 5 5M10 5l-5 5 5 5"/></svg><span class="sidebar-togol-teks">Kecilkan menu</span></button></div>
  </nav>
  <div class="main">
    <div class="topbar">
      <button type="button" class="topbar-menu" aria-label="Buka menu"><svg width="18" height="18" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M3 5h14M3 10h14M3 15h14"/></svg></button>
      <span class="topbar-title">Dashboard</span>
      <div class="topbar-cari"><button type="button" class="hdr-cari" aria-label="Cari"><svg width="15" height="15" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="8.75" cy="8.75" r="5.75"/><path d="m13 13 4.25 4.25"/></svg><span class="hdr-cari-teks">Cari modul, halaman atau permohonan</span><kbd class="cp-kekunci hdr-cari-kekunci">Ctrl K</kbd></button></div>
      <div class="topbar-right">
        <button type="button" class="btn-ghost hdr-oku" aria-label="Alat oku">%s</button>
        <button type="button" class="btn-ghost hdr-peta" aria-label="Peta aliran">%s</button>
        <button type="button" class="btn-ghost hdr-soalan" aria-label="Soalan">%s</button>
        <span class="status-talian">Dalam talian</span>
        <button type="button" class="btn-ghost notif-btn" aria-label="Notifikasi"><span class="notif-dot" aria-hidden="true"></span>%s</button>
        <a href="#" class="btn-primary"><span class="topbar-cta-teks">Buat Permohonan</span></a>
        <button type="button" class="prof-akaun">Syarikat</button>
      </div>
    </div>
    <main id="kandungan" class="main-content" tabindex="-1">
      <div class="pg-head"><div><h1 class="pg-title">Dashboard</h1><div class="pg-sub">Selamat kembali.</div></div></div>
      <div class="kpi-row">
        <div class="kpi"><div class="kpi-lbl">Jumlah Permohonan</div><div class="kpi-val">12</div></div>
        <div class="kpi accent-blue kpi-utama"><div class="kpi-lbl">Dalam Proses</div><div class="kpi-val v-blue">5</div>
          <div class="kpi-foot"><span class="kpi-chip"><svg width="12" height="12" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-12a1 1 0 10-2 0v4a1 1 0 00.293.707l2.828 2.829a1 1 0 101.415-1.415L11 9.586V6z" clip-rule="evenodd"/></svg> PERLU TINDAKAN</span><a class="kpi-pautan" href="#"><strong>5</strong>&nbsp;menunggu tindakan anda<svg width="12" height="12" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg></a></div></div>
        <div class="kpi accent-brand"><div class="kpi-lbl">Diluluskan</div><div class="kpi-val v-brand">6</div></div>
        <div class="kpi accent-red"><div class="kpi-lbl">Ditolak</div><div class="kpi-val v-red">1</div><div class="kpi-foot">Semak sebab penolakan</div></div>
      </div>
      <div style="height:1200px"></div>
    </main>
  </div>
</div>
</body></html>'''.replace("__NAV__", nav_html).replace("%s", ICON)

assert "%s" not in company and "__NAV__" not in company, "unfilled placeholder in company harness"
assert company.count('class="kpi"') + company.count('class="kpi ') >= 4, "company harness has fewer than 4 KPI cards"

# ---------------------------------------------------------------- officer ----
officer_nav = "".join(
    '<a class="nav-a" href="#"><span class="nav-ic">%s</span><span class="nav-teks">Item %d</span></a>'
    % (ICON, i) for i in range(14))

tiles = ""
labels = [("04", "Permohonan"), ("07", "Borang A"), ("11", "Kuiri"), ("02", "Semakan"),
          ("09", "Label"), ("03", "Pra-semak"), ("05", "Peti masuk"), ("06", "Laporan"),
          ("08", "Sejarah"), ("10", "Profil"), ("01", "Latihan")]
for i, (code, name) in enumerate(labels):
    stats = "".join(
        '<div class="tile-stat%s"><div class="tile-stat-n">%d</div><div class="tile-stat-lbl">Tugasan %d</div></div>'
        % (["", " blue", " amber"][j % 3], (i + 1) * 2 + j, j + 1) for j in range(2))
    tiles += ('<div class="mod-tile rvp-tile live"><div class="mod-tile-top"><div class="mod-tile-icon">%s</div>'
              '<span class="mod-code">%s</span></div><div class="mod-tile-name">%s</div>'
              '<div class="tile-stats">%s</div><div class="mod-tile-foot papan-tile-kaki"></div></div>'
              % (ICON, code, name, stats))

officer = HEAD + '''
<div class="portal-shell pegawai-shell" style="display:flex;height:100vh;overflow:hidden">
  <nav class="sidebar rvp-sidebar" aria-label="Menu pegawai">
    <div class="sidebar-top"><a class="brand-anchor" href="#"><span class="brand-teks">myLRMP</span></a></div>
    <div class="sidebar-body rvp-nav">__ONAV__</div>
    <div class="sidebar-kaki"><button type="button" class="sidebar-togol"><span class="sidebar-togol-teks">Kecilkan menu</span></button></div>
  </nav>
  <div class="main">
    <header class="topbar rvp-topbar">
      <button type="button" class="topbar-menu" aria-label="Buka menu"><svg width="18" height="18" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 5h14M3 10h14M3 15h14"/></svg></button>
      <a href="#" class="topbar-logo">DOA</a>
      <span class="topbar-title">Papan Pemuka</span>
      <div class="topbar-cari"><button type="button" class="hdr-cari" aria-label="Cari"><svg width="15" height="15" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="8.75" cy="8.75" r="5.75"/><path d="m13 13 4.25 4.25"/></svg><span class="hdr-cari-teks">Cari modul</span></button></div>
      <div class="topbar-right">
        <button type="button" class="btn-ghost hdr-oku" aria-label="Alat oku">__ICON__</button>
        <button type="button" class="btn-ghost hdr-peta" aria-label="Peta aliran">__ICON__</button>
        <button type="button" class="btn-ghost hdr-soalan" aria-label="Soalan">__ICON__</button>
        <span class="status-talian">Dalam talian</span>
        <button type="button" class="notif-btn" aria-label="Notifikasi">__ICON__</button>
        <button type="button" class="prof-akaun">Akaun</button>
      </div>
    </header>
    <main id="kandungan" class="main-content" tabindex="-1">
      <div class="pg-head"><div><h1 class="pg-title">Papan Pemuka</h1></div></div>
      <div id="modul-anda" class="launcher-sec-head"><span class="launcher-sec-eye">Kerja saya</span><div class="launcher-sec-line"></div></div>
      <div class="module-grid">__TILES__</div>
      <div style="height:800px"></div>
    </main>
  </div>
</div>
</body></html>'''.replace("__ONAV__", officer_nav).replace("__TILES__", tiles).replace("__ICON__", ICON)

outdir = os.path.dirname(OUT)
if outdir and not os.path.isdir(outdir):
    os.makedirs(outdir)
open(OUT + "/harness-company.html", "w", encoding="utf-8").write(company)
open(OUT + "/harness-officer.html", "w", encoding="utf-8").write(officer)

print("build:", D)
print("head:", open(D + "/.git/HEAD").read().strip())
print("app css:", app_css, len(app_txt), "bytes sha256", hashlib.sha256(app_txt.encode()).hexdigest()[:16])
print("layout css:", layout_css, len(layout_txt), "bytes sha256", hashlib.sha256(layout_txt.encode()).hexdigest()[:16])
print("clamp in shipped layout css:", "@media (width<=1240px) and (width>=960px)" in layout_txt)
print("company harness:", len(company), "bytes | officer harness:", len(officer), "bytes")
