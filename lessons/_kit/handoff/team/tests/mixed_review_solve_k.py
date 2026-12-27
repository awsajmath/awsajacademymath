"""Works out the Kindergarten mixed review days (defs/_k_mixed.py) from the words and the picture of the built page only.
Every drawn thing has its name on it (data-it), so the things can be counted. Used by mixed_review_check.py."""
import re

DAYS = {'k': range(1, 23)}
WORD = 'zero one two three four five six seven eight nine ten'.split()
PLURAL = {'children': 'child', 'sheep': 'sheep', 'watermelons': 'melon', 'watermelon': 'melon'}
num = lambda e, n: float(re.search(rf'\b{n}="(-?[\d.]+)"', e).group(1))
things = lambda s: re.findall(r'data-it="([^"]+)"', s)
colors = lambda s: re.findall(r'data-it="([^"]+)"(?: data-tour="\d+")? data-col="([^"]*)"', s)
one = lambda w: PLURAL.get(w, re.sub(r's$', '', w))
texts = lambda s: [(num(t, 'x'), num(t, 'y'), re.sub('<[^>]+>', '', t)) for t in re.findall(r'<text.*?</text>', s)]


def things_at(s):
    """[(kind, x)] of the flat things: x from the first number in the drawing"""
    out = []
    for m in re.finditer(r'<g data-it="([^"]+)"(?: data-tour="\d+")? data-col="([^"]*)">(.*?)</g>', s, re.S): out.append((m[1], m[2], m[3]))
    return out


def boxes(s):
    """the empty boxes to write in, from left to right"""
    return sorted((num(e, 'x') + num(e, 'width') / 2, num(e, 'y') + num(e, 'height') / 2) for e in re.findall(r'<rect[^>]*fill="white"[^>]*>', s) if 'data-cell' not in e)


def options(s):
    """{A: things in the picture under A}"""
    p = re.split(r'data-opt="([A-D])"', s); return {p[i]: things(p[i + 1]) for i in range(1, len(p), 2)}


