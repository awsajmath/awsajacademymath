"""Shared drawings for the W07 / W08 G3 lessons (efficient multiplication, partition shapes into equal areas,
non-unit fractions, the whole, counting past 1, breaking apart mixed numbers and fraction number lines).
Not a lesson file (leading underscore). Builds on defs/_w09_g3g4.py, defs/_g4_fractions_b.py, defs/_g4_fractions.py
and defs/g4_recognise_equivalent_fractions.py (imported, never edited):
  arr      an array of counters, split into colored parts (partition), with crossed-out columns or rows (adjust)
  talk     a named speech bubble with lines of plain text
  dh       a double-and-halve diagram (12 × 5 → 6 × 10)
  gshape   a shape made of grid squares, cut into parts with thick lines (equal area, different shapes)
  rparts / cparts / hexparts / sqdiag / triparts   shapes cut into equal or unequal parts
  iline    a 0 to 1 number line for counting intervals (labels over the gaps, boxes, guide dots, uneven marks)
  mline    a number line between whole numbers in fraction steps, with mixed-number labels, boxes and arrows
  wline    a whole-number line with an arrow
  track    a number track (cells with fractions or mixed numbers, empty cells to write in)
  clock    an analog clock
"""
import math
import svg
from defs.g4_recognise_equivalent_fractions import _box, _frac, F, ORANGE
from defs._g4_fractions import _tok, _tok_w, pies, barsm, row, col
from defs._g4_fractions_b import xeq, cards2, caption, C1, C2, C3, C4, C5, RED
from defs._w09_g3g4 import M, nl, says_t, chain, _t, _wr

__all__ = ["arr", "talk", "dh", "gshape", "rparts", "cparts", "hexparts", "sqdiag", "triparts", "iline", "mline", "wline",
           "track", "clock", "lab", "paint_bar", "M", "xeq", "cards2", "caption", "row", "col", "pies", "barsm", "says_t",
           "chain", "C1", "C2", "C3", "C4", "C5", "RED", "ORANGE", "GREY"]

GREY = "#d9dde2"
PARTC = [C1, C2, C3, C4, C5, "#c9b3e6"]


# ---------------------------------------------------------------- multiplication
def arr(rows, cols, r=10, gap=26, split=None, rsplit=None, cross=0, rcross=0, top=None, left=None):
    """rows × cols counters. split = k: the first k columns blue, the rest orange, a dashed line between.
    rsplit = k: the same for rows. cross / rcross = the last columns / rows are hollow, inside a red dashed frame
    (taken away). top = [(label, c0, c1)] labels over column ranges; left = [(label, r0, r1)] labels beside row ranges."""
    lx = 44 if left else 8
    ty = 40 if top else 8
    X = lambda c: lx + gap / 2 + c * gap
    Y = lambda rr: ty + gap / 2 + rr * gap
    body = ""
    for rr in range(rows):
        for c in range(cols):
            gone = c >= cols - cross or rr >= rows - rcross
            if gone:
                fill, st = "white", "#9aa3ad"
            elif split is not None:
                fill, st = (C1 if c < split else C2), "#2b4a66"
            elif rsplit is not None:
                fill, st = (C1 if rr < rsplit else C2), "#2b4a66"
            else:
                fill, st = C1, "#2b4a66"
            body += f'<circle cx="{X(c):.1f}" cy="{Y(rr):.1f}" r="{r}" fill="{fill}" stroke="{st}" stroke-width="1.8"/>'
    W = lx + cols * gap + 8
    H = ty + rows * gap + 8
    if split is not None:
        x = lx + split * gap
        body += f'<line x1="{x}" y1="{ty - 4}" x2="{x}" y2="{ty + rows * gap + 4}" stroke="{RED}" stroke-width="3" stroke-dasharray="8 5"/>'
    if rsplit is not None:
        y = ty + rsplit * gap
        body += f'<line x1="{lx - 4}" y1="{y}" x2="{lx + cols * gap + 4}" y2="{y}" stroke="{RED}" stroke-width="3" stroke-dasharray="8 5"/>'
    if cross:
        x = lx + (cols - cross) * gap
        body += f'<rect x="{x + 2}" y="{ty + 2}" width="{cross * gap - 4}" height="{rows * gap - 4}" rx="8" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="7 5"/>'
    if rcross:
        y = ty + (rows - rcross) * gap
        body += f'<rect x="{lx + 2}" y="{y + 2}" width="{cols * gap - 4}" height="{rcross * gap - 4}" rx="8" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="7 5"/>'
    for (t, c0, c1) in (top or []):
        a, b = lx + c0 * gap + 4, lx + c1 * gap - 4
        body += (f'<path d="M{a},{ty - 6} L{a},{ty - 12} L{b},{ty - 12} L{b},{ty - 6}" fill="none" stroke="#555" stroke-width="2"/>'
                 + _t((a + b) / 2, ty - 17, t, 20))
    for (t, r0, r1) in (left or []):
        a, b = ty + r0 * gap + 4, ty + r1 * gap - 4
        body += (f'<path d="M{lx - 6},{a} L{lx - 12},{a} L{lx - 12},{b} L{lx - 6},{b}" fill="none" stroke="#555" stroke-width="2"/>'
                 + _t(lx - 26, (a + b) / 2 + 7, t, 20))
    return svg._svg(round(W), round(H), body)


