"""Drawings for the Grade 4 warm-up and homework questions (bank/muldiv_grade_g4.py and bank/addsub_grade_g4.py). Our own
SVG code in the lessons' plain style: dark outline, flat colors, Andika labels at 20 px or more. Nothing is copied.

Numbers the answer is worked from carry data attributes (data-n on a number, data-sq on a square, data-seg on a bar
segment, data-obj on a counter), so the solvers can read what a picture shows.
"""
import math
import re
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import jump_heads  # noqa: E402

FONT = 'font-family="Andika, sans-serif"'
INK, BLUE, RED, ORANGE, GRID = '#222', '#1F4E8C', '#C62828', '#e07b00', '#b9c4d0'
FILL_A, FILL_B, FILL_W = '#d6ecd0', '#cfe3f6', '#fff8e1'
MINUS = '−'


def svg(w, h, body):
    w, h = round(w), round(h)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'


def text(x, y, t, fs=26, fill=INK, anchor='middle', bold=True, extra=''):
    return (f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{fs}" font-weight="{700 if bold else 400}" fill="{fill}" '
            f'text-anchor="{anchor}"{extra}>{t}</text>')


def fnum(v):
    """a number as printed: commas from 1,000, and the long minus sign."""
    return (MINUS if v < 0 else '') + f'{abs(v):,}'


