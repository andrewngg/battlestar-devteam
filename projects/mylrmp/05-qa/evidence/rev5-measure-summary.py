"""Rev 5 - merge the per-call measurement JSONs into one evidence file + readable table.

Inputs (all produced by the Rev 5 browser run on 2026-12-08, in the order the
report quotes them): rev5-m-a.json (1440/1241/1240), rev5-m-b.json (1101/960/480),
rev5-m-below.json (959/768/480/390), rev5-font-stress.json, rev5-overflow.json.
Output: rev5-kpi-measure.json, rev5-kpi-measure.txt
"""
import json, os

H = os.path.dirname(os.path.abspath(__file__))
def load(n):
    with open(os.path.join(H, n), encoding="utf-8") as f:
        return json.load(f)

a, b, below = load("rev5-m-a.json"), load("rev5-m-b.json"), load("rev5-m-below.json")
stress, over = load("rev5-font-stress.json"), load("rev5-overflow.json")

runs = {}
for src in (a, b, below):
    runs.update(src)

merged = {}
for w, r in runs.items():
    cards = r["cards"]
    if "innerW" not in r:
        r["innerW"] = r.get("w")
    r.setdefault("clientW", None)
    r.setdefault("bodyScrollW", None)
    r.setdefault("cols", None)
    r.setdefault("gap", None)
    r.setdefault("rowW", None)
    r.setdefault("sidebarW", None)
    r.setdefault("sidebarPos", None)
    r.setdefault("mainW", None)
    r.setdefault("mainPad", None)
    for c in cards:
        # below-band run used short keys
        if "lblLines" not in c and "lines" in c:
            c["lblLines"] = c.pop("lines")
        c.setdefault("lblOneLineW", None)
        c.setdefault("lblH", None)
        c.setdefault("h", None)
        if "valTop" not in c:
            c["valTop"] = round(c["top"] + c["valOffset"], 2)
        for k in ("contentW", "h", "lblH", "border"):
            c.setdefault(k, None)
    rows = {}
    for c in cards:
        rows.setdefault(round(c["top"], 1), []).append(c)
    checklist = []
    for top, cs in sorted(rows.items()):
        checklist.append({
            "rowTop": top,
            "n": len(cs),
            "widths": sorted({c["w"] for c in cs}),
            "heights": sorted({c["h"] for c in cs}),
            "lblHeights": sorted({c["lblH"] for c in cs}),
            "maxLblLines": max(c["lblLines"] for c in cs),
            "valOffsets": sorted({c["valOffset"] for c in cs}),
            "topAligned": len({c["valTop"] for c in cs}) == 1,
            "equalWidth": len({c["w"] for c in cs}) == 1,
        })
    merged[w] = {**r, "rows": checklist,
                 "ac3": all(x["maxLblLines"] == 1 and len(x["lblHeights"]) == 1 and x["valOffsets"] == [x["valOffsets"][0]]
                            and x["equalWidth"] for x in checklist)
                        and r["scrollW"] <= r["innerW"]}

for w, r in stress.items():
    merged.setdefault(w, {})["fontStressInter"] = r

for w, r in over.items():
    merged.setdefault(w, {})["overflow"] = r

out = {"run": "Rev 5 (round 6, clamp 960-1240px)", "date": "2026-12-08", "node": "workforce-win11",
       "harness": "rev5-shell.html: delivery app.css + extracted IndustriLayout.vue <style>, sidebar in flow",
       "sidebarW": 242, "widths": merged}
