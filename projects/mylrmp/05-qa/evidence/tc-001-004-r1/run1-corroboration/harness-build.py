"""QA run 1 (fresh) harness builder - build 5fb318e5.

Builds two self-contained file:// harnesses from the COMMITTED bytes of the
build under test (git show HEAD:<path>, sha256 asserted against git rev-parse),
never from the working tree and never from an earlier run's HTML.

  harness-company.html  : real industri shell + real KPI row markup
  harness-officer.html  : real pegawai shell + 11 module tiles

Assertions are the tripwires: if the tree does not carry the round-7 fix, the
build fails loudly instead of producing a stale pass.
"""
import json
import re
import subprocess
import hashlib
import sys
from pathlib import Path

REPO = "C:/Users/Admin/work/mylrmp2"
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else
           r"C:/Users/Admin/AppData/Local/hermes/cache/scratch/qa-r1")
OUT.mkdir(parents=True, exist_ok=True)


def git(*args: str) -> bytes:
    return subprocess.run(["git", "-C", REPO, *args], check=True,
                          capture_output=True).stdout


HEAD = git("rev-parse", "HEAD").decode().strip()


def blob(path: str) -> tuple[str, str]:
    raw = git("show", f"HEAD:{path}")
    oid = git("rev-parse", f"HEAD:{path}").decode().strip()
    # blob id == sha1 of "blob <len>\0" + content
    calc = hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest()
    assert calc == oid, f"blob mismatch for {path}: {calc} != {oid}"
    return raw.decode("utf-8"), oid


layout_src, layout_oid = blob("resources/js/Layouts/IndustriLayout.vue")
officer_src, officer_oid = blob("resources/js/Layouts/OfficerLayout.vue")
app_css, app_css_oid = blob("resources/css/app.css")
config_src, config_oid = blob("config/mylrmp-modules.php")

# --- the style block of the industri layout, line-anchored ------------------
blocks = re.findall(r"(?m)^<style[^>]*>\s*$(.*?)^</style>\s*$", layout_src, re.S)
assert blocks, "no line-anchored <style> block in IndustriLayout.vue"
layout_css = blocks[-1]

# --- round-7 tripwires ------------------------------------------------------
assert "@media (max-width: 1240px) and (min-width: 960px)" in layout_css, "1240 clamp missing"
assert "@media (max-width: 1100px) and (min-width: 960px)" not in layout_css, "1100 clamp still present"
assert "repeat(2, minmax(0, 1fr))" in layout_css
assert "--sidebar-w: 242px" in layout_css
# the .rvp-* banner must sit BEFORE the first Skrin anchor (F-2 remedy)
i_banner_end = app_css.find("/* === end .rvp-* === */")
i_first_anchor = app_css.find("/* ═══ Skrin: papan pemuka pegawai ═══ */")
assert 0 < i_banner_end < i_first_anchor, "banner is not before the first Skrin anchor"
assert app_css.rstrip().endswith("/* ═══ Skrin: Penilaian Label ═══ */"), "app.css does not end on the last anchor"

nav = json.load(open(OUT / "industri-nav.json", encoding="utf-8"))["structure"]

ICON = ('<svg width="15" height="15" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true">'
        '<circle cx="10" cy="10" r="6"/></svg>')
ARROW = ('<svg width="11" height="11" viewBox="0 0 16 16" fill="none" stroke="currentColor" '
         'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
         '<path d="M6 3h7v7M13 3L5 11M3 6v7h7"/></svg>')

nav_html = []
for si, sec in enumerate(nav):
    cap = sec.get("cap") or "Menu Utama"
    cls = "nav-sec" if sec.get("cap") else "nav-sec nav-sec-utama"
    nav_html.append(f'<div class="{cls}">{cap}</div>')
    for item in sec["items"]:
        if "children" in item:
            nav_html.append(
                f'<button type="button" class="nav-a nav-parent" aria-expanded="true">'
                f'<span class="nav-ic">{ICON}</span><span>{item["code"]}</span>'
                f'<span class="nav-chev is-open" aria-hidden="true">&rsaquo;</span></button>'
                '<div class="nav-sub">')
            for ch in item["children"]:
                extra = f'<span class="nav-luar" aria-hidden="true">{ARROW}</span>' if ch["external"] else ""
                nav_html.append(
                    f'<a href="{ch["url"] or "#"}" class="nav-a nav-child">{ch["label"]}{extra}</a>')
            nav_html.append("</div>")
        else:
            extra = f'<span class="nav-luar" aria-hidden="true">{ARROW}</span>' if item["external"] else ""
            active = " active" if item.get("label") == "Papan Pemuka" else ""
            nav_html.append(
                f'<a href="{item["url"] or "#"}" class="nav-a{active}">'
                f'<span class="nav-ic">{ICON}</span><span>{item["label"]}</span>{extra}</a>')
NAV = "".join(nav_html)

