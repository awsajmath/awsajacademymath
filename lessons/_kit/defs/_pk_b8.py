"""Shared drawings for the PK4 (WRM Reception) lessons of weeks 30 to 33 (batch 8): Summer Block 3 (select, rotate,
manipulate, explain, compose, decompose, copy shape pictures, find 2-D shapes within 3-D shapes) and Summer Block 4
(explore sharing, sharing, explore grouping).
Not a lesson (name starts with _). Big, simple, uncluttered pictures for 4-year-olds (SPED / ELL). All drawn here."""
import math
import svg
from lessons import _gd
from defs._w07_k import _place, _size, _w
from defs._pk_a import lettered, pkpic, frame, side, stack, caption, numcard, line_of, INK, BLU, RED, YEL, GRN, PUR, ORG, K, _F

V = lambda s: f'<div class="vis">{s}</div>'
H3 = math.sqrt(3) / 2
SW = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round"'
# pattern-block colors (the real set): triangle green, square orange, hexagon yellow, trapezoid red, rhombus blue
C_TRI, C_SQ, C_HEX, C_TRAP, C_RHO, C_THIN = "#4caf50", "#f28c28", "#f2c300", "#e8524a", "#4f7fd9", "#e9d9a6"
C_CIR, C_RECT, C_PINK, C_TEAL = "#f2c300", "#3fae5a", "#e85d9a", "#2bb3a6"
GAPFILL = "#f4f6f8"


# ---------- flat shapes built from points ----------
def _rot(pts, deg, cx=None, cy=None):
    if not deg: return pts
    if cx is None:
        cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
    t = math.radians(deg)
    return [(cx + (x - cx) * math.cos(t) - (y - cy) * math.sin(t), cy + (x - cx) * math.sin(t) + (y - cy) * math.cos(t)) for x, y in pts]


def tri_up(x, y): return [(x, y), (x + 1, y), (x + 0.5, y - H3)]
def tri_dn(x, y): return [(x, y), (x + 1, y), (x + 0.5, y + H3)]
def trap(x, y): return [(x, y), (x + 2, y), (x + 1.5, y - H3), (x + 0.5, y - H3)]
def trap_dn(x, y): return [(x, y), (x + 2, y), (x + 1.5, y + H3), (x + 0.5, y + H3)]
def rho(x, y): return [(x, y), (x + 1, y), (x + 1.5, y - H3), (x + 0.5, y - H3)]
def hexa(cx, cy, r=1): return [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(0, 360, 60)]
def rect(x, y, w, h): return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
def poly_n(cx, cy, r, n, start=-90): return [(cx + r * math.cos(math.radians(start + i * 360 / n)), cy + r * math.sin(math.radians(start + i * 360 / n))) for i in range(n)]


def P(pts, col=C_TRI, rot=0, kind="fill"):
    """one piece: kind fill (colored), line (white with a black edge: a template to fill), gap (dashed: a space), ghost."""
    return ("poly", _rot(pts, rot), col, kind)


def C(cx, cy, r, col=C_CIR, kind="fill"):
    return ("circle", (cx, cy, r), col, kind)


def draw(items, u=60, pad=8, write=False, sw=3):
    """draw pieces (in units) at scale u; the picture is cropped to its pieces."""
    xs, ys = [], []
    for t, g, c, k in items:
        if t == "poly":
            xs += [p[0] for p in g]; ys += [p[1] for p in g]
        else:
            xs += [g[0] - g[2], g[0] + g[2]]; ys += [g[1] - g[2], g[1] + g[2]]
    x0, y0 = min(xs), min(ys)
    W, H = (max(xs) - x0) * u + 2 * pad, (max(ys) - y0) * u + 2 * pad
    X = lambda x: pad + (x - x0) * u
    Y = lambda y: pad + (y - y0) * u
    body = ""
    for t, g, c, k in items:
        if k == "fill": st = f'fill="{c}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"'
        elif k == "line": st = f'fill="white" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"'
        elif k == "ghost": st = f'fill="none" stroke="#9aa3ad" stroke-width="{sw*0.8}" stroke-dasharray="7 6" stroke-linejoin="round"'
        else: st = f'fill="{GAPFILL}" stroke="{INK}" stroke-width="{sw}" stroke-dasharray="9 7" stroke-linejoin="round"'
        if t == "poly":
            body += f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in g)}" {st}/>'
        else:
            body += f'<circle cx="{X(g[0]):.1f}" cy="{Y(g[1]):.1f}" r="{g[2]*u:.1f}" {st}/>'
    out = svg._svg(round(W, 1), round(H, 1), body)
    return _w(out) if write else out


# named single shapes (for options, check rows and warm-ups)
def shp(kind, s=90, col=None, rot=0, kind2="fill"):
    """one flat shape about s across: circle, square, rect, tall, tri, rtri, hex, trap, rho, thin, oval, semi(no), para."""
    if kind == "circle":
        return draw([C(0.5, 0.5, 0.5, col or C_CIR, kind2)], u=s)
    pts = {"square": rect(0, 0, 1, 1), "rect": rect(0, 0, 1.7, 0.95), "tall": rect(0, 0, 0.62, 1.2), "long": rect(0, 0, 2.2, 0.6),
           "tri": tri_up(0, H3), "rtri": [(0, 0), (0, 1), (1, 1)], "rtri2": [(0, 1), (1, 1), (1, 0)], "hex": hexa(0, 0, 0.55),
           "trap": [(p[0] / 2, p[1] / 2) for p in trap(0, H3)], "rho": [(p[0] / 1.5, p[1] / 1.5) for p in rho(0, H3)],
           "para": [(0.4, 0), (1.5, 0), (1.1, 0.75), (0, 0.75)], "para2": [(0, 0), (1.1, 0), (1.5, 0.75), (0.4, 0.75)],
           "pent": poly_n(0, 0, 0.55, 5)}[kind]
    cols = {"square": C_SQ, "rect": C_RECT, "tall": C_RECT, "long": C_RECT, "tri": C_TRI, "rtri": C_PINK, "rtri2": C_PINK, "hex": C_HEX,
            "trap": C_TRAP, "rho": C_RHO, "para": C_TEAL, "para2": C_TEAL, "pent": PUR}
    return draw([P(pts, col or cols[kind], rot, kind2)], u=s)


