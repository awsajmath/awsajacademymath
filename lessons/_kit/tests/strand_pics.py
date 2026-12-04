"""Letters A, B, C on a lesson picture (strand tests: a choice item whose choices are letters must show the letters in the
picture, on paper and in the Google Form). Used from strand_render.RENDER through `pre`:
    pre="from tests.strand_pics import lettered, letters_left"
The lesson picture itself is unchanged: the letters are added beside or under it.
"""
import svg
from defs._pk_a import side, stack, _size, _place

INK = '#222'
_F = 'font-family="Lexend, sans-serif"'


def letter(t, w=56, h=46, fs=38):
    return svg._svg(w, h, f'<text x="{w / 2}" y="{h - 9}" {_F} font-size="{fs}" font-weight="700" fill="{INK}" '
                          f'text-anchor="middle">{t}</text>')


def lettered(*svgs, letters='ABC', gap=60):
    """lesson pictures side by side on one bottom line, a letter under each."""
    return side(*[stack(s, letter(t), gap=6) for s, t in zip(svgs, letters)], gap=gap, valign='bottom')


def letters_left(svg_, ys, letters='ABC', w=56):
    """a letter at the left of each row of a picture drawn one row under another (ys: the rows' middles)."""
    W, H = _size(svg_)
    body = ''.join(f'<text x="{w / 2 - 4}" y="{y + 13}" {_F} font-size="38" font-weight="700" fill="{INK}" '
                   f'text-anchor="middle">{t}</text>' for y, t in zip(ys, letters))
    return svg._svg(W + w, H, body + _place(svg_, w, 0))
