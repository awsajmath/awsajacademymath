"""Shared drawings for the G5 W09 lessons: factor-pair 'bugs', factor rainbows, Venn diagrams, rows of multiples,
decimal place value charts with counters (and equal groups), hundredths grids (with a shaded overlap for
tenths × tenths), tenths strips grouped for 'how many ___ in ___', short division and column grids,
×10 / ÷100 scaling arrows, a rounding number line and a strategy card."""
import svg
from defs.g4_recognise_equivalent_fractions import F, BLUE, ORANGE
from defs._g4_problems import _t, GREEN, LGREEN, LORANGE

RED = "#C0392B"
YEL = "#fff1a8"
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
CNT = {"100": (_PV["H"], "white"), "10": (_PV["T"], "#222"), "1": (_PV["O"], "white"),
       "0.1": (_DEC["t"], "white"), "0.01": (_DEC["h"], "white"), "0.001": (_DEC["th"], "white")}
PVH = {"Tens": _PVT["T"], "Ones": _PVT["O"], "Tenths": _DECT["t"], "Hundredths": _DECT["h"], "Thousandths": _DECT["th"]}
VAL = {"Tens": "10", "Ones": "1", "Tenths": "0.1", "Hundredths": "0.01", "Thousandths": "0.001"}


def W(s, on=True):
    """mark a picture as one students write into (more room on the sheet)."""
    return s.replace('<svg ', '<svg data-write="1" ', 1) if on else s


def _box(x, y, w, h, fill="white", stroke="#222", sw=2.5, rx=8, dash=False):
    d = ' stroke-dasharray="7 5"' if dash else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'


def _arrow(x1, y1, x2, y2, col="#222", sw=2.5):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - 12 * math.cos(a - 0.4), y2 - 12 * math.sin(a - 0.4))
    p2 = (x2 - 12 * math.cos(a + 0.4), y2 - 12 * math.sin(a + 0.4))
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{col}"/>')


def _pair(cx, cy, a, b, fs):
    """'a × b' centered at cx; None = an empty write-in box."""
    out = ""
    for x, v in ((cx - 40, a), (cx + 40, b)):
        if v is None:
            out += _box(x - 20, cy - fs * 0.85, 40, fs * 1.35, rx=4, sw=2)
        else:
            out += _t(x, cy + fs * 0.36, v, fs)
    return out + _t(cx, cy + fs * 0.36, "×", fs)


# ---------------------------------------------------------------- factor-pair bug
def factor_bug(n, pairs, fs=28, bw=136, bh=54, gap=66):
    """n in a circle, with an arrow out to a box for each factor pair (a, b); None = blank to fill."""
    k = len(pairs)
    left, right = pairs[0::2], pairs[1::2]
    rows = max(len(left), len(right))
    H = rows * gap + 20
    Wd = 2 * bw + 150
    cx, cy, r = Wd / 2, H / 2, 40
    body = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{YEL}" stroke="#222" stroke-width="3"/>' + _t(cx, cy + 10, n, 28)
    blank = False
    for side, lst in ((-1, left), (1, right)):
        for i, (a, b) in enumerate(lst):
            y = 10 + gap / 2 + i * gap + (rows - len(lst)) * gap / 2
            x = 8 if side < 0 else Wd - 8 - bw
            ex = x + bw if side < 0 else x
            import math
            ang = math.atan2(y - cy, ex - cx)
            body += _arrow(cx + r * math.cos(ang), cy + r * math.sin(ang), ex - side * 4, y)
            body += _box(x, y - bh / 2, bw, bh, fill="white")
            body += _pair(x + bw / 2, y, a, b, fs)
            blank = blank or a is None or b is None
    return W(svg._svg(Wd, H, body), blank)


