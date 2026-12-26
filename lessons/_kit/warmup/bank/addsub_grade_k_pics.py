"""Kindergarten pictures for the warm-up and homework banks (addsub_grade_k, muldiv_grade_k, fdp_grade_k,
geometry_grade_k). Our own drawings: objects in rows (crossed out when taken away), two groups, a cup hiding a part,
a 0 to 10 number line with jumps, a part-whole model, a sum written in a column, two rows lined up, a list of bonds,
five frames, shapes cut into parts, a row for ordinal numbers, a track for forward and backward, a shape pattern.

Kindergarten children barely read, so the picture carries the numbers. Every counted thing carries a data mark
(data-o on an object, data-x="1" when crossed out, data-grp on a group, data-jump on a jump, data-whole / data-part on
a part-whole model ...) so solve() counts what the picture really shows. Each drawing sets data-minh on its <svg>: the
smallest print height in mm at which its objects are still about 5 mm across and its labels 3.5 mm high.
"""
import math
import re
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import jump_heads  # noqa: E402

from . import fdp_draw as FD
from . import muldiv_pics as MP

FONT = 'font-family="Andika, sans-serif"'
INK, BLUE, ORANGE, RED, YEL = '#222', '#1F4E8C', '#D9731A', '#d62828', '#f2c300'
COL = {'red': RED, 'yellow': YEL, 'blue': '#2f6fd1', 'green': '#3f9a4a'}
KINDS = ['apple', 'star', 'cookie', 'date', 'banana']
NOUN = {'apple': ('apple', 'apples'), 'star': ('star', 'stars'), 'cookie': ('cookie', 'cookies'), 'date': ('date', 'dates'),
        'banana': ('banana', 'bananas'), 'counter': ('counter', 'counters'), 'red': ('red counter', 'red counters'),
        'yellow': ('yellow counter', 'yellow counters'), 'blue': ('blue counter', 'blue counters')}


def svg(w, h, body, minh=16):
    w, h = round(w), round(h)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" data-minh="{int(math.ceil(minh))}">'
            f'{body}</svg>')


def need(h, small, mm):
    """mm of print height so that `small` drawing units (in a drawing h high) are at least `mm` mm."""
    return max(16, mm * h / small)


def text(x, y, t, fs=26, fill=INK, bold=True, anchor='middle', extra=''):
    return (f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{fs}"{" font-weight=\"700\"" if bold else ""} fill="{fill}" '
            f'text-anchor="{anchor}"{extra}>{t}</text>')


def cross(cx, cy, m):
    return (f'<line x1="{cx - m:.1f}" y1="{cy - m:.1f}" x2="{cx + m:.1f}" y2="{cy + m:.1f}" stroke="#111" stroke-width="3.6"/>'
            f'<line x1="{cx - m:.1f}" y1="{cy + m:.1f}" x2="{cx + m:.1f}" y2="{cy - m:.1f}" stroke="#111" stroke-width="3.6"/>')


def one(kind, cx, cy, s, crossed=False, tag=''):
    """one object, about s across, centered on (cx, cy): a fruit or star, or a counter in a color."""
    if kind in COL: inner = MP._counter(cx, cy, s, COL[kind])
    elif kind == 'counter': inner = MP._counter(cx, cy, s, RED)
    else: inner = re.sub(r'^<g data-obj="1">|</g>$', '', FD.obj(kind, cx, cy, s))
    x = ' data-x="1"' if crossed else ''
    return f'<g data-o="{kind}"{x}{tag}>{inner}{cross(cx, cy, s * .42) if crossed else ""}</g>'


def count(s, kind=None, crossed=None):
    """objects in a picture (of one kind), all, or only those crossed out (crossed=True) or not (crossed=False)."""
    out = 0
    for m in re.finditer(r'<g data-o="([^"]+)"([^>]*)>', s or ''):
        if kind and m.group(1) != kind: continue
        x = 'data-x="1"' in m.group(2)
        if crossed is None or crossed == x: out += 1
    return out


