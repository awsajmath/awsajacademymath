"""Shared helpers for year batch yb76 (G4 W03: round within 100,000; G5 W03: multiply up to a 4-digit number by a
2-digit number). Not a lesson (the leading underscore keeps it from auto-loading). The K, G3 and G5 division /
problem-solving lessons of the batch use defs/_yb76_k.py, _yb76_g3.py and _yb76_g5.py.
Re-exports the yb64 / yb48 note and sheet helpers and adds big, plain pictures:
  cg6     a written column method grid with up to 6 place value columns (HTh TTh Th H T O), write-in boxes, side labels
  dig5    a place value chart of one number with the rounding column shaded blue and the digit to its right ringed red
  rtable  a rounding table: numbers across the top, "nearest 10 / 100 / 1,000 / 10,000" down the side, blank cells
Every picture uses svg._svg."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, tf_rows,  # noqa: F401
                        vis, svgw, table, W, nc, T, INK, RED, BLU, GRN, FILL, GREY, BLUE_L, BX, WR, MC_T, PV_T, COL_T, NL_T,
                        GRID_T)
from defs._g3_rounding import rline  # noqa: F401

CHEAD = {k: _PVT[k] for k in ("HTh", "TTh", "Th", "H", "T", "O")}
KEYS = ["HTh", "TTh", "Th", "H", "T", "O"]


def fmt(n):
    return f"{n:,}"


def cg6(rows, n=6, lines=(1,), op=None, side=None, cw=52, rh=54, fs=34, heads=True, write=None):
    """a column method grid with n place value columns (n up to 6). rows: strings right-aligned into the columns;
    '?' is an empty write-in box, ' ' nothing. lines: row indexes with a line UNDER them. op: {row: '×'}.
    side: {row: 'text'} a label right of the row (e.g. '1,207 × 30')."""
    keys = KEYS[6 - n:]
    lx = 46
    op, side = op or {}, side or {}
    sw = max([len(s) for s in side.values()] + [0]) * fs * 0.36 + (22 if side else 0)
    b, y = "", 3
    if heads:
        for c, k in enumerate(keys):
            b += (f'<rect x="{lx + c * cw}" y="{y}" width="{cw}" height="34" fill="{CHEAD[k]}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
                  + T(lx + c * cw + cw / 2, y + 25, k, 20 if len(k) < 3 else 16))
        y += 34
    wr = False
    for ri, s in enumerate(rows):
        s = (" " * n + s)[-n:]
        for c in range(n):
            x = lx + c * cw
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="#fefefe" stroke="#9aa3ad" stroke-width="1.2" data-cell="0"/>'
            ch = s[c]
            if ch == "?":
                wr = True
                b += BX(x + 7, y + 7, cw - 14, rh - 14, 1.8)
            elif ch.strip():
                b += T(x + cw / 2, y + rh / 2 + fs * 0.36, ch, fs, w="400")
        if ri in op:
            b += T(lx / 2, y + rh / 2 + fs * 0.36, op[ri], fs)
        if ri in side:
            b += T(lx + n * cw + 14, y + rh / 2 + fs * 0.3, side[ri], fs * 0.6, w="700", fill="#555", anchor="start")
        y += rh
        if ri in lines:
            b += f'<line x1="{lx - 8}" y1="{y}" x2="{lx + n * cw + 6}" y2="{y}" stroke="{INK}" stroke-width="3.2"/>'
    if write is None:
        write = wr
    return WR(svg._svg(round(lx + n * cw + 8 + max(sw, 0)), round(y + 4), b), write)


def LM(a, b, r1="", r2="", tot="", n=6, labels=True, **k):
    """long multiplication grid: a × b, the ones row, the tens row, the total. r1/r2/tot: digit strings or '?' runs."""
    side = {2: f"{fmt(a)} × {b % 10}", 3: f"{fmt(a)} × {b // 10 * 10}"} if labels else None
    return cg6([str(a), str(b), r1, r2, tot], n=n, op={1: "×"}, lines=(1, 3), side=side, **k)


def q(n):
    """'?' write-in boxes for an answer with the digits of n (no commas)."""
    return "?" * len(str(n))


PVK = ["TTh", "Th", "H", "T", "O"]


def dig5(n, col=None, cw=96, rh=74, fs=48):
    """a place value chart (TTh Th H T O) of one 5-digit number. col: the column we round to (shaded blue, e.g. 'Th');
    the digit to its right is ringed in red (the digit we look at)."""
    s = f"{n:05d}"
    b, y = "", 4
    lx = 4
    ci = PVK.index(col) if col else None
    for c, k in enumerate(PVK):
        x = lx + c * cw
        b += (f'<rect x="{x}" y="{y}" width="{cw}" height="40" fill="{CHEAD[k]}" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
              + T(x + cw / 2, y + 29, k, 26))
        fill = BLUE_L if c == ci else "white"
        b += f'<rect x="{x}" y="{y + 40}" width="{cw}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
        b += T(x + cw / 2, y + 40 + rh / 2 + fs * 0.36, s[c], fs, w="400")
        if ci is not None and c == ci + 1:
            b += f'<circle cx="{x + cw / 2}" cy="{y + 40 + rh / 2}" r="{rh / 2 - 6}" fill="none" stroke="{RED}" stroke-width="4" data-cell="0"/>'
    return svgw(lx * 2 + 5 * cw, y + 40 + rh + 6, b)


def rtable(nums, places=(10, 100, 1000, 10000), hw=230, cw=150, rh=70, fs=34, fill=None):
    """a rounding table: the numbers across the top, 'nearest ___' rows down the side, blank write-in cells.
    fill: {(row, col): text} printed answers (row = place index, col = number index)."""
    fill = fill or {}
    b = ""
    y = 4
    Wd = hw + cw * len(nums) + 8
    b += f'<rect x="4" y="{y}" width="{hw}" height="{rh}" fill="#dcebfa" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    b += T(4 + hw / 2, y + rh / 2 + fs * 0.36, "Number", fs)
    for c, n in enumerate(nums):
        x = 4 + hw + c * cw
        b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="#dcebfa" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        b += T(x + cw / 2, y + rh / 2 + fs * 0.36, fmt(n), fs)
    y += rh
    for r, p in enumerate(places):
        b += f'<rect x="4" y="{y}" width="{hw}" height="{rh}" fill="#eef6e6" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        b += T(4 + hw / 2, y + rh / 2 + fs * 0.3, f"nearest {fmt(p)}", fs * 0.85)
        for c in range(len(nums)):
            x = 4 + hw + c * cw
            t = fill.get((r, c))
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2.4" data-cell="{0 if t else 1}"/>'
            if t:
                b += T(x + cw / 2, y + rh / 2 + fs * 0.36, t, fs, w="400")
        y += rh
    s = svgw(Wd, y + 4, b)
    return WR(s) if len(fill) < len(nums) * len(places) else s


def digit_cards(ds, w=70, h=86, fs=46, gap=18):
    b = ""
    for i, d in enumerate(ds):
        x = 4 + i * (w + gap)
        b += f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="8" fill="#eef4fb" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        b += T(x + w / 2, 4 + h / 2 + fs * 0.36, d, fs)
    return svgw(8 + len(ds) * (w + gap) - gap, h + 8, b)
