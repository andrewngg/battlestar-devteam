#!/usr/bin/env bash
# QA run 1 - artefact and hash gates (build 5fb318e5). Read-only on the delivery clone.
set -u
cd /c/Users/Admin/work/mylrmp2 || exit 1
EV=/c/Users/Admin/battlestar-devteam/projects/mylrmp/05-qa/evidence/tc-001-004-r1/run1

echo "== 1. build identity =="
echo "HEAD            $(git rev-parse HEAD)"
echo "origin/irfan_dev $(git rev-parse origin/irfan_dev)"
echo "branch          $(git branch --show-current)"
echo "base            64c153fa $(git rev-parse 64c153fa)"
echo "worktree clean?  $(git status --porcelain | grep -v '^?? qa-evidence/' | wc -l) tracked changes (0 = clean)"
echo

echo "== 2. change-set scope 64c153fa..5fb318e5 =="
total=$(git diff --name-only 64c153fa..5fb318e5 | wc -l)
build=$(git diff --name-only 64c153fa..5fb318e5 | grep -c '^public/build/')
echo "paths total=$total  public/build=$build  source=$((total-build))"
echo "-- source paths (name-status) --"
git diff --name-status 64c153fa..5fb318e5 -- . ':(exclude)public/build'
echo "-- added/deleted among source --"
git diff --name-status 64c153fa..5fb318e5 -- . ':(exclude)public/build' | grep -c '^A' | sed 's/^/added=/'
git diff --name-status 64c153fa..5fb318e5 -- . ':(exclude)public/build' | grep -c '^D' | sed 's/^/deleted=/'
echo "-- backend/API/view paths touched (must be 0) --"
git diff --name-only 64c153fa..5fb318e5 | grep -E '^(app/|routes/|database/|resources/views/|tests/|composer\.(json|lock)|package(-lock)?\.json|vite\.config)' | sed 's/^/  /' ; echo "  count=$(git diff --name-only 64c153fa..5fb318e5 | grep -cE '^(app/|routes/|database/|resources/views/|tests/|composer\.(json|lock)|package(-lock)?\.json|vite\.config)')"
echo

echo "== 3. legacy Blade reverts (AC: views byte-identical to base) =="
for f in resources/views/industri/dashboard.blade.php \
         resources/views/industri/pilih-syarikat.blade.php \
         resources/views/pegawai/dashboard.blade.php \
         resources/views/layouts/industri.blade.php \
         resources/views/layouts/pegawai.blade.php ; do
  b=$(git rev-parse "64c153fa:$f" 2>/dev/null)
  if [ -z "$b" ]; then echo "  $f : absent at base"; continue; fi
  if [ -f "$f" ]; then
    h=$(git hash-object "$f")
    [ "$h" = "$b" ] && v=IDENTICAL || v="DIFFERS ($h)"
    echo "  $f : base=$b disk=$h $v"
  else
    echo "  $f : on disk=ABSENT base=$b"
  fi
done
echo "  pilih-syarikat.blade.php in HEAD tree: $(git ls-tree -r --name-only HEAD | grep -c 'views/industri/pilih-syarikat.blade.php')"
echo

echo "== 4. shipped bundle: manifest, presence, hashes =="
python - <<'PY'
import json, hashlib, os
D = "."
m = json.load(open("public/build/manifest.json", encoding="utf-8"))
print("manifest entries:", len(m))
missing = []
for k, v in m.items():
    f = v.get("file")
    if f and not os.path.exists("public/build/" + f):
        missing.append((k, f))
print("manifest -> file missing:", len(missing))
for k, f in missing[:5]:
    print("   MISSING", k, f)
for k in ["resources/css/app.css", "resources/js/app.ts"]:
    if k in m:
        p = "public/build/" + m[k]["file"]
        b = open(p, "rb").read()
        print("%-26s -> %-34s %8d B  sha256=%s" % (k, m[k]["file"], len(b), hashlib.sha256(b).hexdigest()))
lay = [k for k in m if k.startswith("_IndustriLayout-") and k.endswith(".css")][0]
p = "public/build/" + m[lay]["file"]
b = open(p, "rb").read()
print("%-26s -> %-34s %8d B  sha256=%s" % (lay, m[lay]["file"], len(b), hashlib.sha256(b).hexdigest()))
txt = b.decode("utf-8")
print("kpi clamp in chunk:", "@media (width<=1240px) and (width>=960px)" in txt)
print("old 1100 clamp in chunk:", "width<=1100px" in txt)
print("kpi-row rules in chunk:")
for frag in txt.split("}"):
    if ".kpi-row" in frag and "grid-template-columns" in frag:
        print("   ", frag.strip().lstrip("@media ").strip() + "}")
PY
echo

echo "== 5. source clamp (committed SFC) vs shipped chunk =="
grep -n 'max-width: 1240px' resources/js/Layouts/IndustriLayout.vue
grep -c 'max-width: 1100px\|max-width:1240px' resources/js/Layouts/IndustriLayout.vue | sed 's/^/source 1100-clamp hits (expect 0)=/'
echo "SFC lines: $(wc -l < resources/js/Layouts/IndustriLayout.vue)"
echo

echo "== 6. F-2: the stylesheet tail (independent of phpunit) =="
python - <<'PY'
kunci = ['papan pemuka pegawai','peti masuk','pra-semak','papan pemuka syarikat','Borang A',
         'jawab kuiri','Semakan Teknikal','Penilaian Label']
css = open("resources/css/app.css", encoding="utf-8").read()
hujung = "\n\n".join("/* ═══ Skrin: %s ═══ */" % k for k in kunci) + "\n"
print("file lines:", css.count("\n") + (0 if css.endswith("\n") else 1))
print("ends with the 8 anchors:", css.endswith("\n\n" + hujung))
print("anchors present once each:", all(css.count("/* ═══ Skrin: %s ═══ */" % k) == 1 for k in kunci))
print("first anchor offset:", css.find("/* ═══ Skrin: papan pemuka pegawai ═══ */"))
print("rvp banner start offset:", css.find("/* ═══ .rvp-* ═══ */") if "/* ═══ .rvp-* ═══ */" in css else css.find(".rvp-buka"))
print("rvp banner end marker offset:", css.find("/* === end .rvp-* === */"))
print("banner fully above first anchor:", 0 < css.find("/* === end .rvp-* === */") < css.find("/* ═══ Skrin: papan pemuka pegawai ═══ */"))
tail = css[-260:]
print("--- last 200 chars ---")
print(repr(css[-200:]))
PY
echo

echo "== 7. nav model counts (AC1 static, unchanged since d553b56c) =="
python - <<'PY'
import re
src = open("config/mylrmp-modules.php", encoding="utf-8").read()
print("bytes:", len(src))
for k in ["'label'", "'route'", "'can'", "'external'"]:
    print("%-12s %d" % (k, src.count(k)))
print("blob at HEAD:", end=" ")
PY
git rev-parse "HEAD:config/mylrmp-modules.php"
echo "blob at base: $(git rev-parse '64c153fa:config/mylrmp-modules.php')"
echo

echo "== 8. public/build tracked on purpose =="
grep -n -B2 -A2 'public/build' .gitignore | head -12
echo "tracked build files at HEAD: $(git ls-tree -r --name-only HEAD public/build | wc -l)"
