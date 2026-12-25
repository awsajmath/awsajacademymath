"""Drawings for the Grade 3 measurement lessons (bank/measure_grade_g3.py): shapes of squares on a grid (area), equal
parts of a rectangle, polygons with labeled sides (perimeter, area of rectangles and L shapes), regular polygons with
equal-side marks, an inch ruler with half and quarter marks, a money rounding line and a 12-hour / 24-hour strip.
All our own SVG, drawn with measure_draw's svg() and T(). The parts that solve() reads back carry a class:
  rect.ac   a whole shaded square (area), polygon.ah a shaded half square,
  rect.pc   a square of a partition (data-p = its part), class "pc sh" when it is in the shaded part,
  polygon.rp a regular polygon (its corners give the number of sides),
  text.rl and g.obj on the inch ruler (the same as measure_draw.ruler_pic, so measure._ruler_read reads it).
"""
import math

from . import measure_draw as D

INK, RED, BLUE = D.INK, D.RED, D.BLUE
svg, T = D.svg, D.T
GRID = '#b0bec5'
FILL = '#bbdefb'
FILL2 = '#ffe0a3'


# ---------------------------------------------------------------- squares on a grid (area)
def area_grid(cells, halves=(), gc=None, gr=None, cell=34, fill=FILL, fill2=None, part2=()):
    """shaded whole squares (rect.ac) and half squares (polygon.ah, a triangle: corner 'tl' 'tr' 'bl' 'br' is the
    shaded corner) on a gc x gr grid with 1 empty square round the shape. part2: squares drawn in a second color (the
    second rectangle of a split shape); they are whole squares too."""
    allc = set(cells) | {(c, r) for c, r, _ in halves}
    cols = max(c for c, r in allc) + 1
    rows = max(r for c, r in allc) + 1
    gc = gc or cols + 2
    gr = gr or rows + 2
    ox, oy = (gc - cols) // 2, (gr - rows) // 2
    m = 6
    X = lambda c: m + (c + ox) * cell
    Y = lambda r: m + (r + oy) * cell
    b = ''
    for c, r in sorted(cells):
        col = fill2 if (c, r) in part2 and fill2 else fill
        b += f'<rect class="ac" x="{X(c)}" y="{Y(r)}" width="{cell}" height="{cell}" fill="{col}"/>'
    for c, r, k in halves:
        x0, y0, x1, y1 = X(c), Y(r), X(c) + cell, Y(r) + cell
        pts = {'tl': [(x0, y0), (x1, y0), (x0, y1)], 'tr': [(x0, y0), (x1, y0), (x1, y1)],
               'bl': [(x0, y0), (x0, y1), (x1, y1)], 'br': [(x1, y0), (x1, y1), (x0, y1)]}[k]
        b += (f'<polygon class="ah" points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{fill}" stroke="{INK}" '
              f'stroke-width="2.5" stroke-linejoin="round"/>')
    for i in range(gc + 1):
        b += f'<line x1="{m + i * cell}" y1="{m}" x2="{m + i * cell}" y2="{m + gr * cell}" stroke="{GRID}" stroke-width="1.4"/>'
    for j in range(gr + 1):
        b += f'<line x1="{m}" y1="{m + j * cell}" x2="{m + gc * cell}" y2="{m + j * cell}" stroke="{GRID}" stroke-width="1.4"/>'
    cs = set(cells)
    for c, r in cs:                         # the outline of the whole squares
        for dc, dr, a, bb, cc, dd in ((0, -1, 0, 0, 1, 0), (1, 0, 1, 0, 1, 1), (0, 1, 0, 1, 1, 1), (-1, 0, 0, 0, 0, 1)):
            if (c + dc, r + dr) not in cs:
                b += (f'<line x1="{X(c) + a * cell}" y1="{Y(r) + bb * cell}" x2="{X(c) + cc * cell}" y2="{Y(r) + dd * cell}" '
                      f'stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
    if part2:                               # the line between the two rectangles
        for c, r in cs:
            for dc, dr, a, bb, cc, dd in ((1, 0, 1, 0, 1, 1), (0, 1, 0, 1, 1, 1)):
                n = (c + dc, r + dr)
                if n in cs and ((c, r) in part2) != (n in part2):
                    b += (f'<line x1="{X(c) + a * cell}" y1="{Y(r) + bb * cell}" x2="{X(c) + cc * cell}" y2="{Y(r) + dd * cell}" '
                          f'stroke="{RED}" stroke-width="3" stroke-dasharray="6 4"/>')
    return svg(2 * m + gc * cell, 2 * m + gr * cell, b)


def polyomino(rng, n, max_c, max_r, seed_cells=None):
    """n squares joined side to side, inside max_c x max_r, moved to start at (0, 0)."""
    assert n <= max_c * max_r, (n, max_c, max_r)
    while True:
        cells = set(seed_cells or {(rng.randrange(max_c), rng.randrange(max_r))})
        while len(cells) < n:
            fr = sorted({(c + dc, r + dr) for c, r in cells for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1))
                         if 0 <= c + dc < max_c and 0 <= r + dr < max_r} - cells)
            if not fr: break
            cells.add(rng.choice(fr))
        if len(cells) == n and not _holes(cells): break
    c0, r0 = min(c for c, r in cells), min(r for c, r in cells)
    return {(c - c0, r - r0) for c, r in cells}


