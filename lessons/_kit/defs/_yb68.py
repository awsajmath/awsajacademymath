"""Shared helpers for year batch yb68 (G5 W34: solve 2-step equations, solve problems with two unknowns; and the
other yb68 lessons). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb67 / yb66 note and sheet helpers (letter cubes and counters, the algebra balance, the equation bar
model, tables, part-whole) and adds a comparison bar model for two unknowns: one bar per unknown, lined up on the
left, the extra part (the difference) drawn in orange, a brace with the sum on the right. Every picture uses svg._svg."""
import svg
from defs._yb67 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices,  # noqa: F401
                        raw_row, lettered_row, place, nc, W, T, INK, RED, YEL, GRN, BLU, tf_rows, vis, svgw, _lab, _wh,
                        FILL, GREY, GRIDC, BLUE_L, ORANGE, num, nline, xcubes, ebar, cq, MINUS, abal, stable, pwhole,
                        mbar, GREEN_L, PALE)

DIFF = "#ffcf8a"


def _bx(x, y, w, h):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="white" stroke="#555" stroke-width="2.4"/>'


def tbars(rows, total=None, unit=40, h=62, fs=32, gap=20, lw=None, cols=(BLUE_L, GREEN_L, "#f4c6d4")):
    """a comparison bar model for two (or more) unknowns, all bars lined up on the left.
    rows = [(label, parts)], parts = [(text, length, kind)] where kind "u" = an unknown part (the bar's own colour),
    "d" = the difference / extra part (orange, dashed), "b" = an empty box to write in. length is in units.
    total: a text on a brace to the right of all the bars (e.g. "sum = 30"); None = no brace; "?" = a box."""
    lw = lw or max(len(str(r[0])) for r in rows) * fs * 0.62 + 24
    x0 = lw
    tl = max(sum(p[1] for p in r[1]) for r in rows)
    Hd = len(rows) * (h + gap) - gap + 8
    b = ""
    write = False
    for i, (lab, parts) in enumerate(rows):
        y = 4 + i * (h + gap)
        b += T(x0 - 14, y + h / 2 + fs * 0.36, lab, fs, anchor="end", fill=BLU)
        x = x0
        for t, L_, kind in parts:
            pw_ = L_ * unit
            if kind == "d":
                b += (f'<rect x="{x:.1f}" y="{y}" width="{pw_:.1f}" height="{h}" fill="{DIFF}" stroke="{INK}" '
                      f'stroke-width="2.8" stroke-dasharray="8 5" data-cell="0"/>')
            else:
                b += f'<rect x="{x:.1f}" y="{y}" width="{pw_:.1f}" height="{h}" fill="{cols[i % len(cols)]}" stroke="{INK}" stroke-width="2.8" data-cell="0"/>'
            if kind == "b":
                bw = min(pw_ - 12, 96)
                b += _bx(x + pw_ / 2 - bw / 2, y + 8, bw, h - 16)
                write = True
            elif t:
                f2 = fs if pw_ > len(str(t)) * fs * 0.6 + 8 else fs * 0.78
                b += _lab(x + pw_ / 2, y + h / 2, t, f2)
            x += pw_
    Wd = x0 + tl * unit + 12
    if total is not None:
        xb = x0 + tl * unit + 14
        y1, y2 = 4, Hd - 4
        b += (f'<path d="M{xb},{y1} C{xb + 14},{y1} {xb + 10},{(y1 + y2) / 2} {xb + 24},{(y1 + y2) / 2} '
              f'C{xb + 10},{(y1 + y2) / 2} {xb + 14},{y2} {xb},{y2}" fill="none" stroke="{INK}" stroke-width="3"/>')
        if total == "?":
            b += _bx(xb + 32, (y1 + y2) / 2 - 26, 96, 52)
            write = True
            Wd = xb + 136
        else:
            b += T(xb + 32, (y1 + y2) / 2 + fs * 0.36, total, fs, anchor="start")
            Wd = xb + 40 + len(total) * fs * 0.58
    return svgw(Wd, Hd, b, write)


def drawbox(w=620, h=200):
    """an empty box to draw a bar model in."""
    return W(svg._svg(w + 8, h + 8, f'<rect x="4" y="4" width="{w}" height="{h}" rx="12" fill="white" stroke="#4a90c8" stroke-width="3"/>'))


def rect_dims(top, side, w=420, h=200, fs=32, fill="#f7c6d9"):
    """a rectangle with its length written on top (with an arrow) and its width on the left side."""
    x0, y0 = 20 + len(side) * fs * 0.6, 50
    b = (f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="3" data-cell="0"/>'
         f'<line x1="{x0}" y1="{y0 - 18}" x2="{x0 + w}" y2="{y0 - 18}" stroke="{INK}" stroke-width="2.4"/>'
         + T(x0 + w / 2, y0 - 26, top, fs)
         + T(x0 - 12, y0 + h / 2 + fs * 0.36, side, fs, anchor="end"))
    return nc(svg._svg(round(x0 + w + 10), round(y0 + h + 6), b))
