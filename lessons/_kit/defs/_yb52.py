"""Shared helpers for year batch yb52 (K W23: compare mass, compare volume, full and empty; G1 W23: draw and interpret
picture graphs (1-1 and 2, 5 and 10); G2 W23: draw picture graphs, interpret picture graphs, measure and draw accurately).
Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb36 / yb38 / yb16 note and sheet helpers and adds big, plain pictures: a level seesaw scale with an
object on one side and a tower of cubes on the other (mass in cubes), picture graphs (a table with a key, the same symbol
in every row, half symbols, empty rows to draw in), and empty glasses to draw a water level in. Every picture uses
svg._svg (width, height, viewBox)."""
import math
import svg
from lessons import BOX, SBOX, yes_no  # noqa: F401
from defs._yb36 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, frs, pick, wq, Wm, calc, nc, W,  # noqa: F401
                        choices, TF, tally, dtable, labeled, SF, HALF, mc, mixed, F, INK, RED, YEL, GRN, BLU)
from defs._yb38 import glass, glasses, thing, balance, pics, T  # noqa: F401
from defs._yb16 import on_ruler, draw_on  # noqa: F401

CUBE = "#e04f4f"
SLOT = 1.3          # invisible size slot per picture graph row, in row heights (bigger = the picture graph plans smaller)
SYMCOL = {"circle": "#f2c300", "square": "#5fb5ee", "triangle": "#7cc16b", "star": "#f6a04d", "heart": "#e46b8f"}


# ---------------------------------------------------------------- mass in cubes (K)
def cube_scale(kind, n, s=120, lab=True, fs=30, cube=34, W_=360):
    """a level seesaw scale: an object (kind) on the left, a tower of n cubes on the right (columns of 5, so 7 reads as
    5 and 2). n=None: the right side is empty (draw the cubes). lab: "n cubes" under the scale."""
    cols = 1 if not n else math.ceil(n / 5)
    th = max(s, 5 * cube if (n or 0) >= 5 else (n or 0) * cube) + 12
    py = th + 6                         # top of the plank
    lx, rx = W_ * 0.24, W_ * 0.74
    b = thing(kind, lx, py, s)
    for j in range(n or 0):
        c, r = j // 5, j % 5
        x = rx - cols * cube / 2 + c * cube
        b += f'<rect x="{x:.1f}" y="{py - (r + 1) * cube:.1f}" width="{cube}" height="{cube}" fill="{CUBE}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    cx = W_ / 2
    b += (f'<rect x="8" y="{py}" width="{W_ - 16}" height="12" rx="4" fill="#c98b4a" stroke="{INK}" stroke-width="2" data-cell="0"/>'
          f'<polygon points="{cx},{py + 12} {cx - 34},{py + 64} {cx + 34},{py + 64}" fill="#9aa3ad" stroke="{INK}" stroke-width="2" data-cell="0"/>')
    h = py + 70
    if lab:
        b += T(rx, h + fs * 0.9, (f"{n} cube" + ("s" if n != 1 else "")) if n else "", fs)
        h += fs + 14
    out = svg._svg(W_, round(h), b)
    return W(out) if n is None else nc(out)


def scales_ab(a, b, s=100, W_=250, cube=26, gap=30, **k):
    """two cube scales side by side, A and B under them (narrow scales so the pair stays big in a half cell)."""
    return labeled([cube_scale(*a, s=s, W_=W_, cube=cube, **k), cube_scale(*b, s=s, W_=W_, cube=cube, **k)], gap=gap)


def cube_tower(n, cube=34, col=CUBE):
    b = ""
    for j in range(n):
        c, r = j // 5, j % 5
        b += f'<rect x="{4 + c * cube}" y="{4 + (4 - r) * cube}" width="{cube}" height="{cube}" fill="{col}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    return nc(svg._svg(8 + math.ceil(n / 5) * cube, 8 + 5 * cube, b))


# ---------------------------------------------------------------- volume (K)
def eglass(kind="glass", s=1.3, label=None):
    """an empty container to draw the water level in."""
    return W(glass(0, kind, s, label=label))


# ---------------------------------------------------------------- picture graphs
_CLIP = [0]


