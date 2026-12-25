"""Shared helpers for year batch yb47 (G2 W21: use a.m. and p.m., years months and days, draw polygons, use scales,
mass in kg and g, equivalent masses, capacity in L and mL, equivalent capacities; G3 W21: missing lengths and perimeter
of rectilinear shapes). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb38 / yb23 / yb18 note and sheet helpers and adds big, plain pictures: analog and digital clocks, a
day time line, a month calendar and a months chart, dot paper and square grids with polygons, number-line scales,
kg dials, balances with labeled weights, measuring pitchers in L and mL, a 1,000 bar model and labeled rectilinear shapes.
Every picture uses svg._svg."""
import math
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb38 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, pick, choices, TF, wq, Wm, nc, W,  # noqa: F401
                        labeled, calc, mc, tf_rows, T, weight, weights, dial2, digital, F, INK, RED, YEL, GRN, BLU, place)
from defs._k_w09 import trk  # noqa: F401

WATER = "#8cc8f0"
SOFT = "#fdf0c8"
GREY = "#8d98a4"


def svgw(w, h, b, write=False):
    out = nc(svg._svg(round(w), round(h), b))
    return W(out) if write else out


def _box(cx, cy, w=64, h=46):
    return f'<rect x="{cx-w/2:.1f}" y="{cy-h/2:.1f}" width="{w}" height="{h}" fill="white" stroke="{INK}" stroke-width="2.4"/>'


# ---------------------------------------------------------------- time
def clock(h=None, m=0, r=110, write=False):
    """a big analog clock: numbers 1 to 12, minute marks; h None = no hands (draw the hands)."""
    from clock import clock_svg                         # the one shared clock (Tim, 4 Dec)
    s = clock_svg(h if h is not None else 12, m, size=max(200, 2 * r + 16), hands=h is not None).replace('px" height=', '" height=', 1).replace('px" role=', '" role=', 1)
    return W(s) if write else nc(s)
    c = r + 8
    b = f'<circle cx="{c}" cy="{c}" r="{r}" fill="white" stroke="{INK}" stroke-width="5" data-cell="0"/>'
    for i in range(60):
        a = math.radians(i * 6)
        r1 = r - (14 if i % 5 == 0 else 7)
        b += (f'<line x1="{c + r1 * math.sin(a):.1f}" y1="{c - r1 * math.cos(a):.1f}" x2="{c + (r - 3) * math.sin(a):.1f}" '
              f'y2="{c - (r - 3) * math.cos(a):.1f}" stroke="{INK}" stroke-width="{3 if i % 5 == 0 else 1.4}"/>')
    if h is not None:
        am = math.radians(m * 6)
        ah = math.radians((h % 12) * 30 + m * 0.5)
        b += (f'<line x1="{c}" y1="{c}" x2="{c + r * .5 * math.sin(ah):.1f}" y2="{c - r * .5 * math.cos(ah):.1f}" stroke="{INK}" '
              f'stroke-width="9" stroke-linecap="round"/>'
              f'<line x1="{c}" y1="{c}" x2="{c + r * .8 * math.sin(am):.1f}" y2="{c - r * .8 * math.cos(am):.1f}" stroke="{BLU}" '
              f'stroke-width="6" stroke-linecap="round"/>')
    b += f'<circle cx="{c}" cy="{c}" r="7" fill="{INK}" data-cell="0"/>'
    b += svg.clock_numbers(c, c, r, 14, round(r * 0.24))   # over the hands, with a white edge: a hand never hides a number
    return svgw(2 * c, 2 * c, b, write)


def _sun(cx, cy, r=24):
    b = ""
    for i in range(8):
        a = math.radians(i * 45)
        b += (f'<line x1="{cx + (r + 6) * math.cos(a):.1f}" y1="{cy + (r + 6) * math.sin(a):.1f}" x2="{cx + (r + 16) * math.cos(a):.1f}" '
              f'y2="{cy + (r + 16) * math.sin(a):.1f}" stroke="#e0a000" stroke-width="4" stroke-linecap="round"/>')
    return b + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f6c700" stroke="#c99400" stroke-width="2" data-cell="0"/>'


def _moon(cx, cy, r=26, bg="#1f3a5f"):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f4e9a8" data-cell="0"/>'
            f'<circle cx="{cx + r * .45:.1f}" cy="{cy - r * .2:.1f}" r="{r * .9:.1f}" fill="{bg}" data-cell="0"/>')


