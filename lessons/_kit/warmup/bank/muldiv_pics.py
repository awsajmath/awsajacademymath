"""Drawings for the Multiplication and Division bank (bank/muldiv.py). Our own SVG code, in the lessons' plain style
(dark outline, flat colors, Andika labels at 20 px or more). Every counted thing carries a data attribute, so
muldiv.solve() can count what the picture really shows:
    data-grp   one equal group (a plate or a box); the objects inside it follow until the next data-grp
    data-obj   one object (counter, apple, cookie, date, cube, shirt ...); data-obj="ten" is a ten rod
    data-plate an empty plate to share onto;  data-jump one jump on a number line;  data-part one bar part
Sizes: each drawing is about 300 to 520 units wide, with an aspect ratio near the cards' (about 1.4 to 3 wide to 1).
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import pictures  # noqa: E402
import svg  # noqa: E402

F = 'font-family="Andika, sans-serif"'
INK = '#222'
RED, YEL, BLU, GRN = '#d62828', '#f2c300', '#2f6fd1', '#3f9a4a'
PLATE = '#eef3fa'
COLORS = {'red': '#d62828', 'blue': '#2f6fd1', 'green': '#3f9a4a', 'yellow': '#f2c300', 'purple': '#8e5bc5',
          'orange': '#ef8a1d', 'pink': '#f28cb8', 'gray': '#9a9a9a', 'black': '#333333', 'white': '#ffffff'}


def _svg(w, h, body):
    return svg._svg(round(w), round(h), body)


def text(x, y, t, fs=22, w='700', anchor='middle', fill=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


# ---------------------------------------------------------------- objects (each about s wide, centered on cx, cy)
def _apple(cx, cy, s):
    r = s * .4
    return (f'<path d="M{cx:.1f},{cy - r * .55:.1f} C{cx - r * 1.5:.1f},{cy - r * 1.3:.1f} {cx - r * 1.35:.1f},{cy + r * 1.25:.1f} {cx:.1f},{cy + r * .95:.1f}'
            f' C{cx + r * 1.35:.1f},{cy + r * 1.25:.1f} {cx + r * 1.5:.1f},{cy - r * 1.3:.1f} {cx:.1f},{cy - r * .55:.1f} Z" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>'
            f'<path d="M{cx:.1f},{cy - r * .5:.1f} q{r * .05:.1f},{-r * .45:.1f} {r * .3:.1f},{-r * .7:.1f}" fill="none" stroke="#6b3e1d" stroke-width="2.2" stroke-linecap="round"/>'
            f'<ellipse cx="{cx + r * .55:.1f}" cy="{cy - r * .95:.1f}" rx="{r * .38:.1f}" ry="{r * .18:.1f}" transform="rotate(-25 {cx + r * .55:.1f} {cy - r * .95:.1f})" fill="{GRN}" stroke="{INK}" stroke-width="1.2"/>')


def _cookie(cx, cy, s):
    r = s * .42
    chips = ''.join(f'<circle cx="{cx + dx * r:.1f}" cy="{cy + dy * r:.1f}" r="{r * .12:.1f}" fill="#5a2d14"/>'
                    for dx, dy in ((-.4, -.3), (.35, -.4), (.1, .1), (-.3, .45), (.45, .35)))
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#e3a957" stroke="{INK}" stroke-width="1.6"/>' + chips


def _counter(cx, cy, s, col=RED):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{s * .4:.1f}" fill="{col}" stroke="{INK}" stroke-width="1.6"/>'


def _star(cx, cy, s):
    R, r = s * .48, s * .2
    pts = ' '.join(f'{cx + (R if i % 2 == 0 else r) * math.cos(math.radians(-90 + 36 * i)):.1f},'
                   f'{cy + (R if i % 2 == 0 else r) * math.sin(math.radians(-90 + 36 * i)):.1f}' for i in range(10))
    return f'<polygon points="{pts}" fill="{YEL}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'


def obj(kind, cx, cy, s, col=None):
    if kind == 'apple': b = _apple(cx, cy, s)
    elif kind == 'cookie': b = _cookie(cx, cy, s)
    elif kind == 'star': b = _star(cx, cy, s)
    elif kind == 'date': b = pictures.draw('date', cx, cy, s * .95) or _counter(cx, cy, s, '#8a4a1e')
    else: b = _counter(cx, cy, s, col or RED)
    return f'<g data-obj="{kind}">{b}</g>'


NOUN = {'counter': ('counter', 'counters'), 'apple': ('apple', 'apples'), 'cookie': ('cookie', 'cookies'),
        'star': ('star', 'stars'), 'date': ('date', 'dates')}
COLS = {1: 1, 2: 2, 3: 3, 4: 2, 5: 3, 6: 3, 7: 4, 8: 4, 9: 3, 10: 5, 11: 4, 12: 4}


def best_cols(k, cw, ch, gap, target=1.3):
    """the number of groups per row that makes k groups (each cw by ch) closest to the cards' shape (target wide to 1 high)."""
    def asp(c):
        r = math.ceil(k / c)
        return (c * cw + (c - 1) * gap) / (r * ch + (r - 1) * gap)
    return min(range(1, k + 1), key=lambda c: (abs(math.log(asp(c) / target)), -c))