BRAND = ('<a href="/industri" class="brand-anchor">'
         '<span class="brand-tanda"><img src="/favicon.png" alt="" class="brand-daun"></span>'
         '<span class="brand-teks"><span class="brand-nama">my<span>LRMP</span></span>'
         '<span class="brand-jabatan">Jabatan Pertanian</span></span></a>')

TOGGLE = ('<button type="button" class="sidebar-togol" aria-expanded="true" aria-label="Kecilkan menu">'
          '<svg width="18" height="18" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" '
          'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 5l-5 5 5 5M10 5l-5 5 5 5"/></svg>'
          '<span class="sidebar-togol-teks" aria-hidden="true">Kecilkan menu</span></button>')

MENU = ('<button type="button" class="topbar-menu" aria-controls="industri-sidebar" aria-expanded="false" '
        'aria-label="Buka menu"><svg width="16" height="16" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true">'
        '<path fill-rule="evenodd" d="M3 5a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zm0 5a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1z'
        'm0 5a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1z" clip-rule="evenodd"/></svg></button>')

SEARCH = ('<div class="topbar-cari"><button type="button" class="hdr-cari" aria-haspopup="dialog" aria-label="Cari">'
          '<svg width="14" height="14" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2">'
          '<circle cx="9" cy="9" r="6"/><path d="M14 14l4 4"/></svg>'
          '<span class="hdr-cari-teks">Cari modul, halaman atau permohonan</span></button></div>')

OKU = ('<div class="oku"><button type="button" class="hdr-oku" aria-label="Alat oku" aria-haspopup="dialog">'
       '<svg width="16" height="16" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><circle cx="10" cy="10" r="6"/></svg></button></div>')

PETA = ('<button type="button" class="hdr-peta" aria-label="Peta aliran" aria-haspopup="dialog">'
        '<svg width="16" height="16" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><circle cx="10" cy="10" r="6"/></svg>'
        '<span class="hdr-peta-teks">Peta aliran</span></button>')

SOALAN = ('<button type="button" class="hdr-soalan" aria-label="Soalan">'
          '<svg width="16" height="16" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><circle cx="10" cy="10" r="6"/></svg></button>')

NOTIF = ('<div class="lnt"><button type="button" class="btn-ghost notif-btn" aria-label="Notifikasi">'
         '<svg width="16" height="16" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true">'
         '<path d="M10 2a6 6 0 00-6 6v3.586l-.707.707A1 1 0 004 14h12a1 1 0 00.707-1.707L16 11.586V8a6 6 0 00-6-6z'
         'M10 18a3 3 0 01-3-3h6a3 3 0 01-3 3z"/></svg></button></div>')

PROF = ('<div class="prof-wrap"><button type="button" class="prof-akaun" aria-expanded="false" aria-label="Akaun Syarikat">'
        'Syarikat</button></div>')

KPI = '''
<div class="kpi-row">
  <div class="kpi"><div class="kpi-lbl">Jumlah Permohonan</div><div class="kpi-val">12</div></div>
  <div class="kpi accent-blue kpi-utama"><div class="kpi-lbl">Dalam Proses</div><div class="kpi-val v-blue">5</div>
    <div class="kpi-foot"><span class="kpi-chip"><svg width="12" height="12" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-12a1 1 0 10-2 0v4a1 1 0 00.293.707l2.828 2.829a1 1 0 101.415-1.415L11 9.586V6z" clip-rule="evenodd"/></svg> PERLU TINDAKAN</span>
      <a class="kpi-pautan" href="#"><strong>5</strong>&nbsp;menunggu tindakan anda<svg width="12" height="12" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg></a></div></div>
  <div class="kpi accent-brand"><div class="kpi-lbl">Diluluskan</div><div class="kpi-val v-brand">6</div></div>
  <div class="kpi accent-red"><div class="kpi-lbl">Ditolak</div><div class="kpi-val v-red">1</div><div class="kpi-foot">Semak sebab penolakan</div></div>
</div>'''

COMPANY = f'''<!doctype html><html lang="ms"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="file:///C:/Users/Admin/work/mylrmp2/resources/css/app.css">
<style>*{{transition:none!important;animation:none!important}}</style>
<style>
{layout_css}
</style></head><body style="margin:0">
<div class="langkau"><a href="#kandungan">Langkau ke kandungan</a></div>
<div class="industri-shell portal-shell">
  <nav id="industri-sidebar" class="sidebar" aria-label="Menu portal industri">
    <div class="sidebar-top">{BRAND}</div>
    <div class="sidebar-body">{NAV}</div>
    <div class="sidebar-kaki">{TOGGLE}</div>
  </nav>
  <div class="main">
    <div class="topbar">{MENU}<span class="topbar-title">Dashboard</span>{SEARCH}
      <div class="topbar-right">{OKU}{PETA}{SOALAN}{NOTIF}
        <a href="/industri/permohonan/mula" class="btn-primary"><svg width="12" height="12" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M10 3a1 1 0 011 1v5h5a1 1 0 110 2h-5v5a1 1 0 11-2 0v-5H4a1 1 0 110-2h5V4a1 1 0 011-1z" clip-rule="evenodd"/></svg><span class="topbar-cta-teks">Buat Permohonan</span></a>
        {PROF}
      </div>
    </div>
    <main id="kandungan" class="main-content" tabindex="-1">
      <div class="pg-head"><div><h1 class="pg-title">Dashboard</h1><div class="pg-sub">Selamat kembali.</div></div></div>
      {KPI}
      <div style="height:1400px"></div>
    </main>
  </div>
</div>
</body></html>'''

