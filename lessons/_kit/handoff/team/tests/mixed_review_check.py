#!/usr/bin/env python3
"""Works out every answer of the mixed review days again, from the words and the picture on the slide only, and
compares it with the answer key. It reads the built pages (lessons/g3-mixed-review-N/index.html), never the numbers in
defs/_g3_mixed.py. It also checks that no problem repeats the numbers of a problem in its old lesson (index.html of that
lesson), and that the written Steps, the Class echo and the teacher notes give the same answer.

  python3 lessons/_kit/handoff/team/tests/mixed_review_check.py            # every review day of every grade
  python3 lessons/_kit/handoff/team/tests/mixed_review_check.py g2 1 2 3   # these days

Grade 3 days 1 to 9 are worked out by solve() here. The other days have their own way to work it out, in
mixed_review_solve_<name>.py next to this file: DAYS = {"g2": range(1, 20)} and solve(q, svg, body)."""
import html, json, math, os, re, sys
from fractions import Fraction as Fr
LES = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
KIT = os.path.join(LES, '_kit')
at = lambda e, n: float(re.search(rf'\b{n}="(-?[\d.]+)"', e).group(1))
near = lambda a, b, d=1.5: abs(a - b) < d
UNSHADED = {'white', '#fff', '#ffffff', 'none', 'transparent'}


def plain(h):
    h = re.sub(r'<span class="kd ans">[^<]*</span>', '', h)   # the answer that waits in a box is not on the slide yet
    h = re.sub(r'<span class="fn">(.*?)</span><span class="fd">(.*?)</span>', r' \1/\2 ', h)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'</?[a-z][^>]*>', ' ', re.sub(r'<svg.*?</svg>|<style.*?</style>', ' ', h, flags=re.S)))).strip()


def flat(t):
    """a picture inside a picture (<svg> in <svg>) becomes a <g>, so <svg.*?</svg> takes the whole picture"""
    n = [0]
    def one(m):
        if m[0] == '<svg': n[0] += 1; return '<g data-in="1"' if n[0] > 1 else m[0]
        n[0] -= 1; return '</g>' if n[0] > 0 else m[0]
    return re.sub(r'<svg(?=[ >])|</svg>', one, t)


def slides(slug):
    t = open(f'{LES}/{slug}/index.html', encoding='utf-8').read()
    if slug.startswith('k-'): t = flat(t)               # Kindergarten draws pictures inside pictures
    out = []
    for m in re.finditer(r'<section[^>]*data-sec="(?:We Do|You Do)".*?</section>', t, re.S):
        s = m.group(0)
        if 'badge pb' not in s: continue
        n = int(re.search(r'badge pb">(\d+)', s).group(1)); a = plain(re.search(r'<(?:div|p)[^>]*class="answer[^"]*"[^>]*>(.*?)</(?:div|p)>', s, re.S).group(1))
        body = s[s.index('badge pb'):s.index("class=\"answer")]
        out.append((n, plain(re.search(r'<div class="prompt">(.*?)</div>', body, re.S).group(1)), ' '.join(re.findall(r'<svg.*?</svg>', body, re.S)), plain(body), re.sub(r'^Answer:?\s*', '', a)))
    return out


# ------------------------------------------------ reading the pictures
def shaded(svg):
    """the shaded squares of a grid, as (column, row)"""
    R = [e for e in re.findall(r'<rect[^>]*>', svg) if near(at(e, 'width'), at(e, 'height'), .1)]
    R = [e for e in R if (re.search(r'fill="([^"]+)"', e) or [0, 'none'])[1].lower() not in UNSHADED]
    w = at(R[0], 'width'); return {(round(at(e, 'x') / w - at(R[0], 'x') / w), round(at(e, 'y') / w - at(R[0], 'y') / w)) for e in R}


def edge(cells): return sum((x + i, y + j) not in cells for x, y in cells for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)))