def _sym(kind, cx, cy, s, col, part=1.0):
    """one picture graph symbol; part < 1 keeps only the left part (a half symbol)."""
    h = s / 2
    st = f'stroke="{INK}" stroke-width="2.2" data-cell="0"'
    if kind == "circle":
        body = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{h * 0.9:.1f}" fill="{col}" {st}/>'
    elif kind == "square":
        body = f'<rect x="{cx - h * 0.85:.1f}" y="{cy - h * 0.85:.1f}" width="{s * 0.85:.1f}" height="{s * 0.85:.1f}" fill="{col}" {st}/>'
    elif kind == "triangle":
        body = f'<polygon points="{cx:.1f},{cy - h * 0.9:.1f} {cx + h * 0.95:.1f},{cy + h * 0.8:.1f} {cx - h * 0.95:.1f},{cy + h * 0.8:.1f}" fill="{col}" {st}/>'
    elif kind == "star":
        pts = " ".join(f"{cx + (h if i % 2 == 0 else h * 0.45) * math.cos(math.radians(-90 + 36 * i)):.1f},"
                       f"{cy + (h if i % 2 == 0 else h * 0.45) * math.sin(math.radians(-90 + 36 * i)):.1f}" for i in range(10))
        body = f'<polygon points="{pts}" fill="{col}" {st}/>'
    else:
        body = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{h * 0.9:.1f}" fill="{col}" {st}/>'
    if part >= 1:
        return body
    # a half symbol: the left part of the shape as its own polygon (no clipPath: a slide deck repeats the same picture
    # on many slides, so a clipPath id is duplicated and the first copy sits on a hidden slide, which drew the whole
    # symbol with a line through it: audit G1 / G2 "half symbols drawn as whole symbols")
    if kind == "square":
        poly = [(cx - h * 0.85, cy - h * 0.85), (cx + h * 0.85, cy - h * 0.85), (cx + h * 0.85, cy + h * 0.85), (cx - h * 0.85, cy + h * 0.85)]
    elif kind == "triangle":
        poly = [(cx, cy - h * 0.9), (cx + h * 0.95, cy + h * 0.8), (cx - h * 0.95, cy + h * 0.8)]
    elif kind == "star":
        poly = [(cx + (h if i % 2 == 0 else h * 0.45) * math.cos(math.radians(-90 + 36 * i)),
                 cy + (h if i % 2 == 0 else h * 0.45) * math.sin(math.radians(-90 + 36 * i))) for i in range(10)]
    else:
        poly = [(cx + h * 0.9 * math.cos(math.radians(a)), cy + h * 0.9 * math.sin(math.radians(a))) for a in range(0, 360, 6)]
    xc = cx - h + s * part
    out = []
    for i, (x1, y1) in enumerate(poly):                # keep x <= xc (Sutherland-Hodgman, one edge)
        x2, y2 = poly[(i + 1) % len(poly)]
        in1, in2 = x1 <= xc + 1e-6, x2 <= xc + 1e-6
        if in1: out.append((x1, y1))
        if in1 != in2:
            t = (xc - x1) / (x2 - x1); out.append((xc, y1 + t * (y2 - y1)))
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in out)
    return f'<polygon points="{pts}" fill="{col}" {st}/>'


def key_svg(sym, text, s=40, fs=28, col=None, blank=False):
    """a picture graph key on its own: Key, the symbol, = text (blank: = an empty box to write in)."""
    col = col or SYMCOL.get(sym, "#f2c300")
    b = T(6, s / 2 + 10 + fs * 0.36, "Key:", fs, anchor="start")
    x = 6 + fs * 2.4
    b += _sym(sym, x + s / 2, s / 2 + 10, s, col)
    x += s + 12
    if blank:
        b += T(x, s / 2 + 10 + fs * 0.36, "=", fs, anchor="start")
        b += f'<rect x="{x + fs}" y="6" width="{s * 1.9:.0f}" height="{s + 8}" rx="4" fill="white" stroke="{INK}" stroke-width="2" data-cell="1"/>'
        x += fs + s * 1.9 + 8
        if text:
            b += T(x + 6, s / 2 + 10 + fs * 0.36, text, fs, anchor="start")
            x += 6 + len(text) * fs * 0.55
        return W(svg._svg(round(x + 8), s + 20, b))
    t = f"= {text}"
    b += T(x, s / 2 + 10 + fs * 0.36, t, fs, anchor="start")
    return nc(svg._svg(round(x + len(t) * fs * 0.52 + 10), s + 20, b))


