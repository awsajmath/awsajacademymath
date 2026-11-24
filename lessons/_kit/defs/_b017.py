"""Shared drawings for builder b017's Grade 1 W16 lessons (WRM Y2 Summer Block 1, Fractions, Steps 1 to 3):
introduction to parts and whole, equal and unequal parts, recognize a half.
Not a lesson (the leading underscore keeps it from auto-loading).
shape(): a 2D shape cut by lines into parts, with shaded parts (clipped to the shape). lrow(): pictures in a row with a
letter (and a word) over each. icon(): simple drawn objects (school, house, door, car, wheel ...). pw() / bar(): big
part-whole and bar models with blanks. plates(): equal or unequal groups on plates. tower(): cube towers.
dotline(): a line with evenly spaced dots (find the middle). tick_table(): a part / not a part table. AR(): Arabic key words."""
import svg
import wordbank as W
import re


def _dims(p):
    return float(re.search(r'width="([\d.]+)"', p).group(1)), float(re.search(r'height="([\d.]+)"', p).group(1))


def _inner(p):
    return re.sub(r'^<svg[^>]*>|</svg>$', '', p)


F = 'font-family="Andika, sans-serif"'
INK = "#222"
SH = "#7fb3e0"
COL = dict(blue="#7fb3e0", green="#8bc98a", yellow="#f6c445", pink="#e9a6c8", orange="#f4a460", red="#e57373",
           purple="#b39ddb", brown="#b07a4a", grey="#c9ced4", white="#ffffff")


def _w(s):
    return s if 'data-write' in s[:200] else s.replace('<svg ', '<svg data-write="1" ', 1)


def mh(s, mm):
    """keep a picture at least mm tall on the sheet."""
    return s.replace('<svg ', f'<svg style="min-height:{mm}mm" ', 1)


