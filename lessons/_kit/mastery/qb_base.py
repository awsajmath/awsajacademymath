"""Mastery Practice, pictures with angles, lines and shapes (files qb_*): the drawings and what every lesson of the group shares.
Angles are drawn at their true size: degrees go counterclockwise from "right", y goes down. Plain = black on white; col = colors
for the charts, the Steps and the answer. fit() makes a drawing as big as its box allows and puts it in the middle."""
import math, random, re
from draw import *
from content import P
from column import WHO, index
from pics import art

CS = [(LB, BL), (LO, OR), ('#D6ECD0', GR), ('#E6D9FB', '#6A3FC0')]
WY = ('#FFF3B0', RE)          # the part we look for
def pt(v, r, d): return v[0] + r * math.cos(math.radians(d)), v[1] - r * math.sin(math.radians(d))
def ln(p, q, c='#111', w=2.4, dash=''): return f'<path d="M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none"{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'
def poly(P, c='#111', w=2.4, fill='none'): return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in P)}Z" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" fill="{fill}"/>'
def wedge(v, r, a, b, fill='none', c='#111', w=1.6):
    """the angle from a to b (degrees, counterclockwise): its arc, and its color"""
    p, q = pt(v, r, a), pt(v, r, b); big = 1 if b - a > 180 else 0
    if b - a >= 359.9: return f'<circle cx="{v[0]:.1f}" cy="{v[1]:.1f}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>'
    o = f'<path d="M{v[0]:.1f} {v[1]:.1f}L{p[0]:.1f} {p[1]:.1f}A{r:.1f} {r:.1f} 0 {big} 0 {q[0]:.1f} {q[1]:.1f}Z" fill="{fill}"/>' if fill != 'none' else ''
    return o + f'<path d="M{p[0]:.1f} {p[1]:.1f}A{r:.1f} {r:.1f} 0 {big} 0 {q[0]:.1f} {q[1]:.1f}" fill="none" stroke="{c}" stroke-width="{w}"/>'
def corner(v, a, z=11, c='#111', w=1.8):
    """the square mark of a right angle that starts at a"""
    p, q, r = pt(v, z, a), pt(v, z * 1.4142, a + 45), pt(v, z, a + 90); return f'<path d="M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}L{r[0]:.1f} {r[1]:.1f}" fill="none" stroke="{c}" stroke-width="{w}"/>'
def tw(s, z): return len(str(s)) * z * .56
def dotv(v, r=3.2, c='#111'): return f'<circle cx="{v[0]:.1f}" cy="{v[1]:.1f}" r="{r}" fill="{c}"/>'

class Box:
    """the points a drawing covers"""
    def __init__(s): s.x, s.y = [], []
    def add(s, *ps):
        for p in ps: s.x.append(p[0]); s.y.append(p[1])
    def text(s, p, t, z): w = tw(t, z) / 2; s.add((p[0] - w, p[1] - z * .55), (p[0] + w, p[1] + z * .55))
def fit(f, W=220, H=150, m=5, big=170, small=24):
    """f(size) gives (svg, Box) round (0, 0): the biggest size that fits, in the middle of W by H"""
    r = big
    while True:
        o, b = f(r); x0, x1, y0, y1 = min(b.x), max(b.x), min(b.y), max(b.y)
        if (x1 - x0 <= W - 2 * m and y1 - y0 <= H - 2 * m) or r <= small: break
        r -= 2
    return f'<g transform="translate({W / 2 - (x0 + x1) / 2:.1f} {H / 2 - (y0 + y1) / 2:.1f})">{o}</g>'
def put(p, t, z, c='#111', back=''):      # words with their middle at p
    return (hl(p[0] - tw(t, z) / 2 - 3, p[1] - z * .62, tw(t, z) + 6, z * 1.24, back) if back else '') + tx(round(p[0], 1), round(p[1] + z * .36, 1), t, z, c)

def lab_at(v, a, b, t, z, R):
    """where the label of the angle a to b sits: far enough out that the words fit between the 2 lines"""
    m, h = (a + b) / 2, math.radians(min(b - a, 178) / 2); w = tw(t, z)
    for d in range(12, 400, 2):
        x, y = pt((0, 0), d, m)
        inside = all(abs((math.degrees(math.atan2(-(y + sy * z * .5), x + sx * (w / 2 + 2.5))) - m + 180) % 360 - 180) < (b - a) / 2 - 1 for sx in (-1, 1) for sy in (-1, 1)) if b - a < 180 else d >= w / 2 + 12
        if inside: return pt(v, d + 1, m), d
    return pt(v, R * .7, m), R * .7

