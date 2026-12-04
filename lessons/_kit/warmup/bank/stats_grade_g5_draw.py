"""Drawings for the Grade 5 statistics lessons (stats_grade_g5.py): pie charts, dual bar charts and cube towers for the
mean, and the code that READS them back (decode_*), so solve() works each answer out from what the picture shows.

Our own SVG (no White Rose, Corbett or K5 Learning art). Pie charts are 298 x 298 with 24-unit labels inside the
sectors, so at their smallest print size (min_h_mm 44) every label is at least 3.5 mm. Each sector is
<path class="sec" data-c="Bus" d="M cx,cy L x1,y1 A r,r 0 large,1 x2,y2 Z">: decode_pie works its fraction out from the
two end points of its arc. Dual bars: <rect class="bar" data-g="0|1" data-c="...">, gridlines <line class="g">, scale
labels <text class="s"> (as bank/stats_draw.py, so its decode_scale reads them). Towers: <rect class="cube" data-t="j">.
"""
import math
import re
from fractions import Fraction as Fr

from . import stats_draw as SD

INK = '#222'
F = 'font-family="Andika, sans-serif"'
PCOL = ['#8cc4ee', '#f7b27a', '#a5dca1', '#f7df6e', '#d3b4e6', '#f4a9a9']
PIE_MIN_H = 40              # 25-unit labels of a 282-unit circle at 40 mm: 3.5 mm


def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">{body}</svg>'


def text(x, y, s, fs=24, anchor='middle', bold=False, cls='', extra=''):
    c = f' class="{cls}"' if cls else ''
    b = ' font-weight="700"' if bold else ''
    return f'<text{c} x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}"{b} text-anchor="{anchor}"{extra}>{s}</text>'


# ---------------------------------------------------------------- pie chart
def pie(secs, second=None, parts=None, fills=None, R=135, pad=6):
    """secs: [(name, Fraction)] adding to 1, drawn clockwise from the top. second: {name: '25%' | '90°' | '?'} a second
    label line. parts: draw dashed lines every 1/parts (the equal parts). fills: {name: color} ('#fff' for unshaded)."""
    c = R + pad
    P = lambda th: (c + R * math.sin(th), c - R * math.cos(th))
    b = ''
    th = 0.0
    for k, (nm, f) in enumerate(secs):
        th2 = th + 2 * math.pi * float(f)
        (x1, y1), (x2, y2) = P(th), P(th2)
        large = 1 if f > Fr(1, 2) else 0
        col = (fills or {}).get(nm, PCOL[k % len(PCOL)])
        b += (f'<path class="sec" data-c="{nm}" d="M{c:.2f},{c:.2f} L{x1:.2f},{y1:.2f} A{R},{R} 0 {large},1 {x2:.2f},{y2:.2f} Z" '
              f'fill="{col}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>')
        th = th2
    if parts:
        for m in range(parts):
            x, y = P(2 * math.pi * m / parts)
            b += f'<line x1="{c}" y1="{c}" x2="{x:.2f}" y2="{y:.2f}" stroke="#555" stroke-width="1.6" stroke-dasharray="6 5"/>'
    th = 0.0
    for nm, f in secs:
        mid = th + math.pi * float(f)
        th += 2 * math.pi * float(f)
        rr = R * (.58 if f >= Fr(1, 4) else .64 if f > Fr(1, 8) else .75)
        x, y = c + rr * math.sin(mid), c - rr * math.cos(mid)
        sec = (second or {}).get(nm)
        if nm:
            b += text(x, y + (-3 if sec else 8), nm, 25, bold=True, cls='nm')
        if sec:
            b += text(x, y + (25 if nm else 8), sec, 25, cls='lb', extra=f' data-c="{nm}"')
    b += f'<circle cx="{c}" cy="{c}" r="{R}" fill="none" stroke="{INK}" stroke-width="3"/>'
    return svg(2 * c, 2 * c, b)


def decode_pie(s):
    """[(name, fraction of the circle)] in drawing order, worked out from each sector's arc end points."""
    out = []
    for nm, d in re.findall(r'<path class="sec" data-c="([^"]*)" d="([^"]+)"', s):
        n = [float(v) for v in re.findall(r'-?[\d.]+', d)]
        cx, cy, x1, y1, r, _, _, large, sweep, x2, y2 = n
        a1 = math.atan2(x1 - cx, cy - y1)
        a2 = math.atan2(x2 - cx, cy - y2)
        da = (a2 - a1) % (2 * math.pi)
        if (da > math.pi) != bool(large): raise ValueError('the arc flag does not match the arc')
        out.append((nm, Fr(da / (2 * math.pi)).limit_denominator(40)))
    if sum(f for _, f in out) != 1: raise ValueError(f'the sectors add to {sum(f for _, f in out)}')
    return out


