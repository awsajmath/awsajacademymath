"""Drawings for the Statistics bank (bank/stats.py), and the code that READS them back (decode_*), so stats.solve() works
each answer out from what the picture actually shows, not from the generator's numbers.

Every chart is our own SVG (no White Rose, Corbett or K5 Learning art). Sizes: about 480 units wide, labels 20 to 24
units, an aspect ratio of about 1.5 to 2.6 so the chart fills a warm-up card (1.45 : 1) or a homework card (2.5 : 1).
Markers for the readers: bars <rect class="bar">, gridlines <line class="g">, scale labels <text class="s">,
picture graph rows <g class="row" data-c="Mango"> with <g class="sym" data-f="1|0.5">, tally rows <g class="row"> with
<line class="t">, line plot X marks <g class="x" data-cx="...">, check labels <text class="tk">, table cells
<text class="cell" data-rc="r,c">, sort objects <g class="obj" data-k="date">.
"""
import math
import re

INK = '#222'
F = 'font-family="Andika, sans-serif"'
COLS = ['#5aa9e6', '#f28c38', '#8fd18b', '#f7d84a', '#c39bd3']
SYM = '#f2c300'


def _svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">{body}</svg>'


def _t(x, y, s, fs=22, anchor='middle', bold=False, cls='', extra=''):
    c = f' class="{cls}"' if cls else ''
    b = ' font-weight="700"' if bold else ''
    return f'<text{c} x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}"{b} text-anchor="{anchor}"{extra}>{s}</text>'


# ---------------------------------------------------------------- bar chart (vertical)
def bar_chart(cats, vals, step, top, missing=None, W=430, H=320):
    """Vertical bar chart. The scale runs 0 to `top` in `step`s (top/step <= 10), every step labeled and gridded.
    missing: a scale index whose label is an empty box with '?' (the "what number goes in the box" question)."""
    L, R, T, B = 62, 10, 16, 46
    ph = H - T - B
    k = top // step
    y0 = T + ph
    gy = lambda i: y0 - ph * i / k
    b = ''
    for i in range(k + 1):
        y = gy(i)
        if i: b += f'<line class="g" x1="{L}" y1="{y:.2f}" x2="{W - R}" y2="{y:.2f}" stroke="#bbb" stroke-width="1.3"/>'
        if i == missing:
            b += (f'<rect x="{L - 52}" y="{y - 14:.1f}" width="42" height="28" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'
                  + _t(L - 31, y + 7, '?', 20, bold=True))
        else:
            b += f'<text class="s" x="{L - 9}" y="{y + 7:.2f}" {F} font-size="20" text-anchor="end">{i * step}</text>'
        b += f'<line x1="{L - 6}" y1="{y:.1f}" x2="{L}" y2="{y:.1f}" stroke="{INK}" stroke-width="2"/>'
    n = len(cats)
    slot = (W - L - R) / n
    bw = min(78, slot * .6)
    for j, (c, v) in enumerate(zip(cats, vals)):
        cx = L + slot * (j + .5)
        hgt = ph * v / top
        b += f'<rect class="bar" x="{cx - bw / 2:.1f}" y="{y0 - hgt:.2f}" width="{bw:.1f}" height="{hgt:.2f}" fill="{COLS[j % 5]}" stroke="{INK}" stroke-width="2"/>'
        b += _t(cx, H - 16, c, 20)
    b += (f'<line x1="{L}" y1="{T - 6}" x2="{L}" y2="{y0}" stroke="{INK}" stroke-width="2.6"/>'
          f'<line x1="{L}" y1="{y0}" x2="{W - R}" y2="{y0}" stroke="{INK}" stroke-width="2.6"/>'
          f'<line class="g" x1="{L}" y1="{y0}" x2="{L}" y2="{y0}" stroke="none"/>')
    return _svg(W, H, b)


def _num(s): return float(s.replace(',', ''))


def decode_scale(svg_s):
    """(base y, y of the first gridline above it, step) read from the gridlines and the scale labels."""
    ys = sorted({round(float(y), 2) for y in re.findall(r'<line class="g" x1="[^"]*" y1="([0-9.]+)"', svg_s)}, reverse=True)
    labels = [(round(float(y) - 7, 2), _num(t)) for y, t in re.findall(r'<text class="s" x="[^"]*" y="([0-9.]+)"[^>]*>([0-9,]+)</text>', svg_s)]
    base = ys[0]
    gap = base - ys[1]
    steps = set()
    for y, v in labels:
        i = round((base - y) / gap)
        if i: steps.add(v / i)
        elif v != 0: raise ValueError('the 0 label is not 0')
    if len(steps) != 1: raise ValueError(f'scale labels disagree: {steps}')
    return base, gap, steps.pop(), ys, labels


