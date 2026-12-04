"""Shared drawings for the PK4 (WRM Reception) lessons of weeks 18 to 22: Spring Block 4 (Compare length, Explore and
Compare height, Talk about time, Order and sequence time) and Spring Block 5 (Find, Compare and Represent 9 and 10,
Conceptual subitising to 10, Composition to 10, Bonds to 10).
Not a lesson (name starts with _). Big, simple, uncluttered pictures for 4-year-olds (SPED / ELL)."""
import re
import svg
from defs._pk_a import (pkpic, one, choose, frame, side, stack, caption, numcard, numcards, line_of, grid_of, fiveframe, track,
                        balance, hand, dice, pattern, container, INK, BLU, PNK, PUR, _F)
from defs._k_addition import RED, YEL, GRN, BRN, ORG, K
from defs._w07_k import _place, _size, _w

LBLU, LGRN = "#7cc4f0", "#9ed27a"
GROUND = "#8a8f96"


def fit(s, ratio=2.5, maxw=270):
    """pad a very wide picture top and bottom so it is at most `ratio` times as wide as it is tall: the warm-up and
    check boxes scale pictures by height, and a wider picture would run past the side of its box."""
    w, h = _size(s)
    if w > ratio * h:
        H = w / ratio
        s, h = svg._svg(w, H, _place(s, 0, (H - h) / 2)), H
    if w > maxw:                       # pictures print at their own size: keep them inside a half-width box
        s = re.sub(r'width="[\d.]+" height="[\d.]+"', f'width="{maxw}" height="{h*maxw/w:.1f}"', s, count=1)
    return s


def V(s, write=False):
    """a warm-up or check picture (padded so it fits its box). The sheet treats white outlined boxes as write-in cells
    and enlarges them, so a picture children only circle or point at gets near-white cards (write=False)."""
    if not write:
        s = re.sub(r'fill="(white|#fff|#ffffff)"', 'fill="#fefefe"', s)
    return f'<div class="vis">{fit(s)}</div>'


def _lighter(col):
    return {RED: "#f6a5a5", BLU: "#9cc0f0", GRN: "#bfe6a8", YEL: "#fff0a0", PUR: "#cdb5e8", PNK: "#f8c4dc", ORG: "#ffc999"}.get(col, "#ffffff")