# ---------------------------------------------------------------- factor rainbow
def rainbow(factors, blanks=(), cell=60, fs=30, arcs=True):
    """factors in order with arcs joining each factor pair (outside in). blanks = indexes drawn as empty boxes."""
    n = len(factors)
    npairs = n // 2
    top = 14 + (npairs * 15 + 14 if arcs else 0)
    body = ""
    xs = [8 + i * cell + cell / 2 for i in range(n)]
    if arcs:
        cols = [ORANGE, "#1f6fb2", GREEN, "#8a3ab3", RED, "#555"]
        for i in range(npairs):
            x1, x2 = xs[i], xs[n - 1 - i]
            hgt = 14 + (npairs - i) * 20
            body += (f'<path d="M {x1:.1f} {top - 2} C {x1:.1f} {top - hgt}, {x2:.1f} {top - hgt}, {x2:.1f} {top - 2}" '
                     f'fill="none" stroke="{cols[i % 6]}" stroke-width="3"/>')
    for i, f in enumerate(factors):
        if i in blanks:
            body += _box(xs[i] - 22, top, 44, 46, rx=6, sw=2)
        else:
            body += _t(xs[i], top + 32, f, fs)
    return W(svg._svg(n * cell + 16, top + 56, body), bool(blanks))


# ---------------------------------------------------------------- Venn diagram
def venn(lt, rt, left=(), both=(), right=(), outside=(), w=520, h=230, fs=28, write=False, gap=0.14):
    """two overlapping circles; numbers placed in left only, both, right only. outside = list shown above.
    gap (picture fixes G4): each center's distance from the middle, as a part of w (smaller = a wider overlap)."""
    top = 36 + (44 if outside else 0)
    r = h / 2 - 10
    c1, c2 = w * (0.5 - gap), w * (0.5 + gap)
    cy = top + h / 2
    body = ""
    if outside:
        body += _t(w / 2, 30, "   ".join(map(str, outside)), fs, w="700")
    body += f'<circle cx="{c1}" cy="{cy}" r="{r}" fill="#dbeaf7" fill-opacity="0.75" stroke="#1f6fb2" stroke-width="3"/>'
    body += f'<circle cx="{c2}" cy="{cy}" r="{r}" fill="#fde3c0" fill-opacity="0.6" stroke="{ORANGE}" stroke-width="3"/>'
    if gap >= 0.14:
        body += _t(c1 - r * 0.35, top - 8, lt, fs - 2, fill="#1f6fb2")
        body += _t(c2 + r * 0.35, top - 8, rt, fs - 2, fill="#b35f00")
    else:    # closer circles: the 2 titles end and start a little apart from the middle, so they never touch
        body += _t(w / 2 - fs * 0.6, top - 8, lt, fs - 2, fill="#1f6fb2", anchor="end")
        body += _t(w / 2 + fs * 0.6, top - 8, rt, fs - 2, fill="#b35f00", anchor="start")

    def place(vals, x, colw):
        per = 4
        ncol = (len(vals) + per - 1) // per or 1
        for i, v in enumerate(vals):
            c, rr = divmod(i, per)
            m = min(per, len(vals) - c * per)
            xx = x + (c - (ncol - 1) / 2) * colw
            yy = cy + (rr - (m - 1) / 2) * (fs * 1.6)
            body_list.append(_t(xx, yy + fs * 0.36, v, fs))
    body_list = []
    place(list(left), c1 - r * 0.5, 48)
    place(list(both), w / 2, 44)
    place(list(right), c2 + r * 0.5, 48)
    return W(svg._svg(w, top + h + 6, body + "".join(body_list)), write)


# ---------------------------------------------------------------- rows of multiples
def mult_rows(nums, count=10, ring=(), blank_from=None, cell=52, fs=22, lw=70):
    """one row of the first `count` multiples per number; ring = values to ring green (common multiples).
    blank_from = index from which boxes are left empty to write in."""
    body = ""
    rh = cell + 14
    for r, n in enumerate(nums):
        y = 6 + r * rh
        body += _t(lw - 10, y + cell / 2 + fs * 0.36, f"{n}s", fs + 2, anchor="end", fill="#1f6fb2")
        for i in range(count):
            v = n * (i + 1)
            x = lw + i * cell
            on = v in ring
            body += f'<rect x="{x}" y="{y}" width="{cell - 4}" height="{cell}" rx="6" fill="{LGREEN if on else "white"}" stroke="#555" stroke-width="1.5"/>'
            if blank_from is None or i < blank_from:
                body += _t(x + (cell - 4) / 2, y + cell / 2 + fs * 0.36, v, fs)
            if on:
                body += f'<circle cx="{x + (cell - 4) / 2}" cy="{y + cell / 2}" r="{cell / 2 - 3}" fill="none" stroke="{GREEN}" stroke-width="3.5"/>'
    return W(svg._svg(lw + count * cell + 4, len(nums) * rh + 4, body), blank_from is not None)


