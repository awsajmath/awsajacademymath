"""Picture helpers for year batch yb42, G3 W19 area lessons (What is area?, Make shapes, Compare areas).
Not a lesson (leading underscore). Shapes are drawn from a small text map, one string per row:
  "."  an empty square of the background grid      " "  nothing (no grid)
  "#"  a blue square    "o" orange    "g" green    "p" pink    "y" yellow    "n" brown
Every picture uses svg._svg; pictures students draw on are marked with W()."""
import svg
from defs._yb42 import _t, W, INK, arrays_row  # noqa: F401

FILL = {"#": "#9ecbe8", "o": "#f7b77a", "g": "#a8d58f", "p": "#f4b6c2", "y": "#ffe27a", "n": "#b98a5e"}


def gmap(rows, cell=34, grid_col="#b8b8b8", lab=None, fs=26, key=False):
    """a shape from a text map (see the module note). lab: a letter or word under the picture.
    key: a shaded square and "= 1 square unit" above the grid."""
    h = len(rows)
    w = max(len(r) for r in rows)
    b = ""
    top = 0
    if key:
        top = cell + 14
        b += (f'<rect x="4" y="4" width="{cell}" height="{cell}" fill="{FILL["#"]}" stroke="{INK}" stroke-width="2.2"/>'
              + _t(cell + 14, 4 + cell / 2 + fs * 0.36, "= 1 square unit", fs, anchor="start"))
    b += f'<g transform="translate(0,{top})">'
    for i, r in enumerate(rows):          # grid first, then the shape on top so its dark edges show
        for j, ch in enumerate(r):
            if ch == ".":
                b += (f'<rect x="{4 + j * cell}" y="{4 + i * cell}" width="{cell}" height="{cell}" fill="white" '
                      f'stroke="{grid_col}" stroke-width="1.4"/>')
    for i, r in enumerate(rows):
        for j, ch in enumerate(r):
            if ch in FILL:
                b += (f'<rect data-cell="0" x="{4 + j * cell}" y="{4 + i * cell}" width="{cell}" height="{cell}" '
                      f'fill="{FILL[ch]}" stroke="{INK}" stroke-width="2.2"/>')
    b += '</g>'
    H = h * cell + 8 + top
    if lab:
        b += _t(4 + w * cell / 2, H + fs + 2, lab, fs)
        H += fs + 10
    return svg._svg(w * cell + 8, H, b)


def blank(cols, rows, cell=34):
    """empty grid paper for students to draw a shape on."""
    return W(gmap(["." * cols] * rows, cell=cell, grid_col="#8a8a8a"))


def shapes(*maps, labels=None, cell=34, gap=40, fs=28):
    """several shapes side by side, each with a letter under it (A, B, C ...)."""
    labels = labels or [chr(65 + i) for i in range(len(maps))]
    return arrays_row(*[gmap(m, cell=cell) for m in maps], labels=labels, gap=gap, fs=fs)


def circles_cover(cols=5, rows=4, r=22):
    """a rectangle covered with circles (counters): the gaps between them are not counted."""
    d = 2 * r
    w, h = cols * d, rows * d
    b = f'<rect x="4" y="4" width="{w}" height="{h}" fill="#d7e6f7" stroke="{INK}" stroke-width="2.6"/>'
    for i in range(rows):
        for j in range(cols):
            b += f'<circle cx="{4 + r + j * d}" cy="{4 + r + i * d}" r="{r - 1}" fill="#6b7a8f" stroke="{INK}" stroke-width="1.6"/>'
    return svg._svg(w + 8, h + 8, b)


def unit_key(cell=34, fs=24):
    """one shaded square with the words "1 square unit" beside it."""
    b = (f'<rect x="4" y="4" width="{cell}" height="{cell}" fill="{FILL["#"]}" stroke="{INK}" stroke-width="2.2"/>'
         + _t(cell + 14, cell / 2 + 4 + fs * 0.36, "= 1 square unit", fs, anchor="start"))
    return svg._svg(cell + 16 + fs * 8, cell + 8, b)


def count(rows):
    """how many coloured squares a map has (to check answers)."""
    return sum(ch in FILL for r in rows for ch in r)
