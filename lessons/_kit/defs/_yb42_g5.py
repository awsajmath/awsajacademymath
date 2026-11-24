"""Helpers for the yb42 G5 W19 lessons (decimal and fraction equivalents, fractions as division, use scale factors).
Not a lesson (leading underscore). Big, plain pictures: short division (bus stop) on squared paper with decimal
points and exchanged digits, pizzas (circles) shared into equal slices, shapes on squared paper with room to draw an
enlargement, ratio tables (original × scale factor = new), labeled rectangles in cm.
Every picture uses svg._svg; fractions in pictures are drawn stacked (defs._yb37.sfrac), never a/b."""
import svg
from defs._yb37 import sfrac, _t, INK, BAR, BAR2, W  # noqa: F401
from defs._yb37_dec import hsq, tbar, pvd  # noqa: F401

GRIDC = "#b9c7d6"
BLUE = "#2f6fd1"
SHAPE = "#bfe0f5"
SHAPE2 = "#ffd98a"


# ---------------------------------------------------------------- short division
def sdiv(divisor, dividend, quot=None, ex=None, cell=54, fs=34, boxes=False):
    """short division (bus stop) on squared paper. dividend: a string like "3.00" (the point gets no cell of its own:
    it sits on the line between two digits). quot: the answer string written above, aligned digit for digit
    (same length as dividend, may have spaces); None = empty. ex: {digit index: "2"} small exchanged digit in front
    of that dividend digit. boxes: empty answer boxes over every digit."""
    digs = [c for c in dividend if c != "."]
    pt = dividend.index(".") if "." in dividend else None
    n = len(digs)
    cols = n + 2
    x0, y0 = 6, 6
    H = cell * 2
    body = ""
    for i in range(cols + 1):
        body += f'<line x1="{x0 + i * cell}" y1="{y0}" x2="{x0 + i * cell}" y2="{y0 + H}" stroke="{GRIDC}" stroke-width="1.4"/>'
    for j in range(3):
        body += f'<line x1="{x0}" y1="{y0 + j * cell}" x2="{x0 + cols * cell}" y2="{y0 + j * cell}" stroke="{GRIDC}" stroke-width="1.4"/>'
    xd = x0 + cell  # divisor column
    yb = y0 + cell  # dividend row
    # bracket: vertical line left of the dividend, bar over it
    body += (f'<line x1="{xd + cell}" y1="{yb - 2}" x2="{xd + cell}" y2="{yb + cell}" stroke="{INK}" stroke-width="3.4"/>'
             f'<line x1="{xd + cell}" y1="{yb}" x2="{xd + cell + n * cell}" y2="{yb}" stroke="{INK}" stroke-width="3.4"/>')
    body += _t(xd + cell / 2, yb + cell / 2 + fs * 0.36, divisor, fs)
    for i, d in enumerate(digs):
        cx = xd + cell + i * cell + cell / 2
        body += _t(cx + (6 if ex and i in ex else 0), yb + cell / 2 + fs * 0.36, d, fs)
        if ex and i in ex:
            body += _t(cx - cell * 0.28, yb + cell / 2 - 2, ex[i], fs * 0.55, BLUE)
    if pt is not None:
        xp = xd + cell + pt * cell
        body += f'<circle cx="{xp}" cy="{yb + cell * 0.78}" r="5" fill="{INK}"/>'
        body += f'<circle cx="{xp}" cy="{yb - cell * 0.22}" r="5" fill="{INK}"/>'
    qd = [c for c in (quot or "") if c != "."]
    for i in range(n):
        cx = xd + cell + i * cell + cell / 2
        if boxes:
            body += f'<rect x="{cx - cell * 0.36:.1f}" y="{yb - cell * 0.9:.1f}" width="{cell * 0.72:.1f}" height="{cell * 0.76:.1f}" rx="4" fill="white" stroke="#555" stroke-width="2"/>'
        elif i < len(qd) and qd[i].strip():
            body += _t(cx, yb - cell / 2 + fs * 0.36, qd[i], fs, BLUE)
    return svg._svg(cols * cell + 12, H + 12, body)