def talk(name, lines_, fs=22, w=None):
    """A named speech bubble with one line of plain text per item of lines_."""
    lh = fs * 1.4
    w = w or max(160, max(len(s) for s in lines_ + [name + ":"]) * fs * 0.52 + 40)
    h = 40 + len(lines_) * lh + 8
    body = (f'<rect x="3" y="3" width="{w:.0f}" height="{h:.0f}" rx="16" fill="white" stroke="#222" stroke-width="2.5"/>'
            f'<path d="M 30 {h + 2:.0f} L 22 {h + 22:.0f} L 50 {h + 2:.0f}" fill="white" stroke="#222" stroke-width="2.5"/>'
            f'<rect x="28" y="{h - 2:.0f}" width="24" height="6" fill="white"/>'
            + _t(18, 30, name + ":", fs - 2, anchor="start"))
    for i, ln in enumerate(lines_):
        body += _t(18, 40 + (i + 0.78) * lh, ln, fs, w="400", anchor="start")
    return svg._svg(round(w + 8), round(h + 26), body)


def dh(a, b, c, d, fs=40):
    """Double and halve: a × b on top, c × d below (None = a box), arrows 'halve' under a and 'double' under b."""
    cw = 110
    xs = [20, 20 + cw + 60]
    y1, y2 = 50, 190
    body = ""
    for (v, x, y) in ((a, xs[0], y1), (b, xs[1], y1), (c, xs[0], y2), (d, xs[1], y2)):
        if v is None:
            body += _box(x + 10, y - fs * 0.95, cw - 20, fs * 1.4)
        else:
            body += _t(x + cw / 2, y, v, fs)
    for y in (y1, y2):
        body += _t(xs[0] + cw + 30, y, "×", fs)
    for (x, word) in ((xs[0], "halve"), (xs[1], "double")):
        cx = x + cw / 2
        body += (f'<line x1="{cx}" y1="{y1 + 18}" x2="{cx}" y2="{y2 - fs - 8}" stroke="{ORANGE}" stroke-width="3.5"/>'
                 f'<polygon points="{cx - 8},{y2 - fs - 14} {cx + 8},{y2 - fs - 14} {cx},{y2 - fs}" fill="{ORANGE}"/>'
                 + _t(cx + 14, (y1 + y2) / 2 - 4, word, 22, fill=ORANGE, anchor="start"))
    s = svg._svg(xs[1] + cw + 90, y2 + 24, body)
    return _wr(s, None in (a, b, c, d))


