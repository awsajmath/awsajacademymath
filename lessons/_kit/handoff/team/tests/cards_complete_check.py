# python3 lessons/_kit/handoff/team/tests/cards_complete_check.py (repo root; no server): fast check of nopencil_test's card rule on every lesson
# every lesson with cards.pdf: the cards its No-pencil specs need (nopencil_test's cardWords rule) are in its own cards.pdf
import glob, os, re, sys, json, html, pypdf
sys.path.insert(0, 'lessons/_kit/handoff/team/tests')
from cards_test import specs
bad = []; n = 0
for pdf in sorted(glob.glob('lessons/*/cards.pdf')):
    d = os.path.dirname(pdf); slug = os.path.basename(d)
    if slug == 'cards': continue
    w = set()
    for e in specs(os.path.join(d, 'index.html')):
        for x in [e] + list(e.get('steps') or []):
            c = x.get('card')
            if c in ('number', 'fingers'): w.update(str(v) + '/9' if isinstance(v, int) and v > 20 else str(v) for v in x.get('choices') or [])
            if c == 'yesno': w.update(['yes', 'no'])
            if c == 'samediff': w.update(['same', 'different'])
            if c == 'morefewer': w.update(['more', 'fewer'])
            if c in ('word', 'picture'): w.update(str(v) for v in x.get('choices') or [])
    t = '\n'.join(p.extract_text() for p in pypdf.PdfReader(pdf).pages).lower()
    miss = [x for x in w if not any(re.search(r'(^|\s)' + re.escape(y.lower()) + r'(\s|$)', t) for y in x.split('/'))]
    if 'master set' in t or 'master.html' in t: miss.append('MENTIONS MASTER')
    n += 1
    if miss: bad.append((slug, sorted(miss)[:6]))
print(n, 'lessons;', len(bad), 'with missing cards')
for b in bad[:15]: print(' ', b)
