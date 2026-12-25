"""Mastery Practice, equal parts, fractions of shapes and groups, coins (files qe_*): the drawings, the tools and the lesson frame.
A paper = {s: cols | rows | grid | x | circle | tri4 | triU, n | cols, rows | ws, hs: sizes that are not equal, sh: shaded parts, sq: a square},
the same words the Paper folding tool reads (player/tk/paperfold.js), so the page and the tool show the same shape."""
import math, random, re
from draw import *
from content import P
from column import WHO, index
from pics import art

GY = '#BDBDBD'                                   # shaded, on the plain pictures
ONE = {2: 'half', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth', 8: 'eighth', 10: 'tenth', 100: 'hundredth'}
def fw(k, n): return f'{k} {ONE[n]}' if k == 1 else f'{k} ' + ('halves' if n == 2 else ONE[n] + 's')
def many(n): return 'halves' if n == 2 else ONE[n] + 's'
def cap(s): return s[0].upper() + s[1:]
def pl(n, w): return f'{n} {w}' + ('' if n == 1 else 's')
def ands(L): return L[0] if len(L) == 1 else ', '.join(L[:-1]) + ' and ' + L[-1]

# ------------------------------------------------------------------ the shapes
def polys(z, cx, cy, w, h):
    """the parts of a paper as points, the same way the tool cuts them"""
    s = z['s']; rot = lambda q, a: (cx + q[0] * math.cos(a) - q[1] * math.sin(a), cy + q[0] * math.sin(a) + q[1] * math.cos(a))
    if s == 'circle':
        R = min(w, h) / 2; W = z.get('ws') or [1] * z['n']; t, o = 0, []
        for v in W:
            d = 2 * math.pi * v / sum(W); o.append([(cx, cy)] + [(cx + R * math.sin(t + d * i / 30), cy - R * math.cos(t + d * i / 30)) for i in range(31)]); t += d
        return o
    if s == 'x': q = min(w, h) / 2; return [[(cx, cy)] + [rot(p, i * math.pi / 2) for p in ((-q, -q), (q, -q))] for i in range(4)]
    if s in ('tri4', 'triU'):
        H = min(h, w * .866); b = H / .866; T = cy - H / 2; mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); t, r, l = (cx, T), (cx + b / 2, T + H), (cx - b / 2, T + H)
        if s == 'tri4': a, c, d = mid(t, r), mid(t, l), mid(r, l); return [[t, a, c], [c, d, l], [a, r, d], [c, a, d]]
        M, hw = (cx, T + H * .55), b * .275; return [[t, M, (cx - hw, M[1])], [t, (cx + hw, M[1]), M], [(cx - hw, M[1]), M, (cx, T + H), l], [M, (cx + hw, M[1]), r, (cx, T + H)]]
    if z.get('sq'): w = h = min(w, h)
    cw = z.get('ws') or [1] * (z.get('cols') or (z['n'] if s == 'cols' else 1)); rh = z.get('hs') or [1] * (z.get('rows') or (z['n'] if s == 'rows' else 1)); o = []; y = cy - h / 2
    for r in rh:
        hh = h * r / sum(rh); x = cx - w / 2
        for q in cw: ww = w * q / sum(cw); o.append([(x, y), (x + ww, y), (x + ww, y + hh), (x, y + hh)]); x += ww
        y += hh
    return o
def count(z): return len(polys(z, 0, 0, 10, 10))
def mid(p):
    """the middle of a part (its center of mass)"""
    A = X = Y = 0
    for a, b in zip(p, p[1:] + p[:1]): c = a[0] * b[1] - b[0] * a[1]; A += c; X += (a[0] + b[0]) * c; Y += (a[1] + b[1]) * c
    return X / (3 * A), Y / (3 * A)
def size(p): return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 2
def even(z): return not z.get('ws') and not z.get('hs') and z['s'] != 'triU'
def pap(z, cx=110, cy=70, w=180, h=110, c=GY, cols=None, lab=None, fz=20, lines=True, sw=2.6):
    """a paper: c = the color of its shaded parts; cols = a color for each part; lab = words on the parts; lines=False = only its edge"""
    Q = polys(z, cx, cy, w, h); d = lambda p: 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in p) + 'Z'; o = ''
    for i, p in enumerate(Q):
        f = cols[i] if cols else c if i in z.get('sh', ()) else '#fff'
        o += f'<path d="{d(p)}" fill="{f}" stroke="{"#222" if lines else f}" stroke-width="{sw}" stroke-linejoin="round"/>'
    if not lines:
        if z['s'] == 'circle': o += f'<circle cx="{cx}" cy="{cy}" r="{min(w, h) / 2}" fill="#fff" stroke="#222" stroke-width="{sw}"/>'
        else:
            if z['s'] == 'x' or z.get('sq'): w = h = min(w, h)
            if z['s'] in ('tri4', 'triU'): H = min(h, w * .866); b = H / .866; o += f'<path d="M{cx} {cy - H / 2:.1f}L{cx + b / 2:.1f} {cy + H / 2:.1f}H{cx - b / 2:.1f}Z" fill="#fff" stroke="#222" stroke-width="{sw}" stroke-linejoin="round"/>'
            else: o += f'<rect x="{cx - w / 2:g}" y="{cy - h / 2:g}" width="{w:g}" height="{h:g}" fill="#fff" stroke="#222" stroke-width="{sw}"/>'
    if lab:
        for i, p in enumerate(Q):
            if i < len(lab) and lab[i] != '': x, y = mid(p); o += tx(round(x, 1), round(y + fz * .36, 1), lab[i], fz)
    return o
