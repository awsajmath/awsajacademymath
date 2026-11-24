"""Shared drawings for builder b018's G2 W16 lessons (WRM Y3 Spring Block 2 Steps 8 to 11: Add lengths, Subtract
lengths, What is perimeter?, Measure perimeter). Not a lesson (the leading underscore keeps it from auto-loading).
Pictures: a tower of parts with a height bracket, a row of bricks, shapes with labelled sides (closed or open),
shapes on centimeter grids, a rectangle lying on two rulers, the sides of a shape on rulers, a grid to draw on.
Arabic key words with the extras the word bank lacks. Every picture uses svg._svg (width, height, viewBox)."""
import math
import svg
from defs._wk14g2 import T, INK, RED, BLUE, GRN, WR, ruler_body, RULER

FILLS = ["#f8cfb0", "#cfe3f5", "#d6ecd0", "#fff3c4", "#e6d6f2"]
GRIDC = "#9aa5b1"


# ---------------------------------------------------------------- add and subtract lengths
def tower(parts, labels, unit_px=2.6, w=150, fs=26, ask="?"):
    """a tower of blocks, bottom block first; each block's length is written to its right; a red bracket on the left
    with `ask` shows the whole height."""
    x0 = 110
    hs = [p * unit_px for p in parts]
    H = sum(hs)
    y = 10 + H
    b = ""
    for i, (h, lab) in enumerate(zip(hs, labels)):
        y -= h
        b += f'<rect x="{x0}" y="{y:.1f}" width="{w}" height="{h:.1f}" fill="{FILLS[i % 5]}" stroke="{INK}" stroke-width="2.4"/>'
        b += (f'<path d="M{x0+w+10},{y+2:.1f} L{x0+w+20},{y+2:.1f} L{x0+w+20},{y+h-2:.1f} L{x0+w+10},{y+h-2:.1f}" fill="none" stroke="{INK}" stroke-width="2"/>'
              + T(x0 + w + 28, y + h / 2 + fs * 0.36, lab, fs, "700", INK, "start"))
    b += (f'<path d="M{x0-12},{12} L{x0-24},{12} L{x0-24},{8+H} L{x0-12},{8+H}" fill="none" stroke="{RED}" stroke-width="3"/>'
          + T(x0 - 34, 10 + H / 2 + fs * 0.4, ask, fs + 4, "700", RED, "end"))
    return svg._svg(x0 + w + 40 + fs * 0.6 * max(len(l) for l in labels), H + 20, b)


def bricks(seq, sizes, unit_px=12, h=46, legend=True):
    """a row of bricks end to end: seq like "RRWWW"; sizes = {"R": ("red", 5, "50 mm"), "W": ("white", 8, "8 cm")}."""
    col = {"red": "#e04a3a", "white": "#ffffff"}
    x, y0 = 10, 70 if legend else 10
    b = ""
    if legend:
        lx = 10
        for k, (c, n, lab) in sizes.items():
            b += (f'<rect x="{lx}" y="10" width="{n*unit_px*0.6:.1f}" height="30" fill="{col[c]}" stroke="{INK}" stroke-width="2"/>'
                  + T(lx + n * unit_px * 0.6 + 10, 34, f"{c} brick: {lab}", 22, "700", INK, "start"))
            lx += n * unit_px * 0.6 + 230
    for k in seq:
        c, n, _ = sizes[k]
        w = n * unit_px
        b += f'<rect x="{x:.1f}" y="{y0}" width="{w:.1f}" height="{h}" rx="3" fill="{col[c]}" stroke="{INK}" stroke-width="2.4"/>'
        for j in range(int(n // 2.5)):
            cx = x + (j + 0.5) * w / int(n // 2.5)
            b += f'<rect x="{cx-8:.1f}" y="{y0-9}" width="16" height="9" fill="{col[c]}" stroke="{INK}" stroke-width="1.6"/>'
        x += w
    W = max(x + 10, 560 if legend else 0)
    return svg._svg(W, y0 + h + 10, b)


# ---------------------------------------------------------------- shapes and sides
def _lab_pos(p, q, cx, cy, off, text="", orient=None):
    """a point beside side p-q, `off` outside the shape (inside when off < 0). orient = the sign of the polygon's
    signed area (screen coordinates); None: away from the center point (cx, cy)."""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy) or 1
    if orient is not None:
        nx, ny = (dy / L, -dx / L) if orient > 0 else (-dy / L, dx / L)
    else:
        nx, ny = -dy / L, dx / L
        if (mx + nx - cx) ** 2 + (my + ny - cy) ** 2 < (mx - cx) ** 2 + (my - cy) ** 2:
            nx, ny = -nx, -ny
    if text and off > 0:
        off = off * 0.7 + abs(nx) * len(text) * off * 0.27
    return mx + nx * off, my + ny * off


def shape(pts, labels=None, s=40, fill="#d6ecd0", closed=True, fs=30, name=None, trace=False, colors=None, pad=None):
    """a polygon from points in cm units (y down). labels: one per side (side i joins point i and point i+1), None or ""
    = no label. closed=False leaves out the last side (an open shape, no perimeter). trace=True draws red arrows round the
    edge. colors: one stroke color per side."""
    px = pad if pad is not None else (fs * (1.0 + 0.55 * max(len(t or '') for t in labels)) if labels else 16)
    py = pad if pad is not None else (fs * 1.75 if labels else 16)
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    P = [((x - min(xs)) * s + px, (y - min(ys)) * s + py) for x, y in pts]
    W, H = (max(xs) - min(xs)) * s + 2 * px, (max(ys) - min(ys)) * s + 2 * py
    cx, cy = sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P)
    n = len(P)
    orient = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n))
    sides = n if closed else n - 1
    b = ""
    if closed:
        b += f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="{fill}" stroke="none"/>'
    for i in range(sides):
        p, q = P[i], P[(i + 1) % n]
        c = colors[i] if colors else INK
        b += f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{c}" stroke-width="{5 if colors else 3.4}" stroke-linecap="round"/>'
        if labels and labels[i]:
            x, y = _lab_pos(p, q, cx, cy, fs * 1.0, labels[i], orient)
            b += T(x, y + fs * 0.36, labels[i], fs, "700", c if colors else INK)
        if trace:
            x, y = _lab_pos(p, q, cx, cy, -16, "", orient)
            ang = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
            b += f'<polygon points="-11,-9 11,0 -11,9" fill="{RED}" transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})"/>'
    if trace:
        inset = [(cx + (x - cx) * 0.86, cy + (y - cy) * 0.86) for x, y in P]
        b += f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in inset)}" fill="none" stroke="{RED}" stroke-width="2.4" stroke-dasharray="8 5"/>'
    if name:
        b += T(cx, cy + fs * 0.4, name, fs + 4, "700")
    return svg._svg(W, H, b)


