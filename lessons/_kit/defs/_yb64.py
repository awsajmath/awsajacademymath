"""Shared helpers for year batch yb64 (G2 W32: link multiplication and division, multiply a 2-digit number by a
1-digit number - no exchange, the 2, 4 and 8 times-tables; G3 W32: divide a 3-digit number by a 1-digit number,
measure in kilometres and metres; G4 W32: multiply a 3-digit number by a 2-digit number, estimate capacity, Roman
numerals to 1,000, square numbers; G5 W32: find pairs of values). Not a lesson (the leading underscore keeps it from
auto-loading).
Re-exports the yb48 note and sheet helpers and adds big, plain pictures:
  cg       a written column method grid with up to 5 place value columns (TTh Th H T O), write-in boxes, carried
           digits, a sign, lines and side labels (partial products)
  arr      counters in rows and columns (an array), optional ring around a row
  sqgrid   an n by m grid of squares (square numbers: n by n is a square)
  sqrow    several square grids side by side with a label under each
  cont     a plain container (glass, bottle, bucket, pitcher, cup) filled to a fraction, no scale, a label under it
  conts    a row of containers
  road     a long distance bar: place to place with the length written on it, or two parts (km + m)
  pwb      a big part-whole model
  shapes_eq  a shape equation: (circle) + (square) = 5, drawn shapes
Every picture uses svg._svg."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import svg
from lessons import BOX, SBOX, money_svg, coins_svg, notes_svg  # noqa: F401
from defs._yb48 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices,  # noqa: F401
                        tf_rows, vis, svgw, _lab, table, dnl, W, nc, T, F, INK, RED, YEL, GRN, BLU, FILL, GREY, BLUE_L)
from defs._yb40 import pw as _pw, WATER  # noqa: F401
from defs._yb39 import BX, WR, padx, PV_T, MC_T, COL_T, EQG_T, BAR_T, NL_T, PW_T  # noqa: F401
from defs._yb24 import pvc  # noqa: F401
from defs._yb36 import array as _array  # noqa: F401
from defs._yb47 import jug  # noqa: F401

CHEAD = {k: _PVT[k] for k in ("TTh", "Th", "H", "T", "O")}
KEYS = ["TTh", "Th", "H", "T", "O"]
ARR_T = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
JUG_T = lambda v, mx=1000, step=100: {"k": "jug", "value": v, "max": mx, "step": step, "unit": "ml"}
CONV_T = lambda pair: {"k": "convert", "pair": pair}
GRID_T = lambda c, r: {"k": "grid", "cols": c, "rows": r}


def cg(rows, n=3, lines=(1,), op=None, carry=None, side=None, cw=56, rh=58, fs=38, heads=True, write=None):
    """A column method grid with n place value columns (n up to 5: TTh Th H T O). rows: strings right-aligned into
    the columns; '?' is an empty write-in box, ' ' nothing. lines: row indexes with a line UNDER them.
    op: {row: '×'} a sign left of that row. carry: {(row, col): '1'} a small digit at the bottom of that cell.
    side: {row: 'text'} a label to the right of the row (e.g. '123 × 3')."""
    keys = KEYS[5 - n:]
    lx = 48
    op, carry, side = op or {}, carry or {}, side or {}
    sw = max([len(s) for s in side.values()] + [0]) * fs * 0.36 + (22 if side else 0)
    b, y = "", 3
    if heads:
        for c, k in enumerate(keys):
            b += (f'<rect x="{lx + c * cw}" y="{y}" width="{cw}" height="34" fill="{CHEAD[k]}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
                  + T(lx + c * cw + cw / 2, y + 25, k, 21 if len(k) < 3 else 18))
        y += 34
    wr = False
    for ri, s in enumerate(rows):
        s = (" " * n + s)[-n:]
        for c in range(n):
            x = lx + c * cw
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="#fefefe" stroke="#9aa3ad" stroke-width="1.2" data-cell="0"/>'
            ch = s[c]
            if ch == "?":
                wr = True
                b += BX(x + 7, y + 7, cw - 14, rh - 14, 1.8)
            elif ch.strip():
                b += T(x + cw / 2, y + rh / 2 + fs * 0.36, ch, fs, w="400")
            if (ri, c) in carry:
                b += T(x + cw / 2 + cw * 0.3, y + rh - 5, carry[(ri, c)], fs * 0.5, fill=BLU)
        if ri in op:
            b += T(lx / 2, y + rh / 2 + fs * 0.36, op[ri], fs)
        if ri in side:
            b += T(lx + n * cw + 14, y + rh / 2 + fs * 0.3, side[ri], fs * 0.6, w="700", fill="#555", anchor="start")
        y += rh
        if ri in lines:
            b += f'<line x1="{lx - 8}" y1="{y}" x2="{lx + n * cw + 6}" y2="{y}" stroke="{INK}" stroke-width="3.2"/>'
    if write is None:
        write = wr
    return WR(svg._svg(round(lx + n * cw + 8 + max(sw, 0)), round(y + 4), b), write)


def arr(rows, cols, r=17, gap=12, col=RED, ring=None):
    """counters in rows and columns (an array). ring: a row index to ring in blue (one group)."""
    s = _array(rows, cols, r=r, gap=gap, col=col)
    if ring is not None:
        sp = 2 * r + gap
        y = 8 + ring * sp
        ring_svg = (f'<rect x="4" y="{y + 1:.1f}" width="{cols * sp + 8:.1f}" height="{sp - 2:.1f}" rx="{sp / 2:.1f}" fill="none" '
                    f'stroke="{BLU}" stroke-width="3.5" data-cell="0"/>')
        s = s.replace("</svg>", ring_svg + "</svg>", 1)
    return nc(s)


def sqgrid(n, m=None, cell=34, fill="#9ecbe8", x0=4, y0=4, body_only=False):
    """an n (rows) by m (columns) grid of small squares; m defaults to n (a square)."""
    m = m or n
    b = ""
    for i in range(n):
        for j in range(m):
            b += (f'<rect x="{x0 + j * cell:.1f}" y="{y0 + i * cell:.1f}" width="{cell}" height="{cell}" fill="{fill}" '
                  f'stroke="{INK}" stroke-width="2" data-cell="0"/>')
    if body_only:
        return b
    return svg._svg(round(x0 * 2 + m * cell), round(y0 * 2 + n * cell), b)


def sqrow(dims, cell=30, gap=40, labels=None, fs=30, fills=None):
    """several grids side by side, bottoms lined up: dims = [(rows, cols), ...]; a label under each."""
    H = max(r for r, c in dims) * cell
    x, b = 6, ""
    for i, (r, c) in enumerate(dims):
        f = (fills or ["#9ecbe8"] * len(dims))[i]
        b += sqgrid(r, c, cell, f, x, 6 + H - r * cell, body_only=True)
        if labels:
            b += _lab(x + c * cell / 2, H + 12 + fs * 0.7, labels[i], fs)
        x += c * cell + gap
    return svg._svg(round(x - gap + 6), round(H + 12 + (fs * 1.5 if labels else 0)), b)


# ---------------------------------------------------------------- containers (capacity)
_SHAPES = {   # outline as a path in a 100 x 160 box (open top for glass, bucket, pitcher, cup)
    "glass": "M18 10 L28 156 L72 156 L82 10",
    "bottle": "M40 6 L60 6 L60 30 Q86 44 86 70 L86 156 L14 156 L14 70 Q14 44 40 30 Z",
    "bucket": "M6 30 L20 156 L80 156 L94 30",
    "jug": "M14 20 L14 156 L86 156 L86 20",
    "cup": "M10 70 L18 156 L82 156 L90 70",
    "tank": "M4 40 L4 156 L96 156 L96 40",
}


def cont(kind="glass", frac=0.5, lab=None, s=2.0, fs=26, mark=False):
    """a plain container filled to `frac` of its height (no scale). lab: text under it. mark: a dashed line at 1/2."""
    from math import isclose  # noqa: F401
    path = _SHAPES[kind]
    top = {"glass": 10, "bottle": 44, "bucket": 30, "jug": 20, "cup": 70, "tank": 40}[kind]
    bot = 156
    lvl = bot - (bot - top) * frac
    clip = f"yb64c{kind}{int(frac * 100)}{int(s * 10)}"
    closed = path if path.endswith("Z") else path + " Z"
    b = (f'<defs><clipPath id="{clip}"><path d="{closed}"/></clipPath></defs>'
         f'<rect x="0" y="{lvl:.1f}" width="100" height="{bot - lvl + 2:.1f}" fill="{WATER}" clip-path="url(#{clip})" data-cell="0"/>'
         f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    if kind == "bucket":
        b += f'<path d="M6 30 Q50 -14 94 30" fill="none" stroke="{INK}" stroke-width="3"/>'
    if kind == "jug":
        b += f'<path d="M86 40 C112 40 112 110 86 116" fill="none" stroke="{INK}" stroke-width="5"/>'
    if kind == "cup":
        b += f'<path d="M88 88 C108 88 108 128 84 130" fill="none" stroke="{INK}" stroke-width="5"/>'
    if mark:
        y = bot - (bot - top) / 2
        b += f'<line x1="0" y1="{y:.1f}" x2="100" y2="{y:.1f}" stroke="{RED}" stroke-width="2.5" stroke-dasharray="7 5"/>'
    w, h = 116 * s, (166 + (fs * 1.6 if lab else 0)) * s
    g = f'<g transform="scale({s})"><g transform="translate(6,4)">{b}</g></g>'
    if lab:
        g += T(w / 2, 168 * s + fs * 1.05, lab, fs)
    return svg._svg(round(w), round(h), g)


def conts(items, gap=26, **k):
    """a row of containers: items = [(kind, frac, label), ...]."""
    parts = [cont(kd, fr_, lb, **k) for kd, fr_, lb in items]
    return svg.side_by_side(*parts, gap=gap) if hasattr(svg, "side_by_side") else "".join(parts)


# ---------------------------------------------------------------- distance (km and m)
def road(a, b_, length, w=620, fs=30, parts=None):
    """a long bar from place a to place b_ with its length written above. parts: [(text, share), ...] splits the bar
    into colored parts (e.g. [("4 km", .8), ("800 m", .2)])."""
    x0, x1, y = 20, w - 20, 70
    out = T(x0 + 4, y + 56, a, fs * 0.8, anchor="start") + T(x1 - 4, y + 56, b_, fs * 0.8, anchor="end")
    if parts:
        x = x0
        cols = ["#fdeebd", "#cfe6fa", "#d6ecd0"]
        for i, (t, sh) in enumerate(parts):
            ww = (x1 - x0) * sh
            out += f'<rect x="{x:.1f}" y="{y - 16}" width="{ww:.1f}" height="32" fill="{cols[i % 3]}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
            out += T(x + ww / 2, y - 28, t, fs, fill=RED if "?" in t else INK)
            x += ww
    else:
        out += f'<rect x="{x0}" y="{y - 16}" width="{x1 - x0}" height="32" fill="#d9dde3" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        out += f'<line x1="{x0 + 10}" y1="{y}" x2="{x1 - 10}" y2="{y}" stroke="white" stroke-width="3" stroke-dasharray="16 12"/>'
        out += T((x0 + x1) / 2, y - 28, length, fs, fill=RED if "?" in str(length) else INK)
    for x in (x0, x1):
        out += f'<circle cx="{x}" cy="{y}" r="9" fill="{RED}" data-cell="0"/>'
    return svg._svg(w, y + 70, out)


def pwb(whole, parts, r=52):
    return _pw(whole, parts, r=r)


# ---------------------------------------------------------------- shape equations (pairs of values)
def _shape(kind, cx, cy, s, fill):
    if kind == "circle":
        return f'<circle cx="{cx}" cy="{cy}" r="{s / 2}" fill="{fill}" stroke="{INK}" stroke-width="3" data-cell="0"/>'
    if kind == "square":
        return f'<rect x="{cx - s / 2}" y="{cy - s / 2}" width="{s}" height="{s}" fill="{fill}" stroke="{INK}" stroke-width="3" data-cell="0"/>'
    p = f"{cx},{cy - s / 2} {cx + s / 2},{cy + s / 2} {cx - s / 2},{cy + s / 2}"
    return f'<polygon points="{p}" fill="{fill}" stroke="{INK}" stroke-width="3" data-cell="0"/>'


def shapes_eq(tokens, s=62, fs=52, gap=18):
    """tokens: e.g. ["circle", "+", "square", "=", "5"]: shapes are drawn, text is written."""
    fills = {"circle": "#f8cfca", "square": "#cfe6fa", "triangle": "#d6ecd0"}
    x, b, h = 6, "", s + 16
    for t in tokens:
        if t in fills:
            b += _shape(t, x + s / 2, h / 2, s, fills[t]); x += s + gap
        else:
            wd = len(t) * fs * 0.6
            b += T(x + wd / 2, h / 2 + fs * 0.36, t, fs); x += wd + gap
    return svg._svg(round(x), round(h), b)
