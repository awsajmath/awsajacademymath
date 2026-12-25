"""Shared drawings and helpers for the custom CCSS lessons of batch 2 (G2 length and data, G2 rectangles in rows and
columns, G3 properties of multiplication). Not a lesson (the leading underscore keeps it from auto-loading).
Pictures: rulers (inches and centimeters) with an object above, data tables, line plots, rectangles in rows and
columns, arrays with a split line. Every picture uses svg._svg (width, height, viewBox)."""
import svg
from lessons import BOX, SBOX, _gd
from defs._g2_w09 import TINT, bm, cmp, frame, eqn, vis, pick  # noqa: F401

F = 'font-family="Andika, sans-serif"'
INK = "#222"
QRED = "#d12f2f"
WR = lambda s: s if 'data-write' in s[:120] else s.replace('<svg ', '<svg data-write="1" ', 1)

COL = {"pencil": "#f2c300", "crayon": "#e04a3a", "ribbon": "#4f8fd6", "straw": "#7cc16b", "marker": "#8b6fc9",
       "eraser": "#f4a6b8", "glue": "#f7f7f7", "stick": "#c8955a", "brush": "#5fb3a8", "spoon": "#bfc7cf"}


def fit(pic, ar=9.0):
    """keep a picture at most `ar` times wider than tall (blank room above and below), so the sheet keeps it in a half-width
    cell (render_sheet2 gives a picture the whole row when it is wider than about 2.3 x its height)."""
    import re
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', pic)
    if not m: return pic
    W, H = float(m.group(1)), float(m.group(2))
    if W / H <= ar: return pic
    H2 = W / ar
    pad = (H2 - H) / 2
    pic = pic.replace(m.group(0), f'viewBox="0 {-pad:.1f} {W:g} {H2:.1f}"', 1)
    return re.sub(r'height="[\d.]+"', f'height="{H2:.1f}"', pic, count=1)