# ---------------------------------------------------------------- pizzas (circles) shared out
def pizzas(n, k, give=0, r=60, gap=26, fs=22, lab=True):
    """n round pizzas, each cut into k equal slices (k people share them). give: in each pizza, the first `give`
    slices are colored for person 1. lab: a "1" in person 1's slices."""
    import math
    body = ""
    for p in range(n):
        cx, cy = 6 + r + p * (2 * r + gap), 6 + r
        body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fdeebd" stroke="{INK}" stroke-width="3"/>'
        for s in range(k):
            a0 = -math.pi / 2 + s * 2 * math.pi / k
            a1 = a0 + 2 * math.pi / k
            if s < give:
                x0_, y0_ = cx + r * math.cos(a0), cy + r * math.sin(a0)
                x1_, y1_ = cx + r * math.cos(a1), cy + r * math.sin(a1)
                big = 1 if (a1 - a0) > math.pi else 0
                body += (f'<path d="M{cx},{cy} L{x0_:.1f},{y0_:.1f} A{r},{r} 0 {big} 1 {x1_:.1f},{y1_:.1f} Z" '
                         f'fill="#f4a340" stroke="{INK}" stroke-width="2"/>')
                if lab:
                    am = (a0 + a1) / 2
                    body += _t(cx + r * 0.58 * math.cos(am), cy + r * 0.58 * math.sin(am) + fs * 0.36, "1", fs)
            if k > 1:
                body += f'<line x1="{cx}" y1="{cy}" x2="{cx + r * math.cos(a0):.1f}" y2="{cy + r * math.sin(a0):.1f}" stroke="{INK}" stroke-width="2.4"/>'
    return svg._svg(n * (2 * r + gap) - gap + 12, 2 * r + 12, body)


def share_items(n, k, w=560, r=17, fs=20):
    """n items (dates) dealt into k plates; the leftover items drawn in a dashed box to the right."""
    each, left = divmod(n, k)
    pw = 2 * r + 8
    per_row = 3
    rows = (each + per_row - 1) // per_row
    plate_w = per_row * pw + 16
    plate_h = rows * pw + 16
    body = ""
    for i in range(k):
        x = 6 + i * (plate_w + 14)
        body += f'<rect x="{x}" y="6" width="{plate_w}" height="{plate_h}" rx="16" fill="#f3f8f1" stroke="#888" stroke-width="2"/>'
        for j in range(each):
            cx = x + 8 + pw / 2 + (j % per_row) * pw
            cy = 6 + 8 + pw / 2 + (j // per_row) * pw
            body += f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r * 0.7:.1f}" ry="{r}" fill="#8a4b22" stroke="#4a2a12" stroke-width="1.6"/>'
    xl = 6 + k * (plate_w + 14) + 6
    if left:
        body += f'<rect x="{xl}" y="6" width="{left * pw + 16}" height="{pw + 16}" rx="10" fill="none" stroke="{BLUE}" stroke-width="2.4" stroke-dasharray="8,5"/>'
        for j in range(left):
            cx = xl + 8 + pw / 2 + j * pw
            body += f'<ellipse cx="{cx:.1f}" cy="{6 + 8 + pw / 2:.1f}" rx="{r * 0.7:.1f}" ry="{r}" fill="#8a4b22" stroke="#4a2a12" stroke-width="1.6"/>'
        body += _t(xl + (left * pw + 16) / 2, 6 + pw + 16 + fs + 4, "left", fs, BLUE)
    ww = xl + (left * pw + 22 if left else 0)
    return svg._svg(ww, max(plate_h, pw + 16 + fs + 8) + 12, body)


# ---------------------------------------------------------------- squared paper shapes
def gshape(cells, gw, gh, cell=30, fill=SHAPE, labels=None, fs=20, write=False, at=(0, 0), extra=()):
    """squared paper gw × gh with a shape made of grid squares. cells: list of (col, row) squares in the shape
    (offset by at). extra: more (cells, fill, at) shapes. labels: [(x, y, text)] in grid units.
    write: the picture is drawn on (it gets data-write)."""
    x0, y0 = 4, 4
    body = f'<rect x="{x0}" y="{y0}" width="{gw * cell}" height="{gh * cell}" fill="white"/>'
    shapes = [(cells, fill, at)] + list(extra)
    for cs, fl, (ax, ay) in shapes:
        for (c, r) in cs:
            body += f'<rect x="{x0 + (c + ax) * cell}" y="{y0 + (r + ay) * cell}" width="{cell}" height="{cell}" fill="{fl}"/>'
    for i in range(gw + 1):
        body += f'<line x1="{x0 + i * cell}" y1="{y0}" x2="{x0 + i * cell}" y2="{y0 + gh * cell}" stroke="{GRIDC}" stroke-width="1.3"/>'
    for j in range(gh + 1):
        body += f'<line x1="{x0}" y1="{y0 + j * cell}" x2="{x0 + gw * cell}" y2="{y0 + j * cell}" stroke="{GRIDC}" stroke-width="1.3"/>'
    for cs, fl, (ax, ay) in shapes:
        body += _outline(cs, ax, ay, x0, y0, cell)
    for (x, y, t) in (labels or []):
        body += _t(x0 + x * cell, y0 + y * cell + fs * 0.36, t, fs)
    s = svg._svg(gw * cell + 8, gh * cell + 8, body)
    return W(s) if write else s


def _outline(cells, ax, ay, x0, y0, cell):
    """thick outline round the edge of a set of grid squares."""
    S = set(cells)
    out = ""
    for (c, r) in S:
        X, Y = x0 + (c + ax) * cell, y0 + (r + ay) * cell
        if (c, r - 1) not in S: out += f'M{X},{Y} H{X + cell} '
        if (c, r + 1) not in S: out += f'M{X},{Y + cell} H{X + cell} '
        if (c - 1, r) not in S: out += f'M{X},{Y} V{Y + cell} '
        if (c + 1, r) not in S: out += f'M{X + cell},{Y} V{Y + cell} '
    return f'<path d="{out}" stroke="{INK}" stroke-width="3.4" stroke-linecap="square" fill="none"/>'


