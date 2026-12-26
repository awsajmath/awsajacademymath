"""Works out every answer of the Grade 3 mixed review days 10 to 29 again, from the words and the picture on the slide
only (mixed_review_check.py runs it). It never reads defs/_g3b_mixed.py."""
import math, re, sys
from fractions import Fraction as Fr
M = sys.modules.get('mixed_review_check') or sys.modules['__main__']
if not hasattr(M, 'xmarks'): import mixed_review_check as M
at, near, UNSHADED = M.at, M.near, M.UNSHADED
DAYS = {'g3': range(10, 30)}
text = lambda e: re.sub('<[^>]+>', '', e).replace('&nbsp;', ' ')
T = lambda svg: [(at(x, 'x'), at(x, 'y'), text(x)) for x in re.findall(r'<text.*?</text>', svg)]
NUM = {'week': 7}


def nums(q): return [int(x.replace(',', '')) for x in re.findall(r'(?<![\d/])\d[\d,]*(?![\d/])', q)]
def fill(e): return (re.search(r'fill="([^"]+)"', e) or [0, 'none'])[1].lower()


def pieces(svg):
    """the pictures of a row (each one in its own <g> with a shift): the shaded squares of each"""
    G = re.split(r'(?=<g transform="translate)', svg)[1:]
    out = [sum(near(at(e, 'width'), at(e, 'height'), .1) and fill(e) not in UNSHADED for e in re.findall(r'<rect[^>]*>', g)) for g in G]
    return [x for x in out if x]


def circle(svg):
    """a circle cut by lines from its center: (shaded parts, all parts); checks that the parts are equal"""
    L = [e for e in re.findall(r'<line[^>]*>', svg)]; a = sorted(math.atan2(at(e, 'y2') - at(e, 'y1'), at(e, 'x2') - at(e, 'x1')) for e in L)
    gaps = [(b - c) % (2 * math.pi) for b, c in zip(a[1:] + a[:1], a)]; assert max(gaps) - min(gaps) < .03
    return len(re.findall(r'<path[^>]*A', svg)), len(L)


def facts2(a, b, t): return [t, a, t // a, t, b, t // b]


def solve(q, svg, body):
    N, has = nums(q), lambda p: re.search(p, q, re.I)
    F = [tuple(map(int, x.split('/'))) for x in re.findall(r'\d+/\d+', body)]
    clocks = re.findall(r'clock showing (\d+):(\d\d)', svg)
    if has(r'^Add \d'): return N[0] + N[1]
    if has(r'^Subtract \d'): return N[0] - N[1]
    if has(r'^Round'): n, to = N; return (n + to // 2) // to * to
    if has(r'2 division facts'): a, b, t = N[:3]; assert a * b == t; return facts2(a, b, t)
    if has(r'missing number'): a, t = map(int, re.search(r'(\d+) ×\s*= (\d+)', body).groups()); assert t % a == 0; return t // a
    # fractions
    if has(r'fraction of the circle'): return Fr(*circle(svg))
    if has(r'to make 1 whole'): n, d = M.parts(svg)[0]; return Fr(d - n, d)
    if has(r'of the pizza is left'): assert circle(svg)[1] == N[0]; return f'{N[0] - N[1]}/{N[0]}'
    if has(r'cut into \d+ equal'): return Fr(N[1], N[0])
    if has(r'number lines. Write the equivalent'):
        up, eq = svg.rsplit('<g transform', 1); low = {int(v) for x, y, v in T(up) if v.isdigit()}; n, d, _, D = [int(v) if v.isdigit() else v for x, y, v in T(eq)]
        assert {d, D} <= low and D % d == 0; return [n, d, n * D // d, D]
    # area and perimeter
    if has(r'^Which shape has an area'): S = pieces(svg); return ['ABC'[S.index(N[0])]]
    if has(r'area of the shape'): return len(M.shaded(svg))
    if has(r'perimeter of the shape|has this shape'):
        L = [int(m[1]) for m in (re.match(r'(\d+) (?:cm|m)$', t) for x, y, t in T(svg)) if m]
        P = [tuple(map(float, p.split(','))) for p in re.search(r'<polygon points="([^"]+)"', svg).group(1).split()]
        S = [math.dist(P[i], P[i - 1]) for i in range(len(P))]; assert len(P) == 6
        big = sorted(L)[-1]; return sum(L) if len(L) == 6 else 2 * (big_side(L, P))
    # time, data
    if has(r'digital time'): h, m = map(int, clocks[0]); return [h, m]
    if has(r'Where does the bar'):
        b = {k.lower(): v for k, v in M.bars(svg).items()}; w = [x for x in re.findall(r'\w+', q.lower()) if x in b]; return b[w[1]] + N[0] * (1 if has('more') else -1)
    # stories and groups
    if has(r'^Complete the sentences for'):
        c = [e for e in re.findall(r'<circle[^>]*>', svg)]; r = sorted({at(e, 'r') for e in c}); g = sum(at(e, 'r') == r[-1] for e in c); n = sum(at(e, 'r') == r[0] for e in c); return [g, n // g, g, n // g, n]
    if has(r'^\d+ \+ \d+ \+'): return [len(N), N[0], sum(N)]
    if has(r'equal groups of'): t, e = N; c = len(re.findall(r'<circle', svg)); assert c == t and t % e == 0; return [t, e, t // e]
    if has(r'share \d+|equally'): a, b = max(N), min(N); assert a % b == 0; return [a, b, a // b]
    if has(r'outfits|different ways'): return [N[0], N[1], N[0] * N[1]]
    if has(r'wheels'): e, g = N; return [g, e, g * e]
    if has(r'reads? \d+ of these'): p, b = N; return [b, p, b * p]
    if has(r'Each box has'): g, e = N[:2]; return [g, e, g * e]
    if has(r'holds \d+|-riyal notes'): t, e = N[:2]; assert t % e == 0; return [t, e, t // e]
    if has(r'How many more'): return N[0] - N[1]
    if has(r'left\?|How many students are boys'): return N[0] - N[1]
    if has(r'in all\?'): return N[0] + N[1]
    raise ValueError('no way to solve: ' + q)
