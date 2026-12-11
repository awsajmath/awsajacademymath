"""Shared drawings for the PK4 (WRM Reception) lessons of batch 10 (weeks 37 to 39): Summer Block 5 Steps 9 to 11
(represent maps with models, create own maps from familiar places, create own maps and plans from story situations)
and Summer Block 6 Steps 1 and 2 (deepen understanding, patterns and relationships).
Not a lesson (name starts with _). Big, simple, uncluttered pictures for 4-year-olds (SPED / ELL): picture maps on
paper, the same scene as a model on a tray, road maps with landmarks in order, story maps, number rods, foil boats
with marbles, ten frames to color. All drawings are our own."""
import svg
import pictures
from defs._w07_k import _place, _size, _w
from defs._pk_a import (lettered, pkpic, one, frame, side, stack, caption, numcard, numcards, line_of, track, drawbox,
                        INK, BLU, RED, YEL, GRN, PUR, ORG, K, _F)

V = lambda s: f'<div class="vis">{s}</div>'
SW = f'stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"'
GRASS, PAPER, ROAD = "#bfe3a5", "#fffdf3", "#b9bec5"


# ---------- landmarks (each centered at cx, cy, about s wide) ----------
def _house(cx, cy, s, col="#f4b183"):
    h = s / 2
    return (f'<rect x="{cx-h*0.7}" y="{cy-h*0.15}" width="{h*1.4}" height="{h*0.95}" fill="{col}" {SW}/>'
            f'<polygon points="{cx-h*0.9},{cy-h*0.1} {cx},{cy-h*0.9} {cx+h*0.9},{cy-h*0.1}" fill="#d9534f" {SW}/>'
            f'<rect x="{cx-h*0.15}" y="{cy+h*0.3}" width="{h*0.32}" height="{h*0.5}" fill="#8a5a2b" {SW}/>'
            f'<rect x="{cx-h*0.55}" y="{cy+h*0.05}" width="{h*0.28}" height="{h*0.25}" fill="#cfe8ff" {SW}/>'
            f'<rect x="{cx+h*0.28}" y="{cy+h*0.05}" width="{h*0.28}" height="{h*0.25}" fill="#cfe8ff" {SW}/>')


def _school(cx, cy, s):
    h = s / 2
    win = "".join(f'<rect x="{cx+dx*h-h*0.11}" y="{cy+dy*h}" width="{h*0.22}" height="{h*0.2}" fill="#cfe8ff" stroke="{INK}" stroke-width="1.6"/>'
                  for dx in (-0.7, -0.4, 0.4, 0.7) for dy in (-0.15, 0.25))
    return (f'<rect x="{cx-h*0.95}" y="{cy-h*0.35}" width="{h*1.9}" height="{h*1.15}" fill="#ffe08a" {SW}/>'
            f'<polygon points="{cx-h},{cy-h*0.33} {cx},{cy-h*0.95} {cx+h},{cy-h*0.33}" fill="#5b8def" {SW}/>'
            f'<circle cx="{cx}" cy="{cy-h*0.55}" r="{h*0.15}" fill="#fbfbfb" stroke="{INK}" stroke-width="1.6"/>'
            f'<rect x="{cx-h*0.18}" y="{cy+h*0.3}" width="{h*0.36}" height="{h*0.5}" fill="#8a5a2b" {SW}/>' + win)


def _shop(cx, cy, s):
    h = s / 2
    awn = "".join(f'<rect x="{cx-h*0.85+i*h*0.34}" y="{cy-h*0.5}" width="{h*0.34}" height="{h*0.3}" fill="{RED if i % 2 == 0 else "white"}" stroke="{INK}" stroke-width="1.4"/>' for i in range(5))
    return (f'<rect x="{cx-h*0.85}" y="{cy-h*0.5}" width="{h*1.7}" height="{h*1.3}" fill="#c9e7f5" {SW}/>' + awn +
            f'<rect x="{cx-h*0.6}" y="{cy}" width="{h*0.6}" height="{h*0.45}" fill="#f3f8fc" {SW}/>'
            f'<rect x="{cx+h*0.15}" y="{cy}" width="{h*0.42}" height="{h*0.8}" fill="#8a5a2b" {SW}/>')


def _tree(cx, cy, s):
    h = s / 2
    return (f'<rect x="{cx-h*0.12}" y="{cy}" width="{h*0.24}" height="{h*0.95}" fill="#8a5a2b" {SW}/>'
            f'<circle cx="{cx}" cy="{cy-h*0.25}" r="{h*0.7}" fill="#4caf50" {SW}/>')


def _palm(cx, cy, s):
    h = s / 2
    leaves = "".join(f'<path d="M{cx},{cy-h*0.6} Q{cx+dx*h*0.5},{cy-h*0.6-h*0.45} {cx+dx*h*0.95},{cy-h*0.6+dy*h}" fill="none" stroke="#3f9b3a" stroke-width="{h*0.16}" stroke-linecap="round"/>'
                     for dx, dy in ((-1, 0.15), (1, 0.15), (-0.7, 0.45), (0.7, 0.45), (0.2, -0.05)))
    return (f'<path d="M{cx-h*0.05},{cy+h} Q{cx+h*0.12},{cy} {cx},{cy-h*0.6}" fill="none" stroke="#8a5a2b" stroke-width="{h*0.2}" stroke-linecap="round"/>' + leaves)


