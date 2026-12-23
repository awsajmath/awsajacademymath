"""Drawings for the Grade 5 fdp lessons (fdp_grade_g5.py). Our own SVG in the style of fdp_draw.py (thick ink outlines,
Andika labels, one shading color): place value charts with digits or counters, hundred squares, percent bars, decimal
number lines, hop lines, column layouts, unit-square area grids, labeled bar models, mixed-number bars, shared pies and
fraction bars split into groups. Every drawing carries data-* marks (data-p on each part, data-hop on each hop,
data-ctr on each counter ...) so fdp_grade_g5.solve() can count what the picture shows.
"""
import math
from fractions import Fraction

from . import fdp_draw as D

svg = D.svg
T, sfrac, INK, SHADE, SHADE2, BLUE, RED, FONT = D.T, D.sfrac, D.INK, D.SHADE, D.SHADE2, D.BLUE, D.RED, D.FONT
HL = '#ffe27a'          # a highlighted digit
PLACE = {3: 'Th', 2: 'H', 1: 'T', 0: 'O', -1: 'Tth', -2: 'Hth', -3: 'Thth'}
CTR = {1: '#3fa34d', 0: '#3fa34d', -1: '#e06c2c', -2: '#7c5cc4', -3: '#d43c7a'}   # counter colors by column
CVAL = {1: '10', 0: '1', -1: '0.1', -2: '0.01', -3: '0.001'}


def _inner(s):
    head, rest = s.split('>', 1)
    return rest.rsplit('</svg>', 1)[0]


def _wh(s):
    import re
    m = re.search(r'width="([\d.]+)" height="([\d.]+)"', s)
    return float(m.group(1)), float(m.group(2))


def mixlab(x, y, v, fs=28, fill=INK):
    """A number (whole, fraction or mixed) centered at x, fraction bar at y."""
    v = Fraction(v)
    w, f = divmod(v.numerator, v.denominator)
    if f == 0: return T(x, y + fs * .35, str(w), fs, fill=fill)
    if w == 0: return sfrac(x, y, f, v.denominator, fs, fill)
    return T(x - fs * .55, y + fs * .35, str(w), fs, fill=fill) + sfrac(x + fs * .35, y, f, v.denominator, fs, fill)


# ---------------------------------------------------------------- place value
def pv_chart(cols, digits, hl=None, cw=86, fs=40, hfs=26, extra_row=None):
    """A place value chart: the column heads (cols: place exponents, e.g. [1, 0, -1, -2]) and one row of digits
    (digits: {exp: digit}); hl: the exponent of a highlighted digit. The decimal point sits on the line between
    O and Tth. extra_row: {exp: '?'} a second row with a '?' box (where the digit moves to). The '?' is a sign, not the
    answer box: the answer 50 does not go in the tens column."""
    pad, hh, rh = 8, 46, 74
    rows = 2 if extra_row else 1
    W = pad * 2 + cw * len(cols)
    b = ''
    for i, e in enumerate(cols):
        x = pad + i * cw
        b += f'<rect x="{x}" y="{pad}" width="{cw}" height="{hh}" fill="#e8f0fa" stroke="{INK}" stroke-width="3"/>'
        b += T(x + cw / 2, pad + hh / 2 + hfs * .35, PLACE[e], hfs)
        for r in range(rows):
            y = pad + hh + r * rh
            on = (r == 0 and hl == e)
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="{HL if on else "#fff"}" stroke="{INK}" stroke-width="3"/>'
            if r == 0 and e in digits:
                b += T(x + cw / 2, y + rh / 2 + fs * .35, str(digits[e]), fs, extra=f' data-pv="{e}:{digits[e]}"')
            if r == 1 and e in extra_row:
                b += T(x + cw / 2, y + rh / 2 + fs * .35, '?', fs, fill=D.BLUE)
    if 0 in cols and -1 in cols:
        xp = pad + (cols.index(0) + 1) * cw
        for r in range(rows):
            b += f'<circle cx="{xp}" cy="{pad + hh + r * rh + rh - 14}" r="7" fill="{INK}"/>'
    b += f'<rect x="{pad}" y="{pad}" width="{cw * len(cols)}" height="{hh + rows * rh}" fill="none" stroke="{INK}" stroke-width="4.5"/>'
    return svg._svg(W, pad * 2 + hh + rows * rh, b)


