"""Shared drawings for the PK4 (WRM Reception) lessons of batch 7: Spring Block 6 Step 7 (Patterns in the environment),
Summer Block 1 Steps 1 to 6 (numbers beyond 10, counting beyond 20) and Summer Block 2 Steps 1 to 4 (add more,
how many did I add, take away, how many did I take away).
Not a lesson (name starts with _). Big, simple, uncluttered pictures for 4-year-olds (SPED / ELL): pattern strips,
scarves, floor tiles, a woven band, a plate with beads around the rim, egg boxes with pom-poms, cube towers (a ten
in yellow and the extra ones in blue), staircases with a missing tower, number tracks with gaps, children counting
in a circle, sea creatures in rows of 5, a hundred square part, two-color ten frames and first / then / now strips."""
import math
import random
import svg
from lessons import _gd  # noqa: F401
from defs._w07_k import _w
from defs._pk_a import lettered, pkpic, side, stack, frame, caption, numcard, INK, BLU, _F
from defs._k_addition import RED, YEL, GRN, ORG, K

PUR, PNK, TEAL, NAVY = "#7b4bb7", "#e85d9a", "#1aa39a", "#2b3a8c"
TEN, EXTRA = "#f2c300", "#3b5bdb"          # the full ten (yellow) and the extra ones (blue), as on the WRM slides
GREY = "#9aa3ad"
PAPER = "#fffdf6"      # off-white: cells children do not write in (the sheet sizes white cells as write-in boxes)
V = lambda s: f'<div class="vis">{s}</div>'


def opts(*svgs, gap=30, pad=10, write=False):
    """pictures side by side, each in its own box (to circle one)."""
    out = lettered(*[frame(s, pad=pad) for s in svgs], gap=gap)
    return _w(out) if write else out


def arrow(w=80, h=44, col=INK):
    return svg._svg(w, h, f'<line x1="4" y1="{h/2}" x2="{w-18}" y2="{h/2}" stroke="{col}" stroke-width="6"/>'
                          f'<polygon points="{w-22},{h/2-13} {w-2},{h/2} {w-22},{h/2+13}" fill="{col}"/>')


# ---------- pattern motifs ----------
def mot(kind, cx, cy, s, col):
    """one pattern motif centered at (cx, cy), about s wide."""
    h = s / 2
    st = f'stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"'
    if kind == "heart":
        return (f'<path d="M{cx},{cy+h*0.85} C{cx-h*1.1},{cy+h*0.05} {cx-h*0.85},{cy-h*0.95} {cx},{cy-h*0.4} '
                f'C{cx+h*0.85},{cy-h*0.95} {cx+h*1.1},{cy+h*0.05} {cx},{cy+h*0.85} Z" fill="{col}" {st}/>')
    if kind == "star":
        pts = " ".join(f"{cx+(h*0.95 if i % 2 == 0 else h*0.42)*math.cos(-math.pi/2+i*math.pi/5):.1f},"
                       f"{cy+(h*0.95 if i % 2 == 0 else h*0.42)*math.sin(-math.pi/2+i*math.pi/5):.1f}" for i in range(10))
        return f'<polygon points="{pts}" fill="{col}" {st}/>'
    if kind == "moon":
        return (f'<path d="M{cx+h*0.25},{cy-h*0.85} A{h*0.85},{h*0.85} 0 1 0 {cx+h*0.25},{cy+h*0.85} '
                f'A{h*0.62},{h*0.62} 0 1 1 {cx+h*0.25},{cy-h*0.85} Z" fill="{col}" {st}/>')
    if kind == "circle":
        return f'<circle cx="{cx}" cy="{cy}" r="{h*0.8}" fill="{col}" {st}/>'
    if kind == "square":
        return f'<rect x="{cx-h*0.75}" y="{cy-h*0.75}" width="{h*1.5}" height="{h*1.5}" fill="{col}" {st}/>'
    if kind == "tri":
        return f'<polygon points="{cx},{cy-h*0.85} {cx+h*0.9},{cy+h*0.75} {cx-h*0.9},{cy+h*0.75}" fill="{col}" {st}/>'
    if kind == "diamond":
        return f'<polygon points="{cx},{cy-h*0.9} {cx+h*0.7},{cy} {cx},{cy+h*0.9} {cx-h*0.7},{cy}" fill="{col}" {st}/>'
    if kind == "leaf":
        return (f'<path d="M{cx-h*0.85},{cy+h*0.5} Q{cx-h*0.6},{cy-h*0.8} {cx+h*0.85},{cy-h*0.5} Q{cx+h*0.6},{cy+h*0.8} {cx-h*0.85},{cy+h*0.5} Z" fill="{col}" {st}/>'
                f'<line x1="{cx-h*0.7}" y1="{cy+h*0.4}" x2="{cx+h*0.7}" y2="{cy-h*0.4}" stroke="{INK}" stroke-width="1.6"/>')
    if kind == "flower":
        return pkpic("flower", cx, cy, s * 0.95, col)
    if kind == "blank":
        return (f'<rect x="{cx-h*0.92}" y="{cy-h*0.92}" width="{h*1.84}" height="{h*1.84}" rx="10" fill="white" stroke="{BLU}" '
                f'stroke-width="3" stroke-dasharray="8 6"/>')
    if kind == "ring":                     # an empty circle to color in
        return f'<circle cx="{cx}" cy="{cy}" r="{h*0.8}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
    return pkpic(kind, cx, cy, s, col)


