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


def solve(q, svg, body):
    N = [int(x.replace(',', '')) for x in re.findall(r'\d[\d,]*', q)]; has = lambda p: re.search(p, q, re.I); clock = [list(map(int, x)) for x in re.findall(r'clock showing (\d+):(\d\d)', svg)]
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
    # shapes
    if has(r'^Count the sides'): n = len(polys(svg)[0]); return f"{n} {({3: 'triangle', 5: 'pentagon', 6: 'hexagon'})[n]}"
    if has(r'^Circle all the shapes with \d sides'): return [l for l, p in zip('ABCD', polys(svg)) if len(p) == N[0]]
    if has(r'^How many flat faces'): return '2 cylinder' if tags(svg, 'ellipse') else '6 rectangular prism' if len(polys(svg)) == 3 else '?'
    # money, time
    if has(r'^Count the money'): return list(money(svg))
    if has(r'^How much money is there'): r, d = money(svg); assert not r; return d
    if has(r'^What time is it'): h, m = clock[0]; return [m, h] if m <= 30 else [60 - m, h % 12 + 1]
    if has(r'digital clock'): return clock[0]
    # charts, lengths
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
