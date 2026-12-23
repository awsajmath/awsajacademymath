"""Mastery Practice, shared by the gb_ files (Grades 4 and 5: multiply, divide, factors, powers of 10): a problem = a small class (its words, steps,
tools, pictures, chart, usual mistake); Pick() takes numbers by the lesson's own name. No lessons of its own."""
import random, re
from draw import *
from content import P, M
import column
from column import WHO, index


def N(x): return f'{x:,}'
def fig(p, a, b): p['fig'] = [svg(130, a), svg(130, b)]; return p
def TL(k, **x): return dict(k=k, **x)
def lst(L): return ', '.join(map(str, L))
def fit(t, z, W=206): return round(min(z, W / max(1, len(t)) / .54), 1)
def lines(*r, z=26, y=44, g=42, x=110, W=206):
    """lines of text, each (text, color[, yellow])"""
    o = ''
    for i, t in enumerate(r):
        k = fit(t[0], z, W); Y = y + i * g
        if len(t) > 2 and t[2]: w = min(W + 10, len(t[0]) * k * .56 + 14); o += hl(x - w / 2, Y - k * .92, w, k * 1.28)
        o += tx(x, Y, t[0], k, t[1])
    return o
def spread(xs, y, t, z, c='#111'):
    """1 number with room between its digits (1 text, so the Steps window never hides a digit of it)"""
    return f'<text x="{" ".join(f"{x:g}" for x in xs)}" y="{y:g}" font-family="Andika, sans-serif" font-size="{z}" font-weight="700" text-anchor="middle" fill="{c}">{t}</text>'
def rect(x, y, w, h, c='#fff', t='', col='#111', z=19): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" stroke="#222" stroke-width="1.6"/>' + (tx(round(x + w / 2, 1), round(y + h / 2 + z * .36, 1), t, z, col) if str(t) else '')
def top(x1, x2, y, t, z=18, c='#111', q=False): m = (x1 + x2) / 2; w = len(str(t)) * z * .58 + 8; return f'<path d="M{x1:.1f} {y} v-7 h{x2 - x1:.1f} v7" fill="none" stroke="#111" stroke-width="1.8"/>' + (hl(m - w / 2, y - 12 - z, w, z * 1.25) if q else '') + tx(m, y - 12, t, z, c)
def chips(L, y=20, lit=(), z=18, W=208, x=110, col='#111', fill='#fff', on=YE, gap=5, cross=(), per=99):
    """numbers in small boxes, in rows in the middle; lit = the ones in color"""
    rows, r, w = [], [], 0; bw = lambda n: max(z * 1.35, len(str(n)) * z * .6 + 9)
    for n in L:
        if r and (w + bw(n) > W or len(r) >= per): rows.append(r); r, w = [], 0
        r.append(n); w += bw(n) + gap
    rows.append(r); o = ''; h = z * 1.45
    for i, r in enumerate(rows):
        X = x - (sum(bw(n) + gap for n in r) - gap) / 2; Y = y + i * (h + gap)
        for n in r:
            o += f'<rect x="{X:.1f}" y="{Y:.1f}" width="{bw(n):.1f}" height="{h:.1f}" rx="4" fill="{on if n in lit else fill}" stroke="#444" stroke-width="1.4"/>' + tx(round(X + bw(n) / 2, 1), round(Y + h * .73, 1), n, z, col)
            if n in cross: o += f'<path d="M{X + 3:.1f} {Y + h - 3:.1f}L{X + bw(n) - 3:.1f} {Y + 3:.1f}" stroke="{RE}" stroke-width="2.4"/>'
            X += bw(n) + gap
    return o