def T(x, y, t, fs=24, w="700", fill=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


# ---------------------------------------------------------------- shapes cut into parts
OUT = dict(square=[(0, 0), (1, 0), (1, 1), (0, 1)], rect=[(0, 0), (1.7, 0), (1.7, 1), (0, 1)],
           long=[(0, 0), (3, 0), (3, 0.8), (0, 0.8)], tall=[(0, 0), (0.8, 0), (0.8, 1.4), (0, 1.4)],
           triangle=[(0.55, 0), (1.1, 1), (0, 1)],
           pentagon=[(0.5, 0), (1, 0.36), (0.81, 0.95), (0.19, 0.95), (0, 0.36)],
           hexagon=[(0.25, 0), (0.75, 0), (1, 0.433), (0.75, 0.866), (0.25, 0.866), (0, 0.433)])
_cid = [0]


def shape(kind, cuts=(), shade=(), size=150, fill="white", sh=SH, write=False, sw=4.5, color=None):
    """kind: a name in OUT, 'circle' (unit circle in a 1 by 1 box) or a point list in units.
    cuts: lines ((x1, y1), (x2, y2)) in the same units (drawn only inside the shape).
    shade: polygons in units, filled with sh (clipped to the shape). color: fill the whole shape (a pizza, a cake)."""
    _cid[0] += 1
    cid = f"b017c{_cid[0]}"
    if kind == "circle":
        xs, ys = [0, 1], [0, 1]
    else:
        P = kind if isinstance(kind, list) else OUT[kind]
        xs, ys = [p[0] for p in P], [p[1] for p in P]
    k = size / max(max(xs) - min(xs), max(ys) - min(ys))
    pad = 8
    X = lambda x: pad + (x - min(xs)) * k
    Y = lambda y: pad + (y - min(ys)) * k
    W_, H_ = (max(xs) - min(xs)) * k + 2 * pad, (max(ys) - min(ys)) * k + 2 * pad
    if kind == "circle":
        geo = f'<circle cx="{X(.5):.1f}" cy="{Y(.5):.1f}" r="{k/2:.1f}"'
    else:
        geo = '<polygon points="' + " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in P) + '"'
    b = f'<defs><clipPath id="{cid}">{geo}/></clipPath></defs>'
    b += f'{geo} fill="{COL.get(color, color) if color else fill}" stroke="none"/>'
    g = ""
    for poly in shade:
        g += '<polygon points="' + " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in poly) + f'" fill="{sh}"/>'
    for (x1, y1), (x2, y2) in cuts:
        g += f'<line x1="{X(x1):.1f}" y1="{Y(y1):.1f}" x2="{X(x2):.1f}" y2="{Y(y2):.1f}" stroke="{INK}" stroke-width="{sw-1}"/>'
    b += f'<g clip-path="url(#{cid})">{g}</g>'
    b += f'{geo} fill="none" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
    s = svg._svg(round(W_), round(H_), b)
    return _w(s) if write else s


def vcuts(xs, h=1.0):
    return [((x, -1), (x, h + 1)) for x in xs]


def hcuts(ys, w=3.0):
    return [((-1, y), (w + 1, y)) for y in ys]


def box(x0, x1, y0=-1, y1=3):
    """a shading box from x0 to x1 (clipped to the shape)."""
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def sector(a0, a1, c=(0.5, 0.5), R=2):
    """a circle part between two angles in degrees (0 = up, clockwise)."""
    import math
    pts = [c]
    a = a0
    while a < a1:
        pts.append((c[0] + R * math.sin(math.radians(a)), c[1] - R * math.cos(math.radians(a))))
        a += 10
    pts.append((c[0] + R * math.sin(math.radians(a1)), c[1] - R * math.cos(math.radians(a1))))
    return pts


def spokes(angles, c=(0.5, 0.5), R=2):
    """cut lines from the center of a circle at these angles (0 = up, clockwise)."""
    import math
    return [(c, (c[0] + R * math.sin(math.radians(a)), c[1] - R * math.cos(math.radians(a)))) for a in angles]


# ---------------------------------------------------------------- pictures in a row
def lrow(pics, labels=None, letters=True, gap=40, fs=24, write=False, per=None, start=0):
    """pictures in one row, bottoms lined up, a letter above each and an optional word below each.
    per: pictures per row (more rows, centered, letters run on)."""
    if per and len(pics) > per:
        rs = [lrow(pics[i:i + per], labels[i:i + per] if labels else None, letters, gap, fs, start=start + i)
              for i in range(0, len(pics), per)]
        s = vstack(*rs, gap=18)
        return _w(s) if write else s
    dims = [_dims(p) for p in pics]
    Hm = max(h for _, h in dims)
    top = 40 if letters else 6
    body, x = "", gap / 2
    for i, (p, (w, h)) in enumerate(zip(pics, dims)):
        cw = max(w, (len(labels[i]) * fs * 0.55 + 10) if labels else 0)
        body += f'<svg x="{x+(cw-w)/2:.1f}" y="{top+Hm-h:.1f}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{_inner(p)}</svg>'
        if letters:
            body += T(x + cw / 2, 28, chr(65 + start + i), 28)
        if labels:
            body += T(x + cw / 2, top + Hm + fs + 8, labels[i], fs, "400")
        x += cw + gap
    H = top + Hm + (fs + 18 if labels else 8)
    s = svg._svg(round(x - gap / 2), round(H), body)
    return _w(s) if write else s


def hstack(*pics, gap=30, write=False):
    dims = [_dims(p) for p in pics]
    Hm = max(h for _, h in dims)
    body, x = "", 0
    for p, (w, h) in zip(pics, dims):
        body += f'<svg x="{x:.1f}" y="{(Hm-h)/2:.1f}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{_inner(p)}</svg>'
        x += w + gap
    s = svg._svg(round(x - gap), round(Hm), body)
    return _w(s) if write else s


# ---------------------------------------------------------------- simple objects (100 by 100)
def _ic(body, s=100, vb=100):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s} {s}" width="{s}" height="{s}"><g transform="scale({s/vb:.4f})">{body}</g></svg>'


