"""Pictures for yb61 builder A (G5 Translations; G4 Draw line graphs; G4 Read and interpret line graphs).
Not a lesson (the leading underscore keeps it from auto-loading).
qgrid: a four-quadrant (or first-quadrant) coordinate grid with shapes, points and translation arrows.
bare_axes: a grid with plain axis lines and no labels or numbers (students label x, y, the origin and number it).
lgraph: a line graph (title-free) with axis titles, a scale, plotted points joined by a line; blank for drawing.
htable: a two-row data table (labels on the left). Every picture uses svg._svg; grids are lines (never rects),
so the sheet does not count grid squares as write-in cells."""
import svg

F = 'font-family="Andika, sans-serif"'
INK, GRIDC, AX = "#222", "#b9c4d0", "#222"
XC, YC = "#2f6fd0", "#d62828"
SH_A, SH_B = "#9ecbe8", "#f6c35a"
PT = "#1f3a93"
LINE1, LINE2 = "#2f6fd0", "#d62828"


def T(x, y, t, fs=24, w="700", fill=INK, anchor="middle", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs:.0f}" font-weight="{w}" fill="{fill}" '
            f'text-anchor="{anchor}"{extra}>{t}</text>')


def W(s):
    return s if 'data-write' in s[:200] else s.replace('<svg ', '<svg data-write="1" ', 1)


def _arrowhead(x1, y1, x2, y2, col, s=12):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - s * math.cos(a) + s * 0.6 * math.sin(a), y2 - s * math.sin(a) - s * 0.6 * math.cos(a))
    p2 = (x2 - s * math.cos(a) - s * 0.6 * math.sin(a), y2 - s * math.sin(a) + s * 0.6 * math.cos(a))
    return f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{col}"/>'


def qgrid(x0=-5, x1=5, y0=-5, y1=5, cell=34, shapes=(), pts=(), arrows=(), write=False, fs=None, nums=True,
          labels=True):
    """shapes: (list of (x, y), fill, letter) polygons; pts: (x, y, label[, color]); arrows: (x, y, dx, dy) the
    move drawn as a right/left arrow then an up/down arrow (orange, green)."""
    fs = fs or max(16, int(cell * 0.55))
    nx, ny = x1 - x0, y1 - y0
    L, Tp, R, B = fs * 1.8, fs * 1.5, fs * 1.4, fs * 1.4
    Wd, Hd = nx * cell, ny * cell
    X = lambda v: L + (v - x0) * cell
    Y = lambda v: Tp + (y1 - v) * cell
    b = f'<rect x="{L}" y="{Tp}" width="{Wd}" height="{Hd}" fill="#fff" data-cell="0"/>'
    for i in range(nx + 1):
        b += f'<line x1="{L+i*cell}" y1="{Tp}" x2="{L+i*cell}" y2="{Tp+Hd}" stroke="{GRIDC}" stroke-width="1.3"/>'
    for j in range(ny + 1):
        b += f'<line x1="{L}" y1="{Tp+j*cell}" x2="{L+Wd}" y2="{Tp+j*cell}" stroke="{GRIDC}" stroke-width="1.3"/>'
    ox, oy = X(0), Y(0)
    b += (f'<line x1="{L}" y1="{oy}" x2="{L+Wd+R*0.6}" y2="{oy}" stroke="{AX}" stroke-width="2.6"/>'
          + _arrowhead(L, oy, L + Wd + R * 0.6 + 8, oy, AX)
          + f'<line x1="{ox}" y1="{Tp+Hd}" x2="{ox}" y2="{Tp-Tp*0.6}" stroke="{AX}" stroke-width="2.6"/>'
          + _arrowhead(ox, Tp + Hd, ox, Tp - Tp * 0.6 - 8, AX))
    if labels:
        b += T(L + Wd + R * 0.6 + 2, oy + fs * 1.4, "x", fs * 1.15, "700", XC, extra=' font-style="italic"')
        b += T(ox + fs * 0.8, Tp - Tp * 0.6 + fs * 0.1, "y", fs * 1.15, "700", YC, extra=' font-style="italic"')
    if nums:
        for v in range(x0, x1 + 1):
            if v == 0:
                continue
            b += T(X(v) - (fs * 0.12 if v < 0 else 0), oy + fs * 1.05, str(v).replace("-", "−"), fs * 0.82, "400", XC)
        for v in range(y0, y1 + 1):
            if v == 0:
                continue
            b += T(ox - fs * 0.3, Y(v) + fs * 0.3, str(v).replace("-", "−"), fs * 0.82, "400", YC, "end")
        b += T(ox - fs * 0.35, oy + fs * 1.05, "0", fs * 0.82, "400", INK, "end")
    for ps, fill, let in shapes:
        b += (f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in ps)}" fill="{fill}" fill-opacity="0.9" '
              f'stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')
        if let:
            cx = sum(X(x) for x, y in ps) / len(ps)
            cy = sum(Y(y) for x, y in ps) / len(ps)
            b += T(cx, cy + fs * 0.38, let, fs * 1.1)
    for x, y, dx, dy in arrows:
        if dx:
            b += (f'<line x1="{X(x)}" y1="{Y(y)}" x2="{X(x+dx)}" y2="{Y(y)}" stroke="#e07b00" stroke-width="5"/>'
                  + _arrowhead(X(x), Y(y), X(x + dx), Y(y), "#e07b00", 16))
        if dy:
            b += (f'<line x1="{X(x+dx)}" y1="{Y(y)}" x2="{X(x+dx)}" y2="{Y(y+dy)}" stroke="#2e8b3a" stroke-width="5"/>'
                  + _arrowhead(X(x + dx), Y(y), X(x + dx), Y(y + dy), "#2e8b3a", 16))
    for p in pts:
        x, y, lab = p[0], p[1], p[2]
        col = p[3] if len(p) > 3 else PT
        b += f'<circle cx="{X(x)}" cy="{Y(y)}" r="7" fill="{col}" stroke="#fff" stroke-width="2" data-cell="0"/>'
        if lab:
            b += T(X(x) + 10, Y(y) - 10, lab, fs * 1.05, "700", col, "start")
    s = svg._svg(round(L + Wd + R + 14), round(Tp + Hd + B), b)
    return W(s) if write else s


