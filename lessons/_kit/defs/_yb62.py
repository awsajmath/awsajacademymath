"""Shared helpers for year batch yb62 (G5 W30: negative numbers, reflections; K W31: find and make number bonds to 20,
subtract ones using number bonds; G1 W31: make equal groups – grouping; G2 W31: related calculations, divide by 4,
divide by 8, multiply by 8, the 8 times-table). Not a lesson (the leading underscore keeps it from auto-loading).
Big, plain pictures for SPED / ELL students: a whole-on-top bar model (20 = part + part), a horizontal number line
through zero and a vertical thermometer, a 4-quadrant coordinate grid with a mirror line and shapes, groups of 8 and
of 4 in rings, arrays and a 4s / 8s double track. Every picture uses svg._svg (width, height, viewBox)."""
import svg
import lessons  # noqa: F401
from lessons import BOX, SBOX  # noqa: F401

F = 'font-family="Andika, sans-serif"'
INK = "#222"
RED, YEL, GRN, BLU = "#d62828", "#f2c300", "#3f9b3a", "#2f6fd1"
SHADE = "#9ecbe8"
FILL = "#fdf0c8"
GRIDC = "#b9c6d3"
MINUS = "−"


def T(x, y, t, fs=26, w="700", fill=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


def W(s):
    return s if 'data-write' in s[:160] else s.replace('<svg ', '<svg data-write="1" ', 1)


def gurl(grade, block, step):
    """the Guide D link for a WRM step (from the site's resource list)."""
    try:
        import fetch_step
        for e in fetch_step.step_files(grade, block, step)[1]:
            if e.get("k") == "guide":
                fid = e.get("id") or ""
                return f"https://drive.google.com/file/d/{fid}/view" if fid else ""
    except Exception:
        pass
    return ""


# ---------------------------------------------------------------- bar model: whole on top, 2 parts below
def bar2(whole, a, b, w=420, h=70, fs=34, unit=None, cols=("#fdeebd", SHADE, "#f9c6d3")):
    """the whole on top, 2 parts below (WRM bar model). A value of None is an empty box to write in.
    unit: px per 1 (parts drawn to size) or None (parts sized from the numbers, or equal when unknown)."""
    tot = whole if isinstance(whole, int) else ((a or 0) + (b or 0)) or 20
    if isinstance(a, int) and isinstance(b, int): fa = a / (a + b)
    elif isinstance(a, int): fa = a / tot
    elif isinstance(b, int): fa = 1 - b / tot
    else: fa = 0.5
    fa = min(max(fa, 0.28), 0.72)
    x0, y0 = 4, 4
    wa = w * fa
    body = ""
    def cell(x, y, ww, v, col):
        s = f'<rect x="{x:.1f}" y="{y:.1f}" width="{ww:.1f}" height="{h}" fill="{col if v is not None else "white"}" stroke="{INK}" stroke-width="3"{"" if v is None else " data-cell=\"0\""}/>'
        if v is not None:
            s += T(x + ww / 2, y + h / 2 + fs * 0.36, v, fs)
        return s
    body += cell(x0, y0, w, whole, cols[0])
    body += cell(x0, y0 + h, wa, a, cols[1])
    body += cell(x0 + wa, y0 + h, w - wa, b, cols[2])
    out = svg._svg(w + 8, 2 * h + 8, body)
    return W(out) if None in (whole, a, b) else out


# ---------------------------------------------------------------- number lines through zero
def nl0(lo, hi, step=1, unit=None, W_=560, fs=24, marks=(), arrows=(), blanks=(), jumps=(), label_every=1, write=False):
    """a horizontal number line lo..hi (through zero). marks = values with a dot; arrows = (value, label) red arrows
    above; blanks = values with an empty box instead of a label; jumps = [(a, b, text)] arcs above."""
    n = (hi - lo) // step
    unit = unit or W_ / n
    x0, y0 = 30, 96
    X = lambda v: x0 + (v - lo) / step * unit
    b = f'<line x1="{x0 - 22}" y1="{y0}" x2="{X(hi) + 22}" y2="{y0}" stroke="{INK}" stroke-width="3"/>'
    b += f'<path d="M{x0 - 26},{y0} l12,-8 l0,16 Z M{X(hi) + 26},{y0} l-12,-8 l0,16 Z" fill="{INK}"/>'
    bw = max(34, fs * 1.6)
    for i in range(n + 1):
        v = lo + i * step
        x = X(v)
        big = v == 0
        b += f'<line x1="{x:.1f}" y1="{y0 - (14 if big else 10)}" x2="{x:.1f}" y2="{y0 + (14 if big else 10)}" stroke="{INK}" stroke-width="{3 if big else 2.2}"/>'
        if v in blanks:
            b += f'<rect x="{x - bw / 2:.1f}" y="{y0 + 18}" width="{bw:.1f}" height="{fs * 1.5:.1f}" fill="white" stroke="{INK}" stroke-width="2.2"/>'
        elif i % label_every == 0:
            lab = (MINUS + str(-v)) if v < 0 else str(v)
            b += T(x, y0 + 22 + fs, lab, fs, "700" if big else "400", BLU if v < 0 else INK)
    for v in marks:
        b += f'<circle cx="{X(v):.1f}" cy="{y0}" r="8" fill="{RED}" stroke="{INK}" stroke-width="1.5"/>'
    for v, lab in arrows:
        x = X(v)
        b += f'<line x1="{x:.1f}" y1="{y0 - 54}" x2="{x:.1f}" y2="{y0 - 18}" stroke="{RED}" stroke-width="3.5"/>'
        b += f'<path d="M{x - 8:.1f},{y0 - 24} l8,10 l8,-10 Z" fill="{RED}"/>'
        if lab:
            b += T(x, y0 - 60, lab, fs, "700", RED)
    for a_, c_, t in jumps:
        xa, xc = X(a_), X(c_)
        mx, hgt = (xa + xc) / 2, min(48, abs(xc - xa) * 0.5 + 14)
        b += f'<path d="M{xa:.1f},{y0 - 6} Q{mx:.1f},{y0 - 6 - hgt * 2} {xc:.1f},{y0 - 6}" fill="none" stroke="{RED}" stroke-width="3"/>'
        d = 1 if xc > xa else -1
        b += f'<path d="M{xc:.1f},{y0 - 6} l{-d * 12},-6 l{d * 2},12 Z" fill="{RED}"/>'
        if t:
            b += T(mx, y0 - 14 - hgt, t, fs - 2, "700", RED)
    out = svg._svg(X(hi) + 34, y0 + 30 + fs * 1.6, b)
    return W(out) if (write or blanks) else out


def thermo(lo, hi, step=1, at=None, label_every=1, H=None, fs=22, blanks=(), arrows=(), unit=None, w=150):
    """a vertical thermometer scale lo..hi °C (0 marked bold). at = the red liquid level. arrows = [(v, text)] on the
    right side. blanks = values with an empty box."""
    n = (hi - lo) // step
    unit = unit or (H or 380) / n
    x, top = 56, 24
    Y = lambda v: top + (hi - v) / step * unit
    b = ""
    b += f'<rect x="{x - 13}" y="{top - 16}" width="26" height="{Y(lo) - top + 30:.1f}" rx="13" fill="white" stroke="{INK}" stroke-width="2.6"/>'
    b += f'<circle cx="{x}" cy="{Y(lo) + 30:.1f}" r="22" fill="{RED}" stroke="{INK}" stroke-width="2.6"/>'
    if at is not None:
        b += f'<rect x="{x - 7}" y="{Y(at):.1f}" width="14" height="{Y(lo) - Y(at) + 26:.1f}" fill="{RED}"/>'
    for i in range(n + 1):
        v = lo + i * step
        y = Y(v)
        L = 20 if v == 0 else 12
        b += f'<line x1="{x + 13}" y1="{y:.1f}" x2="{x + 13 + L}" y2="{y:.1f}" stroke="{INK}" stroke-width="{3 if v == 0 else 2}"/>'
        if v in blanks:
            b += f'<rect x="{x + 40}" y="{y - fs * 0.75:.1f}" width="{fs * 2.6:.1f}" height="{fs * 1.5:.1f}" fill="white" stroke="{INK}" stroke-width="2.2"/>'
        elif i % label_every == 0:
            lab = (MINUS + str(-v)) if v < 0 else str(v)
            b += T(x + 40, y + fs * 0.36, lab, fs, "700" if v == 0 else "400", BLU if v < 0 else INK, "start")
    for v, t in arrows:
        y = Y(v)
        b += f'<path d="M{x - 18},{y:.1f} l-14,-9 l0,18 Z" fill="{RED}"/>' + T(x - 36, y + fs * 0.36, t, fs, "700", RED, "end")
    left = 4 + (max([len(t) for _, t in arrows] or [0]) * fs * 0.6 if arrows else 0)
    out = svg._svg(w + left, Y(lo) + 58, f'<g transform="translate({left},0)">{b}</g>')
    return W(out) if blanks else out


def table(head, rows, cw=None, rh=48, fs=24, hfill="#fdeebd", lfill="#e6f0fa"):
    """a plain table: head = column titles, rows = lists of cells (None = an empty cell to write in)."""
    nc = len(head)
    cw = cw or [150] + [110] * (nc - 1)
    if isinstance(cw, int): cw = [cw] * nc
    b = ""
    y = 4
    for r, row in enumerate([head] + rows):
        x = 4
        for c, v in enumerate(row):
            fill = hfill if r == 0 else (lfill if c == 0 else "white")
            b += f'<rect x="{x}" y="{y}" width="{cw[c]}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="2"{"" if v is None else " data-cell=\"0\""}/>'
            if v is not None:
                b += T(x + cw[c] / 2, y + rh / 2 + fs * 0.36, v, fs, "700" if r == 0 else "400")
            x += cw[c]
        y += rh
    write = any(v is None for row in rows for v in row)
    out = svg._svg(sum(cw) + 8, y + 4, b)
    return W(out) if write else out


# ---------------------------------------------------------------- 4-quadrant coordinate grid with a mirror line
def _grey(c):
    """a red or blue (or light blue / pink) shape colour -> grey; any other colour stays (Tim, 5 Dec evening)."""
    import re
    m = re.fullmatch(r"#([0-9a-fA-F]{2})([0-9a-fA-F]{2})([0-9a-fA-F]{2})", c or "")
    if not m:
        return "#b0b0b0" if c in ("red", "blue") else c
    r, g, b_ = (int(x, 16) for x in m.groups())
    bluish = b_ > max(r, g) + 25
    reddish = r > max(g, b_) + 60 and g < 160
    return "#b0b0b0" if bluish or reddish else c


def qgrid(n=6, cell=34, shapes=(), mirror=None, pts=(), fs=18, ghost=(), labels_every=1, xn=None, yn=None):
    """a coordinate grid from -n to n on both axes (or -xn..xn, -yn..yn). shapes = [(pts, color)] polygons
    (pts in grid units). mirror = "x" (the x-axis), "y" (the y-axis) or None: drawn green dashed.
    pts = [(x, y, "A")] labeled points. ghost = [(pts)] dashed outlines (to draw over).
    Tim, 5 Dec evening: the slides draw the axes blue (x) and red (y), so the marks are neutral: points and letters
    dark, a red or blue shape colour drawn grey, mirror lines green dashed."""
    xn = xn or n
    yn = yn or n
    pad = 30
    X = lambda v: pad + (v + xn) * cell
    Y = lambda v: pad + (yn - v) * cell
    b = ""
    for i in range(-xn, xn + 1):
        b += f'<line x1="{X(i)}" y1="{Y(yn)}" x2="{X(i)}" y2="{Y(-yn)}" stroke="{GRIDC}" stroke-width="1.4"/>'
    for j in range(-yn, yn + 1):
        b += f'<line x1="{X(-xn)}" y1="{Y(j)}" x2="{X(xn)}" y2="{Y(j)}" stroke="{GRIDC}" stroke-width="1.4"/>'
    b += f'<line x1="{X(-xn) - 8}" y1="{Y(0)}" x2="{X(xn) + 8}" y2="{Y(0)}" stroke="{INK}" stroke-width="2.6"/>'
    b += f'<line x1="{X(0)}" y1="{Y(yn) - 8}" x2="{X(0)}" y2="{Y(-yn) + 8}" stroke="{INK}" stroke-width="2.6"/>'
    for i in range(-xn, xn + 1):
        if i and i % labels_every == 0:
            b += T(X(i), Y(0) + fs + 2, (MINUS + str(-i)) if i < 0 else str(i), fs, "400")
    for j in range(-yn, yn + 1):
        if j and j % labels_every == 0:
            b += T(X(0) - 6, Y(j) + fs * 0.36, (MINUS + str(-j)) if j < 0 else str(j), fs, "400", INK, "end")
    b += T(X(0) - 6, Y(0) + fs + 2, "0", fs, "400", INK, "end")
    b += T(X(xn) + 18, Y(0) + 6, "x", fs + 2, "700") + T(X(0), Y(yn) - 12, "y", fs + 2, "700")
    if mirror == "x":
        b += f'<line x1="{X(-xn) - 8}" y1="{Y(0)}" x2="{X(xn) + 8}" y2="{Y(0)}" stroke="{GRN}" stroke-width="5" stroke-dasharray="14 9"/>'
    elif mirror == "y":
        b += f'<line x1="{X(0)}" y1="{Y(yn) - 8}" x2="{X(0)}" y2="{Y(-yn) + 8}" stroke="{GRN}" stroke-width="5" stroke-dasharray="14 9"/>'
    for g in ghost:
        pp = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in g)
        b += f'<polygon points="{pp}" fill="none" stroke="{GRN}" stroke-width="3" stroke-dasharray="8 6"/>'
    for P, col in shapes:
        col = _grey(col)
        pp = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in P)
        b += f'<polygon points="{pp}" fill="{col}" fill-opacity="0.75" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    for x, y, t in pts:
        b += f'<circle cx="{X(x)}" cy="{Y(y)}" r="6" fill="{INK}"/>'
        b += T(X(x) + 9, Y(y) - 8, t, fs + 4, "700", INK, "start")
    out = svg._svg(X(xn) + pad, Y(-yn) + pad, b)
    return W(out)


