"""Shared drawings for builder b011's Grade 1 W15 shape lessons (WRM Y2 Autumn Block 3, Steps 12, 1 and 6):
make patterns with 2D and 3D shapes, recognise 2D and 3D shapes, use lines of symmetry to complete shapes.
Not a lesson (name starts with _).
shp(): one 2D or 3D shape by name. prow(): a pattern row (2D and 3D shapes on one baseline) with optional empty
boxes to draw in, a "?" box, position numbers and a box round each repeating part. tbl2(): a 2-column sorting table.
match(): shapes in a row, names in a row below, dots to join. cells(): shaded squares on a grid with a mirror line."""
import svg
from defs._g1_shapes import _body, _w, _F, INK, RED, SOLID_COL, SQUARE, TRI, PENT, HEX, RECT, FILLS
from defs._wk14g1 import poly, _dims, _inner

FLAT = dict(circle="circle", square=SQUARE, triangle=TRI, rectangle=RECT, pentagon=PENT, hexagon=HEX)
SOLID = ("cube", "cuboid", "tall", "pyramid", "tetra", "prism", "cylinder", "cone", "sphere")
NAME = dict(cube="cube", cuboid="cuboid", tall="cuboid", pyramid="pyramid", tetra="pyramid", prism="triangular prism",
            cylinder="cylinder", cone="cone", sphere="sphere")


def shp(kind, color="blue", size=80):
    """one shape: a 2D name in FLAT (or a point list) drawn flat, or a 3D kind in SOLID drawn as a solid."""
    if isinstance(kind, list) or kind in FLAT:
        p = FLAT.get(kind, kind) if not isinstance(kind, list) else kind
        fill = SOLID_COL.get(color, color)
        pd = 6
        return svg._svg(size + 2 * pd, size + 2 * pd, _body(dict(p=p, fill=fill), pd, pd, size, 3.6))
    return poly(kind, size * (0.92 if kind in ("cylinder", "cone") else 0.86), color, pad=6)


def _box(x, y, w, h, q=False, dash=True):
    d = ' stroke-dasharray="9 6"' if dash else ""
    s = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="8" fill="white" stroke="{INK}" stroke-width="2.6"{d}/>'
    if q:
        s += f'<text x="{x+w/2:.1f}" y="{y+h/2+16:.1f}" {_F} font-size="44" font-weight="700" text-anchor="middle">?</text>'
    return s


def prow(items, size=80, blanks=0, q=False, nums=False, unit=None, gap=14, letters=None, blank_at=(), write=None, start=1, per=None):
    """a pattern row. items: (kind, color) pairs (None = an empty box). blanks: empty boxes added at the end (q=True puts a
    "?" in them). blank_at: indexes of items drawn as empty boxes. nums: position numbers under every place (from start).
    unit: k draws a blue rounded box round each group of k shapes. letters: a letter over the row (e.g. 'A').
    per: places per line (the row wraps onto more lines, read like text), so a long pattern fits a half-width box."""
    parts = [None if (it is None or i in blank_at) else shp(it[0], it[1], size) for i, it in enumerate(items)]
    parts += [None] * blanks
    dims = [_dims(p) if p else (size + 12, size + 12) for p in parts]
    cw = max(size + 12, max(w for w, _ in dims))
    Hm = max(h for _, h in dims)
    top = 10 + (40 if letters else 0)
    lx = 46 if letters else 0
    body, x = "", gap / 2 + lx
    lh = Hm + (44 if nums else 12) + 16
    n = len(parts)
    per = per or n
    for i, (p, (w, h)) in enumerate(zip(parts, dims)):
        if i and i % per == 0:
            top += lh
            x = gap / 2 + lx
        if p:
            body += f'<svg x="{x+(cw-w)/2:.1f}" y="{top+Hm-h:.1f}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{_inner(p)}</svg>'
        else:
            body += _box(x + (cw - size - 4) / 2, top + Hm - size - 6, size + 4, size + 4, q=q)
        if nums:
            body += f'<text x="{x+cw/2:.1f}" y="{top+Hm+32:.1f}" {_F} font-size="24" fill="#555" text-anchor="middle">{i+start}</text>'
        x += cw + gap
    if unit:
        for g in range(0, len(items), unit):
            k = min(unit, len(items) - g)
            if k < unit:
                break
            x0 = gap / 2 + lx + g * (cw + gap) - gap / 2 + 3
            body += (f'<rect x="{x0:.1f}" y="{top-6:.1f}" width="{k*(cw+gap)-6:.1f}" height="{Hm+12:.1f}" rx="12" fill="none" '
                     f'stroke="#1f5fbf" stroke-width="3.4"/>')
    if letters:
        body += f'<text x="22" y="{top+Hm/2+12:.1f}" {_F} font-size="30" font-weight="700" text-anchor="middle">{letters}</text>'
    W = round(gap / 2 + lx + min(per, n) * (cw + gap) - gap / 2)
    H = round(top + Hm + (44 if nums else 12))
    s = svg._svg(W, H, body)
    if write is None:
        write = bool(blanks or blank_at or any(it is None for it in items))
    return _w(s) if write else s


def rows(*rs, gap=14):
    """pattern rows one above the other, left aligned."""
    dims = [_dims(r) for r in rs]
    W = max(w for w, _ in dims)
    y, body = 0, ""
    for r, (w, h) in zip(rs, dims):
        body += f'<svg x="0" y="{y:.1f}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{_inner(r)}</svg>'
        y += h + gap
    return svg._svg(round(W), round(y - gap), body)


