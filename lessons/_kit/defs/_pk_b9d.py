"""Shared drawings for the PK4 (WRM Reception) lessons of batch 9d: Summer Block 5 Step 7 (Give instructions to build)
and Step 8 (Explore mapping).
Not a lesson (name starts with _). Big, simple, uncluttered pictures for 4-year-olds (SPED / ELL): a small-world farm
scene (tree, fence pen, hay, animals placed by position words), two matching scenes with a screen between them, mini
hay scenes, cube towers, and a top-down school map (car park, road, school, playground, pitch, garden) with rings,
routes and a pointing marker."""
import svg
from defs._pk_a import pkpic, MORE, _tree, side, stack, frame, INK, BLU, _F
from defs._k_addition import RED, YEL, GRN, K

BRN = "#8a5a2b"


# ---------- new picture kinds ----------
def _hen(cx, cy, h, col):
    c = col or "#c8743a"
    return (f'<line x1="{cx-h*0.15}" y1="{cy+h*0.45}" x2="{cx-h*0.2}" y2="{cy+h*0.95}" stroke="{YEL}" stroke-width="3"/>'
            f'<line x1="{cx+h*0.2}" y1="{cy+h*0.45}" x2="{cx+h*0.25}" y2="{cy+h*0.95}" stroke="{YEL}" stroke-width="3"/>'
            f'<polygon points="{cx-h*0.55},{cy-h*0.1} {cx-h*0.98},{cy-h*0.45} {cx-h*0.85},{cy+h*0.15}" fill="{c}" {K}/>'
            f'<ellipse cx="{cx-h*0.05}" cy="{cy+h*0.12}" rx="{h*0.62}" ry="{h*0.45}" fill="{c}" {K}/>'
            f'<circle cx="{cx+h*0.45}" cy="{cy-h*0.38}" r="{h*0.3}" fill="{c}" {K}/>'
            f'<path d="M{cx+h*0.3},{cy-h*0.66} q{h*0.1},-{h*0.2} {h*0.18},0 q{h*0.1},-{h*0.2} {h*0.18},0" fill="{RED}" stroke="{INK}" stroke-width="1.2"/>'
            f'<polygon points="{cx+h*0.72},{cy-h*0.42} {cx+h*0.98},{cy-h*0.32} {cx+h*0.72},{cy-h*0.24}" fill="{YEL}" stroke="{INK}" stroke-width="1.2"/>'
            f'<circle cx="{cx+h*0.52}" cy="{cy-h*0.42}" r="{h*0.07}" fill="{INK}"/>'
            f'<path d="M{cx-h*0.4},{cy+h*0.05} Q{cx},{cy+h*0.4} {cx+h*0.25},{cy+h*0.05}" fill="none" stroke="{INK}" stroke-width="1.6"/>')


def _hay(cx, cy, h, col):
    w, hh = h * 1.9, h * 1.2
    x, y = cx - w / 2, cy - hh / 2
    straw = "".join(f'<line x1="{x+w*f}" y1="{y+4}" x2="{x+w*f+4}" y2="{y+hh-4}" stroke="#c99a1e" stroke-width="2"/>'
                    for f in (0.15, 0.32, 0.5, 0.68, 0.85))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{hh}" rx="6" fill="{col or "#f2c94c"}" {K}/>' + straw +
            f'<line x1="{x+w*0.25}" y1="{y}" x2="{x+w*0.25}" y2="{y+hh}" stroke="#9c5a1e" stroke-width="3"/>'
            f'<line x1="{x+w*0.75}" y1="{y}" x2="{x+w*0.75}" y2="{y+hh}" stroke="#9c5a1e" stroke-width="3"/>')


MORE["hen"] = _hen
MORE["hay"] = _hay


