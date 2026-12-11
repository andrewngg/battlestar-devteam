import re, sys, json, collections

path = sys.argv[1]
lines = open(path, encoding='utf-8', errors='replace').read().splitlines()
cls = None
fails = collections.Counter()
passes = collections.Counter()
order = []
for ln in lines:
    m = re.match(r'\s+(PASS|FAIL|WARN)\s+(Tests\\\S+)', ln)
    if m:
        cls = m.group(2)
        if m.group(1) == 'FAIL':
            order.append(cls)
        continue
    if cls and '⨯' in ln:
        fails[cls] += 1
    elif cls and '✓' in ln:
        passes[cls] += 1

print('classes seen:', len(set(list(passes) + list(fails))))
print('total ✓:', sum(passes.values()), ' total ⨯:', sum(fails.values()))
print('\nfailures per class:')
for k, v in fails.most_common():
    print(f'  {v:>3}  {k}   (of {v + passes[k]} tests in class)')
print('\nclasses with failures listed in file order:')
for k in order:
    print('  ', k)
