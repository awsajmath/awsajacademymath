"""Shared helpers for year batch yb43 (K W20: count objects, break apart into tens and ones, tell the time to the hour and
to the half hour; G1 W20: shape patterns with turns, o'clock and half past, make equal groups by sharing, find a third,
quarter past and quarter to, tell time past the hour). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb40 / yb36 note and sheet helpers and adds big, plain pictures: an analog clock (short black hour hand,
long blue minute hand, a blank face to draw the hands on, a shaded quarter, 5-minute labels around the outside), a
digital time card, a 1 to 12 number line with a "halfway" arrow, and shape patterns made by turning one shape.
Every picture uses svg._svg (width, height, viewBox)."""
import math
import re
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb40 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, pick, choices, TF, wq, Wm, nc, W, calc,  # noqa: F401
                        labeled, plates4, tf1, teen, rods, cubes, pw, group, tens_ones, pencil_packs, mc, svgw, shape,
                        frames, named, F, INK, RED, YEL, GRN, BLU, SHADE)
from defs._yb36 import SF, sfrac, plates, numbar, array, loose, objs, bar_parts, pie  # noqa: F401
from defs._yb36 import finish as finish36  # noqa: F401
from defs._cc_b1 import obj  # noqa: F401

HOUR = "#222"
MIN = "#1f5fbf"
SHADEQ = "#cfe6f7"
THIRD = SF(1, 3)


