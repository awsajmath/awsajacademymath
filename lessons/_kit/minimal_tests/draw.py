"""The pieces of a minimal help domain test: blanks, choices, boxes, and a few small pictures.
Everything is drawn twice, for the student (S.key = 0) and for the answer key (S.key = 1, the answers in red)."""
import math, re
from fractions import Fraction as Fr


class S: key = 0; v = 0; log = []; form = 0; hit = ()          # key page? version (0 = A, 1 = B); the equations to check; for a Google Form (forms.py)? the shapes to choose


RED, BL, INK, SOFT = '#C81E1E', '#1f4e8c', '#222', '#E3EEFB'
B5, OR, GR, YE = '#5AA2E8', '#F28C28', '#4CB06F', '#F6C84C'


def n(a, b): return (a, b)[S.v]
def cm(x): return f'{x:,}'
def frs(f, mixed=True):
    f = Fr(f)
    if f.denominator == 1: return str(f.numerator)
    w, r = divmod(f.numerator, f.denominator)
    return f'{w} {r}/{f.denominator}' if w and mixed else f'{f.numerator}/{f.denominator}'
def F(s):          # 3/4 and 1 3/4 as stacked fractions
    return re.sub(r'(\d+ )?(?<![\d/,.])(\d+|\?)/(\d+|\?)(?![\d/])(\s(?:km|kg|cm|mm|m|L|of|hour|hours|cups|cup|inches|inch|square)\b)?',
                  lambda m: f'<span class="nw">{(m[1] or "").strip()}<span class="fr"><i>{m[2]}</i><i>{m[3]}</i></span>{m[4] or ""}</span>', s)
def red(a): return f'<b class="k">{F(str(a))}</b>' if S.key else ''
def _(a, w=13): return f'<span class="ln" style="min-width:{w}mm">{red(a) or "&nbsp;"}</span>'          # a blank to write on
def fb(a, b=None):          # a fraction with blanks: ('?', 4) -> the top is a blank with its answer
    one = lambda x: f'<i class="b">{red(x[0]) or "&nbsp;"}</i>' if isinstance(x, tuple) else f'<i>{x}</i>'
    return f'<span class="fr">{one(a)}{one(b)}</span>'
def ch(opts, ans, gap=7):          # circle the right one(s)
    ans = ans if isinstance(ans, (list, tuple)) else [ans]
    return f'<span class="ch" style="gap:2mm {gap}mm">' + ''.join(f'<span class="{"on" if S.key and o in ans else ""}">{F(str(o))}</span>' for o in opts) + '</span>'
def note(a): return f'<span class="nt">{F(str(a))}</span>' if S.key else ''


def eq(s, *a, w=13):
    """'4 × _ = 32', 8: the blanks filled in order; the sum is checked"""
    it = iter(a); S.log.append((s, a)); return '<span class="nw">' + F(''.join(x if i == 0 else _(next(it), w) + x for i, x in enumerate(s.split('_')))) + '</span>'
def cmp_(l, r):          # a ___ b with <, > or =
    val = lambda s: sum(Fr(x) for x in str(s).replace(',', '').split()) if '×' not in str(s) else math.prod(Fr(x) for x in str(s).replace(',', '').split(' × '))
    a = '<' if val(l) < val(r) else '>' if val(l) > val(r) else '='
    return '<span class="nw">' + F(f'{l} ') + _(a.replace('<', '&lt;').replace('>', '&gt;'), 11) + F(f' {r}') + '</span>'
def col(a, o, b, dec=None):
    x, y = [Fr(str(t).replace(',', '')) for t in (a, b)]; r = {'+': x + y, '−': x - y, '×': x * y}[o]
    if dec is None: dec = max(len(str(t).split('.')[1]) if '.' in str(t) else 0 for t in (a, b)) if o != '×' else sum(len(str(t).split('.')[1]) if '.' in str(t) else 0 for t in (a, b))
    f = lambda t: f'{float(t):,.{dec}f}' if o != '×' else (cm(t) if isinstance(t, int) else str(t))
    return f'<span class="col"><span>{f(a)}</span><span><b>{o}</b>{f(b)}</span></span>' + (f'<span class="ca">{red(f"{float(r):,.{dec}f}")}</span>' if S.key else '')


