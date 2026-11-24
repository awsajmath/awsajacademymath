"""Shared drawings for the custom CCSS lessons of batch 4 (G3 line plot from inch measurements; G4 place value 10 times
and one tenth, multiply and divide multiples of 10, add tenths and hundredths, points lines segments rays, line plots
with fractions, angles are additive, customary capacity). Not a lesson (the leading underscore keeps it from loading).
Every picture uses svg._svg (width, height, viewBox). Pictures students write into carry data-write="1"."""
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
def tok(v):
    """a Fraction (or int) -> a token for _tok: 3, (1, 2) or ('m', 2, 1, 4). Reduced."""
    v = Fr(v)
    w, r = divmod(v.numerator, v.denominator)
    if r == 0:
        return str(w)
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


def tok_at(cx, cy, v, fs):
    """draw a number (int or Fraction) centered at cx."""
    t = tok(v)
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
def lplot(lo, hi, d, data=(), ppu=None, rows=None, blank=False, ring=None, caption="Length (inches)", fs=26, W=520,
          label=None, xh=30):
    """a line plot from lo to hi (whole numbers) with a tick every 1/d; every tick labeled (reduced: 1 1/2, not 1 2/4),
    or only the ticks in `label` (a set of Fractions; the others get a write-in box). data: Fractions, one X each.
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
            b += tok_at(x, lab_y, v, fs)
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
        b += T(Wt / 2, H + 12, caption, 20, w="400", fill="#444")
        H += 20
    out = svg._svg(round(Wt), round(H), b)
    return WR(out) if (blank or label is not None) else out


def show(vals, lo, hi, d, title, W=560, rows=None, label=None, per=3):
    """'Show the data': the data list (in rows of `per`) at the left, a blank line plot at the right (students draw X)."""
    cnt = {}
    for v in vals:
        cnt[Fr(v)] = cnt.get(Fr(v), 0) + 1
    rows = rows or max(cnt.values()) + 1
    lst = hgrid(vals, title=title, per=per)
    return WR(side(lst, lplot(lo, hi, d, blank=True, W=W, rows=rows, label=label), gap=30))


def hgrid(vals, fs=28, per=3, title=None, cw=None):
    """a data list in a yellow box, `per` values to a row (Fractions as mixed numbers)."""
    cw = cw or max(_tok_w(tok(v), fs) for v in vals) + 24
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
        b += tok_at(xo + 10 + c * cw + cw / 2, top + 4 + r * rh + rh / 2, v, fs)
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
