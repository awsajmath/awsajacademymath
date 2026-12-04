"""Pictures for the Addition and Subtraction bank (addsub.py). Our own drawings, in the lessons' style (base 10 in
slide colors: green hundreds, yellow tens, red ones; added pieces blue; place value counters; number lines with jumps;
bar models; a function machine; a hundred grid).

Every counted piece carries data-v (its value: 100, 10 or 1) and, when it is crossed out, data-x="1", so solve() can
count what the picture really shows (count_value). Fonts are 18 or more in the drawing's own units, and drawings are
wide (about 2.5 to 4.5 wide to 1 high) so they fill the warm-up and homework cards.
"""
import re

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
    for i in range(o + ao):                                     # cubes in columns of 5, from the bottom
        cx = x + (i // 5) * (s + 6)
        cy = y0 + 10 * s - (i % 5 + 1) * (s + 6) + 6
        b += _cube(cx, cy, s, CUBE if i < o else ADD, o - to <= i < o)
    if o + ao: x += ((o + ao + 4) // 5) * (s + 6)
    return b, x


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
def counters_sum(groups, op='+', take=0, r=26):
    """Groups of 100 counters (green, labeled 100) with + between; `take` counters crossed out at the end of group 1."""
    b, x, per = '', 6, 3
    d = 2 * r + 8
    for gi, k in enumerate(groups):
        if gi:
            b += text(x + 16, 6 + per * d / 2 + 12, op, 40)
            x += 34
        for i in range(k):
            cx = x + r + (i // per) * d
            cy = 6 + r + (i % per) * d
            crossed = gi == 0 and i >= k - take
            b += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#3f9b3a" stroke="{INK}" stroke-width="2" data-v="100"'
                  f'{" data-x=\"1\"" if crossed else ""}/>' + text(cx, cy + 7, '100', 19, '#fff'))
            if crossed: b += cross(cx - r * .75, cy - r * .75, r * 1.5, r * 1.5)
        x += ((k + per - 1) // per) * d + 4
    return svg(x + 4, 6 + per * d + 2, b)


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
def jump_line(marks, jumps, unknown=None, tick=1, w=480, fs=24, labels=True):
    """A number line from min(marks) to max(marks): ticks every `tick`, the marks labeled underneath (the unknown one
    as a box with ?), and jumps [(from, to, label)] as orange arcs above with their labels (label '' = no label).
    data-mark / data-jump attributes let solve() read it back."""
    lo, hi = min(marks), max(marks)
    x0, x1 = 44, w - 44
    X = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    hmax = 0
    for a, c, _ in jumps: hmax = max(hmax, min(70, abs(X(c) - X(a)) * .35 + 26))
    y = 30 + hmax + (fs + 6)
    b = f'<line x1="{x0 - 26}" y1="{y}" x2="{x1 + 26}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    nt = (hi - lo) // tick
    for i in range(nt + 1):
        v = lo + i * tick
        big = v in marks
        b += f'<line x1="{X(v):.1f}" y1="{y - (13 if big else 8)}" x2="{X(v):.1f}" y2="{y + (13 if big else 8)}" stroke="{INK}" stroke-width="{2.6 if big else 1.6}"/>'
    for v in marks:
        if v == unknown:
            bw = fs * .62 * max(2, len(str(v))) + 16
            b += (f'<rect x="{X(v) - bw / 2:.1f}" y="{y + 18}" width="{bw:.1f}" height="{fs * 1.5:.1f}" rx="5" fill="#fff" stroke="{BLUE}" stroke-width="2.4" data-mark="?"/>'
                  + text(X(v), y + 18 + fs * 1.1, '?', fs, BLUE))
        elif labels:
            b += text(X(v), y + 20 + fs, f'{v:,}', fs).replace('<text ', f'<text data-mark="{v}" ', 1)
    for a, c, lab in jumps:
        xa, xc = X(a), X(c)
        hg = min(70, abs(xc - xa) * .35 + 26)
        mid = (xa + xc) / 2
        sg = 1 if c > a else -1
        b += (f'<path d="M{xa:.1f},{y - 5} Q{mid:.1f},{y - hg * 1.9:.1f} {xc:.1f},{y - 5}" fill="none" stroke="{ORANGE}" stroke-width="3.4" data-jump="{a},{c}"/>'
              f'<polygon points="{xc:.1f},{y - 3} {xc - sg * 13:.1f},{y - 14} {xc - sg * 2:.1f},{y - 18}" fill="{ORANGE}"/>')
        if lab: b += text(mid, y - hg - 6, lab, fs, ORANGE)
    return svg(w, y + 26 + fs * 1.6, b)


def two_arrows(lo, hi, step, vals, w=480, fs=20):
    """A number line lo..hi (a tick every step, every tick labeled) with an orange arrow down to each value in vals,
    the value written above its arrow: where each number sits, for estimating."""
    x0, x1 = 30, w - 30
    X = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    y = fs + 64
    b = f'<line x1="{x0 - 12}" y1="{y}" x2="{x1 + 12}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for v in range(lo, hi + 1, step):
        b += (f'<line x1="{X(v):.1f}" y1="{y - 10}" x2="{X(v):.1f}" y2="{y + 10}" stroke="{INK}" stroke-width="2.2"/>'
              + text(X(v), y + 18 + fs, f'{v:,}', fs, bold=False))
    for v in vals:
        xv = X(v)
        b += (text(xv, fs + 6, f'{v:,}', fs + 4, ORANGE).replace('<text ', f'<text data-val="{v}" ', 1)
              + f'<line x1="{xv:.1f}" y1="{fs + 14}" x2="{xv:.1f}" y2="{y - 14}" stroke="{ORANGE}" stroke-width="3"/>'
              f'<polygon points="{xv - 7:.1f},{y - 22} {xv + 7:.1f},{y - 22} {xv:.1f},{y - 7}" fill="{ORANGE}"/>')
    return svg(w, y + 26 + fs, b)


# ---------------------------------------------------------------- bar model
def bar(whole, parts, w=440, h=54, fs=26):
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
        b += (f'<rect x="{x:.1f}" y="{y2}" width="{pw:.1f}" height="{h}" fill="#d6ecd0" stroke="{INK}" stroke-width="2.4"/>'
              + text(x + pw / 2, y2 + h / 2 + fs * .36, lab, fs, BLUE if lab == '?' else INK).replace('<text ', f'<text data-part="{lab}" ', 1))
        x += pw
    return svg(w, y2 + h + 6, b)


# ---------------------------------------------------------------- function machine
def machine(inp, op, out, fs=30):
    """[in] -> [machine: op] -> [out]; the unknown one is '?'."""
    def box(x, v, unknown):
        bw = 112
        return (f'<rect x="{x}" y="34" width="{bw}" height="58" rx="8" fill="#fff" stroke="{BLUE if unknown else INK}" stroke-width="{3 if unknown else 2.4}"/>'
                + text(x + bw / 2, 34 + 29 + fs * .36, v, fs, BLUE if unknown else INK))
    def arrow(x1, x2):
        return (f'<line x1="{x1}" y1="63" x2="{x2 - 12}" y2="63" stroke="{INK}" stroke-width="3.5"/>'
                f'<polygon points="{x2},63 {x2 - 16},54 {x2 - 16},72" fill="{INK}"/>')
    b = box(6, inp, inp == '?') + arrow(122, 168)
    b += (f'<rect x="172" y="10" width="140" height="106" rx="14" fill="#fde08a" stroke="{INK}" stroke-width="3" data-op="{op}"/>'
          f'<circle cx="196" cy="28" r="6" fill="{INK}"/><circle cx="288" cy="28" r="6" fill="{INK}"/>'
          + text(242, 63 + fs * .36 + 4, op, fs + 2))
    b += arrow(316, 362) + box(366, out, out == '?')
    return svg(484, 126, b)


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
    """One or two ten frames (two when a + b > 10): a red counters, then b yellow; the last `crossed` red ones crossed
    out (take away). Each counter has data-v="1" (and data-x="1" when crossed)."""
    n = a + b
    nf = 2 if n > 10 else 1
    body = ''
    for f in range(nf):
        x0 = 4 + f * (5 * cell + 18)
        for i in range(10):
            c, r_ = i % 5, i // 5
            x, y = x0 + c * cell, 4 + r_ * cell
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
    return svg(8 + nf * 5 * cell + (nf - 1) * 18, 8 + 2 * cell, body)


def count_colors(s):
    """(red, yellow) counters in a frames() picture, crossed ones included."""
    return (len(re.findall(r'fill="#d62828"[^>]*data-v="1"', s)), len(re.findall(r'fill="#f2c300"[^>]*data-v="1"', s)))