# ---------- the farm scene (Give instructions to build) ----------
def farm(items=(), W=600, H=300, s=92, write=False):
    """a small-world farm: a tree on the left, a fence pen on the right, grass. items = [(kind, where)];
    where: under_tree, next_tree, next_fence, in_pen, on_hay, front_hay, behind_hay. kind "hay" is the bale;
    on/front/behind hay assume the hay is next to the fence. kind None draws nothing (the place stays empty)."""
    gy = H - 26
    hx = W * 0.56                       # the hay spot (next to the fence)
    px0, px1 = W * 0.7, W - 10          # the pen
    spots = {"under_tree": (W * 0.25, gy - s / 2), "next_tree": (W * 0.4, gy - s / 2), "next_fence": (hx, gy - s / 2),
             "in_pen": ((px0 + px1) / 2, gy - s / 2 - 4), "on_hay": (hx, gy - s * 0.78 - s * 0.42),
             "front_hay": (hx - s * 0.15, gy - s / 2 + 12), "behind_hay": (hx + s * 0.25, gy - s * 0.7)}
    back, mid, front = "", "", ""
    hay = [k for k, w in items if k == "hay"]
    for kind, where in items:
        if not kind:
            continue
        x, y = spots[where]
        if kind == "hay":
            mid += pkpic("hay", hx, gy - s * 0.39, s * 1.3)
        elif where == "behind_hay":
            back += pkpic(kind, x, y, s)
        elif where == "in_pen":
            back += pkpic(kind, x, y, s)
        else:
            front += pkpic(kind, x, y, s)
    ground = f'<rect x="0" y="{gy}" width="{W}" height="{H-gy}" fill="#bfe3a0"/><line x1="0" y1="{gy}" x2="{W}" y2="{gy}" stroke="#6aa84f" stroke-width="3"/>'
    tree = _tree(W * 0.02, gy - H * 0.92, W * 0.3, H * 0.92)
    # the pen: back rail, then whatever is inside, then front posts and rails
    rails = lambda dy: f'<rect x="{px0}" y="{gy-dy}" width="{px1-px0}" height="9" fill="#b07a3a" stroke="{INK}" stroke-width="1.5"/>'
    posts = "".join(f'<rect x="{px0+i*(px1-px0-12)/4}" y="{gy-s*1.05}" width="12" height="{s*1.05}" fill="#a0692e" stroke="{INK}" stroke-width="1.5"/>' for i in range(5))
    pen_back = f'<rect x="{px0+6}" y="{gy-s*0.95}" width="{px1-px0-12}" height="7" fill="#c9a06a"/>'
    pen_front = posts + rails(s * 0.85) + rails(s * 0.45)
    body = ground + tree + pen_back + back + pen_front + mid + front
    return svg._svg(W, H, body, ) if not write else svg._svg(W, H, body).replace('<svg ', '<svg data-write="1" ', 1)


def screen_pair(a, b, label_a="Leader", label_b="Builder"):
    """two scenes with a tall screen between them (the builder cannot see the leader's scene)."""
    def lab(inner, t):
        return stack(inner, svg._svg(220, 40, f'<text x="110" y="30" {_F} font-size="28" font-weight="700" fill="{INK}" text-anchor="middle">{t}</text>'), gap=4)
    scr = svg._svg(40, 300, f'<rect x="6" y="4" width="28" height="292" rx="4" fill="#c49a6c" stroke="{INK}" stroke-width="2.5"/>')
    return side(lab(a, label_a), scr, lab(b, label_b), gap=14)


def hay_mini(kind, where, W=260, H=210, s=96):
    """just the hay and one animal: on top of, in front of, behind or next to the hay."""
    gy = H - 14
    hx = W / 2
    body = f'<line x1="4" y1="{gy}" x2="{W-4}" y2="{gy}" stroke="#6aa84f" stroke-width="4"/>'
    hay = pkpic("hay", hx, gy - s * 0.42, s)
    if where == "on":
        body += hay + pkpic(kind, hx, gy - s * 0.84 - s * 0.42, s * 0.85)
    elif where == "front":
        body += hay + pkpic(kind, hx - s * 0.1, gy - s * 0.4 + 6, s * 0.85)
    elif where == "behind":
        body += pkpic(kind, hx + s * 0.3, gy - s * 0.66, s * 0.85) + hay
    else:   # next to
        body += pkpic("hay", hx - s * 0.5, gy - s * 0.42, s) + pkpic(kind, hx + s * 0.75, gy - s * 0.42, s * 0.85)
    return svg._svg(W, H, body)


def ctower(cols, s=64):
    """a cube tower, bottom cube first in cols."""
    n = len(cols)
    body = ""
    for j, c in enumerate(cols):
        y = 4 + (n - 1 - j) * s
        body += (f'<rect x="4" y="{y}" width="{s}" height="{s}" rx="4" fill="{c or "white"}" stroke="{INK}" stroke-width="2.4"'
                 + (' stroke-dasharray="7 5"' if not c else '') + '/>')
    return svg._svg(s + 8, n * s + 8, body)


def pencil_h(L, col=BLU, h=34):
    """a pencil lying down, L long (point on the right)."""
    return svg._svg(L + 8, h + 8, f'<rect x="4" y="4" width="{L-h}" height="{h}" fill="{col}" {K}/>'
                                  f'<rect x="4" y="4" width="{h*0.4}" height="{h}" fill="#f4a6b8" {K}/>'
                                  f'<polygon points="{4+L-h},4 {4+L},{4+h/2} {4+L-h},{4+h}" fill="#f3d9b1" {K}/>'
                                  f'<polygon points="{4+L-h*0.3},{4+h*0.35} {4+L},{4+h/2} {4+L-h*0.3},{4+h*0.65}" fill="{INK}"/>')