def band(seq, n, s=80, gap=10, blanks=0, ring=False, bg="#fff7e0", q=False, write=False):
    """a border strip (fabric, wrapping paper) with motifs: seq = [(kind, color), ...] repeats for n motifs, then
    `blanks` dashed boxes to draw or color in; ring = a blue loop around the first repeating part."""
    tot = n + blanks
    W, H = 16 + tot * (s + gap) - gap, s + 24
    b = f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="12" fill="{bg}" stroke="{INK}" stroke-width="2.4"/>'
    for i in range(tot):
        cx, cy = 8 + s / 2 + i * (s + gap), H / 2
        if i < n:
            k, c = seq[i % len(seq)]
            b += mot(k, cx, cy, s * 0.86, c)
        else:
            b += mot("blank", cx, cy, s, None).replace('fill="white"', f'fill="{PAPER}"' if q else 'fill="white" data-cell="1"')
            if q:
                b += f'<text x="{cx}" y="{cy+s*0.22}" {_F} font-size="{s*0.6}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>'
    if ring:
        u = len(seq)
        b += (f'<rect x="{6-gap/2+4}" y="5" width="{u*(s+gap)-2}" height="{H-10}" rx="16" fill="none" stroke="{BLU}" '
              f'stroke-width="4" stroke-dasharray="10 6"/>')
    out = svg._svg(W, H, b)
    return _w(out) if write else out


def messy(n=9, W=420, H=104, kinds=("circle", "heart", "star"), cols=(RED, BLU, YEL, GRN, PUR), seed=4, bg="#fff7e0"):
    """the same size strip with motifs of mixed size, color and place (NOT a repeating pattern)."""
    rnd = random.Random(seed)
    b = f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="12" fill="{bg}" stroke="{INK}" stroke-width="2.4"/>'
    xs = [24 + i * (W - 48) / max(1, n - 1) for i in range(n)]
    for i, x in enumerate(xs):
        s = rnd.choice((30, 44, 60))
        y = rnd.uniform(14 + s / 2, H - 14 - s / 2)
        b += mot(rnd.choice(kinds), x + rnd.uniform(-8, 8), y, s, rnd.choice(cols))
    return svg._svg(W, H, b)


def scarf(cols, n=8, sw=46, H=150, blanks=0, write=False):
    """a scarf with stripes: colors in `cols` repeat for n stripes, then `blanks` white stripes to color."""
    tot = n + blanks
    W = 40 + tot * sw
    b = ""
    for i in range(tot):
        x = 20 + i * sw
        c = cols[i % len(cols)] if i < n else "white"
        dash = '' if i < n else ' stroke-dasharray="7 5"'
        b += f'<rect x="{x}" y="14" width="{sw}" height="{H-28}" fill="{c}" stroke="{INK}" stroke-width="2.2"{dash}/>'
    for e in (8, W - 8):                         # fringe
        for j in range(6):
            y = 24 + j * (H - 48) / 5
            b += f'<line x1="{e}" y1="{y}" x2="{20 if e < 20 else W-20}" y2="{y}" stroke="{INK}" stroke-width="2.4"/>'
    out = svg._svg(W, H, b)
    return _w(out) if write else out