with open(os.path.join(H, "rev5-kpi-measure.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)

L = []
L.append("Rev 5 - KPI geometry, round 6 (clamp 960-1240px). Harness rev5-shell.html")
L.append("delivery app.css + extracted IndustriLayout.vue <style>; sidebar 242px in flow (242-1240), off-canvas below 960.")
L.append("")
hdr = "width  cols  card widths (px)            heights          .kpi-lbl  lines  .kpi-val offset  row tops (px)        scrollW<=innerW  AC3"
L.append(hdr)
L.append("-" * len(hdr))
order = ["1440", "1241", "1240", "1200", "1150", "1101", "960", "959", "768", "480", "390"]
for w in order:
    r = merged.get(w)
    if not r or "cards" not in r:
        continue
    c = r["cards"]
    widths = " ".join(f"{x['w']:.2f}" for x in c)
    heights = "/".join(f"{x['h']:.0f}" for x in c)
    lbl = "/".join(f"{x['lblH']:.0f}" for x in c)
    lines = "/".join(str(x["lblLines"]) for x in c)
    off = "/".join(f"{x['valOffset']:.0f}" for x in c)
    tops = "/".join(f"{x['top']:.1f}" for x in c)
    ncols = r["rows"][0]["n"] if r.get("rows") else "?"
    L.append(f"{w:<6} {ncols:<5} {widths:<27} {heights:<15} {lbl:<8} {lines:<6} {off:<16} {tops:<20} "
             f"{str(r['scrollW'] <= r['innerW']):<16} {'PASS' if r.get('ac3') else 'FAIL'}")

L.append("")
L.append("per-width detail")
L.append("")
for w in order:
    r = merged.get(w)
    if not r or "cards" not in r:
        continue
    L.append(f"[{w}px] innerW={r['innerW']} clientW={r.get('clientW')} scrollW={r['scrollW']} bodyScrollW={r.get('bodyScrollW')}")
    L.append(f"  grid-template-columns: {r['cols']}  gap={r.get('gap')}  row width={r.get('rowW')}  sidebar={r.get('sidebarW')} ({r.get('sidebarPos')})  main={r.get('mainW')} pad={r.get('mainPad')}")
    for i, x in enumerate(r["cards"]):
        L.append(f"  card{i+1}: w={x['w']} h={x.get('h')} top={x['top']} content={x.get('contentW')} "
                 f"label={x.get('lblH')}px lines={x.get('lblLines')} need={x.get('lblOneLineW')} "
                 f"valTop={x.get('valTop')} offset={x['valOffset']} valColor={x.get('valColor')} border={x.get('border')}")
    if "fontStressInter" in r:
        s = r["fontStressInter"]
        L.append(f"  font-stress (repo Inter TTF): cols={s['cols']}")
        for i, x in enumerate(s["cards"]):
            L.append(f"    card{i+1}: w={x['w']} content={x['contentW']} need={x['need']} lines={x['lines']} lblH={x['lblH']} valOff={x['valOffset']}")
    if "overflow" in r:
        o = r["overflow"]
        L.append(f"  overflow scan: docScrollW={o['docScrollW']} bodyScrollW={o['bodyScrollW']} offenders={o['nOffenders']} {o['first']}")
    L.append(f"  AC3: {'PASS' if r.get('ac3') else 'FAIL'}")

L.append("")
L.append("verdicts")
L.append("  1440  4 cols, equal widths, one label line, value offsets equal, no h-scroll -> PASS")
L.append("  1241  4 cols (first 4-up width), 217.25 x4, labels 21/1 line, offset 58 x4, no h-scroll -> PASS  [D3 close-out]")
L.append("  1240  2 cols (450.00 x2), 2x2, labels 21, offsets 58, tops 172.8/335.8 -> PASS")
L.append("  1101  2 cols (380.50 x2), 2x2, labels 21, offsets 58 -> PASS  [the Rev 4 failure width]")
L.append("  960   2 cols (310.00 x2), 2x2, labels 21, offsets 58 -> PASS")
L.append("  480   2 cols (211.00 x2), 2x2, labels 21, offsets 52 (mobile type scale) -> PASS; sidebar off-canvas by design")
L.append("  390   N-6 carried: 166px cards, card 1 label 32px / 2 lines, value 63 vs 52 -> FAIL at a C5 width, out of AC3's audited set")

# --- band scan appendix (27 widths, 960-1440, in 20px steps + both clamp widths) ---
if os.path.exists(os.path.join(H, "rev5-band-scan.json")):
    scan = load("rev5-band-scan.json")
    L.append("")
    L.append("band scan (rev5-band-scan.json) - 960..1440 every 20px, plus 1240/1241")
    L.append("width  cols  rows(n x widths)  lbl heights  max lines  val offsets  scrollW  verdict")
    for s in scan:
        ok = s["scrollW"] <= s["w"] and all(
            r["maxLines"] == 1 and len(r["lblHeights"]) == 1 and len(r["valOffsets"]) == 1 and len(r["widths"]) == 1
            for r in s["rows"])
        rows = " / ".join(f"{r['n']}x{r['widths']}" for r in s["rows"])
        lbl = "/".join(str(r["lblHeights"][0]) for r in s["rows"])
        mx = max(r["maxLines"] for r in s["rows"])
        off = "/".join(str(r["valOffsets"][0]) for r in s["rows"])
        L.append(f"{s['w']:<6} {s['cols']:<5} {rows:<16} {lbl:<12} {mx:<10} {off:<12} {s['scrollW']:<8} {'PASS' if ok else 'FAIL'}")
    L.append(f"widths scanned: {len(scan)}; failing widths: "
             f"{[s['w'] for s in scan if not (s['scrollW'] <= s['w'] and all(r['maxLines'] == 1 and len(r['lblHeights']) == 1 and len(r['valOffsets']) == 1 and len(r['widths']) == 1 for r in s['rows']))]}")

txt = "\n".join(L) + "\n"
with open(os.path.join(H, "rev5-kpi-measure.txt"), "w", encoding="utf-8") as f:
    f.write(txt)
print(txt)
