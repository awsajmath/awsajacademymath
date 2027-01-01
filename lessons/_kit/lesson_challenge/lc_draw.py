"""Pictures of the challenge problems (Tim, 25 Dec): one empty picture for the student, and the marks that finish it.

A problem's `draw` names a ready-made kind (boxes, tenframe, grid, dots, line, axes, clock, cards, blank) or holds the words of
a picture made by hand ("pic"). pics/<file>.py holds the hand-made pictures and the marks that finish the others:

    P['g4-angles.y'] = lambda: (S(640, 300, line(20, 200, 620, 200), ...), [['ring', 10, 20, 80, 60], ...])   # picture + marks
    P['g3-area.e'] = lambda: rects([(1, 1, 4, 3)])                                                      # marks only (ready-made kind)

Marks are drawn on the empty picture, in its own units, by Show answer (player/showpic.js) and by the last step of the Steps
(cpa_types.js, kind "own"). Only the marks both know:
    ['ring', x, y, w, h, c]  ['oval', x, y, w, h, c]  ['line', x1, y1, x2, y2, c]  ['arrow', x1, y1, x2, y2, c]  ['x', x, y, w, h]
    ['path', d, c] (a line)  ['paint', d, c] (a shape filled with color)  ['fill', x, y, w, h, c] (see-through)  ['dot', x, y, c]
    ['t', x, y, words, c, size]  (x, y is the middle of the words)       c: r red, b blue, g green, y yellow, o orange, p purple, k black
Everything is 640 wide, so that pictures, words and marks have one size on every slide."""
import html as H, math, re

INK, CARD, BLUE = '#222', '#fdf3d0', '#1f5fbf'
FONT = 'font-family="Andika, sans-serif"'
W = 640