def opts(*svgs, gap=24, pad=10, write=True):
    """pictures side by side, each in its own card (to circle one)."""
    out = lettered(*[frame(s, pad=pad) for s in svgs], gap=gap)
    return _w(out) if write else out


def grid2(svgs, per=2, gap=24, pad=10, write=True):
    """cards in rows of `per` (squarer than one long row)."""
    rows = [side(*[frame(s, pad=pad) for s in svgs[i:i + per]], gap=gap) for i in range(0, len(svgs), per)]
    out = stack(*rows, gap=gap)
    return _w(out) if write else out


def arrow(w=70, h=40):
    return svg._svg(w, h, f'<line x1="4" y1="{h/2}" x2="{w-16}" y2="{h/2}" stroke="{INK}" stroke-width="5"/>'
                          f'<polygon points="{w-20},{h/2-12} {w-2},{h/2} {w-20},{h/2+12}" fill="{INK}"/>')


def turn_arrow(s=60):
    """a curved arrow: turn it."""
    r = s * 0.28                     # 0.36 put the arrowhead above the picture (cut)
    return svg._svg(s, s, f'<path d="M{s/2+r},{s/2} A{r},{r} 0 1 1 {s/2},{s/2-r}" fill="none" stroke="{INK}" stroke-width="5"/>'
                          f'<polygon points="{s/2-2},{s/2-r-12} {s/2+14},{s/2-r} {s/2-2},{s/2-r+12}" fill="{INK}"/>')


def thumbs(s=90):
    """a yes card (green check) and a no card (red cross), to circle one."""
    def one(up):
        c = "#3f9b3a" if up else "#d33"
        m = s / 2 + 4
        b = f'<circle cx="{m}" cy="{m}" r="{s/2}" fill="white" stroke="{c}" stroke-width="6"/>'
        if up:
            b += f'<polyline points="{m-s*0.24},{m+s*0.02} {m-s*0.05},{m+s*0.2} {m+s*0.26},{m-s*0.2}" fill="none" stroke="{c}" stroke-width="{s*0.1}" stroke-linecap="round" stroke-linejoin="round"/>'
        else:
            b += (f'<line x1="{m-s*0.2}" y1="{m-s*0.2}" x2="{m+s*0.2}" y2="{m+s*0.2}" stroke="{c}" stroke-width="{s*0.1}" stroke-linecap="round"/>'
                  f'<line x1="{m+s*0.2}" y1="{m-s*0.2}" x2="{m-s*0.2}" y2="{m+s*0.2}" stroke="{c}" stroke-width="{s*0.1}" stroke-linecap="round"/>')
        return svg._svg(s + 8, s + 8, b)
    return side(caption(one(True), "yes", fs=28), caption(one(False), "no", fs=28), gap=50, write=True)


def drawbox(w=260, h=180, write=True):
    out = svg._svg(w + 8, h + 8, f'<rect x="4" y="4" width="{w}" height="{h}" rx="14" fill="white" stroke="{INK}" stroke-width="2.6" stroke-dasharray="10 6"/>')
    return _w(out) if write else out


def numcards(nums, w=78, h=92, fs=62, gap=26, write=True):
    out = side(*[numcard(n, w=w, h=h, fs=fs) for n in nums], gap=gap)
    return _w(out) if write else out


def scissors(s=60):
    """a small pair of scissors (cut here)."""
    return (f'<circle cx="{s*0.18}" cy="{s*0.3}" r="{s*0.13}" fill="none" stroke="{PUR}" stroke-width="4"/>'
            f'<circle cx="{s*0.18}" cy="{s*0.72}" r="{s*0.13}" fill="none" stroke="{PUR}" stroke-width="4"/>'
            f'<line x1="{s*0.28}" y1="{s*0.38}" x2="{s*0.95}" y2="{s*0.62}" stroke="#777" stroke-width="5" stroke-linecap="round"/>'
            f'<line x1="{s*0.28}" y1="{s*0.64}" x2="{s*0.95}" y2="{s*0.4}" stroke="#777" stroke-width="5" stroke-linecap="round"/>')


def cut(kind="rect_diag", u=150, col="#9b6bd6", sc=True):
    """a paper shape with a dashed cut line (and scissors at the end of the line)."""
    if kind == "rect_diag":
        pts, ln = rect(0, 0, 1.7, 1), ((0, 0), (1.7, 1))
    elif kind == "rect_diag2":
        pts, ln = rect(0, 0, 1.7, 1), ((0, 1), (1.7, 0))
    elif kind == "sq_diag":
        pts, ln = rect(0, 0, 1, 1), ((0, 0), (1, 1))
    elif kind == "sq_v":
        pts, ln = rect(0, 0, 1, 1), ((0.5, 0), (0.5, 1))
    elif kind == "sq_h":
        pts, ln = rect(0, 0, 1, 1), ((0, 0.5), (1, 0.5))
    elif kind == "rect_v":
        pts, ln = rect(0, 0, 1.7, 1), ((0.85, 0), (0.85, 1))
    else:   # tri: a triangle cut from the top down the middle
        pts, ln = tri_up(0, H3), ((0.5, 0), (0.5, H3))
    pad = 10
    W = max(p[0] for p in pts) * u + 2 * pad + (50 if sc else 0)
    Hh = max(p[1] for p in pts) * u + 2 * pad
    body = f'<polygon points="{" ".join(f"{pad+x*u:.1f},{pad+y*u:.1f}" for x, y in pts)}" fill="{col}" {SW}/>'
    (a, b), (c, d) = ln
    body += f'<line x1="{pad+a*u:.1f}" y1="{pad+b*u:.1f}" x2="{pad+c*u:.1f}" y2="{pad+d*u:.1f}" stroke="{INK}" stroke-width="3.5" stroke-dasharray="11 8"/>'
    if sc:
        body += f'<g transform="translate({pad+c*u-6:.1f},{pad+d*u-24:.1f})">{scissors(48)}</g>'
    return svg._svg(round(W), round(Hh + (10 if sc else 0)), body)