def minh(s):
    m = re.search(r'data-minh="(\d+)"', s or '')
    return int(m.group(1)) if m else 16


# ---------------------------------------------------------------- objects
def row(n, kind='apple', crossed=0, s=50, per=5):
    """n objects in rows of `per` (5: a row of 5 reads at a glance); the last `crossed` crossed out."""
    per = min(per, max(n, 1))
    p = s * 1.18
    rows = -(-n // per)
    b = ''.join(one(kind, 6 + p / 2 + (i % per) * p, 6 + p / 2 + (i // per) * p, s, i >= n - crossed) for i in range(n))
    H = 12 + rows * p
    return svg(12 + per * p, H, b, need(H, s, 5))


def row_mixed(kinds, s=48, per=5):
    """objects of the given kinds (colors), in order, in rows of `per`."""
    n = len(kinds)
    per = min(per, n)
    p = s * 1.18
    rows = -(-n // per)
    b = ''.join(one(k, 6 + p / 2 + (i % per) * p, 6 + p / 2 + (i // per) * p, s) for i, k in enumerate(kinds))
    H = 12 + rows * p
    return svg(12 + per * p, H, b, need(H, s, 5))


def groups2(a, b, ka='apple', kb='apple', s=46, plus=False, labels=None):
    """two groups side by side, each in a dashed box (data-grp 0 and 1); `plus` puts + between them (add more)."""
    def blk(n, k, x0, gi):
        per = 3 if n > 4 else 2 if n > 1 else 1
        if n > 6: per = 4 if n <= 8 else 5
        rows = max(1, -(-n // per))
        p = s * 1.15
        w, h = per * p + 16, rows * p + 16
        body = f'<rect x="{x0:.1f}" y="4" width="{w:.1f}" height="{h:.1f}" rx="14" fill="#f7f9fc" stroke="#8a8a8a" stroke-width="2.4" stroke-dasharray="8 5" data-grp="{gi}"/>'
        for i in range(n):
            body += one(k, x0 + 8 + p / 2 + (i % per) * p, 4 + 8 + p / 2 + (i // per) * p, s)
        return body, w, h
    b1, w1, h1 = blk(a, ka, 4, 0)
    gap = 46 if plus else 22
    b2, w2, h2 = blk(b, kb, 4 + w1 + gap, 1)
    H = max(h1, h2) + 8
    body = b1 + b2
    if plus: body += text(4 + w1 + gap / 2, 4 + H / 2 + 12, '+', 40)
    if labels:
        H += 34
        body += text(4 + w1 / 2, H - 8, labels[0], 24) + text(4 + w1 + gap + w2 / 2, H - 8, labels[1], 24)
    return svg(8 + w1 + gap + w2, H, body, need(H, s, 5))


def grp_counts(s):
    """objects in each dashed group box, in drawing order (groups2: the objects follow their box)."""
    parts = re.split(r'data-grp="', s or '')[1:]
    return [len(re.findall(r'<g data-o="', p)) for p in parts]


def in_cup(shown, kind='apple', s=48):
    """`shown` objects out of the cup and an upturned cup hiding the rest (a ? on it)."""
    p = s * 1.15
    per = min(max(shown, 1), 5)
    rows = max(1, -(-shown // per))
    b = ''.join(one(kind, 8 + p / 2 + (i % per) * p, 8 + p / 2 + (i // per) * p, s) for i in range(shown))
    x0 = 8 + per * p + 24
    cw, chh = 96, 86
    yb = 8 + rows * p
    y0 = yb - chh
    if y0 < 6: y0 = 6; yb = y0 + chh
    b += (f'<path d="M{x0 + 12},{y0} L{x0 + cw - 12},{y0} L{x0 + cw},{yb} L{x0},{yb} Z" fill="#8fb8e0" stroke="{INK}" stroke-width="3" data-cup="1"/>'
          f'<rect x="{x0 - 6}" y="{yb - 2}" width="{cw + 12}" height="9" rx="4" fill="#5d8fc4" stroke="{INK}" stroke-width="2.4"/>'
          + text(x0 + cw / 2, y0 + chh / 2 + 16, '?', 44, BLUE))
    H = max(yb + 12, 8 + rows * p + 8)
    return svg(x0 + cw + 12, H, b, need(H, s, 5))


# ---------------------------------------------------------------- number line 0 to 10
def numline(lo=0, hi=10, start=None, jumps=0, back=False, unit=30, fs=24):
    """A number line from lo to hi, every whole number labeled; `start` ringed; `jumps` jumps of 1 from start
    (back: to the left), drawn as orange arcs with data-jump."""
    x0 = 22
    X = lambda v: x0 + (v - lo) * unit
    y = 62 if jumps else 30
    W = X(hi) + x0
    b = f'<line x1="{x0 - 12}" y1="{y}" x2="{X(hi) + 12}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for v in range(lo, hi + 1):
        b += f'<line x1="{X(v):.1f}" y1="{y - 9}" x2="{X(v):.1f}" y2="{y + 9}" stroke="{INK}" stroke-width="2.2"/>'
        b += text(X(v), y + 12 + fs, str(v), fs).replace('<text ', f'<text data-mark="{v}" ', 1)
    if start is not None:
        b += f'<circle cx="{X(start):.1f}" cy="{y + 12 + fs * .62:.1f}" r="{fs * .6:.1f}" fill="none" stroke="{BLUE}" stroke-width="3" data-start="{start}"/>'
    sg = -1 if back else 1
    for i in range(jumps):
        a, c = start + sg * i, start + sg * (i + 1)
        xa, xc = X(a), X(c)
        mid = (xa + xc) / 2
        b += (f'<path d="M{xa:.1f},{y - 5} Q{mid:.1f},{y - 52:.1f} {xc:.1f},{y - 5}" fill="none" stroke="{ORANGE}" stroke-width="3.2" data-jump="{a},{c}"/>'
              f'<polygon points="{jump_heads.points(xa, y - 5, mid, y - 52, xc, y - 5, 3.2)}" fill="{ORANGE}"/>')
    H = y + 22 + fs
    return svg(W, H, b, max(16, 3.5 * H / fs))


def jumps_of(s):
    """[(from, to)] of the jumps on a number line."""
    return [tuple(int(v) for v in m.split(',')) for m in re.findall(r'data-jump="([^"]+)"', s or '')]


def start_of(s):
    m = re.search(r'data-start="(-?\d+)"', s or '')
    return int(m.group(1)) if m else None


# ---------------------------------------------------------------- part-whole model
def part_whole(whole, a, b, r=38, fs=30):
    """the whole on top, 2 parts below; a value '?' is the unknown (blue). data-whole and data-part carry the values."""
    W = 4 * r + 70 + 8
    wx, wy = W / 2, 4 + r
    py = wy + 2.4 * r
    pxs = (4 + r, W - 4 - r)
    body = ''.join(f'<line x1="{wx:.1f}" y1="{wy:.1f}" x2="{px:.1f}" y2="{py:.1f}" stroke="{INK}" stroke-width="2.6"/>' for px in pxs)

    def circ(cx, cy, v, fill, key):
        q = v == '?'
        return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{BLUE if q else INK}" stroke-width="{3.2 if q else 2.6}"/>'
                + text(cx, cy + fs * .36, v, fs, BLUE if q else INK).replace('<text ', f'<text data-{key}="{v}" ', 1))
    body += circ(wx, wy, whole, '#fff8e1', 'whole')
    body += circ(pxs[0], py, a, '#fff', 'part') + circ(pxs[1], py, b, '#fff', 'part')
    H = py + r + 4
    return svg(W, H, body, max(18, 3.5 * H / fs))


def pw_values(s):
    whole = re.search(r'data-whole="([^"]+)"', s).group(1)
    parts = re.findall(r'data-part="([^"]+)"', s)
    return whole, parts


def pw_missing(s):
    whole, parts = pw_values(s)
    if whole == '?': return sum(int(p) for p in parts)
    return int(whole) - sum(int(p) for p in parts if p != '?')


# ---------------------------------------------------------------- a sum in a column (numbers going down)
def column(a, op, b, dots=False, fs=48):
    """a over (op b) over a line: the sum written going down. dots: a row of counters beside each number (Support)."""
    sym = '+' if op == '+' else '−'
    lh = fs * 1.25
    xn = 92
    b_ = (text(xn, 6 + fs, str(a), fs, anchor='end').replace('<text ', f'<text data-a="{a}" ', 1)
          + text(xn - fs * .95, 6 + fs + lh, sym, fs, anchor='end').replace('<text ', f'<text data-op="{op}" ', 1)
          + text(xn, 6 + fs + lh, str(b), fs, anchor='end').replace('<text ', f'<text data-b="{b}" ', 1))
    yl = 6 + fs + lh + 14
    b_ += f'<line x1="10" y1="{yl}" x2="{xn + 8}" y2="{yl}" stroke="{INK}" stroke-width="4"/>'
    W = xn + 20
    if dots:
        s = 30
        for k, (n, yy) in enumerate(((a, 6 + fs * .62), (b, 6 + fs + lh - fs * .38))):
            for i in range(n):
                b_ += one('red' if k == 0 else 'yellow', xn + 34 + i * (s + 6), yy, s, crossed=(op == '-' and k == 0 and i >= a - b))
        W = xn + 34 + max(a, b) * (s + 6) + 4
    H = yl + 12
    return svg(W, H, b_, max(18, 3.5 * H / fs, need(H, 30, 4.5) if dots else 0))


def column_vals(s):
    a = int(re.search(r'data-a="(\d+)"', s).group(1)); b = int(re.search(r'data-b="(\d+)"', s).group(1))
    op = re.search(r'data-op="([+-])"', s).group(1)
    return a, op, b


# ---------------------------------------------------------------- two rows lined up (the difference)
def two_rows(a, b, ka='red', kb='yellow', s=44, labels=True):
    """row A (a objects) over row B (b objects), lined up one to one from the left (labels=False: no A and B)."""
    p = s * 1.18
    lw = 40 if labels else 4
    n = max(a, b)
    body = ''
    for r_, (k, kind, lab) in enumerate(((a, ka, 'A'), (b, kb, 'B'))):
        cy = 8 + p / 2 + r_ * (p + 10)
        if labels: body += text(18, cy + 9, lab, 26)
        body += ''.join(one(kind, lw + p / 2 + i * p, cy, s, tag=f' data-row="{r_}"') for i in range(k))
    H = 16 + 2 * p + 10
    return svg(lw + n * p + 8, H, body, need(H, s, 5))


def row_counts(s):
    return [len(re.findall(rf'data-row="{r}"', s)) for r in (0, 1)]


# ---------------------------------------------------------------- a list of bonds, in order
def bond_list(whole, rows, fs=30):
    """number sentences a + b = whole, one per line, in columns; a row (a, None) shows '?' for b."""
    lh = fs * 1.35
    X = [10 + fs * k for k in (.6, 1.6, 2.6, 3.6, 4.6)]
    body = ''
    for i, (a, b) in enumerate(rows):
        y = 6 + fs + i * lh
        bt = '?' if b is None else str(b)
        body += (text(X[0], y, f'{a}', fs).replace('<text ', f'<text data-ra="{a}" ', 1) + text(X[1], y, '+', fs)
                 + text(X[2], y, bt, fs, BLUE if b is None else INK).replace('<text ', f'<text data-rb="{bt}" ', 1)
                 + text(X[3], y, '=', fs) + text(X[4], y, f'{whole}', fs).replace('<text ', f'<text data-rw="{whole}" ', 1))
    H = 12 + len(rows) * lh
    return svg(20 + fs * 5.2, H, body, max(18, 3.5 * H / fs))


# ---------------------------------------------------------------- five frames (make a double)
def five_frames(top, bottom=0, cell=46):
    """two five frames, one over the other: `top` red counters in the top frame, `bottom` yellow in the bottom one."""
    b = ''
    for f, (n, k) in enumerate(((top, 'red'), (bottom, 'yellow'))):
        y0 = 4 + f * (cell + 14)
        for i in range(5):
            x = 4 + i * cell
            b += f'<rect x="{x}" y="{y0}" width="{cell}" height="{cell}" fill="#fff" stroke="{INK}" stroke-width="2.4" data-cell="{f}"/>'
            if i < n: b += one(k, x + cell / 2, y0 + cell / 2, cell * .9, tag=f' data-frame="{f}"')
    H = 8 + 2 * cell + 14
    return svg(8 + 5 * cell, H, b, need(H, cell * .7, 5))


# ---------------------------------------------------------------- shapes cut into parts (halves and quarters)
SHADE = '#7fb6e8'


def cut_shape(kind, d, k=0, equal=True, W=150, H=110):
    """a shape cut into d parts (2 or 4), the first k shaded. kind: 'rect', 'square' or 'circle'. Each part is a
    path with data-p ('s' shaded, 'u' not) and data-area (its area, worked out here from the cut), so solve() can
    check the parts are equal. equal=False: the cuts are off the middle (the parts are not the same size)."""
    pad = 6
    if kind == 'circle':
        r = min(W, H) / 2 - pad
        cx, cy = W / 2, H / 2
        if d == 2:
            off = 0 if equal else r * .45
            parts = _circle_halves(cx, cy, r, off)
        else:
            off = 0 if equal else r * .42
            parts = _circle_quarters(cx, cy, r, off)
        outline = f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{INK}" stroke-width="4"/>'
    else:
        w = (H - 2 * pad) if kind == 'square' else W - 2 * pad
        h = H - 2 * pad
        x0, y0 = (W - w) / 2, pad
        if d == 2:
            fs = [.5, .5] if equal else [.3, .7]
            parts, x = [], x0
            for f in fs:
                parts.append((f'M{x:.1f},{y0} h{w * f:.1f} v{h:.1f} h{-w * f:.1f} Z', w * f * h)); x += w * f
        else:
            fx = [.5, .5] if equal else [.32, .68]
            fy = [.5, .5] if equal else [.5, .5]
            parts, y = [], y0
            for gy in fy:
                x = x0
                for gx in fx:
                    parts.append((f'M{x:.1f},{y:.1f} h{w * gx:.1f} v{h * gy:.1f} h{-w * gx:.1f} Z', w * gx * h * gy)); x += w * gx
                y += h * gy
        outline = f'<rect x="{x0:.1f}" y="{y0}" width="{w:.1f}" height="{h:.1f}" fill="none" stroke="{INK}" stroke-width="4"/>'
    body = ''
    for i, (dd, area) in enumerate(parts):
        s = i < k
        body += f'<path d="{dd}" fill="{SHADE if s else "#fff"}" stroke="{INK}" stroke-width="3" data-p="{"s" if s else "u"}" data-area="{area:.1f}"/>'
    return svg(W, H, body + outline, 22)


def _circle_halves(cx, cy, r, off):
    """the circle cut by a vertical line at cx + off: the left and right pieces, with their areas."""
    x = cx + off
    dy = math.sqrt(r * r - off * off)
    seg = lambda dd: r * r * math.acos(dd / r) - dd * math.sqrt(r * r - dd * dd)     # area beyond a chord dd from the center
    right_a = seg(off)
    left_a = math.pi * r * r - right_a
    left = f'M{x:.1f},{cy - dy:.1f} A{r:.1f},{r:.1f} 0 {1 if off > 0 else 0} 0 {x:.1f},{cy + dy:.1f} Z'
    right = f'M{x:.1f},{cy - dy:.1f} A{r:.1f},{r:.1f} 0 {0 if off > 0 else 1} 1 {x:.1f},{cy + dy:.1f} Z'
    return [(left, left_a), (right, right_a)]


def _circle_quarters(cx, cy, r, off):
    """the circle cut by a vertical and a horizontal line through (cx + off, cy + off): 4 pieces with their areas
    (worked out on a fine grid, so equal and unequal cuts are measured the same way)."""
    px, py = cx + off, cy + off
    n = 240
    acc = [0, 0, 0, 0]
    for i in range(n):
        for j in range(n):
            x = cx - r + (i + .5) * 2 * r / n; y = cy - r + (j + .5) * 2 * r / n
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                q = (0 if y < py else 2) + (0 if x < px else 1)
                acc[q] += (2 * r / n) ** 2
    order = [1, 3, 2, 0]                       # top right, bottom right, bottom left, top left: shaded from the top right
    def pt(a): return f'{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}'
    # the points where the two lines meet the circle
    dxv = math.sqrt(r * r - off * off); dyh = math.sqrt(r * r - off * off)
    top, bot = (px, cy - dxv), (px, cy + dxv)
    lef, rig = (cx - dyh, py), (cx + dyh, py)
    P = lambda p: f'{p[0]:.1f},{p[1]:.1f}'
    arc = lambda a, b, big=0: f'A{r:.1f},{r:.1f} 0 {big} 1 {P(b)}'
    c = (px, py)
    paths = {
        1: f'M{P(c)} L{P(top)} {arc(top, rig, 1 if off < 0 else 0)} Z',
        3: f'M{P(c)} L{P(rig)} {arc(rig, bot, 1 if off < 0 else 0)} Z',
        2: f'M{P(c)} L{P(bot)} {arc(bot, lef, 0)} Z',
        0: f'M{P(c)} L{P(lef)} {arc(lef, top, 1 if off > 0 else 0)} Z',
    }
    return [(paths[q], acc[q]) for q in order]


def parts_of(s):
    """[(shaded, area)] of the parts of a cut_shape drawing."""
    return [(m.group(1) == 's', float(m.group(2))) for m in re.finditer(r'data-p="([su])" data-area="([\d.]+)"', s or '')]


def equal_parts(ps):
    a = [x for _, x in ps]
    return max(a) / min(a) < 1.03


# ---------------------------------------------------------------- shapes for position, ordinal and pattern questions
SH_FILL = {'circle': '#fde08a', 'triangle': '#b7e1a9', 'square': '#9ecbe8', 'star': '#f7c600', 'heart': '#f8a5b5',
           'rectangle': '#f8cfca'}


def sh(kind, cx, cy, s, tag='', fill=None):
    """a flat shape about s across, centered on (cx, cy), with data-sh (its name)."""
    f = fill or SH_FILL[kind]
    h = s / 2
    if kind == 'circle': d = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{h * .92:.1f}" fill="{f}" stroke="{INK}" stroke-width="3"/>'
    elif kind == 'square': d = f'<rect x="{cx - h * .85:.1f}" y="{cy - h * .85:.1f}" width="{s * .85:.1f}" height="{s * .85:.1f}" fill="{f}" stroke="{INK}" stroke-width="3"/>'
    elif kind == 'rectangle': d = f'<rect x="{cx - h * 1.15:.1f}" y="{cy - h * .6:.1f}" width="{s * 1.15:.1f}" height="{s * .6:.1f}" fill="{f}" stroke="{INK}" stroke-width="3"/>'
    elif kind == 'triangle': d = f'<polygon points="{cx:.1f},{cy - h * .9:.1f} {cx + h * .95:.1f},{cy + h * .8:.1f} {cx - h * .95:.1f},{cy + h * .8:.1f}" fill="{f}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    elif kind == 'star':
        pts = ' '.join(f'{cx + (h if i % 2 == 0 else h * .42) * math.cos(math.radians(-90 + 36 * i)):.1f},'
                       f'{cy + (h if i % 2 == 0 else h * .42) * math.sin(math.radians(-90 + 36 * i)):.1f}' for i in range(10))
        d = f'<polygon points="{pts}" fill="{f}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    elif kind == 'heart':
        d = (f'<path d="M{cx:.1f},{cy + h * .85:.1f} C{cx - h * 1.25:.1f},{cy:.1f} {cx - h * .7:.1f},{cy - h * 1.05:.1f} {cx:.1f},{cy - h * .4:.1f} '
             f'C{cx + h * .7:.1f},{cy - h * 1.05:.1f} {cx + h * 1.25:.1f},{cy:.1f} {cx:.1f},{cy + h * .85:.1f} Z" fill="{f}" stroke="{INK}" stroke-width="3"/>')
    else: raise ValueError(kind)
    return f'<g data-sh="{kind}" data-cx="{cx:.1f}"{tag}>{d}</g>'


def shape_alone(kind, s=80):
    """one shape on its own (a choice to circle); every choice of a question is drawn at the same s."""
    w = s * 1.25 if kind == 'rectangle' else s
    return svg(w + 12, s + 12, sh(kind, (w + 12) / 2, (s + 12) / 2, s), 18)


def shapes_of(s):
    """[(kind, cx)] of the shapes in a drawing, in drawing order."""
    return [(m.group(1), float(m.group(2))) for m in re.finditer(r'data-sh="([a-z]+)" data-cx="([\d.]+)"', s or '')]


def side_by_side(left, right, s=70, gap=60):
    """two shapes on one line: `left` on the left, `right` on the right (left and right as we look at the page)."""
    W = 2 * s + gap + 24
    body = sh(left, 12 + s / 2, 8 + s / 2, s) + sh(right, 12 + s * 1.5 + gap, 8 + s / 2, s)
    return svg(W, s + 16, body, 18)


def line_up(kinds, mark=None, s=56, front='left'):
    """objects in a line, the front on the left with a FRONT arrow; `mark` index drawn in red (the one asked about)."""
    p = s * 1.22
    body = (f'<polygon points="6,{12 + s / 2} 22,{12 + s / 2 - 12} 22,{12 + s / 2 + 12}" fill="{BLUE}"/>'
            + text(14, s + 50, 'front', 22, BLUE, anchor='start'))
    x0 = 30
    for i, k in enumerate(kinds):
        body += sh(k, x0 + p / 2 + i * p, 12 + s / 2, s, tag=f' data-pos="{i + 1}"')
    H = s + 60
    return svg(x0 + len(kinds) * p + 6, H, body, max(20, 3.5 * H / 22))


def track(n, car, dot, s=44):
    """a row of n squares; a car in square `car` (1 = left) facing right, a dot in square `dot`."""
    body = ''
    for i in range(n):
        body += f'<rect x="{6 + i * s}" y="6" width="{s}" height="{s}" fill="#fff" stroke="{INK}" stroke-width="2.4" data-sq="{i + 1}"/>'
    cx = 6 + (car - .5) * s; cy = 6 + s / 2
    body += (f'<g data-car="{car}"><rect x="{cx - s * .4:.1f}" y="{cy - s * .18:.1f}" width="{s * .8:.1f}" height="{s * .3:.1f}" rx="5" fill="#d62828" stroke="{INK}" stroke-width="2"/>'
             f'<rect x="{cx - s * .22:.1f}" y="{cy - s * .36:.1f}" width="{s * .38:.1f}" height="{s * .2:.1f}" rx="4" fill="#9fd3f2" stroke="{INK}" stroke-width="2"/>'
             f'<circle cx="{cx - s * .22:.1f}" cy="{cy + s * .16:.1f}" r="{s * .1:.1f}" fill="{INK}"/><circle cx="{cx + s * .22:.1f}" cy="{cy + s * .16:.1f}" r="{s * .1:.1f}" fill="{INK}"/>'
             f'<polygon points="{cx + s * .42:.1f},{cy - s * .1:.1f} {cx + s * .5:.1f},{cy - s * .02:.1f} {cx + s * .42:.1f},{cy + s * .06:.1f}" fill="#f2c300" stroke="{INK}" stroke-width="1.2"/></g>')
    body += f'<circle cx="{6 + (dot - .5) * s:.1f}" cy="{cy:.1f}" r="{s * .16:.1f}" fill="{BLUE}" data-dot="{dot}"/>'
    H = s + 12
    return svg(12 + n * s, H, body, need(H, s, 7))


def pattern(kinds, s=50):
    """shapes in a line, then an empty dashed box where the next one goes."""
    p = s * 1.25
    body = ''
    for i, k in enumerate(kinds):
        body += sh(k, 6 + p / 2 + i * p, 6 + p / 2, s, tag=f' data-i="{i}"')
    x = 6 + len(kinds) * p
    body += f'<rect x="{x + 4:.1f}" y="{6 + (p - s * 1.05) / 2:.1f}" width="{s * 1.05:.1f}" height="{s * 1.05:.1f}" rx="8" fill="#f3f6fb" stroke="{BLUE}" stroke-width="3" stroke-dasharray="7 5"/>'
    H = 12 + p
    return svg(x + s * 1.05 + 12, H, body, need(H, s, 5))


# ---------------------------------------------------------------- shapes made of smaller shapes
def composed(kind, s=64):
    """a big shape cut into small shapes (data-piece on each): 'square2' (2 triangles), 'rect2' (2 squares),
    'rect3' (3 squares), 'square4' (4 squares), 'hex6' (6 triangles), 'tri4' (4 triangles)."""
    b = ''
    def poly(pts, fill, piece):
        return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}" stroke="{INK}" stroke-width="3" stroke-linejoin="round" data-piece="{piece}"/>'
    T, Q, Z = '#b7e1a9', '#9ecbe8', '#f8cfca'
    if kind == 'square2':
        a = 2 * s; o = 8
        b += poly([(o, o), (o + a, o), (o, o + a)], T, 'triangle') + poly([(o + a, o), (o + a, o + a), (o, o + a)], '#d6f0cc', 'triangle')
        W, H = a + 2 * o, a + 2 * o
    elif kind in ('rect2', 'rect3'):
        n = 2 if kind == 'rect2' else 3; o = 8
        for i in range(n): b += poly([(o + i * s, o), (o + (i + 1) * s, o), (o + (i + 1) * s, o + s), (o + i * s, o + s)], Q if i % 2 == 0 else '#cfe3f6', 'square')
        W, H = n * s + 2 * o, s + 2 * o
    elif kind == 'square4':
        o = 8
        for i in range(4):
            x, y = o + (i % 2) * s, o + (i // 2) * s
            b += poly([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], Q if (i % 2) == (i // 2) else '#cfe3f6', 'square')
        W, H = 2 * s + 2 * o, 2 * s + 2 * o
    elif kind == 'hex6':
        R = s * 1.1; cx = cy = R + 8
        pts = [(cx + R * math.cos(math.radians(60 * i)), cy + R * math.sin(math.radians(60 * i))) for i in range(6)]
        for i in range(6): b += poly([(cx, cy), pts[i], pts[(i + 1) % 6]], T if i % 2 == 0 else '#d6f0cc', 'triangle')
        W, H = 2 * R + 16, 2 * R * math.sin(math.radians(60)) + 16
        b = f'<g transform="translate(0,{-(R - R * math.sin(math.radians(60))):.1f})">{b}</g>'
    elif kind == 'tri4':
        a = 2.2 * s; o = 8; h = a * math.sqrt(3) / 2
        A, B, C = (o + a / 2, o), (o + a, o + h), (o, o + h)
        mAB, mBC, mCA = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2), ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2), ((C[0] + A[0]) / 2, (C[1] + A[1]) / 2)
        b += poly([A, mAB, mCA], T, 'triangle') + poly([mAB, B, mBC], T, 'triangle') + poly([mCA, mBC, C], T, 'triangle') + poly([mAB, mBC, mCA], '#d6f0cc', 'triangle')
        W, H = a + 2 * o, h + 2 * o
    else: raise ValueError(kind)
    return svg(W, H, b, 22)


def pieces(s, kind=None):
    return len([p for p in re.findall(r'data-piece="([a-z]+)"', s or '') if kind is None or p == kind])
