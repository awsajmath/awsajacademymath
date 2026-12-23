"""Helpers for batch yb14 builder c (G1 Recognise 2D and 3D shapes; G1 Make patterns with 2D and 3D shapes).
Not a lesson (name starts with _). Rows of mixed 2D shapes and 3D solids on one baseline (pattern strips with
position numbers, a ringed repeating part and "?" boxes), lettered picture cards, a 2D / 3D sorting chart,
name cards with letter boxes, and a count table. Big, bold, uncluttered pictures for SPED / ELL students."""
import math
import random
import re
import svg
from defs._g1_shapes import _body, _bounds, _item, solid, SOLID_COL, INK, RED, _F

SOLIDS = ("cube", "cuboid", "tall", "pyramid", "tetra", "prism", "cylinder", "cone", "sphere")
BRIGHT = dict(SOLID_COL)


def W(s):
    """mark a picture students write into."""
    return s if 'data-write' in s[:160] else s.replace('<svg ', '<svg data-write="1" ', 1)


def mh(s, mm):
    """keep a picture at least mm tall on the sheet."""
    return s.replace('<svg ', f'<svg style="min-height:{mm}mm" ', 1)


def S(pts, fill="blue", s=1.0, **kw):
    """a 2D shape item: points (or 'circle'), a bright fill name or hex, a size factor s (0..1)."""
    d = dict(p=pts, fill=BRIGHT.get(fill, fill), s=s)
    d.update(kw)
    return d


def _solid_in(kind, color, x, y, size):
    """a solid fitted in a size x size box at (x, y), sitting on the bottom of the box."""
    p = solid(kind, 200, color)
    w = float(re.search(r'width="([\d.]+)"', p).group(1))
    h = float(re.search(r'height="([\d.]+)"', p).group(1))
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p)
    return (f'<svg x="{x:.1f}" y="{y:.1f}" width="{size:.1f}" height="{size:.1f}" viewBox="0 0 {w} {h}" '
            f'preserveAspectRatio="xMidYMax meet">{inner}</svg>')


def _shape_in(it, x, y, size):
    """a 2D shape (item dict) fitted in a size x size box at (x, y), scaled by it['s'], sitting on the bottom."""
    it = dict(_item(it))
    k = it.pop("s", 1.0)
    sz = size * k * 0.9
    x0, y0, x1, y1 = _bounds(it["p"])
    w, h = x1 - x0, y1 - y0
    kk = sz / max(w, h)
    hh = h * kk
    ox = x + (size - sz) / 2
    oy = y + size * 0.95 - hh - (sz - hh) / 2
    return _body(it, ox, oy, sz, 4)


def _q(x, y, size, mark="?"):
    b = (f'<rect x="{x+3:.1f}" y="{y+3:.1f}" width="{size-6:.1f}" height="{size-6:.1f}" rx="10" fill="white" '
         f'stroke="{INK}" stroke-width="3" stroke-dasharray="10 7"/>')
    if mark:
        b += f'<text x="{x+size/2:.1f}" y="{y+size/2+16:.1f}" {_F} font-size="46" font-weight="700" fill="#8a96a3" text-anchor="middle">{mark}</text>'
    return b


def item_in(it, x, y, size):
    """draw any item in a size box: a solid kind ('cube' or ('cube', 'red')), a 2D item, '?' or '' (an empty box)."""
    if it is None or it == "":
        return _q(x, y, size, "")
    if it == "?":
        return _q(x, y, size)
    if isinstance(it, str) and it in SOLIDS:
        return _solid_in(it, "blue", x, y, size)
    if isinstance(it, tuple) and isinstance(it[0], str) and it[0] in SOLIDS:
        return _solid_in(it[0], it[1], x, y, size)
    return _shape_in(it, x, y, size)