def bars(svg):
    """a bar graph: {name: value}, read from the scale and the tops of the bars"""
    T = [(at(x, 'x'), at(x, 'y'), re.sub('<[^>]+>', '', x)) for x in re.findall(r'<text.*?</text>', svg)]
    fs = {n: y for x, y, n in T if n.isdigit()}; L = sorted({at(e, 'y1') for e in re.findall(r'<line[^>]*>', svg) if near(at(e, 'y1'), at(e, 'y2'), .01)})
    zero, top = L[-1], L[0]; big = max(map(int, fs)); per = (zero - top) / big
    B = [e for e in re.findall(r'<rect[^>]*>', svg) if near(at(e, 'y') + at(e, 'height'), zero, 1)]
    return {n: round((zero - at(min(B, key=lambda e: abs(at(e, 'x') + at(e, 'width') / 2 - x)), 'y')) / per, 1) for x, y, n in T if y > zero + 12 and not n.isdigit()}


def line_spaces(svg):
    """a number line from 0 to 1: the x of 0, the size of 1 space, how many spaces"""
    X = sorted({at(e, 'x1') for e in re.findall(r'<line[^>]*>', svg) if near(at(e, 'x1'), at(e, 'x2'), .01) and near((at(e, 'y1') + at(e, 'y2')) / 2, 86, 1)})
    return X[0], X[1] - X[0], len(X) - 1


def xmarks(svg):
    """a line plot: {length: number of X marks}"""
    ticks = sorted({at(e, 'x1') for e in re.findall(r'<line[^>]*>', svg) if near(at(e, 'x1'), at(e, 'x2'), .01) and at(e, 'y2') - at(e, 'y1') < 30})
    N = {at(x, 'x'): int(re.sub('<[^>]+>', '', x)) for x in re.findall(r'<text.*?</text>', svg) if re.sub('<[^>]+>', '', x).isdigit()}
    first = min((x, n) for x, n in N.items() if near(x, ticks[0]))[1]
    out = {first + Fr(i, 2): 0 for i in range(len(ticks))}
    for x in re.findall(r'<text[^>]*>X</text>', svg): out[first + Fr(min(range(len(ticks)), key=lambda i: abs(ticks[i] - at(x, 'x'))), 2)] += 1
    return out


def dial(svg, full):
    """a round scale that starts at the top: the value at the needle (the red line)"""
    c = re.findall(r'<circle[^>]*>', svg)[0]; e = [e for e in re.findall(r'<line[^>]*>', svg) if near(at(e, 'x1'), at(c, 'cx')) and near(at(e, 'y1'), at(c, 'cy'))][-1]
    return math.atan2(at(e, 'x2') - at(c, 'cx'), at(c, 'cy') - at(e, 'y2')) % (2 * math.pi) / (2 * math.pi) * full


def pitcher(svg):
    y = at([e for e in re.findall(r'<rect[^>]*>', svg)][0], 'y')
    M = sorted({at(e, 'y1') for e in re.findall(r'<line[^>]*>', svg) if near(at(e, 'x2') - at(e, 'x1'), 36, 6)}, reverse=True)
    T = sorted((int(re.sub(r'<[^>]+>|\D', '', x).strip() or 0), at(x, 'y')) for x in re.findall(r'<text.*?</text>', svg))
    big, ty = T[-1]; top = min(M, key=lambda m: abs(m - ty + 11)); step = big / (M.index(top) + 1)
    return (min(range(len(M)), key=lambda i: abs(M[i] - y)) + 1) * step


def parts(svg):
    """bars cut in equal parts: [(shaded, all)] from the top bar down"""
    rows = {}
    for e in re.findall(r'<rect[^>]*>', svg): rows.setdefault(round(at(e, 'y')), []).append(e)
    out = []
    for y in sorted(rows):
        w = min(at(e, 'width') for e in rows[y]); P = [e for e in rows[y] if near(at(e, 'width'), w, .3)]
        X = {}
        for e in P: X.setdefault(round(at(e, 'x')), []).append((re.search(r'fill="([^"]+)"', e) or [0, 'none'])[1].lower())
        if len(X) > 1: out.append((sum(any(f not in UNSHADED for f in v) for v in X.values()), len(X)))
    return out