# ---------------------------------------------------------------- clocks
def clk(h=None, m=0, r=92, hands=True, write=False, shade=None, five=False, hour_only=False, min_only=False,
        arc=None, ticks=True, hdeg=None):
    """a big analog clock: numbers 1 to 12, a short thick black hour hand and a long blue minute hand.
    hands=False: no hands (students draw them; write=True marks it a write-in picture).
    shade=(m1, m2): shade the face from minute m1 to m2 (a quarter: (0, 15)).
    five=True: 5, 10 ... 60 in small blue type round the outside (minutes past).
    arc=("past"|"to"): a labeled arrow around the right (past) or left (to) side.
    hdeg: put the hour hand at this angle instead (a WRONG clock to spot, e.g. the hour hand left on the number)."""
    if not (shade or five or arc or hour_only or min_only or hdeg is not None) and ticks:   # the one shared clock (Tim, 4 Dec)
        from clock import clock_svg
        s = (clock_svg(h if h is not None else 12, m, size=max(200, 2 * r + 16), hands=bool(hands and h is not None)).replace('px" height=', '" height=', 1).replace('px" role=', '" role=', 1))
        return W(s) if write else nc(s)
    pad = 34 if (five or arc) else 8
    c = r + pad
    b = ""
    if shade:
        a1, a2 = (math.radians(shade[0] * 6), math.radians(shade[1] * 6))
        large = 1 if (shade[1] - shade[0]) > 30 else 0
        b += (f'<path d="M{c},{c} L{c + r * math.sin(a1):.1f},{c - r * math.cos(a1):.1f} '
              f'A{r},{r} 0 {large} 1 {c + r * math.sin(a2):.1f},{c - r * math.cos(a2):.1f} Z" fill="{SHADEQ}" data-cell="0"/>')
    b = f'<circle cx="{c}" cy="{c}" r="{r}" fill="white" stroke="{INK}" stroke-width="4" data-cell="0"/>' + b
    if shade:   # draw the shade over the white face
        b = b.replace('fill="white"', 'fill="white"', 1)
    if ticks:
        for i in range(60):
            a = math.radians(i * 6)
            r1 = r - (11 if i % 5 == 0 else 6)
            b += (f'<line x1="{c + r1 * math.sin(a):.1f}" y1="{c - r1 * math.cos(a):.1f}" x2="{c + (r - 2) * math.sin(a):.1f}" '
                  f'y2="{c - (r - 2) * math.cos(a):.1f}" stroke="{INK}" stroke-width="{2.4 if i % 5 == 0 else 1.2}"/>')
    fs = r * 0.25
    for n in range(1, 13):
        a = math.radians(n * 30)
        rr = r - fs * 0.98
        b += (f'<text x="{c + rr * math.sin(a):.1f}" y="{c - rr * math.cos(a) + fs * .36:.1f}" {F} font-size="{fs:.0f}" '
              f'font-weight="700" text-anchor="middle">{n}</text>')
    if five:
        for n in range(1, 13):
            a = math.radians(n * 30)
            rr = r + 20
            b += (f'<text x="{c + rr * math.sin(a):.1f}" y="{c - rr * math.cos(a) + 7:.1f}" {F} font-size="20" font-weight="700" '
                  f'fill="{MIN}" text-anchor="middle">{n * 5}</text>')
    if arc:
        rr = r + 16
        a0, a1 = (8, 172) if arc == "past" else (188, 352)
        pts = [(c + rr * math.sin(math.radians(a0 + (a1 - a0) * i / 30)), c - rr * math.cos(math.radians(a0 + (a1 - a0) * i / 30)))
               for i in range(31)]
        b += '<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="none" stroke="{RED}" stroke-width="4"/>'
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        g = math.atan2(y2 - y1, x2 - x1)
        b += (f'<polygon points="{x2 + 14 * math.cos(g):.1f},{y2 + 14 * math.sin(g):.1f} {x2 + 10 * math.cos(g + 2.2):.1f},'
              f'{y2 + 10 * math.sin(g + 2.2):.1f} {x2 + 10 * math.cos(g - 2.2):.1f},{y2 + 10 * math.sin(g - 2.2):.1f}" fill="{RED}"/>')
    if hands and h is not None:
        am = math.radians(m * 6)
        ah = math.radians(hdeg if hdeg is not None else (h % 12) * 30 + m * 0.5)
        if not min_only:
            b += (f'<line x1="{c}" y1="{c}" x2="{c + r * .44 * math.sin(ah):.1f}" y2="{c - r * .44 * math.cos(ah):.1f}" '
                  f'stroke="{HOUR}" stroke-width="{r * 0.09:.1f}" stroke-linecap="round"/>')
        if not hour_only:
            b += (f'<line x1="{c}" y1="{c}" x2="{c + r * .66 * math.sin(am):.1f}" y2="{c - r * .66 * math.cos(am):.1f}" '
                  f'stroke="{MIN}" stroke-width="{r * 0.055:.1f}" stroke-linecap="round"/>')
    b += f'<circle cx="{c}" cy="{c}" r="{r * 0.07:.1f}" fill="{INK}" data-cell="0"/>'
    if arc:
        b += (f'<text x="{c + (r + 26) if arc == "past" else c - (r + 26)}" y="{c + 8}" {F} font-size="24" font-weight="700" fill="{RED}" '
              f'text-anchor="{"start" if arc == "past" else "end"}">{arc}</text>')
        W_ = 2 * c + 150
        out = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_}" height="{2 * c}" viewBox="-75 0 {W_} {2 * c}">{b}</svg>'
        return nc(out)
    out = svg._svg(2 * c, 2 * c, b)
    return W(out) if write else nc(out)


def blank(r=92):
    """a clock face with no hands: draw them (a picture, not a write-in cell: the sheet scales it to fit the cell)."""
    c = clk(None, hands=False, write=False, r=r)
    inner = c[c.index('>') + 1:c.rindex('</svg>')]
    S = 2 * r + 16       # a margin all around, so a clock scaled up to fill its cell never touches the cell edge
    return nc(svg._svg(S + 40, S + 8, f'<g transform="translate(24,4)">{inner}</g>'))


def digi(txt, w=200, h=92, fs=50):
    """a digital clock showing txt (8:30)."""
    b = (f'<rect x="4" y="4" width="{w}" height="{h}" rx="16" fill="#26313d" stroke="{INK}" stroke-width="3" data-cell="0"/>'
         f'<text x="{4 + w / 2}" y="{4 + h / 2 + fs * 0.36:.1f}" font-family="Andika, monospace" font-size="{fs}" font-weight="700" '
         f'fill="#7CFC9A" text-anchor="middle">{txt}</text>')
    return nc(svg._svg(w + 8, h + 8, b))