def pieces(kind, u=120, gap=30, col="#9b6bd6"):
    """the pieces after a cut, pulled apart: 2tri (from a rectangle), 2tri_sq, 2rect, 4sq, 2tri_small."""
    if kind == "2tri":
        a = draw([P([(0, 0), (1.7, 1), (0, 1)], col)], u=u); b = draw([P([(0, 0), (1.7, 0), (1.7, 1)], col)], u=u)
    elif kind == "2tri_sq":
        a = draw([P([(0, 0), (1, 1), (0, 1)], col)], u=u); b = draw([P([(0, 0), (1, 0), (1, 1)], col)], u=u)
    elif kind == "2rect":
        a = draw([P(rect(0, 0, 0.5, 1), col)], u=u); b = draw([P(rect(0, 0, 0.5, 1), col)], u=u)
    elif kind == "2rect_h":
        a = draw([P(rect(0, 0, 1, 0.5), col)], u=u); b = draw([P(rect(0, 0, 1, 0.5), col)], u=u)
    else:
        raise ValueError(kind)
    return side(a, b, gap=gap)


# ---------- shape pictures (dog, house, flower, rocket, boat, car, fish), each a list of pieces in square units ----------
def dog(kind="fill"):
    k = kind
    return [P(rect(0.6, 1.2, 2.6, 1.2), C_SQ, 0, k), P(rect(0.8, 2.4, 0.35, 1.2), C_RHO, 0, k), P(rect(2.65, 2.4, 0.35, 1.2), C_RHO, 0, k),
            P([(0.6, 1.2), (0.0, 0.85), (0.6, 0.55)], YEL, 0, k), C(3.2, 0.95, 0.5, C_RECT, k),
            P([(2.8, 0.55), (2.95, -0.2), (3.3, 0.45)], PUR, 0, k), P([(3.45, 0.45), (3.75, -0.2), (3.75, 0.62)], PUR, 0, k)]


def house(kind="fill", window=True, door=False, roof=True, roof_kind=None):
    k = kind
    out = [P(rect(0, 1.2, 2.2, 1.9), C_SQ if not door else "#e6b980", 0, k)]
    if roof: out.append(P([(-0.2, 1.2), (2.4, 1.2), (1.1, 0)], RED, 0, roof_kind or k))
    if window: out.append(C(0.62, 1.85, 0.3, "#7cc4f0", k))
    if door: out.append(P(rect(1.25, 2.0, 0.6, 1.1), "#7a4a24", 0, k))
    return out


def flower(kind="fill", n=6):
    k = kind
    out = [P(rect(1.42, 2.0, 0.16, 1.8), C_RECT, 0, k)]
    for i in range(n):
        a = math.radians(-90 + i * 360 / n)
        cx, cy = 1.5 + math.cos(a) * 0.95, 1.5 + math.sin(a) * 0.95
        out.append(P(_rot([(cx - 0.32, cy + 0.26), (cx + 0.32, cy + 0.26), (cx, cy - 0.3)], math.degrees(a) + 90, cx, cy), "#29a8e0", 0, k))
    out.append(C(1.5, 1.5, 0.5, PUR, k))
    return out


def rocket(kind="fill", top=True, tip_rot=0):
    k = kind
    out = [P(rect(0.5, 1.0, 1.0, 2.2), "#cfd6de", 0, k),
           P([(0.5, 2.4), (0.5, 3.2), (0.0, 3.2)], RED, 0, k), P([(1.5, 2.4), (1.5, 3.2), (2.0, 3.2)], RED, 0, k),
           C(1.0, 1.75, 0.28, "#7cc4f0", k)]
    if top: out.append(P(_rot([(0.5, 1.0), (1.5, 1.0), (1.0, 0.0)], tip_rot, 1.0, 0.66), ORG, 0, k))
    return out


def boat(kind="fill"):
    k = kind
    return [P([(0, 2.0), (3.0, 2.0), (2.5, 2.7), (0.5, 2.7)], C_TRAP, 0, k), P(rect(1.42, 0.0, 0.16, 2.0), "#7a4a24", 0, k),
            P([(1.6, 0.1), (1.6, 1.8), (2.7, 1.8)], YEL, 0, k)]


def car(kind="fill", wheels=True):
    k = kind
    out = [P(rect(0, 0.9, 3.0, 0.9), RED, 0, k), P(rect(0.6, 0.2, 1.6, 0.7), "#7cc4f0", 0, k)]
    if wheels: out += [C(0.7, 1.85, 0.36, INK if k == "fill" else "#555", k), C(2.3, 1.85, 0.36, INK if k == "fill" else "#555", k)]
    return out


def fish(kind="fill"):
    k = kind
    return [P([(0, 0.7), (1.0, 0), (2.0, 0.7), (1.0, 1.4)], C_RHO, 0, k), P([(2.0, 0.7), (2.8, 0.15), (2.8, 1.25)], ORG, 0, k),
            C(0.6, 0.6, 0.1, INK, k)]


def tree(kind="fill"):
    k = kind
    return [P(rect(0.85, 1.9, 0.5, 1.0), "#8a5a2b", 0, k), P([(0, 2.0), (2.2, 2.0), (1.1, 0)], C_RECT, 0, k)]


def pic(items, u=60, write=False):
    return draw(items, u=u, write=write)


# ---------- 3-D shapes ----------
def solid(kind, size=130, color="blue"):
    """a clean 3-D shape (cube, rectangular prism, tall, pyramid, prism, cylinder, cone, sphere), no hidden edges (PK4)."""
    from defs._g1_shapes import solid as _solid
    return _solid(kind, size=size, color=color, hidden=False)


