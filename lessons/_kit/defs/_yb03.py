"""Shared helpers for year batch yb03 (G1 doubling and halving; G2 W11 support blocks: hundreds, represent numbers
to 1,000, hundreds tens and ones, arrays, multiples of 5 and 10, multiply by 3 and 4, 2-digit x 1-digit with exchange,
subtract fractions). Not a lesson (leading underscore keeps it from auto-loading)."""
import svg
from lessons import BOX, SBOX

_F = 'font-family="Andika, sans-serif"'
RED, YEL, BLUE, GRN, TEAL, ORG = "#e04a3a", "#f2c300", "#2f86d6", "#3a9a4a", "#1f8a8a", "#f08a24"
PV_COL = {"h": "#3f9b3a", "t": "#f2b705", "o": "#e04a3a"}
PV_HEAD = {"h": "#d6ecd0", "t": "#fdeebd", "o": "#f8cfca"}


SP = "&nbsp;" * 6


def _w(s):
    """mark a picture students write into (the sheet gives it more room)."""
    return s if 'data-write' in s[:160] else s.replace('<svg ', '<svg data-write="1" ', 1)


def eq(text):
    """one big frame line: {B} = answer box, {S} = small box."""
    return f'<p class="frame">{text.replace("{B}", BOX).replace("{S}", SBOX).replace("{SP}", SP)}</p>'


def eqs(*texts):
    return "".join(eq(t) for t in texts)


def calc(expr):
    """a bare calculation (option A grid cell: no answer box, the answer is written on the grid)."""
    return f'<p class="big">{expr} =</p>'


def picks(*words):
    return '<p class="choices">' + "".join(f'<span class="ch">{w}</span>' for w in words) + '</p>'


def vis(pic):
    return f'<div class="vis">{pic}</div>'


def W(q, a, slide, strand, when, calc=False):
    """one spaced warm-up box."""
    return dict(q=q, a=a, slide=slide, strand=strand, when=when, calc=calc)


def counter(cx, cy, r, kind):
    """a place value counter: 100 green, 10 yellow, 1 red, with its value written on it."""
    v = {"h": "100", "t": "10", "o": "1"}[kind]
    fs = r * (0.78 if kind == "h" else 0.95)
    tc = "#222" if kind == "t" else "white"
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{PV_COL[kind]}" stroke="#222" stroke-width="1.6"/>'
            f'<text x="{cx}" y="{cy+fs*0.35:.1f}" {_F} font-weight="700" font-size="{fs:.1f}" fill="{tc}" text-anchor="middle">{v}</text>')


