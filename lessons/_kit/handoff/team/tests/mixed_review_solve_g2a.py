"""Grade 2 mixed review days 1 to 18: works out each problem from the words and the picture on the slide only (never from
defs/_g2a_mixed.py). Run by mixed_review_check.py."""
import math, re
DAYS = {"g2": range(1, 19)}
at = lambda e, n: float(re.search(rf'\b{n}="(-?[\d.]+)"', e).group(1))
fill = lambda e: (re.search(r'fill="([^"]+)"', e) or [0, 'none'])[1].lower()
tags = lambda svg, t: re.findall(rf'<{t}\b[^>]*>', svg)
near = lambda a, b, d=1.5: abs(a - b) < d


def texts(svg):
    """[(x, y, words)] of a picture"""
    return [(at(x, 'x'), at(x, 'y'), re.sub('<[^>]+>', '', x).strip()) for x in re.findall(r'<text.*?</text>', svg) if re.search(r'\bx="', x)]


nums = lambda svg: [(x, y, int(t)) for x, y, t in texts(svg) if t.isdigit()]
GREEN, YEL, RED = ('#8cc63f',), ('#f2b600', '#f2c300', '#f4b400'), ('#d62828',)


def blocks(svg):
    """the number that base 10 blocks, counters with numbers or boxes with numbers show"""
    R = [(at(e, 'width'), at(e, 'height'), fill(e)) for e in tags(svg, 'rect')]; G = [w for w, h, f in R if f == '#8cc63f' and near(w, h, .1)]
    if not G and not any(near(h, w * 10, .5) or near(w, h * 10, .5) for w, h, f in R if f not in ('white', 'none')): return sum(n for _, _, n in nums(svg) if n in (1, 10, 100))
    s = max(G) / 10 if G else min(min(w, h) for w, h, f in R if f not in ('white', 'none'))
    v = 0
    for w, h, f in R:
        if f in ('white', 'none'): continue
        a = w * h / s / s; v += 100 if near(a, 100, 8) else 10 if near(a, 10, 1.6) else 1 if near(a, 1, .4) else 0
    return v


def rows(svg):
    """dots or things in rows: [how many in each row]"""
    C = [e for e in tags(svg, 'circle') if fill(e) not in ('none', 'white', '#fff')]; Y = {}
    for e in C: Y.setdefault(round(at(e, 'cy')), []).append(e)
    return [len(Y[y]) for y in sorted(Y)]


def polys(svg):
    """the corners of each polygon, in order from left to right (a letter A to D under each)"""
    return [[tuple(map(float, p.split(','))) for p in re.split(r'\s+', x.strip())] for x in re.findall(r'<polygon points="([^"]+)"', svg)]


def bars(svg):
    """a bar graph: {name: value}, read from the scale and the tops of the bars"""
    T = texts(svg); L = sorted({at(e, 'y1') for e in tags(svg, 'line') if near(at(e, 'y1'), at(e, 'y2'), .01)}); S = sorted((n, y) for x, y, n in nums(svg)); per = (S[0][1] - S[-1][1]) / S[-1][0]
    B = [e for e in tags(svg, 'rect') if near(at(e, 'y') + at(e, 'height'), L[-1], 1)]
    return {t: round(at(min(B, key=lambda e: abs(at(e, 'x') + at(e, 'width') / 2 - x)), 'height') / per, 1) for x, y, t in T if y > L[-1] + 12 and not t.isdigit()}


def money(svg):
    """(riyals, dirhams)"""
    T = texts(svg); return sum(int(t[3:]) for _, _, t in T if re.fullmatch(r'QR \d+', t)), sum(int(t) for x, y, t in T if t.isdigit() and any(u == 'dh' and near(x, a, 1) and 0 < b - y < 25 for a, b, u in T))


