"""Rev 5 - AC6 static re-audit (independent parse of the ROUND-6 delivered bytes).
Reproduces the checks on the round-6 tree: 44px floor rules, item counts,
!important inventory, ancestry. Also re-runs the 7-path scope and app.css additivity.
"""
import re, os, subprocess, hashlib

D = r"C:/Users/Admin/Downloads/mylrmp2-irfan_dev/mylrmp2-irfan_dev"
B = r"C:/Users/Admin/AppData/Local/Temp/pristine/mylrmp2-irfan_dev"
C = r"C:/Users/Admin/work/mylrmp2"
OUT = []

def say(*a):
    line = " ".join(str(x) for x in a)
    OUT.append(line)
    print(line)

def block_after(src, start_idx):
    """Return the balanced {..} block that starts at/after start_idx."""
    i = src.index("{", start_idx)
    depth = 0
    for j in range(i, len(src)):
        if src[j] == "{":
            depth += 1
        elif src[j] == "}":
            depth -= 1
            if depth == 0:
                return src[i:j + 1], i, j
    raise ValueError("unbalanced")

def check(name, selector, expected, body):
    items = [x.strip() for x in selector[selector.index("(") + 1:selector.rindex(")")].split(",") if x.strip()]
    items = [re.sub(r"\s+", " ", x) for x in items]
    dups = sorted({x for x in items if items.count(x) > 1})
    missing = sorted(set(expected) - set(items))
    extra = sorted(set(items) - set(expected))
    mw = body.count("min-width: 44px !important") + body.count("min-width:44px !important")
    mh = body.count("min-height: 44px !important") + body.count("min-height:44px !important")
    ok = len(items) == len(expected) and not missing and not extra and not dups and mw and mh
    say(f"{name}: n={len(items)} expected={len(expected)} min-width44!important={'yes' if mw else 'no'} "
        f"min-height44!important={'yes' if mh else 'no'} -> {'PASS' if ok else 'FAIL'}")
    say(f"  selector: {selector.strip()}")
    say(f"  missing={missing} extra={extra} dup={dups}")
    say(f"  items={', '.join(items)}")
    return ok, body

say("Rev 4 AC6 static re-audit (independent parse of the delivered bytes)")
say("Tree:", D)
lay = open(D + "/resources/js/Layouts/IndustriLayout.vue", encoding="utf-8").read()
css = open(D + "/resources/css/app.css", encoding="utf-8").read()
# comment-free copies for parsing (selectors only); byte checks below use the raw files
lay_nc = re.sub(r"/\*.*?\*/", "", lay, flags=re.S)
css_nc = re.sub(r"/\*.*?\*/", "", css, flags=re.S)

# ---- industri <=480 block
m = [mm for mm in re.finditer(r"@media \(max-width: 480px\)", lay_nc)]
say(f"IndustriLayout.vue <=480 blocks: {len(m)}")
ok_all = True
if m:
    blk, a, b = block_after(lay_nc, m[-1].start())
    say(f"  last block bytes: {b - a + 1}")
    mqp = [x for x in re.finditer(r"!important", blk)]
    say(f"  !important declarations in block: {len(mqp)}")
    for sel in re.finditer(r"([^{}]+)\{([^{}]*)\}", blk):
        s = re.sub(r"\s+", " ", sel.group(1)).strip()
        if ":is(" in s:
            exp = None
            if "sidebar" in s:
                exp = [".brand-anchor", ".nav-a", ".nav-parent", ".nav-child", ".sidebar-togol"]
            elif "topbar" in s:
                exp = [".topbar-menu", ".topbar-cari", ".hdr-cari", ".hdr-oku", ".hdr-peta", ".hdr-soalan",
                       ".status-talian", ".notif-btn", ".topbar-right > .btn-primary",
                       ".topbar-right > .btn-ghost", ".prof-akaun"]
            if exp:
                nm = "industri sidebar" if "sidebar" in s else "industri topbar"
                ok, body = check(nm, s, exp, sel.group(2))
                ok_all &= ok

