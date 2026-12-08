import json, sys

def load(p):
    return json.load(open(p, encoding='utf-8'))

def analyse(path, label, ac6_widths):
    d = load(path)
    out = []
    for w in sorted(d, key=int):
        x = d[w]
        cards = x['cards']
        widths = sorted({round(c['w'], 2) for c in cards})
        rows = x['rows']
        per_row = len(cards) / rows if rows else 0
        equal = all(abs(c['w'] - cards[0]['w']) < 0.6 for c in cards) if rows == 1 else \
                all(len({round(c['w'], 2) for c in cards if c['top'] == t}) == 1 for t in {c['top'] for c in cards})
        label_lines = [c['labelLines'] for c in cards]
        offs = sorted({c['valOffset'] for c in cards})
        hscroll = x['docW'] > x['docClient'] or x['mainScroll'] > x['mainClient']
        out.append(dict(w=int(w), grid=x['gridCols'], cols=per_row, widths=widths, equal=equal,
                        lines=label_lines, offsets=offs, rowH=x['rowH'], hscroll=hscroll,
                        doc=(x['docW'], x['docClient']), main=(x['mainScroll'], x['mainClient']),
                        tb=len(x['topbar']), sb=x['sidebar']['n']))
    return d, out

def fmt(rows, label):
    print(f"===== {label} =====")
    print("w    | cols | widths                    | equal | labelLines | valOffsets | rowH  | hscroll | doc      | main")
    for r in rows:
        print(f"{r['w']:<4} | {r['cols']:<4} | {str(r['widths']):<25} | {str(r['equal']):<5} | "
              f"{str(r['lines']):<10} | {str(r['offsets']):<10} | {r['rowH']:<5} | {str(r['hscroll']):<7} | "
              f"{r['doc']} | {r['main']}")

def touch(d, w):
    x = d[str(w)]
    tb = x['topbar']
    sb = x['sidebar']['rows']
    tb_bad = [c for c in tb if c['w'] < 44 - 0.01 or c['h'] < 44 - 0.01]
    sb_bad = [r for r in sb if r['h'] < 44 - 0.01 or r['w'] < 44 - 0.01]
    print(f"-- touch targets @{w}: topbar {len(tb)} controls, violations {len(tb_bad)}; "
          f"sidebar {len(sb)} rows, violations {len(sb_bad)}")
    for c in tb:
        print(f"     {'OK ' if c not in tb_bad else 'BAD'} {c['sel']:<26} {c['w']:>7.2f} x {c['h']:<6.2f} {c['txt'][:26]}")
    for r in sb_bad:
        print("     BAD sidebar", r)
    if sb:
        print("     sidebar min/max h:", min(r['h'] for r in sb), max(r['h'] for r in sb))

if __name__ == '__main__':
    d, rows = analyse(sys.argv[1], sys.argv[2], [])
    fmt(rows, sys.argv[2])
    for w in sys.argv[3:]:
        touch(d, w)
