"""Shared helpers for year batch yb41 (G1 W19: describe turns, describe movement and turns, count money (dirhams,
riyals, riyals and dirhams), make the same amount, make a pound (QR 1), find change; G2 W19: convert pounds and pence
(riyals and dirhams); G3 W19: count squares). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb18 / yb23 / yb38 note and sheet helpers and adds big, plain pictures: objects that turn (arrow,
pencil, lollipop) before and after, turn dials and clock-direction circles, route grids with a token that shows which
way it faces, shaded shapes on squared paper (whole and half squares). Money is Qatari (plain riyal notes, dirham
coins, lessons.money_svg). Every picture uses svg._svg (width, height, viewBox)."""
import math
import re
import svg
from lessons import BOX, SBOX, lines, money_svg, coins_svg, notes_svg, _note  # noqa: F401
from defs._yb38 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, pick, choices, TF, wq, Wm, calc, nc, W,  # noqa: F401
                        labeled, mc, tf_rows, F, INK, RED, YEL, GRN, BLU, SHADE)
from defs._yb24 import finish  # noqa: F401
from defs._yb38 import rect_parts, square_grid  # noqa: F401
rect_parts_ = rect_parts
from defs._yb19 import shop, named_rows, col_sum, bar2  # noqa: F401

LINE = "#9aa7b4"
TOK = "#2f6fd1"
ANG = {"up": 0, "right": 90, "down": 180, "left": 270}


