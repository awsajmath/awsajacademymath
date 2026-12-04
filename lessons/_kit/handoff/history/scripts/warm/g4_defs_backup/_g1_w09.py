"""Shared drawings for the G1 W09 lessons (WRM Y2 Autumn Block 2 Steps 4, 8, 9: Bonds to 100 (tens),
Add to the next 10, Add across a 10; and the custom CCSS lesson Count on to 120).
Not a lesson (name starts with _). Big, organised pictures for SPED/ELL: a 100-bead rekenrek, two groups of tens rods,
a shaded hundred square."""
import svg
from lessons import BOX, SBOX
from defs._k_w09 import ROD, RED, HEAD, _F, _w  # noqa: F401

GRN = "#3f9b3a"
BLUE = "#1f5fbf"


def rek(a, r=9, gap=3):
    """a 100-bead rekenrek: 10 rows of 10. The first `a` rows are red (pushed left), the rest white (pushed right)."""
    d = 2 * r + gap
    W = 14 * d + 28
    body = f'<rect x="2" y="2" width="{W-4}" height="{10*d+14}" rx="8" fill="#f4efe6" stroke="#7a5a2a" stroke-width="3"/>'
    for row in range(10):
        y = 9 + row * d + r
        body += f'<line x1="6" y1="{y}" x2="{W-6}" y2="{y}" stroke="#999" stroke-width="1.5"/>'
        red = row < a
        x0 = 14 if red else W - 14 - 10 * d
        for i in range(10):
            body += f'<circle cx="{x0+i*d+r}" cy="{y}" r="{r}" fill="{RED if red else "white"}" stroke="#222" stroke-width="1.4"/>'
    return svg._svg(W, 10 * d + 18, body)


def _rods(x, y, n, s, col):
    out = ""
    for k in range(n):
        yy = y + k * (s + 5)
        out += f'<rect x="{x}" y="{yy}" width="{10*s}" height="{s}" fill="{col}" stroke="#222" stroke-width="1.3"/>'
        out += "".join(f'<line x1="{x+i*s}" y1="{yy}" x2="{x+i*s}" y2="{yy+s}" stroke="#555" stroke-width="0.6"/>' for i in range(1, 10))
    return out


def tens2(a, b, s=12):
    """a tens rods (yellow) + b tens rods (green), side by side with a plus sign."""
    w = 10 * s
    h = max(a, b) * (s + 5)
    body = _rods(4, 4, a, s, ROD)
    body += f'<text x="{4+w+22}" y="{4+h/2+12}" {_F} font-size="34" font-weight="700" text-anchor="middle">+</text>'
    body += _rods(4 + w + 44, 4, b, s, "#8fd18a")
    return svg._svg(8 + 2 * w + 44, h + 4, body)


def hsq(shade, cell=22):
    """a blank hundred square (10 x 10); the first `shade` rows shaded yellow."""
    body = ""
    for i in range(100):
        c, r = i % 10, i // 10
        fill = "#ffe680" if r < shade else "white"
        body += f'<rect x="{4+c*cell}" y="{4+r*cell}" width="{cell}" height="{cell}" fill="{fill}" stroke="#555" stroke-width="1"/>'
    return svg._svg(8 + 10 * cell, 8 + 10 * cell, body)


def pw_split(whole, a=None, b=None, r=30):
    """part-whole for splitting the number we add: whole on top, two parts (None = blank)."""
    return svg.part_whole(whole, [a, b], r=r)
