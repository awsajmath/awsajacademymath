"""Shared drawings and frames for the G1 (WRM Y2 Autumn Block 2) 2-digit addition and subtraction lessons.
Not auto-loaded (leading underscore). Base 10 is drawn WRM style in a Tens / Ones chart: tens as horizontal rods
stacked one under another, ones as cubes in rows of 5, so the picture is organised and easy to count."""
import math
import svg
from lessons import BOX, SBOX

_F = 'font-family="Andika, sans-serif"'
YEL, RED, BLUE = "#f2c300", "#d62828", "#1f5fbf"
HEAD_T, HEAD_O = "#fdeebd", "#f8cfca"


def _hrod(x, y, s, dashed=False):
    if dashed:
        return f'<rect x="{x}" y="{y}" width="{10*s}" height="{s}" fill="none" stroke="#888" stroke-width="1.6" stroke-dasharray="5,4"/>'
    b = f'<rect x="{x}" y="{y}" width="{10*s}" height="{s}" fill="{YEL}" stroke="#222" stroke-width="1.5"/>'
    for i in range(1, 10):
        b += f'<line x1="{x+i*s}" y1="{y}" x2="{x+i*s}" y2="{y+s}" stroke="#8a6d00" stroke-width="0.8"/>'
    return b


def _cube(x, y, s):
    return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{RED}" stroke="#222" stroke-width="1.4"/>'


def _cross(x1, y1, x2, y2, w=3):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{BLUE}" stroke-width="{w}" stroke-linecap="round"/>'


