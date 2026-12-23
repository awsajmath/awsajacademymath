"""Shared drawings and frames for the G1 W10 lessons (WRM Y2 Autumn Block 2 Steps 11 to 13):
subtract from a 10, subtract a 1-digit number from a 2-digit number (across a 10), 10 more, 10 less.
Not auto-loaded (leading underscore). Big, organized pictures for SPED/ELL: ten frames, a ones number line that
stops on the ten, a 10 less | Number | 10 more chart and big hundred-square windows."""
import svg
from lessons import BOX, SBOX

_F = 'font-family="Andika, sans-serif"'
YEL, RED, BLUE, GRN = "#f2c300", "#d62828", "#1f5fbf", "#3f9b3a"
HEAD = "#dcebfa"


def _w(s):
    return s.replace('<svg ', '<svg data-write="1" ', 1)


def tf_take(full, take=0, cell=30, per=2, col=YEL):
    """`full` full ten frames (5 x 2), `per` frames a row; the last `take` counters of the last frame are crossed out."""
    fw, fh, gx, gy = 5 * cell, 2 * cell, 18, 14
    body = ""
    for f in range(full):
        x0 = 4 + (f % per) * (fw + gx)
        y0 = 4 + (f // per) * (fh + gy)
        for i in range(10):
            c, r = i % 5, i // 5
            x, y = x0 + c * cell, y0 + r * cell
            body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="#222" stroke-width="2"/>'
            cx, cy, rr = x + cell / 2, y + cell / 2, cell * 0.36
            body += f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="{col}" stroke="#222" stroke-width="1.4"/>'
            if f == full - 1 and i >= 10 - take:
                body += (f'<line x1="{cx-rr-2}" y1="{cy-rr-2}" x2="{cx+rr+2}" y2="{cy+rr+2}" stroke="{BLUE}" stroke-width="3"/>'
                         f'<line x1="{cx+rr+2}" y1="{cy-rr-2}" x2="{cx-rr-2}" y2="{cy+rr+2}" stroke="{BLUE}" stroke-width="3"/>')
    cols = min(full, per)
    rows = (full + per - 1) // per
    return svg._svg(8 + cols * fw + (cols - 1) * gx, 8 + rows * fh + (rows - 1) * gy, body)


def bridge_line(lo, hi, hops=(), unit=40, ring=None, write=False, blank_labels=False):
    """ones number line lo..hi, every number labeled. jumps = [(from, to), ...] drawn as big blue arcs (backwards)
    labeled with the size (−6). ring = a number circled (the ten). blank_labels: arcs without the size (to write)."""
    n = hi - lo
    y = 92
    W = n * unit + 36
    X = lambda v: 18 + (v - lo) * unit
    body = f'<line x1="8" y1="{y}" x2="{W-8}" y2="{y}" stroke="#222" stroke-width="2.5"/>'
    for v in range(lo, hi + 1):
        x = X(v)
        big = v % 10 == 0
        body += (f'<line x1="{x}" y1="{y-10}" x2="{x}" y2="{y+10}" stroke="#222" stroke-width="{3 if big else 2}"/>'
                 f'<text x="{x}" y="{y+36}" {_F} font-size="22" font-weight="{"700" if big else "400"}" text-anchor="middle">{v}</text>')
    if ring is not None:
        body += f'<circle cx="{X(ring)}" cy="{y+29}" r="19" fill="none" stroke="{RED}" stroke-width="2.5"/>'
    for a, b in hops:
        x1, x2 = X(a), X(b)
        hgt = 30 + 6 * abs(a - b)
        hgt = min(hgt, 74)
        c = BLUE if b < a else RED
        tip = (f'{x2},{y-4} {x2+8},{y-14} {x2-1},{y-15}' if b < a else f'{x2},{y-4} {x2-8},{y-14} {x2+1},{y-15}')
        body += (f'<path d="M{x1},{y-5} Q{(x1+x2)/2},{y-hgt*1.9} {x2},{y-5}" fill="none" stroke="{c}" stroke-width="3"/>'
                 + svg.arc_head((x1+x2)/2, y-hgt*1.9, x2, y-5, c))
        mx, my = (x1 + x2) / 2, y - hgt - 6
        if blank_labels:
            body += f'<rect x="{mx-22}" y="{my-22}" width="44" height="30" rx="4" fill="white" stroke="#222" stroke-width="1.8"/>'
        else:
            body += f'<text x="{mx}" y="{my}" {_F} font-size="22" font-weight="700" fill="{c}" text-anchor="middle">{"−" if b < a else "+"}{abs(a-b)}</text>'
    out = svg._svg(W, y + 50, body)
    return _w(out) if write else out


def _b10(x0, y0, tens, ones, s=11):
    """base 10 in a box: vertical rods side by side, then ones in a column of pairs."""
    body, x = "", x0
    for t in range(tens):
        body += f'<rect x="{x}" y="{y0}" width="{s}" height="{10*s}" fill="{YEL}" stroke="#222" stroke-width="1.3"/>'
        for i in range(1, 10):
            body += f'<line x1="{x}" y1="{y0+i*s}" x2="{x+s}" y2="{y0+i*s}" stroke="#8a6d00" stroke-width="0.7"/>'
        x += s + 4
    x += 6
    for i in range(ones):
        cx, cy = x + (i % 2) * (s + 3), y0 + 10 * s - (i // 2 + 1) * (s + 3) + 3
        body += f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" fill="{RED}" stroke="#222" stroke-width="1.2"/>'
    return body


def ml_chart(n, show=(False, True, False), s=11, cw=None):
    """10 less | Number | 10 more chart. Base 10 is drawn in the columns where show is True; the rest are empty
    boxes to draw in. A row of number boxes underneath."""
    vals = (n - 10, n, n + 10)
    maxt = max(v // 10 for v in vals)
    cw = cw or max(150, maxt * (s + 4) + 2 * (s + 3) + 30)
    hh, bh, nh = 34, 10 * s + 24, 46
    body = ""
    for i, (lab, v, sh) in enumerate(zip(("10 less", "Number", "10 more"), vals, show)):
        x = 4 + i * cw
        body += (f'<rect x="{x}" y="4" width="{cw}" height="{hh}" fill="{HEAD}" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+cw/2}" y="{4+hh/2+8}" {_F} font-size="21" font-weight="700" text-anchor="middle">{lab}</text>'
                 f'<rect x="{x}" y="{4+hh}" width="{cw}" height="{bh}" fill="white" stroke="#222" stroke-width="2"/>'
                 f'<rect x="{x}" y="{4+hh+bh}" width="{cw}" height="{nh}" fill="white" stroke="#222" stroke-width="2"/>')
        if sh:
            body += _b10(x + 12, 4 + hh + 12, v // 10, v % 10, s)
            body += f'<text x="{x+cw/2}" y="{4+hh+bh+nh/2+11}" {_F} font-size="30" text-anchor="middle">{v}</text>'
        else:
            body += f'<rect x="{x+cw/2-30}" y="{4+hh+bh+6}" width="60" height="{nh-12}" rx="4" fill="white" stroke="#222" stroke-width="1.6"/>'
    return _w(svg._svg(8 + 3 * cw, 8 + hh + bh + nh, body))


def ml_table(rows, cw=118, h=50):
    """10 less | Number | 10 more number table. rows = [(less, number, more)], None = empty cell."""
    body = ""
    for i, lab in enumerate(("10 less", "Number", "10 more")):
        x = 4 + i * cw
        body += (f'<rect x="{x}" y="4" width="{cw}" height="38" fill="{HEAD}" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+cw/2}" y="30" {_F} font-size="21" font-weight="700" text-anchor="middle">{lab}</text>')
    for r, row in enumerate(rows):
        y = 42 + r * h
        for i, v in enumerate(row):
            x = 4 + i * cw
            body += f'<rect x="{x}" y="{y}" width="{cw}" height="{h}" fill="{"#fff8e1" if i == 1 and v is not None else "white"}" stroke="#222" stroke-width="2"/>'
            if v is not None:
                body += f'<text x="{x+cw/2}" y="{y+h/2+11}" {_F} font-size="30" text-anchor="middle">{v}</text>'
    return _w(svg._svg(8 + 3 * cw, 46 + len(rows) * h, body))


def hwin(top_left, rows=3, cols=5, blanks=(), hi=None, cell=56, only=None):
    """a big window of the hundred square starting at `top_left` (a number in column 1..10).
    blanks = numbers shown as empty cells; hi = {number: color}; only = show just these numbers (others blank gray)."""
    hi = hi or {}
    body = ""
    for r in range(rows):
        for c in range(cols):
            v = top_left + r * 10 + c
            x, y = 4 + c * cell, 4 + r * cell
            show = only is None or v in only
            fill = hi.get(v, "white" if show else "#f1f1f1")
            body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{fill}" stroke="#444" stroke-width="1.6"/>'
            if show and v not in blanks:
                body += f'<text x="{x+cell/2}" y="{y+cell/2+9}" {_F} font-size="25" text-anchor="middle">{v}</text>'
    out = svg._svg(8 + cols * cell, 8 + rows * cell, body)
    return _w(out) if blanks else out


def rows10(n, s=26, kind="roll"):
    """n rows of 10 bread rolls (each row is a ten)."""
    body = ""
    for r in range(n):
        for i in range(10):
            cx, cy = 4 + s / 2 + i * (s + 4) + (8 if i >= 5 else 0), 4 + s / 2 + r * (s + 8)
            body += (f'<ellipse cx="{cx}" cy="{cy}" rx="{s/2}" ry="{s*0.36}" fill="#e0a75e" stroke="#7a4a12" stroke-width="1.6"/>'
                     f'<path d="M{cx-s*0.25},{cy-s*0.1} q{s*0.25},{-s*0.12} {s*0.5},0" fill="none" stroke="#7a4a12" stroke-width="1.3"/>')
    return svg._svg(8 + 10 * (s + 4) + 8, 8 + n * (s + 8) - 8, body)


def packs10(n, s=40):
    """n packs of 10 (a box with 10 on it)."""
    body = ""
    for i in range(n):
        x = 4 + i * (s + 8)
        body += (f'<rect x="{x}" y="4" width="{s}" height="{s*1.3}" rx="5" fill="#f6d55c" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+s/2}" y="{4+s*0.65+9}" {_F} font-size="22" font-weight="700" fill="{RED}" text-anchor="middle">10</text>')
    return svg._svg(8 + n * (s + 8) - 8, 8 + s * 1.3, body)


def digit_row(digits, w=56, h=66):
    body = "".join(f'<rect x="{4+i*(w+10)}" y="4" width="{w}" height="{h}" rx="6" fill="#efe7fb" stroke="#222" stroke-width="2"/>'
                   f'<text x="{4+i*(w+10)+w/2}" y="{4+h/2+12}" {_F} font-size="34" font-weight="700" text-anchor="middle">{d}</text>'
                   for i, d in enumerate(digits))
    return svg._svg(8 + len(digits) * (w + 10) - 10, h + 8, body)


# ---------- sentence frames ----------
def eq(text):
    """one line: {B} = box, {S} = small box."""
    return f'<p class="frame">{text.replace("{B}", BOX).replace("{S}", SBOX)}</p>'


def eqs(*texts):
    return "".join(eq(t) for t in texts)


def if_then(a=None, b=None, c=None, d=None, e=None):
    """If 10 − a = b, then c − d = e (None = box)."""
    v = lambda x: SBOX if x is None else str(x)
    return f'<p class="frame">If 10 − {v(a)} = {v(b)},</p><p class="frame">then {v(c)} − {v(d)} = {v(e)}</p>'


def two_steps(n, k, a=None, b=None):
    """the bridging steps for n − k, one line each: k = a and b; n − a = ten; ten − b = answer."""
    A = SBOX if a is None else a
    B = SBOX if b is None else b
    return (f'<p class="frame">{k} = {A} and {B}</p>'
            f'<p class="frame">{n} − {A} = {SBOX}</p><p class="frame">{SBOX} − {B} = {SBOX}</p>')