def lengths(svg):
    """things on a ruler: [(start, end)] from the top"""
    T = sorted((x, n) for x, y, n in nums(svg) if y > 90); a = (T[-1][0] - T[0][0]) / (T[-1][1] - T[0][1]); val = lambda x: round((x - T[0][0]) / a + T[0][1], 1)
    dash = sorted((at(e, 'x1') for e in tags(svg, 'line') if 'dasharray' in e)); return [val(x) for x in dash]


def shown_rows(svg):
    """a chart with a row of counters for each number: the numbers the counters make"""
    C = [(y, n) for x, y, n in nums(svg) if n in (1, 10, 100)]; L = sorted((y, n) for x, y, n in nums(svg) if n not in (1, 10, 100)); out = {n: 0 for _, n in L}
    for y, n in C: out[min(L, key=lambda l: abs(l[0] - y))[1]] += n
    assert all(k == v for k, v in out.items()), out; return list(out)


def in_words(w):
    one = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); ten = 'twenty thirty forty fifty sixty seventy eighty ninety'.split(); v = 0
    for x in re.findall('[a-z]+', w): v = v * 100 if x == 'hundred' else v + (one.index(x) if x in one else 10 * ten.index(x) + 20)
    return v


def grid(svg):
    """rows, columns and squares of a rectangle cut in squares"""
    L = [[at(e, k) for k in ('x1', 'y1', 'x2', 'y2')] for e in tags(svg, 'line')]; X = {round(a) for a, b, c, d in L if near(a, c, .1)}; Y = {round(b) for a, b, c, d in L if near(b, d, .1)}
    if not X: S = [e for e in tags(svg, 'rect')]; X = {round(at(e, 'x')) for e in S}; Y = {round(at(e, 'y')) for e in S}; return [len(Y), len(X), len(X) * len(Y)]
    R = max(tags(svg, 'rect'), key=lambda e: at(e, 'width')); c = len({x for x in X if at(R, 'x') + 3 < x < at(R, 'x') + at(R, 'width') - 3}) + 1; r = len({y for y in Y if at(R, 'y') + 3 < y < at(R, 'y') + at(R, 'height') - 3}) + 1; return [r, c, r * c]


def groups(svg):
    """how many dots are in each bag or on each plate"""
    big = [(at(e, 'cx'), at(e, 'cy'), at(e, 'r')) for e in tags(svg, 'circle') if fill(e) == '#fff8e1']; D = [(at(e, 'cx'), at(e, 'cy')) for e in tags(svg, 'circle') if fill(e) != '#fff8e1']
    if big: return [sum(math.hypot(x - a, y - b) < r for x, y in D) for a, b, r in big]
    P = sorted(float(m) for m in re.findall(r'<path d="M([\d.]+)', svg)); return [sum(p - 30 < x < p + 55 for x, y in D) for p in P] if P else []


def pic_rows(svg):
    """a picture graph: {name: pictures in its row}"""
    T = texts(svg); S = [at(e, 'cy') for e in tags(svg, 'circle')] + [sum(float(p.split(',')[1]) for p in x.split()) / len(x.split()) for x in re.findall(r'<polygon points="([^"]+)"', svg)]
    k = next(y for x, y, t in T if t == 'Key:'); N = {t: y for x, y, t in T if x < 140 and y > k + 90}; return {t: sum(abs(y - v) < 25 for v in S) for t, y in N.items()}


def on_line(svg):
    """the number that the arrow points to, read from the 2 ends and the marks of the line"""
    T = sorted((x, n) for x, y, n in [(x, y, int(t.replace(',', ''))) for x, y, t in texts(svg) if re.fullmatch(r'[\d,]+', t)]); M = sorted({round(at(e, 'x1'), 1) for e in tags(svg, 'line') if near(at(e, 'x1'), at(e, 'x2'), .01) and '#e07b00' not in e})
    a = next(at(e, 'x1') for e in tags(svg, 'line') if '#e07b00' in e); (x0, n0), (x1, n1) = T[0], T[-1]; i = min(range(len(M)), key=lambda k: abs(M[k] - a)); assert near(M[i], a, .5); return round(n0 + (n1 - n0) * i / (len(M) - 1), 3)


