"""Nav audit: industri_nav / officer module data, base 64c153fa vs build 5fb318e5.

Extracts the array literal text (balanced-bracket scan, comments stripped) and
compares the multiset of (label, route, can, external) tuples plus item counts.
Fails loudly if the blocks do not parse into the expected shape.
"""
import subprocess, re, collections, json, sys

FILE = 'config/mylrmp-modules.php'
BASE, HEAD = '64c153fa', '5fb318e5'

def show(ref):
    return subprocess.run(['git', 'show', f'{ref}:{FILE}'], capture_output=True, text=True, encoding='utf-8').stdout

def block(text, key):
    i = text.index(f"'{key}' => [")
    j = text.index('[', i)
    depth, k = 0, j
    while k < len(text):
        if text[k] == '[':
            depth += 1
        elif text[k] == ']':
            depth -= 1
            if depth == 0:
                return text[j:k+1]
        k += 1
    raise SystemExit(f'unbalanced block for {key}')

def strip_comments(s):
    return re.sub(r'//[^\n]*', '', s)

def tuples(s):
    s = strip_comments(s)
    out = []
    # every array entry that has a label
    for m in re.finditer(r"'label'\s*=>\s*'([^']*)'([^\[\]]*)", s):
        label, rest = m.group(1), m.group(2)
        route = re.search(r"'route'\s*=>\s*'([^']*)'", rest)
        can = re.search(r"'can'\s*=>\s*'([^']*)'", rest)
        ext = re.search(r"'external'\s*=>\s*(true|false)", rest)
        href = re.search(r"'url'\s*=>\s*'([^']*)'", rest)
        out.append((label, route.group(1) if route else (href.group(1) if href else None),
                    can.group(1) if can else None, ext.group(1) if ext else None))
    return out

base, head = show(BASE), show(HEAD)
res = {}
for key in ('industri_nav',):
    tb, th = tuples(block(base, key)), tuples(block(head, key))
    cb, ch = collections.Counter(tb), collections.Counter(th)
    lost = list((cb - ch).elements())
    gained = list((ch - cb).elements())
    res[key] = dict(base_len=len(tb), head_len=len(th), lost=lost, gained=gained,
                    identical=cb == ch, base_unique=len(set(tb)), head_unique=len(set(th)))
    print(f"== {key} ==")
    print(f"  tuples base={len(tb)} head={len(th)} unique base={len(set(tb))} head={len(set(th))}")
    print(f"  lost  -> {lost}")
    print(f"  gained-> {gained}")
    print(f"  IDENTICAL: {cb == ch}")

# raw text diff of the whole file, to show what the 24/22 lines are
d = subprocess.run(['git', 'diff', '--numstat', f'{BASE}..{HEAD}', '--', FILE],
                   capture_output=True, text=True).stdout.strip()
print('\nwhole-file diff:', d)
print('\nlabels mentioned in the diff:')
dl = subprocess.run(['git', 'diff', '-U0', f'{BASE}..{HEAD}', '--', FILE],
                    capture_output=True, text=True, encoding='utf-8').stdout
for line in dl.splitlines():
    if line.startswith(('+', '-')) and 'label' in line:
        print('   ', line[:150])
json.dump(res, open(sys.argv[1], 'w', encoding='utf-8'), indent=1)
print('\nwrote', sys.argv[1])