def lettered(items, size=96, per=None, gap=30):
    """shapes (2D or 3D) in one row with a letter over each: items (kind, color)."""
    parts = [shp(k, c, size) for k, c in items]
    dims = [_dims(p) for p in parts]
    cw = max(w for w, _ in dims)
    Hm = max(h for _, h in dims)
    body, x = "", gap / 2
    for i, (p, (w, h)) in enumerate(zip(parts, dims)):
        body += f'<svg x="{x+(cw-w)/2:.1f}" y="{38+Hm-h:.1f}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{_inner(p)}</svg>'
        body += f'<text x="{x+cw/2:.1f}" y="28" {_F} font-size="27" font-weight="700" text-anchor="middle">{chr(65+i)}</text>'
        x += cw + gap
    return svg._svg(round(x - gap / 2), round(38 + Hm + 8), body)


def grid4(items, size=90):
    """4 shapes in a 2 by 2 grid of squares, letters A to D (odd one out)."""
    c = size + 40
    body = ""
    for i, (k, col) in enumerate(items):
        r, q = divmod(i, 2)
        x0, y0 = 6 + q * c, 6 + r * c
        body += f'<rect x="{x0}" y="{y0}" width="{c}" height="{c}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        p = shp(k, col, size)
        w, h = _dims(p)
        body += f'<svg x="{x0+(c-w)/2+8:.1f}" y="{y0+(c-h)/2+6:.1f}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{_inner(p)}</svg>'
        body += f'<text x="{x0+16}" y="{y0+30}" {_F} font-size="24" font-weight="700">{chr(65+i)}</text>'
    return svg._svg(2 * c + 12, 2 * c + 12, body)


def tbl2(heads=("2D shapes", "3D shapes"), w=230, h=150, fs=26):
    """an empty 2-column table to write letters in."""
    hh = 50
    body = ""
    for i, t in enumerate(heads):
        x = 6 + i * w
        body += (f'<rect x="{x}" y="6" width="{w}" height="{hh}" fill="#eef3f8" stroke="{INK}" stroke-width="2.6"/>'
                 f'<text x="{x+w/2}" y="{6+hh/2+9}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>'
                 f'<rect x="{x}" y="{6+hh}" width="{w}" height="{h}" fill="white" stroke="{INK}" stroke-width="2.6"/>')
    return _w(svg._svg(2 * w + 12, hh + h + 12, body))


def match(items, names, size=90, cw=180, drop=110):
    """shapes in a row on top (each with a dot under it), name boxes in a row below (each with a dot over it): join the dots."""
    n = len(items)
    body = ""
    for i, (k, col) in enumerate(items):
        p = shp(k, col, size)
        w, h = _dims(p)
        cx = 6 + i * cw + cw / 2
        body += f'<svg x="{cx-w/2:.1f}" y="{6+size+12-h:.1f}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{_inner(p)}</svg>'
        body += f'<circle cx="{cx:.1f}" cy="{size+34}" r="7" fill="{INK}"/>'
    yb = size + 34 + drop
    for i, t in enumerate(names):
        cx = 6 + i * cw + cw / 2
        tw = min(cw - 8, max(120, 14 * len(t) + 24))
        fs = 26 if len(t) < 11 else 21
        body += f'<circle cx="{cx:.1f}" cy="{yb}" r="7" fill="{INK}"/>'
        body += (f'<rect x="{cx-tw/2:.1f}" y="{yb+14}" width="{tw}" height="50" rx="8" fill="white" stroke="{INK}" stroke-width="2.4"/>'
                 f'<text x="{cx:.1f}" y="{yb+47}" {_F} font-size="{fs}" text-anchor="middle">{t}</text>')
    return _w(svg._svg(round(n * cw + 12), round(yb + 72), body))


def scatter(spots, size=58):
    """shapes scattered for counting: spots = [(kind, color, x, y)], x and y in shape widths (keep 1 apart)."""
    u = size + 14
    body = ""
    for k, col, x, y in spots:
        p = shp(k, col, size)
        w, h = _dims(p)
        body += f'<svg x="{x*u:.1f}" y="{y*u:.1f}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{_inner(p)}</svg>'
    W = max(x for _, _, x, _ in spots) * u + u
    H = max(y for _, _, _, y in spots) * u + u
    return svg._svg(round(W), round(H), body)


def cells(cols, rows, filled, vline, cell=34, fill="#2f6fbd", mine=(), mine_fill="#9fd3f0", minh=None):
    """squared grid with shaded squares (col, row) and a red dashed vertical line after column vline (0-based count)."""
    m = 12
    body = ""
    for (c, r) in filled:
        body += f'<rect x="{m+c*cell}" y="{m+r*cell}" width="{cell}" height="{cell}" fill="{fill}"/>'
    for (c, r) in mine:
        body += f'<rect x="{m+c*cell}" y="{m+r*cell}" width="{cell}" height="{cell}" fill="{mine_fill}"/>'
    for i in range(cols + 1):
        body += f'<line x1="{m+i*cell}" y1="{m}" x2="{m+i*cell}" y2="{m+rows*cell}" stroke="#8d99a6" stroke-width="1.4"/>'
    for j in range(rows + 1):
        body += f'<line x1="{m}" y1="{m+j*cell}" x2="{m+cols*cell}" y2="{m+j*cell}" stroke="#8d99a6" stroke-width="1.4"/>'
    x = m + vline * cell
    body += (f'<line x1="{x}" y1="{m-8}" x2="{x}" y2="{m+rows*cell+8}" stroke="{RED}" stroke-width="4.5" '
             f'stroke-dasharray="11 8" stroke-linecap="round"/>')
    s = _w(svg._svg(cols * cell + 2 * m, rows * cell + 2 * m, body))
    if minh:
        s = s.replace('<svg ', f'<svg style="min-height:{minh}mm" ', 1)
    return s
