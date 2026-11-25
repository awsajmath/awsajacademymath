"""Helpers for the CCSS test-gap additions (branch tgaps, 24 Nov): small pictures the test formats need.
Only used by the lesson defs edited on that branch."""
import svg

RED, BLU, GRN, YEL = "#e04a3a", "#2f6fd1", "#3f9b3a", "#f2c300"


def cube_group(n, s=34, per=5, col=RED, x0=0, y0=0):
    """n unit cubes in rows of `per` (body only, no <svg>)."""
    b = ""
    for i in range(n):
        x, y = x0 + (i % per) * (s + 6), y0 + (i // per) * (s + 6)
        b += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{col}" stroke="#222" stroke-width="2"/>'
    return b


def cubes_minus(a, b, s=44, per=3):
    """[a cubes] − [b cubes] = : two cube groups with a big minus and equals sign, the test's picture subtraction."""
    wa = min(a, per) * (s + 6) - 6
    wb = min(b, per) * (s + 6) - 6
    rows = max((a + per - 1) // per, (b + per - 1) // per)
    h = rows * (s + 6) - 6 + 8
    fs = 52
    x = 4
    body = cube_group(a, s, per, RED, x, 4)
    x += wa + 16
    body += f'<text x="{x + 16}" y="{4 + h / 2 + fs * .35}" font-size="{fs}" text-anchor="middle" font-family="Arial" font-weight="bold">−</text>'
    x += 32 + 16
    body += cube_group(b, s, per, BLU, x, 4)
    x += wb + 16
    body += f'<text x="{x + 16}" y="{4 + h / 2 + fs * .35}" font-size="{fs}" text-anchor="middle" font-family="Arial" font-weight="bold">=</text>'
    x += 32 + 4
    return svg._svg(x, h + 4, body)


# ---------- shapes for colour-by-shape (K) ----------
def _poly(pts, fill="#fff"):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}" stroke="#222" stroke-width="3"/>'


def _rot(pts, cx, cy, deg):
    import math
    a = math.radians(deg)
    return [(cx + (x - cx) * math.cos(a) - (y - cy) * math.sin(a), cy + (x - cx) * math.sin(a) + (y - cy) * math.cos(a)) for x, y in pts]


def shape_at(kind, cx, cy, size, turn=0):
    """one outline shape centred at (cx, cy): triangle, square, rectangle, circle; turn in degrees."""
    r = size / 2
    if kind == "circle":
        return f'<circle cx="{cx}" cy="{cy}" r="{r * .9:.1f}" fill="#fff" stroke="#222" stroke-width="3"/>'
    if kind == "square":
        s = r * .8
        pts = [(cx - s, cy - s), (cx + s, cy - s), (cx + s, cy + s), (cx - s, cy + s)]
    elif kind == "rectangle":
        pts = [(cx - r, cy - r * .5), (cx + r, cy - r * .5), (cx + r, cy + r * .5), (cx - r, cy + r * .5)]
    else:   # triangle
        pts = [(cx, cy - r * .9), (cx + r, cy + r * .75), (cx - r, cy + r * .75)]
    return _poly(_rot(pts, cx, cy, turn))


def shape_mix(items, cell=96, per=5):
    """items: list of (kind, size factor 0.5 to 1, turn). Drawn in a grid of `per` columns."""
    body = ""
    for i, (k, f, t) in enumerate(items):
        cx, cy = cell / 2 + (i % per) * cell, cell / 2 + (i // per) * cell
        body += shape_at(k, cx, cy, cell * .82 * f, t)
    rows = (len(items) + per - 1) // per
    return svg._svg(min(len(items), per) * cell, rows * cell, body)


# ---------- vehicles to sort (K) ----------
def _car(x, y, s):
    return (f'<rect x="{x}" y="{y + s * .35}" width="{s}" height="{s * .35}" rx="6" fill="#fff" stroke="#222" stroke-width="2.5"/>'
            f'<path d="M{x + s * .2},{y + s * .35} L{x + s * .32},{y + s * .1} L{x + s * .7},{y + s * .1} L{x + s * .82},{y + s * .35}" fill="#fff" stroke="#222" stroke-width="2.5"/>'
            f'<circle cx="{x + s * .25}" cy="{y + s * .72}" r="{s * .11}" fill="#fff" stroke="#222" stroke-width="2.5"/>'
            f'<circle cx="{x + s * .75}" cy="{y + s * .72}" r="{s * .11}" fill="#fff" stroke="#222" stroke-width="2.5"/>')


def _boat(x, y, s):
    return (f'<path d="M{x},{y + s * .55} L{x + s},{y + s * .55} L{x + s * .8},{y + s * .82} L{x + s * .2},{y + s * .82} Z" fill="#fff" stroke="#222" stroke-width="2.5"/>'
            f'<line x1="{x + s * .5}" y1="{y + s * .55}" x2="{x + s * .5}" y2="{y + s * .08}" stroke="#222" stroke-width="2.5"/>'
            f'<path d="M{x + s * .5},{y + s * .1} L{x + s * .85},{y + s * .48} L{x + s * .5},{y + s * .48} Z" fill="#fff" stroke="#222" stroke-width="2.5"/>')


def vehicles_row(order, s=78, gap=12, per=4):
    """mixed outline cars ("c") and boats ("b") in rows of `per`, to color and sort."""
    body = ""
    for i, k in enumerate(order):
        body += (_car if k == "c" else _boat)(4 + (i % per) * (s + gap), 4 + (i // per) * (s + gap), s)
    rows = (len(order) + per - 1) // per
    return svg._svg(8 + min(len(order), per) * (s + gap) - gap, 8 + rows * (s + gap) - gap, body)


COLOR = {"triangle": "#e04a3a", "square": "#2f6fd1", "rectangle": "#3f9b3a", "circle": "#f2c300"}


def color_key(kinds, cell=96):
    """a key row: each shape filled with its color (red triangle, blue square ...), for color-by-shape."""
    body = ""
    for i, k in enumerate(kinds):
        s = shape_at(k, cell / 2 + i * cell * 1.3, cell * .38, cell * .6)
        body += s.replace('fill="#fff"', f'fill="{COLOR[k]}"')
    return svg._svg(int(len(kinds) * cell * 1.3), int(cell * .76), body)


def field_line(start, stop, lo=0, hi=60, step=10, unit=9, fs=22):
    """a sports field as a number line: yard/meter lines every `step`, a runner's start dot and a stop flag, the gap as '?'."""
    x0, y0 = 30, 110
    X = lambda v: x0 + (v - lo) * unit
    W = X(hi) + 30
    b = f'<rect x="{x0 - 14}" y="{y0 - 44}" width="{X(hi) - x0 + 28}" height="58" fill="#e3f2dc" stroke="#3f9b3a" stroke-width="2"/>'
    for v in range(lo, hi + 1, step):
        b += f'<line x1="{X(v)}" y1="{y0 - 44}" x2="{X(v)}" y2="{y0 + 14}" stroke="#3f9b3a" stroke-width="2"/>'
        b += f'<text x="{X(v)}" y="{y0 + 40}" font-size="{fs}" text-anchor="middle" font-family="Arial">{v}</text>'
    b += f'<circle cx="{X(start)}" cy="{y0 - 15}" r="9" fill="#2f6fd1" stroke="#222" stroke-width="2"/>'
    b += f'<text x="{X(start)}" y="{y0 + 66}" font-size="{fs}" text-anchor="middle" font-family="Arial" font-weight="bold" fill="#2f6fd1">{start}</text>'
    b += f'<line x1="{X(stop)}" y1="{y0 - 40}" x2="{X(stop)}" y2="{y0 + 10}" stroke="#e04a3a" stroke-width="4"/>'
    b += f'<polygon points="{X(stop)},{y0 - 40} {X(stop) + 22},{y0 - 32} {X(stop)},{y0 - 24}" fill="#e04a3a"/>'
    b += f'<text x="{X(stop)}" y="{y0 + 66}" font-size="{fs}" text-anchor="middle" font-family="Arial" font-weight="bold" fill="#e04a3a">{stop}</text>'
    m = (X(start) + X(stop)) / 2
    b += (f'<path d="M{X(start)},{y0 - 50} Q{m},{y0 - 95} {X(stop)},{y0 - 50}" fill="none" stroke="#222" stroke-width="2.5" stroke-dasharray="7 5"/>'
          f'<text x="{m}" y="{y0 - 80}" font-size="{fs + 6}" text-anchor="middle" font-family="Arial" font-weight="bold">?</text>')
    return svg._svg(W, y0 + 76, b.replace(f'y1="{y0 - 44}"', f'y1="{y0 - 44}"'))


def exit_swap(L, p, tell="“Read it twice. Check your answer.”", steps=None):
    """Put the new test-format problem p in exit slot 2 (an exit of 3 problems does not fit in half a page, and then
    only exit 1 stays). The old exit 2 moves to You Do as the last ★★ problem, with a "Tell students" line added."""
    old = dict(L["exit"][1], stars=2)
    old.pop("wide", None)
    g = old.get("guide", "")
    if g and "Tell students" not in g:
        old["guide"] = g + f"<h4>Tell students</h4><p>{tell}</p>"
    if steps and "How to do it" not in old.get("guide", ""):
        old["guide"] = old.get("guide", "") + "<h4>How to do it</h4><ol>" + "".join(f"<li>{x}</li>" for x in steps) + "</ol>"
    L["exit"][1] = p
    i = next((k for k, q in enumerate(L["youdo"]) if q.get("stars", 1) >= 3), len(L["youdo"]))
    L["youdo"].insert(i, old)


def dot_panels(n=3, cols=6, rows=5, gap=26, sep=34):
    """n dot-grid panels side by side (draw a shape on each), with a line under each for its name."""
    pw = (cols - 1) * gap
    body = ""
    for k in range(n):
        x0 = 14 + k * (pw + sep + 20)
        body += f'<rect x="{x0 - 10}" y="4" width="{pw + 20}" height="{(rows - 1) * gap + 20}" rx="8" fill="white" stroke="#9aa5b1" stroke-width="2"/>'
        for i in range(cols):
            for j in range(rows):
                body += f'<circle cx="{x0 + i * gap}" cy="{14 + j * gap}" r="3" fill="#5f6b78"/>'
        y = (rows - 1) * gap + 58
        body += f'<line x1="{x0 - 8}" y1="{y}" x2="{x0 + pw + 8}" y2="{y}" stroke="#222" stroke-width="1.6"/>'
        body += f'<text x="{x0 - 8}" y="{y - 8}" font-size="15" font-family="Arial" fill="#5f6b78">{k + 1}.</text>'
    W = 14 + n * (pw + sep + 20) - sep - 4
    s = svg._svg(W, (rows - 1) * gap + 66, body)
    return s.replace('<svg ', '<svg data-write="1" ', 1)