def pictogram(cats, vals, sym="circle", key="1 child", head=("Fruit", "Number of children"), s=40, fs=26, cw0=None,
              slots=None, col=None, key_blank=False, show_key=True, rh=None, given=None, ghead="Number", slot=True):
    """a picture graph: a table with the category on the left and the same symbol repeated on the right, a key above it.
    vals: symbols per row (x.5 = a half symbol), or None for an empty row to draw in. slots: room for this many
    symbols per row (default: the most in any row, at least 5). key_blank: the key value is an empty box.
    given: the data in a middle column (numbers, or ("t", n) for tally marks), so one picture holds the table and the
    picture graph to draw (ghead: its heading, "Number" or "Tally")."""
    from defs._yb36 import tally_marks
    col = col or SYMCOL.get(sym, "#f2c300")
    rh = rh or s + 20
    cw0 = cw0 or max(130, int(max(len(str(c)) for c in list(cats) + [head[0]]) * fs * 0.58 + 26))
    n = slots or max(5, math.ceil(max([v for v in vals if v is not None] or [0])))
    gap = s * 0.22
    cw1 = max(int(n * (s + gap) + 24), int(len(head[1]) * fs * 0.55 + 20))
    cg = 0
    if given is not None:
        tw = [tally_marks(g[1], rh * 0.62, 11, 17, 0, 0)[1] for g in given if isinstance(g, tuple)]
        cg = max(int(len(ghead) * fs * 0.6 + 24), int(max(tw) + 30) if tw else 0, 100)
    keyh = s + 26 if show_key else 0
    Wt = cw0 + cg + cw1 + 4
    b = ""
    y0 = keyh + 2
    xs = 2 + cw0 + cg                                       # left edge of the symbol column
    if show_key:
        k = key_svg(sym, key, s=s, fs=fs, col=col, blank=key_blank)
        import re as _re
        kw = float(_re.search(r'viewBox="0 0 ([0-9.]+)', k).group(1))
        inner = k[k.index('>') + 1:k.rindex('</svg>')]
        b += f'<g transform="translate({Wt - kw - 2:.1f},0)">{inner}</g>'
    hf = "#dcebfa"
    colsx = [(2, cw0, head[0])] + ([(2 + cw0, cg, ghead)] if cg else []) + [(xs, cw1, head[1])]
    for x, w, t in colsx:
        b += f'<rect x="{x}" y="{y0}" width="{w}" height="{rh}" fill="{hf}" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
        b += f'<text x="{x + w / 2}" y="{y0 + rh / 2 + fs * 0.36:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>'
    write = key_blank
    for i, (c, v) in enumerate(zip(cats, vals)):
        y = y0 + (i + 1) * rh
        b += f'<rect x="2" y="{y}" width="{cw0}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
        b += f'<text x="{2 + cw0 / 2}" y="{y + rh / 2 + fs * 0.36:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{c}</text>'
        if cg:
            g = given[i]
            b += f'<rect x="{2 + cw0}" y="{y}" width="{cg}" height="{rh}" fill="#f7f7f7" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
            if isinstance(g, tuple):
                tb, tw_ = tally_marks(g[1], rh * 0.62, 11, 17, 0, 0)
                b += f'<g transform="translate({2 + cw0 + (cg - tw_) / 2:.1f},{y + rh * 0.19:.1f})">{tb}</g>'
            else:
                b += f'<text x="{2 + cw0 + cg / 2}" y="{y + rh / 2 + fs * 0.36:.1f}" {F} font-size="{fs}" text-anchor="middle">{g}</text>'
        # one invisible symbol-sized slot per row: the sheet sizes the picture graph so a symbol prints at the number space
        if slot: b += f'<rect x="{xs + 4}" y="{y + 1}" width="{1.5 * rh * SLOT:.0f}" height="{rh * SLOT:.0f}" fill="white" fill-opacity="0" stroke="none" data-cell="1"/>'
        if v is None:
            write = True
            b += f'<rect x="{xs}" y="{y}" width="{cw1}" height="{rh}" fill="none" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
            continue
        b += f'<rect x="{xs}" y="{y}" width="{cw1}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
        full, part = int(v), v - int(v)
        for k_ in range(full + (1 if part else 0)):
            cx = xs + 14 + s / 2 + k_ * (s + gap)
            b += _sym(sym, cx, y + rh / 2, s, col, part if k_ == full else 1.0)
    out = svg._svg(Wt + 2, y0 + (len(cats) + 1) * rh + 4, b).replace('<svg ', '<svg data-track="0" ', 1)
    return W(out) if write else nc(out)