# ---------------------------------------------------------------- shapes cut into parts
def gshape(parts, s=44, shade=(), grid=True, write=False, fills=None):
    """A shape made of grid squares. parts = list of cell lists [(row, col), ...], one list per part.
    Thick lines go around each part; thin gray lines show the grid squares inside a part (grid=True).
    shade = indices of the parts to color (fills = one color per part, default one blue for all)."""
    owner = {}
    for i, cells in enumerate(parts):
        for rc in cells:
            owner[rc] = i
    R = max(r for r, _ in owner) + 1
    Cc = max(c for _, c in owner) + 1
    x0 = y0 = 6
    body = ""
    for (r, c), i in owner.items():
        f = (fills[i] if fills else C1) if i in shade else "white"
        body += f'<rect x="{x0 + c * s}" y="{y0 + r * s}" width="{s}" height="{s}" fill="{f}" stroke="none"/>'
    thin, thick = "", ""
    for (r, c), i in owner.items():
        x, y = x0 + c * s, y0 + r * s
        for (dr, dc, x1, y1, x2, y2) in ((-1, 0, x, y, x + s, y), (1, 0, x, y + s, x + s, y + s),
                                         (0, -1, x, y, x, y + s), (0, 1, x + s, y, x + s, y + s)):
            nb = owner.get((r + dr, c + dc))
            if nb != i:
                thick += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#222" stroke-width="4" stroke-linecap="round"/>'
            elif grid and (dr == 1 or dc == 1):
                thin += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#9aa3ad" stroke-width="1.4"/>'
    s_ = svg._svg(2 * x0 + Cc * s, 2 * y0 + R * s, body + thin + thick)
    return _wr(s_, write)


def rect_cells(rows, cols):
    return [(r, c) for r in range(rows) for c in range(cols)]


def rparts(cuts, w=300, h=110, shade=(), vertical=True, write=False, fill=C1):
    """A rectangle cut at the given fractions of its width (vertical=True) or height; shade = part indices."""
    xs = [0] + list(cuts) + [1]
    body = ""
    for i in range(len(xs) - 1):
        a, b = xs[i], xs[i + 1]
        f = fill if i in shade else "white"
        if vertical:
            body += f'<rect x="{6 + a * w:.1f}" y="6" width="{(b - a) * w:.1f}" height="{h}" fill="{f}" stroke="#222" stroke-width="3"/>'
        else:
            body += f'<rect x="6" y="{6 + a * h:.1f}" width="{w}" height="{(b - a) * h:.1f}" fill="{f}" stroke="#222" stroke-width="3"/>'
    body += f'<rect x="6" y="6" width="{w}" height="{h}" fill="none" stroke="#222" stroke-width="4"/>'
    out = svg._svg(w + 12, h + 12, body)
    n_ = len(xs) - 1
    if n_ > 1 and set(range(n_)) <= set(shade) and len({round(xs[i + 1] - xs[i], 4) for i in range(n_)}) == 1: out = svg.whole_ring(out, 6, 6, w, h)
    return _wr(out, write)


def cparts(fracs, r=70, shade=(), fill=C1, write=False):
    """A circle cut by radii at the given fractions of a turn (from 12 o'clock, clockwise). fracs must start at 0.
    shade = indices of the parts (part i runs from fracs[i] to the next)."""
    cx = cy = r + 6
    P = lambda t: (cx + r * math.sin(2 * math.pi * t), cy - r * math.cos(2 * math.pi * t))
    body = ""
    ts = list(fracs) + [1]
    for i in range(len(fracs)):
        if i in shade:
            a, b = ts[i], ts[i + 1]
            (x0, y0), (x1, y1) = P(a), P(b)
            big = 1 if b - a > 0.5 else 0
            body += f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {big} 1 {x1:.1f},{y1:.1f} Z" fill="{fill}"/>'
    for t in fracs:
        x, y = P(t)
        body += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#222" stroke-width="3"/>'
    body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#222" stroke-width="4"/>'
    return _wr(svg._svg(2 * r + 12, 2 * r + 12, body), write)