def grid_of(n):
    c = COLS.get(n, math.ceil(math.sqrt(n)))
    return c, math.ceil(n / c)


# ---------------------------------------------------------------- equal groups
def groups(sizes, kind='counter', s=38, per_row=None, cell=None, frame=False):
    """Groups of objects, each on its own plate (an oval), all plates the same size. sizes: the count on each plate
    (unequal sizes for "equal or not?"). cell = (cols, rows) of the objects inside a plate (default: the biggest)."""
    k = len(sizes)
    cols, rows = cell or grid_of(max(max(sizes), 1))
    p = s * 1.12
    gw, gh = cols * p, rows * p
    rx, ry = gw / 2 * 1.38 + 8, gh / 2 * 1.38 + 8
    gap = 14
    per_row = per_row or best_cols(k, 2 * rx, 2 * ry, gap)
    nrows = math.ceil(k / per_row)
    W = per_row * 2 * rx + (per_row - 1) * gap + 8
    H = nrows * 2 * ry + (nrows - 1) * gap + 8
    b = ''
    for i, n in enumerate(sizes):
        r_, c_ = divmod(i, per_row)
        in_row = min(per_row, k - r_ * per_row)
        x0 = 4 + (per_row - in_row) * (rx + gap / 2)
        cx, cy = x0 + rx + c_ * (2 * rx + gap), 4 + ry + r_ * (2 * ry + gap)
        b += f'<g data-grp="{i}"><ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{PLATE}" stroke="{INK}" stroke-width="2.2"/>'
        oc, orow = grid_of(n) if n else (1, 1)
        oc, orow = min(oc, cols), math.ceil(n / min(oc, cols)) if n else 0
        for j in range(n):
            rr, cc = divmod(j, oc)
            in_r = min(oc, n - rr * oc)
            ox = cx - (in_r - 1) * p / 2 + cc * p
            oy = cy - (orow - 1) * p / 2 + rr * p
            b += obj(kind, ox, oy, s)
        b += '</g>'
    if frame:                                   # one choice of several: a box round it, so the choices read apart
        W, H = W + 16, H + 16
        b = (f'<rect x="2" y="2" width="{W - 4:.1f}" height="{H - 4:.1f}" rx="14" fill="none" stroke="#8a8a8a" stroke-width="2.5" stroke-dasharray="8 5"/>'
             f'<g transform="translate(8,8)">{b}</g>')
    return _svg(W, H, b)


def array(r, c, s=40, col=BLU):
    """An array of counters: r rows of c."""
    p = s * 1.18
    b = ''.join(f'<g data-obj="counter" data-row="{i}">{_counter(8 + p / 2 + j * p, 8 + p / 2 + i * p, s, col)}</g>'
                for i in range(r) for j in range(c))
    return _svg(16 + c * p, 16 + r * p, b)


def rows_of(n, d, s=40, col=RED):
    """n counters in rows of d (the last row may be short): groups of d and what is left over."""
    p = s * 1.18
    rows = math.ceil(n / d)
    b = ''.join(f'<g data-obj="counter">{_counter(8 + p / 2 + (i % d) * p, 8 + p / 2 + (i // d) * p, s, col)}</g>' for i in range(n))
    return _svg(16 + d * p, 16 + rows * p, b)


