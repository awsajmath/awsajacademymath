"""Shared drawings and frames for the Kindergarten W13 lessons (WRM Y1 Aut B2 Steps 10, 11, 13):
addition problems, find a part, fact families - the eight facts.
Not a lesson (name starts with _). Big, simple, uncluttered pictures for SPED/ELL Kindergarten."""
import svg
import pictures
from lessons import BOX, SBOX
from defs._k_addition import icon, RED, YEL, GRN, BLU, BRN, ORG, K  # noqa: F401
from defs._k_w11 import _w, pwc, crow, bar, cards, add_sent, whole_sent, TF  # noqa: F401
from defs.k_number_bonds_to_10 import tf2, pw  # noqa: F401

_F = 'font-family="Andika, sans-serif"'
PNK, PUR = "#e85d9a", "#7b4bb7"
MINUS = "−"


def pic(kind, cx, cy, s=40, col=None):
    """one simple picture: the _k_addition icons plus a few more for these stories."""
    _p = pictures.draw(kind, cx, cy, s, col)        # a clearer picture from assets/pictures, if there is one
    if _p:
        return _p
    h = s / 2
    if kind == "star":                      # a sticker
        import math
        c = col or YEL
        pts = " ".join(f'{cx + (h*0.95 if i % 2 == 0 else h*0.42) * math.sin(i*math.pi/5):.1f},'
                       f'{cy - (h*0.95 if i % 2 == 0 else h*0.42) * math.cos(i*math.pi/5):.1f}' for i in range(10))
        return f'<polygon points="{pts}" fill="{c}" {K}/>'
    if kind == "cookie":
        c = col or "#c8904a"
        return (f'<circle cx="{cx}" cy="{cy}" r="{h*0.85}" fill="{c}" {K}/>' +
                "".join(f'<circle cx="{cx+dx*h}" cy="{cy+dy*h}" r="{h*0.11}" fill="#4a2a10"/>'
                        for dx, dy in ((-0.35, -0.3), (0.3, -0.25), (0, 0.1), (-0.3, 0.4), (0.35, 0.35))))
    if kind == "bone":
        c = col or "#f3ead7"
        return (f'<rect x="{cx-h*0.6}" y="{cy-h*0.18}" width="{h*1.2}" height="{h*0.36}" fill="{c}" {K}/>' +
                "".join(f'<circle cx="{cx+sx*h*0.7}" cy="{cy+sy*h*0.22}" r="{h*0.24}" fill="{c}" {K}/>'
                        for sx in (-1, 1) for sy in (-1, 1)) +
                f'<rect x="{cx-h*0.6}" y="{cy-h*0.16}" width="{h*1.2}" height="{h*0.32}" fill="{c}"/>')
    if kind == "marble":
        c = col or BLU
        return (f'<circle cx="{cx}" cy="{cy}" r="{h*0.75}" fill="{c}" {K}/>'
                f'<circle cx="{cx-h*0.25}" cy="{cy-h*0.25}" r="{h*0.18}" fill="white" opacity="0.8"/>')
    if kind == "pen":
        c = col or BLU
        return (f'<rect x="{cx-h*0.16}" y="{cy-h*0.8}" width="{h*0.32}" height="{h*1.25}" fill="{c}" {K}/>'
                f'<polygon points="{cx-h*0.16},{cy+h*0.45} {cx+h*0.16},{cy+h*0.45} {cx},{cy+h*0.9}" fill="#f2d7a0" {K}/>')
    if kind == "crayon":
        c = col or RED
        return (f'<rect x="{cx-h*0.2}" y="{cy-h*0.75}" width="{h*0.4}" height="{h*1.2}" fill="{c}" {K}/>'
                f'<polygon points="{cx-h*0.2},{cy+h*0.45} {cx+h*0.2},{cy+h*0.45} {cx},{cy+h*0.9}" fill="{c}" {K}/>'
                f'<line x1="{cx-h*0.2}" y1="{cy-h*0.45}" x2="{cx+h*0.2}" y2="{cy-h*0.45}" stroke="#222" stroke-width="1.5"/>')
    if kind == "balloon":
        c = col or RED
        return (f'<ellipse cx="{cx}" cy="{cy-h*0.2}" rx="{h*0.6}" ry="{h*0.72}" fill="{c}" {K}/>'
                f'<polygon points="{cx},{cy+h*0.5} {cx-h*0.1},{cy+h*0.62} {cx+h*0.1},{cy+h*0.62}" fill="{c}" {K}/>'
                f'<path d="M{cx},{cy+h*0.62} q{h*0.15},{h*0.2} 0,{h*0.38}" fill="none" stroke="#222" stroke-width="1.5"/>')
    if kind == "sheep":
        body = "".join(f'<circle cx="{cx+dx*h}" cy="{cy+dy*h}" r="{h*0.32}" fill="white" {K}/>'
                       for dx, dy in ((-0.45, -0.1), (0, -0.25), (0.4, -0.1), (-0.25, 0.2), (0.2, 0.2)))
        return (f'<line x1="{cx-h*0.3}" y1="{cy+h*0.35}" x2="{cx-h*0.3}" y2="{cy+h*0.85}" stroke="#222" stroke-width="3"/>'
                f'<line x1="{cx+h*0.3}" y1="{cy+h*0.35}" x2="{cx+h*0.3}" y2="{cy+h*0.85}" stroke="#222" stroke-width="3"/>' + body +
                f'<ellipse cx="{cx+h*0.8}" cy="{cy-h*0.2}" rx="{h*0.24}" ry="{h*0.3}" fill="#333"/>')
    if kind == "cow":
        return (f'<line x1="{cx-h*0.5}" y1="{cy+h*0.3}" x2="{cx-h*0.5}" y2="{cy+h*0.85}" stroke="#222" stroke-width="3"/>'
                f'<line x1="{cx+h*0.4}" y1="{cy+h*0.3}" x2="{cx+h*0.4}" y2="{cy+h*0.85}" stroke="#222" stroke-width="3"/>'
                f'<ellipse cx="{cx-h*0.05}" cy="{cy}" rx="{h*0.75}" ry="{h*0.45}" fill="white" {K}/>'
                f'<circle cx="{cx-h*0.3}" cy="{cy-h*0.05}" r="{h*0.18}" fill="#222"/>'
                f'<circle cx="{cx+h*0.25}" cy="{cy+h*0.12}" r="{h*0.13}" fill="#222"/>'
                f'<ellipse cx="{cx+h*0.78}" cy="{cy-h*0.3}" rx="{h*0.25}" ry="{h*0.3}" fill="white" {K}/>'
                f'<ellipse cx="{cx+h*0.86}" cy="{cy-h*0.12}" rx="{h*0.15}" ry="{h*0.1}" fill="#f4b6c2"/>')
    if kind == "banana":
        c = col or YEL
        return (f'<path d="M{cx-h*0.8},{cy-h*0.4} Q{cx-h*0.4},{cy+h*0.8} {cx+h*0.8},{cy-h*0.1} '
                f'Q{cx-h*0.2},{cy+h*0.35} {cx-h*0.8},{cy-h*0.4} Z" fill="{c}" {K}/>')
    if kind == "shirt":
        c = col or BLU
        out = (f'<path d="M{cx-h*0.35},{cy-h*0.75} L{cx-h*0.9},{cy-h*0.45} L{cx-h*0.7},{cy-h*0.1} L{cx-h*0.5},{cy-h*0.2} '
               f'L{cx-h*0.5},{cy+h*0.8} L{cx+h*0.5},{cy+h*0.8} L{cx+h*0.5},{cy-h*0.2} L{cx+h*0.7},{cy-h*0.1} L{cx+h*0.9},{cy-h*0.45} '
               f'L{cx+h*0.35},{cy-h*0.75} Q{cx},{cy-h*0.45} {cx-h*0.35},{cy-h*0.75} Z" fill="{c}" {K}/>')
        return out
    if kind == "spotty":                    # a white T-shirt with spots
        out = pic("shirt", cx, cy, s, "white")
        return out + "".join(f'<circle cx="{cx+dx*h}" cy="{cy+dy*h}" r="{h*0.1}" fill="{RED}"/>'
                             for dx, dy in ((-0.25, -0.2), (0.2, -0.1), (-0.1, 0.25), (0.25, 0.45), (-0.3, 0.55)))
    return icon(kind, cx, cy, s, col)