def dclock(txt, w=250, h=104, fs=52, sky=None):
    """a digital clock showing txt (8:45). sky 'day' (sun on blue) or 'night' (moon on dark blue) beside it."""
    x0 = 4 + (100 if sky else 0)
    b = ""
    if sky == "day":
        b += f'<rect x="4" y="4" width="90" height="{h}" rx="12" fill="#bfe2fb" stroke="{INK}" stroke-width="2" data-cell="0"/>' + _sun(49, 4 + h / 2)
    elif sky == "night":
        b += f'<rect x="4" y="4" width="90" height="{h}" rx="12" fill="#1f3a5f" stroke="{INK}" stroke-width="2" data-cell="0"/>' + _moon(49, 4 + h / 2)
    b += (f'<rect x="{x0}" y="4" width="{w}" height="{h}" rx="16" fill="#e7ebef" stroke="{INK}" stroke-width="3" data-cell="0"/>'
          f'<rect x="{x0 + 14}" y="18" width="{w - 28}" height="{h - 28}" rx="8" fill="#1f2d3a" data-cell="0"/>'
          + T(x0 + w / 2, 18 + (h - 28) / 2 + fs * 0.36, txt, fs, fill="#9ef0a0"))
    return svgw(x0 + w + 4, h + 8, b)


def sky(kind, s=110):
    """a sky picture: 'day' (sun) or 'night' (moon and stars)."""
    if kind == "day":
        b = f'<rect x="4" y="4" width="{s}" height="{s}" rx="14" fill="#bfe2fb" stroke="{INK}" stroke-width="2" data-cell="0"/>' + _sun(4 + s / 2, 4 + s / 2, s * .22)
    else:
        b = (f'<rect x="4" y="4" width="{s}" height="{s}" rx="14" fill="#1f3a5f" stroke="{INK}" stroke-width="2" data-cell="0"/>'
             + _moon(4 + s / 2, 4 + s / 2, s * .24)
             + "".join(f'<circle cx="{4 + s * x:.1f}" cy="{4 + s * y:.1f}" r="3" fill="white" data-cell="0"/>' for x, y in ((.2, .2), (.8, .25), (.25, .8), (.78, .78))))
    return svgw(s + 8, s + 8, b)


def dayline(marks=(), w=460, fs=30):
    """one day as a time line: 12 midnight, 12 noon (middle), 12 midnight; the a.m. half (light) and the p.m. half
    (darker). marks = [(hours from midnight, label)] drawn as red arrows with labels above."""
    lift = (fs + 4) if any(len(m) > 2 and m[2] for m in marks) else 0
    x0, y = 40, 104 + lift
    X = lambda hrs: x0 + w * hrs / 24
    b = (f'<rect x="{x0}" y="{y - 30}" width="{w / 2}" height="30" fill="#fff3c4" stroke="{INK}" stroke-width="2" data-cell="0"/>'
         f'<rect x="{x0 + w / 2}" y="{y - 30}" width="{w / 2}" height="30" fill="#cfe0f5" stroke="{INK}" stroke-width="2" data-cell="0"/>'
         + T(x0 + w / 4, y - 8, "a.m.", fs) + T(x0 + 3 * w / 4, y - 8, "p.m.", fs))
    b += f'<line x1="{x0}" y1="{y}" x2="{x0 + w}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for hh in range(25):
        big_ = hh % 12 == 0
        b += f'<line x1="{X(hh):.1f}" y1="{y}" x2="{X(hh):.1f}" y2="{y + (18 if big_ else 9)}" stroke="{INK}" stroke-width="{3 if big_ else 1.6}"/>'
    for hh, lab in ((0, "12 midnight"), (12, "12 noon"), (24, "12 midnight")):
        b += T(X(hh), y + 22 + fs, lab, fs - 2, anchor="start" if hh == 0 else "end" if hh == 24 else "middle")
    b += _sun(x0 + w / 2, 26 + lift - (16 if lift else 0), 13)      # higher when the times have labels, so it covers none
    for m in marks:
        hh, lab = m[0], m[1]
        up = (m[2] if len(m) > 2 else 0) * (fs + 4)
        b += (f'<line x1="{X(hh):.1f}" y1="{y - 34 - up}" x2="{X(hh):.1f}" y2="{y - 2}" stroke="{RED}" stroke-width="4"/>'
              + T(X(hh), y - 40 - up, lab, fs - 2, fill=RED))
    return svgw(2 * x0 + w, y + 34 + fs, b)


DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
MONTHS = [("January", 31), ("February", 28), ("March", 31), ("April", 30), ("May", 31), ("June", 30), ("July", 31),
          ("August", 31), ("September", 30), ("October", 31), ("November", 30), ("December", 31)]


def calendar(name, start, ndays, ring=(), cell=92, ch=54, fs=28, shade_col=None):
    """a month calendar: 7 columns Sun to Sat; the 1st falls on column `start` (0 = Sunday). ring = dates circled;
    shade_col = a weekday column shaded (to count Mondays). Cells are wider than tall so it reads big in a wide cell."""
    rows = (start + ndays + 6) // 7
    b = (f'<rect x="4" y="4" width="{7 * cell}" height="50" fill="#2f6fd1" stroke="{INK}" stroke-width="2" data-cell="0"/>'
         + T(4 + 3.5 * cell, 40, name, 34, fill="white"))
    for i, d in enumerate(DAYS):
        x = 4 + i * cell
        b += (f'<rect x="{x}" y="54" width="{cell}" height="42" fill="#dfe9f7" stroke="{INK}" stroke-width="2" data-cell="0"/>'
              + T(x + cell / 2, 84, d, fs))
    for r in range(rows):
        for c in range(7):
            x, yy = 4 + c * cell, 96 + r * ch
            fill = "#fff3c4" if shade_col == c else "white"
            b += f'<rect x="{x}" y="{yy}" width="{cell}" height="{ch}" fill="{fill}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
            n = r * 7 + c - start + 1
            if 1 <= n <= ndays:
                b += T(x + cell / 2, yy + ch / 2 + fs * .36, n, fs)
                if n in ring:
                    b += f'<ellipse cx="{x + cell / 2}" cy="{yy + ch / 2}" rx="{cell * .34}" ry="{ch * .44}" fill="none" stroke="{RED}" stroke-width="3.5"/>'
    return svgw(8 + 7 * cell, 100 + rows * ch, b)