# ---------------------------------------------------------------- objects
def thing(kind, x0, x1, y, h=26, color=None):
    """an object lying from x0 to x1 (its two ends), y = top. Plain shapes, no clutter."""
    c = color or COL.get(kind, "#f2c300")
    L = x1 - x0
    if kind == "pencil":
        tip = min(30, L * 0.25)
        return (f'<rect x="{x0}" y="{y}" width="{min(14, L*0.1):.1f}" height="{h}" fill="#f4a6b8" stroke="{INK}" stroke-width="1.6"/>'
                f'<rect x="{x0+min(14, L*0.1):.1f}" y="{y}" width="{L-tip-min(14, L*0.1):.1f}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
                f'<polygon points="{x1-tip:.1f},{y} {x1:.1f},{y+h/2} {x1-tip:.1f},{y+h}" fill="#f6dcb4" stroke="{INK}" stroke-width="1.6"/>'
                f'<polygon points="{x1-tip*0.3:.1f},{y+h*0.35} {x1:.1f},{y+h/2} {x1-tip*0.3:.1f},{y+h*0.65}" fill="{INK}"/>')
    if kind == "crayon":
        tip = min(18, L * 0.25)
        return (f'<rect x="{x0}" y="{y}" width="{L-tip:.1f}" height="{h}" rx="3" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
                f'<rect x="{x0+L*0.2:.1f}" y="{y+4}" width="{L*0.45:.1f}" height="{h-8}" fill="white" opacity="0.6"/>'
                f'<polygon points="{x1-tip:.1f},{y+3} {x1:.1f},{y+h/2} {x1-tip:.1f},{y+h-3}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>')
    if kind == "marker":
        cap = min(34, L * 0.3)
        return (f'<rect x="{x0}" y="{y}" width="{L-cap:.1f}" height="{h}" rx="5" fill="white" stroke="{INK}" stroke-width="1.6"/>'
                f'<rect x="{x1-cap:.1f}" y="{y-2}" width="{cap:.1f}" height="{h+4}" rx="6" fill="{c}" stroke="{INK}" stroke-width="1.6"/>')
    if kind == "eraser":
        return (f'<rect x="{x0}" y="{y-4}" width="{L:.1f}" height="{h+8}" rx="7" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
                f'<rect x="{x0+L*0.3:.1f}" y="{y-4}" width="{L*0.4:.1f}" height="{h+8}" fill="#4f8fd6" stroke="{INK}" stroke-width="1.2"/>')
    if kind == "glue":
        cap = min(26, L * 0.25)
        return (f'<rect x="{x0}" y="{y-3}" width="{L-cap:.1f}" height="{h+6}" rx="5" fill="#fff6c9" stroke="{INK}" stroke-width="1.6"/>'
                f'<rect x="{x1-cap:.1f}" y="{y-5}" width="{cap:.1f}" height="{h+10}" rx="5" fill="#e04a3a" stroke="{INK}" stroke-width="1.6"/>')
    if kind == "straw":
        body = f'<rect x="{x0}" y="{y+h*0.25:.1f}" width="{L:.1f}" height="{h*0.5:.1f}" fill="white" stroke="{INK}" stroke-width="1.6"/>'
        s = x0 + 6
        while s < x1 - 8:
            body += f'<line x1="{s:.1f}" y1="{y+h*0.25:.1f}" x2="{s+8:.1f}" y2="{y+h*0.75:.1f}" stroke="{c}" stroke-width="4"/>'
            s += 16
        return body
    if kind == "brush":
        head = min(30, L * 0.25)
        return (f'<rect x="{x0}" y="{y+h*0.3:.1f}" width="{L-head:.1f}" height="{h*0.4:.1f}" rx="3" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
                f'<path d="M{x1-head:.1f},{y+h*0.2:.1f} L{x1:.1f},{y+h*0.45:.1f} L{x1:.1f},{y+h*0.55:.1f} L{x1-head:.1f},{y+h*0.8:.1f} Z" fill="#7a5230" stroke="{INK}" stroke-width="1.6"/>')
    if kind == "stick":
        return f'<rect x="{x0}" y="{y+h*0.2:.1f}" width="{L:.1f}" height="{h*0.6:.1f}" rx="{h*0.3:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
    # ribbon, strip, any other: a plain colored bar
    return f'<rect x="{x0}" y="{y}" width="{L:.1f}" height="{h}" rx="3" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'


# ---------------------------------------------------------------- rulers
UNIT_WORD = {"in": "inches", "cm": "centimeters", "ft": "feet"}


def ruler_body(x0, y, n, ppu, unit="in", h=50, halves=False, fs=24):
    """a ruler from 0 to n at x0 (the 0 mark), top at y. ppu = pixels per unit. Every whole unit labeled."""
    pad = 12
    fs = min(fs, ppu * 0.66)
    b = (f'<rect x="{x0-pad}" y="{y}" width="{n*ppu+2*pad:.1f}" height="{h}" rx="3" fill="#fdf3c4" stroke="{INK}" stroke-width="1.8"/>')
    for i in range(n + 1):
        x = x0 + i * ppu
        b += f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y+h*0.42:.1f}" stroke="{INK}" stroke-width="1.8"/>'
        b += f'<text x="{x:.1f}" y="{y+h*0.42+fs:.1f}" {F} font-size="{fs}" text-anchor="middle">{i}</text>'
        if halves and i < n:
            xh = x + ppu / 2
            b += f'<line x1="{xh:.1f}" y1="{y}" x2="{xh:.1f}" y2="{y+h*0.25:.1f}" stroke="{INK}" stroke-width="1.3"/>'
    return b


