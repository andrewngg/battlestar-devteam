import re, os
D = r"C:/Users/Admin/Downloads/mylrmp2-irfan_dev/mylrmp2-irfan_dev"
C = r"C:/Users/Admin/work/mylrmp2"
H = r"C:/Users/Admin/battlestar-devteam/projects/mylrmp/05-qa/evidence"
os.makedirs(H, exist_ok=True)

src = open(D + "/resources/js/Layouts/IndustriLayout.vue", encoding="utf-8").read()
css = re.findall(r"<style[^>]*>(.*?)</style>", src, re.S)[-1]

DOM = '''<div class="portal-shell industri-shell" style="display:flex;height:100vh;overflow:hidden">
<div class="sidebar" aria-hidden="true"></div>
<div class="main">
<main id="kandungan" class="main-content" tabindex="-1">
<div class="kpi-row">
<div class="kpi"><div class="kpi-lbl">Jumlah Permohonan</div><div class="kpi-val">12</div></div>
<div class="kpi accent-blue kpi-utama"><div class="kpi-lbl">Dalam Proses</div><div class="kpi-val v-blue">5</div>
<div class="kpi-foot"><span class="kpi-chip"><svg width="12" height="12" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-12a1 1 0 10-2 0v4a1 1 0 00.293.707l2.828 2.829a1 1 0 101.415-1.415L11 9.586V6z" clip-rule="evenodd"/></svg> PERLU TINDAKAN</span><a class="kpi-pautan" href="#"><strong>5</strong>&nbsp;menunggu tindakan anda<svg width="12" height="12" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg></a></div></div>
<div class="kpi accent-brand"><div class="kpi-lbl">Diluluskan</div><div class="kpi-val v-brand">6</div></div>
<div class="kpi accent-red"><div class="kpi-lbl">Ditolak</div><div class="kpi-val v-red">1</div><div class="kpi-foot">Semak sebab penolakan</div></div>
</div>
<div style="height:1400px"></div>
</main></div></div>'''

APP = D + "/resources/css/app.css"

def page(extra_css):
    return ('<!doctype html><html lang="ms"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<link rel="stylesheet" href="file:///' + APP + '">'
            '<style>\n' + extra_css + '\n</style></head><body style="margin:0">\n' + DOM + '</body></html>')

open(os.path.join(H, "rev4-harness.html"), "w", encoding="utf-8").write(page(css))
print("rev4-harness.html  <- delivery IndustriLayout.vue <style> (%d chars of CSS)" % len(css))
print("  contains 1100px rule:", "max-width: 1100px" in css or "max-width:1100px" in css)