def decode_bars(svg_s):
    """The value each bar shows, read off the drawn scale: [(x, value)] left to right."""
    base, gap, step, _, _ = decode_scale(svg_s)
    out = []
    for x, y, w, h in re.findall(r'<rect class="bar" x="([0-9.]+)" y="([0-9.]+)" width="([0-9.]+)" height="([0-9.]+)"', svg_s):
        top = float(y)
        if abs(top + float(h) - base) > 1: raise ValueError('a bar does not start on the axis')
        raw = (base - top) / gap * 2                      # in half steps: a reader can read a bar on a line or halfway
        if abs(raw - round(raw)) > .05: raise ValueError(f'a bar ends between a line and halfway ({raw / 2:.2f} steps)')
        out.append((float(x), round(raw) * step / 2))
    return [v for x, v in sorted(out)]


def decode_missing_label(svg_s):
    """The value the boxed scale label stands for."""
    base, gap, step, _, _ = decode_scale(svg_s)
    m = re.search(r'<rect x="[0-9.]+" y="([0-9.]+)" width="42" height="28"', svg_s)
    y = float(m.group(1)) + 14
    return round((base - y) / gap) * step


# ---------------------------------------------------------------- picture graph
def _sym(cx, cy, r, frac):
    if frac >= 1:
        return f'<g class="sym" data-f="1"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{SYM}" stroke="{INK}" stroke-width="2.2"/></g>'
    return (f'<g class="sym" data-f="0.5"><path d="M{cx:.1f},{cy - r:.1f} A{r},{r} 0 0 0 {cx:.1f},{cy + r:.1f} Z" fill="{SYM}" '
            f'stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/></g>')


def pictogram(cats, syms, key, unit, head, slots=None):
    """A table: the category on the left, the symbols on the right (x.5 = a half symbol), the key above on the right."""
    s, gap, rh, fs = 36, 9, 54, 22
    r = s / 2
    slots = slots or max(5, math.ceil(max(syms)))
    cw0 = max(118, int(max(len(c) for c in list(cats) + [head[0]]) * fs * .55 + 28))
    cw1 = max(int(slots * (s + gap) + 22), int(len(head[1]) * fs * .55 + 24))
    Wt = cw0 + cw1 + 4
    keyh = 50
    b = ''
    kt = f'= {key} {unit}'
    kw = len(kt) * 11.5 + s + 14
    kx = Wt - kw - 2
    ksym = _sym(kx + r + 2, 24, r, 1).replace('class="sym"', 'class="ksym"')
    b += f'<g class="key">{ksym}' + _t(kx + s + 12, 32, kt, fs, 'start', cls='k') + '</g>'
    y0 = keyh
    hf = '#dcebfa'
    for x, w, t in ((2, cw0, head[0]), (2 + cw0, cw1, head[1])):
        b += f'<rect x="{x}" y="{y0}" width="{w}" height="{rh}" fill="{hf}" stroke="{INK}" stroke-width="2.2"/>' + _t(x + w / 2, y0 + rh / 2 + 8, t, fs, bold=True)
    for i, (c, v) in enumerate(zip(cats, syms)):
        y = y0 + (i + 1) * rh
        b += (f'<rect x="2" y="{y}" width="{cw0}" height="{rh}" fill="#fff" stroke="{INK}" stroke-width="2.2"/>' + _t(2 + cw0 / 2, y + rh / 2 + 8, c, fs)
              + f'<rect x="{2 + cw0}" y="{y}" width="{cw1}" height="{rh}" fill="#fff" stroke="{INK}" stroke-width="2.2"/>')
        full = int(v); half = v - full >= .5
        g = ''
        for k in range(full + (1 if half else 0)):
            g += _sym(2 + cw0 + 13 + r + k * (s + gap), y + rh / 2, r, 1 if k < full else .5)
        b += f'<g class="row" data-c="{c}">{g}</g>'
    return _svg(Wt + 2, y0 + (len(cats) + 1) * rh + 4, b)


def symbol_row(n, slots, show_half=True):
    """One picture graph row of n symbols (x.5 = a half) in a box `slots` wide: the options of "circle the row that shows ..."."""
    s, gap = 36, 9
    r = s / 2
    W = slots * (s + gap) + 22
    H = s + 22
    b = f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="8" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    full = int(n); half = n - full >= .5
    g = ''.join(_sym(13 + r + k * (s + gap), H / 2, r, 1 if k < full else .5) for k in range(full + (1 if half else 0)))
    return _svg(W, H, b + f'<g class="row" data-c="option">{g}</g>')


