"""Shared helpers for CCSS build batch 1 (custom lessons, no White Rose step):
K column form within 5, K sort and count, K build/draw shapes, K compose shapes, G1 bar models within 20,
G1 compose and recompose shapes, G2 numbers to 1,000 in words and expanded form, G2 inches and feet.
Not a lesson (name starts with _). Big, simple, uncluttered pictures for SPED / ELL students."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import math
import random
import svg
from lessons import BOX, SBOX
from defs._k_addition import icon, RED, YEL, GRN, BLU, BRN, ORG, K  # noqa: F401
from defs._k_w13 import pic as kpic

_F = 'font-family="Andika, sans-serif"'
INK = "#222"
MINUS = "−"
FILL = dict(blue="#cfe3f7", green="#cdeac0", yellow="#fff0a8", pink="#f9cfe0", purple="#ddd0f0",
            orange="#ffd9b0", grey="#e2e2e2", red="#f8c9c9", white="#ffffff")


def W(s):
    """mark a picture students write into."""
    return s if 'data-write' in s[:160] else s.replace('<svg ', '<svg data-write="1" ', 1)


def fr(text):
    """one frame line: {B} = box, {S} = small box."""
    return f'<p class="frame">{text.replace("{B}", BOX).replace("{S}", SBOX)}</p>'


def frs(*texts):
    return "".join(fr(t) for t in texts)


def big(text):
    return f'<p class="big">{text.replace("{B}", SBOX).replace("{S}", SBOX)}</p>'


def choices(items):
    return '<p class="choices">' + "".join(f'<span class="ch">{n}</span>' for n in items) + '</p>'


def vis(s):
    return f'<div class="vis">{s}</div>'


def w4(items):
    """items: 4 warm-up dicts (q, a, slide, strand, when, calc) easy to hard.
    Returns (warm4, warm): warm4 for the new 4-box layout, warm (old 4 rows) so older renderers still work."""
    warm = [dict(low={k: it[k] for k in ("q", "a", "slide")}, high={k: it[k] for k in ("q", "a", "slide")}) for it in items]
    return [dict(it) for it in items], warm


# ---------------------------------------------------------------- objects
def obj(kind, cx, cy, s=40, col=None):
    try:
        out = icon(kind, cx, cy, s, col)
    except Exception:
        out = None
    if not out:
        out = kpic(kind, cx, cy, s, col)
    return out or ""


def cross(cx, cy, s=40):
    h = s * 0.5
    return (f'<line x1="{cx-h}" y1="{cy-h}" x2="{cx+h}" y2="{cy+h}" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>'
            f'<line x1="{cx+h}" y1="{cy-h}" x2="{cx-h}" y2="{cy+h}" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>')


def row(kind, n, take=0, col=None, s=46, gap=10, add=0, col2=None):
    """n objects in one row; the last `take` crossed out; `add` more objects (col2) after a small gap."""
    body, x = "", 6
    for i in range(n):
        cx = x + s / 2
        body += obj(kind, cx, 6 + s / 2, s * 0.9, col)
        if i >= n - take:
            body += cross(cx, 6 + s / 2, s * 0.8)
        x += s + gap
    if add:
        x += s * 0.5
        for i in range(add):
            body += obj(kind, x + s / 2, 6 + s / 2, s * 0.9, col2 or col)
            x += s + gap
    return svg._svg(round(x - gap + 6), round(s + 12), body)


# ---------------------------------------------------------------- column form (K)
def col(a, op, b, c=None, fs=56, pic=None, blank=None):
    """a sum written in column form: a on top, op and b under it, a line, then the answer (None = a box).
    blank: 'a' or 'b' to leave that number as a box too."""
    cw = fs * 0.62
    xr = 40 + cw * 2.2           # right edge of the digits
    y1, y2 = fs + 6, 2 * fs + 22
    ly = y2 + 18
    bh, bw = fs * 1.15, fs * 1.0
    def num(v, y, which):
        if blank == which or v is None:
            return f'<rect x="{xr-bw+6:.0f}" y="{y-fs*0.92:.0f}" width="{bw:.0f}" height="{fs*1.02:.0f}" rx="6" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        return f'<text x="{xr:.0f}" y="{y}" {_F} font-size="{fs}" font-weight="700" text-anchor="end">{v}</text>'
    body = num(a, y1, 'a') + num(b, y2, 'b')
    body += f'<text x="12" y="{y2}" {_F} font-size="{fs}" font-weight="700">{op}</text>'
    body += f'<line x1="8" y1="{ly}" x2="{xr+10:.0f}" y2="{ly}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    if c is None:
        body += f'<rect x="{xr-bw+6:.0f}" y="{ly+10}" width="{bw:.0f}" height="{bh:.0f}" rx="6" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        H = ly + 10 + bh + 6
    else:
        body += f'<text x="{xr:.0f}" y="{ly+fs+4}" {_F} font-size="{fs}" font-weight="700" text-anchor="end">{c}</text>'
        H = ly + fs + 18
    s = svg._svg(round(xr + 18), round(H), body)
    if pic:
        s = cstack(pic, s, gap=14)
    return W(s) if (c is None or blank) else s


def cstack(*svgs, gap=10):
    """pictures one above the other, each centered."""
    import re
    dims = [(float(re.search(r'width="([\d.]+)"', x).group(1)), float(re.search(r'height="([\d.]+)"', x).group(1))) for x in svgs]
    Wd = max(d[0] for d in dims)
    parts, y = "", 0
    for x, (w, h) in zip(svgs, dims):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', x)
        vb = re.search(r'viewBox="([^"]+)"', x).group(1)
        parts += f'<svg x="{(Wd-w)/2:.1f}" y="{y}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
        y += h + gap
    return svg._svg(round(Wd), round(y - gap), parts)


def cols(*sums, gap=60, fs=58):
    """several column sums side by side; each is (a, op, b) or (a, op, b, c)."""
    return W(svg.side_by_side(*[col(*t, fs=fs) if len(t) > 3 else col(*t, fs=fs) for t in sums], gap=gap))


# ---------------------------------------------------------------- sorting (K)
def jumble(items, cols_=5, cell=62, seed=3, s=48):
    """a mixed group of objects to sort: items = list of (kind, color). Placed in a loose grid inside a mat."""
    rnd = random.Random(seed)
    rows_ = (len(items) + cols_ - 1) // cols_
    body = (f'<rect x="3" y="3" width="{cols_*cell+18}" height="{rows_*cell+18}" rx="16" fill="#fbf7ee" '
            f'stroke="#8a7a5a" stroke-width="2.5"/>')
    for i, (kind, c) in enumerate(items):
        r_, c_ = divmod(i, cols_)
        cx = 12 + c_ * cell + cell / 2 + rnd.uniform(-5, 5)
        cy = 12 + r_ * cell + cell / 2 + rnd.uniform(-5, 5)
        body += obj(kind, cx, cy, s, c)
    return svg._svg(cols_ * cell + 24, rows_ * cell + 24, body)


def ctable(rows_, cw=(150, 110), h=64, head=("Group", "How many?"), total=False, vals=None):
    """a count table: each row = (kind, color, label) with a box to write how many (or vals[i])."""
    n = len(rows_) + (1 if total else 0)
    Wd, Hd = cw[0] + cw[1] + 8, 46 + n * h + 8
    body = (f'<rect x="4" y="4" width="{cw[0]}" height="40" fill="#dcebfa" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{4+cw[0]}" y="4" width="{cw[1]}" height="40" fill="#dcebfa" stroke="{INK}" stroke-width="2"/>'
            f'<text x="{4+cw[0]/2}" y="31" {_F} font-size="20" font-weight="700" text-anchor="middle">{head[0]}</text>'
            f'<text x="{4+cw[0]+cw[1]/2}" y="31" {_F} font-size="20" font-weight="700" text-anchor="middle">{head[1]}</text>')
    for i, r in enumerate(list(rows_) + ([("TOTAL", None, "Total")] if total else [])):
        kind, c, lab = r
        y = 44 + i * h
        body += f'<rect x="4" y="{y}" width="{cw[0]}" height="{h}" fill="white" stroke="{INK}" stroke-width="2"/>'
        body += f'<rect x="{4+cw[0]}" y="{y}" width="{cw[1]}" height="{h}" fill="white" stroke="{INK}" stroke-width="2"/>'
        if kind == "TOTAL":
            body += f'<text x="{4+cw[0]/2}" y="{y+h/2+9}" {_F} font-size="24" font-weight="700" text-anchor="middle">Total</text>'
        else:
            body += obj(kind, 34, y + h / 2, 44, c)
            if lab:
                body += f'<text x="62" y="{y+h/2+8}" {_F} font-size="21">{lab}</text>'
        v = vals[i] if vals and i < len(vals) else None
        if v is None:
            body += f'<rect x="{4+cw[0]+cw[1]/2-26}" y="{y+7}" width="52" height="{h-14}" rx="5" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        else:
            body += f'<text x="{4+cw[0]+cw[1]/2}" y="{y+h/2+11}" {_F} font-size="30" font-weight="700" text-anchor="middle">{v}</text>'
    return W(svg._svg(Wd, Hd, body))


def hoops(groups, labels=None, w=230, h=170, gap=24, s=42, per=3):
    """sorting hoops with objects in them: groups = list of lists of (kind, color). labels: text over each hoop."""
    body = ""
    top = 30 if labels else 6
    for n, g in enumerate(groups):
        cx, cy = 6 + w / 2 + n * (w + gap), top + h / 2
        body += f'<ellipse cx="{cx}" cy="{cy}" rx="{w/2-2}" ry="{h/2-2}" fill="white" stroke="{INK}" stroke-width="3"/>'
        if labels and labels[n]:
            body += f'<text x="{cx}" y="22" {_F} font-size="21" font-weight="700" text-anchor="middle">{labels[n]}</text>'
        rows_ = max(1, (len(g) + per - 1) // per)
        cs = s + 10
        for i, (kind, c) in enumerate(g):
            r_, c_ = divmod(i, per)
            inrow = min(per, len(g) - r_ * per)
            x = cx - (inrow - 1) * cs / 2 + c_ * cs
            y = cy - (rows_ - 1) * cs / 2 + r_ * cs
            body += obj(kind, x, y, s, c)
    return svg._svg(round(12 + len(groups) * w + (len(groups) - 1) * gap), round(top + h + 6), body)


# ---------------------------------------------------------------- shapes from sticks and clay (K)
STICK = "#c98a3d"
CLAY = "#f28c28"


def reg(n, r=1.0, rot=0):
    return [(r * math.cos(math.radians(rot - 90 + 360 * i / n)), r * math.sin(math.radians(rot - 90 + 360 * i / n))) for i in range(n)]


SQ = [(0, 0), (1, 0), (1, 1), (0, 1)]
RECT = [(0, 0), (2, 0), (2, 1), (0, 1)]
TRI = [(0.5, 0), (1, 0.9), (0, 0.9)]
HEX = reg(6, rot=30)
PENT = reg(5)


def _fit(P, size, pad):
    xs, ys = [p[0] for p in P], [p[1] for p in P]
    k = size / max(max(xs) - min(xs), max(ys) - min(ys))
    return [(pad + (x - min(xs)) * k, pad + (y - min(ys)) * k) for x, y in P], (max(xs) - min(xs)) * k + 2 * pad, (max(ys) - min(ys)) * k + 2 * pad


def sticks(P, size=150, pad=22, balls=True, missing=()):
    """a shape built from sticks (straws) with clay balls at the corners. missing: side indexes not built yet (dashed)."""
    Q, Wd, Hd = _fit(P, size, pad)
    body = ""
    for i in range(len(Q)):
        (ax, ay), (bx, by) = Q[i], Q[(i + 1) % len(Q)]
        if i in missing:
            body += f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="#999" stroke-width="3" stroke-dasharray="8 7"/>'
        else:
            body += f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{STICK}" stroke-width="11" stroke-linecap="round"/>'
            body += f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="#e7b877" stroke-width="3" stroke-linecap="round"/>'
    if balls:
        for x, y in Q:
            body += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{CLAY}" stroke="{INK}" stroke-width="2"/>'
    return svg._svg(round(Wd), round(Hd), body)


def kit(nsticks, nballs, s=1.0):
    """a pile: some sticks and some clay balls (to count before building)."""
    body = ""
    for i in range(nsticks):
        x = 14 + i * 26 * s
        body += f'<line x1="{x}" y1="14" x2="{x}" y2="{14+92*s}" stroke="{STICK}" stroke-width="11" stroke-linecap="round"/>'
    x0 = 14 + nsticks * 26 * s + 22
    for j in range(nballs):
        cx, cy = x0 + (j % 2) * 30, 24 + (j // 2) * 30
        body += f'<circle cx="{cx}" cy="{cy}" r="11" fill="{CLAY}" stroke="{INK}" stroke-width="2"/>'
    return svg._svg(round(x0 + 50), round(max(120 * s, 24 + ((nballs + 1) // 2) * 30)), body)


def dotgrid(cols_=6, rows_=5, cell=40, draw=(), write=True, dashed=()):
    """dot paper; draw = list of point lists (grid units) drawn as solid shapes, dashed = shapes to trace."""
    m = 14
    X = lambda g: m + g * cell
    body = "".join(f'<circle cx="{X(i)}" cy="{X(j)}" r="3.6" fill="#56616c"/>' for i in range(cols_ + 1) for j in range(rows_ + 1))
    for P in draw:
        pts = " ".join(f"{X(x)},{X(y)}" for x, y in P)
        body += f'<polygon points="{pts}" fill="{FILL["blue"]}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    for P in dashed:
        pts = " ".join(f"{X(x)},{X(y)}" for x, y in P)
        body += f'<polygon points="{pts}" fill="none" stroke="#7a8794" stroke-width="3" stroke-dasharray="9 7"/>'
    s = svg._svg(cols_ * cell + 2 * m, rows_ * cell + 2 * m, body)
    return W(s) if write else s


def outline(P, size=150, fill="blue", pad=12):
    """one plain flat shape."""
    Q, Wd, Hd = _fit(P, size, pad)
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in Q)
    return svg._svg(round(Wd), round(Hd), f'<polygon points="{pts}" fill="{FILL.get(fill, fill)}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')


def shapes_row(Ps, size=96, gap=30, fills=None, letters=False):
    parts = [outline(P, size, (fills or ["blue"] * len(Ps))[i]) for i, P in enumerate(Ps)]
    if letters:
        parts = [svg.stack(p, svg._svg(40, 30, f'<text x="20" y="25" {_F} font-size="24" font-weight="700" text-anchor="middle">{chr(65+i)}</text>'), gap=2)
                 for i, p in enumerate(parts)]
    return svg.side_by_side(*parts, gap=gap)


# ---------------------------------------------------------------- compose shapes from pieces
# piece outlines in grid units (1 = one square)
def sq(x, y):
    return [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]


def tri(x, y, k):
    """half of the unit square at (x, y): k = 'tl', 'tr', 'bl', 'br' (the corner the right angle sits in)."""
    c = {"tl": [(x, y), (x + 1, y), (x, y + 1)], "tr": [(x, y), (x + 1, y), (x + 1, y + 1)],
         "bl": [(x, y), (x, y + 1), (x + 1, y + 1)], "br": [(x + 1, y), (x + 1, y + 1), (x, y + 1)]}
    return c[k]


def rect(x, y, w, h):
    return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]


def tiles(pieces, cell=56, mode="fill", out=None, pad=10):
    """a shape made of pieces. pieces = list of (points, fill).
    mode 'fill': every piece colored with a thick outline. 'dash': no color, piece lines dashed inside the solid
    outline `out` (students count or color the pieces). 'outline': only the outline `out` (students find the pieces)."""
    allp = [p for P, _ in pieces for p in P] + (list(out) if out else [])
    x0, y0 = min(p[0] for p in allp), min(p[1] for p in allp)
    x1, y1 = max(p[0] for p in allp), max(p[1] for p in allp)
    T = lambda x, y: (pad + (x - x0) * cell, pad + (y - y0) * cell)
    pts = lambda P: " ".join("%.1f,%.1f" % T(x, y) for x, y in P)
    body = ""
    if mode == "fill":
        for P, f in pieces:
            body += f'<polygon points="{pts(P)}" fill="{FILL.get(f, f)}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
    else:
        if out:
            body += f'<polygon points="{pts(out)}" fill="white" stroke="none"/>'
        if mode == "dash":
            for P, f in pieces:
                body += f'<polygon points="{pts(P)}" fill="none" stroke="#6b7782" stroke-width="2.6" stroke-dasharray="8 6"/>'
        if out:
            body += f'<polygon points="{pts(out)}" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'
    s = svg._svg(round((x1 - x0) * cell + 2 * pad), round((y1 - y0) * cell + 2 * pad), body)
    return W(s) if mode != "fill" else s


def piece(P, cell=56, fill="blue"):
    return tiles([(P, fill)], cell=cell)


def plus(*parts, sign="+", gap=16, fs=40):
    """pictures with a + (or other sign) between them, and '=' at the end when sign ends with '='."""
    sgn = svg._svg(36, 50, f'<text x="18" y="40" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{sign}</text>')
    seq = []
    for i, p in enumerate(parts):
        if i:
            seq.append(sgn)
        seq.append(p)
    return svg.side_by_side(*seq, gap=gap)


# ---------------------------------------------------------------- 3D: cube buildings (G1)
CUBE_COL = {"blue": ("#8fc0ef", "#5f9bd6", "#3f79b3"), "red": ("#f4a3a3", "#e06a6a", "#b84545"),
            "green": ("#a9dd9c", "#79c167", "#55994a"), "yellow": ("#fbe48a", "#f2c94c", "#c9a22b")}


def cubes(cells, s=40, color="blue"):
    """cubes at (x, y, z) grid positions (x right, y back, z up), drawn in a simple oblique view, back to front."""
    dx, dy = s * 0.45, s * 0.35
    xs = [c[0] for c in cells]; ys = [c[1] for c in cells]; zs = [c[2] for c in cells]
    Wd = (max(xs) + 1) * s + (max(ys) + 1) * dx + 12
    Hd = (max(zs) + 1) * s + (max(ys) + 1) * dy + 12
    body = ""
    for x, y, z, *c in sorted(cells, key=lambda c: (-c[1], c[2], c[0])):
        col_ = c[0] if c else color
        top, front, side = CUBE_COL[col_]
        ox = 6 + x * s + y * dx
        oy = Hd - 6 - (z + 1) * s - y * dy
        st = f'stroke="{INK}" stroke-width="2" stroke-linejoin="round"'
        body += f'<polygon points="{ox},{oy} {ox+dx},{oy-dy} {ox+s+dx},{oy-dy} {ox+s},{oy}" fill="{top}" {st}/>'
        body += f'<polygon points="{ox+s},{oy} {ox+s+dx},{oy-dy} {ox+s+dx},{oy+s-dy} {ox+s},{oy+s}" fill="{side}" {st}/>'
        body += f'<rect x="{ox}" y="{oy}" width="{s}" height="{s}" fill="{front}" {st}/>'
    return svg._svg(round(Wd + dx), round(Hd), body)


# ---------------------------------------------------------------- place value (G2)
def pv_table(h=None, t=None, o=None, cw=110, hh=70, fs=40):
    """a hundreds / tens / ones chart with digits (None = a box to write in)."""
    heads = ("Hundreds", "Tens", "Ones")
    cols_ = (_PVT["H"], _PVT["T"], _PVT["O"])
    body = ""
    for i, (hd, v) in enumerate(zip(heads, (h, t, o))):
        x = 4 + i * cw
        body += f'<rect x="{x}" y="4" width="{cw}" height="40" fill="{cols_[i]}" stroke="{INK}" stroke-width="2"/>'
        body += f'<text x="{x+cw/2}" y="31" {_F} font-size="{min(19, cw / 5.4):.0f}" font-weight="700" text-anchor="middle">{hd}</text>'
        body += f'<rect x="{x}" y="44" width="{cw}" height="{hh}" fill="white" stroke="{INK}" stroke-width="2"/>'
        if v is None:
            body += f'<rect x="{x+cw/2-24}" y="52" width="48" height="{hh-16}" rx="5" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        else:
            body += f'<text x="{x+cw/2}" y="{44+hh/2+fs*0.36}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{v}</text>'
    s = svg._svg(3 * cw + 8, hh + 48, body)
    return W(s) if None in (h, t, o) else s


def b10(h, t, o, s=8):
    return svg.base10_hto(h, t, o, s=s)


ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen",
        "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]


def words(n):
    """number words to 1,000 (US: no 'and')."""
    if n == 1000:
        return "one thousand"
    h, r = divmod(n, 100)
    out = []
    if h:
        out.append(ONES[h] + " hundred")
    if r:
        if r < 20:
            out.append(ONES[r])
        else:
            t, o = divmod(r, 10)
            out.append(TENS[t] + ("-" + ONES[o] if o else ""))
    return " ".join(out) if out else "zero"


def expanded(n):
    h, r = divmod(n, 100)
    t, o = divmod(r, 10)
    return " + ".join(str(v) for v in (h * 100, t * 10, o) if v)


def wline(w=150):
    return f'<span style="display:inline-block;min-width:{w}mm;border-bottom:1.6px solid #222;height:9mm"></span>'


# ---------------------------------------------------------------- inches ruler (G2)
def ruler(inches=6, unit=60, obj_len=None, kind="pencil", start=0, label="inches", write=False, rule=True):
    """an inch ruler 0..inches with an object above it lined up at `start`. obj_len in inches (may be x.5 for 'about')."""
    m = 16
    Wd = inches * unit + 2 * m + (10 if inches < 10 else 18)
    oy = 10
    body = ""
    if obj_len:
        x0, x1 = m + start * unit, m + (start + obj_len) * unit
        if kind == "pencil":
            body += (f'<rect x="{x0}" y="{oy+8}" width="{x1-x0-30}" height="30" fill="#f2c418" stroke="{INK}" stroke-width="2"/>'
                     f'<rect x="{x0}" y="{oy+8}" width="14" height="30" fill="#f4a3a3" stroke="{INK}" stroke-width="2"/>'
                     f'<polygon points="{x1-30},{oy+8} {x1},{oy+23} {x1-30},{oy+38}" fill="#f3d9b1" stroke="{INK}" stroke-width="2"/>'
                     f'<polygon points="{x1-9},{oy+18.5} {x1},{oy+23} {x1-9},{oy+27.5}" fill="#333"/>')
        elif kind == "crayon":
            body += (f'<rect x="{x0}" y="{oy+10}" width="{x1-x0-22}" height="26" rx="4" fill="#4f97dd" stroke="{INK}" stroke-width="2"/>'
                     f'<polygon points="{x1-22},{oy+12} {x1},{oy+23} {x1-22},{oy+34}" fill="#4f97dd" stroke="{INK}" stroke-width="2"/>')
        elif kind == "eraser":
            body += f'<rect x="{x0}" y="{oy+6}" width="{x1-x0}" height="34" rx="6" fill="#f9cfe0" stroke="{INK}" stroke-width="2"/>'
        elif kind == "key":
            body += (f'<circle cx="{x0+18}" cy="{oy+23}" r="17" fill="#f2c94c" stroke="{INK}" stroke-width="2"/>'
                     f'<circle cx="{x0+18}" cy="{oy+23}" r="6" fill="white" stroke="{INK}" stroke-width="2"/>'
                     f'<rect x="{x0+34}" y="{oy+18}" width="{x1-x0-34}" height="10" fill="#f2c94c" stroke="{INK}" stroke-width="2"/>'
                     f'<rect x="{x1-22}" y="{oy+28}" width="7" height="9" fill="#f2c94c" stroke="{INK}" stroke-width="1.5"/>'
                     f'<rect x="{x1-10}" y="{oy+28}" width="7" height="12" fill="#f2c94c" stroke="{INK}" stroke-width="1.5"/>')
        elif kind == "ribbon":
            body += f'<rect x="{x0}" y="{oy+14}" width="{x1-x0}" height="18" fill="#e85d9a" stroke="{INK}" stroke-width="2"/>'
        elif kind == "spoon":
            body += (f'<ellipse cx="{x1-26}" cy="{oy+23}" rx="26" ry="15" fill="#d9d9d9" stroke="{INK}" stroke-width="2"/>'
                     f'<rect x="{x0}" y="{oy+19}" width="{x1-x0-50}" height="9" rx="4" fill="#d9d9d9" stroke="{INK}" stroke-width="2"/>')
        body += (f'<line x1="{x0}" y1="{oy+44}" x2="{x0}" y2="{oy+60}" stroke="{RED}" stroke-width="2.5" stroke-dasharray="4 3"/>'
                 f'<line x1="{x1}" y1="{oy+44}" x2="{x1}" y2="{oy+60}" stroke="{RED}" stroke-width="2.5" stroke-dasharray="4 3"/>')
    if not rule:
        body = body.replace('stroke-dasharray="4 3"', 'stroke-dasharray="4 3" opacity="0"')
        return svg._svg(round(Wd), round(oy + 46), body)
    ry = oy + 60
    ext = 8 if inches < 10 else 16                     # room past the end mark for a 2-digit number ("12" was cut off)
    body += f'<rect x="{m-8}" y="{ry}" width="{inches*unit+8+ext}" height="66" rx="4" fill="#fff4c9" stroke="{INK}" stroke-width="2.4"/>'
    for i in range(inches * 4 + 1):
        x = m + i * unit / 4
        L = 26 if i % 4 == 0 else (16 if i % 2 == 0 else 10)
        body += f'<line x1="{x:.1f}" y1="{ry}" x2="{x:.1f}" y2="{ry+L}" stroke="{INK}" stroke-width="{2.4 if i % 4 == 0 else 1.4}"/>'
        if i % 4 == 0:
            body += f'<text x="{x:.1f}" y="{ry+50}" {_F} font-size="22" font-weight="700" text-anchor="middle">{i//4}</text>'
    body += f'<text x="{m+inches*unit-4}" y="{ry+62}" {_F} font-size="13" text-anchor="end">{label}</text>'
    s = svg._svg(round(Wd), round(ry + 72), body)
    return W(s) if write else s