def strip(items, size=84, gap=12, nums=False, unit=None, frames=False, letters=False, boxes=False, write=None):
    """a pattern row on one baseline. nums: position numbers 1, 2, 3 ... under the items.
    unit: ring the first `unit` items (the repeating part) with a red dashed loop. frames: a thin box around each item.
    letters: a letter over each item."""
    top = 34 if letters else 8
    bot = 40 if nums else 10
    if boxes:
        bot += 76
    body = ""
    for i, it in enumerate(items):
        x = gap / 2 + i * (size + gap)
        if frames:
            body += f'<rect x="{x-4:.1f}" y="{top-4:.1f}" width="{size+8:.1f}" height="{size+8:.1f}" rx="8" fill="none" stroke="#8a96a3" stroke-width="2"/>'
        body += item_in(it, x, top, size)
        if nums:
            body += f'<text x="{x+size/2:.1f}" y="{top+size+32:.1f}" {_F} font-size="24" font-weight="700" fill="#2b5c8a" text-anchor="middle">{i+1}</text>'
        if letters:
            body += f'<text x="{x+size/2:.1f}" y="26" {_F} font-size="25" font-weight="700" text-anchor="middle">{chr(65+i)}</text>'
        if boxes:
            body += f'<rect x="{x+size/2-48:.1f}" y="{top+size+14:.1f}" width="96" height="62" rx="6" fill="white" stroke="{INK}" stroke-width="2.6"/>'
    if unit:
        x1 = gap / 2 - 8
        x2 = gap / 2 + unit * (size + gap) - gap + 8
        body += (f'<rect x="{x1:.1f}" y="{top-8:.1f}" width="{x2-x1:.1f}" height="{size+16:.1f}" rx="18" fill="none" '
                 f'stroke="{RED}" stroke-width="4" stroke-dasharray="12 8"/>')
    s = svg._svg(round(len(items) * (size + gap)), round(top + size + bot), body)
    if write is None:
        write = boxes or any(it in ("?", "", None) for it in items if isinstance(it, (str, type(None))))
    return W(s) if write else s


def cards(items, per=2, size=96, letters=True, pad=14, write=False):
    """lettered picture cards in a grid (odd one out, choose a shape)."""
    cw = size + 2 * pad
    ch = size + 2 * pad + (30 if letters else 0)
    rows = (len(items) + per - 1) // per
    body = ""
    for n, it in enumerate(items):
        c, r = n % per, n // per
        x, y = 4 + c * cw, 4 + r * ch
        body += f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw:.1f}" height="{ch:.1f}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        ty = y + (30 if letters else 0)
        if letters:
            body += f'<text x="{x+18:.1f}" y="{y+28:.1f}" {_F} font-size="24" font-weight="700">{chr(65+n)}</text>'
        body += item_in(it, x + pad, ty + pad - 4, size)
    s = svg._svg(round(per * cw + 8) if len(items) >= per else round(len(items) * cw + 8), round(rows * ch + 8), body)
    return W(s) if write else s


def tchart(left=None, right=None, heads=("2D shapes", "3D shapes"), w=230, h=150, size=62, write=None):
    """a two-column sorting chart. left / right: items drawn in each column, or None (empty to write letters in)."""
    hh = 46
    body = ""
    for n, (head, items) in enumerate(((heads[0], left), (heads[1], right))):
        x = 4 + n * w
        body += f'<rect x="{x}" y="4" width="{w}" height="{hh}" fill="#e8f0f8" stroke="{INK}" stroke-width="2.4"/>'
        body += f'<text x="{x+w/2:.1f}" y="{4+hh/2+9:.1f}" {_F} font-size="25" font-weight="700" text-anchor="middle">{head}</text>'
        body += f'<rect x="{x}" y="{4+hh}" width="{w}" height="{h}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        if items:
            per = 3 if len(items) > 4 else 2
            rows = (len(items) + per - 1) // per
            cs = size + 12
            for i, it in enumerate(items):
                c, r = i % per, i // per
                inrow = min(per, len(items) - r * per)
                ix = x + w / 2 - inrow * cs / 2 + c * cs + 6
                iy = 4 + hh + h / 2 - rows * cs / 2 + r * cs + 6
                body += item_in(it, ix, iy, size)
    s = svg._svg(2 * w + 8, hh + h + 8, body)
    if write is None:
        write = not (left or right)
    return W(s) if write else s


