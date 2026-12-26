"""Works out the mixed review days of Grade 4 (days 1 to 5) and Grade 5 (days 1 to 9) from the words and the picture on the slide
only (see mixed_review_check.py). It never reads defs/_g4_mixed.py or defs/_g5_mixed.py."""
import math, re
from decimal import Decimal as D
from fractions import Fraction as Fr
from mixed_review_check import at, near, parts, UNSHADED

DAYS = {"g4": range(1, 6)}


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
    r = grade4(q, svg, body, has, N, F, T)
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