def clocks(times, r=70, gap=40, letters=True, **kw):
    """a row of clocks, A B C under them (times = [(h, m), ...])."""
    pics = [clk(h, m, r=r, **kw) for h, m in times]
    return labeled(pics, gap=gap) if letters else svg.side_by_side(*pics, gap=gap)


def clock_digi(h, m, r=80, gap=40):
    """a digital time above a big blank clock (draw the hands to show the time)."""
    return nc(svg.stack(digi(f"{h}:{m:02d}", w=170, h=74, fs=44), blank(r), gap=10))


def line12(arrow=None, unit=46, fs=26, lo=1, hi=12):
    """a 1 to 12 number line; arrow = a value (6.5 = halfway between 6 and 7)."""
    n = hi - lo
    x0, y0 = 26, 64
    b = f'<line x1="{x0 - 12}" y1="{y0}" x2="{x0 + n * unit + 12}" y2="{y0}" stroke="{INK}" stroke-width="3"/>'
    for i in range(n + 1):
        x = x0 + i * unit
        b += f'<line x1="{x}" y1="{y0 - 12}" x2="{x}" y2="{y0 + 12}" stroke="{INK}" stroke-width="2.4"/>'
        b += f'<text x="{x}" y="{y0 + 16 + fs}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{lo + i}</text>'
    if arrow is not None:
        ax = x0 + (arrow - lo) * unit
        b += (f'<line x1="{ax}" y1="6" x2="{ax}" y2="{y0 - 18}" stroke="{RED}" stroke-width="5"/>'
              f'<polygon points="{ax},{y0 - 8} {ax - 10},{y0 - 26} {ax + 10},{y0 - 26}" fill="{RED}"/>')
    return nc(svg._svg(2 * x0 + n * unit, y0 + fs + 24, b))


CLK = lambda h, m=0: {"k": "clock", "time": f"{h}:{m:02d}"}


def say_time(h, m):
    """the time in words (o'clock, half past, quarter past / to, minutes past)."""
    if m == 0: return f"{h} o’clock"
    if m == 30: return f"half past {h}"
    if m == 15: return f"quarter past {h}"
    if m == 45: return f"quarter to {h % 12 + 1}"
    if m < 30: return f"{m} minutes past {h}"
    return f"{60 - m} minutes to {h % 12 + 1}"


# ---------------------------------------------------------------- shapes that turn (patterns with turns)
def _tshape(kind, s, col):
    """a shape pointing UP at (0, 0), about s across (so a turn is easy to see)."""
    h = s / 2
    st = f'stroke="{INK}" stroke-width="2.6" data-cell="0"'
    if kind == "arrow":
        w = s * 0.2
        P = [(-w, h), (-w, -h * 0.1), (-h * 0.55, -h * 0.1), (0, -h), (h * 0.55, -h * 0.1), (w, -h * 0.1), (w, h)]
        return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="{col}" {st}/>'
    if kind == "tri":       # a right triangle, the right angle bottom left
        return f'<polygon points="{-h * .8},{-h * .8} {-h * .8},{h * .8} {h * .8},{h * .8}" fill="{col}" {st}/>'
    if kind == "house":     # a pentagon "house": the roof shows which way is up
        return f'<polygon points="0,{-h} {h * .75},{-h * .2} {h * .75},{h * .85} {-h * .75},{h * .85} {-h * .75},{-h * .2}" fill="{col}" {st}/>'
    if kind == "semi":      # a half circle, flat side down
        return f'<path d="M{-h * .9},{h * .45} A{h * .9},{h * .9} 0 0 1 {h * .9},{h * .45} Z" fill="{col}" {st}/>'
    if kind == "flag":
        return (f'<line x1="{-h * .5}" y1="{h}" x2="{-h * .5}" y2="{-h}" stroke="{INK}" stroke-width="5"/>'
                f'<polygon points="{-h * .5},{-h} {h * .8},{-h * .55} {-h * .5},{-h * .1}" fill="{col}" {st}/>')
    if kind == "square":
        return f'<rect x="{-h * .8}" y="{-h * .8}" width="{s * .8}" height="{s * .8}" fill="{col}" {st}/>'
    raise ValueError(kind)


TCOL = {"arrow": RED, "tri": GRN, "house": "#f28c28", "semi": YEL, "flag": BLU, "square": BLU}