# ---------- length ----------
def ribbon(L, col=BLU, h=36, x=0, y=0):
    """a satin ribbon L long: light stripes, a shine line along the top and V-cut ends (svg body only)."""
    n = max(2, int(L // 46))
    lt = _lighter(col)
    body = f'<polygon points="{x},{y} {x+L},{y} {x+L-12},{y+h/2} {x+L},{y+h} {x},{y+h} {x+12},{y+h/2}" fill="{col}"/>'
    for i in range(1, n, 2):
        x0 = x + 14 + i * (L - 28) / n
        body += f'<rect x="{x0}" y="{y}" width="{(L-28)/n}" height="{h}" fill="{lt}"/>'
    body += (f'<line x1="{x+14}" y1="{y+h*0.22}" x2="{x+L-14}" y2="{y+h*0.22}" stroke="white" stroke-width="3" stroke-linecap="round" opacity=".55"/>'
             f'<line x1="{x+14}" y1="{y+h*0.8}" x2="{x+L-14}" y2="{y+h*0.8}" stroke="{INK}" stroke-width="1.2" opacity=".18"/>'
             f'<polygon points="{x},{y} {x+L},{y} {x+L-12},{y+h/2} {x+L},{y+h} {x},{y+h} {x+12},{y+h/2}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>')
    return body


def pencil(L, col=BLU, h=30, x=0, y=0):
    """a six-sided pencil lying flat, point to the right: eraser, metal band, painted body, wood cone, lead (svg body only)."""
    tip, er, band = h * 1.3, h * 0.55, h * 0.4
    xb = x + er + band
    return (f'<rect x="{x}" y="{y+1}" width="{er+4}" height="{h-2}" rx="{h*0.25}" fill="#f4a6b8" stroke="{INK}" stroke-width="2.2"/>'
            f'<rect x="{x+er}" y="{y}" width="{band}" height="{h}" fill="#c9ccd1" stroke="{INK}" stroke-width="2.2"/>'
            f'<line x1="{x+er+band*0.35}" y1="{y}" x2="{x+er+band*0.35}" y2="{y+h}" stroke="#8a8f96" stroke-width="1.4"/>'
            f'<line x1="{x+er+band*0.7}" y1="{y}" x2="{x+er+band*0.7}" y2="{y+h}" stroke="#8a8f96" stroke-width="1.4"/>'
            f'<rect x="{xb}" y="{y}" width="{L-tip-er-band}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="2.2"/>'
            f'<rect x="{xb}" y="{y+h*0.33}" width="{L-tip-er-band}" height="{h*0.34}" fill="{_lighter(col)}" opacity=".7"/>'
            f'<polygon points="{x+L-tip},{y} {x+L},{y+h/2} {x+L-tip},{y+h}" fill="#f3d9b1" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<polygon points="{x+L-tip*0.32},{y+h*0.34} {x+L},{y+h/2} {x+L-tip*0.32},{y+h*0.66}" fill="{col}"/>'
            f'<polygon points="{x+L-tip*0.32},{y+h*0.34} {x+L},{y+h/2} {x+L-tip*0.32},{y+h*0.66}" fill="none" stroke="{INK}" stroke-width="1.4"/>')


def worm(L, col=PNK, h=40, x=0, y=0):
    """a wool worm lying flat, head on the right: soft stripes, a happy face (svg body only)."""
    lt = _lighter(col)
    body = f'<rect x="{x}" y="{y}" width="{L}" height="{h}" rx="{h/2}" fill="{col}" stroke="{INK}" stroke-width="2.4"/>'
    n = max(2, int((L - h) // 34))
    for i in range(1, n + 1):
        xx = x + h * 0.25 + i * (L - h * 1.1) / (n + 1)
        body += f'<path d="M{xx},{y+5} Q{xx-6},{y+h/2} {xx},{y+h-5}" fill="none" stroke="{INK}" stroke-width="1.6" opacity=".35"/>'
    body += f'<rect x="{x+h*0.3}" y="{y+h*0.16}" width="{L-h*0.9}" height="{h*0.16}" rx="{h*0.08}" fill="{lt}" opacity=".8"/>'
    ex, ey = x + L - h * 0.42, y + h * 0.4
    body += (f'<circle cx="{ex}" cy="{ey}" r="{h*0.15}" fill="white" stroke="{INK}" stroke-width="1.4"/>'
             f'<circle cx="{ex+h*0.04}" cy="{ey}" r="{h*0.07}" fill="{INK}"/>'
             f'<path d="M{ex-h*0.18},{y+h*0.68} Q{ex},{y+h*0.82} {ex+h*0.16},{y+h*0.66}" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>'
             f'<circle cx="{ex-h*0.26}" cy="{y+h*0.62}" r="{h*0.07}" fill="#f28aa0" opacity=".7"/>')
    return body


def lengths(items, gap=34, start=True, W=None, write=False):
    """things lying flat one under another. items: (kind, length, color, dx) with kind ribbon / pencil / worm.
    start=True draws a dashed start line at the left ends (dx 0 = lined up)."""
    draw = {"ribbon": ribbon, "pencil": pencil, "worm": worm}
    hs = {"ribbon": 36, "pencil": 30, "worm": 40}
    x0 = 24 if start else 6
    W = W or max(x0 + it[3] + it[1] for it in items) + 10
    body, y = "", 18
    for kind, L, col, dx in items:
        body += draw[kind](L, col, x=x0 + dx, y=y)
        y += hs[kind] + gap
    H = y - gap + 18
    if start:
        body = f'<line x1="{x0}" y1="4" x2="{x0}" y2="{H-4}" stroke="{GROUND}" stroke-width="3" stroke-dasharray="8 6"/>' + body
    out = svg._svg(W, H, body)
    return _w(out) if write else out


def cube_row(n, s=40, col=GRN):
    """n cubes in a row (a cube train for measuring)."""
    body = "".join(f'<rect x="{4+i*s}" y="4" width="{s}" height="{s}" fill="{col}" {K}/>' for i in range(n))
    return svg._svg(n * s + 8, s + 8, body)


def measured(kind, L_cubes, col, s=40, ccol=GRN):
    """an object lying flat with its cube train under it (lined up at the left)."""
    draw = {"ribbon": ribbon, "pencil": pencil, "worm": worm}
    body = draw[kind](L_cubes * s, col, x=4, y=4)
    body += "".join(f'<rect x="{4+i*s}" y="{60}" width="{s}" height="{s}" fill="{ccol}" {K}/>' for i in range(L_cubes))
    return svg._svg(L_cubes * s + 8, 60 + s + 6, body)


# ---------- height ----------
def _dark(col):
    return {RED: "#b83232", BLU: "#1f4f9c", GRN: "#2e7a2a", YEL: "#c9a400", PUR: "#563487", PNK: "#b8406f", ORG: "#c2610e",
            LBLU: "#3f8fc0", "#c9ccd1": "#8a8f96"}.get(col, "#666")


def _cube(x, y, s, col, stud=True):
    """one multilink cube seen from the front: face, a darker right edge, a stud on top."""
    d = s * 0.14
    out = (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
           f'<rect x="{x+s-d}" y="{y+1}" width="{d-1}" height="{s-2}" fill="{_dark(col)}" opacity=".55"/>'
           f'<rect x="{x+s*0.2}" y="{y+s*0.2}" width="{s*0.5}" height="{s*0.5}" rx="{s*0.08}" fill="none" stroke="{_dark(col)}" stroke-width="1.6" opacity=".6"/>')
    if stud:
        out += f'<rect x="{x+s*0.3}" y="{y-s*0.13}" width="{s*0.4}" height="{s*0.13}" rx="{s*0.04}" fill="{col}" stroke="{INK}" stroke-width="1.6"/>'
    return out


def _tower_body(n, col, x, base, s):
    """a tower of n multilink cubes standing on base (only the top cube shows its stud)."""
    return "".join(_cube(x, base - (j + 1) * s, s, col, stud=(j == n - 1)) for j in range(n))


SKIN = ["#e9b98f", "#c68b5e", "#8d5a3b", "#f1c9a5"]


def _kid(cx, base, h, shirt=BLU, hair=BRN, skirt=False, skin=None, style=None):
    """a child standing on the ground, feet at base, h tall. style: "short", "long", "scarf" (a headscarf), "curly"."""
    skin = skin or SKIN[0]
    style = style or ("long" if skirt else "short")
    u = h / 100
    hr = 13 * u                       # head radius
    hy = base - h + hr + 1            # head center
    sy = hy + hr + 3 * u              # shoulders
    hip = sy + 34 * u
    leg = base - 6 * u
    pants = "#2f3f66" if not skirt else shirt
    b = ""
    # legs and shoes
    for dx in (-6, 6):
        b += f'<rect x="{cx+dx*u-4.5*u}" y="{hip-2*u}" width="{9*u}" height="{leg-hip+2*u}" rx="{3*u}" fill="{pants if not skirt else skin}" stroke="{INK}" stroke-width="1.6"/>'
        b += f'<ellipse cx="{cx+dx*u+(2*u if dx > 0 else -2*u)}" cy="{base-3*u}" rx="{7*u}" ry="{3.6*u}" fill="#3a3a3a" stroke="{INK}" stroke-width="1.4"/>'
    if style == "long":           # hair falls behind the shoulders (drawn first, so the body covers it)
        b = (f'<path d="M{cx-hr*1.12},{hy} Q{cx-hr*1.35},{hy+hr*2.2} {cx-hr*0.9},{hy+hr*2.6} L{cx+hr*0.9},{hy+hr*2.6} Q{cx+hr*1.35},{hy+hr*2.2} {cx+hr*1.12},{hy} Z" '
             f'fill="{hair}" stroke="{INK}" stroke-width="1.4"/>') + b
    # arms (behind the body)
    for sgn in (-1, 1):
        b += (f'<path d="M{cx+sgn*11*u},{sy+3*u} Q{cx+sgn*19*u},{sy+16*u} {cx+sgn*17*u},{sy+30*u}" fill="none" stroke="{shirt}" stroke-width="{8*u}" stroke-linecap="round"/>'
              f'<circle cx="{cx+sgn*17*u}" cy="{sy+31*u}" r="{4.2*u}" fill="{skin}" stroke="{INK}" stroke-width="1.4"/>')
    # body: shirt or dress
    if skirt:
        b += f'<path d="M{cx-11*u},{sy} L{cx+11*u},{sy} L{cx+17*u},{hip+10*u} L{cx-17*u},{hip+10*u} Z" fill="{shirt}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
    else:
        b += f'<rect x="{cx-12*u}" y="{sy}" width="{24*u}" height="{hip-sy+2*u}" rx="{6*u}" fill="{shirt}" stroke="{INK}" stroke-width="1.8"/>'
    b += f'<path d="M{cx-5*u},{sy} Q{cx},{sy+5*u} {cx+5*u},{sy}" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    # head
    if style == "scarf":
        b += f'<path d="M{cx-hr*1.25},{hy+hr*1.6} Q{cx-hr*1.45},{hy-hr*1.45} {cx},{hy-hr*1.35} Q{cx+hr*1.45},{hy-hr*1.45} {cx+hr*1.25},{hy+hr*1.6} Z" fill="{hair}" stroke="{INK}" stroke-width="1.6"/>'
    b += f'<circle cx="{cx}" cy="{hy}" r="{hr}" fill="{skin}" stroke="{INK}" stroke-width="1.8"/>'
    if style != "scarf":
        b += f'<ellipse cx="{cx-hr*0.98}" cy="{hy+hr*0.1}" rx="{hr*0.16}" ry="{hr*0.24}" fill="{skin}" stroke="{INK}" stroke-width="1.2"/>'
        b += f'<ellipse cx="{cx+hr*0.98}" cy="{hy+hr*0.1}" rx="{hr*0.16}" ry="{hr*0.24}" fill="{skin}" stroke="{INK}" stroke-width="1.2"/>'
    if style == "curly":
        b += "".join(f'<circle cx="{cx+dx*hr}" cy="{hy+dy*hr}" r="{hr*0.34}" fill="{hair}"/>' for dx, dy in ((-0.7, -0.6), (-0.3, -0.9), (0.15, -0.95), (0.6, -0.7), (0.85, -0.3), (-0.9, -0.2)))
    elif style == "scarf":
        b += f'<path d="M{cx-hr*0.95},{hy-hr*0.1} Q{cx},{hy-hr*0.75} {cx+hr*0.95},{hy-hr*0.1}" fill="none" stroke="{_dark(hair) if hair in (BLU, PUR, PNK, GRN) else INK}" stroke-width="1.2" opacity=".5"/>'
    else:
        b += f'<path d="M{cx-hr*1.02},{hy-hr*0.05} Q{cx-hr*0.9},{hy-hr*1.25} {cx},{hy-hr*1.08} Q{cx+hr*0.9},{hy-hr*1.25} {cx+hr*1.02},{hy-hr*0.05} Q{cx+hr*0.4},{hy-hr*0.6} {cx-hr*0.2},{hy-hr*0.45} Q{cx-hr*0.7},{hy-hr*0.4} {cx-hr*1.02},{hy-hr*0.05} Z" fill="{hair}" stroke="{INK}" stroke-width="1.2"/>'
    # face
    b += (f'<circle cx="{cx-hr*0.36}" cy="{hy+hr*0.05}" r="{hr*0.11}" fill="{INK}"/><circle cx="{cx+hr*0.36}" cy="{hy+hr*0.05}" r="{hr*0.11}" fill="{INK}"/>'
          f'<circle cx="{cx-hr*0.32}" cy="{hy+0.01*hr}" r="{hr*0.035}" fill="white"/><circle cx="{cx+hr*0.4}" cy="{hy+0.01*hr}" r="{hr*0.035}" fill="white"/>'
          f'<circle cx="{cx-hr*0.6}" cy="{hy+hr*0.42}" r="{hr*0.14}" fill="#f28aa0" opacity=".55"/><circle cx="{cx+hr*0.6}" cy="{hy+hr*0.42}" r="{hr*0.14}" fill="#f28aa0" opacity=".55"/>'
          f'<path d="M{cx-hr*0.32},{hy+hr*0.45} Q{cx},{hy+hr*0.72} {cx+hr*0.32},{hy+hr*0.45}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>')
    return b


def _tree(cx, base, h, col=GRN):
    """a round tree: a trunk with a fork and a three-lobed canopy."""
    t = h * 0.07
    return (f'<path d="M{cx-t},{base} L{cx-t*0.7},{base-h*0.5} L{cx-t*1.8},{base-h*0.62} L{cx-t*0.2},{base-h*0.56} L{cx+t*1.6},{base-h*0.66} L{cx+t*0.7},{base-h*0.5} L{cx+t},{base} Z" fill="{BRN}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<circle cx="{cx-h*0.15}" cy="{base-h*0.66}" r="{h*0.19}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
            f'<circle cx="{cx+h*0.15}" cy="{base-h*0.66}" r="{h*0.19}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
            f'<circle cx="{cx}" cy="{base-h*0.8}" r="{h*0.2}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
            f'<ellipse cx="{cx}" cy="{base-h*0.66}" rx="{h*0.26}" ry="{h*0.12}" fill="{col}"/>'
            f'<circle cx="{cx-h*0.06}" cy="{base-h*0.86}" r="{h*0.05}" fill="white" opacity=".25"/>')


def _sunflower(cx, base, h, col=YEL):
    r = min(26, h * 0.16)
    return (f'<line x1="{cx}" y1="{base}" x2="{cx}" y2="{base-h+r}" stroke="#3f9b3a" stroke-width="5"/>'
            f'<ellipse cx="{cx+10}" cy="{base-h*0.4}" rx="12" ry="6" fill="#3f9b3a" transform="rotate(-30 {cx+10} {base-h*0.4})"/>'
            + pkpic("flower", cx, base - h + r, r * 2.4, col))


def _palm(cx, base, h, col=GRN):
    top = base - h
    return (f'<path d="M{cx-h*0.04},{base} Q{cx+h*0.05},{base-h*0.5} {cx},{top+8} L{cx+h*0.05},{top+8} Q{cx+h*0.1},{base-h*0.5} {cx+h*0.06},{base} Z" fill="{BRN}" {K}/>'
            + "".join(f'<path d="M{cx+2},{top+8} Q{cx+dx*0.5},{top-14} {cx+dx},{top+dy}" fill="none" stroke="{col}" stroke-width="9" stroke-linecap="round"/>'
                      for dx, dy in ((-46, 22), (46, 22), (-30, 40), (30, 40), (0, -10))))


def _building(cx, base, h, col="#d9a85b"):
    w = 70
    body = f'<rect x="{cx-w/2}" y="{base-h}" width="{w}" height="{h}" fill="{col}" {K}/>'
    for yy in range(int(base - h + 14), int(base - 30), 34):
        body += f'<rect x="{cx-24}" y="{yy}" width="16" height="18" fill="#cfe8ff" {K}/><rect x="{cx+8}" y="{yy}" width="16" height="18" fill="#cfe8ff" {K}/>'
    return body + f'<rect x="{cx-9}" y="{base-26}" width="18" height="26" fill="{BRN}" {K}/>'


def _bottle(cx, base, h, col=LBLU):
    w = 40
    return (f'<rect x="{cx-w/2}" y="{base-h*0.8}" width="{w}" height="{h*0.8}" rx="10" fill="{col}" {K}/>'
            f'<rect x="{cx-9}" y="{base-h}" width="18" height="{h*0.2+4}" fill="{col}" {K}/>'
            f'<rect x="{cx-11}" y="{base-h-8}" width="22" height="10" rx="3" fill="{BLU}" {K}/>')


def _candle(cx, base, h, col=PUR):
    return (f'<rect x="{cx-12}" y="{base-h}" width="24" height="{h}" fill="{col}" {K}/>'
            f'<path d="M{cx},{base-h-30} Q{cx+12},{base-h-12} {cx},{base-h-4} Q{cx-12},{base-h-12} {cx},{base-h-30} Z" fill="#ffb300" stroke="{ORG}" stroke-width="1.4"/>')


def _giraffe(cx, base, h, col="#f2c300"):
    """a simple giraffe facing right, h tall."""
    s = h / 100
    body = ""
    for lx in (-18, -8, 10, 20):
        body += f'<rect x="{cx+lx*s}" y="{base-38*s}" width="{5*s}" height="{38*s}" fill="{col}" {K}/>'
    body += (f'<ellipse cx="{cx+2*s}" cy="{base-42*s}" rx="{28*s}" ry="{12*s}" fill="{col}" {K}/>'
             f'<polygon points="{cx+14*s},{base-48*s} {cx+28*s},{base-90*s} {cx+36*s},{base-88*s} {cx+26*s},{base-44*s}" fill="{col}" {K}/>'
             f'<ellipse cx="{cx+36*s}" cy="{base-92*s}" rx="{12*s}" ry="{6*s}" fill="{col}" {K}/>'
             f'<circle cx="{cx+36*s}" cy="{base-94*s}" r="{1.6*s}" fill="{INK}"/>'
             f'<line x1="{cx+30*s}" y1="{base-97*s}" x2="{cx+30*s}" y2="{base-102*s}" stroke="{INK}" stroke-width="{2*s}"/>')
    for dx, dy in ((-10, -44), (4, -40), (14, -45), (22, -62), (27, -76)):
        body += f'<circle cx="{cx+dx*s}" cy="{base+dy*s}" r="{3.2*s}" fill="{BRN}"/>'
    return body


def _cat(cx, base, h, col=ORG):
    return pkpic("cat", cx, base - h / 2, h, col)


THINGS = {"kid": _kid, "tree": _tree, "sunflower": _sunflower, "palm": _palm, "building": _building, "bottle": _bottle,
          "candle": _candle, "giraffe": _giraffe, "cat": _cat}


def heights(items, gap=50, ground=True, labels=None, H=None, write=False):
    """things standing on one ground line. items: (kind, height, color) or ("tower", n_cubes, color);
    kind "gap" (height) is a dashed empty space to draw in."""
    s = 40
    wid = {"kid": lambda h: h * 0.42, "tree": lambda h: h * 0.74, "sunflower": lambda h: 70, "palm": lambda h: 110,
           "building": lambda h: 74, "bottle": lambda h: 44, "candle": lambda h: 30, "giraffe": lambda h: h * 0.62,
           "cat": lambda h: h, "tower": lambda n: s + 2, "gap": lambda h: 90}
    tall = {"tower": lambda n: n * s + 6}
    Hmax = H or max(tall.get(it[0], lambda h: h)(it[1]) for it in items) + 30
    base = Hmax + 4
    body, x = "", 12
    xs = []
    for it in items:
        kind, v, col = it[:3]
        kw = it[3] if len(it) > 3 else {}
        w = wid[kind](v)
        cx = x + w / 2
        xs.append(cx)
        if kind == "tower":
            body += _tower_body(v, col, x, base, s)
        elif kind == "gap":
            body += (f'<rect x="{x}" y="{base-v}" width="{w}" height="{v}" rx="8" fill="none" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>')
        else:
            body += THINGS[kind](cx, base, v, col, **kw) if col else THINGS[kind](cx, base, v, **kw)
        x += w + gap
    W = x - gap + 12
    if ground:
        body += f'<line x1="2" y1="{base}" x2="{W-2}" y2="{base}" stroke="{GROUND}" stroke-width="4"/>'
    Ht = base + 6
    if labels:
        for cx, t in zip(xs, labels):
            body += f'<text x="{cx}" y="{base+38}" {_F} font-size="30" font-weight="700" text-anchor="middle">{t}</text>'
        Ht = base + 50
    out = svg._svg(W, Ht, body)
    return _w(out) if write else out


# ---------- time ----------
def sandtimer(s=120, col=RED, sand=0.5):
    """a sand timer on a wooden frame; sand = share of sand already at the bottom."""
    w, h = s * 0.66, s
    cx = w / 2 + 2
    gl, gr = w * 0.16, w * 0.88
    body = (f'<rect x="{w*0.06}" y="{h*0.08}" width="{w*0.08}" height="{h*0.84}" fill="#c98a4a" stroke="{INK}" stroke-width="1.8"/>'
            f'<rect x="{w*0.9}" y="{h*0.08}" width="{w*0.08}" height="{h*0.84}" fill="#c98a4a" stroke="{INK}" stroke-width="1.8"/>')
    glass = f'M{gl},{h*0.1} L{gr},{h*0.1} Q{gr},{h*0.36} {cx+3},{h*0.5} Q{gr},{h*0.64} {gr},{h*0.9} L{gl},{h*0.9} Q{gl},{h*0.64} {cx-3},{h*0.5} Q{gl},{h*0.36} {gl},{h*0.1} Z'
    body += f'<path d="{glass}" fill="#eef6ff"/>'
    top_sand = 1 - sand
    cid = f"st{int(s)}{int(sand*100)}"
    body += f'<clipPath id="{cid}"><path d="{glass}"/></clipPath><g clip-path="url(#{cid})">'
    if top_sand > 0:
        yt = h * 0.48 - top_sand * h * 0.3
        body += f'<rect x="0" y="{yt}" width="{w+4}" height="{h*0.5-yt}" fill="{col}" opacity=".8"/>'
    if sand > 0:
        yb = h * 0.9 - sand * h * 0.3
        body += f'<path d="M0,{h*0.9} L0,{yb+h*0.04} Q{cx},{yb-h*0.06} {w+4},{yb+h*0.04} L{w+4},{h*0.9} Z" fill="{col}" opacity=".8"/>'
        if top_sand > 0:
            body += f'<line x1="{cx}" y1="{h*0.5}" x2="{cx}" y2="{yb}" stroke="{col}" stroke-width="2.4"/>'
    body += (f'</g><path d="{glass}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
             f'<path d="M{gl+w*0.08},{h*0.16} Q{gl+w*0.1},{h*0.32} {cx-w*0.12},{h*0.42}" fill="none" stroke="white" stroke-width="3" opacity=".8" stroke-linecap="round"/>'
             f'<rect x="2" y="2" width="{w}" height="{h*0.08}" rx="5" fill="#b0743c" stroke="{INK}" stroke-width="2"/>'
             f'<rect x="2" y="{h*0.92-2}" width="{w}" height="{h*0.08}" rx="5" fill="#b0743c" stroke="{INK}" stroke-width="2"/>')
    return svg._svg(w + 4, h + 4, body)


def _sun(cx, cy, r, col="#ffc21a"):
    rays = "".join(f'<line x1="{cx}" y1="{cy-r*1.25}" x2="{cx}" y2="{cy-r*1.6}" stroke="{col}" stroke-width="5" stroke-linecap="round" transform="rotate({a} {cx} {cy})"/>' for a in range(0, 360, 45))
    return rays + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="{ORG}" stroke-width="2"/>'


def _moon(cx, cy, r):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffe680" stroke="{INK}" stroke-width="2"/>'
            f'<circle cx="{cx+r*0.45}" cy="{cy-r*0.25}" r="{r*0.85}" fill="#1f2f5c"/>')


def scene(kind, s=150):
    """one picture card scene for sequencing and time talk (square, s wide)."""
    c = s / 2
    b = ""
    if kind == "sunrise":
        b = (f'<rect x="0" y="0" width="{s}" height="{s}" fill="#ffe2b8"/>' + _sun(c, s * 0.7, s * 0.14) +
             f'<rect x="0" y="{s*0.72}" width="{s}" height="{s*0.28}" fill="{LGRN}"/>')
    elif kind == "noon":
        b = (f'<rect x="0" y="0" width="{s}" height="{s}" fill="#cfe8ff"/>' + _sun(c, s * 0.3, s * 0.14) +
             f'<rect x="0" y="{s*0.72}" width="{s}" height="{s*0.28}" fill="{LGRN}"/>')
    elif kind == "night":
        b = (f'<rect x="0" y="0" width="{s}" height="{s}" fill="#1f2f5c"/>' + _moon(c, s * 0.35, s * 0.17) +
             "".join(f'<circle cx="{x*s}" cy="{y*s}" r="3" fill="#fff"/>' for x, y in ((.15, .2), (.8, .15), (.85, .55), (.2, .6))) +
             f'<rect x="0" y="{s*0.75}" width="{s}" height="{s*0.25}" fill="#2f4a2f"/>')
    elif kind in ("seed", "sprout", "plant"):
        b = (f'<rect x="{s*0.2}" y="{s*0.62}" width="{s*0.6}" height="{s*0.3}" fill="#b0743c" {K}/>'
             f'<rect x="{s*0.16}" y="{s*0.56}" width="{s*0.68}" height="{s*0.1}" fill="#c98a4a" {K}/>')
        if kind == "seed":
            b += f'<ellipse cx="{c}" cy="{s*0.5}" rx="{s*0.07}" ry="{s*0.045}" fill="#5a3a1a"/>'
            b += f'<path d="M{c+s*0.22},{s*0.18} l0,{s*0.18} M{c+s*0.15},{s*0.3} l{s*0.07},{s*0.07} l{s*0.07},-{s*0.07}" stroke="{BLU}" stroke-width="4" fill="none"/>'
        elif kind == "sprout":
            b += (f'<line x1="{c}" y1="{s*0.56}" x2="{c}" y2="{s*0.36}" stroke="#3f9b3a" stroke-width="5"/>'
                  f'<ellipse cx="{c-s*0.08}" cy="{s*0.36}" rx="{s*0.08}" ry="{s*0.04}" fill="#3f9b3a"/><ellipse cx="{c+s*0.08}" cy="{s*0.36}" rx="{s*0.08}" ry="{s*0.04}" fill="#3f9b3a"/>')
        else:
            b += (f'<line x1="{c}" y1="{s*0.56}" x2="{c}" y2="{s*0.24}" stroke="#3f9b3a" stroke-width="5"/>'
                  f'<ellipse cx="{c-s*0.1}" cy="{s*0.42}" rx="{s*0.1}" ry="{s*0.045}" fill="#3f9b3a"/><ellipse cx="{c+s*0.1}" cy="{s*0.38}" rx="{s*0.1}" ry="{s*0.045}" fill="#3f9b3a"/>'
                  + pkpic("flower", c, s * 0.2, s * 0.3, PNK))
    elif kind == "bread":
        b = _slice(c, c + s * 0.04, s * 0.74)
    elif kind == "bread_cheese":
        b = _slice(c, c + s * 0.04, s * 0.74) + f'<polygon points="{c-s*0.2},{c-s*0.12} {c+s*0.22},{c-s*0.12} {c+s*0.2},{c+s*0.18} {c-s*0.18},{c+s*0.18}" fill="#ffd54a" stroke="{INK}" stroke-width="2"/>'
    elif kind == "sandwich":          # side view: bread, cheese, bread
        w, x0 = s * 0.74, c - s * 0.37
        b = (f'<rect x="{x0}" y="{s*0.6}" width="{w}" height="{s*0.14}" rx="{s*0.05}" fill="#f3dca6" stroke="#b0743c" stroke-width="4"/>'
             f'<path d="M{x0-s*0.02},{s*0.6} L{x0+w+s*0.02},{s*0.6} L{x0+w-s*0.02},{s*0.53} L{x0+w*0.75},{s*0.58} L{x0+w*0.5},{s*0.52} L{x0+w*0.25},{s*0.58} L{x0+s*0.02},{s*0.53} Z" fill="#ffd54a" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
             f'<path d="M{x0},{s*0.53} L{x0},{s*0.44} Q{x0},{s*0.3} {c},{s*0.3} Q{x0+w},{s*0.3} {x0+w},{s*0.44} L{x0+w},{s*0.53} Z" fill="#f3dca6" stroke="#b0743c" stroke-width="4" stroke-linejoin="round"/>'
             f'<line x1="{x0+w*0.25}" y1="{s*0.4}" x2="{x0+w*0.3}" y2="{s*0.38}" stroke="#d9b98a" stroke-width="3" stroke-linecap="round"/>'
             f'<line x1="{x0+w*0.6}" y1="{s*0.42}" x2="{x0+w*0.66}" y2="{s*0.4}" stroke="#d9b98a" stroke-width="3" stroke-linecap="round"/>')
    elif kind == "egg":
        b = f'<ellipse cx="{c}" cy="{c+s*0.05}" rx="{s*0.24}" ry="{s*0.3}" fill="#fff6e0" stroke="{INK}" stroke-width="2.6"/>'
    elif kind == "egg_crack":
        b = (f'<ellipse cx="{c}" cy="{c+s*0.05}" rx="{s*0.24}" ry="{s*0.3}" fill="#fff6e0" stroke="{INK}" stroke-width="2.6"/>'
             f'<polyline points="{c-s*0.2},{c} {c-s*0.1},{c-s*0.08} {c},{c+s*0.02} {c+s*0.1},{c-s*0.08} {c+s*0.2},{c}" fill="none" stroke="{INK}" stroke-width="3"/>')
    elif kind == "chick":
        b = (f'<path d="M{c-s*0.26},{s*0.62} L{c-s*0.18},{s*0.56} L{c-s*0.1},{s*0.64} L{c},{s*0.56} L{c+s*0.1},{s*0.64} L{c+s*0.18},{s*0.56} L{c+s*0.26},{s*0.62} '
             f'Q{c+s*0.26},{s*0.9} {c},{s*0.9} Q{c-s*0.26},{s*0.9} {c-s*0.26},{s*0.62} Z" fill="#fff6e0" stroke="{INK}" stroke-width="2.4"/>'
             + pkpic("chick", c, s * 0.42, s * 0.44))
    elif kind in ("tower1", "tower3", "tower5"):
        n = int(kind[-1])
        q = s * 0.16
        b = _tower_body(n, [RED, BLU, GRN][n // 2], c - q / 2, s * 0.94, q)
    elif kind == "bread_white":       # not toasted (picture fixes, 4 Dec): white, so it is not read as light toast
        b = _slice(c, c + s * 0.04, s * 0.74, fill="#fffdf6")
    elif kind == "toast":
        b = _slice(c, c + s * 0.04, s * 0.74, fill="#d9a05b")
    elif kind == "toast_burnt":
        b = _slice(c, c + s * 0.04, s * 0.74, fill="#4a3020")
    return svg._svg(s, s, f'<rect x="0" y="0" width="{s}" height="{s}" fill="white"/>' + b)


def _slice(cx, cy, w, fill="#f3dca6"):
    h = w
    return (f'<path d="M{cx-w*0.42},{cy+h*0.45} L{cx-w*0.42},{cy-h*0.1} Q{cx-w*0.55},{cy-h*0.5} {cx-w*0.2},{cy-h*0.5} '
            f'Q{cx},{cy-h*0.62} {cx+w*0.2},{cy-h*0.5} Q{cx+w*0.55},{cy-h*0.5} {cx+w*0.42},{cy-h*0.1} L{cx+w*0.42},{cy+h*0.45} Z" '
            f'fill="{fill}" stroke="#b0743c" stroke-width="5"/>')


def cards(kinds, s=150, gap=24, labels=None, write=False, blanks=False, bs=70):
    """scene cards in a row, each in a frame; labels = a word or number under each; blanks = an empty box under each to write in."""
    out = []
    for i, k in enumerate(kinds):
        c = frame(scene(k, s), pad=6)
        if labels:
            c = caption(c, labels[i], fs=28)
        if blanks:
            c = stack(c, _box(bs, bs), gap=10)
        out.append(c)
    return side(*out, gap=gap, write=write)


def _box(w=70, h=70):
    return svg._svg(w + 6, h + 6, f'<rect x="3" y="3" width="{w}" height="{h}" rx="10" fill="#ffffff" stroke="{INK}" stroke-width="2.6"/>')


DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]


def week(pics=None, s=96, hl=None, days=DAYS, write=False, qmark=None):
    """a week strip: one column per day (Sunday first, as in Qatar), a picture in some days.
    pics = {day index: kind}; hl = day index with a yellow highlight; qmark = day index with a dashed ? box."""
    W = len(days) * s + 8
    H = 46 + s + 8
    body = ""
    for i, d in enumerate(days):
        x = 4 + i * s
        wk = i in (5, 6) and days is DAYS
        head = "#f8c4dc" if wk else "#dcebfa"
        body += (f'<rect x="{x}" y="4" width="{s}" height="42" fill="{head}" stroke="{INK}" stroke-width="2"/>'
                 f'<text x="{x+s/2}" y="35" {_F} font-size="26" font-weight="700" text-anchor="middle">{d}</text>'
                 f'<rect x="{x}" y="46" width="{s}" height="{s}" fill="{"#fff3a8" if hl == i else "white"}" stroke="{INK}" stroke-width="2"/>')
        k = (pics or {}).get(i)
        if k:
            body += pkpic(k, x + s / 2, 46 + s / 2, s * 0.7)
        if qmark == i:
            body += (f'<rect x="{x+10}" y="56" width="{s-20}" height="{s-20}" rx="8" fill="none" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>'
                     f'<text x="{x+s/2}" y="{46+s*0.68}" {_F} font-size="{s*0.5}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>')
    out = svg._svg(W, H, body)
    return _w(out) if write else out


# ---------- numbers to 10 ----------
def counter_dot(cx, cy, r, col=RED):
    """a two-color counter: a rim, a slightly lighter face and a shine."""
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="{_dark(col)}" stroke-width="2"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.72}" fill="none" stroke="{_dark(col)}" stroke-width="1.4" opacity=".5"/>'
            f'<ellipse cx="{cx-r*0.32}" cy="{cy-r*0.38}" rx="{r*0.28}" ry="{r*0.16}" fill="white" opacity=".55" transform="rotate(-30 {cx-r*0.32} {cy-r*0.38})"/>')


def tenframe(n, s=62, col=RED, n2=0, col2=YEL, kind=None, write=False):
    """a ten frame with n counters (filled across the top row first), then n2 more in a second color."""
    body = f'<rect x="2" y="2" width="{5*s+4}" height="{2*s+4}" rx="6" fill="#fff8e6" stroke="{INK}" stroke-width="3"/>'
    for i in range(10):
        x, y = 4 + (i % 5) * s, 4 + (i // 5) * s
        body += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{"#ffffff" if write else "white"}" stroke="{INK}" stroke-width="2.2"/>'
        if i < n + n2:
            c = col if i < n else col2
            body += (pkpic(kind, x + s / 2, y + s / 2, s * 0.78, c) if kind else counter_dot(x + s / 2, y + s / 2, s * 0.36, c))
    out = svg._svg(5 * s + 8, 2 * s + 8, body)
    return _w(out) if write else out


GROUPS = {1: [(0, 0)], 2: [(-.5, 0), (.5, 0)], 3: [(0, -.55), (-.55, .45), (.55, .45)], 4: [(-.5, -.5), (.5, -.5), (-.5, .5), (.5, .5)],
          5: [(-.75, -.75), (.75, -.75), (0, 0), (-.75, .75), (.75, .75)], 6: [(-.5, -.9), (.5, -.9), (-.5, 0), (.5, 0), (-.5, .9), (.5, .9)]}


def dotgroups(parts, r=15, gap=70, cols=None, step=34, plate=False):
    """dot clusters side by side (conceptual subitizing): parts = [4, 2] gives a group of 4 and a group of 2.
    cols = colors per group (default all black); plate=True draws the groups on one paper plate."""
    cols = cols or [INK] * len(parts)
    r = min(r, step * 0.42)                  # dots never touch
    ws = [step * 2.4 + 2 * r for _ in parts]
    W = sum(ws) + gap * (len(parts) - 1)
    H = step * 2 + 2 * r + step * 0.9
    body, x = "", 0
    for p, c, w in zip(parts, cols, ws):
        cx, cy = x + w / 2, H / 2
        pts = GROUPS.get(p) or GROUPS[5] + [(0, 1.15)] * 0
        if p > 6:
            pts = GROUPS[6] + [(1.4, (-.9, 0, .9)[i]) for i in range(p - 6)]
            cx -= step * 0.35
        body += "".join(f'<circle cx="{cx+dx*step}" cy="{cy+dy*step}" r="{r}" fill="{c}"/>' for dx, dy in pts)
        x += w + gap
    if plate:
        R = max(W, H) / 2 + 14
        out = svg._svg(2 * R + 8, 2 * R + 8,
                       f'<circle cx="{R+4}" cy="{R+4}" r="{R}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
                       f'<circle cx="{R+4}" cy="{R+4}" r="{R*0.86}" fill="none" stroke="#c9ccd1" stroke-width="2"/>'
                       + _place(svg._svg(W, H, body), R + 4 - W / 2, R + 4 - H / 2))
        return out
    return svg._svg(W + 8, H + 8, f'<g transform="translate(4 4)">{body}</g>')


def domino(a, b, s=70, col=INK, write=False):
    """a domino lying flat: a spots on the left, b on the right."""
    def half(n, x0):
        if n == 0: return ""
        pts = GROUPS[n] if n <= 6 else None
        if n > 6:     # 7 to 9: 3 columns
            cols3 = [[-1, 0, 1]] * 3
            pts = [(-.9 + (i // 3) * .9, -.9 + (i % 3) * .9) for i in range(n)]
        return "".join(f'<circle cx="{x0+s/2+dx*s*0.27}" cy="{4+s/2+dy*s*0.27}" r="{s*0.085}" fill="{col}"/>' for dx, dy in pts)
    body = (f'<rect x="4" y="4" width="{2*s}" height="{s}" rx="{s*0.14}" fill="white" stroke="{INK}" stroke-width="2.8"/>'
            f'<line x1="{4+s}" y1="{4+s*0.12}" x2="{4+s}" y2="{4+s*0.88}" stroke="{INK}" stroke-width="2.4"/>' + half(a, 4) + half(b, 4 + s))
    out = svg._svg(2 * s + 8, s + 8, body)
    return _w(out) if write else out


def beads(n, total=10, r=20, col=RED, col2="#e8e8e8", split=5, write=False):
    """a bead string of `total` beads; the first n pushed to the left in color, the rest grey on the right.
    Beads change color every `split` (red 5, white 5, like the class bead string) when col2 is None."""
    gap = 3 * r
    body = f'<line x1="4" y1="{r+6}" x2="{2*r*total+gap+20}" y2="{r+6}" stroke="{INK}" stroke-width="3"/>'
    for i in range(total):
        x = 10 + r + i * 2 * r + (gap if i >= n else 0)
        c = (col if (i // split) % 2 == 0 else BLU) if i < n else col2
        body += (f'<circle cx="{x}" cy="{r+6}" r="{r-1}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
                 f'<ellipse cx="{x-r*0.3}" cy="{r+6-r*0.35}" rx="{r*0.28}" ry="{r*0.16}" fill="white" opacity=".55"/>')
    out = svg._svg(2 * r * total + gap + 24, 2 * r + 12, body)
    return _w(out) if write else out


def hand2(n, s=150, skin="#f2c9a0", flip=False):
    """an open hand (palm toward us) with n fingers up, counted from the thumb side. Fingers that are down fold
    over the palm. flip=True is a left hand (thumb on the right)."""
    u = s / 100
    W, H = 80 * u, 100 * u
    b = f'<path d="M{14*u},{48*u} L{14*u},{78*u} Q{14*u},{97*u} {38*u},{98*u} L{48*u},{98*u} Q{68*u},{97*u} {68*u},{78*u} L{68*u},{48*u} Z" fill="{skin}" stroke="{INK}" stroke-width="2"/>'
    fx = [(56, 10), (42, 4), (28, 8), (15, 24)]          # index (beside the thumb), middle, ring, little: x, top y when up
    order = [0, 1, 2, 3]
    up_f = max(0, min(4, n - 1))                         # thumb is the first finger counted
    for i, (x, top) in enumerate(fx):
        w = 12 if i < 3 else 10.5
        x = x if i < 3 else 15.5
        if i < up_f:
            b += (f'<rect x="{x*u}" y="{top*u}" width="{w*u}" height="{(54-top)*u}" rx="{w/2*u}" fill="{skin}" stroke="{INK}" stroke-width="2"/>'
                  f'<rect x="{(x+2.5)*u}" y="{(top+3)*u}" width="{(w-5)*u}" height="{7*u}" rx="{2.5*u}" fill="#fbe3e3" stroke="{INK}" stroke-width="1"/>'
                  f'<line x1="{(x+3)*u}" y1="{(top+(54-top)*0.55)*u}" x2="{(x+w-3)*u}" y2="{(top+(54-top)*0.55)*u}" stroke="{INK}" stroke-width="1" opacity=".4"/>')
        else:
            b += (f'<rect x="{x*u}" y="{40*u}" width="{w*u}" height="{18*u}" rx="{w/2*u}" fill="{skin}" stroke="{INK}" stroke-width="2"/>'
                  f'<path d="M{(x+2)*u},{46*u} Q{(x+w/2)*u},{43*u} {(x+w-2)*u},{46*u}" fill="none" stroke="{INK}" stroke-width="1" opacity=".45"/>')
    b += f'<rect x="{15.2*u}" y="{50*u}" width="{51.6*u}" height="{6*u}" fill="{skin}"/>'
    if n >= 1:
        b += f'<rect x="{62*u}" y="{40*u}" width="{12*u}" height="{34*u}" rx="{6*u}" fill="{skin}" stroke="{INK}" stroke-width="2" transform="rotate(32 {68*u} {74*u})"/>'
    else:
        b += f'<ellipse cx="{50*u}" cy="{68*u}" rx="{14*u}" ry="{6*u}" fill="{skin}" stroke="{INK}" stroke-width="2"/>'
    b += f'<path d="M{30*u},{80*u} Q{40*u},{86*u} {52*u},{80*u}" fill="none" stroke="{INK}" stroke-width="1" opacity=".35"/>'
    g = f'<g transform="translate({W+6*u},0) scale(-1,1)">{b}</g>' if flip else b
    return svg._svg(W + 8 * u, H + 2, g)


_AHAND = {}
_AHAND_N = [0]
_TONES = ("light", "brown", "dark")


def ahand(n, s=140, tone="light", hand_side="R"):
    """one counting hand from the approved set (handoff/mockups/hands/hands.js, files in assets/hands/), s tall:
    1 index; 2 adds middle; 3 adds ring; 4 adds little (thumb folded); 5 open hand; 0 a fist (picture fixes, 4 Dec).
    Each copy gets its own clip-path ids, so many hands can sit on one page."""
    import os
    key = (n, tone, hand_side)
    if key not in _AHAND:
        p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "hands", f"hand_{n}_{tone}_{hand_side}.svg")
        _AHAND[key] = open(p, encoding="utf-8").read().strip()
    _AHAND_N[0] += 1
    m = re.sub(r'\bhd(\d+)', lambda g: f'ah{_AHAND_N[0]}x{g.group(1)}', _AHAND[key])
    w = s * 120 / 160
    m = m.replace('<svg xmlns="http://www.w3.org/2000/svg" ', f'<svg xmlns="http://www.w3.org/2000/svg" x="0" y="0" width="{w:.1f}" height="{s:.1f}" ', 1)
    return svg._svg(w, s, m)


def hands(n, s=140, tone=None):
    """fingers for n with the approved hands (Tim's finger order, picture fixes 4 Dec; was hand2, which counted the
    thumb first): up to 5 on one hand; 6 to 10 as an open left hand (5) and n - 5 on the right hand. The skin tone
    changes with n, so a page shows light, brown and dark brown hands."""
    t = tone or _TONES[n % 3]
    if n <= 5:
        return ahand(n, s * 1.15, t, "R")
    return side(ahand(5, s * 1.15, t, "L"), ahand(n - 5, s * 1.15, t, "R"), gap=10)


def plates2(a, b, kind="strawberry", s=200, ps=46):
    """two plates side by side with a and b things on them (the two parts)."""
    def one_plate(n):
        body = (f'<ellipse cx="{s/2+4}" cy="{s*0.4+4}" rx="{s/2}" ry="{s*0.4}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
                f'<ellipse cx="{s/2+4}" cy="{s*0.4+4}" rx="{s*0.38}" ry="{s*0.29}" fill="none" stroke="#c9ccd1" stroke-width="2"/>')
        pts = [(-.62, -.42), (0, -.5), (.62, -.42), (-.66, .2), (0, .12), (.66, .2), (-.32, .62), (.32, .62), (0, -.05), (0, .7)][:n]
        body += "".join(pkpic(kind, s / 2 + 4 + dx * s * 0.34, s * 0.4 + 4 + dy * s * 0.28, ps) for dx, dy in pts)
        return svg._svg(s + 8, s * 0.8 + 8, body)
    return side(one_plate(a), one_plate(b), gap=30)


def tens_of(kind, n, per=5, s=56, gap=12, col=None):
    """n pictures in rows of 5 (so 10 is two rows of 5)."""
    return grid_of(kind, n, per=per, s=s, gap=gap, col=col)


def qbox(s=80):
    """an empty dashed box with a ? (a number to find)."""
    return svg._svg(s + 8, s + 8, f'<rect x="4" y="4" width="{s}" height="{s}" rx="10" fill="white" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>'
                                  f'<text x="{4+s/2}" y="{4+s*0.72}" {_F} font-size="{s*0.6}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>')


def wbox(w=90, h=90):
    """an empty box to write a number in."""
    return _w(svg._svg(w + 8, h + 8, f'<rect x="4" y="4" width="{w}" height="{h}" rx="10" fill="#ffffff" stroke="{INK}" stroke-width="2.8"/>'))


def whole_parts(whole, a, b, r=52, fs=48):
    """a simple part-whole picture: the whole on top, two parts below; None = an empty circle to fill."""
    W, H = 6 * r + 40, 4.4 * r
    body = ""
    pos = [(W / 2, r + 4, whole), (r + 10, H - r - 4, a), (W - r - 10, H - r - 4, b)]
    for (x, y, _), (x2, y2, _) in ((pos[0], pos[1]), (pos[0], pos[2])):
        body += f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="3"/>'
    for x, y, v in pos:
        body += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{"#fff3c4" if v is not None else "#ffffff"}" stroke="{INK}" stroke-width="3"/>'
        if v is not None:
            body += f'<text x="{x}" y="{y+fs*0.36}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{v}</text>'
    return _w(svg._svg(W, H, body))


def P(s):
    """warm-up words as one paragraph (so bold words do not break the line in the 2 x 2 warm-up boxes)."""
    return f'<p>{s}</p>'


def shape(kind, s=90, col=None):
    """one flat shape, s wide: circle, square, rectangle, triangle, oval."""
    c = col or {"circle": "#9ecbe8", "square": "#ffd54a", "rectangle": "#9ed27a", "triangle": "#f6b8d0", "oval": "#cdb5e8"}[kind]
    k = f'fill="{c}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"'
    m = 6
    if kind == "circle": b = f'<circle cx="{s/2}" cy="{s/2}" r="{s/2-m}" {k}/>'
    elif kind == "square": b = f'<rect x="{m+6}" y="{m+6}" width="{s-2*m-12}" height="{s-2*m-12}" {k}/>'
    elif kind == "rectangle": b = f'<rect x="{m}" y="{s*0.25}" width="{s-2*m}" height="{s*0.5}" {k}/>'
    elif kind == "oval": b = f'<ellipse cx="{s/2}" cy="{s/2}" rx="{s/2-m}" ry="{s*0.3}" {k}/>'
    else: b = f'<polygon points="{s/2},{m+4} {s-m},{s-m-4} {m},{s-m-4}" {k}/>'
    return svg._svg(s, s, b)


def shapes(kinds, s=90, gap=26):
    """flat shapes side by side, each in its own card (to circle one)."""
    return side(*[frame(shape(k, s), pad=10) for k in kinds], gap=gap)


_TOK = re.compile(r'<svg\b[^>]*>|</svg>')


def flatten(s):
    """turn every <svg> placed inside another <svg> into a <g transform> (same picture), so the sheet renderer and the
    layout check see one picture box instead of several stacked boxes."""
    if not isinstance(s, str) or s.count('<svg') < 2: return s
    out, depth, pos, closers = [], 0, 0, []
    for m in _TOK.finditer(s):
        out.append(s[pos:m.start()]); pos = m.end(); t = m.group(0)
        if t == '</svg>':
            out.append(closers.pop()); depth -= 1; continue
        if depth >= 1:
            a = dict(re.findall(r'(\w+)="([^"]*)"', t))
            vb = [float(v) for v in a.get('viewBox', '0 0 1 1').split()]
            w, h = float(a.get('width', vb[2])), float(a.get('height', vb[3]))
            sx, sy = w / vb[2] if vb[2] else 1, h / vb[3] if vb[3] else 1
            out.append(f'<g transform="translate({float(a.get("x", 0)):.2f} {float(a.get("y", 0)):.2f}) scale({sx:.4f} {sy:.4f}) translate({-vb[0]} {-vb[1]})">')
            closers.append('</g>')
        else:
            out.append(t); closers.append('</svg>')
        depth += 1
    out.append(s[pos:])
    return ''.join(out)


def finish(L):
    """flatten every picture in a lesson (call at the end of a lesson def)."""
    def walk(x):
        if isinstance(x, dict): return {k: walk(v) if k != "guide" else v for k, v in x.items()}
        if isinstance(x, list): return [walk(v) for v in x]
        if isinstance(x, tuple): return tuple(walk(v) for v in x)
        if isinstance(x, str) and '<svg' in x:
            # plain white boxes and cards would be taken for write-in cells and blown up on the sheet: only the real
            # write-in boxes (drawn with fill="#ffffff" or as rings) stay pure white
            return flatten(re.sub(r'fill="white"(?= stroke="#(?:777|222|bbb)")', 'fill="#fefefe"', x).replace(f'fill="white" stroke="{INK}" stroke-width="2.6"/>', 'fill="#fefefe" stroke="#222" stroke-width="2.6"/>'))
        return x
    for k in ("warm4", "warm", "prereq", "intro", "ido", "wedo", "youdo", "exit"):
        if k in L: L[k] = walk(L[k])
    return L


def pompom(cx, cy, r, col=PNK):
    """a fluffy pom pom: a ring of small bumps round a ball, with a shine."""
    import math
    bumps = "".join(f'<circle cx="{cx+math.cos(a)*r*0.78:.1f}" cy="{cy+math.sin(a)*r*0.78:.1f}" r="{r*0.3:.1f}" fill="{col}"/>'
                    for a in [i * math.pi / 5 for i in range(10)])
    return (f'<circle cx="{cx}" cy="{cy}" r="{r*1.02}" fill="{_dark(col)}" opacity=".35"/>' + bumps +
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.8}" fill="{col}"/>'
            f'<circle cx="{cx-r*0.3}" cy="{cy-r*0.3}" r="{r*0.22}" fill="white" opacity=".5"/>')


def eggbox(n, total=10, per=5, s=60, cols=(PNK, YEL, BLU, GRN, PUR, ORG), n2=0, col2=None, write=False):
    """an open egg box with `total` cups in rows of `per`; the first n cups hold a pom pom (colors cycle),
    then n2 more in col2 (a second part)."""
    rows = (total + per - 1) // per
    W, H = per * s + 24, rows * s + 24
    b = (f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="16" fill="#d9c3a0" stroke="{INK}" stroke-width="2.6"/>'
         f'<rect x="10" y="10" width="{W-20}" height="{H-20}" rx="10" fill="#e8d6b8" stroke="#b39a75" stroke-width="1.6"/>')
    for i in range(total):
        cx, cy = 12 + s / 2 + (i % per) * s, 12 + s / 2 + (i // per) * s
        b += (f'<ellipse cx="{cx}" cy="{cy}" rx="{s*0.4}" ry="{s*0.38}" fill="#c9ae85" stroke="#8a7350" stroke-width="1.8"/>'
              f'<ellipse cx="{cx}" cy="{cy+s*0.06}" rx="{s*0.3}" ry="{s*0.26}" fill="#b39a75" opacity=".5"/>')
        if i < n: b += pompom(cx, cy, s * 0.28, cols[i % len(cols)])
        elif i < n + n2: b += pompom(cx, cy, s * 0.28, col2 or RED)
    out = svg._svg(W, H, b)
    return _w(out) if write else out


def drawspace(w=420, h=200, label=None):
    """an empty box to draw in (a write-in picture)."""
    b = f'<rect x="3" y="3" width="{w}" height="{h}" rx="14" fill="#ffffff" stroke="{INK}" stroke-width="2.6"/>'
    if label:
        b += f'<text x="{w/2+3}" y="34" {_F} font-size="24" font-weight="700" fill="#777" text-anchor="middle">{label}</text>'
    return _w(svg._svg(w + 6, h + 6, b))


def rows_match(a, b, k1="apple", k2="pear", s=46, gap=12, lines=False, write=False):
    """two rows lined up one to one (to compare): a pictures on top, b below, each picture right under the one above.
    lines=True draws a dashed matching line between each pair."""
    n = max(a, b)
    W = n * (s + gap) - gap + 8
    H = 2 * s + 40
    body = ""
    for i in range(n):
        cx = 4 + s / 2 + i * (s + gap)
        if i < a: body += pkpic(k1, cx, 4 + s / 2, s)
        if i < b: body += pkpic(k2, cx, H - 4 - s / 2, s)
        if lines and i < a and i < b:
            body += f'<line x1="{cx}" y1="{s+8}" x2="{cx}" y2="{H-s-8}" stroke="{BLU}" stroke-width="2.4" stroke-dasharray="5 4"/>'
    out = svg._svg(W, H, body)
    return _w(out) if write else out