def solve(q, svg, body):
    N = [int(x) for x in re.findall(r'\d+', re.sub(r'\d(st|nd|rd|th)\b', '', q))]; has = lambda p: re.search(p, q); it = things(svg); C = len(it); X = svg.count('data-x="1"')
    sq = lambda a, op, b: [a, b, a + b if op == '+' else a - b]
    # numbers in a row, on a track or on a line
    if has(r'^Count (on|back).*Write the missing'):
        T = {x: int(t) for x, y, t in texts(svg) if t.isdigit()}; B = [x for x, y in boxes(svg)]; P = sorted([*T, *B]); step = min(b - a for a, b in zip(P, P[1:])); (x1, n1), (x2, n2) = sorted(T.items())[:2]
        k = (n2 - n1) / round((x2 - x1) / step); assert k == (-1 if has('back') else 10 if has('10s') else 1), k; return [round(n1 + k * (x - x1) / step) for x in B]
    if has(r'arrow at\?|arrow is at|Which arrow'):
        T = {x: int(t) for x, y, t in texts(svg) if t.isdigit()}; (a, na), (b, nb) = min(T.items()), max(T.items()); W = {k: na + (float(x) - a) / (b - a) * (nb - na) for k, x in re.findall(r'data-arrow="(\w)" data-x0="([\d.]+)"', svg)}
        if has('Which arrow'): return next(k for k, v in W.items() if abs(v - N[0]) < .01)
        v = W['1']
        if has('closer'): n, m, lo, hi = N; assert n == m and abs(v - n) < .01; return min((lo, hi), key=lambda z: abs(z - n))
        assert len(boxes(svg)) == 1; return round(v)
    if has(r'^Start at \d+\. Jump back'): return sq(N[0], '-', N[1])
    if has(r'What is (\d+) ([+−]) (\d+)'): m = has(r'What is (\d+) ([+−]) (\d+)'); return sq(int(m[1]), m[2], int(m[3]))
    if has(r'What is 1 (more|less) than'): 
        t = re.search(r'data-tens="(\d)" data-ones="(\d)"', svg); assert (10 * int(t[1]) + int(t[2]) if t else C) == N[1]; return N[1] + (1 if has('more') else -1)
    if has(r'from smallest|numbers in order'): return sorted(int(t) for x, y, t in texts(svg) if t.isdigit())
    if has(r'Write <, > or ='):
        a, b = [int(t) for x, y, t in sorted(texts(svg)) if t.isdigit()]; assert C == a + b; return '<' if a < b else '>' if a > b else '='
    # tens and ones
    st = re.search(r'data-tens="(\d+)" data-ones="(\d+)"', svg)
    if has(r'How many tens\? How many ones'): return [int(st[1]), int(st[2])]
    if has(r'How many sticks'): return 10 * int(st[1]) + int(st[2])
    if has(r'How many tens\? What number'): t = int(st[1]) if st else svg.count('data-frame'); assert st or C == 10 * t; return [t, 10 * t]
    if has(r'is 1 ten and how many'): assert C == N[0]; return C - 10
    if has(r'20 counters'): assert C == 20; return C // 10
    if has(r'^Break'): assert N[0] == 10 * int(st[1]) + int(st[2]); t = [int(x[2]) for x in texts(svg)]; assert t == [N[0], 10 * int(st[1])]; return N[0] - t[1]
    if has(r'^How many more make'): return N[0] - C
    if has(r'and how many more make 10'): assert C == N[0]; return [C, 10 - C, 10]
    if has(r'seats'): assert C == N[1]; return [C, N[0] - C, N[0]]
    if has(r'^How many counters\?$'): return C
    if has(r'Circle the word') and has('counters'): return WORD[C]
    if has(r'Which ten frame'): w = has(r'shows (\w+)')[1]; n = int(w) if w.isdigit() else WORD.index(w); return next(k for k, v in options(svg).items() if len(v) == n)
    if has(r'fingers'): a, b = re.search(r'data-hands="(\d) (\d)"', svg).groups(); return int(a) + int(b)
    if has(r'Each box has 10'): assert C == 10 * svg.count('data-tray'); return C
    # who has more
    if has(r'group has the most'): o = options(svg); return max(o, key=lambda k: len(o[k]))
    if has(r'What does (\w+) have|more \w+ does (\w+) have|Who has more'):
        n = {}; who = None
        for m in re.finditer(r'<text[^>]*>([A-Z][a-z]+)</text>|data-it=', svg):
            if m[1]: who = m[1]; n[who] = 0
            else: n[who] += 1
        if has('Who has more'): return max(n, key=n.get)
        a, b = n
        if has('How many more'): assert has(r'does (\w+)')[1] == a; return n[a] - n[b]
        b = has(r'What does (\w+)')[1]; a = next(x for x in n if x != b); return 'fewer' if n[b] < n[a] else 'more' if n[b] > n[a] else 'the same'
    if has(r'^Can each'): a, b = (one(w) for w in has(r'each (\w+) have an? (\w+)').groups()); return 'yes' if it.count(b) >= it.count(a) else 'no'
    # measure and sort
    if has(r'(train|tower) is'):
        L = [m for m in things_at(svg)]; c = [x[1] for x in L]; a, b = c.count(c[0]), c.count(c[-1]); big = has('longer|taller'); return 'A' if (a > b) == bool(big) else 'B'
    m = re.findall(r'data-mass="(\w+) (\d+)"', svg)
    if m: k = sorted((int(n), w) for w, n in m); return k[-1][1] if has('heavier') else k[0][1]
    if has(r'Which one is (heavier|lighter)'):
        o = re.findall(r'<b>|[a-z]+', body.split('?')[1]); d = re.search(r'data-down="(\w+)"', svg)[1]; hv, lt = (o[0], o[1]) if d == 'left' else (o[1], o[0]); return hv if has('heavier') else lt
    if has(r'scale is level'): return int(re.search(r'data-cubes="(\d+)"', svg)[1])
    if has(r'glass\. Circle'): v = float(re.search(r'data-level="([\d.]+)"', svg)[1]); return 'empty' if v == 0 else 'nearly empty' if v < .5 else 'full' if v == 1 else 'nearly full'
    if has(r'Which glass'): v = [float(x) for x in re.search(r'data-levels="([^"]+)"', svg)[1].split()]; return 'ABC'[v.index(max(v) if has('most') else min(v))]
    if has(r'holds (more|less)'): p = re.split(r'data-cups="([AB])"', svg); a, b = (p[i].count('data-it="cup"') for i in (2, 4)); return 'A' if (a > b) == bool(has('more')) else 'B'
    if has(r'How are these sorted'):
        a, b = [colors(x) for x in re.split(r'data-group="\d"', svg)[1:]]; return 'color' if {c for k, c in a} != {c for k, c in b} else 'size' if {k for k, c in a} == {k for k, c in b} else 'shape'
    if has(r'Count each group'): k = list(dict.fromkeys(re.findall(r'(\w+) (?=total|\w+ total|$)', body.split('total.')[1]))) ; w = [one(x) for x in re.findall(r'[a-z]+', body.split('total.')[1])][:2]; a, b = (it.count(x) for x in w); return [a, b, a + b]
    if has(r'in the hoop'): a, b = [len(things(x)) for x in re.split(r'data-side="(?:in|out)"', svg)[1:]]; return [a, b, a + b]
    # places
    if has(r'^The \w+ is to the'):
        a, b = has(r'^The (\w+) is .* of the (\w+)').groups(); xs = {}
        for part in re.split(r'(?=<g data-it=)', svg)[1:]: xs[things(part)[0]] = len(xs), part
        x = {k: float(re.search(r'(?:translate\(|points="|c?x="|M)\s*(-?[\d.]+)', v[1])[1]) for k, v in xs.items()}; return 'left' if x[a] < x[b] else 'right'
    if has(r'^The \w+ is'): a, b = has(r'^The (\w+) is .*the (\w+)').groups(); return 'above' if it.index(a) < it.index(b) else 'below'
    if has(r'^The car goes'): f = re.search(r'data-face="(\w+)" data-x="([\d.]+)"', svg); g = float(re.search(r'data-goal="1" cx="([\d.]+)"', svg)[1]); return 'forward' if (g > float(f[2])) == (f[1] == 'right') else 'backward'
    if has(r'Who is \d'): return it[int(has(r'Who is (\d)')[1]) - 1]
    if has(r'What place'): n = it.index(has(r'is the (\w+)')[1]) + 1; return {1: '1st', 2: '2nd', 3: '3rd', 4: '4th'}[n]
    if has(r'What turn'):
        a, b = re.search(r'data-turn="(\w+) (\w+)"', svg).groups(); D = ['up', 'right', 'down', 'left']; return {0: 'full turn', 1: 'quarter turn', 2: 'half turn'}[(D.index(b) - D.index(a)) % 4]
    # shapes: the corners of the drawing, not its name
    poly = [[tuple(map(float, p.split(','))) for p in x.split()] for x in re.findall(r'<polygon[^>]*points="([^"]+)"', svg)]
    if has(r'Count the (sides|corners)'): return len(poly[0])
    if has(r'made of small'): n = {3: 'triangles', 4: 'squares'}[len(poly[0])]; assert n in q; return len(poly)
    base = lambda k: 'rectangular prism' if k == 'cuboid' else re.sub(r'^(tall|right|long) ', '', k)
    if has(r'Which one is a'): return 'ABC'[[base(k) for k in it].index(has(r'is a (\w+)')[1])]
    if has(r'name of this shape'):
        if poly and it[0] != 'cylinder': X_, Y_ = ({p[i] for p in poly[0]} for i in (0, 1)); assert len(poly[0]) == 4 and len(X_) == len(Y_) == 2; return 'rectangle' if abs((max(X_) - min(X_)) - (max(Y_) - min(Y_))) > 1 else 'square'
        return base(it[0])
    if has(r'can roll'): return 'ABC'[it.index('sphere')]
    if has(r'does not belong'): b = [base(k) for k in it]; return 'ABCD'[[b.count(k) for k in b].index(1)]
    if has(r'What comes next'): return next(it[C % u] for u in range(2, C) if all(it[i] == it[i % u] for i in range(C)))
    if has(r'sticks and'): assert it.count('stick') == it.count('ball') == N[0] == N[1]; return {3: 'triangle', 4: 'square', 6: 'hexagon'}[N[0]]
    # parts and wholes
    if has(r'Find the whole|missing part|What number and'):
        T = [(y, int(t)) for x, y, t in texts(svg)]; w = [t for y, t in T if y < 120]; p = [t for y, t in T if y > 120]; assert not has('What number') or sorted(N) == sorted(w + p); return w[0] - p[0] if w else sum(p)
    if has(r'bonds to'):
        r = next(x for x in re.split(r'data-row="\d"', svg)[1:] if 'fill="white"' in x); c = [k for _, k in colors(r)]; assert len(c) == N[0]; return [c.count('red'), c.count('yellow')]
    if has(r'Turn the parts'): a, b, c = N; assert a + b == c == C; return [b, a, c]
    if has(r'^Double|double \d'): n = N[-1]; assert C in (n, 2 * n); return [n, n, 2 * n]
    if has(r'2 facts'): k = [c for _, c in colors(svg)]; a = k.count(k[0]); return [a, C - a, C, C, a, C - a]
    if has(r'under the line'):
        t = [int(x[2]) for x in texts(svg) if x[2].isdigit()]; return t[0] + t[1] if has('^Add') else t[0] - t[1]
    if has(r'in the cup'): return N[0] - C
    if has(r'not \w+\?'): c = [k for _, k in colors(svg)]; assert C == N[0] and c.count(has(r'not (\w+)\?')[1]) == N[1]; return [N[0], N[1], N[0] - N[1]]
    if has(r'Now there are'): assert C == N[0]; return [N[0], N[1] - N[0], N[1]]
    if has(r'^Count only the'): w = has(r'only the (.*?)\.')[1].split(); return colors(svg).count((one(w[-1]), w[0])) if len(w) > 1 else it.count(one(w[0]))
    if has(r'^Count the|^These cups fill'): return C
    if has(r'number sentence'): 
        k = colors(svg); same = len(set(k)) == 1; assert C <= 10
        if not same: a = k.count(k[0]); return [a, C - a, C]
        return cards(svg, C)
    if has(r'1 more comes|Draw 1 more'): assert C == N[0] + 1; return C
    if has(r'1 \w+ (goes away|pops)'): assert C == N[0]; return C - 1
    if has(r'left\?'):
        assert C == N[0] and X in (0, N[1]); r = N[0] - N[1]; return sq(N[0], '-', N[1]) if '−' in body else r
    if has(r'in all\?|now\?'): assert C == N[0] + N[1]; return [N[0], N[1], sum(N[:2])]
    raise ValueError('no way to solve: ' + q)


def cards(svg, C):
    """2 groups of the same things: on 2 cards (2 moved groups) or on the 2 halves of a domino"""
    g = re.split(r'<g transform="translate\(0 [\d.]+\)">', svg)
    if len(g) == 3: a = len(things(g[1])); return [a, C - a, C]
    mid = num(re.search(r'<line x1="194"[^>]*>', svg)[0], 'x1'); a = sum(num(c, 'cx') < mid for c in re.findall(r'<circle[^>]*>', svg)); return [a, C - a, C]