def array(r, c, y=10, H=112, W=200, x=110, colors=None, fill=B5, shape='dot'):
    """r rows of c: dots or squares, as big as the room allows"""
    s = min(H / r, W / c, 24); X, Y = x - s * c / 2, y + (H - s * r) / 2; o = ''
    for i in range(r):
        for j in range(c):
            f = colors(i, j) if colors else fill
            o += f'<circle cx="{X + (j + .5) * s:.1f}" cy="{Y + (i + .5) * s:.1f}" r="{s * .38:.1f}" fill="{f}" stroke="#222" stroke-width="1"/>' if shape == 'dot' else f'<rect x="{X + j * s:.1f}" y="{Y + i * s:.1f}" width="{s:.1f}" height="{s:.1f}" fill="{f}" stroke="#222" stroke-width="1.1"/>'
    return o
def hops(p, y=74, lab='', ends=(), marks=(), z=17, show=None, cross=False, every=1, only=False):
    """a number line with jumps through the points p; marks = other points in red under the line"""
    a, b = p[0], p[-1]; lo, hi = min(p), max(p); X = lambda v: 20 + 180 * (v - lo) / (hi - lo); z = min(z, 180 / max(1, len(p) - 1) / max(len(N(v)) for v in p) / .6 * every); o = f'<path d="M6 {y}H214" stroke="#222" stroke-width="2.2"/>'
    for i, v in enumerate(p):
        o += f'<path d="M{X(v):.1f} {y - 6}v12" stroke="#222" stroke-width="2.2"/>'
        if (i in ends and not only) or v in ends: w = len(N(v)) * z * .6 + 10; o += hl(X(v) - w / 2, y + 9, w, z * 1.35)
        if show is None or v in show: o += tx(round(X(v), 1), round(y + 12 + z * .85, 1), N(v).replace('-', M), round(z, 1))
        if i: u = p[i - 1]; m = (X(u) + X(v)) / 2; d = min(26, abs(X(v) - X(u)) * .7 + 6); o += f'<path d="M{X(u):.1f} {y - 7} Q{m:.1f} {y - 7 - 2 * d:.1f} {X(v):.1f} {y - 7}" fill="none" stroke="{OR}" stroke-width="2.4"/>' + (tx(round(m, 1), round(y - 13 - d, 1), lab, round(min(16, abs(X(v) - X(u)) / max(1, len(lab)) / .55), 1), OR) if lab and (abs(X(v) - X(u)) / max(1, len(lab)) / .55 > 11) else '')
    for v in marks: o += f'<path d="M{X(v):.1f} {y - 10}v20" stroke="{RE}" stroke-width="3"/>' + tx(round(X(v), 1), y + 48, N(v), 17, RE) + f'<path d="M{X(v):.1f} {y + 14}v18" stroke="{RE}" stroke-width="1.6" stroke-dasharray="3 3"/>'
    return o
def wrap(t, n):
    o = ['']
    for w in t.split(' '):
        if o[-1] and len(o[-1]) + 1 + len(w) > n: o.append(w)
        else: o[-1] = (o[-1] + ' ' + w).strip()
    return o
def note(a, b):
    """the card "Say why": No., the true sentence and the reason"""
    A, B = [[re.sub('[<>]', lambda m: SGN[m[0]], t) for t in wrap(x, n)] for x, n in ((a, 24), (b, 25))]; L = [(t, '#111') for t in A] + [(t, '#0D47A1') for t in B]; z = 15; g = 20 if len(L) < 5 else 18; y = 66 - (len(L) * g) / 2 + 13
    return '<rect x="4" y="6" width="212" height="112" rx="8" fill="#FFF8DC" stroke="#999"/>' + ''.join(tx(110, round(y + i * g, 1), t, z, c) for i, (t, c) in enumerate(L))
