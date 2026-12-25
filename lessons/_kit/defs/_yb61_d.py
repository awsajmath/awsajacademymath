"""Builder D helpers for year batch yb61 (G3 W30: break apart numbers to 10,000 and breaking apart numbers in different ways to
10,000). Not a lesson (leading underscore). A Th | H | T | O chart that holds more than 9 counters in a column (for
exchanged numbers such as 1,000 + 1,100 + 120 + 19), with an optional value line under each column, and a red
exchange arrow; part-whole models with a 4-digit whole. Every picture uses svg._svg."""
import svg
from defs._g3_place_value import _counter, NAMES, HEAD, F, pv4, gattegno, write  # noqa: F401
from defs._yb07 import pw  # noqa: F401

RED = "#d62828"


def chart(th, h, t, o, grey=False, cw=150, r=15, per=4, foot=None, mark=None, blank=False):
    """Th | H | T | O chart with place value counters, `per` counters to a row in each column (up to 20 a column).
    foot = text under each column (a value or None). mark = (kind, index): ring that counter red (the one exchanged).
    blank: an empty chart to draw counters in."""
    hh = 36
    dd = 2 * r + 6
    rows = max(1, max((n + per - 1) // per for n in (th, h, t, o)))
    bh = 140 if blank else rows * dd + 18
    b = ""
    for i, ((k, name), n) in enumerate(zip(NAMES, (th, h, t, o))):
        x = 2 + i * cw
        b += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{HEAD[k]}" stroke="#222" stroke-width="1.5"/>'
              f'<text x="{x+cw/2}" y="{2+hh/2+7}" {F} font-size="20" font-weight="700" text-anchor="middle">{name}</text>'
              f'<rect x="{x}" y="{2+hh}" width="{cw}" height="{bh}" fill="white" stroke="#222" stroke-width="1.5"/>')
        if blank or not n:
            continue
        ncol = min(n, per)
        x0 = x + cw / 2 - (ncol - 1) * dd / 2
        for j in range(n):
            cx, cy = x0 + (j % per) * dd, 2 + hh + 9 + r + (j // per) * dd
            b += _counter(cx, cy, r, k, grey=grey)
            if mark and mark[0] == k and mark[1] == j:
                b += f'<circle cx="{cx}" cy="{cy}" r="{r+5}" fill="none" stroke="{RED}" stroke-width="3.5"/>'
    H = 4 + hh + bh
    if foot:
        for i, v in enumerate(foot):
            if v is not None:
                b += f'<text x="{2+i*cw+cw/2}" y="{H+30}" {F} font-size="26" font-weight="700" text-anchor="middle">{v}</text>'
        H += 40
    s = svg._svg(4 + 4 * cw, H, b)
    return write(s) if blank else s


def whole(n):
    return f"{n:,}"


def pwm(n, parts, r=52, fs=30):
    """part-whole model with a 4-digit whole; parts None = empty circle to write in."""
    return pw(whole(n), [whole(p) if isinstance(p, int) else p for p in parts], r=r, fs=fs)