def hexparts(r=72, shade=(), fill=C1, n=6):
    """A regular hexagon (flat top) cut from the center into 6 equal triangles (n=6) or 3 equal rhombuses (n=3)."""
    cx, cy = r + 6, r * 0.866 + 6
    pts = [(cx + r * math.cos(math.pi / 3 * k), cy + r * math.sin(math.pi / 3 * k)) for k in range(6)]
    body = ""
    if n == 6:
        for k in range(6):
            a, b = pts[k], pts[(k + 1) % 6]
            f = fill if k in shade else "white"
            body += f'<polygon points="{cx},{cy} {a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f}" fill="{f}" stroke="#222" stroke-width="3"/>'
    else:
        for k in range(3):
            a, b, c = pts[2 * k], pts[2 * k + 1], pts[(2 * k + 2) % 6]
            f = fill if k in shade else "white"
            body += f'<polygon points="{cx},{cy} {a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f} {c[0]:.1f},{c[1]:.1f}" fill="{f}" stroke="#222" stroke-width="3"/>'
    body += '<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '" fill="none" stroke="#222" stroke-width="4"/>'
    return svg._svg(round(2 * r + 12), round(2 * r * 0.866 + 12), body)


def sqdiag(s=150, shade=(), fill=C1):
    """A square cut along both diagonals into 4 equal triangles (0 top, 1 right, 2 bottom, 3 left)."""
    o = 6
    c = o + s / 2
    corners = [(o, o), (o + s, o), (o + s, o + s), (o, o + s)]
    body = ""
    for k in range(4):
        a, b = corners[k], corners[(k + 1) % 4]
        f = fill if k in shade else "white"
        body += f'<polygon points="{c},{c} {a[0]},{a[1]} {b[0]},{b[1]}" fill="{f}" stroke="#222" stroke-width="3"/>'
    body += f'<rect x="{o}" y="{o}" width="{s}" height="{s}" fill="none" stroke="#222" stroke-width="4"/>'
    return svg._svg(s + 12, s + 12, body)


def triparts(cut=0.5, w=170, h=140, shade=(), fill=C1):
    """A triangle (apex at the top) cut by a line from the apex to the base at `cut` of the base.
    cut=0.5 gives 2 equal halves (a line down the middle)."""
    o = 6
    A, B, C = (o + w / 2, o), (o, o + h), (o + w, o + h)
    D = (o + cut * w, o + h)
    body = ""
    for k, poly in enumerate(((A, B, D), (A, D, C))):
        f = fill if k in shade else "white"
        body += '<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in poly) + f'" fill="{f}" stroke="#222" stroke-width="3"/>'
    body += '<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in (A, B, C)) + '" fill="none" stroke="#222" stroke-width="4"/>'
    return svg._svg(w + 12, h + 12, body)


def lab(pic, text, fs=24):
    """A picture with a letter or short caption under it."""
    return col(pic, caption(text, fs=fs, color="#222"), gap=2)


def paint_bar(d, shaded, covered, w=420, h=60):
    """A bar of d equal parts: parts in `shaded` are blue, parts in `covered` are hidden under a paint blot."""
    cw = w / d
    o = 8
    body = ""
    for i in range(d):
        body += f'<rect x="{o + i * cw:.1f}" y="{o + 14}" width="{cw:.1f}" height="{h}" fill="{C1 if i in shaded else "white"}" stroke="#222" stroke-width="2.5"/>'
    if covered:
        a, b = o + min(covered) * cw, o + (max(covered) + 1) * cw
        m = (a + b) / 2
        y0, y1 = o, o + h + 28
        body += (f'<path d="M{a - 6:.1f},{y0 + 18} Q{a + 10:.1f},{y0 - 6} {m - 20:.1f},{y0 + 6} Q{m:.1f},{y0 - 10} {m + 24:.1f},{y0 + 4} '
                 f'Q{b + 4:.1f},{y0 - 4} {b + 6:.1f},{y0 + 22} Q{b + 18:.1f},{(y0 + y1) / 2:.1f} {b + 4:.1f},{y1 - 14} '
                 f'Q{b - 6:.1f},{y1 + 4} {m + 16:.1f},{y1 - 2} Q{m:.1f},{y1 + 10} {m - 22:.1f},{y1} Q{a:.1f},{y1 + 6} {a - 4:.1f},{y1 - 16} '
                 f'Q{a - 18:.1f},{(y0 + y1) / 2:.1f} {a - 6:.1f},{y0 + 18} Z" fill="#8d6e63" stroke="#5d4037" stroke-width="2"/>')
    return svg._svg(round(w + 2 * o + 12), round(h + 2 * o + 30), body)