def tiles(cols, per=4, rows=2, s=70, blanks=0, write=False):
    """floor tiles: colors in `cols` repeat along the rows; the last `blanks` tiles are white to color."""
    n = per * rows
    b = ""
    for i in range(n):
        x, y = 4 + (i % per) * s, 4 + (i // per) * s
        filled = i < n - blanks
        c = cols[i % len(cols)] if filled else "white"
        b += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{c}" stroke="{INK}" stroke-width="2.6"/>'
        if filled:
            b += f'<polygon points="{x+s/2},{y+s*0.18} {x+s*0.82},{y+s/2} {x+s/2},{y+s*0.82} {x+s*0.18},{y+s/2}" fill="white" opacity="0.55"/>'
    out = svg._svg(per * s + 8, rows * s + 8, b)
    return _w(out) if write else out


def sadu(seq, n=8, s=64, blanks=0, write=False):
    """a woven band (like Al Sadu weaving): triangles up and down; seq = colors that repeat."""
    tot = n + blanks
    W, H = tot * s + 8, s + 40
    b = f'<rect x="4" y="4" width="{W-8}" height="{H-8}" fill="#f3e6cc" stroke="{INK}" stroke-width="2.4"/>'
    b += f'<rect x="4" y="4" width="{W-8}" height="12" fill="{INK}"/><rect x="4" y="{H-16}" width="{W-8}" height="12" fill="{INK}"/>'
    for i in range(tot):
        x0 = 4 + i * s
        if i < n:
            c = seq[i % len(seq)]
            up = i % 2 == 0
            pts = (f"{x0+4},{H-20} {x0+s/2},{20} {x0+s-4},{H-20}" if up else f"{x0+4},{20} {x0+s/2},{H-20} {x0+s-4},{20}")
            b += f'<polygon points="{pts}" fill="{c}" stroke="{INK}" stroke-width="2"/>'
        else:
            b += f'<rect x="{x0+5}" y="20" width="{s-10}" height="{H-40}" rx="6" fill="white" stroke="{BLU}" stroke-width="3" stroke-dasharray="7 5"/>'
    out = svg._svg(W, H, b)
    return _w(out) if write else out


def ringplate(seq, n=10, blanks=0, R=120, bs=40, write=False):
    """a paper plate with n beads around the rim: colors in seq repeat; the last `blanks` beads are empty rings."""
    S = 2 * R + bs + 16
    c = S / 2
    b = (f'<circle cx="{c}" cy="{c}" r="{R+bs/2+2}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
         f'<circle cx="{c}" cy="{c}" r="{R-bs/2-6}" fill="none" stroke="#c9ccd1" stroke-width="2"/>')
    for i in range(n):
        a = -math.pi / 2 + i * 2 * math.pi / n
        x, y = c + R * math.cos(a), c + R * math.sin(a)
        if i < n - blanks:
            b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{bs/2}" fill="{seq[i % len(seq)]}" stroke="{INK}" stroke-width="2.4"/>'
        else:
            b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{bs/2}" fill="white" stroke="{INK}" stroke-width="2.6" stroke-dasharray="6 4"/>'
    out = svg._svg(S, S, b)
    return _w(out) if write else out


def beads(cols, blanks=0, s=64, write=False):
    """beads on a string: colored beads, then `blanks` white beads to color."""
    n = len(cols) + blanks
    W = n * (s + 8) + 30
    b = f'<line x1="6" y1="{s/2+6}" x2="{W-6}" y2="{s/2+6}" stroke="{INK}" stroke-width="3"/>'
    for i in range(n):
        c = cols[i] if i < len(cols) else "white"
        b += f'<circle cx="{16+s/2+i*(s+8)}" cy="{s/2+6}" r="{s/2}" fill="{c}" stroke="{INK}" stroke-width="2.6"/>'
    out = svg._svg(W, s + 12, b)
    return _w(out) if write else out


# ---------- numbers beyond 10 ----------
POM = [RED, GRN, BLU, YEL, PUR]


def eggbox(n, s=60, cols=None, write=False):
    """a 10-hole egg box (2 rows of 5) with n pom-poms filled five-wise."""
    W, H = 5 * s + 24, 2 * s + 24
    b = f'<rect x="3" y="3" width="{W-6}" height="{H-6}" rx="16" fill="#d9b48a" stroke="{INK}" stroke-width="2.6"/>'
    for i in range(10):
        cx, cy = 12 + s / 2 + (i % 5) * s, 12 + s / 2 + (i // 5) * s
        b += f'<circle cx="{cx}" cy="{cy}" r="{s*0.42}" fill="#c49a6c" stroke="#8a6a44" stroke-width="2"/>'
        if i < n:
            c = (cols or POM)[i % len(cols or POM)]
            b += f'<circle cx="{cx}" cy="{cy}" r="{s*0.34}" fill="{c}" stroke="{INK}" stroke-width="1.8"/>'
    out = svg._svg(W, H, b)
    return _w(out) if write else out


def eggs(n, s=60, gap=18, sidebyside=False):
    """a full egg box (10) and a second box with n - 10."""
    a, b_ = eggbox(10, s), eggbox(n - 10, s, cols=[PNK])
    return side(a, b_, gap=gap) if sidebyside else stack(a, b_, gap=gap)


def tower(n, s=26, ten=TEN, extra=EXTRA, flat=False):
    """a cube tower of n: the first 10 cubes yellow (a ten), the rest blue. flat = lying down, left to right."""
    b = ""
    for j in range(n):
        c = ten if j < 10 else extra
        if flat:
            b += f'<rect x="{4+j*s}" y="4" width="{s}" height="{s}" fill="{c}" stroke="{INK}" stroke-width="2"/>'
        else:
            b += f'<rect x="4" y="{4+(n-1-j)*s}" width="{s}" height="{s}" fill="{c}" stroke="{INK}" stroke-width="2"/>'
    return svg._svg(n * s + 8, s + 8, b) if flat else svg._svg(s + 8, n * s + 8, b)


def stairs(lo, hi, missing=(), s=20, gap=14, labels=True, fs=None, write=False):
    """a staircase of cube towers lo..hi (each one more), ten yellow and the rest blue, with number labels under;
    towers in `missing` are a dashed gap with a ? label."""
    nums = list(range(lo, hi + 1))
    tw = max(s + 12, 56)
    H = hi * s
    fs = fs or tw * 0.62
    b = ""
    for i, v in enumerate(nums):
        x = 4 + i * (tw + gap)
        cx = x + tw / 2
        if v in missing:
            b += (f'<rect x="{x}" y="{4+H-v*s}" width="{tw}" height="{v*s}" fill="none" stroke="{GREY}" stroke-width="2.4" stroke-dasharray="7 5"/>'
                  f'<text x="{cx}" y="{4+H-v*s/2+12}" {_F} font-size="34" font-weight="700" fill="{GREY}" text-anchor="middle">?</text>')
        else:
            for j in range(v):
                c = TEN if j < 10 else EXTRA
                b += f'<rect x="{x+4}" y="{4+H-(j+1)*s}" width="{tw-8}" height="{s}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
        if labels:
            lab = "?" if v in missing else str(v)
            col = BLU if v in missing else INK
            b += (f'<rect x="{x}" y="{H+12}" width="{tw}" height="{tw*0.9}" rx="6" fill="#fdf3e3" stroke="{INK}" stroke-width="2"/>'
                  f'<text x="{cx}" y="{H+12+tw*0.66}" {_F} font-size="{fs}" font-weight="700" fill="{col}" text-anchor="middle">{lab}</text>')
    W = 8 + len(nums) * (tw + gap) - gap
    out = svg._svg(W, H + 16 + (tw if labels else 0), b)
    return _w(out) if write else out


def ntrack(lo, hi, s=64, hide=(), ring=(), q=True, fill=None, write=False):
    """a big number track lo..hi; numbers in hide are dashed empty boxes (with ?), numbers in ring are circled."""
    b = ""
    for i, v in enumerate(range(lo, hi + 1)):
        x = 4 + i * s
        if v in hide:
            b += f'<rect x="{x+3}" y="7" width="{s-6}" height="{s-6}" rx="8" fill="{PAPER if q else "white"}" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>'
            if q:
                b += f'<text x="{x+s/2}" y="{4+s*0.72}" {_F} font-size="{s*0.56}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>'
            continue
        f = (fill or {}).get(v, PAPER)
        b += (f'<rect x="{x}" y="4" width="{s}" height="{s}" fill="{f}" stroke="{INK}" stroke-width="2.6"/>'
              f'<text x="{x+s/2}" y="{4+s*0.72}" {_F} font-size="{s*0.52}" font-weight="700" text-anchor="middle">{v}</text>')
        if v in ring:
            b += f'<circle cx="{x+s/2}" cy="{4+s/2}" r="{s*0.44}" fill="none" stroke="{BLU}" stroke-width="4"/>'
    out = svg._svg((hi - lo + 1) * s + 8, s + 8, b)
    return _w(out) if write else out


def cards(nums, w=96, h=112, fs=60, gap=30, fill="#fff3c4"):
    """numeral cards side by side (to circle one)."""
    return side(*[numcard(v, w=w, h=h, fs=fs, fill=fill) for v in nums], gap=gap)


def chart(lo, hi, per=10, s=54, hide=(), fill=None, write=False):
    """part of a hundred square: rows of `per` numbers from lo to hi; hidden numbers are dashed boxes."""
    b = ""
    nums = list(range(lo, hi + 1))
    for i, v in enumerate(nums):
        x, y = 4 + (i % per) * s, 4 + (i // per) * s
        if v in hide:
            b += f'<rect x="{x+3}" y="{y+3}" width="{s-6}" height="{s-6}" rx="6" fill="{PAPER}" stroke="{BLU}" stroke-width="3" stroke-dasharray="7 5"/>'
            continue
        f = (fill or {}).get(v, PAPER)
        b += (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{f}" stroke="{INK}" stroke-width="2"/>'
              f'<text x="{x+s/2}" y="{y+s*0.68}" {_F} font-size="{s*0.46}" font-weight="700" text-anchor="middle">{v}</text>')
    rows = (len(nums) + per - 1) // per
    out = svg._svg(per * s + 8, rows * s + 8, b)
    return _w(out) if write else out


SHIRTS = ["#2f6fd1", "#e8524a", "#3fae5a", "#f2a01a", "#7b4bb7", "#1aa39a"]


def kid(cx, base, h, shirt, hair="#4a2f1b", skin="#e9b98f"):
    """a simple standing child, feet on y = base, about h tall."""
    r = h * 0.15
    hy = base - h + r
    return (f'<rect x="{cx-h*0.14}" y="{base-h*0.34}" width="{h*0.1}" height="{h*0.34}" fill="#333"/>'
            f'<rect x="{cx+h*0.04}" y="{base-h*0.34}" width="{h*0.1}" height="{h*0.34}" fill="#333"/>'
            f'<path d="M{cx-h*0.2},{base-h*0.32} L{cx-h*0.17},{hy+r+4} L{cx+h*0.17},{hy+r+4} L{cx+h*0.2},{base-h*0.32} Z" fill="{shirt}" {K}/>'
            f'<circle cx="{cx}" cy="{hy}" r="{r}" fill="{skin}" {K}/>'
            f'<path d="M{cx-r},{hy-r*0.1} Q{cx},{hy-r*1.5} {cx+r},{hy-r*0.1} Q{cx},{hy-r*0.6} {cx-r},{hy-r*0.1} Z" fill="{hair}"/>'
            f'<circle cx="{cx-r*0.35}" cy="{hy+r*0.05}" r="{r*0.1}" fill="{INK}"/><circle cx="{cx+r*0.35}" cy="{hy+r*0.05}" r="{r*0.1}" fill="{INK}"/>'
            f'<path d="M{cx-r*0.35},{hy+r*0.45} Q{cx},{hy+r*0.7} {cx+r*0.35},{hy+r*0.45}" fill="none" stroke="{INK}" stroke-width="1.6"/>')


def bubble(cx, cy, w, h, text, fs=None, col=INK, tail=True):
    fs = fs or h * 0.66
    t = (f'<polygon points="{cx-8},{cy+h/2-2} {cx+8},{cy+h/2-2} {cx-2},{cy+h/2+16}" fill="white" stroke="{INK}" stroke-width="2.2"/>' if tail else "")
    t += f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="12" fill="white" stroke="{INK}" stroke-width="2.4"/>'
    t += f'<rect x="{cx-10}" y="{cy+h/2-4}" width="20" height="6" fill="white"/>' if tail else ""
    if text == "?":
        t += f'<text x="{cx}" y="{cy+fs*0.36}" {_F} font-size="{fs}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>'
    elif text:
        t += f'<text x="{cx}" y="{cy+fs*0.36}" {_F} font-size="{fs}" font-weight="700" fill="{col}" text-anchor="middle">{text}</text>'
    return t


def kids_count(nums, h=150, gap=96, bw=84, bh=58):
    """children in a line, each saying one number in a speech bubble ("?" = what does this child say?)."""
    n = len(nums)
    W = 20 + n * gap
    H = h + bh + 30
    b = ""
    for i, v in enumerate(nums):
        cx = 10 + gap / 2 + i * gap
        b += kid(cx, H - 4, h, SHIRTS[i % len(SHIRTS)], hair=["#4a2f1b", "#1b1b1b", "#8a5a2b"][i % 3])
        if v is not None:
            b += bubble(cx, 4 + bh / 2, bw, bh, str(v))
    return svg._svg(W, H, b)


def teacher_kids(say, reply, h=180):
    """a teacher saying a number and the children saying the next one ("I count, you count")."""
    W, H = 560, h + 90
    b = kid(80, H - 4, h, "#f2c300", hair="#8a5a2b")
    b += bubble(150, 46, 110, 70, str(say))
    for i in range(4):
        b += kid(300 + i * 62, H - 4, h * 0.72, SHIRTS[i], hair=["#4a2f1b", "#1b1b1b", "#8a5a2b", "#1b1b1b"][i])
    b += bubble(395, 110, 110, 70, str(reply))
    return svg._svg(W, H, b)


# ---------- sea creatures ----------
def crab(cx, cy, s, col="#e8603c"):
    h = s / 2
    legs = "".join(f'<line x1="{cx+sg*h*0.4}" y1="{cy+h*0.1+k*h*0.18}" x2="{cx+sg*h*0.95}" y2="{cy+h*0.25+k*h*0.25}" stroke="{INK}" stroke-width="2"/>'
                   for sg in (-1, 1) for k in range(3))
    claws = "".join(f'<circle cx="{cx+sg*h*0.75}" cy="{cy-h*0.55}" r="{h*0.22}" fill="{col}" {K}/>'
                    f'<line x1="{cx+sg*h*0.45}" y1="{cy-h*0.1}" x2="{cx+sg*h*0.7}" y2="{cy-h*0.4}" stroke="{INK}" stroke-width="2.2"/>' for sg in (-1, 1))
    return (legs + claws + f'<ellipse cx="{cx}" cy="{cy+h*0.1}" rx="{h*0.62}" ry="{h*0.42}" fill="{col}" {K}/>'
            f'<circle cx="{cx-h*0.2}" cy="{cy-h*0.12}" r="{h*0.08}" fill="{INK}"/><circle cx="{cx+h*0.2}" cy="{cy-h*0.12}" r="{h*0.08}" fill="{INK}"/>')


def starfish(cx, cy, s, col="#f2a01a"):
    return mot("star", cx, cy, s, col)


def critter(kind, cx, cy, s, col=None):
    if kind == "crab":
        return crab(cx, cy, s, col or "#e8603c")
    if kind == "starfish":
        return starfish(cx, cy, s, col or "#f2a01a")
    return pkpic(kind, cx, cy, s, col)


def rows5(kind, n, s=52, gap=14, rgap=16, cols=None, per=5, write=False):
    """n pictures in rows of 5 (easy to touch and count past 20)."""
    rows = (n + per - 1) // per
    b = ""
    for i in range(n):
        cx = 4 + s / 2 + (i % per) * (s + gap)
        cy = 4 + s / 2 + (i // per) * (s + rgap)
        c = cols[i % len(cols)] if cols else None
        b += critter(kind, cx, cy, s, c)
    out = svg._svg(8 + per * (s + gap) - gap, 8 + rows * (s + rgap) - rgap, b)
    return _w(out) if write else out


def net(kind, n, W=520, H=260, s=46, seed=7, cols=None):
    """a fishing net (a big oval) with n sea creatures caught in it, spread out."""
    rnd = random.Random(seed)
    b = (f'<ellipse cx="{W/2}" cy="{H/2}" rx="{W/2-6}" ry="{H/2-6}" fill="#e6f1fb" stroke="{NAVY}" stroke-width="3"/>')
    for k in range(1, 9):
        x = W * k / 9
        b += f'<line x1="{x}" y1="10" x2="{x}" y2="{H-10}" stroke="#b9cde3" stroke-width="1.4"/>'
    for k in range(1, 5):
        y = H * k / 5
        b += f'<line x1="10" y1="{y}" x2="{W-10}" y2="{y}" stroke="#b9cde3" stroke-width="1.4"/>'
    pts = []
    tries = 0
    while len(pts) < n and tries < 5000:
        tries += 1
        x, y = rnd.uniform(s, W - s), rnd.uniform(s * 0.8, H - s * 0.8)
        if ((x - W / 2) / (W / 2 - s * 0.8)) ** 2 + ((y - H / 2) / (H / 2 - s * 0.7)) ** 2 > 1: continue
        if all((x - a) ** 2 + (y - c) ** 2 > (s * 1.05) ** 2 for a, c in pts): pts.append((x, y))
    for i, (x, y) in enumerate(pts):
        b += critter(kind, x, y, s, cols[i % len(cols)] if cols else None)
    return svg._svg(W, H, b)


# ---------- add and take away ----------
def tf(red=0, yel=0, out=0, s=66, c1=RED, c2=YEL, write=False, paper=None):
    """a ten frame filled five-wise: `red` counters, then `yel` counters in the second color, then `out` dashed
    empty rings (counters that were taken away)."""
    b = ""
    for i in range(10):
        x, y = 4 + (i % 5) * s, 4 + (i // 5) * s
        b += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{paper or ("white" if write else PAPER)}" stroke="{INK}" stroke-width="2.6"{' data-cell="1"' if (paper == "white" or write) else ''}/>'
        cx, cy = x + s / 2, y + s / 2
        if i < red:
            b += f'<circle cx="{cx}" cy="{cy}" r="{s*0.36}" fill="{c1}" stroke="{INK}" stroke-width="2"/>'
        elif i < red + yel:
            b += f'<circle cx="{cx}" cy="{cy}" r="{s*0.36}" fill="{c2}" stroke="{INK}" stroke-width="2"/>'
        elif i < red + yel + out:
            b += f'<circle cx="{cx}" cy="{cy}" r="{s*0.36}" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="6 5"/>'
    o = svg._svg(5 * s + 8, 2 * s + 8, b)
    return _w(o) if write else o


def group(kind, n, s=64, per=5, gap=12, cross=0, cols=None):
    """n pictures in rows of `per`; the last `cross` ones are crossed out (taken away)."""
    rows = max(1, (n + per - 1) // per)
    b = ""
    for i in range(n):
        cx = 4 + s / 2 + (i % per) * (s + gap)
        cy = 4 + s / 2 + (i // per) * (s + gap)
        b += critter(kind, cx, cy, s, cols[i % len(cols)] if cols else None)
        if i >= n - cross:
            b += (f'<line x1="{cx-s*0.45}" y1="{cy-s*0.45}" x2="{cx+s*0.45}" y2="{cy+s*0.45}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>'
                  f'<line x1="{cx+s*0.45}" y1="{cy-s*0.45}" x2="{cx-s*0.45}" y2="{cy+s*0.45}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>')
    w = min(n, per) if n else 1
    return svg._svg(8 + w * (s + gap) - gap, 8 + rows * (s + gap) - gap, b)


def panel(inner, label, w=None, fill="#fff7e0"):
    """a labeled story panel: First / Then / Now."""
    return caption(frame(inner, pad=12, fill=fill), label, fs=30)


def story(*panels, gap=26):
    """story panels left to right with arrows between them."""
    items = []
    for i, p in enumerate(panels):
        if i: items.append(arrow(64, 40))
        items.append(p)
    return side(*items, gap=gap / 2)


def plate(n, kind="bun", s=70, W=None, H=None, per=5, cross=0, cols=None):
    """a big plate (oval) with n pictures on it in rows (the last `cross` crossed out)."""
    g = group(kind, n, s=s, per=per, cross=cross, cols=cols) if n else svg._svg(s, s, "")
    import re as _re
    vb = _re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', g)
    gw, gh = float(vb.group(1)), float(vb.group(2))
    W, H = W or gw + 90, H or gh + 70
    inner = g[g.index('>') + 1:-len('</svg>')]
    b = (f'<ellipse cx="{W/2}" cy="{H/2}" rx="{W/2-4}" ry="{H/2-4}" fill="white" stroke="{INK}" stroke-width="2.8"/>'
         f'<ellipse cx="{W/2}" cy="{H/2}" rx="{W/2-22}" ry="{H/2-20}" fill="none" stroke="#c9ccd1" stroke-width="2"/>'
         f'<g transform="translate({(W-gw)/2},{(H-gh)/2})">{inner}</g>')
    return svg._svg(W, H, b)


def jar(n, s=34, W=170, H=220, cols=None):
    """a clear jar with n marbles in it."""
    b = (f'<rect x="20" y="40" width="{W-40}" height="{H-46}" rx="22" fill="#e6f1fb" stroke="{INK}" stroke-width="3"/>'
         f'<rect x="32" y="18" width="{W-64}" height="26" rx="6" fill="#b07a3a" stroke="{INK}" stroke-width="2.4"/>')
    per = max(1, int((W - 56) // s))
    for i in range(n):
        cx = 28 + s / 2 + (i % per) * s + (s / 2 if (i // per) % 2 else 0) * 0.4
        cy = H - 10 - s / 2 - (i // per) * (s * 0.92)
        b += f'<circle cx="{cx}" cy="{cy}" r="{s*0.44}" fill="{(cols or [BLU, GRN, RED, PUR, ORG])[i % len(cols or [1]*5)]}" stroke="{INK}" stroke-width="1.8"/>'
    return svg._svg(W, H, b)


def pond(n, kind="duck", s=70, W=None, H=None, per=5):
    """a pond (blue oval) with n pictures in rows."""
    g = group(kind, n, s=s, per=per) if n else svg._svg(s, s, "")
    import re as _re
    vb = _re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', g)
    gw, gh = float(vb.group(1)), float(vb.group(2))
    W, H = W or gw + 90, H or gh + 60
    inner = g[g.index('>') + 1:-len('</svg>')]
    b = (f'<ellipse cx="{W/2}" cy="{H/2}" rx="{W/2-4}" ry="{H/2-4}" fill="#cfe8fb" stroke="{NAVY}" stroke-width="2.8"/>'
         f'<g transform="translate({(W-gw)/2},{(H-gh)/2})">{inner}</g>')
    return svg._svg(W, H, b)


# ---------- small fixes ----------
def tiles2(cols, per=4, rows=2, s=70, blanks=0, write=False):
    """floor tiles in colors that repeat; the last `blanks` tiles are dashed white (to color)."""
    n = per * rows
    b = ""
    for i in range(n):
        x, y = 4 + (i % per) * s, 4 + (i // per) * s
        if i < n - blanks:
            b += (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{cols[i % len(cols)]}" stroke="{INK}" stroke-width="2.6"/>'
                  f'<polygon points="{x+s/2},{y+s*0.2} {x+s*0.8},{y+s/2} {x+s/2},{y+s*0.8} {x+s*0.2},{y+s/2}" fill="white" opacity="0.6"/>')
        else:
            b += f'<rect x="{x+3}" y="{y+3}" width="{s-6}" height="{s-6}" fill="white" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6" data-cell="1"/>'
    out = svg._svg(per * s + 8, rows * s + 8, b)
    return _w(out) if write else out


# ---------- lesson plumbing ----------
def W4(q, pic, a, slide, strand, when):
    """one warm-up box (picture-led, never today's skill)."""
    return dict(q=f'{q}{V(pic)}', a=a, slide=slide, strand=strand, when=when, calc=False)


def finish(L, warm4, student_intro):
    assert len(warm4) == 4, L["id"]          # PK4 warm-up: 4 boxes, 2 x 2, easy to hard (teacher, 24 Nov)
    L["warm4"] = warm4
    L["warm"] = [dict(low=warm4[0], high=warm4[2]), dict(low=warm4[1], high=warm4[3])]
    L["sheet_skip"] = ["learn", "ido", "wedo"]
    L["student_intro"] = student_intro


def attach(L, **parts):
    for k, gs in parts.items():
        assert len(gs) == len(L[k]), (L["id"], k, len(gs), len(L[k]))
        for p, g in zip(L[k], gs):
            p["guide"] = g


def warm_guide(tier2):
    return _gd(intro="In this warm-up we practice 4 skills from before.",
               steps=["Read each box aloud.", "Children do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
               point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.", tier2=tier2)


def _li(xs):
    return "".join(f"<li>{x}</li>" for x in xs)


def gdict(one, dnm, model, avoid, warm, check, gate, words, tw, routine, ido, ido_watch, wedo, wedo_watch, youdo, skip,
          exit_items, showcall, stems, support, resources):
    """the Guide D section dict in the house layout."""
    return {
        "Title": f"<h4>Lesson in one sentence</h4><p>{one}</p>\n<div class=\"dnm\"><b>Do not miss:</b> {dnm}</div>\n"
                 f"<h4>Key model</h4><p>{model}</p>\n<h4>Avoid</h4><p>{avoid}</p>",
        "Warm-up": f"<h4>Warm-up</h4><p>{warm}</p>",
        "Check": f"<h4>Prerequisite check</h4><ul>{_li(check)}</ul>\n<div class=\"dnm\"><b>Gate:</b> {gate}</div>",
        "Learn": f"<h4>Teach 3 words only</h4><ul>{_li(f'<b>{w}</b> = {m}' for w, m in words)}</ul>\n"
                 f"<h4>Teacher words</h4><ul>{_li(tw)}</ul>\n<h4>Routine</h4><p>{routine}</p>",
        "I Do": f"<h4>Teaching route</h4><ol>{_li(ido)}</ol>\n<h4>Watch for</h4><ul><li><b>{ido_watch[0]}:</b> {ido_watch[1]}</li></ul>",
        "We Do": f"<h4>Whole-class activities</h4><p>{wedo}</p>\n<h4>Watch for</h4><ul><li><b>{wedo_watch[0]}:</b> {wedo_watch[1]}</li></ul>",
        "You Do": f"<h4>Independent work</h4><p>{youdo}</p>\n<h4>Skip if overloaded</h4><p>{skip}</p>",
        "Exit": f"<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul>{_li(exit_items)}</ul>\n<h4>Show call</h4><p>{showcall}</p>",
        "Sheet": f"<h4>Student sheet</h4><p>Page 1: warm-up and check. Page 2: You Do and the exit ticket. Learn, I Do and We Do are on the slides only.</p>\n"
                 f"<h4>Sentence stems</h4><p>{' '.join(stems)}</p><h4>Support</h4><p>{support}</p>\n<h4>Resources</h4><p>{resources}</p>",
    }


def swatch(kind, s=170, seed=3):
    """a square piece of fabric: "stars" (star, moon in rows: a repeating pattern), "dots" (random spots) or
    "swirl" (wavy lines that do not repeat)."""
    rnd = random.Random(seed)
    b = f'<rect x="3" y="3" width="{s-6}" height="{s-6}" rx="12" fill="#fff7e0" stroke="{INK}" stroke-width="2.6"/>'
    if kind == "stars":
        u = (s - 20) / 3
        for i in range(9):
            cx, cy = 10 + u / 2 + (i % 3) * u, 10 + u / 2 + (i // 3) * u
            b += mot("star" if i % 2 == 0 else "moon", cx, cy, u * 0.72, YEL if i % 2 == 0 else NAVY)
    elif kind == "dots":
        for _ in range(14):
            r = rnd.choice((6, 10, 16))
            b += f'<circle cx="{rnd.uniform(14+r, s-14-r):.0f}" cy="{rnd.uniform(14+r, s-14-r):.0f}" r="{r}" fill="{rnd.choice((RED, BLU, PUR, GRN))}" stroke="{INK}" stroke-width="1.4"/>'
    else:
        for k in range(5):
            y = 26 + k * (s - 52) / 4 + rnd.uniform(-8, 8)
            a1, a2 = rnd.uniform(-30, 30), rnd.uniform(-30, 30)
            b += f'<path d="M14,{y:.0f} C{s*0.35:.0f},{y+a1:.0f} {s*0.6:.0f},{y+a2:.0f} {s-14},{y+rnd.uniform(-20,20):.0f}" fill="none" stroke="{rnd.choice((NAVY, TEAL, PNK))}" stroke-width="{rnd.choice((4, 8, 12))}" stroke-linecap="round"/>'
    return svg._svg(s, s, b)


def stripe(col, w=70, h=110):
    """one scarf stripe (a choice card)."""
    return svg._svg(w + 8, h + 8, f'<rect x="4" y="4" width="{w}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="2.4"/>')


def vopts(*svgs, gap=22, pad=10, write=False):
    """pictures one above the other, each in its own box (to circle one)."""
    out = stack(*[frame(s, pad=pad) for s in svgs], gap=gap)
    return _w(out) if write else out


def darrow(w=50, h=70, col=INK):
    """an arrow pointing down."""
    return svg._svg(w, h, f'<line x1="{w/2}" y1="4" x2="{w/2}" y2="{h-18}" stroke="{col}" stroke-width="6"/>'
                          f'<polygon points="{w/2-14},{h-22} {w/2},{h-2} {w/2+14},{h-22}" fill="{col}"/>')


def frames(n, s=60, gap=24, vertical=False, write=False):
    """a teen number on two ten frames: a full ten (red) and n - 10 more (blue)."""
    a, b = tf(10, s=s), tf(n - 10, s=s, c1=EXTRA)
    out = stack(a, b, gap=gap) if vertical else side(a, b, gap=gap)
    return _w(out) if write else out


def empty_frames(s=60, gap=24, vertical=False, write=True):
    out = stack(tf(0, s=s, paper="white"), tf(0, s=s, paper="white"), gap=gap) if vertical else side(tf(0, s=s, paper="white"), tf(0, s=s, paper="white"), gap=gap)
    return _w(out) if write else out


def blank_tower(n, s=26, flat=False):
    """a tower of n white cubes to color."""
    return tower(n, s=s, ten="white", extra="white", flat=flat)


def color_tower(n, s=24, ten_rows=True):
    """n white cubes to color, in rows of 10 (lying down): a first row of 10, then the rest."""
    b = ""
    for j in range(n):
        x, y = 4 + (j % 10) * s, 4 + (j // 10) * (s + 14)
        b += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="white" stroke="{INK}" stroke-width="2" data-cell="1"/>'
    rows = (n + 9) // 10
    return svg._svg(10 * s + 8, rows * (s + 14) - 6, b)


def jumble(ns, s=18, gap=26):
    """cube towers standing in a jumbled order (no labels)."""
    H = max(ns) * s
    b = ""
    for i, v in enumerate(ns):
        x = 4 + i * (s + gap)
        for j in range(v):
            b += f'<rect x="{x}" y="{4+H-(j+1)*s}" width="{s}" height="{s}" fill="{TEN if j < 10 else EXTRA}" stroke="{INK}" stroke-width="1.6"/>'
    return svg._svg(8 + len(ns) * (s + gap) - gap, H + 8, b)


def stairs_color(lo, hi, gapv, s=20, gap=14):
    """a staircase lo..hi where tower gapv is drawn as white cubes to color (labels under, ? under the gap)."""
    out = stairs(lo, hi, s=s, gap=gap)
    nums = list(range(lo, hi + 1))
    tw = max(s + 12, 56)
    i = nums.index(gapv)
    x = 4 + i * (tw + gap)
    H = hi * s
    cover = f'<rect x="{x-2}" y="0" width="{tw+4}" height="{H+8}" fill="white"/>'
    cubes = "".join(f'<rect x="{x+4}" y="{4+H-(j+1)*s}" width="{tw-8}" height="{s}" fill="white" stroke="{INK}" stroke-width="1.6" data-cell="1"/>' for j in range(gapv))
    lab = (f'<rect x="{x}" y="{H+12}" width="{tw}" height="{tw*0.9}" rx="6" fill="#fdf3e3" stroke="{INK}" stroke-width="2"/>'
           f'<text x="{x+tw/2}" y="{H+12+tw*0.66}" {_F} font-size="{tw*0.62}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>')
    return out.replace("</svg>", cover + cubes + lab + "</svg>")


# ---------- spaced warm-up boxes (earlier PK4 weeks; picture-led) ----------
def _wk():
    from defs import _pk_a as A, _pk_b4 as B4, _pk_b3 as B3, _pk_b1 as B1
    from defs._g1_shapes import solid
    return A, B4, B3, B1, solid


def wb(key, when):
    """one ready warm-up box by key (each names its strand)."""
    A, B4, B3, B1, solid = _wk()
    c = lambda col, s=96: svg._svg(s + 8, s + 8, mot("circle", 4 + s / 2, 4 + s / 2, s, col))
    T = {
        "count7": ("Count the counters.", tf(7, s=70), "7", "Number"),
        "count9": ("Count the counters.", tf(9, s=70), "9", "Number"),
        "count6": ("Count the counters.", tf(6, s=70), "6", "Number"),
        "rolls": ("Circle the shape that rolls.", opts(solid("cube", 120, "blue"), solid("sphere", 120, "orange"), gap=50), "the sphere (the ball shape, on the right)", "3-D shapes"),
        "cube": ("Circle the cube.", opts(solid("sphere", 110, "orange"), solid("cube", 110, "blue"), solid("cylinder", 110, "green"), gap=30), "the cube (in the middle)", "3-D shapes"),
        "cylinder": ("Circle the cylinder.", opts(solid("cylinder", 110, "green"), solid("cone", 110, "orange"), solid("cube", 110, "blue"), gap=30), "the cylinder (on the left)", "3-D shapes"),
        "lighter": ("Circle the <b>lighter</b> one.", A.balance("dog", "cat", heavy="left", s=96), "the cat (its side is up)", "Mass"),
        "heavier": ("Circle the <b>heavier</b> one.", A.balance("feather", "brick", heavy="right", s=96), "the brick (its side is down)", "Mass"),
        "double": ("Circle the double.", opts(B4.ladybug(3, 2, s=150), B4.ladybug(3, 3, s=150), gap=40), "the ladybug with 3 and 3 (on the right)", "Doubles"),
        "full": ("Circle the full glass.", opts(B4.vessel("glass", 0.2, 1.1), B4.vessel("glass", 1.0, 1.1), gap=60), "the full glass (on the right)", "Capacity"),
        "empty": ("Circle the <b>empty</b> pitcher.", opts(B4.vessel("jug", 0.6, 1.0), B4.vessel("jug", 0.0, 1.0), B4.vessel("jug", 1.0, 1.0), gap=24), "the empty pitcher (in the middle)", "Capacity"),
        "taller": ("Circle the taller tower.", A.side(B1.tower(4, s=48), B1.tower(7, s=48, col=GRN), gap=90, valign="bottom"), "the green tower (on the right)", "Height"),
        "shorter": ("Circle the <b>shorter</b> tower.", A.side(B1.tower(8, s=40, col=GRN), B1.tower(5, s=40), B1.tower(9, s=40, col=ORG), gap=60, valign="bottom"), "the blue tower (in the middle)", "Height"),
        "longer": ("Circle the longer ribbon.", A.stack(A.frame(B4.thing("ribbon", 200), pad=10), A.frame(B4.thing("ribbon", 340, col=RED), pad=10), gap=30), "the red ribbon (at the bottom)", "Length"),
        "square4": ("Circle the shape with 4 sides.", opts(B3.shape("circle", 90), B3.shape("tri", 90), B3.shape("square", 90), gap=24), "the square (on the right)", "Shapes"),
        "night": ("Circle the night sky.", opts(B3.skycard(False, 140), B3.skycard(True, 140), gap=50), "the dark sky with the moon (on the right)", "Time"),
        "on": ("Circle the ball <b>on</b> the table.", opts(A.pos("ball", "under", "table", W=170, H=140), A.pos("ball", "on", "table", W=170, H=140), gap=30), "the second picture (the ball is on the table)", "Position"),
        "next_rb": ("Circle what comes next.", stack(band([("circle", RED), ("circle", BLU)], 5, s=70, blanks=1, q=True), opts(c(BLU), c(RED), gap=70), gap=40), "the blue circle (on the left)", "Patterns"),
        "next_shh": ("Circle what comes next.", stack(band([("star", YEL), ("heart", RED), ("heart", RED)], 5, s=66, blanks=1, q=True),
                                                       opts(svg._svg(98, 98, mot("star", 49, 49, 86, YEL)), svg._svg(98, 98, mot("heart", 49, 49, 86, RED)), gap=60), gap=34),
                     "the heart (on the right): star, heart, heart, star, heart, heart", "Patterns"),
        "pattern": ("Circle the pattern.", vopts(band([("circle", GRN), ("tri", ORG)], 4, s=80), messy(6, W=356, H=104, seed=13), gap=40), "the top strip (circle, triangle, circle, triangle)", "Patterns"),
        "teen13": ("Count the counters. Circle the number.", stack(frames(13, s=34, gap=12, vertical=True), cards([13, 3], w=84, h=96, fs=56, gap=60), gap=30), "13 (10 and 3)", "Numbers to 20"),
        "teen16": ("Count the cubes. Circle the number.", stack(tower(16, s=28, flat=True), cards([16, 6, 10], w=80, h=92, fs=52, gap=30), gap=40), "16 (10 and 6)", "Numbers to 20"),
        "after20": ("Circle what comes after 20.", stack(ntrack(18, 21, s=70, hide=(21,)), cards([21, 12], w=90, h=104, fs=60, gap=60), gap=36), "21", "Counting to 30"),
        "after29": ("Circle what comes after 29.", stack(ntrack(27, 30, s=70, hide=(30,)), cards([30, 20], w=90, h=104, fs=60, gap=60), gap=36), "30", "Counting to 30"),
        "more1": ("Circle 1 more than 4.", stack(tf(4, s=60), cards([5, 3], w=90, h=104, fs=60, gap=60), gap=30), "5", "Number"),
        "less1": ("Circle 1 less than 6.", stack(tf(6, s=60), cards([7, 5], w=90, h=104, fs=60, gap=60), gap=30), "5 (on the right)", "Number"),
        "make10": ("Count the empty boxes. Circle how many.", stack(tf(7, s=60), cards([3, 7], w=90, h=104, fs=60, gap=60), gap=30), "3 (7 and 3 make 10)", "Bonds to 10"),
    }
    q, pic, a, strand = T[key]
    import re as _re
    slide = _re.sub(r'</?b>', '', q)
    return W4(q, pic, a, slide, strand, when)