def bare_axes(n=6, cell=46, fs=26):
    """a first-quadrant grid with only 2 plain axis lines: no x, no y, no numbers (students label and number it)."""
    L, Tp, R, B = fs * 2.2, fs * 1.4, fs * 1.6, fs * 2.0
    Wd = Hd = n * cell
    b = f'<rect x="{L}" y="{Tp}" width="{Wd}" height="{Hd}" fill="#fff" data-cell="0"/>'
    for i in range(n + 1):
        b += f'<line x1="{L+i*cell}" y1="{Tp}" x2="{L+i*cell}" y2="{Tp+Hd}" stroke="{GRIDC}" stroke-width="1.3"/>'
        b += f'<line x1="{L}" y1="{Tp+i*cell}" x2="{L+Wd}" y2="{Tp+i*cell}" stroke="{GRIDC}" stroke-width="1.3"/>'
    b += (f'<line x1="{L}" y1="{Tp+Hd}" x2="{L+Wd+R*0.7}" y2="{Tp+Hd}" stroke="{AX}" stroke-width="3"/>'
          + _arrowhead(L, Tp + Hd, L + Wd + R * 0.7 + 8, Tp + Hd, AX)
          + f'<line x1="{L}" y1="{Tp+Hd}" x2="{L}" y2="{Tp*0.4}" stroke="{AX}" stroke-width="3"/>'
          + _arrowhead(L, Tp + Hd, L, Tp * 0.4 - 8, AX))
    return W(svg._svg(round(L + Wd + R + 14), round(Tp + Hd + B), b))


