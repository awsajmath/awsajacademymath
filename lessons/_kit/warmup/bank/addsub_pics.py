"""Pictures for the Addition and Subtraction bank (addsub.py). Our own drawings, in the lessons' style (base 10 in
slide colors: green hundreds, yellow tens, red ones; added pieces blue; place value counters; number lines with jumps;
bar models; a function machine; a hundred grid).

Every counted piece carries data-v (its value: 100, 10 or 1) and, when it is crossed out, data-x="1", so solve() can
count what the picture really shows (count_value). Fonts are 18 or more in the drawing's own units, and drawings are
wide (about 2.5 to 4.5 wide to 1 high) so they fill the warm-up and homework cards.

Grade 3 adds a place value chart with counters (pv_chart), fraction bars for subtracting from whole amounts
(frac_wholes) and a comparison bar model (compare_bars, used by Grade 1 too). Grade 1 adds small groups of cubes
(cube_groups).
"""
import re
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import jump_heads  # noqa: E402

FONT = 'font-family="Andika, sans-serif"'
INK, BLUE, ORANGE = '#222', '#1F4E8C', '#D9731A'
FLAT, ROD, CUBE, ADD = '#8cc63f', '#f2c300', '#d62828', '#4fa3e0'


def svg(w, h, body):
    w, h = round(w), round(h)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'


def text(x, y, t, fs=24, fill=INK, bold=True, anchor='middle'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{fs}"{" font-weight=\"700\"" if bold else ""} fill="{fill}" '
            f'text-anchor="{anchor}">{t}</text>')


def cross(x, y, w, h):
    d = min(w, h) * .1
    return (f'<line x1="{x - d:.1f}" y1="{y - d:.1f}" x2="{x + w + d:.1f}" y2="{y + h + d:.1f}" stroke="#111" stroke-width="3"/>'
            f'<line x1="{x - d:.1f}" y1="{y + h + d:.1f}" x2="{x + w + d:.1f}" y2="{y - d:.1f}" stroke="#111" stroke-width="3"/>')


# ---------------------------------------------------------------- base 10
def _flat(x, y, s, col, crossed):
    b = f'<rect x="{x}" y="{y}" width="{10 * s}" height="{10 * s}" fill="{col}" stroke="{INK}" stroke-width="2" data-v="100"{" data-x=\"1\"" if crossed else ""}/>'
    for i in range(1, 10):
        b += (f'<line x1="{x + i * s}" y1="{y}" x2="{x + i * s}" y2="{y + 10 * s}" stroke="#4d7a1c" stroke-width="0.8"/>'
              f'<line x1="{x}" y1="{y + i * s}" x2="{x + 10 * s}" y2="{y + i * s}" stroke="#4d7a1c" stroke-width="0.8"/>')
    return b + (cross(x, y, 10 * s, 10 * s) if crossed else '')


def _rod(x, y, s, col, crossed):
    b = f'<rect x="{x}" y="{y}" width="{s}" height="{10 * s}" fill="{col}" stroke="{INK}" stroke-width="2" data-v="10"{" data-x=\"1\"" if crossed else ""}/>'
    for i in range(1, 10):
        b += f'<line x1="{x}" y1="{y + i * s}" x2="{x + s}" y2="{y + i * s}" stroke="#8a6d00" stroke-width="0.9"/>'
    return b + (cross(x, y + 3 * s, s, 4 * s) if crossed else '')


def _cube(x, y, s, col, crossed):
    return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{col}" stroke="{INK}" stroke-width="2" data-v="1"{" data-x=\"1\"" if crossed else ""}/>'
            + (cross(x, y, s, s) if crossed else ''))