def name_cards(names, w=220, bh=58):
    """name cards, each with a box for a letter."""
    body = ""
    for i, t in enumerate(names):
        y = 6 + i * (bh + 14)
        body += (f'<rect x="4" y="{y}" width="{w}" height="{bh}" rx="8" fill="white" stroke="{INK}" stroke-width="2.4"/>'
                 f'<text x="{4+w/2}" y="{y+bh/2+9}" {_F} font-size="26" text-anchor="middle">{t}</text>'
                 f'<rect x="{w+22}" y="{y+1}" width="{bh+10}" height="{bh-2}" rx="6" fill="white" stroke="{INK}" stroke-width="2.6"/>')
    return W(svg._svg(w + bh + 40, 6 + (bh + 14) * len(names), body))


def scatter(items, cols=5, rows=4, cell=78, size=56, seed=4):
    """items spread over a mat (a fixed shuffle, small nudges), no overlaps."""
    rnd = random.Random(seed)
    slots = [(c, r) for r in range(rows) for c in range(cols)]
    rnd.shuffle(slots)
    body = f'<rect x="2" y="2" width="{cols*cell+4}" height="{rows*cell+4}" rx="12" fill="#fbfbf7" stroke="#b9c2cc" stroke-width="2"/>'
    for it, (c, r) in zip(items, slots):
        dx, dy = rnd.uniform(-6, 6), rnd.uniform(-6, 6)
        body += item_in(it, 4 + c * cell + (cell - size) / 2 + dx, 4 + r * cell + (cell - size) / 2 + dy, size)
    return svg._svg(cols * cell + 8, rows * cell + 8, body)


def count_rows(rows, size=46, w=150, bh=58):
    """a count table: a small picture and a name, then a box for how many."""
    body = (f'<rect x="4" y="4" width="{size+w+24}" height="44" fill="#e8f0f8" stroke="{INK}" stroke-width="2.4"/>'
            f'<text x="{4+(size+w+24)/2:.1f}" y="35" {_F} font-size="23" font-weight="700" text-anchor="middle">Shape</text>'
            f'<rect x="{size+w+28}" y="4" width="120" height="44" fill="#e8f0f8" stroke="{INK}" stroke-width="2.4"/>'
            f'<text x="{size+w+88}" y="35" {_F} font-size="23" font-weight="700" text-anchor="middle">How many</text>')
    for i, (it, name) in enumerate(rows):
        y = 48 + i * (bh + 10)
        body += f'<rect x="4" y="{y}" width="{size+w+24}" height="{bh+10}" fill="white" stroke="{INK}" stroke-width="2"/>'
        body += f'<rect x="{size+w+28}" y="{y}" width="120" height="{bh+10}" fill="white" stroke="{INK}" stroke-width="2"/>'
        body += item_in(it, 12, y + (bh + 10 - size) / 2, size)
        body += f'<text x="{size+22}" y="{y+(bh+10)/2+9:.1f}" {_F} font-size="24">{name}</text>'
        body += f'<rect x="{size+w+50}" y="{y+5}" width="76" height="{bh}" rx="6" fill="white" stroke="{INK}" stroke-width="2.6"/>'
    return W(svg._svg(size + w + 152, 48 + len(rows) * (bh + 10) + 6, body))


def speech(name, text, w=300):
    return svg.speech(name, text, w)


def rows(patterns, size=60, gap=8):
    """several pattern rows, each in a frame with a letter on the left (choose the row that shows ...)."""
    parts = [strip(p, size=size, gap=gap, write=False) for p in patterns]
    dims = [(float(re.search(r'width="([\d.]+)"', p).group(1)), float(re.search(r'height="([\d.]+)"', p).group(1))) for p in parts]
    Wd = max(w for w, _ in dims)
    body, y = "", 4
    for i, (p, (w, h)) in enumerate(zip(parts, dims)):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p)
        body += f'<rect x="4" y="{y}" width="{Wd+60}" height="{h+8}" rx="8" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        body += f'<text x="26" y="{y+h/2+13:.1f}" {_F} font-size="28" font-weight="700" text-anchor="middle">{chr(65+i)}</text>'
        body += f'<svg x="50" y="{y+4}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'
        y += h + 20
    return svg._svg(round(Wd + 68), round(y - 12), body)
