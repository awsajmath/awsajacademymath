"""Shared drawings for the PK4 (WRM Reception) lessons of batch 6: Spring Block 5 Steps 9 to 13 (arrangements of 10,
bonds to 10 in 3 parts, doubles, even and odd) and Spring Block 6 Steps 1 to 6 (3-D shapes and patterns).
Not a lesson (name starts with _). Big, simple, uncluttered pictures for 4-year-olds (SPED / ELL)."""
import math
import svg
from defs._pk_a import pkpic, INK, BLU, side, stack, frame, caption, _F
from defs._k_addition import RED, YEL, GRN, K
from defs._w07_k import _w
from defs._g1_shapes import solid  # noqa: F401  (3-D solids: cube, rectangular prism, tall, pyramid, tetra, prism, cylinder, cone, sphere)

COL = {"G": "#4caf50", "B": "#2f8fd8", "Y": "#f2d02a", "P": "#e85d9a", "R": "#d62828", "O": "#f08a24", "V": "#7b4bb7"}


# ---------- counting pictures ----------
def pompom(cx, cy, s, col):
    """a fuzzy pom-pom: a ball with a soft jagged edge."""
    r = s / 2
    pts = []
    for i in range(28):
        a = i * 2 * math.pi / 28
        rr = r * (1.0 if i % 2 == 0 else 0.86)
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return (f'<polygon points="{" ".join(pts)}" fill="{col}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<circle cx="{cx - r*0.3:.1f}" cy="{cy - r*0.3:.1f}" r="{r*0.18:.1f}" fill="white" opacity="0.45"/>')


def _item(kind, cx, cy, s, col):
    if col == " ": return ""                     # an empty place (to draw in)
    if kind == "pompom":
        return pompom(cx, cy, s * 0.92, COL.get(col, col) if col else COL["G"])
    return pkpic(kind, cx, cy, s, COL.get(col, col) if col else None)


def pombox(rows, s=50, gap=10, pad=14, kind="pompom", minw=None):
    """a rounded box (a tray) with pictures in centered rows; rows = strings of color letters, e.g. ["GB", "BG", "Y"]."""
    n = max(len(r) for r in rows)
    W = max(n * s + (n - 1) * gap + 2 * pad, minw or 0)
    H = len(rows) * s + (len(rows) - 1) * gap + 2 * pad
    body = f'<rect x="2" y="2" width="{W}" height="{H}" rx="16" fill="white" stroke="#4a6fb0" stroke-width="3"/>'
    for j, r in enumerate(rows):
        x0 = 2 + (W - (len(r) * s + (len(r) - 1) * gap)) / 2
        for i, c in enumerate(r):
            body += _item(kind, x0 + s / 2 + i * (s + gap), 2 + pad + s / 2 + j * (s + gap), s, c)
    return svg._svg(W + 4, H + 4, body)