def _park(cx, cy, s):
    """a swing and a slide on a green patch."""
    h = s / 2
    return (f'<ellipse cx="{cx}" cy="{cy+h*0.35}" rx="{h*0.98}" ry="{h*0.6}" fill="#9fd67f" stroke="{INK}" stroke-width="2"/>'
            f'<line x1="{cx-h*0.85}" y1="{cy+h*0.5}" x2="{cx-h*0.65}" y2="{cy-h*0.55}" stroke="{RED}" stroke-width="3.4"/>'
            f'<line x1="{cx-h*0.05}" y1="{cy+h*0.5}" x2="{cx-h*0.25}" y2="{cy-h*0.55}" stroke="{RED}" stroke-width="3.4"/>'
            f'<line x1="{cx-h*0.7}" y1="{cy-h*0.55}" x2="{cx-h*0.2}" y2="{cy-h*0.55}" stroke="{RED}" stroke-width="3.4"/>'
            f'<line x1="{cx-h*0.5}" y1="{cy-h*0.55}" x2="{cx-h*0.5}" y2="{cy+h*0.1}" stroke="{INK}" stroke-width="1.6"/>'
            f'<line x1="{cx-h*0.38}" y1="{cy-h*0.55}" x2="{cx-h*0.38}" y2="{cy+h*0.1}" stroke="{INK}" stroke-width="1.6"/>'
            f'<rect x="{cx-h*0.56}" y="{cy+h*0.08}" width="{h*0.24}" height="{h*0.08}" fill="{INK}"/>'
            f'<line x1="{cx+h*0.25}" y1="{cy-h*0.45}" x2="{cx+h*0.25}" y2="{cy+h*0.5}" stroke="{BLU}" stroke-width="3"/>'
            f'<line x1="{cx+h*0.15}" y1="{cy+h*0.5}" x2="{cx+h*0.15}" y2="{cy-h*0.35}" stroke="{BLU}" stroke-width="2"/>'
            f'<path d="M{cx+h*0.25},{cy-h*0.45} Q{cx+h*0.55},{cy-h*0.3} {cx+h*0.88},{cy+h*0.5}" fill="none" stroke="{BLU}" stroke-width="4.4"/>')


def _pond(cx, cy, s, ducks=0):
    h = s / 2
    out = f'<ellipse cx="{cx}" cy="{cy}" rx="{h}" ry="{h*0.55}" fill="#7cc4f0" {SW}/>'
    for i in range(ducks):
        out += pkpic("duck", cx + (i - (ducks - 1) / 2) * h * 0.6, cy - h * 0.05, h * 0.5)
    return out


def _bush(cx, cy, s):
    h = s / 2
    return "".join(f'<circle cx="{cx+dx*h}" cy="{cy+dy*h}" r="{r*h}" fill="#3f9b3a" {SW}/>' for dx, dy, r in ((-0.45, 0.2, 0.45), (0.45, 0.2, 0.45), (0, -0.1, 0.55)))


def _mud(cx, cy, s):
    h = s / 2
    return (f'<path d="M{cx-h},{cy} Q{cx-h*0.8},{cy-h*0.55} {cx-h*0.2},{cy-h*0.45} Q{cx+h*0.4},{cy-h*0.7} {cx+h*0.9},{cy-h*0.25} '
            f'Q{cx+h*1.05},{cy+h*0.3} {cx+h*0.3},{cy+h*0.45} Q{cx-h*0.5},{cy+h*0.6} {cx-h},{cy} Z" fill="#8d6a4a" {SW}/>')


def _river(cx, cy, s):
    h = s / 2
    return (f'<path d="M{cx-h*0.35},{cy-h} Q{cx+h*0.25},{cy-h*0.5} {cx-h*0.25},{cy} Q{cx-h*0.7},{cy+h*0.5} {cx-h*0.1},{cy+h} '
            f'L{cx+h*0.35},{cy+h} Q{cx-h*0.25},{cy+h*0.5} {cx+h*0.2},{cy} Q{cx+h*0.7},{cy-h*0.5} {cx+h*0.1},{cy-h} Z" fill="#7cc4f0" {SW}/>')


def _cave(cx, cy, s):
    h = s / 2
    return (f'<path d="M{cx-h},{cy+h*0.6} Q{cx-h*0.9},{cy-h*0.8} {cx},{cy-h*0.75} Q{cx+h*0.9},{cy-h*0.8} {cx+h},{cy+h*0.6} Z" fill="#9aa3ad" {SW}/>'
            f'<path d="M{cx-h*0.45},{cy+h*0.6} Q{cx-h*0.4},{cy-h*0.2} {cx},{cy-h*0.2} Q{cx+h*0.4},{cy-h*0.2} {cx+h*0.45},{cy+h*0.6} Z" fill="#3a3f45"/>')


