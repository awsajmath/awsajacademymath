"""Drawings for the Grade 4 Fractions, Decimals and Percentages lessons (fdp_grade_g4.py). Our own SVG in the style of
fdp_draw.py (thick ink outlines, Andika labels, one shading color, a second color for an added part): sums written
with stacked fractions and mixed numbers, rows of fraction bars, hundred squares, decimal number lines with jumps,
place value charts with counters, column layouts lined up on the decimal point, bar models.
"""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import jump_heads  # noqa: E402
import svg  # noqa: E402
from . import fdp_draw as D  # noqa: E402

INK, SHADE, SHADE2, BLUE, RED, FONT = D.INK, D.SHADE, D.SHADE2, D.BLUE, D.RED, D.FONT
GRAY = '#9a9a9a'
T = D.T


def _fw(s, fs): return fs * .6 * len(str(s))


# ---------------------------------------------------------------- sums with stacked fractions
def expr(parts, fs=46):
    """A number sentence. parts: ('f', n, d) a stacked fraction (n or d may be '?', drawn blue); ('m', w, n, d) a mixed
    number; anything else is text ('+', '=', '3', '×')."""
    items = []
    for p in parts:
        if isinstance(p, tuple) and p[0] == 'f':
            items.append((p, fs * .62 * max(len(str(p[1])), len(str(p[2]))) + 18))
        elif isinstance(p, tuple) and p[0] == 'm':
            items.append((p, _fw(p[1], fs) + 6 + fs * .62 * max(len(str(p[2])), len(str(p[3]))) + 18))
        else:
            items.append((str(p), _fw(p, fs) + 14))
    gap = 12
    tw = sum(w for _, w in items) + gap * (len(items) - 1)
    W, H = round(tw + 24), round(fs * 2.55 + 16)
    x, yb = 12, H / 2 + fs * .06
    b = ''
    for p, w in items:
        if isinstance(p, tuple):
            if p[0] == 'm':
                ww = _fw(p[1], fs)
                b += T(x + ww / 2, yb + fs * .34, p[1], fs)
                b += _sfrac(x + ww + 6 + (w - ww - 6) / 2, yb, p[2], p[3], fs)
            else:
                b += _sfrac(x + w / 2, yb, p[1], p[2], fs)
        else:
            b += T(x + w / 2, yb + fs * .34, p, fs, w='400' if p in '+−×÷=' else '700', fill=BLUE if p == '?' else INK)
        x += w + gap
    return svg._svg(W, H, b)


def _sfrac(x, y, n, d, fs):
    col = lambda v: BLUE if str(v) == '?' else INK
    bw = fs * .62 * max(len(str(n)), len(str(d))) + 10
    return (T(x, y - fs * .2, n, fs, fill=col(n)) + f'<line x1="{x - bw / 2:.1f}" y1="{y:.1f}" x2="{x + bw / 2:.1f}" y2="{y:.1f}" '
            f'stroke="{INK}" stroke-width="{max(2.5, fs / 11):.1f}"/>' + T(x, y + fs * .95, d, fs, fill=col(d)))


def frac_html(n, d, size=44):
    return D.frac_html(n, d, size)


def mixed_html(w, n, d, size=44):
    if not n: return f'<span style="font-size:{size}px;white-space:nowrap">{w}</span>'
    return (f'<span style="font-size:{size}px;white-space:nowrap">{w}&#8202;<span class="frac"><i>{n}</i><u>{d}</u></span></span>')


# ---------------------------------------------------------------- rows of fraction bars
def bars(d, nbars, segs=(), cross=(), w=400, h=54, gap=14, label=None, fs=30):
    """nbars bars of the same whole, each in d equal parts. segs: [(count, color)] filled in order across the bars
    (blue, then orange ...); cross: global part indexes crossed out. label: text left of every bar ('1' for a whole)."""
    pad = 14
    lw = fs * 1.2 if label else 0
    b, gi = '', 0
    fill = []
    for cnt, col in segs: fill += [col] * cnt
    for k in range(nbars):
        cols = {i: fill[gi + i] for i in range(d) if gi + i < len(fill)}
        cr = [i for i in range(d) if gi + i in cross]
        b += D.bar_body(pad + lw, pad + k * (h + gap), w, h, d, cols=cols, cross=cr, bar=k)
        gi += d
    return svg._svg(round(w + lw + 2 * pad), round(nbars * h + (nbars - 1) * gap + 2 * pad), b)


def two_bars(d1, k1, d2, k2, w=400, h=64, fs=30):
    return D.two_bars(d1, k1, d2, k2, w=w, h=h, fs=fs)


