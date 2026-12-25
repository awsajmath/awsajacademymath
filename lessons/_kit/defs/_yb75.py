"""Shared helpers for year batch yb75 (K W03: 1 less; G1 W03: add and subtract 1s; G2 W03: break apart numbers to 100;
G3 W03: the 9, 3 6 and 9, 7 (multiply and divide by 7, 7 times-table) and 11 times-tables; G4 W03: compare and order
numbers to 1,000,000, round within 1,000,000). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb64 / yb66 note and sheet helpers and adds big, plain pictures:
  sarr     an array split into two colored column blocks (7 = 5 + 2, 11 = 10 + 1, 9 = 6 + 3), dashed line between
  hsq      a hundred square with the multiples of a number shaded
  mtrack   a number track of multiples with empty boxes (None)
  stracks  stacked number tracks (3s over 6s over 9s), one row each, labeled
  pvt      a place value table (HTh TTh Th H T O) of digits, rows lined up, a highlighted column
  jump      a number line with labeled jumps from a start (count on / back, add or subtract 1s)
  b10t     base 10 for a 2-digit number with ones added (yellow) or crossed out
Every picture uses svg._svg."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices,  # noqa: F401
                        tf_rows, vis, svgw, _lab, table, W, nc, T, INK, RED, YEL, GRN, BLU, FILL, GREY, BLUE_L, cg, arr,
                        pwb, MC_T, ARR_T, EQG_T, BAR_T, NL_T, PW_T, PV_T, COL_T, BX, WR)
from defs._yb66 import nline, num  # noqa: F401
from defs._k_w09 import trk, tfn, lmt, b10  # noqa: F401
from defs._yb18 import towers, dice  # noqa: F401

CA, CB = "#d62828", "#2f6fd1"
HEADC = {k: _PVT[k] for k in ("HTh", "TTh", "Th", "H", "T", "O")}
HUND_T = lambda m: {"k": "hundred", "multiples": m}
NT_T = lambda a, b, **k: dict({"k": "numbertrack", "from": a, "to": b}, **k)
B10_T = lambda n: {"k": "bundles", "tens": n // 10, "ones": n % 10}


def sarr(rows, a, b_, r=15, gap=9, cols=(CA, CB), labels=True, fs=28):
    """rows of (a + b_) counters: the first `a` columns red, the next `b_` blue, a dashed line between the blocks.
    labels: the column counts under each block."""
    sp = 2 * r + gap
    x0, y0 = 8, 8
    b = ""
    for i in range(rows):
        for j in range(a + b_):
            cx = x0 + sp / 2 + j * sp + (14 if j >= a else 0)
            cy = y0 + sp / 2 + i * sp
            b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{cols[0] if j < a else cols[1]}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    xs = x0 + a * sp + 7
    b += f'<line x1="{xs:.1f}" y1="2" x2="{xs:.1f}" y2="{y0 + rows * sp + 4:.1f}" stroke="{INK}" stroke-width="3" stroke-dasharray="8 6"/>'
    w = x0 * 2 + (a + b_) * sp + 14
    h = y0 + rows * sp + 6
    if labels:
        b += T(x0 + a * sp / 2, h + fs, str(a), fs, fill=cols[0])
        b += T(x0 + 14 + a * sp + b_ * sp / 2, h + fs, str(b_), fs, fill=cols[1])
        h += fs + 10
    return svg._svg(round(w), round(h), b)


def hsq(mult=None, cell=46, shade=(), fs=20, ring=(), upto=100, fill="#9ecbe8"):
    """a 1 to 100 square; multiples of `mult` (and any value in shade) shaded; ring = values circled red."""
    b = ""
    for i in range(upto):
        v = i + 1
        c, rr = i % 10, i // 10
        x, y = 3 + c * cell, 3 + rr * cell
        on = (mult and v % mult == 0) or v in shade
        b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{fill if on else "white"}" stroke="#555" stroke-width="1.3" data-cell="0"/>'
        b += T(x + cell / 2, y + cell / 2 + fs * 0.36, str(v), fs, w="700" if on else "400")
        if v in ring:
            b += f'<circle cx="{x + cell / 2}" cy="{y + cell / 2}" r="{cell * 0.44}" fill="none" stroke="{RED}" stroke-width="3" data-cell="0"/>'
    return svg._svg(6 + 10 * cell, 6 + ((upto + 9) // 10) * cell, b)


def mtrack(vals, cell=84, h=66, fs=32, ring=(), shade=()):
    """a big number track of multiples: None = an empty box to write in."""
    return trk(vals, cell=cell, h=h, fs=fs, ring=ring, shade=shade)


def stracks(rows, cell=62, h=54, fs=26, lw=96, lfs=24):
    """stacked number tracks: rows = [(label, [values / None])], same cell width, lined up in columns."""
    b = ""
    y = 4
    n = max(len(v) for _, v in rows)
    wr = False
    for lab, vals in rows:
        b += T(lw / 2, y + h / 2 + lfs * 0.36, lab, lfs, fill=BLU)
        for i, v in enumerate(vals):
            x = lw + i * cell
            b += f'<rect x="{x}" y="{y}" width="{cell}" height="{h}" fill="white" stroke="{INK}" stroke-width="2.2"/>'
            if v is None:
                wr = True
            else:
                b += T(x + cell / 2, y + h / 2 + fs * 0.36, str(v), fs, w="400")
        y += h + 10
    s = svg._svg(lw + n * cell + 6, y - 6, b)
    return W(s) if wr else nc(s)


def pvt(rows, heads=("HTh", "TTh", "Th", "H", "T", "O"), cw=86, rh=64, fs=40, hl=None, names=None, nfs=30):
    """a place value table, one number per row: a row is a number (int) or a string of digits (right-aligned);
    hl: a column index to shade yellow (the column that decides). names: a label left of each row (A, B, ...)."""
    n = len(heads)
    lx = 60 if names else 6
    b = ""
    for c, h in enumerate(heads):
        x = lx + c * cw
        b += f'<rect x="{x}" y="4" width="{cw}" height="{rh * 0.75:.1f}" fill="{HEADC.get(h, "#dcebfa")}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        b += T(x + cw / 2, 4 + rh * 0.375 + 9, h, 26)
    top = 4 + rh * 0.75
    for r, v in enumerate(rows):
        s = str(v)
        s = (" " * n + s)[-n:]
        y = top + r * rh
        if names:
            b += T(lx / 2, y + rh / 2 + nfs * 0.36, names[r], nfs, fill=BLU)
        for c in range(n):
            x = lx + c * cw
            f = "#fff3b0" if hl is not None and c == hl else "white"
            b += f'<rect x="{x}" y="{y:.1f}" width="{cw}" height="{rh}" fill="{f}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
            if s[c].strip():
                b += T(x + cw / 2, y + rh / 2 + fs * 0.36, s[c], fs, w="400")
    return nc(svg._svg(lx + n * cw + 6, round(top + len(rows) * rh + 6), b))


def hop(lo, hi, start, size, count, step=1, label_every=None, w=640, fs=28, boxes=(), arrows=()):
    """a number line lo to hi with `count` jumps of `size` (negative = back) from `start`."""
    return nline(lo, hi, step, label_every=label_every, w=w, fs=fs, jumps=(start, size, count), boxes=boxes, arrows=arrows)


def b10t(n, add=0, take=0, s=22):
    """base 10 for n: tens rods and ones; add = new ones in yellow; take = ones crossed out."""
    return nc(b10(n, s=s, add=add, take=take))


def num_cards(items, w=150, h=76, fs=36, gap=22, fill="#eef4fb"):
    """big number cards in a row (numbers with commas), to order or compare."""
    b = ""
    for i, t in enumerate(items):
        x = 4 + i * (w + gap)
        b += f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        b += T(x + w / 2, 4 + h / 2 + fs * 0.36, t, fs)
    return svg._svg(8 + len(items) * (w + gap) - gap, h + 8, b)


def tower_off(n, s=40, col=GRN):
    """a cube tower of n with its top cube lifted off to the right (1 less): the tower left holds n - 1 cubes."""
    H = n * s
    x = 10
    b = ""
    for j in range(n - 1):
        b += f'<rect x="{x}" y="{8 + H - (j + 1) * s}" width="{s}" height="{s}" fill="{col}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    ox, oy = x + s + 60, 8 + H - n * s
    b += f'<rect x="{x}" y="{8 + H - n * s}" width="{s}" height="{s}" fill="none" stroke="#999" stroke-width="2" stroke-dasharray="5 4" data-cell="0"/>'
    b += f'<rect x="{ox}" y="{oy}" width="{s}" height="{s}" fill="{col}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
    b += (f'<path d="M{x + s + 6},{oy + s / 2} L{ox - 8},{oy + s / 2}" stroke="{RED}" stroke-width="4"/>'
          f'<polygon points="{ox - 4},{oy + s / 2} {ox - 16},{oy + s / 2 - 8} {ox - 16},{oy + s / 2 + 8}" fill="{RED}"/>')
    return svg._svg(ox + s + 10, H + 16, b)


def stairs(*ns, s=48, gap=34, col=GRN):
    """cube towers like stairs going down (7, 6, 5 ...), the number under each."""
    return towers(*ns, s=s, gap=gap, cols=(col,), nums=True, fs=30)