_L = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round"'
_ICONS = {
    "house": (f'<polygon points="10,48 50,12 90,48" fill="#d9534f" {_L}/><rect x="18" y="48" width="64" height="46" fill="#f3d9a4" {_L}/>'
              f'<rect x="43" y="64" width="16" height="30" fill="#2f5fa8" {_L}/><rect x="24" y="56" width="14" height="14" fill="#cfe8fb" {_L}/>'
              f'<rect x="64" y="56" width="14" height="14" fill="#cfe8fb" {_L}/>'),
    "school": (f'<rect x="6" y="36" width="88" height="58" fill="#f3d9a4" {_L}/><polygon points="6,36 50,18 94,36" fill="#8d6e63" {_L}/>'
               f'<line x1="50" y1="18" x2="50" y2="2" {_L}/><polygon points="50,2 66,7 50,12" fill="#8a1538" {_L}/>'
               f'<rect x="42" y="66" width="16" height="28" fill="#2f5fa8" {_L}/>'
               + "".join(f'<rect x="{x}" y="46" width="12" height="12" fill="#cfe8fb" {_L}/>' for x in (14, 32, 56, 74))),
    "door": f'<rect x="28" y="8" width="44" height="86" fill="#2f5fa8" {_L}/><circle cx="62" cy="54" r="4" fill="#f6c445" {_L}/>',
    "window": (f'<rect x="14" y="14" width="72" height="72" fill="#cfe8fb" {_L}/><line x1="50" y1="14" x2="50" y2="86" {_L}/>'
               f'<line x1="14" y1="50" x2="86" y2="50" {_L}/>'),
    "flag": f'<line x1="26" y1="8" x2="26" y2="94" stroke="{INK}" stroke-width="5"/><polygon points="26,10 84,24 26,40" fill="#8a1538" {_L}/>',
    "car": (f'<path d="M6,66 L10,46 L30,44 L40,26 L70,26 L82,44 L94,48 L94,66 Z" fill="#e57373" {_L}/>'
            f'<polygon points="44,30 66,30 74,44 38,44" fill="#cfe8fb" {_L}/>'
            f'<circle cx="28" cy="70" r="12" fill="#444" {_L}/><circle cx="74" cy="70" r="12" fill="#444" {_L}/>'
            f'<circle cx="28" cy="70" r="4" fill="#ddd"/><circle cx="74" cy="70" r="4" fill="#ddd"/>'),
    "wheel": (f'<circle cx="50" cy="50" r="40" fill="#444" {_L}/><circle cx="50" cy="50" r="26" fill="#ddd" {_L}/>'
              + "".join(f'<line x1="50" y1="50" x2="{50+26*c:.1f}" y2="{50+26*s:.1f}" {_L}/>' for c, s in ((1, 0), (-1, 0), (0, 1), (0, -1)))
              + f'<circle cx="50" cy="50" r="6" fill="#888" {_L}/>'),
    "tree": (f'<rect x="42" y="56" width="16" height="38" fill="#8d6e63" {_L}/><circle cx="50" cy="38" r="30" fill="#5cb85c" {_L}/>'),
    "sun": ('' .join(f'<line x1="{50+30*c:.1f}" y1="{50+30*s:.1f}" x2="{50+44*c:.1f}" y2="{50+44*s:.1f}" stroke="#e0a800" stroke-width="5" stroke-linecap="round"/>'
                     for c, s in ((1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)))
            + f'<circle cx="50" cy="50" r="24" fill="#f6c445" {_L}/>'),
    "ball": (f'<circle cx="50" cy="50" r="38" fill="#7fb3e0" {_L}/><path d="M14,40 Q50,58 86,40" fill="none" {_L}/>'
             f'<path d="M20,70 Q50,52 80,70" fill="none" {_L}/>'),
    "icecream": (f'<polygon points="28,48 72,48 50,96" fill="#f4b860" {_L}/><circle cx="50" cy="34" r="24" fill="#f9cfe0" {_L}/>'),
    "cone": f'<polygon points="22,14 78,14 50,92" fill="#f4b860" {_L}/><line x1="34" y1="34" x2="66" y2="34" {_L}/><line x1="40" y1="56" x2="60" y2="56" {_L}/>',
    "scoop": f'<circle cx="50" cy="54" r="34" fill="#f9cfe0" {_L}/>',
    "cup": (f'<path d="M22,26 L78,26 L70,90 L30,90 Z" fill="#fff" {_L}/><path d="M76,40 Q94,44 74,70" fill="none" {_L}/>'),
    "bicycle": (f'<circle cx="24" cy="66" r="18" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="76" cy="66" r="18" fill="none" stroke="{INK}" stroke-width="4"/>'
                f'<polyline points="24,66 42,40 66,40 76,66" fill="none" stroke="#2f5fa8" stroke-width="5" stroke-linejoin="round"/>'
                f'<polyline points="42,40 52,66 66,40" fill="none" stroke="#2f5fa8" stroke-width="5" stroke-linejoin="round"/>'
                f'<line x1="42" y1="40" x2="38" y2="28" stroke="{INK}" stroke-width="4"/><rect x="28" y="22" width="20" height="7" rx="3" fill="#444"/>'
                f'<line x1="66" y1="40" x2="70" y2="24" stroke="{INK}" stroke-width="4"/><line x1="64" y1="24" x2="78" y2="24" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'),
    "seat": f'<path d="M14,40 Q50,22 86,40 Q86,54 50,54 Q14,54 14,40 Z" fill="#444" {_L}/><line x1="50" y1="54" x2="50" y2="92" stroke="{INK}" stroke-width="6"/>',
    "helmet": (f'<path d="M12,70 Q12,20 50,20 Q88,20 88,70 Z" fill="#8bc98a" {_L}/><line x1="6" y1="70" x2="94" y2="70" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'),
    "bag": (f'<rect x="16" y="32" width="68" height="60" rx="10" fill="#b39ddb" {_L}/><path d="M34,32 Q34,12 50,12 Q66,12 66,32" fill="none" stroke="{INK}" stroke-width="4"/>'),
    "pencil": (f'<polygon points="10,62 70,22 82,40 22,80" fill="#f6c445" {_L}/><polygon points="10,62 22,80 4,86" fill="#f3d9a4" {_L}/>'),
}


