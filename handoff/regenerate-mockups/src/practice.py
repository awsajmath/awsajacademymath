# Writes the mockup Practice page and its key (one data list, so the key cannot drift from the page).
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
from gen import blocks
OUT = sys.argv[1]
CSS = open(os.path.join(os.path.dirname(__file__), 'paper.css')).read()
# (start number, show blocks?, stars)
P = [(43, True, 1), (126, True, 1), (261, True, 2), (507, False, 2), (94, False, 3), (693, False, 3)]
for n, pic, st in P: assert len(str(n + 10)) in (2, 3)
def jb(ans, nd, key, mm=15):
    d = str(ans) if key else ' ' * nd
    return '<span class="jb">' + ''.join(f'<span class="dc" style="width:{mm}mm;height:{mm}mm;{"border-left:2px dashed #888;" if i else ""}">{c.strip()}</span>' for i, c in enumerate(d)) + '</span>'
def page(key):
    cards = []
    for i, (n, pic, st) in enumerate(P, 1):
        a = n + 10; nd = len(str(a))
        svg = blocks(n) if pic else ''
        if svg: svg = re.sub(r'width="\d+" height="\d+"', 'style="max-width:100%;height:27mm"', svg, 1)
        note = f'<div class="knote">{n} + 10 = {a}' + (' · 9 tens + 1 ten = 10 tens = 1 hundred' if (n // 10 % 10) == 9 else '') + (' · 0 tens become 1 ten' if (n // 10 % 10) == 0 else '') + '</div>' if key else ''
        cards.append(f'<div class="card"><span class="n">{i}</span><span class="stars">{"★" * st}</span><div class="q">Find 10 more than {n}.</div>'
                     f'<div class="vis">{svg}</div><div class="ans">{jb(a, nd, key)}</div>{note}</div>')
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Practice page{" key" if key else ""}</title><style>{CSS}</style></head><body><div class="page">
<div class="top">Name:<span class="l"></span>Date:<span class="d"></span></div>{'<span class="keytag">Key</span>' if key else ''}<span class="lvl">Core</span>
<h1>Practice page</h1><div class="sub">Find 1, 10 or 100 more or less · Find 10 more · 6 problems, easy to hard</div><div class="rule"></div>
<div class="grid fill">{''.join(cards)}</div>
<div class="foot"><span>Grade 2 · Practice page · Core · Mixed{" · Key" if key else ""} · version v7</span><span>Awsaj Academy</span></div></div></body></html>'''
open(os.path.join(OUT, 'practice-page.html'), 'w').write(page(False))
open(os.path.join(OUT, 'practice-key.html'), 'w').write(page(True))
