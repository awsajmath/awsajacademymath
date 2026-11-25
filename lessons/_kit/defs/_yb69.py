"""Shared helpers for year batch yb69 (G5 W35: understand percentages, fractions to percentages, equivalent fractions,
decimals and percentages, order fractions, decimals and percentages; G4 W35/W36: subtract decimals with the same number
of decimal places, efficient strategies for adding and subtracting decimals; K W36: order objects and numbers;
G1 W36: find three-quarters; G3 W36: interpret line graphs, draw line graphs). Not a lesson (the leading underscore
keeps it from auto-loading).
Re-exports the yb45 / yb61 / yb67 note and sheet helpers and adds big, plain pictures: a fraction scaled to hundredths
(the same ×k arrow on top and bottom), a 0 to 1 number line with fractions, decimals and percentages, decimal column
subtraction in place value columns, towers and number cards to order, shapes and counters split into quarters.
Every picture uses svg._svg."""
import svg
from lessons import BOX, SBOX, lines, yes_no  # noqa: F401
from defs._yb45 import (N, attach, finish_warm, guide, gd, fr, frs, big, calc, Wm, vis, sf, sfrac, mc, tf_rows,  # noqa: F401
                        choices, big_boxes, finish, hsq, pbar, pcards, MS, W, nc, pick, T, INK, dline)

F = 'font-family="Andika, sans-serif"'
RED, YEL, GRN, BLU, ORA = "#d62828", "#f2c300", "#3f9b3a", "#2f6fd1", "#e07b00"
BLUE_L = "#bfe0f5"