# ------------------------------------------------ solving a problem from what the student sees
def solve(q, svg, body):
    N = [int(x.replace(',', '')) for x in re.findall(r'(?<![\d/])\d[\d,]*(?![\d/])', q)]
    F = [tuple(map(int, x.split('/'))) for x in re.findall(r'\d+/\d+', body)]
    clocks = re.findall(r'clock showing (\d+):(\d\d)', svg)
    has = lambda p: re.search(p, q, re.I)
    if has(r'^Add \d'): return N[0] + N[1]
    if has(r'^Subtract'): return N[0] - N[1]
    if has(r'^Round'): n, to = N; return (n + to // 2) // to * to
    if has(r'perimeter'): return edge(shaded(svg)) if has('Each square') else 4 * N[0]
    if has(r'all the way around'): return 2 * sum(N)
    if has(r'square meters'): return [*sorted(N), N[0] * N[1]]
    if has(r'area in square cm'):
        sq = [e for e in re.findall(r'<rect[^>]*>', svg) if near(at(e, 'width'), 40, .1)]; r = len({at(e, 'y') for e in sq}); c = len({at(e, 'x') for e in sq}); return [r, c, r * c]
    if has(r'Add the 2 parts'):
        k = {}
        for e in re.findall(r'<rect[^>]*>', svg):
            if near(at(e, 'width'), at(e, 'height'), .1): k.setdefault((re.search(r'fill="([^"]+)"', e) or [0, 'none'])[1], set()).add((at(e, 'x'), at(e, 'y')))
        k = [v for f, v in k.items() if f.lower() not in UNSHADED]; k.sort(key=lambda v: min(v)); r = len({y for x, y in k[0]}); a, b = (len(v) for v in k)
        return [r, a // r, a, r, b // r, b, a, b, a + b]
    if has(r'Count the squares'): return len(shaded(svg))
    if has(r'Write the time'): h, m = map(int, clocks[0]); return [m, h] if m <= 30 else [60 - m, h % 12 + 1]
    if has(r'how many minutes'): (h, a), (k, b) = re.findall(r'(\d+):(\d\d)', q); return int(k) * 60 + int(b) - int(h) * 60 - int(a)
    if has(r'2 division facts'): a, b, t = N[:3]; return [t, a, t // a, t, b, t // b]
    if has(r'missing number'): a, t = map(int, re.search(r'(\d+) ×\s*= (\d+)', body).groups()); assert t % a == 0; return t // a
    if has(r'Use the array'): c = re.findall(r'<circle[^>]*>', svg); r = len({at(e, 'cy') for e in c}); n = len(c) // r; return [r, n, r * n, r * n, r, n]
    if has(r'Complete the 2 facts'): a, t = map(int, re.search(r'(\d+) ×\s*= (\d+)', body).groups()); return [a, t // a, t, t, a, t // a]
    if has(r'chose|did \w+ (and \w+ )?read'):
        b = {k.lower(): v for k, v in bars(svg).items()}; w = [x for x in re.findall(r'\w+', q.lower()) if x in b]
        return b[w[0]] if len(w) == 1 else b[w[0]] - b[w[1]] if has('more') else b[w[0]] + b[w[1]]
    if has(r'mass of the bag'): return round(dial(svg, 1000))
    if has(r'watermelon'): v = round(dial(svg, 4) * 1000); return [v // 1000, v % 1000]
    if has(r'pitcher'): return pitcher(svg)
    if has(r'arrow at'): x0, s, n = line_spaces(svg); x = at(re.findall(r'<line[^>]*>', svg)[-1], 'x1'); return Fr(round((x - x0) / s), n)
    if has(r'Which letter'):
        x0, s, n = line_spaces(svg); T = {re.sub('<[^>]+>', '', x): at(x, 'x') for x in re.findall(r'<text.*?</text>', svg)}
        a, b = F[0]; return next(l for l in 'ABC' if near((T[l] - x0) / s, a * n / b, .05))
    if has(r'inches long'): return xmarks(svg)[Fr(9, 2)]
    if has(r'longer than 3'): return sum(v for k, v in xmarks(svg).items() if k > 3)
    if has(r'Which fraction is greater'): p = [Fr(*x) for x in parts(svg)]; assert set(p) == {Fr(*x) for x in F}; return max(p)
    if has(r'Write < or >'): p = [Fr(*x) for x in parts(svg)][:2]; return f'{">" if p[0] > p[1] else "<"}'
    if has(r'smallest to greatest'): T = [int(re.sub('<[^>]+>', '', x)) for x in re.findall(r'<text.*?</text>', svg) if re.sub('<[^>]+>', '', x).isdigit()]; d = sorted({x for x in T if x > 1}, reverse=True); return [x for k in d for x in (1, k)]
    if has(r'bottom bar'): (a, b), (z, n) = parts(svg)[0], parts(svg)[-1]; assert z == 0; return Fr(a, b), n
    if has(r'fraction wall'): p = [x for x in parts(svg) if x[0]][:3]; assert len(p) == 3 and len({Fr(*x) for x in p}) == 1; return [x for y in p for x in y]
    if has(r'fraction of the bar'): return Fr(*parts(svg)[0])
    if has(r'pizza'): return Fr(N[1], N[0])
    if has(r'name of the shape'):
        P = [tuple(map(float, x.split(','))) for x in re.search(r'<polygon points="([^"]+)"', svg).group(1).split()]; S = [math.dist(P[i], P[i - 1]) for i in range(len(P))]
        right = abs((P[1][0] - P[0][0]) * (P[-1][0] - P[0][0]) + (P[1][1] - P[0][1]) * (P[-1][1] - P[0][1])) < 1
        return 'rhombus' if len(P) == 4 and max(S) - min(S) < 1 and not right else '?'
    if has(r'quadrilaterals|polygons'):
        S = re.findall(r'<(polygon points="[^"]+"|circle|ellipse)', svg); n = [len(x.split('"')[1].split()) if x.startswith('poly') else 0 for x in S]
        return [l for l, k in zip('ABCD', n) if (k == 4 if has('quad') else k > 2)]
    if has(r'Count the sides'): n = len(re.search(r'<polygon points="([^"]+)"', svg).group(1).split()); return f'{n} {dict([(5, "pentagon"), (6, "hexagon"), (8, "octagon")])[n]}'
    # stories: what happens to the numbers
    if has(r'gives \d+ pens'): return [N[0], N[1], N[0] * N[1], N[0] * N[1], N[2], N[0] * N[1] - N[2]]
    if has(r'buys 4 books'): m, n, c = N; return [n, c, n * c, m, n * c, m - n * c]
    if has(r'share|equal piles'): t, g = sorted(N, reverse=True); assert t % g == 0; return [t, g, t // g]
    if has(r'chairs'): t, e = N; return [t, e, t // e]
    if has(r'bags|boxes\. Each|spider|days in a week|One box'): 
        g, e = N if has('bags|boxes. Each') else (N[1] if 'spider' not in q else N[1], N[0]); return [g, e, g * e]
    if has(r'home|left\?'): return N[0] - N[1]
    if has(r'more stickers'): return N[0] - N[1]
    if has(r'in all|together|in the school'): return N[0] + N[1]
    raise ValueError('no way to solve: ' + q)


def same(r, key):
    k = key.replace(',', '') if not isinstance(r, list) or not all(isinstance(x, str) for x in r) else key
    if isinstance(r, tuple): return key == f'{r[0].numerator * r[1] // r[0].denominator}/{r[1]}'
    if isinstance(r, Fr): m = re.fullmatch(r'(\d+)/(\d+)', key); return bool(m) and Fr(int(m[1]), int(m[2])) == r
    if isinstance(r, str): return (r in key.split()) if r in '<>' or len(r) == 1 else all(w in key.replace(';', ' ').split() for w in r.split())
    if isinstance(r, list) and isinstance(r[0], str): return re.findall(r'\b[A-D]\b', key) == r
    n = [int(x) for x in re.findall(r'\d+', k)]
    return n == [int(x) for x in r] if isinstance(r, list) else n[-1:] == [int(r)] and len(n) == 1


def name(t): return re.sub(r'\W+', ' ', t.lower().replace('litre', 'liter').replace('ecognis', 'ecogniz'))


def solvers():
    """{(grade, day): solve}"""
    import glob, importlib
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); out = {('g3', d): solve for d in range(1, 10)}
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mixed_review_solve_*.py'))):
        m = importlib.import_module(os.path.basename(f)[:-3]); out.update({(g, d): m.solve for g, r in m.DAYS.items() for d in r})
    return out


def main():
    bad = done = 0; how = solvers(); ORDER = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
    have = sorted((m[1], int(m[2])) for m in (re.fullmatch(r'(\w+)-mixed-review-(\d+)', x) for x in os.listdir(LES)) if m)
    if len(sys.argv) > 2: have = [(sys.argv[1], int(n)) for n in sys.argv[2:]]
    lessons = json.load(open(f'{LES}/index.json', encoding='utf-8'))['lessons']
    for g, d in have:
        solve = how.get((g, d))
        if not solve: print(f'{g} {d}: nobody works this day out'); bad += 1; continue
        titles = {}                                        # this grade first, then the grades below, then above
        for x in lessons: k = ORDER.index(g.upper()) - ORDER.index(x['grade']); titles.setdefault(name(x['title']), []).append((k if k >= 0 else 9 - k, x['path'].split('/')[1]))
        s = f'{g}-mixed-review-{d}'; S = slides(s); t = open(f'{LES}/{s}/index.html', encoding='utf-8').read()
        src = json.JSONDecoder().raw_decode(t[t.index('"reviewOf": ') + 12:])[0]
        steps = json.load(open(f'{LES}/steps-write/{s}.json', encoding='utf-8')); g3 = json.load(open(f'{LES}/guide3/{s}.json', encoding='utf-8'))['slides']
        if [x[0] for x in S] != list(range(1, 9)): print(s, 'numbers', [x[0] for x in S]); bad += 1
        old = {}
        for ti in src:
            sl = min(titles.get(name(ti), [(0, '')]))[1]   
            if not sl: print(s, 'no old lesson with the title', ti); bad += 1; continue
            old[ti] = {(re.sub(r'\W+', ' ', q), p) for _, q, p, _, _ in slides(sl)}
        for n, q, svg, body, key in S:
            done += 1
            try: r = solve(q, svg, body)
            except Exception as e: print(f'{s} {n}: {type(e).__name__} {e} | {q}'); bad += 1; continue
            if not same(r, key): print(f'{s} {n}: worked out {r}, the key says {key!r} | {q}'); bad += 1
            st = steps[f'wedo-{n - 1}' if n < 5 else f'youdo-{n - 5}']; words = ' '.join(st['steps'] + [st['answer']])
            last = (re.findall(r'\d[\d,]*(?:/\d+)?|rhombus|hexagon|\b[A-D]\b', key) or [''])[-1]
            if last not in words: print(f'{s} {n}: the Steps never say {last}'); bad += 1
            if plain(g3[n]['look_for']['right']).replace(' ', '') != key.replace(' ', ''): print(f'{s} {n}: teacher note {g3[n]["look_for"]["right"]!r}, key {key!r}'); bad += 1
            if any((re.sub(r'\W+', ' ', q), svg) in v for v in old.values()): print(f'{s} {n}: the same problem is in the old lesson | {q}'); bad += 1
    print(f'{done} problems worked out again, {bad} faults'); return 1 if bad else 0


if __name__ == '__main__': sys.exit(main())