def _holes(cells):
    """True when an empty square is closed in by the shape (no way out to the edge)."""
    c0, c1 = min(c for c, r in cells) - 1, max(c for c, r in cells) + 1
    r0, r1 = min(r for c, r in cells) - 1, max(r for c, r in cells) + 1
    seen, todo = set(), [(c0, r0)]
    while todo:
        c, r = todo.pop()
        if (c, r) in seen or (c, r) in cells or not (c0 <= c <= c1 and r0 <= r <= r1): continue
        seen.add((c, r)); todo += [(c + 1, r), (c - 1, r), (c, r + 1), (c, r - 1)]
    return len(seen) + len(cells) < (c1 - c0 + 1) * (r1 - r0 + 1)


# ---------------------------------------------------------------- equal parts (a rectangle of squares cut into parts)
def snake(R, C):
    out = []
    for r in range(R):
        cs = range(C) if r % 2 == 0 else range(C - 1, -1, -1)
        out += [(c, r) for c in cs]
    return out


def parts_of(R, C, sizes, columns=False):
    """{cell: part}: the cells in snake order cut into parts of these sizes (each part joined); columns: part = column."""
    if columns: return {(c, r): c for r in range(R) for c in range(C)}
    order, out, i = snake(R, C), {}, 0
    for p, s in enumerate(sizes):
        for cell in order[i:i + s]: out[cell] = p
        i += s
    return out


def partition(R, C, part, shade=None, cell=40):
    """a rectangle of R x C squares cut into parts (thick lines between parts, thin grid lines inside a part); the
    squares of part `shade` are shaded. rect.pc data-p = the part ("pc sh" when shaded)."""
    m = 8
    X = lambda c: m + c * cell
    Y = lambda r: m + r * cell
    b = ''
    for (c, r), p in sorted(part.items()):
        sh = p == shade
        b += (f'<rect class="pc{" sh" if sh else ""}" data-p="{p}" x="{X(c)}" y="{Y(r)}" width="{cell}" height="{cell}" '
              f'fill="{FILL if sh else "white"}" stroke="{GRID}" stroke-width="1.4"/>')
    for (c, r), p in part.items():
        for dc, dr, a, bb, cc, dd in ((1, 0, 1, 0, 1, 1), (0, 1, 0, 1, 1, 1)):
            n = (c + dc, r + dr)
            if n in part and part[n] != p:
                b += (f'<line x1="{X(c) + a * cell}" y1="{Y(r) + bb * cell}" x2="{X(c) + cc * cell}" y2="{Y(r) + dd * cell}" '
                      f'stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    b += f'<rect x="{m}" y="{m}" width="{C * cell}" height="{R * cell}" fill="none" stroke="{INK}" stroke-width="4"/>'
    return svg(2 * m + C * cell, 2 * m + R * cell, b)


# ---------------------------------------------------------------- polygons with labeled sides
def _inside(x, y, P):
    n, ins = len(P), False
    for k in range(n):
        (x1, y1), (x2, y2) = P[k], P[(k + 1) % n]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): ins = not ins
    return ins


def _seg_hits_box(a, b_, bx):
    """a side (a to b_) passes through a label box (x0, y0, x1, y1)?"""
    x0, y0, x1, y1 = bx
    for k in range(21):
        x, y = a[0] + (b_[0] - a[0]) * k / 20, a[1] + (b_[1] - a[1]) * k / 20
        if x0 <= x <= x1 and y0 <= y <= y1: return True
    return False