def measure(kind, length, unit="in", n=None, ppu=None, start=0, guides=True, color=None, word=False, h=30):
    """one object lying above a ruler. length and start in units (may be decimals: the end between two marks).
    Dashed guide lines drop from the object's ends to the ruler."""
    n = n or int(start + length + 1.5)
    ppu = ppu or (46 if unit == "in" else 32)
    x0 = 18
    oy, ry = 8, 8 + h + 12
    a, b = x0 + start * ppu, x0 + (start + length) * ppu
    body = thing(kind, a, b, oy, h=h, color=color)
    if guides:
        for x in (a, b):
            body += f'<line x1="{x:.1f}" y1="{oy+h/2:.1f}" x2="{x:.1f}" y2="{ry}" stroke="{QRED}" stroke-width="1.6" stroke-dasharray="4 3"/>'
    body += ruler_body(x0, ry, n, ppu, unit)
    W = x0 + n * ppu + 18
    if word:
        body += f'<text x="{x0+n*ppu+16:.0f}" y="{ry+30}" {F} font-size="20" fill="#555">{"inches" if unit == "in" else unit}</text>'
        W += 62
    return fit(svg._svg(W, ry + 52, body))


def measure_two(kind, inches, color=None, n_in=None):
    """one object above an inch ruler (top) and a centimeter ruler (bottom), both starting at 0 under its left end."""
    ppi = 56
    ppc = ppi / 2.54
    n_in = n_in or int(inches + 1)
    n_cm = int(n_in * 2.54)
    x0 = 22
    h = 26
    oy = 6
    r1 = oy + h + 12
    r2 = r1 + 48 + 14
    a, b = x0, x0 + inches * ppi
    body = thing(kind, a, b, oy, h=h, color=color)
    body += f'<line x1="{b:.1f}" y1="{oy+h/2:.1f}" x2="{b:.1f}" y2="{r2}" stroke="{QRED}" stroke-width="1.6" stroke-dasharray="4 3"/>'
    body += f'<line x1="{a:.1f}" y1="{oy+h/2:.1f}" x2="{a:.1f}" y2="{r2}" stroke="{QRED}" stroke-width="1.6" stroke-dasharray="4 3"/>'
    body += ruler_body(x0, r1, n_in, ppi, "in")
    body += f'<text x="{x0+n_in*ppi+16:.0f}" y="{r1+30}" {F} font-size="20" fill="#555">inches</text>'
    body += ruler_body(x0, r2, n_cm, ppc, "cm", fs=15)
    body += f'<text x="{x0+n_cm*ppc+16:.0f}" y="{r2+30}" {F} font-size="20" fill="#555">cm</text>'
    W = x0 + max(n_in * ppi, n_cm * ppc) + 84
    return fit(svg._svg(W, r2 + 50, body))


def cubes_vs(kind, small, big, s_small=34, s_big=68, color=None):
    """an object measured twice: a row of small cubes under it, then a row of big cubes (unit size matters)."""
    x0, h, oy = 14, 30, 8
    L = small * s_small
    body = thing(kind, x0, x0 + L, oy, h=h, color=color)
    y1 = oy + h + 10
    for i in range(small):
        body += f'<rect x="{x0+i*s_small}" y="{y1}" width="{s_small}" height="{s_small}" fill="#7cc16b" stroke="{INK}" stroke-width="1.4"/>'
    y2 = y1 + s_small + 10
    for i in range(big):
        body += f'<rect x="{x0+i*s_big}" y="{y2}" width="{s_big}" height="{s_big}" fill="#4f8fd6" stroke="{INK}" stroke-width="1.6"/>'
    return fit(svg._svg(x0 + L + 16, y2 + s_big + 6, body))


def objects_row(items, ppu=30, h=24, gap=22, label_w=96):
    """several objects in a column, left ends lined up, each with its name on the left (to compare by eye)."""
    body = ""
    W = 0
    for i, (name, kind, length) in enumerate(items):
        y = 6 + i * (h + gap)
        body += f'<text x="4" y="{y+h*0.72:.1f}" {F} font-size="19" font-weight="700">{name}</text>'
        body += thing(kind, label_w, label_w + length * ppu, y, h=h)
        W = max(W, label_w + length * ppu + 10)
    return svg._svg(W, 6 + len(items) * (h + gap) - gap + 8, body)