# ---------------------------------------------------------------- number lines
def iline(n, w=520, fs=24, over=None, boxes=False, blank=False, guides=0, uneven=None, above=None, mark=None, write=None):
    """A 0 to 1 number line. n equal intervals (inner markers at k/n); uneven = list of inner marker positions
    (fractions of the line) instead; blank = only 0 and 1 (students draw the markers).
    over = token written over every interval (e.g. (1, 4)); boxes = a write-in box over every interval.
    guides = k gray guide dots under the line at k equal steps (help to draw equal parts).
    above = {marker index: token} labels over markers; mark = marker index with an orange dot."""
    x0 = 30
    y = 30 + (fs * 2.4 + 14 if (over or boxes or above) else 0)
    body = f'<line x1="{x0 - 10}" y1="{y}" x2="{x0 + w + 10}" y2="{y}" stroke="#222" stroke-width="3"/>'
    if blank:
        inner = []
    elif uneven is not None:
        inner = list(uneven)
    else:
        inner = [k / n for k in range(1, n)]
    pos = [0] + inner + [1]
    for i, p in enumerate(pos):
        end = i in (0, len(pos) - 1)
        x = x0 + p * w
        body += f'<line x1="{x:.1f}" y1="{y - (18 if end else 13)}" x2="{x:.1f}" y2="{y + (18 if end else 13)}" stroke="#222" stroke-width="{3.4 if end else 2.6}"/>'
    body += _t(x0, y + 26 + fs, "0", fs + 6) + _t(x0 + w, y + 26 + fs, "1", fs + 6)
    for i in range(len(pos) - 1):
        cx = x0 + (pos[i] + pos[i + 1]) / 2 * w
        if over:
            body += _frac(cx, y - 18 - fs * 1.1, over[0], over[1], fs)
        elif boxes:
            bw = min(52, (pos[i + 1] - pos[i]) * w - 10)
            body += _box(cx - bw / 2, y - 22 - fs * 2.2, bw, fs * 2.2)
    for i, tk in (above or {}).items():
        x = x0 + pos[i] * w
        body += _frac(x, y - 22 - fs * 1.1, tk[0], tk[1], fs)
    if guides:
        for k in range(1, guides):
            body += f'<circle cx="{x0 + w * k / guides:.1f}" cy="{y + 10}" r="4.2" fill="#5f6b78"/>'
    if mark is not None:
        body += f'<circle cx="{x0 + pos[mark] * w:.1f}" cy="{y}" r="8" fill="{ORANGE}" stroke="#222" stroke-width="1.5"/>'
    s = svg._svg(round(x0 * 2 + w), round(y + 34 + fs * 1.4), body)
    return _wr(s, write if write is not None else (boxes or blank))


