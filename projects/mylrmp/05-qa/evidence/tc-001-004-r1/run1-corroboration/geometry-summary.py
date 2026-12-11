"""Summarise the two measure JSONs into a plain-text table for the evidence dir."""
import json

S = r"C:/Users/Admin/AppData/Local/hermes/cache/scratch/qa-r1"
E = r"C:/Users/Admin/battlestar-devteam/projects/mylrmp/05-qa/evidence/tc-001-004-r1/run1-corroboration"

c = json.load(open(S + "/company-measure.json", encoding="utf-8"))
o = json.load(open(S + "/officer-measure.json", encoding="utf-8"))
out = []
out.append("COMPANY (industri) KPI row — build 5fb318e5, harness from committed blobs")
out.append("width | tracks | track widths | equal-in-row | label lines | label px | value offset | doc scroll | main scroll | sidebar rows | rows<44 | topbar<44")
for w, s in c["samples"].items():
    tracks = s["grid"].split()
    per = len(tracks)
    rows = [s["cards"][i:i + per] for i in range(0, 4, per)]
    equal = all(max(x["w"] for x in r) - min(x["w"] for x in r) < 0.05 for r in rows)
    lines = [x["lblLines"] for x in s["cards"]]
    lh = [x["lblH"] for x in s["cards"]]
    off = [x["valOff"] for x in s["cards"]]
    ctl_bad = sum(1 for x in s["ctrls"] if x["w"] < 43.5 or x["h"] < 43.5)
    out.append(f"{w:>5} | {per} | {' '.join(tracks)} | {equal} | {lines} | {lh} | {off} | "
               f"{s['docSW']}/{s['docCW']} | {s['mcSW']}/{s['mcCW']} | {s['sidebarRows']} | "
               f"{s['sidebarUnder44']} | {ctl_bad}")
    assert s["docSW"] == s["docCW"], f"horizontal scroll at {w}"

out.append("")
out.append("OFFICER (pegawai) shell — build 5fb318e5")
out.append("width | tiles | module-grid tracks | tile widths | doc scroll | main scroll | sidebar rows | rows<44 | topbar<44")
for w, s in o["samples"].items():
    ctl_bad = sum(1 for x in s["ctrls"] if x["w"] < 43.5 or x["h"] < 43.5)
    out.append(f"{w:>5} | {s['tiles']} | {s['gridStyle']} | {s['tileW']} | {s['docSW']}/{s['docCW']} | "
               f"{s['mcSW']}/{s['mcCW']} | {s['sidebarRows']} | {s['sidebarUnder44']} | {ctl_bad}")
    assert s["docSW"] == s["docCW"], f"horizontal scroll at {w}"

out.append("")
out.append("Topbar control boxes at 480 (company):")
for x in c["samples"]["480"]["ctrls"]:
    out.append(f"  {x['w']:>6} x {x['h']:<5} {x['t']}")
out.append("Topbar control boxes at 480 (officer):")
for x in o["samples"]["480"]["ctrls"]:
    out.append(f"  {x['w']:>6} x {x['h']:<5} {x['t']}")

open(E + "/geometry-summary.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
