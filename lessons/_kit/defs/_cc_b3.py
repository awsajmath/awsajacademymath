"""Shared drawings for the CCSS build lessons in batch 3 (G3, custom lessons #50 to #57).
Not a lesson file (leading underscore). Builds on svg.py and defs/_g4_fractions_b.py, defs/_g4_fractions.py,
defs/_w09_g3g4.py (imported, never edited):
  mchart    a multiplication chart (part or all of 1 to 10), cells shaded, ringed or left blank to fill
  iotable   an input-output table (In and Out rows) with an optional rule box
  bar       a bar model: segments with labels, a bracket for the whole above (or below)
  cmpbars   a comparison bar model: two bars from the same start, the difference bracketed
  area      a rectangle of unit squares (or plain) with side lengths, an optional split into two colored parts
  lshape    a rectilinear (L) shape made of two rectangles, with side lengths and an optional split line
  dial      a kitchen scale with a round dial (g or kg)
  pitcher       a measuring pitcher with a scale in ml (or l)
  ruler_in  an inch ruler with half and quarter inch marks and an object lined up at 0
  icon      simple pictures of everyday objects (apple, clip, melon, book, rice, cup, bucket, bottle, spoon ...)
"""
import math
import svg
from defs._g4_fractions_b import C1, C2, C3, C4, C5, RED, caption
from defs._g4_fractions import row, col

F = "Andika, sans-serif"
INK = "#222"
BLUE_L = "#9fd0f2"
__all__ = ["mchart", "iotable", "bar", "cmpbars", "area", "lshape", "dial", "jug", "ruler_in", "icon", "lab", "row", "col",
           "C1", "C2", "C3", "C4", "C5", "RED", "caption", "T", "wr"]