# ---------------------------------------------------------------- tables
def table(headers, rows, w=(150, 150), rh=50, fs=25, tall=False):
    """a data table: headers (2 or more), rows of values; None = an empty cell to write in."""
    cols = len(headers)
    ws = list(w) + [w[-1]] * (cols - len(w))
    W = sum(ws) + 4
    if tall: rh = min(66, max(rh, W / (1.35 * (len(rows) + 1))))   # not much wider than tall: the sheet keeps it in a half cell
    body = ""
    y = 2
    x = 2
    for j, hd in enumerate(headers):
        body += f'<rect x="{x}" y="{y}" width="{ws[j]}" height="{rh}" fill="#dcebfa" stroke="{INK}" stroke-width="2"/>'
        body += f'<text x="{x+ws[j]/2}" y="{y+rh/2+fs*0.36:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{hd}</text>'
        x += ws[j]
    blank = False
    for i, r in enumerate(rows):
        y = 2 + (i + 1) * rh
        x = 2
        for j, v in enumerate(r):
            body += f'<rect x="{x}" y="{y}" width="{ws[j]}" height="{rh}" fill="#fffef9" stroke="{INK}" stroke-width="2"/>'
            if v is None:
                blank = True
            else:
                body += f'<text x="{x+ws[j]/2}" y="{y+rh/2+fs*0.36:.1f}" {F} font-size="{fs}" text-anchor="middle">{v}</text>'
            x += ws[j]
    out = svg._svg(W, 4 + (len(rows) + 1) * rh, body)
    return WR(out) if blank else out


# ---------------------------------------------------------------- line plots
def line_plot(lo, hi, data=None, ppu=48, unit="inches", rows=None, blank=False, mark_q=None, title=None):
    """a line plot from lo to hi (whole numbers). data: list of values (one X each) or None. blank: empty plot to fill
    (data-write). mark_q: a value whose column gets a red ? (count it). Label under the line: Length (unit)."""
    data = data or []
    if rows is None:
        rows = 4 if not data else max(2, max(data.count(v) for v in set(data))) + 0.6
    x0, xr = 30, 16
    xs_h = 26
    top = 8 + (24 if title else 0)
    base = top + rows * xs_h + 10
    n = hi - lo
    W = x0 + n * ppu + 30
    body = ""
    if title:
        body += f'<text x="{W/2:.0f}" y="22" {F} font-size="19" font-weight="700" text-anchor="middle">{title}</text>'
    body += f'<line x1="{x0-xr}" y1="{base}" x2="{x0+n*ppu+xr}" y2="{base}" stroke="{INK}" stroke-width="2.4"/>'
    for i in range(n + 1):
        x = x0 + i * ppu
        body += f'<line x1="{x}" y1="{base-8}" x2="{x}" y2="{base+8}" stroke="{INK}" stroke-width="2.2"/>'
        body += f'<text x="{x}" y="{base+30}" {F} font-size="20" text-anchor="middle">{lo+i}</text>'
    cnt = {}
    for v in data:
        k = cnt.get(v, 0)
        cnt[v] = k + 1
        x = x0 + (v - lo) * ppu
        y = base - 18 - k * xs_h
        body += f'<text x="{x}" y="{y+9}" {F} font-size="26" font-weight="700" fill="#2a5db0" text-anchor="middle">X</text>'
    if mark_q is not None:
        x = x0 + (mark_q - lo) * ppu
        body += f'<rect x="{x-17}" y="{top-2}" width="34" height="{base-top-12}" fill="none" stroke="{QRED}" stroke-width="2" stroke-dasharray="5 4" rx="6"/>'
    body += f'<text x="{W/2:.0f}" y="{base+56}" {F} font-size="18" text-anchor="middle">Length ({unit})</text>'
    out = svg._svg(W, base + 64, body)
    return WR(out) if blank else out