def T(x, y, t, fs=26, w="700", fill=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


def _inner(s):
    return re.sub(r'^<svg[^>]*>|</svg>$', '', s.strip())


def _size(s):
    m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', s)
    return float(m.group(1)), float(m.group(2))


def row_of(pics, gap=30):
    """pictures side by side, bottoms lined up."""
    sizes = [_size(p) for p in pics]
    H = max(h for _, h in sizes)
    b, x = "", 4
    for p, (w, h) in zip(pics, sizes):
        b += f'<g transform="translate({x:.1f},{H-h:.1f})">{_inner(p)}</g>'
        x += w + gap
    return svg._svg(x - gap + 4, H + 4, b)


# ---------------------------------------------------------------- turning objects
def _shape(kind, s):
    """an object pointing UP, centered on (0, 0), about s tall."""
    h = s / 2
    if kind == "arrow":
        return (f'<polygon points="0,{-h} {h*0.62},{-h*0.12} {h*0.22},{-h*0.12} {h*0.22},{h} {-h*0.22},{h} {-h*0.22},{-h*0.12} {-h*0.62},{-h*0.12}" '
                f'fill="{RED}" stroke="{INK}" stroke-width="3" stroke-linejoin="round" data-cell="0"/>')
    if kind == "pencil":
        return (f'<rect x="{-h*0.17}" y="{-h*0.55}" width="{h*0.34}" height="{h*1.45}" fill="{YEL}" stroke="{INK}" stroke-width="3" data-cell="0"/>'
                f'<rect x="{-h*0.17}" y="{h*0.78}" width="{h*0.34}" height="{h*0.2}" fill="#f4a3b8" stroke="{INK}" stroke-width="3" data-cell="0"/>'
                f'<polygon points="{-h*0.17},{-h*0.55} {h*0.17},{-h*0.55} 0,{-h}" fill="#f2d2a2" stroke="{INK}" stroke-width="3" stroke-linejoin="round" data-cell="0"/>'
                f'<polygon points="{-h*0.06},{-h*0.84} {h*0.06},{-h*0.84} 0,{-h}" fill="{INK}"/>')
    if kind == "lollipop":
        r = h * 0.42
        return (f'<rect x="{-h*0.06}" y="{-h+2*r-4}" width="{h*0.12}" height="{h*2-2*r+4}" fill="#eee" stroke="{INK}" stroke-width="2.5" data-cell="0"/>'
                f'<circle cx="0" cy="{-h+r}" r="{r}" fill="#f47c9a" stroke="{INK}" stroke-width="3" data-cell="0"/>'
                f'<circle cx="0" cy="{-h+r}" r="{r*0.55}" fill="none" stroke="white" stroke-width="4"/>')
    if kind == "car":   # a car seen from above, the front at the top
        return (f'<rect x="{-h*0.42}" y="{-h*0.9}" width="{h*0.84}" height="{h*1.8}" rx="{h*0.3}" fill="{BLU}" stroke="{INK}" stroke-width="3" data-cell="0"/>'
                f'<rect x="{-h*0.3}" y="{-h*0.55}" width="{h*0.6}" height="{h*0.35}" rx="6" fill="#d8ecff" stroke="{INK}" stroke-width="2" data-cell="0"/>'
                f'<circle cx="{-h*0.22}" cy="{-h*0.82}" r="{h*0.08}" fill="{YEL}"/><circle cx="{h*0.22}" cy="{-h*0.82}" r="{h*0.08}" fill="{YEL}"/>')
    raise ValueError(kind)


def turned(kind, facing, s=110, box=None, label=None, fs=24):
    """one object in a square, pointing up / right / down / left (or an angle in degrees, 0 = up, clockwise)."""
    a = ANG.get(facing, facing) if not isinstance(facing, (int, float)) else facing
    B = box or s + 20
    c = B / 2
    b = f'<g transform="translate({c},{c}) rotate({a})">{_shape(kind, s)}</g>'
    if label:
        b += T(c, B + fs + 2, label, fs)
    return svg._svg(B, B + (fs + 10 if label else 0), b)


def frame_box(s=130, label=None, fs=24):
    """an empty square frame to draw the object in."""
    b = f'<rect x="3" y="3" width="{s-6}" height="{s-6}" rx="8" fill="white" stroke="{INK}" stroke-width="2.5" stroke-dasharray="8 6"/>'
    if label: b += T(s / 2, s + fs + 2, label, fs)
    return svg._svg(s, s + (fs + 10 if label else 0), b)


def turn_arrow(cw=True, r=34, col="#e07a1f"):
    """a curved arrow that goes clockwise (cw) or counterclockwise, about 3/4 of a circle."""
    sx, sy = 0, -r
    ex, ey = (-r, 0) if cw else (r, 0)
    sweep = 1 if cw else 0
    # arrowhead at the end, pointing along the motion
    if cw:
        hd = f'{ex-9},{ey-2} {ex+9},{ey-2} {ex},{ey-16}'
    else:
        hd = f'{ex-9},{ey-2} {ex+9},{ey-2} {ex},{ey-16}'
    return (f'<path d="M{sx},{sy} A{r},{r} 0 1 {sweep} {ex},{ey}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round"/>'
            f'<polygon points="{hd}" fill="{col}"/>')


def dir_sym(cw=True, r=34, label=True, fs=22):
    """the clockwise / counterclockwise symbol with its word under it."""
    W_ = (190 if not cw else 130) if label else 2 * r + 30
    b = f'<g transform="translate({W_/2},{r+14})">{turn_arrow(cw, r)}</g>'
    if label: b += T(W_ / 2, 2 * r + 30 + fs, "clockwise" if cw else "counterclockwise", fs)
    return svg._svg(W_, 2 * r + (40 + fs if label else 28), b)


def before_after(kind, before, after, cw=None, s=110, write=False, fs=26):
    """Before and After squares; after=None draws an empty dashed square to draw in. cw=True / False puts the
    turn direction symbol between them."""
    B = s + 24
    a = turned(kind, before, s, B, "Before", fs)
    c = frame_box(B, "After", fs) if after is None else turned(kind, after, s, B, "After", fs)
    mid = []
    if cw is not None:
        mid = [dir_sym(cw, 30, True, 20)]
    out = row_of([a, *mid, c], gap=24)
    return W(out) if after is None or write else nc(out)


def turn_dial(quarters, cw=True, r=70, fs=24, label=None):
    """how far round: a circle with the start line up, the turned part shaded (quarters of a full turn) and an arrow
    along the edge in the turn direction."""
    cx = cy = r + 16
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="{INK}" stroke-width="3" data-cell="0"/>'
    if quarters >= 4:
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffd98a" stroke="{INK}" stroke-width="3" data-cell="0"/>'
    elif quarters > 0:
        ang = quarters * 90 * (1 if cw else -1)
        ex, ey = cx + r * math.sin(math.radians(ang)), cy - r * math.cos(math.radians(ang))
        large = 1 if quarters > 2 else 0
        sweep = 1 if cw else 0
        b += (f'<path d="M{cx},{cy} L{cx},{cy-r} A{r},{r} 0 {large} {sweep} {ex:.1f},{ey:.1f} Z" fill="#ffd98a" stroke="{INK}" stroke-width="2.5" data-cell="0"/>')
        b += f'<line x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{INK}" stroke-width="4"/>'
    for q in range(4):
        a = math.radians(q * 90)
        b += f'<line x1="{cx+(r-10)*math.sin(a):.1f}" y1="{cy-(r-10)*math.cos(a):.1f}" x2="{cx+r*math.sin(a):.1f}" y2="{cy-r*math.cos(a):.1f}" stroke="{INK}" stroke-width="3"/>'
    b += f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-r}" stroke="{INK}" stroke-width="4"/><circle cx="{cx}" cy="{cy}" r="6" fill="{INK}" data-cell="0"/>'
    H = 2 * r + 32
    if label:
        b += T(cx, H + fs, label, fs)
        H += fs + 10
    return nc(svg._svg(2 * r + 32, H, b))


