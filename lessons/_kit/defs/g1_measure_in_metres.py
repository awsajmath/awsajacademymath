"""G1 · Measure in metres (WRM Year 2 · Spring Block 3 · Step 2; CCSS 1.MD.A.2, 2.MD.A.1).
Sources: the WRM teaching slides (Rashid's table, 1 cm or 1 m, longer or shorter than 1 m, desk 2 m, door, cow and giraffe to
the nearest metre), the worksheet (sort objects, Rashid's shed with one metre stick, lion, door, choose the unit, Rashid and Joud)
and the Guide D (gate: measure in cm from 0; protect 1 m stick, longer or shorter than 1 m, whole meters).
Site title keeps WRM spelling; every other word uses US spelling (meter, centimeter).
Pictures are our own: meter sticks drawn end to end (red and yellow, then blue and white, so each stick shows), a meter
tape with 0 m at the start, and objects from a school in Qatar (desk, rug, bench, whiteboard, door, date palm)."""
import svg
from lessons import BOX, SBOX, _gd, coins_svg
from defs._cc_b1 import fr, big, choices, vis, outline, reg
from defs._cc_b2 import measure

F = 'font-family="Andika, sans-serif"'
INK, RED, YEL, BLU, WHT = "#222", "#d62828", "#f2c300", "#2f6fd1", "#ffffff"
QRED = "#c0392b"
M = fr("{B} m")


def _big(pic, k):
    """show a picture k times bigger on the sheet (same drawing, larger width and height)."""
    import re
    m = re.search(r'width="([\d.]+)" height="([\d.]+)">', pic)
    w, h = float(m.group(1)), float(m.group(2))
    return pic.replace(m.group(0), f'width="{w * k:.0f}" height="{h * k:.0f}">', 1)


# ---------------------------------------------------------------- meter sticks and tapes
def _stick_h(x, y, P, k=0, h=22, label=True, ghost=False):
    """one horizontal meter stick from x to x + P: 10 blocks of 10 cm, alternating colors; k picks the color pair."""
    a, b = (RED, YEL) if k % 2 == 0 else (BLU, WHT)
    if ghost:
        s = f'<rect x="{x}" y="{y}" width="{P}" height="{h}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-dasharray="7 5"/>'
    else:
        s = "".join(f'<rect x="{x + i * P / 10:.1f}" y="{y}" width="{P / 10:.1f}" height="{h}" fill="{a if i % 2 == 0 else b}"/>' for i in range(10))
        s += f'<rect x="{x}" y="{y}" width="{P}" height="{h}" fill="none" stroke="{INK}" stroke-width="2.6"/>'
    if label:
        s += f'<text x="{x + P / 2:.1f}" y="{y + h + 24}" {F} font-size="22" font-weight="700" text-anchor="middle">1 m</text>'
    return s


def _stick_v(x, yg, P, k=0, w=22, label=True):
    """one vertical meter stick standing on the ground line yg (bottom), P tall."""
    a, b = (RED, YEL) if k % 2 == 0 else (BLU, WHT)
    s = "".join(f'<rect x="{x}" y="{yg - (i + 1) * P / 10:.1f}" width="{w}" height="{P / 10:.1f}" fill="{a if i % 2 == 0 else b}"/>' for i in range(10))
    s += f'<rect x="{x}" y="{yg - P}" width="{w}" height="{P}" fill="none" stroke="{INK}" stroke-width="2.6"/>'
    if label:
        s += f'<text x="{x + w + 8}" y="{yg - P / 2 + 8:.1f}" {F} font-size="22" font-weight="700">1 m</text>'
    return s


def _tape_h(x, y, n, P, h=30):
    """a horizontal meter tape 0 m .. n m: tick marks every 10 cm, long tick marks and labels at each meter."""
    s = f'<rect x="{x - 6}" y="{y}" width="{n * P + 12}" height="{h}" fill="#fff8d6" stroke="{INK}" stroke-width="2.4"/>'
    for i in range(n * 10 + 1):
        tx = x + i * P / 10
        L = h if i % 10 == 0 else (h * 0.55 if i % 5 == 0 else h * 0.35)
        s += f'<line x1="{tx:.1f}" y1="{y}" x2="{tx:.1f}" y2="{y + L:.1f}" stroke="{INK}" stroke-width="{2.6 if i % 10 == 0 else 1.3}"/>'
        if i % 10 == 0:
            s += f'<text x="{tx:.1f}" y="{y + h + 26}" {F} font-size="22" font-weight="700" text-anchor="middle">{i // 10} m</text>'
    return s


def _tape_v(x, yg, n, P, w=30):
    """a vertical meter tape, 0 m on the ground line, labels on the left."""
    s = f'<rect x="{x}" y="{yg - n * P - 6}" width="{w}" height="{n * P + 6}" fill="#fff8d6" stroke="{INK}" stroke-width="2.4"/>'
    for i in range(n * 10 + 1):
        ty = yg - i * P / 10
        L = w if i % 10 == 0 else (w * 0.55 if i % 5 == 0 else w * 0.35)
        s += f'<line x1="{x + w - L:.1f}" y1="{ty:.1f}" x2="{x + w}" y2="{ty:.1f}" stroke="{INK}" stroke-width="{2.6 if i % 10 == 0 else 1.3}"/>'
        if i % 10 == 0:
            s += f'<text x="{x - 8}" y="{ty + 8:.1f}" {F} font-size="22" font-weight="700" text-anchor="end">{i // 10} m</text>'
    return s


def _dash_v(x, y1, y2):
    return f'<line x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2:.1f}" stroke="{QRED}" stroke-width="2.4" stroke-dasharray="6 4"/>'


def _dash_h(x1, x2, y):
    return f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" stroke="{QRED}" stroke-width="2.4" stroke-dasharray="6 4"/>'


