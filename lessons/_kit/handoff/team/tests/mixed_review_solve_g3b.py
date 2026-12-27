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


def labels(svg): return [int(m[1]) for m in (re.match(r'(\d+) (?:cm|m)$', t) for *_, t in T(svg)) if m]


def to_scale(svg, L, n=0):
    """the sides of the drawn polygon have the lengths of the labels (in some order)"""
    P = [tuple(map(float, p.split(','))) for p in re.search(r'<polygon points="([^"]+)"', svg).group(1).split()]; S = sorted(math.dist(P[i], P[i - 1]) for i in range(len(P))); u = S[-1] / max(L)
    assert all(abs(a / u - b) < .12 for a, b in zip(S, sorted(L))), (S, L)


def facts2(a, b, t): return [t, a, t // a, t, b, t // b]


def solve(q, svg, body):
    N, has = nums(q), lambda p: re.search(p, q, re.I)
    F = [tuple(map(int, x.split('/'))) for x in re.findall(r'\d+/\d+', body)]
    clocks = re.findall(r'clock showing (\d+):(\d\d)', svg)
    # days 25 to 29
    if has(r'packs of \d+ stickers'): g, e, k = N; return [g, e, g * e, g * e, k, g * e - k]
    if has(r'\d+ more students stand'): g, e, k = N; return [g, e, g * e, g * e, k, g * e + k]
    if has(r'^There are \d+ plates'): assert len(re.findall(r'<g transform', svg)) == N[0]; return [N[0], N[1], N[0] * N[1]]
    if has(r'fraction wall'):
        R = [(round(at(g, 'y')) + round(float(re.search(r'translate\([-\d.]+,([-\d.]+)', G)[1])), fill(g)) for G in re.split(r'(?=<g transform="translate)', svg)[1:] for g in re.findall(r'<rect data-cell[^>]*>', G)]
        ys = sorted({y for y, _ in R}); W = [Fr(sum(y == z and c not in UNSHADED for y, c in R), sum(y == z for y, c in R)) for z in ys]; D = [sum(y == z for y, c in R) for z in ys]
        assert len(W) == 3 and len(set(W)) == 1, (W, D); return [z for d in D for z in (int(W[0] * d), d)]
    if has(r'What time does it end'): h, m, d = map(int, re.search(r'(\d+):(\d\d).*?(\d+) minutes', q).groups()); assert tuple(map(int, clocks[0])) == (h, m); m += d; return f'{h + m // 60}:{m % 60:02d}'
    if has(r'from \d+:\d\d to \d+:\d\d'): a, b, c, d = map(int, re.search(r'(\d+):(\d\d) to (\d+):(\d\d)', q).groups()); return (c - a) * 60 + d - b
    if has(r'^Find the 2 answers'): return [z for a, o, b in re.findall(r'(\d+) ([×÷]) (\d+)', body) for z in [int(a), int(b), int(a) * int(b) if o == '×' else int(a) // int(b)]]
    if has(r'How long is the'):
        D = sorted({at(e, 'x1') for e in re.findall(r'<line[^>]*dasharray[^>]*>', svg)}); I = sorted((int(v), x) for x, y, v in T(svg) if v.isdigit()); u = (I[-1][1] - I[0][1]) / (I[-1][0] - I[0][0]); q4 = (D[1] - D[0]) / u * 4
        assert near(D[0], I[0][1]) and I[0][0] == 0 and near(q4, round(q4), .05); f = Fr(round(q4), 4); w = f'{int(f)} {f - int(f)} inches'; assert w in body; return w
    if has(r'^Complete the factor pairs'): return [z for a in map(int, re.findall(r'(\d+) ×', body)) for z in (a, N[0] // a, N[0]) if N[0] % a == 0]
    if has(r'^Circle all the factors'): return [n for n in map(int, re.findall(r'\d+', body.split(q)[1])) if N[0] % n == 0]
    if has(r'^Find the area. Add|^Break \d+ into \d+ and \d+. Find \d+ ×'):
        R = [e for e in re.findall(r'<rect[^>]*>', svg)]; R = [e for e in R if at(e, 'width') == at(R[0], 'width') == at(e, 'height')]; r = len({at(e, 'y') for e in R}); C = [fill(e) for e in R if at(e, 'y') == at(R[0], 'y')]; a = C.count(C[0]); b = len(C) - a; assert len(R) == r * (a + b)
        assert f'{r} × {a} =' in body and f'{r} × {b} =' in body and (len(N) < 4 or [a + b, a, b, r] == N[:4]); return [r, a, r * a, r, b, r * b, r * a, r * b, r * (a + b)]
    if has(r'12-hour clock'): h, m = map(int, T(svg)[0][2].split(':')); assert 12 < h < 24 and ('22:35' not in q or (h, m) == (22, 35)); return f'{h - 12}:{m:02d}'
    if has(r'sits on each chair'): return [N[0], 1, N[0]]
    if has(r'^An ant has'): e, g = N; return [g, e, g * e]
    if has(r'players are there'): g, e = N; return [g, e, g * e]
    if has(r'^Which fraction is the arrow|^Which letter shows'):
        L = [e for e in re.findall(r'<line[^>]*>', svg)]; X = sorted(at(e, 'x1') for e in L if at(e, 'x1') == at(e, 'x2') and near(at(e, 'y1'), 71, 6)); d = len(X) - 1
        assert max(b - a for a, b in zip(X, X[1:])) - min(b - a for a, b in zip(X, X[1:])) < .3
        if has('letter'): n, D = F[0]; assert D == d; return next(v for x, y, v in T(svg) if v in 'ABC' and near(x, X[n]))
        a = [float(p.split(',')[0].split()[0]) for p in re.findall(r'<(?:path d="M|polygon points=")([^"]+)"', svg)][-1]; k = min(range(d + 1), key=lambda i: abs(X[i] - a)); assert near(a, X[k], 14); return f'{k}/{d}'
    if has(r'weeks and \d+ days'): return N[0] * 7 + N[1]
    if has(r'years old today. How many months'): return N[0] * 12
    if has(r'^Find \d+ × \d+. Use'): a, b, _, p, q_ = N; assert p * q_ == b; return [a, p, a * p, a * p, q_, a * b]
    if has(r'^Use \d+ × 20 to find'): a, _, _, b = N; return [a, 20, a * 20, a * 20, a, a * b]
    if has(r'perimeter of the regular|^A regular'):
        P = [tuple(map(float, p.split(','))) for p in re.search(r'<polygon points="([^"]+)"', svg).group(1).split()]; S = [math.dist(P[i], P[i - 1]) for i in range(len(P))]; assert max(S) - min(S) < .5 and len(P) == {'pentagon': 5, 'hexagon': 6}[re.search('pentagon|hexagon', q)[0]]
        if has('^A regular'): return [N[0], len(P), N[0] // len(P)]
        s, = labels(svg); return [len(P), s, len(P) * s]
    if has(r'mass of the rice'):
        cx, cy = [(at(e, 'cx'), at(e, 'cy')) for e in re.findall(r'<circle[^>]*>', svg)][0]; ang = lambda x, y: math.degrees(math.atan2(x - cx, cy - y)) % 360
        V = [(ang(x, y - 8), int(v.replace(',', '').split()[0])) for x, y, v in T(svg) if re.match(r'[\d,]+', v)]; nd = max((e for e in re.findall(r'<line[^>]*>', svg)), key=lambda e: math.hypot(at(e, 'x2') - at(e, 'x1'), at(e, 'y2') - at(e, 'y1')))
        e = max(((at(nd, 'x1'), at(nd, 'y1')), (at(nd, 'x2'), at(nd, 'y2'))), key=lambda p: math.dist(p, (cx, cy))); A = ang(*e); return min(V, key=lambda v: abs(v[0] - A))[1]
    if has(r'^Add \d'): return N[0] + N[1]
    if has(r'^Subtract \d'): return N[0] - N[1]
    if has(r'^Round \d'): n, to = N; return (n + to // 2) // to * to
    if has(r'2 division facts'): a, b, t = N[:3]; assert a * b == t; return facts2(a, b, t)
    if has(r'the missing number\.'): a, t = map(int, re.search(r'(\d+) ×\s*= (\d+)', body).groups()); assert t % a == 0; return t // a
    # fractions
    if has(r'fraction of the circle'): return Fr(*circle(svg))
    if has(r'to make 1 whole'): n, d = M.parts(svg)[0]; return Fr(d - n, d)
    if has(r'of the pizza is left'): assert circle(svg)[1] == N[0]; return f'{N[0] - N[1]}/{N[0]}'
    if has(r'cut into 2 equal halves'): return [N[0] * 2, N[0] * 2, 2]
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
        if len(L) == 6: return sum(L)
        xs, ys = [p[0] for p in P], [p[1] for p in P]; w, h = max(xs) - min(xs), max(ys) - min(ys); W = max(L, key=lambda v: v); u = max(w, h) / W   # the longest side is a full side
        return 2 * round(w / u + h / u)
    if has(r'perimeter of the (triangle|pentagon|house)'): L = labels(svg); assert len(L) == {'triangle': 3, 'pentagon': 5, 'house': 5}[re.search(r'triangle|pentagon|house', q, re.I)[0].lower()]; to_scale(svg, L); return sum(L)
    if has(r'Each square is 1 cm. Find the perimeter'): return M.edge(M.shaded(svg))
    if has(r'Circle the shape with the greater area'): S = pieces(svg); return ' '.join(map(str, S + ['AB'[S.index(max(S))]]))
    if has(r'Order the shapes by area'): S = pieces(svg); return [x for _, x in sorted(zip(S, 'ABC'))]
    if has(r'^The rectangle has \d+ squares'): return [N[0], N[1], N[0] // N[1]]
    if has(r'fraction of the area is shaded'):
        R = [e for e in re.findall(r'<rect[^>]*>', svg) if fill(e) != 'none']; assert len({round(at(e, 'width')) for e in R}) == 1; return Fr(sum(fill(e) not in UNSHADED | {'white'} for e in R), len(R))
    # fractions of days 15 to 19
    if has(r'Each bar is 1 whole'): B = M.parts(svg); assert len({d for n, d in B}) == 1; return f'{sum(n for n, d in B)}/{B[0][1]}'
    if has(r'has \d+ equal pieces'): return f'{N[1]}/{N[0]}'
    # money, tables, scales
    if has(r'^Round QR'): r, d = map(int, re.findall(r'\d+', q)[:2]); return r + (d >= 50)
    if has(r'About how much'): r1, d1, r2, d2 = map(int, re.findall(r'\d+', q)[:4]); return r1 + (d1 >= 50) + r2 + (d2 >= 50)
    if has(r'^Find the rule'):
        L = [(x, y, int(v)) for x, y, v in T(svg) if v.isdigit()]; y0 = min(y for x, y, v in L); I = [v for x, y, v in sorted(L) if y < y0 + 5]; O = [v for x, y, v in sorted(L) if y > y0 + 5]; fit = {}
        for n in range(1, 13):
            for w, g in (('add', lambda x: x + n), ('subtract', lambda x: x - n), ('multiply by', lambda x: x * n), ('divide by', lambda x: x / n)):
                if [g(x) for x in I[:len(O)]] == O: fit[f'{w} {n}'] = g(I[-1])
        assert len(fit) == 1 and len(I) == len(O) + 1, fit; (w, a), = fit.items(); assert w in q + body; return [int(w.split()[-1]), int(a)]
    if has(r'the arrow points to'):
        L = [e for e in re.findall(r'<line[^>]*>', svg)]; base = max(L, key=lambda e: at(e, 'x2') - at(e, 'x1')); y = at(base, 'y1'); X = sorted(at(e, 'x1') for e in L if at(e, 'x1') == at(e, 'x2') and at(e, 'y1') < y < at(e, 'y2')); a, = [at(e, 'x1') for e in L if at(e, 'x1') == at(e, 'x2') and at(e, 'y2') < y]
        hi = max(int(v.replace(',', '')) for _, _, v in T(svg)); assert near(a, X[[round(x) for x in X].index(round(a))]); return hi * [round(x) for x in X].index(round(a)) // (len(X) - 1)
    if has(r'How many dots do we draw'):
        k = int(re.search(r'= (\d+)', ' '.join(v for *_, v in T(svg)))[1]); assert N[0] % k == 0; return N[0] // k
    if has(r'minutes are in \d+ hours'): return N[0] * 60
    if has(r'hours and \d+ minutes long'): return N[0] * 60 + N[1]
    if has(r'^Divide \d'): return N[0] // N[1]
    if has(r'^Halve'): t = N[0]; return [t, 2, t // 2, t // 2, 2, t // 4, t, 4, t // 4]
    if has(r'^Use doubles'): return [z for a, b in re.findall(r'(\d+) × (\d+)', body) for z in (int(a), int(b), int(a) * int(b))]
    if has(r'dots are in'): s, a, b, c, d = N; assert a * b == s and b == d and len(re.findall(r'<circle', svg)) == s; return c * d
    if has(r'How much heavier'): a, b, c, d = N; g = a * 1000 + b - c * 1000 - d; return [g // 1000, g % 1000]
    if has(r'total mass'): return N[0] + N[1]
    # days 20 to 24
    if has(r'^Circle all the multiples'): k = N[0]; return [n for n in map(int, re.findall(r'\d+', body.replace(q, ''))) if n % k == 0]
    if has(r'^Count in \d+s'):
        V = sorted((x, int(v)) for x, y, v in T(svg)); R = sorted(at(e, 'x') for e in re.findall(r'<rect[^>]*>', svg)); st = R[1] - R[0]; at_ = {min(range(len(R)), key=lambda i: abs(R[i] + st / 2 - x)): v for x, v in V}
        out = [at_[i - 1] + N[0] if i - 1 in at_ else None for i in range(len(R)) if i not in at_]; assert all(at_[i + 1] - at_[i] == N[0] for i in at_ if i + 1 in at_); return out
    if has(r'perimeter is \d+ m'): L = labels(svg); a = N[0] - sum(L); to_scale(svg, L + [a]); return a
    if has(r'24-hour clock'): h, m = map(int, re.search(r'(\d+):(\d\d) p\.m', q).groups()); assert tuple(map(int, clocks[0])) == (h, m); return ' '.join([f'{h + 12}:{m:02d}'])
    if has(r'missing numbers in the \d column'):
        G = [(x, y, int(v)) for x, y, v in T(svg) if v.isdigit()]; xs, ys = sorted({x for x, y, v in G}), sorted({y for x, y, v in G}); D = {(x, y): v for x, y, v in G}; col = [x for x in xs if D.get((x, ys[0])) == N[0]][0]
        return [z for y in ys if (col, y) not in D for z in [D[xs[0], y] * N[0]]]
    if has(r'odd or even'): return 'odd' if N[0] * N[1] % 2 else 'even'
    if has(r'^Which fraction is greater|^Use the bars|^Shade the bottom bar'): return M.solve(q, svg, body)
    if has(r'^48 students|^There are \d+ tiles'): t, e = N[:2]; assert t % e == 0; return [t, e, t // e]
    if has(r'more squares make an area'): return N[0] - len(M.shaded(svg))
    if has(r'^\d+ × \d+ = \d+. Use this fact'): return [z for a, o, b in re.findall(r'(\d+) ([×÷]) (\d+)', body.replace(q, '')) for z in (int(a), int(b), int(a) * int(b) if o == '×' else int(a) // int(b))]
    if has(r'rows of \d+ muffins'): c, a, b = N; return [a, b, a * b, a * b, c, a * b * c]
    if has(r'^Multiply \d+ × \d+ × \d+'): a, b, c = N; return [a, c, a * c, a * c, b, a * b * c]
    if has(r'It has \d+ equal rows'): return [N[0], N[1], N[0] // N[1]]
    if has(r'liters do \d+ bottles|chairs. How many chairs|markers are in'): e, g = N; g, e = (e, g) if has('rows of chairs') else (g, e); return [g, e, g * e]
    if has(r'^How many books do|more votes does'):
        L = T(svg); k = int(re.search(r'= (\d+)', ' '.join(v for *_, v in L))[1]); full = [(at(e, 'cy')) for e in re.findall(r'<circle[^>]*>', svg)]; half = [float(m) for m in re.findall(r'<path d="M[\d.]+,[\d.]+[^>]*?A[^>]*?"', svg) and [re.search(r'M[\d.]+[ ,]([\d.]+)', p).group(1) for p in re.findall(r'<path[^>]*A[^>]*>', svg)]]
        val = lambda n: next(sum(abs(c - y) < 22 for c in full) * k + sum(abs(c - y) < 30 for c in half) * k // 2 for x, y, v in L if v == n); names = [v for *_, v in L if v in q]
        return val(names[0]) if has('^How many books') else val('Red') - val('Blue')
    if has(r'^Break \d+ rows'): a, b, c, d = N[:4]; assert c + d == a; return [c, b, c * b, d, b, d * b, c * b, d * b, a * b]
    if has(r'Turn the array'): return N[1] * N[0]
    if has(r'^Order from smallest'): return [z for f in sorted({Fr(1, int(d)) for d in re.findall(r'>(\d+)<', svg) if d != '1'}) for z in (1, f.denominator)]
    if has(r'^Break \d+ into|pancakes'):
        t = N[0]; g = int(re.search(r'÷ (\d)', q + body)[1]); a, b = [int(v) for *_, v in T(svg) if int(v) != t]; assert a + b == t and a % g == b % g == 0; return [a, g, a // g, b, g, b // g, a // g, b // g, t // g]
    if has(r'^Find the missing side'):
        P = [tuple(map(float, p.split(','))) for p in re.search(r'<polygon points="([^"]+)"', svg).group(1).split()]; S = [math.dist(P[i], P[(i + 1) % 6]) for i in range(6)]; L = [(x, y, int(v.split()[0])) for x, y, v in T(svg) if v != '?']; mid = [((P[i][0] + P[(i + 1) % 6][0]) / 2, (P[i][1] + P[(i + 1) % 6][1]) / 2) for i in range(6)]
        qx, qy = next((x, y) for x, y, v in T(svg) if v == '?'); i = min(range(6), key=lambda j: math.dist(mid[j], (qx, qy))); u = max(S) / max(v for *_, v in L) if i != max(range(6), key=lambda j: S[j]) else S[5] / L[-1][2]; a = S[i] / u; assert abs(a - round(a)) < .05; return round(a)
    if has(r'^Circle the isosceles'):
        G = [sorted(int(v) for v in re.findall(r'>(\d+) cm<', g)) for g in re.split(r'(?=<g transform="translate)', svg)[1:]]; G = [g for g in G if len(g) == 3]; return ['ABC'[i] for i, g in enumerate(G) if len(set(g)) == 2]
    if has(r'^Circle all the right triangles'):
        out = []
        for l, p in zip('ABCD', re.findall(r'<polygon points="([^"]+)"', svg)):
            P = [tuple(map(float, x.split(','))) for x in p.split()]
            c = [abs(sum((P[j][z] - P[i][z]) * (P[k][z] - P[i][z]) for z in (0, 1))) / math.dist(P[i], P[j]) / math.dist(P[i], P[k]) for i, j, k in ((0, 1, 2), (1, 0, 2), (2, 0, 1))]; assert min(c) < .02 or min(c) > .2
            if min(c) < .02: out.append(l)
        return out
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
    if has(r'^There are \d+ wheels'): assert N[0] % N[1] == 0; return [N[0], N[1], N[0] // N[1]]
    if has(r'crayons are in|octopus'): e, g = N; return [g, e, g * e]
    if has(r'each hold up|^Reem buys'): g, e = N; return [g, e, g * e]
    if has(r'wheels'): e, g = N; return [g, e, g * e]
    if has(r'reads? \d+ of these'): p, b = N; return [b, p, b * p]
    if has(r'Each box has'): g, e = N[:2]; return [g, e, g * e]
    if has(r'holds \d+|-riyal notes'): t, e = N[:2]; assert t % e == 0; return [t, e, t // e]
    if has(r'How many more'): return N[0] - N[1]
    if has(r'left\?|How many students are boys'): return N[0] - N[1]
    if has(r'in all\?'): return N[0] + N[1]
    raise ValueError('no way to solve: ' + q)