# ------------------------------------------------------------------ boxes
def Q(h, w=0): return dict(h=F(h) if '<svg' not in h and '<table' not in h and 'class="fr"' not in h else h, w=w)
def T(h): return Q(h, 1)          # words to read
def box(std, head, qs, c=1, full=0, fs=None, wk='', art='', side=0): return dict(art=art, side=side, std=std, head=F(head), qs=[q if isinstance(q, dict) else Q(q) for q in qs], c=c, full=full, fs=fs, wk=wk)
def work(std, q, ans, unit='', head='Solve. Show your work.', full=0, lab='Answer:', w=30, how=''):          # one problem with room to work and an answer line
    return box(std, head, [q if isinstance(q, dict) else T(q)], full=full, wk=(f'<div class="how">{red(how)}</div>' if S.key and how else '') + f'{lab} {_(ans, w)} {unit}')
def lines(a, k=3, room=0):          # lines to write on; the key shows what to look for
    return ''.join(f'<i class="rl">{red(a) if i == 0 else ""}</i>' for i in range(k)) if not S.key else f'<div class="how">{red(a)}</div>'
def explain(std, q, ans, head='Explain.', k=3, full=0): return box(std, head, [q if isinstance(q, dict) else T(q)], full=full, wk=lines(ans, k))
def page(*boxes, rows=None): return dict(boxes=boxes, rows=rows)


# ------------------------------------------------------------------ pictures (mm on paper: 1 unit = 1 mm unless a scale is given)
def svg(w, h, body, mm=None, cls=''): return f'<svg viewBox="0 0 {w:g} {h:g}" style="width:{(mm or w):g}mm;display:block;max-width:100%" class="{cls}">{body}</svg>'
def tx(x, y, s, fs=5, c=INK, a='middle', b=1): return f'<text x="{x:g}" y="{y:g}" font-size="{fs:g}" text-anchor="{a}" fill="{c}" font-family="Andika" font-weight="{700 if b else 400}">{s}</text>'
def ftx(x, y, s, fs=5, c=INK):          # a stacked fraction in a picture
    m = re.fullmatch(r'(?:(\d+) )?(\d+)/(\d+)', str(s))
    if not m: return tx(x, y, s, fs, c)
    x += fs * .3 if m[1] else 0; w = fs * .34 * max(len(m[2]), len(m[3])) + .4
    return (tx(x - w - .4, y + fs * .3, m[1], fs * 1.1, c, 'end') if m[1] else '') + tx(x, y - fs * .22, m[2], fs, c) + ln(x - w, y, x + w, y, c, .35) + tx(x, y + fs * .85, m[3], fs, c)
def ln(x1, y1, x2, y2, c=INK, w=.6, d=''): return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"{f" stroke-dasharray={chr(34)}{d}{chr(34)}" if d else ""}/>'
def cir(x, y, r, f='#fff', c=INK, w=.5): return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{f}" stroke="{c}" stroke-width="{w}"/>'
def rec(x, y, w, h, f='#fff', c=INK, s=.5): return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{f}" stroke="{c}" stroke-width="{s}"/>'
def pol(ps, f=SOFT, c=INK, w=.6): return f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in ps)}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
def reg(k, x, y, r, a0=-90): return [(x + r * math.cos(math.radians(a0 + 360 * i / k)), y + r * math.sin(math.radians(a0 + 360 * i / k))) for i in range(k)]
def ring(x, y, rx, ry=None): return f'<ellipse cx="{x:g}" cy="{y:g}" rx="{rx:g}" ry="{ry or rx:g}" fill="none" stroke="{RED}" stroke-width=".9"/>'


def dots(k, per=5, r=3.2, cross=0, c=B5, mm=None):
    g = r * 2 + 1.8; s = ''
    for i in range(k):
        x, y = r + 1 + i % per * g, r + 1 + i // per * g; s += cir(x, y, r, c)
        if i >= k - cross: s += ln(x - r, y - r, x + r, y + r, RED if 0 else '#111', .9) + ln(x + r, y - r, x - r, y + r, '#111', .9)
    return svg(min(k, per) * g + 1, math.ceil(k / per) * g + 1, s, mm)