def _grass(cx, cy, s):
    h = s / 2
    blades = "".join(f'<path d="M{cx+dx*h},{cy+h*0.5} L{cx+dx*h+h*0.08},{cy-h*0.5} L{cx+dx*h+h*0.2},{cy+h*0.5}" fill="#4caf50" stroke="#2e7d32" stroke-width="1.4"/>'
                     for dx in (-0.9, -0.6, -0.3, 0, 0.3, 0.6))
    return f'<ellipse cx="{cx}" cy="{cy+h*0.5}" rx="{h}" ry="{h*0.18}" fill="#9fd67f"/>' + blades


def _forest(cx, cy, s):
    h = s / 2
    return _tree(cx - h * 0.5, cy + h * 0.1, s * 0.55) + _tree(cx + h * 0.5, cy + h * 0.1, s * 0.55) + _tree(cx, cy - h * 0.2, s * 0.6)


def _girl(cx, cy, s, cloak=RED):
    """a child in a red cloak with a hood (Red Riding Hood)."""
    h = s / 2
    return (f'<polygon points="{cx},{cy-h*0.75} {cx-h*0.55},{cy+h*0.95} {cx+h*0.55},{cy+h*0.95}" fill="{cloak}" {SW}/>'
            f'<circle cx="{cx}" cy="{cy-h*0.45}" r="{h*0.36}" fill="{cloak}" {SW}/>'
            f'<circle cx="{cx}" cy="{cy-h*0.4}" r="{h*0.25}" fill="#f2c9a0" stroke="{INK}" stroke-width="1.6"/>'
            f'<circle cx="{cx-h*0.09}" cy="{cy-h*0.43}" r="{h*0.04}" fill="{INK}"/><circle cx="{cx+h*0.09}" cy="{cy-h*0.43}" r="{h*0.04}" fill="{INK}"/>'
            f'<rect x="{cx+h*0.35}" y="{cy+h*0.15}" width="{h*0.4}" height="{h*0.28}" fill="#d9a85b" {SW}/>')


def _wolf(cx, cy, s):
    return pkpic("dog", cx, cy, s, "#8f969e")


def _xmark(cx, cy, s, col=RED):
    h = s / 2
    return (f'<line x1="{cx-h*0.6}" y1="{cy-h*0.6}" x2="{cx+h*0.6}" y2="{cy+h*0.6}" stroke="{col}" stroke-width="{h*0.3}" stroke-linecap="round"/>'
            f'<line x1="{cx+h*0.6}" y1="{cy-h*0.6}" x2="{cx-h*0.6}" y2="{cy+h*0.6}" stroke="{col}" stroke-width="{h*0.3}" stroke-linecap="round"/>')


def _star(cx, cy, s, col=YEL):
    import math
    h = s / 2
    pts = " ".join(f'{cx+math.cos(math.pi*(-0.5+i/5))*(h if i % 2 == 0 else h*0.45):.1f},{cy+math.sin(math.pi*(-0.5+i/5))*(h if i % 2 == 0 else h*0.45):.1f}' for i in range(10))
    return f'<polygon points="{pts}" fill="{col}" {SW}/>'


def _fence(x1, x2, y, s=40):
    out = f'<line x1="{x1}" y1="{y-s*0.15}" x2="{x2}" y2="{y-s*0.15}" stroke="#8a5a2b" stroke-width="4"/><line x1="{x1}" y1="{y+s*0.2}" x2="{x2}" y2="{y+s*0.2}" stroke="#8a5a2b" stroke-width="4"/>'
    x = x1
    while x <= x2:
        out += f'<rect x="{x-4}" y="{y-s*0.45}" width="8" height="{s*0.9}" fill="#b07a3a" stroke="{INK}" stroke-width="1.2"/>'
        x += s * 0.6
    return out


LAND = {"house": _house, "school": _school, "shop": _shop, "tree": _tree, "palm": _palm, "park": _park, "pond": _pond,
        "bush": _bush, "mud": _mud, "river": _river, "cave": _cave, "grass": _grass, "forest": _forest, "girl": _girl,
        "wolf": _wolf, "palms": lambda cx, cy, s: _palm(cx - s * 0.25, cy, s * 0.75) + _palm(cx + s * 0.25, cy + s * 0.05, s * 0.7), "x": _xmark, "star": _star,
        "granny": lambda cx, cy, s: _house(cx, cy, s, "#c9b3e6"),
        "ducks": lambda cx, cy, s: _pond(cx, cy, s, ducks=2)}


