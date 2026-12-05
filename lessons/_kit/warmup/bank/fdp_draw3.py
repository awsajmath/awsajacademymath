"""Grade 3 drawings for the Fractions, Decimals and Percentages bank (fdp_g3.py): WRM Year 4 fractions and decimals.
Our own SVG in the style of fdp_draw.py (thick ink outlines, Andika labels at font 24 or more, one shading color).

Every token of an equation carries data-tok (in reading order), every number line label data-lv (its value) and data-lx
(its x), every number track cell data-cv, every place value counter data-pv (its column's value), every bar part data-p,
so fdp_g3.solve() works the answer out again from what the picture shows.
"""
import re
from fractions import Fraction as _F

from .fdp_draw import INK, SHADE, RED, T, sfrac, qbox, bar_body, nline, svg


def _tw(p, fs):
    """the width of one equation token"""
    if isinstance(p, tuple) and p[0] == 'm':
        return fs * .62 * len(str(p[1])) + 8 + fs * .62 * max(len(str(p[2])), len(str(p[3]))) + 22
    if isinstance(p, tuple): return fs * .62 * max(len(str(p[0])), len(str(p[1]))) + 26
    if p == '?': return fs * 1.25
    if p in ('+', '−', '×', '÷', '='): return fs * .62 + 22
    return fs * .58 * len(str(p)) - (fs * .3 if '.' in str(p) else 0) + 18


def mixed_at(cx, yb, w, n, d, fs, fill=INK, tok=True):
    """A mixed number (a whole number then a stacked fraction) centered at cx; yb is the fraction bar's height."""
    ww = fs * .62 * len(str(w)); fw_ = fs * .62 * max(len(str(n)), len(str(d))) + 10
    tw = ww + 8 + fw_
    x0 = cx - tw / 2
    t = f' data-tok="m:{w}:{n}/{d}"' if tok else ''
    return (f'<g{t}>' + T(x0 + ww / 2, yb + fs * .34, w, fs, fill=fill)
            + sfrac(x0 + ww + 8 + fw_ / 2, yb, n, d, fs, fill).replace('data-fr=', 'data-mf=') + '</g>')


def eqn(parts, fs=48, W=None):
    """An equation in one row: (n, d) a stacked fraction, ('m', w, n, d) a mixed number, '3' or '0.45' a number,
    + − × ÷ = signs, '?' the box to find. Every token has data-tok, in order."""
    tall = any(isinstance(p, tuple) for p in parts)
    widths = [_tw(p, fs) for p in parts]
    tw = sum(widths) + 10 * (len(parts) - 1)
    Wd = W or round(tw + 36); Hd = round(fs * 2.6 + 26) if tall else round(fs * 1.6 + 22)
    x = (Wd - tw) / 2
    yb = Hd / 2 + fs * .06 if tall else Hd / 2 - fs * .3
    b = ''
    for p, wd in zip(parts, widths):
        cx = x + wd / 2
        if isinstance(p, tuple) and p[0] == 'm':
            b += mixed_at(cx, yb, p[1], p[2], p[3], fs)
        elif isinstance(p, tuple):
            b += sfrac(cx, yb, p[0], p[1], fs).replace('<g data-fr=', f'<g data-tok="f:{p[0]}/{p[1]}" data-fr=', 1)
        elif p == '?':
            if tall: b += qbox(cx, yb - fs * .95, fs * 1.1, fs * 1.9).replace('data-q="1"', 'data-q="1" data-tok="q"')
            else: b += qbox(cx, yb - fs * .62, fs * 1.1, fs * 1.3).replace('data-q="1"', 'data-q="1" data-tok="q"')
        elif p in ('+', '−', '×', '÷', '='):
            b += T(cx, yb + fs * .34, p, fs, w='400', extra=f' data-tok="o:{p}"')
        else:
            b += T(cx, yb + fs * .34, p, fs, extra=f' data-tok="n:{p}"')
        x += wd + 10
    return svg._svg(Wd, Hd, b)


