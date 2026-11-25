"""Shared helpers for year batch yb76, Kindergarten part (K W02: 1 more, count on from any number, recognise numbers as
words). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb65 note and sheet helpers and adds big, plain pictures:
  TRK      a big number track (None = empty box to write in)
  TOW      cube towers
  match    numerals on the left, number words on the right (shuffled), a dot beside each card to draw a line
  wgrid    a grid: ten frame dots, numeral, number word in one column for each number
  wcards   number word cards in a row
  cubes    simple yellow cubes, scattered (for "Circle 4 cubes")
Every picture uses svg._svg."""
import svg
from defs._yb65 import N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, nc, W, choices  # noqa: F401
from defs._yb18 import towers, group  # noqa: F401
from defs.k_number_bonds_to_10 import wshapes  # noqa: F401
from defs._k_w09 import trk, tfn  # noqa: F401
from defs._yb05 import objs  # noqa: F401

F = 'font-family="Andika, sans-serif"'
INK = "#222"
RED, YEL, BLU = "#d62828", "#f2c300", "#2f6fd1"
WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]

TRK = lambda vals, cell=70, **k: trk(vals, cell=cell, h=66, fs=34, **k)
NT = lambda a, b, **k: dict({"k": "numbertrack", "from": a, "to": b}, **k)
TOW = lambda *ns: nc(towers(*ns, s=30, gap=30))
TF_T = lambda n: {"k": "tenframe", "count": n}


def _t(x, y, t, fs=34, fill=INK, w="700"):
    return f'<text x="{x}" y="{y}" {F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="middle">{t}</text>'


def match(left, right, w=96, h=72, gap=30, sep=96, fs=40):
    """2 columns of cards: left numerals (blue), right words (yellow); a dot on the inner side of each card.
    Students draw lines between them."""
    n = max(len(left), len(right))
    b = ""
    for i in range(n):
        y = 6 + i * (h + gap)
        if i < len(left):
            b += (f'<rect x="6" y="{y}" width="{w}" height="{h}" rx="10" fill="#cfe6fa" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
                  + _t(6 + w / 2, y + h / 2 + fs * 0.36, left[i], fs)
                  + f'<circle cx="{6 + w + 14}" cy="{y + h / 2}" r="7" fill="{INK}" data-cell="0"/>')
        if i < len(right):
            x = 6 + w + sep
            b += (f'<rect x="{x}" y="{y}" width="{w + 40}" height="{h}" rx="10" fill="#fdf0c8" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
                  + _t(x + (w + 40) / 2, y + h / 2 + fs * 0.36, right[i], fs)
                  + f'<circle cx="{x - 14}" cy="{y + h / 2}" r="7" fill="{INK}" data-cell="0"/>')
    out = svg._svg(12 + 2 * w + 40 + sep, 12 + n * (h + gap) - gap, b)
    return W(out)


def wgrid(nums, cell=26, cw=170, fs=40):
    """one column per number: a ten frame with the dots, the numeral, the number word."""
    b = ""
    for i, n in enumerate(nums):
        x0 = 6 + i * cw
        fx = x0 + (cw - 5 * cell) / 2
        for k in range(10):
            x, y = fx + (k % 5) * cell, 8 + (k // 5) * cell
            b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="{INK}" stroke-width="1.8" data-cell="0"/>'
            if k < n:
                b += f'<circle cx="{x + cell / 2}" cy="{y + cell / 2}" r="{cell * 0.36}" fill="{RED}" stroke="{INK}" stroke-width="1.2" data-cell="0"/>'
        b += _t(x0 + cw / 2, 8 + 2 * cell + 54, n, fs + 10)
        b += _t(x0 + cw / 2, 8 + 2 * cell + 112, WORDS[n], fs, fill=BLU)
        if i:
            b += f'<line x1="{x0}" y1="4" x2="{x0}" y2="{2 * cell + 140}" stroke="#b9c6d3" stroke-width="2"/>'
    return nc(svg._svg(12 + len(nums) * cw, 2 * cell + 150, b))


def wcards(words, w=150, h=72, fs=38, gap=22, fill="#fdf0c8"):
    b = ""
    for i, t in enumerate(words):
        x = 4 + i * (w + gap)
        b += (f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
              + _t(x + w / 2, 4 + h / 2 + fs * 0.36, t, fs))
    return svg._svg(8 + len(words) * (w + gap) - gap, h + 8, b)


def _cube(x, y, s):
    d = s * 0.32
    return (f'<polygon points="{x},{y + d} {x + d},{y} {x + s + d},{y} {x + s},{y + d}" fill="#ffe680" stroke="{INK}" stroke-width="2" data-cell="0"/>'
            f'<polygon points="{x + s},{y + d} {x + s + d},{y} {x + s + d},{y + s} {x + s},{y + s + d}" fill="#e0b400" stroke="{INK}" stroke-width="2" data-cell="0"/>'
            f'<rect x="{x}" y="{y + d}" width="{s}" height="{s}" fill="{YEL}" stroke="{INK}" stroke-width="2" data-cell="0"/>')


CUBE_POS = [(0, 0), (130, 30), (250, 0), (370, 25), (60, 110), (190, 125), (320, 115), (440, 105), (10, 200), (140, 210)]


def cubes(n, s=56):
    """n yellow cubes, scattered (but not touching)."""
    pos = CUBE_POS[:n]
    b = "".join(_cube(10 + x, 10 + y, s) for x, y in pos)
    return svg._svg(30 + max(x for x, _ in pos) + s * 1.32, 30 + max(y for _, y in pos) + s * 1.32, b)
