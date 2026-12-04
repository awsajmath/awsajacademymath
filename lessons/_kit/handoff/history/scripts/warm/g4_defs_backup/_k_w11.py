"""Shared drawings and frames for the Kindergarten W11 lessons (WRM Y1 Aut B2 Steps 3 to 6):
write number sentences, fact families, number bonds within 10, systematic number bonds.
Not a lesson (name starts with _). Big, simple pictures for SPED/ELL Kindergarten."""
import svg
from lessons import BOX, SBOX
from defs._k_addition import RED, YEL, GRN, BLU, tf2, pw, tower, add_sent, TF  # noqa: F401

_F = 'font-family="Andika, sans-serif"'
DOT = "#1fa3dc"


def _w(s):
    return s.replace('<svg ', '<svg data-write="1" ', 1)


def crow(a, b=0, empty=0, r=20, gap=48, write=False, split=False):
    """a row of big counters: a red, then b yellow, then `empty` white circles (to colour).
    split=True leaves a gap between the red and the yellow part."""
    body, x = "", 4 + r
    for i in range(a + b + empty):
        col = RED if i < a else (YEL if i < a + b else "white")
        if split and i == a and a and b:
            x += gap * 0.6
        body += f'<circle cx="{x}" cy="{4+r}" r="{r}" fill="{col}" stroke="#222" stroke-width="2.2"/>'
        x += gap
    s = svg._svg(x - gap + r + 4, 2 * r + 8, body)
    return _w(s) if write else s


def dots_split(a, b, r=22, gap=54):
    """'What numbers can you see?': two clusters of blue dots, each in a dashed box."""
    def cluster(n, x0):
        cols = min(n, 3)
        rows = (n + cols - 1) // cols
        out = ""
        for i in range(n):
            out += f'<circle cx="{x0 + (i % cols) * gap + r + 10}" cy="{(i // cols) * gap + r + 14}" r="{r}" fill="{DOT}" stroke="#135" stroke-width="1.5"/>'
        w, h = (cols - 1) * gap + 2 * r + 20, (rows - 1) * gap + 2 * r + 28
        out += f'<rect x="{x0}" y="4" width="{w}" height="{h-8}" rx="12" fill="none" stroke="{RED}" stroke-width="2.5" stroke-dasharray="7 5"/>'
        return out, w, h
    c1, w1, h1 = cluster(a, 4)
    c2, w2, h2 = cluster(b, 4 + w1 + 30)
    return svg._svg(8 + w1 + 30 + w2, max(h1, h2), c1 + c2)