def pv_counters(cols, groups, r=12):
    """Place value counters: one row per group (groups: [{exp: count}]); every counter is colored by its column and
    marked data-ctr="group:exp". The column heads say what each counter is worth."""
    pad, hh, gap = 8, 44, 5
    per = 5
    cw = per * (2 * r + gap) + 14
    rh = max(2 * r + 16, max(-(-max(g.get(e, 0) for e in cols) // per) for g in groups) * (2 * r + gap) + 14)
    W = pad * 2 + cw * len(cols)
    b = ''
    for i, e in enumerate(cols):
        x = pad + i * cw
        b += f'<rect x="{x}" y="{pad}" width="{cw}" height="{hh}" fill="#e8f0fa" stroke="{INK}" stroke-width="3"/>'
        b += T(x + cw / 2, pad + hh / 2 + 9, CVAL[e] + 's', 26)
        for gi, g in enumerate(groups):
            y = pad + hh + gi * rh
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            for k in range(g.get(e, 0)):
                rr, cc = divmod(k, per)
                cx = x + 7 + r + cc * (2 * r + gap)
                cy = y + 7 + r + rr * (2 * r + gap)
                b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{CTR[e]}" stroke="{INK}" stroke-width="2" data-ctr="{gi}:{e}"/>'
    H = hh + len(groups) * rh
    b += f'<rect x="{pad}" y="{pad}" width="{cw * len(cols)}" height="{H}" fill="none" stroke="{INK}" stroke-width="4.5"/>'
    return svg._svg(W, pad * 2 + H, b)


# ---------------------------------------------------------------- squares and bars
def hundred(k, cell=27):
    """A hundred square, the first k squares shaded (row by row)."""
    return D.grid_shape(10, 10, k, cell=cell, pad=10)


def pct_bar(d, k, labels=True, w=440, h=96, fs=24):
    """A bar in d equal parts, k shaded; labels: each part's percent written in it."""
    pad = 12
    top = 40 if labels and d >= 10 else 0            # 10 parts: too narrow to write in, so one label above
    b = D.bar_body(pad, pad + top, w, h, d, range(k))
    if labels and d >= 10:
        b += T(pad + w / 2, pad + 28, f'Each part is {100 // d}%', 30, extra=' data-pl="1"')
    elif labels:
        for i in range(d):
            b += T(pad + (i + .5) * w / d, pad + h / 2 + fs * .35, f'{100 // d}%', fs, extra=' data-pl="1"')
    return svg._svg(w + 2 * pad, h + 2 * pad + top, b)


def pct_option(k, label, w=330, h=70, fs=30):
    """A choice: a 10-part bar with k parts shaded and its amount written on the left (label: text or (n, d))."""
    pad, lw = 10, 96
    b = D.bar_body(pad + lw, pad, w, h, 10, range(k))
    if isinstance(label, tuple): b += sfrac(pad + lw / 2 - 4, pad + h / 2 + fs * .32, label[0], label[1], fs)
    else: b += T(pad + lw / 2 - 4, pad + h / 2 + fs * .35, label, fs, extra=f' data-amt="{label}"')
    return svg._svg(w + lw + 2 * pad, h + 2 * pad, b)


def gbar(d, sizes, w=440, h=96):
    """A bar in d equal parts; the first parts shaded in groups of the given sizes, the groups in turn blue and
    orange (fraction x whole number, sharing the shaded parts)."""
    pad = 14
    cols, i = {}, 0
    for gi, s in enumerate(sizes):
        for _ in range(s):
            cols[i] = SHADE if gi % 2 == 0 else SHADE2; i += 1
    b = D.bar_body(pad, pad, w, h, d, cols=cols)
    x = pad
    for gi, s in enumerate(sizes):                     # a bracket under each group
        x1 = x + s * w / d
        b += (f'<path d="M{x + 5:.1f},{pad + h + 8} L{x + 5:.1f},{pad + h + 18} L{x1 - 5:.1f},{pad + h + 18} L{x1 - 5:.1f},{pad + h + 8}" '
              f'fill="none" stroke="{BLUE}" stroke-width="3" data-grp="{gi}"/>')
        x = x1
    return svg._svg(w + 2 * pad, h + 2 * pad + 18, b)


def split_bar(d, n, k, w=440, h=96):
    """n/d shaded on a bar in d parts, every part split into k: one small part of each shaded part is orange (the share
    of n/d ÷ k). data-sub on every small part, data-share on the orange ones."""
    pad = 14
    b = ''
    sw = w / (d * k)
    for i in range(d * k):
        part = i // k
        share = part < n and i % k == 0
        fill = SHADE2 if share else (SHADE if part < n else '#fff')
        sh = ' data-share="1"' if share else ''
        b += (f'<rect x="{pad + i * sw:.1f}" y="{pad}" width="{sw:.1f}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="1.6" '
              f'data-sub="1"{sh}/>')
    for j in range(1, d):
        b += f'<line x1="{pad + j * w / d:.1f}" y1="{pad}" x2="{pad + j * w / d:.1f}" y2="{pad + h}" stroke="{INK}" stroke-width="4"/>'
    b += f'<rect x="{pad}" y="{pad}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="4.5"/>'
    return svg._svg(w + 2 * pad, h + 2 * pad, b)


def bar_model(n, top, labels=None, shade=0, brace=None, w=440, h=80, fs=28):
    """A bar model: n equal parts (labels: the text in each part), the first `shade` parts shaded, the whole's label
    `top` above it with a bracket, and brace=(k, text): a bracket under the first k parts with its text."""
    x0, y0 = 22, 60
    b = (T(x0 + w / 2, 40, top, fs + 2, fill=BLUE if top == '?' else INK, extra=f' data-top="{top}"')
         + f'<path d="M{x0},{50} L{x0},{44} L{x0 + w / 2 - 50},{44} M{x0 + w / 2 + 50},{44} L{x0 + w},{44} L{x0 + w},{50}" fill="none" stroke="{INK}" stroke-width="2.6"/>')
    b += D.bar_body(x0, y0, w, h, n, range(shade))
    for i, t in enumerate(labels or []):
        if t: b += T(x0 + (i + .5) * w / n, y0 + h / 2 + fs * .35, t, fs if len(t) < 6 else fs - 6, fill=BLUE if t == '?' else INK, extra=f' data-lab="{t}"')
    H = y0 + h + 14
    if brace:
        k, t = brace
        pw = w / n; by = y0 + h + 10
        b += (f'<path d="M{x0 + 4},{by} Q{x0 + 4},{by + 14} {x0 + k * pw / 2:.1f},{by + 14} Q{x0 + k * pw - 4:.1f},{by + 14} {x0 + k * pw - 4:.1f},{by}" '
              f'fill="none" stroke="{BLUE}" stroke-width="3"/>' + T(x0 + k * pw / 2, by + 18 + fs, t, fs, fill=BLUE, extra=f' data-brace="{t}"'))
        H = by + 26 + fs
    return svg._svg(w + 2 * x0, round(H), b)


def mixed_bars(rows, d, ops=None, w=520):
    """Mixed numbers as bars: each row (wholes, parts, cross_wholes, cross_parts) is `wholes` bars all shaded and one
    bar in d parts with `parts` shaded; the last cross_* of them crossed out. ops: a sign at the left of each row."""
    pad, sg = 10, 34
    wb = 66; gap = 12
    fw = w - sg - 3 * (wb + gap)
    hh = 64
    b = ''
    for r, (wh, pt, cw_, cp) in enumerate(rows):
        y = pad + r * (hh + 22)
        if ops and ops[r]: b += T(pad + sg / 2, y + hh / 2 + 12, ops[r], 34, w='400')
        x = pad + sg
        for i in range(wh):
            b += f'<g data-whole="1">{D.bar_body(x, y, wb, hh, 1, [0])}</g>'
            if i >= wh - cw_:
                b += (f'<line x1="{x + 10}" y1="{y + 10}" x2="{x + wb - 10}" y2="{y + hh - 10}" stroke="{INK}" stroke-width="4" data-x="1"/>'
                      f'<line x1="{x + 10}" y1="{y + hh - 10}" x2="{x + wb - 10}" y2="{y + 10}" stroke="{INK}" stroke-width="4"/>')
            x += wb + gap
        x = pad + sg + 3 * (wb + gap)
        b += f'<g data-frac="{pt}/{d}">{D.bar_body(x, y, fw, hh, d, range(pt), cross=range(pt - cp, pt), bar=r)}</g>'
    return svg._svg(w + 2 * pad, pad * 2 + len(rows) * (hh + 22) - 22, b)


def pies(m, k, r=62):
    """m pies, each cut into k equal slices; the first slice of each pie is shaded (one child's share)."""
    out, x = '', 0
    for i in range(m):
        p = D.pie(k, 1, r=r, pad=8)
        pw, ph = _wh(p)
        out += f'<g transform="translate({x},0)" data-pie="{i}">{_inner(p)}</g>'
        x += pw + 10
    return svg._svg(round(x - 10), round(2 * r + 16), out)


def area_grid(lw, lh, unit=170, fs=34):
    """Unit squares (1 by 1) cut into columns (lw's denominator per unit) and rows (lh's denominator); a rectangle
    lw by lh from the top-left corner is shaded. The side lengths are written on the top and left."""
    lw, lh = Fraction(lw), Fraction(lh)
    dw, dh = lw.denominator, lh.denominator
    U = max(1, math.ceil(lw))
    x0, y0 = 74, 98
    cw, ch = unit / dw, unit / dh
    nc, nr = int(lw * dw), int(lh * dh)
    b = ''
    for r in range(dh):
        for c in range(U * dw):
            s = r < nr and c < nc
            b += (f'<rect x="{x0 + c * cw:.1f}" y="{y0 + r * ch:.1f}" width="{cw:.1f}" height="{ch:.1f}" fill="{SHADE if s else "#fff"}" '
                  f'stroke="{INK}" stroke-width="2" data-p="{"s" if s else "u"}" data-bar="0"/>')
    for u in range(U):
        b += f'<rect x="{x0 + u * unit}" y="{y0}" width="{unit}" height="{unit}" fill="none" stroke="{INK}" stroke-width="5" data-unit="1"/>'
    b += (f'<path d="M{x0},{y0 - 12} L{x0 + nc * cw:.1f},{y0 - 12}" stroke="{RED}" stroke-width="3"/>'
          + mixlab(x0 + nc * cw / 2, y0 - 56, lw, fs, RED))
    b += (f'<path d="M{x0 - 12},{y0} L{x0 - 12},{y0 + nr * ch:.1f}" stroke="{RED}" stroke-width="3"/>'
          + mixlab(x0 - 42, y0 + nr * ch / 2, lh, fs, RED))
    return svg._svg(x0 + U * unit + 12, y0 + unit + 12, b)


# ---------------------------------------------------------------- lines
def dline(lo, hi, at, n=10, W=420, fs=28, mid=True, at_label=None):
    """A number line from lo to hi (texts) in n equal steps, a red arrow above mark `at`; the halfway mark is labeled
    when mid is a text. data-tick on every mark."""
    x0, y = 40, 92
    step = W / n
    b = f'<line x1="{x0 - 8}" y1="{y}" x2="{x0 + W + 8}" y2="{y}" stroke="{INK}" stroke-width="4.5"/>'
    for i in range(n + 1):
        x = x0 + i * step
        big = i in (0, n) or (mid and i == n // 2)
        b += f'<line x1="{x:.1f}" y1="{y - (20 if big else 13)}" x2="{x:.1f}" y2="{y + (20 if big else 13)}" stroke="{INK}" stroke-width="{4 if big else 2.6}" data-tick="{i}" data-line="0"/>'
    b += T(x0, y + 30 + fs, lo, fs) + T(x0 + W, y + 30 + fs, hi, fs)
    if mid: b += T(x0 + W / 2, y + 30 + fs, mid, fs - 4, fill='#555')
    xa = x0 + at * step
    b += (f'<g data-arrow="{xa:.1f}"><line x1="{xa:.1f}" y1="{y - 64}" x2="{xa:.1f}" y2="{y - 22}" stroke="{RED}" stroke-width="5"/>'
          f'<polygon points="{xa - 11:.1f},{y - 32} {xa + 11:.1f},{y - 32} {xa:.1f},{y - 12}" fill="{RED}"/></g>')
    if at_label: b += T(xa, y - 70, at_label, fs - 2, fill=RED)
    return svg._svg(round(2 * x0 + W), round(y + 40 + fs), b)


def hops(wholes, den, step, W=440, fs=28):
    """A number line from 0 to `wholes`, a mark every 1/den, whole numbers labeled; hops of `step` marks drawn as arcs
    from 0 (data-hop on each)."""
    x0, y = 30, 92
    n = wholes * den
    sw = W / n
    b = f'<line x1="{x0 - 6}" y1="{y}" x2="{x0 + W + 6}" y2="{y}" stroke="{INK}" stroke-width="4.5"/>'
    for i in range(n + 1):
        x = x0 + i * sw
        wh = i % den == 0
        b += f'<line x1="{x:.1f}" y1="{y - (18 if wh else 11)}" x2="{x:.1f}" y2="{y + (18 if wh else 11)}" stroke="{INK}" stroke-width="{4 if wh else 2.4}" data-tick="{i}" data-line="0"/>'
        if wh: b += T(x, y + 26 + fs, str(i // den), fs + 2)
    assert n % step == 0
    for j in range(n // step):
        xa, xb = x0 + j * step * sw, x0 + (j + 1) * step * sw
        hgt = min(46, 10 + (xb - xa) * .45)
        b += (f'<path d="M{xa + 2:.1f},{y - 6} Q{(xa + xb) / 2:.1f},{y - 6 - 2 * hgt:.1f} {xb - 2:.1f},{y - 6}" fill="none" stroke="{RED}" '
              f'stroke-width="3" data-hop="{j}"/>')
    return svg._svg(round(2 * x0 + W), round(y + 34 + fs), b)


def column(a, b_, op, cw=36, fs=40):
    """A column sum with the decimal points lined up (a over op b_, then the answer line)."""
    ia, fa = (a.split('.') + [''])[:2]
    ib, fb = (b_.split('.') + [''])[:2]
    ni, nf = max(len(ia), len(ib)), max(len(fa), len(fb))
    pad, rh = 14, fs * 1.35
    xp = pad + cw * 1.3 + ni * cw          # where the decimal point is
    out = ''
    for r, (ii, ff) in enumerate(((ia, fa), (ib, fb))):
        y = pad + fs + r * rh
        for j, ch in enumerate(reversed(ii)): out += T(xp - (j + .5) * cw, y, ch, fs)
        if ff: out += T(xp, y, '.', fs)
        for j, ch in enumerate(ff): out += T(xp + (j + .5) * cw + 6, y, ch, fs)
    out += T(pad + cw * .5, pad + fs + rh, op, fs, w='400')
    yl = pad + 2 * rh + 6
    W = xp + nf * cw + 6 + pad
    out += f'<line x1="{pad}" y1="{yl:.1f}" x2="{W - pad:.1f}" y2="{yl:.1f}" stroke="{INK}" stroke-width="3.5"/>'
    out += f'<line x1="{pad}" y1="{yl + rh:.1f}" x2="{W - pad:.1f}" y2="{yl + rh:.1f}" stroke="{INK}" stroke-width="3.5"/>'
    return svg._svg(round(W), round(yl + rh + pad), out)


def hundredths_grid(a, b_, cell=26):
    """A hundredths grid (1 whole): a tenths across times b_ tenths down shaded (a x b_ hundredths)."""
    pad, lp = 50, 92
    o = ''
    for r in range(10):
        for c in range(10):
            s = c < a and r < b_
            o += (f'<rect x="{lp + c * cell}" y="{pad + r * cell}" width="{cell}" height="{cell}" fill="{SHADE if s else "#fff"}" '
                  f'stroke="{INK}" stroke-width="1.6" data-p="{"s" if s else "u"}" data-bar="0"/>')
    o += f'<rect x="{lp}" y="{pad}" width="{10 * cell}" height="{10 * cell}" fill="none" stroke="{INK}" stroke-width="4"/>'
    o += (f'<path d="M{lp},{pad - 10} L{lp + a * cell},{pad - 10}" stroke="{RED}" stroke-width="3"/>' + T(lp + a * cell / 2, pad - 18, f'0.{a}', 36, fill=RED)
          + f'<path d="M{lp - 10},{pad} L{lp - 10},{pad + b_ * cell}" stroke="{RED}" stroke-width="3"/>'
          + T(lp - 16, pad + b_ * cell / 2 + 12, f'0.{b_}', 36, fill=RED, anchor='end'))
    return svg._svg(lp + 10 * cell + 12, pad + 10 * cell + 12, o)


def note(text, fs=36, W=300):
    """A boxed fact to use (10² = 100)."""
    h = fs * 2
    b = f'<rect x="6" y="6" width="{W - 12}" height="{h}" rx="12" fill="#fff8d6" stroke="{INK}" stroke-width="3"/>' + T(W / 2, 6 + h / 2 + fs * .35, text, fs)
    return svg._svg(W, h + 12, b)
