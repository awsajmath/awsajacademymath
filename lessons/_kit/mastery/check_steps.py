#!/usr/bin/env python3
"""Mastery Practice (Tim, 24 Dec): the steps of a Finish it follow the anchor chart over it.
  python3 lessons/_kit/mastery/check_steps.py            every file: how many are wrong
  python3 lessons/_kit/mastery/check_steps.py qa_area    one file: each fault once, with the lessons that have it
The rules: 1. one step for each card of the chart, in the same order, and each step starts with the card's title ("See the groups:
draw 3 groups of 2"); only the numbers and the names may be others. 2. A step that is ticked and that is drawn (draw, circle, cross
out, join, color, jump ...) has its picture. 3. US words. It ends with 1 while something is left."""
import collections, glob, importlib, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from draw import plain
from column import WHO
DO = re.compile(r'\b(draw|cross out|circle|join|colou?r|shade|jump|mark|make|give|put|match|cut|trace|fill)\b', re.I)
UK = re.compile(r'\b(cuboids?|partition\w*|jugs?|ticks?|ticked|tins?|vertically opposite|right-angled|a dice|treble|pictograms?|forwards|backwards|trapezium|litres?|metres?|colour\w*|anticlockwise|maths|count(ing)? in \d+s|lots of)\b', re.I)
s = lambda h: re.sub(r'\s+', ' ', plain(re.sub('<[^>]+>', ' ', re.sub(r'<svg.*?</svg>', '', h, flags=re.S)))).strip()
hole = lambda t: re.sub(r'\[\[(?:w\|)?(.*?)\]\]', '___', t)
def norm(t):
    t = re.sub(r'\b(' + '|'.join(WHO) + r')\b', 'W', t); t = re.sub(r'\d[\d.,/]*(?<![.,])', '#', t)
    return re.sub(r'(# )+#', '#', re.sub(r'\s+', ' ', t)).strip().rstrip('.:').lower()
def faults(t):
    h = [s(x) for x in re.findall(r'<h4><i>\d</i>(.*?)</h4>', t['chart'], re.S)]; out = []
    for p in t['finish']:
        st = [s(hole(x)) for x in p['how']]
        if len(st) != len(h): out.append(('count', h, st))
        else:
            for a, b in zip(h, st):
                x, y = norm(a), norm(b)
                if not (y == x or y.startswith(x + ':') or y.startswith(x + ' ') or y.startswith(x + ',')): out.append(('words', h, st)); break
        for x in st[:p['done']]:
            if DO.search(x) and not re.search(r'read and color', x, re.I) and not p.get('pic') and not p.get('art'): out.append(('ticked, not drawn', h, [x]))
    w = UK.findall(s(t['chart']) + ' ' + ' '.join(p['prompt'] + ' ' + ' '.join(p['how']) for p in t['finish'] + t['own']))
    if w: out.append(('US words', [], sorted({x[0] for x in w})))
    return out
def main(names):
    bad = 0
    for f in sorted(glob.glob(H + '/*.py')):
        n = os.path.basename(f)[:-3]
        if n in ('build', 'draw', 'order', 'check_steps', 'skill') or names and n not in names: continue
        m = importlib.import_module(n); L = m.LESSONS if n == 'content' else getattr(m, 'lessons', dict)()
        G = collections.OrderedDict(); types = 0
        for slug, l in L.items():
            for i, t in enumerate(l['types']):
                types += 1
                for k, h, st in faults(t): G.setdefault((k, norm(' | '.join(h)), norm(' | '.join(st))), []).append((f'{slug}:{i + 1}', h, st))
        if not types: continue
        c = collections.Counter(k[0] for k in G); bad += len(G); print(f'{n}: {len(L)} lessons, {types} charts, {len(G)} kinds of fault', dict(c))
        if names:
            for (k, _, _), v in G.items(): print(f'\n{k}: {v[0][0]}' + (f' and {len(v) - 1} more' if len(v) > 1 else '') + ('\n   chart ' + ' | '.join(v[0][1]) if v[0][1] else '') + '\n   steps ' + ' | '.join(v[0][2]))
    print('left:', bad); sys.exit(1 if bad else 0)
if __name__ == '__main__': main(sys.argv[1:])