# ---------- the school map (Explore mapping): seen from above ----------
MAPW, MAPH = 400, 520
AREAS = {   # name: (x, y, w, h)
    "car park": (14, 14, 240, 110), "garden": (268, 14, 118, 110), "road": (0, 138, 400, 60),
    "school": (14, 226, 180, 140), "playground": (208, 226, 146, 140), "pitch": (14, 382, 372, 124)}


def _car(x, y, col):
    return (f'<rect x="{x}" y="{y}" width="30" height="52" rx="9" fill="{col}" {K}/>'
            f'<rect x="{x+5}" y="{y+9}" width="20" height="11" rx="3" fill="#dff2ff" stroke="{INK}" stroke-width="1.2"/>'
            f'<rect x="{x+5}" y="{y+34}" width="20" height="9" rx="3" fill="#dff2ff" stroke="{INK}" stroke-width="1.2"/>')


def _treetop(cx, cy, r):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#3f9b3a" stroke="#24601f" stroke-width="2"/>'
            f'<circle cx="{cx-r*0.3}" cy="{cy-r*0.3}" r="{r*0.35}" fill="#6cc25f"/>')


def _palmtop(cx, cy, r):
    import math
    fr = "".join(f'<ellipse cx="{cx+math.cos(a)*r*0.5:.1f}" cy="{cy+math.sin(a)*r*0.5:.1f}" rx="{r*0.55}" ry="{r*0.2}" '
                 f'transform="rotate({math.degrees(a):.0f} {cx+math.cos(a)*r*0.5:.1f} {cy+math.sin(a)*r*0.5:.1f})" fill="#4caf50" stroke="#24601f" stroke-width="1.5"/>'
                 for a in [i * 2 * math.pi / 7 for i in range(7)])
    return fr + f'<circle cx="{cx}" cy="{cy}" r="{r*0.18}" fill="#8a5a2b"/>'