def icon(name, s=100):
    return _ic(_ICONS[name], s)


def icons(names, s=96, labels=True, letters=True, gap=40, fs=24):
    """objects in a row with a letter over each and its name under it."""
    return lrow([icon(n, s) for n in names], labels=[n.replace("icecream", "ice cream") for n in names] if labels else None,
                letters=letters, gap=gap, fs=fs)


# ---------------------------------------------------------------- part-whole and bar models
def pw(whole, parts, r=36, fs=28, gap=30):
    """a part-whole model, the whole on top. None = an empty circle to write in."""
    n = len(parts)
    Wd = n * 2 * r + (n - 1) * gap + 8
    wx, wy = Wd / 2, 4 + r
    py = wy + 2.6 * r
    b = ""
    for i in range(n):
        b += f'<line x1="{wx}" y1="{wy}" x2="{4 + r + i * (2 * r + gap)}" y2="{py}" stroke="{INK}" stroke-width="3"/>'

    def c(cx, cy, v, fill):
        t = T(cx, cy + fs * 0.36, v, fs) if v is not None else ""
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="3"/>' + t
    b += c(wx, wy, whole, "#fff8e1")
    for i, p in enumerate(parts):
        b += c(4 + r + i * (2 * r + gap), py, p, "white")
    s = svg._svg(round(Wd), round(py + r + 4), b)
    return _w(s) if whole is None or None in parts else s


def bar(whole, parts, unit=None, W=300, h=44, fs=26, fills=("#cdeac0", "#cfe3f7", "#f9cfe0")):
    """a bar model: the whole bar on top, the parts below sized by value. None = blank (write in it)."""
    vals = [p if isinstance(p, (int, float)) else 1 for p in parts]
    tot = sum(vals)
    x0, y1, y2 = 6, 6, 6 + h
    b = f'<rect x="{x0}" y="{y1}" width="{W}" height="{h}" fill="#fff8e1" stroke="{INK}" stroke-width="3"/>'
    if whole is not None:
        b += T(x0 + W / 2, y1 + h / 2 + fs * .36, whole, fs)
    x = x0
    for i, (p, v) in enumerate(zip(parts, vals)):
        wd = W * v / tot
        b += f'<rect x="{x:.1f}" y="{y2}" width="{wd:.1f}" height="{h}" fill="{fills[i % len(fills)]}" stroke="{INK}" stroke-width="3"/>'
        if p is not None:
            b += T(x + wd / 2, y2 + h / 2 + fs * .36, p, fs)
        x += wd
    s = svg._svg(W + 12, y2 + h + 6, b)
    return _w(s) if whole is None or None in parts else s


# ---------------------------------------------------------------- groups, towers, lines, tables
_SPOTS = {1: [(0, 0)], 2: [(-1, 0), (1, 0)], 3: [(-1, .6), (1, .6), (0, -.9)], 4: [(-1, -.7), (1, -.7), (-1, .7), (1, .7)],
          5: [(-1.4, -.7), (0, -.7), (1.4, -.7), (-.7, .7), (.7, .7)], 6: [(-1.4, -.7), (0, -.7), (1.4, -.7), (-1.4, .7), (0, .7), (1.4, .7)]}
