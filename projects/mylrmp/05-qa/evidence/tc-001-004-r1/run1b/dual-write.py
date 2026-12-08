import json, os, datetime

ts = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
root = r"C:\Users\Admin\battlestar-devteam"

cli = os.path.join(root, r"projects\mylrmp\log\cli\09-qa_2026-12-08.log")
lines = [
    f'{ts} [09-qa] [QA] PASS-with-conditions TC-001-004: 15/24 criteria PASS, 9 CONDITION, 0 FAIL, 0 OPEN - run 1 of 3 does not bank. '
    f'D3 CLOSED (4 equal tracks >=1241, 2x2 equal 960-1240, offsets 58, no h-scroll at 13 widths); F-2 CLOSED (anchors at EOF :8492-8506, banner :8443-8490, BingkaiTugasTest 4 passed/1 skipped + node gate exit 0). '
    f'Blockers: C-0 CR has not reviewed head 5fb318e5; C-7 suite not green (F-1, F-5, F-8 all pre-existing); C-5 served-app clauses unexecuted.',
    f'{ts} [09-qa] artifact: projects/mylrmp/05-qa/TC-001-004-report-r1.md (+ evidence/tc-001-004-r1/run1b/)',
    f'{ts} [09-qa] ESCALATION: irfan_dev moved 5fb318e5 -> 763795fa at 17:07 during this run (4 PHP files: app/, database/; no CR review, no PR). '
    f'The numbers above are for 5fb318e5 only; the tracking branch is now a build QA has not gated. Also F-8: resources/views/public/borang-srs/_label-svg.blade.php:330 compiles to invalid PHP (500 on every page that includes it).',
]
with open(cli, 'a', encoding='utf-8', newline='') as f:
    for l in lines:
        f.write(l + '\r\n')

msg = (
    "[QA] PASS-with-conditions TC-001-004: 15/24 criteria PASS, 9 CONDITION, 0 FAIL, 0 OPEN. D3 + F-2 CLOSED on 5fb318e5 "
    "(4 equal tracks >=1241, 2x2 equal 960-1240, no h-scroll at 13 widths; anchors at EOF, BingkaiTugasTest 4 passed/1 skipped, node gate exit 0). "
    "Run 1 does not bank (0/3): C-0 CR has not seen this head, C-7 suite not green (F-1/F-5/F-8, all pre-existing), C-5 served-app clauses unexecuted. "
    "ESCALATION: irfan_dev moved 5fb318e5->763795fa at 17:07 mid-run (4 PHP files, no CR/PR) - QA numbers are for 5fb318e5 only. "
    "Report: projects/mylrmp/05-qa/TC-001-004-report-r1.md"
)

hub = os.path.join(root, r"projects\mylrmp\log\hub")
name = "pending-" + datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "-qa.json"
payload = {
    "message": msg,
    "artifact": "projects/mylrmp/05-qa/TC-001-004-report-r1.md",
    "project": "mylrmp",
    "role": "09-qa",
    "group": "battlestar-devteam",
    "sent_at": datetime.datetime.now().astimezone().isoformat(),
    "hub_push": "queued (group messages have no hub route on this node; see team rules, dual-write = queue + retry)",
}
path = os.path.join(hub, name)
open(path, 'w', encoding='utf-8').write(json.dumps(payload, ensure_ascii=False, indent=1))

group_log = os.path.join(root, r"projects\mylrmp\log\hub\2026-12-08_group.log")
with open(group_log, 'a', encoding='utf-8', newline='') as f:
    f.write(f'{ts} [09-qa] {msg}\r\n')
    f.write(f'{ts} [09-qa] hub_push: queued -> projects/mylrmp/log/hub/{name} (404 on group route, retried by next turn)\r\n')

print("cli tail:")
print(open(cli, encoding='utf-8').read()[-700:])
print("\nhub file:", path)
print(json.dumps(payload, ensure_ascii=False, indent=1)[:500])