def months_chart(hide=(), cw=None, ch=70, fs=None, per=4):
    cw = cw or (176 if per > 2 else 230)
    fs = fs or (27 if per > 2 else 32)
    """the 12 months and their days (not a leap year) in a 3 by 4 chart; months in `hide` show a box for the days."""
    b = ""
    for i, (m, d) in enumerate(MONTHS):
        x, y = 4 + (i % per) * cw, 4 + (i // per) * ch
        b += (f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{"#fff8e1" if d != 28 else "#fde2e2"}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
              + T(x + 8, y + 28, m, fs - 2, anchor="start"))
        if m in hide:
            b += f'<rect x="{x + cw - 70}" y="{y + 32}" width="62" height="34" fill="white" stroke="{INK}" stroke-width="2"/>'
        else:
            b += T(x + cw - 10, y + 58, f"{d} days" if d != 28 else "28 or 29", fs - 2, w="400", anchor="end")
    rows = (12 + per - 1) // per
    return svgw(8 + per * cw, 8 + rows * ch, b, write=bool(hide))


def weeks(n, cell=40, fs=18):
    """n weeks as rows of 7 day squares (M T W T F S S), the row count written at the side."""
    lab = ["S", "M", "T", "W", "T", "F", "S"]
    b = ""
    for i, d in enumerate(lab):
        b += T(60 + i * cell + cell / 2, 22, d, fs)
    for r in range(n):
        y = 30 + r * (cell + 6)
        b += T(28, y + cell / 2 + 8, f"{r + 1}", 22, fill=BLU)
        for c in range(7):
            b += f'<rect x="{60 + c * cell}" y="{y}" width="{cell}" height="{cell}" fill="#fff3c4" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    return svgw(64 + 7 * cell, 34 + n * (cell + 6), b)


# ---------------------------------------------------------------- shapes
def dotpaper(cols=7, rows=5, cell=46, segs=(), pts=(), crosses=(), col=BLU, write=True, grid=False, r=4.2):
    """dot paper (or a square grid when grid=True). segs = [((c1, r1), (c2, r2)), ...] drawn as thick lines;
    pts = dots marked as red vertices; crosses = red x marks to join."""
    o = 18
    X = lambda c: o + c * cell
    Y = lambda rr: o + rr * cell
    b = ""
    if grid:
        for c in range(cols):
            b += f'<line x1="{X(c)}" y1="{Y(0)}" x2="{X(c)}" y2="{Y(rows - 1)}" stroke="#9fb4c8" stroke-width="1.6"/>'
        for rr in range(rows):
            b += f'<line x1="{X(0)}" y1="{Y(rr)}" x2="{X(cols - 1)}" y2="{Y(rr)}" stroke="#9fb4c8" stroke-width="1.6"/>'
    else:
        for c in range(cols):
            for rr in range(rows):
                b += f'<circle cx="{X(c)}" cy="{Y(rr)}" r="{r}" fill="#555" data-cell="0"/>'
    for (c1, r1), (c2, r2) in segs:
        b += f'<line x1="{X(c1)}" y1="{Y(r1)}" x2="{X(c2)}" y2="{Y(r2)}" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'
    for c, rr in pts:
        b += f'<circle cx="{X(c)}" cy="{Y(rr)}" r="8" fill="{RED}" data-cell="0"/>'
    for c, rr in crosses:
        b += (f'<line x1="{X(c) - 9}" y1="{Y(rr) - 9}" x2="{X(c) + 9}" y2="{Y(rr) + 9}" stroke="{RED}" stroke-width="4"/>'
              f'<line x1="{X(c) - 9}" y1="{Y(rr) + 9}" x2="{X(c) + 9}" y2="{Y(rr) - 9}" stroke="{RED}" stroke-width="4"/>')
    return svgw(2 * o + (cols - 1) * cell, 2 * o + (rows - 1) * cell, b, write)


def path(*pts, close=True):
    """segments joining the points in order (close=True joins the last back to the first)."""
    seq = list(pts) + ([pts[0]] if close else [])
    return [(seq[i], seq[i + 1]) for i in range(len(seq) - 1)]


SHAPE_FILL = {"triangle": "#cfe8c8", "square": "#cfe0f5", "rectangle": "#fde2c8", "pentagon": "#e6d6f2", "hexagon": "#fff3b0",
              "circle": "#fde2e2", "octagon": "#d8f0ee", "open": "white", "curved": "#fde2e2", "quad": "#e2ecd8"}


def shape(kind, s=130):
    """one plain 2D shape about s wide: triangle, square, rectangle, pentagon, hexagon, octagon, circle,
    open (3 sides, not joined), curved (a shape with a curved side), quad (a quadrilateral that is not a rectangle)."""
    f = SHAPE_FILL[kind]
    st = f'fill="{f}" stroke="{INK}" stroke-width="4" stroke-linejoin="round" data-cell="0"'
    c = 6 + s / 2
    w, h = s + 12, s + 12
    if kind == "circle":
        b = f'<circle cx="{c}" cy="{c}" r="{s / 2}" {st}/>'
    elif kind in ("pentagon", "hexagon", "octagon"):
        n = {"pentagon": 5, "hexagon": 6, "octagon": 8}[kind]
        off = -90 if n != 8 else -112.5
        P = [(c + s / 2 * math.cos(math.radians(off + 360 * i / n)), c + s / 2 * math.sin(math.radians(off + 360 * i / n))) for i in range(n)]
        b = f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" {st}/>'
    elif kind == "triangle":
        b = f'<polygon points="{c},{6} {6 + s},{6 + s * .87:.1f} 6,{6 + s * .87:.1f}" {st}/>'
        h = s * .87 + 12
    elif kind == "square":
        b = f'<rect x="6" y="6" width="{s}" height="{s}" {st}/>'
    elif kind == "rectangle":
        b = f'<rect x="6" y="6" width="{s * 1.5}" height="{s * .75}" {st}/>'
        w, h = s * 1.5 + 12, s * .75 + 12
    elif kind == "quad":
        b = f'<polygon points="{6 + s * .25},6 {6 + s},{6 + s * .15} {6 + s * .85},{6 + s} 6,{6 + s * .8}" {st}/>'
    elif kind == "open":
        b = f'<polyline points="{6 + s * .1},{6 + s * .2} {6 + s * .1},{6 + s} {6 + s},{6 + s} {6 + s * .6},{6 + s * .1}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    elif kind == "curved":
        b = f'<path d="M6,{6 + s} L{6 + s},{6 + s} L{6 + s},{6 + s * .45} Q{6 + s * .5},{6 - s * .35} 6,{6 + s * .45} Z" {st}/>'
    return svgw(w, h, b)


def shapes_abc(kinds, s=110, gap=40):
    return nc(labeled([shape(k, s) for k in kinds], gap=gap, fs=30))


# ---------------------------------------------------------------- scales (number lines)
def nline(lo, hi, n, labels="ends", arrows=(), boxes=(), w=380, fs=34, unit="", lab=None, write=None, hl=None):
    """a measuring scale as a number line from lo to hi with n equal intervals.
    labels: 'ends' (lo and hi), 'all' (every mark), 'none', or a list of mark indexes to label.
    lab: a function value -> text (default: the number, then the unit).
    arrows: mark positions k (k may be a fraction like 2.5) with a red arrow above; boxes: k with a write-in box
    under the mark (instead of a label). hl: one interval index drawn yellow (to show "1 interval")."""
    lab = lab or (lambda v: f"{v:,g}{(' ' + unit) if unit else ''}")
    x0, y = 46, 86
    step = w / n
    b = ""
    if hl is not None:
        b += f'<rect x="{x0 + hl * step:.1f}" y="{y - 16}" width="{step:.1f}" height="32" fill="#fff07a" data-cell="0"/>'
    b += f'<line x1="{x0}" y1="{y}" x2="{x0 + w}" y2="{y}" stroke="{INK}" stroke-width="3.4"/>'
    if labels == "ends":
        show = {0, n}
    elif labels == "all":
        show = set(range(n + 1))
    elif labels == "none":
        show = set()
    else:
        show = set(labels)
    for k in range(n + 1):
        x = x0 + k * step
        end = k in (0, n)
        b += f'<line x1="{x:.1f}" y1="{y - (20 if end else 14)}" x2="{x:.1f}" y2="{y + (20 if end else 14)}" stroke="{INK}" stroke-width="{3.4 if end else 2.4}"/>'
        v = lo + (hi - lo) * k / n
        if k in boxes:
            bw = min(80, step * 0.92)
            b += f'<rect x="{x - bw / 2:.1f}" y="{y + 24}" width="{bw:.1f}" height="46" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        elif k in show:
            b += T(x, y + 30 + fs, lab(v), fs)
    for k in arrows:
        x = x0 + k * step
        b += (f'<line x1="{x:.1f}" y1="{y - 64}" x2="{x:.1f}" y2="{y - 24}" stroke="{RED}" stroke-width="4.5"/>'
              f'<polygon points="{x:.1f},{y - 16} {x - 10:.1f},{y - 32} {x + 10:.1f},{y - 32}" fill="{RED}" data-cell="0"/>')
    out = svg._svg(round(2 * x0 + w), round(y + 40 + fs + (18 if boxes else 0)), b)
    wr = bool(boxes) if write is None else write
    return W(out) if wr else nc(out)


def kg_lab(v):
    """1.3 -> '1 kg 300 g'; 2 -> '2 kg'."""
    kg = int(v + 1e-9)
    g = round((v - kg) * 1000)
    return f"{kg} kg" if g == 0 else (f"{kg} kg {g} g" if kg else f"{g} g")


def kgline(lo, hi, n, **k):
    """a kg scale (labels like 1 kg, 2 kg)."""
    return nline(lo, hi, n, lab=lambda v: kg_lab(v), **k)


def kgdial(value, maxv=4, minor=0.1, r=130, fs=26):
    """a kitchen scale dial in kilograms: 0 at the top, long marks and numbers at each kg, short marks every `minor`."""
    s = dial2(value, maxv=maxv, major=1, minor=minor, unit="kg", r=r, label_every=1, fs=fs)
    return s


# ---------------------------------------------------------------- mass
def bal(left, right, tip="level", W_=400, fs=24, caps=(None, None)):
    """a balance with labeled weights: left / right = lists of labels ("1 kg", "100 g"). tip 'left' / 'right' (that side
    down: heavier) or 'level'."""
    def wt(cx, by, t, s):
        ww, hh = 58 * s, 46 * s
        return (f'<path d="M{cx - ww * .18:.1f},{by - hh} Q{cx:.1f},{by - hh - 18 * s:.1f} {cx + ww * .18:.1f},{by - hh}" fill="none" stroke="{INK}" stroke-width="4"/>'
                f'<polygon points="{cx - ww * .32:.1f},{by - hh} {cx + ww * .32:.1f},{by - hh} {cx + ww / 2:.1f},{by} {cx - ww / 2:.1f},{by}" fill="#4a4f57" stroke="{INK}" stroke-width="2" data-cell="0"/>'
                + T(cx, by - hh * .3, t, round(fs * s * (0.82 if len(t) > 4 else 1)), fill="white"))
    d = {"left": 20, "right": -20, "level": 0}[tip]
    cx, cy = W_ / 2, 150
    off = W_ / 2 - 92
    lx, ly, rx, ry = cx - off, cy + d, cx + off, cy - d
    b = (f'<polygon points="{cx - 34},{cy + 90} {cx + 34},{cy + 90} {cx + 9},{cy} {cx - 9},{cy}" fill="#9aa3ad" stroke="{INK}" stroke-width="2" data-cell="0"/>'
         f'<line x1="{lx}" y1="{ly}" x2="{rx}" y2="{ry}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="{cx}" cy="{cy}" r="9" fill="{INK}" data-cell="0"/>')
    for x, y, items in ((lx, ly, left), (rx, ry, right)):
        pw = 86
        b += (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 12}" stroke="{INK}" stroke-width="3"/>'
              f'<path d="M{x - pw},{y + 12} L{x + pw},{y + 12} Q{x},{y + 36} {x - pw},{y + 12} Z" fill="#c9ccd1" stroke="{INK}" stroke-width="2"/>')
        n = len(items)
        s = 1.6 if n == 1 else 1.1 if n <= 3 else 0.5
        per = n if n <= 3 else 5
        for i, t in enumerate(items):
            rr, cc = divmod(i, per)
            inrow = min(per, n - rr * per)
            # stacked rows sit a whole weight (with its handle) apart, so 10 small weights read as 2 rows of 5 (audit G2)
            b += wt(x + (cc - (inrow - 1) / 2) * 64 * s, y + 12 - rr * (50 if n <= 3 else 76) * s, t if n <= 3 else "", s)
    for x, y, cap in ((lx, ly, caps[0]), (rx, ry, caps[1])):
        if cap:
            b += T(x, cy + 128, cap, fs + 4, fill=BLU)
    return svgw(W_, cy + (140 if any(caps) else 96), b)


