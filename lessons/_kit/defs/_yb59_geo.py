"""Grid pictures for year batch yb59, G3 geometry (translate on a grid, lines of symmetry, complete a symmetric
figure). Not a lesson. Big, plain pictures: a first-quadrant grid with points, a blue shape, a yellow image and the
move drawn as red lines (across, then up or down); a square grid with half a figure (vertices as dots) and a dashed red
mirror line (vertical, horizontal or diagonal) to complete; a pattern of shaded squares to reflect. Every picture uses
svg._svg."""
import svg
from defs._yb59 import W, nc, INK, RED  # noqa: F401
from defs._yb13 import grid_plus, sized, pbox  # noqa: F401

BLUE_F = "#9ecbe8"
YEL_F = "#f6c35a"
MIRROR = "#d62828"


def tg(xmax=8, ymax=6, cell=40, pts=(), shape=(), image=(), path=(), write=False, k=4.0, fs=None, sz=True):
    """a first-quadrant grid. pts: (x, y, label). shape: blue polygon; image: yellow polygon. path: [(x, y), ...] the
    move drawn as a red line (across first, then up or down). write=True: students mark or draw on it."""
    polys = []
    if shape:
        polys.append((list(shape), BLUE_F))
    if image:
        polys.append((list(image), YEL_F))
    lines = [(list(path), False, RED)] if path else []
    kw = dict(fs=fs) if fs else {}
    s = grid_plus(xmax, ymax, cell=cell, polys=polys, pts=list(pts), lines=lines, write=True, **kw)
    if not sz:
        return grid_plus(xmax, ymax, cell=cell, polys=polys, pts=list(pts), lines=lines, write=write, **kw)
    return sized(s, k)      # always sized: a grid to read is as big as a grid to draw on (students may mark it)


def move(pts, dx, dy):
    return [(x + dx, y + dy) for x, y in pts]


# ---------------------------------------------------------------- symmetry on a square grid (y down, grid units)
def _mirror_line(line, cols, rows, o, cell):
    if line[0] == "v":
        x = o + line[1] * cell
        return f'<line x1="{x}" y1="{o - 6}" x2="{x}" y2="{o + rows * cell + 6}" stroke="{MIRROR}" stroke-width="5" stroke-dasharray="12 7"/>'
    if line[0] == "h":
        y = o + line[1] * cell
        return f'<line x1="{o - 6}" y1="{y}" x2="{o + cols * cell + 6}" y2="{y}" stroke="{MIRROR}" stroke-width="5" stroke-dasharray="12 7"/>'
    # 'd': the diagonal from the top left to the bottom right of a square grid
    n = min(cols, rows)
    return (f'<line x1="{o - 4}" y1="{o - 4}" x2="{o + n * cell + 4}" y2="{o + n * cell + 4}" stroke="{MIRROR}" '
            f'stroke-width="5" stroke-dasharray="12 7"/>')


def reflect(pts, line):
    """reflect grid points (x right, y down) in a mirror line ('v', k), ('h', k) or ('d',) (y = x)."""
    if line[0] == "v":
        return [(2 * line[1] - x, y) for x, y in pts]
    if line[0] == "h":
        return [(x, 2 * line[1] - y) for x, y in pts]
    return [(y, x) for x, y in pts]


def _grid_lines(cols, rows, o, cell):
    b = ""
    for c in range(cols + 1):
        b += f'<line x1="{o + c * cell}" y1="{o}" x2="{o + c * cell}" y2="{o + rows * cell}" stroke="#8a9bb0" stroke-width="1.6"/>'
    for r in range(rows + 1):
        b += f'<line x1="{o}" y1="{o + r * cell}" x2="{o + cols * cell}" y2="{o + r * cell}" stroke="#8a9bb0" stroke-width="1.6"/>'
    return b