def lettered(*shapes_, gap=40, fs=30):
    """shapes side by side, each with a red letter (A, B, C) above it."""
    import re
    parts = []
    for i, sv in enumerate(shapes_):
        m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', sv)
        w, h = float(m.group(1)), float(m.group(2))
        inner = sv[sv.index(">") + 1: sv.rindex("</svg>")]
        parts.append((w, h, inner, "ABCDE"[i]))
    H = max(p[1] for p in parts) + fs + 10
    x, b = 0, ""
    for w, h, inner, lt in parts:
        b += T(x + w / 2, fs, lt, fs, "700", RED)
        b += f'<g transform="translate({x:.1f},{fs + 10 + (H - fs - 10 - h) / 2:.1f})">{inner}</g>'
        x += w + gap
    return svg._svg(x - gap, H, b)


def perim_cells(cells):
    """the perimeter (in unit sides) of a shape made of grid squares."""
    S = set(map(tuple, cells))
    return sum(1 for (x, y) in S for d in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (x + d[0], y + d[1]) not in S)


def grid_shape(cells, cols, rows, s=34, fill="#cfe3f5", name=None, key=False):
    """a centimeter grid (cols x rows squares) with a shape made of shaded squares; the shape's edge is thick.
    key=True writes "1 cm" beside the top-left square."""
    S = set(map(tuple, cells))
    x0, y0 = 10, 34 if key else 10
    b = ""
    for (x, y) in S:
        b += f'<rect x="{x0+x*s}" y="{y0+y*s}" width="{s}" height="{s}" fill="{fill}"/>'
    for i in range(cols + 1):
        b += f'<line x1="{x0+i*s}" y1="{y0}" x2="{x0+i*s}" y2="{y0+rows*s}" stroke="{GRIDC}" stroke-width="1.2"/>'
    for j in range(rows + 1):
        b += f'<line x1="{x0}" y1="{y0+j*s}" x2="{x0+cols*s}" y2="{y0+j*s}" stroke="{GRIDC}" stroke-width="1.2"/>'
    for (x, y) in S:
        X, Y = x0 + x * s, y0 + y * s
        if (x, y - 1) not in S: b += f'<line x1="{X}" y1="{Y}" x2="{X+s}" y2="{Y}" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/>'
        if (x, y + 1) not in S: b += f'<line x1="{X}" y1="{Y+s}" x2="{X+s}" y2="{Y+s}" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/>'
        if (x - 1, y) not in S: b += f'<line x1="{X}" y1="{Y}" x2="{X}" y2="{Y+s}" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/>'
        if (x + 1, y) not in S: b += f'<line x1="{X+s}" y1="{Y}" x2="{X+s}" y2="{Y+s}" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/>'
    if name:
        xs = [c[0] for c in S]; ys = [c[1] for c in S]
        b += T(x0 + (min(xs) + max(xs) + 1) / 2 * s, y0 + (min(ys) + max(ys) + 1) / 2 * s + 10, name, 28, "700")
    if key:
        b += (f'<path d="M{x0},{y0-8} L{x0},{y0-16} L{x0+s},{y0-16} L{x0+s},{y0-8}" fill="none" stroke="{RED}" stroke-width="2"/>'
              + T(x0 + s + 8, y0 - 10, "1 cm", 20, "700", RED, "start"))
    return svg._svg(x0 * 2 + cols * s, y0 + rows * s + 10, b)