def _t(x, y, s, fs=26, color=INK, w="700", anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def _fr(x, y, n, d, fs=34, color=INK, box=False):
    """a stacked fraction centred at (x, y) (y = the bar). n or d None = an empty box."""
    wd = max(len(str(n or "")), len(str(d or "")), 2) * fs * 0.62 + 10
    b = f'<line x1="{x - wd / 2:.1f}" y1="{y:.1f}" x2="{x + wd / 2:.1f}" y2="{y:.1f}" stroke="{color}" stroke-width="3"/>'
    for v, yy in ((n, y - 8), (d, y + fs + 4)):
        if v is None:
            bw, bh = fs * 1.6, fs * 1.05
            top = (y - 8 - bh + 4) if yy < y else (y + 8)
            b += f'<rect x="{x - bw / 2:.1f}" y="{top:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="5" fill="white" stroke="#555" stroke-width="2.4"/>'
        else:
            b += _t(x, yy, v, fs, color)
    return b


def scale100(n, d, k, show=("k", "n2"), fs=40, pct=True):
    """the fraction n/d, a curved ×k arrow over the top and under the bottom, = ?/100 (= ?%). show: which parts are
    filled: "k" (the ×k labels), "n2" (the new numerator). Hidden parts are empty boxes (students write in)."""
    x1, x2, y = 90, 330, 140
    b = _fr(x1, y, n, d, fs) + _fr(x2, y, n * k if "n2" in show else None, 100 if "d2" not in show else None, fs)
    b += _t((x1 + x2) / 2, y + 14, "=", fs)
    lab = f"× {k}" if "k" in show else None
    for top in (True, False):
        yy = y - fs - 16 if top else y + fs + 26
        sweep = 1 if top else 0
        b += (f'<path d="M{x1 + 20},{yy} Q{(x1 + x2) / 2},{yy - 46 if top else yy + 46} {x2 - 24},{yy}" fill="none" stroke="{ORA}" '
              f'stroke-width="3.4"/>')
        hx = x2 - 24
        b += f'<path d="M{hx - 14},{yy - 10 if top else yy + 10} L{hx},{yy} L{hx - 16},{yy + 4 if top else yy - 4}" fill="none" stroke="{ORA}" stroke-width="3.4"/>'
        ly = yy - 30 if top else yy + 48
        if lab:
            b += _t((x1 + x2) / 2, ly, lab, fs * 0.75, ORA)
        else:
            b += f'<rect x="{(x1 + x2) / 2 - 50}" y="{ly - fs * 0.75}" width="100" height="{fs * 0.95}" rx="5" fill="white" stroke="#555" stroke-width="2.2"/>'
            b += _t((x1 + x2) / 2 - 64, ly, "×", fs * 0.75, ORA)
    wd = x2 + 70
    if pct:
        b += _t(x2 + 64, y + 14, "=", fs)
        if "n2" in show:
            b += _t(x2 + 150, y + 14, f"{n * k}%", fs)
        else:
            b += f'<rect x="{x2 + 96}" y="{y + 14 - fs * 0.9}" width="{fs * 1.7}" height="{fs * 1.15}" rx="5" fill="white" stroke="#555" stroke-width="2.4"/>'
            b += _t(x2 + 104 + fs * 1.7 + 14, y + 14, "%", fs)
        wd = x2 + 220
    s = svg._svg(wd, y + fs + 100, b)
    return W(s) if (set(show) != {"k", "n2"}) else nc(s)


def fdp_line(marks=(), boxes=(), w=600, fs=28, labels="ends", half=True):
    """a 0 to 1 number line with a tick at every tenth; marks: [(value, label html-free text)] shown as a red dot with the
    label above (labels may be '3/4' drawn stacked); boxes: values with an empty box above (students write the letter)."""
    x0, x1, y = 40, w - 40, 110
    X = lambda v: x0 + (x1 - x0) * v
    b = f'<line x1="{x0 - 14}" y1="{y}" x2="{x1 + 14}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for i in range(11):
        tall = 16 if i in (0, 10) or (half and i == 5) else 11
        b += f'<line x1="{X(i / 10):.1f}" y1="{y - tall}" x2="{X(i / 10):.1f}" y2="{y + tall}" stroke="{INK}" stroke-width="2.4"/>'
    for v, t in ((0, "0"), (1, "1")):
        b += _t(X(v), y + 22 + fs, t, fs)
    if half:
        b += _t(X(0.5), y + 22 + fs, "0.5", fs)
    for v, lab in marks:
        b += f'<circle cx="{X(v):.1f}" cy="{y}" r="8" fill="{RED}"/>'
        if "/" in lab:
            n, d = lab.split("/")
            b += _fr(X(v), y - 50, n, d, fs, RED)
        else:
            b += _t(X(v), y - 26, lab, fs, RED)
    for v in boxes:
        b += f'<line x1="{X(v):.1f}" y1="{y - 8}" x2="{X(v):.1f}" y2="{y - 30}" stroke="{RED}" stroke-width="3"/>'
        b += f'<rect x="{X(v) - 32:.1f}" y="{y - 96}" width="64" height="62" rx="5" fill="white" stroke="#555" stroke-width="2.2"/>'
    s = svg._svg(w, y + 30 + fs, b)
    return W(s) if boxes else nc(s)


def ftab(rows, heads=("Fraction", "Decimal", "Percent"), cw=190, rh=96, fs=36):
    """a table: one row per amount. A cell is text ("0.5", "25%"), a fraction (n, d) drawn stacked, or None (an empty
    box to write in; a None in the Fraction column is a stacked box over box)."""
    hh = 56
    b = ""
    for j, h in enumerate(heads):
        b += (f'<rect x="{4 + j * cw}" y="4" width="{cw}" height="{hh}" fill="#dcebfa" stroke="{INK}" stroke-width="2.4"/>'
              + _t(4 + j * cw + cw / 2, 4 + hh / 2 + 10, h, 28))
    for i, r in enumerate(rows):
        y = 4 + hh + i * rh
        for j, v in enumerate(r):
            x = 4 + j * cw
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
            cx, cy = x + cw / 2, y + rh / 2
            if isinstance(v, tuple):
                b += _fr(cx, cy - 2, v[0], v[1], fs * 0.9)
            elif v is None and heads[j].lower().startswith("fraction"):
                b += _fr(cx, cy - 2, None, None, fs * 0.8)
            elif v is None:
                b += f'<rect x="{cx - 56}" y="{cy - 30}" width="112" height="60" rx="6" fill="white" stroke="#555" stroke-width="2.4"/>'
            else:
                b += _t(cx, cy + fs * 0.36, v, fs)
    s = svg._svg(8 + len(heads) * cw, 8 + hh + len(rows) * rh, b)
    return W(s) if any(v is None for r in rows for v in r) else nc(s)