def loose(n, s=38, per_row=None, col=RED, y0=0):
    """n counters in 1 or 2 even rows (no grouping shown). Returns (body, width, height)."""
    per_row = per_row or (n if n <= 8 else math.ceil(n / 2))
    p = s * 1.2
    rows = math.ceil(n / per_row)
    b = ''.join(f'<g data-obj="counter">{_counter(8 + p / 2 + (i % per_row) * p, y0 + 8 + p / 2 + (i // per_row) * p, s, col)}</g>' for i in range(n))
    return b, 16 + per_row * p, 16 + rows * p


def share(n, k, s=40):
    """n counters (in rows of 5) to share onto k empty plates (round, drawn under them)."""
    b, w, h = loose(n, s, per_row=min(n, 5))
    pd, gap = 70, 14
    W = max(w, k * pd + (k - 1) * gap + 16)
    b = f'<g transform="translate({(W - w) / 2:.1f},0)">{b}</g>'
    x0 = (W - (k * pd + (k - 1) * gap)) / 2
    y = h + 14
    for i in range(k):
        b += f'<circle data-plate="{i}" cx="{x0 + pd / 2 + i * (pd + gap):.1f}" cy="{y + pd / 2:.1f}" r="{pd / 2:.1f}" fill="{PLATE}" stroke="{INK}" stroke-width="2.4"/>'
    return _svg(W, y + pd + 6, b)


