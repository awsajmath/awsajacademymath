"""Drawings for the Fractions, Decimals and Percentages bank (fdp.py). Our own SVG, drawn in the lessons' style
(defs/_yb57.py fline, jug1; defs/_yb36.py bar_parts): thick ink outlines, Andika labels at font 24 or more, one
shading color. Every drawing carries data-* marks (data-p on each part, data-tick on each mark, data-obj on each
object ...) so fdp.solve() can count what the picture really shows.

Sizes: a single picture is about 460 units wide and 1.6 to 2.7 times as wide as it is tall, so it fills a warm-up
card (about 1.45 to 1) and a homework card (about 2.5 to 1). Pictures that are choices of the same kind (bars, pies)
are drawn at ONE width and height so render.composite lays them out at one scale.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import svg  # noqa: E402
import pictures  # noqa: E402

INK = '#222'
SHADE = '#7fb6e8'      # shaded parts (blue)
SHADE2 = '#f6a04d'     # a second added part (orange)
WATER = '#9fd3f2'
RED = '#C62828'
BLUE = '#1F4E8C'
RING = '#1f6fd6'
FONT = 'font-family="Andika, sans-serif"'


def T(x, y, t, fs=30, w='700', fill=INK, anchor='middle', extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}"{extra}>{t}</text>'


def sfrac(x, y, n, d, fs=30, fill=INK):
    """A stacked fraction centered at x; y is the fraction bar's height. data-fr carries 'n/d' for solve()."""
    bw = fs * 0.62 * max(len(str(n)), len(str(d))) + 10
    return (f'<g data-fr="{n}/{d}">' + T(x, y - fs * 0.2, n, fs, fill=fill)
            + f'<line x1="{x - bw / 2:.1f}" y1="{y:.1f}" x2="{x + bw / 2:.1f}" y2="{y:.1f}" stroke="{fill}" stroke-width="{max(2.5, fs / 11):.1f}"/>'
            + T(x, y + fs * 0.95, d, fs, fill=fill) + '</g>')


def qbox(x, y, w=46, h=46):
    """an empty answer box (dashed blue) centered at x, top at y."""
    return f'<rect x="{x - w / 2:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="5" fill="#fff" stroke="{BLUE}" stroke-width="3" stroke-dasharray="7 4" data-q="1"/>'


# ---------------------------------------------------------------- bars, pies, grids
def bar_body(x0, y0, w, h, d, shaded=(), cuts=None, col=SHADE, cols=None, bar=0, cross=()):
    """A bar from (x0, y0), w by h, cut into d parts (equal unless `cuts`, a list of d widths that add to 1).
    shaded: indexes of shaded parts; cols: {index: color} overrides; cross: indexes crossed out (taken away)."""
    ws = cuts or [1 / d] * d
    b, x = '', x0
    for i, f in enumerate(ws):
        pw = w * f
        c = (cols or {}).get(i, col if i in shaded else '#fff')
        s = 's' if (i in shaded or i in (cols or {})) else 'u'
        b += f'<rect x="{x:.1f}" y="{y0:.1f}" width="{pw:.1f}" height="{h:.1f}" fill="{c}" stroke="{INK}" stroke-width="3" data-p="{s}" data-bar="{bar}" data-w="{pw:.2f}"/>'
        if i in cross:
            m = min(pw, h) * .32
            cx, cy = x + pw / 2, y0 + h / 2
            b += (f'<line x1="{cx - m:.1f}" y1="{cy - m:.1f}" x2="{cx + m:.1f}" y2="{cy + m:.1f}" stroke="{INK}" stroke-width="4" data-x="1"/>'
                  f'<line x1="{cx - m:.1f}" y1="{cy + m:.1f}" x2="{cx + m:.1f}" y2="{cy - m:.1f}" stroke="{INK}" stroke-width="4"/>')
        x += pw
    b += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="4.5"/>'
    return b


def bar(d, k=0, cuts=None, w=420, h=130, label=None, fs=34):
    """One bar, the first k of d parts shaded. label (n, d): a stacked fraction under the bar."""
    pad = 20
    b = bar_body(pad, pad, w, h, d, range(k), cuts)
    H = h + 2 * pad
    if label:
        b += sfrac(pad + w / 2, h + pad + 12 + fs * 1.05, label[0], label[1], fs)
        H += fs * 2.3 + 6
    return svg._svg(w + 2 * pad, round(H), b)