def symrow(n, sym="circle", s=44, col=None):
    """n symbols in a row (x.5 = a half symbol at the end)."""
    col = col or SYMCOL.get(sym, "#f2c300")
    full, part = int(n), n - int(n)
    k = full + (1 if part else 0)
    b = "".join(_sym(sym, 6 + s / 2 + i * (s + 10), s / 2 + 6, s, col, part if i == full else 1.0) for i in range(k))
    return nc(svg._svg(round(12 + k * (s + 10)), s + 12, b))


# ---------------------------------------------------------------- tools (player)
def SC(l, r):
    return {"k": "scale", "mode": "balance", "left": l, "right": r}


def CT(n, rows=5):
    return {"k": "counters", "n": n, "rows": rows}


def CMP(a, b, la, lb):
    return {"k": "barmodel", "mode": "compare", "bars": [{"label": la, "value": a}, {"label": lb, "value": b}], "diff": "?", "answer": abs(a - b)}


def NT(a, b):
    return {"k": "numbertrack", "from": a, "to": b}


def JUG(*levels):
    return {"k": "jug", "scale": False, "jugs": list(levels)}


def GRID(c=10, r=6):
    return {"k": "grid", "cols": c, "rows": r}


def RUL(start, end, mm=True, length=15):
    return {"k": "ruler", "unit": "cm", "length": length, "start": start, "end": end, "mm": mm, "object": "stick"}


def lab_glass(level, word, kind="glass", s=1.1, fs=28):
    """one container with a word (or letter) under it; the picture widens to fit the word."""
    from defs._yb38 import place
    g = glass(level, kind, s)
    import re as _re
    gw, gh = (float(v) for v in _re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', g).groups())
    Wd = max(gw, len(word) * fs * 0.56 + 10)
    body, h = place(g, (Wd - gw) / 2, 0, gw)
    body += T(Wd / 2, h + fs + 4, word, fs)
    return nc(svg._svg(round(Wd), round(h + fs + 14), body))


def word_glasses(levels, words, kinds=None, s=1.1, gap=26, fs=28):
    kinds = kinds or ["glass"] * len(levels)
    return nc(svg.side_by_side(*[lab_glass(l, w, k, s, fs) for l, w, k in zip(levels, words, kinds)], gap=gap))


def cglass(level, w=90, h=150, write=False, label=None, fs=30, liquid="#8cc8f0"):
    """a plain straight glass of any width and height (same-height glasses of different widths)."""
    x0, y0 = 10, 10
    b = ""
    if level > 0:
        wy = y0 + h - (h - 6) * level
        b += f'<rect x="{x0 + 2}" y="{wy:.1f}" width="{w - 4}" height="{y0 + h - wy - 2:.1f}" fill="{liquid}" data-cell="0"/>'
    b += f'<path d="M{x0},{y0} L{x0},{y0 + h} L{x0 + w},{y0 + h} L{x0 + w},{y0}" fill="none" stroke="{INK}" stroke-width="3.4"/>'
    extra = 0
    if label:
        b += T(x0 + w / 2, y0 + h + fs + 8, label, fs)
        extra = fs + 12
    out = svg._svg(w + 20, h + 20 + extra, b)
    return W(out) if write else nc(out)


def glasses_ab(levels, kinds=None, s=1.15, gap=50):
    """containers side by side with A, B, C ... under them (bigger than glasses())."""
    kinds = kinds or ["glass"] * len(levels)
    return nc(svg.side_by_side(*[lab_glass(l, "ABCD"[i], k, s, 30) for i, (l, k) in enumerate(zip(levels, kinds))], gap=gap))
