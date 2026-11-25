"""Shared helpers for year batch yb23 (K W08: recognise notes, unitising; G1 W08: bonds to 10, add three 1-digit numbers,
order objects and numbers, non-unit fractions; G2 W08: complements to 100, estimate answers, inverse operations, make
decisions). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb18 note and sheet helpers and adds big, plain pictures: two-color ten frames, dot counters, plain QR
notes and dh coins (Qatari money only), three groups of counters, stacked fraction boxes. Every picture uses svg._svg."""
import svg
from lessons import BOX, SBOX, notes_svg, coins_svg  # noqa: F401
from defs._yb18 import (gd, N, attach, finish_warm, guide, vis, big, fr, frs, pick, choices, W, nc, wq, Wm, calc,  # noqa: F401
                        upgrade, cards, TF, rect_parts, circle_parts, tri4, square_grid, frac_cards, plates, labeled,
                        nl20, towers, cbar, slots, F, INK, RED, YEL, GRN, BLU, SHADE)
from defs._yb01 import group, domino, hands, two_rows, nl100  # noqa: F401
from defs._cc_b1 import obj, cols, col  # noqa: F401

FBOX = f'<span class="sfrac fbox"><span class="fn">{SBOX}</span><span class="fd">{SBOX}</span></span>'


def frf(text):
    """a frame line where {F} is a stacked fraction answer (box over a bar over box)."""
    return fr(text.replace("{F}", FBOX))


def tf2(a, b=0, cell=52, cols=(RED, YEL)):
    """a ten frame: a red counters, then b yellow counters, the rest empty."""
    out = ""
    for i in range(10):
        x, y = 4 + (i % 5) * cell, 4 + (i // 5) * cell
        out += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        c = cols[0] if i < a else cols[1] if i < a + b else None
        if c:
            out += f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="{cell*0.37}" fill="{c}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    return svg._svg(8 + 5 * cell, 8 + 2 * cell, out)


def tf_row(*frames, gap=30):
    return nc(svg.side_by_side(*frames, gap=gap))


_DOTS = {1: [(0, 0)], 2: [(-1, 0), (1, 0)], 3: [(-1, 1), (0, -1), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
         5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)],
         10: [(x, y) for y in (-0.75, 0.75) for x in (-1.6, -0.8, 0, 0.8, 1.6)]}


def dot_counter(v, r=40, x=None, y=None, fill="#fdf0c8"):
    """one round counter showing its value as dots (1, 2, 3, 4, 5 or 10)."""
    cx, cy = (r + 4 if x is None else x), (r + 4 if y is None else y)
    k = r * (0.34 if v != 10 else 0.36)
    dr = r * (0.13 if v != 10 else 0.1)
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
    for dx, dy in _DOTS[v]:
        out += f'<circle cx="{cx+dx*k:.1f}" cy="{cy+dy*k:.1f}" r="{dr:.1f}" fill="{INK}" data-cell="0"/>'
    return out


def counters(vals, r=40, gap=22, per=6):
    """a row (or rows of `per`) of dot counters."""
    out = ""
    for i, v in enumerate(vals):
        out += dot_counter(v, r, 4 + r + (i % per) * (2 * r + gap), 4 + r + (i // per) * (2 * r + gap))
    n = min(len(vals), per)
    rows = (len(vals) + per - 1) // per
    return nc(svg._svg(8 + n * 2 * r + (n - 1) * gap, 8 + rows * 2 * r + (rows - 1) * gap, out))


def notes(vals, w=150, h=80, gap=18, per=4):
    """plain QR notes in rows of `per` (vals = riyal values)."""
    out = ""
    from lessons import _note
    for i, v in enumerate(vals):
        out += _note(4 + (i % per) * (w + gap), 4 + (i // per) * (h + gap), v, w, h)
    n = min(len(vals), per)
    rows = (len(vals) + per - 1) // per
    return nc(svg._svg(8 + n * w + (n - 1) * gap, 8 + rows * h + (rows - 1) * gap, out))


def note_sets(sets, w=120, h=64, gap=14, sep=60, labels=None, fs=30):
    """groups of notes side by side (one column of notes per group), a name or letter under each."""
    from lessons import _note
    out, x = "", 4
    H = max(len(s) for s in sets) * (h + gap) - gap
    for i, s in enumerate(sets):
        for j, v in enumerate(s):
            out += _note(x, 4 + j * (h + gap), v, w, h)
        if labels:
            out += f'<text x="{x+w/2}" y="{4+H+fs+8}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{labels[i]}</text>'
        x += w + sep
    return nc(svg._svg(x - sep + 4, 8 + H + (fs + 14 if labels else 0), out))


def dots3(a, b, c, r=16, gap=6, sep=40, cols3=(RED, BLU, YEL), per=5):
    """three groups of counters (3 colors), each in rows of `per`, side by side: a + b + c."""
    out, x = "", 4
    d = 2 * r + gap
    H = max((n + per - 1) // per for n in (a, b, c)) * d
    for n, col_ in zip((a, b, c), cols3):
        for i in range(n):
            out += f'<circle cx="{x+r+(i % per)*d}" cy="{4+r+(i//per)*d}" r="{r}" fill="{col_}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
        x += min(n, per) * d - gap + sep
    return svg._svg(x - sep + 4, H + 4, out)


def eqbig(text, fs=None):
    """one big number sentence, {B} = box."""
    return big(text)
