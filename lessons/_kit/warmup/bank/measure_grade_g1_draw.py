"""Drawings for the Grade 1 measure lessons that measure_grade_g1.py makes itself: a thermometer in °C, meter sticks
laid end to end under an object, and an object along a meter tape; and the code that READS them back, so solve() works
each answer out from the picture. Our own SVG (no White Rose, Corbett or K5 Learning art).
Markers: thermometer tick marks <line class="tk" data-y>, labels <text class="s">, liquid <rect class="liq" data-y>;
meter sticks <rect class="stick">, the object <rect class="obj">, tape labels <text class="tl">.
"""
import re

INK = '#222'
F = 'font-family="Andika, sans-serif"'


def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">{body}</svg>'


def text(x, y, s, fs=24, anchor='middle', bold=False, cls='', extra='', fill=None):
    c = f' class="{cls}"' if cls else ''
    b = ' font-weight="700"' if bold else ''
    f = f' fill="{fill}"' if fill else ''
    return f'<text{c} x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}"{b}{f} text-anchor="{anchor}"{extra}>{s}</text>'


# ---------------------------------------------------------------- thermometer
THERMO_MIN_H = 45            # 24-unit labels of a 336-unit drawing: about 3.2 mm
THERMO_SHORT_MIN_H = 28      # the short one (0 to 30): 28-unit labels of a 264-unit drawing: about 3 mm


def thermo(v, hi=50, minor=2, every=10, span=218, fs=24):
    """A thermometer 0 to hi °C, a mark every `minor`, a label every `every`, the red liquid up to v.
    span: the scale's length in drawing units (218, or 150 for the short 0 to 30 one); fs: the label size."""
    yt = 56
    y0 = yt + span
    W, H = 150, y0 + 62
    tx, tw = 88, 22
    Y = lambda t: y0 - (y0 - yt) * t / hi
    b = text(tx + tw / 2, 28, '°C', 24, bold=True)
    b += (f'<rect x="{tx}" y="{yt - 14}" width="{tw}" height="{y0 - yt + 34}" rx="{tw / 2}" fill="#fff" stroke="{INK}" stroke-width="2.6"/>'
          f'<circle cx="{tx + tw / 2}" cy="{y0 + 30}" r="22" fill="#e74c3c" stroke="{INK}" stroke-width="2.6"/>')
    ly = Y(v)
    b += f'<rect class="liq" data-y="{ly:.2f}" x="{tx + 5}" y="{ly:.2f}" width="{tw - 10}" height="{y0 + 14 - ly:.2f}" fill="#e74c3c"/>'
    for t in range(0, hi + 1, minor):
        y = Y(t)
        big = t % every == 0
        b += f'<line class="tk" data-y="{y:.2f}" x1="{tx - (20 if big else 11)}" y1="{y:.2f}" x2="{tx}" y2="{y:.2f}" stroke="{INK}" stroke-width="{2.4 if big else 1.6}"/>'
        if big: b += f'<text class="s" x="{tx - 26}" y="{y + 8:.2f}" {F} font-size="{fs}" text-anchor="end">{t}</text>'
    return svg(W, H, b)


def read_thermo(s):
    """the temperature the liquid shows, read against the printed labels; it must end on a mark."""
    labs = [(float(y) - 8, int(t)) for y, t in re.findall(r'<text class="s" x="[^"]*" y="([0-9.]+)"[^>]*>(\d+)</text>', s)]
    (ya, va), (yb, vb) = labs[0], labs[-1]
    ly = float(re.search(r'class="liq" data-y="([0-9.]+)"', s).group(1))
    ticks = [float(y) for y in re.findall(r'class="tk" data-y="([0-9.]+)"', s)]
    if min(abs(ly - t) for t in ticks) > .05: raise ValueError('the liquid does not end on a mark')
    v = va + (ly - ya) / (yb - ya) * (vb - va)
    if abs(v - round(v)) > .02: raise ValueError(f'not a whole degree: {v}')
    return int(round(v))


# ---------------------------------------------------------------- meter sticks and a meter tape
OBJ_COL = {'rope': '#c39bd3', 'rug': '#f28c38', 'table': '#b5835a', 'bench': '#8fd18b', 'mat': '#5aa9e6', 'board': '#9ad4d6'}