def decode_pictogram(svg_s):
    """{category: value} = (full symbols + halves) x the key, read from the drawing."""
    km = re.search(r'class="k"[^>]*>= ([0-9,]+) ', svg_s)
    key = _num(km.group(1)) if km else 1
    return {c: sum(map(float, re.findall(r'class="sym" data-f="([0-9.]+)"', g))) * key
            for c, g in re.findall(r'<g class="row" data-c="([^"]+)">(.*?)</g>(?=<rect|<g class="row"|</svg>)', svg_s, flags=re.S)}


def count_symbols(svg_s):
    return sum(map(float, re.findall(r'class="sym" data-f="([0-9.]+)"', svg_s)))


# ---------------------------------------------------------------- tally chart
def tally_marks(n, x0, y, h=36, d=11):
    """n tally marks in groups of 5 (4 upright, the 5th across), starting at x0, top y. Returns (svg, width)."""
    b, x = '', x0
    for g in range(0, n, 5):
        k = min(5, n - g)
        for i in range(min(k, 4)):
            b += f'<line class="t" x1="{x + i * d:.1f}" y1="{y}" x2="{x + i * d:.1f}" y2="{y + h}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
        if k == 5:
            b += f'<line class="t" x1="{x - 6:.1f}" y1="{y + h - 6}" x2="{x + 3 * d + 6:.1f}" y2="{y + 6}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
        x += 4 * d + 20
    return b, x - x0 - 20