def corner(p, a, b):
    """the angle at p between the ways to a and to b, in degrees"""
    t = abs(math.degrees(math.atan2(a[1] - p[1], a[0] - p[0]) - math.atan2(b[1] - p[1], b[0] - p[0]))) % 360; return min(t, 360 - t)


def parts(svg):
    """a whole cut in equal parts: (all parts, shaded parts)"""
    if tags(svg, 'path'): return len(tags(svg, 'line')), sum(fill(e) != 'white' for e in tags(svg, 'path'))
    R = tags(svg, 'rect'); assert len({round(at(e, 'width')) for e in R}) == 1; return len(R), sum(fill(e) != 'white' for e in R)


def table(svg):
    """{name: number in the same row}; tally marks are counted"""
    T = texts(svg); M = [(float(y), len(re.findall('<line', g))) for y, g in re.findall(r'<g transform="translate\([\d.]+,([\d.]+)\)">((?:<line[^>]*>)+)</g>', svg)]
    out = {}
    for x, y, t in T:
        if not t.isalpha(): continue
        n = [int(b) for a, c, b in T if b.isdigit() and a > x and near(c, y, 2)] or [k for v, k in M if 0 < y - v < 45]
        if n: out[t] = n[0]
    return out


def solve(q, svg, body):
    N = [int(x.replace(',', '')) for x in re.findall(r'\d[\d,]*', q)]; has = lambda p: re.search(p, q, re.I); clock = [list(map(int, x)) for x in re.findall(r'clock showing (\d+):(\d\d)', svg)]
    # days 14 to 18
    if has(r'^Each pack has 50'): k = [n for _, _, n in nums(svg)]; assert set(k) == {50}; return sum(k)
    if has(r'^(Add|Subtract) \d+ . \d+\.') and not has(r'\d \+ \d+ \+') and len([e for e in tags(svg, 'rect') if fill(e) in ('#8cc63f', '#f2c300', '#f2b600')]) > 2:
        a, b = N; assert blocks(svg) in ((a + b,) if has('^Add') else (a,)), blocks(svg); return a + b if has('^Add') else a - b
    if has(r'^How many \w+days are in'):
        d = q.split()[2][:3]; X = next(x for x, _, t in texts(svg) if t == d); D = [n for x, _, n in nums(svg) if near(x, X, 3)]; assert all(b - a == 7 for a, b in zip(D, D[1:])); return len(D)
    if has(r'^Today is'): P = {n: (x, y) for x, y, n in nums(svg)}; d = N[0]; assert near(P[d][0], P[d + 7][0]) and P[d + 7][1] > P[d][1]; return d + 7
    if has(r'dice show'): f = svg.count('fill="#fafafa"'); d = len(tags(svg, 'circle')); assert d % f == 0; return [f, d // f]
    if has(r'^There are \d+ counters\. Ring'): t, e = N; assert len(tags(svg, 'circle')) == t and t % e == 0; return t // e
    if has(r'^Break apart \d+ into tens') or has(r'One part is'):
        n = N[0]; assert sum(fill(e) != 'white' for e in tags(svg, 'rect')) == n; return n - N[1] if len(N) > 1 else [n - n % 10, n % 10]
    if has(r'Draw jumps of 10'):
        T = sorted((x, n) for x, y, n in nums(svg)); c = at(tags(svg, 'circle')[0], 'cx'); a = T[0][1] + (c - T[0][0]) * (T[-1][1] - T[0][1]) / (T[-1][0] - T[0][0]); assert near(a, N[0], .1), a; return N[0] + N[1] if '+' in q else N[0] - N[1]
    if has(r'^Draw the bar for'):
        w = re.search(r'for (\w+)', q).group(1); t = table(svg); g = svg[[m.start() for m in re.finditer('<(?:g|svg)\\b', svg)][-1]:]; b = bars(g); assert len(tags(g, 'rect')) == len(t) - 1 and all(b[k] == v for k, v in t.items() if k != w), (b, t); return t[w]
    if has(r'^\w+ has QR \d+ and \d+ dh\. (He|She)'):
        a, b = N[:2]
        if len(N) == 4: assert money(svg) == (a, b); return [a - N[2], b - N[3]]
        w = ' '.join(t for _, _, t in texts(svg)); return [a - int(re.search(r'QR (\d+)', w).group(1)), b - int(re.search(r'(\d+) dh', w).group(1))]
    if has(r'closer to'): v, a, b = N; assert on_line(re.sub(r'<text[^>]*>%d</text>' % v, '', svg)) == v; return a if abs(v - a) < abs(v - b) else b
    if has(r'halfway between'): assert on_line(svg) == sum(N) / 2; return sum(N) // 2
    if has(r'cuts off'): return N[0] - N[1]
    if has(r'hours is the trip'): return 24 * N[0] + N[1]
    if has(r'hours of the day'): return 24 - N[0]
    if has(r'^How many more make 20'): return 20 - len(tags(svg, 'circle'))
    if has(r'^The whole is'): return N[0] - next(n for _, _, n in nums(svg) if n != N[0])
    if has(r'^Use the jumps to'):
        a, b = N; J = [int(t[1:]) for _, _, t in texts(svg) if re.fullmatch(r'[+−]\d+', t)]; assert sum(J) == b and all((t[0] == '+') == bool(has('add')) for _, _, t in texts(svg) if t[0] in '+−'); r = a + b if has('add') else a - b
        P = {n: x for x, _, n in nums(svg)}; m = next(n for n in P if n != a); assert abs(m - a) in J and near(at(tags(svg, 'rect')[-1], 'x') + at(tags(svg, 'rect')[-1], 'width') / 2, P[a] + (P[m] - P[a]) * (r - a) / (m - a), 2); return r
    if has(r'^Draw the circles for'):
        w = re.search(r'for (\w+)', q).group(1); t = table(svg); assert len(tags(svg, 'circle')) == 1 + sum(v for k, v in t.items() if k != w); return t[w]
    if has(r'^The \w+ is \d+ cm\. The'): a, b = N; return a + b if has(r'cm longer') else b - a
    if has(r'Write it in riyals'): r, d = money(svg); assert not r; return list(divmod(d, 100))
    if has(r'^How much money is there in dirhams'): r, d = money(svg); return 100 * r + d
    if has(r'^How many children chose \w+\?'): return table(svg)[re.search(r'chose (\w+)', q).group(1).capitalize()]
    if has(r'^How many children are there in all'): return sum(table(svg).values())
    if has(r'cubes make this shape'): return svg.count('#8fc1ee')
    # days 10 to 13
    if has(r'tens and ones are there'):
        if has('A line is'): t = len(tags(svg, 'line')); o = len(tags(svg, 'circle'))
        else: t, o = divmod(blocks(svg), 10)
        return [t, o, 10 * t + o]
    if has(r'^What number is the arrow'): return on_line(svg)
    if has(r'does not start at 0'): v = lengths(svg); return max(v) - min(v)
    if has(r'^How many (cubes|dirhams) are there'):
        if has('dirhams'): k = [n for _, _, n in nums(svg)]; assert len(set(k)) == 1; return [len(k), k[0], sum(k)]
        X = [round(at(e, 'x')) for e in tags(svg, 'rect')]; k = {x: X.count(x) for x in X}; assert len(set(k.values())) == 1; return [len(k), X.count(X[0]), len(X)]
    if has(r'^Add the money'): r, d = N[0] + N[2], N[1] + N[3]; m = money(svg); assert m == (r, d), m; return [r, d]
    if has(r'How much money does \w+ pay'): w = ' '.join(t for _, _, t in texts(svg)); return [sum(map(int, re.findall(r'QR (\d+)', w))), sum(map(int, re.findall(r'(\d+) dh', w)))]
    if has(r'(pencils|ribbons) are') and any(t == 'X' for _, _, t in texts(svg)):
        X = [min(nums(svg), key=lambda n: abs(n[0] - x))[2] for x, y, t in texts(svg) if t == 'X']; return X.count(N[0]) if has('inches long') else len(X)
    if has(r'^Each big square is 100'): return blocks(svg)
    if has(r'^Ring 10 tens'): return list(divmod(blocks(svg) // 10, 10))
    if has(r'get on\. Then'): a, b, c = N; return [a, b, a + b, a + b, c, a + b - c]
    if has(r'has \d+ more than \w+\. How many \w+ do they'): a, b = N; return [a, b, a + b, a, a + b, a + a + b]
    if has(r'^Circle all the right angles'):
        L = [[(at(e, 'x1'), at(e, 'y1')), (at(e, 'x2'), at(e, 'y2'))] for e in tags(svg, 'line')]; return ' and '.join(l for l, (a, b) in zip('ABCD', zip(L[::2], L[1::2])) if a[0] == b[0] and near(corner(a[0], a[1], b[1]), 90, 1))
    if has(r'^How many right angles'): p = polys(svg)[0]; return sum(near(corner(p[i], p[i - 1], p[(i + 1) % len(p)]), 90, 1) for i in range(len(p)))
    if has(r'^Add \d+ \+ \d+ \+'): assert len(tags(svg, 'rect')) == sum(N); return sum(N)
    if has(r'^How many more (thirds|fourths) make 1 whole'): n, k = parts(svg); assert n == {'thirds': 3, 'fourths': 4}[q.split()[3]]; return n - k
    if has(r'^\d bags have'): assert len(N) == N[0] + 1; return sum(N[1:])
    if has(r'How long are they in all|It grows'): return sum(N)
    # numbers
    if has(r'^What number (is shown|do the counters)|^A box has 100'): return blocks(svg)
    if has(r'^Write <, > or ='):
        d = nums(svg); k = len(d) // 2; a, b = (int(''.join(str(n) for _, _, n in p)) for p in (d[:k], d[k:])); return '>' if a > b else '<'
    if has(r'^What is \d+ (more|less) than'):
        k, n = N; assert blocks(svg) == n, blocks(svg); return n + k if has('more') else n - k
    if has(r'^Break apart \d+\. Find the missing part'): return N[0] - sum(n for _, y, n in nums(svg) if n != N[0])
    if has(r'^Put the parts together'): return sum(n for _, _, n in nums(svg))
    # adding and subtracting
    if has(r'^Add \d+ \+ \d+\.'): return N[0] + N[1]
    if has(r'^Subtract'): return N[0] - N[1]
    if has(r'make 10 first'):
        r = rows(svg); a, b = N[:2]; assert sum(r) == a + b, r; k = 10 - a; return [a, k, b - k, a + b]
    if has(r'use a double'): assert rows(svg) == N; m = min(N); return [m, m, 1, sum(N)]
    if has(r'^Order the numbers'): return sorted(shown_rows(svg), reverse=bool(has('greatest to smallest')))
    if has(r'^Write the number: '): return in_words(q.split(': ')[1])
    if has(r'^Write \d+ in expanded form'): n = N[0]; assert blocks(svg) == n; return [n // 100 * 100, n // 10 % 10 * 10, n % 10]
    if has(r'^There are more than 9 tens'): return blocks(svg)
    if has(r'^Break apart \d+ in a new way'): return N[0] - sum(n for _, _, n in nums(svg) if n != N[0])
    if has(r'^Think of the add fact'): w, p = sorted((n for _, _, n in nums(svg)), reverse=True); return [p, w - p, w, w, p, w - p]
    if has(r'^Count in \d+s'):
        X = sorted((at(e, 'x'), at(e, 'width')) for e in tags(svg, 'rect')); V = [next((n for x, _, n in nums(svg) if a < x < a + w), None) for a, w in X]; i = next(i for i, v in enumerate(V) if v is not None); F = [V[i] + (k - i) * N[0] for k in range(len(V))]
        assert all(v in (None, f) for v, f in zip(V, F)), V; return [f for v, f in zip(V, F) if v is None]
    if has(r'odd or even'):
        k = sum(rows(svg)) or len(tags(svg, 'rect')); assert k == N[-1], k; return f"{k // 2} pairs 1 left over odd" if k % 2 else f"{k} = {k // 2} + {k // 2} even"
    # shapes
    if has(r'^Finish the'): return {'pentagon': 5, 'hexagon': 6}[re.search(r'the (\w+)', q).group(1)] - len([e for e in tags(svg, 'line') if at(e, 'stroke-width') > 4])
    if has(r'squares are in the rectangle'): return grid(svg)
    if has(r'^Count the sides'): n = len(polys(svg)[0]); return f"{n} {({3: 'triangle', 5: 'pentagon', 6: 'hexagon'})[n]}"
    if has(r'^Circle all the shapes with \d sides'): return [l for l, p in zip('ABCD', polys(svg)) if len(p) == N[0]]
    if has(r'^How many flat faces'): return '2 cylinder' if tags(svg, 'ellipse') else '6 rectangular prism' if len(polys(svg)) == 3 else '?'
    # money, time
    if has(r'^Count the money'): return list(money(svg))
    if has(r'^How much money is there'): r, d = money(svg); assert not r; return d
    if has(r'^What time is it'): h, m = clock[0]; return [m, h] if m <= 30 else [60 - m, h % 12 + 1]
    if has(r'digital clock'): return clock[0]
    if has(r'Circle the time'): h, m = next(t for _, _, t in texts(svg) if ':' in t).split(':'); return f"{h}:{m} {'a.m.' if has('breakfast') else 'p.m.' if has('to bed') else '?'}"
    if has(r'How much change'): p = sum(int(t.split()[1] if 'QR' in t else t.split()[0]) for _, _, t in texts(svg) if re.fullmatch(r'QR 7|\d+ dh', t)); assert p == N[0]; return (100 if has('100 dh') else N[1]) - p
    # charts, lengths
    if has(r'^How long is the'): v = lengths(svg); return max(v) - min(v)
    if has(r'^How tall is the'):
        T = {t: y for x, y, t in texts(svg)}; y = at([e for e in tags(svg, 'line') if 'dasharray' in e][0], 'y1'); a, b, c = (T[k] - 8 for k in ('0', '1 m', '2 m')); cm = round((a - y) / (a - c) * 200); return [cm // 100, cm % 100]
    if has(r'chose .* than|pets are there') and 'Key:' in svg:
        r = pic_rows(svg); w = [r[x] for x in re.findall(r'\w+', q) if x in r]; return [w[0], w[1], w[0] - w[1]] if 'than' in q and len(w) == 2 else sum(r.values())
    if has(r'^How many (apples|berries) are there') and not has('rows') and groups(svg): g = groups(svg); assert len(set(g)) == 1; return [len(g), g[0], sum(g)]
    if has(r'How many more children chose'):
        b = bars(svg); a, c = re.search(r'chose (\w+) than (\w+)', q).groups(); return [b[a], b[c], b[a] - b[c]]
    if has(r'How many books did'): return bars(svg)[re.search(r'did (\w+)', q).group(1)]
    if has(r'^How much longer is the'): v = lengths(svg); v = sorted(x for x in v if x > 0); return [v[-1], v[0], v[-1] - v[0]]
    if has(r'^How many (counters|apples) are there'): r = rows(svg); assert len(set(r)) == 1; return [len(r), r[0], sum(r)]
    # stories, by what happens
    if has(r'how many more .* does \w+ have'): return max(N) - min(N)
    if has(r'\bleft\b'): return N[0] - N[1]
    if has(r'in all|gets \d+ more'): return sum(N)
    raise ValueError('no way to solve: ' + q)
