"""Helpers for year batch yb50 decimals lessons (G3 Compare decimals, G3 Order decimals; WRM Y4 Summer Block 1).
Not a lesson (leading underscore). Big, plain pictures: two Ones / Tenths / Hundredths counter charts one above the
other (to compare), built from the yb37 chart. Every picture uses svg._svg."""
import svg
from defs._yb37_dec import pvd
from defs._yb37 import _t


def digs(num):
    """'6.51' -> [6, 5, 1] counters per column (O, t, h)."""
    w, _, d = num.partition(".")
    d = (d + "00")[:2]
    return [int(w), int(d[0]), int(d[1])]


def pvpair(a, b, cw=110, r=14, label=True, gap=60):
    """two counter charts stacked, each with its number written at the left when label is True."""
    s1, s2 = pvd(digs(a), cw=cw, r=r, per=3), pvd(digs(b), cw=cw, r=r, per=3)
    import re
    def wh(s):
        m = re.search(r'width="([\d.]+)" height="([\d.]+)"', s)
        return float(m.group(1)), float(m.group(2))
    w1, h1 = wh(s1)
    inner = lambda s: s[s.index(">") + 1:s.rindex("</svg>")]
    top = 46 if label else 0
    body = (f'<g transform="translate(0,{top})">{inner(s1)}</g>'
            f'<g transform="translate({w1 + gap},{top})">{inner(s2)}</g>')
    if label:
        body += _t(w1 / 2, 34, a, 36) + _t(w1 + gap + w1 / 2, 34, b, 36)
    return svg._svg(2 * w1 + gap, h1 + top, body)
