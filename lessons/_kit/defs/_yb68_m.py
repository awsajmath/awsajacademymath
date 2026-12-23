"""Shared helpers for year batch yb68, fork C (G1 W35: four operations with volume and capacity; G2 W35: measure mass
in grams; G3 W35: round to the nearest whole number). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb67 / yb66 note and sheet helpers and adds big, plain pictures: a row of labeled bottles (equal
groups of liters), beakers side by side with a letter under each, a dial kitchen scale with an object on it (any
interval), a balance with weights, and a tenths number line with a dashed halfway mark. Every picture uses svg._svg."""
import svg
from defs._yb67 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices,  # noqa: F401
                        nc, W, T, INK, RED, BLU, svgw, _wh, place, nline, oscale, mbar, cq, jugw, beaker)
from defs._yb66 import pick, side  # noqa: F401
from defs._yb19 import col_sum  # noqa: F401
from defs._yb38 import weight, thing, balance  # noqa: F401
from defs._yb46 import labeled  # noqa: F401


def bottle(x, y, label, w=70, h=150, fill="#cfe6fa", fs=26):
    """one plain bottle standing at (x, y) top-left, with its label (e.g. "2 L") on a white band."""
    nk = w * 0.36
    return (f'<rect x="{x + (w - nk) / 2:.1f}" y="{y:.1f}" width="{nk:.1f}" height="{h * .12:.1f}" rx="3" fill="#3a7bd5" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M{x + (w - nk) / 2:.1f},{y + h * .12:.1f} L{x + (w - nk) / 2:.1f},{y + h * .2:.1f} Q{x:.1f},{y + h * .26:.1f} {x:.1f},{y + h * .36:.1f} '
            f'L{x:.1f},{y + h:.1f} L{x + w:.1f},{y + h:.1f} L{x + w:.1f},{y + h * .36:.1f} Q{x + w:.1f},{y + h * .26:.1f} {x + (w + nk) / 2:.1f},{y + h * .2:.1f} '
            f'L{x + (w + nk) / 2:.1f},{y + h * .12:.1f} Z" fill="{fill}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
            f'<rect x="{x + 4:.1f}" y="{y + h * .5:.1f}" width="{w - 8:.1f}" height="{fs * 1.4:.1f}" fill="white" stroke="{INK}" stroke-width="1.6"/>'
            + T(x + w / 2, y + h * .5 + fs * 1.05, label, fs))


def bottles(n, label, w=70, h=150, gap=22, per=8, fs=26):
    """n equal bottles in rows of `per`, each labeled (equal groups)."""
    b = ""
    for i in range(n):
        r, c = divmod(i, per)
        b += bottle(6 + c * (w + gap), 6 + r * (h + 18), label, w, h, fs=fs)
    cols = min(n, per)
    rows = (n + per - 1) // per
    return nc(svg._svg(round(12 + cols * (w + gap) - gap), round(12 + rows * (h + 18) - 18), b))


def bk(vals, names="ABCD", gap=40, **k):
    """beakers (0 to 100 mL) side by side with a letter under each."""
    return labeled([beaker(v, **k) for v in vals], gap=gap)


def rl(lo, val=None, txt=None, w=600, fs=34, boxes=(), labels=None):
    """a number line from lo to lo + 1 in tenths: ends and halfway labeled, halfway dashed, a red arrow on val."""
    arrows = [(val, txt if txt is not None else f"{val:g}")] if val is not None else []
    lab = labels if labels is not None else [lo, lo + 0.5, lo + 1]
    return nline(lo, lo + 1, 0.1, label_list=lab, mid=lo + 0.5, arrows=arrows, w=w, fs=fs, boxes=boxes)


def wbal(left, right, s=84, W_=760):
    """a level balance: left = a list of object kinds (thing(); 'box' = a plain brown box), right = weight labels
    ("100 g"). Level beam: the 2 sides have the same mass."""
    cx, cy = W_ / 2, s * 1.25 + 30
    off = W_ * 0.3
    b = (f'<polygon points="{cx-40},{cy+110} {cx+40},{cy+110} {cx+10},{cy} {cx-10},{cy}" fill="#9aa3ad" stroke="{INK}" stroke-width="2" data-cell="0"/>'
         f'<line x1="{cx-off-20}" y1="{cy}" x2="{cx+off+20}" y2="{cy}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="{cx}" cy="{cy}" r="9" fill="{INK}" data-cell="0"/>')
    for x in (cx - off, cx + off):
        pw = W_ * 0.2
        b += (f'<line x1="{x}" y1="{cy}" x2="{x}" y2="{cy+12}" stroke="{INK}" stroke-width="3"/>'
              f'<path d="M{x-pw},{cy+12} L{x+pw},{cy+12} Q{x},{cy+38} {x-pw},{cy+12} Z" fill="#c9ccd1" stroke="{INK}" stroke-width="2"/>')
    n = len(left)
    ss = s if n == 1 else s * 0.7
    for i, k in enumerate(left):
        x = cx - off + (i - (n - 1) / 2) * ss * 1.02
        if k == "box":
            c = ss * 0.85
            b += f'<rect x="{x-c/2:.1f}" y="{cy+12-c:.1f}" width="{c:.1f}" height="{c:.1f}" fill="#e8b96a" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        else:
            b += thing(k, x, cy + 12, ss)
    m = len(right)
    ws = min(0.8, W_ * 0.36 / (m * 140))
    wdt = 120 * ws + 20
    for i, t in enumerate(right):
        x = cx + off + (i - (m - 1) / 2) * wdt
        inner, h = place(weight(t, s=ws), x - wdt / 2, 0)
        b += f'<g transform="translate(0,{cy + 12 - (100 * ws + 36)})">{inner}</g>'
    return nc(svg._svg(round(W_), round(cy + 116), b))


def dscale(item, value, maxv=1000, major=100, minor=50, r=130, fs=30, s=150, label_every=None):
    """a dial kitchen scale with the object beside it on the left (a wide picture, so the dial prints big)."""
    from defs._yb46 import dial2
    d = dial2(value, maxv=maxv, major=major, minor=minor, r=r, fs=fs, label_every=label_every)
    w_, h_ = _wh(d)
    inner, _ = place(d, s + 20, 0)
    if item == "apples":                          # "The apples": 3 of them
        b = inner + "".join(thing("apple", s / 2 + 6 + dx * s, h_ * 0.62 + dy * s, s * 0.52) for dx, dy in ((0, -0.42), (-0.25, 0), (0.25, 0)))
    else:
        b = inner + thing(item, s / 2 + 6, h_ * 0.62, s) if item else inner
    return nc(svg._svg(round(w_ + s + 20), round(h_), b))