def who_has(rows, s=44, per=None, lw=None, write=True):
    """story bands: each row = (label, items) or (label, items, mark).
    items is a list of (kind, color) pictures, or the string "?" for an unknown amount (a box with ?).
    mark (for example "+") is drawn in red before the pictures."""
    pad = 10
    if per is None:
        per = max([1] + [min(5, len(r[1])) for r in rows if r[1] != "?"])
    if lw is None:
        lw = 128 if any(len(r) > 2 for r in rows) else 96
    W = lw + per * (s + 8) + 2 * pad + 6
    y, body = 2, ""
    for i, row in enumerate(rows):
        lab, items = row[0], row[1]
        mark = row[2] if len(row) > 2 else None
        n = 0 if items == "?" else len(items)
        lines = max(1, (n + per - 1) // per)
        h = lines * (s + 8) + 12
        body += (f'<rect x="2" y="{y}" width="{W-4}" height="{h}" rx="10" fill="{"#fff8e1" if mark else "#fbfbfb"}" stroke="#222" stroke-width="2.5"/>'
                 f'<text x="14" y="{y+h/2+9}" {_F} font-size="26" font-weight="bold">{lab}</text>')
        if mark:
            body += f'<text x="{lw-4}" y="{y+h/2+12}" {_F} font-size="36" font-weight="bold" text-anchor="end" fill="{RED}">{mark}</text>'
        if items == "?":
            body += (f'<rect x="{lw+pad+4}" y="{y+8}" width="{s+10}" height="{h-16}" rx="6" fill="white" stroke="#222" stroke-width="2" stroke-dasharray="6 4"/>'
                     f'<text x="{lw+pad+9+s/2}" y="{y+h/2+12}" {_F} font-size="34" font-weight="bold" text-anchor="middle" fill="{RED}">?</text>')
        for j, (k, c) in enumerate(items if items != "?" else []):
            cx = lw + pad + s / 2 + (j % per) * (s + 8) + 4
            cy = y + 6 + s / 2 + 4 + (j // per) * (s + 8)
            body += pic(k, cx, cy, s * 0.92, c)
        y += h + 8
    out = svg._svg(W, y - 6, body)
    return _w(out) if write else out


def many(kind, n, col=None):
    return [(kind, col)] * n


def tf3(a, b=0, c=0, cell=46, write=True):
    """ten frame with up to 3 colors: a red, b yellow, c blue counters, the rest empty."""
    body = ""
    for i in range(10):
        cc, r = i % 5, i // 5
        x, y = 4 + cc * cell, 4 + r * cell
        body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="#222" stroke-width="2.5"/>'
        if i < a + b + c:
            col = RED if i < a else (YEL if i < a + b else BLU)
            body += f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="{cell*0.37}" fill="{col}" stroke="#222" stroke-width="1.5"/>'
    out = svg._svg(8 + 5 * cell, 8 + 2 * cell, body)
    return _w(out) if write else out


def nline(lo=0, hi=10, start=None, jumps=(), circles=(), unit=46, fs=26, write=True):
    """0 to 10 number line. jumps = list of (count, color) hops of 1 drawn as arcs from `start`, one after another.
    Numbers in `circles` are ringed."""
    n = hi - lo
    x0, y0 = 22, 80
    body = f'<line x1="{x0-10}" y1="{y0}" x2="{x0+n*unit+10}" y2="{y0}" stroke="#222" stroke-width="3"/>'
    for i in range(n + 1):
        x, v = x0 + i * unit, lo + i
        body += (f'<line x1="{x}" y1="{y0-11}" x2="{x}" y2="{y0+11}" stroke="#222" stroke-width="2.5"/>'
                 f'<text x="{x}" y="{y0+16+fs}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>')
        if v in circles:
            body += f'<circle cx="{x}" cy="{y0+16+fs*0.64}" r="{fs*0.72}" fill="none" stroke="{BLU}" stroke-width="3"/>'
    p = start
    for cnt, col in jumps:
        for _ in range(cnt):
            a, b = x0 + (p - lo) * unit, x0 + (p - lo + 1) * unit
            body += (f'<path d="M{a+3},{y0-14} Q{(a+b)/2},{y0-58} {b-3},{y0-14}" fill="none" stroke="{col}" stroke-width="3"/>'
                     + svg.arc_head((a+b)/2, y0-58, b-3, y0-14, col))
            p += 1
    out = svg._svg(2 * x0 + n * unit, y0 + 30 + fs, body)
    return _w(out) if write else out


def cup(shown, kind="marble", col=None, s=44):
    """some things hidden in a cup (a ? on it) and the rest out on the table."""
    cw = 92
    body = (f'<polygon points="8,20 {cw},20 {cw-12},{s*2+20} 20,{s*2+20}" fill="{RED}" {K}/>'
            f'<ellipse cx="{(cw+8)/2}" cy="20" rx="{(cw-8)/2}" ry="9" fill="#a51d1d" {K}/>'
            f'<text x="{(cw+8)/2}" y="{s+40}" {_F} font-size="46" font-weight="bold" text-anchor="middle" fill="white">?</text>')
    per = 5
    for j in range(shown):
        cx = cw + 30 + s / 2 + (j % per) * (s + 8)
        cy = 20 + s / 2 + (j // per) * (s + 8) + (0 if shown > per else s / 2)
        body += pic(kind, cx, cy, s * 0.92, col)
    W = cw + 30 + min(shown, per) * (s + 8) + 6
    return _w(svg._svg(W, s * 2 + 26, body))


def pw_side(whole, parts, r=40, fs=34, flip=False):
    """part-whole model on its side: whole on the left, parts on the right (flip=True: whole on the right).
    None = empty circle to write in."""
    W, H = 2 * r + 2.4 * r + 2 * r + 8, 4 * r + 34
    wx = 4 + r if not flip else W - 4 - r
    px = W - 4 - r if not flip else 4 + r
    wy, ys = H / 2, [4 + r, H - 4 - r]
    body = "".join(f'<line x1="{wx}" y1="{wy}" x2="{px}" y2="{y}" stroke="#222" stroke-width="2.5"/>' for y in ys)
    def circ(cx, cy, v, fill):
        t = f'<text x="{cx}" y="{cy+fs*0.36}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>' if v is not None else ""
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="#222" stroke-width="2.5"/>' + t
    body += circ(wx, wy, whole, "#fff8e1") + "".join(circ(px, y, v, "white") for y, v in zip(ys, parts))
    return _w(svg._svg(W, H, body))


def pw_up(whole, parts, r=40, fs=34):
    """part-whole model upside down: parts on top, whole at the bottom. None = empty circle."""
    gap = 24
    W = 4 * r + gap + 8
    py, wx, wy = 4 + r, W / 2, 4 + r + 2.6 * r
    xs = [4 + r, 4 + 3 * r + gap]
    body = "".join(f'<line x1="{wx}" y1="{wy}" x2="{x}" y2="{py}" stroke="#222" stroke-width="2.5"/>' for x in xs)
    def circ(cx, cy, v, fill):
        t = f'<text x="{cx}" y="{cy+fs*0.36}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>' if v is not None else ""
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="#222" stroke-width="2.5"/>' + t
    body += "".join(circ(x, py, v, "white") for x, v in zip(xs, parts)) + circ(wx, wy, whole, "#fff8e1")
    return _w(svg._svg(W, wy + r + 4, body))


def think(name, words, w=300):
    """a thought cloud: name thinking words (one line each, split on |)."""
    lines = words.split("|")
    h = 30 + 34 * len(lines)
    body = (f'<ellipse cx="{w/2+10}" cy="{h/2+4}" rx="{w/2}" ry="{h/2}" fill="white" stroke="#222" stroke-width="2.5"/>'
            f'<circle cx="22" cy="{h+16}" r="9" fill="white" stroke="#222" stroke-width="2"/>'
            f'<circle cx="8" cy="{h+34}" r="5" fill="white" stroke="#222" stroke-width="2"/>')
    for i, ln in enumerate(lines):
        body += f'<text x="{w/2+10}" y="{36+i*34}" {_F} font-size="28" text-anchor="middle">{ln}</text>'
    body += f'<text x="30" y="{h+48}" {_F} font-size="22" font-weight="bold">{name}</text>'
    return svg._svg(w + 24, h + 56, body)


# ---------- writing frames ----------
def total(word, label="altogether"):
    return f'<p class="frame">{BOX} {word} {label}</p>'


def other_part():
    return f'<p class="frame">The other part is {BOX}.</p>'


def part_stem(whole=None, part=None):
    f = lambda v: SBOX if v is None else str(v)
    return f'<p class="frame">The whole is {f(whole)}. {f(part)} is a part.</p>'


def miss(a=None, b=None, c=None, eq_first=False, bx=BOX):
    """a + b = c (or c = a + b) with any given numbers; None = box (bx=SBOX for small boxes)."""
    f = lambda v: bx if v is None else str(v)
    if eq_first:
        return f'<p class="frame">{f(c)} = {f(a)} + {f(b)}</p>'
    return f'<p class="frame">{f(a)} + {f(b)} = {f(c)}</p>'


def sub_sent(w=None, a=None, b=None, eq_first=False, bx=BOX):
    """w - a = b (or b = w - a); None = box (bx=SBOX for small boxes)."""
    f = lambda v: bx if v is None else str(v)
    if eq_first:
        return f'<p class="frame">{f(b)} = {f(w)} {MINUS} {f(a)}</p>'
    return f'<p class="frame">{f(w)} {MINUS} {f(a)} = {f(b)}</p>'


def two_col(left, right):
    """put 2 lists of frames side by side, row by row: each line holds one frame from each list
    (so the slide shows the same lines as the sheet)."""
    import re
    from itertools import zip_longest
    inner = lambda h: re.findall(r'<p class="frame">(.*?)</p>', h, re.S)
    rows = ""
    for l, r in zip_longest(inner(left), inner(right), fillvalue=""):
        rows += (f'<p class="frame" style="white-space:nowrap"><span style="display:inline-block;min-width:44%;text-align:right">{l}</span>'
                 f'&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span style="display:inline-block;min-width:44%;text-align:left">{r}</span></p>')
    return rows


def fam8(w, a, b, given=0, bx=BOX):
    """the 8 facts as 2 columns: 4 additions (left) and 4 subtractions (right).
    The first `given` facts of each column are written in; the rest are boxes."""
    adds = [(a, b, w, False), (b, a, w, False), (a, b, w, True), (b, a, w, True)]
    subs = [(w, a, b, False), (w, b, a, False), (w, a, b, True), (w, b, a, True)]
    L = "".join(miss(*x[:3], eq_first=x[3]) if i < given else miss(eq_first=x[3], bx=bx) for i, x in enumerate(adds))
    R = "".join(sub_sent(*x[:3], eq_first=x[3]) if i < given else sub_sent(eq_first=x[3], bx=bx) for i, x in enumerate(subs))
    return two_col(L, R)


def fam8_text(w, a, b):
    return (f"{a} + {b} = {w}, {b} + {a} = {w}, {w} = {a} + {b}, {w} = {b} + {a}, "
            f"{w} {MINUS} {a} = {b}, {w} {MINUS} {b} = {a}, {b} = {w} {MINUS} {a}, {a} = {w} {MINUS} {b}")


def ppw():
    return f'<p class="frame">{SBOX} is a part. {SBOX} is a part. {SBOX} is the whole.</p>'


def vstack(*svgs, gap=14):
    """svg.stack, kept as a picture students write into (more room on the sheet)."""
    return _w(svg.stack(*svgs, gap=gap))


def pics_row(items, s=48, gap=8):
    """one row of pictures: items = list of (kind, color)."""
    body = "".join(pic(k, 4 + s / 2 + i * (s + gap), 4 + s / 2, s * 0.92, c) for i, (k, c) in enumerate(items))
    return svg._svg(8 + len(items) * (s + gap) - gap, s + 8, body)


def crossed(n, k, r=20, gap=50):
    """n counters in a row; the last k are crossed out (taken away)."""
    body = ""
    for i in range(n):
        cx = 4 + r + i * gap
        body += f'<circle cx="{cx}" cy="{4+r}" r="{r}" fill="{RED if i < n - k else YEL}" stroke="#222" stroke-width="2.2"/>'
        if i >= n - k:
            body += (f'<line x1="{cx-r}" y1="{4}" x2="{cx+r}" y2="{4+2*r}" stroke="#222" stroke-width="3.5"/>'
                     f'<line x1="{cx+r}" y1="{4}" x2="{cx-r}" y2="{4+2*r}" stroke="#222" stroke-width="3.5"/>')
    return svg._svg(8 + 2 * r + (n - 1) * gap, 2 * r + 8, body)


def pw_pics(whole, a, b, r=58, s=46):
    """part-whole model with pictures in the parts: a and b are lists of (kind, color); the whole shows `whole`
    (None = empty to write in)."""
    gap = 34
    W = 4 * r + gap + 8
    wx, wy, py = W / 2, 4 + r * 0.75, 4 + r * 0.75 + 2.35 * r
    xs = [4 + r, 4 + 3 * r + gap]
    body = "".join(f'<line x1="{wx}" y1="{wy}" x2="{x}" y2="{py}" stroke="#222" stroke-width="2.5"/>' for x in xs)
    body += f'<circle cx="{wx}" cy="{wy}" r="{r*0.72}" fill="#fff8e1" stroke="#222" stroke-width="2.5"/>'
    if whole is not None:
        body += f'<text x="{wx}" y="{wy+14}" {_F} font-size="40" text-anchor="middle">{whole}</text>'
    for x, items in zip(xs, (a, b)):
        body += f'<circle cx="{x}" cy="{py}" r="{r}" fill="white" stroke="#222" stroke-width="2.5"/>'
        n = len(items)
        rows = [n] if n <= 2 else [(n + 1) // 2, n // 2]
        k = 0
        for ri, m in enumerate(rows):
            for j in range(m):
                cx = x + (j - (m - 1) / 2) * (s + 4)
                cy = py + (ri - (len(rows) - 1) / 2) * (s + 6)
                body += pic(items[k][0], cx, cy, s, items[k][1]); k += 1
    return _w(svg._svg(W, py + r + 4, body))