def box1(z, h=140, **k): return svg(h, pap(z, cy=h / 2, h=h - 24, **k))
def three(Z, h=112, hit=(), **k):
    """shapes side by side, named A, B, C; hit = the ones with a green ring"""
    w = 220 / len(Z); o = ''
    for i, z in enumerate(Z):
        x = w * (i + .5); s = min(w - 14, 74)
        if i in hit: o += f'<rect x="{x - w / 2 + 2:.1f}" y="2" width="{w - 4:.1f}" height="{h - 4}" rx="10" fill="#EAF6EA" stroke="{GR}" stroke-width="3"/>'
        o += pap(z, x, 14 + s / 2, s, s if z['s'] not in ('cols', 'rows', 'grid') or z.get('sq') else s * .72, sw=2, **k) + tx(x, h - 8, 'ABCD'[i], 18)
    return svg(h, o)

LIKE = {2: [dict(s='cols', n=2), dict(s='rows', n=2), dict(s='circle', n=2), dict(s='cols', n=2, sq=1), dict(s='rows', n=2, sq=1)],
        3: [dict(s='cols', n=3), dict(s='circle', n=3), dict(s='rows', n=3, sq=1), dict(s='rows', n=3), dict(s='cols', n=3, sq=1)],
        4: [dict(s='grid', cols=2, rows=2, sq=1), dict(s='circle', n=4), dict(s='cols', n=4), dict(s='x'), dict(s='tri4'), dict(s='grid', cols=2, rows=2), dict(s='rows', n=4, sq=1), dict(s='cols', n=4, sq=1)],
        6: [dict(s='cols', n=6), dict(s='circle', n=6), dict(s='grid', cols=3, rows=2)], 5: [dict(s='cols', n=5), dict(s='circle', n=5), dict(s='rows', n=5, sq=1)], 8: [dict(s='cols', n=8), dict(s='circle', n=8), dict(s='grid', cols=4, rows=2)]}
BAD = {2: [dict(s='cols', ws=[1, 2.4]), dict(s='circle', ws=[1, 2.6]), dict(s='rows', hs=[1, 2.6], sq=1), dict(s='cols', ws=[2.6, 1], sq=1), dict(s='rows', hs=[2.4, 1])],
       3: [dict(s='cols', ws=[1, 2.6, 1.2]), dict(s='circle', ws=[1, 1, 3]), dict(s='rows', hs=[1, 1, 2.6], sq=1), dict(s='cols', ws=[2.6, 1, 1], sq=1), dict(s='rows', hs=[2.4, 1, 1])],
       4: [dict(s='grid', ws=[2.2, 1], hs=[1, 1.9], sq=1), dict(s='circle', ws=[1, 2.8, 1, 1]), dict(s='cols', ws=[1, 1, 1, 2.8]), dict(s='triU'), dict(s='rows', hs=[1, 2.8, 1, 1], sq=1), dict(s='cols', ws=[2.6, 1, 1, 1.6])]}
def shaded(z, k, c=None): return dict(z, sh=list(range(k)))
def key(z): return repr(sorted((a, b) for a, b in z.items() if a not in ('l',)))

# ------------------------------------------------------------------ the tools
def fold(L, ask='equal', words='', v='', lb='', **k):
    """Paper folding: one part is laid on the others; words = the last line, *blue*"""
    d = dict(k='paperfold', job='fold', items=L, ask=ask)
    if words: d['words'] = words
    if v: d['v'] = v
    if lb: d['lb'] = lb
    return dict(d, **k)
def tab(head, rows, say, eq, ans, hl=None):
    """a table that fills in step by step. A cell '3@1' shows at step 1; words: {yellow} |orange| ~green~ [answer]; the last line: 'x // why // echo'"""
    cut = lambda c: re.sub(r'@\d+$', '', str(c)); hl = hl or [-1] + [min(i, len(rows) - 1) for i in range(len(say) - 1)]
    return dict(k='datatable', corner=head[0], cols=head[1:], rows=[cut(r[0]) for r in rows], data=[[cut(c) for c in r[1:]] for r in rows], work=dict(do='table', head=head, rows=[[str(c) for c in r] for r in rows], hl=hl, say=say, eq=eq, ans=str(ans)))

# ------------------------------------------------------------------ a problem and a lesson
def mk(q, how, ans, short, tools, say, cv, a='', k='', fig=None, done=0, big=True, sm=None, story=True):
    """q the words, how the steps, a the question's picture, k the answer's, fig = [before, after] for the Steps"""
    p = P(q, how, ans, tools, say, cv, q=story, done=done); p['fig'] = list(fig or (a, k))
    if sm: p['sum'] = list(sm)
    return art(p, a, k, str(short), big)
def yn(ok): return 'Yes' if ok else 'No'
def inn(v): return re.sub(r'^<svg[^>]*>|</svg>$', '', v)
def put_(v, x, y, k=1): return f'<g transform="translate({x:g} {y:g})' + (f' scale({k:g})' if k != 1 else '') + f'">{inn(v)}</g>'
def work(fin, own=()):
    """w = (picture with nothing done, picture with the ticked step on it): what Work here shows in a Finish it problem. None = the question's own picture"""
    for p in list(fin) + list(own):
        w = p.pop('w', None)
        if w and any(p is q for q in fin) and w[min(p['done'], 1)]: p['art'] = w[min(p['done'], 1)]
def lesson(slug, types, ex, info):
    g = slug[0].upper() if slug[0] == 'k' else slug[1]
    for n, c, f, o in types: work(f, o)
    work((), ex)
    return dict(grade=g, cls='gk' if g == 'K' else 'g' + g, std=info['ccss'].replace(', ', ' · '), title=info['title'], types=[dict(name=n, chart=c, finish=f, own=o) for n, c, f, o in types], exit=ex)

def lessons(): return {}
