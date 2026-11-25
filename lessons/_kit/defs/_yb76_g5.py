"""Shared helpers for year batch yb76, Grade 5 (W03: short division, solve problems with multiplication). Not a lesson
(the leading underscore keeps it from auto-loading).
Re-exports the yb64 / yb48 note and sheet helpers and the G4 short division pictures, and adds:
  pbar   a partition bar: a number on the left, a bar split into parts with "× 10", "× 2" over each part
  SD_T   the column tool loaded with a short division (bus stop, remainders small in front of the next digit)
Every picture uses svg._svg."""
import svg
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis,  # noqa: F401
                        MC_T, PV_T, COL_T, GRID_T, BOX, SBOX, T, INK, RED, BLU, GRN, svgw)
from defs._w07_g4 import bus, dmsb, pvc  # noqa: F401

SD_T = lambda a, b: {"k": "column", "op": "÷", "a": str(a), "b": str(b), "layout": "short"}
MUL_T = lambda a, b: COL_T("×", str(a), str(b))
FILLS = ["#cfe6fa", "#fdeebd", "#d6ecd0", "#f3d7e6"]


def pbar(n, parts, w=560, h=90, fs=38, total=None):
    """a partition bar for n × (sum of parts): the number n on the left, the bar split into parts in proportion to
    their size, the multiplier written over each part ("× 10"), the value inside when given. parts: [(label_top,
    size, inside or None)]. total: text under the bar (e.g. "342 × 12")."""
    lab = str(n)
    lw = len(lab) * fs * 0.62 + 18
    tot = sum(p[1] for p in parts)
    x0, y0 = lw, fs * 1.3
    bw = w - lw - 6
    b = T(lw / 2 - 4, y0 + h / 2 + fs * 0.36, lab, fs)
    x = x0
    for i, (top, size, inside) in enumerate(parts):
        pw = bw * size / tot
        b += (f'<rect x="{x:.1f}" y="{y0:.1f}" width="{pw:.1f}" height="{h}" fill="{FILLS[i % 4]}" stroke="{INK}" '
              f'stroke-width="3" data-cell="0"/>')
        b += T(x + pw / 2, y0 - fs * 0.35, top, fs * 0.85, fill=BLU)
        if inside:
            b += T(x + pw / 2, y0 + h / 2 + fs * 0.36, inside, fs * 0.9)
        x += pw
    H = y0 + h + 8
    if total:
        b += T(x0 + bw / 2, H + fs * 0.9, total, fs * 0.85, fill="#555")
        H += fs * 1.4
    return svgw(w, H, b)