def bar_option(d, k, cuts=None, label=None, w=380, h=90, fs=32):
    """A choice bar: every option of one question is drawn with the same w, h (and label or not), so they match."""
    pad = 12
    lw = fs * 2.2 if label else 0
    b = bar_body(pad + lw, pad, w, h, d, range(k), cuts)
    if label: b += sfrac(pad + lw / 2 - 4, pad + h / 2 + fs * .32, label[0], label[1], fs)
    return svg._svg(round(w + lw + 2 * pad), h + 2 * pad, b)


def pie(d, k=0, r=92, pad=12, col=SHADE):
    """A circle cut into d equal parts, k shaded (from 12 o'clock, clockwise)."""
    c = r + pad
    b = ''
    if d == 1:
        b += f'<circle cx="{c}" cy="{c}" r="{r}" fill="{col if k else "#fff"}" stroke="{INK}" stroke-width="3" data-p="{"s" if k else "u"}"/>'
    for i in range(d if d > 1 else 0):
        a0, a1 = 2 * math.pi * i / d - math.pi / 2, 2 * math.pi * (i + 1) / d - math.pi / 2
        x0, y0 = c + r * math.cos(a0), c + r * math.sin(a0)
        x1, y1 = c + r * math.cos(a1), c + r * math.sin(a1)
        big = 1 if a1 - a0 > math.pi else 0
        b += (f'<path d="M{c},{c} L{x0:.1f},{y0:.1f} A{r},{r} 0 {big} 1 {x1:.1f},{y1:.1f} Z" fill="{col if i < k else "#fff"}" '
              f'stroke="{INK}" stroke-width="3" stroke-linejoin="round" data-p="{"s" if i < k else "u"}" data-bar="0"/>')
    b += f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="{INK}" stroke-width="4.5"/>'
    return svg._svg(2 * c, 2 * c, b)


def grid_shape(rows, cols, k=0, cell=64, pad=16):
    """A rectangle cut into rows x cols equal squares; the first k (row by row) shaded."""
    b = ''
    for i in range(rows * cols):
        r, c = divmod(i, cols)
        s = i < k
        b += (f'<rect x="{pad + c * cell}" y="{pad + r * cell}" width="{cell}" height="{cell}" fill="{SHADE if s else "#fff"}" '
              f'stroke="{INK}" stroke-width="3" data-p="{"s" if s else "u"}" data-bar="0"/>')
    b += f'<rect x="{pad}" y="{pad}" width="{cols * cell}" height="{rows * cell}" fill="none" stroke="{INK}" stroke-width="4.5"/>'
    return svg._svg(cols * cell + 2 * pad, rows * cell + 2 * pad, b)


def squares(rows, cols, W=460, H=230):
    """A rectangle in rows and columns of same-size squares (G2 partition lesson), as big as W x H allows."""
    pad = 16
    cell = min((W - 2 * pad) / cols, (H - 2 * pad) / rows, 78)
    x0 = (W - cols * cell) / 2; y0 = (H - rows * cell) / 2
    b = ''
    for r in range(rows):
        for c in range(cols):
            b += f'<rect x="{x0 + c * cell:.1f}" y="{y0 + r * cell:.1f}" width="{cell:.1f}" height="{cell:.1f}" fill="#fde08a" stroke="{INK}" stroke-width="3" data-sq="{r},{c}"/>'
    b += f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{cols * cell:.1f}" height="{rows * cell:.1f}" fill="none" stroke="{INK}" stroke-width="4.5"/>'
    return svg._svg(W, H, b)