# ---------------------------------------------------------------- objects lying down (x0..x1, bottom yb)
def _flat(kind, x0, x1, yb):
    w = x1 - x0
    if kind == "table":  # a long table / desk: top board and 2 legs; length is the board
        return (f'<rect x="{x0}" y="{yb - 70}" width="{w}" height="14" rx="3" fill="#c98a4b" stroke="{INK}" stroke-width="2.4"/>'
                f'<rect x="{x0 + 10}" y="{yb - 56}" width="12" height="56" fill="#a86c34" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{x1 - 22}" y="{yb - 56}" width="12" height="56" fill="#a86c34" stroke="{INK}" stroke-width="2"/>'), 70
    if kind == "desk":
        return (f'<rect x="{x0}" y="{yb - 64}" width="{w}" height="14" rx="3" fill="#7fb3e0" stroke="{INK}" stroke-width="2.4"/>'
                f'<rect x="{x0 + 8}" y="{yb - 50}" width="10" height="50" fill="#8c8c8c" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{x1 - 18}" y="{yb - 50}" width="10" height="50" fill="#8c8c8c" stroke="{INK}" stroke-width="2"/>'), 64
    if kind == "rug":
        s = f'<rect x="{x0}" y="{yb - 34}" width="{w}" height="34" fill="#c94f4f" stroke="{INK}" stroke-width="2.4"/>'
        s += f'<rect x="{x0 + 8}" y="{yb - 27}" width="{w - 16}" height="20" fill="none" stroke="#f2c300" stroke-width="3"/>'
        for i in range(1, 6):
            cx = x0 + w * i / 6
            s += f'<polygon points="{cx - 8:.1f},{yb - 17} {cx:.1f},{yb - 25} {cx + 8:.1f},{yb - 17} {cx:.1f},{yb - 9}" fill="#f2c300"/>'
        return s, 34
    if kind == "bench":
        return (f'<rect x="{x0}" y="{yb - 46}" width="{w}" height="12" rx="3" fill="#3f9d5a" stroke="{INK}" stroke-width="2.4"/>'
                f'<rect x="{x0}" y="{yb - 66}" width="{w}" height="10" rx="3" fill="#3f9d5a" stroke="{INK}" stroke-width="2.4"/>'
                f'<rect x="{x0 + 14}" y="{yb - 34}" width="9" height="34" fill="#555" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{x1 - 23}" y="{yb - 34}" width="9" height="34" fill="#555" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{x0 + 14}" y="{yb - 56}" width="7" height="10" fill="#555"/><rect x="{x1 - 21}" y="{yb - 56}" width="7" height="10" fill="#555"/>'), 66
    if kind == "whiteboard":
        return (f'<rect x="{x0}" y="{yb - 84}" width="{w}" height="76" rx="3" fill="#ffffff" stroke="#7a7a7a" stroke-width="6"/>'
                f'<rect x="{x0}" y="{yb - 84}" width="{w}" height="76" rx="3" fill="none" stroke="{INK}" stroke-width="1.5"/>'
                f'<rect x="{x0 + w * 0.3:.1f}" y="{yb - 8}" width="{w * 0.4:.1f}" height="8" fill="#9aa5b1" stroke="{INK}" stroke-width="1.5"/>'
                f'<path d="M{x0 + 30} {yb - 55} q 30 -20 60 0 t 60 0" fill="none" stroke="{BLU}" stroke-width="3"/>'), 84
    if kind == "rope":
        s = f'<rect x="{x0}" y="{yb - 22}" width="{w}" height="14" rx="7" fill="#d9b26f" stroke="{INK}" stroke-width="2.4"/>'
        for i in range(1, int(w // 16)):
            s += f'<line x1="{x0 + i * 16}" y1="{yb - 22}" x2="{x0 + i * 16 + 8}" y2="{yb - 8}" stroke="#a5824a" stroke-width="2"/>'
        return s, 22
    if kind == "wall":  # a brick wall in the playground
        s = f'<rect x="{x0}" y="{yb - 70}" width="{w}" height="70" fill="#e3a26f" stroke="{INK}" stroke-width="2.4"/>'
        for r in range(1, 5):
            y = yb - 70 + r * 14
            s += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#b5703f" stroke-width="1.5"/>'
        for r in range(5):
            off = 0 if r % 2 == 0 else 20
            for i in range(int((w - off) // 40) + 1):
                xx = x0 + off + i * 40
                if x0 < xx < x1:
                    s += f'<line x1="{xx}" y1="{yb - 70 + r * 14}" x2="{xx}" y2="{yb - 56 + r * 14}" stroke="#b5703f" stroke-width="1.5"/>'
        return s, 70
    raise KeyError(kind)


def sticks_pic(kind, n, P=84):
    """an object exactly n meters long, n meter sticks end to end under it, dashed lines from its ends."""
    x0 = 18
    yb = 96
    body, oh = _flat(kind, x0, x0 + n * P, yb)
    sy = yb + 26
    for i in range(n):
        body += _stick_h(x0 + i * P, sy, P, k=i)
    body += _dash_v(x0, yb - oh / 2, sy + 22) + _dash_v(x0 + n * P, yb - oh / 2, sy + 22)
    return svg._svg(x0 * 2 + n * P, sy + 54, body)


def tape_pic(kind, length, n, P=84):
    """an object `length` meters long (may be a decimal: nearest meter) above a meter tape 0..n m."""
    x0 = 46
    yb = 96
    body, oh = _flat(kind, x0, x0 + length * P, yb)
    ty = yb + 24
    body += _tape_h(x0, ty, n, P)
    body += _dash_v(x0, yb - oh / 2, ty + 30) + _dash_v(x0 + length * P, yb - oh / 2, ty + 30)
    return svg._svg(x0 * 2 + n * P, ty + 64, body)


def iterate_pic(n=3, P=84):
    """Rashid's ONE meter stick moved along a wall: solid stick first, then dashed outlines where it goes next, chalk marks."""
    x0 = 18
    yb = 96
    body, oh = _flat("wall", x0, x0 + n * P, yb)
    sy = yb + 34
    for i in range(n):
        body += _stick_h(x0 + i * P, sy, P, k=0, ghost=i > 0, label=False)
        body += f'<text x="{x0 + i * P + P / 2:.1f}" y="{sy + 46}" {F} font-size="20" font-weight="700" text-anchor="middle">{["1st", "2nd", "3rd", "4th"][i]}</text>'
    for i in range(1, n):  # curved arrow: lift the stick and move it on
        xa, xb = x0 + (i - 1) * P + P * 0.55, x0 + i * P + P * 0.45
        body += (f'<path d="M{xa:.1f} {sy - 4} Q {(xa + xb) / 2:.1f} {sy - 30} {xb:.1f} {sy - 4}" fill="none" stroke="{BLU}" stroke-width="2.6"/>'
                 f'<polygon points="{xb:.1f},{sy - 3} {xb - 11:.1f},{sy - 11} {xb - 3:.1f},{sy - 15}" fill="{BLU}"/>')
    for i in range(n + 1):  # chalk marks on the ground
        body += f'<line x1="{x0 + i * P}" y1="{sy - 8}" x2="{x0 + i * P}" y2="{sy + 30}" stroke="{QRED}" stroke-width="3"/>'
    return svg._svg(x0 * 2 + n * P, sy + 56, body)


# ---------------------------------------------------------------- standing objects (centered at cx, ground yg, height hp px)
def _stand(kind, cx, yg, hp):
    if kind == "chair":
        w = hp * 0.55
        x = cx - w / 2
        return (f'<rect x="{x:.1f}" y="{yg - hp:.1f}" width="{w * 0.16:.1f}" height="{hp:.1f}" fill="#e46a6a" stroke="{INK}" stroke-width="2.4"/>'
                f'<rect x="{x:.1f}" y="{yg - hp:.1f}" width="{w:.1f}" height="{hp * 0.35:.1f}" rx="5" fill="#f08c8c" stroke="{INK}" stroke-width="2.4"/>'
                f'<rect x="{x:.1f}" y="{yg - hp * 0.52:.1f}" width="{w:.1f}" height="{hp * 0.09:.1f}" fill="#e46a6a" stroke="{INK}" stroke-width="2.4"/>'
                f'<rect x="{x + w * 0.84:.1f}" y="{yg - hp * 0.43:.1f}" width="{w * 0.16:.1f}" height="{hp * 0.43:.1f}" fill="#e46a6a" stroke="{INK}" stroke-width="2.4"/>')
    if kind == "bookcase":
        w = hp * 0.5
        x = cx - w / 2
        s = f'<rect x="{x:.1f}" y="{yg - hp:.1f}" width="{w:.1f}" height="{hp:.1f}" fill="#b07a46" stroke="{INK}" stroke-width="2.6"/>'
        cols = ["#2f6fd1", "#d62828", "#3f9d5a", "#f2c300", "#8e5cc2"]
        for r in range(4):
            y0 = yg - hp + 8 + r * (hp - 16) / 4
            hh = (hp - 16) / 4 - 6
            s += f'<rect x="{x + 7:.1f}" y="{y0:.1f}" width="{w - 14:.1f}" height="{hh:.1f}" fill="#f3e3c8" stroke="{INK}" stroke-width="1.5"/>'
            for b in range(5):
                bw = (w - 20) / 6
                s += f'<rect x="{x + 10 + b * bw * 1.15:.1f}" y="{y0 + hh * 0.25:.1f}" width="{bw:.1f}" height="{hh * 0.75:.1f}" fill="{cols[(b + r) % 5]}" stroke="{INK}" stroke-width="1"/>'
        return s
    if kind == "door":
        w = hp * 0.45
        x = cx - w / 2
        return (f'<rect x="{x:.1f}" y="{yg - hp:.1f}" width="{w:.1f}" height="{hp:.1f}" fill="#c0392b" stroke="{INK}" stroke-width="2.6"/>'
                f'<rect x="{x + w * 0.14:.1f}" y="{yg - hp * 0.93:.1f}" width="{w * 0.72:.1f}" height="{hp * 0.38:.1f}" fill="none" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{x + w * 0.14:.1f}" y="{yg - hp * 0.48:.1f}" width="{w * 0.72:.1f}" height="{hp * 0.4:.1f}" fill="none" stroke="{INK}" stroke-width="2"/>'
                f'<circle cx="{x + w * 0.82:.1f}" cy="{yg - hp * 0.5:.1f}" r="5" fill="#f2c300" stroke="{INK}" stroke-width="1.5"/>')
    if kind == "bag":
        w = hp * 0.85
        x = cx - w / 2
        return (f'<path d="M{cx - w * 0.25:.1f} {yg - hp * 0.86:.1f} q {w * 0.25:.1f} {-hp * 0.3:.1f} {w * 0.5:.1f} 0" fill="none" stroke="{INK}" stroke-width="4"/>'
                f'<rect x="{x:.1f}" y="{yg - hp * 0.86:.1f}" width="{w:.1f}" height="{hp * 0.86:.1f}" rx="12" fill="#2f6fd1" stroke="{INK}" stroke-width="2.6"/>'
                f'<rect x="{x + w * 0.15:.1f}" y="{yg - hp * 0.45:.1f}" width="{w * 0.7:.1f}" height="{hp * 0.32:.1f}" rx="6" fill="#5b93e6" stroke="{INK}" stroke-width="2"/>')
    if kind == "palm":
        tw = max(10, hp * 0.05)
        top = yg - hp
        crown = yg - hp * 0.86
        s = f'<polygon points="{cx - tw:.1f},{yg} {cx + tw:.1f},{yg} {cx + tw * 0.6:.1f},{crown:.1f} {cx - tw * 0.6:.1f},{crown:.1f}" fill="#9c6b3c" stroke="{INK}" stroke-width="2.2"/>'
        for i in range(1, 12):
            y = yg - (yg - crown) * i / 12
            s += f'<line x1="{cx - tw * 0.8:.1f}" y1="{y:.1f}" x2="{cx + tw * 0.8:.1f}" y2="{y + 4:.1f}" stroke="#6e4a27" stroke-width="1.6"/>'
        R = hp * 0.2
        for ang, dx in ((-1, -1), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 1)):
            ex = cx + dx * R * (1.3 if ang == 0 else 1.0)
            ey = crown + (R * 0.55 if ang == 1 else (R * 0.15 if ang == 0 else -R * 0.25))
            qy = top if ang == -1 else crown - R * 0.35
            s += f'<path d="M{cx:.1f} {crown:.1f} Q {cx + dx * R * 0.5:.1f} {qy:.1f} {ex:.1f} {ey:.1f}" fill="none" stroke="#2e8b3e" stroke-width="9" stroke-linecap="round"/>'
        s += f'<path d="M{cx:.1f} {crown:.1f} L {cx:.1f} {top:.1f}" stroke="#2e8b3e" stroke-width="9" stroke-linecap="round"/>'
        for i in range(5):
            s += f'<circle cx="{cx - 10 + (i % 3) * 9:.1f}" cy="{crown + 10 + (i // 3) * 9:.1f}" r="5" fill="#c46a1a" stroke="{INK}" stroke-width="1"/>'
        return s
    raise KeyError(kind)


def vs_stick_v(kind, h_m, P=150):
    """an object standing next to ONE meter stick on the same floor: taller or shorter than 1 m?"""
    hp = h_m * P
    H = max(hp, P) + 20
    yg = H
    cx = 30 + hp * 0.45 + 10
    body = _stand(kind, cx, yg, hp)
    sx = cx + hp * 0.45 + 40
    body += _stick_v(sx, yg, P)
    body += f'<line x1="6" y1="{yg}" x2="{sx + 90:.1f}" y2="{yg}" stroke="{INK}" stroke-width="3"/>'
    return svg._svg(round(sx + 96), round(yg + 10), body)


def height_pic(kind, h_m, n, P=78):
    """an object h_m meters tall next to a vertical meter tape 0..n m; a dashed line from its top to the tape."""
    yg = n * P + 20
    tx = 74
    cx = tx + 60 + h_m * P * 0.3
    body = _tape_v(tx, yg, n, P)
    body += _stand(kind, cx, yg, h_m * P)
    body += _dash_h(tx + 30, cx, yg - h_m * P)
    body += f'<line x1="{tx}" y1="{yg}" x2="{cx + h_m * P * 0.35 + 20:.1f}" y2="{yg}" stroke="{INK}" stroke-width="3"/>'
    return svg._svg(round(cx + h_m * P * 0.35 + 26), yg + 8, body)


def m_vs_cm():
    """the Learn picture: a meter stick (1 m = 100 cm) and a 1 cm square."""
    P = 420
    body = _stick_h(20, 20, P, h=30, label=False)
    body += f'<text x="{20 + P / 2}" y="{20 + 30 + 30}" {F} font-size="26" font-weight="700" text-anchor="middle">1 m = 100 cm</text>'
    body += f'<rect x="{20 + P + 40}" y="27" width="16" height="16" fill="{BLU}" stroke="{INK}" stroke-width="2"/>'
    body += f'<text x="{20 + P + 48}" y="80" {F} font-size="26" font-weight="700" text-anchor="middle">1 cm</text>'
    return svg._svg(20 + P + 90, 92, body)


def two_bars():
    body = (f'<rect x="20" y="10" width="300" height="34" rx="6" fill="#f08c8c" stroke="{INK}" stroke-width="2.4"/>'
            f'<rect x="20" y="62" width="190" height="34" rx="6" fill="#7fb3e0" stroke="{INK}" stroke-width="2.4"/>'
            f'<text x="336" y="36" {F} font-size="24" font-weight="700">A</text><text x="226" y="88" {F} font-size="24" font-weight="700">B</text>'
            + _dash_v(20, 4, 102))
    return svg._svg(360, 106, body)


def speech(name, words, w=330):
    """a child with a speech bubble."""
    body = (f'<circle cx="40" cy="62" r="30" fill="#f3c9a0" stroke="{INK}" stroke-width="2.4"/>'
            f'<circle cx="31" cy="58" r="3.5" fill="{INK}"/><circle cx="49" cy="58" r="3.5" fill="{INK}"/>'
            f'<path d="M30 74 q10 8 20 0" fill="none" stroke="{INK}" stroke-width="2.4"/>'
            f'<path d="M12 50 q28 -36 56 0 q-28 -18 -56 0z" fill="#3b2a1a"/>'
            f'<text x="40" y="118" {F} font-size="22" font-weight="700" text-anchor="middle">{name}</text>'
            f'<rect x="86" y="18" width="{w}" height="78" rx="22" fill="#eef5ff" stroke="{INK}" stroke-width="2.4"/>'
            f'<polygon points="88,62 72,70 90,74" fill="#eef5ff" stroke="{INK}" stroke-width="2.4"/>'
            f'<text x="{86 + w / 2}" y="66" {F} font-size="26" text-anchor="middle">{words}</text>')
    return svg._svg(86 + w + 8, 126, body)



# ---------------------------------------------------------------- small pictures of things (choose the unit, sort)
def _icon(kind, x, y, w, h):
    """a thing drawn in the box (x, y, w, h)."""
    cx, cy = x + w / 2, y + h / 2
    if kind == "pencil":
        y0 = cy - 13
        return (f'<rect x="{x + 6}" y="{y0}" width="{w - 46}" height="26" fill="#f2c418" stroke="{INK}" stroke-width="2.2"/>'
                f'<rect x="{x + 6}" y="{y0}" width="14" height="26" fill="#f4a3a3" stroke="{INK}" stroke-width="2.2"/>'
                f'<polygon points="{x + w - 40},{y0} {x + w - 6},{cy} {x + w - 40},{y0 + 26}" fill="#f3d9b1" stroke="{INK}" stroke-width="2.2"/>'
                f'<polygon points="{x + w - 16},{cy - 4} {x + w - 6},{cy} {x + w - 16},{cy + 4}" fill="#333"/>')
    if kind == "spoon":
        return (f'<rect x="{x + 6}" y="{cy - 5}" width="{w * 0.6:.1f}" height="10" rx="5" fill="#cfd6dc" stroke="{INK}" stroke-width="2"/>'
                f'<ellipse cx="{x + w * 0.78:.1f}" cy="{cy}" rx="{w * 0.18:.1f}" ry="{h * 0.2:.1f}" fill="#cfd6dc" stroke="{INK}" stroke-width="2"/>')
    if kind == "bus":
        b = y + h - 14
        s = f'<rect x="{x + 4}" y="{y + 12}" width="{w - 8}" height="{h - 30}" rx="10" fill="#f2c300" stroke="{INK}" stroke-width="2.4"/>'
        for i in range(4):
            s += f'<rect x="{x + 12 + i * (w - 24) / 4:.1f}" y="{y + 20}" width="{(w - 24) / 4 - 6:.1f}" height="{h * 0.25:.1f}" fill="#bfe3ff" stroke="{INK}" stroke-width="1.6"/>'
        s += f'<circle cx="{x + w * 0.25:.1f}" cy="{b}" r="11" fill="#333"/><circle cx="{x + w * 0.75:.1f}" cy="{b}" r="11" fill="#333"/>'
        return s
    if kind == "classroom":
        s = f'<rect x="{x + 4}" y="{y + 4}" width="{w - 8}" height="{h - 8}" fill="#fdf3e1" stroke="{INK}" stroke-width="2.4"/>'
        s += f'<rect x="{x + w * 0.25:.1f}" y="{y + 12}" width="{w * 0.5:.1f}" height="{h * 0.25:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        for i in range(3):
            dx = x + 12 + i * (w - 24) / 3
            s += f'<rect x="{dx:.1f}" y="{y + h * 0.62:.1f}" width="{(w - 24) / 3 - 8:.1f}" height="8" fill="#7fb3e0" stroke="{INK}" stroke-width="1.5"/>'
            s += f'<line x1="{dx + 3:.1f}" y1="{y + h * 0.62 + 8:.1f}" x2="{dx + 3:.1f}" y2="{y + h - 6:.1f}" stroke="{INK}" stroke-width="2"/>'
        return s
    raise KeyError(kind)


def things_row(kinds, cw=170, ch=100):
    """things in a 2 x 2 grid, each with its name under it (students circle the things)."""
    body = ""
    for i, k in enumerate(kinds):
        x, y = 8 + (i % 2) * (cw + 30), 6 + (i // 2) * (ch + 56)
        body += _icon(k, x, y, cw, ch)
        body += f'<text x="{x + cw / 2}" y="{y + ch + 32}" {F} font-size="26" font-weight="700" text-anchor="middle">a {k}</text>'
    return svg._svg(2 * cw + 46, 2 * (ch + 56), body)


def pencil_pic():
    return svg._svg(340, 70, _icon("pencil", 10, 10, 320, 50))


def playground_pic():
    """the school playground: a big sandy ground, a goal, a date palm and a fence."""
    body = f'<rect x="4" y="120" width="452" height="40" fill="#e9d29a" stroke="{INK}" stroke-width="2"/>'
    for i in range(12):
        body += f'<line x1="{12 + i * 38}" y1="70" x2="{12 + i * 38}" y2="120" stroke="#8a8a8a" stroke-width="3"/>'
    body += f'<line x1="8" y1="78" x2="452" y2="78" stroke="#8a8a8a" stroke-width="3"/><line x1="8" y1="104" x2="452" y2="104" stroke="#8a8a8a" stroke-width="3"/>'
    body += f'<rect x="250" y="64" width="120" height="62" fill="none" stroke="#fff" stroke-width="7"/><rect x="250" y="64" width="120" height="62" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    body += _stand("palm", 80, 126, 120)
    body += f'<circle cx="190" cy="138" r="12" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    return svg._svg(460, 166, body)




def door_pic():
    body = f'<rect x="10" y="6" width="200" height="180" fill="#f3e3c8" stroke="{INK}" stroke-width="2"/>' + _stand("door", 110, 186, 160)
    return svg._svg(220, 192, body)


UNIT = choices(["cm", "m"])

# ---------------------------------------------------------------- the lesson
L = dict(
    id="G1_Measure_in_metres", warm_h=30, check_h=46,
    tools=["numberline", "unitmeasure", "ruler"],
    grade="Grade 1",
    title="Measure in meters",
    slug="g1-measure-in-metres",  # site title "Measure in metres"; US spelling on the page (as G2 compare units)
    ican="I can measure long things in meters.",
    ccss="1.MD.A.2, 2.MD.A.1",
    wrm="WRM Year 2 · Spring Block 3 · Step 2",
    student_intro="In this lesson we will measure long things in meters. 1 meter is a long unit.",
    warm4=[
        dict(q=f'Count the sides.{vis(outline(reg(6, rot=30), size=130, fill="green"))}{big("{B}")}', a="6", slide="Count the sides of the shape.",
             strand="Shapes", when="last month", calc=False),
        dict(q='<p class="big">9 + 6 =</p>', a="15", slide="9 + 6 = ___", strand="Add", when="fluency", calc=True),
        dict(q=f'Find the total.{coins_svg([10, 10, 5], grade="Grade 1")}{fr("{B} dh")}', a="25 dh", slide="Find the total: 10 dh, 10 dh and 5 dh.",
             strand="Money", when="last week", calc=False),
        dict(q=f'Add the tens.{vis(svg.base10(6, 0))}{big("60 + 10 = {B}")}', a="70", slide="Add the tens: 60 + 10 = ___",
             strand="Place value", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Find the length.{vis(measure("crayon", 7, "cm", n=10))}{big("{B} cm")}', a="7 cm", slide="Find the length of the crayon: ___ cm"),
        dict(q=f'Start measuring at {SBOX} on a ruler.', a="0", slide="Complete: On a ruler, we start measuring at ___."),
        dict(q=f'Circle the longer one.{vis(two_bars())}{choices(["A", "B"])}', a="A", slide="Circle the longer one: A or B."),
    ],
    intro=dict(
        vocab=[("meter (m)", "a long unit: about 1 big step"), ("meter stick", "a stick that is 1 meter long"), ("longer / shorter", "more length / less length")],
        svg=m_vs_cm(),
        rule="Small things: centimeters. Big things: meters. Start at 0. Put meter sticks end to end: no gaps.",
        stem="The ___ is ___ meters long.",
    ),
    ido=[
        dict(prompt="Find the length of the table.", svg=sticks_pic("table", 2, P=100), work=M, a="2 m",
             notes="THINK ALOUD: “1 meter stick is too short. I put a 2nd stick at the end of the 1st: no gap. 1 m, 2 m. The table is 2 meters long.”"),
        dict(prompt="Compare the chair and 1 m. Circle taller or shorter.", svg=vs_stick_v("chair", 0.8), work=choices(["taller", "shorter"]), a="shorter",
             notes="DO: Stand a real meter stick by a chair, both on the floor. SAY: “The top of the stick is higher. The chair is shorter than 1 m.”"),
    ],
    wedo=[
        dict(prompt="Compare the bookcase and 1 m. Circle taller or shorter.", svg=vs_stick_v("bookcase", 1.8, P=120), work=choices(["taller", "shorter"]), a="taller",
             notes="Partners: A points to the top of the stick, B points to the top of the bookcase. ASK: “Which is higher?” Say the stem together."),
        dict(prompt="Find the height of the door.", svg=height_pic("door", 2, 3), work=M, a="2 m",
             notes="ASK: “Where is 0 m?” (On the floor.) Follow the dashed line from the top of the door to the tape: 2 m."),
        dict(prompt="Find the length of the bench to the nearest meter.", svg=tape_pic("bench", 2.8, 3), work=M, a="about 3 m",
             notes="SAY: “The end is between 2 m and 3 m. It is closer to 3 m. The bench is about 3 m long.”"),
        dict(prompt="Circle the better unit to measure a pencil.", svg=pencil_pic(), work=UNIT, a="cm",
             notes="ASK: “Is a pencil longer than a meter stick?” (No, much shorter.) “Small things: centimeters.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the length of the rug.", svg=sticks_pic("rug", 3), work=M, a="3 m"),
        dict(stars=1, prompt="Compare the school bag and 1 m. Circle taller or shorter.", svg=vs_stick_v("bag", 0.4), work=choices(["taller", "shorter"]), a="shorter"),
        dict(stars=1, prompt="Circle the better unit to measure the playground.", svg=playground_pic(), work=UNIT, a="m"),
        dict(stars=2, prompt="Find the height of the date palm.", svg=height_pic("palm", 4, 5, P=60), work=M, a="4 m"),
        dict(stars=2, prompt="Find the length of the whiteboard to the nearest meter.", svg=tape_pic("whiteboard", 2.2, 3), work=M, a="about 2 m"),
        dict(stars=2, wide=True, prompt="Circle 2 things that are longer than 1 m.", svg=things_row(["pencil", "bus", "spoon", "classroom"]), a="a bus, a classroom"),
        dict(stars=3, prompt="Rashid has only 1 meter stick. Rashid moves it along the wall. Find the length of the wall.", svg=iterate_pic(3), work=M, a="3 m"),
        dict(stars=3, wide=True, prompt="1. Is Omar correct? Circle Yes or No. 2. Circle the right length.", svg=speech("Omar", "My foot is 18 m long.", w=300),
             work=choices(["Yes", "No"]) + choices(["18 cm", "18 m"]), a="No. A foot is small: 18 cm."),
    ],
    exit=[
        dict(prompt="Find the length of the rope.", svg=sticks_pic("rope", 4), work=M, a="4 m"),
        dict(prompt="Circle the better unit to measure the classroom door.", svg=door_pic(), work=UNIT, a="m"),
    ],
)

# ---------------------------------------------------------------- Guide D notes
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Y2 Spring Block 3 Step 2 · Measure in meters"
L["guide_url"] = "https://drive.google.com/file/d/1KwLDvHEJw89TdU5MMdAtCtzonxvINpYG/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Long and tall things are measured in meters (m) with a meter stick; 1 meter is much longer than 1 centimeter: “The ___ is ___ meters long.”</p>
<div class="dnm"><b>Do not miss:</b> big things: meters; small things: centimeters. Start at 0. Meter sticks go end to end: no gaps, no overlaps.</div>
<h4>Key model</h4><p>A real meter stick, laid end to end (or lifted and moved on). Body benchmark: 1 m is about 1 big step, or the width of a door.</p>
<h4>Avoid</h4><p>Converting cm to m (only say 1 m = 100 cm). Kilometers. Mixed units like 1 m 20 cm.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: shapes, add, money, place value.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Measure in cm from 0.</li><li>Start measuring at 0.</li><li>Compare 2 lengths.</li></ul>
<div class="dnm"><b>Gate:</b> if measuring from 0 in cm is not secure, go back to the cm ruler first (WR instructional assistant Pre-teach). Meters build on it.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>meter (m)</b> = a long unit: about 1 big step</li><li><b>meter stick</b> = a stick that is 1 meter long</li><li><b>longer / shorter</b> = more length / less length</li></ul>
<h4>Teacher words</h4><ul><li>“Is it longer or shorter than 1 meter?”</li><li>“How many meter sticks fit along it?”</li><li>“Which unit: cm or m?”</li></ul>
<h4>Routine</h4><p>Hold the meter stick, compare, say it, write it. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A cm ruler is too short for a table: we need a bigger unit.</li><li>Hold up 1 meter stick: “This is 1 meter.”</li><li>Count meter sticks end to end.</li><li>Taller or shorter than 1 m.</li></ol>
<h4>Watch for</h4><ul><li><b>Leaves gaps between sticks:</b> “The next stick starts where the last one ends.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A picks a thing in the room. B says “longer” or “shorter” than 1 m. Check with a real meter stick. Swap.</p>
<h4>Watch for</h4><ul><li><b>Reads the nearest meter wrong:</b> “Is the end closer to 2 m or to 3 m?”</li><li><b>Chooses m for small things:</b> “Is a pencil longer than a meter stick?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a meter stick in view. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: 1 meter stick, longer or shorter than 1 m, whole meters. Leave nearest meter, Rashid's wall and Omar until secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Rope: 4 m. Shows: counts meter sticks end to end.</li><li>Door: m. Shows: chooses the unit for a big thing.</li></ul>
<h4>Show call</h4><p>Show “The classroom door is 2 cm tall.” “Is that correct? Which unit should we use?” (m: a door is taller than you.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The ___ is ___ meters long.” “It is longer / shorter than 1 meter.” “It is a big thing, so I use meters.”</p>
<h4>Support</h4><p>A real meter stick, a cm ruler, masking tape on the floor marked 0 m, 1 m, 2 m, 3 m.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Read each box aloud once. Point to the key word: sides, add, total, tens.",
    tier2="Read every box aloud. Help: touch each side; make 10 (9 + 1 + 5); count the coins on from 10; add 1 rod.",
    tools=[{"k": "coins", "coins": [10, 10, 5], "price": "25 dh"}, {"k": "bundles", "tens": 6, "ones": 0}])
L["learn_guide"] = _gd(intro="In this part we learn 3 words: meter, meter stick, longer and shorter.",
    point="1 meter is a long unit: 100 centimeters fill 1 meter stick. We use meters for big things, so we need fewer units.",
    ell="Pre-teach 3 words with real things: hold a meter stick (“meter”), take 1 big step (“about 1 meter”), show a fingertip (“about 1 centimeter”).",
    student="“The ___ is ___ meters long.” Rehearse: choral, partner, on your own.",
    tier2="Let students hold the meter stick and lay it on the floor. Mark 0 m and 1 m with tape. Walk 1 big step beside it.",
    tools=[{"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 10}, {"k": "numberline", "from": 0, "to": 3, "labels": "all", "jumps": [[0, 1, "1 m"], [1, 2, "1 m"], [2, 3, "1 m"]]}])


def NL(n, hide=True, to=None):
    """a number line 0..to with n jumps of 1 m (one per meter stick)."""
    return {"k": "numberline", "from": 0, "to": to or n, "labels": "all", "jumps": [[i, i + 1, "1 m"] for i in range(n)],
            "marks": [{"at": n, "show": "?"}] if hide else [n]}


def CMP(name, tenths, tall=False):
    """unitmeasure: the object beside a 1 m stick (lengths in tenths of a meter, so 10 = 1 m)."""
    d = {"k": "unitmeasure", "items": [{"name": name, "len": tenths, "color": "blue"}, {"name": "1 m stick", "len": 10, "color": "red"}]}
    if tall:
        d["mode"] = "height"
    return d


for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we measure a crayon in centimeters.", steps=["Check: the crayon starts at 0.", "Look at the tip.", "Read 7. Write 7 cm."],
        tools=[{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 7, "object": "crayon"}],
        point="Measure in cm from 0 (last lesson).", say="“Where does it start? Where does it end?”", ell="Frame: “The crayon is 7 cm long.”",
        tier2="Measure a real crayon on a cm ruler.", watch="Writing 8 (the next number). Response: “Read the number at the tip.”",
        stuck="Gate: if measuring in cm from 0 is shaky, run the WR instructional assistant Pre-teach before meters."),
    _gd(intro="In this problem we find where we start measuring.", steps=["Find the first mark on the ruler.", "It is 0.", "Write 0."],
        tools=[{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 4}],
        point="Start at 0.", say="“Where do we start measuring?”", ell="Frame: “We start at 0.”", tier2="Point to 0 on a real ruler and a meter stick.",
        watch="Writing 1. Response: “Look before the 1. The first mark is 0.”"),
    _gd(intro="In this problem we compare 2 lengths.", steps=["The bars start at the same place.", "Look at the ends.", "Circle A: it goes further."],
        tools=[{"k": "unitmeasure", "items": [{"name": "A", "len": 8, "color": "red"}, {"name": "B", "len": 5, "color": "blue"}]}],
        point="Compare lengths: line up the starts.", say="“Which one goes further?”", ell="Gesture: hands apart for “longer”.", tier2="Line up 2 real strips.",
        watch="Circling the higher bar. Response: “Longer is about the ends, not up or down.”"),
]): p["guide"] = g

for p, g in zip(L["ido"], [
    _gd(intro="In this problem we measure a table with meter sticks.",
        steps=["Put the 1st stick at the start of the table.", "Put the 2nd stick at its end: no gap.", "Count the sticks: 1 m, 2 m.", "Write 2 m."],
        tools=[NL(2)],
        point="Meter sticks go end to end, with no gaps and no overlaps. Each stick is 1 m, so 2 sticks are 2 m.", say="“1 meter, 2 meters.”",
        student="“The table is 2 meters long.”", ell="Point to each stick as you say “1 meter”.", tier2="Lay 2 real meter sticks along a table.",
        watch="Writing 20 (counting the red and yellow blocks). Response: “Count the sticks, not the blocks. Each stick is 1 m.”"),
    _gd(intro="In this problem we compare a chair with 1 meter.",
        steps=["Stand the stick next to the chair.", "Both start on the floor.", "Look at the tops.", "Circle shorter."],
        tools=[CMP("chair", 8, tall=True)],
        point="Height: both start on the floor (that is 0). Compare the tops.", say="“The top of the stick is higher.”",
        student="“The chair is shorter than 1 meter.”", ell="Gesture: hand high for “taller”, hand low for “shorter”.",
        tier2="Stand a real meter stick by a real chair.", watch="Saying taller because the chair is wider. Response: “Taller is about the top.”"),
]): p["guide"] = g

for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we compare a bookcase with 1 meter.",
        steps=["Both stand on the floor.", "Find the top of the stick.", "Find the top of the bookcase.", "Circle taller."],
        tools=[CMP("bookcase", 18, tall=True)],
        point="Taller than 1 m: the top is above the top of the stick.", say="“Which top is higher?”", student="“The bookcase is taller than 1 meter.”",
        ell="Partners say the stem together.", tier2="Stand by a meter stick: “Are you taller than 1 m?”",
        watch="Comparing the widths. Response: “Look up. Which top is higher?”"),
    _gd(intro="In this problem we find the height of a door.",
        steps=["Find 0 m on the floor.", "Follow the dashed line from the top of the door.", "Read 2 m.", "Write 2 m."],
        tools=[{"k": "numberline", "from": 0, "to": 3, "labels": "all", "marks": [{"at": 2, "show": "?"}]}],
        point="Height starts at 0 on the floor. A door is about 2 m: a good benchmark.", say="“Where is 0 m?”", student="“The door is 2 meters tall.”",
        ell="Frame: “The door is ___ meters tall.”", tier2="Hold 2 meter sticks up by the classroom door.",
        watch="Reading 3 m (the top of the tape). Response: “Follow the dashed line. Where does it touch?”"),
    _gd(intro="In this problem we find the length of a bench to the nearest meter.",
        steps=["The bench starts at 0 m.", "The end is between 2 m and 3 m.", "It is closer to 3 m.", "Write 3 m."],
        tools=[{"k": "numberline", "from": 0, "to": 3, "step": 0.5, "labels": [0, 1, 2, 3], "marks": [2.8]}],
        point="Nearest meter: the closest whole meter to the end.", say="“Is the end closer to 2 m or to 3 m?”", student="“The bench is about 3 meters long.”",
        ell="Teach “closer”: show with 2 fingers.", tier2="Point to 2 m and 3 m. Count the small marks to each.",
        watch="Writing 2 (the meter before). Response: “Count the small marks to 2 m and to 3 m. Which is fewer?”"),
    _gd(intro="In this problem we choose cm or m for a pencil.",
        steps=["Think: is a pencil longer than a meter stick?", "No: it is much shorter.", "Small things: cm.", "Circle cm."],
        tools=[{"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 15, "object": "pencil"}],
        point="Choose the unit by size: small things in cm, big things in m.", say="“Is a pencil longer than a meter stick?”",
        student="“A pencil is small, so I use centimeters.”", ell="Gesture: fingers close for cm, arms wide for m.", tier2="Hold a pencil by a meter stick.",
        watch="Circling m. Response: “How many pencils fit along 1 meter stick? Lots. So a pencil is small.”"),
]): p["guide"] = g

for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we measure a rug with meter sticks.", steps=["Count the meter sticks.", "Say: 1 m, 2 m, 3 m.", "Write 3 m."],
        tools=[NL(3)],
        point="★ Meter sticks laid end to end with no gaps: each stick is 1 m, so 3 sticks is 3 m.", tell="“Count the sticks, not the blocks.”", ell="Frame: “The rug is 3 meters long.”",
        tier2="Lay 3 real meter sticks on the floor.", watch="Writing 30. Response: “Each stick is 1 m. How many sticks?”"),
    _gd(intro="In this problem we compare a school bag with 1 meter.", steps=["Both stand on the floor.", "Look at the tops.", "Circle shorter."],
        tools=[CMP("school bag", 4, tall=True)],
        point="★ The bag does not reach the top of the meter stick, so it is shorter than 1 m.", tell="“Look at the tops.”", ell="Frame: “The bag is shorter than 1 meter.”", tier2="Stand a real bag by a meter stick.",
        watch="Circling taller. Response: “Which top is higher?”"),
    _gd(intro="In this problem we choose cm or m for the playground.", steps=["Think: is the playground big or small?", "It is big.", "Circle m."],
        tools=[{"k": "numberline", "from": 0, "to": 10, "labels": "all"}],
        point="★ A playground is much longer than 1 meter stick, so we measure it in meters.", tell="“Big thing: meters. Small thing: centimeters.”", ell="Gesture: arms wide for “big”.",
        tier2="Forced choice: show a fingertip (cm) and a big step (m).", watch="Circling cm. Response: “How many big steps across the playground?”"),
    _gd(intro="In this problem we find the height of a date palm.",
        steps=["Find 0 m on the ground.", "Follow the dashed line from the top.", "Read 4 m.", "Write 4 m."],
        tools=[{"k": "numberline", "from": 0, "to": 5, "labels": "all", "marks": [{"at": 4, "show": "?"}]}],
        point="★★ The scale starts at 0 m at the bottom, so the top of the palm is at 4 m.", tell="“Follow the dashed line to the tape.”", ell="Frame: “The palm is 4 meters tall.”",
        tier2="Cover the tape above 4 m with paper.", watch="Writing 5 (the top of the tape). Response: “Where does the dashed line touch?”"),
    _gd(intro="In this problem we find the length of a whiteboard to the nearest meter.",
        steps=["The whiteboard starts at 0 m.", "The end is between 2 m and 3 m.", "It is closer to 2 m.", "Write 2 m."],
        tools=[{"k": "numberline", "from": 0, "to": 3, "step": 0.5, "labels": [0, 1, 2, 3], "marks": [2.2]}],
        point="★★ The end of the whiteboard is closer to 2 m than to 3 m, so it is about 2 m.", tell="“Is the end closer to 2 m or to 3 m?”", ell="Frame: “It is about 2 meters long.”",
        tier2="Count the small marks to 2 m and to 3 m.", watch="Writing 3. Response: “Count the marks back to 2 m. Is it closer?”"),
    _gd(intro="In this problem we find things longer than 1 meter.",
        steps=["Read each word.", "Think: is it longer than a meter stick?", "Circle a bus and a classroom."],
        tools=[{"k": "unitmeasure", "items": [{"name": "pencil", "len": 2, "color": "yellow"}, {"name": "1 m stick", "len": 10, "color": "red"}]}],
        point="★★ Estimate with 1 m as the benchmark.", tell="“Picture a meter stick. Is it longer?”", ell="Read the 4 words aloud. Show a picture of each.",
        tier2="Hold a meter stick: “Is a spoon longer than this?”", watch="Circling a pencil. Response: “Hold a pencil by the meter stick. Which is longer?”"),
    _gd(intro="In this problem Rashid moves 1 meter stick along a wall.",
        steps=["Rashid puts the stick down and marks the end.", "Rashid moves the stick to the mark.", "Count the moves: 1 m, 2 m, 3 m.", "Write 3 m."],
        tools=[NL(3)],
        point="★★★ One stick can measure a long thing: mark the end, move it, count.", tell="“Count each place the stick goes.”",
        ell="Frame: “The wall is 3 meters long.”", tier2="Act it out: 1 meter stick, chalk marks, move 3 times.",
        watch="Writing 1 (only 1 stick). Response: “Rashid moved it. Count the places: 1st, 2nd, 3rd.”", reveals="Understands iterating 1 unit. Skip if overloaded."),
    _gd(intro="In this problem Omar says his foot is 18 m long.",
        steps=["Think: is a foot longer than a meter stick?", "No: a foot is small.", "Circle No.", "Circle 18 cm."],
        tools=[{"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 18}],
        point="★★★ Check that the unit makes sense.", tell="“Is a foot as long as 18 meter sticks?”", ell="Frame: “Omar is wrong. A foot is about 18 cm.”",
        tier2="Put a foot next to a meter stick.", watch="Circling Yes. Response: “18 meter sticks would go across the classroom!”",
        reveals="Has a sense of the size of 1 m and 1 cm. Skip if overloaded."),
]): p["guide"] = g

for p, g in zip(L["exit"], [
    _gd(intro="In this problem we measure a rope with meter sticks.", steps=["Count the sticks.", "Write 4 m."], tools=[NL(4)],
        point="4 meter sticks end to end reach the end of the rope, so the rope is 4 m.", reveals="4 m. Counts meter sticks end to end.", ell="Read the prompt aloud.",
        tier2="Read aloud; allow pointing to each stick.", watch="Writing 40. Note it for tomorrow."),
    _gd(intro="In this problem we choose cm or m for the classroom door.", steps=["A door is big.", "Circle m."], tools=[CMP("door", 20, tall=True)],
        point="A door is taller than a meter stick, so meters fit better than centimeters.", reveals="m. Knows big things are measured in meters.", ell="Read the prompt aloud.",
        tier2="Read the choices aloud.", watch="Circling cm. Note it for tomorrow."),
]): p["guide"] = g


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): support card on every problem, warm-up guides ----------
def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


def _sticks(thing, n):
    return dict(concrete=[f"Lay {n} meter sticks end to end on the floor: no gaps.", f"Put the {thing} (or a strip of tape as long) next to them.", f"Touch each stick and count: {', '.join(f'{i} m' for i in range(1, n + 1))}."],
                visual=[f"Draw a number line from 0 to {n}.", "Draw one jump for each meter stick.", f"Count the jumps: {n} m."],
                say=f"“Each stick is 1 meter. {n} sticks end to end is {n} meters.”",
                tools=[NL(n)])


def _sticks2(thing, n):
    d = _sticks(thing, n)
    d["tools"] = [NL(n), {"k": "numberline", "from": 0, "to": n, "step": 0.5, "labels": "all", "jumps": [[i, i + 1, "1 m"] for i in range(n)]}]
    return d


def _vs(thing, tenths, tall):
    rel = "taller" if tall else "shorter"
    return dict(concrete=["Stand a meter stick on the floor.", f"Stand the {thing} (or one like it) next to it, also on the floor.", f"Look at the tops. The {thing} is {rel}."],
                visual=["Draw a floor line.", f"Draw the stick and the {thing} both standing on it.", f"Draw a line across from the top of the stick: is the {thing} above or below?"],
                say=f"“Same start on the floor. Which top is higher?”", tools=[CMP(thing, tenths, tall=True)])


def _unit(thing, big_):
    u = "meters" if big_ else "centimeters"
    return dict(concrete=["Hold up a meter stick and a 1 cm cube.", f"Ask: is a {thing} longer than the meter stick?", f"{'Yes: many meter sticks fit, so use m.' if big_ else 'No: many cm cubes fit, so use cm.'}"],
                visual=[f"Draw a meter stick and a {thing} side by side.", f"Circle the one that is longer.", f"Big things: m. Small things: cm. Write {('m' if big_ else 'cm')}."],
                say=f"“A {thing} is {'big' if big_ else 'small'}, so we use {u}: we need fewer units.”",
                tools=[{"k": "unitmeasure", "items": [{"name": thing, "len": 20 if big_ else 2, "color": "blue"}, {"name": "1 m stick", "len": 10, "color": "red"}]}])


_sup(L["prereq"][0], concrete=["Put a real crayon on a cm ruler.", "Line up the end with 0.", "Read the number at the tip: 7."],
     visual=["Draw a line 7 cm long under a ruler.", "Count the 1 cm gaps from 0: 7 gaps."], say="“Start at 0. Count the gaps, not the lines.”",
     tools=[{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 7, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "jumps": [[0, 7, "7 cm"]]}])
_sup(L["prereq"][1], concrete=["Hold a ruler and a meter stick.", "Put a finger on the very first mark of each.", "Read it: 0."],
     visual=["Draw a ruler with 0, 1, 2, 3.", "Circle the 0 at the start."], say="“We start at 0, so the number we read is the length.”",
     tools=[{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 4}])
_sup(L["prereq"][2], concrete=["Cut 2 paper strips: 8 and 5 cubes long.", "Line up the left ends.", "The one that goes further is longer: A."],
     visual=["Draw 2 bars that start at the same line.", "Color the extra part of the longer bar."], say="“Same start. Which end goes further?”",
     tools=[{"k": "unitmeasure", "items": [{"name": "A", "len": 8, "color": "red"}, {"name": "B", "len": 5, "color": "blue"}], "units": True}])
_sup(L["ido"][0], **_sticks2("table", 2))
_sup(L["ido"][1], **_vs("chair", 8, False))
_sup(L["wedo"][0], **_vs("bookcase", 18, True))
_sup(L["wedo"][1], concrete=["Put tape on the classroom door frame at 0 m (floor), 1 m and 2 m.", "Hold 2 meter sticks up, one on top of the other.", "The door top is at 2 m."],
     visual=["Draw a tape standing up: 0 m, 1 m, 2 m, 3 m.", "Draw a line from the door top to the tape.", "Read 2 m."], say="“0 m is on the floor. Follow the line from the top.”",
     tools=[{"k": "numberline", "from": 0, "to": 3, "labels": "all", "jumps": [[0, 1, "1 m"], [1, 2, "1 m"]], "marks": [{"at": 2, "show": "?"}]}, CMP("door", 20, tall=True)])
_sup(L["wedo"][2], concrete=["Lay a 3 m tape on the floor.", "Put a bench (or a strip of tape) at 0 m.", "Put one hand on 2 m and one on 3 m. Which hand is closer to the end? 3 m."],
     visual=["Draw a line 0 m to 3 m.", "Mark the end of the bench.", "Count the small marks back to 2 m and on to 3 m: fewer to 3 m."],
     say="“The end is closer to 3 m, so the bench is about 3 meters.”", tools=[{"k": "numberline", "from": 0, "to": 3, "step": 0.1, "labels": [0, 1, 2, 3], "marks": [2.8]}])
_sup(L["wedo"][3], **_unit("pencil", False) | dict(tools=[{"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 15, "object": "pencil"},
                                                        {"k": "unitmeasure", "items": [{"name": "pencil", "len": 2, "color": "yellow"}, {"name": "1 m stick", "len": 10, "color": "red"}]}]))
_sup(L["youdo"][0], **_sticks("rug", 3))
_sup(L["youdo"][1], **_vs("school bag", 4, False))
_sup(L["youdo"][2], **_unit("playground", True) | dict(ideas="Walk across the playground in big steps. Each big step is about 1 m."))
_sup(L["youdo"][3], concrete=["Stand 4 meter sticks up a wall, one on top of the other (teacher holds them).", "Count the sticks from the floor: 1 m, 2 m, 3 m, 4 m."],
     visual=["Draw a tape standing up: 0 m to 5 m.", "Draw a line from the palm top to the tape.", "Read 4 m."], say="“Count up from 0 m on the ground.”",
     tools=[{"k": "numberline", "from": 0, "to": 5, "labels": "all", "jumps": [[i, i + 1, "1 m"] for i in range(4)], "marks": [{"at": 4, "show": "?"}]}])
_sup(L["youdo"][4], concrete=["Lay a 3 m tape on the floor.", "Put a strip of tape from 0 m to just past 2 m.", "Put a hand on 2 m and on 3 m. Which is closer to the end? 2 m."],
     visual=["Draw a line 0 m to 3 m.", "Mark the end of the whiteboard.", "Count the small marks back to 2 m and on to 3 m: fewer to 2 m."],
     say="“The end is closer to 2 m, so it is about 2 meters.”", tools=[{"k": "numberline", "from": 0, "to": 3, "step": 0.1, "labels": [0, 1, 2, 3], "marks": [2.2]}])
_sup(L["youdo"][5], concrete=["Hold up a meter stick.", "Hold a pencil and a spoon next to it: shorter.", "Think of a bus and a classroom: many meter sticks long."],
     visual=["Draw a meter stick.", "Under it draw a pencil (short) and a bus (much longer).", "Circle the things longer than the stick."], say="“Is it longer than this stick?”",
     tools=[{"k": "unitmeasure", "items": [{"name": "pencil", "len": 2, "color": "yellow"}, {"name": "spoon", "len": 2, "color": "green"}, {"name": "1 m stick", "len": 10, "color": "red"}, {"name": "bus", "len": 30, "color": "blue"}]}])
_sup(L["youdo"][6], concrete=["Use 1 meter stick along a wall.", "Chalk a mark at its end. Move the stick to the mark.", "Do it 3 times and count the moves: 3 m."],
     visual=["Draw a line 0 to 3.", "Draw a jump for each move of the stick.", "Count the jumps: 3."], say="“Mark, move, count. Each move is 1 meter.”",
     tools=[NL(3), {"k": "unitmeasure", "items": [{"name": "wall", "len": 15, "color": "orange"}], "unit": "clips"}])
_sup(L["youdo"][7], concrete=["Put a foot next to a meter stick: the foot is much shorter.", "Measure a paper foot on a cm ruler: about 18 cm."],
     visual=["Draw 18 meter sticks end to end: longer than the classroom!", "Draw a foot on a cm ruler: 0 to 18."], say="“18 m is longer than the classroom. A foot is small, so cm.”",
     tools=[{"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 18}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "jumps": [[0, 18, "18 m"]]}])
_sup(L["exit"][0], **_sticks("rope", 4))
_sup(L["exit"][1], **_unit("door", True) | dict(tools=[CMP("door", 20, tall=True)]))

L["warm4_guides"] = [
    _gd(intro="In this box we count the sides of a hexagon.", steps=["Put a finger on one side.", "Touch and count each side.", "Write 6."], point="A side is a straight line; a hexagon has 6 straight sides.",
        ell="Frame: “The shape has ___ sides.”", tier2="Mark the first side with a dot.", watch="Counting a side twice. Response: “Start at the dot. Stop when you get back.”",
        tools=[{"k": "shapes2d", "shapes": ["hexagon"]}],
        support=dict(concrete=["Hold a hexagon pattern block.", "Run a finger along each side and count: 1 to 6."], visual=["Draw the hexagon.", "Color each side a different color.", "Count the colors: 6."],
                     say="“Touch and count each straight side once.”", tools=[{"k": "patternblocks", "set": "blocks", "pieces": ["hexagon"]}, {"k": "shapes2d", "shapes": ["hexagon"]}])),
    _gd(intro="In this box we add 9 + 6.", steps=["Start at 9.", "Take 1 from the 6 to make 10.", "10 + 5 = 15."], point="Make 10 first: 9 + 1 = 10, and 5 more is 15.",
        ell="Frame: “9 + 6 = ___.”", tier2="Use two ten frames.", watch="Writing 14. Response: “Count on from 9: 10, 11, 12, 13, 14, 15.”",
        tools=[{"k": "tenframe", "count": 9, "count2": 6}],
        support=dict(concrete=["Put 9 counters on a ten frame and 6 on another.", "Move 1 to fill the first frame.", "10 and 5 is 15."], visual=["Draw a number line 0 to 20.", "Start at 9. Jump 1 to 10, then 5 to 15."],
                     say="“Fill the ten first.”", tools=[{"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}])),
    _gd(intro="In this box we find the total of 3 coins.", steps=["Start with 10 dh.", "Count on 10: 20.", "Count on 5: 25."], point="Count on from the biggest coin: 10, 20, 25.",
        ell="Frame: “The total is ___ dirhams.”", tier2="Use coin cards.", watch="Writing 3 (coins). Response: “Read the number on each coin.”",
        tools=[{"k": "coins", "coins": [10, 10, 5], "price": "25 dh"}],
        support=dict(concrete=["Use coin cards 10 dh, 10 dh, 5 dh.", "Swap each for cubes: 1 rod, 1 rod, 5 cubes.", "Count: 10, 20, 25."], visual=["Draw a number line 0 to 30.", "Jump 10, 10, then 5: 25."],
                     say="“10, 20, then 5 more: 25 dirhams.”", tools=[{"k": "coins", "coins": [10, 10, 5], "price": "25 dh"}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 25, "+5"]]}])),
    _gd(intro="In this box we add 1 ten to 6 tens.", steps=["60 is 6 tens.", "Add 1 ten: 7 tens.", "Write 70."], point="6 tens and 1 ten is 7 tens, so 60 + 10 = 70.",
        ell="Frame: “6 tens and 1 ten is ___ tens.”", tier2="Use ten rods.", watch="Writing 61. Response: “We add a ten, not a one.”",
        tools=[{"k": "bundles", "tens": 6, "ones": 0}],
        support=dict(concrete=["Lay down 6 ten rods.", "Add 1 more rod.", "Count the rods in 10s: 70."], visual=["Draw a number line 0 to 100 in 10s.", "Start at 60. Jump 10: 70."],
                     say="“6 tens and 1 ten is 7 tens: 70.”", tools=[{"k": "bundles", "tens": 6, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[60, 70, "+10"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Measuring in meters is Grade 2 (2.MD.A.1); Grade 1 measures with non-standard units (1.MD.A.2)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'shapes2d', 'shapes': ['hexagon']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 6 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 9, 'count2': 6}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['24 dh', '25 dh', '26 dh'], answer='25 dh', correct_when='Points to or taps 25 dh: 25 dh', tool={'k': 'coins', 'coins': [10, 10, 5], 'price': '25 dh'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 + 10 with your number cards.', choices=[69, 70, 71], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 10, 'start': 0, 'end': 7, 'object': 'crayon'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[0, 1, 2], answer=0, correct_when='Shows 0 (the number cards): 0', tool={'k': 'ruler', 'unit': 'cm', 'length': 10, 'start': 0, 'end': 4}),
        dict(mode='point', prompt='Point to the longer one.', at=1, correct_when='Points to A', tool={'k': 'unitmeasure', 'items': [{'name': 'A', 'len': 8, 'color': 'red'}, {'name': 'B', 'len': 5, 'color': 'blue'}]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 m', tool={'k': 'numberline', 'from': 0, 'to': 2, 'labels': 'all', 'jumps': [[0, 1, '1 m'], [1, 2, '1 m']], 'marks': [{'at': 2, 'show': '?'}]}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['taller', 'shorter'], answer='shorter', correct_when='Shows shorter: shorter', tool={'k': 'unitmeasure', 'items': [{'name': 'chair', 'len': 8, 'color': 'blue'}, {'name': '1 m stick', 'len': 10, 'color': 'red'}], 'mode': 'height'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['taller', 'shorter'], answer='taller', correct_when='Shows taller: taller', tool={'k': 'unitmeasure', 'items': [{'name': 'bookcase', 'len': 18, 'color': 'blue'}, {'name': '1 m stick', 'len': 10, 'color': 'red'}], 'mode': 'height'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 m', tool={'k': 'numberline', 'from': 0, 'to': 3, 'labels': 'all', 'marks': [{'at': 2, 'show': '?'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): about 3 m', tool={'k': 'numberline', 'from': 0, 'to': 3, 'step': 0.5, 'labels': [0, 1, 2, 3], 'marks': [2.8]}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['cm', 'm'], answer='cm', correct_when='Points to or taps cm: cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 20, 'start': 0, 'end': 15, 'object': 'pencil'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 m', tool={'k': 'numberline', 'from': 0, 'to': 3, 'labels': 'all', 'jumps': [[0, 1, '1 m'], [1, 2, '1 m'], [2, 3, '1 m']], 'marks': [{'at': 3, 'show': '?'}]}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['taller', 'shorter'], answer='shorter', correct_when='Shows shorter: shorter', tool={'k': 'unitmeasure', 'items': [{'name': 'school bag', 'len': 4, 'color': 'blue'}, {'name': '1 m stick', 'len': 10, 'color': 'red'}], 'mode': 'height'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['cm', 'm'], answer='m', correct_when='Points to or taps m: m', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 m', tool={'k': 'numberline', 'from': 0, 'to': 5, 'labels': 'all', 'marks': [{'at': 4, 'show': '?'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): about 2 m', tool={'k': 'numberline', 'from': 0, 'to': 3, 'step': 0.5, 'labels': [0, 1, 2, 3], 'marks': [2.2]}),
        dict(mode='point', prompt='Point to 2 things that are longer than 1 m.', correct_when='Points to a bus, a classroom', tool={'k': 'unitmeasure', 'items': [{'name': 'pencil', 'len': 2, 'color': 'yellow'}, {'name': '1 m stick', 'len': 10, 'color': 'red'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 m', tool={'k': 'numberline', 'from': 0, 'to': 3, 'labels': 'all', 'jumps': [[0, 1, '1 m'], [1, 2, '1 m'], [2, 3, '1 m']], 'marks': [{'at': 3, 'show': '?'}]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Omar correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. A foot is small: 18 cm.', tool={'k': 'ruler', 'unit': 'cm', 'length': 20, 'start': 0, 'end': 18}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 m', tool={'k': 'numberline', 'from': 0, 'to': 4, 'labels': 'all', 'jumps': [[0, 1, '1 m'], [1, 2, '1 m'], [2, 3, '1 m'], [3, 4, '1 m']], 'marks': [{'at': 4, 'show': '?'}]}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['cm', 'm'], answer='m', correct_when='Points to or taps m: m', tool={'k': 'unitmeasure', 'items': [{'name': 'door', 'len': 20, 'color': 'blue'}, {'name': '1 m stick', 'len': 10, 'color': 'red'}], 'mode': 'height'}),
    ],
})