# ---------------------------------------------------------------- decimal place value chart with counters
def _counter(cx, cy, r, v):
    bg, fg = CNT[v]
    fs = r * (1.0 if len(v) <= 2 else 0.78 if len(v) == 3 else 0.62)
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{bg}" stroke="#222" stroke-width="1.5"/>'
            + _t(cx, cy + fs * 0.36, v, fs, fill=fg))


def dpv(counts, cols=("Ones", "Tenths", "Hundredths"), groups=1, cw=150, r=17, per_row=3, gap=38,
        min_rows=1, write=False, labels=None):
    """decimal place value chart. counts = counters per column (per group when groups > 1).
    groups > 1 draws that many dashed rows (equal groups for sharing). labels = text under the chart."""
    head = 40
    rows_needed = max(1, max((c + per_row - 1) // per_row for c in counts))
    rows_needed = max(rows_needed, min_rows)
    gh = rows_needed * gap + 14
    H = head + groups * gh + (6 * (groups - 1)) + 10
    Wd = cw * len(cols) + 8
    body = ""
    for j, c in enumerate(cols):
        x = 4 + j * cw
        body += f'<rect x="{x}" y="4" width="{cw}" height="{head}" fill="{PVH[c]}" stroke="#222" stroke-width="2"/>'
        body += _t(x + cw / 2, 4 + head / 2 + 7, c, 20 if len(c) < 9 else 18)
        body += f'<rect x="{x}" y="{4 + head}" width="{cw}" height="{H - head - 4}" fill="white" stroke="#222" stroke-width="2"/>'
    # decimal point on the line after Ones
    if "Ones" in cols:
        k = cols.index("Ones") + 1
        if k < len(cols):
            body += f'<circle cx="{4 + k * cw}" cy="{4 + head + (H - head) / 2}" r="6" fill="#222"/>'
    for g in range(groups):
        y0 = 4 + head + 6 + g * (gh + 6)
        if groups > 1:
            body += _box(10, y0, Wd - 20, gh - 4, fill="none", stroke="#7a8794", sw=2, rx=10, dash=True)
        for j, c in enumerate(cols):
            x0 = 4 + j * cw
            n = counts[j]
            for i in range(n):
                rr, cc = divmod(i, per_row)
                m = min(per_row, n - rr * per_row)
                cx = x0 + cw / 2 + (cc - (m - 1) / 2) * gap
                body += _counter(cx, y0 + gap / 2 + 4 + rr * gap, r, VAL[c])
    if labels:
        body += _t(Wd / 2, H + 26, labels, 22)
        H += 36
    return W(svg._svg(Wd, H, body), write)


# ---------------------------------------------------------------- hundredths grid
def hgrid(cols=0, rows=0, n=None, cell=24, top_lab=None, side_lab=None, fill_c="#9ecbe8", fill_r="#fff1a8",
          over="#2E7D32", shade=None, write=False):
    """a 10 × 10 grid = 1 whole. cols = columns shaded blue (tenths), rows = rows shaded yellow,
    overlap drawn dark green with white dots. n = shade the first n squares (counted down columns).
    shade = list of (count, color) runs for n-style shading in groups."""
    ox, oy = 8 + (60 if side_lab else 0), 8 + (34 if top_lab else 0)
    body = ""
    runs = shade or ([(n, fill_c)] if n else [])
    k = 0
    colour = {}
    for cnt, colr in runs:
        for _ in range(cnt):
            colour[k] = colr
            k += 1
    for i in range(10):
        for j in range(10):
            x, y = ox + i * cell, oy + j * cell
            f = "white"
            if (i * 10 + j) in colour:
                f = colour[i * 10 + j]
            if i < cols and j < rows:
                f = over
            elif i < cols:
                f = fill_c
            elif j < rows:
                f = fill_r
            body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{f}" stroke="#7a8794" stroke-width="1"/>'
    body += f'<rect x="{ox}" y="{oy}" width="{10 * cell}" height="{10 * cell}" fill="none" stroke="#222" stroke-width="3"/>'
    if top_lab:
        body += _brace_top(ox, ox + cols * cell, oy - 6) + _t(ox + cols * cell / 2, oy - 14, top_lab, 22, fill="#1f6fb2")
    if side_lab:
        body += (f'<path d="M {ox - 6} {oy} L {ox - 14} {oy} L {ox - 14} {oy + rows * cell} L {ox - 6} {oy + rows * cell}" fill="none" stroke="#222" stroke-width="2.5"/>'
                 + f'<text x="{ox - 20}" y="{oy + rows * cell / 2 + 8}" font-family="{F}" font-size="22" font-weight="700" fill="#9a7b00" text-anchor="end">{side_lab}</text>')
    return W(svg._svg(ox + 10 * cell + 8, oy + 10 * cell + 8, body), write)


def _brace_top(x1, x2, y):
    return f'<path d="M {x1} {y} L {x1} {y - 8} L {x2} {y - 8} L {x2} {y}" fill="none" stroke="#222" stroke-width="2.5"/>'


# ---------------------------------------------------------------- tenths strip grouped
def strip(total, group, unit_lab="0.1", cell=40, h=50, fs=18, cols=("#9ecbe8", "#fde3c0"), show_groups=True,
          whole_every=10):
    """a strip of `total` small parts (tenths or hundredths), colored in alternating groups of `group`;
    a thick line after every whole (whole_every parts)."""
    body = ""
    ng = total // group
    for i in range(total):
        x = 8 + i * cell
        g = i // group
        f = cols[g % 2] if show_groups and g < ng else "white"
        body += f'<rect x="{x}" y="10" width="{cell}" height="{h}" fill="{f}" stroke="#555" stroke-width="1.5"/>'
        body += _t(x + cell / 2, 10 + h / 2 + fs * 0.36, unit_lab, fs, w="400")
        if (i + 1) % whole_every == 0 and i + 1 < total:
            body += f'<line x1="{x + cell}" y1="2" x2="{x + cell}" y2="{h + 18}" stroke="#222" stroke-width="4"/>'
    body += f'<rect x="8" y="10" width="{total * cell}" height="{h}" fill="none" stroke="#222" stroke-width="3"/>'
    if show_groups:
        for g in range(ng):
            x1, x2 = 8 + g * group * cell, 8 + (g + 1) * group * cell
            body += (f'<path d="M {x1 + 3} {h + 16} L {x1 + 3} {h + 24} L {x2 - 3} {h + 24} L {x2 - 3} {h + 16}" fill="none" stroke="#222" stroke-width="2"/>'
                     + _t((x1 + x2) / 2, h + 50, g + 1, 22, fill=ORANGE))
    return svg._svg(total * cell + 16, h + 60, body)


# ---------------------------------------------------------------- short division on squared paper
def bus(dividend, divisor, answer=None, carries=None, cell=46, fs=30, blank=True):
    """short division ('bus stop') on a grid. dividend is a string such as '7.32'; answer a string
    aligned with it (None = empty boxes to write in). carries = {index: digit} small exchange digits."""
    d = list(dividend)
    n = len(d)
    ox, oy = 8 + cell, 8
    body = ""
    for i in range(n + 1):
        for j in range(2):
            body += f'<rect x="{ox - cell + i * cell}" y="{oy + j * cell}" width="{cell}" height="{cell}" fill="white" stroke="#cfe0ef" stroke-width="1.5"/>'
    body += f'<path d="M {ox} {oy + 2 * cell - 4} L {ox} {oy + cell} L {ox + n * cell} {oy + cell}" fill="none" stroke="#222" stroke-width="3"/>'
    body += _t(ox - cell / 2, oy + cell * 1.5 + fs * 0.36, divisor, fs)
    for i, ch in enumerate(d):
        x = ox + i * cell + cell / 2
        if ch == ".":
            body += f'<circle cx="{ox + i * cell + cell / 2}" cy="{oy + cell * 1.5 + fs * 0.3}" r="4.5" fill="#222"/>'
            body += f'<circle cx="{ox + i * cell + cell / 2}" cy="{oy + cell / 2 + fs * 0.3}" r="4.5" fill="#222"/>'
            continue
        body += _t(x, oy + cell * 1.5 + fs * 0.36, ch, fs)
        if carries and i in carries:
            body += _t(ox + i * cell + 9, oy + cell * 1.5 - 4, carries[i], 17, fill=RED)
        if answer is not None and i < len(answer) and answer[i] not in " .":
            body += _t(x, oy + cell / 2 + fs * 0.36, answer[i], fs, fill="#1f6fb2")
    return W(svg._svg(ox + n * cell + 8, oy + 2 * cell + 8, body), answer is None and blank)


def colmul(top, bottom, answer=None, carry=None, cell=46, fs=30):
    """column multiplication of a decimal by a one-digit number on a grid, points lined up.
    top '0.18', bottom '7'; answer '1.26' (None = blank)."""
    n = max(len(top), len(answer or top) + 1)
    ox, oy = 8, 8
    body = ""
    for i in range(n + 1):
        for j in range(3):
            body += f'<rect x="{ox + i * cell}" y="{oy + j * cell}" width="{cell}" height="{cell}" fill="white" stroke="#cfe0ef" stroke-width="1.5"/>'

    def put(s, row, col="#222"):
        for i, ch in enumerate(reversed(s)):
            x = ox + (n - i) * cell + cell / 2
            if ch == ".":
                body_l.append(f'<circle cx="{ox + (n - i) * cell + cell / 2}" cy="{oy + row * cell + cell / 2 + fs * 0.3}" r="4.5" fill="#222"/>')
            else:
                body_l.append(_t(x, oy + row * cell + cell / 2 + fs * 0.36, ch, fs, fill=col))
    body_l = []
    put(top, 0)
    put(bottom, 1)
    body_l.append(_t(ox + cell / 2, oy + cell * 1.5 + fs * 0.36, "×", fs))
    body_l.append(f'<line x1="{ox}" y1="{oy + 2 * cell}" x2="{ox + (n + 1) * cell}" y2="{oy + 2 * cell}" stroke="#222" stroke-width="3"/>')
    if answer:
        put(answer, 2, "#1f6fb2")
    return W(svg._svg(ox + (n + 1) * cell + 8, oy + 3 * cell + 8, "".join([body]) + "".join(body_l)), answer is None)


# ---------------------------------------------------------------- scaling arrows
def scale(left, right, op_l, op_r, fs=30, w=150, blank_right=False):
    """two stacked calculations joined by arrows: top 'left' → bottom 'right', with op labels each side."""
    H = 170
    Wd = max(len(left), len(right)) * fs * 0.6 + 2 * w
    cx = Wd / 2
    body = _t(cx, 44, left, fs)
    if blank_right:
        body += _box(cx - 90, 118, 180, 46, rx=6, sw=2)
    else:
        body += _t(cx, 152, right, fs, fill="#1f6fb2")
    for side, lab in ((-1, op_l), (1, op_r)):
        x = cx + side * (Wd / 2 - w / 2 + 10)
        body += (f'<path d="M {cx + side * 40} 56 Q {x} 98 {cx + side * 40} 122" fill="none" stroke="{ORANGE}" stroke-width="3"/>'
                 + _t(x + side * 8, 104, lab, fs - 6, fill=ORANGE))
    return svg._svg(Wd, H, body)


# ---------------------------------------------------------------- rounding number line
def round_line(a, b, step, mark, near=None, w=460, fs=26, blank=False):
    """a number line from a to b with tick marks every step; an arrow at mark; ring the nearest check (near)."""
    body = ""
    x0, x1, y = 50, w - 50, 64
    sc = lambda v: x0 + (v - a) / (b - a) * (x1 - x0)
    body += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#222" stroke-width="3"/>'
    v = a
    while v <= b + 1e-9:
        x = sc(v)
        big = v in (a, b) or (near is not None and v == near)
        body += f'<line x1="{x:.1f}" y1="{y - (14 if big else 9)}" x2="{x:.1f}" y2="{y + (14 if big else 9)}" stroke="#222" stroke-width="{3 if big else 2}"/>'
        if v in (a, b):
            body += _t(x, y + 40, f"{v:,}", fs)
        v += step
    mx = sc(mark)
    body += _arrow(mx, 12, mx, y - 6, ORANGE, 3) + _t(mx, 12 + 0, "", 1)
    body += _t(mx + 8, 22, f"{mark:,}", fs, fill=ORANGE, anchor="start")
    if near is not None:
        nx = sc(near)
        if blank:
            pass
        else:
            body += f'<circle cx="{nx:.1f}" cy="{y}" r="15" fill="none" stroke="{GREEN}" stroke-width="3.5"/>' + _t(nx, y + 40, f"{near:,}", fs, fill=GREEN)
    return W(svg._svg(w, y + 66, body), blank)


# ---------------------------------------------------------------- strategy card
def card(rows, w=380, rh=78, fs=24, hi=None):
    """a reference card: rows of (name, example) as two-line tiles. hi = name to highlight."""
    body = ""
    for i, (a, b) in enumerate(rows):
        y = 4 + i * (rh + 6)
        on = a == hi
        body += f'<rect x="4" y="{y}" width="{w}" height="{rh}" rx="10" fill="{"#fff3b0" if on else "#eef5fb"}" stroke="{GREEN if on else "#7a8794"}" stroke-width="{4 if on else 1.5}"/>'
        body += _t(18, y + 30, a, fs - 2, anchor="start")
        body += _t(18, y + 64, b, fs, w="700", anchor="start", fill="#1f4f8a")
    return svg._svg(w + 8, len(rows) * (rh + 6) + 4, body)


def price_tag(lines_, w=300, fs=24, title=None):
    """a simple price list / label box."""
    top = 46 if title else 8
    h = top + len(lines_) * (fs + 16) + 8
    body = _box(4, 4, w, h, fill="#fffbe8", stroke="#9a7b00", sw=3, rx=12)
    if title:
        body += f'<rect x="4" y="4" width="{w}" height="40" rx="12" fill="#9a7b00"/>' + _t(4 + w / 2, 32, title, fs - 2, fill="white")
    for i, (a, b) in enumerate(lines_):
        y = top + 8 + i * (fs + 16) + fs
        body += _t(20, y, a, fs, w="400", anchor="start") + _t(w - 12, y, b, fs, anchor="end")
    return svg._svg(w + 8, h + 8, body)


def num_rows(rows, ring=(), cell=56, fs=26, lw=64, gapx=6):
    """labeled rows of numbers in boxes: rows = [(label, [values; None = blank])]. ring = values ringed green."""
    body = ""
    rh = cell + 14
    n = max(len(v) for _, v in rows)
    blank = False
    for r, (lab, vals) in enumerate(rows):
        y = 6 + r * rh
        body += _t(lw - 10, y + cell / 2 + fs * 0.36, lab, fs, anchor="end", fill="#1f6fb2")
        for i, v in enumerate(vals):
            x = lw + i * (cell + gapx)
            on = v in ring
            body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="8" fill="{LGREEN if on else "white"}" stroke="#555" stroke-width="1.8"/>'
            if v is None:
                blank = True
            else:
                body += _t(x + cell / 2, y + cell / 2 + fs * 0.36, v, fs)
            if on:
                body += f'<circle cx="{x + cell / 2}" cy="{y + cell / 2}" r="{cell / 2 - 3}" fill="none" stroke="{GREEN}" stroke-width="3.5"/>'
    return W(svg._svg(lw + n * (cell + gapx) + 4, len(rows) * rh + 4, body), blank)


def LIST(label="", n=20):
    """a labeled write-on line for a list of numbers. S15: a drawn line, not n underscores (one long word that ran past
    its card on g4-common-multiples): as long as the underscores were, but never wider than its card."""
    return (f'<p class="frame" style="line-height:11mm">{label} <span class="wl" style="display:inline-block;width:{n * .5:g}em;'
            f'max-width:75%;height:1em;border-bottom:1.5px solid currentColor"></span></p>')
