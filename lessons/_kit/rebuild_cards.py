"""Rebuild only the No writing access cards (lessons/<slug>/cards.html and cards.pdf) from the lesson defs, without a
full render_site.py run (a full re-render drifts other content). Tim (4 Dec): each lesson's cards file holds every card
the lesson needs. Usage, at the repo root:
    python3 lessons/_kit/rebuild_cards.py                  every lesson that has No-pencil ways
    python3 lessons/_kit/rebuild_cards.py <slug> [<slug>]  only these lessons (folder names under lessons/)
Prints one line per lesson: slug, cards, pages."""
import json, os, re, subprocess, sys

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(KIT))
sys.path.insert(0, KIT)
import nopencil_cards  # noqa: E402
from lessons import LESSONS  # noqa: E402

ix = {l['id']: l['path'] for l in json.load(open(os.path.join(ROOT, 'lessons', 'index.json')))['lessons']}
want = set(sys.argv[1:])
n = 0
for L in LESSONS:
    if not L.get('nopencil') or L['id'] not in ix: continue
    path = ix[L['id']]; slug = path.strip('/').split('/')[-1]
    if want and slug not in want: continue
    out = os.path.join(ROOT, path)
    if not os.path.isdir(out): continue
    k = nopencil_cards.build(L, out)
    pdf = os.path.join(out, 'cards.pdf')
    pages = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1)) if k else 0
    want_p = open(os.path.join(out, 'cards.html'), encoding='utf-8').read().count('<div class="pg">') if k else 0
    print(slug, k, 'cards', pages, 'pages', '' if pages == want_p else 'OVERFLOW (%d sheets)' % want_p, flush=True)
    n += 1
print(n, 'lessons rebuilt')