def fan(parts, labels=None, base=0, H=150, cols=None, whole='', full=False, z=15, sq=(), line=False, big=150, W=220, ends=None, dot=True, wc=None, light=()):
    """1 vertex and its angles, side by side. parts = degrees; labels = words in each angle; cols = a (fill, line) for each angle or None;
    whole = words on an outside arc; sq = the angles with a square corner; ends = the words at the end of each line; light = lines not drawn (still to draw)"""
    S = [base]
    for p in parts: S.append(S[-1] + p)
    def f(R):
        v, b, o, t = (0, 0), Box(), '', ''; b.add(v); L = labels or [''] * len(parts); arc0 = min(26, R * .3)
        for i, p in enumerate(parts):
            c = cols[i] if cols else None; mid = (S[i] + S[i + 1]) / 2; tl = L[i] if L[i] not in ('sq', '.') else ''; d = lab_at(v, S[i], S[i + 1], tl, z, R)[1] if tl else 0
            ex = max(tw(tl, z) / 2 * abs(math.cos(math.radians(mid))), z * .5 * abs(math.sin(math.radians(mid)))) + 2      # half of the words, along the line to them
            if c: ar = min(max(R * .5, d + ex + 5), R * (.66 if whole else .85)); d = max(d, min(R * .3, ar - ex - 5))
            else: ar = min(15 + 4 * (i % 2), R * .3); d = max(d, ar + ex + 3)
            q = pt(v, d, mid)
            if i in sq and p == 90: o += (wedge(v, ar, S[i], S[i + 1], c[0], 'none') if c else '') + corner(v, S[i], 13, c[1] if c else '#111')
            elif L[i] or c: o += wedge(v, ar, S[i], S[i + 1], c[0] if c else 'none', c[1] if c else '#111')
            if tl: b.text(q, tl, z); t += put(q, tl, z, c[1] if c else '#111')
            for k in range(0, int(p) + 1, 15): b.add(pt(v, ar, S[i] + k))
        for i, d in enumerate(S):
            if i in light or (full and i == len(S) - 1): continue
            e = pt(v, R, d); b.add(e); o += ln(v, e)
            if ends and ends[i]: q = pt(v, R + 10, d); b.text(q, ends[i], z); t += put(q, ends[i], z)
        if whole:
            wr = R * .8; o += wedge(v, wr, S[0], S[-1], 'none', wc or RE, 2.2); u = max(range(len(parts)), key=lambda i: parts[i]); m = (S[u] + S[u + 1]) / 2; q = pt(v, wr + 9 + tw(whole, z) / 2 * abs(math.cos(math.radians(m))) + z * .5 * abs(math.sin(math.radians(m))), m)
            b.text(q, whole, z); t += put(q, whole, z, wc or RE)
        return o + (dotv(v) if dot else '') + t, b
    return svg(H, fit(f, W, H, big=big), W)

