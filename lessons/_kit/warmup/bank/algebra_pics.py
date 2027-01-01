"""Drawings for the Algebra and Ratio bank (algebra.py). Our own SVG, drawn in the lessons' style (Andika labels,
#222 outlines, the lessons' counter colors). Every countable thing carries data-k="<kind>" so algebra.solve() can count
what the picture actually shows. Sizes: about 300 to 520 units wide, labels 20 or more, aspect about 1.5 to 3 so a
picture fills both a warm-up card (about 1.45 : 1) and a homework card (about 2.5 : 1)."""
import math
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import jump_heads  # noqa: E402

from ..items import svg

F = 'font-family="Andika, sans-serif"'
INK = '#222'
COL = {'red': '#d62828', 'blue': '#2f6fd1', 'yellow': '#f2c300', 'green': '#2e9d4a', 'orange': '#f08a24',
       'purple': '#8e5bd0', 'gray': '#9aa3ad'}
BLUE_T = '#1F4E8C'


def T(x, y, s, fs=22, w=700, anchor='middle', fill='#111'):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" text-anchor="{anchor}" fill="{fill}">{s}</text>'


def tok(kind, cx, cy, r, col, tag=''):
    """One token: circle, square, triangle, star or diamond, about 2r across."""
    d = f' data-k="{tag}"' if tag else ''
    c = COL.get(col, col)
    st = f'fill="{c}" stroke="{INK}" stroke-width="2"'
    if kind == 'circle':
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * .92:.1f}" {st}{d}/>'
    if kind == 'square':
        s = r * 1.62
        return f'<rect x="{cx - s / 2:.1f}" y="{cy - s / 2:.1f}" width="{s:.1f}" height="{s:.1f}" {st}{d}/>'
    if kind == 'triangle':
        return f'<polygon points="{cx:.1f},{cy - r:.1f} {cx + r * .98:.1f},{cy + r * .78:.1f} {cx - r * .98:.1f},{cy + r * .78:.1f}" {st}{d}/>'
    if kind == 'star':
        pts = []
        for i in range(10):
            rr = r if i % 2 == 0 else r * .45
            a = math.radians(-90 + 36 * i)
            pts.append(f'{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a) + r * .08:.1f}')
        return f'<polygon points="{" ".join(pts)}" {st}{d}/>'
    if kind == 'diamond':
        return f'<polygon points="{cx:.1f},{cy - r:.1f} {cx + r * .8:.1f},{cy:.1f} {cx:.1f},{cy + r:.1f} {cx - r * .8:.1f},{cy:.1f}" {st}{d}/>'
    raise ValueError(kind)


def cube(x, y, s, label='', tag='cube', col='#4fa3e0'):
    """A linking cube seen from the front (a square with a top and side face), label inside."""
    k = s * .22
    b = (f'<g data-k="{tag}"><polygon points="{x:.1f},{y + k:.1f} {x + k:.1f},{y:.1f} {x + s + k:.1f},{y:.1f} {x + s:.1f},{y + k:.1f}" fill="#9ccbf0" stroke="{INK}" stroke-width="2"/>'
         f'<polygon points="{x + s:.1f},{y + k:.1f} {x + s + k:.1f},{y:.1f} {x + s + k:.1f},{y + s:.1f} {x + s:.1f},{y + s + k:.1f}" fill="#2f7fc0" stroke="{INK}" stroke-width="2"/>'
         f'<rect x="{x:.1f}" y="{y + k:.1f}" width="{s:.1f}" height="{s:.1f}" fill="{col}" stroke="{INK}" stroke-width="2"/></g>')
    if label: b += T(x + s / 2, y + k + s / 2 + s * .17, label, fs=max(20, s * .5), fill='#fff')
    return b


def wrap(w, h, body):
    return svg._svg(round(w), round(h), body)


