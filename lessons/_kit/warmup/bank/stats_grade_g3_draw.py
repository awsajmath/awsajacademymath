"""Drawings for the Grade 3 to 5 statistics lessons (stats_grade_g3.py, stats_grade_g4.py, stats_grade_g5.py): line graphs
and fraction line plots, and the code that READS them back (decode_*), so solve() works each answer out from what the
picture shows, not from the generator's numbers.

Our own SVG (no White Rose, Corbett or K5 Learning art). Line graphs are drawn 350 x 320 with 24-unit labels, so at the
smallest print size (min_h_mm 47, about 51 mm wide, which fits a 58 mm homework card) every label is at least 3.5 mm.
Markers for the readers: gridlines <line class="g">, scale labels <text class="s">, x labels <text class="xl" data-i>,
points <circle class="pt" data-i>, candidate points <g class="cand" data-l="A">, the boxed scale label <g class="mbox">;
line plot check labels <g class="tk"> (whole <text class="tw">, numerator "tn", denominator "td"), X marks <g class="x">.
"""
import re
from fractions import Fraction as Fr

INK = '#222'
F = 'font-family="Andika, sans-serif"'
LINE = '#1F4E8C'


def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">{body}</svg>'


def text(x, y, s, fs=24, anchor='middle', bold=False, cls='', extra=''):
    c = f' class="{cls}"' if cls else ''
    b = ' font-weight="700"' if bold else ''
    return f'<text{c} x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}"{b} text-anchor="{anchor}"{extra}>{s}</text>'


def fmt(v):
    v = float(v)
    return f'{int(v):,}' if v == int(v) else f'{v:g}'


# ---------------------------------------------------------------- line graph
LG = dict(W=350, H=272, L=64, R=14, T=40, B=68, FS=24)
LG_MIN_H = 40              # 3.5 mm labels: 24 units of 272 at 40 mm tall; then 51 mm wide (fits a 58 mm card)


def line_graph(xl, ys, step, top, xtitle, yunit, missing=None, hide=None, cands=None):
    """A line graph: x labels xl, values ys (None: no point), the y scale 0 to top in steps (top/step <= 8), every line
    labeled. missing: a scale index drawn as a box with '?'. hide: an x index with no point (the line skips it).
    cands: [(letter, value)] hollow points at x index `hide` for "which point is right"."""
    W, H, L, R, T, B, fs = (LG[k] for k in ('W', 'H', 'L', 'R', 'T', 'B', 'FS'))
    L = max(L, 20 + 13.5 * len(fmt(top)))            # room for the longest scale label ("1,500")
    pw, ph = W - L - R, H - T - B
    k = top // step
    y0 = T + ph
    gy = lambda v: y0 - ph * v / top
    n = len(xl)
    gx = lambda j: L + pw * (j + .5) / n
    b = ''
    for j in range(n):
        b += f'<line x1="{gx(j):.1f}" y1="{T - 4}" x2="{gx(j):.1f}" y2="{y0}" stroke="#ddd" stroke-width="1.2"/>'
    for i in range(k + 1):
        y = gy(i * step)
        if i: b += f'<line class="g" x1="{L}" y1="{y:.2f}" x2="{W - R}" y2="{y:.2f}" stroke="#bbb" stroke-width="1.3"/>'
        if i == missing:
            b += (f'<g class="mbox" data-y="{y:.2f}"><rect x="{L - 56:.1f}" y="{y - 15:.1f}" width="46" height="30" fill="#fff" stroke="{INK}" '
                  f'stroke-width="2.2"/>' + text(L - 33, y + 8, '?', 22, bold=True) + '</g>')
        else:
            b += f'<text class="s" x="{L - 9}" y="{y + 8:.2f}" {F} font-size="{fs}" text-anchor="end">{fmt(i * step)}</text>'
        b += f'<line x1="{L - 6}" y1="{y:.1f}" x2="{L}" y2="{y:.1f}" stroke="{INK}" stroke-width="2"/>'
    for j, t in enumerate(xl):
        b += text(gx(j), y0 + 30, t, fs, cls='xl', extra=f' data-i="{j}"')
    b += text(L + pw / 2, H - 8, xtitle, fs)
    b += text(14, T - 18, yunit, fs, anchor='start')
    b += (f'<line x1="{L}" y1="{T - 8}" x2="{L}" y2="{y0}" stroke="{INK}" stroke-width="2.6"/>'
          f'<line x1="{L}" y1="{y0}" x2="{W - R}" y2="{y0}" stroke="{INK}" stroke-width="2.6"/>'
          f'<line class="g" x1="{L}" y1="{y0}" x2="{L}" y2="{y0}" stroke="none"/>')
    pts = [(j, gx(j), gy(v)) for j, v in enumerate(ys) if v is not None and j != hide]
    for (j1, x1, y1), (j2, x2, y2) in zip(pts, pts[1:]):
        if j2 == j1 + 1:
            b += f'<line x1="{x1:.1f}" y1="{y1:.2f}" x2="{x2:.1f}" y2="{y2:.2f}" stroke="{LINE}" stroke-width="3.4" stroke-linecap="round"/>'
    for j, x, y in pts:
        b += f'<circle class="pt" data-i="{j}" cx="{x:.1f}" cy="{y:.2f}" r="6.5" fill="{LINE}" stroke="#fff" stroke-width="1.5"/>'
    for lt, v in cands or []:
        x, y = gx(hide), gy(v)
        b += (f'<g class="cand" data-l="{lt}" data-cy="{y:.2f}"><circle cx="{x:.1f}" cy="{y:.2f}" r="8" fill="#fff" stroke="#c0392b" stroke-width="3"/>'
              + text(x + 14, y + 8, lt, fs, anchor='start', bold=True) + '</g>')
    return svg(W, H, b)