# ---- officer blocks in app.css
for name, pat, exp_n in (("officer sidebar", r"\.rvp-sidebar :is\(", 5),
                         ("officer topbar", r"\.rvp-topbar :is\(", 12)):
    hit = re.search(pat, css_nc)
    if not hit:
        say(f"{name}: NOT FOUND -> FAIL"); ok_all = False; continue
    start = hit.start()
    blk, a, b = block_after(css_nc, start)
    sel = css_nc[start:css_nc.index("{", start)]
    s = re.sub(r"\s+", " ", sel).strip()
    items = [x.strip() for x in s[s.index("(") + 1:s.rindex(")")].split(",") if x.strip()]
    ok = len(items) == exp_n and "min-width: 44px !important" in blk and "min-height: 44px !important" in blk
    line_no = css_nc[:start].count("\n") + 1
    say(f"{name} (app.css:~{line_no}): n={len(items)} expected={exp_n} "
        f"min-width44!important={'yes' if 'min-width: 44px !important' in blk else 'no'} "
        f"min-height44!important={'yes' if 'min-height: 44px !important' in blk else 'no'} -> {'PASS' if ok else 'FAIL'}")
    say(f"  selector: {s}")
    say(f"  items={', '.join(items)}")
    ok_all &= ok

# ---- !important inventory: only min-width/min-height may be forced
props = re.findall(r"([a-z-]+)\s*:\s*[^;{}]*!important",
                   css_nc[css_nc.index(".rvp-sidebar :is("):css_nc.index(".rvp-sidebar :is(") + 4000]) \
    if ".rvp-sidebar :is(" in css_nc else []
say(f"officer !important properties: {props}")
say(f"industri !important properties (last <=480 block): "
    f"{re.findall(r'([a-z-]+)\s*:\s*[^;{}]*!important', blk)}")
bad = [p for p in props if p not in ("min-width", "min-height")]
say(f"non min-* forced properties: {bad if bad else 'none'} -> {'FAIL' if bad else 'PASS'}")
ok_all &= not bad

# ---- ancestry
off = open(D + "/resources/js/Layouts/OfficerLayout.vue", encoding="utf-8").read()
say(f"OfficerLayout nav carries rvp-sidebar: {'rvp-sidebar' in off}")
say(f"OfficerLayout header carries rvp-topbar: {'rvp-topbar' in off}")
say(f"industri rules scoped to .industri-shell: {'.industri-shell .sidebar :is(' in lay and '.industri-shell .topbar :is(' in lay}")

# ---- scope: 7 paths, 0 blade
raw = subprocess.run(["diff", "-rq", "-x", "node_modules", "-x", ".git", B, D],
                     capture_output=True, text=True).stdout.strip().splitlines()
say("")
say(f"diff -rq baseline vs delivery (excl node_modules/.git): {len(raw)} paths")
blade = [l for l in raw if l.endswith(".blade.php")]
backend = [l for l in raw if re.search(r"(app/Http|routes/|database/|resources/views/)", l)]
for l in raw:
    say("  " + l.replace(B, "<BASE>").replace(D, "<DELIV>"))
say(f"Blade paths changed: {len(blade)}; backend paths changed: {len(backend)} -> {'PASS' if len(raw) == 7 and not blade and not backend else 'FAIL'}")

# ---- app.css pure append
bb = open(B + "/resources/css/app.css", "rb").read()
db = open(D + "/resources/css/app.css", "rb").read()
say("")
say(f"app.css baseline bytes={len(bb)} delivery bytes={len(db)} delta={len(db)-len(bb)} prefix_identical={db[:len(bb)] == bb}")
say(f"app.css append starts: {db[len(bb):len(bb)+90]!r}")

# ---- delivery == clone
say("")
say("official tree vs git clone (cmp):")
for f in ["config/mylrmp-modules.php", "resources/css/app.css", "resources/js/Layouts/IndustriLayout.vue",
          "resources/js/Layouts/OfficerLayout.vue", "resources/js/Pages/Industri/Dashboard.vue",
          "resources/js/Pages/Industri/PilihSyarikat.vue", "resources/js/Pages/Officer/Dashboard.vue"]:
    same = open(os.path.join(D, f), "rb").read() == open(os.path.join(C, f), "rb").read()
    say(f"  {'SAME' if same else 'DIFF'}  {f}  sha256={hashlib.sha256(open(os.path.join(D,f),'rb').read()).hexdigest()[:8]} "
        f"lines={sum(1 for _ in open(os.path.join(D,f),encoding='utf-8',errors='replace'))}")
    ok_all &= same

say("")
say(f"RESULT: AC6 static audit {'PASS' if ok_all else 'FAIL'}")
open(r"C:/Users/Admin/battlestar-devteam/projects/mylrmp/05-qa/evidence/rev5-ac6-audit.txt", "w",
     encoding="utf-8").write("\n".join(OUT) + "\n")