def clock_dir(cw=True, r=78, fs=26, label=True):
    """a clock face (12, 3, 6, 9) with a big curved arrow going clockwise or counterclockwise around it."""
    cx, cy = r + 30, r + 30
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="{INK}" stroke-width="4" data-cell="0"/>'
    for n, a in ((12, 0), (3, 90), (6, 180), (9, 270)):
        t = math.radians(a)
        b += T(cx + (r - 24) * math.sin(t), cy - (r - 24) * math.cos(t) + fs * 0.36, n, fs)
    b += f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-r*0.55}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    b += f'<line x1="{cx}" y1="{cy}" x2="{cx+r*0.35}" y2="{cy}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    R = r + 16
    if cw:
        b += (f'<path d="M{cx-R*0.5:.1f},{cy-R*0.87:.1f} A{R},{R} 0 0 1 {cx+R*0.87:.1f},{cy-R*0.5:.1f}" fill="none" stroke="#e07a1f" stroke-width="7" stroke-linecap="round"/>'
              f'<polygon points="{cx+R*0.87-10:.1f},{cy-R*0.5-4:.1f} {cx+R*0.87+12:.1f},{cy-R*0.5-6:.1f} {cx+R*0.87+2:.1f},{cy-R*0.5+14:.1f}" fill="#e07a1f"/>')
    else:
        b += (f'<path d="M{cx+R*0.5:.1f},{cy-R*0.87:.1f} A{R},{R} 0 0 0 {cx-R*0.87:.1f},{cy-R*0.5:.1f}" fill="none" stroke="#e07a1f" stroke-width="7" stroke-linecap="round"/>'
              f'<polygon points="{cx-R*0.87+10:.1f},{cy-R*0.5-4:.1f} {cx-R*0.87-12:.1f},{cy-R*0.5-6:.1f} {cx-R*0.87-2:.1f},{cy-R*0.5+14:.1f}" fill="#e07a1f"/>')
    H = 2 * r + 60
    Wd = 2 * r + 60
    if label:
        Wd = max(Wd, int(fs * (5.4 if cw else 9.6)))
        b = f'<g transform="translate({(Wd - 2 * r - 60) / 2:.1f},0)">{b}</g>'
        b += T(Wd / 2, H + fs, "clockwise" if cw else "counterclockwise", fs)
        H += fs + 10
    return nc(svg._svg(Wd, H, b))