def min_h_mm(s):
    """The smallest print height (mm) at which the picture reads: labels at least 3.5 mm, squares at least 2.5 mm."""
    m = re.search(r'viewBox="[-0-9.]+ [-0-9.]+ [0-9.]+ ([0-9.]+)"', s)
    H = float(m.group(1)) if m else 100.0
    need = [15.0]
    fs = [float(x) for x in re.findall(r'font-size="([0-9.]+)"', s)]
    if fs: need.append(3.5 * H / min(fs))
    sq = [float(w) for w in re.findall(r'<rect\b[^>]*\swidth="([0-9.]+)"[^>]*data-sq=', s)]
    if sq: need.append(2.5 * H / min(sq))
    return int(min(48, -(-max(need) // 1)))


# ---------------------------------------------------------------- column method (+, −, ×) on squared paper
def column(nums, op, rows=(), answer_cells=None, fs=30):
    """Written column method: the numbers right-aligned in place value columns on light squared paper, the sign left
    of the last number, a rule, then any given rows (partial products) and a final rule over an empty answer row.
    Each number is a <g data-n="value" data-role="num|row">."""
    allv = list(nums) + list(rows)
    nd = max(len(str(v)) for v in allv)
    ncol = max(nd, answer_cells or nd) + 1
    cw, rh = fs * .95, fs * 1.45
    W = ncol * cw + 12
    nrows = len(nums) + len(rows) + 1
    H = nrows * rh + 14
    X = lambda j: W - 6 - (j + .5) * cw            # j = 0: the ones column
    b = ''
    for i in range(ncol + 1):
        x = W - 6 - i * cw
        b += f'<line x1="{x:.1f}" y1="6" x2="{x:.1f}" y2="{H - 6:.1f}" stroke="{GRID}" stroke-width="1.2"/>'
    for r in range(nrows + 1):
        y = 6 + r * rh
        b += f'<line x1="{W - 6 - ncol * cw:.1f}" y1="{y:.1f}" x2="{W - 6:.1f}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1.2"/>'

    def row(v, r, role):
        s = str(v)
        g = f'<g data-n="{v}" data-role="{role}">'
        for j, ch in enumerate(reversed(s)):
            g += text(X(j), 6 + r * rh + rh * .5 + fs * .36, ch, fs)
        return g + '</g>'
    for r, v in enumerate(nums):
        b += row(v, r, 'num')
    sg = {'+': '+', '-': MINUS, '×': '×'}[op]
    b += text(X(ncol - 1), 6 + (len(nums) - 1) * rh + rh * .5 + fs * .36, sg, fs, extra=f' data-op="{op}"')
    y = 6 + len(nums) * rh
    b += f'<line x1="{W - 6 - ncol * cw:.1f}" y1="{y:.1f}" x2="{W - 6:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="3"/>'
    for k, v in enumerate(rows):
        b += row(v, len(nums) + k, 'row')
    if rows:
        y = 6 + (len(nums) + len(rows)) * rh
        b += f'<line x1="{W - 6 - ncol * cw:.1f}" y1="{y:.1f}" x2="{W - 6:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="3"/>'
    y = H - 6
    b += f'<line x1="{W - 6 - ncol * cw:.1f}" y1="{y:.1f}" x2="{W - 6:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="3"/>'
    return svg(W, H, b)


def read_column(s):
    """(the numbers, the given rows, the sign) of a column() picture."""
    nums = [int(v) for v in re.findall(r'data-n="(\d+)" data-role="num"', s)]
    rows = [int(v) for v in re.findall(r'data-n="(\d+)" data-role="row"', s)]
    op = re.search(r'data-op="([^"]+)"', s).group(1)
    return nums, rows, op


# ---------------------------------------------------------------- short division ("bus stop")
def bus_stop(n, d, fs=32):
    """Short division: the divisor outside, the number under the bracket one digit to a square, an empty row of
    squares on top for the answer."""
    s = str(n)
    cw, rh = fs * .95, fs * 1.45
    x0 = fs * 1.4
    W = x0 + len(s) * cw + 10
    H = 2 * rh + 14
    b = ''
    for i, ch in enumerate(s):
        x = x0 + i * cw
        b += (f'<rect x="{x:.1f}" y="6" width="{cw:.1f}" height="{rh:.1f}" fill="#fff" stroke="{GRID}" stroke-width="1.2"/>'
              f'<rect x="{x:.1f}" y="{6 + rh + 4:.1f}" width="{cw:.1f}" height="{rh:.1f}" fill="#fff" stroke="{GRID}" stroke-width="1.2"/>')
    b += f'<g data-n="{n}" data-role="dividend">' + ''.join(
        text(x0 + (i + .5) * cw, 10 + rh + rh * .5 + fs * .36, ch, fs) for i, ch in enumerate(s)) + '</g>'
    b += (f'<path d="M{x0 - 4:.1f},{H - 4:.1f} L{x0 - 4:.1f},{6 + rh + 2:.1f} L{W - 4:.1f},{6 + rh + 2:.1f}" fill="none" stroke="{INK}" stroke-width="3.4"/>'
          + text(x0 / 2, 10 + rh + rh * .5 + fs * .36, str(d), fs, extra=f' data-n="{d}" data-role="divisor"'))
    return svg(W, H, b)


def read_bus_stop(s):
    n = int(re.search(r'data-n="(\d+)" data-role="dividend"', s).group(1))
    d = int(re.search(r'data-n="(\d+)" data-role="divisor"', s).group(1))
    return n, d


# ---------------------------------------------------------------- place value chart with hops (× or ÷ 10, 100, 1,000)
PV_HEAD = ['1s', '10s', '100s', '1,000s', '10,000s', '100,000s']


def pv_hops(n, k, op, fs=26):
    """A place value chart: n's digits in the top row, an empty row under it, and an orange hop from each digit to its
    new column k places to the left (×) or right (÷). The top row is <g data-n>, the chart has data-k and data-op."""
    res = n * 10 ** k if op == '×' else n // 10 ** k
    ncol = max(len(str(n)), len(str(res)))
    if op == '÷': ncol = len(str(n))
    cw, hh, rh = 92, fs + 14, fs * 1.6
    W, H = ncol * cw + 8, hh + 2 * rh + 60 + 8
    X = lambda j: W - 4 - (j + .5) * cw
    y1 = 4 + hh
    y2 = y1 + rh + 60
    b = f'<g data-k="{k}" data-op="{op}"></g>'
    b += f'<rect x="4" y="4" width="{W - 8}" height="{H - 8}" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
    b += f'<line x1="4" y1="{y1}" x2="{W - 4}" y2="{y1}" stroke="{INK}" stroke-width="2"/>'
    for j in range(ncol):
        b += text(X(j), 4 + fs * .95, PV_HEAD[j], fs * .8)
        if j: b += f'<line x1="{W - 4 - j * cw}" y1="4" x2="{W - 4 - j * cw}" y2="{H - 4}" stroke="{INK}" stroke-width="2"/>'
        b += f'<rect x="{X(j) - 26:.1f}" y="{y2:.1f}" width="52" height="{rh:.1f}" rx="6" fill="#fff" stroke="{GRID}" stroke-width="1.6"/>'
    s = str(n)
    b += f'<g data-n="{n}">' + ''.join(text(X(j), y1 + rh * .5 + fs * .45, ch, fs * 1.15) for j, ch in enumerate(reversed(s))) + '</g>'
    sh = k if op == '×' else -k
    for j, ch in enumerate(reversed(s)):
        t = j + sh
        if t < 0 or t >= ncol: continue
        xa, xb = X(j), X(t)
        ya, yb = y1 + rh + 2, y2 - 4
        mx, my = (xa + xb) / 2, (ya + yb) / 2 + 2
        b += (f'<path d="M{xa:.1f},{ya:.1f} Q{mx:.1f},{my + 18:.1f} {xb:.1f},{yb:.1f}" fill="none" stroke="{ORANGE}" stroke-width="3"/>'
              f'<polygon points="{jump_heads.points(xa, ya, mx, my + 18, xb, yb, 3)}" fill="{ORANGE}"/>')
    b += text(W / 2, y1 + rh + 34, f'{op} {10 ** k:,}', fs, ORANGE).replace('<text ', '<text paint-order="stroke" stroke="#fff" stroke-width="6" ', 1)
    return svg(W, H, b)


# ---------------------------------------------------------------- two-step flow: start, op, value, op, value
def flow(cells, fs=28):
    """A row of boxes joined by arrows: cells = [value, op, value, op, value]; a value '?' is drawn as an empty blue box.
    Values carry data-v (the printed value), ops data-op."""
    bw, aw, h = max(88, fs * .62 * max(len(c) for c in cells[::2]) + 26), 112, 60
    W = 8 + (len(cells) // 2 + 1) * bw + (len(cells) // 2) * aw
    H = h + fs + 20
    b, x = '', 4
    y = fs + 14
    for i, c in enumerate(cells):
        if i % 2 == 0:
            q = c == '?'
            b += f'<rect x="{x:.1f}" y="{y}" width="{bw:.1f}" height="{h}" rx="8" fill="#fff" stroke="{BLUE if q else INK}" stroke-width="{3 if q else 2.4}"/>'
            b += text(x + bw / 2, y + h / 2 + fs * .36, c, fs, BLUE if q else INK, extra=f' data-v="{c}"')
            x += bw
        else:
            b += (f'<line x1="{x + 8:.1f}" y1="{y + h / 2}" x2="{x + aw - 18:.1f}" y2="{y + h / 2}" stroke="{ORANGE}" stroke-width="3.4"/>'
                  f'<polygon points="{x + aw - 6:.1f},{y + h / 2} {x + aw - 20:.1f},{y + h / 2 - 8} {x + aw - 20:.1f},{y + h / 2 + 8}" fill="{ORANGE}"/>'
                  + text(x + aw / 2, y - 8, c, fs, ORANGE, extra=f' data-op="{c}"'))
            x += aw
    return svg(W, H, b)


# ---------------------------------------------------------------- area model (2-digit × 2-digit)
def area_model(a, b_, cells=None, fs=26):
    """The area model for (a1 + a2) × (b1 + b2): a across the top, b down the left, a rectangle split in 4; cells is
    a 2 × 2 list of the texts in the parts ('' = empty). Parts are sized by value, never narrower than 76."""
    a1, a2 = a; b1, b2 = b_
    sx = lambda v: max(76, 300 * v / (a1 + a2))
    sy = lambda v: max(54, 150 * v / (b1 + b2))
    w1, w2, h1, h2 = sx(a1), sx(a2), sy(b1), sy(b2)
    x0, y0 = 70, fs + 16
    W, H = x0 + w1 + w2 + 8, y0 + h1 + h2 + 8
    out = text(x0 + w1 / 2, fs + 4, a1, fs, extra=f' data-top="{a1}"') + text(x0 + w1 + w2 / 2, fs + 4, a2, fs, extra=f' data-top="{a2}"')
    out += text(x0 - 12, y0 + h1 / 2 + fs * .36, b1, fs, anchor='end', extra=f' data-left="{b1}"')
    out += text(x0 - 12, y0 + h1 + h2 / 2 + fs * .36, b2, fs, anchor='end', extra=f' data-left="{b2}"')
    out += text(x0 / 2 - 6, fs + 4, '×', fs)
    cols = [[FILL_B, FILL_A], [FILL_W, '#f3dcef']]
    for r, (yy, hh) in enumerate(((y0, h1), (y0 + h1, h2))):
        for c, (xx, ww) in enumerate(((x0, w1), (x0 + w1, w2))):
            out += f'<rect x="{xx:.1f}" y="{yy:.1f}" width="{ww:.1f}" height="{hh:.1f}" fill="{cols[r][c]}" stroke="{INK}" stroke-width="2.4"/>'
            t = (cells or [['', ''], ['', '']])[r][c]
            if t: out += text(xx + ww / 2, yy + hh / 2 + fs * .36, t, fs, extra=f' data-part="{t}"')
    return svg(W, H, out)


# ---------------------------------------------------------------- arrays and layers of squares
def dots(r, c, s=30, col='#2f6fd1'):
    """An array of counters, r rows of c (each <circle data-obj>)."""
    p = s * 1.2
    b = ''.join(f'<circle cx="{8 + p / 2 + j * p:.1f}" cy="{8 + p / 2 + i * p:.1f}" r="{s / 2:.1f}" fill="{col}" stroke="{INK}" '
                f'stroke-width="1.6" data-obj="1" data-row="{i}"/>' for i in range(r) for j in range(c))
    return svg(16 + c * p, 16 + r * p, b)


def count_dots(s):
    """(rows, counters in each row) of a dots() picture."""
    rs = re.findall(r'data-row="(\d+)"', s)
    return len(set(rs)), [rs.count(x) for x in sorted(set(rs), key=int)]


def layers(k, s=26, fs=22):
    """A cube k × k × k shown as its k layers side by side: each layer is a k × k grid of squares (data-sq)."""
    gw = k * s
    gap = max(26, 3.9 * fs - gw)                  # room for "layer 1" under each layer
    W = 8 + k * gw + k * gap
    H = 8 + gw + fs + 14
    b = ''
    for L in range(k):
        x0 = 4 + gap / 2 + L * (gw + gap)
        b += f'<g data-layer="{L}">'
        for i in range(k):
            for j in range(k):
                b += f'<rect x="{x0 + j * s:.1f}" y="{4 + i * s:.1f}" width="{s}" height="{s}" fill="#f2c300" stroke="{INK}" stroke-width="1.6" data-sq="1"/>'
        b += '</g>' + text(x0 + gw / 2, 4 + gw + fs + 6, f'layer {L + 1}', fs)
    return svg(W, H, b)


def count_squares(s):
    return len(re.findall(r'data-sq="', s))


# ---------------------------------------------------------------- growing pattern of squares
def growing(first, add, steps=3, s=20, fs=22):
    """A growing pattern: step 1 is a row of `first` squares; each step adds a row of `add` squares (orange) under the
    shape before. Each step is a <g data-step="i"> of squares (data-sq), labeled Step 1, Step 2 ..."""
    wmax = max(first, add) * s
    gap = max(30, 3.9 * fs - wmax)                # room for "Step 1" under each shape
    side = max(0, 3.9 * fs - wmax) / 2
    W = 8 + steps * wmax + (steps - 1) * gap + 2 * side
    H = 8 + steps * s + fs + 14
    b = ''
    for st in range(steps):
        x0 = 4 + side + st * (wmax + gap)
        b += f'<g data-step="{st + 1}">'
        rows_ = [first] + [add] * st
        for r, n in enumerate(rows_):
            for j in range(n):
                col = '#7cc0ea' if r == 0 else ORANGE
                b += f'<rect x="{x0 + j * s:.1f}" y="{4 + r * s:.1f}" width="{s}" height="{s}" fill="{col}" stroke="{INK}" stroke-width="1.5" data-sq="1"/>'
        b += '</g>' + text(x0 + wmax / 2, 4 + steps * s + fs + 6, f'Step {st + 1}', fs)
    return svg(W, H, b)


def step_counts(s):
    parts = re.split(r'<g data-step="', s)[1:]
    return [len(re.findall(r'data-sq="', p.split('</g>')[0])) for p in parts]


# ---------------------------------------------------------------- number line with whole numbers (negatives too)
def int_line(lo, hi, label_every=1, jumps=(), dots_at=(), w=420, fs=22):
    """A number line from lo to hi with a tick mark at every whole number, labels every `label_every` (with the long minus
    sign), orange jumps [(from, to, label)] above it and blue dots at `dots_at`. Labels carry data-t."""
    x0, x1 = 22, w - 22
    X = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    hj = 40 if jumps else 8
    y = hj + fs + 8
    b = f'<line x1="{x0 - 14}" y1="{y}" x2="{x1 + 14}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for v in range(lo, hi + 1):
        big = v % label_every == 0
        b += f'<line x1="{X(v):.1f}" y1="{y - (11 if big else 7)}" x2="{X(v):.1f}" y2="{y + (11 if big else 7)}" stroke="{INK}" stroke-width="{2.6 if v == 0 else 1.8}"/>'
        if big: b += text(X(v), y + 14 + fs, fnum(v), fs, extra=f' data-t="{v}"')
    for v in dots_at:
        b += f'<circle cx="{X(v):.1f}" cy="{y}" r="8" fill="{BLUE}" stroke="{INK}" stroke-width="1.5" data-dot="{v}"/>'
    for a, c, lab in jumps:
        xa, xc = X(a), X(c)
        mid = (xa + xc) / 2
        b += (f'<path d="M{xa:.1f},{y - 4} Q{mid:.1f},{y - 52} {xc:.1f},{y - 4}" fill="none" stroke="{ORANGE}" stroke-width="3" data-jump="{a},{c}"/>'
              f'<polygon points="{jump_heads.points(xa, y - 4, mid, y - 52, xc, y - 4, 3)}" fill="{ORANGE}"/>')
        if lab: b += text(mid, y - 32, lab, fs * .9, ORANGE)
    return svg(w, y + fs + 22, b)


# ---------------------------------------------------------------- lists of numbers (factors, multiples)
def lists(rows, fs=24):
    """Rows of numbers in boxes, each row with a short label on the left: rows = [(label, [numbers])]. The boxes carry
    data-row and data-v."""
    lw = max(len(l) for l, _ in rows) * fs * .56 + 14
    cw = max(46, max(len(str(v)) for _, vs in rows for v in vs) * fs * .62 + 16)
    n = max(len(vs) for _, vs in rows)
    rh = fs * 1.7
    W = lw + n * cw + 10
    H = len(rows) * (rh + 8) + 4
    b = ''
    for r, (lab, vs) in enumerate(rows):
        y = 4 + r * (rh + 8)
        b += text(lw - 10, y + rh / 2 + fs * .36, lab, fs, anchor='end')
        for i, v in enumerate(vs):
            x = lw + i * cw
            b += (f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw:.1f}" height="{rh:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
                  + text(x + cw / 2, y + rh / 2 + fs * .36, v, fs, extra=f' data-row="{r}" data-v="{v}"'))
    return svg(W, H, b)


def read_lists(s):
    out = {}
    for r, v in re.findall(r'data-row="(\d+)" data-v="([^"]+)"', s):
        out.setdefault(int(r), []).append(int(v.replace(',', '')))
    return [out[k] for k in sorted(out)]


def track(cells, w=78, h=64, fs=30):
    """A number track: boxes in a row, '' = an empty box. Values carry data-v."""
    b = ''
    w = max(w, max(len(c) for c in cells) * fs * .62 + 16)
    for i, c in enumerate(cells):
        x = 3 + i * w
        b += f'<rect x="{x:.1f}" y="3" width="{w:.1f}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
        if c: b += text(x + w / 2, 3 + h / 2 + fs * .36, c, fs, extra=f' data-v="{c}"')
    return svg(6 + len(cells) * w, h + 6, b)


# ---------------------------------------------------------------- bar models
def times_bars(names, base, k, ask, fs=26):
    """Times as many. names = (small, big). The small bar is 1 part (base). ask='total': the big bar is k parts each
    labeled base, with '?' for the total; ask='k': the big bar is one bar labeled with its total, split by dashed lines
    into parts the size of the small bar. Parts carry data-seg; labels data-base and data-total."""
    lw = max(len(n) for n in names) * fs * .68 + 16
    u = min(64, 300 / k)
    h = 48
    W = lw + k * u + 70
    y1, y2 = 6, 6 + h + 16
    b = text(lw - 10, y1 + h / 2 + fs * .36, names[0], fs, anchor='end') + text(lw - 10, y2 + h / 2 + fs * .36, names[1], fs, anchor='end')
    b += (f'<rect x="{lw:.1f}" y="{y1}" width="{u:.1f}" height="{h}" fill="{FILL_A}" stroke="{INK}" stroke-width="2.2"/>'
          + text(lw + u / 2, y1 + h / 2 + fs * .36, base, fs if u > 40 else fs - 4, extra=f' data-base="{base}"'))
    if ask == 'total':
        for i in range(k):
            b += (f'<rect x="{lw + i * u:.1f}" y="{y2}" width="{u:.1f}" height="{h}" fill="{FILL_B}" stroke="{INK}" stroke-width="2.2" data-seg="1"/>'
                  + text(lw + i * u + u / 2, y2 + h / 2 + fs * .36, base, fs if u > 40 else fs - 6))
        xe = lw + k * u
        b += (f'<path d="M{xe + 6:.1f},{y2} h10 v{h} h-10" fill="none" stroke="{INK}" stroke-width="2.4"/>'
              + text(xe + 36, y2 + h / 2 + fs * .4, '?', fs + 4, BLUE))
    else:
        b += f'<rect x="{lw:.1f}" y="{y2}" width="{k * u:.1f}" height="{h}" fill="{FILL_B}" stroke="{INK}" stroke-width="2.2"/>'
        for i in range(1, k):
            b += f'<line x1="{lw + i * u:.1f}" y1="{y2}" x2="{lw + i * u:.1f}" y2="{y2 + h}" stroke="{INK}" stroke-width="1.6" stroke-dasharray="5 4" data-seg="1"/>'
        b += text(lw + k * u / 2, y2 + h / 2 + fs * .36, base * k, fs, extra=f' data-total="{base * k}"').replace(
            '<text ', '<text paint-order="stroke" stroke="#fff" stroke-width="7" ', 1)
    return svg(W, y2 + h + 6, b)


def bar(whole, parts, w=320, h=52, fs=26):
    """A part-whole bar model: the whole on top, the parts under it sized by value. whole is a label; parts are
    (value, label) pairs, a label '?' drawn blue. Labels carry data-whole / data-part."""
    W = w - 12
    tot = sum(v for v, _ in parts)
    x0, y1, y2 = 6, 6, 6 + h + 10
    b = (f'<rect x="{x0}" y="{y1}" width="{W}" height="{h}" fill="{FILL_W}" stroke="{INK}" stroke-width="2.4"/>'
         + text(x0 + W / 2, y1 + h / 2 + fs * .36, whole, fs, BLUE if whole == '?' else INK, extra=f' data-whole="{whole}"'))
    x = x0
    for v, lab in parts:
        pw = W * v / tot
        b += (f'<rect x="{x:.1f}" y="{y2}" width="{pw:.1f}" height="{h}" fill="{FILL_A}" stroke="{INK}" stroke-width="2.4"/>'
              + text(x + pw / 2, y2 + h / 2 + fs * .36, lab, fs, BLUE if lab == '?' else INK, extra=f' data-part="{lab}"'))
        x += pw
    return svg(w, y2 + h + 6, b)


def two_bars(top, bot, w=330, h=50, fs=26):
    """Two bars of the same length, each split into 2 parts: top = [(v, label), (v, label)], bot the same (a label '?'
    drawn blue). For 36 + 45 = 35 + ?: the totals are equal. Labels carry data-r (row) and data-p (part)."""
    W = w - 12
    tot = sum(v for v, _ in top)
    b = ''
    for r, row in enumerate((top, bot)):
        y = 6 + r * (h + 12)
        x = 6
        for p, (v, lab) in enumerate(row):
            pw = W * v / tot
            b += (f'<rect x="{x:.1f}" y="{y}" width="{pw:.1f}" height="{h}" fill="{(FILL_A, FILL_B)[p]}" stroke="{INK}" stroke-width="2.4"/>'
                  + text(x + pw / 2, y + h / 2 + fs * .36, lab, fs, BLUE if lab == '?' else INK, extra=f' data-r="{r}" data-p="{lab}"'))
            x += pw
    return svg(w, 6 + 2 * h + 12 + 6, b)


def round_lines(vals, unit=1000, w=320, fs=22):
    """One short number line per value, from the thousand below to the thousand above with the halfway tick mark, and an
    orange arrow to the value: which thousand is it closer to?"""
    x0, x1 = 34, w - 34
    rowh = fs * 2 + 50
    b = ''
    for k, v in enumerate(vals):
        lo = v // unit * unit; hi = lo + unit
        X = lambda q: x0 + (x1 - x0) * (q - lo) / unit
        y = k * rowh + fs + 30
        b += f'<line x1="{x0 - 12}" y1="{y}" x2="{x1 + 12}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
        for i in range(11):
            q = lo + i * unit // 10
            b += f'<line x1="{X(q):.1f}" y1="{y - (12 if i in (0, 5, 10) else 6)}" x2="{X(q):.1f}" y2="{y + (12 if i in (0, 5, 10) else 6)}" stroke="{INK}" stroke-width="{2.6 if i in (0, 10) else 1.5}"/>'
        for q in (lo, hi):
            b += text(X(q), y + 14 + fs, f'{q:,}', fs, extra=f' data-end="{q}"')
        xv = X(v)
        b += (text(xv, y - 26, f'{v:,}', fs, ORANGE, extra=f' data-val="{v}"')
              + f'<polygon points="{xv - 7:.1f},{y - 18} {xv + 7:.1f},{y - 18} {xv:.1f},{y - 5}" fill="{ORANGE}"/>')
    return svg(w, len(vals) * rowh, b)


def jump_line(a, jumps, fs=24, w=360):
    """An empty number line for a mental jump: start at a, then the jumps [(size, label)] left to right or back; the
    end is an empty blue box. Marks carry data-m."""
    pts = [a]
    for d, _ in jumps: pts.append(pts[-1] + d)
    lo, hi = min(pts), max(pts)
    x0, x1 = 50, w - 50
    X = lambda v: x0 + (x1 - x0) * (v - lo) / ((hi - lo) or 1)
    y = 70
    b = f'<line x1="{x0 - 34}" y1="{y}" x2="{x1 + 34}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    b += f'<line x1="{X(a):.1f}" y1="{y - 11}" x2="{X(a):.1f}" y2="{y + 11}" stroke="{INK}" stroke-width="2.6"/>' + text(X(a), y + 14 + fs, f'{a:,}', fs, extra=f' data-m="{a}"')
    for i, (d, lab) in enumerate(jumps):
        p, q = pts[i], pts[i + 1]
        xa, xc = X(p), X(q)
        mid = (xa + xc) / 2
        hgt = 48 if abs(xc - xa) > 60 else 26
        b += (f'<path d="M{xa:.1f},{y - 4} Q{mid:.1f},{y - hgt * 1.6:.1f} {xc:.1f},{y - 4}" fill="none" stroke="{ORANGE}" stroke-width="3" data-j="{d}"/>'
              f'<polygon points="{jump_heads.points(xa, y - 4, mid, y - hgt * 1.6, xc, y - 4, 3)}" fill="{ORANGE}"/>'
              + text(mid, y - hgt * .8 - 6, lab, fs * .9, ORANGE))
        b += f'<line x1="{xc:.1f}" y1="{y - 11}" x2="{xc:.1f}" y2="{y + 11}" stroke="{INK}" stroke-width="2.6"/>'
    xe = X(pts[-1])
    b += f'<rect x="{xe - 36:.1f}" y="{y + 16}" width="72" height="{fs * 1.4:.1f}" rx="5" fill="#fff" stroke="{BLUE}" stroke-width="2.6"/>'
    return svg(w, y + 22 + fs * 1.4, b)


def rows_of(n, d, s=30, col='#d62828'):
    """n counters in rows of d (the last row may be short), each <circle data-obj data-row>."""
    p = s * 1.2
    rows = -(-n // d)
    b = ''.join(f'<circle cx="{8 + p / 2 + (i % d) * p:.1f}" cy="{8 + p / 2 + (i // d) * p:.1f}" r="{s / 2:.1f}" fill="{col}" stroke="{INK}" '
                f'stroke-width="1.6" data-obj="1" data-row="{i // d}"/>' for i in range(n))
    return svg(16 + d * p, 16 + rows * p, b)


def scaled_rows(rows, w=330, h=48, fs=24):
    """Bars on one scale, one per row, each split into parts: rows = [[(value, label), ...], ...]. Longer means more.
    Labels carry data-r (the row) and data-v (the value)."""
    W = w - 12
    big = max(sum(v for v, _ in r) for r in rows)
    b = ''
    for i, row in enumerate(rows):
        y = 6 + i * (h + 12)
        x = 6
        for p, (v, lab) in enumerate(row):
            pw = W * v / big
            b += (f'<rect x="{x:.1f}" y="{y}" width="{pw:.1f}" height="{h}" fill="{(FILL_A, FILL_B, FILL_W)[p % 3]}" stroke="{INK}" stroke-width="2.4"/>'
                  + text(x + pw / 2, y + h / 2 + fs * .36, lab, fs, extra=f' data-r="{i}" data-v="{v}"'))
            x += pw
    return svg(w, 6 + len(rows) * (h + 12), b)