def pairs(n, s=40, two_colors=False):
    """n cubes in pairs: 2 rows, a pair is a column; an odd cube sits alone at the end of the top row.
    two_colors: the bottom row another color (a double: n/2 and n/2 more)."""
    cols = math.ceil(n / 2)
    p = s + 4
    b = ''
    for i in range(n):
        c, r = (i // 2, i % 2)
        col = (BLU if r else RED) if two_colors else RED
        b += f'<rect data-obj="cube" x="{6 + c * p:.1f}" y="{6 + r * p:.1f}" width="{s}" height="{s}" rx="3" fill="{col}" stroke="{INK}" stroke-width="1.8"/>'
    return _svg(12 + cols * p - 4, 12 + 2 * p - 4, b)


def double_rows(n, s=40):
    """Double n: n red counters, then n yellow counters under them (rows of 5 when n is more than 5)."""
    p = s * 1.18
    per = n if n <= 5 else math.ceil(n / 2)
    rows = math.ceil(n / per)
    b = ''
    for r, col in enumerate((RED, YEL)):
        y0 = 8 + r * (rows * p + 14)
        b += ''.join(f'<g data-obj="counter" data-row="{r}">{_counter(8 + p / 2 + (j % per) * p, y0 + p / 2 + (j // per) * p, s, col)}</g>' for j in range(n))
    return _svg(16 + per * p, 16 + 2 * rows * p + 14, b)


def frames(k, per=10, filled=None, cell=34):
    """k frames of `per` cells (10: a ten frame, 5: a five frame), all full (or `filled` counters in all)."""
    fw = 5 * cell
    fh = (2 if per == 10 else 1) * cell
    gap = 16
    per_row = best_cols(k, fw, fh, gap)
    rows = math.ceil(k / per_row)
    W, H = per_row * fw + (per_row - 1) * gap + 8, rows * fh + (rows - 1) * gap + 8
    b = ''
    left = filled if filled is not None else k * per
    for i in range(k):
        r_, c_ = divmod(i, per_row)
        x0, y0 = 4 + c_ * (fw + gap), 4 + r_ * (fh + gap)
        b += f'<g data-grp="{i}">'
        for j in range(per):
            cx, cy = x0 + (j % 5) * cell, y0 + (j // 5) * cell
            b += f'<rect x="{cx}" y="{cy}" width="{cell}" height="{cell}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            if left > 0:
                b += obj('counter', cx + cell / 2, cy + cell / 2, cell * .9)
                left -= 1
        b += '</g>'
    return _svg(W, H, b)


# ---------------------------------------------------------------- number line with equal jumps
def jumps(step, k, ticks=None, ask_end=False, fs=30):
    """A number line from 0 with `ticks` equal steps of `step` (labelled) and k jumps of `step` from 0 drawn above.
    ask_end: the label where the jumps land is '?'."""
    ticks = ticks or k
    u = min(110, 340 / ticks)
    W, x0, y = u * ticks, 26, 104
    b = f'<line x1="{x0 - 10}" y1="{y}" x2="{x0 + W + 10}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for i in range(ticks + 1):
        x = x0 + i * u
        b += f'<line x1="{x:.1f}" y1="{y - 10}" x2="{x:.1f}" y2="{y + 10}" stroke="{INK}" stroke-width="2.2"/>'
        lab = '?' if ask_end and i == k else str(i * step)
        b += text(x, y + 12 + fs, lab, fs if len(lab) < 3 or u > 40 else fs - 3, fill=RED if lab == '?' else INK)
    hgt = min(70, 30 + u * .35)
    for i in range(k):
        xa, xb = x0 + i * u, x0 + (i + 1) * u
        xm, ym = (xa + xb) / 2, y - hgt * 1.6
        b += f'<path data-jump="{i}" d="M{xa + 2:.1f},{y - 4} Q{xm:.1f},{ym:.1f} {xb - 2:.1f},{y - 4}" fill="none" stroke="{BLU}" stroke-width="3"/>'
        b += svg.arc_head(xm, ym, xb - 2, y - 4, BLU, L=11, W=6)
        if u >= 44:
            b += text(xm, y - hgt * .8 - 10, f'+{step}', 24 if u >= 60 else 20, fill=BLU)
    return _svg(W + 2 * x0, y + 22 + fs, b)


# ---------------------------------------------------------------- bar models
def bar_equal(k, part, whole, fs=24, W=440, h=60):
    """A bar of k equal parts, each labelled `part`, the whole bracket above labelled `whole` ('?' = unknown)."""
    x0, yb = 10, 58
    u = W / k
    # the bracket line stops either side of the whole label
    b = (f'<path d="M{x0},{yb - 8} v-14 H{x0 + W / 2 - 34} M{x0 + W / 2 + 34},{yb - 22} H{x0 + W} v14" fill="none" stroke="{INK}" stroke-width="2.4"/>'
         + text(x0 + W / 2, yb - 14, whole, fs + 2, fill=RED if whole == '?' else INK))
    for i in range(k):
        x = x0 + i * u
        b += (f'<rect data-part="{i}" x="{x:.1f}" y="{yb}" width="{u:.1f}" height="{h}" fill="#d6ecd0" stroke="{INK}" stroke-width="2.2"/>'
              + text(x + u / 2, yb + h / 2 + fs * .36, part, fs if u > 40 else fs - 4, fill=RED if part == '?' else INK))
    return _svg(W + 2 * x0, yb + h + 8, b)


def bar_whole(whole, parts, fs=30, W=320, h=62):
    """Part-whole bar model: the whole bar on top, the parts under it, sized by value. Labels '?' = unknown.
    parts: [(value, label)], whole: label."""
    x0 = 10
    tot = sum(v for v, _ in parts)
    b = (f'<rect x="{x0}" y="6" width="{W}" height="{h}" fill="#fff8e1" stroke="{INK}" stroke-width="2.2"/>'
         + text(x0 + W / 2, 6 + h / 2 + fs * .36, whole, fs, fill=RED if whole == '?' else INK))
    x = x0
    for i, (v, lab) in enumerate(parts):
        w = W * v / tot
        b += (f'<rect data-part="{i}" x="{x:.1f}" y="{h + 16}" width="{w:.1f}" height="{h}" fill="#d6ecd0" stroke="{INK}" stroke-width="2.2"/>'
              + text(x + w / 2, h + 16 + h / 2 + fs * .36, lab, fs, fill=RED if lab == '?' else INK))
        x += w
    return _svg(W + 2 * x0, 2 * h + 24, b)


def bar_scale(name1, name2, base, times, fs=28):
    """Times as many: name1's bar is 1 part (base); name2's bar is `times` parts of base, the total '?'."""
    x0 = 16 + .56 * fs * max(len(name1), len(name2))
    h, u = 60, min(76, 250 / times)
    b = text(x0 - 10, 8 + h / 2 + fs * .36, name1, fs, anchor='end')
    b += (f'<rect data-part="a" x="{x0}" y="8" width="{u:.1f}" height="{h}" fill="#d6ecd0" stroke="{INK}" stroke-width="2.2"/>'
          + text(x0 + u / 2, 8 + h / 2 + fs * .36, str(base), fs + 2))
    y2 = 8 + h + 22
    b += text(x0 - 10, y2 + h / 2 + fs * .36, name2, fs, anchor='end')
    for i in range(times):
        b += (f'<rect data-part="b" x="{x0 + i * u:.1f}" y="{y2}" width="{u:.1f}" height="{h}" fill="#cfe3f6" stroke="{INK}" stroke-width="2.2"/>'
              + text(x0 + i * u + u / 2, y2 + h / 2 + fs * .36, str(base), fs + 2 if u > 44 else fs - 2))
    xe = x0 + times * u
    b += (f'<path d="M{xe + 8:.1f},{y2} h10 v{h} h-10" fill="none" stroke="{INK}" stroke-width="2.4"/>'
          + text(xe + 36, y2 + h / 2 + fs * .4, '?', fs + 6, fill=RED))
    return _svg(max(xe + 60, x0 + 4 * u + 60), y2 + h + 8, b)


# ---------------------------------------------------------------- base 10
def _rod(x, y, s):
    return (f'<g data-obj="ten"><rect x="{x:.1f}" y="{y:.1f}" width="{s:.1f}" height="{10 * s:.1f}" fill="{YEL}" stroke="{INK}" stroke-width="1.8"/>'
            + ''.join(f'<line x1="{x:.1f}" y1="{y + i * s:.1f}" x2="{x + s:.1f}" y2="{y + i * s:.1f}" stroke="{INK}" stroke-width="1"/>' for i in range(1, 10))
            + '</g>')


def _one(x, y, s):
    return f'<rect data-obj="one" x="{x:.1f}" y="{y:.1f}" width="{s:.1f}" height="{s:.1f}" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>'


def b10_groups(t, o, k, s=13):
    """k boxes, each holding t tens (rods) and o ones (cubes): k groups of the 2-digit number 10t + o."""
    oc = math.ceil(o / 5) if o else 0
    bw = 14 + t * (s + 7) + (6 + oc * (s + 5) if o else 0) + 6
    bh = 10 * s + 22
    gap = 14
    per_row = best_cols(k, bw, bh, gap)
    rows = math.ceil(k / per_row)
    W, H = per_row * bw + (per_row - 1) * gap + 6, rows * bh + (rows - 1) * gap + 6
    b = ''
    for i in range(k):
        r_, c_ = divmod(i, per_row)
        x0, y0 = 3 + c_ * (bw + gap), 3 + r_ * (bh + gap)
        b += f'<g data-grp="{i}"><rect x="{x0:.1f}" y="{y0:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="10" fill="{PLATE}" stroke="{INK}" stroke-width="2.2"/>'
        x = x0 + 14
        for _ in range(t):
            b += _rod(x, y0 + 11, s); x += s + 7
        x += 6
        for j in range(o):
            cc, rr = divmod(j, 5)
            b += _one(x + cc * (s + 5), y0 + 11 + 10 * s - (rr + 1) * (s + 3) + 3, s)
        b += '</g>'
    return _svg(W, H, b)


# ---------------------------------------------------------------- part-whole (cherry) diagram
def part_whole(whole, a, b_, fs=28):
    R, r = 46, 42
    W, H = 330, 210
    cx, cy = W / 2, 8 + R
    lx, rx_, by = 8 + r + 20, W - 8 - r - 20, H - 8 - r
    out = (f'<line x1="{cx}" y1="{cy}" x2="{lx}" y2="{by}" stroke="{INK}" stroke-width="2.5"/>'
           f'<line x1="{cx}" y1="{cy}" x2="{rx_}" y2="{by}" stroke="{INK}" stroke-width="2.5"/>')
    for x, y, rad, lab, fill in ((cx, cy, R, whole, '#fff8e1'), (lx, by, r, a, '#d6ecd0'), (rx_, by, r, b_, '#d6ecd0')):
        out += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad}" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>' + text(x, y + fs * .36, lab, fs, fill=RED if lab == '?' else INK)
    return _svg(W, H, out)


# ---------------------------------------------------------------- number track (count in steps)
def track(cells, w=84, h=72, fs=36):
    b = ''
    for i, c in enumerate(cells):
        x = 3 + i * w
        b += f'<rect x="{x}" y="3" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
        if c:
            b += text(x + w / 2, 3 + h / 2 + fs * .36, c, fs if len(c) < 4 else fs - 4)
    return _svg(6 + len(cells) * w, h + 6, b)


# ---------------------------------------------------------------- outfits (how many ways)
def _shirt(cx, cy, s, col):
    h = s * .5
    pts = [(-.22, -.5), (-.5, -.32), (-.38, -.12), (-.27, -.2), (-.27, .5), (.27, .5), (.27, -.2), (.38, -.12), (.5, -.32), (.22, -.5),
           (.1, -.38), (-.1, -.38)]
    p = ' '.join(f'{cx + x * s:.1f},{cy + y * s:.1f}' for x, y in pts)
    return f'<g data-obj="shirt"><polygon points="{p}" fill="{col}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/></g>'


def _shorts(cx, cy, s, col):
    pts = [(-.36, -.36), (.36, -.36), (.44, .36), (.08, .36), (0, -.04), (-.08, .36), (-.44, .36)]
    p = ' '.join(f'{cx + x * s:.1f},{cy + y * s:.1f}' for x, y in pts)
    return (f'<g data-obj="shorts"><polygon points="{p}" fill="{col}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<line x1="{cx - .36 * s:.1f}" y1="{cy - .24 * s:.1f}" x2="{cx + .36 * s:.1f}" y2="{cy - .24 * s:.1f}" stroke="{INK}" stroke-width="1.4"/></g>')


def outfits(shirts, shorts, s=92, fs=26):
    """A row of shirts and a row of shorts (colors only, no words on the clothes), each row named on the left."""
    lw = 100
    n = max(len(shirts), len(shorts))
    p = s + 12
    W = lw + n * p + 8
    b = ''
    for r, (names, fn, lab) in enumerate(((shirts, _shirt, 'shirts'), (shorts, _shorts, 'shorts'))):
        y = 6 + r * (s + 14)
        b += text(lw - 8, y + s / 2 + fs * .36, lab, fs, anchor='end')
        for i, c in enumerate(names):
            b += fn(lw + p / 2 + i * p, y + s / 2, s, COLORS[c])
    return _svg(W, 2 * (s + 14) + 2, b)


def add_take(a, b, c, s=40):
    """a red counters, b yellow counters more, and the last c of them crossed out (given away or eaten)."""
    n = a + b
    per = n if n <= 6 else 5
    p = s * 1.2
    out = ''
    for i in range(n):
        cx, cy = 8 + p / 2 + (i % per) * p, 8 + p / 2 + (i // per) * p
        out += obj('counter', cx, cy, s, RED if i < a else YEL)
        if i >= n - c:
            d = s * .38
            out += (f'<g data-cross="{i}"><line x1="{cx - d:.1f}" y1="{cy - d:.1f}" x2="{cx + d:.1f}" y2="{cy + d:.1f}" stroke="{INK}" stroke-width="3.2"/>'
                    f'<line x1="{cx - d:.1f}" y1="{cy + d:.1f}" x2="{cx + d:.1f}" y2="{cy - d:.1f}" stroke="{INK}" stroke-width="3.2"/></g>')
    return _svg(16 + per * p, 16 + math.ceil(n / per) * p, out)


# ---------------------------------------------------------------- Grade 3 (muldiv_g3.py)
PV_COL = {1000: '#8e5bc5', 100: BLU, 10: GRN, 1: RED}


def pv_counter(cx, cy, val, s=50):
    """A place value counter: a circle labelled with its value (1, 10, 100). data-val is what solve() adds up."""
    lab = f'{val:,}'
    fs = 22 if len(lab) <= 2 else 20
    return (f'<g data-obj="pv" data-val="{val}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{s * .47:.1f}" fill="{PV_COL[val]}" stroke="{INK}" stroke-width="1.8"/>'
            + text(cx, cy + fs * .36, lab, fs, fill='#fff') + '</g>')


def pv_grid(vals, per_row=None, s=50):
    """Place value counters in rows (per_row in a row), in the order given."""
    n = len(vals)
    per_row = per_row or min(n, 5)
    p = s + 6
    b = ''.join(pv_counter(6 + p / 2 + (i % per_row) * p, 6 + p / 2 + (i // per_row) * p, v, s) for i, v in enumerate(vals))
    return _svg(12 + per_row * p, 12 + math.ceil(n / per_row) * p, b)


def pv_rows(groups, s=48):
    """One equal group per row (a box, data-grp), each a number shown as counters: hundreds, then tens, then ones.
    groups: [(h, t, o)]."""
    p = s + 5
    n = max(h + t + o for h, t, o in groups)
    W = 16 + n * p + 8
    b = ''
    for r, (h, t, o) in enumerate(groups):
        y = 8 + r * (p + 12)
        b += (f'<g data-grp="{r}"><rect x="3" y="{y - 4:.1f}" width="{W - 6:.1f}" height="{p + 8:.1f}" rx="10" fill="{PLATE}" stroke="{INK}" stroke-width="2"/>'
              + ''.join(pv_counter(12 + p / 2 + i * p, y + p / 2, v, s) for i, v in enumerate([100] * h + [10] * t + [1] * o)) + '</g>')
    return _svg(W, 8 + len(groups) * (p + 12), b)


def arrays(k, r, c, s=34, col=BLU):
    """k equal arrays side by side (each a box, data-grp): k × r × c counters."""
    p = s * 1.18
    aw, ah = c * p + 12, r * p + 12
    gap = 16
    W = k * aw + (k - 1) * gap + 6
    b = ''
    for g in range(k):
        x0 = 3 + g * (aw + gap)
        b += (f'<g data-grp="{g}"><rect x="{x0:.1f}" y="3" width="{aw:.1f}" height="{ah:.1f}" rx="8" fill="{PLATE}" stroke="{INK}" stroke-width="2"/>'
              + ''.join(obj('counter', x0 + 6 + p / 2 + j * p, 9 + p / 2 + i * p, s, col) for i in range(r) for j in range(c)) + '</g>')
    return _svg(W, ah + 6, b)


def split_array(r, c1, c2, s=34):
    """r rows: c1 blue counters, a gap, then c2 red counters in each row (one fact split into 2 easier facts)."""
    p = s * 1.18
    gap = 16
    b = ''
    for i in range(r):
        for j in range(c1 + c2):
            x = 8 + p / 2 + j * p + (gap if j >= c1 else 0)
            b += f'<g data-obj="counter" data-part="{"a" if j < c1 else "b"}">{_counter(x, 8 + p / 2 + i * p, s, BLU if j < c1 else RED)}</g>'
    return _svg(16 + (c1 + c2) * p + gap, 16 + r * p, b)


def array_cross(r, c, x, s=38, kind='counter'):
    """r rows (bags) of c, the last x crossed out (eaten, used or given away)."""
    p = s * 1.2
    out = ''
    n = r * c
    for i in range(n):
        cx, cy = 8 + p / 2 + (i % c) * p, 8 + p / 2 + (i // c) * p
        out += obj(kind, cx, cy, s, RED)
        if i >= n - x:
            d = s * .42
            out += (f'<g data-cross="{i}"><line x1="{cx - d:.1f}" y1="{cy - d:.1f}" x2="{cx + d:.1f}" y2="{cy + d:.1f}" stroke="{INK}" stroke-width="3.4"/>'
                    f'<line x1="{cx - d:.1f}" y1="{cy + d:.1f}" x2="{cx + d:.1f}" y2="{cy - d:.1f}" stroke="{INK}" stroke-width="3.4"/></g>')
    return _svg(16 + c * p, 16 + r * p, out)


def io_table(ins, outs, rule=None, fs=26):
    """An input-output table: a row In and a row Out (outs[i] None = '?'). rule: a label shown above it, or None."""
    n = len(ins)
    lw, cw, h = 74, 66, 50
    y0 = 6 + (h if rule else 0)
    W = lw + n * cw + 8
    b = ''
    if rule:
        b += (f'<rect x="{lw + 4}" y="4" width="{n * cw}" height="{h - 8}" rx="8" fill="#fff8e1" stroke="{INK}" stroke-width="2"/>'
              + text(lw + 4 + n * cw / 2, 4 + (h - 8) / 2 + fs * .36, f'Rule: {rule}', fs))
    for r, (lab, vals) in enumerate((('In', ins), ('Out', outs))):
        y = y0 + r * h
        b += f'<rect x="4" y="{y}" width="{lw}" height="{h}" fill="#e8eef8" stroke="{INK}" stroke-width="2"/>' + text(4 + lw / 2, y + h / 2 + fs * .36, lab, fs)
        for i, v in enumerate(vals):
            x = lw + 4 + i * cw
            attr = f'data-{"in" if r == 0 else "out"}="{i}:{"" if v is None else v}"'
            b += (f'<rect {attr} x="{x}" y="{y}" width="{cw}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
                  + text(x + cw / 2, y + h / 2 + fs * .36, '?' if v is None else str(v), fs, fill=RED if v is None else INK))
    return _svg(W, y0 + 2 * h + 6, b)