def rect_cells(c, r, x=0, y=0):
    return [(x + i, y + j) for i in range(c) for j in range(r)]


def draw_grid(cols=12, rows=6, s=34):
    """an empty centimeter grid to draw on (students write in it)."""
    return WR(grid_shape([], cols, rows, s=s))


# ---------------------------------------------------------------- measuring with a ruler
def _vruler(x, y0, n, ppu, fs=20):
    """a vertical ruler whose LEFT edge is at x; 0 at y0 (top), n cm going down; mm marks on the left edge."""
    w = 58
    b = f'<rect x="{x}" y="{y0-12}" width="{w}" height="{n*ppu+24:.1f}" rx="4" fill="{RULER}" stroke="{INK}" stroke-width="2"/>'
    for i in range(n * 10 + 1):
        yy = y0 + i * ppu / 10
        ln, sw = (w * 0.42, 2.2) if i % 10 == 0 else (w * 0.30, 1.4) if i % 5 == 0 else (w * 0.2, 1.1)
        b += f'<line x1="{x}" y1="{yy:.1f}" x2="{x+ln:.1f}" y2="{yy:.1f}" stroke="{INK}" stroke-width="{sw}"/>'
    for i in range(n + 1):
        b += T(x + w * 0.42 + 4, y0 + i * ppu + fs * 0.36, str(i), fs, "700", INK, "start")
    return b


def rect_on_rulers(w, h, ppu=40, fill="#fff3c4"):
    """a w cm by h cm rectangle: a ruler under its bottom side (0 at the left corner) and a ruler down its right side
    (0 at the top corner). Students read both rulers."""
    x0, yt = 40, 24
    xr, yb = x0 + w * ppu, yt + h * ppu
    b = f'<rect x="{x0}" y="{yt}" width="{w*ppu}" height="{h*ppu}" fill="{fill}" stroke="{INK}" stroke-width="3"/>'
    b += ruler_body(x0, yb + 1, w, ppu, mm=True, labels="cm", h=54)
    b += _vruler(xr + 1, yt, h, ppu)
    b += f'<line x1="{xr}" y1="{yt-14}" x2="{xr}" y2="{yt}" stroke="{RED}" stroke-width="1.6" stroke-dasharray="4 3"/>'
    return svg._svg(xr + 72, yb + 62, b)


def sides_on_rulers(lengths, pts, s=30, ppu=40, colors=(RED, BLUE, GRN, "#7b3fa8", "#c07a00")):
    """a small shape with colored, lettered sides, and each side drawn on its own ruler (side A, side B ...)."""
    letters = "ABCDE"
    n = len(lengths)
    sh = shape(pts, labels=[letters[i] for i in range(n)], s=s, fill="#f4f4f4", colors=list(colors[:n]), fs=24)
    import re
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', sh)
    sw, shh = float(m.group(1)), float(m.group(2))
    inner = sh[sh.index(">") + 1: sh.rindex("</svg>")]
    gx = sw + 30
    row = 92
    nmax = int(max(lengths)) + 1
    b = f'<g transform="translate(0,{max(0, (n*row - shh)/2):.1f})">{inner}</g>'
    for i, L in enumerate(lengths):
        y = i * row
        x0 = gx + 70
        b += T(gx + 4, y + 30, letters[i], 26, "700", colors[i], "start")
        b += f'<line x1="{x0}" y1="{y+22}" x2="{x0+L*ppu:.1f}" y2="{y+22}" stroke="{colors[i]}" stroke-width="7"/>'
        b += ruler_body(x0, y + 30, nmax, ppu, mm=True, labels="cm", h=50)
    return svg._svg(gx + 70 + nmax * ppu + 30, max(n * row, shh) + 4, b)


# ---------------------------------------------------------------- Arabic key words
_EXTRA = {   # not in the word bank: flagged for Tim
    "closed": "مغلق (mughlaq)", "open": "مفتوح (maftuh)", "millimeter": "مليمتر (milimitr)",
    "gap": "فجوة (fajwa)",   # the word bank's "gap" is a time gap
}


def ar(*words):
    """'Arabic: perimeter المحيط (al-muhit), ...' for the ell line (key words only)."""
    import wordbank as W
    out = []
    for w in words:
        v = _EXTRA.get(w)
        if not v:
            a, t = W.ar(w), W.translit(w)
            assert a, f"no Arabic for {w}"
            v = f"{a} ({t})"
        out.append(f"{w} {v}")
    return "Arabic: " + ", ".join(out) + "."


def learn_note4(words, point, say, student, tier2, watch, ar_words=()):
    from lessons import _gd
    ell = "Say each word. Students repeat. Point to the picture." + (" " + ar(*ar_words) if ar_words else "")
    return _gd(intro=f"In this part we learn 3 words: {', '.join(words)}.", point=point,
               steps=["Say each word. Students repeat it.", "Point to the picture for each word.", "Read the rule together.",
                      "Say the stem: choral, partner, alone."],
               say=say, student=student, ell=ell, tier2=tier2, watch=watch)