def to_chart(rows, s=12, sign="+", cross=None, ring=None, ghost=None, heads=True, write=False, cs=19):
    """Tens / Ones chart. rows = [(tens, ones), ...]; sign is drawn on the left between rows.
    Rods lie flat (one under another); ones are bigger cubes in rows of 5 so they are easy to count.
    cross = [(tens, ones) to cross out per row] (the last rods / cubes); ring = row indexes whose first 10 ones get a
    dashed ring (an exchange); ghost = {row: n} n dashed, crossed rods = tens that were exchanged away."""
    cross = cross or [(0, 0)] * len(rows)
    ring, ghost = ring or [], ghost or {}
    gap = 5
    tw, ow = 10 * s + 22, 5 * (cs + 4) + 16
    lx = 30 if len(rows) > 1 else 4
    hh = 26 if heads else 0
    y, body = 3, ""
    if heads:
        body += (f'<rect x="{lx}" y="{y}" width="{tw}" height="{hh}" fill="{HEAD_T}" stroke="#222" stroke-width="2"/>'
                 f'<text x="{lx+tw/2}" y="{y+19}" {_F} font-size="17" font-weight="700" text-anchor="middle">Tens</text>'
                 f'<rect x="{lx+tw}" y="{y}" width="{ow}" height="{hh}" fill="{HEAD_O}" stroke="#222" stroke-width="2"/>'
                 f'<text x="{lx+tw+ow/2}" y="{y+19}" {_F} font-size="17" font-weight="700" text-anchor="middle">Ones</text>')
        y += hh
    for r, (t, o) in enumerate(rows):
        g = ghost.get(r, 0)
        h = max((t + g) * (s + gap) - gap, math.ceil(max(o, 1) / 5) * (cs + 4) - 4, 2 * (s + gap)) + 16
        body += (f'<rect x="{lx}" y="{y}" width="{tw}" height="{h}" fill="white" stroke="#222" stroke-width="2"/>'
                 f'<rect x="{lx+tw}" y="{y}" width="{ow}" height="{h}" fill="white" stroke="#222" stroke-width="2"/>')
        ct, co = cross[r]
        for i in range(t + g):
            ry = y + 8 + i * (s + gap)
            if i < t:
                body += _hrod(lx + 11, ry, s)
                if i >= t - ct:
                    body += _cross(lx + 6, ry + s + 3, lx + 16 + 10 * s, ry - 3)
            else:
                body += _hrod(lx + 11, ry, s, dashed=True) + _cross(lx + 6, ry + s + 3, lx + 16 + 10 * s, ry - 3, 2)
        for i in range(o):
            cx, cy = lx + tw + 10 + (i % 5) * (cs + 4), y + 8 + (i // 5) * (cs + 4)
            body += _cube(cx, cy, cs)
            if i >= o - co:
                body += _cross(cx - 3, cy + cs + 3, cx + cs + 3, cy - 3, 2.8)
        if r in ring and o >= 10:
            body += (f'<rect x="{lx+tw+5}" y="{y+3}" width="{5*(cs+4)+6}" height="{2*(cs+4)+6}" rx="8" fill="none" stroke="{BLUE}" stroke-width="2.6" stroke-dasharray="6,4"/>')
        sg = sign[r - 1] if isinstance(sign, (list, tuple)) and r > 0 else sign
        if r > 0 and sg:
            body += f'<text x="{lx/2}" y="{y+10}" {_F} font-size="28" font-weight="700" text-anchor="middle">{sg}</text>'
        y += h
    s_ = svg._svg(lx + tw + ow + 3, y + 3, body)
    return s_.replace('<svg ', '<svg data-write="1" ', 1) if write else s_


def digit_chart(rows, w=70, h=50, sign="+"):
    """Tens / Ones digit chart: rows = [(t, o)], None = empty cell to write in."""
    lx = 34 if len(rows) > 1 else 6
    body = (f'<rect x="{lx}" y="4" width="{w}" height="30" fill="{HEAD_T}" stroke="#222" stroke-width="2"/>'
            f'<text x="{lx+w/2}" y="26" {_F} font-size="18" font-weight="700" text-anchor="middle">Tens</text>'
            f'<rect x="{lx+w}" y="4" width="{w}" height="30" fill="{HEAD_O}" stroke="#222" stroke-width="2"/>'
            f'<text x="{lx+1.5*w}" y="26" {_F} font-size="18" font-weight="700" text-anchor="middle">Ones</text>')
    for r, row in enumerate(rows):
        y = 34 + r * h
        for c, v in enumerate(row):
            body += f'<rect x="{lx+c*w}" y="{y}" width="{w}" height="{h}" fill="white" stroke="#222" stroke-width="2"/>'
            if v is not None:
                body += f'<text x="{lx+c*w+w/2}" y="{y+h/2+11}" {_F} font-size="30" text-anchor="middle">{v}</text>'
        sg = sign[r - 1] if isinstance(sign, (list, tuple)) and r > 0 else sign
        if r > 0 and sg:
            body += f'<text x="{lx/2}" y="{y+h/2+10}" {_F} font-size="28" font-weight="700" text-anchor="middle">{sg}</text>'
    return svg._svg(lx + 2 * w + 4, 38 + len(rows) * h, body).replace('<svg ', '<svg data-write="1" ', 1)


def draw_box(w=300, h=130, label=""):
    """empty dashed box to draw base 10 in."""
    body = f'<rect x="3" y="3" width="{w}" height="{h}" rx="10" fill="white" stroke="#666" stroke-width="2" stroke-dasharray="7,5"/>'
    if label:
        body += f'<text x="12" y="26" {_F} font-size="16" fill="#666">{label}</text>'
    return svg._svg(w + 6, h + 6, body).replace('<svg ', '<svg data-write="1" ', 1)


def jumps(start, n, step=10, unit=46, labels=None):
    """number line from start with n jumps of `step` (negative = back); every landing number labelled.
    labels: False = leave landing numbers blank (boxes) for students to fill."""
    pts = [start + i * step for i in range(n + 1)]
    lo = min(pts)
    W, y = n * unit + 40, 66
    body = f'<line x1="8" y1="{y}" x2="{W-8}" y2="{y}" stroke="#222" stroke-width="2.5"/>'
    c = RED if step > 0 else BLUE
    for i, v in enumerate(pts):
        x = 20 + (v - lo) / abs(step) * unit
        body += f'<line x1="{x}" y1="{y-9}" x2="{x}" y2="{y+9}" stroke="#222" stroke-width="2"/>'
        if labels is False and i > 0:
            body += f'<rect x="{x-19}" y="{y+14}" width="38" height="30" rx="4" fill="white" stroke="#222" stroke-width="1.8"/>'
        else:
            body += f'<text x="{x}" y="{y+36}" {_F} font-size="21" text-anchor="middle">{v}</text>'
    for i in range(n):
        a, b = pts[i], pts[i + 1]
        x1, x2 = 20 + (a - lo) / abs(step) * unit, 20 + (b - lo) / abs(step) * unit
        tip = (f'{x2},{y-5} {x2-8},{y-14} {x2+1},{y-15}' if step > 0 else f'{x2},{y-5} {x2+8},{y-14} {x2-1},{y-15}')
        body += (f'<path d="M{x1},{y-6} Q{(x1+x2)/2},{y-48} {x2},{y-6}" fill="none" stroke="{c}" stroke-width="2.5"/>'
                 f'<polygon points="{tip}" fill="{c}"/>'
                 f'<text x="{(x1+x2)/2}" y="{y-34}" {_F} font-size="15" fill="{c}" text-anchor="middle">{"+" if step > 0 else "−"}{abs(step)}</text>')
    s_ = svg._svg(W, y + 50, body)
    return s_.replace('<svg ', '<svg data-write="1" ', 1) if labels is False else s_


# ---------- sentence frames ----------
def place(op, unit):
    """Ones: ___ + ___ = ___ ones"""
    return f'<p class="frame"><b>{unit.capitalize()}:</b> {SBOX} {op} {SBOX} = {SBOX} {unit}</p>'


def ns(op, a=None, b=None):
    """number sentence; a, b given or boxes."""
    A = BOX if a is None else a
    B = BOX if b is None else b
    return f'<p class="frame">{A} {op} {B} = {BOX}</p>'


def eq(text):
    """one big line, {B} = box"""
    return f'<p class="frame">{text.replace("{B}", BOX).replace("{S}", SBOX)}</p>'


def named(rows, lw=80):
    """rows = [(name, svg), ...]: each picture with its name on the left, one under another."""
    import re
    parts, y, W = "", 0, 0
    for name, s in rows:
        w = float(re.search(r'width="([\d.]+)"', s).group(1)); h = float(re.search(r'height="([\d.]+)"', s).group(1))
        vb = re.search(r'viewBox="([^"]+)"', s).group(1)
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
        parts += (f'<text x="4" y="{y+h/2+8}" {_F} font-size="21" font-weight="700">{name}</text>'
                  f'<svg x="{lw}" y="{y}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>')
        y += h + 12; W = max(W, lw + w)
    return svg._svg(W, y - 12, parts)


def pick_pair(a, b):
    """two calculations to choose between (circle or tick one)."""
    return f'<p class="choices"><span class="ch">{a}</span> <span class="ch">{b}</span></p>'


def fit(s, maxh=330):
    """cap the picture's height on the SLIDE only (the player scales svgs up to their CSS max-height; an inline
    max-height wins there, while the sheet's !important rules ignore it). Use when a problem has 3 lines of work."""
    return s.replace('<svg ', f'<svg style="max-height:{maxh}px" ', 1)


def yn_line(text):
    """one calculation followed by Yes / No to circle."""
    return f'<p class="frame">{text} &nbsp; <span class="pick">Yes</span> <span class="pick">No</span></p>'
