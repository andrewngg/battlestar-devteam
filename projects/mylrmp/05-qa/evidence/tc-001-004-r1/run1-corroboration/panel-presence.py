"""Panel / content presence: baseline vs build, per SFC (static, AC4 TC-001 + AC1/AC5 TC-003)."""
import subprocess

REPO = "C:/Users/Admin/work/mylrmp2"


def show(ref, path):
    return subprocess.run(["git", "-C", REPO, "show", f"{ref}:{path}"],
                          check=True, capture_output=True).stdout.decode("utf-8")


CHECKS = {
    "resources/js/Pages/Industri/Dashboard.vue": [
        "onboarding", "Menunggu tindakan anda", "PersijilanHijau", "kpi-row", "Permohonan Terkini",
        "CiriBaharu", "SoalanPapan", "SoalanPopup", "tindakan", "recentApplications",
    ],
    "resources/js/Pages/Officer/Dashboard.vue": [
        "mulakan", "PetiTugasan", "PetaOperasiLangsung", "PapanKetua", "StudioDokumen", "PapanKemajuan",
        "CiriBaharu", "Soalan", "module-grid", "rvp-tile", "elesen",
    ],
    "resources/js/Layouts/IndustriLayout.vue": ["sidebar", "topbar", "rugi", "FlashMessages", "nav-a"],
    "resources/js/Pages/Industri/PilihSyarikat.vue": ["Sedang digunakan", "Bertindak bagi syarikat ini",
                                                      "Teruskan dengan syarikat ini", "Sedang bertukar"],
}

bad = 0
for path, keys in CHECKS.items():
    b, h = show("64c153fa", path), show("HEAD", path)
    for k in keys:
        cb, ch = b.count(k), h.count(k)
        flag = "OK" if ch >= cb else "REMOVED"
        if ch < cb:
            bad += 1
        print(f"{path.split('/')[-1]:<22} {k:<28} base={cb:<3} head={ch:<3} {flag}")
print("removals:", bad)

# the diff itself: what changed in the template, human summary
for path in ("resources/js/Pages/Industri/Dashboard.vue", "resources/js/Pages/Officer/Dashboard.vue"):
    d = subprocess.run(["git", "-C", REPO, "diff", "--numstat", "64c153fa..HEAD", "--", path],
                       check=True, capture_output=True).stdout.decode().strip()
    print("diffstat", path, "->", d)