def decode_axis(s):
    """(base y, gap between lines, step): read from the gridlines and the printed scale labels."""
    ys = sorted({round(float(y), 2) for y in re.findall(r'<line class="g" x1="[^"]*" y1="([0-9.]+)"', s)}, reverse=True)
    base, gap = ys[0], ys[0] - ys[1]
    steps = set()
    for y, t in re.findall(r'<text class="s" x="[^"]*" y="([0-9.]+)"[^>]*>([0-9,.]+)</text>', s):
        i = round((base - (float(y) - 8)) / gap)
        v = float(t.replace(',', ''))
        if i: steps.add(v / i)
        elif v: raise ValueError('the 0 label is not 0')
    if len(steps) != 1: raise ValueError(f'scale labels disagree: {steps}')
    return base, gap, steps.pop()


def _read_y(y, base, gap, step, halves=True):
    raw = (base - y) / gap * (2 if halves else 1)
    if abs(raw - round(raw)) > .03: raise ValueError(f'a point is not on a line or halfway ({raw})')
    v = round(raw) * step / (2 if halves else 1)
    return int(v) if v == int(v) else v


def decode_line(s):
    """{x index: value} of the drawn points, and the x labels [label]."""
    base, gap, step = decode_axis(s)
    pts = {int(i): _read_y(float(y), base, gap, step) for i, y in re.findall(r'<circle class="pt" data-i="(\d+)" cx="[^"]*" cy="([0-9.]+)"', s)}
    xl = [t for _, t in sorted((int(i), t) for i, t in re.findall(r'<text class="xl"[^>]*data-i="(\d+)">([^<]*)</text>', s))]
    return pts, xl


def decode_cands(s):
    base, gap, step = decode_axis(s)
    return {l: _read_y(float(y), base, gap, step) for l, y in re.findall(r'<g class="cand" data-l="([A-C])" data-cy="([0-9.]+)"', s)}


def decode_mbox(s):
    base, gap, step = decode_axis(s)
    y = float(re.search(r'<g class="mbox" data-y="([0-9.]+)"', s).group(1))
    v = round((base - y) / gap) * step
    return int(v) if v == int(v) else v