def vstack(pics, gap=10, W=None):
    """Pictures one above the other, each centered (the inner drawings are moved with a translate)."""
    dims = []
    for p in pics:
        m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', p)
        dims.append((float(m.group(1)), float(m.group(2)), p.split('>', 1)[1].rsplit('</svg>', 1)[0]))
    Wd = W or max(w for w, _, _ in dims)
    y, b = 0, ''
    for w, h, inner in dims:
        b += f'<g transform="translate({(Wd - w) / 2:.1f},{y:.1f})">{inner}</g>'
        y += h + gap
    return svg._svg(round(Wd), round(y - gap), b)


def wholes_bars(w, n, d, W=420, h=40, gap=10, slots=None):
    """A mixed number as bars of the same whole: w bars with every part shaded, then a bar with n of d parts shaded
    (none when n is 0). slots: draw this many bars in all (the rest left white)."""
    pad = 10
    nb = slots or (w + (1 if n else 0))
    b = ''
    for i in range(nb):
        k = d if i < w else (n if i == w else 0)
        b += bar_body(pad, pad + i * (h + gap), W, h, d, range(k), bar=i)
    return svg._svg(W + 2 * pad, round(2 * pad + nb * h + (nb - 1) * gap), b)


def mixed_option(w, n, d, slots, bw=104, h=50, fs=30):
    """A choice: a mixed number (written on the left) drawn as a row of small bars (w full, one with n of d shaded).
    Every option of a question has the same number of slots, so they are drawn at one size."""
    pad, gap, lw = 10, 12, 92
    b = mixed_at(pad + lw / 2 - 6, pad + h / 2 + fs * .05, w, n, d, fs, tok=False)
    for i in range(w + (1 if n else 0)):
        k = d if i < w else n
        b += bar_body(pad + lw + i * (bw + gap), pad, bw, h, d, range(k), bar=i)
    return svg._svg(round(2 * pad + lw + slots * bw + (slots - 1) * gap), h + 2 * pad + 8, b)