def pie_labels(s):
    return {c: t for c, t in re.findall(r'<text class="lb"[^>]*data-c="([^"]*)">([^<]*)</text>', s)}


# ---------------------------------------------------------------- dual bar chart
DCOL = ['#3a78c2', '#f7d84a']


def dual_bar(cats, groups, vals, step, top, W=440, H=280):
    """vals[i] = (group 0 value, group 1 value) for category i. A key at the top."""
    L, R, T, B = 60, 10, 62, 44
    ph = H - T - B
    k = top // step
    y0 = T + ph
    gy = lambda i: y0 - ph * i / k
    b = ''
    kx = L
    for g, (nm, col) in enumerate(zip(groups, DCOL)):
        b += f'<rect x="{kx}" y="12" width="26" height="26" fill="{col}" stroke="{INK}" stroke-width="2"/>' + text(kx + 34, 33, nm, 22, 'start')
        kx += 34 + len(nm) * 12 + 30
    for i in range(k + 1):
        y = gy(i)
        if i: b += f'<line class="g" x1="{L}" y1="{y:.2f}" x2="{W - R}" y2="{y:.2f}" stroke="#bbb" stroke-width="1.3"/>'
        b += f'<text class="s" x="{L - 9}" y="{y + 7:.2f}" {F} font-size="22" text-anchor="end">{i * step}</text>'
        b += f'<line x1="{L - 6}" y1="{y:.1f}" x2="{L}" y2="{y:.1f}" stroke="{INK}" stroke-width="2"/>'
    n = len(cats)
    slot = (W - L - R) / n
    bw = min(40, slot * .34)
    for j, (c, (a, bb)) in enumerate(zip(cats, vals)):
        cx = L + slot * (j + .5)
        for g, v in enumerate((a, bb)):
            x = cx - bw if g == 0 else cx
            hgt = ph * v / top
            b += (f'<rect class="bar" data-g="{g}" data-c="{c}" x="{x:.1f}" y="{y0 - hgt:.2f}" width="{bw:.1f}" height="{hgt:.2f}" '
                  f'fill="{DCOL[g]}" stroke="{INK}" stroke-width="2"/>')
        b += text(cx, H - 14, c, 22)
    b += (f'<line x1="{L}" y1="{T - 6}" x2="{L}" y2="{y0}" stroke="{INK}" stroke-width="2.6"/>'
          f'<line x1="{L}" y1="{y0}" x2="{W - R}" y2="{y0}" stroke="{INK}" stroke-width="2.6"/>'
          f'<line class="g" x1="{L}" y1="{y0}" x2="{L}" y2="{y0}" stroke="none"/>')
    return svg(W, H, b)


def decode_dual(s):
    """{(category, group): value} read off the drawn scale."""
    base, gap, step, _, _ = SD.decode_scale(s)
    out = {}
    for g, c, y, h in re.findall(r'<rect class="bar" data-g="(\d)" data-c="([^"]+)" x="[^"]*" y="([0-9.]+)" width="[^"]*" height="([0-9.]+)"', s):
        if abs(float(y) + float(h) - base) > 1: raise ValueError('a bar does not start on the axis')
        raw = (base - float(y)) / gap
        if abs(raw - round(raw)) > .03: raise ValueError('a bar ends between lines')
        out[(c, int(g))] = int(round(raw) * step)
    return out


# ---------------------------------------------------------------- cube towers (the mean)
def towers(hs, size=28):
    n = len(hs)
    gap = 34
    W = n * size + (n - 1) * gap + 20
    H = max(hs) * size + 16
    b = ''
    for j, h in enumerate(hs):
        x = 10 + j * (size + gap)
        for k in range(h):
            y = H - 8 - (k + 1) * size
            b += f'<rect class="cube" data-t="{j}" x="{x}" y="{y}" width="{size}" height="{size}" fill="{PCOL[j % len(PCOL)]}" stroke="{INK}" stroke-width="2"/>'
    b += f'<line x1="2" y1="{H - 8}" x2="{W - 2}" y2="{H - 8}" stroke="{INK}" stroke-width="2.4"/>'
    return svg(W, H, b)


def decode_towers(s):
    t = re.findall(r'<rect class="cube" data-t="(\d+)"', s)
    return [t.count(str(j)) for j in range(len(set(t)))]