# ---------------------------------------------------------------- capacity
def jug(value, maxv=1000, n=10, labels=None, unit="mL", h=300, w=150, fs=32, write=False, lab=None, level_lab=False):
    """a measuring pitcher: a scale from 0 to maxv with n equal intervals on the left; water up to value (None / 0 = empty).
    labels: mark indexes to number ('all' = every mark, default: the top mark and the middle when it is whole).
    lab: a function value -> text (default '500 mL'; for liters use L_lab)."""
    lab = lab or (lambda v: f"{v:,g} {unit}")
    x0, y0 = round(fs * 4.3), 24
    bot = y0 + h
    sh = h - 26
    b = (f'<path d="M{x0 + w} {y0 + 40} C{x0 + w + 58} {y0 + 40} {x0 + w + 58} {y0 + h * .55} {x0 + w} {y0 + h * .6}" fill="none" stroke="{INK}" stroke-width="10"/>'
         f'<path d="M{x0 + w} {y0 + 40} C{x0 + w + 58} {y0 + 40} {x0 + w + 58} {y0 + h * .55} {x0 + w} {y0 + h * .6}" fill="none" stroke="#eef3f8" stroke-width="5"/>')
    if value:
        lv = bot - sh * value / maxv
        b += (f'<rect x="{x0}" y="{lv:.1f}" width="{w}" height="{bot - lv:.1f}" fill="{WATER}" data-cell="0"/>'
              f'<line x1="{x0}" y1="{lv:.1f}" x2="{x0 + w}" y2="{lv:.1f}" stroke="#2f7fc0" stroke-width="3"/>')
    b += f'<path d="M{x0 - 8} {y0} L{x0} {y0 + 16} L{x0} {bot} L{x0 + w} {bot} L{x0 + w} {y0}" fill="none" stroke="{INK}" stroke-width="4"/>'
    if labels is None:
        labels = [n] + ([n // 2] if n % 2 == 0 else [])
    elif labels == "all":
        labels = list(range(1, n + 1))
    for k in range(1, n + 1):
        v = maxv * k / n
        y = bot - sh * k / n
        b += f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + 36}" y2="{y:.1f}" stroke="{INK}" stroke-width="3"/>'
        if k in labels:
            b += T(x0 - 10, y + fs * .36, lab(v), fs, anchor="end")
    return svgw(x0 + w + 64, bot + 10, b, write)


def L_lab(v):
    """1300 -> '1 L 300 mL', 1000 -> '1 L', 500 -> '500 mL'."""
    l, ml = divmod(int(round(v)), 1000)
    if l and ml:
        return f"{l} L {ml} mL"
    return f"{l} L" if l else f"{ml} mL"


def bar1000(parts, whole="1,000 mL", w=560, h=66, fs=28, shade=(), fill="#cfe8c8", full=None):
    """a bar model: the whole on top, the parts below sized by value; a part None or '?' is a write-in box."""
    tot = sum(p if isinstance(p, (int, float)) else 0 for p in parts) or 1
    n_unknown = sum(1 for p in parts if not isinstance(p, (int, float)))
    known = sum(p for p in parts if isinstance(p, (int, float)))
    full = full or (1000 if "1,000" in str(whole) else tot)
    x0, y1, y2 = 6, 6, 6 + h + 10
    b = (f'<rect x="{x0}" y="{y1}" width="{w}" height="{h}" fill="#fff8e1" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
         + T(x0 + w / 2, y1 + h / 2 + fs * .36, whole, fs))
    x = x0
    rest = (full - known) / n_unknown if n_unknown else 0
    for i, p in enumerate(parts):
        v = p if isinstance(p, (int, float)) else rest
        pw = w * v / full
        b += f'<rect x="{x:.1f}" y="{y2}" width="{pw:.1f}" height="{h}" fill="{fill if isinstance(p, (int, float)) else "white"}" stroke="{INK}" stroke-width="2.6"/>'
        if isinstance(p, (int, float)):
            b += T(x + pw / 2, y2 + h / 2 + fs * .36, f"{p:,}", fs if pw > 70 else fs - 6)
        else:
            b += T(x + pw / 2, y2 + h / 2 + fs * .36, "?", fs + 4, fill=RED)
        x += pw
    return svgw(w + 12, y2 + h + 6, b)


def bottles(vals, s=1.0, fs=24, gap=46):
    """plain bottles in a row, each labeled with its amount (e.g. '200 mL')."""
    b, x = "", 6
    for t in vals:
        w, h = 74 * s, 150 * s
        b += (f'<path d="M{x + w * .35:.1f},6 L{x + w * .35:.1f},{6 + h * .16:.1f} Q{x:.1f},{6 + h * .22:.1f} {x:.1f},{6 + h * .34:.1f} L{x:.1f},{6 + h:.1f} '
              f'L{x + w:.1f},{6 + h:.1f} L{x + w:.1f},{6 + h * .34:.1f} Q{x + w:.1f},{6 + h * .22:.1f} {x + w * .65:.1f},{6 + h * .16:.1f} L{x + w * .65:.1f},6 Z" '
              f'fill="{WATER}" stroke="{INK}" stroke-width="3" data-cell="0"/>'
              + T(x + w / 2, 6 + h + fs + 8, t, fs))
        x += w + gap
    return svgw(x - gap + 6, 6 + 150 * s + fs + 16, b)


# ---------------------------------------------------------------- rectilinear shapes (G3)
def rshape(pts, labels, s=40, fs=36, fill="#e3effa", unit="cm", write=None, ticks=False, inner=None, at=None):
    """a rectilinear shape (lengths are labeled; the drawing need not be to scale). pts: corners in drawing units,
    going clockwise from the top left. labels: one per side (side i joins pts[i] to pts[i+1]): a number (printed with
    the unit), a string (printed as is), '?' (a red ? : the missing side), a letter 'a' / 'b' (in a red circle) or
    None (no label). at = {side: fraction along the side} moves a label (default the middle).
    Labels sit outside the shape."""
    at = at or {}
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    mx_, my_ = 112, 58
    ox, oy = mx_ - min(xs) * s, my_ - min(ys) * s
    P = [(ox + x * s, oy + y * s) for x, y in pts]
    b = f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="{fill}" stroke="{INK}" stroke-width="4" stroke-linejoin="miter" data-cell="0"/>'
    area2 = sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))
    sign = 1 if area2 > 0 else -1
    for i, labv in enumerate(labels):
        if labv is None:
            continue
        (x1, y1), (x2, y2) = P[i], P[(i + 1) % len(P)]
        f = at.get(i, 0.5)
        mx, my = x1 + (x2 - x1) * f, y1 + (y2 - y1) * f
        dx, dy = x2 - x1, y2 - y1
        ln = math.hypot(dx, dy) or 1
        nx, ny = sign * dy / ln, -sign * dx / ln
        horiz = abs(dy) < 1e-6
        if isinstance(labv, str) and len(labv) == 1 and labv.isalpha():
            cx, cy = mx + nx * 30, my + ny * 30
            b += (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="22" fill="white" stroke="{RED}" stroke-width="3" data-cell="0"/>'
                  + T(cx, cy + 10, labv, 30, fill=RED))
            continue
        q = labv == "?"
        t = "?" if q else (f"{labv} {unit}".strip() if isinstance(labv, (int, float)) else labv)
        d = 14 if horiz else 14
        cx, cy = mx + nx * d, my + ny * d
        anchor = "middle" if horiz else ("start" if nx > 0 else "end")
        fsz = fs + 10 if q else fs
        b += T(cx, cy + (fsz * .36 if not horiz else (fsz * .8 if ny > 0 else -4)), t, fsz, fill=RED if q else INK, anchor=anchor)
    if inner:
        cx = ox + sum(xs) / len(xs) * s
        cy = oy + sum(ys) / len(ys) * s
        b += T(cx, cy, inner, 24, fill="#555")
    Wd = (max(xs) - min(xs)) * s + 2 * mx_
    Hd = (max(ys) - min(ys)) * s + 2 * my_
    return svgw(Wd, Hd, b, bool(write))