def n(v): return ('%.2f' % v).rstrip('0').rstrip('.')
def rect(x, y, w, h, fill='white', stroke=INK, sw=3, rx=0, dash=''):
    return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"' + (f' rx="{n(rx)}"' if rx else '') + f' fill="{fill}" stroke="{stroke}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def circ(x, y, r, fill='white', stroke=INK, sw=2.5): return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def oval(x, y, rx, ry, fill='white', stroke=INK, sw=2.5): return f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(rx)}" ry="{n(ry)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def line(x1, y1, x2, y2, stroke=INK, sw=3, dash=''): return f'<line x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def poly(pts, fill='white', stroke=INK, sw=3): return f'<polygon points="{" ".join(n(x) + "," + n(y) for x, y in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
def path(d, fill='none', stroke=INK, sw=3, dash=''): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'


def text(x, y, s, size=28, fill=INK, bold=False, anchor='middle'):
    """words with their MIDDLE at y (a fraction "3/4" is stacked)"""
    s = str(s); m = re.fullmatch(r'(?:(\d+) )?(\d+|\?)/(\d+|\?)', s); b = ' font-weight="700"' if bold else ''
    T = lambda x, y, s, z, a='middle': f'<text x="{n(x)}" y="{n(y + z * .36)}" {FONT} font-size="{n(z)}"{b} fill="{fill}" text-anchor="{a}">{H.escape(s, quote=False)}</text>'
    if not m: return T(x, y, s, size, anchor)
    w, a, d = m.groups(); z = size * .8; k = max(len(a), len(d)) * z * .6 + 6; ww = len(w) * size * .62 + 4 if w else 0
    x0 = x - (k + ww) / 2 if anchor == 'middle' else x if anchor == 'start' else x - k - ww; c = x0 + ww + k / 2
    return (T(x0 + ww / 2 - 2, y, w, size) if w else '') + T(c, y - z * .62, a, z) + line(c - k / 2, y, c + k / 2, y, fill, 2.4) + T(c, y + z * .66, d, z)


def put(svg, x, y, w=None, h=None):
    """a picture made by another helper (def files, svg.py) put into this one at x, y, w wide or h high: no svg inside an svg (it prints cut)"""
    import render_sheet2 as R2
    m = re.search(r'viewBox="([-\d.]+) ([-\d.]+) ([\d.]+) ([\d.]+)"', svg); a, b, vw, vh = map(float, m.groups())
    k = min(q for q in (w / vw if w else None, h / vh if h else None) if q)
    inner = R2.flatten_svgs(svg); inner = re.sub(r'^\s*<svg[^>]*>|</svg>\s*$', '', inner)
    return f'<g transform="translate({n(x - a * k)} {n(y - b * k)}) scale({k:.4f})">{inner}</g>'


def S(w, h, *parts):
    """the picture. w is 640 (a narrow one may be less)"""
    return f'<svg data-write="1" viewBox="0 0 {n(w)} {n(h)}" xmlns="http://www.w3.org/2000/svg" style="max-width:100%">{"".join(parts)}</svg>'


# ---------- places on the ready-made pictures, for their marks ----------
class Grid:
    """squares to draw on: at(i, j) = the crossing i squares across, j down"""
    def __init__(s, c, r): s.c, s.r = c, r; s.u = min(628 / c, 330 / r); s.x = (W - s.u * c) / 2; s.w, s.h = W, s.u * r + 6
    def at(s, i, j): return s.x + s.u * i, 3 + s.u * j
    def svg(s):
        L = [line(*s.at(i, 0), *s.at(i, s.r), '#8a93a0', 1.6) for i in range(s.c + 1)] + [line(*s.at(0, j), *s.at(s.c, j), '#8a93a0', 1.6) for j in range(s.r + 1)]
        return S(s.w, s.h, *L)
    def rect(s, i, j, w, h, c='r', label=None):
        """a rectangle w by h squares with its top left corner at i, j"""
        x, y = s.at(i, j); M = [['fill', x, y, s.u * w, s.u * h, 'y'], ['path', f'M{n(x)} {n(y)}h{n(s.u * w)}v{n(s.u * h)}h{n(-s.u * w)}z', c]]
        return M + ([['t', x + s.u * w / 2, y + s.u * h / 2, label, 'k', 26]] if label else [])
    def shape(s, pts, c='r', close=True):
        """a shape (or a path) through crossings"""
        return [['path', 'M' + 'L'.join(' '.join(map(n, s.at(*p))) for p in pts) + ('z' if close else ''), c]]


class Dots(Grid):
    """dot paper: at(i, j) = dot i across, j down (0 is the first)"""
    def __init__(s, c, r): s.c, s.r = c, r; s.u = min(600 / (c - 1), 320 / (r - 1)); s.x = (W - s.u * (c - 1)) / 2; s.w, s.h = W, s.u * (r - 1) + 28
    def at(s, i, j): return s.x + s.u * i, 14 + s.u * j
    def svg(s): return S(s.w, s.h, *[f'<circle cx="{n(x)}" cy="{n(y)}" r="5" fill="#444"/>' for i in range(s.c) for j in range(s.r) for x, y in [s.at(i, j)]])


class Line:
    """a number line lo to hi, marks every step: at(v) = its x; Y = the height of the line. Room for jumps over it."""
    def __init__(s, lo, hi, step=1, labels=None, top=70, u=''): s.lo, s.hi, s.st, s.lab, s.Y, s.u = lo, hi, step, labels, top, u; s.pad = 34; s.w, s.h = W, top + 62
    def at(s, v): return s.pad + (W - 2 * s.pad) * (v - s.lo) / (s.hi - s.lo)
    def fmt(s, v):
        dp = max(len(str(q).split('.')[1]) if '.' in str(q) else 0 for q in (s.lo, s.st)); return f'{v:,.{dp}f}'.replace('-', '−')
    def svg(s):
        k = round((s.hi - s.lo) / s.st); V = [s.lo + s.st * i for i in range(k + 1)]; gap = (W - 2 * s.pad) / k; w = max(len(s.fmt(v)) for v in V)
        ev = next(e for e in (1, 2, 5, 10, 20, 50, k) if gap * e >= w * 24 * .56 + 9 or e >= k) if s.lab is None else 0
        size = 24 if ev != 1 or gap >= w * 26 * .6 + 9 else 22; o = [line(8, s.Y, W - 8, s.Y, INK, 3.5)]
        for i, v in enumerate(V):
            big = i % ev == 0 if ev else any(abs(v - q) < 1e-9 for q in s.lab); x = s.at(v)
            o.append(line(x, s.Y - (13 if big else 9), x, s.Y + (13 if big else 9), INK, 3 if big else 2)); o.append(text(x, s.Y + 36, s.fmt(v) + s.u, size) if big else '')
        return S(s.w, s.h, *o)
    def jump(s, a, b, label='', c='r'):
        """a jump from a to b with its words on top"""
        x, y = s.at(a), s.at(b); h = min(s.Y - 34, 16 + abs(y - x) * .28); t = s.Y - 4; m = (x + y) / 2
        return [['path', f'M{n(x)} {n(t)}Q{n(m)} {n(t - 2 * h + 8)} {n(y)} {n(t)}M{n(y - (9 if y > x else -9))} {n(t - 13)}L{n(y)} {n(t)}L{n(y - (16 if y > x else -16))} {n(t - 2)}', c]] + ([['t', m, t - h - 12, label, c, 24]] if label else [])
    def dot(s, v, c='r'): return [['dot', s.at(v), s.Y, c]]
    def arrow(s, v, c='r', label=''): return [['arrow', s.at(v), s.Y - 58, s.at(v), s.Y - 12, c]] + ([['t', s.at(v), s.Y - 72, label, c, 24]] if label else [])
    def ring(s, v, c='r', w=46): return [['ring', s.at(v) - w / 2, s.Y + 18, w, 36, c]]
    def part(s, a, b, c='r'): return [['line', s.at(a), s.Y, s.at(b), s.Y, c]]


class Axes:
    """the first quadrant, 0 to x and 0 to y: at(x, y) = the point"""
    def __init__(s, x, y, step=1): s.x, s.y, s.st = x, y, step; s.k = min(560 / x, 360 / y); s.ox = (W - s.k * x) / 2 + 10; s.w, s.h = W, s.k * y + 72
    def at(s, a, b): return s.ox + s.k * a, 32 + s.k * (s.y - b)
    def svg(s):
        o = [line(*s.at(i, 0), *s.at(i, s.y), '#b9c0ca', 1.5) for i in range(0, s.x + 1, s.st)] + [line(*s.at(0, j), *s.at(s.x, j), '#b9c0ca', 1.5) for j in range(0, s.y + 1, s.st)]
        o += [line(*s.at(0, 0), s.at(s.x, 0)[0] + 12, s.at(0, 0)[1], INK, 3.5), line(*s.at(0, 0), s.at(0, 0)[0], 18, INK, 3.5)]
        o += [text(s.at(i, 0)[0], s.at(0, 0)[1] + 20, i, 21) for i in range(s.st, s.x + 1, s.st)] + [text(s.at(0, 0)[0] - 18, s.at(0, j)[1], j, 21) for j in range(s.st, s.y + 1, s.st)]
        return S(s.w, s.h, *o, text(s.at(0, 0)[0] - 16, s.at(0, 0)[1] + 18, 0, 21), text(s.at(s.x, 0)[0] + 24, s.at(0, 0)[1], 'x', 23, bold=True), text(s.at(0, 0)[0], 9, 'y', 23, bold=True))
    def dot(s, a, b, label=None, c='r'): x, y = s.at(a, b); return [['dot', x, y, c]] + ([['t', x + 22, y - 16, label, c, 22]] if label else [])
    def shape(s, pts, c='b', close=True): return [['path', 'M' + 'L'.join(' '.join(map(n, s.at(*p))) for p in pts) + ('z' if close else ''), c]]


class Blank:
    """k empty boxes to draw in, side by side: box(i) = x, y, w, h (0 is the first)"""
    def __init__(s, k, h=None): s.k = k; s.w, s.h = W, h or (250 if k == 1 else 230 if k == 2 else 200)
    def box(s, i): w = (W - 6 - 18 * (s.k - 1)) / s.k; w = min(w, 460); x0 = (W - w * s.k - 18 * (s.k - 1)) / 2; return x0 + i * (w + 18), 3, w, s.h - 6
    def svg(s): return S(s.w, s.h, *[rect(*s.box(i), rx=16) for i in range(s.k)])
    def dots(s, i, k, per=5, c='r', r=None):
        """k dots in rows of `per` in box i"""
        x, y, w, h = s.box(i); rows = -(-k // per); p = min((w - 16) / per, (h - 16) / rows, 52); r = r or p * .36; x0 = x + w / 2 - p * (min(k, per) - 1) / 2; y0 = y + h / 2 - p * (rows - 1) / 2
        return [disc(x0 + p * (j % per), y0 + p * (j // per), r, c) for j in range(k)]
    def groups(s, i, g, each, c='r'):
        """g rings with `each` dots in each, in box i"""
        x, y, w, h = s.box(i); per = min(g, max(1, round(math.sqrt(g * w / h)))); rows = -(-g // per); cw, ch = w / per, h / rows; M = []
        for q in range(g):
            cx, cy = x + cw * (q % per + .5), y + ch * (q // per + .5); R = min(cw, ch) / 2 - 6; M.append(['oval', cx - R, cy - R, 2 * R, 2 * R, 'b']); cols = math.ceil(math.sqrt(each)); rr = -(-each // cols); p = 1.35 * R / max(cols, rr)
            M += [disc(cx + p * (j % cols - (min(each, cols) - 1) / 2), cy + p * (j // cols - (rr - 1) / 2), p * .34, c) for j in range(each)]
        return M
    def array(s, i, r, c, col='r'): return s.dots(i, r * c, per=c, c=col)
    def words(s, i, t, c='r', size=34): x, y, w, h = s.box(i); return [['t', x + w / 2, y + h / 2, t, c, size]]


class Clock:
    """k clocks with no hands (hours 1 to 12, a mark for each minute): hands(i, hour, minute) = the marks"""
    def __init__(s, k): s.k = k; s.R = 130 if k <= 2 else 100; s.w, s.h = W, 2 * s.R + 8
    def mid(s, i): return W / 2 + (i - (s.k - 1) / 2) * (2 * s.R + (36 if s.k == 2 else 8)), s.R + 4
    def svg(s):
        o = []
        for i in range(s.k):
            x, y = s.mid(i); P = lambda a, r: (x + r * math.sin(a), y - r * math.cos(a)); o.append(circ(x, y, s.R, sw=4))
            for m in range(60): a = m * math.pi / 30; o.append(line(*P(a, s.R - (12 if m % 5 == 0 else 6)), *P(a, s.R - 2), INK, 3 if m % 5 == 0 else 1.4))
            o += [text(*P(h * math.pi / 6, s.R - 28), h, s.R * .2, bold=True) for h in range(1, 13)] + [f'<circle cx="{n(x)}" cy="{n(y)}" r="6" fill="{INK}"/>']
        return S(s.w, s.h, *o)
    def hands(s, i, h, m):
        x, y = s.mid(i); a, b = (h % 12 + m / 60) * math.pi / 6, m * math.pi / 30
        return [['line', x, y, x + s.R * .5 * math.sin(a), y - s.R * .5 * math.cos(a), 'b'], ['line', x, y, x + s.R * .78 * math.sin(b), y - s.R * .78 * math.cos(b), 'r']]


class Tens:
    """k ten frames (5 across, 2 down): at(i) = the middle of space i (0 to 9, then the next frame)"""
    def __init__(s, k=1): s.k = k; s.u = 84 if k == 1 else 60; s.w, s.h = W, 2 * s.u + 8
    def at(s, i): f, j = divmod(i, 10); w = s.u * 5; x0 = (W - w * s.k - 24 * (s.k - 1)) / 2 + f * (w + 24); return x0 + s.u * (j % 5 + .5), 4 + s.u * (j // 5 + .5)
    def svg(s): return S(s.w, s.h, *[rect(s.at(i)[0] - s.u / 2, s.at(i)[1] - s.u / 2, s.u, s.u) for i in range(10 * s.k)])
    def fill(s, *ns):
        """counters: ns red, then ns yellow"""
        out, i = [], 0
        for q, c in zip(ns, 'ryb'):
            for _ in range(q): out.append(disc(*s.at(i), s.u * .36, c)); i += 1
        return out


class Boxes:
    """boxes with a name under each: dots(i, k) = k dots in box i"""
    def __init__(s, names): s.names = names; s.w, s.h = W, 236; s.b = Blank(len(names), 186)
    def svg(s): return S(s.w, s.h, *[rect(*s.b.box(i), rx=16) for i in range(len(s.names))], *[text(s.b.box(i)[0] + s.b.box(i)[2] / 2, 212, t, min(30, s.b.box(i)[2] / max(1, len(str(t))) / .58)) for i, t in enumerate(s.names)])
    def dots(s, i, k, c='r'): return s.b.dots(i, k, per=5 if k > 6 else 3, c=c)


def card_places(a):
    """x, y, w, h of each card"""
    w = max([64] + [sum(21 if c.isdigit() else 10 if c in ' .,' else 20.5 for c in str(x)) + (24 if str(x).isdigit() else 34) for x in a]); per = max(1, int(W // (w + 14))); rows = -(-len(a) // per); per = -(-len(a) // rows); o = []
    for i in range(len(a)): r, c = divmod(i, per); m = min(per, len(a) - r * per); o.append(((W - m * w - 14 * (m - 1)) / 2 + c * (w + 14), 3 + r * 96, w, 82))
    return o


def cards(a):
    """number (or word) cards to choose from"""
    P = card_places(a); o = []
    for x, (x0, y, w, h) in zip(a, P): o += [rect(x0, y, w, h, CARD, sw=3, rx=10), text(x0 + w / 2, y + 41, x, 36)]
    return S(W, P[-1][1] + 85, *o)


def pick(a, *right, c='r'):
    """marks: a ring round each right card"""
    P = card_places(a); return [['ring', x - 2, y - 2, w + 4, h + 4, c] for t in right for v, (x, y, w, h) in zip(a, P) if str(v) == str(t)]


def color(a, *right, c='y'):
    """marks: the right cards colored in"""
    P = card_places(a); return [m for t in right for v, (x, y, w, h) in zip(a, P) if str(v) == str(t) for m in (['paint', f'M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z', c], ['t', x + w / 2, y + 41, t, 'k', 36])]


def cards_and(a, o, gap=14):
    """cards on top and a ready-made picture (Blank(1), Grid(12, 6) ...) under them. Returns (svg, dy): add dy to every y of its marks: down(marks, dy)"""
    c = cards(a); h = float(re.search(r'viewBox="0 0 [\d.]+ ([\d.]+)"', c)[1]); i = lambda s: re.sub(r'^<svg[^>]*>|</svg>$', '', s)
    return S(W, h + gap + o.h, i(c), f'<g transform="translate(0 {n(h + gap)})">{i(o.svg())}</g>'), h + gap


def down(M, dy):
    """marks moved down by dy (relative path letters stay)"""
    def d(p): return re.sub(r'([MLHVQTC])([^A-Za-z]*)', lambda m: m[1] + (m[2] if m[1] == 'H' else ' '.join(n(float(v) + dy) if (m[1] == 'V' or i % 2) else v for i, v in enumerate(re.findall(r'-?[\d.]+', m[2])))), p)
    out = []
    for q in M:
        q = list(q)
        if q[0] in ('path', 'paint'): q[1] = d(q[1])
        else:
            q[2] += dy
            if q[0] in ('line', 'arrow'): q[4] += dy
        out.append(q)
    return out


def disc(x, y, r, c='r'):
    """a colored dot of any size, as a mark"""
    return ['paint', f'M{n(x - r)} {n(y)}a{n(r)} {n(r)} 0 1 0 {n(2 * r)} 0a{n(r)} {n(r)} 0 1 0 {n(-2 * r)} 0z', c]


KIND = {'boxes': lambda v: Boxes(v), 'tenframe': lambda v: Tens(v), 'grid': lambda v: Grid(*v), 'dots': lambda v: Dots(*v), 'line': lambda v: Line(*v),
        'axes': lambda v: Axes(*v), 'clock': lambda v: Clock(v), 'blank': lambda v: Blank(v)}


def ready(d):
    """the object of a ready-made kind, or None"""
    k = next((x for x in d if x in KIND), None); return KIND[k](d[k]) if k else None


def picture(key, d, P):
    """(empty picture or None, marks) of problem `key` ("<slug>.y") whose `draw` is d"""
    got = P[key]() if key in P else None
    if isinstance(got, tuple): return got
    if not d: return None, got or []
    if 'cards' in d: return cards(d['cards']), got or []
    o = ready(d)
    if o is None: raise KeyError(f'{key}: no picture yet: {d}')
    if got is None and 'fill' in d:
        got = o.fill(*d['fill']) if 'tenframe' in d else sum((o.dots(i, k, 'ryb'[i % 3]) for i, k in enumerate(d['fill']) if k), [])
    return o.svg(), got or []


def load():
    """every hand-made picture: {key: function}"""
    import glob, os, importlib.util
    P = {}
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pics', '*.py')), key=lambda f: (f.endswith('redo.py'), f)):       # redo.py last
        s = importlib.util.spec_from_file_location('lc_' + os.path.basename(f)[:-3].replace('-', '_'), f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
        two = set(P) & set(m.P); assert not two or f.endswith('redo.py'), f'{f}: twice: {two}'; P.update(m.P)
    return P