def rect_cells(w, h):
    return [(c, r) for c in range(w) for r in range(h)]


def scale(cells, k):
    """every grid square of a shape becomes k × k squares (the enlargement by scale factor k)."""
    return [(c * k + i, r * k + j) for (c, r) in cells for i in range(k) for j in range(k)]


# ---------------------------------------------------------------- ratio table and labeled rectangles
def rtable(heads, orig, new, sf=None, cw=120, rh=56, fs=26, lw=150):
    """a ratio table: a row of original lengths and a row of new lengths (None = empty box). heads: the column names.
    sf: the scale factor written on an arrow at the right (None = no arrow, "?" = a box)."""
    n = len(orig)
    x0, y0 = lw + 4, 4 + rh
    body = ""
    rows = [("", heads), ("original", orig), ("new", new)]
    for j, (lab, vals) in enumerate(rows):
        y = 4 + j * rh
        if j:
            body += _t(4 + lw - 10, y + rh / 2 + fs * 0.36, lab, fs * 0.9, anchor="end")
        for i, v in enumerate(vals):
            x = x0 + i * cw
            fill = "#eef3f9" if j == 0 else "white"
            body += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="2.2"/>'
            if v is None:
                body += f'<rect x="{x + 18}" y="{y + 8}" width="{cw - 36}" height="{rh - 16}" rx="4" fill="white" stroke="#555" stroke-width="2"/>'
            else:
                body += _t(x + cw / 2, y + rh / 2 + fs * 0.36, v, fs * (0.85 if j == 0 else 1))
    wtot = x0 + n * cw
    if sf is not None:
        xa = wtot + 18
        body += (f'<path d="M{xa},{y0 + rh / 2} C{xa + 46},{y0 + rh / 2} {xa + 46},{y0 + rh * 1.5} {xa},{y0 + rh * 1.5}" '
                 f'fill="none" stroke="{BLUE}" stroke-width="3"/>'
                 f'<path d="M{xa + 10},{y0 + rh * 1.5 - 8} L{xa},{y0 + rh * 1.5} L{xa + 10},{y0 + rh * 1.5 + 8}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
        if sf == "?":
            body += f'<text x="{xa + 50}" y="{y0 + rh + fs * 0.36}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="{BLUE}">×</text>'
            body += f'<rect x="{xa + 72}" y="{y0 + rh - 22}" width="62" height="44" rx="4" fill="white" stroke="#555" stroke-width="2"/>'
            wtot = xa + 140
        else:
            body += _t(xa + 52, y0 + rh + fs * 0.36, f"× {sf}", fs, BLUE, anchor="start")
            wtot = xa + 52 + fs * 2.4
    s = svg._svg(wtot + 6, 3 * rh + 8, body)
    return W(s) if (None in orig or None in new or sf == "?") else s


def lrect(wlab, hlab, w=260, h=130, fill=SHAPE, fs=26, name=None):
    """a rectangle with its length on top and its width on the left (cm labels as given strings)."""
    x0, y0 = 96, 46
    body = f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="3"/>'
    body += _t(x0 + w / 2, y0 - 14, wlab, fs)
    body += _t(x0 - 12, y0 + h / 2 + fs * 0.36, hlab, fs, anchor="end")
    if name:
        body += _t(x0 + w / 2, y0 + h / 2 + fs * 0.4, name, fs * 1.2)
    return svg._svg(x0 + w + 8, y0 + h + 8, body)


def two_rects(a, b, gap=60, fs=34):
    """two labeled rectangles side by side, bottoms lined up: a and b are (wlab, hlab, w, h, name, fill)."""
    out, x = "", 0
    H = max(a[3], b[3]) + 60
    for (wl, hl, w, h, nm, fl) in (a, b):
        x0 = x + 30 + fs * 2.4
        y0 = H - h - 6
        out += (f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{fl}" stroke="{INK}" stroke-width="3"/>'
                + _t(x0 + w / 2, y0 - 12, wl, fs) + _t(x0 - 10, y0 + h / 2 + fs * 0.36, hl, fs, anchor="end")
                + _t(x0 + w / 2, y0 + h / 2 + fs * 0.4, nm, fs * 1.2))
        x = x0 + w + gap
    return svg._svg(x - gap + 8, H, out)


def fbx(n=None, d=None):
    """a stacked fraction in sheet text with an answer box for the numerator and/or the denominator (None = box)."""
    from lessons import BOX
    return (f'<span class="sfrac fbox"><span class="fn">{BOX if n is None else n}</span>'
            f'<span class="fd">{BOX if d is None else d}</span></span>')