def tpat(kind, angles, blanks=0, s=86, gap=18, col=None, ring=None):
    """a pattern made by turning one shape: one tile per angle (degrees clockwise from up); then `blanks` empty
    dashed tiles to draw the next shapes in. ring = a tile index to ring (the one to look at)."""
    col = col or TCOL[kind]
    cs = s + 14
    b = ""
    for i, a in enumerate(list(angles) + [None] * blanks):
        x = 4 + i * (cs + gap)
        if a is None:
            b += (f'<rect x="{x}" y="4" width="{cs}" height="{cs}" rx="10" fill="white" stroke="{INK}" stroke-width="2.4" '
                  f'stroke-dasharray="8 6"/>')
            continue
        b += f'<rect x="{x}" y="4" width="{cs}" height="{cs}" rx="10" fill="white" stroke="#9aa3ad" stroke-width="1.6" data-cell="0"/>'
        b += f'<g transform="translate({x + cs / 2},{4 + cs / 2}) rotate({a})">{_tshape(kind, s * 0.86, col)}</g>'
        if ring == i:
            b += f'<rect x="{x - 5}" y="-1" width="{cs + 10}" height="{cs + 10}" rx="14" fill="none" stroke="#E08A1E" stroke-width="4.5"/>'
    n = len(angles) + blanks
    out = svg._svg(8 + n * cs + (n - 1) * gap, cs + 8, b)
    return W(out) if blanks else nc(out)


def tiles(kind, angles, s=86, gap=46, col=None):
    """choice tiles A, B, C: the same shape turned to each angle (which comes next?)."""
    col = col or TCOL[kind]
    cs = s + 14
    pics = []
    for a in angles:
        b = (f'<rect x="4" y="4" width="{cs}" height="{cs}" rx="10" fill="white" stroke="#9aa3ad" stroke-width="1.6" data-cell="0"/>'
             f'<g transform="translate({4 + cs / 2},{4 + cs / 2}) rotate({a})">{_tshape(kind, s * 0.86, col)}</g>')
        pics.append(nc(svg._svg(cs + 8, cs + 8, b)))
    return labeled(pics, gap=gap)


def mixpat(items, blanks=0, s=86, gap=18):
    """a pattern of different shapes, each turned: items = [(kind, angle), ...]."""
    cs = s + 14
    b = ""
    seq = list(items) + [None] * blanks
    for i, it in enumerate(seq):
        x = 4 + i * (cs + gap)
        if it is None:
            b += (f'<rect x="{x}" y="4" width="{cs}" height="{cs}" rx="10" fill="white" stroke="{INK}" stroke-width="2.4" '
                  f'stroke-dasharray="8 6"/>')
            continue
        k, a = it
        b += f'<rect x="{x}" y="4" width="{cs}" height="{cs}" rx="10" fill="white" stroke="#9aa3ad" stroke-width="1.6" data-cell="0"/>'
        b += f'<g transform="translate({x + cs / 2},{4 + cs / 2}) rotate({a})">{_tshape(k, s * 0.86, TCOL[k])}</g>'
    out = svg._svg(8 + len(seq) * cs + (len(seq) - 1) * gap, cs + 8, b)
    return W(out) if blanks else nc(out)


def turn_key(fs=22):
    """a small key: the 4 turns drawn as arcs (quarter, half, three-quarter, full), clockwise."""
    from defs._yb40 import turn
    return labeled([turn("up", a, s=110) for a in (0.25, 0.5, 0.75)], gap=30, fs=fs)


# ---------------------------------------------------------------- small helpers
def ans_row(*words):
    """answer choices to circle (word cards)."""
    return f'<p class="frame">{pick(*words)}</p>'


def twobox(a_text, b_text):
    return fr(a_text) + fr(b_text)


def blank5(r=88):
    """a clock face with no hands and the minutes (5, 10 ... 60) round the outside: draw the hands."""
    return clk(None, hands=False, five=True, r=r)


def count5(vals, cell=64, h=58, fs=28):
    """a row of boxes counting in 5s (None = an empty box to write in)."""
    from defs._k_w09 import trk
    return trk(vals, cell=cell, h=h, fs=fs)