def tally_chart(cats, counts, head):
    rh, fs = 56, 22
    cw0 = max(120, int(max(len(c) for c in list(cats) + [head]) * fs * .55 + 28))
    groups = max(3, -(-max(counts) // 5))
    cw1 = groups * 64 + 30
    W = cw0 + cw1 + 4
    b = ''
    for x, w, t in ((2, cw0, head), (2 + cw0, cw1, 'Tally')):
        b += f'<rect x="{x}" y="2" width="{w}" height="{rh}" fill="#dcebfa" stroke="{INK}" stroke-width="2.2"/>' + _t(x + w / 2, 2 + rh / 2 + 8, t, fs, bold=True)
    for i, (c, n) in enumerate(zip(cats, counts)):
        y = 2 + (i + 1) * rh
        b += (f'<rect x="2" y="{y}" width="{cw0}" height="{rh}" fill="#fff" stroke="{INK}" stroke-width="2.2"/>' + _t(2 + cw0 / 2, y + rh / 2 + 8, c, fs)
              + f'<rect x="{2 + cw0}" y="{y}" width="{cw1}" height="{rh}" fill="#fff" stroke="{INK}" stroke-width="2.2"/>')
        m, _ = tally_marks(n, 2 + cw0 + 22, y + 10)
        b += f'<g class="row" data-c="{c}">{m}</g>'
    return _svg(W + 2, 2 + (len(cats) + 1) * rh + 4, b)


def decode_tally(svg_s):
    return {c: len(re.findall(r'<line class="t"', g)) for c, g in re.findall(r'<g class="row" data-c="([^"]+)">(.*?)</g>', svg_s, flags=re.S)}


# ---------------------------------------------------------------- line plot
def line_plot(lo, hi, xs, unit='inches', W=480):
    x0, span = 36, W - 72
    k = hi - lo
    X = lambda v: x0 + span * (v - lo) / k
    tallest = max([xs.count(v) for v in set(xs)] or [1])
    st = 30
    H = 24 + max(4, tallest) * st + 78
    ya = H - 74
    b = f'<line x1="{x0 - 20}" y1="{ya}" x2="{x0 + span + 20}" y2="{ya}" stroke="{INK}" stroke-width="3"/>'
    for v in range(lo, hi + 1):
        b += f'<line x1="{X(v):.1f}" y1="{ya - 9}" x2="{X(v):.1f}" y2="{ya + 9}" stroke="{INK}" stroke-width="2.4"/>' + _t(X(v), ya + 34, v, 22, cls='tk')
    b += _t(x0 + span / 2, ya + 66, unit, 20)
    for v in sorted(set(xs)):
        for j in range(xs.count(v)):
            cx, cy, d = X(v), ya - 26 - j * st, 10
            b += (f'<g class="x" data-cx="{cx:.1f}"><line x1="{cx - d:.1f}" y1="{cy - d:.1f}" x2="{cx + d:.1f}" y2="{cy + d:.1f}" stroke="#1F4E8C" stroke-width="3.4" stroke-linecap="round"/>'
                  f'<line x1="{cx - d:.1f}" y1="{cy + d:.1f}" x2="{cx + d:.1f}" y2="{cy - d:.1f}" stroke="#1F4E8C" stroke-width="3.4" stroke-linecap="round"/></g>')
    return _svg(W, H, b)


def decode_line_plot(svg_s):
    """{length: number of X marks over it}: each X goes to the tick mark label nearest its x."""
    ticks = [(float(x), int(t)) for x, t in re.findall(r'<text class="tk" x="([0-9.]+)"[^>]*>(\d+)</text>', svg_s)]
    out = {t: 0 for _, t in ticks}
    for cx in re.findall(r'<g class="x" data-cx="([0-9.]+)"', svg_s):
        out[min(ticks, key=lambda p: abs(p[0] - float(cx)))[1]] += 1
    return out


# ---------------------------------------------------------------- tables
def table(head, rows, w0=140, w=112):
    """A data table (two-way table). rows: [[label, n, n, ...]]; a None cell prints as a box with '?'."""
    rh, fs = 58, 24
    ws = [w0] + [w] * (len(head) - 1)
    xs = [2]
    for x in ws[:-1]: xs.append(xs[-1] + x)
    b = ''
    for j, (x, cw, t) in enumerate(zip(xs, ws, head)):
        b += f'<rect x="{x}" y="2" width="{cw}" height="{rh}" fill="#dcebfa" stroke="{INK}" stroke-width="2.2"/>' + _t(x + cw / 2, 2 + rh / 2 + 8, t, fs - 2, bold=True)
    for i, row in enumerate(rows, 1):
        y = 2 + i * rh
        for j, (x, cw, v) in enumerate(zip(xs, ws, row)):
            fill = '#dcebfa' if j == 0 else '#fff'
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="2.2"/>'
            if j == 0:
                b += _t(x + cw / 2, y + rh / 2 + 8, v, fs - 2, bold=True)
            elif v is None:
                b += (f'<rect x="{x + cw / 2 - 22}" y="{y + 10}" width="44" height="{rh - 20}" fill="#fff" stroke="#1F4E8C" stroke-width="2.4" stroke-dasharray="5 3"/>'
                      + _t(x + cw / 2, y + rh / 2 + 8, '?', fs, extra=f' data-q="{i},{j}"'))
            else:
                b += _t(x + cw / 2, y + rh / 2 + 8, f'{v}', fs, cls='cell', extra=f' data-rc="{i},{j}"')
    return _svg(sum(ws) + 4, 2 + (len(rows) + 1) * rh + 2, b)


def decode_table(svg_s):
    """{(row, col): number} for the printed cells, and the (row, col) of the '?' box."""
    cells = {tuple(map(int, rc.split(','))): int(v) for rc, v in re.findall(r'<text class="cell"[^>]*data-rc="([0-9,]+)"[^>]*>(\d+)</text>', svg_s)}
    q = re.search(r'data-q="(\d+),(\d+)"', svg_s)
    return cells, (tuple(map(int, q.groups())) if q else None)


# ---------------------------------------------------------------- sort and count (objects of 2 kinds)
def objects(kinds, rng, cols=5, rows=2, cell=92, s=70):
    """kinds: a list of object names ('date', 'banana', 'camel', 'sheep', 'circle', 'triangle'), one per object, in
    random cells of a cols x rows grid (no overlap)."""
    import os, sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    import pictures as P
    cells = rng.sample(range(cols * rows), len(kinds))
    b = ''
    W, H = cols * cell + 10, rows * cell + 10
    for k, c in zip(kinds, cells):
        cx = 5 + (c % cols + .5) * cell + rng.randint(-6, 6)
        cy = 5 + (c // cols + .5) * cell + rng.randint(-5, 5)
        pic = P.draw(k, cx, cy, s) if P.has(k) else None
        if pic is None:
            r = s * .4
            if k == 'circle':
                pic = f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="#f28c38" stroke="{INK}" stroke-width="2.6"/>'
            elif k == 'triangle':
                pic = f'<polygon points="{cx},{cy - r:.1f} {cx + r * 1.1:.1f},{cy + r * .85:.1f} {cx - r * 1.1:.1f},{cy + r * .85:.1f}" fill="#5aa9e6" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
            else:
                pic = f'<rect x="{cx - r:.1f}" y="{cy - r:.1f}" width="{2 * r:.1f}" height="{2 * r:.1f}" fill="#8fd18b" stroke="{INK}" stroke-width="2.6"/>'
        b += f'<g class="obj" data-k="{k}">{pic}</g>'
    return _svg(W, H, b)


def decode_objects(svg_s):
    out = {}
    for k in re.findall(r'<g class="obj" data-k="([a-z]+)">', svg_s): out[k] = out.get(k, 0) + 1
    return out