def _auto(v, d):
    """label for the point v/d (v counts steps of 1/d from 0)."""
    if v % d == 0:
        return str(v // d)
    return M(v // d, v % d, d) if v > d else (v, d)


def mline(d, lo, hi, w=600, fs=22, show=(), boxes=(), arrows=None, bw=None, mid=False, write=None, dot=None):
    """A number line from lo to hi (whole numbers, always labeled) in steps of 1/d.
    show = steps (counted from lo) labeled with their fraction or mixed number; boxes = steps with a write-in box
    under them; arrows = {step: token or None} an arrow down onto that check from a label (None = a box) above;
    mid = a dashed 'midpoint' marker halfway between each pair of whole numbers; dot = steps with an orange dot."""
    n = (hi - lo) * d
    x0 = 34
    X = lambda i: x0 + w * i / n
    sp = w / n
    bw = bw or min(70, sp - 8)
    top = (fs * 2.6 + 50) if arrows else (34 if mid else 14)
    y = top + 20
    body = f'<line x1="{x0 - 14}" y1="{y}" x2="{X(n) + 14}" y2="{y}" stroke="#222" stroke-width="3"/>'
    for i in range(n + 1):
        big = i % d == 0
        body += f'<line x1="{X(i):.1f}" y1="{y - (18 if big else 12)}" x2="{X(i):.1f}" y2="{y + (18 if big else 12)}" stroke="#222" stroke-width="{3.4 if big else 2.2}"/>'
        if big:
            body += _t(X(i), y + 30 + fs, lo + i // d, fs + 8)
        elif i in boxes:
            body += _box(X(i) - bw / 2, y + 20, bw, fs * 2.6)
        elif i in show:
            tk = _auto(lo * d + i, d)
            body += _tok(X(i) - _tok_w(tk, fs) / 2, y + 22 + fs * 1.15, tk, fs)
    if mid:
        for k in range(hi - lo):
            x = x0 + w * (k + 0.5) / (hi - lo)
            body += (f'<line x1="{x:.1f}" y1="{y - 30}" x2="{x:.1f}" y2="{y + 6}" stroke="{RED}" stroke-width="2.4" stroke-dasharray="5 4"/>'
                     + _t(x, y - 36, "midpoint", 18, fill=RED))
    for i in (dot or ()):
        body += f'<circle cx="{X(i):.1f}" cy="{y}" r="8" fill="{ORANGE}" stroke="#222" stroke-width="1.5"/>'
    for i, tk in (arrows or {}).items():
        x = X(i)
        if tk is None:
            body += _box(x - 36, 4, 72, fs * 2.6)
        else:
            body += _tok(x - _tok_w(tk, fs) / 2, 4 + fs * 1.3, tk, fs)
        y0 = 4 + fs * 2.6 + 4                  # the shaft starts just under the label or box
        body += (f'<line x1="{x:.1f}" y1="{y0:.1f}" x2="{x:.1f}" y2="{y - 30}" stroke="{ORANGE}" stroke-width="3.6"/>'
                 f'<polygon points="{x - 10:.1f},{y - 32} {x + 10:.1f},{y - 32} {x:.1f},{y - 14}" fill="{ORANGE}"/>')
    H = y + 30 + fs * 2.6 + (14 if boxes else 4)
    blank = bool(boxes) or (arrows is not None and None in arrows.values())
    return _wr(svg._svg(round(X(n) + 34), round(H), body), write if write is not None else blank)


def wline(lo, hi, step, label_every, arrow=None, w=560, fs=22):
    """A whole-number line from lo to hi with a check off every `step`, labeled every `label_every` tick marks, and an arrow
    with an empty box above the value `arrow`."""
    n = (hi - lo) // step
    x0 = 30
    X = lambda v: x0 + w * (v - lo) / (hi - lo)
    y = 110
    body = f'<line x1="{x0 - 10}" y1="{y}" x2="{x0 + w + 10}" y2="{y}" stroke="#222" stroke-width="3"/>'
    for i in range(n + 1):
        v = lo + i * step
        labd = i % label_every == 0
        body += f'<line x1="{X(v):.1f}" y1="{y - (15 if labd else 10)}" x2="{X(v):.1f}" y2="{y + (15 if labd else 10)}" stroke="#222" stroke-width="{3 if labd else 2}"/>'
        if labd:
            body += _t(X(v), y + 24 + fs, v, fs + 2)
    if arrow is not None:
        x = X(arrow)
        body += (_box(x - 34, 4, 68, 50) +
                 f'<line x1="{x:.1f}" y1="60" x2="{x:.1f}" y2="{y - 20}" stroke="{ORANGE}" stroke-width="3.4"/>'
                 f'<polygon points="{x - 8:.1f},{y - 26} {x + 8:.1f},{y - 26} {x:.1f},{y - 12}" fill="{ORANGE}"/>')
    return _wr(svg._svg(round(2 * x0 + w), round(y + 34 + fs), body), arrow is not None)


def track(items, fs=26, ch=86, minw=96, gap=10, jump=None):
    """A number track: cells holding tokens (str, (n, d), ('m', w, n, d)); None = an empty cell to write in.
    jump = a label (e.g. '+ 2/6' as a token list) shown over the first gap as an example jump."""
    ws = [max(minw, (_tok_w(it, fs) + 30) if it is not None else minw) for it in items]
    top = 46 if jump else 4
    body, x = "", 4
    centers = []
    for it, cw in zip(items, ws):
        fill = "#eef5fc" if it is not None else "white"
        body += f'<rect x="{x:.0f}" y="{top}" width="{cw:.0f}" height="{ch}" rx="8" fill="{fill}" stroke="#444" stroke-width="2.5"/>'
        if isinstance(it, str) and it.isdigit():          # a whole number: same size as the whole part of a mixed number
            body += _t(x + cw / 2, top + ch / 2 + fs * 0.45, it, round(fs * 1.25))
        elif it is not None:
            body += _tok(x + (cw - _tok_w(it, fs)) / 2, top + ch / 2, it, fs)
        centers.append(x + cw / 2)
        x += cw + gap
    if jump:
        a, b = centers[0], centers[1]
        body += (f'<path d="M{a:.0f},{top - 2} Q{(a + b) / 2:.0f},{top - 34} {b:.0f},{top - 2}" fill="none" stroke="{ORANGE}" stroke-width="2.8"/>'
                 + svg.arc_head((a + b) / 2, top - 34, b, top - 2, ORANGE)
                 + _t((a + b) / 2 + 40, top - 20, jump, 20, fill=ORANGE, anchor="start"))
    return _wr(svg._svg(round(x - gap + 4), top + ch + 6, body), None in items)


# ---------------------------------------------------------------- time
def clock(h, m, r=84):
    """An analog clock showing h:m (numbers 1 to 12, minute tick marks)."""
    from clock import clock_svg                         # the one shared clock (Tim, 4 Dec)
    s = clock_svg(h, m, size=max(200, 2 * r + 16)).replace('px" height=', '" height=', 1).replace('px" role=', '" role=', 1)
    return s
    cx = cy = r + 8
    body = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="#222" stroke-width="4"/>'
    for k in range(60):
        a = 2 * math.pi * k / 60
        l = 9 if k % 5 == 0 else 4
        body += (f'<line x1="{cx + (r - 3) * math.sin(a):.1f}" y1="{cy - (r - 3) * math.cos(a):.1f}" '
                 f'x2="{cx + (r - 3 - l) * math.sin(a):.1f}" y2="{cy - (r - 3 - l) * math.cos(a):.1f}" stroke="#222" stroke-width="{2.4 if k % 5 == 0 else 1.2}"/>')
    am = 2 * math.pi * m / 60
    ah = 2 * math.pi * ((h % 12) + m / 60) / 12
    body += (f'<line x1="{cx}" y1="{cy}" x2="{cx + r * 0.5 * math.sin(ah):.1f}" y2="{cy - r * 0.5 * math.cos(ah):.1f}" stroke="#222" stroke-width="6" stroke-linecap="round"/>'
             f'<line x1="{cx}" y1="{cy}" x2="{cx + r * 0.8 * math.sin(am):.1f}" y2="{cy - r * 0.8 * math.cos(am):.1f}" stroke="#1f6fb2" stroke-width="3.6" stroke-linecap="round"/>'
             f'<circle cx="{cx}" cy="{cy}" r="5" fill="#222"/>')
    body += svg.clock_numbers(cx, cy, r, 12, min(20, round(r * 0.24)))   # over the hands, never crowded
    return svg._svg(2 * r + 16, 2 * r + 16, body)