def draw(kind, cx, cy, s, col=None):
    _p = pictures.draw(kind, cx, cy, s, col)        # a clearer picture from assets/pictures, if there is one
    if _p:
        return _p
    if kind == "gap":                        # a dashed box: draw something here
        return f'<rect x="{cx-s/2}" y="{cy-s/2}" width="{s}" height="{s}" rx="10" fill="#f4f9ff" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>'
    if kind == "egg":
        # an egg: narrower at the top, a shine and a soft shadow, so it is not read as a plain oval
        rx, ry = s * 0.32, s * 0.42
        d = (f'M{cx:.1f},{cy - ry:.1f} C{cx + rx * 0.78:.1f},{cy - ry:.1f} {cx + rx * 1.06:.1f},{cy + ry * 0.2:.1f} {cx + rx * 0.98:.1f},{cy + ry * 0.36:.1f} '
             f'C{cx + rx * 0.86:.1f},{cy + ry * 0.86:.1f} {cx + rx * 0.4:.1f},{cy + ry:.1f} {cx:.1f},{cy + ry:.1f} '
             f'C{cx - rx * 0.4:.1f},{cy + ry:.1f} {cx - rx * 0.86:.1f},{cy + ry * 0.86:.1f} {cx - rx * 0.98:.1f},{cy + ry * 0.36:.1f} '
             f'C{cx - rx * 1.06:.1f},{cy + ry * 0.2:.1f} {cx - rx * 0.78:.1f},{cy - ry:.1f} {cx:.1f},{cy - ry:.1f} Z')
        return (f'<path d="{d}" fill="#fbeedd" stroke="{INK}" stroke-width="2.6"/>'
                f'<path d="M{cx + rx * 0.55:.1f},{cy + ry * 0.1:.1f} Q{cx + rx * 0.5:.1f},{cy + ry * 0.75:.1f} {cx - rx * 0.2:.1f},{cy + ry * 0.85:.1f}" '
                f'fill="none" stroke="#e3cdb0" stroke-width="{s * 0.06:.1f}" stroke-linecap="round"/>'
                f'<ellipse cx="{cx - rx * 0.4:.1f}" cy="{cy - ry * 0.4:.1f}" rx="{rx * 0.16:.1f}" ry="{ry * 0.22:.1f}" transform="rotate(20 {cx - rx * 0.4:.1f} {cy - ry * 0.4:.1f})" fill="white"/>')
    if kind in LAND:
        return LAND[kind](cx, cy, s)
    return pkpic(kind, cx, cy, s, col)


def land(kind, s=100, col=None):
    """one landmark or picture as its own svg."""
    return svg._svg(s + 10, s + 10, draw(kind, 5 + s / 2, 5 + s / 2, s, col))


# ---------- maps and models ----------
def scene(items, W=420, H=280, style="map", fence=None, write=False):
    """a picture map on paper (style "map") or the same scene built as a model on a wooden tray (style "model").
    items: (kind, fx, fy, s) with fx, fy as fractions of the inside; None kind = a dashed ring (a place to draw)."""
    pad = 12 if style == "map" else 22
    body = ""
    if style == "map":
        body += f'<rect x="3" y="3" width="{W-6}" height="{H-6}" rx="6" fill="{PAPER}" stroke="#8a8f96" stroke-width="2.6"/>'
        body += f'<rect x="{pad}" y="{pad}" width="{W-2*pad}" height="{H-2*pad}" rx="4" fill="#e6f4d9"/>'
    else:
        body += (f'<rect x="7" y="9" width="{W-10}" height="{H-12}" rx="16" fill="#8a5a2b"/>'
                 f'<rect x="3" y="3" width="{W-10}" height="{H-10}" rx="16" fill="#c98f52" stroke="{INK}" stroke-width="2.6"/>'
                 f'<rect x="{pad}" y="{pad}" width="{W-2*pad-8}" height="{H-2*pad-8}" rx="8" fill="{GRASS}" stroke="#7a5230" stroke-width="2"/>')
    iw, ih = W - 2 * pad - (0 if style == "map" else 8), H - 2 * pad - (0 if style == "map" else 8)
    if fence:
        body += _fence(pad + 8, pad + iw - 8, pad + ih * fence, 36)
    for kind, fx, fy, s in items:
        cx, cy = pad + iw * fx, pad + ih * fy
        if kind is None:
            body += f'<circle cx="{cx}" cy="{cy}" r="{s/2}" fill="#f4f9ff" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>'
        else:
            body += draw(kind, cx, cy, s)
    out = svg._svg(W, H, body)
    return _w(out) if write else out


def start_mark(x, y, d=1):
    """where a route starts (picture fixes, 4 Dec): a green dot and an arrow pointing the way to go (d=1 right, -1 left)."""
    x2 = x + d * 46
    return (f'<line x1="{x + d * 12}" y1="{y}" x2="{x2 - d * 12}" y2="{y}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
            f'<polygon points="{x2 - d * 16},{y - 10} {x2},{y} {x2 - d * 16},{y + 10}" fill="{INK}"/>'
            f'<circle cx="{x}" cy="{y}" r="11" fill="{GRN}" stroke="{INK}" stroke-width="2"/>')