SGN = {'<': '&lt;', '>': '&gt;'}
def versus(w, a, W=150):
    """Omar's answer over mine"""
    if re.fullmatch(r'(\d+ )?\d+/\d+|\d+', a) and '/' in w + a:
        q = lambda t: (int(m[1] or 0), int(m[2]), int(m[3])) if (m := re.fullmatch(r'(?:(\d+) )?(\d+)/(\d+)', t)) else (int(t), 0, 1)
        return tx(28, 42, 'Omar', 17) + tx(28, 104, 'Me', 17) + eq(34, [(*q(w), RE)], 27, mid=130) + eq(97, [(*q(a), BL)], 27, mid=130)
    w, a = [SGN.get(t, t) for t in (w, a)]
    z = min(25, W / max(len(w), len(a)) / .54); k = lambda t: len(t) * z * .56 + 14
    if z < 12:
        A, B = [wrap(t, 21) for t in (w, a)]; o = tx(110, 18, 'Omar', 15) + tx(110, 84, 'Me', 15)
        for y, L, c in ((38, A, RE), (104, B, BL)): o += ''.join(tx(110, y + 19 * i, t, 14.5, c) for i, t in enumerate(L))
        return o
    f = lambda y, t, c: hl(130 - k(t) / 2, y - z * .95, k(t), z * 1.32) + tx(130, y, t, round(z, 1), c)
    return tx(28, 48, 'Omar', 17) + f(50, w, RE) + tx(28, 112, 'Me', 17) + f(114, a, BL)


# ------------------------------------------------------------------ what every kind has
class Q:
    q = 'm'; title = ''; fix = ''; pre = True; lead = ''
    def ok(s): return True
    def pic0(s): return ''
    def show(s): return s.t
    def sum(s): return [s.t, s.a, s.fin()]
    def fin(s): return s.t.replace(' =', f' = {s.a}.') if s.t.endswith(' =') else f'The answer is {s.a}.'
    # for "Is it right?": what somebody says when the answer is v; the true sentence
    def claim(s, v): return f'{s.t[:-2]} = {v}'
    def truth(s): return s.claim(s.a)
    def val(s): return s.a

def nb(L): return [re.sub(r'(?<=[=×÷+−:]) (?=\[\[)|(?<=[\d\]]) (?=[=×÷+−] )|(?<= [=×÷+−]) (?=\d)', '\u00a0', x) for x in L]      # a blank stays with its sum
def prob(s, done=0, pic=False):
    p = P(s.words(done) if hasattr(s, 'words') else s.t, nb(s.how()), s.a, s.tools(), s.say(), s.cv(), q=s.q, done=done, pic=svg(100, s.pic0()) if pic and s.pic0() else ''); p['sum'] = s.sum(); return fig(p, *s.figs())
def up(t): return t[:1].upper() + t[1:]
def right(s, who, ok, done=0):
    w, why = s.wrong(); assert str(w) != str(s.a), s.t; y = 'My answer is the same.' if ok else f'{who} {why}.'; tr = up(s.truth())
    p = P(re.sub(r' r (?=\d)', '\u00a0r\u00a0', s.lead + f'{who} says {s.claim(s.val() if ok else w)}. Is {who} right?'), nb(s.solve()) + ['Compare: [[' + ('match' if ok else 'do not match') + ']]', f'Say why: [[w|{y}]]'], f'Yes. {tr}.' if ok else f'No. {tr}. {y}',
          s.tools(), ('I solve it myself. / Then I compare.', f'{tr}. / {who} is [{"right" if ok else "not right"}].'), s.cv(), q=True, done=done)
    p['sum'] = s.sum()[:2] + [f'{"Yes" if ok else "No"}. {tr}.']; return fig(p, *s.figs())
def chA(s, name=None): c, bad, sy = s.cards(); return chart(name or s.title, s.show(), [(t, w, svg(140, v)) for t, w, v in c], bad, sy)
def chR(s, name='Is it right?'):
    w, why = s.wrong(); tr = keep(up(s.truth())); why = keep(why)
    return chart(name, s.lead + f'Omar says {s.claim(w)}.', [('Solve it yourself', 'Use the steps. Do not look at Omar’s answer first.', svg(130, s.figs()[1])), ('Compare', 'Put the 2 answers together. They do {r:not} match.', svg(130, versus(str(w), str(s.val())))),
                 ('Say why', f'Find the step that went wrong. {{r:Omar {why}.}}', svg(124, note(re.sub(r' r (?=\d)', '\u00a0r\u00a0', f'No. {tr}.'), f'Omar {why}.')))], 'Do not only write “no”. Show the right answer and say why.', f'“Omar is not right. Omar {why}.”')