def feely(s=150, label="?"):
    """a closed feely bag with a drawstring."""
    body = (f'<path d="M{s*0.32},{s*0.28} Q{s*0.05},{s*0.5} {s*0.12},{s*0.85} Q{s*0.5},{s*1.02} {s*0.88},{s*0.85} '
            f'Q{s*0.95},{s*0.5} {s*0.68},{s*0.28} Z" fill="#f2b632" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{s*0.32},{s*0.28} Q{s*0.5},{s*0.2} {s*0.68},{s*0.28} L{s*0.62},{s*0.12} Q{s*0.5},{s*0.06} {s*0.38},{s*0.12} Z" fill="#f2b632" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{s*0.3},{s*0.26} Q{s*0.5},{s*0.34} {s*0.7},{s*0.26}" fill="none" stroke="{RED}" stroke-width="5"/>'
            f'<text x="{s*0.5}" y="{s*0.74}" {_F} font-size="{s*0.32}" font-weight="700" fill="white" text-anchor="middle">{label}</text>')
    return svg._svg(s, s * 0.98, body)


def speech(text, w=240, fs=24, lines=None):
    """a speech bubble with short text (lines = list of lines)."""
    lines = lines or [text]
    h = 24 + len(lines) * fs * 1.25
    body = (f'<rect x="4" y="4" width="{w}" height="{h}" rx="16" fill="white" stroke="{PUR}" stroke-width="3"/>'
            f'<polygon points="30,{h+2} 22,{h+26} 54,{h+2}" fill="white" stroke="{PUR}" stroke-width="3"/>'
            f'<line x1="32" y1="{h+3.5}" x2="52" y2="{h+3.5}" stroke="white" stroke-width="4"/>')
    for i, t in enumerate(lines):
        body += f'<text x="{4+w/2}" y="{4+16+fs+i*fs*1.25}" {_F} font-size="{fs}" text-anchor="middle">{t}</text>'
    return svg._svg(w + 8, h + 30, body)


def paint_print(kind, s=110, col="#4f97dd"):
    """a paint print on paper: the flat face shape the 3-D shape leaves."""
    inner = shp(kind, s, col)
    return frame(inner, pad=14, fill="#fffdf4")


