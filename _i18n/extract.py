import re, sys

fn = sys.argv[1]
src = open(fn).read()
seen=set()
for m in re.finditer(r'>([^<>]+)<', src):
    t = m.group(1).strip()
    if len(t) >= 2 and re.search(r'[A-Za-z]{2}', t) and not t.startswith('{%') and not t.startswith('{{'):
        if t not in seen:
            seen.add(t); print(repr(t))
