"""Shared helpers for year batch yb68, G4 W35 decimals (complements to 1; add decimals with the same number of decimal
places; add decimals with different numbers of decimal places). Not a lesson (the leading underscore keeps it from
auto-loading). Re-exports the yb67 note and sheet helpers, the hundred square, bar model and place value column chart
(pv_calc: digits in place value columns with the decimal points lined up, placeholder zeros in orange, exchanged digits
in red), and adds: a rectangle with its side lengths, and "the child's working" (a column addition with the digits lined up on
the right, the mistake to spot). Every picture uses svg._svg."""
import svg
from defs._yb67 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices, cq,  # noqa: F401
                        nc, W, T, INK, RED, BLU, GRN, YEL, ORANGE, hsq, mbar, tf_rows)
from defs._w07_g5 import pv_calc  # noqa: F401

SHADE = "#4f8fcc"
SHADE2 = "#f2b705"

DG = lambda a, b=None: dict({"k": "decimalgrid", "shaded": a}, **({"shaded2": b} if b is not None else {}))
PVC = lambda d: {"k": "pvchart", "cols": ["O", "t", "h"], "digits": d}
PVC3 = lambda d: {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": d}
PVT = lambda d: {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": d}


def sq(n, n2=0, cell=40):
    """a hundred square (1 whole): n hundredths shaded blue, then n2 more shaded yellow."""
    runs = [(n, SHADE)] + ([(n2, SHADE2)] if n2 else [])
    return hsq(runs, cell=cell)


def col(top, bot, ans=None, span=None, pad=False, carries=None):
    """column addition on a place value chart, decimal points lined up (empty answer row to write in)."""
    return pv_calc(top, bot, "+", ans, pad=pad, carries=carries, span=span, cw=70, fs=36, rh=60)


def rectangle(a, b, w=380, h=190, fs=32):
    """a rectangle with its length (under) and width (left side) written on it."""
    x0, y0 = 120, 14
    bd = (f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#cfe6fa" stroke="{INK}" stroke-width="3" data-cell="0"/>'
          + T(x0 + w / 2, y0 + h + fs + 10, b, fs) + T(x0 - 12, y0 + h / 2 + fs * 0.35, a, fs, anchor="end"))
    return nc(svg._svg(x0 + w + 10, y0 + h + fs + 24, bd))


def wrong_cols(rows, ans, cw=46, rh=54, fs=34, ncol=6):
    """The child's working: each row written with its last digit in the right column (NOT lined up by the decimal point);
    a + sign on row 2, a line, then the child's answer. Each character (digit or point) takes its own cell, so the points
    do not line up."""
    lw = 44
    Wd = lw + ncol * cw + 8
    b = f'<rect x="2" y="2" width="{Wd - 4}" height="{rh * 3 + 30}" rx="10" fill="#fff8e1" stroke="{INK}" stroke-width="2"/>'
    for r, s in enumerate(list(rows) + [ans]):
        y = 12 + r * rh + (14 if r == 2 else 0)
        for k, ch in enumerate(reversed(s)):
            x = lw + (ncol - 1 - k) * cw + cw / 2
            b += T(x, y + rh * 0.7, ch, fs, fill=RED if r == 2 else INK)
    b += T(lw - 14, 12 + rh + rh * 0.7, "+", fs)
    b += f'<line x1="{lw - 30}" y1="{12 + 2 * rh + 6}" x2="{Wd - 10}" y2="{12 + 2 * rh + 6}" stroke="{INK}" stroke-width="3"/>'
    return nc(svg._svg(Wd, rh * 3 + 34, b))