def school_map(rings=(), route=None, hand=None, blank=None, cars=5, write=False, W=MAPW, H=MAPH):
    """a school in Qatar seen from above. rings: area names to ring in blue; route: list of (x, y) for a dashed path
    with an arrow; hand: an area name to point at (a big blue arrow); blank: an area name left as plain sand (to draw in)."""
    b = f'<rect x="0" y="0" width="{W}" height="{H}" fill="#efe3c6" stroke="{INK}" stroke-width="3"/>'
    x, y, w, h = AREAS["car park"]
    b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#b9bec5" stroke="{INK}" stroke-width="2"/>'
    for i in range(6):
        b += f'<line x1="{x+12+i*43}" y1="{y+6}" x2="{x+12+i*43}" y2="{y+68}" stroke="white" stroke-width="3"/>'
    for i, c in enumerate([RED, BLU, YEL, "#eeeeee", GRN][:cars]):
        b += _car(x + 18 + i * 43, y + 12, c)
    x, y, w, h = AREAS["garden"]
    b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#bfe3a0" stroke="{INK}" stroke-width="2"/>'
    b += _palmtop(x + 59, y + 32, 28) + _palmtop(x + 59, y + 80, 26)
    x, y, w, h = AREAS["road"]
    b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#55595f"/>'
    b += "".join(f'<rect x="{12+i*56}" y="{y+h/2-3}" width="30" height="6" fill="white"/>' for i in range(7))
    b += f'<rect x="300" y="{y+2}" width="56" height="{h-4}" fill="#55595f"/>'
    b += "".join(f'<rect x="{304+i*14}" y="{y+4}" width="8" height="{h-8}" fill="white"/>' for i in range(4))   # a crossing
    b += f'<rect x="0" y="{y+h}" width="{W}" height="16" fill="#d8cbb0"/>'                                              # a footpath
    b += f'<rect x="362" y="{y+h}" width="26" height="{AREAS["pitch"][1]-y-h}" fill="#d8cbb0"/>'                     # a path down to the pitch
    x, y, w, h = AREAS["school"]
    if blank != "school":
        b += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f6efe0" stroke="{INK}" stroke-width="3"/>'
              f'<rect x="{x+12}" y="{y+12}" width="{w-24}" height="{h-24}" fill="none" stroke="#c9b48a" stroke-width="2"/>'
              f'<rect x="{x+30}" y="{y+40}" width="26" height="20" fill="#c9ccd1" stroke="{INK}" stroke-width="1.5"/>'
              f'<rect x="{x+120}" y="{y+90}" width="26" height="20" fill="#c9ccd1" stroke="{INK}" stroke-width="1.5"/>'
              f'<rect x="{x+w/2-20}" y="{y-10}" width="40" height="14" fill="{BRN}" stroke="{INK}" stroke-width="1.5"/>')   # the door
    x, y, w, h = AREAS["playground"]
    if blank != "playground":
        b += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#f28c6b" stroke="{INK}" stroke-width="2.5"/>'
              f'<circle cx="{x+46}" cy="{y+46}" r="30" fill="#ffd84a" stroke="{INK}" stroke-width="2.5"/>'
              f'<circle cx="{x+46}" cy="{y+46}" r="12" fill="#f28c6b" stroke="{INK}" stroke-width="2"/>'
              f'<rect x="{x+98}" y="{y+16}" width="30" height="108" rx="6" fill="#5b8def" stroke="{INK}" stroke-width="2.5"/>'
              f'<rect x="{x+98}" y="{y+16}" width="30" height="28" fill="#2f4f9f" stroke="{INK}" stroke-width="2"/>'
              f'<rect x="{x+14}" y="{y+90}" width="64" height="38" fill="#e8d7a8" stroke="{INK}" stroke-width="2"/>')
    x, y, w, h = AREAS["pitch"]
    if blank != "pitch":
        b += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#5fb85a" stroke="{INK}" stroke-width="2.5"/>'
              f'<rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h-20}" fill="none" stroke="white" stroke-width="3"/>'
              f'<line x1="{x+w/2}" y1="{y+10}" x2="{x+w/2}" y2="{y+h-10}" stroke="white" stroke-width="3"/>'
              f'<circle cx="{x+w/2}" cy="{y+h/2}" r="24" fill="none" stroke="white" stroke-width="3"/>'
              f'<rect x="{x+4}" y="{y+h/2-22}" width="10" height="44" fill="white" stroke="{INK}" stroke-width="1"/>'
              f'<rect x="{x+w-14}" y="{y+h/2-22}" width="10" height="44" fill="white" stroke="{INK}" stroke-width="1"/>')
    for n in rings:
        x, y, w, h = AREAS[n]
        b += f'<rect x="{x-8}" y="{y-8}" width="{w+16}" height="{h+16}" rx="16" fill="none" stroke="{BLU}" stroke-width="6" stroke-dasharray="14 8"/>'
    if route:
        d = "M" + " L".join(f"{px},{py}" for px, py in route)
        (ex, ey), (fx, fy) = route[-1], route[-2]
        b += f'<path d="{d}" fill="none" stroke="#d6336c" stroke-width="7" stroke-dasharray="14 9" stroke-linejoin="round"/>'
        import math
        a = math.atan2(ey - fy, ex - fx)
        p = lambda r, da: f"{ex+math.cos(a+da)*r:.1f},{ey+math.sin(a+da)*r:.1f}"
        b += f'<polygon points="{ex+math.cos(a)*10:.1f},{ey+math.sin(a)*10:.1f} {p(22, 2.6)} {p(22, -2.6)}" fill="#d6336c"/>'
        sx, sy = route[0]
        b += f'<circle cx="{sx}" cy="{sy}" r="11" fill="#d6336c" stroke="white" stroke-width="3"/>'
    if hand:
        x, y, w, h = AREAS[hand]
        tx, ty = x + w / 2, y + h / 2
        b += (f'<line x1="{tx+70}" y1="{ty+70}" x2="{tx+18}" y2="{ty+18}" stroke="{BLU}" stroke-width="12" stroke-linecap="round"/>'
              f'<polygon points="{tx+4},{ty+4} {tx+42},{ty+14} {tx+14},{ty+42}" fill="{BLU}"/>')
    s = svg._svg(W, H, b)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


# routes on the map (dashed path, start dot, arrow at the end)
ROUTE_GARDEN = [(104, 218), (104, 206), (328, 206), (328, 112)]       # school door, footpath, crossing, garden
ROUTE_PITCH = [(104, 218), (104, 206), (375, 206), (375, 400), (320, 400)]                    # school door, footpath, pitch


def table_views(s=1.0):
    """a table seen from the side and from above (with 2 plates), each in its own card."""
    side_v = svg._svg(220, 170, f'<rect x="20" y="60" width="180" height="16" rx="4" fill="#b07a3a" {K}/>'
                               f'<rect x="32" y="76" width="14" height="86" fill="#b07a3a" {K}/><rect x="174" y="76" width="14" height="86" fill="#b07a3a" {K}/>'
                               f'<ellipse cx="80" cy="56" rx="34" ry="7" fill="white" {K}/><ellipse cx="140" cy="56" rx="34" ry="7" fill="white" {K}/>')
    top_v = svg._svg(220, 170, f'<rect x="20" y="25" width="180" height="120" rx="8" fill="#b07a3a" {K}/>'
                              f'<circle cx="75" cy="85" r="34" fill="white" {K}/><circle cx="145" cy="85" r="34" fill="white" {K}/>'
                              f'<circle cx="75" cy="85" r="22" fill="none" stroke="#c9ccd1" stroke-width="2"/><circle cx="145" cy="85" r="22" fill="none" stroke="#c9ccd1" stroke-width="2"/>')
    return side_v, top_v
