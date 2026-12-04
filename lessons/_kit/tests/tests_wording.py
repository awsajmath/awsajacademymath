"""Audit E2 and E3 inside lessons/tests (not strand-measurement): UK words to US, "a 80°" to "an 80°", "subtract facts"
to "subtraction facts", tally "gates" to "groups of 5". Text only (URLs and ids untouched). Prints the changed pages.
Usage: python3 lessons/_kit/tests/tests_wording.py [--apply]"""
import glob, os, re, sys
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tests')
L, R = r'(?<![\w/.$\-])', r'(?![\w/$\-])'
def keep(rep):
    return lambda m: rep[0].upper() + rep[1:] if m.group(0)[0].isupper() else rep
RULES = [(re.compile(L + w + R, re.I), keep(r)) for w, r in
         [('spotty', 'spotted'), ('stripy', 'striped'), ('biscuits', 'cookies'), ('biscuit', 'cookie'), ('sweets', 'candies'),
          ('maths', 'math'), ('subtract facts', 'subtraction facts')]]
RULES += [(re.compile(L + r'(\d+) gates( of 5)?' + R), lambda m: m.group(1) + ' groups of 5'),
          (re.compile(L + r'1 gate( of 5)?' + R), lambda m: '1 group of 5'),
          (re.compile(L + r'([Aa]) ((?:8|11|18)\d*(?: cm|°| m\b))'), lambda m: ('an ' if m.group(1) == 'a' else 'An ') + m.group(2))]
apply = '--apply' in sys.argv
changed = []
for p in sorted(glob.glob(os.path.join(T, '*', '*.html')) + glob.glob(os.path.join(T, '*', 'items.json'))):
    if '/strand-measurement/' in p: continue
    t = open(p, encoding='utf-8').read(); n = t; c = 0
    for rx, f in RULES:
        n, k = rx.subn(f, n); c += k
    if c:
        changed.append((os.path.relpath(p, T), c))
        if apply: open(p, 'w', encoding='utf-8').write(n)
for p, c in changed: print(c, p)
print(len(changed), 'files', sum(c for _, c in changed), 'changes')