def lgraph(xlabs, ymax, ystep, series=(), xtitle="", ytitle="", ymin=0, cell=None, w=560, h=330, fs=22,
           show=None, write=False, dashed=True, minor=1, key=False, dots=True, label_every=1, ylab_every=1, ynums=True, reads=(), rcol="#e07b00"):
    """a line graph. xlabs: the labels across (one per grid line). series: list of (values, color, name); a value of
    None is not plotted. show: how many points of the first series to show (None = all). minor: grid lines per
    labeled y step (2 = a line halfway). Blank grid for drawing: series=() and write=True."""
    nx = len(xlabs) - 1
    ny = round((ymax - ymin) / ystep) * minor
    L = fs * (0.62 * max(len(f"{ymax:,}"), 2) + 2.6)
    Tp, R, B = fs * 1.2, fs * 1.4, fs * 3.4
    cw = (w - L - R) / nx
    ch = (h - Tp - B) / ny
    X = lambda i: L + i * cw
    Y = lambda v: Tp + (ymax - v) / (ystep / minor) * ch
    b = f'<rect x="{L}" y="{Tp}" width="{nx*cw:.1f}" height="{ny*ch:.1f}" fill="#fff" data-cell="0"/>'
    for i in range(nx + 1):
        b += f'<line x1="{X(i):.1f}" y1="{Tp}" x2="{X(i):.1f}" y2="{Tp+ny*ch:.1f}" stroke="{GRIDC}" stroke-width="1.2"/>'
    for j in range(ny + 1):
        b += f'<line x1="{L}" y1="{Tp+j*ch:.1f}" x2="{L+nx*cw:.1f}" y2="{Tp+j*ch:.1f}" stroke="{GRIDC}" stroke-width="{1.2 if j % minor else 1.6}"/>'
    yb = Tp + ny * ch
    b += (f'<line x1="{L}" y1="{yb:.1f}" x2="{L+nx*cw+R*0.6:.1f}" y2="{yb:.1f}" stroke="{AX}" stroke-width="2.6"/>'
          f'<line x1="{L}" y1="{yb:.1f}" x2="{L}" y2="{Tp-8}" stroke="{AX}" stroke-width="2.6"/>')
    for i, t in enumerate(xlabs):
        if i % label_every == 0:
            b += T(X(i), yb + fs * 1.15, t, fs * 0.9, "400")
    v, k = ymin, 0
    while v <= ymax + 1e-9:
        if k % ylab_every or not ynums:
            b += f'<line x1="{L-7}" y1="{Y(v):.1f}" x2="{L}" y2="{Y(v):.1f}" stroke="{AX}" stroke-width="2"/>'
            v += ystep; k += 1
            continue
        b += f'<line x1="{L-7}" y1="{Y(v):.1f}" x2="{L}" y2="{Y(v):.1f}" stroke="{AX}" stroke-width="2"/>'
        b += T(L - 11, Y(v) + fs * 0.33, f"{v:,}", fs * 0.9, "400", anchor="end")
        v += ystep; k += 1
    if xtitle:
        b += T(L + nx * cw / 2, yb + fs * 2.6, xtitle, fs * 1.05, "700", XC)
    if ytitle:
        cx, cy = fs * 0.9, Tp + ny * ch / 2
        b += T(cx, cy, ytitle, fs * 1.05, "700", YC, extra=f' transform="rotate(-90 {cx:.1f} {cy:.1f})"')
    for i, v in reads:
        b += (f'<line x1="{X(i):.1f}" y1="{yb:.1f}" x2="{X(i):.1f}" y2="{Y(v):.1f}" stroke="{rcol}" stroke-width="3" stroke-dasharray="7 5"/>'
              f'<line x1="{X(i):.1f}" y1="{Y(v):.1f}" x2="{L}" y2="{Y(v):.1f}" stroke="{rcol}" stroke-width="3" stroke-dasharray="7 5"/>')
    for k, (vals, col, name) in enumerate(series):
        n = len(vals) if (show is None or k) else show
        P = [(X(i), Y(v)) for i, v in enumerate(vals[:n]) if v is not None]
        if len(P) > 1:
            d = " ".join(f"{'M' if q == 0 else 'L'}{x:.1f} {y:.1f}" for q, (x, y) in enumerate(P))
            b += (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="3.2" stroke-linejoin="round"'
                  f'{" stroke-dasharray=\"9 6\"" if dashed else ""}/>')
        if dots:
            for x, y in P:
                b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{col}" stroke="#fff" stroke-width="2" data-cell="0"/>'
        if key and name and P:
            x, y = P[-1]
            b += T(x - 6, y - 14, name, fs * 0.95, "700", col, "end")
    s = svg._svg(round(w), round(h), b)
    return W(s) if write else s


def htable(rows, cw=None, lw=None, rh=54, fs=28, hfill="#dcebfa"):
    """a data table with labels on the left: rows = [(label, [cells])]; '?' cells are blank boxes to fill."""
    n = len(rows[0][1])
    lw = lw or max(len(r[0]) for r in rows) * fs * 0.56 + 26
    cw = cw or max(max(len(str(c)) for r in rows for c in r[1]) * fs * 0.62 + 22, 62)
    Wd, Hd = lw + n * cw + 8, rh * len(rows) + 8
    b = ""
    for r, (lab, cells) in enumerate(rows):
        y = 4 + r * rh
        b += f'<rect x="4" y="{y}" width="{lw:.0f}" height="{rh}" fill="{hfill}" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
        b += T(4 + lw / 2, y + rh / 2 + fs * 0.35, lab, fs, "700")
        for c, t in enumerate(cells):
            x = 4 + lw + c * cw
            b += f'<rect x="{x:.0f}" y="{y}" width="{cw:.0f}" height="{rh}" fill="#fff" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
            if str(t) != "?":
                b += T(x + cw / 2, y + rh / 2 + fs * 0.35, t, fs, "400")
    return svg._svg(round(Wd), round(Hd), b)


def move(pts, dx, dy):
    return [(x + dx, y + dy) for x, y in pts]


def nline(a, b, unit=70, fs=30, mark=None):
    """a plain number line from a to b with real minus signs; mark = a value with a dot."""
    n = b - a
    L = 30
    Wd = L * 2 + n * unit
    y = 30
    s = f'<line x1="{L-16}" y1="{y}" x2="{L+n*unit+16}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for i in range(n + 1):
        x = L + i * unit
        s += f'<line x1="{x}" y1="{y-12}" x2="{x}" y2="{y+12}" stroke="{INK}" stroke-width="3"/>'
        s += T(x, y + 12 + fs * 1.05, str(a + i).replace("-", "−"), fs, "700", XC if a + i else INK)
    if mark is not None:
        s += f'<circle cx="{L+(mark-a)*unit}" cy="{y}" r="9" fill="{LINE2}" data-cell="0"/>'
    return svg._svg(Wd, round(y + 22 + fs * 1.2), s)
