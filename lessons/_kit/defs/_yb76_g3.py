"""Shared helpers for year batch yb76, Grade 3 part (G3 W02: multiply and divide by 6, 6 times-table and division
facts, multiply and divide by 9). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb64 / yb48 / yb36 note and sheet helpers and adds big, plain pictures:
  eggs      egg boxes of 6 (2 rows of 3 eggs in a box)
  track     a number track with some cells empty to write in
  prism     a triangular prism (9 edges)
  ffam      the 4 fact family lines with boxes (× × ÷ ÷)
Every picture uses svg._svg."""
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, svgw,  # noqa: F401
                        table, T, INK, RED, YEL, GRN, BLU, FILL, GREY, BLUE_L, MC_T, BAR_T, NL_T, ARR_T, W, nc, choices, pick)
from defs._yb39 import EQG_T, CNT_T  # noqa: F401
from defs._yb36 import array, plates, loose, finish  # noqa: F401
from defs._yb40 import frames, frames_grid  # noqa: F401
from defs._g2_mult import groups, jumps, bar, hsq, cards, sort_rows  # noqa: F401



def eggs(n, per_row=4, s=26):
    """n egg boxes of 6: each box 2 rows of 3 eggs."""
    bw, bh, gap = 3 * s * 1.25 + 14, 2 * s * 1.3 + 14, 20
    b = ""
    for i in range(n):
        x0 = 4 + (i % per_row) * (bw + gap)
        y0 = 4 + (i // per_row) * (bh + gap)
        b += f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="10" fill="#cfe3c4" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        for r in range(2):
            for c in range(3):
                cx = x0 + 7 + s * 1.25 * (c + 0.5)
                cy = y0 + 7 + s * 1.3 * (r + 0.5)
                b += f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{s * 0.42:.1f}" ry="{s * 0.52:.1f}" fill="#fff6e0" stroke="{INK}" stroke-width="1.8" data-cell="0"/>'
    cols = min(n, per_row)
    rows = (n + per_row - 1) // per_row
    return svg._svg(round(8 + cols * (bw + gap) - gap), round(8 + rows * (bh + gap) - gap), b)


def track(vals, cell=70, h=60, fs=30):
    """a number track: vals are numbers or None (an empty cell to write in)."""
    b = ""
    for i, v in enumerate(vals):
        x = 4 + i * cell
        b += f'<rect x="{x}" y="4" width="{cell}" height="{h}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        if v is not None:
            b += T(x + cell / 2, 4 + h / 2 + fs * 0.36, v, fs, w="400")
    out = svg._svg(8 + len(vals) * cell, h + 8, b)
    return W(out) if None in vals else nc(out)


def prism(s=1.0):
    """a triangular prism drawn in outline: the front triangle, the back triangle up and to the right, joined by 3
    edges; the 3 edges at the hidden back corner are dashed (9 edges in all, each one can be counted).
    Picture fixes G3: the old drawing had the back triangle on the same base line, so it looked flat."""
    p = lambda x, y: f"{x * s:.1f},{y * s:.1f}"
    A, B, C = (20, 190), (90, 70), (160, 190)            # front triangle
    A2, B2, C2 = (170, 140), (240, 20), (310, 140)       # back triangle
    line = lambda P, Q, dash=False: (f'<line x1="{P[0] * s:.1f}" y1="{P[1] * s:.1f}" x2="{Q[0] * s:.1f}" y2="{Q[1] * s:.1f}" '
                                     f'stroke="{INK}" stroke-width="{3 if dash else 4}" stroke-linecap="round"'
                                     + (' stroke-dasharray="9 7"' if dash else '') + '/>')
    b = (f'<polygon points="{p(*B)} {p(*B2)} {p(*C2)} {p(*C)}" fill="#f4e2a8" stroke="none"/>'
         f'<polygon points="{p(*A)} {p(*B)} {p(*C)}" fill="#fdf0c8" stroke="none"/>'
         + line(A2, A, True) + line(A2, B2, True) + line(A2, C2, True)
         + line(A, B) + line(B, C) + line(C, A) + line(B, B2) + line(C, C2) + line(B2, C2))
    return nc(svg._svg(round(330 * s), round(210 * s), b))


def ffam():
    """the 4 fact family lines: box × box = box, twice, then box ÷ box = box, twice."""
    return frs("{B} × {B} = {B}", "{B} × {B} = {B}", "{B} ÷ {B} = {B}", "{B} ÷ {B} = {B}")


def plates_grid(n=6, per_row=3, R=58, gap=22):
    """n big empty plates in rows (students draw counters on them to share)."""
    b = ""
    for i in range(n):
        cx = 6 + R + (i % per_row) * (2 * R + gap)
        cy = 6 + R + (i // per_row) * (2 * R + gap)
        b += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#eef1f4" stroke="#888" stroke-width="2.6" data-cell="0"/>'
    rows = (n + per_row - 1) // per_row
    return W(svg._svg(12 + per_row * (2 * R + gap) - gap, 12 + rows * (2 * R + gap) - gap, b))


def ff(a, b):
    """the fact family for an a by b array, the numbers given and the answers to write."""
    t = a * b
    return frs(f"{a} × {b} = {{B}}", f"{b} × {a} = {{B}}", f"{t} ÷ {a} = {{B}}", f"{t} ÷ {b} = {{B}}")


def arr10(rows, r=13, gap=8):
    """rows of 10 counters: 9 red and the 10th hollow (× 9 = × 10, then take away 1 group)."""
    sp = 2 * r + gap
    b = ""
    for i in range(rows):
        for j in range(10):
            cx, cy = 8 + sp / 2 + j * sp + (10 if j == 9 else 0), 8 + sp / 2 + i * sp
            if j == 9:
                b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="white" stroke="{BLU}" stroke-width="2.6" stroke-dasharray="5 3" data-cell="0"/>'
            else:
                b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{RED}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    return svg._svg(round(26 + 10 * sp), round(16 + rows * sp), b)