# ---------------------------------------------------------------- hundred squares and ten-part bars
def hgrid(k, k2=0, cell=21, cross=0):
    """A hundred square: the first k small squares shaded (down the columns, so whole columns are tenths), then k2
    more in orange. cross: the last `cross` shaded squares crossed out."""
    pad = 6
    b = ''
    for i in range(100):
        c, r = divmod(i, 10)
        col = SHADE if i < k else SHADE2 if i < k + k2 else '#fff'
        x, y = pad + c * cell, pad + r * cell
        b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{col}" stroke="{INK}" stroke-width="1.4" data-sq="{"s" if i < k + k2 else "u"}"/>'
        if k - cross <= i < k:
            b += f'<line x1="{x + 4}" y1="{y + 4}" x2="{x + cell - 4}" y2="{y + cell - 4}" stroke="{INK}" stroke-width="2"/>'
    for j in range(1, 10):
        b += f'<line x1="{pad + j * cell}" y1="{pad}" x2="{pad + j * cell}" y2="{pad + 10 * cell}" stroke="{INK}" stroke-width="2.4"/>'
    b += f'<rect x="{pad}" y="{pad}" width="{10 * cell}" height="{10 * cell}" fill="none" stroke="{INK}" stroke-width="4"/>'
    return svg._svg(10 * cell + 2 * pad, 10 * cell + 2 * pad, b)


def hgrids(ks, cell=19):
    """Several hundred squares side by side (each 1 whole), the i-th with ks[i] squares shaded."""
    parts = [hgrid(k, cell=cell) for k in ks]
    return svg.side_by_side(*parts, gap=14) if len(parts) > 1 else parts[0]


# ---------------------------------------------------------------- decimal number lines
def _lab(v):
    """a Fraction (or int) as a decimal label: 3.4, 1, 0.25."""
    v = Fraction(v)
    k = 0
    while (v * 10 ** k).denominator != 1: k += 1
    q = int(v * 10 ** k)
    if not k: return str(q)
    t = str(q).rjust(k + 1, '0')
    return t[:-k] + '.' + t[-k:]