# ---------------------------------------------------------------- route grids
def _place(kind, cx, cy, s):
    h = s / 2
    if kind == "house":
        return (f'<rect x="{cx-h*0.6}" y="{cy-h*0.1}" width="{h*1.2}" height="{h*0.8}" fill="#f2c9a0" stroke="{INK}" stroke-width="2.5" data-cell="0"/>'
                f'<polygon points="{cx-h*0.8},{cy-h*0.05} {cx},{cy-h*0.8} {cx+h*0.8},{cy-h*0.05}" fill="{RED}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
                f'<rect x="{cx-h*0.15}" y="{cy+h*0.3}" width="{h*0.3}" height="{h*0.4}" fill="#7a4a2a" data-cell="0"/>')
    if kind == "tree":
        return (f'<rect x="{cx-h*0.12}" y="{cy+h*0.1}" width="{h*0.24}" height="{h*0.65}" fill="#7a4a2a" data-cell="0"/>'
                f'<circle cx="{cx}" cy="{cy-h*0.2}" r="{h*0.55}" fill="{GRN}" stroke="{INK}" stroke-width="2.5" data-cell="0"/>')
    if kind == "school":
        return (f'<rect x="{cx-h*0.75}" y="{cy-h*0.35}" width="{h*1.5}" height="{h*1.05}" fill="#cfe3f7" stroke="{INK}" stroke-width="2.5" data-cell="0"/>'
                f'<polygon points="{cx-h*0.85},{cy-h*0.3} {cx},{cy-h*0.85} {cx+h*0.85},{cy-h*0.3}" fill="{BLU}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
                f'<rect x="{cx-h*0.15}" y="{cy+h*0.25}" width="{h*0.3}" height="{h*0.45}" fill="#7a4a2a" data-cell="0"/>')
    if kind == "star":
        pts = " ".join(f'{cx + (h*0.75 if i % 2 == 0 else h*0.32) * math.sin(math.radians(i*36)):.1f},{cy - (h*0.75 if i % 2 == 0 else h*0.32) * math.cos(math.radians(i*36)):.1f}' for i in range(10))
        return f'<polygon points="{pts}" fill="{YEL}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round" data-cell="0"/>'
    if kind == "flag":
        return (f'<line x1="{cx-h*0.4}" y1="{cy-h*0.75}" x2="{cx-h*0.4}" y2="{cy+h*0.75}" stroke="{INK}" stroke-width="4"/>'
                f'<polygon points="{cx-h*0.4},{cy-h*0.75} {cx+h*0.6},{cy-h*0.45} {cx-h*0.4},{cy-h*0.15}" fill="{RED}" stroke="{INK}" stroke-width="2"/>')
    if kind == "ball":
        return f'<circle cx="{cx}" cy="{cy}" r="{h*0.5}" fill="#f6a623" stroke="{INK}" stroke-width="2.5" data-cell="0"/>'
    if kind == "apple":
        return (f'<circle cx="{cx}" cy="{cy+h*0.08}" r="{h*0.5}" fill="{RED}" stroke="{INK}" stroke-width="2.5" data-cell="0"/>'
                f'<line x1="{cx}" y1="{cy-h*0.42}" x2="{cx+h*0.12}" y2="{cy-h*0.7}" stroke="#7a4a2a" stroke-width="4"/>')
    raise ValueError(kind)


def token(cx, cy, s, facing, col=TOK):
    """the moving token: a round counter with a white arrow showing which way it faces."""
    a = ANG.get(facing, facing) if isinstance(facing, str) else facing
    h = s / 2
    return (f'<circle cx="{cx}" cy="{cy}" r="{h*0.78}" fill="{col}" stroke="{INK}" stroke-width="2.5" data-cell="0"/>'
            f'<g transform="translate({cx},{cy}) rotate({a})"><polygon points="0,{-h*0.6} {h*0.42},{-h*0.02} {h*0.15},{-h*0.02} {h*0.15},{h*0.5} {-h*0.15},{h*0.5} {-h*0.15},{-h*0.02} {-h*0.42},{-h*0.02}" fill="white"/></g>')