def road(stops, W=560, H=220, gap_at=(), write=False, path=False, trace=False, start_lbl=None, start=False):
    """a straight road across the page (a route map) with landmarks along it, in order from left to right.
    stops: (kind, side) with side "up" or "down"; gap_at = indexes drawn as a dashed box (draw it here);
    trace = a dotted line along the road to trace with a finger or pencil."""
    ry, rh = H * 0.5, H * 0.16
    body = (f'<rect x="3" y="3" width="{W-6}" height="{H-6}" rx="6" fill="{PAPER}" stroke="#8a8f96" stroke-width="2.6"/>'
            f'<rect x="10" y="{ry-rh/2}" width="{W-20}" height="{rh}" fill="{ROAD}" stroke="{INK}" stroke-width="2"/>')
    if not trace:
        body += f'<line x1="18" y1="{ry}" x2="{W-18}" y2="{ry}" stroke="white" stroke-width="3" stroke-dasharray="16 12"/>'
    n = len(stops)
    step = (W - 40) / n
    s = min(step * 0.86, (H - rh) / 2 - 16)
    for i, (kind, sd) in enumerate(stops):
        cx = 20 + step * (i + 0.5)
        cy = ry - rh / 2 - s / 2 - 4 if sd == "up" else ry + rh / 2 + s / 2 + 4
        if i in gap_at:
            # a box big enough to draw in (Ana, 11 Dec): the whole half above or below the road, about 1.6 stops wide
            # (it grows into a neighbour's slot only when that slot is empty on this side of the road)
            free = lambda j: 0 <= j < n and (stops[j][1] != sd or not stops[j][0]) and j not in gap_at
            lft = cx - step * (0.5 + (0.3 if free(i - 1) else 0)) + 4; rgt = cx + step * (0.5 + (0.3 if free(i + 1) else 0)) - 4
            gx, gw, gh = max(13, lft), min(W - 13, rgt) - max(13, lft), (H - rh) / 2 - 14
            gy = 10 if sd == "up" else ry + rh / 2 + 4
            body += f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="10" fill="#f4f9ff" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>'
        elif kind:
            body += draw(kind, cx, cy, s)
    if trace:
        body += (f'<line x1="26" y1="{ry}" x2="{W-26}" y2="{ry}" stroke="{INK}" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>'
                 f'<circle cx="26" cy="{ry}" r="9" fill="{GRN}" stroke="{INK}" stroke-width="1.6"/>')
    if start:
        body += start_mark(26, ry)
    out = svg._svg(W, H, body)
    return _w(out) if (write or trace or gap_at) else out


def story_map(stops, W=600, H=300, trace=False, walker=None, write=False, start=False):
    """a winding path across a page from the first stop to the last, with each stop beside the path
    (a story map: read it in order). walker = a picture (e.g. "girl") at the start."""
    n = len(stops)
    xs = [40 + (W - 80) * i / (n - 1) for i in range(n)]
    ys = [H * (0.62 if i % 2 == 0 else 0.42) for i in range(n)]
    d = f'M{xs[0]},{ys[0]}' + "".join(f' Q{(xs[i-1]+xs[i])/2},{ys[i-1] + (35 if i % 2 else -35)} {xs[i]},{ys[i]}' for i in range(1, n))
    body = (f'<rect x="3" y="3" width="{W-6}" height="{H-6}" rx="8" fill="#eaf5dd" stroke="#8a8f96" stroke-width="2.6"/>'
            f'<path d="{d}" fill="none" stroke="#d9c49a" stroke-width="26" stroke-linecap="round"/>')
    if trace:
        body += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>'
    s = min((W - 80) / (n - 1) * 0.95, H * 0.36)
    for i, kind in enumerate(stops):
        if kind is None:
            continue
        cy = ys[i] - s / 2 - 16 if i % 2 == 0 else ys[i] + s / 2 + 16
        cy = max(s / 2 + 8, min(H - s / 2 - 8, cy))
        cx = max(s / 2 + 8, min(W - s / 2 - 8, xs[i]))
        body += draw(kind, cx, cy, s)
    if walker:
        body += draw(walker, xs[0] + s * 0.45, ys[0] + s * 0.1, s * 0.62)
    if start:
        body += start_mark(xs[0], ys[0])
    out = svg._svg(W, H, body)
    return _w(out) if (write or trace) else out


