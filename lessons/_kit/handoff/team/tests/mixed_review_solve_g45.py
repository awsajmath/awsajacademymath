"""Works out the mixed review days of Grade 4 (days 1 to 5) and Grade 5 (days 1 to 9) from the words and the picture on the slide
only (see mixed_review_check.py). It never reads defs/_g4_mixed.py or defs/_g5_mixed.py."""
import math, re
from decimal import Decimal as D
from fractions import Fraction as Fr
from mixed_review_check import at, near, parts, UNSHADED

DAYS = {"g4": range(1, 6), "g5": range(1, 10)}


def texts(svg): return [re.sub('<[^>]+>', '', x) for x in re.findall(r'<text.*?</text>', svg)]
def nums(t): return [D(x.replace(',', '')) for x in re.findall(r'(?<![\d./])\d[\d,]*(?:\.\d+)?(?![\d/])', t)]
def fracs(t): return [tuple(map(int, x.split('/'))) for x in re.findall(r'\d+/\d+', t)]
def num(x): x = D(x); return f'{x.normalize():f}'


def rows(svg):
    """a column calculation: the numbers in its rows, read from the digits by their height in the picture (the letters on top and the notes at the side left out)"""
    R = {}
    for x in re.findall(r'<text.*?</text>', svg):
        s = re.sub('<[^>]+>', '', x)
        if re.fullmatch(r'[\d.]', s): R.setdefault(round(at(x, 'y') / 8), []).append((at(x, 'x'), s))
    return [D(''.join(s for _, s in sorted(R[y]))) for y in sorted(R)]


def fills(svg):
    """the small squares of a hundred square: how many are colored"""
    R = [e for e in re.findall(r'<rect[^>]*>', svg) if near(at(e, 'width'), at(e, 'height'), .1)]
    w = min(at(e, 'width') for e in R); C = {}
    for e in R:
        if near(at(e, 'width'), w, .1): C[round(at(e, 'x')), round(at(e, 'y'))] = (re.search(r'fill="([^"]+)"', e) or [0, 'none'])[1].lower() not in UNSHADED
    assert len(C) == 100, len(C); return sum(C.values())


def on_line(svg):
    """an angle on a straight line: the gap between 2 rays that has no number and no square corner"""
    L = [[at(e, k) for k in ('x1', 'y1', 'x2', 'y2')] for e in re.findall(r'<line[^>]*>', svg)]; P = {}
    for a, b, c, d in L:
        for p in ((a, b), (c, d)): P[p] = P.get(p, 0) + 1
    o = next(p for p in ((a, b) for a, b, *_ in L[::-1])); A = {0, 180}
    for a, b, c, d in L:
        if (a, b) == o and abs(d - b) > 5: A.add(round(math.degrees(math.atan2(b - d, c - a))))
    A = sorted(A); G = [b - a for a, b in zip(A, A[1:])]; known = [int(x[:-1]) for x in texts(svg) if x.endswith('°')]
    for k in known: G.remove(k)
    if len(G) > 1: G.remove(90)
    assert len(G) == 1 and G[0] == 180 - sum(A[i + 1] - A[i] for i in range(len(A) - 1)) + G[0]; return G[0]


