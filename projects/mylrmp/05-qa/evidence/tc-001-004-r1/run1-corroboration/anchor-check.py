"""F-2 anchor assertion, framework-free, run on three refs.

Reproduces BingkaiTugasTest::test_the_stylesheet_ends_with_one_empty_anchor_per_screen_in_order
against the committed bytes of each ref (git show <ref>:resources/css/app.css).
"""
import subprocess

REPO = "C:/Users/Admin/work/mylrmp2"
KUNCI = ['papan pemuka pegawai', 'peti masuk', 'pra-semak', 'papan pemuka syarikat',
         'Borang A', 'jawab kuiri', 'Semakan Teknikal', 'Penilaian Label']
TAIL = "\n\n" + "\n\n".join(f"/* ═══ Skrin: {k} ═══ */" for k in KUNCI) + "\n"


def css(ref):
    return subprocess.run(["git", "-C", REPO, "show", f"{ref}:resources/css/app.css"],
                          check=True, capture_output=True).stdout.decode("utf-8")


for ref in ("64c153fa", "88b150a4", "5fb318e5", "HEAD"):
    c = css(ref)
    ends = c.endswith(TAIL)
    one = c.count("/* ═══ Skrin: Borang A ═══ */") == 1
    i_first = c.find("/* ═══ Skrin: papan pemuka pegawai ═══ */")
    i_bingkai = c.find("/* ═══ Bingkai tugas:")
    i_banner = c.find("/* === TC-003 R3 revamp namespace")
    print(f"{ref}: lines={c.count(chr(10))+1} ends_with_anchors={ends} borang_once={one} "
          f"bingkai_before_first={i_bingkai < i_first} banner_ix={i_banner} first_anchor_ix={i_first} "
          f"banner_before_anchor={0 <= i_banner < i_first}")
    if not ends:
        tail = c[-120:].replace("\n", "|")
        print("   tail:", tail)