def shape(P, labels=None, H=150, cols=None, sq=(), z=14, ends=None, extra=None, W=220, fill='#fff', sides=None, ticks=None, big=150, names=None):
    """a shape from its corners (any size, y goes up; counterclockwise), labels = words in each corner; sq = right angles; sides = words on each side;
    ticks = small lines on each side (equal sides); names = letters outside the corners; extra(points) = more lines (svg, points)"""
    x0, x1, y0, y1 = min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P); k = max(x1 - x0, y1 - y0); n = len(P)
    def f(R):
        Q = [((x - x0) / k * R, -(y - y0) / k * R) for x, y in P]; b, o, t = Box(), '', ''; b.add(*Q); done = []; g = (sum(q[0] for q in Q) / n, sum(q[1] for q in Q) / n)
        for i, v in enumerate(Q):
            a, c = Q[(i + 1) % n], Q[i - 1]; d0, d1 = math.degrees(math.atan2(-(a[1] - v[1]), a[0] - v[0])), math.degrees(math.atan2(-(c[1] - v[1]), c[0] - v[0])); ang = (d1 - d0) % 360; L = labels[i] if labels else ''; C = cols[i] if cols else None
            m = d0 + ang / 2; ex = max(tw(L, z) / 2 * abs(math.cos(math.radians(m))), z * .5 * abs(math.sin(math.radians(m)))) + 2; ar = min(19 if C else 14, max(9, R * .22))
            if i in sq: o += (wedge(v, ar + 2, d0, d0 + 90, C[0], 'none') if C else '') + corner(v, d0, 11, C[1] if C else '#111')
            elif L or C: o += wedge(v, ar, d0, d0 + ang, C[0] if C else 'none', C[1] if C else '#111')
            if L:
                r0 = max(lab_at(v, d0, d0 + ang, L, z, R)[1], ar + ex + (2 if i not in sq else 0)); q = pt(v, r0, m); w = tw(L, z) / 2; hit = lambda q: any(abs(q[0] - u[0]) < w + u[2] - 1 and abs(q[1] - u[1]) < z * .72 for u in done)
                cut = lambda q: any(abs(A_[0] + (B_[0] - A_[0]) * e / 60 - q[0]) < w + 1 and abs(A_[1] + (B_[1] - A_[1]) * e / 60 - q[1]) < z * .42 for A_, B_ in zip(Q, Q[1:] + Q[:1]) for e in range(61))
                # 2 angles close together: this one goes along its corner, clear of the other words and of every side, or stands outside its corner
                if hit(q): q = next((p for e, p in sorted(((j * 3 + abs(s) * ang / 8, pt(v, r0 + j * 3, m + s * ang / 10)) for j in range(4) for s in range(-3, 4)), key=lambda e: e[0]) if not hit(p) and not cut(p)), next((p for s in (0, 25, -25, 45, -45) for p in [pt(v, 9 + w * abs(math.cos(math.radians(m + s))) + z * .5 * abs(math.sin(math.radians(m + s))), m + 180 + s)] if not hit(p) and not cut(p)), q))
                done.append((*q, w)); b.text(q, L, z); t += put(q, L, z, C[1] if C else '#111')
            if names and names[i]: q = pt(v, 12, d0 + ang / 2 + 180); b.text(q, names[i], z); t += put(q, names[i], z)
            m = ((v[0] + a[0]) / 2, (v[1] + a[1]) / 2); h = math.dist(a, v) or 1; nx, ny = -(a[1] - v[1]) / h, (a[0] - v[0]) / h      # outward
            if sides and sides[i]: w = tw(sides[i], z) / 2; q = (m[0] + nx * (7 + w * abs(nx) + z * .5 * abs(ny)), m[1] + ny * (7 + w * abs(nx) + z * .5 * abs(ny))); b.text(q, sides[i], z); t += put(q, sides[i], z)
            for j in range(ticks[i] if ticks else 0): s = (j - (ticks[i] - 1) / 2) * 4.5; e = (m[0] + (a[0] - v[0]) / h * s, m[1] + (a[1] - v[1]) / h * s); t += ln((e[0] - nx * 5.5, e[1] - ny * 5.5), (e[0] + nx * 5.5, e[1] + ny * 5.5), '#111', 2)
        if extra: e, ps = extra(Q); b.add(*ps); t += e
        return poly(Q, fill=fill) + o + t, b
    return svg(H, fit(f, W, H, big=big), W)
def tri(A, B, w=100):
    """a triangle with the angles A (left end of the base) and B (right end)"""
    C = 180 - A - B; h = w * math.sin(math.radians(B)) / math.sin(math.radians(C)); return [(0, 0), (w, 0), (h * math.cos(math.radians(A)), h * math.sin(math.radians(A)))]
def turnP(P, d): return [(x * math.cos(math.radians(d)) - y * math.sin(math.radians(d)), x * math.sin(math.radians(d)) + y * math.cos(math.radians(d))) for x, y in P]
def flipP(P): return [(-x, y) for x, y in P][::-1]
def by_angles(A, sides, d=0):
    """the corners of a shape from its angles and all its sides but the last 2 (these close it)"""
    p, n, Q = (0, 0), len(A), [(0, 0)]; h = d
    for i in range(n - 2): p = (p[0] + sides[i] * math.cos(math.radians(h)), p[1] + sides[i] * math.sin(math.radians(h))); Q.append(p); h += 180 - A[(i + 1) % n]
    # the last corner: from p along h, and from the first corner along d + A[0]
    a, b = math.radians(h), math.radians(d + A[0]); D = math.cos(a) * math.sin(b) - math.sin(a) * math.cos(b)
    if abs(D) < 1e-6: return None
    t = ((0 - p[0]) * math.sin(b) - (0 - p[1]) * math.cos(b)) / D; q = (p[0] + t * math.cos(a), p[1] + t * math.sin(a)); u = q[0] * math.cos(b) + q[1] * math.sin(b)
    return Q + [q] if t > 0 and u > 0 else None