def half(cols, rows, pts, line, cell=44, closed=False, done=False, dots=True, fill="#9ecbe8", labels=None, write=True, k=3.2):
    """half a figure on a square grid: an open line through pts (grid units, y down) that starts and ends on the
    mirror line, a dot on each vertex, and the dashed red mirror line. closed=True: pts is a whole polygon on one side.
    done=True also draws the reflected half (an answer picture). labels: a letter next to each vertex."""
    o = 8
    X = lambda p: (o + p[0] * cell, o + p[1] * cell)
    b = _grid_lines(cols, rows, o, cell)
    pp = list(pts)
    if done:
        full = pp + list(reversed(reflect(pp, line)))[(0 if closed else 1):(None if closed else -1)] if not closed else None
        if closed:
            for poly in (pp, reflect(pp, line)):
                b += (f'<polygon points="{" ".join("%.1f,%.1f" % X(p) for p in poly)}" fill="{fill}" fill-opacity="0.8" '
                      f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" data-cell="0"/>')
        else:
            b += (f'<polygon points="{" ".join("%.1f,%.1f" % X(p) for p in full)}" fill="{fill}" fill-opacity="0.8" '
                  f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" data-cell="0"/>')
    else:
        tag = "polygon" if closed else "polyline"
        fl = fill if closed else "none"
        b += (f'<{tag} points="{" ".join("%.1f,%.1f" % X(p) for p in pp)}" fill="{fl}" fill-opacity="0.8" stroke="{INK}" '
              f'stroke-width="4" stroke-linejoin="round" stroke-linecap="round" data-cell="0"/>')
    b += _mirror_line(line, cols, rows, o, cell)
    if dots:
        for i, p in enumerate(pp):
            x, y = X(p)
            b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{INK}" data-cell="0"/>'
            if labels:
                b += (f'<text x="{x - 14:.1f}" y="{y - 10:.1f}" font-family="Andika, sans-serif" font-size="26" font-weight="700" '
                      f'text-anchor="middle" fill="{INK}" stroke="#fff" stroke-width="5" paint-order="stroke">{labels[i]}</text>')
    out = svg._svg(2 * o + cols * cell, 2 * o + rows * cell, b)
    return sized(out, k) if write else nc(out)      # sized: the grid prints about k box heights tall


def sq_pattern(cols, rows, cells, line, cell=44, done=False, write=True, col="#7fb2e8", k=3.2):
    """shaded squares on a grid with a dashed red mirror line ('v', k), ('h', k) or ('d',); cells = (col, row).
    done=True also shades the reflected squares (an answer)."""
    o = 8
    sh = set(cells)
    if done:
        sh |= set(reflect_cells(cells, line))
    b = ""
    for (c, r) in sh:
        b += f'<rect x="{o + c * cell}" y="{o + r * cell}" width="{cell}" height="{cell}" fill="{col}" data-cell="0"/>'
    b += _grid_lines(cols, rows, o, cell) + _mirror_line(line, cols, rows, o, cell)
    out = svg._svg(2 * o + cols * cell, 2 * o + rows * cell, b)
    return sized(out, k) if write else nc(out)


def reflect_cells(cells, line):
    if line[0] == "v":
        return [(2 * line[1] - 1 - c, r) for c, r in cells]
    if line[0] == "h":
        return [(c, 2 * line[1] - 1 - r) for c, r in cells]
    return [(r, c) for c, r in cells]


# ---------------------------------------------------------------- any polygon with lines of symmetry (unit coords, y down)
LSHAPE = [(-1, -1), (-.3, -1), (-.3, .3), (1, .3), (1, 1), (-1, 1)]     # equal arms: 1 diagonal line of symmetry
LSHAPE_LINE = ((-1.25, 1.25), (1.25, -1.25))


def pshape(pts, s=110, lines=(), fill="#fde2c8", write=False, col=MIRROR):
    """a polygon from unit points (about -1..1, y down), about 2s wide, with dashed lines [((x1, y1), (x2, y2)), ...]."""
    pad = s * .35
    c = pad + s * 1.05
    X = lambda p: (c + p[0] * s, c + p[1] * s)
    b = (f'<polygon points="{" ".join("%.1f,%.1f" % X(p) for p in pts)}" fill="{fill}" stroke="{INK}" stroke-width="4" '
         f'stroke-linejoin="round" data-cell="0"/>')
    for a, d in lines:
        (x1, y1), (x2, y2) = X(a), X(d)
        b += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="4" stroke-dasharray="12 8"/>'
    out = svg._svg(round(2 * c), round(2 * c), b)
    return W(out) if write else nc(out)


def sgrid(pics, per=3, gap=40, fs=44, write=False):
    """pictures in rows of `per`, a big letter (A, B, C ...) under each; letters run on across rows."""
    import re
    sizes = [tuple(float(v) for v in re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', p).groups()) for p in pics]
    cw = max(w for w, _ in sizes)
    ch = max(h for _, h in sizes)
    b = ""
    for i, (p, (w, h)) in enumerate(zip(pics, sizes)):
        r, c = divmod(i, per)
        x = 4 + c * (cw + gap) + (cw - w) / 2
        y = 4 + r * (ch + fs + 24) + (ch - h)
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p.strip())
        b += f'<g transform="translate({x:.1f},{y:.1f})">{inner}</g>'
        b += (f'<text x="{x + w / 2:.1f}" y="{y + h + fs + 4:.1f}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" '
              f'text-anchor="middle" fill="{INK}">{chr(65 + i)}</text>')
    rows = (len(pics) + per - 1) // per
    n = min(per, len(pics))
    out = svg._svg(round(8 + n * cw + (n - 1) * gap), round(8 + rows * (ch + fs + 24)), b)
    return W(out) if write else nc(out)
