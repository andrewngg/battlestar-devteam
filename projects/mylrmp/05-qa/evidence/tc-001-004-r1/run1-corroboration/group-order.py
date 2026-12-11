import json

S = r"C:/Users/Admin/AppData/Local/hermes/cache/scratch/qa-r1"
for name in ("nav-base.json", "nav-head.json"):
    d = json.load(open(S + "/" + name, encoding="utf-8"))
    groups = []
    for s in d["structure"]:
        for it in s["items"]:
            if "children" in it:
                groups.append(it["code"])
    print(name, "->", groups)
    # leaf labels under each section, in order
    for s in d["structure"]:
        labels = []
        for it in s["items"]:
            if "children" in it:
                labels.append(it["code"] + "[" + ",".join(c["label"] for c in it["children"]) + "]")
            else:
                labels.append(it["label"])
        print("   ", s["cap"], ":", "; ".join(labels))