def pwc(whole, a, b, r=56, show_whole=True):
    """part-whole model with counters drawn in the part circles (a red, b yellow).
    The whole circle shows `whole` (None = empty to write in)."""
    gap = 34
    W = 4 * r + gap + 8
    wx, wy, py = W / 2, 4 + r * 0.75, 4 + r * 0.75 + 2.35 * r
    xs = [4 + r, 4 + 3 * r + gap]
    body = "".join(f'<line x1="{wx}" y1="{wy}" x2="{x}" y2="{py}" stroke="#222" stroke-width="2.5"/>' for x in xs)
    body += f'<circle cx="{wx}" cy="{wy}" r="{r*0.72}" fill="#fff8e1" stroke="#222" stroke-width="2.5"/>'
    if show_whole and whole is not None:
        body += f'<text x="{wx}" y="{wy+14}" {_F} font-size="40" text-anchor="middle">{whole}</text>'
    for x, n, col in ((xs[0], a, RED), (xs[1], b, YEL)):
        body += f'<circle cx="{x}" cy="{py}" r="{r}" fill="white" stroke="#222" stroke-width="2.5"/>'
        cr, g = r * 0.25, r * 0.56
        rows = [n] if n <= 3 else [(n + 1) // 2, n // 2]
        for ri, k in enumerate(rows):
            for j in range(k):
                cx = x + (j - (k - 1) / 2) * g
                cy = py + (ri - (len(rows) - 1) / 2) * g
                body += f'<circle cx="{cx}" cy="{cy}" r="{cr}" fill="{col}" stroke="#222" stroke-width="1.5"/>'
    return _w(svg._svg(W, py + r + 4, body))


def bar(whole, a, b, w=320, h=60):
    """bar model: whole on top, 2 parts below (widths in proportion). None = blank to write in."""
    tot = (a if isinstance(a, int) else 1) + (b if isinstance(b, int) else 1)
    wa = w * (a if isinstance(a, int) else 1) / tot if tot else w / 2
    wa = min(max(wa, 70), w - 70)
    def cell(x, y, ww, v, fill):
        t = f'<text x="{x+ww/2}" y="{y+h/2+13}" {_F} font-size="36" text-anchor="middle">{v}</text>' if v is not None else ""
        return f'<rect x="{x}" y="{y}" width="{ww}" height="{h}" fill="{fill}" stroke="#222" stroke-width="2.5"/>' + t
    body = cell(4, 4, w, whole, "#dbe7f5") + cell(4, 4 + h, wa, a, "#fde2e2") + cell(4 + wa, 4 + h, w - wa, b, "#fff6cc")
    return _w(svg._svg(w + 8, 2 * h + 8, body))


def ladder(n, given=None, colour=False, r=17, gap=42, rows=None, cols=1, start=0):
    """all the bonds to n in order (n+0, n-1+1, ... 0+n): one row of n counters per bond,
    red then yellow (one more counter turned over each row), and its number sentence.
    The first `given` rows show the sentence, the rest show boxes. colour=True: empty circles to colour."""
    rows = n + 1 if rows is None else rows
    given = rows if given is None else given
    rh, bw = 2 * r + 16, 40
    cx0 = 6
    sx = cx0 + n * gap + 24
    W = sx + 3 * bw + 2 * 30 + 8
    body = ""
    per = (rows + cols - 1) // cols
    for i in range(rows):
        y = 4 + (i % per) * rh
        ox = (i // per) * (W + 30)
        red = n - i - start
        for j in range(n):
            col = "white" if colour else (RED if j < red else YEL)
            body += f'<circle cx="{ox + cx0 + r + j*gap}" cy="{y + rh/2}" r="{r}" fill="{col}" stroke="#222" stroke-width="2"/>'
        cy = y + rh / 2
        if i < given and not colour:
            vals = [str(red), str(i + start), str(n)]
        else:
            vals = [None, None, None]
        xs = [ox + sx, ox + sx + bw + 30, ox + sx + 2 * (bw + 30)]
        for k, (x, v) in enumerate(zip(xs, vals)):
            if v is None:
                body += f'<rect x="{x}" y="{cy-bw/2}" width="{bw}" height="{bw}" fill="white" stroke="#222" stroke-width="2"/>'
            else:
                body += f'<text x="{x+bw/2}" y="{cy+11}" {_F} font-size="32" text-anchor="middle">{v}</text>'
            if k < 2:
                body += f'<text x="{x+bw+15}" y="{cy+11}" {_F} font-size="32" text-anchor="middle">{"+" if k == 0 else "="}</text>'
    if cols > 1:
        body += f'<line x1="{W+15}" y1="4" x2="{W+15}" y2="{per*rh}" stroke="#bbb" stroke-width="2" stroke-dasharray="6 5"/>'
    return _w(svg._svg(cols * W + (cols - 1) * 30, per * rh + 8, body))


def sums_grid(items, cols=3, w=118, h=62):
    """a grid of number sentences (like the WRM 'colour the bonds' grid)."""
    body = ""
    for i, t in enumerate(items):
        x, y = 4 + (i % cols) * w, 4 + (i // cols) * h
        body += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="white" stroke="#222" stroke-width="2"/>' +
                 (f'<text x="{x+w/2}" y="{y+h/2+12}" {_F} font-size="32" text-anchor="middle">{t}</text>' if t else
                  f'<text x="{x+w/2}" y="{y+h/2+13}" {_F} font-size="36" font-weight="bold" text-anchor="middle" fill="{RED}">?</text>'))
    rows = (len(items) + cols - 1) // cols
    return _w(svg._svg(cols * w + 8, rows * h + 8, body))


def cards(*digits):
    return svg.digit_cards(digits, w=60, h=76)


def whole_sent(w=None, a=None, b=None):
    """___ = ___ + ___ (whole first)."""
    f = lambda v: BOX if v is None else str(v)
    return f'<p class="frame">{f(w)} = {f(a)} + {f(b)}</p>'


def two_sents(make=None, n=2):
    """n lines of ___ + ___ = ___ (or = make)."""
    return add_sent(None, None, make) * n


def fam4():
    """the 4 addition facts of a fact family: 2 part-first, 2 whole-first."""
    return add_sent() + add_sent() + whole_sent() + whole_sent()
