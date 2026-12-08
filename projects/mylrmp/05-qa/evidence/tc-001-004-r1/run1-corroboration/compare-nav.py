import json

S = r"C:/Users/Admin/AppData/Local/hermes/cache/scratch/qa-r1"
b = json.load(open(S + "/nav-base.json", encoding="utf-8"))
h = json.load(open(S + "/nav-head.json", encoding="utf-8"))


def tuples(d):
    out = []
    for s in d["structure"]:
        for it in s["items"]:
            if "children" in it:
                for ch in it["children"]:
                    out.append((s["cap"], it["code"], ch["label"], ch["url"], ch["can"], ch["external"]))
            else:
                out.append((s["cap"], None, it["label"], it["url"], it["can"], it["external"]))
    return out


tb, th = tuples(b), tuples(h)
print("base:", b["sections"], "sections", b["items"], "items", b["leaves"], "leaves",
      b["withCan"], "can", b["external"], "external")
print("head:", h["sections"], "sections", h["items"], "items", h["leaves"], "leaves",
      h["withCan"], "can", h["external"], "external")
print("tuple sets identical:", set(tb) == set(th),
      "| lost:", len(set(tb) - set(th)), "| added:", len(set(th) - set(tb)),
      "| ordering changed:", tb != th)
for t in list(set(tb) - set(th))[:5]:
    print("  lost:", t)
for t in list(set(th) - set(tb))[:5]:
    print("  added:", t)