def dline(lo, hi, n, labels=(), arrow=None, hops=(), box=None, W=440, fs=26, fmt=_lab):
    """A number line from lo to hi (Decimals) in n equal parts. labels: values printed under their marks; arrow: a
    red arrow above that value; hops: [(from, to, text)] jumps drawn as arcs above; box: a '?' box under that value."""
    x0, y = 30, 92 if hops else 70
    X = lambda v: x0 + W * float((v - lo) / (hi - lo))
    b = f'<line x1="{x0 - 8}" y1="{y}" x2="{x0 + W + 8}" y2="{y}" stroke="{INK}" stroke-width="4"/>'
    for i in range(n + 1):
        x = x0 + W * i / n
        big = i in (0, n) or (n % 2 == 0 and i == n // 2)
        b += f'<line x1="{x:.1f}" y1="{y - (18 if big else 12)}" x2="{x:.1f}" y2="{y + (18 if big else 12)}" stroke="{INK}" stroke-width="{3.4 if big else 2.4}"/>'
    for v in labels:
        b += T(X(v), y + 24 + fs, fmt(v), fs)
    if box is not None:
        b += D.qbox(X(box), y + 20, 54, 40)
    for a, c, t in hops:
        xa, xc = X(a), X(c)
        top = y - 30 - min(40, abs(xc - xa) * .35)
        b += (f'<path d="M{xa:.1f},{y - 6} Q{(xa + xc) / 2:.1f},{top:.1f} {xc:.1f},{y - 6}" fill="none" stroke="{BLUE}" stroke-width="3"/>'
              f'<polygon points="{jump_heads.points(xa, y - 6, (xa + xc) / 2, top, xc, y - 6, 3)}" fill="{BLUE}"/>'
              + T((xa + xc) / 2, top + 6 - 6, t, fs - 4, fill=BLUE))
    if arrow is not None:
        xa = X(arrow)
        b += (f'<line x1="{xa:.1f}" y1="{y - 58}" x2="{xa:.1f}" y2="{y - 20}" stroke="{RED}" stroke-width="5"/>'
              f'<polygon points="{xa - 10:.1f},{y - 28} {xa + 10:.1f},{y - 28} {xa:.1f},{y - 9}" fill="{RED}"/>')
    H = y + (24 + fs + 10 if labels else 30) + (30 if box is not None else 0)
    return svg._svg(round(2 * x0 + W), round(H), b)


# ---------------------------------------------------------------- place value charts and columns
PV_HEAD = {'T': 'Tens', 'O': 'Ones', 't': 'Tenths', 'h': 'Hundredths', 'th': 'Thousandths'}


def pvchart(cols, counts, cw=118, fs=19, r=9.5):
    """A place value chart with counters: cols like ['O', 't', 'h', 'th'], counts[i] counters in column i (0 to 9).
    A decimal point sits on the line between Ones and Tenths."""
    pad, hh = 6, 34
    rows_h = 2 * (2 * r + 6) + 14
    W, H = len(cols) * cw + 2 * pad, hh + rows_h + 2 * pad
    b = f'<rect x="{pad}" y="{pad}" width="{len(cols) * cw}" height="{hh + rows_h}" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    b += f'<line x1="{pad}" y1="{pad + hh}" x2="{pad + len(cols) * cw}" y2="{pad + hh}" stroke="{INK}" stroke-width="2.6"/>'
    for i, (c, k) in enumerate(zip(cols, counts)):
        x = pad + i * cw
        if i: b += f'<line x1="{x}" y1="{pad}" x2="{x}" y2="{pad + hh + rows_h}" stroke="{INK}" stroke-width="2.6"/>'
        b += T(x + cw / 2, pad + hh - 10, PV_HEAD[c], fs)
        for j in range(k):
            rr, cc = divmod(j, 5)
            cx = x + cw / 2 + (cc - 2) * (2 * r + 3.5)
            cy = pad + hh + 7 + r + rr * (2 * r + 6)
            b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="#d62828" stroke="{INK}" stroke-width="1.6" data-c="{c}"/>'
        if c == 'O':
            b += f'<circle cx="{x + cw}" cy="{pad + hh + rows_h}" r="6" fill="{INK}"/>'
    return svg._svg(W, H, b)


def column(rows, op, fs=40, ph=None):
    """A column sum lined up on the decimal point: rows are number strings ('3.45', '12.3'); op '+' or '−'. ph: show
    the placeholder zeros (gray) so every row has ph decimal places."""
    def split(s):
        a, _, f = s.partition('.')
        return a, f
    ints = max(len(split(s)[0]) for s in rows)
    dps = max(len(split(s)[1]) for s in rows)
    if ph: dps = max(dps, ph)
    cw = fs * .66
    x0 = 18 + fs * .8
    W = round(x0 + (ints + dps) * cw + fs * .35 + 18)
    rh = fs * 1.25
    b = ''
    for k, s in enumerate(rows):
        a, f = split(s)
        y = 12 + fs + k * rh
        for i, ch in enumerate(a.rjust(ints)):
            if ch != ' ': b += T(x0 + (i + .5) * cw, y, ch, fs)
        xp = x0 + ints * cw + fs * .17
        if '.' in s or (ph and dps): b += T(xp, y, '.', fs)
        for i in range(dps):
            if i < len(f): b += T(xp + fs * .18 + (i + .5) * cw, y, f[i], fs)
            elif ph: b += T(xp + fs * .18 + (i + .5) * cw, y, '0', fs, fill=GRAY)
        if k == len(rows) - 1: b += T(16, y, op, fs, w='400', anchor='start')
    yl = 12 + fs + (len(rows) - 1) * rh + fs * .35
    b += f'<line x1="12" y1="{yl:.1f}" x2="{W - 8}" y2="{yl:.1f}" stroke="{INK}" stroke-width="3.4"/>'
    return svg._svg(W, round(yl + 10), b)


# ---------------------------------------------------------------- bar models
def whole_bar(d, k, part, W=440, fs=30):
    """A bar model for 'k/d of a number is part': the whole '?' above, d equal parts, the first k shaded, and a brace
    under them with `part`."""
    x0, w = 22, W - 44
    y0, h = 58, 70
    b = (T(x0 + w / 2, 38, '?', fs + 4, fill=BLUE)
         + f'<path d="M{x0},{48} L{x0},{42} L{x0 + w / 2 - 26},{42} M{x0 + w / 2 + 26},{42} L{x0 + w},{42} L{x0 + w},{48}" fill="none" stroke="{INK}" stroke-width="2.6"/>')
    b += D.bar_body(x0, y0, w, h, d, range(k))
    pw = w / d
    by = y0 + h + 10
    b += (f'<path d="M{x0 + 4},{by} Q{x0 + 4},{by + 14} {x0 + k * pw / 2:.1f},{by + 14} Q{x0 + k * pw - 4:.1f},{by + 14} {x0 + k * pw - 4:.1f},{by}" '
          f'fill="none" stroke="{BLUE}" stroke-width="3"/>' + T(x0 + k * pw / 2, by + 16 + fs, part, fs))
    return svg._svg(W, round(by + 24 + fs), b)


def amount_bar(total, d, k, W=440, fs=30):
    return D.amount_bar(total, d, k, W=W, fs=fs)


def seq(cells):
    from .. import items as I
    return I.seq_track(cells)


def vstack(*svgs, gap=10):
    """Pictures one above the other, each centered."""
    import re
    dims = []
    for s in svgs:
        dims.append((float(re.search(r'width="([\d.]+)"', s).group(1)), float(re.search(r'height="([\d.]+)"', s).group(1))))
    W = max(w for w, _ in dims)
    parts, y = '', 0
    for s, (w, h) in zip(svgs, dims):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
        vb = re.search(r'viewBox="([^"]+)"', s).group(1)
        parts += f'<svg x="{(W - w) / 2:.1f}" y="{y:.1f}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
        y += h + gap
    return svg._svg(round(W), round(y - gap), parts)
