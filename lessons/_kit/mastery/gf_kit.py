"""Mastery Practice, Grade 2: pictures and small tools that gf_num.py, gf_place.py, gf_line.py and gf_words.py share. No lessons here."""
import random
from draw import *
from column import WHO, index
from content import M
import place
from decops import K, W, prob as prob_, right, chR, chA, word, lines, two_bar, rect, top, n, fig
from decimals import summed

def prob(s, done=0, pic=False):
    """prob of decops.py; a class with sum_() says itself what a tool reads"""
    p = prob_(s, done, pic)
    if done: p['pic'] = svg(130, s.cards()[0][0][2])          # step 1 is ticked: its drawing, as on the first card of the chart
    if hasattr(s, 'sum_'): p['sum'] = list(s.sum_())
    return p

PN = {0: 'ones', 1: 'tens', 2: 'hundreds'}
def pn(k, d=2): return PN[k] if d != 1 else PN[k][:-1]
def u(d, k): return f'{d} {pn(k, d)}'
def dg(v): return [v // 100, v // 10 % 10, v % 10]
def join(L): return L[0] if len(L) == 1 else ', '.join(L[:-1]) + ' and ' + L[-1]
def nl(a, b, step, **k): return dict({'k': 'numberline', 'from': a, 'to': b, 'step': step}, **k)
def pv(v): return dict(k='pvchart', digits=v, cols=['H', 'T', 'O'] if v > 99 else ['T', 'O'])
def pw(w, parts, ans): return dict(k='partwhole', whole=w, parts=parts, answer=ans)
def bm(w, parts, ans): return dict(k='barmodel', mode='partwhole', whole=w, parts=parts, answer=ans)
def b10(a, b, op): return dict(k='base10', a=a, b=b, op=op)
def col(a, b, op): return dict(k='column', op=op, a=str(a), b=str(b), mode='steps')


# ------------------------------------------------------------------ pictures
def pc(v, y=34, hi=(), C=None, h=50, blank=()): return place.places([(v, 0)], y, hi, C, h, True, blank)
HTO = {2: BL, 1: OR, 0: RE}
def oline(L, labs, y=74, hit=None, up=None):
    """an open number line: the points of L with a jump and its label between them; hit = the point in yellow"""
    up = L[-1] > L[0] if up is None else up; k = max(len(labs), 1); x = {1: [44, 176], 2: [30, 122, 194], 3: [24, 82, 140, 196], 4: [22, 68, 112, 156, 198]}[k]; z = 18 if k < 3 else 15 if k < 4 else 13
    if k == 2 and hit == 'even': x = [30, 110, 190]; hit = 2
    if not up: x = [220 - v for v in x]
    o = f'<path d="M6 {y}H214" stroke="#222" stroke-width="2.2"/>'
    for i, v in enumerate(L):
        t = '?' if v is None else n(v); o += f'<path d="M{x[i]} {y - 7}v14" stroke="#222" stroke-width="2.2"/>' + (hl(x[i] - len(t) * z * .31 - 5, y + 11, len(t) * z * .62 + 10, 24) if i == hit or v is None else '') + tx(x[i], y + 30, t, z, BL if not i else '#111')
        if i and i <= len(labs) and labs[i - 1]: o += arc(x[i - 1], x[i], y - 8, True, labs[i - 1], [OR, RE, GR, BL][i - 1])
    return o
def ticks(a, b, k, y=70, marks={}, labels=None, dot_=None, mid=False):
    """a number line from a to b with k equal parts; labels = the marks (0 to k) with a number, marks = {mark: 'y'} in yellow"""
    X = lambda i: 24 + 172 * i / k; o = f'<path d="M8 {y}H212" stroke="#222" stroke-width="2.2"/>'; labels = (0, k) if labels is None else labels; z = 17 if max(len(n(b)), 1) * len(labels) < 14 else 14
    for i in range(k + 1):
        big = i in (0, k) or i in labels; o += f'<path d="M{X(i):.1f} {y - (9 if big else 6)}v{18 if big else 12}" stroke="#222" stroke-width="2"/>'
    for i in labels:
        v = a + (b - a) * i // k; t = '?' if marks.get(i) == '?' else n(v); w = len(t) * z * .62 + 8; x = min(max(X(i), w / 2 + 1), 219 - w / 2); o += (hl(x - w / 2, y + 12, w, z * 1.3) if i in marks else '') + tx(round(x, 1), y + 13 + z, t, z)
    if dot_ is not None: d = 24 + 172 * (dot_ - a) / (b - a); w = len(n(dot_)) * 5; o += f'<circle cx="{d:.1f}" cy="{y}" r="6.5" fill="{BL}"/>' + tx(round(min(max(d, w + 2), 218 - w), 1), y - 16, n(dot_), 17, BL)
    return o
def blocks(v, y=30, z=34, hide=(), show=None):
    """base 10 blocks: hundreds blue, tens orange, ones red; show = [h, t, o] other than the digits"""
    h, t, o = show or dg(v); f = 9; hw = z + (h - 1) * f if h else 0; tw = t * 8 - 2 if t else 0; ow = ((o - 1) // 5 + 1) * 9 - 2 if o else 0; W_ = hw + tw + ow + 12 * (sum(map(bool, (h, t, o))) - 1); k = min(208 / W_, 118 / (z + 12), 2.3); x = 0; s = ''
    for i in range(h): s += f'<rect x="{x + i * f}" y="{i * 1.2:.1f}" width="{z}" height="{z}" fill="{B5}" stroke="#123" stroke-width="1"/>'
    x += hw + 12 * bool(h)
    for i in range(t): s += f'<rect x="{x + i * 8}" y="0" width="6" height="{z}" fill="{O5}" stroke="#321" stroke-width=".9"/>' + f'<path d="M{x + i * 8} {z / 2}h6" stroke="#321" stroke-width=".6"/>'
    x += tw + 12 * bool(t)
    for i in range(o): s += f'<rect x="{x + i // 5 * 9}" y="{z - 6 - i % 5 * 7}" width="6" height="6" fill="#E57368" stroke="#311" stroke-width=".9"/>'
    return f'<g transform="translate({110 - W_ * k / 2:.1f} {y}) scale({k:.3f})">{s}</g>'
def bonds(whole, parts, y=30, cols=(BL, OR, RE), z=None, r=None):
    """a part-whole model with 2 or 3 parts; '?' is yellow"""
    P_ = [str(p) for p in parts]; k = len(P_); L = max(len(str(whole)), *map(len, P_)); r = r or (17 if L < 3 else 21); z = z or (20 if L < 3 else 18); xs = [66, 154] if k == 2 else [38, 110, 182]; o = ''.join(f'<line x1="110" y1="{y}" x2="{x}" y2="{y + 62}" stroke="#222" stroke-width="2"/>' for x in xs)
    F = {BL: LB, OR: LO, RE: OO, '#111': '#fff'}
    for x, Y, t, c in [(110, y, str(whole), '#111')] + [(x, y + 62, t, cols[i]) for i, (x, t) in enumerate(zip(xs, P_))]: o += f'<circle cx="{x}" cy="{Y}" r="{r}" fill="{YE if t == "?" else F.get(c, "#fff")}" stroke="#222" stroke-width="1.6"/>' + tx(x, Y + z * .36, t, z, '#111' if t == '?' else c)
    return o
def said(v, z=22): return lines((v, '#111', 1), z=z, y=80)


# ------------------------------------------------------------------ one lesson = its types
class Maker:
    """picks the numbers of one lesson and builds its types"""
    def __init__(m, slug, info):
        m.slug, m.info, m.r, m.seen = slug, info, random.Random(slug), set(); m.who = [w for w in WHO if w != 'Omar']; m.r.shuffle(m.who); m.oks = [False, True] + m.r.sample([False, True, True, False], 4)
    def pick(m, make, f=lambda s: True):
        for _ in range(100000):
            s = make()
            if s is None or not s.ok() or s.key() in m.seen or not f(s): continue
            m.seen.add(s.key()); return s
        raise SystemExit(f'no numbers for {m.slug}')
    def T(m, name, ch, fin, own): return dict(name=name, chart=ch, finish=[fin(0), fin(1)], own=[own(i) for i in range(4)])
    def three(m, mk, c=lambda s: True, f=lambda s: True, name=None):
        """mk = how to make a problem, or a list of 6 ways (2 to finish, 4 to do)"""
        L = mk if isinstance(mk, list) else [mk] * 6; s = m.pick(L[0], lambda s: f(s) and c(s)); s.title = name or s.title; return m.T(name or s.title, chA(s), lambda i: prob(m.pick(L[i], f), 1 - i, True), lambda i: prob(m.pick(L[i + 2], f)))
    def rt(m, mk, c=lambda s: True, f=lambda s: True):
        bad = lambda s: s.wrong()[0] not in ('', '0', s.a, None) and f(s)
        return m.T('Is it right?', chR(m.pick(mk, lambda s: bad(s) and c(s))), lambda i: right(m.pick(mk, bad), m.who[i], m.oks[i], 1 - i), lambda i: right(m.pick(mk, bad), m.who[i + 2], m.oks[i + 2]))
    def stories(m, name, L, mk, c=lambda s: True, w=word):
        """L = 7 stories: the chart, 2 to finish, 4 to do; mk(story) makes the problem"""
        x = [m.pick(lambda: mk(t), c if not i else lambda s: True) for i, t in enumerate(L)]; return m.T(name, x[0].chart(name), lambda i: w(x[1 + i], 1 - i), lambda i: w(x[3 + i]))
    def one(m, mk, f=lambda s: True): return prob(m.pick(mk, f))
    def lesson(m, types, exit): i = m.info; return dict(grade='2', cls='g2', std=i['ccss'].replace(', ', ' · '), title=i['title'], types=types, exit=exit)


def lessons(): return {}