def T(x, y, t, fs=22, w="700", fill=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{F}" font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


def wr(s, on=True):
    """Mark a picture students write into (the sheet gives it more room)."""
    return s.replace('<svg ', '<svg data-write="1" ', 1) if on and 'data-write' not in s[:140] else s


def lab(pic, text, fs=24):
    return col(pic, caption(text, fs=fs, color=INK), gap=2)


def _box(x, y, w, h, fill="white", sw=2, dash=False):
    d = ' stroke-dasharray="6 4"' if dash else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"{d}/>'


# ---------------------------------------------------------------- multiplication chart
def mchart(rows=range(1, 11), cols=range(1, 11), cell=40, shade=None, ring=(), blanks=(), fs=None, write=False,
           hide_all=False, hl_col=None, hl_row=None):
    """A multiplication chart. Column headers across the top, row headers down the left; cell (r, c) holds r × c.
    shade: {(r, c): color}; ring: cells circled in red; blanks: cells left empty to fill (or hide_all: every product empty).
    hl_col / hl_row: a whole column or row lightly shaded (the chart is read down the columns)."""
    rows, cols = list(rows), list(cols)
    fs = fs or round(cell * .48)
    shade = dict(shade or {})
    x0, y0 = 4, 4
    W, H = x0 * 2 + cell * (len(cols) + 1), y0 * 2 + cell * (len(rows) + 1)
    b = _box(x0, y0, cell, cell, "#c9d3de")
    b += T(x0 + cell / 2, y0 + cell * .66, "×", fs)
    for j, c in enumerate(cols):
        x = x0 + cell * (j + 1)
        b += _box(x, y0, cell, cell, "#c9d3de" if c != hl_col else C5) + T(x + cell / 2, y0 + cell * .66, c, fs)
    for i, r in enumerate(rows):
        y = y0 + cell * (i + 1)
        b += _box(x0, y, cell, cell, "#c9d3de" if r != hl_row else C5) + T(x0 + cell / 2, y + cell * .66, r, fs)
        for j, c in enumerate(cols):
            x = x0 + cell * (j + 1)
            f = shade.get((r, c)) or ("#fff6c9" if c == hl_col or r == hl_row else "#fefefe")   # off-white: printed, not a write-in cell
            if (r, c) in blanks or hide_all: f = "#fff3b0"     # pale yellow: write the missing number here
            b += _box(x, y, cell, cell, f, sw=1.2)
            if not hide_all and (r, c) not in blanks:
                b += T(x + cell / 2, y + cell * .66, r * c, fs, "400")
    for (r, c) in ring:
        i, j = rows.index(r), cols.index(c)
        b += f'<circle cx="{x0 + cell * (j + 1.5):.1f}" cy="{y0 + cell * (i + 1.5):.1f}" r="{cell * .46:.1f}" fill="none" stroke="{RED}" stroke-width="3"/>'
    return wr(svg._svg(W, H, b), True)       # always roomy: the sheet gives write pictures more height


# ---------------------------------------------------------------- input-output table
def iotable(ins, outs, heads=("In", "Out"), cw=78, ch=62, hw=86, fs=30, rule=None, write=None):
    """A horizontal In / Out table. None in ins or outs = an empty cell to fill. rule: text for a rule box under the
    table ("Rule: add 4"), or "" for an empty rule box ("Rule: ____")."""
    n = len(ins)
    x0, y0 = 4, 4
    b = ""
    for k, (h, vals) in enumerate(((heads[0], ins), (heads[1], outs))):
        y = y0 + k * ch
        b += _box(x0, y, hw, ch, "#dbe8f5" if k == 0 else "#fde3c6", 2.5) + T(x0 + hw / 2, y + ch * .64, h, fs * .8)
        for i, v in enumerate(vals):
            x = x0 + hw + i * cw
            b += _box(x, y, cw, ch, "#fefefe" if v is not None else "#fff3b0", 2.5)
            if v is not None: b += T(x + cw / 2, y + ch * .66, v, fs)
    W = x0 * 2 + hw + n * cw
    H = y0 * 2 + 2 * ch
    if rule is not None:
        y = H + 14
        rw = 300
        rx = (W - rw) / 2
        b += f'<rect x="{rx:.1f}" y="{y}" width="{rw}" height="{ch}" rx="12" fill="#eef7e8" stroke="{INK}" stroke-width="2.5"/>'
        b += T(rx + 20, y + ch * .64, "Rule:", fs * .8, anchor="start")
        if rule: b += T(rx + 110, y + ch * .64, rule, fs * .9, anchor="start")
        H = y + ch + 6
    blank = any(v is None for v in list(ins) + list(outs)) or rule == ""
    return wr(svg._svg(W, H, b), blank if write is None else write)


# ---------------------------------------------------------------- bar models
def bar(segs, whole=None, w=480, h=58, fs=26, below=None, x0=10, fills=None):
    """A bar model. segs: list of (size, label) (or (size, label, fill)); sizes set the widths.
    whole: the label for a bracket over the whole bar ("?" or "450"). below: [(from_seg, to_seg, label)] parentheses
    under the bar over a run of segments (for a two-step problem: the part found in step 1)."""
    tot = sum(s[0] for s in segs)
    top = 54 if whole is not None else 8
    b, x = "", x0
    pal = fills or [C1, C2, C3, C4, C5]
    xs = []
    for i, s in enumerate(segs):
        sw = w * s[0] / tot
        f = s[2] if len(s) > 2 else pal[i % len(pal)]
        b += _box(x, top, sw, h, f, 2.5)
        b += T(x + sw / 2, top + h * .64, s[1], fs)
        xs.append((x, x + sw)); x += sw
    if whole is not None:
        b += _brace(x0, x0 + w, top - 8, up=True) + T(x0 + w / 2, top - 22, whole, fs)
    H = top + h + 8
    for (a, z, label) in below or []:
        y = top + h + 8
        b += _brace(xs[a][0], xs[z][1], y, up=False) + T((xs[a][0] + xs[z][1]) / 2, y + 40, label, fs)
        H = y + 50
    return svg._svg(x0 * 2 + w, H, b)


def _brace(x1, x2, y, up=True):
    d = -1 if up else 1
    return (f'<path d="M{x1 + 2:.1f} {y:.1f} L{x1 + 2:.1f} {y + 10 * d:.1f} L{x2 - 2:.1f} {y + 10 * d:.1f} L{x2 - 2:.1f} {y:.1f}" '
            f'fill="none" stroke="{INK}" stroke-width="2.5"/>')


def cmpbars(a, b_, la, lb, name_a="", name_b="", diff="?", w=440, h=56, fs=26, nw=110):
    """Two bars from the same start; the longer bar's extra part is bracketed with the difference label."""
    big = max(a, b_)
    x0, y0 = nw + 10, 8
    s = ""
    for k, (v, lv, nm, f) in enumerate(((a, la, name_a, C1), (b_, lb, name_b, C2))):
        y = y0 + k * (h + 16)
        ww = w * v / big
        s += _box(x0, y, ww, h, f, 2.5) + T(x0 + ww / 2, y + h * .64, lv, fs)
        if nm: s += T(x0 - 10, y + h * .64, nm, fs * .85, anchor="end")
    small = min(a, b_)
    xs, xe = x0 + w * small / big, x0 + w
    yb = y0 + 2 * h + 16
    k = 1 if b_ < a else 0
    yd = y0 + k * (h + 16)
    s += _box(xs, yd, xe - xs, h, "none", 2.5, dash=True)
    s += _brace(xs, xe, yb + 6, up=False) + T((xs + xe) / 2, yb + 44, diff, fs)
    return svg._svg(x0 + w + 12, yb + 54, s)


# ---------------------------------------------------------------- area
def area(rows, cols, s=40, grid=True, top=None, left=None, split=None, fills=(C1, C2), fill="white", write=False,
         ptop=None, unit_sq=False, hsplit=None, inner=None, plabels=None):
    """A rows × cols rectangle. grid=True draws the unit squares. top / left: side length labels ("6 cm").
    split=k: a thick line after column k, the two parts colored with fills; ptop=(label1, label2) labels each part's
    top side. hsplit=k: a thick line after row k (left labels via left=(label1, label2)).
    unit_sq=True draws one unit square key beside the shape."""
    lx = 70 if left is not None else 8
    ty = 46 if (top is not None or ptop) else 8
    W, H = cols * s, rows * s
    b = ""
    for r in range(rows):
        for c in range(cols):
            f = fill
            if split is not None: f = fills[0] if c < split else fills[1]
            if hsplit is not None: f = fills[0] if r < hsplit else fills[1]
            b += f'<rect x="{lx + c * s}" y="{ty + r * s}" width="{s}" height="{s}" fill="{f}"/>'
    if grid:
        for c in range(1, cols): b += f'<line x1="{lx + c * s}" y1="{ty}" x2="{lx + c * s}" y2="{ty + H}" stroke="#8d98a4" stroke-width="1.4"/>'
        for r in range(1, rows): b += f'<line x1="{lx}" y1="{ty + r * s}" x2="{lx + W}" y2="{ty + r * s}" stroke="#8d98a4" stroke-width="1.4"/>'
    b += f'<rect x="{lx}" y="{ty}" width="{W}" height="{H}" fill="none" stroke="{INK}" stroke-width="3.5"/>'
    if split is not None:
        b += f'<line x1="{lx + split * s}" y1="{ty - 4}" x2="{lx + split * s}" y2="{ty + H + 4}" stroke="{RED}" stroke-width="4"/>'
    if hsplit is not None:
        b += f'<line x1="{lx - 4}" y1="{ty + hsplit * s}" x2="{lx + W + 4}" y2="{ty + hsplit * s}" stroke="{RED}" stroke-width="4"/>'
    fs = 26
    if ptop and split is not None:
        b += T(lx + split * s / 2, ty - 14, ptop[0], fs) + T(lx + split * s + (cols - split) * s / 2, ty - 14, ptop[1], fs)
    elif top is not None:
        b += T(lx + W / 2, ty - 14, top, fs)
    if isinstance(left, (tuple, list)) and hsplit is not None:
        b += T(lx - 10, ty + hsplit * s / 2 + 9, left[0], fs, anchor="end")
        b += T(lx - 10, ty + hsplit * s + (rows - hsplit) * s / 2 + 9, left[1], fs, anchor="end")
    elif left is not None:
        b += T(lx - 10, ty + H / 2 + 9, left, fs, anchor="end")
    if inner:
        b += T(lx + W / 2, ty + H / 2 + 10, inner, 26)
    if plabels and split is not None:
        b += T(lx + split * s / 2, ty + H / 2 + 10, plabels[0], 26) + T(lx + split * s + (cols - split) * s / 2, ty + H / 2 + 10, plabels[1], 26)
    WW = lx + W + 10
    if unit_sq:
        b += f'<rect x="{WW + 20}" y="{ty + H - s}" width="{s}" height="{s}" fill="#fff6c9" stroke="{INK}" stroke-width="2"/>'
        b += T(WW + 20 + s / 2, ty + H - s - 10, "1 square unit", 16, "400")
        WW += s + 70
    return wr(svg._svg(WW, ty + H + 10, b), write)


def lshape(w1, h1, w2, h2, s=36, grid=True, split=True, labels=None, fills=(C1, C2), unit="", write=False, inner=False):
    """An L shape: rectangle A (w1 × h1 squares) on top, rectangle B (w2 × h2, w2 < w1) under it, lined up on the left.
    labels: which side lengths to print: 'top' (w1), 'right' (h1), 'bottom' (w2), 'left' (h1 + h2), 'step' (w1 - w2),
    'drop' (h2). Default: all the outside sides. split draws the line between A and B (colored parts)."""
    labels = labels if labels is not None else ("top", "right", "bottom", "left", "drop")
    u = f" {unit}" if unit else ""
    lx, ty = 70, 46
    b = ""
    cells = [(r, c, 0) for r in range(h1) for c in range(w1)] + [(h1 + r, c, 1) for r in range(h2) for c in range(w2)]
    for r, c, k in cells:
        f = fills[k] if split else "#fefefe"
        b += f'<rect x="{lx + c * s}" y="{ty + r * s}" width="{s}" height="{s}" fill="{f}" stroke="{"#8d98a4" if grid else f}" stroke-width="1.4"/>'
    X = lambda c: lx + c * s
    Y = lambda r: ty + r * s
    pts = [(X(0), Y(0)), (X(w1), Y(0)), (X(w1), Y(h1)), (X(w2), Y(h1)), (X(w2), Y(h1 + h2)), (X(0), Y(h1 + h2))]
    b += f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="3.5"/>'
    if split:
        b += f'<line x1="{X(0)}" y1="{Y(h1)}" x2="{X(w2)}" y2="{Y(h1)}" stroke="{RED}" stroke-width="4" stroke-dasharray="{"" if True else ""}"/>'
    fs = 26
    L = {"top": (X(w1 / 2), Y(0) - 14, f"{w1}{u}", "middle"), "right": (X(w1) + 10, Y(h1 / 2) + 9, f"{h1}{u}", "start"),
         "bottom": (X(w2 / 2), Y(h1 + h2) + 32, f"{w2}{u}", "middle"), "left": (X(0) - 10, Y((h1 + h2) / 2) + 9, f"{h1 + h2}{u}", "end"),
         "step": (X((w1 + w2) / 2), Y(h1) + 32, f"{w1 - w2}{u}", "middle"), "drop": (X(w2) + 10, Y(h1 + h2 / 2) + 9, f"{h2}{u}", "start")}
    for k in labels:
        x, y, t, a = L[k]
        b += T(x, y, t, fs, anchor=a)
    if inner:
        b += T(X(w1 / 2), Y(h1 / 2) + 10, "A", 30) + T(X(w2 / 2), Y(h1 + h2 / 2) + 10, "B", 30)
    return wr(svg._svg(X(w1) + 90, Y(h1 + h2) + 46, b), write)


# ---------------------------------------------------------------- mass and liquid volume
def dial(value, maxv=1000, major=100, minor=50, unit="g", r=110, label_every=None, write=False):
    """A kitchen scale: a round dial (0 at the top, clockwise to maxv just before the top) on a base and a pan.
    The red pointer shows value (None: no pointer). label_every: label every n units (default major)."""
    cx, cy = r + 20, r + 44
    b = f'<rect x="{cx - r * .8:.1f}" y="4" width="{r * 1.6:.1f}" height="16" rx="8" fill="#c9d3de" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<rect x="{cx - 12}" y="20" width="24" height="{cy - r - 30}" fill="#c9d3de" stroke="{INK}" stroke-width="2"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="{r + 14}" fill="#dfe6ee" stroke="{INK}" stroke-width="3"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="{INK}" stroke-width="2"/>'
    le = label_every or (major * 2 if maxv / major > 6 else major)
    labs = ""
    n = int(round(maxv / minor))
    for i in range(n):
        v = i * minor
        a = math.radians(360 * v / maxv - 90)
        big = abs(v / major - round(v / major)) < 1e-9
        r1 = r - (18 if big else 10)
        b += (f'<line x1="{cx + r * math.cos(a):.1f}" y1="{cy + r * math.sin(a):.1f}" x2="{cx + r1 * math.cos(a):.1f}" '
              f'y2="{cy + r1 * math.sin(a):.1f}" stroke="{INK}" stroke-width="{3 if big else 1.6}"/>')
        if abs(v / le - round(v / le)) < 1e-9:
            t = f"{v:g}"
            labs += T(cx + (r - 40) * math.cos(a), cy + (r - 40) * math.sin(a) + 8, t, 23).replace('<text ', '<text stroke="white" stroke-width="4" paint-order="stroke" ', 1)
    b += T(cx, cy - r * .22, unit, 24, fill="#555")
    if value is not None:
        a = math.radians(360 * value / maxv - 90)
        b += (f'<line x1="{cx}" y1="{cy}" x2="{cx + (r - 14) * math.cos(a):.1f}" y2="{cy + (r - 14) * math.sin(a):.1f}" '
              f'stroke="{RED}" stroke-width="5" stroke-linecap="round"/>')
    b += labs + f'<circle cx="{cx}" cy="{cy}" r="8" fill="{INK}"/>'
    return wr(svg._svg(2 * cx, cy + r + 18, b), write)


def jug(value, maxv=1000, major=100, minor=50, unit="mL", h=230, w=170, label_every=None, write=False):
    """A measuring pitcher with a scale on the left side; blue liquid up to value (None: empty)."""
    x0, y0 = 76, 20
    b = f'<path d="M{x0 + w} {y0 + 40} C{x0 + w + 60} {y0 + 40} {x0 + w + 60} {y0 + h * .55} {x0 + w} {y0 + h * .6}" fill="none" stroke="{INK}" stroke-width="10"/>'
    b += f'<path d="M{x0 + w} {y0 + 40} C{x0 + w + 60} {y0 + 40} {x0 + w + 60} {y0 + h * .55} {x0 + w} {y0 + h * .6}" fill="none" stroke="#eef3f8" stroke-width="5"/>'
    top = y0 + 20
    sh = h - 30                         # scale height from the bottom (0) to maxv
    bot = y0 + h
    if value:
        lv = bot - sh * value / maxv
        b += f'<rect x="{x0}" y="{lv:.1f}" width="{w}" height="{bot - lv:.1f}" fill="{BLUE_L}"/>'
        b += f'<line x1="{x0}" y1="{lv:.1f}" x2="{x0 + w}" y2="{lv:.1f}" stroke="#2f7fc0" stroke-width="3"/>'
    b += f'<path d="M{x0 - 8} {y0} L{x0} {top} L{x0} {bot} L{x0 + w} {bot} L{x0 + w} {y0}" fill="none" stroke="{INK}" stroke-width="3.5"/>'
    le = label_every or major
    n = int(round(maxv / minor))
    for i in range(1, n + 1):
        v = i * minor
        y = bot - sh * v / maxv
        big = abs(v / major - round(v / major)) < 1e-9
        b += f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + (30 if big else 16)}" y2="{y:.1f}" stroke="{INK}" stroke-width="{3 if big else 1.6}"/>'
        if abs(v / le - round(v / le)) < 1e-9:
            b += T(x0 - 10, y + 8, f"{v:g}", 24, anchor="end")
    b += T(x0 + w / 2, bot + 30, unit, 22)
    return wr(svg._svg(x0 + w + 64, bot + 40, b), write)


