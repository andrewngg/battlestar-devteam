import json, os

EV = r"C:/Users/Admin/battlestar-devteam/projects/mylrmp/05-qa/evidence"
main = json.load(open(os.path.join(EV, "rev4-kpi-measure.json"), encoding="utf-8"))
edge = json.load(open(os.path.join(EV, "rev4-kpi-edge-widths.json"), encoding="utf-8"))
band = json.load(open(os.path.join(EV, "rev4-kpi-band-scan.json"), encoding="utf-8"))
for r in list(main.values()) + list(edge.values()) + list(band.values()):
    r.setdefault("cols", r.get("rowCols", "1"))
    for c in r["cards"]:
        c.setdefault("valOff", c.get("valOffsetFromCard"))
L = []

def say(*a):
    s = " ".join(str(x) for x in a)
    L.append(s); print(s)

say("Rev 4 KPI measurement - static harness, same method as Rev 3 (Chromium getBoundingClientRect/getComputedStyle)")
say("Harness: projects/mylrmp/05-qa/evidence/rev4-harness.html")
say("  loads the DELIVERY tree's real resources/css/app.css + the real IndustriLayout.vue <style> block;")
say("  body margin 0, .sidebar in flow at >=960 / off-canvas below (the app.css rule decides), .main-content")
say("  32/36px, 1400px filler under the KPI row so the 4px scrollbar is present, same DOM as Rev 3.")
say("Viewport: CDP Emulation.setDeviceMetricsOverride, innerWidth verified on every read.")
say("Label single-line width measured by an independent nowrap span with the label's own computed")
say("font-family/size/weight/letter-spacing/text-transform: 163.58px at every width (matches Rev 3).")
say("")
say("width | cols | card w (px)      | lbl heights | val top offsets | scrollW<=inner | verdict")
say("------+------+------------------+-------------+-----------------+----------------+--------")

def row(w, r):
    cs = r["cards"]
    widths = " / ".join(f'{c["w"]:.2f}' for c in cs)
    lbls = ", ".join(f'{c["lblH"]:.0f}' for c in cs)
    offs = ", ".join(f'{c["valOff"]:.0f}' for c in cs)
    ncols = len(r["cols"].split())
    nooverflow = r["scrollWidth"] <= r["innerWidth"]
    return f'{w:<5} | {ncols:>4} | {widths:<16} | {lbls:<11} | {offs:<15} | {str(nooverflow):<14} |'

def verdict(r, label_row_sizes=()):
    n = len(r["cards"])
    widths = {c["w"] for c in r["cards"]}
    equal_w = len(widths) == 1
    cols = len(r["cols"].split())
    # rows: 4-up -> one row of 4; 2-up -> rows of 2
    groups = [r["cards"]] if cols == 4 else [r["cards"][0:2], r["cards"][2:4]]
    rows_ok = all(len({c["lblH"] for c in g}) == 1 and len({c["valOff"] for c in g}) == 1 for g in groups)
    nooverflow = r["scrollWidth"] <= r["innerWidth"]
    return equal_w, rows_ok, nooverflow

results = {}
for w in sorted(main, key=lambda x: -int(x)):
    r = main[w]
    eq, rows_ok, noof = verdict(r)
    ok = eq and rows_ok and noof
    results[int(w)] = ok
    say(row(w, r) + (" PASS" if ok else " FAIL"))

for w in sorted(edge, key=lambda x: -int(x)):
    r = edge[w]
    r.setdefault("cols", "1")
    eq, rows_ok, noof = verdict(r)
    ok = eq and rows_ok and noof
    results[int(w)] = ok
    say(row(w, r) + (" PASS" if ok else " FAIL"))

say("")
say("4-up band above 1100 (the round-5 rule stops at 1100):")
prev = None
for w in sorted(band, key=int):
    r = band[w]
    c1 = r["cards"][0]
    eq = len({c["w"] for c in r["cards"]}) == 1
    ok = eq and c1["lblH"] < 31 and c1["valOff"] < 59
    if prev is not None and ok != prev:
        say(f"  -- behaviour changes here --")
    say(f'  {w}: card {c1["w"]:.2f} content {c1["contentW"]:.2f} | lblH {[c["lblH"] for c in r["cards"]]} '
        f'| valOff {[c["valOff"] for c in r["cards"]]} | equal width {eq} -> {"PASS" if ok else "FAIL"}')
    prev = ok

say("")
say("Success criteria for the 960px re-measure (the item Rev 3 failed):")
r = main["960"]
c = r["cards"]
say(f'  4 equal card widths in a 2x2 grid : {[x["w"] for x in c]} -> {"PASS" if len({x["w"] for x in c})==1 else "FAIL"}')
say(f'  .kpi-lbl heights equal per row    : row1 {[c[0]["lblH"], c[1]["lblH"]]} row2 {[c[2]["lblH"], c[3]["lblH"]]}')
say(f'  .kpi-val tops equal per row       : row1 {[c[0]["valTop"], c[1]["valTop"]]} row2 {[c[2]["valTop"], c[3]["valTop"]]}')
say(f'  no horizontal overflow            : scrollWidth {r["scrollWidth"]} <= innerWidth {r["innerWidth"]} -> {"PASS" if r["scrollWidth"]<=r["innerWidth"] else "FAIL"}')
say("")
say("Per-width detail from the JSON:")
for w in sorted(main, key=lambda x: -int(x)):
    r = main[w]
    say(f'== {w}px innerWidth={r["innerWidth"]} clientWidth={r["clientWidth"]} scrollWidth={r["scrollWidth"]} '
        f'mq959={r["mq959"]} mq960_1100={r["mq960_1100"]} sidebar={r["sidebarW"]}px({r["sidebarPos"]}) row={r["rowW"]}px '
        f'gap={r["rowGap"]} mb={r["rowMarginBottom"]}')
    say(f'   grid-template-columns: {r["rowCols"]}')
    for c in r["cards"]:
        say(f'   card{c["i"]}: w={c["w"]} h={c["h"]} contentW={c["contentW"]} lblH={c["lblH"]} valTop={c["valTop"]} '
            f'off={c["valOffsetFromCard"]} font={c["valFont"]} colour={c["valColor"]} top={c["borderTop"]} '
            f'foot={c["footH"]} chip={c["chip"]} link={c["link"]}')
say("")
say("Colour / border re-check (AC3 'primary visually distinct'):")
say('  1440/960/1100/480: primary value rgb(67,56,202), Diluluskan rgb(0,104,55), Ditolak rgb(200,30,30),')
say('  Jumlah rgb(6,27,49); primary card carries 3px solid rgb(79,70,229) on top, the other three a 3px')
say('  transparent reserved edge (no shift). Unchanged by round 5.')
say("")
say("Verdicts:")
say("  1440 PASS, 1280 PASS, 1240 PASS, 1218 PASS")
say("  1101..1217 FAIL - 4-up persists above the new rule: card 1 label wraps 21->32px and its value drops")
say("        to offset 69 while cards 2-4 stay at 58. Onset of the pass band is 1218px (card 209.5px at 1217")
say("        still wraps, 210px at 1218 does not).")
say("  1100 PASS (2-up 377px), 1024 PASS, 960 PASS (2x2, 307px), 959 PASS, 768 PASS, 480 PASS")
say("  390 FAIL - 2-up 166px cards leave 132px of content; card 1 label wraps 21->32px, value offset 63 vs 52.")

open(os.path.join(EV, "rev4-kpi-measure.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