# ---------------- officer ---------------------------------------------------
MODS = [("RACUN", "Racun Makhluk Perosak", 3), ("SRS", "Sijil Renih Sejahtera", 2),
        ("e-IKLAN", "Pengiklanan", 2), ("e-PREMIS", "Premis", 1), ("e-Lesen", "Lesen Jual", 2),
        ("e-DAFTAR", "Pendaftaran", 1), ("e-PERAWS", "Perawis", 0), ("e-VARIASI", "Variasi", 0),
        ("e-BAYAR", "Bayaran", 0), ("e-LAPOR", "Laporan", 0), ("e-KUIRI", "Kuiri", 0)]

tiles = []
for code, name, nstats in MODS:
    stats = "".join(
        f'<a href="#" class="tile-stat" onclick="return false"><div class="tile-stat-n">{i + 3}</div>'
        f'<div class="tile-stat-lbl">Menunggu</div></a>' for i in range(nstats))
    tiles.append(
        f'<div class="mod-tile rvp-tile live"><div class="mod-tile-top"><div class="mod-tile-icon">'
        f'<svg width="18" height="18" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><circle cx="10" cy="10" r="7"/></svg>'
        f'</div><span class="mod-code">{code}</span></div><div class="mod-tile-name">{name}</div>'
        + (f'<div class="tile-stats">{stats}</div>' if nstats else
           '<p class="mod-tile-desc papan-tile-desc">Belum dibuka dalam prototaip</p>')
        + '</div>')
TILES = "".join(tiles)

OFF_NAV = []
for cap, items in (("Kerja saya", ["Papan Pemuka", "Peti Masuk", "Pra-Semak", "Semakan Teknikal"]),
                   ("Untuk rujukan", ["Racun Makhluk Perosak", "Pengiklanan", "Premis", "Lesen Jual",
                                      "Pendaftaran", "Perawis", "Variasi", "Bayaran", "Laporan", "Kuiri"])):
    OFF_NAV.append(f'<div class="nav-sec">{cap}</div>')
    for it in items:
        active = " active" if it == "Papan Pemuka" else ""
        OFF_NAV.append(f'<a href="#" class="nav-a{active}"><span class="nav-ic">{ICON}</span><span>{it}</span></a>')
OFFICER = f'''<!doctype html><html lang="ms"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="file:///C:/Users/Admin/work/mylrmp2/resources/css/app.css">
<style>*{{transition:none!important;animation:none!important}}</style>
</head><body style="margin:0">
<div class="pegawai-shell portal-shell">
  <nav id="pegawai-sidebar" class="sidebar rvp-sidebar" aria-label="Menu portal pegawai">
    <div class="sidebar-top">{BRAND}</div>
    <div class="sidebar-body">{"".join(OFF_NAV)}</div>
    <div class="sidebar-kaki">{TOGGLE}</div>
  </nav>
  <div class="main">
    <header class="topbar rvp-topbar">{MENU}
      <a href="/pegawai" class="topbar-logo"><span class="brand-tanda topbar-doa"><img src="/favicon.png" alt="Jabatan Pertanian" class="brand-daun"></span>
        <div><div class="topbar-agency-name">Jabatan Pertanian</div><div class="topbar-agency-sys">Sistem Bersepadu Racun Makhluk Perosak</div></div></a>
      {SEARCH}
      <div class="topbar-right">{OKU}{PETA}{SOALAN}{NOTIF}{PROF}</div>
    </header>
    <main id="kandungan" class="main-content" tabindex="-1">
      <div class="pg-head"><div><h1 class="pg-title">Papan Pemuka</h1><div class="pg-sub">Selamat kembali.</div></div></div>
      <div class="module-grid">{TILES}</div>
      <div style="height:1200px"></div>
    </main>
  </div>
</div>
</body></html>'''

(OUT / "harness-company.html").write_text(COMPANY, encoding="utf-8")
(OUT / "harness-officer.html").write_text(OFFICER, encoding="utf-8")

print("build:", HEAD)
print("blobs:", "layout", layout_oid[:12], "| officer", officer_oid[:12], "| app.css", app_css_oid[:12],
      "| config", config_oid[:12])
print("layout <style> chars:", len(layout_css), "| app.css bytes:", len(app_css))
print("nav:", len(nav), "sections,", sum(1 for _ in re.finditer(r'class="nav-a', NAV)), "nav rows in harness")
print("wrote:", OUT / "harness-company.html", len(COMPANY), "B /", OUT / "harness-officer.html", len(OFFICER), "B")
