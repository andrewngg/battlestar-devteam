"""Rev 5 harness builder - QA, 2026-12-08.

Re-derives the full-shell harness from the DELIVERED bytes (not from any earlier
run's html): real resources/css/app.css + the real <style> block extracted from
the delivered IndustriLayout.vue, with the 248px sidebar in normal flow.

Round 6 under test: the 960-1100px band must have been replaced by 960-1240px.
Both facts are asserted, so a stale tree cannot silently produce a pass.
"""
import re, os, hashlib, sys

D = r"C:/Users/Admin/Downloads/mylrmp2-irfan_dev/mylrmp2-irfan_dev"
OUT = sys.argv[1] if len(sys.argv) > 1 else r"C:/Users/Admin/AppData/Local/Temp/kpi-harness/rev5-shell.html"

src = open(D + "/resources/js/Layouts/IndustriLayout.vue", encoding="utf-8").read()
# The file's own header comment contains the literal "<style>", so anchor on the
# tag at the start of a line, as the production SFC does.
blocks = re.findall(r"(?m)^<style[^>]*>\s*$(.*?)^</style>\s*$", src, re.S)
assert blocks, "no line-anchored <style> block found"
css = blocks[-1]

# --- round 6 assertions (the thing under test) ------------------------------
assert "@media (max-width: 1240px) and (min-width: 960px)" in css, "round-6 clamp 1240px missing"
assert "@media (max-width: 1100px) and (min-width: 960px)" not in css, "round-5 clamp 1100px still present"
assert "display: flex" in css and "--sidebar-w: 242px" in css, "layout shell block missing"
assert ".industri-shell .kpi-row { grid-template-columns: repeat(2, minmax(0, 1fr)); }" in css, "2-up declaration missing"

nav_items = [
    ("Menu Utama", ["Dashboard", "Permohonan Saya", "Pilih Syarikat"]),
    ("Rekod", ["Profil Syarikat", "Ejen Syarikat", "Sejarah Permohonan"]),
]
nav_html = ""
for cap, items in nav_items:
    nav_html += f'<div class="nav-sec">{cap}</div>'
    for it in items:
        nav_html += ('<a class="nav-a" href="#"><span class="nav-ic"><svg width="15" height="15" viewBox="0 0 20 20" fill="currentColor"><circle cx="10" cy="10" r="6"/></svg></span>'
                     f'<span>{it}</span></a>')
nav_html += '<div class="nav-sec">Akaun</div><a class="nav-a active" href="#"><span class="nav-ic"><svg width="15" height="15" viewBox="0 0 20 20" fill="currentColor"><circle cx="10" cy="10" r="6"/></svg></span><span>Log Keluar</span></a>'

body = '''<!doctype html><html lang="ms"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="file:///__D__/resources/css/app.css">
<style>
/* harness: kill motion so a throttled tab does not read a mid-transition value */
*{transition:none!important;animation:none!important}
</style>
<style>
__CSS__
</style></head><body style="margin:0">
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
      <span class="topbar-title">Dashboard</span>
      <div class="topbar-cari"></div>
      <div class="topbar-right">
        <a href="#" class="btn-ghost" aria-label="Alat oku"><svg width="16" height="16" viewBox="0 0 20 20" fill="currentColor"><circle cx="10" cy="10" r="6"/></svg></a>
        <a href="#" class="btn-ghost" aria-label="Peta aliran"><svg width="16" height="16" viewBox="0 0 20 20" fill="currentColor"><circle cx="10" cy="10" r="6"/></svg></a>
        <a href="#" class="btn-primary"><span class="topbar-cta-teks">Buat Permohonan</span></a>
        <a href="#" class="prof-akaun">Syarikat</a>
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
      <div style="height:1400px"></div>
    </main>
  </div>
</div>
</body></html>'''

body = body.replace("__D__", D).replace("__CSS__", css).replace("__NAV__", nav_html)
open(OUT, "w", encoding="utf-8").write(body)

print("harness:", OUT, len(body), "bytes")
print("layout <style> chars:", len(css))
print("layout sha256[:16]:", hashlib.sha256(src.encode()).hexdigest()[:16], "lines:", src.count("\n") + 1)
print("rule present 1240:", "max-width: 1240px" in css, "| rule 1100 remaining:", "max-width: 1100px" in css)
