"""Shared drawings for the PK4 (WRM Reception) lessons of batch 9a: Summer Block 4 Steps 4, 5 and 6
(Grouping, Even and odd sharing, Play with and build doubles).
Not a lesson (name starts with _). Big, simple, uncluttered pictures for 4-year-olds (SPED / ELL): biscuits with
raisins, plant pots with seeds, plates and mats to share onto, a left-over ring, even / odd cards, cube towers,
a bingo board and a caterpillar track."""
import svg
from defs._pk_a import pkpic, side, stack, frame, dice_pts, INK, BLU, _F
from defs._w07_k import _w
from defs._k_addition import RED, YEL, GRN, ORG, K

TAN, BRN2, POT = "#e0a55a", "#5a3417", "#c8643c"


def raisin(cx, cy, s=30):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{s*0.42}" ry="{s*0.3}" fill="{BRN2}" stroke="{INK}" stroke-width="1.4"/>'
            f'<path d="M{cx-s*0.2},{cy-s*0.05} Q{cx},{cy+s*0.12} {cx+s*0.2},{cy-s*0.05}" fill="none" stroke="#8a5a32" stroke-width="1.6"/>')


def raisins(n, s=38, gap=16, per=None):
    """n loose raisins in one row (or rows of `per`)."""
    per = per or n
    rows = (n + per - 1) // per
    body = "".join(raisin(4 + s / 2 + (i % per) * (s + gap), 4 + s / 2 + (i // per) * (s + gap), s) for i in range(n))
    return svg._svg(8 + per * (s + gap) - gap, 8 + rows * (s + gap) - gap, body)


def _biscuit(cx, cy, r, n=0):
    b = (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{TAN}" stroke="{INK}" stroke-width="2.6"/>'
         f'<circle cx="{cx}" cy="{cy}" r="{r*0.84}" fill="none" stroke="#b8793a" stroke-width="2" stroke-dasharray="5 5"/>')
    for x, y in dice_pts(n, cx, cy, r * 0.42) if n else []:
        b += raisin(x, y, r * 0.36)
    return b


def biscuits(nb, per=0, s=130, gap=26, empty=0):
    """nb round biscuits with `per` raisins on each, then `empty` plain biscuits (to draw on)."""
    r = s / 2
    body = "".join(_biscuit(4 + r + i * (s + gap), 4 + r, r, per if i < nb else 0) for i in range(nb + empty))
    return svg._svg(8 + (nb + empty) * (s + gap) - gap, s + 8, body)


def _pot(x, y, w, h, n):
    """a flower pot (top left x, y) with n seeds in its soil."""
    b = (f'<path d="M{x},{y+h*0.18} L{x+w},{y+h*0.18} L{x+w*0.84},{y+h} L{x+w*0.16},{y+h} Z" fill="{POT}" stroke="{INK}" stroke-width="2.6"/>'
         f'<rect x="{x-6}" y="{y}" width="{w+12}" height="{h*0.22}" rx="5" fill="#d9784e" stroke="{INK}" stroke-width="2.6"/>'
         f'<ellipse cx="{x+w/2}" cy="{y+h*0.04}" rx="{w/2}" ry="{h*0.07}" fill="#6b4423" stroke="{INK}" stroke-width="2"/>')
    return b + _seeds_at(n, x + w / 2, y - h * 0.16, w * 0.24)


def _seeds_at(n, cx, cy, step):
    return "".join(f'<ellipse cx="{cx+(i-(n-1)/2)*step}" cy="{cy}" rx="{step*0.32}" ry="{step*0.22}" fill="#f2d35b" stroke="{INK}" stroke-width="1.6"/>' for i in range(n))


def pots(np_, per, left=0, w=120, h=120, gap=40):
    """np_ flower pots with `per` seeds above each; `left` seeds on the ground beside them, in a dashed ring."""
    body = "".join(_pot(10 + i * (w + gap), 40, w, h, per) for i in range(np_))
    W = 10 + np_ * (w + gap) - gap + 10
    if left:
        cx = W + 50
        body += _seeds_at(left, cx, 40 + h * 0.7, w * 0.26)
        body += f'<circle cx="{cx}" cy="{40+h*0.7}" r="{30+left*8}" fill="none" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>'
        W = cx + 50 + left * 8
    return svg._svg(W, h + 48, body)


def seeds(n, s=40, gap=16, per=None):
    """n big seeds in rows of `per`."""
    per = per or n
    rows = (n + per - 1) // per
    body = "".join(f'<ellipse cx="{4+s/2+(i%per)*(s+gap)}" cy="{4+s*0.35+(i//per)*(s*0.7+gap)}" rx="{s*0.48}" ry="{s*0.33}" fill="#f2d35b" stroke="{INK}" stroke-width="2"/>' for i in range(n))
    return svg._svg(8 + per * (s + gap) - gap, 8 + rows * (s * 0.7 + gap) - gap, body)


def counters(n, s=56, gap=14, col=RED, per=None):
    per = per or n
    rows = (n + per - 1) // per
    body = "".join(pkpic("counter", 4 + s / 2 + (i % per) * (s + gap), 4 + s / 2 + (i // per) * (s + gap), s, col) for i in range(n))
    return svg._svg(8 + per * (s + gap) - gap, 8 + rows * (s + gap) - gap, body)


def plate(n=0, s=48, pw=210, col=RED, sp=None):
    """one paper plate (seen from above) with n counters on it in a dice pattern (0 = empty, to draw on).
    sp = the dice-pattern spacing (default s * 0.62, where neighbours touch; pass a bigger sp to space them apart)."""
    ph = pw * 0.7
    b = (f'<ellipse cx="{4+pw/2}" cy="{4+ph/2}" rx="{pw/2}" ry="{ph/2}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
         f'<ellipse cx="{4+pw/2}" cy="{4+ph/2}" rx="{pw*0.38}" ry="{ph*0.36}" fill="none" stroke="#c9ccd1" stroke-width="2"/>')
    if n:
        b += "".join(pkpic("counter", x, y, s, col) for x, y in dice_pts(n, 4 + pw / 2, 4 + ph / 2, sp or s * 0.62))
    return svg._svg(pw + 8, ph + 8, b)


def leftover(s=56, col=RED):
    """one counter in a dashed blue ring: the one left over."""
    R = s * 0.85
    return svg._svg(2 * R + 8, 2 * R + 8, pkpic("counter", 4 + R, 4 + R, s, col) +
                    f'<circle cx="{4+R}" cy="{4+R}" r="{R}" fill="none" stroke="{BLU}" stroke-width="3.5" stroke-dasharray="8 6"/>')


def shared(a, left=0, s=48, pw=210, col=RED):
    """two plates with a counters on each; `left` = 1 puts the left-over counter in a ring under them."""
    two = side(plate(a, s, pw, col), plate(a, s, pw, col), gap=30)
    return stack(two, leftover(s + 6, col), gap=14) if left else two


def eo_card(word, w=170, h=120, fs=40):
    """an even / odd word card with a small dot cue: even = 2 equal rows, odd = one dot left over."""
    pts = [(0, 0), (1, 0), (0, 1), (1, 1)] if word == "even" else [(0, 0), (1, 0), (0, 1)]
    dots = "".join(f'<circle cx="{w/2-14+x*28}" cy="{h*0.62+y*24}" r="9" fill="{INK}"/>' for x, y in pts)
    return svg._svg(w + 8, h + 8, f'<rect x="4" y="4" width="{w}" height="{h}" rx="14" fill="#fde2ef" stroke="{INK}" stroke-width="2.6"/>'
                                  f'<text x="{4+w/2}" y="{4+fs*1.0}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{word}</text>' + dots)


def eo_choice(write=True):
    out = side(eo_card("even"), eo_card("odd"), gap=50)
    return _w(out) if write else out


def tower(n, s=44, col=RED, empty=0):
    """a cube tower of n cubes; empty = dashed cubes on top (to color or draw)."""
    body = ""
    tot = n + empty
    for j in range(tot):
        y = 4 + (tot - 1 - j) * s
        if j < n:
            body += f'<rect x="4" y="{y}" width="{s}" height="{s}" fill="{col}" {K}/>'
        else:
            body += f'<rect x="4" y="{y}" width="{s}" height="{s}" fill="white" stroke="#9aa3ad" stroke-width="2.4" stroke-dasharray="6 5"/>'
    return svg._svg(s + 8, tot * s + 8, body)


def towers_row(ns, s=44, gap=24, cols=None, base=True):
    """towers standing on one line (bottoms level)."""
    cols = cols or [RED, BLU, GRN, YEL, ORG, "#7b4bb7"]
    H = max(ns) * s
    body = ""
    for i, n in enumerate(ns):
        x = 4 + i * (s + gap)
        body += "".join(f'<rect x="{x}" y="{4+H-(j+1)*s}" width="{s}" height="{s}" fill="{cols[i % len(cols)]}" {K}/>' for j in range(n))
    W = 8 + len(ns) * (s + gap) - gap
    if base:
        body += f'<line x1="0" y1="{H+6}" x2="{W}" y2="{H+6}" stroke="{INK}" stroke-width="3"/>'
    return svg._svg(W, H + 10, body)


def cubes(n, s=44, gap=10, col=RED, per=None):
    per = per or n
    rows = (n + per - 1) // per
    body = "".join(f'<rect x="{4+(i%per)*(s+gap)}" y="{4+(i//per)*(s+gap)}" width="{s}" height="{s}" fill="{col}" {K}/>' for i in range(n))
    return svg._svg(8 + per * (s + gap) - gap, 8 + rows * (s + gap) - gap, body)


def children(n, s=80, gap=14, per=None):
    per = per or n
    rows = (n + per - 1) // per
    cols = [RED, BLU, GRN, ORG, "#7b4bb7", "#e85d9a"]
    body = "".join(pkpic("child", 4 + s / 2 + (i % per) * (s + gap), 4 + s / 2 + (i // per) * (s + gap), s, cols[i % len(cols)]) for i in range(n))
    return svg._svg(8 + per * (s + gap) - gap, 8 + rows * (s + gap) - gap, body)


def bingo(nums=(1, 2, 4, 3), s=100, mark=None):
    """a 2 by 2 bingo board; mark = a number to cover with a counter."""
    body = ""
    for i, v in enumerate(nums):
        x, y = 4 + (i % 2) * s, 4 + (i // 2) * s
        body += (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
                 f'<text x="{x+s/2}" y="{y+s*0.7}" {_F} font-size="{s*0.56}" font-weight="700" text-anchor="middle">{v}</text>')
        if v == mark:
            body += f'<circle cx="{x+s/2}" cy="{y+s/2}" r="{s*0.38}" fill="{ORG}" fill-opacity="0.55" stroke="{INK}" stroke-width="2"/>'
    return svg._svg(2 * s + 8, 2 * s + 8, body)


def caterpillar(nums=(6, 8, 4, 2, 10), s=96):
    """a caterpillar number track: a head, then one round body part per number."""
    n = len(nums)
    W, H = 8 + (n + 1) * s * 0.92, s + 30
    body = ""
    for i, v in enumerate(nums):
        cx = 4 + s / 2 + (i + 1) * s * 0.92
        body += (f'<circle cx="{cx}" cy="{20+s/2}" r="{s/2}" fill="#9ed36a" stroke="{INK}" stroke-width="2.6"/>'
                 f'<text x="{cx}" y="{20+s*0.7}" {_F} font-size="{s*0.5}" font-weight="700" text-anchor="middle">{v}</text>')
    hx = 4 + s / 2
    body += (f'<circle cx="{hx}" cy="{20+s/2}" r="{s/2}" fill="#7cc04a" stroke="{INK}" stroke-width="2.6"/>'
             f'<circle cx="{hx-s*0.15}" cy="{20+s*0.4}" r="{s*0.07}" fill="{INK}"/><circle cx="{hx+s*0.15}" cy="{20+s*0.4}" r="{s*0.07}" fill="{INK}"/>'
             f'<path d="M{hx-s*0.18},{20+s*0.65} Q{hx},{20+s*0.8} {hx+s*0.18},{20+s*0.65}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
             f'<line x1="{hx-s*0.15}" y1="{20+s*0.05}" x2="{hx-s*0.3}" y2="6" stroke="{INK}" stroke-width="3"/>'
             f'<line x1="{hx+s*0.15}" y1="{20+s*0.05}" x2="{hx+s*0.3}" y2="6" stroke="{INK}" stroke-width="3"/>')
    return svg._svg(W, H, body)


def V(s):
    return f'<div class="vis">{s}</div>'


def W(q, svg_, a, slide, strand, when):
    """one warm-up box (PK4, picture-led, never a bare calculation)."""
    return dict(q=f'{q}{V(svg_)}', a=a, slide=slide, strand=strand, when=when, calc=False)


def attach(L, **notes):
    for k, gs in notes.items():
        assert len(gs) == len(L[k]), (L["id"], k, len(gs), len(L[k]))
        for p, g in zip(L[k], gs):
            p["guide"] = g