# ---------------------------------------------------------------- line plot with fractions
LP_MIN_H = 37


def _flabel(x, y, v, d, simplify):
    """a tick mark label: the whole number big, the fraction stacked (numerator over denominator)."""
    w, f = int(v), v - int(v)
    if not f:
        return f'<g class="tk" data-x="{x:.1f}">' + text(x, y + 20, w, 26, cls='tw') + '</g>'
    n, d = (int(f * d), d) if not simplify else (f.numerator, f.denominator)
    g = f'<g class="tk" data-x="{x:.1f}">'
    fx = x
    if w:
        g += text(x - 8, y + 20, w, 26, cls='tw')
        fx = x + 9
    g += (text(fx, y + 6, n, 21, cls='tn') + f'<line x1="{fx - 7:.1f}" y1="{y + 12}" x2="{fx + 7:.1f}" y2="{y + 12}" stroke="{INK}" stroke-width="2"/>'
          + text(fx, y + 32, d, 21, cls='td'))
    return g + '</g>'


def frac_plot(lo, hi, d, xs, unit, simplify=True, W=360):
    """A line plot from lo to hi (Fractions) with a check off every 1/d, an X over the tick mark for each value in xs.
    simplify False: the labels keep the plot's denominator (G4 eighths: 2/8, 4/8, 6/8)."""
    ticks = [lo + Fr(m, d) for m in range(int((hi - lo) * d) + 1)]
    x0, span = 30, W - 60
    X = lambda v: x0 + span * float((v - lo) / (hi - lo))
    tallest = max([xs.count(v) for v in set(xs)] or [1])
    st = 26
    ya = 24 + max(4, tallest) * st + 14
    H = ya + 84
    b = f'<line x1="{x0 - 18}" y1="{ya}" x2="{x0 + span + 18}" y2="{ya}" stroke="{INK}" stroke-width="3"/>'
    for v in ticks:
        big = v.denominator == 1
        b += f'<line x1="{X(v):.1f}" y1="{ya - (11 if big else 8)}" x2="{X(v):.1f}" y2="{ya + (11 if big else 8)}" stroke="{INK}" stroke-width="2.4"/>'
        b += _flabel(X(v), ya + 22, v, d, simplify)
    b += text(x0 + span / 2, H - 6, unit, 22)
    for v in sorted(set(xs)):
        for j in range(xs.count(v)):
            cx, cy, r = X(v), ya - 22 - j * st, 9
            b += (f'<g class="x" data-cx="{cx:.1f}"><line x1="{cx - r:.1f}" y1="{cy - r:.1f}" x2="{cx + r:.1f}" y2="{cy + r:.1f}" stroke="{LINE}" stroke-width="3.4" stroke-linecap="round"/>'
                  f'<line x1="{cx - r:.1f}" y1="{cy + r:.1f}" x2="{cx + r:.1f}" y2="{cy - r:.1f}" stroke="{LINE}" stroke-width="3.4" stroke-linecap="round"/></g>')
    return svg(W, H, b)


def decode_frac_plot(s):
    """{value (Fraction): number of X marks over it}, the values read from the printed check labels."""
    ticks = []
    for x, g in re.findall(r'<g class="tk" data-x="([0-9.]+)">(.*?)</g>', s, flags=re.S):
        w = re.search(r'class="tw"[^>]*>(\d+)<', g)
        n = re.search(r'class="tn"[^>]*>(\d+)<', g)
        dd = re.search(r'class="td"[^>]*>(\d+)<', g)
        v = Fr(int(w.group(1)) if w else 0) + (Fr(int(n.group(1)), int(dd.group(1))) if n else 0)
        ticks.append((float(x), v))
    out = {v: 0 for _, v in ticks}
    for cx in re.findall(r'<g class="x" data-cx="([0-9.]+)"', s):
        p = min(ticks, key=lambda t: abs(t[0] - float(cx)))
        if abs(p[0] - float(cx)) > .5: raise ValueError('an X is not over a tick')
        out[p[1]] += 1
    return out