_LINE = {3: [(-1.6, 0), (0, 0), (1.6, 0)], 4: [(-2.1, 0), (-.7, 0), (.7, 0), (2.1, 0)], 2: [(-.8, 0), (.8, 0)]}
_MESSY = {4: [(-1.8, -.6), (-.4, .5), (.6, -.7), (1.9, .4)], 3: [(-1.5, .5), (0, -.6), (1.5, .4)]}


def plates(groups, kind="dot", col="#e57373", r=11, pw_=150, ph=78, gap=22, per=None, layouts=None):
    """groups of food on plates. groups: counts. layouts: per plate 'neat' | 'line' | 'messy' (equal groups can look
    different). kind 'dot' = a red berry, 'cookie' = a brown cookie."""
    per = per or len(groups)
    layouts = layouts or ["neat"] * len(groups)
    b = ""
    for i, (n, lay) in enumerate(zip(groups, layouts)):
        q, rr = i % per, i // per
        cx, cy = 8 + pw_ / 2 + q * (pw_ + gap), 8 + ph / 2 + rr * (ph + gap)
        b += f'<ellipse cx="{cx}" cy="{cy}" rx="{pw_/2}" ry="{ph/2}" fill="#f4f6f8" stroke="{INK}" stroke-width="2.6"/>'
        b += f'<ellipse cx="{cx}" cy="{cy}" rx="{pw_/2-14}" ry="{ph/2-10}" fill="none" stroke="#b8c2cc" stroke-width="1.6"/>'
        spots = {"neat": _SPOTS, "line": _LINE, "messy": _MESSY}[lay].get(n, _SPOTS.get(n))
        for dx, dy in spots:
            x, y = cx + dx * r * 2.1, cy + dy * r * 1.5
            if kind == "cookie":
                b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r+3}" fill="#c98a3d" stroke="{INK}" stroke-width="2"/>'
                b += "".join(f'<circle cx="{x+a:.1f}" cy="{y+c:.1f}" r="2" fill="#5a3a1a"/>' for a, c in ((-4, -3), (4, 1), (-1, 5)))
            else:
                b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
    cols_ = min(per, len(groups))
    rows_ = -(-len(groups) // per)
    return svg._svg(round(16 + cols_ * pw_ + (cols_ - 1) * gap), round(16 + rows_ * ph + (rows_ - 1) * gap), b)


def counters(n, per=None, r=17, gap=8, col="#e57373"):
    per = per or n
    b = ""
    for i in range(n):
        x, y = 6 + r + (i % per) * (2 * r + gap), 6 + r + (i // per) * (2 * r + gap)
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
    rows_ = -(-n // per)
    return svg._svg(12 + min(per, n) * (2 * r + gap) - gap, 12 + rows_ * (2 * r + gap) - gap, b)


def _cube(x, y, s, c):
    return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{COL.get(c, c)}" stroke="{INK}" stroke-width="2.6"/>'
            f'<rect x="{x+s*.3:.1f}" y="{y+s*.3:.1f}" width="{s*.4:.1f}" height="{s*.4:.1f}" fill="none" stroke="{INK}" stroke-width="1.4" opacity=".55"/>')


def tower(colors, s=36, blank=False):
    """a vertical cube tower, colors bottom to top. blank=True: dashed empty boxes to color in."""
    n = len(colors)
    b = ""
    for i, c in enumerate(colors):
        y = 4 + (n - 1 - i) * s
        if blank or c is None:
            b += f'<rect x="4" y="{y}" width="{s}" height="{s}" fill="white" stroke="{INK}" stroke-width="2.4" stroke-dasharray="7 5"/>'
        else:
            b += _cube(4, y, s, c)
    out = svg._svg(s + 8, n * s + 8, b)
    return _w(out) if blank or None in colors else out


def loose(colors, s=36, gap=20):
    """single cubes side by side (the parts)."""
    b = "".join(_cube(4 + i * (s + gap), 4, s, c) for i, c in enumerate(colors))
    return svg._svg(8 + len(colors) * (s + gap) - gap, s + 8, b)


def dotline(n, unit=50, write=True, slope=0):
    """a line with n + 1 evenly spaced dots: students find the middle and draw a cross."""
    r = unit * 0.13
    x0, y0 = 16, unit * 0.9 + abs(slope) * n * unit
    b = f'<line x1="{x0}" y1="{y0:.1f}" x2="{x0+n*unit}" y2="{y0 - slope*n*unit:.1f}" stroke="{INK}" stroke-width="{unit*0.09:.1f}" stroke-linecap="round"/>'
    for i in range(n + 1):
        b += f'<circle cx="{x0+i*unit}" cy="{y0 - slope*i*unit:.1f}" r="{r:.1f}" fill="{INK}"/>'
    s = svg._svg(2 * x0 + n * unit, round(y0 + unit * 0.9), b)
    return _w(s) if write else s


def tick_table(names, head=("part", "not a part"), s=70, cw=170, fs=24):
    """a table: an object in each row, then 2 empty columns to tick."""
    hh = 52
    rh = s + 14
    iw = s + 30
    b = f'<rect x="4" y="4" width="{iw + 2*cw}" height="{hh}" fill="#ddd0f0" stroke="{INK}" stroke-width="2.4"/>'
    for i, h in enumerate(head):
        b += T(4 + iw + cw * i + cw / 2, 4 + hh / 2 + fs * .36, h, fs)
    for j, n in enumerate(names):
        y = 4 + hh + j * rh
        b += f'<rect x="4" y="{y}" width="{iw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        b += f'<svg x="{4 + (iw - s)/2}" y="{y + 7}" width="{s}" height="{s}" viewBox="0 0 100 100">{_ICONS[n]}</svg>'
        for i in range(2):
            b += f'<rect x="{4 + iw + cw*i}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
    out = svg._svg(8 + iw + 2 * cw, 8 + hh + len(names) * rh, b)
    return _w(out)


def half_txt(x, y, fs=40, fill=INK):
    """a stacked 1/2."""
    return (T(x, y - 6, "1", fs, "700", fill) + f'<line x1="{x - fs*0.4:.1f}" y1="{y:.1f}" x2="{x + fs*0.4:.1f}" y2="{y:.1f}" stroke="{fill}" stroke-width="3"/>'
            + T(x, y + fs * 0.95, "2", fs, "700", fill))


# ---------------------------------------------------------------- Arabic key words
EXTRA = {   # not in the word bank yet (flagged for Tim)
    "unequal parts": "أجزاء غير متساوية (ajza' ghayr mutasawiya)",
    "one half": "نصف واحد (nisf wahid)",
    "shaded": "مظلل (muzallal)",
    "greater part": "الجزء الأكبر (al-juz' al-akbar)",
    "smaller part": "الجزء الأصغر (al-juz' al-asghar)",
}


def AR(*terms):
    out = []
    for t in terms:
        if t in EXTRA:
            out.append(f"{t} {EXTRA[t]}")
        else:
            a = W.ar(t)
            if not a:
                raise KeyError(f"no Arabic for {t}")
            out.append(f"{t} {a} ({W.translit(t)})")
    return "Arabic: " + ", ".join(out) + "."


def vstack(*pics, gap=20, write=False):
    dims = [_dims(p) for p in pics]
    Wm = max(w for w, _ in dims)
    body, y = "", 0
    for p, (w, h) in zip(pics, dims):
        body += f'<svg x="{(Wm-w)/2:.1f}" y="{y:.1f}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{_inner(p)}</svg>'
        y += h + gap
    s = svg._svg(round(Wm), round(y - gap), body)
    return _w(s) if write else s


def whole_and(whole, names, s=56, ws=92, per=2):
    """the whole object on top, then the objects to sort in rows of `per` (letter over each, name under each)."""
    rows_ = [icons(names[i:i + per], s, gap=30, fs=20) for i in range(0, len(names), per)]
    # letters run on across rows
    out = []
    for k, r in enumerate(rows_):
        for j in range(per):
            r = r.replace(f'>{chr(65 + j)}</text>', f'>@{chr(65 + k * per + j)}</text>', 1)
        out.append(r.replace('>@', '>'))
    return hstack(icon(whole, ws), vstack(*out, gap=10), gap=30)


def orange_and_slice(r=40):
    """A: a whole orange (circle). B: one slice (a quarter wedge). Plain shapes, letters above."""
    o = "#f4a460"
    b = T(8 + r, 26, "A", 26) + f'<circle cx="{8+r}" cy="{40+r}" r="{r}" fill="{o}" stroke="{INK}" stroke-width="3"/>'
    x0 = 8 + 2 * r + 50
    b += T(x0 + r / 2, 26, "B", 26) + f'<path d="M{x0},{40+r} L{x0},{40} A{r},{r} 0 0 1 {x0+r},{40+r} Z" fill="{o}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    return svg._svg(x0 + r + 10, 48 + 2 * r, b)