def poly_lab(pts, labels, unit='cm', size=250, fs=26, fill='#e3effa', extra=None, ticks=False, cls='', bare=False):
    """a polygon (pts in units, y down) drawn `size` px across its longer side, a label outside each side (None: no
    label, '?': a red ?), moved along its side when it would touch another label or the shape. bare: the labels are
    numbers only and a caption under the shape says the unit ("All sides in cm"). extra(P, sc): more drawing on top
    (P: the corners in px). tick marks: an equal-side mark on every side."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    sc = size / max(max(xs) - min(xs), max(ys) - min(ys))
    txt = lambda l: '?' if l == '?' else (str(l) if bare else f'{l} {unit}')
    lw = max([len(txt(l)) for l in labels if l is not None] + [2])
    mx, my = 22 + lw * fs * .6, fs + 22
    cap = 34 if bare else 0
    P = [((x - min(xs)) * sc + mx, (y - min(ys)) * sc + my) for x, y in pts]
    W, H = (max(xs) - min(xs)) * sc + 2 * mx, (max(ys) - min(ys)) * sc + 2 * my + cap
    c = f' class="{cls}"' if cls else ''
    b = (f'<polygon{c} points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="{fill}" stroke="{INK}" stroke-width="3.5" '
         f'stroke-linejoin="round"/>')
    area2 = sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))
    sg = 1 if area2 > 0 else -1
    boxes = []
    n = len(P)
    for i in range(n):
        (x1, y1), (x2, y2) = P[i], P[(i + 1) % n]
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        ln = math.hypot(dx, dy) or 1
        nx, ny = sg * dy / ln, -sg * dx / ln
        if ticks:
            b += (f'<line x1="{cx - nx * 9:.1f}" y1="{cy - ny * 9:.1f}" x2="{cx + nx * 9:.1f}" y2="{cy + ny * 9:.1f}" '
                  f'stroke="{INK}" stroke-width="3"/>')
        lab = labels[i] if i < len(labels) else None
        if lab is None: continue
        t = txt(lab)
        f_ = fs + (6 if lab == '?' else 0)
        tw, th = len(t) * f_ * .56, f_ * .8
        d0 = 10 + abs(nx) * tw / 2 + abs(ny) * th / 2
        best = None
        for extra_d in (0, f_ * .5):
            for sh in (0, .2, -.2, .32, -.32, .42, -.42):
                px, py = cx + dx * sh + nx * (d0 + extra_d), cy + dy * sh + ny * (d0 + extra_d)
                bx = (px - tw / 2 - 3, py - th / 2 - 3, px + tw / 2 + 3, py + th / 2 + 3)
                clash = any(not (bx[2] < o[0] or o[2] < bx[0] or bx[3] < o[1] or o[3] < bx[1]) for o in boxes)
                clash = clash or any(_inside(x, y, P) for x, y in ((bx[0], bx[1]), (bx[2], bx[1]), (bx[0], bx[3]), (bx[2], bx[3]), (px, py)))
                clash = clash or any(_seg_hits_box(P[k], P[(k + 1) % n], bx) for k in range(n))
                if not clash: best = (px, py, bx); break
            if best: break
        if not best:
            px, py = cx + nx * d0, cy + ny * d0
            best = (px, py, (px - tw / 2, py - th / 2, px + tw / 2, py + th / 2))
        boxes.append(best[2])
        b += T(best[0], best[1] + f_ * .36, t, f_, bold=True, fill=RED if lab == '?' else INK)
    if bare: b += T(W - 8, H - 10, f'All sides in {unit}', 22, anchor='end', fill='#555')
    if extra: b += extra(P, sc)
    return svg(W, H, b)


def regular(n, labels, unit='cm', size=210, fs=26):
    """a regular polygon with n sides, the bottom side level, an equal-side mark on every side; labels: one per side,
    from the bottom side round (None: no label)."""
    a0 = math.pi / 2 + math.pi / n               # the bottom side level
    pts = [(math.cos(a0 + 2 * math.pi * k / n), math.sin(a0 + 2 * math.pi * k / n)) for k in range(n)]
    labs = [None] * n
    for k, l in enumerate(labels): labs[k] = l
    return poly_lab(pts, labs, unit, size, fs, fill='#e8f5e9', ticks=True, cls='rp')


# ---------------------------------------------------------------- an inch ruler with half and quarter marks
def inch_ruler(n, length, kind='pencil', start=0, sub=4, W=400):
    """a ruler 0..n inches (labels text.rl) with marks every 1/sub inch (half marks longer than quarter marks), the
    object (g.obj) from start to start + length above it."""
    m = 30
    ppu = (W - 2 * m) / n
    X = lambda v: m + v * ppu
    oy, oh = 36, 44
    ry, rh = 70, 84
    b = D.obj(kind, X(start), X(start + length), oy, oh)
    b += f'<rect x="{X(0) - 16:.1f}" y="{ry}" width="{X(n) - X(0) + 32:.1f}" height="{rh}" rx="6" fill="#fdf3c4" stroke="{INK}" stroke-width="2"/>'
    for i in range(n * sub + 1):
        x = X(i / sub)
        L = 30 if i % sub == 0 else (21 if (2 * i) % sub == 0 else 13)
        b += f'<line x1="{x:.1f}" y1="{ry}" x2="{x:.1f}" y2="{ry + L}" stroke="{INK}" stroke-width="{2.4 if i % sub == 0 else 1.5}"/>'
    for v in range(n + 1):
        b += T(X(v), ry + 58, str(v), 26, cls='rl')
    b += T(X(n) + 12, ry + rh - 6, 'in', 18, anchor='end', fill='#555')
    return svg(W, ry + rh + 4, b)


# ---------------------------------------------------------------- money: a rounding line from QR q to QR q + 1
def money_line(q, d, W=400):
    m = 44
    X = lambda v: m + (W - 2 * m) * v / 100
    y = 46
    b = f'<line x1="{m}" y1="{y}" x2="{W - m}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for v in range(0, 101, 10):
        big = v in (0, 50, 100)
        b += (f'<line x1="{X(v):.1f}" y1="{y - (16 if big else 9)}" x2="{X(v):.1f}" y2="{y + (16 if big else 9)}" '
              f'stroke="{BLUE if v == 50 else INK}" stroke-width="{3 if big else 1.6}"/>')
    b += T(X(0), y + 46, f'QR {q}', 24, bold=True) + T(X(100), y + 46, f'QR {q + 1}', 24, bold=True)
    b += T(X(50), y + 46, 'halfway', 20, fill=BLUE, bold=True)
    x = X(d)
    b += f'<polygon points="{x:.1f},{y - 6} {x - 9:.1f},{y - 26} {x + 9:.1f},{y - 26}" fill="{RED}"/>'
    return svg(W, y + 56, b)


# ---------------------------------------------------------------- the 12-hour and 24-hour strip (p.m. hours)
def pm_strip(lo=1, hi=5):
    n = hi - lo + 1
    lw = 62
    cw = 46
    W = lw + n * cw + 8
    ch = 40
    b = ''
    for j, (lab, f) in enumerate((('p.m.', lambda h: h), ('24 h', lambda h: h + 12))):
        y = 4 + j * (ch + 6)
        b += T(lw - 6, y + ch / 2 + 7, lab, 19, anchor='end', bold=True, fill=BLUE if j else INK)
        for i in range(n):
            x = lw + i * cw
            b += (f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{ch}" fill="{"#e3effa" if j else "#fff8e1"}" '
                  f'stroke="{INK}" stroke-width="1.6"/>' + T(x + cw / 2, y + ch / 2 + 7, str(f(lo + i)), 19 if cw > 34 else 16, bold=True))
    return svg(W, 8 + 2 * ch + 6, b)


# ---------------------------------------------------------------- riyals and dirhams chart (compare money, Support)
def money_chart(vals):
    """one row per amount: riyals in one column, dirhams in the next."""
    cw, rh, top = 96, 46, 44
    W, H = 2 * cw + 8, top + rh * len(vals) + 6
    b = T(4 + cw / 2, 32, 'QR', 26, bold=True) + T(4 + 1.5 * cw, 32, 'dh', 26, bold=True)
    for i, v in enumerate(vals):
        y = top + i * rh
        for j, t in enumerate((str(v // 100), str(v % 100))):
            b += (f'<rect x="{4 + j * cw}" y="{y}" width="{cw}" height="{rh}" fill="{"#e3effa" if j == 0 else "#fdf3df"}" '
                  f'stroke="{INK}" stroke-width="2"/>') + T(4 + (j + .5) * cw, y + 33, t, 28, bold=True)
    return svg(W, H, b)