def tenframe(n=0, kind="counter", s=60, col=None, cols=None, write=False):
    """a ten frame (2 rows of 5) with n pictures filled in order; cols = one color per picture."""
    body = ""
    for i in range(10):
        x, y = 4 + (i % 5) * s, 4 + (i // 5) * s
        body += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        if i < n:
            c = cols[i] if cols else col
            body += _item(kind, x + s / 2, y + s / 2, s * 0.76, c)
    if not write: body += '<g data-cell="0"></g>'   # a picture, not write-in cells: the sheet must not size the frame as number boxes (data-cell marker, not an off-white fill)
    out = svg._svg(5 * s + 8, 2 * s + 8, body)
    return _w(out) if write else out


def ring_of(n, kind="counter", s=50, col=None, cols=None, R=None):
    """n pictures in a circle."""
    R = R or max(s * 0.9, n * (s + 8) / (2 * math.pi))
    W = 2 * R + s + 8
    body = ""
    for i in range(n):
        a = -math.pi / 2 + i * 2 * math.pi / n
        c = cols[i] if cols else col
        body += _item(kind, W / 2 + R * math.cos(a), W / 2 + R * math.sin(a), s, c)
    return svg._svg(W, W, body)


def rows_of(rows, kind="counter", s=50, gap=12, col=None):
    """pictures in rows (no box); rows = list of counts, or strings of color letters."""
    rr = [r if isinstance(r, str) else [col] * r for r in rows]
    n = max(len(r) for r in rr)
    W = n * s + (n - 1) * gap + 8
    H = len(rr) * s + (len(rr) - 1) * gap + 8
    body = ""
    for j, r in enumerate(rr):
        x0 = (W - (len(r) * s + (len(r) - 1) * gap)) / 2
        for i, c in enumerate(r):
            body += _item(kind, x0 + s / 2 + i * (s + gap), 4 + s / 2 + j * (s + gap), s, c)
    return svg._svg(W, H, body)


def numcards(nums, w=70, h=84, fs=54, gap=26):
    """numeral cards in a row (to circle one)."""
    body = ""
    for i, v in enumerate(nums):
        x = 4 + i * (w + gap)
        body += (f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="10" fill="#fde2ef" stroke="{INK}" stroke-width="2.6"/>'
                 f'<text x="{x+w/2}" y="{4+h*0.72}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{v}</text>')
    return _w(svg._svg(len(nums) * (w + gap) - gap + 8, h + 8, body))


def arrow(w=70, h=40):
    return svg._svg(w, h, f'<line x1="4" y1="{h/2}" x2="{w-16}" y2="{h/2}" stroke="{INK}" stroke-width="5"/>'
                          f'<polygon points="{w-20},{h/2-12} {w-2},{h/2} {w-20},{h/2+12}" fill="{INK}"/>')


def qbox(s=80):
    """an empty dashed box with a ? in it."""
    return svg._svg(s + 8, s + 8, f'<rect x="4" y="4" width="{s}" height="{s}" rx="10" fill="white" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>'
                                  f'<text x="{4+s/2}" y="{4+s*0.72}" {_F} font-size="{s*0.6}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>')


def drawbox(w=380, h=200):
    """an empty box to draw in."""
    return _w(svg._svg(w + 8, h + 8, f'<rect x="4" y="4" width="{w}" height="{h}" rx="14" fill="white" stroke="#9aa3ad" stroke-width="2.6" stroke-dasharray="10 7"/>'))


# ---------- 3 parts: a pond scene, a train ----------
def scene(log=0, pond=0, grass=0, W=640, H=270, s=42, kind="duck"):
    """a small-world scene in 3 clear areas: a log (left), a pond (middle), grass (right), with ducks in each."""
    body = (f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="14" fill="#dff1fb" stroke="{INK}" stroke-width="2.6"/>'
            f'<rect x="4" y="{H*0.3}" width="{W-8}" height="{H*0.7-6}" fill="#8fd16a"/>'
            f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="14" fill="none" stroke="{INK}" stroke-width="2.6"/>')
    # log: left third, a long brown log lying on the grass
    lx, lw, ly = W * 0.04, W * 0.28, H * 0.62
    lh = H * 0.16
    body += (f'<path d="M{lx+lh/2},{ly} L{lx+lw-lh/2},{ly} A{lh/2},{lh/2} 0 0 1 {lx+lw-lh/2},{ly+lh} L{lx+lh/2},{ly+lh} A{lh/2},{lh/2} 0 0 1 {lx+lh/2},{ly} Z" fill="#a0652e" stroke="{INK}" stroke-width="2.6"/>'
             f'<ellipse cx="{lx+lw-H*0.06}" cy="{ly+H*0.08}" rx="{H*0.05}" ry="{H*0.075}" fill="#d9a85b" stroke="{INK}" stroke-width="2"/>')
    # pond: the middle third
    px, pw = W * 0.36, W * 0.32
    body += f'<ellipse cx="{px+pw/2}" cy="{H*0.7}" rx="{pw/2}" ry="{H*0.25}" fill="#5bb3e6" stroke="{INK}" stroke-width="2.6"/>'
    # grass: the right third, a few blades
    gx = W * 0.72
    for i in range(6):
        x = gx + 10 + i * (W * 0.26 / 6)
        body += f'<path d="M{x},{H-10} l-6,-22 M{x},{H-10} l0,-26 M{x},{H-10} l6,-22" stroke="#2f7d22" stroke-width="2.5" fill="none"/>'

    def place(n, x0, w, ytop, per):
        out = ""
        rows = [per] * (n // per) + ([n % per] if n % per else [])
        for j, k in enumerate(rows):
            x = x0 + (w - k * (s + 6) + 6) / 2
            for i in range(k):
                out += pkpic(kind, x + s / 2 + i * (s + 6), ytop + s / 2 + j * (s + 4), s)
        return out
    body += place(log, lx, lw, ly - s + 4, 4)
    body += place(pond, px + pw * 0.1, pw * 0.8, H * 0.52 if pond <= 4 else H * 0.5, 4)
    body += place(grass, gx, W * 0.26, H * 0.42, 3)
    return svg._svg(W, H, body)


def dicedots(n, cx, cy, step, r, col=INK):
    P = {0: [], 1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
         5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[n]
    return "".join(f'<circle cx="{cx+x*step}" cy="{cy+y*step}" r="{r}" fill="{col}"/>' for x, y in P)


def train(dots, s=120, q=None):
    """a train: an engine then train cars with dice dots; a None train car shows a dashed ? (q)."""
    body, x = "", 4
    eng = s * 0.9
    body += (f'<rect x="{x}" y="{s*0.25}" width="{eng}" height="{s*0.75}" rx="10" fill="{RED}" stroke="{INK}" stroke-width="2.6"/>'
             f'<rect x="{x+eng*0.45}" y="4" width="{eng*0.45}" height="{s*0.4}" rx="6" fill="{RED}" stroke="{INK}" stroke-width="2.6"/>'
             f'<rect x="{x+eng*0.52}" y="{s*0.1}" width="{eng*0.3}" height="{s*0.22}" fill="white" stroke="{INK}" stroke-width="2"/>'
             f'<rect x="{x+eng*0.12}" y="{s*0.08}" width="{eng*0.18}" height="{s*0.2}" fill="#555" stroke="{INK}" stroke-width="2"/>')
    body += f'<circle cx="{x+eng*0.28}" cy="{s+6}" r="{s*0.13}" fill="#333"/><circle cx="{x+eng*0.72}" cy="{s+6}" r="{s*0.13}" fill="#333"/>'
    x += eng + 14
    for d in dots:
        body += f'<line x1="{x-14}" y1="{s*0.8}" x2="{x}" y2="{s*0.8}" stroke="{INK}" stroke-width="5"/>'
        fill = "white" if d is not None else "#eef5fc"
        dash = '' if d is not None else ' stroke-dasharray="9 6"'
        body += f'<rect x="{x}" y="{s*0.15}" width="{s}" height="{s*0.85}" rx="12" fill="{fill}" stroke="{BLU if d is None else INK}" stroke-width="3"{dash}/>'
        if d is None:
            body += f'<text x="{x+s/2}" y="{s*0.82}" {_F} font-size="{s*0.5}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>'
        else:
            body += dicedots(d, x + s / 2, s * 0.575, s * 0.24, s * 0.08)
        body += f'<circle cx="{x+s*0.25}" cy="{s+6}" r="{s*0.11}" fill="#333"/><circle cx="{x+s*0.75}" cy="{s+6}" r="{s*0.11}" fill="#333"/>'
        x += s + 14
    return svg._svg(x - 10, s + 6 + s * 0.14, body)


# ---------- doubles ----------
def dframe(top=0, bottom=0, s=60, cols=5, ct="R", cb="B", write=False):
    """a frame of 2 rows (a ten frame when cols = 5): `top` counters in the top row, `bottom` in the bottom row."""
    body = ""
    for r, (n, c) in enumerate(((top, ct), (bottom, cb))):
        for i in range(cols):
            x, y = 4 + i * s, 4 + r * s
            body += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
            if i < n:
                body += _item("counter", x + s / 2, y + s / 2, s * 0.76, c)
    if not write: body += '<g data-cell="0"></g>'   # a picture, not write-in cells: the sheet must not size the frame as number boxes (data-cell marker, not an off-white fill)
    out = svg._svg(cols * s + 8, 2 * s + 8, body)
    return _w(out) if write else out


def _spots(n, cx, cy, w, h, r):
    P = {0: [], 1: [(0, 0)], 2: [(0, -0.45), (0, 0.45)], 3: [(-0.3, -0.5), (0.3, 0), (-0.3, 0.5)],
         4: [(-0.3, -0.45), (0.3, -0.45), (-0.3, 0.45), (0.3, 0.45)], 5: [(-0.3, -0.5), (0.3, -0.5), (0, 0), (-0.3, 0.5), (0.3, 0.5)]}[n]
    return "".join(f'<circle cx="{cx+x*w:.1f}" cy="{cy+y*h:.1f}" r="{r}" fill="{INK}"/>' for x, y in P)


def ladybird(l, r, s=200, write=False):
    """a ladybug seen from above: l spots on the left wing, r on the right."""
    W, H = s, s * 1.08
    cx, cy = W / 2, H * 0.58
    rx, ry = W * 0.44, H * 0.4
    body = (f'<circle cx="{cx}" cy="{cy-ry*0.95}" r="{W*0.17}" fill="{INK}"/>'
            f'<line x1="{cx-W*0.06}" y1="{cy-ry*1.1}" x2="{cx-W*0.16}" y2="{cy-ry*1.38}" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="{cx+W*0.06}" y1="{cy-ry*1.1}" x2="{cx+W*0.16}" y2="{cy-ry*1.38}" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{RED}" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="{cx}" y1="{cy-ry}" x2="{cx}" y2="{cy+ry}" stroke="{INK}" stroke-width="3.5"/>')
    body += _spots(l, cx - rx * 0.5, cy, rx * 0.8, ry * 0.75, s * 0.06) + _spots(r, cx + rx * 0.5, cy, rx * 0.8, ry * 0.75, s * 0.06)
    out = svg._svg(W + 4, H + 4, body)
    return _w(out) if write else out


def domino(l, r, s=90):
    """a domino card lying flat: l dots on the left half, r on the right half."""
    body = (f'<rect x="4" y="4" width="{2*s}" height="{s}" rx="12" fill="#fffdf4" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="{4+s}" y1="10" x2="{4+s}" y2="{s-2}" stroke="{INK}" stroke-width="3"/>')
    body += dicedots(l, 4 + s / 2, 4 + s / 2, s * 0.25, s * 0.085) + dicedots(r, 4 + s * 1.5, 4 + s / 2, s * 0.25, s * 0.085)
    return svg._svg(2 * s + 8, s + 8, body)


def hands(a, b, s=130, gap=30):
    """two hands side by side showing a and b fingers."""
    from defs._pk_a import hand
    return side(hand(a, s), hand(b, s), gap=gap)


def ribbons(lens, unit=46, h=26, cols=("#e85d9a", "#2f8fd8"), gap=26):
    """ribbons lying flat, lined up on the left (lens in units)."""
    body, y = "", 4
    for L_, c in zip(lens, cols):
        body += f'<rect x="10" y="{y}" width="{L_*unit}" height="{h}" rx="6" fill="{c}" stroke="{INK}" stroke-width="2.4"/>'
        y += h + gap
    return svg._svg(max(lens) * unit + 20, y - gap + 4, body)


# ---------- odd and even ----------
def vframe(n, s=54, col="R"):
    """a ten frame stood up (2 columns, 5 rows), filled 2 by 2, row by row (the pair-wise pattern)."""
    body = ""
    for i in range(10):
        x, y = 4 + (i % 2) * s, 4 + (i // 2) * s
        body += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        if i < n:
            body += _item("counter", x + s / 2, y + s / 2, s * 0.78, col)
    body += '<g data-cell="0"></g>'   # a picture, not write-in cells: the sheet must not size the frame as number boxes (data-cell marker, not an off-white fill)
    return svg._svg(2 * s + 8, 5 * s + 8, body)


def pairs(n, kind="counter", s=56, gap=14, col=None, link=True):
    """n things in pairs: one above the other, 2 by 2 from the left; an odd one out sits alone at the end (top row)."""
    k = (n + 1) // 2
    W = k * (s + gap) - gap + 8
    H = 2 * s + gap * 2 + 8
    body = ""
    for i in range(n):
        c, r = i // 2, i % 2
        cx, cy = 4 + s / 2 + c * (s + gap), 4 + s / 2 + r * (s + gap * 2)
        if link and r == 1:
            body += f'<line x1="{cx}" y1="{cy-s-gap*2+s/2}" x2="{cx}" y2="{cy-s/2}" stroke="#9aa3ad" stroke-width="4"/>'
        body += _item(kind, cx, cy, s, col)
    return svg._svg(W, H, body)


def alien(eyes=2, teeth=0, spots=0, arms=0, hairs=0, s=220, col="#4f7fd8", write=False):
    """a friendly blob alien: count its eyes, teeth, spots, arms or hairs."""
    W = s * (1.7 if arms else 1.1)
    cx, top = W / 2, s * (0.34 if hairs else 0.08)
    bot = top + s * 0.85
    body = ""
    for i in range(hairs):
        x = cx - s * 0.25 + (i * s * 0.5 / max(1, hairs - 1) if hairs > 1 else s * 0.25)
        body += f'<path d="M{x},{top+10} Q{x-14},{top-s*0.14} {x+4},{top-s*0.28}" fill="none" stroke="{INK}" stroke-width="4.5"/>'
    for i in range(arms):
        side_ = -1 if i % 2 == 0 else 1
        y = top + s * 0.3 + (i // 2) * s * 0.2
        x0 = cx + side_ * s * 0.36
        x1 = x0 + side_ * s * 0.36
        body += (f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y-s*0.08}" stroke="{INK}" stroke-width="15" stroke-linecap="round"/>'
                 f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y-s*0.08}" stroke="{col}" stroke-width="10" stroke-linecap="round"/>'
                 f'<circle cx="{x1}" cy="{y-s*0.08}" r="{s*0.05}" fill="{col}" stroke="{INK}" stroke-width="2.5"/>')
    body += (f'<path d="M{cx-s*0.4},{bot} Q{cx-s*0.45},{top} {cx},{top} Q{cx+s*0.45},{top} {cx+s*0.4},{bot} Z" fill="{col}" stroke="{INK}" stroke-width="3"/>')
    ey = top + s * 0.2
    for i in range(eyes):
        x = cx + (i - (eyes - 1) / 2) * s * 0.17
        body += (f'<circle cx="{x}" cy="{ey}" r="{s*0.07}" fill="white" stroke="{INK}" stroke-width="2"/>'
                 f'<circle cx="{x}" cy="{ey}" r="{s*0.03}" fill="{INK}"/>')
    my = top + s * 0.42
    body += f'<path d="M{cx-s*0.2},{my} Q{cx},{my+s*0.2} {cx+s*0.2},{my}" fill="#6b1f2a" stroke="{INK}" stroke-width="2.5"/>'
    for i in range(teeth):
        x = cx - s * 0.16 + i * (s * 0.32 / max(1, teeth))
        body += f'<polygon points="{x},{my+1} {x+s*0.06},{my+1} {x+s*0.03},{my+s*0.07}" fill="white" stroke="{INK}" stroke-width="1.2"/>'
    sp = [(-0.22, 0.75), (0, 0.8), (0.22, 0.75), (-0.11, 0.66), (0.11, 0.66), (-0.27, 0.62), (0.27, 0.62), (-0.11, 0.88), (0.11, 0.88)]
    for x, y in sp[:spots]:
        body += f'<circle cx="{cx+x*s}" cy="{top+y*s*0.85}" r="{s*0.035}" fill="#3fb24a" stroke="{INK}" stroke-width="1.2"/>'
    out = svg._svg(W, bot + 6, body)
    return _w(out) if write else out


# ---------- 2-D and 3-D shapes ----------
def solid3(kind, s=130, col="blue"):
    """a 3-D solid for 4-year-olds (no dashed hidden edges): cube, rectangular prism, tall, pyramid, cylinder, cone, sphere."""
    return solid(kind, s, col, hidden=False)


def flat(kind, s=110, col="#36b3e0"):
    """a flat 2-D shape, like a paint print: square, rect, circle, triangle."""
    if kind == "square":
        b = f'<rect x="4" y="4" width="{s}" height="{s}" fill="{col}" stroke="{INK}" stroke-width="2.6"/>'; W, H = s, s
    elif kind == "rect":
        b = f'<rect x="4" y="4" width="{s*1.6}" height="{s*0.75}" fill="{col}" stroke="{INK}" stroke-width="2.6"/>'; W, H = s * 1.6, s * 0.75
    elif kind == "circle":
        b = f'<circle cx="{4+s/2}" cy="{4+s/2}" r="{s/2}" fill="{col}" stroke="{INK}" stroke-width="2.6"/>'; W, H = s, s
    else:
        b = f'<polygon points="{4+s/2},4 {4+s},{4+s*0.88} 4,{4+s*0.88}" fill="{col}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'; W, H = s, s * 0.88
    return svg._svg(W + 8, H + 8, b)


def obj(kind, s=140):
    """everyday objects shaped like 3-D shapes: can, icecream, dice, gift, ball, hat, box, orange, drum, tent."""
    K2 = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round"'
    if kind == "can":                    # cylinder
        w, h = s * 0.55, s * 0.85; rx, ry = w / 2, w * 0.17; x0, y0 = 4, 4 + ry
        b = (f'<path d="M{x0},{y0} L{x0},{y0+h} A{rx},{ry} 0 0 0 {x0+w},{y0+h} L{x0+w},{y0} Z" fill="#d62828" {K2}/>'
             f'<rect x="{x0}" y="{y0+h*0.3}" width="{w}" height="{h*0.38}" fill="#fff4cc"/>'
             f'<path d="M{x0},{y0} L{x0},{y0+h} A{rx},{ry} 0 0 0 {x0+w},{y0+h} L{x0+w},{y0}" fill="none" {K2}/>'
             f'<ellipse cx="{x0+rx}" cy="{y0}" rx="{rx}" ry="{ry}" fill="#c9ccd1" {K2}/>')
        return svg._svg(w + 8, h + 2 * ry + 8, b)
    if kind == "drum":
        w, h = s * 0.8, s * 0.55; rx, ry = w / 2, w * 0.17; x0, y0 = 4, 4 + ry
        b = (f'<path d="M{x0},{y0} L{x0},{y0+h} A{rx},{ry} 0 0 0 {x0+w},{y0+h} L{x0+w},{y0} Z" fill="#2f8fd8" {K2}/>'
             + "".join(f'<line x1="{x0+i*w/6}" y1="{y0+(8 if i % 2 else h*0.1)}" x2="{x0+(i+1)*w/6}" y2="{y0+h}" stroke="#f2d02a" stroke-width="4"/>' for i in range(6))
             + f'<path d="M{x0},{y0} L{x0},{y0+h} A{rx},{ry} 0 0 0 {x0+w},{y0+h} L{x0+w},{y0}" fill="none" {K2}/>'
             f'<ellipse cx="{x0+rx}" cy="{y0}" rx="{rx}" ry="{ry}" fill="#fff8e8" {K2}/>')
        return svg._svg(w + 8, h + 2 * ry + 8, b)
    if kind == "icecream":               # cone (upside down) with a scoop
        w = s * 0.55; t = 4 + w * 0.45
        b = (f'<polygon points="4,{t+s*0.2} {4+w},{t+s*0.2} {4+w/2},{t+s*0.85}" fill="#e0a95b" {K2}/>'
             + f'<circle cx="{4+w/2}" cy="{t+s*0.08}" r="{w*0.45}" fill="#f4a6c6" {K2}/>')
        return svg._svg(w + 8, t + s * 0.85 + 6, b)
    if kind == "dice":
        out = solid("cube", s * 0.75, "#fafafa", hidden=False)
        return out
    if kind == "gift":
        return solid("cube", s * 0.75, "pink", hidden=False)
    if kind == "box":                    # a cereal box (rectangular prism) with a bowl on the front
        w, h, d = s * 0.5, s * 0.8, s * 0.18
        b = (f'<polygon points="4,{4+d} {4+d},4 {4+w+d},4 {4+w},{4+d}" fill="#ffcf73" {K2}/>'
             f'<polygon points="{4+w},{4+d} {4+w+d},4 {4+w+d},{4+h} {4+w},{4+h+d}" fill="#c9782a" {K2}/>'
             f'<rect x="4" y="{4+d}" width="{w}" height="{h}" fill="#f28c28" {K2}/>'
             f'<rect x="{4+w*0.15}" y="{4+d+h*0.12}" width="{w*0.7}" height="{h*0.22}" rx="4" fill="white" stroke="{INK}" stroke-width="1.5"/>'
             f'<path d="M{4+w*0.18},{4+d+h*0.6} A{w*0.32},{w*0.26} 0 0 0 {4+w*0.82},{4+d+h*0.6} Z" fill="white" stroke="{INK}" stroke-width="2"/>'
             + "".join(f'<circle cx="{4+w*x}" cy="{4+d+h*0.57}" r="{w*0.06}" fill="#e0a95b"/>' for x in (0.35, 0.5, 0.65)))
        return svg._svg(w + d + 8, h + d + 8, b)
    if kind == "brick":
        return solid("cuboid", s * 0.9, "red", hidden=False)
    if kind == "ball":
        # a beach ball (picture fixes, 4 Dec): curved stripes from pole to pole, a shadow and a shine, so it looks around
        # (a solid sphere), not a flat circle cut into 4 like a pie
        r = s * 0.38
        cx, cy = 4 + r, 4 + r
        top, bot = f'{cx:.1f},{cy-r:.1f}', f'{cx:.1f},{cy+r:.1f}'
        ks = [-1, -0.62, -0.2, 0.2, 0.62, 1]
        cols = ["#d62828", "white", "#2f8fd8", "white", "#f2d02a"]
        b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white"/>'
        for (ka, kb), c in zip(zip(ks, ks[1:]), cols):
            if c == "white":
                continue
            sb, sa = (1 if kb > 0 else 0), (0 if ka > 0 else 1)
            b += (f'<path d="M{top} A{abs(kb)*r:.1f},{r:.1f} 0 0 {sb} {bot} A{abs(ka)*r:.1f},{r:.1f} 0 0 {sa} {top} Z" fill="{c}"/>')
        b += (f'<path d="M{cx+r*0.92:.1f},{cy-r*0.38:.1f} A{r:.1f},{r:.1f} 0 0 1 {cx-r*0.38:.1f},{cy+r*0.92:.1f} '
              f'A{r*1.25:.1f},{r*1.25:.1f} 0 0 0 {cx+r*0.92:.1f},{cy-r*0.38:.1f} Z" fill="#000" opacity="0.16"/>'
              f'<ellipse cx="{cx-r*0.66:.1f}" cy="{cy-r*0.3:.1f}" rx="{r*0.16:.1f}" ry="{r*0.09:.1f}" fill="white" opacity="0.85" transform="rotate(-60 {cx-r*0.66:.1f} {cy-r*0.3:.1f})"/>'
              f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" {K2}/>')
        return svg._svg(2 * r + 8, 2 * r + 8, b)
    if kind == "orange":
        return solid("sphere", s * 0.7, "orange")
    if kind == "hat":
        return solid("cone", s * 0.8, "purple", hidden=False)
    if kind == "tent":
        return solid("pyramid", s * 0.9, "yellow", hidden=False)
    raise ValueError(kind)


def footprints(prints, s=80, gap=30, col="#36b3e0"):
    """a row of paint prints (flat 2-D shapes)."""
    return side(*[flat(k, s, col) for k in prints], gap=gap)


def _dims(s):
    import re
    return float(re.search(r'width="([\d.]+)"', s).group(1)), float(re.search(r'height="([\d.]+)"', s).group(1))


def _fit(s, x, y, cw, ch):
    """place svg s inside the box (x, y, cw, ch), keeping its shape, centered."""
    import re
    w, h = _dims(s)
    k = min(cw / w, ch / h)
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s.strip())
    return (f'<svg x="{x + (cw - w*k)/2:.1f}" y="{y + (ch - h*k)/2:.1f}" width="{w*k:.1f}" height="{h*k:.1f}" '
            f'viewBox="0 0 {w} {h}">{inner}</svg>')


def match_cols(lefts, rights, cw=130, ch=110, gap=150, vgap=22, rw=None):
    """match with a line: pictures down the left, pictures down the right, a big dot beside each to join.
    When there are fewer pictures on the right, they share the full height (bigger boxes)."""
    n = max(len(lefts), len(rights))
    rw = rw or cw
    W = cw + rw + gap + 8
    Ht = n * (ch + vgap) - vgap
    body = ""
    for col, items in ((0, lefts), (1, rights)):
        hh = (Ht - (len(items) - 1) * vgap) / len(items)
        for j, s in enumerate(items):
            x = 4 + col * (cw + gap); y = 4 + j * (hh + vgap)
            cw_ = cw if col == 0 else rw
            body += _fit(s, x, y, cw_, hh)
            dx = x + cw + 22 if col == 0 else x - 22
            body += f'<circle cx="{dx}" cy="{y+hh/2}" r="9" fill="{INK}"/>'
    return _w(svg._svg(W, Ht + 8, body))


def _match_cols_old(lefts, rights, cw=130, ch=110, gap=150, vgap=22):
    n = max(len(lefts), len(rights))
    W = 2 * cw + gap + 8
    body = ""
    for col, items in ((0, lefts), (1, rights)):
        for j, s in enumerate(items):
            x = 4 + col * (cw + gap); y = 4 + j * (ch + vgap)
            body += _fit(s, x, y, cw, ch)
            dx = x + cw + 22 if col == 0 else x - 22
            body += f'<circle cx="{dx}" cy="{y+ch/2}" r="9" fill="{INK}"/>'
    return _w(svg._svg(W, n * (ch + vgap) - vgap + 8, body))


def row_fit(items, cw=120, ch=120, gap=30, write=False):
    """pictures in a row, each fitted into the same size box (on one baseline-free middle line)."""
    body = "".join(_fit(s, 4 + i * (cw + gap), 4, cw, ch) for i, s in enumerate(items))
    out = svg._svg(len(items) * (cw + gap) - gap + 8, ch + 8, body)
    return _w(out) if write else out


def ramp(items, W=420, H=230):
    """a wooden ramp with 3-D shapes (svgs) sitting at the top of the slope."""
    body = (f'<polygon points="6,{H-8} {W*0.78},{H-8} 6,{H*0.32}" fill="#e0b47a" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<line x1="4" y1="{H-6}" x2="{W-4}" y2="{H-6}" stroke="{INK}" stroke-width="3"/>')
    x = 14
    for s in items:
        w, h = _dims(s)
        k = min(1, (H * 0.36) / h)
        y = H * 0.32 + (x + w * k / 2 - 6) * (H * 0.68 - 8) / (W * 0.78 - 6) - h * k + 4
        body += _fit(s, x, y, w * k, h * k)
        x += w * k + 14
    return svg._svg(W, H, body)


def tower(items, sink=0.36):
    """3-D shapes (svgs) stacked into a tower, first item at the bottom; each one sits a little into the top of the one
    below (sink = share of its own height), and is drawn after it so it shows in front."""
    dims = [_dims(x) for x in items]
    W = max(w for w, _ in dims)
    H = sum(h for _, h in dims) - sum(h * sink for _, h in dims[:-1]) + 8
    body, y = "", H - 4
    for x, (w, h) in zip(items, dims):
        body += _fit(x, (W - w) / 2, y - h, w, h)
        y -= h * (1 - sink)
    return svg._svg(W, H, body)


def shelf(items, W=640, ch=120, gap=24):
    """a classroom shelf: two boards with everyday objects standing on them; items = [[svg, ...], [svg, ...]]."""
    body, y = "", 6
    for row in items:
        x = 30
        for s in row:
            w, h = _dims(s)
            k = min(1, ch / h, 130 / w)
            body += _fit(s, x, y + ch - h * k, w * k, h * k)
            x += w * k + gap
        body += f'<rect x="6" y="{y+ch+2}" width="{W-12}" height="14" fill="#a0652e" stroke="{INK}" stroke-width="2.5"/>'
        y += ch + 30
    body += (f'<rect x="6" y="4" width="12" height="{y-14}" fill="#c48a4a" stroke="{INK}" stroke-width="2.5"/>'
             f'<rect x="{W-18}" y="4" width="12" height="{y-14}" fill="#c48a4a" stroke="{INK}" stroke-width="2.5"/>')
    return svg._svg(W, y - 10, body)


def castle(s=240):
    """a castle tower: almost a cylinder (bumps on top and a window)."""
    w, h = s * 0.42, s * 0.7
    x0, y0 = 4, s * 0.22
    ry = w * 0.15
    bumps = "".join(f'<rect x="{x0+i*w/5}" y="{y0-s*0.08}" width="{w/5*0.62}" height="{s*0.1}" fill="#b9b2a6" stroke="{INK}" stroke-width="2.5"/>' for i in range(5))
    body = (f'<path d="M{x0},{y0} L{x0},{y0+h} A{w/2},{ry} 0 0 0 {x0+w},{y0+h} L{x0+w},{y0} Z" fill="#cfc8bb" stroke="{INK}" stroke-width="3"/>'
            + bumps +
            f'<rect x="{x0}" y="{y0-2}" width="{w}" height="6" fill="#cfc8bb"/>'
            f'<path d="M{x0+w*0.38},{y0+h*0.45} L{x0+w*0.38},{y0+h*0.28} A{w*0.12},{w*0.12} 0 0 1 {x0+w*0.62},{y0+h*0.28} L{x0+w*0.62},{y0+h*0.45} Z" fill="#3a3a3a"/>'
            f'<line x1="{x0+w*0.5}" y1="{y0-s*0.08}" x2="{x0+w*0.5}" y2="{4}" stroke="{INK}" stroke-width="2.5"/>'
            f'<polygon points="{x0+w*0.5},{4} {x0+w*0.5+s*0.12},{4+s*0.04} {x0+w*0.5},{4+s*0.08}" fill="{RED}" stroke="{INK}" stroke-width="1.5"/>')
    return svg._svg(w + 8, y0 + h + ry + 6, body)


# ---------- patterns ----------
def _stamp(cx, cy, h):
    """a stamping foot (a boot) with little lines under it."""
    return (f'<path d="M{cx-h*0.25},{cy-h*0.75} L{cx+h*0.1},{cy-h*0.75} L{cx+h*0.1},{cy+h*0.1} L{cx+h*0.62},{cy+h*0.18} '
            f'Q{cx+h*0.75},{cy+h*0.42} {cx+h*0.55},{cy+h*0.5} L{cx-h*0.3},{cy+h*0.5} Z" fill="#7b4bb7" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
            + "".join(f'<line x1="{cx-h*0.4+i*h*0.4}" y1="{cy+h*0.68}" x2="{cx-h*0.5+i*h*0.4}" y2="{cy+h*0.9}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>' for i in range(3)))


def _head(cx, cy, h):
    """a child with both hands on their head."""
    return (f'<circle cx="{cx}" cy="{cy-h*0.35}" r="{h*0.3}" fill="#f2c9a0" stroke="{INK}" stroke-width="2.4"/>'
            f'<rect x="{cx-h*0.25}" y="{cy}" width="{h*0.5}" height="{h*0.75}" rx="{h*0.1}" fill="{BLU}" stroke="{INK}" stroke-width="2.4"/>'
            f'<path d="M{cx-h*0.25},{cy+h*0.1} L{cx-h*0.55},{cy-h*0.3} L{cx-h*0.25},{cy-h*0.62}" fill="none" stroke="{BLU}" stroke-width="{h*0.12}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M{cx+h*0.25},{cy+h*0.1} L{cx+h*0.55},{cy-h*0.3} L{cx+h*0.25},{cy-h*0.62}" fill="none" stroke="{BLU}" stroke-width="{h*0.12}" stroke-linecap="round" stroke-linejoin="round"/>')


def _apic(kind, cx, cy, s, col=None):
    from defs._pk_b2 import apic
    if kind == "stamp": return _stamp(cx, cy, s / 2)
    if kind == "head": return _head(cx, cy, s / 2)
    return apic(kind, cx, cy, s, COL.get(col, col) if col else None)


def acts(kinds, s=80, gap=14, blanks=0, ring=0, cols=None):
    """picture cards in a row (an action or object pattern), then dashed empty cards with a ?; ring = how many cards
    at the start to loop round (the part that repeats)."""
    c = s + 18
    cols = cols or [None] * len(kinds)
    body = ""
    if ring:
        body += f'<rect x="2" y="2" width="{ring*(c+gap)-gap+8}" height="{c+8}" rx="16" fill="#fff3c4" stroke="#e0a400" stroke-width="3.5"/>'
    for i, (k, cl) in enumerate(zip(kinds, cols)):
        x = 6 + i * (c + gap)
        body += f'<rect x="{x}" y="6" width="{c}" height="{c}" rx="12" fill="#fbfbfb" stroke="#777" stroke-width="2.4"/>' + _apic(k, x + c / 2, 6 + c / 2, s, cl)
    for j in range(blanks):
        x = 6 + (len(kinds) + j) * (c + gap)
        body += (f'<rect x="{x}" y="6" width="{c}" height="{c}" rx="12" fill="#f4f8fd" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>'
                 f'<text x="{x+c/2}" y="{6+c*0.7}" {_F} font-size="{c*0.55}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>')
    n = len(kinds) + blanks
    return svg._svg(12 + n * (c + gap) - gap, c + 12, body)


def beads(cols, s=46, gap=10, blanks=0, q=True, amp=None):
    """beads threaded on a wavy string; blanks = dashed empty beads at the end (to color or draw)."""
    n = len(cols) + blanks
    amp = s * 0.45 if amp is None else amp
    W = 12 + n * (s + gap) + s
    H = s + 2 * amp + 12
    pts = [(6 + s / 2 + i * (s + gap), H / 2 + (amp if i % 2 else -amp)) for i in range(n)]
    d = f"M4,{H/2} " + " ".join(f"L{x:.1f},{y:.1f}" for x, y in pts) + f" L{W-4},{H/2}"
    body = f'<path d="{d}" fill="none" stroke="#555" stroke-width="3" stroke-linejoin="round"/>'
    for i, (x, y) in enumerate(pts):
        if i < len(cols):
            body += (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s/2}" fill="{COL.get(cols[i], cols[i])}" stroke="{INK}" stroke-width="2.4"/>'
                     f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s*0.1}" fill="#fff" stroke="{INK}" stroke-width="1.2"/>')
        else:
            body += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s/2}" fill="#f4f8fd" stroke="{BLU}" stroke-width="3" stroke-dasharray="6 5"/>'
            if q:
                body += f'<text x="{x:.1f}" y="{y+s*0.2:.1f}" {_F} font-size="{s*0.55}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>'
    return svg._svg(W, H, body)


def objs(kinds, s=70, gap=14, blanks=0, cols=None, q=True):
    """objects in a line (a pattern), then dashed empty boxes with a ?."""
    cols = cols or [None] * len(kinds)
    body = "".join(_item(k, 4 + s / 2 + i * (s + gap), 4 + s / 2, s, c) for i, (k, c) in enumerate(zip(kinds, cols)))
    for j in range(blanks):
        x = 4 + (len(kinds) + j) * (s + gap)
        body += f'<rect x="{x}" y="4" width="{s}" height="{s}" rx="10" fill="#f4f8fd" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>'
        if q:
            body += f'<text x="{x+s/2}" y="{4+s*0.72}" {_F} font-size="{s*0.6}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>'
    n = len(kinds) + blanks
    return svg._svg(8 + n * (s + gap) - gap, s + 8, body)