def blocks_body(x, n, s=13, add=0, take=0):
    """Base 10 for n (flats, rods, cubes) starting at x; `add` more (as h, t, o pieces) drawn blue after each kind;
    `take` pieces (as a number, no exchange) crossed out from the end of each kind. Returns (body, right edge)."""
    h, t, o = n // 100, n // 10 % 10, n % 10
    ah, at, ao = add // 100, add // 10 % 10, add % 10
    th, tt, to = take // 100, take // 10 % 10, take % 10
    b, y0 = '', 4
    for i in range(h + ah):
        b += _flat(x, y0, s, FLAT if i < h else ADD, h - th <= i < h)
        x += 10 * s + 8
    if h + ah: x += 6
    for i in range(t + at):
        b += _rod(x, y0, s, ROD if i < t else ADD, t - tt <= i < t)
        x += s + 6
    if t + at: x += 8
    groups = ((o - to, CUBE, False), (to, CUBE, True), (ao, ADD, False))
    first = True
    for n_, col, xd in groups:                                  # cubes in columns of 5, from the bottom: kept, crossed, added
        if not n_: continue
        if not first: x += 6
        first = False
        for i in range(n_):
            cx = x + (i // 5) * (s + 6)
            cy = y0 + 10 * s - (i % 5 + 1) * (s + 6) + 6
            b += _cube(cx, cy, s, col, xd)
        x += ((n_ + 4) // 5) * (s + 6)
    return b, x


def rods(n, take=0, s=13):
    """n tens rods in a row (no flat, even past 10 tens: 15 tens for 150 − 60), the last `take` crossed out."""
    b, x = '', 4
    for i in range(n):
        b += _rod(x, 4, s, ROD, i >= n - take)
        x += s + 6
    return svg(x + 2, 10 * s + 8, b)


def blocks(n, add=0, take=0, s=13):
    b, x = blocks_body(4, n, s, add, take)
    return svg(x + 2, 10 * s + 8, b)


def blocks_sum(nums, op='+', s=12):
    """Base 10 groups with + (or −) between them: 34 + 25 drawn as two groups."""
    b, x = '', 4
    for i, n in enumerate(nums):
        if i:
            b += text(x + 16, 4 + 5 * s + 14, op, 40)
            x += 34
        bb, x = blocks_body(x, n, s)
        b += bb
        x += 6
    return svg(x, 10 * s + 8, b)


# ---------------------------------------------------------------- place value counters (hundreds)
def counters_sum(groups, op='+', take=0, r=30):
    """Groups of 100 counters (green, labeled 100) in rows of up to 3, with + between; `take` counters crossed out at
    the end of group 1. Compact (about 2:1) so it reads on a homework card."""
    b, x, per = '', 6, 3
    d = 2 * r + 8
    rows = max((k + per - 1) // per for k in groups)
    H = 6 + rows * d + 2
    for gi, k in enumerate(groups):
        if gi:
            b += text(x + 18, H / 2 + 14, op, 44)
            x += 38
        cols = min(k, per)
        for i in range(k):
            cx = x + r + (i % per) * d
            cy = 6 + r + (i // per) * d
            crossed = gi == 0 and i >= k - take
            b += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{"#b9dcb6" if crossed else "#3f9b3a"}" stroke="{INK}" stroke-width="2" data-v="100"'
                  + (' data-x="1"' if crossed else '') + '/>')
            if crossed:                                    # pale counter, the X behind a dark label: 100 still reads
                b += cross(cx - r * .75, cy - r * .75, r * 1.5, r * 1.5)
                b += text(cx, cy + 8, '100', 22, INK).replace('<text ', '<text stroke="#fff" stroke-width="5" paint-order="stroke" ', 1)
            else:
                b += text(cx, cy + 8, '100', 22, '#fff')
        x += cols * d + 4
    return svg(x + 4, H, b)


def count_value(s):
    """The value a picture shows: every piece with data-v that is not crossed out."""
    tot = 0
    for m in re.finditer(r'<(?:rect|circle)\b[^>]*\bdata-v="(\d+)"([^>]*)>', s or ''):
        if 'data-x="1"' not in m.group(0): tot += int(m.group(1))
    return tot


def count_crossed(s):
    return sum(int(m.group(1)) for m in re.finditer(r'<(?:rect|circle)\b[^>]*\bdata-v="(\d+)"[^>]*data-x="1"[^>]*>', s or ''))


def count_groups(s):
    """Values of the groups in a blocks_sum picture, split at the + signs (in drawing order)."""
    out, cur = [], 0
    for m in re.finditer(r'<rect\b[^>]*\bdata-v="(\d+)"[^>]*>|<text\b[^>]*>([+−])</text>', s or ''):
        if m.group(2):
            out.append(cur); cur = 0
        else:
            cur += int(m.group(1))
    return out + [cur]


# ---------------------------------------------------------------- number line with jumps
def jump_line(marks, jumps, unknown=None, tick=1, w=340, fs=28, labels=True):
    """A number line from min(marks) to max(marks): tick marks every `tick`, the marks labeled underneath (the unknown one
    as a box with ?; a label too close to the one before drops to a second row), and jumps [(from, to, label)] as
    orange arcs above with their labels (label '' = no label). Compact: about 1.7 wide to 1 high."""
    lo, hi = min(marks), max(marks)
    x0, x1 = 40, w - 40
    X = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    arc = lambda a, c: min(46, abs(X(c) - X(a)) * .3 + 18)
    hmax = max([arc(a, c) for a, c, _ in jumps] + [0])
    y = 12 + hmax + (fs + 4)
    b = f'<line x1="{x0 - 26}" y1="{y}" x2="{x1 + 26}" y2="{y}" stroke="{INK}" stroke-width="3.4"/>'
    nt = (hi - lo) // tick
    for i in range(nt + 1):
        v = lo + i * tick
        big = v in marks
        b += f'<line x1="{X(v):.1f}" y1="{y - (14 if big else 9)}" x2="{X(v):.1f}" y2="{y + (14 if big else 9)}" stroke="{INK}" stroke-width="{3 if big else 1.8}"/>'
    last_x, row, bottom = -1e9, 0, y
    for v in sorted(marks):
        lw = fs * .62 * max(2, len(f'{v:,}')) + (16 if v == unknown else 4)
        row = 1 if X(v) - lw / 2 < last_x + 14 and row == 0 else 0
        ty = y + 18 + row * (fs * 1.6)
        if row: b += f'<line x1="{X(v):.1f}" y1="{y + 14}" x2="{X(v):.1f}" y2="{ty - 2:.1f}" stroke="#888" stroke-width="1.5"/>'
        if v == unknown:
            b += (f'<rect x="{X(v) - lw / 2:.1f}" y="{ty:.1f}" width="{lw:.1f}" height="{fs * 1.4:.1f}" rx="5" fill="#fff" stroke="{BLUE}" stroke-width="2.6" data-mark="?"/>'
                  + text(X(v), ty + fs * 1.08, '?', fs, BLUE))
            bottom = max(bottom, ty + fs * 1.4)
        elif labels:
            b += text(X(v), ty + fs * .95, f'{v:,}', fs).replace('<text ', f'<text data-mark="{v}" ', 1)
            bottom = max(bottom, ty + fs * 1.2)
        last_x = X(v) + lw / 2
    for a, c, lab in jumps:
        xa, xc = X(a), X(c)
        hg = arc(a, c)
        mid = (xa + xc) / 2
        b += (f'<path d="M{xa:.1f},{y - 5} Q{mid:.1f},{y - hg * 1.9:.1f} {xc:.1f},{y - 5}" fill="none" stroke="{ORANGE}" stroke-width="3.6" data-jump="{a},{c}"/>'
              f'<polygon points="{jump_heads.points(xa, y - 5, mid, y - hg * 1.9, xc, y - 5, 3.6)}" fill="{ORANGE}"/>')
        if lab: b += text(mid, y - hg - 6, lab, fs, ORANGE)
    return svg(w, bottom + 6, b)


def round_pair(vals, unit=10, w=300, fs=26):
    """One short number line per value, from the ten (or hundred) below to the one above, an orange arrow down to the
    value: which is it closer to? Stacked, so the drawing stays about 1.4 wide to 1 high."""
    x0, x1 = 40, w - 40
    rowh = fs * 2 + 52
    b = ''
    for k, v in enumerate(vals):
        lo = v // unit * unit; hi = lo + unit
        X = lambda q: x0 + (x1 - x0) * (q - lo) / unit
        y = k * rowh + fs + 34
        b += f'<line x1="{x0 - 14}" y1="{y}" x2="{x1 + 14}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
        for i in range(11):
            q = lo + i * unit // 10
            big = i in (0, 5, 10)
            b += f'<line x1="{X(q):.1f}" y1="{y - (13 if big else 7)}" x2="{X(q):.1f}" y2="{y + (13 if big else 7)}" stroke="{INK}" stroke-width="{2.8 if i in (0, 10) else 1.6}"/>'
        for q in (lo, hi):
            b += text(X(q), y + 16 + fs, f'{q:,}', fs).replace('<text ', f'<text data-end="{q}" ', 1)
        xv = X(v)
        b += (text(xv, y - 30, f'{v:,}', fs, ORANGE).replace('<text ', f'<text data-val="{v}" ', 1)
              + f'<line x1="{xv:.1f}" y1="{y - 26}" x2="{xv:.1f}" y2="{y - 14}" stroke="{ORANGE}" stroke-width="3"/>'
              f'<polygon points="{xv - 7:.1f},{y - 16} {xv + 7:.1f},{y - 16} {xv:.1f},{y - 4}" fill="{ORANGE}"/>')
    return svg(w, len(vals) * rowh, b)


# ---------------------------------------------------------------- bar model
def bar(whole, parts, w=300, h=58, fs=28):
    """A bar model: the whole bar on top, the parts below sized by value. A part or whole given as '?' is unknown;
    parts are (value, label) pairs so an unknown part still gets its true size."""
    W = w - 12
    vals = [p[0] for p in parts]
    tot = sum(vals)
    x0, y1, y2 = 6, 6, 6 + h + 10
    wl = whole if isinstance(whole, str) else f'{whole:,}'
    b = (f'<rect x="{x0}" y="{y1}" width="{W}" height="{h}" fill="#fff8e1" stroke="{INK}" stroke-width="2.4"/>'
         + text(x0 + W / 2, y1 + h / 2 + fs * .36, wl, fs, BLUE if wl == '?' else INK).replace('<text ', f'<text data-whole="{wl}" ', 1))
    x = x0
    for v, lab in parts:
        pw = W * v / tot
        pf = min(fs, (pw - 3) / (len(str(lab)) * .57))        # a label wider than its part gets smaller
        b += (f'<rect x="{x:.1f}" y="{y2}" width="{pw:.1f}" height="{h}" fill="#d6ecd0" stroke="{INK}" stroke-width="2.4"/>'
              + text(x + pw / 2, y2 + h / 2 + pf * .36, lab, round(pf, 1) if pf < fs else fs, BLUE if lab == '?' else INK).replace('<text ', f'<text data-part="{lab}" ', 1))
        x += pw
    return svg(w, y2 + h + 6, b)


# ---------------------------------------------------------------- function machine
def machine(inp, op, out, fs=30):
    """in box (top left) -> machine (middle, showing op) -> out box (bottom right); the unknown one is '?'.
    Laid out on a diagonal so it is about 1.6 wide to 1 high."""
    def box(x, y, v, unknown):
        return (f'<rect x="{x}" y="{y}" width="112" height="56" rx="8" fill="#fff" stroke="{BLUE if unknown else INK}" stroke-width="{3 if unknown else 2.4}"/>'
                + text(x + 56, y + 28 + fs * .36, v, fs, BLUE if unknown else INK))
    b = box(6, 6, inp, inp == '?')
    b += (f'<polyline points="62,62 62,113 110,113" fill="none" stroke="{INK}" stroke-width="3.5"/>'
          f'<polygon points="126,113 110,105 110,121" fill="{INK}"/>')
    b += (f'<rect x="126" y="70" width="140" height="88" rx="14" fill="#fde08a" stroke="{INK}" stroke-width="3" data-op="{op}"/>'
          f'<circle cx="144" cy="84" r="5" fill="{INK}"/><circle cx="248" cy="84" r="5" fill="{INK}"/>'
          + text(196, 114 + fs * .36 + 4, op, fs + 2))
    b += (f'<polyline points="266,113 306,113 306,156" fill="none" stroke="{INK}" stroke-width="3.5"/>'
          f'<polygon points="306,172 298,156 314,156" fill="{INK}"/>')
    b += box(250, 172, out, out == '?')
    return svg(368, 234, b)


# ---------------------------------------------------------------- hundred grid
def hundred_grid(k, cell=20):
    """A 10 by 10 grid with the first k squares shaded (row by row): k shaded, 100 − k not."""
    b = ''
    for i in range(100):
        r_, c = divmod(i, 10)
        x, y = 4 + c * cell, 4 + r_ * cell
        b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{"#4fa3e0" if i < k else "#fff"}" stroke="{INK}" stroke-width="1.4" data-sq="{1 if i < k else 0}"/>'
    b += f'<rect x="4" y="4" width="{10 * cell}" height="{10 * cell}" fill="none" stroke="{INK}" stroke-width="3"/>'
    return svg(8 + 10 * cell, 8 + 10 * cell, b)


def count_squares(s):
    sq = re.findall(r'data-sq="([01])"', s or '')
    return sq.count('1'), sq.count('0')


# ---------------------------------------------------------------- ten frames (review: PK, K, G1)
def frames(a, b=0, crossed=0, cell=34):
    """One or two ten frames (two, one under the other, when a + b > 10): a red counters, then b yellow; the last `crossed` red ones crossed
    out (take away). Each counter has data-v="1" (and data-x="1" when crossed)."""
    n = a + b
    nf = 2 if n > 10 else 1
    body = ''
    for f in range(nf):
        y0 = 4 + f * (2 * cell + 16)                          # a second frame goes under the first
        for i in range(10):
            c, r_ = i % 5, i // 5
            x, y = 4 + c * cell, y0 + r_ * cell
            body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            k = f * 10 + i
            if k < n:
                cx, cy = x + cell / 2, y + cell / 2
                xd = a - crossed <= k < a
                body += (f'<circle cx="{cx}" cy="{cy}" r="{cell * .36:.1f}" fill="{"#d62828" if k < a else "#f2c300"}" stroke="{INK}" stroke-width="1.5" data-v="1"'
                         f'{" data-x=\"1\"" if xd else ""}/>')
                if xd:
                    d = cell * .3
                    body += (f'<line x1="{cx - d}" y1="{cy - d}" x2="{cx + d}" y2="{cy + d}" stroke="#111" stroke-width="3"/>'
                             f'<line x1="{cx - d}" y1="{cy + d}" x2="{cx + d}" y2="{cy - d}" stroke="#111" stroke-width="3"/>')
    return svg(8 + 5 * cell, 8 + nf * 2 * cell + (nf - 1) * 16, body)


def count_colors(s):
    """(red, yellow) counters in a frames() picture, crossed ones included."""
    return (len(re.findall(r'fill="#d62828"[^>]*data-v="1"', s)), len(re.findall(r'fill="#f2c300"[^>]*data-v="1"', s)))


def min_h_mm(s):
    """The smallest print height (mm) at which the picture still reads: labels at least 3.5 mm, base 10 cubes and
    grid squares at least 2.5 mm, ten frame cells at least 6 mm; never under 15 mm."""
    m = re.search(r'viewBox="[-0-9.]+ [-0-9.]+ [0-9.]+ ([0-9.]+)"', s)
    H = float(m.group(1)) if m else 100.0
    need = [15.0]
    fs = [float(x) for x in re.findall(r'font-size="([0-9.]+)"', s)]
    if fs: need.append(3.5 * H / min(fs))
    cubes = [float(w) for w in re.findall(r'<rect\b[^>]*\swidth="([0-9.]+)"[^>]*data-v="1"', s)]
    if cubes: need.append(2.5 * H / min(cubes))
    sq = re.findall(r'<rect\b[^>]*\swidth="([0-9.]+)"[^>]*data-sq=', s)
    if sq: need.append(2.5 * H / float(sq[0]))
    pv = [float(r) for r in re.findall(r'<circle\b[^>]*\sr="([0-9.]+)"[^>]*data-pv=', s)]
    if pv: need.append(3.0 * H / (2 * min(pv)))                 # place value counters at least 3 mm across
    fp = re.findall(r'<rect\b[^>]*\swidth="([0-9.]+)" height="([0-9.]+)"[^>]*data-fp=', s)
    if fp: need.append(max(4.0 * H / min(float(w) for w, _ in fp), 6.0 * H / min(float(h) for _, h in fp)))
    return int(-(-max(need) // 1))


# ---------------------------------------------------------------- Grade 3: place value chart with counters
PV_COL = {1000: '#7b4fa0', 100: '#3f9b3a', 10: '#e0a800', 1: '#d62828'}
PV_HEAD = {1000: '1,000s', 100: '100s', 10: '10s', 1: '1s'}


def pv_chart(n, add=0, take=0, places=None, r=11, fs=22):
    """A place value chart (1,000s, 100s, 10s, 1s) with a counter for each unit of n, in the column's color; `add`
    more drawn blue after them; `take` (no exchange) crossed out from the end of each column. Counters sit 3 to a row
    (4 to a row when a column holds more than 9, as after adding with an exchange). Every counter has data-v (its
    value) and data-pv, and data-x="1" when crossed out, so count_value() reads what the chart shows."""
    places = places or (4 if max(n, n + add) >= 1000 else 3)
    cols = [1000, 100, 10, 1][4 - places:]
    d = 2 * r + 4
    cnt = {p: n // p % 10 + add // p % 10 for p in cols}
    per = 3 if max(cnt.values()) <= 9 else 4
    rows = max(1, max((c + per - 1) // per for c in cnt.values()))
    cw = per * d + 12
    head = fs + 12
    W, H = len(cols) * cw + 8, head + rows * d + 14
    b = (f'<rect x="4" y="4" width="{W - 8}" height="{H - 8}" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
         f'<line x1="4" y1="{head + 4}" x2="{W - 4}" y2="{head + 4}" stroke="{INK}" stroke-width="2"/>')
    for ci, p in enumerate(cols):
        x0 = 4 + ci * cw
        if ci: b += f'<line x1="{x0}" y1="4" x2="{x0}" y2="{H - 4}" stroke="{INK}" stroke-width="2"/>'
        b += text(x0 + cw / 2, 4 + fs + 2, PV_HEAD[p], fs)
        k, tk, ad = n // p % 10, take // p % 10, add // p % 10
        for i in range(k + ad):
            cx = x0 + 6 + r + 2 + (i % per) * d
            cy = head + 4 + 7 + r + 2 + (i // per) * d
            crossed = k - tk <= i < k
            col = ADD if i >= k else PV_COL[p]
            b += (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{"#e6e6e6" if crossed else col}" stroke="{INK}" '
                  f'stroke-width="1.6" data-v="{p}" data-pv="1"' + (' data-x="1"' if crossed else '') + '/>')
            if crossed: b += cross(cx - r * .8, cy - r * .8, r * 1.6, r * 1.6)
    return svg(W, H, b)


# ---------------------------------------------------------------- Grade 3: fraction bars, one per whole
def frac_wholes(w, n, d, W=260, h=40):
    """w bars (one for each whole), each cut into d equal parts and all shaded; the last n parts crossed out (taken
    away). Each part has data-fp and data-d (and data-x="1" when crossed), so the parts left can be counted."""
    pw = (W - 8) / d
    b, k = '', 0
    total = w * d
    for i in range(w):
        y = 4 + i * (h + 12)
        for j in range(d):
            x = 4 + j * pw
            crossed = k >= total - n
            b += (f'<rect x="{x:.1f}" y="{y}" width="{pw:.1f}" height="{h}" fill="{"#eef5fb" if crossed else "#7cc0ea"}" '
                  f'stroke="{INK}" stroke-width="2" data-fp="1" data-d="{d}"' + (' data-x="1"' if crossed else '') + '/>')
            if crossed: b += cross(x + pw * .18, y + h * .18, pw * .64, h * .64)
            k += 1
        b += f'<rect x="4" y="{y}" width="{W - 8}" height="{h}" fill="none" stroke="{INK}" stroke-width="3.2"/>'
    return svg(W, 4 + w * (h + 12) - 4, b)


def count_parts(s):
    """(parts not crossed out, parts in one whole) in a frac_wholes() picture."""
    parts = re.findall(r'<rect\b[^>]*data-fp="1"[^>]*>', s or '')
    left = sum(1 for p in parts if 'data-x="1"' not in p)
    d = int(re.search(r'data-d="(\d+)"', parts[0]).group(1))
    return left, d


# ---------------------------------------------------------------- Grade 3: comparison bar model
def compare_bars(top, bot, diff, names=('', ''), W=380, h=50, fs=26):
    """Two bars for a comparison: the top bar (the greater amount) and the bottom bar (the smaller one) with a dashed
    piece for the difference. top, bot and diff are (value, label) pairs; a label '?' is the unknown, drawn blue.
    names: short words drawn left of each bar."""
    nw = 92 if any(names) else 0
    L = W - nw - 10
    tv, bv, dv = top[0], bot[0], diff[0]
    X = lambda v: L * v / tv
    y1, y2 = 6, 6 + h + 14
    x0 = 4 + nw
    b = ''
    for y, nm in ((y1, names[0]), (y2, names[1])):
        if nm: b += text(4, y + h / 2 + 8, nm, 22, anchor='start')

    def lab(x, y, w_, t, key):
        return text(x + w_ / 2, y + h / 2 + fs * .36, t, fs, BLUE if t == '?' else INK).replace('<text ', f'<text data-{key}="{t}" ', 1)
    b += f'<rect x="{x0}" y="{y1}" width="{L:.1f}" height="{h}" fill="#fff8e1" stroke="{INK}" stroke-width="2.4"/>' + lab(x0, y1, L, top[1], 'top')
    b += f'<rect x="{x0}" y="{y2}" width="{X(bv):.1f}" height="{h}" fill="#d6ecd0" stroke="{INK}" stroke-width="2.4"/>' + lab(x0, y2, X(bv), bot[1], 'bot')
    b += (f'<rect x="{x0 + X(bv):.1f}" y="{y2}" width="{X(dv):.1f}" height="{h}" fill="#fff" stroke="{BLUE}" stroke-width="2.4" stroke-dasharray="7 5"/>'
          + lab(x0 + X(bv), y2, X(dv), diff[1], 'diff'))
    return svg(W, y2 + h + 6, b)


# ---------------------------------------------------------------- Grade 1: small groups of cubes
def cube_groups(nums, s=24, op='+'):
    """1-digit groups of cubes (columns of up to 5, from the bottom), one color per group, with + between: 6 + 4 + 3.
    Only 5 cubes high, so it stays compact. Every cube has data-v="1"."""
    cols = [CUBE, ROD, ADD, FLAT]
    b, x = '', 4
    H = 5 * (s + 5) + 8
    for gi, n in enumerate(nums):
        if gi:
            b += text(x + 16, H / 2 + 14, op, 40)
            x += 34
        for i in range(n):
            cx = x + (i // 5) * (s + 5)
            cy = H - 4 - (i % 5 + 1) * (s + 5) + 5
            b += _cube(cx, cy, s, cols[gi % len(cols)], False)
        x += ((n + 4) // 5) * (s + 5) + 2
    return svg(x + 4, H, b)