# ------------------------------------------------------------------ word problems. A story = (words, question, unit); {a}, {b} the numbers
def unit(v, u): return f'QR {v}' if u == 'QR' else f'{v} {u}'
class St(Q):
    """a story; the class that uses it gives: nums (letter: (color, text)), e (its sum), r (its answer), how, tools, bar"""
    q = True
    def words(s, c):
        f = lambda x: re.sub(r'(QR )?\{([a-z])\}( (?:km|kg|cm|m|L|ml|g)\b)?', lambda m: (lambda v: '{' + s.nums[m[2]][0] + ':' + v + '}' if c else v)((m[1] or '') + s.nums[m[2]][1] + (m[3] or '')), x)
        return f(s.st[0]) + ' ' + ('{y:' + plain(f(s.st[1])) + '}' if c else f(s.st[1]))
    @property
    def t(s): return s.words(0)
    @t.setter
    def t(s, v): pass                                # the story is the question, not the bare sum
    def show(s): return s.words(1)


class Pick:
    def __init__(p, slug):
        p.r = random.Random(slug); p.R = p.r.randrange; p.seen = set(); p.who = [w for w in WHO if w != 'Omar']; p.r.shuffle(p.who); p.oks = [False, True] + p.r.sample([False, True, True, False], 4)
    def __call__(p, make, f=lambda s: True):
        for _ in range(200000):
            s = make()
            if s is None or not s.ok(): continue
            k = s.key()
            if k in p.seen or not f(s): continue
            p.seen.add(k); return s
        raise SystemExit(f'no numbers: {make.__code__.co_consts} line {make.__code__.co_firstlineno}')
    def three(p, mk, c=lambda s: True, f=lambda s: True, name=None, order=None):
        """a type: its chart, 2 to finish, 4 to do. c = what the chart's numbers must be; order = the 4 go from small to big"""
        ch = p(mk, lambda s: c(s) and f(s)); a, b = p(mk, f), p(mk, f); own = [p(mk, f) for _ in range(4)]
        if order: own.sort(key=order); a, b = sorted((a, b), key=order)
        return dict(name=name or ch.title, chart=chA(ch, name), finish=[prob(a, 1, True), prob(b, 0, True)], own=[prob(s) for s in own])
    def right(p, mk, c=lambda s: True, f=lambda s: True, name='Is it right?'):
        g = lambda s: s.wrong() and str(s.wrong()[0]) not in ('', '0', str(s.a)) and f(s); ch = p(mk, lambda s: g(s) and c(s)); L = [p(mk, g) for _ in range(6)]
        x = [right(s, p.who[i], p.oks[i], 1 if i == 0 else 0) for i, s in enumerate(L)]; return dict(name=name, chart=chR(ch, name), finish=x[:2], own=x[2:])
    def stories(p, name, L, mk, f=lambda s: True, c=lambda s: True):
        """L = 7 stories: the chart, 2 to finish, 4 to do"""
        x = [p(lambda t=t: mk(t), lambda s, i=i: f(s) and (i or c(s))) for i, t in enumerate(L)]; return dict(name=name, chart=chA(x[0], name), finish=[prob(x[1], 1), prob(x[2])], own=[prob(s) for s in x[3:7]])


INDEX = index()
def out(slug, types, ex):
    i = INDEX[slug]; return dict(grade=slug[1], cls='g' + slug[1], std=i['ccss'].replace(', ', ' · '), title=i['title'], types=types, exit=ex)
def lessons(): return {}