# ---------------------------------------------------------------- rectangles in rows and columns
def rect_grid(rows, cols, cell=44, mode="full", fill="#fff1c9", shade=(), unequal=None):
    """a rectangle of rows x cols same-size squares.
    mode "full": every line drawn. "ticks": only the outline and small tick marks on the sides (students draw the lines,
    data-write). "rows": only the row lines (students draw the columns). "cols": only the column lines.
    "none": only the outline (students break it apart, data-write). shade: list of (r, c) squares to color.
    unequal: list of x positions (0..1) for column lines that are NOT equal (a non-example)."""
    W, H = cols * cell, rows * cell
    x0, y0 = 6, 6
    b = f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" fill="{fill}" stroke="{INK}" stroke-width="2.6"/>'
    for (r, c) in shade:
        b += f'<rect x="{x0+c*cell}" y="{y0+r*cell}" width="{cell}" height="{cell}" fill="#9fc6ef"/>'
    if unequal:
        for f in unequal:
            b += f'<line x1="{x0+W*f:.1f}" y1="{y0}" x2="{x0+W*f:.1f}" y2="{y0+H}" stroke="{INK}" stroke-width="1.8"/>'
        for r in range(1, rows):
            b += f'<line x1="{x0}" y1="{y0+r*cell}" x2="{x0+W}" y2="{y0+r*cell}" stroke="{INK}" stroke-width="1.8"/>'
    else:
        if mode in ("full", "rows"):
            for r in range(1, rows):
                b += f'<line x1="{x0}" y1="{y0+r*cell}" x2="{x0+W}" y2="{y0+r*cell}" stroke="{INK}" stroke-width="1.8"/>'
        if mode in ("full", "cols"):
            for c in range(1, cols):
                b += f'<line x1="{x0+c*cell}" y1="{y0}" x2="{x0+c*cell}" y2="{y0+H}" stroke="{INK}" stroke-width="1.8"/>'
        if mode in ("ticks", "rows", "cols"):
            for c in range(1, cols):
                if mode == "cols": break
                x = x0 + c * cell
                b += f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y0+9}" stroke="{INK}" stroke-width="2"/><line x1="{x}" y1="{y0+H-9}" x2="{x}" y2="{y0+H}" stroke="{INK}" stroke-width="2"/>'
            for r in range(1, rows):
                if mode == "rows": break
                y = y0 + r * cell
                b += f'<line x1="{x0}" y1="{y}" x2="{x0+9}" y2="{y}" stroke="{INK}" stroke-width="2"/><line x1="{x0+W-9}" y1="{y}" x2="{x0+W}" y2="{y}" stroke="{INK}" stroke-width="2"/>'
    out = svg._svg(W + 12, H + 12, b)
    return WR(out) if mode in ("ticks", "rows", "cols", "none") else out


def tile_row(n, cell=40, fill="#9fc6ef"):
    """n squares in one row (one row of a rectangle)."""
    b = "".join(f'<rect x="{4+i*cell}" y="4" width="{cell}" height="{cell}" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>' for i in range(n))
    return svg._svg(8 + n * cell, cell + 8, b)


# ---------------------------------------------------------------- arrays (G3)
def arr(rows, cols, split=None, r=11, gap=30, c1="#4f8fd6", c2="#f2c300", label=True):
    """an array of rows x cols dots. split = row index: rows above in c1, rows from it in c2, a red dashed line between."""
    b = ""
    lw = 0
    for i in range(rows):
        col = c2 if (split is not None and i >= split) else c1
        for j in range(cols):
            b += f'<circle cx="{lw+6+r+j*gap}" cy="{6+r+i*gap}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="1.4"/>'
    W = lw + 12 + 2 * r + (cols - 1) * gap
    if split is not None:
        y = 6 + r + (split - 0.5) * gap
        b += f'<line x1="0" y1="{y:.1f}" x2="{W}" y2="{y:.1f}" stroke="{QRED}" stroke-width="2.6" stroke-dasharray="7 5"/>'
    return svg._svg(W, 12 + 2 * r + (rows - 1) * gap, b)


def side(*pics, gap=40, words=None):
    """pictures side by side; words = labels under each."""
    import re
    dims = [(float(re.search(r'width="([\d.]+)"', s).group(1)), float(re.search(r'height="([\d.]+)"', s).group(1))) for s in pics]
    H = max(h for _, h in dims) + (30 if words else 0)
    slot = max(w for w, _ in dims)                    # equal slots, each picture centered in its slot
    x, body = 0, ""
    for i, (s, (w, h)) in enumerate(zip(pics, dims)):
        vb = re.search(r'viewBox="([^"]+)"', s).group(1)
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
        body += f'<svg x="{x+(slot-w)/2:.1f}" y="0" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
        if words:
            body += f'<text x="{x+slot/2:.1f}" y="{H-6}" {F} font-size="19" font-weight="700" text-anchor="middle">{words[i]}</text>'
        x += slot + gap
    return svg._svg(x - gap, H, body)