def room(items, W=420, H=300, write=False):
    """a classroom map from above: walls, a door and windows, items at fractions of the room. None = a dashed spot."""
    body = (f'<rect x="10" y="10" width="{W-20}" height="{H-20}" fill="#fff8e7" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="{W*0.42}" y="{H-16}" width="{W*0.16}" height="12" fill="#fff8e7"/>'
            f'<path d="M{W*0.42},{H-10} A{W*0.16},{W*0.16} 0 0 1 {W*0.58},{H-10-W*0.16}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="5 4"/>'
            f'<line x1="{W*0.58}" y1="{H-10}" x2="{W*0.58}" y2="{H-10-W*0.16}" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="{W*0.2}" y="6" width="{W*0.18}" height="8" fill="#9fd3f5" stroke="{INK}" stroke-width="1.4"/>'
            f'<rect x="{W*0.62}" y="6" width="{W*0.18}" height="8" fill="#9fd3f5" stroke="{INK}" stroke-width="1.4"/>')
    for kind, fx, fy, s in items:
        cx, cy = 10 + (W - 20) * fx, 10 + (H - 20) * fy
        if kind is None:
            # a box big enough to draw in (Ana, 11 Dec): the whole half above or below the road, about 1.6 stops wide
            # (it grows into a neighbour's slot only when that slot is empty on this side of the road)
            free = lambda j: 0 <= j < n and (stops[j][1] != sd or not stops[j][0]) and j not in gap_at
            lft = cx - step * (0.5 + (0.3 if free(i - 1) else 0)) + 4; rgt = cx + step * (0.5 + (0.3 if free(i + 1) else 0)) - 4
            gx, gw, gh = max(13, lft), min(W - 13, rgt) - max(13, lft), (H - rh) / 2 - 14
            gy = 10 if sd == "up" else ry + rh / 2 + 4
            body += f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="10" fill="#f4f9ff" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>'
        elif kind == "carpet":
            body += f'<rect x="{cx-s*0.7}" y="{cy-s*0.45}" width="{s*1.4}" height="{s*0.9}" rx="10" fill="#f6b8d0" {SW}/><rect x="{cx-s*0.55}" y="{cy-s*0.32}" width="{s*1.1}" height="{s*0.64}" rx="8" fill="none" stroke="#c2185b" stroke-width="2"/>'
        elif kind == "table":
            body += f'<rect x="{cx-s*0.55}" y="{cy-s*0.35}" width="{s*1.1}" height="{s*0.7}" rx="6" fill="#d9a85b" {SW}/>' + "".join(
                f'<circle cx="{cx+dx*s*0.4}" cy="{cy+dy*s*0.52}" r="{s*0.12}" fill="#5b8def" stroke="{INK}" stroke-width="1.4"/>' for dx in (-1, 1) for dy in (-1, 1))
        elif kind == "shelf":
            body += f'<rect x="{cx-s*0.6}" y="{cy-s*0.2}" width="{s*1.2}" height="{s*0.4}" fill="#8a5a2b" {SW}/>' + "".join(
                f'<rect x="{cx-s*0.5+i*s*0.25}" y="{cy-s*0.14}" width="{s*0.18}" height="{s*0.28}" fill="{c}"/>' for i, c in enumerate((RED, BLU, YEL, GRN)))
        else:
            body += draw(kind, cx, cy, s)
    out = svg._svg(W, H, body)
    return _w(out) if write else out


def arrow(w=70, h=40):
    return svg._svg(w, h, f'<line x1="4" y1="{h/2}" x2="{w-16}" y2="{h/2}" stroke="{INK}" stroke-width="5"/>'
                          f'<polygon points="{w-20},{h/2-12} {w-2},{h/2} {w-20},{h/2+12}" fill="{INK}"/>')


def opts(*svgs, gap=26, pad=10, write=False, first=0):
    """pictures side by side, each in its own box (to circle one). first: the first letter (1 = B) for a second row."""
    out = lettered(*[frame(s, pad=pad) for s in svgs], gap=gap, first=first)
    return _w(out) if write else out


# ---------- deepen understanding: boats, marbles, ten frames ----------
MCOL = ["#e8524a", "#5b8def", "#3fae5a", "#f2c300", "#7b4bb7", "#f28c28", "#e85d9a", "#2bb3a6", "#8a5a2b", "#555"]


