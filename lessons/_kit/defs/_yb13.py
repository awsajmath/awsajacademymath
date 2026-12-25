"""Shared drawings for batch yb13 (G3 break apart decimals, break apart decimals in different ways, describe position using
coordinates, plot coordinates; G4 read and plot coordinates, problem solving with coordinates; G4 fraction upgrades).
Not a lesson (the leading underscore stops auto-loading).

Decimal colors follow the place value counters: ones red, tenths yellow, hundredths green (tens orange).
Coordinate grids come from defs._g5_coordinates.grid (x blue, y red); grid_plus adds shapes and filled polygons on top.
Every drawing with a blank to fill carries data-write="1"."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import re
import svg
from lessons import BOX, SBOX, _gd  # noqa: F401
from defs._g5_coordinates import grid, pair, pair_list, hstack, vstack, XC, YC, PT  # noqa: F401
from defs._cc_b2 import finish, sheet_guide, warm_guide  # noqa: F401
from defs._cc_b4 import eqs, chain  # noqa: F401

F = 'font-family="Andika, sans-serif"'
INK = "#222"
RED = "#d12f2f"
WR = lambda s: s if 'data-write' in s[:120] else s.replace('<svg ', '<svg data-write="1" ', 1)

HEAD = {"T": ("Tens", _PVT["T"]), "O": ("Ones", _PVT["O"]), "t": ("Tenths", _DECT["t"]), "h": ("Hundredths", _DECT["h"])}
CNT = {"T": ("10", _PV["T"], "#222"), "O": ("1", _PV["O"], "#fff"), "t": ("0.1", _DEC["t"], "#fff"), "h": ("0.01", _DEC["h"], "#fff")}


def T(x, y, t, fs=24, w="700", fill=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


def counter(cx, cy, r, k):
    lab, fill, tc = CNT[k]
    fs = r * (0.95 if len(lab) <= 2 else 0.72 if len(lab) == 3 else 0.58)
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>'
            + T(cx, cy + fs * 0.36, lab, fs, fill=tc))


def dpv(cells, cols="Oth", cw=150, rh=None, r=17, fs=56, short=False):
    """A decimal place value chart. cols: letters from T, O, t, h. cells: one entry per column:
    an int n = n counters; a str = a digit written in the cell; None = a write-in box; '' = empty.
    The decimal point is a big dot on the line between Ones and Tenths."""
    nc = len(cols)
    hh = 44
    per = max(1, int((cw - 8) // (2 * r + 6)))
    maxn = max([c for c in cells if isinstance(c, int)] + [0])
    rows = max(1, -(-maxn // per))
    rh = rh or max(96, rows * (2 * r + 8) + 22)
    b = ""
    blank = False
    for j, k in enumerate(cols):
        name, col = HEAD[k]
        x = 4 + j * cw
        nm = {"Hundredths": "Hth", "Tenths": "Tth"}.get(name, name) if short else name
        b += f'<rect x="{x}" y="4" width="{cw}" height="{hh}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
        b += T(x + cw / 2, 4 + hh / 2 + 8, nm, 23 if len(nm) > 6 else 25)
        b += f'<rect x="{x}" y="{4+hh}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2"/>'
        c = cells[j]
        if isinstance(c, int) and c > 0:
            nrow = -(-c // per)
            for i in range(c):
                rr, cc = divmod(i, per)
                inrow = min(per, c - rr * per)
                cx = x + cw / 2 + (cc - (inrow - 1) / 2) * (2 * r + 6)
                cy = 4 + hh + rh / 2 + (rr - (nrow - 1) / 2) * (2 * r + 8)
                b += counter(cx, cy, r, k)
        elif c is None:
            blank = True
            bw, bh = min(cw * 0.66, 90), min(rh * 0.7, 64)
            b += f'<rect x="{x+(cw-bw)/2:.1f}" y="{4+hh+(rh-bh)/2:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="6" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        elif isinstance(c, str) and c:
            b += T(x + cw / 2, 4 + hh + rh / 2 + fs * 0.36, c, fs, w="400")
    if "O" in cols and "t" in cols:
        xd = 4 + (cols.index("O") + 1) * cw
        b += f'<circle cx="{xd}" cy="{4+hh+rh*0.62:.1f}" r="7" fill="{INK}"/>'
        b += f'<circle cx="{xd}" cy="{4+hh/2:.1f}" r="5" fill="{INK}"/>'
    out = svg._svg(8 + nc * cw, 8 + hh + rh, b)
    return WR(out) if blank else out


def pw(whole, parts, r=52, gap=40, fs=34, drop=None):
    """A big part-whole model: whole on top, parts below. A value of None is an empty circle to write in."""
    n = len(parts)
    W = n * 2 * r + (n - 1) * gap + 8
    wx, wy = W / 2, 4 + r
    py = wy + (drop or 2.7 * r)
    b = ""
    for i in range(n):
        px = 4 + r + i * (2 * r + gap)
        b += f'<line x1="{wx}" y1="{wy+r*0.9:.1f}" x2="{px}" y2="{py-r*0.9:.1f}" stroke="{INK}" stroke-width="2.6"/>'

    def circ(cx, cy, v):
        f = fs if v is None or len(str(v)) <= 4 else fs * 0.82
        t = T(cx, cy + f * 0.36, v, f, w="400") if v is not None else ""
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="{INK}" stroke-width="2.6"/>' + t
    b += circ(wx, wy, whole)
    for i, p in enumerate(parts):
        b += circ(4 + r + i * (2 * r + gap), py, p)
    out = svg._svg(round(W), round(py + r + 6), b)
    return WR(out) if (whole is None or None in parts) else out


def strip(t, h, split, r=19, gap=5):
    """Tenths (yellow) then hundredths (green) counters in one row, split into two red-ringed groups after
    `split` counters (counted from the left). split=None: no rings (students draw them)."""
    ks = ["t"] * t + ["h"] * h
    n = len(ks)
    d = 2 * r + gap
    b = ""
    x0 = 14
    for i, k in enumerate(ks):
        b += counter(x0 + r + i * d + (10 if split is not None and i >= split else 0), 12 + r, r, k)
    if split is not None:
        for a, z in ((0, split), (split, n)):
            if z > a:
                xa = x0 + a * d - 6 + (10 if a >= split and a > 0 else 0)
                xb = x0 + z * d - gap + 6 + (10 if z > split else 0) - (0 if z > split else 0)
                b += f'<rect x="{xa:.1f}" y="4" width="{xb-xa:.1f}" height="{2*r+16}" rx="14" fill="none" stroke="{RED}" stroke-width="3"/>'
    out = svg._svg(round(x0 * 2 + n * d + 10), 2 * r + 24, b)
    return out if split is not None else WR(out)


def cards(items, fs=40, ch=86, gap=22, pad=22):
    """number cards in a row."""
    x, b = 4, ""
    for t in items:
        w = len(str(t)) * fs * 0.6 + pad * 2
        b += f'<rect x="{x}" y="4" width="{w:.0f}" height="{ch}" rx="10" fill="#fdecd8" stroke="{INK}" stroke-width="2.4"/>'
        b += T(x + w / 2, 4 + ch / 2 + fs * 0.36, t, fs, w="400")
        x += w + gap
    return svg._svg(round(x - gap + 4), ch + 8, b)


def bubble(name, text, fs=28, w=None):
    """a speech bubble: name: text (plain text, one or two lines split on '|')."""
    lines = text.split("|")
    w = w or max(len(s) for s in lines) * fs * 0.52 + 50
    h = len(lines) * fs * 1.3 + 30
    b = (f'<rect x="4" y="34" width="{w:.0f}" height="{h:.0f}" rx="20" fill="#eef6ff" stroke="{INK}" stroke-width="2.4"/>'
         + f'<path d="M30,{34+h-1:.0f} l-6,22 l26,-22 z" fill="#eef6ff" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
         + f'<line x1="31" y1="{34+h-1.5:.0f}" x2="49" y2="{34+h-1.5:.0f}" stroke="#eef6ff" stroke-width="4"/>'
         + T(8, 26, name + ":", 24, anchor="start", fill="#2a5db0"))
    for i, s in enumerate(lines):
        b += T(4 + w / 2, 34 + 20 + fs + i * fs * 1.3 - 4, s, fs, w="400")
    return svg._svg(round(w + 10), round(34 + h + 26), b)


# ----------------------------------------------------------------- coordinate grids with shapes
def _geom(xmax, ymax, cell, fs=None, xstep=1, ystep=1):
    fs = fs or max(14, int(cell * 0.56))
    L, Tm = fs * 2.2, fs * 1.6
    ny = int(round(ymax / ystep))
    return (lambda v: L + v / xstep * cell), (lambda v: Tm + ny * cell - v / ystep * cell)


def shape_at(kind, cx, cy, s, col):
    if kind == "square":
        return f'<rect x="{cx-s:.1f}" y="{cy-s:.1f}" width="{2*s:.1f}" height="{2*s:.1f}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
    if kind == "triangle":
        return f'<polygon points="{cx:.1f},{cy-s*1.15:.1f} {cx+s*1.1:.1f},{cy+s*0.85:.1f} {cx-s*1.1:.1f},{cy+s*0.85:.1f}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
    if kind == "circle":
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{s:.1f}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
    if kind == "star":
        import math
        pts = " ".join(f"{cx+(s*1.25 if i%2==0 else s*0.55)*math.sin(i*math.pi/5):.1f},{cy-(s*1.25 if i%2==0 else s*0.55)*math.cos(i*math.pi/5):.1f}" for i in range(10))
        return f'<polygon points="{pts}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
    if kind == "cross":
        return (f'<line x1="{cx-s:.1f}" y1="{cy-s:.1f}" x2="{cx+s:.1f}" y2="{cy+s:.1f}" stroke="{col}" stroke-width="5"/>'
                f'<line x1="{cx-s:.1f}" y1="{cy+s:.1f}" x2="{cx+s:.1f}" y2="{cy-s:.1f}" stroke="{col}" stroke-width="5"/>')
    if kind == "hexagon":
        import math
        pts = " ".join(f"{cx+s*1.1*math.cos(math.pi/3*i):.1f},{cy+s*1.1*math.sin(math.pi/3*i):.1f}" for i in range(6))
        return f'<polygon points="{pts}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
    return ""


def grid_plus(xmax=10, ymax=10, cell=34, shapes=(), polys=(), labels=(), dash=(), **kw):
    """grid(...) plus: shapes (x, y, kind, color) drawn on the point; polys (list of (x, y), fill) filled polygons
    under everything; labels (x, y, text, dx, dy) extra text at a point; dash (x, y) dashed read-off lines to both axes."""
    kw.setdefault("fs", max(16, int(cell * 0.72)))
    g = grid(xmax, ymax, cell=cell, **kw)
    X, Y = _geom(xmax, ymax, cell, kw.get("fs"), kw.get("xstep", 1), kw.get("ystep", 1))
    under = ""
    for ps, fill in polys:
        under += f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in ps)}" fill="{fill}" fill-opacity="0.85" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
    for x, y in dash:
        under += (f'<line x1="{X(x):.1f}" y1="{Y(y):.1f}" x2="{X(x):.1f}" y2="{Y(0):.1f}" stroke="{XC}" stroke-width="2.6" stroke-dasharray="7 5"/>'
                  f'<line x1="{X(x):.1f}" y1="{Y(y):.1f}" x2="{X(0):.1f}" y2="{Y(y):.1f}" stroke="{YC}" stroke-width="2.6" stroke-dasharray="7 5"/>')
    over = ""
    for x, y, kind, col in shapes:
        over += shape_at(kind, X(x), Y(y), cell * 0.42, col)
    fs = kw.get("fs") or max(14, int(cell * 0.56))
    for x, y, t, dx, dy in labels:
        over += (f'<text x="{X(x)+dx:.1f}" y="{Y(y)+dy:.1f}" {F} font-size="{fs*1.05:.0f}" font-weight="700" fill="{INK}" '
                 f'text-anchor="middle" stroke="#fff" stroke-width="5" paint-order="stroke">{t}</text>')
    # filled polygons and dashed lines go just before the axes (over the grid lines), shapes on top
    head, tail = g[:-6], g[-6:]
    k = head.find('<polygon')        # first axis arrow
    k = head.rfind('<line', 0, k)    # the x-axis line
    head = head[:k] + under + head[k:]
    return head + over + tail


def sketch_rect(pts, fill="#cfe3f5", poly=None, labs=(), w=430, h=300, fs=24):
    """Axes with no grid and no numbers (not to scale): a filled polygon through `poly` (or the rectangle of the
    2 or 4 points) and labels: (x, y, text, anchor, dx, dy). pts sets the scale: a list of (x, y)."""
    xmax = max(p[0] for p in pts) * 1.25 + 1
    ymax = max(p[1] for p in pts) * 1.25 + 1
    L, Tp, B = 34, 26, 34
    x0 = 70                                   # room for labels left of the shape
    X = lambda v: L + x0 + v / xmax * (w - L - x0 - 24)
    Y = lambda v: Tp + (h - Tp - B) - v / ymax * (h - Tp - B)
    b = ""
    if poly:
        b += f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in poly)}" fill="{fill}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
    b += (f'<line x1="{L}" y1="{Y(0):.1f}" x2="{w-10}" y2="{Y(0):.1f}" stroke="{INK}" stroke-width="2.6"/>'
          f'<polygon points="{w-10},{Y(0)-6:.1f} {w+2},{Y(0):.1f} {w-10},{Y(0)+6:.1f}" fill="{INK}"/>'
          f'<line x1="{L}" y1="{Y(0):.1f}" x2="{L}" y2="{Tp-8}" stroke="{INK}" stroke-width="2.6"/>'
          f'<polygon points="{L-6},{Tp-8} {L},{Tp-20} {L+6},{Tp-8}" fill="{INK}"/>'
          + T(w - 4, Y(0) + 28, "x", fs * 1.1, fill=XC) + T(L - 18, Tp - 4, "y", fs * 1.1, fill=YC) + T(L - 12, Y(0) + 24, "0", fs * 0.9, w="400"))
    for x, y, t, anc, dx, dy in labs:
        b += f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="5" fill="{INK}"/>'
        b += (f'<text x="{X(x)+dx:.1f}" y="{Y(y)+dy:.1f}" {F} font-size="{fs}" font-weight="700" fill="{INK}" text-anchor="{anc}" '
              f'stroke="#fff" stroke-width="5" paint-order="stroke">{t}</text>')
    return svg._svg(w + 6, h, b)


def coord_boxes(labels, fs=30, bw=48, cols=1, gap=14):
    """'A ( □ , □ )' rows for each label (write the coordinates)."""
    return pair_list([(l, None, None) for l in labels], gap=gap, cols=cols, fs=fs, bw=bw)


# ----------------------------------------------------------------- big landscape write-in boxes (sheet sizing)
# The sheet sizes a picture so its smallest write-in box prints at the grade's box height. Small boxes in a big grid
# picture make the picture huge; these boxes are big (bh px) and landscape (1.5 x as wide as tall).
def wline(parts, fs=34, bh=84, gap=10):
    """one line: str parts are text, None is a landscape box (bh tall, 1.5 bh wide)."""
    bw = bh * 1.5
    x, b = 4, ""
    for p in parts:
        if p is None:
            b += f'<rect x="{x}" y="4" width="{bw:.0f}" height="{bh}" rx="8" fill="white" stroke="{INK}" stroke-width="2.6"/>'
            x += bw + gap
        else:
            w = len(p) * fs * 0.52 + 6
            b += T(x + w / 2, 4 + bh / 2 + fs * 0.36, p, fs, w="400")
            x += w + gap
    return WR(svg._svg(round(x - gap + 6), bh + 8, b))


def pbox(label="", bh=84, fs=40, x=None, y=None):
    """'A ( □ , □ )' with big landscape boxes: x box blue, y box red. Given values are written in."""
    bw = bh * 1.5
    lw = len(label) * fs * 0.62 + (14 if label else 0)
    b = T(4, 4 + bh / 2 + fs * 0.36, label, fs, anchor="start") if label else ""
    cx = lw + 4
    b += T(cx + 10, 4 + bh / 2 + fs * 0.45, "(", fs * 1.4, w="400"); cx += 24
    for k, (v, col, fill) in enumerate([(x, XC, "#dbe8fb"), (y, YC, "#f8d7d4")]):
        b += f'<rect x="{cx:.0f}" y="4" width="{bw:.0f}" height="{bh}" rx="8" fill="{"#fff" if v is None else fill}" stroke="{col}" stroke-width="3"/>'
        if v is not None:
            b += T(cx + bw / 2, 4 + bh / 2 + fs * 0.4, v, fs * 1.1)
        cx += bw
        if k == 0:
            b += T(cx + 10, 4 + bh / 2 + fs * 0.6, ",", fs * 1.3); cx += 22
    b += T(cx + 12, 4 + bh / 2 + fs * 0.45, ")", fs * 1.4, w="400")
    out = svg._svg(round(cx + 28), bh + 8, b)
    return WR(out) if (x is None or y is None) else out


def pboxes(labels, bh=84, fs=40, gap=14, cols=None):
    """several pbox rows; more than 3 labels go in 2 columns."""
    cols = cols or (2 if len(labels) > 3 else 1)
    cs = [vstack(*[pbox(l, bh, fs) for l in labels[i::cols]], gap=gap, center=False) for i in range(cols)]
    return cs[0] if cols == 1 else hstack(*cs, gap=30, top=True)


def sized(s, k=4.0):
    """mark a picture so the sheet prints it about k grade-box-heights tall: an invisible explicit write-in cell
    (data-cell) of height H / k. Used on grids students plot on (they have no boxes of their own)."""
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s)
    W, H = float(m.group(1)), float(m.group(2))
    h = H / k
    cell = f'<rect data-cell="1" x="0" y="0" width="{min(W, h * 1.5):.1f}" height="{h:.1f}" fill="white" stroke="none" opacity="0"/>'
    i = s.index('>') + 1
    return WR(s[:i] + cell + s[i:])


def plotgrid(xmax=8, ymax=8, cell=34, k=4.0, **kw):
    """a grid students plot on, sized about k box heights tall on the sheet."""
    return sized(grid_plus(xmax, ymax, cell=cell, write=True, **kw), k)


def given(items, fs=40, gap=18):
    """points to plot as text rows: items = [(label, x, y)]; x in blue, y in red."""
    rows = []
    for lab, x, y in items:
        b = (f'<text x="4" y="{fs}" {F} font-size="{fs}" font-weight="700" fill="{INK}">{lab}{" " if lab else ""}('
             f'<tspan fill="{XC}">{x}</tspan>, <tspan fill="{YC}">{y}</tspan>)</text>')
        rows.append(svg._svg(round((len(str(lab)) + len(str(x)) + len(str(y)) + 6) * fs * 0.56), round(fs * 1.3), b))
    return vstack(*rows, gap=gap, center=False)


def workgrid(cols=7, rows=5, sq=40):
    """an empty box of grid paper to work a word problem out in (beside the answer)."""
    W, H = cols * sq, rows * sq
    b = f'<rect x="2" y="2" width="{W}" height="{H}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
    for i in range(1, cols):
        b += f'<line x1="{2+i*sq}" y1="2" x2="{2+i*sq}" y2="{2+H}" stroke="#9fc3e6" stroke-width="1.4"/>'
    for j in range(1, rows):
        b += f'<line x1="2" y1="{2+j*sq}" x2="{2+W}" y2="{2+j*sq}" stroke="#9fc3e6" stroke-width="1.4"/>'
    return WR(svg._svg(W + 4, H + 4, b))


def wordwork(answer=("QR", None), cols=7, rows=5):
    """a word problem's work area: grid paper on the left, the answer line on the right (a separate empty box)."""
    return f'<div class="vis">{hstack(workgrid(cols, rows), wline(list(answer), fs=36, bh=70), gap=24)}</div>'