# ---------- sharing and grouping ----------
def plate(n=0, kind="cookie", s=52, w=190, h=110, col=None, per=None, dashed=False, write=False):
    """a paper plate (seen from the side, an oval) with n things on it."""
    per = per or (n if n <= 4 else (n + 1) // 2)
    rows = 1 if n <= per else 2
    w = max(w, per * s * 0.95 + 56)
    W, H = w + 8, h + 8 + (s * 0.6 if rows == 2 else 0)
    cy0 = H / 2
    body = (f'<ellipse cx="{W/2}" cy="{cy0}" rx="{w/2}" ry="{H/2-4}" fill="white" stroke="{INK}" stroke-width="2.6"'
            f'{" stroke-dasharray=\"9 6\"" if dashed else ""}/>'
            f'<ellipse cx="{W/2}" cy="{cy0}" rx="{w/2-20}" ry="{H/2-20}" fill="none" stroke="#c9ccd1" stroke-width="2"/>')
    for i in range(n):
        r, c = divmod(i, per)
        m = per if r < rows - 1 else n - per * (rows - 1)
        x = W / 2 + (c - (m - 1) / 2) * s * 0.95
        y = cy0 + (0 if rows == 1 else (r - 0.5) * s * 0.85)
        body += pkpic(kind, x, y, s * 0.88, col)
    out = svg._svg(round(W), round(H), body)
    return _w(out) if write else out


def who_plate(who, n, kind="cookie", s=52, ws=110, col=None, wcol=None, w=190):
    """a teddy (or child) with a plate in front of it holding n things."""
    p = plate(n, kind, s=s, w=w, col=col)
    t = svg._svg(ws, ws, pkpic(who, ws / 2, ws / 2, ws * 0.92, wcol))
    return stack(t, p, gap=-12)


def share_row(ns, who="teddy", kind="cookie", s=48, gap=26, ws=100, w=170, wcols=None, col=None):
    """teddies side by side, each with a plate of ns[i] things."""
    wcols = wcols or [None, "#c47a3b", "#d9a85b", "#8a5a2b"]
    return side(*[who_plate(who, n, kind, s, ws, col, wcols[i % len(wcols)], w) for i, n in enumerate(ns)], gap=gap)


def pile(n, kind="cookie", s=56, per=6, col=None):
    """the things to share, in a row (or two) above the plates."""
    per = min(per, n)
    rows = (n + per - 1) // per
    pts = [(4 + s / 2 + (i % per) * (s + 12), 4 + s / 2 + (i // per) * (s + 10)) for i in range(n)]
    return svg._svg(8 + per * (s + 12) - 12, 8 + rows * (s + 10) - 10, "".join(pkpic(kind, x, y, s, col) for x, y in pts))


def to_share(n, k, kind="cookie", who="teddy", s=52, ws=96, w=160, per=6):
    """n things on top, k teddies with empty plates below (a place to draw)."""
    return _w(stack(pile(n, kind, s, per), share_row([0] * k, who, kind, s, 22, ws, w), gap=18))


def leftover(n_each, k, extra, kind="cookie", who="teddy", s=48, ws=96, w=160):
    """k teddies each with n_each, and `extra` things on the table beside them (left over), ringed."""
    row = share_row([n_each] * k, who, kind, s, 22, ws, w)
    lo = svg._svg(s * extra + 40, s + 40, "".join(pkpic(kind, 20 + s / 2 + i * s, 20 + s / 2, s * 0.9) for i in range(extra)) +
                  f'<rect x="6" y="6" width="{s*extra+28}" height="{s+28}" rx="18" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="8 6"/>')
    return side(row, lo, gap=30)


def hoop(n=0, kind="cone", s=50, w=200, h=120, col="#e8524a", ring=None, write=False):
    """a hoop on the floor seen from above, with n things inside."""
    per = n if n <= 4 else (n + 1) // 2
    rows = 1 if n <= per else 2
    body = f'<ellipse cx="{w/2+5}" cy="{h/2+5}" rx="{w/2}" ry="{h/2}" fill="white" stroke="{ring or col}" stroke-width="8"/>'
    for i in range(n):
        r, c = divmod(i, per) if per else (0, 0)
        m = per if r < rows - 1 else n - per * (rows - 1)
        x = w / 2 + 5 + (c - (m - 1) / 2) * s
        y = h / 2 + 5 + (0 if rows == 1 else (r - 0.5) * s * 0.9)
        body += pkpic(kind, x, y, s * 0.85)
    out = svg._svg(w + 10, h + 10, body)
    return _w(out) if write else out


def _fence(x, y, w, h):
    posts = "".join(f'<rect x="{x+i*w/6:.1f}" y="{y}" width="{w*0.05:.1f}" height="{h}" rx="2" fill="#c98a4a" stroke="{INK}" stroke-width="1.4"/>' for i in range(6))
    return (f'<rect x="{x-4}" y="{y+h*0.25}" width="{w*0.9}" height="{h*0.16}" fill="#d9a066" stroke="{INK}" stroke-width="1.4"/>'
            f'<rect x="{x-4}" y="{y+h*0.62}" width="{w*0.9}" height="{h*0.16}" fill="#d9a066" stroke="{INK}" stroke-width="1.4"/>' + posts)


def field(n=0, kind="sheep", s=58, w=200, h=120, col=None, write=False):
    """a green field with a fence along the back, n animals standing in it."""
    body = (f'<ellipse cx="{w/2+4}" cy="{h*0.6+4}" rx="{w/2}" ry="{h*0.4}" fill="#bfe3a0" stroke="#5c8f3a" stroke-width="2.4"/>'
            + _fence(w * 0.12 + 4, 4, w * 0.84, h * 0.32))
    xs = [w / 2 + 4 + (i - (n - 1) / 2) * s * 0.95 for i in range(n)]
    body += "".join(pkpic(kind, x, h * 0.62 + 4, s, col) for x in xs)
    out = svg._svg(w + 8, h + 8, body)
    return _w(out) if write else out


def fields(ns, kind="sheep", s=54, w=190, h=112, per=2, gap=22, write=False):
    """several fields in rows of `per`."""
    fs = [field(n, kind, s, w, h) for n in ns]
    rows = [side(*fs[i:i + per], gap=gap) for i in range(0, len(fs), per)]
    out = stack(*rows, gap=gap)
    return _w(out) if write else out


def loops(groups, kind="duck", s=58, gap=40, col=None, loop=True, write=False):
    """things in groups, each group with a loop around it (groups = list of sizes)."""
    parts = []
    for g in groups:
        inner = svg._svg(g * (s + 8) + 8, s + 12, "".join(pkpic(kind, 8 + s / 2 + i * (s + 8), 6 + s / 2, s, col) for i in range(g)))
        if loop:
            w, h = _size(inner)
            parts.append(svg._svg(w + 24, h + 24, f'<rect x="3" y="3" width="{w+18}" height="{h+18}" rx="{(h+18)/2}" fill="none" stroke="{BLU}" stroke-width="3.5"/>' + _place(inner, 12, 12)))
        else:
            parts.append(inner)
    out = side(*parts, gap=gap)
    return _w(out) if write else out


def spread(n, kind="ball", per=4, s=64, gx=30, gy=26, col=None, write=True):
    """n things in loose rows with room between them (to draw loops around groups)."""
    rows = (n + per - 1) // per
    pts = [(10 + s / 2 + (i % per) * (s + gx), 10 + s / 2 + (i // per) * (s + gy)) for i in range(n)]
    out = svg._svg(20 + per * (s + gx) - gx, 20 + rows * (s + gy) - gy, "".join(pkpic(kind, x, y, s, col) for x, y in pts))
    return _w(out) if write else out


def pots(ns, s=46, gap=26):
    """pencil pots side by side, each with ns[i] pencils."""
    from defs._pk_a import pot
    return side(*[pot(n, s) if n else _empty_pot(s) for n in ns], gap=gap, valign="bottom")


def _empty_pot(s=46):
    W, top = s * 1.6 + 36, s * 1.0
    body = f'<path d="M4,{top} L{W-4},{top} L{W-14},{top+s*1.1} L14,{top+s*1.1} Z" fill="#c8e6a0" stroke="{INK}" stroke-width="2.4"/>'
    return svg._svg(W, top + s * 1.1 + 4, body)


# ---------- warm-up helpers ----------
def ribbon(L, col=RED, h=48):
    return svg._svg(L + 8, h + 8, f'<rect x="4" y="4" width="{L}" height="{h}" rx="{h/2}" fill="{col}" stroke="{INK}" stroke-width="2.4"/>')


def tower(n, s=34, col=RED):
    return svg._svg(s + 8, n * s + 8, "".join(f'<rect x="4" y="{4+i*s}" width="{s}" height="{s}" fill="{col}" stroke="{INK}" stroke-width="2"/>' for i in range(n)))


def tenframe(n, s=54, col=RED, extra=0):
    """a ten frame with n counters; extra = counters beside it (beyond 10)."""
    body = ""
    for i in range(10):
        r, c = divmod(i, 5)
        x, y = 4 + c * s, 4 + r * s
        body += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        if i < n: body += f'<circle cx="{x+s/2}" cy="{y+s/2}" r="{s*0.38}" fill="{col}" stroke="{INK}" stroke-width="1.6"/>'
    for j in range(extra):
        body += f'<circle cx="{4+5*s+30+s/2+j*(s*0.95)}" cy="{4+s}" r="{s*0.38}" fill="{col}" stroke="{INK}" stroke-width="1.6"/>'
    body += '<g data-cell="0"></g>'      # not a write-in grid: the sheet must not size it as number cells
    return svg._svg(8 + 5 * s + (30 + extra * s * 0.95 if extra else 0), 8 + 2 * s, body)


def domino(a, b, s=90):
    from defs._pk_a import dice_pts
    body = f'<rect x="4" y="4" width="{2*s}" height="{s}" rx="12" fill="white" stroke="{INK}" stroke-width="2.6"/>'
    body += f'<line x1="{4+s}" y1="12" x2="{4+s}" y2="{s-4}" stroke="{INK}" stroke-width="2.4"/>'
    for n, ox in ((a, 4), (b, 4 + s)):
        for x, y in dice_pts(n, ox + s / 2, 4 + s / 2, s * 0.25):
            body += f'<circle cx="{x}" cy="{y}" r="{s*0.09}" fill="{INK}"/>'
    return svg._svg(2 * s + 8, s + 8, body)


def crossed(kind, n, out, s=64, gap=16, col=None, per=None):
    """n pictures in rows of `per` (default one line), the last `out` crossed out (taken away)."""
    per = per or n
    rows = (n + per - 1) // per
    body = ""
    for i in range(n):
        r, c = divmod(i, per)
        cx, cy = 4 + s / 2 + c * (s + gap), 4 + s / 2 + r * (s + gap)
        body += pkpic(kind, cx, cy, s, col)
        if i >= n - out:
            body += (f'<line x1="{cx-s*0.45}" y1="{cy-s*0.45}" x2="{cx+s*0.45}" y2="{cy+s*0.45}" stroke="{RED}" stroke-width="5"/>'
                     f'<line x1="{cx+s*0.45}" y1="{cy-s*0.45}" x2="{cx-s*0.45}" y2="{cy+s*0.45}" stroke="{RED}" stroke-width="5"/>')
    return svg._svg(8 + min(n, per) * (s + gap) - gap, 8 + rows * (s + gap) - gap, body)


def W4(q, pic_, a, slide, strand, when):
    """one PK4 warm-up box (picture-led, never a bare calculation)."""
    return dict(q=f'{q}{V(pic_)}', a=a, slide=slide, strand=strand, when=when, calc=False)


def attach(L, **notes):
    """put the Guide D notes on the problems: attach(L, prereq=[...], ido=[...], ...); counts must match."""
    for k, gs in notes.items():
        assert len(gs) == len(L[k]), (L["id"], k, len(gs), len(L[k]))
        for p, g in zip(L[k], gs):
            p["guide"] = g


def guide(one_line, dnm, model, avoid, warm, check, gate, words, tw, resources, ido_route, ido_watch, wedo, wedo_watch,
          youdo, skip, exit_items, show_call, stems, support):
    """the Guide D section dict (same headings in every PK4 lesson)."""
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    return {
        "Title": f'<h4>Lesson in one sentence</h4><p>{one_line}</p><div class="dnm"><b>Do not miss:</b> {dnm}</div>'
                 f'<h4>Key model</h4><p>{model}</p><h4>Avoid</h4><p>{avoid}</p>',
        "Warm-up": f'<h4>Warm-up</h4><p>{warm}</p>',
        "Check": f'<h4>Prerequisite check</h4><ul>{li(check)}</ul><div class="dnm"><b>Gate:</b> {gate}</div>',
        "Learn": f'<h4>Teach 3 words only</h4><ul>{li(words)}</ul><h4>Teacher words</h4><ul>{li(tw)}</ul>'
                 f'<h4>Resources</h4><p>{resources}</p>',
        "I Do": f'<h4>Teaching route</h4><ol>{li(ido_route)}</ol><h4>Watch for</h4><ul>{li(ido_watch)}</ul>',
        "We Do": f'<h4>Whole-class activities</h4><p>{wedo}</p><h4>Watch for</h4><ul>{li(wedo_watch)}</ul>',
        "You Do": f'<h4>Independent work</h4><p>{youdo}</p><h4>Skip if overloaded</h4><p>{skip}</p>',
        "Exit": f'<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul>{li(exit_items)}</ul><h4>Show call</h4><p>{show_call}</p>',
        "Sheet": f'<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do (★ and ★★) and the exit ticket. The other You Do '
                 f'problems are on the Extra Practice sheet. Learn, I Do and We Do are on the slides only.</p>'
                 f'<h4>Sentence stems</h4><p>{stems}</p><h4>Support</h4><p>{support}</p>',
    }


WARM_GUIDE = dict(intro="In this warm-up we practice 2 skills from before.",
                  steps=["Read box 1 aloud.", "Children point, then circle.", "Read box 2 aloud.", "Check the answers together."],
                  point="Warm-up is review, not new learning. Box 1 is easier. Box 2 is harder.")


# ---------- 4-box spaced warm-ups (Tim, 24 Nov: PK has 4 boxes in a 2x2 grid; boxes 1-2 easier, 3-4 harder) ----------
def track_gap(nums, gap, s=74):
    """a number track with one box empty (a ?)."""
    body = ""
    for i, n in enumerate(nums):
        x = 4 + i * s
        body += f'<rect data-cell="1" x="{x}" y="4" width="{s}" height="{s}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        t = "?" if n == gap else n
        body += f'<text x="{x+s/2}" y="{4+s*0.7}" {_F} font-size="{s*0.55}" font-weight="700" fill="{BLU if n == gap else INK}" text-anchor="middle">{t}</text>'
    return svg._svg(8 + len(nums) * s, s + 8, body)


def socks(n_pairs, odd=True, s=70):
    """socks in pairs (same color side by side) and one odd sock on its own."""
    cols = [RED, BLU, GRN, PUR]
    body, x = "", 4
    items = [(cols[i], cols[i]) for i in range(n_pairs)]
    order = []
    for a, b in items: order += [a, b]
    if odd: order.insert(2, ORG)
    for i, c in enumerate(order):
        cx = 4 + s / 2 + i * (s * 0.8)
        body += (f'<path d="M{cx-s*0.15},{8} L{cx+s*0.15},{8} L{cx+s*0.15},{s*0.7} L{cx+s*0.32},{s*0.82} Q{cx+s*0.36},{s} {cx+s*0.12},{s*0.98} '
                 f'L{cx-s*0.15},{s*0.85} Z" fill="{c}" stroke="{INK}" stroke-width="2"/>')
    return svg._svg(8 + len(order) * s * 0.8 + s * 0.3, s + 8, body)


def _warms():
    from defs._pk_a import dice, hand, balance, container, line_of
    from defs._hands import ahand
    from defs._pk_b3 import skycard
    # picture fixes (4 Dec): in the order of the words: the 3 parked cars in the parking box first, then the 2 cars
    # that come, with the arrow pointing into the box
    larrow = svg._svg(70, 40, f'<g transform="translate(70 0) scale(-1 1)">{arrow()}</g>')
    car3 = side(frame(crossed("car", 3, 0, s=70, per=2), pad=12), larrow, crossed("car", 2, 0, s=70, per=1), gap=26)
    pat = stack(side(*[shp("circle", 56, c) for c in (RED, BLU, RED, BLU, RED)], gap=12), opts(shp("circle", 60, RED), shp("circle", 60, BLU), gap=40), gap=30)
    two = lambda a, b, g=50: side(a, b, gap=g)
    w = {
        "dice4": (W4("Count the dots.", dice(4, 130), "4", "Count the dots.", "Number", "fluency"), "Touch each dot."),
        "dice5": (W4("Count the dots.", dice(5, 130), "5", "Count the dots.", "Number", "fluency"), "Touch each dot."),
        "dice6": (W4("Count the dots.", dice(6, 130), "6", "Count the dots.", "Number", "fluency"), "Touch each dot."),
        "dice3": (W4("Count the dots.", dice(3, 130), "3", "Count the dots.", "Number", "fluency"), "Touch each dot."),
        "hand3": (W4("Count the fingers.", ahand(3, 170, tone="light"), "3", "Count the fingers.", "Number", "fluency"), "Children show the same fingers."),
        "hand4": (W4("Count the fingers.", ahand(4, 170, tone="brown"), "4", "Count the fingers.", "Number", "fluency"), "Children show the same fingers."),
        "hand5": (W4("Count the fingers.", ahand(5, 170, tone="dark"), "5", "Count the fingers.", "Number", "fluency"), "Children show the same fingers."),
        "tf9": (W4("Count the counters.", tenframe(9, 56), "9", "Count the counters.", "Number", "fluency"), "Touch each counter."),
        "tf6": (W4("Count the counters.", tenframe(6, 56), "6", "Count the counters.", "Number", "fluency"), "Touch each counter."),
        "stars6": (W4("Count the stars.", crossed("star", 6, 0, s=70, gap=16, per=3), "6", "Count the stars.", "Number", "fluency"), "Touch each star."),
        "cars": (W4("3 cars are parked. 2 more come. Count the cars.", car3, "5 cars (3 and 2 more)", "3 cars are parked. 2 more come. Count the cars.", "Addition", "last week"),
                 "Count with real toy cars: 3, then 2 more."),
        "apples": (W4("4 apples. 1 more comes. Count the apples.", side(crossed("apple", 4, 0, s=70, per=2), arrow(), crossed("apple", 1, 0, s=70), gap=26), "5 apples",
                      "4 apples. 1 more comes. Count the apples.", "Addition", "last week"), "Count on with real fruit."),
        "ducks": (W4("4 ducks. 1 more comes. Count the ducks.", side(crossed("duck", 4, 0, s=66, per=2), arrow(), crossed("duck", 1, 0, s=66), gap=26), "5 ducks",
                     "4 ducks. 1 more comes. Count the ducks.", "Addition", "last month"), "Count with 5 children: 4, then 1 more."),
        "frogs": (W4("4 frogs. 2 more come. Count the frogs.", side(crossed("frog", 4, 0, s=66, per=2), arrow(), crossed("frog", 2, 0, s=66), gap=26), "6 frogs",
                     "4 frogs. 2 more come. Count the frogs.", "Addition", "last month"), "Count on with counters."),
        "balloons": (W4("5 balloons. 1 pops. Count the balloons left.", crossed("balloon", 5, 1, s=80, gap=20, per=3), "4 balloons",
                        "5 balloons. 1 pops. Count the balloons left.", "Subtraction", "last week"), "Act it out: 5 children, 1 sits down."),
        "cookies": (W4("6 cookies. 2 are eaten. Count the cookies left.", crossed("cookie", 6, 2, s=70, gap=18, per=3), "4 cookies",
                       "6 cookies. 2 are eaten. Count the cookies left.", "Subtraction", "last week"), "Cover the crossed cookies with your hand."),
        "apples7": (W4("7 apples. 3 are eaten. Count the apples left.", crossed("apple", 7, 3, s=66, gap=16, per=4), "4 apples",
                       "7 apples. 3 are eaten. Count the apples left.", "Subtraction", "last month"), "Cover the crossed apples with your hand."),
        "carsgo": (W4("5 cars. 2 drive away. Count the cars left.", crossed("car", 5, 2, s=70, gap=18, per=3), "3 cars",
                      "5 cars. 2 drive away. Count the cars left.", "Subtraction", "last month"), "Act it out with toy cars."),
        "tf12": (W4("Count the counters.", tenframe(10, 56, extra=2), "12", "Count the counters.", "Number", "last month"), "Say 10 for the full frame, then count on: 11, 12."),
        "tf13": (W4("Count the counters.", tenframe(10, 56, extra=3), "13", "Count the counters.", "Number", "last month"), "Say 10 for the full frame, then count on."),
        "tr13": (W4("Find the missing number.", track_gap([11, 12, 13, 14, 15], 13), "13", "11, 12, ?, 14, 15. Find the missing number.", "Number", "last month"), "Count along the track aloud."),
        "tr17": (W4("Find the missing number.", track_gap([15, 16, 17, 18, 19], 17), "17", "15, 16, ?, 18, 19. Find the missing number.", "Number", "last month"), "Count along the track aloud."),
        "tr20": (W4("Find the missing number.", track_gap([18, 19, 20, 21, 22], 20), "20", "18, 19, ?, 21, 22. Find the missing number.", "Number", "last month"), "Count along the track aloud."),
        "tr22": (W4("Find the missing number.", track_gap([20, 21, 22, 23, 24], 22), "22", "20, 21, ?, 23, 24. Find the missing number.", "Number", "last month"), "Count along the track aloud."),
        "pattern": (W4("Circle what comes next.", pat, "the blue circle", "Red, blue, red, blue, red. What comes next?", "Patterns", "last term"), "Say the pattern aloud together."),
        "double": (W4("Count all the dots.", domino(3, 3, 110), "6 (3 and 3: a double)", "Count all the dots.", "Number", "last term"), "Touch each dot as you count."),
        "dbl_pick": (W4("Circle the double.", grid2([domino(3, 1, 80), domino(2, 2, 80), domino(4, 1, 80)], gap=16), "the middle domino (2 and 2)",
                        "Circle the double.", "Number", "last term"), "A double has the same on both sides."),
        "bonds": (W4("Count the empty boxes.", tenframe(7, 56), "3", "Count the empty boxes.", "Number", "last term"), "Touch each empty box."),
        "longer": (W4("Circle the <b>longer</b> ribbon.", stack(ribbon(150, BLU), ribbon(260, RED), gap=40), "the red ribbon (at the bottom)", "Circle the longer ribbon.", "Length", "last term"),
                   "Lay 2 real ribbons side by side, ends together."),
        "shorter": (W4("Circle the <b>shorter</b> ribbon.", stack(ribbon(270, GRN), ribbon(140, PUR), gap=40), "the purple ribbon (at the bottom)", "Circle the shorter ribbon.", "Length", "last term"),
                    "Lay 2 real ribbons side by side, ends together."),
        "taller": (W4("Circle the <b>taller</b> tower.", side(tower(3, 44, BLU), tower(6, 44, RED), gap=80), "the red tower (on the right)", "Circle the taller tower.", "Height", "last term"),
                   "Build the towers with real cubes."),
        "shorter_t": (W4("Circle the <b>shortest</b> tower.", side(tower(5, 44, ORG), tower(2, 44, PUR), tower(6, 44, BLU), gap=60), "the purple tower (in the middle)", "Circle the shortest tower.", "Height", "last term"),
                      "Build the towers with real cubes."),
        "heavier": (W4("Circle the <b>heavier</b> one.", balance("sweet", "brick", heavy="right"), "the brick (its side is down)", "Circle the heavier one.", "Mass", "last term"),
                    "Hold a candy and a brick in your hands."),
        "lighter": (W4("Circle the <b>lighter</b> one.", balance("teddy", "feather", heavy="left"), "the feather (its side is up)", "Circle the lighter one.", "Mass", "last term"),
                    "Hold a teddy and a feather in your hands."),
        "full": (W4("Circle the <b>full</b> cup.", side(container("cup", 0.3, s=130), container("cup", 1.0, s=130), container("cup", 0.0, s=130), gap=40), "the cup in the middle",
                    "Circle the full cup.", "Capacity", "last term"), "Fill a real cup with water."),
        "empty": (W4("Circle the <b>empty</b> cup.", side(container("cup", 0.7, s=130), container("cup", 1.0, s=130), container("cup", 0.0, s=130), gap=40), "the cup on the right",
                     "Circle the empty cup.", "Capacity", "last term"), "Show a real empty cup."),
        "night": (W4("Circle the <b>night</b> picture.", opts(skycard(False, 150), skycard(True, 150), gap=40), "the dark picture (moon and stars)", "Circle the night picture.", "Time", "last term"),
                  "Talk about day and night: sun, moon."),
        "socks": (W4("Circle the sock with no partner.", socks(3), "the orange sock", "Circle the sock with no partner.", "Number", "last term"), "Match the socks in pairs with your finger."),
        "sq2": (W4("Circle the 2 squares.", opts(shp("square", 70, ORG), shp("circle", 70), shp("square", 66, BLU, rot=45), shp("tri", 76), gap=16), "the 2 squares (one is turned)",
                   "Circle the 2 squares.", "Shape", "last week"), "Turn a real square tile."),
        "cut2": (W4("Circle the 2 shapes the cut makes.", stack(cut("sq_diag", 120), opts(pieces("2tri_sq", 60, 14), pieces("2rect", 60, 14), gap=30), gap=20),
                    "the 2 triangles", "Circle the 2 shapes the cut makes.", "Shape", "last week"), "Cut a real paper square."),
        "copy": (W4("Circle the copy that is the same.", stack(frame(pic(house(), u=50), pad=8, fill="#fff7d6"), opts(pic(house(window=False), u=40), pic(house(), u=40), gap=30), gap=20),
                    "the house on the right (with the window)", "Circle the copy that is the same.", "Shape", "last week"), "Point to each shape in turn."),
        "cube": (W4("Circle the cube.", opts(solid("cylinder", 80), solid("cube", 80), solid("cone", 80), gap=16), "the cube (in the middle)", "Circle the cube.", "Shape", "last month"),
                 "Hold a real cube and a can."),
    }
    return w


SETS = {
    "select": ["dice4", "cars", "longer", "pattern"],
    "rotate": ["hand3", "balloons", "tr13", "heavier"],
    "manipulate": ["dice5", "cookies", "tf12", "pattern"],
    "compose": ["dice6", "apples", "tf13", "full"],
    "explain": ["hand4", "carsgo", "double", "taller"],
    "decompose": ["dice3", "tr17", "bonds", "night"],
    "copy": ["stars6", "ducks", "tr20", "lighter"],
    "find2d": ["tf9", "apples7", "socks", "shorter"],
    "explore_sharing": ["hand5", "sq2", "tf13", "empty"],
    "sharing": ["tf6", "cut2", "frogs", "shorter_t"],
    "grouping": ["dice4", "copy", "tr22", "dbl_pick"],
}


def set_warm(L, key):
    """4 warm-up boxes (2x2): the old 2-row `warm`, warm_domains, the guide's Warm-up section and the warm-up note."""
    W = _warms()
    items = [W[k] for k in SETS[key]]
    L["warm4"] = [w for w, _ in items]
    L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]
    L["warm_domains"] = list(dict.fromkeys(w["strand"] for w in L["warm4"]))
    rot = ", ".join(f'{w["slide"].rstrip(".?")} ({w["when"]})' for w in L["warm4"])
    L.setdefault("guide", {})["Warm-up"] = (f'<h4>Warm-up</h4><p>4 boxes, 4 minutes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. '
                                            f'Read every box aloud; children point first, then circle or say. Rotate: {rot}.</p>')
    L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
                          steps=["Read box 1 and box 2 aloud.", "Children point, then circle.", "Then box 3 and box 4.", "Check the answers together."],
                          point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
                          tier2="Read every box aloud. Help: " + " ".join(h for _, h in items))