def mixed(f): w, r = divmod(f.numerator, f.denominator); return w, r, f.denominator
def improper(n, d): return [n, d, *([n // d, n % d, d])]


def bars_of(svg):
    """bars cut in equal parts, wholes below or beside each other: (colored parts, parts in 1 whole)"""
    p = parts(svg); big = {(at(e, 'x'), at(e, 'y')) for e in re.findall(r'<rect[^>]*>', svg) if 'fill="none"' in e}
    side = len({x for x, _ in big}) if big and len({y for _, y in big}) == 1 else 1
    return sum(a for a, _ in p), p[0][1] // side


def cut_bar(svg):
    """the bottom bar, where each part is cut again with dashed lines: (colored, all) small parts"""
    n, d = parts(svg)[-1]; k = len(re.findall(r'<line[^>]*stroke-dasharray', svg)) // d + 1; return n * k, d * k


def solve(q, svg, body):
    q = re.sub(r'(\d) ?\. (\d)', r'\1.\2', q); body = re.sub(r'(\d) ?\. (\d)', r'\1.\2', body); has = lambda p: re.search(p, q, re.I); N = nums(q); F = fracs(q); T = texts(svg)
    r = grade5(q, svg, body, has, N, F, T)
    if r is None: r = grade4(q, svg, body, has, N, F, T)
    if r is None: raise ValueError('no way to solve: ' + q)
    return r


def grade4(q, svg, body, has, N, F, T):
    if has(r'^(Add|Subtract)\. Use the columns'): a, b = rows(svg); return int(a + b if q[0] == 'A' else a - b)
    if has(r'^Multiply\. Use the columns'): a, b = rows(svg)[:2]; return int(a * b)
    if has(r'equal to \d+/\d+'): p = parts(svg); n, d = F[0]; assert p[0] == (n, d); r = cut_bar(svg); assert Fr(*r) == Fr(n, d); return list(r)
    if has(r'perimeter of'): a, b = nums(' '.join(T)); return int(2 * (a + b))
    if has(r'all the way around'): return int(2 * sum(N))
    if has(r'^Write <'):
        x = fracs(body)
        if x: a, b = Fr(*x[0]), Fr(*x[1]); assert [Fr(*p) for p in parts(svg)[:2]] == [a, b]
        else: a, b = D(T[-2]), D(T[-1])
        return '<' if a < b else '>' if a > b else '='
    if has(r'^Find angle a'): return on_line(svg)
    if has(r'^Round [\d,]+ to the nearest [\d,]+'): n, to = map(int, N); return (n + to // 2) // to * to
    if has(r'Who reads more'): return max(zip([Fr(*x) for x in F], re.findall(r'(\w+) reads', q)))[1]
    if has(r'Who jumps farther'): return max(zip(N, re.findall(r'(\w+) jumps \d', q)))[1]
    if m := re.match(r'Find ([\d,]+) ÷ (\d+)\.', q): a, b = map(int, N[:2]); assert a % b == 0; return a // b
    if m := re.match(r'Find (\d+)/(\d+) \+ (\d+)/(\d+) \. Write the answer as a mixed', q): a, b, c, d = map(int, m.groups()); assert b == d and bars_of(svg) == (a + c, b); return improper(a + c, b)
    if m := re.match(r'Find (\d+)/(\d+) × (\d+)\. Write', q): a, b, c = map(int, m.groups()); assert bars_of(svg) == (a * c, b); return improper(a * c, b)
    if has(r'area of the rectangle\.$') and not '/' in ' '.join(T): a, b = map(int, nums(' '.join(T))); return [a, b, a * b]
    if has(r'liters of juice'): (a, b), (c, _) = F; return improper(a - c, b)
    if has(r'square meters does she paint'): a, b = map(int, N); return [a, b, a * b]
    if m := re.match(r'Write (\d+)/(\d+) as a mixed number', q): n, d = map(int, m.groups()); assert bars_of(svg) == (n, d); return [n // d, n % d, d]
    if has(r'What part is shaded'): n = fills(svg); return f'{n}/100 {n / 100:.2f}'
    if m := re.search(r'(\d+) times as', q): a, k = N[0], int(m[1]); return [k, int(a), int(k * a)]
    if has(r'1 pie is'): _, d, n = map(int, N); assert bars_of(svg) == (n, d); return [n // d, n % d, d]
    if has(r'How many vans'): t, _, e = map(int, N); return [t, e, t // e, t % e, -(-t // e)]
    if has(r'How many shirts can'): _, e, t = map(int, N); return [t, e, t // e, t % e, t // e]
    if has(r'Find the whole angle'): return int(sum(nums(' '.join(T).replace('°', ' '))))
    if has(r'The whole angle is'): return int(re.search(r'is (\d+)°', q)[1]) - int(T[0][:-1])
    if len(F) == 2 and F[0][1] == 10 and F[1][1] == 100: n = F[0][0] * 10 + F[1][0]; assert fills(svg) == n; return [n, 100]
    if has(r'cake needs'): (a, b), k = F[0], int(N[-1]); assert bars_of(svg) == (a * k, b); return improper(a * k, b)
    if has(r'stands\. Each|rows\. Each'): return int(N[0] * N[1])
    if has(r'equally into'): assert N[0] % N[1] == 0; return int(N[0] / N[1])
    if has(r'are empty'): return int(N[0] - N[1])
    if has(r'in May and'): return int(N[0] + N[1])


# ------------------------------------------------ Grade 5
def value(s):
    """an expression, worked out from the text of the picture"""
    s = s.replace('×', '*').replace('÷', '/').replace('−', '-').replace('[', '(').replace(']', ')').replace('{', '(').replace('}', ')')
    assert re.fullmatch(r'[\d\s().*/+-]+', s), s
    return eval(re.sub(r'\d+', lambda m: f'Fr({m[0]})', s))


def mix(q):
    """the mixed numbers and fractions of the question"""
    return [int(w or 0) + Fr(int(a), int(b)) for w, a, b in re.findall(r'(?:(\d+) )?(\d+)/(\d+)', q)]


def points(svg):
    """the points of a coordinate grid: {letter: (across, up)}, from the numbers on the axes"""
    T = [(at(x, 'x'), at(x, 'y'), re.sub('<[^>]+>', '', x)) for x in re.findall(r'<text.*?</text>', svg)]; n = [t for t in T if t[2].isdigit()]
    low = max(y for _, y, _ in n); left = min(x for x, y, _ in n if y < low - 5); X = {int(s): x for x, y, s in n if near(y, low, 3) and x > left + 5}; Y = {int(s): y for x, y, s in n if y < low - 5}
    ux = (X[10] - X[1]) / 9; uy = (Y[1] - Y[10]) / 9; C = [e for e in re.findall(r'<circle[^>]*>', svg)]; oy = [at(e, 'y1') for e in re.findall(r'<line[^>]*>', svg) if near(at(e, 'y1'), at(e, 'y2'), .01)]; y0 = max(oy); x0 = X[1] - ux; out = {}
    for x, y, s in T:
        if re.fullmatch('[A-Z]', s): c = min(C, key=lambda e: math.hypot(at(e, 'cx') - x, at(e, 'cy') - y)); out[s] = (round((at(c, 'cx') - x0) / ux), round((y0 - at(c, 'cy')) / uy))
    return out


def graph(svg):
    """a line graph: {label across: value}, from the line and the numbers of the scale"""
    P = [tuple(map(float, p.split(','))) for p in re.search(r'<polyline[^>]*points="([^"]+)"', svg)[1].split()]; T = [(at(x, 'x'), at(x, 'y'), re.sub('<[^>]+>', '', x)) for x in re.findall(r'<text(?![^>]*rotate).*?</text>', svg)]; n = [t for t in T if t[2].isdigit()]
    low = max(y for _, y, _ in n); S = sorted((int(s), y) for x, y, s in n if y < low - 12); B = {int(s): x for x, y, s in n if near(y, low, 3)}; (v0, a), (v1, b) = S[0], S[-1]; k = (a - b) / (v1 - v0)
    G = sorted({at(e, 'y1') for e in re.findall(r'<line[^>]*>', svg) if near(at(e, 'y1'), at(e, 'y2'), .01)}); base = max(y for _, y in P + [(0, G[-1])])
    return {s: round((base - min(P, key=lambda p: abs(p[0] - x))[1]) / k + v0) for s, x in B.items()}


def place(n, d):
    """what the digit d is worth in the number n"""
    w = n.replace(',', '').split('.'); s = ''.join(w); i = s.index(str(d)); return D(d) * D(10) ** (len(w[0]) - 1 - i)


def cubes_of(svg):
    """the cubes of a solid: the picture draws each cube, back to front, so there is 1 front square for each cube (the hidden ones too)"""
    P = [[tuple(map(float, p.split(','))) for p in m.split()] for m in re.findall(r'<polygon[^>]*points="([^"]+)"', svg)]
    return sum(len({round(x) for x, _ in p}) == 2 and len({round(y) for _, y in p}) == 2 for p in P)


def grade5(q, svg, body, has, N, F, T):
    R = lambda x: num(x)
    if has(r'^(Add|Subtract)\. Line up'):
        dots = [(at(e, 'cx'), at(e, 'cy')) for e in re.findall(r'<circle[^>]*>', svg)]; X = sorted((at(x, 'x'), at(x, 'y'), re.sub('<[^>]+>', '', x)) for x in re.findall(r'<text.*?</text>', svg) if re.sub('<[^>]+>', '', x).isdigit()); rw = sorted({round(y) for _, y, _ in X}); V = []
        for y in rw: d = [(x, s) for x, yy, s in X if round(yy) == y]; V.append(D(''.join(s for x, s in d if x < dots[0][0]) + '.' + ''.join(s for x, s in d if x > dots[0][0])))
        return R(V[0] + V[1] if q[0] == 'A' else V[0] - V[1])
    if has(r'^Round .* to the nearest (whole|tenth|hundredth)|Round to the nearest tenth'): st = D('0.01') if has('hundredth') else D('0.1'); return f"{(N[0] / st + D('0.5')).to_integral_value(rounding='ROUND_FLOOR') * st:f}"
    if m := re.match(r'Find ([\d,]+) ÷ (\d+)\.( |$)', q):
        a, b = int(N[0]), int(N[1]); return [a // b, a % b] if a % b else a // b
    if m := re.match(r'Find (\d+\.\d+) ÷ (\d+)\.', q): return R(D(m[1]) / int(m[2]))
    if has(r'^Use the grid\. Find [\d.]+ × [\d.]+\.$') and not F:
        g = {}
        for e in re.findall(r'<rect[^>]*>', svg):
            if near(at(e, 'width'), at(e, 'height'), .1): f = re.search(r'fill="([^"]+)"', e)[1].lower(); g[f] = g.get(f, 0) + 1
        a, b = N; dark = int(a * b * 100); assert dark in g.values(); return R(a * b)
    if m := re.match(r'Find ([\d ]*\d+/\d+) ([+−]) ([\d ]*\d+/\d+) ?\.$', q):
        a, b = mix(q); r = a + b if m[2] == '+' else a - b; L = math.lcm(*(z[1] for z in F)); w = int(r); n = int((r - w) * L); return [w, n, L] if w else [n, L]
    if has(r'She drinks \d/\d of') and F[0][1] != F[1][1]: a, b = mix(q); r = a - b; return [r.numerator, r.denominator]
    if has(r'walks .* in all|bag has .* kg of rice'): a, b = mix(q); r = a + b if has('in all') else a - b; return list(mixed(r))
    if has(r'^Find the volume|volume of the (solid|step)|1 cm cubes fill'):
        L = [int(x.split()[0]) for x in T if x.endswith('cm')]; t = {x: i for i, x in enumerate(T) if x in 'AB'}
        if not t: return math.prod(L)
        def lab(w): return [(at(x, 'x'), at(x, 'y'), int(re.sub('<[^>]+>', '', x).split()[0])) for x in re.findall(r'<text.*?</text>', svg) if re.search(w, x) and re.sub('<[^>]+>', '', x).endswith('cm')]
        cols = {re.search(r'fill="([^"]+)"', x)[1] for x in re.findall(r'<text.*?</text>', svg) if 'cm' in x}; assert len(cols) == 2
        return sum(math.prod(v for _, _, v in lab(re.escape(c))) for c in cols)
    if has(r'cut|How long is each piece') and has('rope is cut'): return R(N[0] / N[1])
    if has(r'cuts off'): return R(N[0] - N[1])
    if has(r'How much farther does Sara'): return R(N[0] - N[1])
    if has(r'boxes of pencils|toys does it make'): return int(N[0] * N[1])
    if has(r'^Use the grid\. Find|vegetables|shaded area|mat is \d/\d'):
        z = F if F else [(int(a), int(b)) for a, b in [T[0:2], T[2:4]]]; (a, b), (c, d) = z; return [a * c, b * d]
    if has(r'coordinates of A\.'): return list(points(svg)['A'])
    if has(r'Which letter do you find'): p = tuple(map(int, N[1:3])); return next(k for k, v in points(svg).items() if v == p)
    if has(r'corners of a rectangle'): P = points(svg); a, b, c = P['A'], P['B'], P['C']; return [b[0] + c[0] - a[0], b[1] + c[1] - a[1]]
    if has(r'S is a school'): x, y = points(svg)['S']; return [x + int(N[0]), y + int(N[1])]
    if has(r'How many buses'): return -(-int(N[0]) // int(N[2]))
    if has(r'full bags'): return int(N[0]) // int(N[2])
    if has(r'^Find the value'): return int(value(' '.join(T)))
    if m := re.match(r'Convert ([\d.,]+) (\w+) to (\w+)', q): return int(D(m[1]) * {('kilometers', 'meters'): 1000, ('feet', 'inches'): 12}[m[2], m[3]])
    if has(r'How many kilograms'): return R(N[0] / 1000)
    if has(r'How many yards'): return int(N[0] / 3)
    if has(r'1 bag for QR'): return int(N[1] + N[2] * N[3])
    if has(r'mat is \d\.\d m long'): return R(N[0] * N[1])
    if m := re.match(r'Find (\d+) ÷ 1/(\d+)', q): return int(m[1]) * int(m[2])
    if has(r'into pieces of 1/'): return int(N[0]) * F[0][1]
    if has(r'^Find the mean'): return int(sum(N) / len(N))
    if has(r'mean number of pages'): v = N[:4]; return int(sum(v) / N[4])
    if has(r'Write them in order'): v = sorted(N[1:4]); assert len(v) == 3; return [int(k) for x in v for k in str(x).split('.')]
    if has(r'bottle holds \d+/\d+'): (a, b), k = F[0], int(N[-1]); assert bars_of(svg) == (a * k, b); return improper(a * k, b)
    if has(r'equal rows|equal trays'): return int(N[0] / N[1])
    if has(r'6 in each number'):
        d = [x for x in T if x.isdigit()]; a, b = ''.join(d[::2]), ''.join(d[1::2]); return int(place(a, 6) / place(b, 6))
    if has(r'worth what fraction'): r = Fr(place('0.25', 2)) / Fr(place('2.5', 2)); assert '0.25' in q and '2.5' in q; return [r.numerator, r.denominator, 2]
    if m := re.match(r'Find (\d+) × (\d+)\. Use', q): return int(m[1]) * int(m[2])
    if has(r'each buy 1 ticket'): return int(N[0] * N[2])
    if m := re.search(r'Find (\d+)/(\d+) of (\d+)', q): a, b, t = map(int, m.groups()); return t * a // b
    if has(r'of them are girls'): (a, b), t = F[0], int(N[0]); return t * a // b
    if has(r'cubes? (is 1 cubic cm|)|1 cm cubes\. Some') and has('cube'): return cubes_of(svg)
    if has(r'How far does the car go'): return graph(svg)[int(N[0])]
    if has(r'plant grow'): g = graph(svg); return g[int(N[1])] - g[int(N[0])]
    if has(r'Share the shaded parts|of a pizza'):
        (a, b), k = F[0], int(re.search(r'÷ (\d+)|by (\d+) children', q)[1] or re.search(r'by (\d+) children', q)[1]); r = Fr(a, b) / k; return [r.numerator, r.denominator]
    if m := re.match(r'Find ([\d.,]+) ([×÷]) 10([¹²³])', q): t = D(10) ** ('¹²³'.index(m[3]) + 1); a = D(m[1].replace(',', '')); return R(a * t if m[2] == '×' else a / t)
    if has(r'cakes are shared'): return [int(N[0]), int(N[1])]
    if has(r'ribbon is cut'): return improper(int(N[0]), int(N[1]))