def inner(v): return re.sub(r'^<svg[^>]*>|</svg>$', '', v)
def under(v, *rows, z=19):
    """a picture with lines of words under it"""
    h = int(re.search(r'viewBox="0 0 \d+ (\d+)"', v)[1]); n = len(rows); return svg(h + n * 27, inner(v) + f'<g transform="translate(0 {h - 2})">' + inner(boxed(rows, n * 27, z)) + '</g>')
def side_by(pics, H=150, W=220, names=None, z=16):
    """some pictures next to each other, each one drawn for its own part of the width; names under them"""
    n = len(pics); w = W / n; return svg(H + (22 if names else 0), ''.join(f'<g transform="translate({w * i:.1f} 0)">{inner(v)}</g>' for i, v in enumerate(pics)) + (''.join(tx(round(w * (i + .5), 1), H + 15, t, z) for i, t in enumerate(names)) if names else ''), W)
def boxed(rows, h=150, z=20, W=220):
    """lines of a sum in the middle; {y:...} on yellow, {b: {o: {r: {g: in color"""
    n = len(rows); g = min(z * 1.75, (h - 8) / n); y = h / 2 - g * (n - 1) / 2; o = ''
    for i, r in enumerate(rows):
        s = min(z, (W - 16) / max(1, tw(plain(r), 1))); m = re.fullmatch(r'\{y:(.*)\}', r); L = m[1] if m else r; w = tw(plain(L), s)
        if m: o += hl(W / 2 - w / 2 - 8, y + g * i - s * .72, w + 16, s * 1.44)
        sp = re.sub(r'\{([borg]):([^{}]*)\}', lambda q: f'<tspan fill="{dict(b=BL, o=OR, r=RE, g=GR)[q[1]]}">{q[2]}</tspan>', L); o += tx(W / 2, round(y + g * i + s * .36, 1), sp, round(s, 1))
    return svg(h, o, W)

def mk(q, how, ans, short, tools, say, cv, a='', key='', fig=None, s=None, done=0, big=False, pic='', story=True, did=''):
    """a problem with its pictures. s = the words the tools read;
    did = the picture with step 1 done on it (when step 1 is ticked)"""
    says = lambda h: re.search(r'(^|[^\d.,/|] ?)' + re.escape(short) + r'(?![\d/]|[.,]\d)', ' ' + re.sub(r'\[\[(?:w\|)?|\]\]', '', ' | '.join(h)))      # the test's own rule: the Steps end on the answer
    how = list(how)
    if not says(how) and how[-1].endswith(f'[[{short[:-1]}]]') and short[-1] == '°': how[-1] = how[-1][:-2] + '°]]'
    if not says(how): how = how + [f'So [[w|{short}]]'] if len(how) < 3 else how[:-1] + [how[-1] + f'. So [[w|{short}]]']
    assert says(how), (q, short, how)
    p = P(q, how, ans, tools, say, cv, q=story, done=done, pic=pic); p['fig'] = list(fig or (a, key)); assert p['fig'][0] and p['fig'][1], q
    p['sum'] = [s or q, short, ('So the' if short in ('Yes', 'No') and any(t['k'] in ('turns', 'angle') for t in tools) else 'The') + f' answer is {short}.']; return art(p, done and did or a, key, short, big)
def fin(p, t):
    """the tools' closing sentence, when their own plan says the answer too early"""
    p['sum'][2] = t; return p