def boat(n, W=300, H=170, sink=False, size=1.0, water=True):
    """a foil boat with n marbles on the water; sink=True: tipped and low in the water."""
    bw = W * 0.62 * size
    by = H * 0.55 + (H * 0.12 if sink else 0)
    cx = W / 2
    body = ""
    rot = ' transform="rotate(-12 %s %s)"' % (cx, by) if sink else ""
    hull = (f'<path d="M{cx-bw/2},{by-H*0.16} L{cx+bw/2},{by-H*0.16} L{cx+bw*0.4},{by+H*0.08} L{cx-bw*0.4},{by+H*0.08} Z" fill="#d7dbe0" stroke="#6b7178" stroke-width="2.6"/>'
            f'<path d="M{cx-bw*0.42},{by-H*0.1} L{cx-bw*0.2},{by-H*0.02} L{cx+bw*0.05},{by-H*0.09} L{cx+bw*0.3},{by-H*0.01}" fill="none" stroke="#f5f6f8" stroke-width="2"/>')
    r = min(H * 0.07, bw / (2.6 * max(n, 1)) if n > 6 else H * 0.07)
    mar = ""
    per = n if n <= 6 else (n + 1) // 2
    for i in range(n):
        row, col = (0, i) if n <= 6 else (i // per, i % per)
        k = per if row == 0 or n <= 6 else n - per
        mx = cx + (col - (k - 1) / 2) * r * 2.3
        my = by - H * 0.16 - r * 0.9 - row * r * 1.9
        mar += f'<circle cx="{mx}" cy="{my}" r="{r}" fill="{MCOL[i % 10]}" stroke="{INK}" stroke-width="1.4"/><circle cx="{mx-r*0.35}" cy="{my-r*0.35}" r="{r*0.25}" fill="white" opacity="0.7"/>'
    body += f'<g{rot}>{hull}{mar}</g>'
    if water:
        wy = H * 0.6
        body += (f'<path d="M0,{wy} Q{W*0.125},{wy-8} {W*0.25},{wy} T{W*0.5},{wy} T{W*0.75},{wy} T{W},{wy} L{W},{H} L0,{H} Z" fill="#7cc4f0" opacity="0.85" stroke="#3b8fc9" stroke-width="2"/>')
    return svg._svg(W, H, body)


def marbles(n, s=40, gap=10, per=10):
    rows = (n + per - 1) // per
    body = ""
    for i in range(n):
        cx, cy = 4 + s / 2 + (i % per) * (s + gap), 4 + s / 2 + (i // per) * (s + gap)
        body += f'<circle cx="{cx}" cy="{cy}" r="{s/2}" fill="{MCOL[i % 10]}" stroke="{INK}" stroke-width="1.6"/><circle cx="{cx-s*0.17}" cy="{cy-s*0.17}" r="{s*0.12}" fill="white" opacity="0.7"/>'
    return svg._svg(8 + min(n, per) * (s + gap) - gap, 8 + rows * (s + gap) - gap, body)


def tenframe(n=0, s=60, col=RED, write=False):
    """a ten frame (2 rows of 5) with n counters."""
    body = ""
    for i in range(10):
        x, y = 4 + (i % 5) * s, 4 + (i // 5) * s
        body += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        if i < n:
            body += f'<circle cx="{x+s/2}" cy="{y+s/2}" r="{s*0.36}" fill="{col}" stroke="{INK}" stroke-width="1.6"/>'
    body += '<g data-cell="0"></g>'   # always a box to color, not a number box (data-cell marker, not an off-white fill)
    out = svg._svg(5 * s + 8, 2 * s + 8, body)
    return _w(out) if write else out


def legged(kind, cx, cy, s, legs):
    """an animal with its legs clearly drawn (2 or 4 legs; 0 for a fish)."""
    h = s / 2
    out = ""
    if legs:
        xs = [-0.25, 0.2] if legs == 2 else [-0.5, -0.25, 0.25, 0.5]
        out += "".join(f'<line x1="{cx+x*h}" y1="{cy+h*0.35}" x2="{cx+x*h}" y2="{cy+h*0.95}" stroke="{INK}" stroke-width="{max(3, h*0.09)}" stroke-linecap="round"/>' for x in xs)
    body = {"hen": lambda: (f'<ellipse cx="{cx}" cy="{cy+h*0.1}" rx="{h*0.62}" ry="{h*0.45}" fill="#fffaf0" {SW}/>'
                            f'<circle cx="{cx+h*0.5}" cy="{cy-h*0.4}" r="{h*0.3}" fill="#fffaf0" {SW}/>'
                            f'<path d="M{cx+h*0.38},{cy-h*0.7} l{h*0.1},{-h*0.15} l{h*0.1},{h*0.12} l{h*0.1},{-h*0.12} l{h*0.05},{h*0.18} Z" fill="{RED}"/>'
                            f'<polygon points="{cx+h*0.78},{cy-h*0.45} {cx+h},{cy-h*0.36} {cx+h*0.78},{cy-h*0.28}" fill="{ORG}"/>'
                            f'<circle cx="{cx+h*0.55}" cy="{cy-h*0.46}" r="{h*0.06}" fill="{INK}"/>'
                            f'<path d="M{cx-h*0.6},{cy} Q{cx-h},{cy-h*0.4} {cx-h*0.75},{cy+h*0.25}" fill="#fffaf0" {SW}/>'),
            "goat": lambda: (f'<ellipse cx="{cx}" cy="{cy+h*0.1}" rx="{h*0.7}" ry="{h*0.35}" fill="#e9e2d4" {SW}/>'
                             f'<ellipse cx="{cx+h*0.75}" cy="{cy-h*0.3}" rx="{h*0.25}" ry="{h*0.2}" fill="#e9e2d4" {SW}/>'
                             f'<path d="M{cx+h*0.68},{cy-h*0.48} Q{cx+h*0.6},{cy-h*0.85} {cx+h*0.4},{cy-h*0.8}" fill="none" stroke="{INK}" stroke-width="3"/>'
                             f'<circle cx="{cx+h*0.82}" cy="{cy-h*0.34}" r="{h*0.05}" fill="{INK}"/>'),
            "fish": lambda: pkpic("fish", cx, cy, s),
            "camel": lambda: (f'<ellipse cx="{cx}" cy="{cy+h*0.1}" rx="{h*0.7}" ry="{h*0.3}" fill="#d9a85b" {SW}/>'
                              f'<ellipse cx="{cx-h*0.1}" cy="{cy-h*0.15}" rx="{h*0.35}" ry="{h*0.3}" fill="#d9a85b" {SW}/>'
                              f'<path d="M{cx+h*0.55},{cy} L{cx+h*0.75},{cy-h*0.55} L{cx+h*0.98},{cy-h*0.55}" fill="none" stroke="#d9a85b" stroke-width="{h*0.18}" stroke-linecap="round"/>'
                              f'<circle cx="{cx+h*0.85}" cy="{cy-h*0.6}" r="{h*0.04}" fill="{INK}"/>'),
            }[kind]()
    return out + body


def animal(kind, legs, s=110):
    return svg._svg(s + 10, s + 10, legged(kind, 5 + s / 2, 5 + s / 2, s, legs))


# ---------- patterns and relationships: number rods ----------
RODCOL = {1: "#f5e3b8", 2: "#e8524a", 3: "#7ccf6a", 4: "#b07fd6", 5: "#f2d13a", 6: "#2e8b57", 7: "#555", 8: "#8a5a2b", 9: "#4a86e8", 10: "#f28c28"}


def rod(n, u=40, h=None, col=None, x=0, y=0, ghost=False):
    """one number rod n units long (drawn as one bar with faint unit marks)."""
    h = h or u * 0.9
    c = col or RODCOL[n]
    if ghost:
        return f'<rect x="{x}" y="{y}" width="{n*u}" height="{h}" rx="4" fill="#f4f9ff" stroke="{BLU}" stroke-width="2.6" stroke-dasharray="8 6"/>'
    return (f'<rect x="{x}" y="{y}" width="{n*u}" height="{h}" rx="4" fill="{c}" stroke="{INK}" stroke-width="2.4"/>'
            f'<rect x="{x+3}" y="{y+3}" width="{n*u-6}" height="{h*0.22}" rx="3" fill="white" opacity="0.35"/>')


def rods(rows, u=40, gap=16, start=True, offsets=None):
    """rows of rods, each row a list of rod lengths (or (length, color)); all rows start at one line unless offsets."""
    h = u * 0.9
    W = max(sum((r if isinstance(r, int) else r[0]) for r in row) for row in rows) * u + max(offsets or [0]) * u
    body = ""
    for j, row in enumerate(rows):
        x = 4 + (offsets[j] * u if offsets else 0)
        y = 4 + j * (h + gap)
        for r in row:
            n, c = (r, None) if isinstance(r, int) else r
            ghost = c == "ghost"
            body += rod(n, u, h, None if ghost else c, x, y, ghost=ghost)
            x += n * u
    if start and not offsets:
        body += f'<line x1="4" y1="0" x2="4" y2="{len(rows)*(h+gap)-gap+8}" stroke="{BLU}" stroke-width="3"/>'
    return svg._svg(W + 8, len(rows) * (h + gap) - gap + 8, body)


def story_map2(stops, W=420, H=420, trace=False, walker=None, write=False, start=False):
    """a story map whose path snakes in 2 rows (left to right, then down, then right to left), so the pictures can be
    big in a half-width cell. The first half of the stops sit above the top path, the rest below the bottom path."""
    n = len(stops)
    top = (n + 1) // 2
    y1, y2, xl, xr = H * 0.36, H * 0.66, 44, W - 44
    d = (f'M{xl},{y1} L{xr - 30},{y1} Q{xr + 26},{y1} {xr + 26},{(y1 + y2) / 2} Q{xr + 26},{y2} {xr - 30},{y2} L{xl},{y2}')
    body = (f'<rect x="3" y="3" width="{W-6}" height="{H-6}" rx="8" fill="#eaf5dd" stroke="#8a8f96" stroke-width="2.6"/>'
            f'<path d="{d}" fill="none" stroke="#d9c49a" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>')
    if trace:
        body += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>'
    s = min((xr - xl) / top * 0.86, y1 - 26 - 8)
    for i, kind in enumerate(stops):
        if i < top:
            cx, cy = xl + (xr - xl) * (i + 0.5) / top, y1 - 22 - s / 2
        else:
            slot = n - 1 - i                 # the last stop sits at the end of the path (bottom left)
            cx, cy = xl + (xr - xl) * (slot + 0.5) / top, y2 + 22 + s / 2
        if kind:
            body += draw(kind, cx, cy, s)
    if walker:
        body += draw(walker, xl + 4, y1 + 2, s * 0.62)
    if start:
        body += start_mark(xl, y1)
    out = svg._svg(W, H, body)
    return _w(out) if (write or trace) else out


def pat(kinds, s=60, gap=10):
    """a repeating pattern in a row, then a dashed box for what comes next (tinted, so it reads as a picture gap)."""
    body = "".join(draw(k, 4 + s / 2 + i * (s + gap), 4 + s / 2, s) for i, k in enumerate(kinds))
    x = 4 + len(kinds) * (s + gap)
    body += (f'<rect x="{x}" y="4" width="{s}" height="{s}" rx="10" fill="#f4f9ff" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>'
             f'<text x="{x+s/2}" y="{4+s*0.72}" {_F} font-size="{s*0.6}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>')
    return svg._svg(x + s + 4, s + 8, body)