# ---------------------------------------------------------------- lesson finishing
def finish(L, notes):
    """attach the Guide D notes: notes = {"prereq": [dict, ...], "ido": [...], ...}; each dict goes to _gd.
    Also keeps an old-style `warm` (4 rows) made from warm4 for any renderer that still reads it."""
    for sec, lst in notes.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, g in zip(L[sec], lst):
            p["guide"] = _gd(**g)
    if "warm4" in L and "warm" not in L:
        L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
        L["warm_domains"] = [w["strand"] for w in L["warm4"]]
    return L


def sheet_guide(stems, support):
    return (f'<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, '
            f'You Do from ★, and the exit ticket alone.</p><h4>Sentence stems</h4><p>{stems}</p><h4>Support</h4><p>{support}</p>')


def warm_guide(strands, tier2):
    return _gd(intro="Warm-up: 4 boxes. Start with box 1.",
               point="Review of earlier skills, not today's lesson. Boxes 1 and 2 are easier, 3 and 4 harder. Rotate: " + ", ".join(strands) + ".",
               ell="Read each box aloud once. Point to the key word.", tier2=tier2,
               watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")


# ---------------------------------------------------------------- warm-up pictures
def nl_arrow(lo, hi, step, at, unit=None, label_every=1):
    """a number line lo..hi with tick marks every `step`, labels every `label_every` tick marks, a red arrow at `at`."""
    n = (hi - lo) // step
    unit = unit or max(26, min(60, 330 // n))
    x0 = 18
    b = f'<line x1="{x0}" y1="40" x2="{x0+n*unit}" y2="40" stroke="{INK}" stroke-width="2.4"/>'
    for i in range(n + 1):
        x = x0 + i * unit
        b += f'<line x1="{x}" y1="31" x2="{x}" y2="49" stroke="{INK}" stroke-width="2"/>'
        if i % label_every == 0:
            b += f'<text x="{x}" y="72" {F} font-size="18" text-anchor="middle">{lo+i*step}</text>'
    ax = x0 + (at - lo) / step * unit
    b += f'<path d="M{ax:.1f},34 L{ax-9:.1f},12 L{ax+9:.1f},12 Z" fill="{QRED}"/>'
    return svg._svg(x0 * 2 + n * unit, 80, b)


def poly(n, r=46, fill="#cfe3f5"):
    """a regular polygon with n sides."""
    import math
    pts = " ".join(f"{56+r*math.cos(math.pi*2*i/n-math.pi/2):.1f},{56+r*math.sin(math.pi*2*i/n-math.pi/2):.1f}" for i in range(n))
    return svg._svg(112, 112, f'<polygon points="{pts}" fill="{fill}" stroke="{INK}" stroke-width="2.6"/>')


def tally(n):
    """tally marks: groups of 5 (4 and a cross line)."""
    b, x = "", 8
    while n > 0:
        k = min(5, n)
        for i in range(min(4, k)):
            b += f'<line x1="{x+i*14}" y1="8" x2="{x+i*14}" y2="58" stroke="{INK}" stroke-width="3"/>'
        if k == 5:
            b += f'<line x1="{x-6}" y1="50" x2="{x+48}" y2="16" stroke="{INK}" stroke-width="3"/>'
        x += 76
        n -= k
    return svg._svg(x - 10, 66, b)


def frac_rect(parts, shaded, w=200, h=70):
    """a rectangle in equal parts with the first `shaded` parts colored."""
    b = ""
    for i in range(parts):
        b += f'<rect x="{4+i*w/parts:.1f}" y="4" width="{w/parts:.1f}" height="{h}" fill="{"#9fc6ef" if i < shaded else "white"}" stroke="{INK}" stroke-width="2.2"/>'
    out = svg._svg(w + 8, h + 8, b)
    return svg.whole_ring(out, 4, 4, w, h) if parts and shaded >= parts else out


def measure_set(items, unit="in", n=None, ppu=None, h=26, gap=14):
    """a set of objects, each in its own row with a letter (A, B, C), all starting at 0 above ONE ruler.
    items: [(letter, kind, length)]. Red dashed lines drop from each object's end to the ruler."""
    ppu = ppu or (46 if unit == "in" else 32)
    n = n or int(max(L for _, _, L in items) + 1.5)
    x0 = 44
    body = ""
    ry = 6 + len(items) * (h + gap)
    body += f'<line x1="{x0}" y1="4" x2="{x0}" y2="{ry}" stroke="{QRED}" stroke-width="1.6" stroke-dasharray="4 3"/>'
    for i, (lt, kind, L) in enumerate(items):
        y = 6 + i * (h + gap)
        body += f'<text x="6" y="{y+h*0.8:.1f}" {F} font-size="24" font-weight="700">{lt}</text>'
        body += thing(kind, x0, x0 + L * ppu, y, h=h)
        xe = x0 + L * ppu
        body += f'<line x1="{xe:.1f}" y1="{y+h/2:.1f}" x2="{xe:.1f}" y2="{ry}" stroke="{QRED}" stroke-width="1.6" stroke-dasharray="4 3"/>'
    body += ruler_body(x0, ry, n, ppu, unit)
    # the unit after the ruler's end, so the child knows which unit to write (audit G2: cm and inch tables in one lesson)
    body += f'<text x="{x0 + n * ppu + 18:.1f}" y="{ry + 36}" {F} font-size="22" font-weight="700" text-anchor="start">{unit}</text>'
    W = x0 + n * ppu + 16 + 40
    return fit(svg._svg(W, ry + 52, body))


def cmpb(n1, a, n2, b, diff="?", W=250, h=58, lw=96, wa=None, wb=None, fs=30):
    """comparison bars for half-width cells (bigger numbers than _g2_w09.cmp): n1 has a (shorter, top), n2 has b.
    The dashed gap is the difference with `diff` in it. a, b or diff may be '?' (red) or None (empty box to write in);
    wa / wb = drawn lengths when a value is not a number."""
    wa = wa or (a if isinstance(a, (int, float)) else 1)
    wb = wb or (b if isinstance(b, (int, float)) else 1)
    u = W / wb

    def cell(x, y, w, v, fill):
        if v is None:
            return f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        col = QRED if v == "?" else INK
        return (f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="2.4"/>'
                f'<text x="{x+w/2:.1f}" y="{y+h/2+fs*0.36:.1f}" {F} font-size="{fs}" font-weight="{700 if v == "?" else 400}" fill="{col}" text-anchor="middle">{v}</text>')
    y2 = h + 22
    body = (f'<text x="4" y="{4+h/2+8}" {F} font-weight="700" font-size="23">{n1}</text>' + cell(lw, 4, wa * u, a, TINT.get(n1, "#dcebfa"))
            + f'<text x="4" y="{y2+h/2+8}" {F} font-weight="700" font-size="23">{n2}</text>' + cell(lw, y2, wb * u, b, TINT.get(n2, "#e3f3dc")))
    gx = lw + wa * u
    body += f'<rect x="{gx:.1f}" y="4" width="{W-wa*u:.1f}" height="{h}" fill="none" stroke="#888" stroke-width="2" stroke-dasharray="7 5"/>'
    if diff is not None:
        col = QRED if diff == "?" else INK
        body += f'<text x="{gx+(W-wa*u)/2:.1f}" y="{4+h/2+fs*0.36:.1f}" {F} font-size="{fs}" font-weight="700" fill="{col}" text-anchor="middle">{diff}</text>'
    out = svg._svg(lw + W + 6, y2 + h + 4, body)
    return WR(out) if None in (a, b, diff) else out