# ---------------------------------------------------------------- inch ruler
def _pencil(x1, x2, y, h=30, fill=C5, kind="pencil"):
    if kind == "bar":
        return f'<rect x="{x1:.1f}" y="{y:.1f}" width="{x2 - x1:.1f}" height="{h}" rx="4" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>'
    tip = min(36, (x2 - x1) * .25)
    return (f'<rect x="{x1:.1f}" y="{y:.1f}" width="{x2 - x1 - tip:.1f}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>'
            f'<rect x="{x1:.1f}" y="{y:.1f}" width="14" height="{h}" fill="#f4a6b8" stroke="{INK}" stroke-width="2.5"/>'
            f'<path d="M{x2 - tip:.1f} {y} L{x2:.1f} {y + h / 2} L{x2 - tip:.1f} {y + h} Z" fill="#f3d9b1" stroke="{INK}" stroke-width="2.5"/>'
            f'<path d="M{x2 - tip * .3:.1f} {y + h * .35} L{x2:.1f} {y + h / 2} L{x2 - tip * .3:.1f} {y + h * .65} Z" fill="{INK}"/>')


def ruler_in(inches=6, obj=None, u=84, start=0, quarter=True, kind="pencil", fill=C5, guide=True, write=False, arrow=None,
             labels=True):
    """An inch ruler (0 to inches) with half-inch and (quarter=True) quarter-inch marks. obj: the object's length in
    inches, drawn above the ruler from `start` (0 or a whole inch) with a dashed line down from its end.
    arrow: a value to point at with a red arrow under the ruler (for "what mark is this?")."""
    x0 = 30
    oy = 16
    ry = oy + 50 if obj else 16
    rh = 84
    b = ""
    if obj:
        b += _pencil(x0 + start * u, x0 + (start + obj) * u, oy, 34, fill, kind)
        if guide:
            for v in (start, start + obj):
                b += f'<line x1="{x0 + v * u:.1f}" y1="{oy + 30}" x2="{x0 + v * u:.1f}" y2="{ry}" stroke="{RED}" stroke-width="2" stroke-dasharray="5 4"/>'
    b += f'<rect x="{x0 - 16}" y="{ry}" width="{inches * u + 32}" height="{rh}" rx="4" fill="#fbeec6" stroke="{INK}" stroke-width="2.5"/>'
    step = 4 if quarter else 2
    for i in range(inches * step + 1):
        x = x0 + i * u / step
        k = 44 if i % step == 0 else 30 if (i * 2) % step == 0 else 18
        b += f'<line x1="{x:.1f}" y1="{ry}" x2="{x:.1f}" y2="{ry + k}" stroke="{INK}" stroke-width="{2.6 if i % step == 0 else 1.8}"/>'
        if i % step == 0 and labels:
            b += T(x, ry + rh - 8, i // step, 28)
    b += T(x0 + inches * u - 10, ry + rh - 34, "in", 16, "400", anchor="end") if False else ""
    H = ry + rh + 6
    if arrow is not None:
        x = x0 + arrow * u
        b += f'<path d="M{x:.1f} {ry + rh + 4} L{x - 10:.1f} {ry + rh + 26} L{x + 10:.1f} {ry + rh + 26} Z" fill="{RED}"/>'
        H += 26
    return wr(svg._svg(x0 * 2 + inches * u, H, b), write)


# ---------------------------------------------------------------- objects
def icon(name, s=110, label=None):
    """Simple object pictures, about s wide. Names: apple, clip, melon, book, rice, cup, bucket, bottle, spoon, pencil,
    bag, eraser, tank, dropper, car, chair, pool, can."""
    k = s / 100
    g = ""
    if name == "apple":
        g = (f'<circle cx="40" cy="58" r="30" fill="#e04b3c" stroke="{INK}" stroke-width="2.5"/><circle cx="60" cy="58" r="30" fill="#e04b3c" stroke="{INK}" stroke-width="2.5"/>'
             f'<ellipse cx="50" cy="58" rx="26" ry="28" fill="#e04b3c"/><path d="M50 30 L54 14" stroke="#6b4a2b" stroke-width="4"/>'
             f'<path d="M54 20 C66 10 76 16 78 20 C68 26 60 24 54 20 Z" fill="#5fae4a" stroke="{INK}" stroke-width="1.5"/>')
    elif name == "clip":
        g = (f'<path d="M35 80 L35 28 C35 14 60 14 60 28 L60 72 C60 82 45 82 45 72 L45 34" fill="none" stroke="#6d7b88" stroke-width="5" stroke-linecap="round"/>')
    elif name == "melon":
        g = (f'<ellipse cx="50" cy="55" rx="46" ry="34" fill="#4f9a3c" stroke="{INK}" stroke-width="2.5"/>'
             + "".join(f'<path d="M{x} 24 C{x - 8} 45 {x - 8} 66 {x} 87" fill="none" stroke="#2d6b22" stroke-width="5"/>' for x in (30, 50, 70)))
    elif name == "book":
        g = (f'<rect x="20" y="18" width="62" height="74" rx="4" fill="#5b8fd6" stroke="{INK}" stroke-width="2.5"/>'
             f'<rect x="20" y="18" width="12" height="74" fill="#3f6fb5" stroke="{INK}" stroke-width="2.5"/><rect x="42" y="34" width="30" height="12" fill="white"/>')
    elif name == "rice":
        g = (f'<path d="M24 30 L76 30 L84 92 L16 92 Z" fill="#efe2c2" stroke="{INK}" stroke-width="2.5"/>'
             f'<path d="M24 30 C30 16 70 16 76 30" fill="#e2d1a8" stroke="{INK}" stroke-width="2.5"/>'
             f'<rect x="30" y="52" width="40" height="22" fill="white" stroke="{INK}" stroke-width="1.5"/>'
             + T(50, 68, "rice", 16))
    elif name == "cup":
        g = (f'<path d="M24 30 L72 30 L66 88 L30 88 Z" fill="#f6b26b" stroke="{INK}" stroke-width="2.5"/>'
             f'<path d="M71 42 C88 42 88 70 68 72" fill="none" stroke="{INK}" stroke-width="5"/>')
    elif name == "bucket":
        g = (f'<path d="M18 34 L82 34 L74 92 L26 92 Z" fill="#5fb0e0" stroke="{INK}" stroke-width="2.5"/>'
             f'<path d="M18 34 C18 4 82 4 82 34" fill="none" stroke="{INK}" stroke-width="3"/><ellipse cx="50" cy="34" rx="32" ry="6" fill="#bfe2f5" stroke="{INK}" stroke-width="2"/>')
    elif name == "bottle":
        g = (f'<rect x="42" y="8" width="16" height="12" fill="#2f7fc0" stroke="{INK}" stroke-width="2"/>'
             f'<path d="M42 20 L58 20 L58 30 C70 34 70 40 70 46 L70 92 L30 92 L30 46 C30 40 30 34 42 30 Z" fill="#bfe2f5" stroke="{INK}" stroke-width="2.5"/>'
             f'<rect x="30" y="54" width="40" height="18" fill="white" stroke="{INK}" stroke-width="1.5"/>')
    elif name == "spoon":
        g = (f'<ellipse cx="50" cy="26" rx="14" ry="18" fill="#c9d3de" stroke="{INK}" stroke-width="2.5"/>'
             f'<rect x="46" y="44" width="8" height="48" rx="4" fill="#c9d3de" stroke="{INK}" stroke-width="2.5"/>')
    elif name == "dropper":
        g = (f'<rect x="42" y="10" width="16" height="22" rx="6" fill="#e04b3c" stroke="{INK}" stroke-width="2"/>'
             f'<path d="M44 32 L56 32 L56 70 L50 88 L44 70 Z" fill="#bfe2f5" stroke="{INK}" stroke-width="2.5"/>')
    elif name == "pencil":
        g = (f'<rect x="12" y="44" width="62" height="16" fill="{C5}" stroke="{INK}" stroke-width="2.5"/>'
             f'<path d="M74 44 L92 52 L74 60 Z" fill="#f3d9b1" stroke="{INK}" stroke-width="2.5"/>')
    elif name == "eraser":
        g = f'<rect x="22" y="40" width="56" height="26" rx="5" fill="#f4a6b8" stroke="{INK}" stroke-width="2.5"/>'
    elif name == "bag":
        g = (f'<rect x="18" y="34" width="64" height="56" rx="10" fill="#6aa86a" stroke="{INK}" stroke-width="2.5"/>'
             f'<path d="M34 34 C34 12 66 12 66 34" fill="none" stroke="{INK}" stroke-width="5"/>')
    elif name == "tank":
        g = (f'<rect x="12" y="26" width="76" height="62" fill="#bfe2f5" stroke="{INK}" stroke-width="2.5"/>'
             f'<rect x="12" y="40" width="76" height="48" fill="#7fc0ea"/><rect x="12" y="26" width="76" height="62" fill="none" stroke="{INK}" stroke-width="2.5"/>'
             f'<path d="M36 62 C44 54 56 54 62 62 C56 70 44 70 36 62 Z M62 62 L70 56 L70 68 Z" fill="#f6b26b" stroke="{INK}" stroke-width="1.5"/>')
    elif name == "can":
        g = (f'<rect x="30" y="22" width="40" height="66" rx="6" fill="#e04b3c" stroke="{INK}" stroke-width="2.5"/>'
             f'<ellipse cx="50" cy="24" rx="20" ry="5" fill="#c9d3de" stroke="{INK}" stroke-width="2"/><rect x="30" y="44" width="40" height="18" fill="white"/>')
    elif name == "chair":
        g = (f'<rect x="28" y="12" width="44" height="40" rx="4" fill="#b07a3a" stroke="{INK}" stroke-width="2.5"/>'
             f'<rect x="22" y="52" width="56" height="10" fill="#b07a3a" stroke="{INK}" stroke-width="2.5"/>'
             f'<path d="M26 62 L26 92 M74 62 L74 92" stroke="{INK}" stroke-width="5"/>')
    elif name == "pool":
        g = (f'<rect x="6" y="40" width="88" height="44" rx="8" fill="#7fc0ea" stroke="{INK}" stroke-width="2.5"/>'
             f'<path d="M14 58 C24 52 34 64 44 58 C54 52 64 64 74 58 C80 55 84 56 88 58" fill="none" stroke="white" stroke-width="3"/>')
    elif name == "car":
        g = (f'<path d="M8 66 L14 46 L32 44 L42 30 L70 30 L82 46 L94 50 L94 70 L8 70 Z" fill="#5b8fd6" stroke="{INK}" stroke-width="2.5"/>'
             f'<circle cx="28" cy="72" r="10" fill="{INK}"/><circle cx="76" cy="72" r="10" fill="{INK}"/>')
    pic = f'<g transform="scale({k:.3f})">{g}</g>'
    out = svg._svg(round(100 * k), round(100 * k), pic)
    return lab(out, label, fs=22) if label else out
