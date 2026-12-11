import re, os, sys

CLONE = r"C:/Users/Admin/work/mylrmp2"
OUT = os.path.join(os.environ["TMPDIR"], "qa-r1-harness")
os.makedirs(OUT, exist_ok=True)
APP = CLONE + "/resources/css/app.css"

def style_block(path):
    src = open(path, encoding="utf-8").read()
    m = re.search(r"^<style>\s*$(.*?)^</style>\s*$", src, re.S | re.M)
    if not m:
        return ""   # OfficerLayout.vue has no <style> block: all officer CSS is in app.css
    return m.group(1)

# variant A = committed build (origin/irfan_dev), variant B = working tree (R6 fix)
css_build = style_block(os.environ["TMPDIR"] + "/head-ind.vue")
css_wt = style_block(CLONE + "/resources/js/Layouts/IndustriLayout.vue")

TOPBAR = """<header class="topbar">
<button type="button" class="topbar-menu" aria-label="Buka menu"><svg width="20" height="20"></svg></button>
<div class="topbar-title">Papan Pemuka</div>
<div class="topbar-cari"><button type="button" class="hdr-cari" aria-label="Cari"><svg width="16" height="16"></svg></button></div>
<div class="topbar-right">
<button type="button" class="hdr-oku" aria-label="Alat oku"><svg width="16" height="16"></svg></button>
<button type="button" class="hdr-peta" aria-label="Peta"><svg width="16" height="16"></svg></button>
<button type="button" class="notif-btn" aria-label="Notifikasi"><svg width="16" height="16"></svg></button>
<button type="button" class="prof-akaun" aria-label="Akaun">A</button>
<button type="button" class="btn-primary"><span class="topbar-cta-teks">Mohon</span></button>
</div></header>"""

def sidebar(n):
    rows = "".join('<a class="nav-a" href="#"><span class="nav-ic"><svg width="18" height="18"></svg></span><span class="nav-teks">Item %d</span></a>' % i for i in range(n))
    return ('<nav class="sidebar" aria-label="Menu">'
            '<div class="sidebar-top"><a class="brand-anchor" href="#"><span class="brand-teks">myLRMP</span></a></div>'
            '<div class="sidebar-body">' + rows + '</div>'
            '<div class="sidebar-kaki"><button type="button" class="sidebar-togol"><span class="sidebar-togol-teks">Kecilkan</span></button></div>'
            '</nav>')

KPI = """<div class="kpi-row">
<div class="kpi"><div class="kpi-lbl">Jumlah Permohonan</div><div class="kpi-val">12</div></div>
<div class="kpi accent-blue kpi-utama"><div class="kpi-lbl">Dalam Proses</div><div class="kpi-val v-blue">5</div>
<div class="kpi-foot"><span class="kpi-chip">PERLU TINDAKAN</span><a class="kpi-pautan" href="#"><strong>5</strong>&nbsp;menunggu tindakan anda</a></div></div>
<div class="kpi accent-brand"><div class="kpi-lbl">Diluluskan</div><div class="kpi-val v-brand">6</div></div>
<div class="kpi accent-red"><div class="kpi-lbl">Ditolak</div><div class="kpi-val v-red">1</div><div class="kpi-foot">Semak sebab penolakan</div></div>
</div>"""

def company_page(css):
    return ('<!doctype html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<link rel="stylesheet" href="file:///' + APP + '">'
            '<style>\n' + css + '\n</style></head><body style="margin:0">'
            '<div class="portal-shell industri-shell" style="display:flex;height:100vh;overflow:hidden">'
            + sidebar(16) +
            '<div class="main">' + TOPBAR + '<main class="main-content">' + KPI + '<div style="height:1400px"></div></main></div></div>'
            '</body></html>')

def officer_page(css):
    rows = "".join('<a class="nav-a" href="#"><span class="nav-ic"><svg width="18" height="18"></svg></span><span class="nav-teks">Item %d</span></a>' % i for i in range(14))
    nav = ('<nav class="sidebar rvp-sidebar" aria-label="Menu pegawai">'
           '<div class="sidebar-top"><a class="brand-anchor" href="#"><span class="brand-teks">myLRMP</span></a></div>'
           '<div class="sidebar-body rvp-nav">' + rows + '</div>'
           '<div class="sidebar-kaki"><button type="button" class="sidebar-togol"><span class="sidebar-togol-teks">Kecilkan</span></button></div>'
           '</nav>')
    top = ('<header class="topbar rvp-topbar">'
           '<button type="button" class="topbar-menu" aria-label="Buka menu"><svg width="20" height="20"></svg></button>'
           '<a class="topbar-logo" href="#"><span class="topbar-agency-name">Jabatan Pertanian</span><span class="topbar-agency-sys">Sistem</span></a>'
           '<div class="topbar-cari"><button type="button" class="hdr-cari" aria-label="Cari"><svg width="16" height="16"></svg></button></div>'
           '<div class="topbar-right">'
           '<button type="button" class="hdr-oku" aria-label="Alat oku"><svg width="16" height="16"></svg></button>'
           '<button type="button" class="hdr-peta" aria-label="Peta"><svg width="16" height="16"></svg></button>'
           '<button type="button" class="notif-btn" aria-label="Notifikasi"><svg width="16" height="16"></svg></button>'
           '<button type="button" class="prof-akaun" aria-label="Akaun">A</button>'
           '</div></header>')
    tiles = "".join('<div class="mod-tile rvp-tile"><div class="mod-tile-tajuk">Modul %d</div></div>' % i for i in range(11))
    return ('<!doctype html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<link rel="stylesheet" href="file:///' + APP + '">'
            '<style>\n' + css + '\n</style></head><body style="margin:0">'
            '<div class="portal-shell pegawai-shell" style="display:flex;height:100vh;overflow:hidden">'
            + nav + '<div class="main">' + top + '<main class="main-content"><div class="module-grid">' + tiles +
            '</div><div style="height:1400px"></div></main></div></div></body></html>')

for name, css in (("company-build.html", css_build), ("company-fix.html", css_wt)):
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(company_page(css))
    print(name, "css chars", len(css))

# officer: same committed + working tree (OfficerLayout.vue is untouched by the dirty diff)
off = style_block(CLONE + "/resources/js/Layouts/OfficerLayout.vue")
open(os.path.join(OUT, "officer.html"), "w", encoding="utf-8").write(officer_page(off))
print("officer.html css chars", len(off))
print("OUT", OUT)
print("build has 1100/1240 clamp:", ("1100px" in css_build) or ("1240px" in css_build))
print("fix   has 1240 clamp:", "1240px" in css_wt)