def two_bars(d1, k1, d2, k2=0, w=420, h=78, fs=30, lab1=None, lab2=None):
    """Two bars of the SAME whole, one above the other (equivalent fractions as bar models)."""
    pad, gap = 20, 34
    lw = fs * 2.2 if (lab1 or lab2) else 0
    b = bar_body(pad + lw, pad, w, h, d1, range(k1), bar=0) + bar_body(pad + lw, pad + h + gap, w, h, d2, range(k2), bar=1)
    if lab1: b += sfrac(pad + lw / 2 - 4, pad + h / 2 + fs * .32, lab1[0], lab1[1], fs)
    if lab2:
        if lab2 == '?':
            b += T(pad + lw / 2 - 4, pad + h + gap + h / 2 + fs * .36, '?', fs + 8, fill=BLUE)
        else:
            b += sfrac(pad + lw / 2 - 4, pad + h + gap + h / 2 + fs * .32, lab2[0], lab2[1], fs)
    return svg._svg(round(w + lw + 2 * pad), 2 * h + gap + 2 * pad, b)


# ---------------------------------------------------------------- number lines and scales
def nline(d, at=None, wholes=1, labels=None, boxes=(), W=420, fs=30, line=0, y=None, x0=34, bodyonly=False, dot=None):
    """A number line from 0 to `wholes` in parts of 1/d. Whole numbers are labelled under the line. labels: {mark: (n, d)}
    stacked fractions under those marks; boxes: marks with a '?' box; at: a red arrow above that mark; dot: a dot on
    that mark. data-tick on every mark (the mark index), data-line = which line."""
    y = y if y is not None else 70
    n = d * wholes
    step = W / n
    b = f'<line x1="{x0 - 6}" y1="{y}" x2="{x0 + W + 6}" y2="{y}" stroke="{INK}" stroke-width="4.5" data-l="{line}"/>'
    for i in range(n + 1):
        x = x0 + i * step
        whole = i % d == 0
        b += (f'<line x1="{x:.1f}" y1="{y - (22 if whole else 15)}" x2="{x:.1f}" y2="{y + (22 if whole else 15)}" stroke="{INK}" '
              f'stroke-width="{4.5 if whole else 3}" data-tick="{i}" data-line="{line}"/>')
        if i in boxes:
            b += qbox(x, y + 26, 44, 46 if fs < 30 else 54)
        elif labels and i in labels:
            nn, dd = labels[i]
            b += sfrac(x, y + 34 + fs, nn, dd, fs)
        elif whole:
            b += T(x, y + 30 + fs, str(i // d), fs + 4)
    if at is not None:
        xa = x0 + at * step
        b += (f'<g data-arrow="{xa:.1f}" data-line="{line}"><line x1="{xa:.1f}" y1="{y - 62}" x2="{xa:.1f}" y2="{y - 20}" stroke="{RED}" stroke-width="5"/>'
              f'<polygon points="{xa - 11:.1f},{y - 30} {xa + 11:.1f},{y - 30} {xa:.1f},{y - 10}" fill="{RED}"/></g>')
    if dot is not None:
        xa = x0 + dot * step
        b += f'<circle cx="{xa:.1f}" cy="{y}" r="9" fill="{RED}" stroke="{INK}" stroke-width="2" data-dot="{xa:.1f}" data-line="{line}"/>'
    if bodyonly: return b
    H = y + 34 + fs * 2.2 if (labels or boxes) else y + 40 + fs
    return svg._svg(round(2 * x0 + W), round(H), b)


def eq_lines(d1, k, d2, W=420, fs=30):
    """Two number lines of the same whole: the top in 1/d1, k/d1 marked and labelled; the bottom in 1/d2, a dashed line
    down from k/d1 to a '?' box on the bottom line."""
    x0 = 34
    y1, y2 = 74, 74 + 150
    b = nline(d1, wholes=1, labels={k: (k, d1)}, W=W, fs=fs, line=0, y=y1, x0=x0, bodyonly=True, dot=k)
    b += nline(d2, wholes=1, boxes=(k * d2 // d1,), W=W, fs=fs, line=1, y=y2, x0=x0, bodyonly=True)
    x = x0 + W * k / d1
    b = b.replace(f'data-dot="{x:.1f}"', f'data-dot="{x:.1f}"')
    # the dashed guide goes from the top dot, past the top label, to the bottom line
    b += f'<line x1="{x:.1f}" y1="{y1 - 34}" x2="{x:.1f}" y2="{y2 - 18}" stroke="{RED}" stroke-width="3" stroke-dasharray="8 6" data-guide="{x:.1f}"/>'
    return svg._svg(round(2 * x0 + W), round(y2 + 26 + 58), b)


def jug(d, k, W=460, H=230, fs=26):
    """A 1 liter jug drawn on its side of the card: the top line is 1 liter, d equal parts marked, water up to mark k."""
    wd, ht = 150, 170
    x0, y0 = 120, 40
    bot = y0 + ht
    lvl = bot - ht * k / d
    b = f'<rect x="{x0}" y="{lvl:.1f}" width="{wd}" height="{bot - lvl:.1f}" fill="{WATER}" data-water="{(bot - lvl) / ht:.4f}"/>'
    b += (f'<path d="M{x0},{y0 - 16} L{x0},{bot} L{x0 + wd},{bot} L{x0 + wd},{y0 - 16}" fill="none" stroke="{INK}" stroke-width="4.5"/>'
          f'<path d="M{x0 + wd},{y0 + 12} C{x0 + wd + 52},{y0 + 12} {x0 + wd + 52},{y0 + ht * .58} {x0 + wd},{y0 + ht * .58}" fill="none" stroke="{INK}" stroke-width="7"/>')
    for i in range(1, d + 1):
        y = bot - ht * i / d
        b += f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + (wd * .45 if i == d else wd * .3):.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="3.4" data-mark="{i}"/>'
    b += T(x0 - 14, y0 + 8, '1 liter', fs, anchor='end') + f'<line x1="{x0 - 10}" y1="{y0:.1f}" x2="{x0 - 2}" y2="{y0:.1f}" stroke="{INK}" stroke-width="2"/>'
    b += T(x0 - 14, bot + 8, '0', fs, anchor='end')
    return svg._svg(W, H, b)


def ribbon(d, k, W=460, fs=28):
    """A 1 meter stick in d equal parts with a ribbon from 0 to mark k."""
    x0, y = 30, 78
    w = W - 2 * x0
    step = w / d
    b = (f'<rect x="{x0 - 10}" y="{y}" width="{w + 20}" height="54" rx="6" fill="#f7e2a8" stroke="{INK}" stroke-width="3.4"/>'
         f'<rect x="{x0}" y="{y - 46}" width="{k * step:.1f}" height="34" rx="6" fill="#e64b8b" stroke="{INK}" stroke-width="2.6" data-ribbon="{k * step:.1f}"/>')
    for i in range(d + 1):
        x = x0 + i * step
        b += f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y + (36 if i in (0, d) else 28)}" stroke="{INK}" stroke-width="3.6" data-tick="{i}" data-line="0"/>'
    b += T(x0, y + 54 + fs + 4, '0 m', fs) + T(x0 + w, y + 54 + fs + 4, '1 m', fs)
    return svg._svg(W, round(y + 54 + fs + 18), b)


# ---------------------------------------------------------------- objects and sets
def _star(cx, cy, s):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        r = s * (.5 if i % 2 == 0 else .21)
        pts.append(f'{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="#f7c600" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'


def _apple(cx, cy, s):
    r = s * .4
    return (f'<path d="M{cx:.1f},{cy - r * .7:.1f} C{cx - r * 1.5:.1f},{cy - r * 1.3:.1f} {cx - r * 1.3:.1f},{cy + r * 1.25:.1f} {cx:.1f},{cy + r:.1f} '
            f'C{cx + r * 1.3:.1f},{cy + r * 1.25:.1f} {cx + r * 1.5:.1f},{cy - r * 1.3:.1f} {cx:.1f},{cy - r * .7:.1f}Z" fill="#e23b3b" stroke="{INK}" stroke-width="2.2"/>'
            f'<line x1="{cx:.1f}" y1="{cy - r * .7:.1f}" x2="{cx + r * .15:.1f}" y2="{cy - r * 1.15:.1f}" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>'
            f'<ellipse cx="{cx + r * .42:.1f}" cy="{cy - r * 1.0:.1f}" rx="{r * .3:.1f}" ry="{r * .14:.1f}" fill="#4caf50" stroke="{INK}" stroke-width="1.6"/>')


def _cookie(cx, cy, s):
    r = s * .42
    b = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#d9a55b" stroke="{INK}" stroke-width="2.2"/>'
    for dx, dy in ((-.4, -.3), (.35, -.35), (0, .1), (-.3, .45), (.4, .35)):
        b += f'<circle cx="{cx + dx * r:.1f}" cy="{cy + dy * r:.1f}" r="{r * .12:.1f}" fill="#5b3a1e"/>'
    return b


def _counter(cx, cy, s):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{s * .4:.1f}" fill="#d62828" stroke="{INK}" stroke-width="2.2"/>'


KINDS = {'counter': ('counters', 'counter'), 'apple': ('apples', 'apple'), 'star': ('stars', 'star'), 'cookie': ('cookies', 'cookie'),
         'date': ('dates', 'date'), 'banana': ('bananas', 'banana')}


def obj(kind, cx, cy, s):
    if kind == 'star': inner = _star(cx, cy, s)
    elif kind == 'apple': inner = _apple(cx, cy, s)
    elif kind == 'cookie': inner = _cookie(cx, cy, s)
    elif kind in ('date', 'banana'): inner = pictures.draw(kind, cx, cy, s * .9) or _counter(cx, cy, s)
    else: inner = _counter(cx, cy, s)
    return f'<g data-obj="1">{inner}</g>'


def _block(per):
    """rows x cols for one group of `per` objects (compact, a little wider than tall)."""
    rows = 1 if per <= 4 else 2 if per <= 10 else 3
    return rows, -(-per // rows)


def groups(n, g, kind='counter', ring=True, W=460, H=230, cross=0):
    """n objects in g equal groups, each group in a blue ring (ring=False: the groups are only spaced apart).
    cross: the last `cross` objects of every group are crossed out (taken). Laid out to fill W x H."""
    per = n // g
    rows, cols = _block(per)
    best = None
    for grow in range(1, g + 1):                       # groups per row of groups
        gcol = -(-g // grow)
        for s in range(64, 20, -1):
            gap = s * .18; gw = cols * s + (cols - 1) * gap + 22; gh = rows * s + (rows - 1) * gap + 22
            tw = gcol * gw + (gcol - 1) * 16; th = grow * gh + (grow - 1) * 16
            if tw <= W - 12 and th <= H - 12:
                if not best or s > best[0]: best = (s, grow, gcol, gw, gh, gap, tw, th)
                break
    s, grow, gcol, gw, gh, gap, tw, th = best
    X0, Y0 = (W - tw) / 2, (H - th) / 2
    b = ''
    for gi in range(g):
        r_, c_ = divmod(gi, gcol)
        in_row = min(gcol, g - r_ * gcol)
        gx = X0 + (gcol - in_row) * (gw + 16) / 2 + c_ * (gw + 16); gy = Y0 + r_ * (gh + 16)
        if ring:
            b += f'<rect x="{gx:.1f}" y="{gy:.1f}" width="{gw:.1f}" height="{gh:.1f}" rx="{min(gw, gh) / 2.6:.1f}" fill="#f4f8fd" stroke="{RING}" stroke-width="3.4" data-grp="{gi}"/>'
        for i in range(per):
            rr, cc = divmod(i, cols)
            in_r = min(cols, per - rr * cols)
            cx = gx + 11 + (cols - in_r) * (s + gap) / 2 + cc * (s + gap) + s / 2
            cy = gy + 11 + rr * (s + gap) + s / 2
            b += obj(kind, cx, cy, s)
            if i >= per - cross:
                m = s * .42
                b += (f'<line x1="{cx - m:.1f}" y1="{cy - m:.1f}" x2="{cx + m:.1f}" y2="{cy + m:.1f}" stroke="{INK}" stroke-width="3.6" data-x="1"/>'
                      f'<line x1="{cx - m:.1f}" y1="{cy + m:.1f}" x2="{cx + m:.1f}" y2="{cy - m:.1f}" stroke="{INK}" stroke-width="3.6"/>')
    return svg._svg(W, H, b)


def amount_bar(total, d, k, W=460, fs=32, unit=''):
    """A bar model: the whole (total) labelled above a bar in d equal parts; the first k parts shaded with a brace and
    '?' under them (k of d of the total)."""
    x0, w = 24, W - 48
    y0, h = 62, 82
    b = (T(x0 + w / 2, 40, f'{total}{unit}', fs + 2, extra=f' data-total="{total}"')
         + f'<path d="M{x0},{50} L{x0},{44} L{x0 + w / 2 - 34},{44} M{x0 + w / 2 + 34},{44} L{x0 + w},{44} L{x0 + w},{50}" fill="none" stroke="{INK}" stroke-width="2.6"/>')
    b += bar_body(x0, y0, w, h, d, range(k))
    pw = w / d
    by = y0 + h + 12
    b += (f'<path d="M{x0 + 4},{by} Q{x0 + 4},{by + 14} {x0 + k * pw / 2:.1f},{by + 14} Q{x0 + k * pw - 4:.1f},{by + 14} {x0 + k * pw - 4:.1f},{by}" '
          f'fill="none" stroke="{BLUE}" stroke-width="3"/>' + T(x0 + k * pw / 2, by + 16 + fs, '?', fs + 4, fill=BLUE))
    return svg._svg(W, round(by + 26 + fs), b)


# ---------------------------------------------------------------- expressions
def expr(parts, fs=50, W=None, H=None):
    """A sum written with stacked fractions: parts like [(2, 7), '+', (3, 7), '=', '?'] ('?' is a dashed box)."""
    widths = []
    for p in parts:
        if isinstance(p, tuple): widths.append(fs * .62 * max(len(str(p[0])), len(str(p[1]))) + 26)
        elif p == '?': widths.append(fs * 1.25)
        else: widths.append(fs * .62 * len(str(p)) + 26)
    tw = sum(widths) + 12 * (len(parts) - 1)
    Wd = W or round(tw + 40); Hd = H or round(fs * 2.6 + 30)
    x = (Wd - tw) / 2; yb = Hd / 2 + fs * .06
    b = ''
    for p, wd in zip(parts, widths):
        cx = x + wd / 2
        if isinstance(p, tuple): b += sfrac(cx, yb, p[0], p[1], fs)
        elif p == '?': b += qbox(cx, yb - fs * .95, fs * 1.1, fs * 1.9)
        elif str(p).isdigit(): b += T(cx, yb + fs * .34, p, fs, extra=f' data-num="{p}"')
        else: b += T(cx, yb + fs * .34, p, fs, w='400', extra=' data-op="1"')
        x += wd + 12
    return svg._svg(Wd, Hd, b)


def expr_bar(parts, d, a, b_, mode='add', W=460, fs=40):
    """The expression above a bar in d parts: add = a parts blue then b_ parts orange; take = a parts shaded, the last
    b_ of them crossed out."""
    e = expr(parts, fs, W=W, H=round(fs * 2.6 + 14))
    eh = round(fs * 2.6 + 14)
    inner = e.split('>', 1)[1].rsplit('</svg>', 1)[0]
    bw, bh = W - 40, 76
    if mode == 'add':
        cols = {i: SHADE for i in range(a)}; cols.update({i: SHADE2 for i in range(a, a + b_)})
        body = bar_body(20, eh + 8, bw, bh, d, cols=cols)
    else:
        body = bar_body(20, eh + 8, bw, bh, d, shaded=range(a), cross=range(a - b_, a))
    return svg._svg(W, eh + bh + 28, inner + body)


def frac_html(n, d, size=44):
    """A stacked fraction in HTML for circle-in-place choices (render CSS .frac)."""
    return f'<span style="font-size:{size}px;white-space:nowrap" data-fr="{n}/{d}"><span class="frac"><i>{n}</i><u>{d}</u></span></span>'


def track(cells, fs=32, cw=96, ch=104):
    """A row of cells: each a (n, d) stacked fraction or '?' (an empty answer box), for counting in fractions."""
    b = ''
    for i, c in enumerate(cells):
        x = 6 + i * (cw + 14)
        b += f'<rect x="{x}" y="6" width="{cw}" height="{ch}" rx="10" fill="#fff" stroke="{INK}" stroke-width="3"/>'
        if c == '?': b += qbox(x + cw / 2, 6 + ch / 2 - 30, 52, 60)
        else: b += sfrac(x + cw / 2, 6 + ch / 2 + 2, c[0], c[1], fs)
    return svg._svg(12 + len(cells) * (cw + 14) - 14, ch + 12, b)