# ---------------------------------------------------------------- equal groups (rings of counters)
def ring_groups(groups, per, r=12, cols=None, ringed=True, gap=16, per_row=None, col=RED):
    """`groups` rings, each with `per` counters in a compact block (2 rows). ringed=False leaves them loose in a row."""
    cpr = (per + 1) // 2 if per > 3 else per
    rows = (per + cpr - 1) // cpr
    d = 2 * r + 6
    gw, gh = cpr * d + 16, rows * d + 16
    per_row = per_row or (groups if groups <= 3 else (groups + 1) // 2)
    b = ""
    for g in range(groups):
        gx, gy = 4 + (g % per_row) * (gw + gap), 4 + (g // per_row) * (gh + gap)
        if ringed:
            b += f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="{gh / 2.4:.1f}" fill="none" stroke="{BLU}" stroke-width="3"/>'
        for i in range(per):
            cx = gx + 8 + d / 2 + (i % cpr) * d
            cy = gy + 8 + d / 2 + (i // cpr) * d
            b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{(cols[g] if cols else col)}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    nr = (groups + per_row - 1) // per_row
    return svg._svg(8 + min(groups, per_row) * (gw + gap) - gap, 8 + nr * (gh + gap) - gap, b)


def dots_row(n, per=10, r=14, gap=8, col=RED, row_gap=12, block=None):
    """n counters in rows of `per` (block = an extra gap after every `block` counters in a row)."""
    d = 2 * r + gap
    b = ""
    for i in range(n):
        c, rr = i % per, i // per
        extra = (c // block) * 12 if block else 0
        b += f'<circle cx="{4 + r + c * d + extra:.1f}" cy="{4 + r + rr * (2 * r + row_gap):.1f}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    rows = (n + per - 1) // per
    cols = min(n, per)
    extra = ((cols - 1) // block) * 12 if block else 0
    return svg._svg(8 + cols * d - gap + extra, 8 + rows * (2 * r + row_gap) - row_gap, b)


def array(rows, cols, r=13, gap=10, col=RED):
    d = 2 * r + gap
    b = "".join(f'<circle cx="{4 + r + j * d}" cy="{4 + r + i * d}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
                for i in range(rows) for j in range(cols))
    return svg._svg(8 + cols * d - gap, 8 + rows * d - gap, b)


def track2(top_step, bot_step, n, cell=54, h=46, fs=22, blanks_top=(), blanks_bot=(), labels=None):
    """two counting tracks lined up: count in top_step (top) and bot_step (bottom), n cells each. blanks = positions
    (1-based) left empty to write in. labels = (top, bottom) words on the left."""
    labels = labels or (f"{top_step}s", f"{bot_step}s")
    lab = 56
    b = ""
    for row, (st, bl, fill) in enumerate(((top_step, blanks_top, "#fdeebd"), (bot_step, blanks_bot, "#d6ecd0"))):
        y = 4 + row * (h + 14)
        b += T(lab / 2, y + h / 2 + fs * 0.36, labels[row], fs)
        for i in range(n):
            x = lab + i * cell
            v = st * (i + 1)
            b += f'<rect x="{x}" y="{y}" width="{cell}" height="{h}" fill="{"white" if (i + 1) in bl else fill}" stroke="{INK}" stroke-width="2"/>'
            if (i + 1) not in bl:
                b += T(x + cell / 2, y + h / 2 + fs * 0.36, v, fs, "400")
    out = svg._svg(lab + n * cell + 4, 8 + 2 * h + 14, b)
    return W(out) if (blanks_top or blanks_bot) else out


def ctrack(vals, cell=60, h=54, fs=26):
    """a counting track: numbers, None = empty box to write in."""
    b = ""
    for i, v in enumerate(vals):
        x = 4 + i * cell
        b += f'<rect x="{x}" y="4" width="{cell}" height="{h}" fill="{"white" if v is None else "#fdeebd"}" stroke="{INK}" stroke-width="2.2"/>'
        if v is not None:
            b += T(x + cell / 2, 4 + h / 2 + fs * 0.36, v, fs, "400")
    out = svg._svg(8 + len(vals) * cell, h + 8, b)
    return W(out) if None in vals else out


# ---------------------------------------------------------------- base 10 in equal groups (related calculations)
def b10_groups(groups, each, tens=False, s=20, gap=18, per_row=None, col="#f2c300"):
    """`groups` circles, each holding `each` ones cubes (tens=False) or `each` ten rods (tens=True)."""
    per_row = per_row or (groups if groups <= 4 else (groups + 1) // 2)
    if tens:
        iw, ih = each * (s * 0.9 + 6), 10 * s * 0.9
    else:
        iw, ih = each * (s + 6), s
    R = max(iw, ih) / 2 + 16
    b = ""
    for g in range(groups):
        cx = 4 + R + (g % per_row) * (2 * R + gap)
        cy = 4 + R + (g // per_row) * (2 * R + gap)
        b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R:.1f}" fill="#fff8e1" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
        x0, y0 = cx - iw / 2, cy - ih / 2
        for i in range(each):
            if tens:
                w = s * 0.9
                x = x0 + i * (w + 6) + 3
                for k in range(10):
                    b += f'<rect x="{x:.1f}" y="{y0 + k * w:.1f}" width="{w:.1f}" height="{w:.1f}" fill="{col}" stroke="{INK}" stroke-width="1.2" data-cell="0"/>'
            else:
                x = x0 + i * (s + 6) + 3
                b += f'<rect x="{x:.1f}" y="{y0:.1f}" width="{s}" height="{s}" fill="{RED}" stroke="{INK}" stroke-width="1.4" data-cell="0"/>'
    nr = (groups + per_row - 1) // per_row
    return svg._svg(8 + min(groups, per_row) * (2 * R + gap) - gap, 8 + nr * (2 * R + gap) - gap, b)