def _obj(x, y, w, name, h=40):
    return (f'<rect class="obj" x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="8" fill="{OBJ_COL.get(name, "#c39bd3")}" stroke="{INK}" stroke-width="2.4"/>'
            + text(x + w / 2, y + h / 2 + 8, name, 22, bold=True))


def sticks(n, name, sw=72):
    """the object above n meter sticks laid end to end (it is exactly n m long)."""
    x0 = 14
    W, H = x0 * 2 + n * sw, 128
    b = _obj(x0, 10, n * sw, name)
    for i in range(n):
        x = x0 + i * sw
        b += (f'<rect class="stick" x="{x:.1f}" y="66" width="{sw}" height="36" fill="{"#fde9a8" if i % 2 else "#f6c1b8"}" stroke="{INK}" stroke-width="2.2"/>'
              + text(x + sw / 2, 92, '1 m', 22))
    b += f'<line x1="{x0}" y1="6" x2="{x0}" y2="{H - 4}" stroke="#888" stroke-width="1.6" stroke-dasharray="5 4"/>'
    b += f'<line x1="{x0 + n * sw}" y1="6" x2="{x0 + n * sw}" y2="{H - 4}" stroke="#888" stroke-width="1.6" stroke-dasharray="5 4"/>'
    return svg(W, H, b)


def count_sticks(s):
    """how many meter sticks the object covers, end to end."""
    o = re.search(r'<rect class="obj" x="([0-9.]+)" y="[^"]*" width="([0-9.]+)"', s)
    ox, ow = float(o.group(1)), float(o.group(2))
    st = [(float(x), float(w)) for x, w in re.findall(r'<rect class="stick" x="([0-9.]+)" y="[^"]*" width="([0-9.]+)"', s)]
    st.sort()
    if abs(st[0][0] - ox) > .5 or abs(st[-1][0] + st[-1][1] - (ox + ow)) > .5: raise ValueError('the object does not match the sticks')
    for (a, w), (b2, _) in zip(st, st[1:]):
        if abs(a + w - b2) > .5: raise ValueError('a gap between sticks')
    return len(st)


def tape(L, top, name, unit=64):
    """the object from 0 along a meter tape marked every meter (0 to top m); L in tenths of a meter."""
    x0 = 30
    W, H = x0 * 2 + top * unit, 150
    b = _obj(x0, 12, unit * L / 10, name)
    ya = 76
    b += f'<rect x="{x0 - 8}" y="{ya}" width="{top * unit + 16}" height="34" rx="4" fill="#fff6d6" stroke="{INK}" stroke-width="2.2"/>'
    for m in range(top * 2 + 1):
        x = x0 + m * unit / 2
        b += f'<line x1="{x:.1f}" y1="{ya}" x2="{x:.1f}" y2="{ya + (20 if m % 2 == 0 else 11)}" stroke="{INK}" stroke-width="{2.4 if m % 2 == 0 else 1.6}"/>'
        if m % 2 == 0: b += text(x, ya + 62, m // 2, 24, cls='tl', extra=f' data-x="{x:.1f}"')
    b += text(x0 + top * unit + 18, ya + 62, 'm', 22, anchor='start')
    b += f'<line x1="{x0}" y1="8" x2="{x0}" y2="{ya}" stroke="#888" stroke-width="1.6" stroke-dasharray="5 4"/>'
    return svg(W + 30, H, b)


def read_tape(s):
    """the object's length in m (a float), read against the printed meter labels."""
    o = re.search(r'<rect class="obj" x="([0-9.]+)" y="[^"]*" width="([0-9.]+)"', s)
    ox, ow = float(o.group(1)), float(o.group(2))
    labs = sorted((float(x), int(t)) for x, t in re.findall(r'<text class="tl" x="[^"]*" y="[^"]*"[^>]*data-x="([0-9.]+)">(\d+)</text>', s))
    (xa, va), (xb, vb) = labs[0], labs[-1]
    if abs(ox - xa) > .5 or va != 0: raise ValueError('the object does not start at 0')
    return (ox + ow - xa) / (xb - xa) * (vb - va)