def scatter(k, w=62, h=36, c=B5, seed=3, r=3.4):          # counters not in rows
    import random; R = random.Random(seed * 100 + k); P = []
    while len(P) < k:
        x, y = R.uniform(r + 1, w - r - 1), R.uniform(r + 1, h - r - 1)
        if all((x - a) ** 2 + (y - b) ** 2 > (2 * r + 1.6) ** 2 for a, b in P): P.append((x, y))
    return svg(w, h, ''.join(cir(x, y, r, c) for x, y in P))
def frame(k, x0=0, y0=0, s=9, c=B5): return ''.join(rec(x0 + i % 5 * s + .4, y0 + i // 5 * s + .4, s, s) + (cir(x0 + i % 5 * s + .4 + s / 2, y0 + i // 5 * s + .4 + s / 2, s * .36, c) if i < k else '') for i in range(10))
def frames(k, both=1, s=8, ans=None):          # ten frames; ans = the counters the key draws
    kk, c = (ans, RED) if ans and S.key else (k, B5); w = s * 5 + .8
    return svg(w * 2 + 5 if both else w, 2 * s + .8, frame(min(kk, 10), 0, 0, s, c) + (frame(max(kk - 10, 0), w + 4, 0, s, c) if both else ''))
def blocks(h, t, o, u=2.1):          # base ten blocks
    s = ''; x = .4; H = 10 * u
    for i in range(h):
        s += rec(x, .4, H, H, '#CFE3F8') + ''.join(ln(x + j * u, .4, x + j * u, .4 + H, '#7da6d1', .2) + ln(x, .4 + j * u, x + H, .4 + j * u, '#7da6d1', .2) for j in range(1, 10)); x += H + 2
    for i in range(t):
        s += rec(x, .4, u, H, '#CDEBD6') + ''.join(ln(x, .4 + j * u, x + u, .4 + j * u, '#2f7a4c', .2) for j in range(1, 10)); x += u + 1.5
    for i in range(o): s += rec(x + i // 5 * (u + 1), .4 + H - (i % 5 + 1) * (u + .9), u, u, '#FCE3A6')
    return svg(x + (math.ceil(o / 5)) * (u + 1) + .6, H + .8, s)
def clock(h, m, hands=1, mm=36, ans=0):
    s = cir(30, 30, 28.5, '#fff', INK, 1) + ''.join(ln(30 + (25.5 if i % 5 else 24) * math.sin(math.radians(6 * i)), 30 - (25.5 if i % 5 else 24) * math.cos(math.radians(6 * i)), 30 + 28 * math.sin(math.radians(6 * i)), 30 - 28 * math.cos(math.radians(6 * i)), INK, .35 if i % 5 else .8) for i in range(60))
    s += ''.join(tx(30 + 20 * math.sin(math.radians(30 * i)), 32 - 20 * math.cos(math.radians(30 * i)), i, 6) for i in range(1, 13))
    if hands or (ans and S.key):
        a, b, c = math.radians(30 * (h % 12) + m / 2), math.radians(6 * m), RED if ans else INK
        s += ln(30, 30, 30 + 11.5 * math.sin(a), 30 - 11.5 * math.cos(a), c, 2) + ln(30, 30, 30 + 23 * math.sin(b), 30 - 23 * math.cos(b), c, 1.1)
    return svg(60, 60, s + cir(30, 30, 1.2, INK), mm)
def nl(lo, hi, k, lab, pts=(), w=80, fs=4.6, ap=()):          # number line: k spaces; lab = {tick: words}; pts = [(tick, name)]; ap = points only the key shows
    X = lambda i: 5 + i * (w - 10) / k; s = ln(1.5, 14, w - 1.5, 14, INK, .6)
    s += ''.join(ln(X(i), 11.8, X(i), 16.2) + (ftx(X(i), 21.5, lab[i], fs) if i in lab else '') for i in range(k + 1))
    for i, t in pts: s += cir(X(i), 14, 1.3, BL, BL) + tx(X(i), 9.5, t, 5.4, BL)
    if S.key:
        for i, t in ap: s += cir(X(i), 14, 1.3, RED, RED) + ftx(X(i), 6, t, 4.4, RED)
    return svg(w, 29 if any('/' in str(z) for z in lab.values()) else 23, s)
def bar(k, d, w=60, h=11, c=B5, ans=None):          # a bar cut in d equal parts, k shaded; ans: parts only the key shades
    a = ans if ans and S.key else 0
    return svg(w + 1, h + 1, ''.join(rec(.5 + i * w / d, .5, w / d, h, c if i < k else '#F7B4B4' if i < a else '#fff') for i in range(d)))
def pie(k, d, r=13, c=B5, ans=None, mm=None):
    P = lambda i: (r + 1 + r * math.sin(2 * math.pi * i / d), r + 1 - r * math.cos(2 * math.pi * i / d)); a = ans if ans and S.key else 0
    if d == 1: return svg(2 * r + 2, 2 * r + 2, cir(r + 1, r + 1, r, c if k else '#fff'), mm)
    s = ''.join(f'<path d="M{r + 1} {r + 1}L{P(i)[0]:.2f} {P(i)[1]:.2f}A{r} {r} 0 {int(d < 2)} 1 {P(i + 1)[0]:.2f} {P(i + 1)[1]:.2f}Z" fill="{c if i < k else "#F7B4B4" if i < a else "#fff"}" stroke="{INK}" stroke-width=".6"/>' for i in range(d))
    return svg(2 * r + 2, 2 * r + 2, s, mm)
def grid(r, c, s=6, f=SOFT, cells=None, lab=None, bg=0):          # unit squares; cells = the colored ones
    b = ''.join(rec(.4 + x * s, .4 + y * s, s, s, f if cells is None or (y, x) in cells else '#fff', '#456' if cells is None or (y, x) in cells or bg else 'none', .35) for y in range(r) for x in range(c) if cells is None or bg or (y, x) in cells)
    return svg(c * s + .8, r * s + .8, b)
def rect(w, h, top='', side='', mm=None, f=SOFT, left='', under=''):          # a rectangle with side names
    L = 14 if left else 1; Tp = 6 if top else 1; return svg(L + w + (24 if side else 1), Tp + h + (7 if under else 1), rec(L, Tp, w, h, f) + (tx(L + w / 2, 4.6, top, 4.6) if top else '') + (tx(L + w + 1.6, Tp + h / 2 + 1.6, side, 4.6, a='start') if side else '') + (tx(L - 1.4, Tp + h / 2 + 1.6, left, 4.6, a='end') if left else '') + (tx(L + w / 2, Tp + h + 5.4, under, 4.6) if under else ''), mm)
def array(r, c, col_=B5, d=3): g = d * 2 + 1.6; return svg(c * g + 1, r * g + 1, ''.join(cir(d + .8 + x * g, d + .8 + y * g, d, col_) for y in range(r) for x in range(c)))
def groups(g, k): return '<span class="row">' + ''.join(svg(12.6, 14, cir(6.3, 7, 6) + ''.join(cir(6.3 + (3.4 * math.sin(2 * math.pi * i / k) if k > 1 else 0), 7 - (3.6 * math.cos(2 * math.pi * i / k) if k > 1 else 0), 1.7, B5) for i in range(k))) for _i in range(g)) + '</span>'
def table(rows, head=1, w=14, side=0, fs=14):          # a small table; a tuple is a blank with its answer
    c = lambda z: red(z[0]) if isinstance(z, tuple) else F(str(z))
    return f'<table class="tb" style="font-size:{fs}pt">' + ''.join('<tr>' + ''.join(f'<td class="{"h" if (head and y == 0) or (side and x == 0) else ""}" style="min-width:{w}mm">{c(z)}</td>' for x, z in enumerate(r)) + '</tr>' for y, r in enumerate(rows)) + '</table>'
def ruler(k, u, obj, w=None, unit='inches', x0=0, half=0, c=YE):          # a ruler of k units (u mm each) with an object of obj units on top
    s = rec(3 + x0 * u, 1, obj * u, 6, c); s += rec(3 - 2.5, 10, k * u + 5, 11, '#FFF9E8')
    s += ''.join(ln(3 + i * u, 10, 3 + i * u, 14.5) + tx(3 + i * u, 19.4, i, 4.4) for i in range(k + 1))
    if half: s += ''.join(ln(3 + i * u / half, 10, 3 + i * u / half, 12.6 if i % 2 or half == 2 else 13.2, INK, .4) for i in range(k * half) if i % half)
    return svg(k * u + 7, 26, s + tx(k * u + 5, 25.4, unit, 3.8, a='end', b=0), w)
def cubes(k, obj, s=7, c=GR):          # an object with cubes under it
    return svg(max(k, obj) * s + 1, s + 9, rec(.5, .5, obj * s, 5.4, YE) + ''.join(rec(.5 + i * s, 7.5, s, s, c) for i in range(k)))
def bars(rows, top, step, w=74, h=52, title='', ylab=None):          # bar graph, bars up
    X, Y, W, H = 11, 7, w - 13, h - 17; s = tx(X + W / 2, 4.4, title, 4.4); k = len(rows)
    for i in range(0, top + 1, step): y = Y + H - H * i / top; s += ln(X, y, X + W, y, '#aab', .25) + tx(X - 1.6, y + 1.4, i, 3.9, a='end', b=0)
    for i, (nm, z) in enumerate(rows): b = W / k; s += rec(X + b * i + b * .2, Y + H - H * z / top, b * .6, H * z / top, [B5, OR, GR, YE, '#B79AE0'][i % 5]) + tx(X + b * (i + .5), Y + H + 5, nm, 3.9)
    return svg(w, h, s + ln(X, Y, X, Y + H, INK, .6) + ln(X, Y + H, X + W, Y + H, INK, .6))
def pictograph(rows, each, thing):          # rows = [(name, value)]
    s = ''
    for i, (nm, z) in enumerate(rows):
        y = i * 9; s += rec(.4, y + .4, 22, 9) + rec(22.4, y + .4, 60, 9) + tx(2, y + 6.4, nm, 4.2, a='start')
        for j in range(math.ceil(z / each)):
            x = 27.5 + j * 8
            if z - j * each >= each: s += cir(x, y + 4.9, 3.2, B5)
            else: s += f'<path d="M{x} {y + 1.7}A3.2 3.2 0 0 0 {x} {y + 8.1}Z" fill="{B5}" stroke="{INK}" stroke-width=".5"/>'
    y = len(rows) * 9 + 6; return svg(83, y + 2, s + cir(27.5, y - 1.2, 2.6, B5) + tx(32, y + .4, f'= {each} {thing}', 4.2, a='start'))
def lineplot(lab, cnt, w=80, unit='', blank=0):          # X marks over a line; blank: only the key draws them
    k = len(lab) - 1; X = lambda i: 7 + i * (w - 14) / k; top = max(cnt) * 5.6 + 2; s = ln(2, top + 2, w - 2, top + 2); fr = any('/' in str(z) for z in lab)
    for i, z in enumerate(lab):
        s += ln(X(i), top + .8, X(i), top + 3.4) + ftx(X(i), top + 9, z, 4.4)
        if not blank or S.key: s += ''.join(ln(X(i) - 1.6, top - 1 - 5.6 * j, X(i) + 1.6, top - 4.4 - 5.6 * j, RED if blank else BL, .8) + ln(X(i) + 1.6, top - 1 - 5.6 * j, X(i) - 1.6, top - 4.4 - 5.6 * j, RED if blank else BL, .8) for j in range(cnt[i]))
    h = top + (15 if fr else 11); return svg(w, h + 5, s + tx(w / 2, h + 3.4, unit, 4, b=0))
def coord(k=10, pts=(), ap=(), s=6.2, join=0, lx='x', ly='y'):          # first quadrant; ap = points only the key shows
    X, Y = lambda x: 7 + x * s, lambda y: 5 + (k - y) * s; W = k * s
    b = ''.join(ln(X(i), 5, X(i), 5 + W, '#b9c6d8', .25) + ln(7, Y(i), 7 + W, Y(i), '#b9c6d8', .25) + tx(X(i), 5 + W + 4.6, i, 3.6, b=0) + (tx(5.4, Y(i) + 1.3, i, 3.6, a='end', b=0) if i else '') for i in range(k + 1))
    b += ln(7, 2, 7, 5 + W, INK, .7) + ln(7, 5 + W, 10 + W, 5 + W, INK, .7) + tx(9.6, 3.6, ly, 4) + tx(9 + W, 3.6 + W, lx, 4)
    for x, y, t in pts: b += cir(X(x), Y(y), 1.1, BL, BL) + tx(X(x) + 2.8, Y(y) - 1.6, t, 4.6, BL)
    if S.key:
        for x, y, t in ap: b += cir(X(x), Y(y), 1.1, RED, RED) + tx(X(x) + 2.8, Y(y) - 1.6, t, 4.6, RED)
        if join: b += ''.join(ln(X(p[0]), Y(p[1]), X(q[0]), Y(q[1]), RED, .5) for p, q in zip(ap, ap[1:]))
    return svg(W + 13, W + 11, b)
def shapes(items, w=80, per=4, hit=(), g=20, names=1):          # a row of shapes; items = [(name, points or 'circle')]; hit = the ones the key circles
    if S.form: names = any(z[0] for z in items); S.hit = hit          # on a Form nobody can circle: each shape has its letter
    s = ''; h = 8 if names else 3
    for i, (nm, ps) in enumerate(items):
        x, y = i % per * g, i // per * (g + h)
        s += cir(x + g / 2, y + g / 2, g * .36, SOFT, INK, .6) if ps == 'circle' else ps(x, y) if callable(ps) else pol([(x + a * g, y + b * g) for a, b in ps])
        if names: s += tx(x + g / 2, y + g + 5, nm, 5, BL)
        if S.key and nm in hit: s += ring(x + g / 2, y + g / 2, g * .49)
    return svg(min(per, len(items)) * g + 1, math.ceil(len(items) / per) * (g + h), s, w)
TRI, TRI2, TRI3 = [(.5, .14), (.86, .84), (.14, .84)], [(.16, .2), (.84, .32), (.3, .86)], [(.18, .14), (.18, .84), (.86, .84)]
SQ, SQ2, RC, RC2 = [(.2, .2), (.8, .2), (.8, .8), (.2, .8)], [(.5, .1), (.9, .5), (.5, .9), (.1, .5)], [(.1, .3), (.9, .3), (.9, .7), (.1, .7)], [(.32, .1), (.68, .1), (.68, .9), (.32, .9)]
RH, PA, TZ, KT, QD = [(.5, .08), (.8, .5), (.5, .92), (.2, .5)], [(.3, .28), (.94, .28), (.7, .74), (.06, .74)], [(.32, .26), (.68, .26), (.92, .78), (.08, .78)], [(.5, .08), (.8, .36), (.5, .92), (.2, .36)], [(.2, .24), (.72, .12), (.9, .8), (.1, .66)]
rg = lambda k, a0=-90: [(x, y) for x, y in reg(k, .5, .5, .42, a0)]
OPEN = lambda x, y: f'<path d="M{x + 5} {y + 16.4}L{x + 3} {y + 16.4}L{x + 10} {y + 3}L{x + 17} {y + 16.4}L{x + 11} {y + 16.4}" fill="none" stroke="{INK}" stroke-width=".7"/>'
CURVY = lambda x, y: f'<path d="M{x + 10} {y + 3}L{x + 3} {y + 15}Q{x + 10} {y + 20} {x + 17} {y + 15}Z" fill="{SOFT}" stroke="{INK}" stroke-width=".6"/>'
def solid(kind, w=22, mm=None):
    st = f'stroke="{INK}" stroke-width=".7" stroke-linejoin="round"'
    b = {'cube': f'<path d="M4 11h15v15h-15zM4 11l6-6h15l-6 6M25 5v15l-6 6" fill="{SOFT}" {st}/>', 'sphere': f'<circle cx="15" cy="15" r="11" fill="{SOFT}" {st}/><path d="M4 15a11 4 0 0 0 22 0" fill="none" {st}/>',
         'cylinder': f'<path d="M6 7v17a9 3.4 0 0 0 18 0v-17" fill="{SOFT}" {st}/><ellipse cx="15" cy="7" rx="9" ry="3.4" fill="#fff" {st}/>', 'cone': f'<path d="M15 3L5 24a10 3.6 0 0 0 20 0Z" fill="{SOFT}" {st}/><path d="M5 24a10 3.6 0 0 1 20 0" fill="none" {st} stroke-dasharray="1.4 1.2"/>',
         'prism': f'<path d="M2 13h20v10h-20zM2 13l6-5h20l-6 5M28 8v10l-6 5" fill="{SOFT}" {st}/>', 'pyramid': f'<path d="M15 3L3 22l15 5zM15 3l3 24 10-8z" fill="{SOFT}" {st}/>'}[kind]
    return svg(30, 30, b, mm or w)
def cub(l, w, h, u=6, cells=1, lab=None, gap=None):          # a box l long, w deep, h tall, made of unit cubes (cells) or plain with side names
    d = u * .5; X, Y = lambda x, y: 1 + x * u + y * d, lambda z, y: 1 + (h - z) * u + (w - y) * d
    face = lambda ps, f: pol(ps, f, INK, .45); s = ''
    if cells:
        s += ''.join(face([(X(i, 0), Y(k, 0)), (X(i + 1, 0), Y(k, 0)), (X(i + 1, 0), Y(k + 1, 0)), (X(i, 0), Y(k + 1, 0))], '#DCEBFB') for i in range(l) for k in range(h))
        s += ''.join(face([(X(i, j), Y(h, j)), (X(i + 1, j), Y(h, j)), (X(i + 1, j + 1), Y(h, j + 1)), (X(i, j + 1), Y(h, j + 1))], '#F2F8FE') for i in range(l) for j in range(w))
        s += ''.join(face([(X(l, j), Y(k, j)), (X(l, j + 1), Y(k, j + 1)), (X(l, j + 1), Y(k + 1, j + 1)), (X(l, j), Y(k + 1, j))], '#BBD5F0') for j in range(w) for k in range(h))
    else: s += face([(X(0, 0), Y(0, 0)), (X(l, 0), Y(0, 0)), (X(l, 0), Y(h, 0)), (X(0, 0), Y(h, 0))], '#DCEBFB') + face([(X(0, 0), Y(h, 0)), (X(l, 0), Y(h, 0)), (X(l, w), Y(h, w)), (X(0, w), Y(h, w))], '#F2F8FE') + face([(X(l, 0), Y(0, 0)), (X(l, w), Y(0, w)), (X(l, w), Y(h, w)), (X(l, 0), Y(h, 0))], '#BBD5F0')
    W, H = 2 + l * u + w * d, 2 + h * u + w * d
    if lab: s += tx(1 + l * u / 2, H + 4, lab[0], 4.4) + tx(X(l, w / 2) + 1.6, Y(0, w / 2) + 3, lab[1], 4.4, a='start') + tx(W + 1, Y(h / 2, w), lab[2], 4.4, a='start'); W += 16; H += 6
    return svg(W, H, s)
def angle(deg, a0=0, L=34, lab='', arc=1, right=0):          # an angle to measure; a0 turns it
    r = lambda a, l: (l * math.cos(math.radians(a)), -l * math.sin(math.radians(a))); P, Q_ = r(a0, L), r(a0 + deg, L); xs, ys = [0, P[0], Q_[0]], [0, P[1], Q_[1]]; ox, oy = 4 - min(xs), 4 - min(ys)
    s = ln(ox, oy, ox + P[0], oy + P[1], INK, .8) + ln(ox, oy, ox + Q_[0], oy + Q_[1], INK, .8) + cir(ox, oy, .9, INK)
    if arc: p, q = r(a0, 7), r(a0 + deg, 7); s += f'<path d="M{ox + p[0]:.2f} {oy + p[1]:.2f}A7 7 0 {int(deg > 180)} 0 {ox + q[0]:.2f} {oy + q[1]:.2f}" fill="none" stroke="{BL}" stroke-width=".6"/>'
    if lab: m = r(a0 + deg / 2, 12); s += tx(ox + m[0], oy + m[1] + 1.5, lab, 5, BL)
    return svg(max(xs) - min(xs) + 8, max(ys) - min(ys) + 8, s)
def split(tot, part, L=34):          # an angle cut in 2 by a ray: the part is known, ? is the rest
    r = lambda a, l: (l * math.cos(math.radians(a)), -l * math.sin(math.radians(a))); ox = 4 + (max(0, -r(tot, L)[0])); oy = 4 + L
    s = ''.join(ln(ox, oy, ox + r(a, L)[0], oy + r(a, L)[1], INK, .8) for a in (0, part, tot))
    if tot == 90: s += f'<path d="M{ox + 5} {oy}v-5h-5" fill="none" stroke="{INK}" stroke-width=".5"/>'
    s += tx(ox + r(part / 2, 17)[0], oy + r(part / 2, 17)[1] + 1.6, f'{part}°', 5, BL) + tx(ox + r((part + tot) / 2, 15)[0], oy + r((part + tot) / 2, 15)[1] + 1.6, 'a', 5.4, OR); return svg(ox + L + 6, oy + 5, s)