def route(cols, rows, tok=None, path=None, places=None, s=60, write=False, end_tok=None, letters=False, fs=22):
    """a grid of squares. tok = (col, row, facing) the start token (col 0 = left, row 0 = top). path = the cells it
    moves through in order (drawn as a thick orange line with an arrowhead). places = {(col, row): 'house'}.
    end_tok = (col, row, facing) a pale token at the end. write=True marks it as a grid students draw on."""
    x0, y0 = 6, 6
    b = ""
    for r in range(rows):
        for c in range(cols):
            b += f'<rect x="{x0+c*s}" y="{y0+r*s}" width="{s}" height="{s}" fill="white" stroke="{LINE}" stroke-width="2"{"" if write else " data-cell=\"0\""}/>'
    b += f'<rect x="{x0}" y="{y0}" width="{cols*s}" height="{rows*s}" fill="none" stroke="{INK}" stroke-width="3" data-cell="0"/>'
    ctr = lambda c, r: (x0 + c * s + s / 2, y0 + r * s + s / 2)
    for (c, r), k in (places or {}).items():
        b += _place(k, *ctr(c, r), s * 0.9)
    if path and tok:
        pts = [ctr(tok[0], tok[1])] + [ctr(c, r) for c, r in path]
        d = " ".join(f'{x:.1f},{y:.1f}' for x, y in pts)
        b += f'<polyline points="{d}" fill="none" stroke="#e07a1f" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" opacity="0.9"/>'
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        ang = math.degrees(math.atan2(x2 - x1, y1 - y2))
        b += f'<g transform="translate({x2:.1f},{y2:.1f}) rotate({ang:.0f})"><polygon points="0,-16 13,6 -13,6" fill="#e07a1f"/></g>'
    if end_tok:
        b += token(*ctr(end_tok[0], end_tok[1]), s, end_tok[2], col="#9ec3f0")
    if tok:
        b += token(*ctr(tok[0], tok[1]), s, tok[2])
    out = svg._svg(cols * s + 12, rows * s + 12, b)
    return W(out) if write else out


def facing_row(dirs, s=90, labels=True, fs=26):
    """tokens in a row, each facing a way, with A B C under them."""
    pics = [svg._svg(s + 10, s + 10, token(s / 2 + 5, s / 2 + 5, s, d)) for d in dirs]
    return nc(labeled(pics, gap=26, fs=fs)) if labels else nc(row_of(pics, 26))


# ---------------------------------------------------------------- area on squared paper
def area(cols, rows, cells=(), halves=None, s=40, shade="#9ecbe8", write=False, nums=None, fs=18, unit=False):
    """squared paper (cols x rows) with whole squares `cells` [(col, row), ...] shaded and half squares
    `halves` {(col, row): 'tl' | 'tr' | 'bl' | 'br'} (the shaded triangle is in that corner). nums: {(c, r): n} small
    numbers in squares (counting marks). write=True: students shade or mark on it."""
    x0 = y0 = 4
    b = ""
    for r in range(rows):
        for c in range(cols):
            b += f'<rect x="{x0+c*s}" y="{y0+r*s}" width="{s}" height="{s}" fill="white" stroke="{LINE}" stroke-width="1.5"{"" if write else " data-cell=\"0\""}/>'
    for c, r in cells:
        b += f'<rect x="{x0+c*s}" y="{y0+r*s}" width="{s}" height="{s}" fill="{shade}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    for (c, r), k in (halves or {}).items():
        X, Y = x0 + c * s, y0 + r * s
        P = {"tl": f'{X},{Y} {X+s},{Y} {X},{Y+s}', "tr": f'{X},{Y} {X+s},{Y} {X+s},{Y+s}',
             "bl": f'{X},{Y} {X},{Y+s} {X+s},{Y+s}', "br": f'{X+s},{Y} {X+s},{Y+s} {X},{Y+s}'}[k]
        b += f'<polygon points="{P}" fill="{shade}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    for (c, r), n in (nums or {}).items():
        b += T(x0 + c * s + s / 2, y0 + r * s + s / 2 + fs * 0.36, n, fs, "700")
    out = svg._svg(cols * s + 8, rows * s + 8, b)
    return W(out) if write else out


def rect_cells(c0, r0, w, h):
    return [(c0 + i, r0 + j) for j in range(h) for i in range(w)]


def unit_sq(s=40, fs=22, text="= 1 square"):
    """'This is 1 square.' key: one shaded square with the words beside it."""
    b = (f'<rect x="4" y="4" width="{s}" height="{s}" fill="#9ecbe8" stroke="{INK}" stroke-width="2" data-cell="0"/>'
         + T(s + 16, 4 + s / 2 + fs * 0.36, text, fs, "700", anchor="start"))
    return svg._svg(s + 16 + fs * 0.6 * len(text), s + 8, b)


def upright(kind, s=150, w=None):
    """one object pointing up in a narrow box (tall pictures fill a cell better)."""
    w = w or s * 0.6
    return nc(svg._svg(w, s + 10, f'<g transform="translate({w/2},{s/2+5})">{_shape(kind, s)}</g>'))