def sum_bars(w, n, b_, d, take=False, W=420, h=40, gap=10):
    """A mixed number (or a fraction, w = 0) as bars: w full bars, then a bar with n parts blue. Adding: b_ more parts
    orange (they may run into a next bar). Taking: the last b_ shaded parts are crossed out."""
    from .fdp_draw import SHADE2
    pad = 10
    tot = w * d + n + (0 if take else b_)
    nb = max(1, -(-tot // d))
    out = ''
    for i in range(nb):
        cols, cross = {}, ()
        for j in range(d):
            p = i * d + j
            if p < w * d + n: cols[j] = SHADE
            elif not take and p < tot: cols[j] = SHADE2
        if take:
            lo = w * d + n - b_
            cross = [j for j in range(d) if lo <= i * d + j < w * d + n]
        out += bar_body(pad, pad + i * (h + gap), W, h, d, cols=cols, bar=i, cross=cross)
    return svg._svg(W + 2 * pad, round(2 * pad + nb * h + (nb - 1) * gap), out)


def dstr_v(v):
    """a Fraction with at most 2 decimal places, written as a decimal: 0.4, 3.07, 2"""
    h = _F(v) * 100; assert h.denominator == 1
    h = int(h)
    if h % 100 == 0: return str(h // 100)
    return f'{h // 100}.{h % 100:02d}'.rstrip('0')


def _lab(x, y, v, fs, mode):
    """A number line label for the value v: a decimal, a whole number or a mixed number."""
    v = _F(v)
    tag = f'<g data-lv="{v.numerator}/{v.denominator}" data-lx="{x:.1f}">'
    if mode == 'dec' or v.denominator == 1:
        return tag + T(x, y + fs * .9, dstr_v(v), fs) + '</g>'
    w = v.numerator // v.denominator; r = v - w
    if w == 0: return tag + sfrac(x, y + fs * 1.05, r.numerator, r.denominator, fs).replace('data-fr=', 'data-lf=') + '</g>'
    return tag + mixed_at(x, y + fs * 1.05, w, r.numerator, r.denominator, fs, tok=False) + '</g>'


def vline(lo, step, n, at=None, labels=(), box=None, mode='dec', half=False, W=440, fs=30):
    """A number line of n equal steps from lo (Fractions). labels: the mark indexes labeled with their value; at: a red
    arrow above that mark; box: a '?' box under that mark; half: a dashed red mark halfway (rounding)."""
    x0, y = 34, 70
    sp = W / n
    b = f'<line x1="{x0 - 8}" y1="{y}" x2="{x0 + W + 8}" y2="{y}" stroke="{INK}" stroke-width="4.5"/>'
    for i in range(n + 1):
        x = x0 + i * sp
        v = _F(lo) + i * _F(step)
        big_ = v.denominator == 1 or i in (0, n)
        b += (f'<line x1="{x:.1f}" y1="{y - (22 if big_ else 14)}" x2="{x:.1f}" y2="{y + (22 if big_ else 14)}" stroke="{INK}" '
              f'stroke-width="{4.5 if big_ else 3}" data-tick="{i}" data-line="0"/>')
        if i == box:
            b += qbox(x, y + 26, 46, 56 if mode != 'dec' else 46)
        elif i in labels:
            b += _lab(x, y + 26, v, fs, mode)
    if half:
        xh = x0 + W / 2
        b += f'<line x1="{xh:.1f}" y1="{y - 50}" x2="{xh:.1f}" y2="{y + 12}" stroke="{RED}" stroke-width="3" stroke-dasharray="7 5" data-half="{xh:.1f}"/>'
    if at is not None:
        xa = x0 + at * sp
        b += (f'<g data-arrow="{xa:.1f}" data-line="0"><line x1="{xa:.1f}" y1="{y - 62}" x2="{xa:.1f}" y2="{y - 20}" stroke="{RED}" stroke-width="5"/>'
              f'<polygon points="{xa - 11:.1f},{y - 30} {xa + 11:.1f},{y - 30} {xa:.1f},{y - 10}" fill="{RED}"/></g>')
    H = y + 26 + (fs * 2.3 if mode != 'dec' else fs * 1.3) + 10
    return svg._svg(round(2 * x0 + W), round(H), b)


def vtrack(cells, fs=30, cw=100, ch=104):
    """A number track: each cell a value (a Fraction, shown as a whole number, a fraction or a mixed number) or '?'."""
    b = ''
    for i, c in enumerate(cells):
        x = 6 + i * (cw + 12)
        b += f'<rect x="{x}" y="6" width="{cw}" height="{ch}" rx="10" fill="#fff" stroke="{INK}" stroke-width="3" data-cell="{i}"/>'
        if c == '?':
            b += qbox(x + cw / 2, 6 + ch / 2 - 30, 52, 60).replace('data-q="1"', f'data-q="1" data-qc="{i}"')
        else:
            v = _F(c); w = v.numerator // v.denominator; r = v - w
            tag = f'<g data-cv="{i}|{v.numerator}/{v.denominator}">'
            if r == 0: b += tag + T(x + cw / 2, 6 + ch / 2 + fs * .36, w, fs + 4) + '</g>'
            elif w == 0: b += tag + sfrac(x + cw / 2, 6 + ch / 2 + 2, r.numerator, r.denominator, fs).replace('data-fr=', 'data-lf=') + '</g>'
            else: b += tag + mixed_at(x + cw / 2, 6 + ch / 2 + 2, w, r.numerator, r.denominator, fs - 2, tok=False) + '</g>'
    return svg._svg(12 + len(cells) * (cw + 12) - 12, ch + 12, b)


PV_COL = {'Tens': ('#2e7d32', '10'), 'Ones': ('#d62828', '1'), 'Tenths': ('#1f6fd6', '0.1'), 'Hundredths': ('#f2b705', '0.01')}


def pv_chart(cols, counts, fs=28):
    """A place value chart (Tens | Ones | Tenths | Hundredths) with place value counters: counts[i] counters in column
    i, 5 to a row. A big decimal point sits on the line between Ones and Tenths."""
    cw = {1: 160, 2: 160, 3: 150}.get(len(cols), 116)
    x0, hh, r, sp = 8, 44, 12, 28
    rows = max(1, -(-max(counts) // 5))
    H = hh + 12 + rows * sp + 8
    b = ''
    for i, (c, k) in enumerate(zip(cols, counts)):
        x = x0 + i * cw
        col, pv = PV_COL[c]
        f = min(fs, round((cw - 14) / (len(c) * .56), 1))
        b += (f'<rect x="{x}" y="6" width="{cw}" height="{hh}" fill="#eef3fa" stroke="{INK}" stroke-width="2.6"/>'
              f'<rect x="{x}" y="{6 + hh}" width="{cw}" height="{H - hh}" fill="#fff" stroke="{INK}" stroke-width="2.6"/>'
              + T(x + cw / 2, 6 + hh / 2 + f * .36, c, f))
        for j in range(k):
            rr, cc = divmod(j, 5)
            cx = x + cw / 2 + (cc - 2) * sp; cy = 6 + hh + 6 + sp / 2 + rr * sp
            b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="2" data-pv="{pv}" data-col="{i}"/>'
    if 'Ones' in cols and 'Tenths' in cols:
        xd = x0 + (cols.index('Ones') + 1) * cw
        b += f'<circle cx="{xd}" cy="{H + 6}" r="9" fill="{INK}" data-point="1"/>'
    return svg._svg(2 * x0 + len(cols) * cw, H + 18, b)


def hgrid(k, cell=21, pad=10):
    """A hundred square (1 whole): 10 columns of 10; the first k small squares shaded, down whole columns first."""
    b = ''
    for c in range(10):
        for r_ in range(10):
            s = c * 10 + r_ < k
            b += (f'<rect x="{pad + c * cell}" y="{pad + r_ * cell}" width="{cell}" height="{cell}" fill="{SHADE if s else "#fff"}" '
                  f'stroke="{INK}" stroke-width="1.4" data-p="{"s" if s else "u"}" data-bar="0"/>')
    for c in range(1, 10):
        b += f'<line x1="{pad + c * cell}" y1="{pad}" x2="{pad + c * cell}" y2="{pad + 10 * cell}" stroke="{INK}" stroke-width="2.6"/>'
    b += f'<rect x="{pad}" y="{pad}" width="{10 * cell}" height="{10 * cell}" fill="none" stroke="{INK}" stroke-width="4.5"/>'
    return svg._svg(10 * cell + 2 * pad, 10 * cell + 2 * pad, b)


def dec_html(s, size=44):
    """A decimal (or whole number) for circle-in-place choices."""
    return f'<span style="font-size:{size}px;font-weight:700;white-space:nowrap" data-v="{s}">{s}</span>'


def mix_html(w, n, d, size=44):
    """A mixed number for circle-in-place choices."""
    return (f'<span style="font-size:{size}px;white-space:nowrap" data-v="{w} {n}/{d}">{w}&#8202;'
            f'<span class="frac"><i>{n}</i><u>{d}</u></span></span>')


def eq_lines3(d1, k, d2, W=420, fs=34):
    """Two number lines of the same whole (as fdp_draw.eq_lines, with bigger labels so it prints smaller): the top in
    1/d1 with k/d1 marked and labeled, the bottom in 1/d2 with a '?' box, a dashed red line down from k/d1."""
    x0, y1 = 34, 70
    y2 = round(y1 + 34 + fs * 2 + 30)
    b = nline(d1, wholes=1, labels={k: (k, d1)}, W=W, fs=fs, line=0, y=y1, x0=x0, bodyonly=True, dot=k)
    b += nline(d2, wholes=1, boxes=(k * d2 // d1,), W=W, fs=fs, line=1, y=y2, x0=x0, bodyonly=True)
    x = x0 + W * k / d1
    b += f'<line x1="{x:.1f}" y1="{y1 - 34}" x2="{x:.1f}" y2="{y2 - 18}" stroke="{RED}" stroke-width="3" stroke-dasharray="8 6" data-guide="{x:.1f}"/>'
    return svg._svg(round(2 * x0 + W), round(y2 + 26 + 54 + 10), b)