# ---------------------------------------------------------------- sequences
def jump_track(cells, jump='', cw=None, ch=56, qmark=True):
    """Number boxes in a row; '' = an empty box, '?' = the box to find (dashed, blue ?). jump: the label on the arrows
    over each step ('+ 6'), '' for none."""
    n = len(cells)
    top = 52 if jump else 8
    wide = max(len(c) for c in cells)
    cw = cw or (62 if wide <= 2 else 74 if wide <= 3 else 92)
    gap = 14 if n >= 5 else 18
    W = n * cw + (n - 1) * gap + 8
    b = ''
    for i, c in enumerate(cells):
        x = 4 + i * (cw + gap)
        dash = ' stroke-dasharray="7 5"' if c == '?' else ''
        b += f'<rect x="{x}" y="{top}" width="{cw}" height="{ch}" rx="8" fill="#fff" stroke="{INK}" stroke-width="2.5"{dash} data-k="cell"/>'
        if c:
            b += T(x + cw / 2, top + ch / 2 + 9, c, fs=26 if wide <= 3 else 23, fill=BLUE_T if c == '?' else '#111')
        if jump and i < n - 1:
            x1, x2 = x + cw * .55, x + cw + gap + cw * .45
            mx = (x1 + x2) / 2
            b += (f'<path d="M{x1:.1f},{top - 4} Q{mx:.1f},{top - 30} {x2:.1f},{top - 4}" fill="none" stroke="{BLUE_T}" stroke-width="2.6"/>'
                  f'<polygon points="{jump_heads.points(x1, top - 4, mx, top - 30, x2, top - 4, 2.6)}" fill="{BLUE_T}"/>')
            b += T(mx, top - 28, jump, fs=21, fill=BLUE_T)
    return wrap(W, top + ch + 6, b)


def two_rows(rows, cw=50, ch=48, lw=86):
    """Two sequences as a table: rows = [(label, [cells])]; '?' is the box to find."""
    n = max(len(c) for _, c in rows)
    W = lw + n * cw + 8
    b = ''
    for r, (lab, cells) in enumerate(rows):
        y = 4 + r * (ch + 12)
        b += f'<rect x="4" y="{y}" width="{lw - 6}" height="{ch}" rx="8" fill="#e3edf9" stroke="{INK}" stroke-width="2"/>'
        b += T(4 + (lw - 6) / 2, y + ch / 2 + 8, lab, fs=20)
        for i, c in enumerate(cells):
            x = lw + 2 + i * cw
            dash = ' stroke-dasharray="7 5"' if c == '?' else ''
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="#fff" stroke="{INK}" stroke-width="2"{dash}/>'
            b += T(x + cw / 2, y + ch / 2 + 8, c, fs=22 if len(c) <= 2 else 20, fill=BLUE_T if c == '?' else '#111')
    return wrap(W, 4 + 2 * ch + 12 + 4, b)


# ---------------------------------------------------------------- patterns (PK, K, G1)
def pattern_row(seq, r=26, cand=None):
    """Shapes in a row ((kind, color) each) and a dashed box for the next one, about 420 wide at most: '?' in the
    box, or the candidate shape `cand` (a choice row for "circle the row with the right shape in the box")."""
    n = len(seq) + 1
    step = 2 * r + 12
    W = n * step + 8
    H = 2 * r + 20
    b = ''
    for i, (k, c) in enumerate(seq):
        b += tok(k, 4 + step / 2 + i * step, H / 2, r, c, tag=f'{k}-{c}')
    x = 4 + len(seq) * step + 2
    b += f'<rect x="{x:.1f}" y="{H / 2 - r - 6:.1f}" width="{step - 4:.1f}" height="{2 * r + 12:.1f}" rx="8" fill="#fff" stroke="{BLUE_T}" stroke-width="2.5" stroke-dasharray="7 5"/>'
    if cand:
        b += tok(cand[0], x + (step - 4) / 2, H / 2, r, cand[1], tag=f'cand-{cand[0]}')
    else:
        b += T(x + (step - 4) / 2, H / 2 + 11, '?', fs=32, fill=BLUE_T)
    return wrap(W, H, b)