def lpts(W_, H_, a, c):
    """an L shape: W_ wide, H_ tall, the top right corner cut out: the top side is a long, the cut is c deep.
    Sides in order: top (a), drop (c), step (W_ - a), right (H_ - c), bottom (W_), left (H_)."""
    return [(0, 0), (a, 0), (a, c), (W_, c), (W_, H_), (0, H_)]


def rect_pts(w, h):
    return [(0, 0), (w, 0), (w, h), (0, h)]


def lsh(W_, H_, a, c, hide=(), letters=None, unit="cm", show=None, size=230, **k):
    """an L shape (top right corner cut out) from its lengths: W_ wide, H_ tall, top side a, cut c deep.
    Sides: 0 top (a), 1 drop (c), 2 step (W_ - a), 3 right (H_ - c), 4 bottom (W_), 5 left (H_).
    show = side indexes to label (default all); hide = sides shown as a red ?; letters = {side: 'a'}.
    Drawn to scale (picture fixes G3, audit row 508: a 2 cm side must not look longer than a 4 cm side): one scale for
    every side, big enough that the cut is at least 100 px wide and deep (labels never collide); only when that would
    make the shape wider or taller than 400 px are the short sides stretched to their minimum."""
    lens = [a, c, W_ - a, H_ - c, W_, H_]
    show = range(6) if show is None else show
    labs = []
    for i, v in enumerate(lens):
        if letters and i in letters: labs.append(letters[i])
        elif i in hide: labs.append("?")
        elif i in show: labs.append(v)
        else: labs.append(None)
    sc = max(size / max(W_, H_), 100 / (W_ - a), 100 / c, 80 / a, 70 / (H_ - c))
    sc = min(sc, 400 / max(W_, H_))
    wd, ht = W_ * sc, H_ * sc
    ad = min(max(a * sc, 80), wd - 100)
    cd = min(max(c * sc, 100), ht - 70)
    pts = [(0, 0), (ad, 0), (ad, cd), (wd, cd), (wd, ht), (0, ht)]
    return rshape(pts, labs, s=1, unit=unit, at={1: .25, 2: .66}, **k)


def rect(w, h, show=(0, 1), unit="cm", size=240, hide=(), **k):
    """a rectangle w by h, sides 0 top, 1 right, 2 bottom, 3 left."""
    lens = [w, h, w, h]
    labs = ["?" if i in hide else (v if i in show else None) for i, v in enumerate(lens)]
    sc = size / max(w, h)
    wd, ht = max(w * sc, 130), max(h * sc, 100)
    return rshape([(0, 0), (wd, 0), (wd, ht), (0, ht)], labs, s=1, unit=unit, **k)