def pv3(h, t, o, cw=150, r=17, mode="counters", heads=("Hundreds", "Tens", "Ones"), blank=False, kinds=("h", "t", "o")):
    """place value chart Hundreds | Tens | Ones with labeled counters (2 columns of up to 5 in each place).
    mode 'digits' writes the digits instead; blank=True leaves it empty to draw in."""
    hh = 36
    per = 5
    bh = 9 + per * (2 * r + 5) if mode == "counters" else 70
    body = ""
    for i, (k, n) in enumerate((("h", h), ("t", t), ("o", o))):
        kc = kinds[i]
        x = 2 + i * cw
        body += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{PV_HEAD[k]}" stroke="#222" stroke-width="1.8"/>'
                 f'<text x="{x+cw/2}" y="{2+hh/2+7}" {_F} font-size="20" font-weight="700" text-anchor="middle">{heads[i]}</text>'
                 f'<rect x="{x}" y="{2+hh}" width="{cw}" height="{bh}" fill="white" stroke="#222" stroke-width="1.8"/>')
        if blank:
            continue
        if mode == "counters":
            ncol = (n + per - 1) // per
            d = 2 * r + 5
            x0 = x + cw / 2 - (ncol - 1) * d / 2
            for j in range(n):
                body += counter(x0 + (j // per) * d, 2 + hh + 7 + r + (j % per) * d, r, kc)
        else:
            body += f'<text x="{x+cw/2}" y="{2+hh+bh/2+15}" {_F} font-weight="700" font-size="42" text-anchor="middle">{n}</text>'
    s = svg._svg(4 + 3 * cw, 4 + hh + bh, body)
    return _w(s) if blank else s


def counters_loose(items, r=19, cols=7, seed=1):
    """place value counters in a loose jumble. items: string of h/t/o, e.g. 'hhtttoo'."""
    import random
    it = list(items)
    random.Random(seed).shuffle(it)
    d = 2 * r + 12
    body = ""
    for i, k in enumerate(it):
        cx = 6 + r + (i % cols) * d + (r * 0.7 if (i // cols) % 2 else 0)
        cy = 6 + r + (i // cols) * (2 * r + 10) + (7 if i % 2 else 0)
        body += counter(cx, cy, r, k)
    rows = (len(it) + cols - 1) // cols
    ncols = min(len(it), cols)
    return svg._svg(12 + 2 * r + (ncols - 1) * d + r * 0.7, 20 + rows * (2 * r + 10), body)


def boxes(n, label="100", what="", w=74, h=58, per_row=5, gap=12, color="#fde2a7"):
    """n labeled boxes (a box of 100 pencils, a bag of 10 ...): a rectangle with the amount on it."""
    body = ""
    for i in range(n):
        x = 4 + (i % per_row) * (w + gap); y = 4 + (i // per_row) * (h + gap)
        body += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{color}" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+w/2}" y="{y+h/2+(2 if what else 9)}" {_F} font-size="24" font-weight="700" text-anchor="middle">{label}</text>')
        if what:
            body += f'<text x="{x+w/2}" y="{y+h-8}" {_F} font-size="13" text-anchor="middle">{what}</text>'
    rows = (n + per_row - 1) // per_row
    cols = min(n, per_row)
    return svg._svg(8 + cols * w + (cols - 1) * gap, 8 + rows * h + (rows - 1) * gap, body)


def mixed_boxes(groups, per_row=8, gap=10):
    """several kinds of labeled boxes in one picture: groups = [(n, label, w, h, color), ...], each kind on its own row."""
    rows = []
    for n, label, w, h, color in groups:
        if n:
            rows.append(boxes(n, label, w=w, h=h, per_row=per_row, gap=gap, color=color))
    return svg.stack(*rows, gap=12)


def flats(n, s=7, per_row=5, gap=10):
    """n hundred flats in rows."""
    body = ""
    for i in range(n):
        x = 4 + (i % per_row) * (10 * s + gap); y = 4 + (i // per_row) * (10 * s + gap)
        body += svg._flat(x, y, s)
    rows = (n + per_row - 1) // per_row; cols = min(n, per_row)
    return svg._svg(8 + cols * 10 * s + (cols - 1) * gap, 8 + rows * 10 * s + (rows - 1) * gap, body)


def rods(n, s=7, gap=5):
    """n ten rods in a row."""
    body = "".join(svg._rod(4 + i * (s + gap), 4, s) for i in range(n))
    return svg._svg(8 + n * s + (n - 1) * gap, 8 + 10 * s, body)


def ntrack(cells, w=78, h=52, fs=24):
    """a big number track; '' = a blank to write in."""
    body = ""
    for i, c in enumerate(cells):
        x = 2 + i * w
        body += f'<rect x="{x}" y="2" width="{w}" height="{h}" fill="white" stroke="#222" stroke-width="2.2"/>'
        if c:
            body += f'<text x="{x+w/2}" y="{2+h/2+fs*.36}" {_F} font-size="{fs}" text-anchor="middle">{c}</text>'
    s = svg._svg(4 + len(cells) * w, h + 4, body)
    return _w(s) if "" in cells else s


def to_chart(rows_, t, o, r=14, cw_t=None, cw_o=None, total=False):
    """a Tens | Ones chart with `rows_` equal rows, each row t ten counters and o one counters
    (a 2-digit number times rows_). Used for 2-digit x 1-digit multiplication."""
    d = 2 * r + 4
    cw_t = cw_t or max(150, t * d + 20)
    cw_o = cw_o or max(150, o * d + 20)
    hh, rh = 34, 2 * r + 10
    body = (f'<rect x="2" y="2" width="{cw_t}" height="{hh}" fill="{PV_HEAD["t"]}" stroke="#222" stroke-width="1.8"/>'
            f'<text x="{2+cw_t/2}" y="{2+hh/2+7}" {_F} font-size="20" font-weight="700" text-anchor="middle">Tens</text>'
            f'<rect x="{2+cw_t}" y="2" width="{cw_o}" height="{hh}" fill="{PV_HEAD["o"]}" stroke="#222" stroke-width="1.8"/>'
            f'<text x="{2+cw_t+cw_o/2}" y="{2+hh/2+7}" {_F} font-size="20" font-weight="700" text-anchor="middle">Ones</text>')
    for i in range(rows_):
        y = 2 + hh + i * rh
        body += (f'<rect x="2" y="{y}" width="{cw_t}" height="{rh}" fill="white" stroke="#222" stroke-width="1.6"/>'
                 f'<rect x="{2+cw_t}" y="{y}" width="{cw_o}" height="{rh}" fill="white" stroke="#222" stroke-width="1.6"/>')
        for j in range(t):
            body += counter(2 + 12 + r + j * d, y + rh / 2, r, "t")
        for j in range(o):
            body += counter(2 + cw_t + 12 + r + j * d, y + rh / 2, r, "o")
    return svg._svg(4 + cw_t + cw_o, 4 + hh + rows_ * rh, body)


def jars(n, label, w=70, h=80, gap=14, per_row=6):
    """n jars, each with the same number on its label (equal groups of a 2-digit number)."""
    body = ""
    for i in range(n):
        x = 4 + (i % per_row) * (w + gap); y = 4 + (i // per_row) * (h + gap)
        body += (f'<rect x="{x+8}" y="{y}" width="{w-16}" height="12" rx="3" fill="#9aa3ad" stroke="#222" stroke-width="1.6"/>'
                 f'<rect x="{x}" y="{y+10}" width="{w}" height="{h-10}" rx="12" fill="#e7f3fb" stroke="#222" stroke-width="2"/>'
                 f'<rect x="{x+8}" y="{y+30}" width="{w-16}" height="34" rx="4" fill="white" stroke="#222" stroke-width="1.4"/>'
                 f'<text x="{x+w/2}" y="{y+55}" {_F} font-size="24" font-weight="700" text-anchor="middle">{label}</text>')
    rows = (n + per_row - 1) // per_row; cols = min(n, per_row)
    return svg._svg(8 + cols * w + (cols - 1) * gap, 8 + rows * h + (rows - 1) * gap, body)


def split_tree(top, left, right, w=240, fs=28):
    """a break-apart tree: top number splits into two parts (None = a box to write in)."""
    def node(x, y, v):
        if v is None:
            return f'<rect x="{x-34}" y="{y-24}" width="68" height="48" rx="6" fill="white" stroke="#222" stroke-width="2.2"/>'
        return f'<text x="{x}" y="{y+fs*.36}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{v}</text>'
    cx = w / 2
    body = (f'<line x1="{cx}" y1="44" x2="{cx-70}" y2="96" stroke="#222" stroke-width="2.2"/>'
            f'<line x1="{cx}" y1="44" x2="{cx+70}" y2="96" stroke="#222" stroke-width="2.2"/>'
            + node(cx, 26, top) + node(cx - 80, 122, left) + node(cx + 80, 122, right))
    s = svg._svg(w, 152, body)
    return _w(s) if None in (top, left, right) else s


def shown(s):
    """a picture students only look at (ten frames, charts): its white cells are not write-in cells, so the sheet
    sizes it as a picture, not by the number space."""
    return s.replace('fill="white"', 'fill="#fefefe"')


def poly(n, r=46):
    """a regular polygon with n sides (plain outline)."""
    import math
    pts = " ".join(f"{60 + r * math.sin(2 * math.pi * k / n):.1f},{58 - r * math.cos(2 * math.pi * k / n):.1f}" for k in range(n))
    return svg._svg(120, 112, f'<polygon points="{pts}" fill="#eaf3fb" stroke="#222" stroke-width="4"/>')


def add_note(g, intro=None, why=None, tools=None):
    """Upgrade an existing Guide D note (HTML from lessons._gd): put the student-facing Introduce line first (after the
    Tools row), add a Tools row, and add a 'why' sentence to the Teaching point (conceptual understanding)."""
    import json as _j, html as _h
    top = ""
    if g.startswith('<div class="gtools"'):
        k = g.index('></div>') + len('></div>')
        top, g = g[:k], g[k:]
    elif tools:
        top = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>'
    if why:
        h = '<h4>Teaching point</h4><p>'
        if h in g:
            i = g.index(h) + len(h); j = g.index('</p>', i)
            g = g[:j].rstrip() + ' ' + why + g[j:]
        else:
            g = f'{h}{why}</p>' + g
    if intro and '<h4>Introduce</h4>' not in g:
        g = f'<h4>Introduce</h4><p>{intro}</p>' + g
    return top + g


def upgrade(L, notes):
    """notes = {"prereq": [(intro, why, tools), ...], "ido": [...], ...}: apply add_note to every problem's guide."""
    for k, rows in notes.items():
        for p, row in zip(L[k], rows):
            intro, why, tools = (list(row) + [None, None])[:3]
            p["guide"] = add_note(p["guide"], intro, why, tools)