# ---------------------------------------------------------------- counters
def frame_missing(a, total, cell=40):
    """Ten frames (two when total > 10): a red counters, then (total - a) empty dashed circles."""
    frames = -(-total // 10)
    fw = 5 * cell + 8
    b = ''
    for f in range(frames):
        ox, oy = 4, 4 + f * (2 * cell + 14)
        for i in range(10):
            c, r = i % 5, i // 5
            x, y = ox + c * cell, oy + r * cell
            b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            k = f * 10 + i
            cx, cy = x + cell / 2, y + cell / 2
            if k < a:
                b += f'<circle cx="{cx}" cy="{cy}" r="{cell * .36:.1f}" fill="{COL["red"]}" stroke="{INK}" data-k="have"/>'
            elif k < total:
                b += f'<circle cx="{cx}" cy="{cy}" r="{cell * .34:.1f}" fill="#fff" stroke="{BLUE_T}" stroke-width="2.2" stroke-dasharray="4 3" data-k="need"/>'
    return wrap(fw + 4, 8 + frames * 2 * cell + (frames - 1) * 14, b)


def frame_take(total, gone, cell=40):
    """Ten frames: total red counters, the last `gone` crossed out."""
    frames = -(-total // 10)
    fw = 5 * cell + 8
    b = ''
    for f in range(frames):
        ox, oy = 4, 4 + f * (2 * cell + 14)
        for i in range(10):
            c, r = i % 5, i // 5
            x, y = ox + c * cell, oy + r * cell
            b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            k = f * 10 + i
            cx, cy = x + cell / 2, y + cell / 2
            if k < total:
                crossed = k >= total - gone
                b += f'<circle cx="{cx}" cy="{cy}" r="{cell * .36:.1f}" fill="{COL["red"]}" stroke="{INK}" data-k="{"gone" if crossed else "left"}"/>'
                if crossed:
                    d = cell * .3
                    b += (f'<line x1="{cx - d}" y1="{cy - d}" x2="{cx + d}" y2="{cy + d}" stroke="#111" stroke-width="3"/>'
                          f'<line x1="{cx - d}" y1="{cy + d}" x2="{cx + d}" y2="{cy - d}" stroke="#111" stroke-width="3"/>')
    return wrap(fw + 4, 8 + frames * 2 * cell + (frames - 1) * 14, b)


def ratio_groups(groups, kinds, cols=('red', 'blue'), r=15, per_row=None, boxed=True):
    """`groups` equal groups, each with kinds[i][1] tokens of kinds[i][0]: e.g. 3 groups of (1 star, 2 circles).
    Each group is a column of tokens inside a rounded box (boxed) so the "for every" structure shows."""
    per = [n for _, n in kinds]
    gh = max(per)
    gw = len(kinds) * (2 * r + 10) + 14
    gap = 18
    per_row = per_row or groups
    rows = -(-groups // per_row)
    W = per_row * gw + (per_row - 1) * gap + 8
    gH = gh * (2 * r + 8) + 16
    H = rows * gH + (rows - 1) * gap + 8
    b = ''
    for g in range(groups):
        gr, gc = divmod(g, per_row)
        ox, oy = 4 + gc * (gw + gap), 4 + gr * (gH + gap)
        if boxed: b += f'<rect x="{ox}" y="{oy}" width="{gw}" height="{gH}" rx="14" fill="none" stroke="#7a8aa6" stroke-width="2.2" stroke-dasharray="6 4"/>'
        for j, (k, n) in enumerate(kinds):
            cx = ox + 12 + r + 5 + j * (2 * r + 10)
            for m in range(n):
                cy = oy + 8 + r + 4 + m * (2 * r + 8) + (gh - n) * (2 * r + 8) / 2
                b += tok(k, cx, cy, r, cols[j], tag=k)
    return wrap(W, H, b)


def token_rows(rows, r=17, gap=8):
    """Rows of tokens: rows = [(kind, color, n)]; one row per kind (to count and write a ratio)."""
    step = 2 * r + gap
    n = max(x[2] for x in rows)
    W = n * step + 8
    H = len(rows) * (2 * r + 14) + 8
    b = ''
    for i, (k, c, m) in enumerate(rows):
        cy = 4 + r + 7 + i * (2 * r + 14)
        for j in range(m):
            b += tok(k, 4 + step / 2 + j * step, cy, r, c, tag=k)
    return wrap(W, H, b)


def plus_array(a, rows, cols, r=15):
    """a red counters (a group on the left), then an array: rows of cols blue dots. For a + rows × cols."""
    g = 2 * r + 10
    lw = (min(a, 3)) * g if a else 0
    lrows = -(-a // 3)
    W = 8 + lw + (40 if a else 0) + cols * g + 4
    H = 8 + max(lrows, rows) * g
    b = ''
    for i in range(a):
        c, rr = i % 3, i // 3
        b += f'<circle cx="{4 + g / 2 + c * g:.1f}" cy="{4 + g / 2 + rr * g:.1f}" r="{r}" fill="{COL["red"]}" stroke="{INK}" stroke-width="1.8" data-k="add"/>'
    if a: b += T(4 + lw + 20, 4 + H / 2 + 6, '+', fs=34)
    ox = 4 + lw + (40 if a else 0)
    for i in range(rows):
        for j in range(cols):
            b += f'<circle cx="{ox + g / 2 + j * g:.1f}" cy="{4 + g / 2 + i * g:.1f}" r="{r}" fill="{COL["blue"]}" stroke="{INK}" stroke-width="1.8" data-k="dot" data-row="{i}"/>'
    return wrap(W, H, b)


def groups_sum(m, a, b_, r=12):
    """m groups, each a red and b_ blue counters, in rounded boxes: (a + b) × m."""
    g = 2 * r + 6
    per_row = 5
    inner_rows = -(-max(a, b_) // per_row)
    gw = min(per_row, max(a, b_)) * g + 14
    gh = 2 * inner_rows * g + 20
    W = m * gw + (m - 1) * 16 + 8
    H = gh + 8
    out = ''
    for k in range(m):
        ox = 4 + k * (gw + 16)
        out += f'<rect x="{ox}" y="4" width="{gw}" height="{gh}" rx="14" fill="none" stroke="#7a8aa6" stroke-width="2.2" stroke-dasharray="6 4"/>'
        for i in range(a):
            out += f'<circle cx="{ox + 7 + g / 2 + (i % per_row) * g:.1f}" cy="{14 + g / 2 + (i // per_row) * g:.1f}" r="{r}" fill="{COL["red"]}" stroke="{INK}" stroke-width="1.8" data-k="red"/>'
        for i in range(b_):
            out += f'<circle cx="{ox + 7 + g / 2 + (i % per_row) * g:.1f}" cy="{14 + inner_rows * g + g / 2 + (i // per_row) * g:.1f}" r="{r}" fill="{COL["blue"]}" stroke="{INK}" stroke-width="1.8" data-k="blue"/>'
    return wrap(W, H, out)


def cubes_counters(k, c, total=None, label='x', s=40, key=None):
    """k cubes labelled `label` and c counters (1 each); `= total` after them when given; key: 'a = 5' under them."""
    out = ''
    x = 6
    for i in range(k):
        out += cube(x, 10, s, label)
        x += s + s * .22 + 10
    if c:
        out += T(x + 12, 10 + s * .22 + s / 2 + 10, '+', fs=32)
        x += 34
    r = s * .34
    for i in range(c):
        out += f'<circle cx="{x + r + 2:.1f}" cy="{10 + s * .22 + s / 2:.1f}" r="{r:.1f}" fill="{COL["yellow"]}" stroke="{INK}" stroke-width="2" data-k="one"/>'
        out += T(x + r + 2, 10 + s * .22 + s / 2 + 7, '1', fs=20)
        x += 2 * r + 8
    if total is not None:
        out += T(x + 16, 10 + s * .22 + s / 2 + 11, '=', fs=34)
        out += T(x + 58, 10 + s * .22 + s / 2 + 11, str(total), fs=34, anchor='middle')
        x += 90
    H = 10 + s * 1.22 + 10
    if key:
        out += T(6, H + 22, key, fs=22, anchor='start', w=400)
        H += 34
    return wrap(max(x + 6, 200 if not key else 12 * len(key) + 12), H, out)


def squares_with_circles(s_n, per, s=54):
    """s_n squares, each holding `per` small circles (formula c = per × s)."""
    out = ''
    gap = 12
    for i in range(s_n):
        x = 6 + i * (s + gap)
        out += f'<rect x="{x}" y="6" width="{s}" height="{s}" rx="6" fill="#fde08a" stroke="{INK}" stroke-width="2.2" data-k="sq"/>'
        cols = 2 if per <= 4 else 3
        rr = s * (.17 if per <= 4 else .12)
        for j in range(per):
            cx = x + s * ((j % cols) + .5) / cols
            nrows = -(-per // cols)
            cy = 6 + s * ((j // cols) + .5) / nrows
            out += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr:.1f}" fill="{COL["blue"]}" stroke="{INK}" stroke-width="1.6" data-k="dot"/>'
    return wrap(6 + s_n * (s + gap) - gap + 6, s + 12, out)


# ---------------------------------------------------------------- bar models
def bar(parts, whole, unit, h=56, fs=30):
    """A bar model: whole on top (label), parts below sized by value. parts: [(value, label, fill)]."""
    tot = sum(p[0] for p in parts)
    ws = [max(p[0] * 300 / tot, 44) for p in parts]          # about to scale; a small part keeps room for its label
    ws = [w * 300 / sum(ws) for w in ws]
    W = sum(ws)
    x0, y1, y2 = 6, 6, 6 + h + 10
    b = (f'<rect x="{x0}" y="{y1}" width="{W:.1f}" height="{h}" fill="#fff8e1" stroke="{INK}" stroke-width="2.2"/>'
         + T(x0 + W / 2, y1 + h / 2 + fs * .36, whole, fs=fs, fill=BLUE_T if whole == '?' else '#111'))
    x = x0
    for (v, lab, fill), w in zip(parts, ws):
        b += f'<rect x="{x:.1f}" y="{y2}" width="{w:.1f}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="2.2" data-k="part" data-v="{lab}"/>'
        b += T(x + w / 2, y2 + h / 2 + fs * .36, lab, fs=fs, fill=BLUE_T if lab == '?' else '#111')
        x += w
    return wrap(W + 12, y2 + h + 6, b)


def two_bars(b_val, d, total, names=('a', 'b'), unit=None):
    """Two unknowns: bar a = bar b + d (a darker extra piece), a brace with the total on the right."""
    unit = unit or 220 / (b_val + d)
    h = 50
    lw = 40
    out = ''
    ya, yb = 8, 8 + h + 14
    wb, wd = b_val * unit, d * unit
    out += T(lw / 2, ya + h / 2 + 9, names[0], fs=26)
    out += f'<rect x="{lw}" y="{ya}" width="{wb:.1f}" height="{h}" fill="#d6ecd0" stroke="{INK}" stroke-width="2.2"/>'
    out += f'<rect x="{lw + wb:.1f}" y="{ya}" width="{wd:.1f}" height="{h}" fill="#fdeebd" stroke="{INK}" stroke-width="2.2"/>'
    out += T(lw + wb + wd / 2, ya + h / 2 + 9, str(d), fs=24)
    out += T(lw / 2, yb + h / 2 + 9, names[1], fs=26)
    out += f'<rect x="{lw}" y="{yb}" width="{wb:.1f}" height="{h}" fill="#d6ecd0" stroke="{INK}" stroke-width="2.2"/>'
    bx = lw + wb + wd + 14
    out += f'<path d="M{bx},{ya} Q{bx + 14},{ya} {bx + 14},{ya + 14} L{bx + 14},{(ya + yb + h) / 2 - 10} L{bx + 26},{(ya + yb + h) / 2} L{bx + 14},{(ya + yb + h) / 2 + 10} L{bx + 14},{yb + h - 14} Q{bx + 14},{yb + h} {bx},{yb + h}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
    out += T(bx + 36, (ya + yb + h) / 2 + 10, str(total), fs=28, anchor='start')
    return wrap(bx + 36 + 18 * len(str(total)) + 10, yb + h + 8, out)


def double_bars(p, names=('p', 'q'), total=None, unit=None, k=2):
    """q is k times p: bar p is 1 box, bar q is k boxes of the same size; brace with the total."""
    unit = unit or 280 / (k * 1.0)
    h = 50
    lw = 40
    ya, yb = 8, 8 + h + 14
    out = T(lw / 2, ya + h / 2 + 9, names[0], fs=26)
    out += f'<rect x="{lw}" y="{ya}" width="{unit:.1f}" height="{h}" fill="#d6ecd0" stroke="{INK}" stroke-width="2.2" data-k="box"/>'
    out += T(lw / 2, yb + h / 2 + 9, names[1], fs=26)
    for i in range(k):
        out += f'<rect x="{lw + i * unit:.1f}" y="{yb}" width="{unit:.1f}" height="{h}" fill="#d6ecd0" stroke="{INK}" stroke-width="2.2" data-k="box"/>'
    bx = lw + k * unit + 14
    out += f'<path d="M{bx},{ya} Q{bx + 14},{ya} {bx + 14},{ya + 14} L{bx + 14},{(ya + yb + h) / 2 - 10} L{bx + 26},{(ya + yb + h) / 2} L{bx + 14},{(ya + yb + h) / 2 + 10} L{bx + 14},{yb + h - 14} Q{bx + 14},{yb + h} {bx},{yb + h}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
    out += T(bx + 36, (ya + yb + h) / 2 + 10, str(total), fs=28, anchor='start')
    return wrap(bx + 36 + 18 * len(str(total)) + 10, yb + h + 8, out)


def ratio_bar(a, b, names=('blue', 'green'), cols=('blue', 'green'), cw=None):
    """A bar cut into a + b equal parts: a parts in the first color, b in the second, each run labelled above."""
    n = a + b
    cw = cw or min(56, 340 / n)
    h = 56
    top = 40
    out = ''
    for i in range(n):
        x = 6 + i * cw
        first = i < a
        out += f'<rect x="{x:.1f}" y="{top}" width="{cw:.1f}" height="{h}" fill="{COL[cols[0] if first else cols[1]]}" stroke="{INK}" stroke-width="2.2" data-k="{names[0] if first else names[1]}"/>'
    out += T(6 + a * cw / 2, top - 12, names[0], fs=22)
    out += T(6 + a * cw + b * cw / 2, top - 12, names[1], fs=22)
    return wrap(12 + n * cw, top + h + 8, out)


# ---------------------------------------------------------------- tables (ratio, recipe, proportion)
def ratio_table(heads, rows, arrow=None, cw=None, ch=48):
    """A 2-column ratio table: heads (2 labels), rows (lists of 2 strings, '?' to find). arrow: '× 3' drawn on both
    sides from row 1 to row 2 (the same number on both sides)."""
    cw = cw or max(110, 11 * max(len(h) for h in heads) + 16)
    side = 62 if arrow else 8
    W = side * 2 + 2 * cw
    out = ''
    y = 6
    for i, hd in enumerate(heads):
        out += f'<rect x="{side + i * cw}" y="{y}" width="{cw}" height="{ch}" fill="#e3edf9" stroke="{INK}" stroke-width="2"/>'
        out += T(side + i * cw + cw / 2, y + ch / 2 + 8, hd, fs=21)
    for r, row in enumerate(rows):
        yy = y + (r + 1) * ch
        for i, v in enumerate(row):
            dash = ' stroke-dasharray="7 5"' if v == '?' else ''
            out += f'<rect x="{side + i * cw}" y="{yy}" width="{cw}" height="{ch}" fill="#fff" stroke="{INK}" stroke-width="2"{dash}/>'
            out += T(side + i * cw + cw / 2, yy + ch / 2 + 9, v, fs=25, fill=BLUE_T if v == '?' else '#111')
    if arrow:
        y1, y2 = y + ch * 1.5, y + ch * 2.5
        for xs, sgn in ((side - 6, -1), (side + 2 * cw + 6, 1)):
            cx = xs + sgn * 24
            out += f'<path d="M{xs},{y1} Q{cx},{y1} {cx},{(y1 + y2) / 2} Q{cx},{y2} {xs + sgn * 6},{y2}" fill="none" stroke="{BLUE_T}" stroke-width="2.6"/>'
            out += f'<polygon points="{xs - sgn * 2},{y2} {xs + sgn * 10},{y2 - 7} {xs + sgn * 10},{y2 + 7}" fill="{BLUE_T}"/>'
            out += T(cx + sgn * 2, (y1 + y2) / 2 + 8, arrow, fs=20, fill=BLUE_T, anchor='end' if sgn < 0 else 'start')
    return wrap(W, y + ch * (len(rows) + 1) + 8, out)


def notebooks(n, price, w=56):
    """n notebooks, each with a price tag 'QR p', a clear gap between them."""
    gap = 18
    out = ''
    for i in range(n):
        x = 8 + i * (w + gap)
        out += f'<rect x="{x}" y="8" width="{w}" height="{w * 1.25:.0f}" rx="5" fill="{COL["green"]}" stroke="{INK}" stroke-width="2.2" data-k="book"/>'
        for j in range(5):
            out += f'<circle cx="{x}" cy="{18 + j * w * .23:.1f}" r="4" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
        out += f'<rect x="{x + 5}" y="{8 + w * .3:.1f}" width="{w - 8}" height="{w * .55:.1f}" rx="4" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
        out += T(x + w / 2 + 2, 8 + w * .3 + w * .55 / 2 + 7, f'QR {price}', fs=18)
    return wrap(8 + n * (w + gap) - gap + 10, w * 1.25 + 18, out)


# ---------------------------------------------------------------- scale
def grid_rect(gw, gh, rw, rh, key='', cell=34, ox=1, oy=1, label=None):
    """A squared grid gw x gh with a shaded rw x rh rectangle at (ox, oy); key text under the grid."""
    out = ''
    x0, y0 = 6, 6
    for i in range(gw + 1):
        out += f'<line x1="{x0 + i * cell}" y1="{y0}" x2="{x0 + i * cell}" y2="{y0 + gh * cell}" stroke="#b9c3cf" stroke-width="1.4"/>'
    for j in range(gh + 1):
        out += f'<line x1="{x0}" y1="{y0 + j * cell}" x2="{x0 + gw * cell}" y2="{y0 + j * cell}" stroke="#b9c3cf" stroke-width="1.4"/>'
    out += f'<rect x="{x0 + ox * cell}" y="{y0 + oy * cell}" width="{rw * cell}" height="{rh * cell}" fill="#9ecbe8" fill-opacity=".85" stroke="{INK}" stroke-width="3" data-w="{rw}" data-h="{rh}" data-k="shape"/>'
    H = y0 + gh * cell + 4
    if key:
        out += T(x0, H + 24, key, fs=22, anchor='start', w=700)
        H += 34
    return wrap(x0 + gw * cell + 6, H, out)


def grid_line(gw, length, key, cell=34):
    """A squared strip gw long, 2 high, with a thick line `length` squares long; key under it."""
    out = ''
    x0, y0, gh = 6, 6, 2
    for i in range(gw + 1):
        out += f'<line x1="{x0 + i * cell}" y1="{y0}" x2="{x0 + i * cell}" y2="{y0 + gh * cell}" stroke="#b9c3cf" stroke-width="1.4"/>'
    for j in range(gh + 1):
        out += f'<line x1="{x0}" y1="{y0 + j * cell}" x2="{x0 + gw * cell}" y2="{y0 + j * cell}" stroke="#b9c3cf" stroke-width="1.4"/>'
    out += f'<line x1="{x0 + cell}" y1="{y0 + cell}" x2="{x0 + (1 + length) * cell}" y2="{y0 + cell}" stroke="{COL["red"]}" stroke-width="6" stroke-linecap="round" data-k="line" data-len="{length}"/>'
    H = y0 + gh * cell + 4
    out += T(x0, H + 24, key, fs=22, anchor='start')
    return wrap(x0 + gw * cell + 6, H + 34, out)


def labelled_rect(lw_, lh_, unit='cm', px=None):
    """A rectangle with its length and width written on two sides (not to scale beyond the ratio)."""
    px = px or 210 / max(lw_, lh_ * 1.6)
    w, h = lw_ * px, lh_ * px
    w = max(w, 120)
    h = min(max(h, 56), 130)
    out = (f'<rect x="20" y="16" width="{w:.1f}" height="{h:.1f}" fill="#9ecbe8" stroke="{INK}" stroke-width="3" data-k="shape" data-w="{lw_}" data-h="{lh_}"/>'
           + T(20 + w / 2, 16 + h + 32, f'{lw_} {unit}', fs=24)
           + T(20 + w + 12, 16 + h / 2 + 8, f'{lh_} {unit}', fs=24, anchor='start'))
    return wrap(20 + w + 12 + 24 * (len(f'{lh_} {unit}') * .55) + 10, 16 + h + 44, out)


def two_shapes(a, b, k, cell=24):
    """Rectangle P (a x b squares) and Q (k times as big) on one grid, named."""
    gw = a + 2 + a * k + 1
    gh = max(b * k, b) + 2
    out = ''
    x0, y0 = 6, 6
    for i in range(gw + 1):
        out += f'<line x1="{x0 + i * cell}" y1="{y0}" x2="{x0 + i * cell}" y2="{y0 + gh * cell}" stroke="#c6cfda" stroke-width="1.2"/>'
    for j in range(gh + 1):
        out += f'<line x1="{x0}" y1="{y0 + j * cell}" x2="{x0 + gw * cell}" y2="{y0 + j * cell}" stroke="#c6cfda" stroke-width="1.2"/>'
    py = y0 + (gh - 1 - b) * cell
    out += f'<rect x="{x0 + cell}" y="{py}" width="{a * cell}" height="{b * cell}" fill="#fde08a" stroke="{INK}" stroke-width="3" data-k="P" data-w="{a}" data-h="{b}"/>'
    out += T(x0 + cell + a * cell / 2, py + b * cell / 2 + 8, 'P', fs=22)
    qx, qy = x0 + (a + 2) * cell, y0 + (gh - 1 - b * k) * cell
    out += f'<rect x="{qx}" y="{qy}" width="{a * k * cell}" height="{b * k * cell}" fill="#9ecbe8" stroke="{INK}" stroke-width="3" data-k="Q" data-w="{a * k}" data-h="{b * k}"/>'
    out += T(qx + a * k * cell / 2, qy + b * k * cell / 2 + 8, 'Q', fs=24)
    return wrap(x0 + gw * cell + 6, y0 + gh * cell + 6, out)
