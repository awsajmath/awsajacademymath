"""Shared drawings for the custom CCSS lessons of batch 4 (G3 line plot from inch measurements; G4 place value 10 times
and one tenth, multiply and divide multiples of 10, add tenths and hundredths, points lines segments rays, line plots
with fractions, angles are additive, customary capacity). Not a lesson (the leading underscore keeps it from loading).
Every picture uses svg._svg (width, height, viewBox). Pictures students write into carry data-write="1"."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import math
from fractions import Fraction as Fr
import svg
from lessons import BOX, SBOX, _gd  # noqa: F401
from defs._cc_b2 import thing, finish, sheet_guide, warm_guide, side  # noqa: F401
from defs._g4_fractions import _tok, _tok_w
from defs._g4_fractions_b import xeq, row, col  # noqa: F401

F = 'font-family="Andika, sans-serif"'
INK = "#222"
RED = "#d12f2f"
BLUE = "#2a5db0"
C1, C2, C3, C4 = "#8fc3ea", "#f6b26b", "#a8d98b", "#f2a7c3"
WR = lambda s: s if 'data-write' in s[:120] else s.replace('<svg ', '<svg data-write="1" ', 1)


def frame(t):
    return f'<p class="frame">{t}</p>'


def T(x, y, t, fs=22, w="700", fill=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" {extra}>{t}</text>'


# ---------------------------------------------------------------- fractions as tokens
def tok(v, den=None):
    """a Fraction (or int) -> a token for _tok: 3, (1, 2) or ('m', 2, 1, 4). Reduced, or in den-ths when den is set."""
    v = Fr(v)
    w, r = divmod(v.numerator, v.denominator)
    if r == 0:
        return str(w)
    if den:
        n = int(Fr(r, v.denominator) * den)
        return (n, den) if w == 0 else ("m", w, n, den)
    f = Fr(r, v.denominator)
    return (f.numerator, f.denominator) if w == 0 else ("m", w, f.numerator, f.denominator)


def ftxt(v):
    """a Fraction -> plain text '2 1/2' (slides and answers)."""
    v = Fr(v)
    w, r = divmod(v.numerator, v.denominator)
    if r == 0:
        return str(w)
    f = Fr(r, v.denominator)
    return f"{f.numerator}/{f.denominator}" if w == 0 else f"{w} {f.numerator}/{f.denominator}"


def tok_at(cx, cy, v, fs, den=None):
    """draw a number (int or Fraction) centered at cx."""
    t = tok(v, den)
    if isinstance(t, str):
        return T(cx, cy + fs * 0.45, t, fs * 1.25)
    return _tok(cx - _tok_w(t, fs) / 2, cy, t, fs)


# ---------------------------------------------------------------- rulers with halves and quarters
def ruler_f(x0, y, n, ppu, div=4, h=50, fs=22):
    """an inch ruler from 0 to n: long marks at inches (labeled), medium at halves, short at quarters (div=4)."""
    pad = 12
    b = f'<rect x="{x0-pad}" y="{y}" width="{n*ppu+2*pad:.1f}" height="{h}" rx="3" fill="#fdf3c4" stroke="{INK}" stroke-width="1.8"/>'
    for i in range(n * div + 1):
        x = x0 + i * ppu / div
        if i % div == 0:
            ln, sw = 0.46, 2
        elif div == 4 and i % 2 == 0:
            ln, sw = 0.32, 1.6
        else:
            ln, sw = 0.22 if div == 4 else 0.3, 1.4
        b += f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y+h*ln:.1f}" stroke="{INK}" stroke-width="{sw}"/>'
        if i % div == 0:
            b += T(x, y + h * 0.46 + fs, i // div, fs, w="400")
    return b


def measure_f(kind, length, div=2, n=None, ppu=90, h=36, word=False):
    """one object above an inch ruler marked in halves (div=2) or quarters (div=4); red dashed lines from its ends."""
    n = n or int(length + 1)
    x0, oy = 22, 8
    ry = oy + h + 14
    a, b = x0, x0 + float(length) * ppu
    body = thing(kind, a, b, oy, h=h)
    for x in (a, b):
        body += f'<line x1="{x:.1f}" y1="{oy+h/2:.1f}" x2="{x:.1f}" y2="{ry}" stroke="{RED}" stroke-width="1.8" stroke-dasharray="4 3"/>'
    body += ruler_f(x0, ry, n, ppu, div, h=58, fs=26)
    if word:
        body += T(x0 + n * ppu + 18, ry + 30, "inches", 20, w="400", fill="#555", anchor="start")
    return svg._svg(x0 + n * ppu + (96 if word else 28), ry + 62, body)


def measure_set_f(items, div=2, n=None, ppu=80, h=26, gap=14):
    """a set of objects A, B, C ... all starting at 0 above ONE inch ruler in halves or quarters."""
    n = n or int(max(float(L) for _, _, L in items) + 1)
    x0 = 46
    ry = 6 + len(items) * (h + gap)
    body = f'<line x1="{x0}" y1="4" x2="{x0}" y2="{ry}" stroke="{RED}" stroke-width="1.8" stroke-dasharray="4 3"/>'
    for i, (lt, kind, L) in enumerate(items):
        y = 6 + i * (h + gap)
        body += T(8, y + h * 0.8, lt, 24, anchor="start")
        xe = x0 + float(L) * ppu
        body += thing(kind, x0, xe, y, h=h)
        body += f'<line x1="{xe:.1f}" y1="{y+h/2:.1f}" x2="{xe:.1f}" y2="{ry}" stroke="{RED}" stroke-width="1.8" stroke-dasharray="4 3"/>'
    body += ruler_f(x0, ry, n, ppu, div)
    body += T(x0 + n * ppu + 18, ry + 30, "inches", 20, w="400", fill="#555", anchor="start")
    return svg._svg(x0 + n * ppu + 96, ry + 56, body)


# ---------------------------------------------------------------- line plots with fractions
def lplot(lo, hi, d, data=(), ppu=None, rows=None, blank=False, ring=None, caption="Length (inches)", fs=32, W=560,
          label=None, xh=38, fixed=False):
    """a line plot from lo to hi (whole numbers) with a check off every 1/d; every tick mark labeled (reduced: 1 1/2, not 1 2/4),
    or only the tick marks in `label` (a set of Fractions; the others get a write-in box). data: Fractions, one X each.
    rows: the height in X marks (default: the tallest column). blank=True: students draw the X marks (data-write).
    ring: a value whose column gets a red dashed ring. No title inside: the context goes in the prompt or data list."""
    n = int((hi - lo) * d)
    x0 = 40
    ppu = ppu or (W - 2 * x0) / n
    cnt = {}
    for v in data:
        cnt[Fr(v)] = cnt.get(Fr(v), 0) + 1
    rows = rows or max(list(cnt.values()) + [1])
    top = 6
    base = top + rows * xh + 12
    Wt = x0 * 2 + n * ppu
    b = f'<line x1="{x0-22}" y1="{base}" x2="{x0+n*ppu+22:.1f}" y2="{base}" stroke="{INK}" stroke-width="2.8"/>'
    lab_y = base + 16 + fs * 0.95
    for i in range(n + 1):
        x = x0 + i * ppu
        v = Fr(lo) + Fr(i, d)
        big = v.denominator == 1
        b += f'<line x1="{x:.1f}" y1="{base-(11 if big else 8)}" x2="{x:.1f}" y2="{base+(11 if big else 8)}" stroke="{INK}" stroke-width="{2.6 if big else 2}"/>'
        if label is None or v in label:
            b += tok_at(x, lab_y, v, fs, d if fixed else None)
        else:
            bw, bh = min(ppu - 8, 64), fs * 2.2
            b += f'<rect x="{x-bw/2:.1f}" y="{lab_y-bh/2:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="4" fill="white" stroke="{INK}" stroke-width="2"/>'
    seen = {}
    for v in data:
        v = Fr(v)
        k = seen.get(v, 0)
        seen[v] = k + 1
        x = x0 + float((v - lo) * d) * ppu
        y = base - 14 - k * xh
        b += T(x, y, "X", xh * 1.05, fill=BLUE)
    if ring is not None:
        x = x0 + float((Fr(ring) - lo) * d) * ppu
        b += f'<rect x="{x-20:.1f}" y="{top-2}" width="40" height="{base-top}" rx="7" fill="none" stroke="{RED}" stroke-width="2.4" stroke-dasharray="6 4"/>'
    H = lab_y + fs * 1.45
    if caption:
        b += T(Wt / 2, H + 16, caption, 24, w="400", fill="#444")
        H += 26
    out = svg._svg(round(Wt), round(H), b)
    return WR(out) if (blank or label is not None) else out


def show(vals, lo, hi, d, title, W=560, rows=None, label=None, per=3, fixed=False, caption="Length (inches)"):
    """'Show the data': the data list (in rows of `per`) at the left, a blank line plot at the right (students draw X)."""
    cnt = {}
    for v in vals:
        cnt[Fr(v)] = cnt.get(Fr(v), 0) + 1
    rows = rows or max(cnt.values()) + 1
    lst = hgrid(vals, title=title, per=per, den=d if fixed else None)
    return WR(side(lst, lplot(lo, hi, d, blank=True, W=W, rows=rows, label=label, fixed=fixed, caption=caption), gap=30))


def hgrid(vals, fs=34, per=3, title=None, cw=None, den=None):
    """a data list in a yellow box, `per` values to a row (Fractions as mixed numbers)."""
    cw = cw or max(_tok_w(tok(v, den), fs) for v in vals) + 24
    nr = math.ceil(len(vals) / per)
    rh = fs * 2.5
    top = 36 if title else 6
    Wb = cw * min(per, len(vals)) + 20
    W = max(Wb, (len(title) * 10.5 + 20) if title else 0)
    xo = (W - Wb) / 2
    b = f'<rect x="{xo+2:.1f}" y="{top-2}" width="{Wb-4:.1f}" height="{nr*rh+8:.1f}" rx="10" fill="#fff8e1" stroke="#999" stroke-width="2"/>'
    if title:
        b += T(W / 2, 24, title, 19)
    for i, v in enumerate(vals):
        r, c = divmod(i, per)
        b += tok_at(xo + 10 + c * cw + cw / 2, top + 4 + r * rh + rh / 2, v, fs, den)
    return svg._svg(round(W), round(top + nr * rh + 10), b)


def dtable(head, rows, w=(150, 150), rh=50, fs=24, hfill="#dcebfa"):
    """a data table. Cells: str, int, Fraction (drawn as a mixed number) or None (blank to write in)."""
    cols = len(head)
    ws = list(w) + [w[-1]] * (cols - len(w))
    b, blank = "", False
    for j, hd in enumerate(head):
        x = 2 + sum(ws[:j])
        b += f'<rect x="{x}" y="2" width="{ws[j]}" height="{rh}" fill="{hfill}" stroke="{INK}" stroke-width="2"/>'
        b += T(x + ws[j] / 2, 2 + rh / 2 + fs * 0.33, hd, fs * 0.86)
    for i, r in enumerate(rows):
        y = 2 + (i + 1) * rh
        for j, v in enumerate(r):
            x = 2 + sum(ws[:j])
            b += f'<rect x="{x}" y="{y}" width="{ws[j]}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2"/>'
            if v is None:
                blank = True
            elif isinstance(v, Fr):
                b += tok_at(x + ws[j] / 2, y + rh / 2, v, fs * 0.92)
            else:
                b += T(x + ws[j] / 2, y + rh / 2 + fs * 0.35, v, fs, w="400")
    out = svg._svg(sum(ws) + 4, 4 + (len(rows) + 1) * rh, b)
    return WR(out) if blank else out


def hlist(vals, fs=26, gap=22, title=None, box=True):
    """a data list in a box: values side by side (Fractions as mixed numbers)."""
    ws = [_tok_w(tok(v), fs) for v in vals]
    W = sum(ws) + gap * (len(vals) - 1) + 40
    top = 34 if title else 6
    H = top + fs * 2.6
    b = ""
    if box:
        b += f'<rect x="3" y="{top-2}" width="{W-6}" height="{fs*2.6:.1f}" rx="10" fill="#fff8e1" stroke="#999" stroke-width="2"/>'
    if title:
        b += T(W / 2, 24, title, 20)
    x = 20
    for v, w in zip(vals, ws):
        b += _tok(x, top - 2 + fs * 1.3, tok(v), fs)
        x += w + gap
    return svg._svg(round(W), round(H + 4), b)


# ---------------------------------------------------------------- place value (G4)
PVH = {"M": "M", "HTh": "HTh", "TTh": "TTh", "Th": "Th", "H": "H", "T": "T", "O": "O"}
PVC = {k: _PVT[k] for k in ("HTh", "TTh", "Th", "H", "T", "O")}


def pvchart(rows, heads=("Th", "H", "T", "O"), cw=92, rh=74, fs=40, hot=(), arrows=(), side=None):
    """a place value chart. rows: numbers (int) or strings right-aligned into the columns; '?' or None = a write-in
    box for the whole row; a str like '_3__' sets cells one by one ('_' blank cell, '?' a box cell).
    hot: (row, col) cells drawn in red (the digit we compare). arrows: (row_from, row_to, col_from, col_to, label)
    curved arrows on the right side from one digit to the other. side: label text at the right of each row."""
    nc = len(heads)
    W = 6 + nc * cw
    aw = 150 if arrows else 0
    sw = 0
    if side:
        sw = max(len(str(t)) for t in side) * fs * 0.42 + 30
    hh = 46
    b = ""
    for j, h in enumerate(heads):
        x = 4 + j * cw
        b += f'<rect x="{x}" y="4" width="{cw}" height="{hh}" fill="{PVC.get(h, "#eee")}" stroke="{INK}" stroke-width="2"/>'
        b += T(x + cw / 2, 4 + hh / 2 + 9, h, 26)
    blank = False
    for i, r in enumerate(rows):
        y = 4 + hh + i * rh
        if r is None or r == "?":
            cells = ["?"] * nc
        elif isinstance(r, int):
            ds = str(r)
            cells = [""] * (nc - len(ds)) + list(ds)
        else:
            cells = [""] * (nc - len(r)) + list(r)
        for j, c in enumerate(cells):
            x = 4 + j * cw
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2"/>'
            if c == "?":
                blank = True
                b += f'<rect x="{x+cw*0.18:.1f}" y="{y+rh*0.14:.1f}" width="{cw*0.64:.1f}" height="{rh*0.72:.1f}" rx="5" fill="white" stroke="{INK}" stroke-width="2.2"/>'
            elif c not in ("", "_"):
                col_ = RED if (i, j) in hot else INK
                b += T(x + cw / 2, y + rh / 2 + fs * 0.36, c, fs, fill=col_)
        if side:
            b += T(W + 14, y + rh / 2 + 9, side[i], 26, anchor="start", fill="#444")
    for (r0, r1, c0, c1, lab) in arrows:
        x0 = W + sw + 8
        y0 = 4 + hh + r0 * rh + rh / 2
        y1 = 4 + hh + r1 * rh + rh / 2
        mx = x0 + 60
        b += (f'<path d="M{x0},{y0} C{mx},{y0} {mx},{y1} {x0+6},{y1}" fill="none" stroke="{BLUE}" stroke-width="3"/>'
              f'<path d="M{x0+6},{y1} l12,-7 l0,14 z" fill="{BLUE}"/>')
        b += T(mx + 8, (y0 + y1) / 2 + 9, lab, 26, fill=BLUE, anchor="start")
    out = svg._svg(round(W + sw + aw + 4), round(4 + hh + len(rows) * rh + 4), b)
    return WR(out) if blank else out


def chain(items, ops, fs=34, bh=66, gap=110, minw=104):
    """a chain of boxes joined by labeled arrows: items are numbers/strings, None = an empty box to write in."""
    ws = [max(minw, len(str(t)) * fs * 0.6 + 28) if t is not None else minw for t in items]
    x, b = 6, ""
    blank = False
    for i, (t, w) in enumerate(zip(items, ws)):
        b += f'<rect x="{x}" y="34" width="{w:.0f}" height="{bh}" rx="8" fill="{"white" if t is None else "#eef4fb"}" stroke="{INK}" stroke-width="2.4"/>'
        if t is None:
            blank = True
        else:
            b += T(x + w / 2, 34 + bh / 2 + fs * 0.36, t, fs)
        if i < len(ops):
            ax = x + w + 8
            b += f'<line x1="{ax}" y1="{34+bh/2}" x2="{ax+gap-24}" y2="{34+bh/2}" stroke="{BLUE}" stroke-width="3"/>'
            b += f'<path d="M{ax+gap-16},{34+bh/2} l-12,-8 l0,16 z" fill="{BLUE}"/>'
            b += T(ax + (gap - 16) / 2, 26, ops[i], 26, fill=BLUE)
        x += w + gap
    out = svg._svg(round(x - gap + 6), 34 + bh + 6, b)
    return WR(out) if blank else out


def counters(groups, per, val, r=26, gap=8, ggap=28, cols=None, fill=None):
    """place value counters in groups (dashed rings): `groups` groups of `per` counters each labeled `val` (10, 100)."""
    fill = fill or {1: "#fff3b8", 10: "#d3e6f8", 100: "#f9d5dc", 1000: "#fde2c8"}.get(val, "#d3e6f8")
    cols = cols or min(per, 5)
    nr = math.ceil(per / cols)
    gw = cols * (2 * r + gap) - gap + 24
    gh = nr * (2 * r + gap) - gap + 24
    fs = r * (0.78 if val < 100 else 0.62 if val < 1000 else 0.5)
    b = ""
    for g in range(groups):
        gx = 6 + g * (gw + ggap)
        b += f'<rect x="{gx}" y="6" width="{gw}" height="{gh}" rx="18" fill="none" stroke="#777" stroke-width="2.2" stroke-dasharray="7 5"/>'
        for k in range(per):
            rr, cc = divmod(k, cols)
            cx = gx + 12 + r + cc * (2 * r + gap)
            cy = 18 + r + rr * (2 * r + gap)
            b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
            b += T(cx, cy + fs * 0.36, f"{val:,}", fs)
    return svg._svg(12 + groups * (gw + ggap) - ggap, gh + 12, b)


# ---------------------------------------------------------------- hundredths (G4)
def grid100(tenths=0, hund=0, cell=24, c1=C1, c2=C2, write=False):
    """a 10 by 10 grid (1 whole): the first `tenths` columns shaded blue, then `hund` more squares (orange), filled
    down the next column(s)."""
    b = ""
    for c in range(10):
        for r in range(10):
            k = c * 10 + r
            if c < tenths:
                fill = c1
            elif k < tenths * 10 + hund:
                fill = c2
            else:
                fill = "white"
            b += f'<rect x="{4+c*cell}" y="{4+r*cell}" width="{cell}" height="{cell}" fill="{fill}" stroke="#888" stroke-width="1"/>'
    for c in range(11):
        b += f'<line x1="{4+c*cell}" y1="4" x2="{4+c*cell}" y2="{4+10*cell}" stroke="{INK}" stroke-width="{3 if c in (0, 10) else 1.8}"/>'
    b += f'<rect x="4" y="4" width="{10*cell}" height="{10*cell}" fill="none" stroke="{INK}" stroke-width="3"/>'
    out = svg._svg(8 + 10 * cell, 8 + 10 * cell, b)
    return WR(out) if write else out


# ---------------------------------------------------------------- points, lines, segments, rays (G4)
def _dot(x, y, lab=None, dx=0, dy=-18, fs=28):
    s = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{INK}"/>'
    if lab:
        s += T(x + dx, y + dy, lab, fs)
    return s


def _arrowhead(x, y, ang, s=18, col=INK):
    a = math.radians(ang)
    p1 = (x - s * math.cos(a - 0.45), y - s * math.sin(a - 0.45))
    p2 = (x - s * math.cos(a + 0.45), y - s * math.sin(a + 0.45))
    return f'<path d="M{x:.1f},{y:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} Z" fill="{col}"/>'


def figure(kind, a=(40, 70), b=(260, 70), labs=("A", "B"), W=300, H=120, col=INK, ext=34, dy=-20):
    """one geometry figure: kind 'segment' (2 endpoints), 'ray' (endpoint at a, arrow past b), 'line' (arrows at both
    ends, through a and b), 'curve' (a curved path, a non-example). Labels at the points (None = no label)."""
    (x1, y1), (x2, y2) = a, b
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    s = ""
    if kind == "segment":
        s += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="4"/>'
    elif kind == "ray":
        ex, ey = x2 + ux * ext, y2 + uy * ext
        s += f'<line x1="{x1}" y1="{y1}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{col}" stroke-width="4"/>' + _arrowhead(ex + ux * 6, ey + uy * 6, ang, col=col)
    elif kind == "line":
        sx, sy, ex, ey = x1 - ux * ext, y1 - uy * ext, x2 + ux * ext, y2 + uy * ext
        s += f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{col}" stroke-width="4"/>'
        s += _arrowhead(ex + ux * 6, ey + uy * 6, ang, col=col) + _arrowhead(sx - ux * 6, sy - uy * 6, ang + 180, col=col)
    elif kind == "curve":
        s += f'<path d="M{x1},{y1} C{x1+70},{y1-60} {x2-70},{y2+60} {x2},{y2}" fill="none" stroke="{col}" stroke-width="4"/>'
    s += _dot(x1, y1, labs[0], dy=dy) + _dot(x2, y2, labs[1], dy=dy)
    return svg._svg(W, H, s)


def lettered(*figs, gap=10, fs=34):
    """figures one under the other, a big letter A, B, C at the left of each (for 'Circle the ...')."""
    y, b, W = 0, "", 0
    for i, f in enumerate(figs):
        w = float(re.search(r'width="([\d.]+)"', f).group(1)); h = float(re.search(r'height="([\d.]+)"', f).group(1))
        vb = re.search(r'viewBox="([^"]+)"', f).group(1)
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', f)
        b += T(20, y + h / 2 + fs * 0.36, chr(65 + i), fs)
        b += f'<svg x="50" y="{y:.1f}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
        y += h + gap
        W = max(W, 50 + w)
    return svg._svg(round(W), round(y - gap), b)


def dotpaper(points, cols=8, rows=4, cell=48, fs=34, draw=()):
    """dot paper with some labeled points (bigger dots): points = {(c, r): 'A'}; draw = [(kind, (c, r), (c, r))]
    figures already drawn. Students draw on it (data-write)."""
    b = ""
    for c in range(cols):
        for r in range(rows):
            b += f'<circle cx="{20+c*cell}" cy="{30+r*cell}" r="4" fill="#8a9a9a"/>'
    P = lambda p: (20 + p[0] * cell, 30 + p[1] * cell)
    for kind, p, q in draw:
        b += re.sub(r'^<svg[^>]*>|</svg>$', '', figure(kind, P(p), P(q), labs=(None, None), ext=cell * 0.8))
    for (c, r), lab in points.items():
        x, y = P((c, r))
        b += f'<circle cx="{x}" cy="{y}" r="9" fill="{INK}"/>' + T(x + 14, y - 12, lab, fs, anchor="start")
    return WR(svg._svg(40 + (cols - 1) * cell, 50 + (rows - 1) * cell, b))


import re  # noqa: E402


# ---------------------------------------------------------------- angles (G4)
def angle_split(parts, unknown=None, whole=None, R=200, fs=40, show_whole=True, right=False, start=0, write=None):
    """an angle at a vertex (bottom left) split by rays into parts (degrees, counterclockwise from the bottom ray).
    unknown: index of the part shown as '?' (or 'whole' for the total). whole: the label for the whole angle (an arc
    outside), e.g. '90°'. right: draw the right-angle square. Rays are drawn with arrows."""
    tot = sum(parts)
    vx, vy = 40, R + 40
    pad = 40
    b = ""
    a0 = start
    rays = [a0]
    for p in parts:
        a0 += p
        rays.append(a0)
    cols = [C1, C2, C3, C4]
    outside = []                                   # labels moved outside a thin part (assessment fix 7)
    # colored sectors for the parts
    acc = start
    for i, p in enumerate(parts):
        r = R * 0.42
        s0, s1 = math.radians(acc), math.radians(acc + p)
        x0, y0 = vx + r * math.cos(s0), vy - r * math.sin(s0)
        x1, y1 = vx + r * math.cos(s1), vy - r * math.sin(s1)
        large = 1 if p > 180 else 0
        b += f'<path d="M{vx},{vy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {large} 0 {x1:.1f},{y1:.1f} Z" fill="{cols[i % 4]}" stroke="none" opacity="0.9"/>'
        m = math.radians(acc + p / 2)
        lr = R * 0.62
        lab = "?" if unknown == i else f"{p}°"
        if 2 * lr * math.sin(math.radians(min(p, 179)) / 2) < fs * 1.15 and p < 90:
            lr = R + 14 + 0.32 * fs * len(lab)         # past the ray ends: the label no longer sits on the rays
            outside.append((vx + lr * math.cos(m), vy - lr * math.sin(m), 0.32 * fs * len(lab)))
        b += T(vx + lr * math.cos(m), vy - lr * math.sin(m) + fs * 0.36, lab, fs, fill=RED if unknown == i else INK)
        acc += p
    for a in rays:
        t = math.radians(a)
        ex, ey = vx + R * math.cos(t), vy - R * math.sin(t)
        b += f'<line x1="{vx}" y1="{vy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{INK}" stroke-width="3.4"/>' + _arrowhead(ex, ey, -a)
    if right:
        q = 22
        b += f'<path d="M{vx+q},{vy} L{vx+q},{vy-q} L{vx},{vy-q}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
    if show_whole and whole:
        r = R * 0.95 + 10
        s0, s1 = math.radians(start), math.radians(start + tot)
        x0, y0 = vx + r * math.cos(s0), vy - r * math.sin(s0)
        x1, y1 = vx + r * math.cos(s1), vy - r * math.sin(s1)
        b += f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 {1 if tot > 180 else 0} 0 {x1:.1f},{y1:.1f}" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="8 5"/>'
        m = math.radians(start + tot / 2)
        lr = r + 34
        b += T(vx + lr * math.cos(m), vy - lr * math.sin(m) + fs * 0.36, "?" if unknown == "whole" else whole, fs, fill=RED if unknown == "whole" else BLUE)
    b += f'<circle cx="{vx}" cy="{vy}" r="5" fill="{INK}"/>'
    # bounding box
    xs = [vx, vx + R + pad]
    ys = [vy + 12]
    for a in rays + [start + tot / 2]:
        t = math.radians(a)
        xs.append(vx + (R + 60) * math.cos(t))
        ys.append(vy - (R + 60) * math.sin(t))
    for x, y, hw in outside:
        xs += [x - hw, x + hw]
        ys += [y - fs * 0.6, y + fs * 0.6]
    x_min, x_max = min(xs) - 20, max(xs) + 10
    y_min, y_max = min(ys) - 4, max(ys) + 8
    w, h = x_max - x_min, y_max - y_min
    out = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x_min:.0f} {y_min:.0f} {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">{b}</svg>'
    return out


# ---------------------------------------------------------------- capacity (G4)
def container(kind, x, y, s=1.0, label=True, fill="#cfe8fb"):
    """a plain drawn container with its name: gallon (pitcher with handle), quart (carton), pint (small carton), cup (mug).
    (x, y) = bottom left. Returns (svg body, width)."""
    if kind == "gallon":
        w, h = 120 * s, 150 * s
        b = (f'<path d="M{x},{y} L{x},{y-h*0.7:.1f} Q{x},{y-h*0.82:.1f} {x+w*0.18:.1f},{y-h*0.82:.1f} L{x+w*0.4:.1f},{y-h*0.82:.1f} '
             f'L{x+w*0.4:.1f},{y-h:.1f} L{x+w*0.62:.1f},{y-h:.1f} L{x+w*0.62:.1f},{y-h*0.82:.1f} L{x+w*0.82:.1f},{y-h*0.82:.1f} '
             f'Q{x+w},{y-h*0.82:.1f} {x+w},{y-h*0.7:.1f} L{x+w},{y} Z" fill="{fill}" stroke="{INK}" stroke-width="2.6"/>'
             f'<path d="M{x+w*0.66:.1f},{y-h*0.78:.1f} Q{x+w*1.12:.1f},{y-h*0.78:.1f} {x+w*0.9:.1f},{y-h*0.5:.1f}" fill="none" stroke="{INK}" stroke-width="2.6"/>')
    elif kind == "quart":
        w, h = 64 * s, 120 * s
        b = (f'<rect x="{x}" y="{y-h*0.8:.1f}" width="{w}" height="{h*0.8:.1f}" fill="{fill}" stroke="{INK}" stroke-width="2.6"/>'
             f'<path d="M{x},{y-h*0.8:.1f} L{x+w*0.5:.1f},{y-h:.1f} L{x+w},{y-h*0.8:.1f}" fill="#eef6fd" stroke="{INK}" stroke-width="2.6"/>')
    elif kind == "pint":
        w, h = 50 * s, 84 * s
        b = (f'<rect x="{x}" y="{y-h*0.78:.1f}" width="{w}" height="{h*0.78:.1f}" fill="{fill}" stroke="{INK}" stroke-width="2.6"/>'
             f'<path d="M{x},{y-h*0.78:.1f} L{x+w*0.5:.1f},{y-h:.1f} L{x+w},{y-h*0.78:.1f}" fill="#eef6fd" stroke="{INK}" stroke-width="2.6"/>')
    else:  # cup
        w, h = 46 * s, 50 * s
        b = (f'<path d="M{x},{y-h:.1f} L{x+w*0.12:.1f},{y} L{x+w*0.88:.1f},{y} L{x+w},{y-h:.1f} Z" fill="{fill}" stroke="{INK}" stroke-width="2.6"/>'
             f'<path d="M{x+w*0.94:.1f},{y-h*0.8:.1f} Q{x+w*1.35:.1f},{y-h*0.55:.1f} {x+w*0.9:.1f},{y-h*0.3:.1f}" fill="none" stroke="{INK}" stroke-width="2.6"/>')
        w = w * 1.25
    if label:
        b += T(x + (w if kind != "cup" else w / 1.25) / 2, y + 26, kind, 22)
    return b, w


def containers(kinds, s=1.0, gap=22, eq=None, label=True):
    """containers in a row on one base line (bottom aligned). kinds: list of names; '=' draws an equals sign;
    eq unused."""
    H = 160 * s + 40
    x, b = 10, ""
    base = H - 36
    for k in kinds:
        if k == "=":
            b += T(x + 18, base - 50 * s, "=", 48)
            x += 50
            continue
        body, w = container(k, x, base, s, label)
        b += body
        x += w + gap
    return svg._svg(round(x - gap + 14), round(H), b)


def rect_lab(top, sidel, w=260, h=130, fs=26, fill="#fff1c9"):
    """a rectangle with its side lengths written outside (top and left)."""
    b = (f'<rect x="70" y="40" width="{w}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="3"/>'
         + T(70 + w / 2, 30, top, fs) + T(62, 40 + h / 2 + 9, sidel, fs, anchor="end"))
    return svg._svg(w + 84, h + 52, b)


def calc_frames(*lines_):
    """guided working: one short line each, {B} = answer box."""
    return "".join(frame(t.replace("{B}", BOX)) for t in lines_)


def eqs(*lines_, fs=36, gap=14):
    """working lines drawn as one picture (never wraps): '{B}' = a landscape write-in box (1.6 x as wide as tall).
    Each line is centered."""
    bh, bw = fs * 1.35, fs * 2.2
    rows, W = [], 0
    for t in lines_:
        parts = t.split("{B}")
        w = 0
        items = []
        for i, p in enumerate(parts):
            p = p.strip()
            if p:
                pw = len(p) * fs * 0.53 + 10
                items.append(("t", p, pw)); w += pw
            if i < len(parts) - 1:
                items.append(("b", None, bw + 12)); w += bw + 12
        rows.append((items, w)); W = max(W, w)
    b, y = "", 6
    for items, w in rows:
        x = 8 + (W - w) / 2
        cy = y + bh / 2
        for k, t, iw in items:
            if k == "t":
                b += T(x + iw / 2, cy + fs * 0.36, t, fs, w="400")
            else:
                b += f'<rect x="{x+6:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="5" fill="white" stroke="{INK}" stroke-width="2.4"/>'
            x += iw
        y += bh + gap
    return WR(svg._svg(round(W + 16), round(y - gap + 6), b))