def bar(whole, parts): return dict(k='barmodel', mode='partwhole', whole=whole, parts=parts)
def share(t, n): return dict(k='barmodel', mode='share', total=t, groups=n, each='?', answer=t // n)
def col(op, a, b): return dict(k='column', op=op, a=a, b=b, mode='steps')

def uniq(used, f, n=4000):
    for _ in range(n):
        x = f()
        if x is None: continue
        k = x if isinstance(x, (str, int)) else repr(x)
        if k not in used: used.add(k); return x
    raise AssertionError('no more numbers')
def build(slug, types, exit, I=None):
    I = I or index(); g = 'K' if slug[0] == 'k' else slug[1]; i = I[slug]
    Q = [re.sub(r'\W', '', p['prompt'] + str(p.get('art', '')) + p['ans']) for t in types for p in t['finish'] + t['own']] + [re.sub(r'\W', '', p['prompt'] + str(p.get('art', '')) + p['ans']) for p in exit]
    assert len(set(Q)) == len(Q), f'{slug}: the same problem 2 times'
    return dict(grade=g, cls='gk' if g == 'K' else 'g' + g, std=i['ccss'].replace(', ', ' · '), title=i['title'], types=types, exit=exit)
def ty(name, ch, finish, own): return dict(name=name, chart=ch, finish=finish, own=own)
def lessons(): return {}          # drawings only

def an(w): return ('an ' if w[0] in 'aeiou' else 'a ') + w
def kind(d): return 'acute' if d < 90 else 'right' if d == 90 else 'obtuse' if d < 180 else 'reflex'
def one(d, base=0, lab='', col=False, H=150, W=220, big=150, light=(), ar=True, c=None, z=15):
    """1 angle: 2 lines from a dot"""
    return fan([d], [('sq' if d == 90 and not lab and col else lab or '.') if ar else ''], base, H, [c or CS[0]] if col else None, sq=[0] if d == 90 and not lab and ar and col else (), W=W, big=big, light=light, z=z)
def arm(base=0, d=60, H=150, W=220, big=150): return one(d, base, H=H, W=W, big=big, light=[1], ar=False)
def many(A, H=120, col=(), light=(), names='ABCD', gap=4, dots=True):
    """angles next to each other (degrees, start, length 0 to 1), all with the same length of line"""
    n = len(A); w = 220 / n
    def f(i, R):
        d, b, k = A[i]; bx, v = Box(), (0, 0); bx.add(v); o = ''; r = R * k; ar = min(R * .33, r * .7, 15 if d != 90 or i not in col else 11)
        if i not in light: o += wedge(v, r * .45, b, b + d, CS[i][0], CS[i][1]) if i in col else ''; o += corner(v, b, ar) if d == 90 and i in col else wedge(v, ar, b, b + d) if i not in col else ''
        for x in (b, b + d): bx.add(pt(v, r, x)); o += ln(v, pt(v, r, x)) if x == b or i not in light else ''
        for x in range(b, b + int(d), 15): bx.add(pt(v, ar, x))
        return o + dotv(v, 2.8), bx
    R = 130
    while any(max(b.x) - min(b.x) > w - 2 * gap or max(b.y) - min(b.y) > H - 8 for b in (f(i, R)[1] for i in range(n))): R -= 2
    return side_by([svg(H, fit(lambda _: f(i, R), w, H, m=0), w) for i in range(n)], H, names=names[:n])

GR0 = '#BDBDBD'
class Grid:
    """squares or dots to draw on: c by r squares, points count from the bottom left"""
    def __init__(s, c, r, dots=False, H=150, W=220, u=None): s.c, s.r, s.dots, s.H, s.W = c, r, dots, H, W; s.u = u or min((W - 12) / c, (H - 12) / r); s.x0, s.y0 = (W - c * s.u) / 2, (H + r * s.u) / 2
    def at(s, x, y): return s.x0 + x * s.u, s.y0 - y * s.u
    def bg(s):
        if s.dots: return ''.join(dotv(s.at(i, j), 2, '#444') for i in range(s.c + 1) for j in range(s.r + 1))
        return ''.join(ln(s.at(i, 0), s.at(i, s.r), GR0, 1) for i in range(s.c + 1)) + ''.join(ln(s.at(0, j), s.at(s.c, j), GR0, 1) for j in range(s.r + 1))
    def poly(s, P, c='#111', fill='none', w=2.8): return poly([s.at(*p) for p in P], c, w, fill)
    def line(s, p, q, c='#111', w=2.8, dash=''): return ln(s.at(*p), s.at(*q), c, w, dash)
    def svg(s, *o): return svg(s.H, s.bg() + ''.join(o), s.W)
