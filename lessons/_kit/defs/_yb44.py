"""Shared helpers for year batch yb44 (G1 and G2 W20: tell the time to 5 minutes, and the other yb44 lessons).
Not a lesson (the leading underscore keeps it from auto-loading).
Clock pictures for SPED / ELL students: a big plain analog face (12 numbers, minute tick marks, a short thick hour hand,
a long blue minute hand), an optional ring of minute labels (5, 10, 15 ... 55) outside the face, a blank face to draw
the hands on (marked data-write), and a plain digital display. Every picture uses svg._svg (width, height, viewBox)."""
import math
import lessons  # noqa: F401  (load lessons first)
import svg
from defs._yb18 import W, nc, INK, F

BLUE = "#1f4e8c"
PAST, TO = "#e3f1dc", "#fde7cf"


def clk(h=None, m=0, r=100, minutes=False, halves=False, hands=True, hour_hand=True, minute_hand=True):
    """an analog clock showing h:m. minutes=True writes 5, 10 ... 55 (and 0 at the top) outside the face.
    halves=True shades the right half green (past) and the left half orange (to), with the words.
    h None or hands=False: a blank face (center dot only) to draw the hands on (marked data-write)."""
    if not minutes and not halves:                     # the one shared clock (Tim, 4 Dec)
        from clock import clock_svg
        return W(nc((clock_svg(h if h is not None else 12, m, size=max(200, 2 * r + 16), hands=bool(hands and h is not None),
                              hour_hand=hour_hand, minute_hand=minute_hand).replace('px" height=', '" height=', 1).replace('px" role=', '" role=', 1))))
    pad = 34 if minutes else 8
    top = 30 if halves else 0
    c, cy = r + pad, r + pad + top
    b = ""
    if halves:
        b += (f'<path d="M{c},{cy-r} A{r},{r} 0 0 1 {c},{cy+r} Z" fill="{PAST}"/>'
              f'<path d="M{c},{cy-r} A{r},{r} 0 0 0 {c},{cy+r} Z" fill="{TO}"/>'
              f'<text x="{c + r * 0.55}" y="{22}" {F} font-size="24" font-weight="700" text-anchor="middle" fill="#2c6b1f">past</text>'
              f'<text x="{c - r * 0.55}" y="{22}" {F} font-size="24" font-weight="700" text-anchor="middle" fill="#a04f00">to</text>')
    b += f'<circle cx="{c}" cy="{cy}" r="{r}" fill="{"none" if halves else "white"}" stroke="{INK}" stroke-width="4"/>'
    if halves:
        b += f'<line x1="{c}" y1="{cy-r}" x2="{c}" y2="{cy+r}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="6 5"/>'
    for i in range(60):
        a = math.radians(i * 6)
        big = i % 5 == 0
        r1 = r - (11 if big else 6)
        b += (f'<line x1="{c + r1 * math.sin(a):.1f}" y1="{cy - r1 * math.cos(a):.1f}" x2="{c + (r - 2) * math.sin(a):.1f}" '
              f'y2="{cy - (r - 2) * math.cos(a):.1f}" stroke="{INK}" stroke-width="{2.6 if big else 1.1}"/>')
    fs = r * 0.24
    for n in range(1, 13):
        a = math.radians(n * 30)
        rr = r * 0.74
        b += (f'<text x="{c + rr * math.sin(a):.1f}" y="{cy - rr * math.cos(a) + fs * .36:.1f}" {F} font-size="{fs:.0f}" '
              f'font-weight="700" text-anchor="middle">{n}</text>')
    if minutes:
        mf = max(15, r * 0.15)
        for n in range(12):
            a = math.radians(n * 30)
            rr = r + 19
            b += (f'<text x="{c + rr * math.sin(a):.1f}" y="{cy - rr * math.cos(a) + mf * .36:.1f}" {F} font-size="{mf:.0f}" '
                  f'fill="{BLUE}" font-weight="700" text-anchor="middle">{n * 5}</text>')
    blank = h is None or not hands
    if not blank:
        am = math.radians(m * 6)
        ah = math.radians((h % 12) * 30 + m * 0.5)
        if hour_hand:
            b += (f'<line x1="{c}" y1="{cy}" x2="{c + r * .5 * math.sin(ah):.1f}" y2="{cy - r * .5 * math.cos(ah):.1f}" '
                  f'stroke="{INK}" stroke-width="{max(7, r * .08):.0f}" stroke-linecap="round"/>')
        if minute_hand:
            b += (f'<line x1="{c}" y1="{cy}" x2="{c + r * .8 * math.sin(am):.1f}" y2="{cy - r * .8 * math.cos(am):.1f}" '
                  f'stroke="{BLUE}" stroke-width="{max(4, r * .05):.0f}" stroke-linecap="round"/>')
    b += f'<circle cx="{c}" cy="{cy}" r="{max(5, r * .06):.0f}" fill="{INK}"/>'
    out = svg._svg(2 * c, 2 * r + 2 * pad + top, b)
    return W(nc(out))   # every face is marked write-in: the sheet then draws it big (students may draw on it)


def blank(r=100, minutes=False):
    """a clock face with no hands: draw them on."""
    return clk(None, r=r, minutes=minutes)


def digital(h, m, w=170, hgt=78, fs=46):
    """a plain digital clock display: 10:40."""
    b = (f'<rect x="4" y="4" width="{w}" height="{hgt}" rx="12" fill="#f4f4f4" stroke="{INK}" stroke-width="3"/>'
         f'<text x="{4 + w / 2}" y="{4 + hgt / 2 + fs * .36}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{h}:{m:02d}</text>')
    return nc(svg._svg(w + 8, hgt + 8, b))


def clocks(*faces, gap=40):
    """clock pictures side by side."""
    return svg.side_by_side(*faces, gap=gap)


def lab_clocks(items, r=62, gap=30, fs=26):
    """clocks in a row, each with a letter under it: items = [("A", h, m), ...]."""
    import re
    b, x, H = "", 4, 0
    for lab, h, m in items:
        p = clk(h, m, r=r)
        mm = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', p)
        w, hh = float(mm.group(1)), float(mm.group(2))
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p.strip())
        b += f'<g transform="translate({x},0)">{inner}</g>'
        b += f'<text x="{x + w / 2}" y="{hh + fs + 4}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{lab}</text>'
        x += w + gap
        H = max(H, hh + fs + 12)
    return nc(svg._svg(x - gap + 4, H, b))


def tool(h, m, digital_=False, hands=True):
    """the clock player tool preloaded with this problem's time."""
    return {"k": "clock", "time": f"{h}:{m:02d}", "digital": digital_, "hands": hands}


def show_time(h, m, r=100, gap=14):
    """a digital time centered above a blank clock face: draw the hands to show it (test format: Show 10:40)."""
    import re
    d, c = digital(h, m), blank(r=r)
    dims = lambda s: [float(v) for v in re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', s).groups()]
    inner = lambda s: re.sub(r'^<svg[^>]*>|</svg>$', '', s.strip())
    (dw, dh), (cw, ch) = dims(d), dims(c)
    Wd = max(dw, cw)
    b = f'<g transform="translate({(Wd - dw) / 2},0)">{inner(d)}</g><g transform="translate({(Wd - cw) / 2},{dh + gap})">{inner(c)}</g>'
    return W(nc(svg._svg(Wd, dh + gap + ch, b)))
