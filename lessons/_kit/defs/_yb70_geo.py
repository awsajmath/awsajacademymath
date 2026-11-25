"""Helpers for year batch yb70, G5 statistics and shape lessons (read and interpret pie charts, draw pie charts,
circles). Not a lesson (the leading underscore keeps it from auto-loading).
Big, plain pictures for SPED / ELL students:
  pie      a pie chart from numbers (sectors clockwise from the top), thin lines for equal parts, a label in each
           sector (a name, a fraction, a percent or an angle) and a key with color squares
  ring     an empty circle with a percent scale round the edge (1% and 10% marks) to draw a pie chart on
  dcircle  an empty circle with its center and one radius (to draw sectors with a protractor); guides=n adds thin
           dashed lines for n equal parts
  tab      a table: None = a box to write in; text "3/8" is drawn as a stacked fraction by the renderer
  pbar     a percentage bar model with a 0% to 100% scale
  circ     a circle with its center and any lines (radius, diameter, chord) and labels
  rings2   two circles with the same center (inner radius and the gap labeled)
  strip    small circles in a row across a big circle's diameter
Fractions are never written with a slash where students read them: the renderer stacks every "a/b" in text and SVG.
Every picture uses svg._svg."""
import math
from defs._yb70 import svgw, T, INK, RED, BLU, GRN, W, _wh, place, _lab  # noqa: F401

PAL = ["#5fb5ee", "#f6a04d", "#8fd18a", "#ffd84d", "#c59be6", "#ef7f6c", "#9fd8d0"]
SOFT = "#9aa6b2"


def _pt(cx, cy, r, a):
    """a point on the circle at a degrees clockwise from the top."""
    t = math.radians(a)
    return cx + r * math.sin(t), cy - r * math.cos(t)


def _sector(cx, cy, r, a0, a1, fill, sw=3):
    if a1 - a0 >= 359.99:
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" data-cell="0"/>'
    x0, y0 = _pt(cx, cy, r, a0)
    x1, y1 = _pt(cx, cy, r, a1)
    lg = 1 if a1 - a0 > 180 else 0
    return (f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {lg} 1 {x1:.1f},{y1:.1f} Z" fill="{fill}" '
            f'stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" data-cell="0"/>')


def key(names, cols=None, fs=30, sq=34, gap=14, x0=0, y0=0):
    """a key: a color square and the name, one row each. Returns (svg body, width, height)."""
    cols = cols or PAL
    b, wmax = "", 0
    for i, n in enumerate(names):
        y = y0 + i * (sq + gap)
        b += f'<rect x="{x0}" y="{y}" width="{sq}" height="{sq}" rx="4" fill="{cols[i % len(cols)]}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        b += T(x0 + sq + 12, y + sq / 2 + fs * 0.36, n, fs, anchor="start")
        wmax = max(wmax, sq + 12 + len(str(n)) * fs * 0.56)
    return b, wmax, len(names) * (sq + gap) - gap


def pie(vals, names=None, inner=None, div=None, r=150, cols=None, fs=32, kfs=40, keyed=True, title=None, write=False,
        blank=(), shade=None, below=0):
    """a pie chart: vals are the numbers (any unit), drawn clockwise from the top. names: the key. inner: a label per
    sector ('' = none; e.g. '3/8', '25%', '90°', 'Apple'). div: draw thin lines that split the circle into div equal
    parts (to count parts). blank: sector indexes left white (to color in). shade: list of fills per sector."""
    cols = shade or cols or PAL
    tot = float(sum(vals))
    pad = 8
    th = fs * 1.5 if title else 0
    cx, cy = pad + r, pad + r + th
    b = ""
    if title:
        b += T(cx, fs * 1.0, title, fs)
    a = 0.0
    mids = []
    for i, v in enumerate(vals):
        a1 = a + 360.0 * v / tot
        fill = "white" if i in blank else cols[i % len(cols)]
        b += _sector(cx, cy, r, a, a1, fill)
        mids.append((a, a1))
        a = a1
    if div:
        for k in range(div):
            x, y = _pt(cx, cy, r, 360.0 * k / div)
            b += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="1.6"/>'
        for (a0, a1) in mids:              # sector edges stay thick
            for aa in (a0,):
                x, y = _pt(cx, cy, r, aa)
                b += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="3"/>'
    if inner:
        for (a0, a1), t in zip(mids, inner):
            if not t: continue
            span = a1 - a0
            rr = r * (0.0 if span >= 359 else (0.62 if span > 50 else 0.72))
            x, y = _pt(cx, cy, rr, (a0 + a1) / 2)
            f = fs if span > 40 else fs * 0.8
            b += T(x, y + f * 0.36, t, f)
    b += f'<circle cx="{cx}" cy="{cy}" r="5" fill="{INK}" data-cell="0"/>'
    Wd, Hd = 2 * r + 2 * pad, 2 * r + 2 * pad + th
    if names and keyed and below:
        per = (len(names) + below - 1) // below
        colw = max(len(str(n)) for n in names) * kfs * 0.56 + kfs + 30
        tw = colw * below
        if tw > Wd:
            b = f'<g transform="translate({(tw - Wd) / 2:.1f},0)">{b}</g>'
        for c in range(below):
            kb, kw, kh = key(names[c * per:(c + 1) * per], (cols[c * per:] + cols)[:per] if c else cols, kfs, sq=kfs,
                             x0=max(0, (Wd - tw) / 2) + c * colw, y0=Hd + 14)
            b += kb
        Wd = max(Wd, tw)
        Hd += 14 + per * (kfs + 14)
    elif names and keyed:
        kb, kw, kh = key(names, cols, kfs, sq=kfs, x0=Wd + 24, y0=cy - (len(names) * (kfs + 14) - 14) / 2)
        b += kb
        Wd += 28 + kw + 8
    return svgw(Wd, Hd, b, write)


def ring(r=170, fs=24, labels=True, start_line=True, write=True):
    """an empty circle with a percent scale: small marks every 1%, long marks and labels every 10%."""
    pad = fs * 2.6
    cx = cy = pad + r
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="{INK}" stroke-width="3"/>'
    for k in range(100):
        a = 3.6 * k
        L = 22 if k % 10 == 0 else (14 if k % 5 == 0 else 8)
        x0, y0 = _pt(cx, cy, r, a)
        x1, y1 = _pt(cx, cy, r - L, a)
        b += f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{INK}" stroke-width="{2.4 if k % 10 == 0 else 1.2}"/>'
        if labels and k % 10 == 0:
            x, y = _pt(cx, cy, r + fs * 1.3, a)
            b += T(x, y + fs * 0.36, f"{k}%", fs)
    if start_line:
        x, y = _pt(cx, cy, r, 0)
        b += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="3"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="5" fill="{INK}" data-cell="0"/>'
    return svgw(2 * cx, 2 * cy, b, write)


def dcircle(r=170, guides=None, start_line=True, write=True):
    """an empty circle with its center dot and one radius up to the top (start here with the protractor).
    guides=n: thin dashed lines that split it into n equal parts (to shade simple fractions)."""
    pad = 10
    cx = cy = pad + r
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="{INK}" stroke-width="3"/>'
    if guides:
        for k in range(guides):
            x, y = _pt(cx, cy, r, 360.0 * k / guides)
            b += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{SOFT}" stroke-width="2" stroke-dasharray="7 6"/>'
    if start_line:
        x, y = _pt(cx, cy, r, 0)
        b += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="3"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="5" fill="{INK}" data-cell="0"/>'
    return svgw(2 * cx, 2 * cy, b, write)


def _bx(x, y, w, h):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="white" stroke="#555" stroke-width="2.4"/>'


def tab(heads, rows, cw=None, rh=62, fs=32, hfill="#dcebfa", bold_last=False):
    """a plain table. A cell None is a box to write in; '3/8' text is drawn stacked by the renderer (give the row
    more height with rh when a column has fractions)."""
    n = len(heads)
    if cw is None:
        cw = [max(120, max(len(str(r[c])) if r[c] is not None else 4 for r in [heads] + rows) * fs * 0.55 + 34) for c in range(n)]
    elif isinstance(cw, (int, float)):
        cw = [cw] * n
    b, write = "", False
    for ri, cells in enumerate([heads] + rows):
        y = 4 + ri * rh
        x = 4
        last = bold_last and ri == len(rows)
        for c, t in enumerate(cells):
            fill = hfill if ri == 0 else ("#f4f6f8" if last else "white")
            b += f'<rect x="{x:.1f}" y="{y}" width="{cw[c]:.1f}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
            if t is None:
                b += _bx(x + 10, y + 11, cw[c] - 20, rh - 22)
                write = True
            elif t != "":
                f = fs * (0.82 if ri == 0 else 1)
                if "/" in str(t) and ri > 0:
                    f = fs * 0.9
                b += T(x + cw[c] / 2, y + rh / 2 + f * 0.36, t, f, w=("700" if ri == 0 or last else "400"))
            x += cw[c]
    return svgw(sum(cw) + 8, rh * (len(rows) + 1) + 8, b, write)


def pbar(parts, w=640, h=70, fs=26, cols=None, scale=True):
    """a percentage bar model: parts = [(name, percent)], with a 0% to 100% scale under it."""
    cols = cols or PAL
    x0, y0 = 24, 6
    b, x = "", x0
    for i, (n, p) in enumerate(parts):
        ww = w * p / 100
        b += f'<rect x="{x:.1f}" y="{y0}" width="{ww:.1f}" height="{h}" fill="{cols[i % len(cols)]}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        f = fs if ww > len(n) * fs * 0.56 + 8 else fs * 0.75
        b += T(x + ww / 2, y0 + h / 2 + f * 0.36, n, f)
        x += ww
    H = y0 + h + 6
    if scale:
        yl = y0 + h + 14
        b += f'<line x1="{x0}" y1="{yl}" x2="{x0 + w}" y2="{yl}" stroke="{INK}" stroke-width="2.4"/>'
        for k in range(0, 101, 5):
            xx = x0 + w * k / 100
            L = 14 if k % 10 == 0 else 8
            b += f'<line x1="{xx:.1f}" y1="{yl}" x2="{xx:.1f}" y2="{yl + L}" stroke="{INK}" stroke-width="2"/>'
            if k % 10 == 0:
                b += T(xx, yl + 18 + fs * 0.8, f"{k}%", fs * 0.8)
        H = yl + 22 + fs
    return svgw(w + 2 * x0, H, b)


# ---------------------------------------------------------------- circles
def circ(r=130, lines=(), labels=(), center=True, edge=INK, fill="white", fs=30, pad=None, letters=(), write=False):
    """a circle (center at the origin). lines: dicts with p1, p2 in units of the radius (x right, y down; use
    on(a) for a point on the edge a degrees clockwise from the top), col, w. labels: (x, y, text, col) in units of r.
    letters: (x, y, letter) big blue letters with a white back, to name parts."""
    pad = pad if pad is not None else fs * 2.2
    cx = cy = pad + r
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{edge}" stroke-width="4"/>'
    for ln in lines:
        (ax, ay), (bx, by) = ln["p1"], ln["p2"]
        b += (f'<line x1="{cx + ax * r:.1f}" y1="{cy + ay * r:.1f}" x2="{cx + bx * r:.1f}" y2="{cy + by * r:.1f}" '
              f'stroke="{ln.get("col", RED)}" stroke-width="{ln.get("w", 5)}" stroke-linecap="round"/>')
    if center:
        b += f'<circle cx="{cx}" cy="{cy}" r="6" fill="{INK}" data-cell="0"/>'
    for x, y, t, *c in labels:
        b += T(cx + x * r, cy + y * r + fs * 0.36, t, fs, fill=(c[0] if c else INK))
    for x, y, t in letters:
        xx, yy = cx + x * r, cy + y * r
        b += f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{fs * 0.75:.1f}" fill="white" stroke="{BLU}" stroke-width="2.6" data-cell="0"/>'
        b += T(xx, yy + fs * 0.36, t, fs, fill=BLU)
    return svgw(2 * cx, 2 * cy, b, write)


def on(a, k=1.0):
    """a point on (k = 1) or inside the circle, a degrees clockwise from the top, in units of the radius."""
    t = math.radians(a)
    return (k * math.sin(t), -k * math.cos(t))


def radius(a, col=RED, label=None, fs=30, k=1.0, off=0.34):
    """a radius line at angle a (and a label beside its middle)."""
    ln = dict(p1=(0, 0), p2=on(a, k), col=col)
    lab = []
    if label:
        mx, my = on(a, 0.5)
        nx, ny = on(a + 90, off)
        lab = [(mx + nx, my + ny, label, col)]
    return [ln], lab


def diameter(a, col=GRN, label=None, k=1.0, off=0.17):
    ln = dict(p1=on(a + 180, k), p2=on(a, k), col=col)
    lab = []
    if label:
        mx, my = 0, 0
        nx, ny = on(a + 90, off)
        lab = [(mx + nx, my + ny, label, col)]
    return [ln], lab


def rings2(r_in, gap, scale=26, fs=28, inner_lab=None, gap_lab=None):
    """two circles with the same center: inner radius r_in (a red radius with its label), the outer circle gap more."""
    R1, R2 = r_in * scale, (r_in + gap) * scale
    pad = 12
    cx = cy = pad + R2
    b = (f'<circle cx="{cx}" cy="{cy}" r="{R2}" fill="#eef6fd" stroke="{INK}" stroke-width="4"/>'
         f'<circle cx="{cx}" cy="{cy}" r="{R1}" fill="white" stroke="{INK}" stroke-width="4"/>'
         f'<line x1="{cx}" y1="{cy}" x2="{cx - R1}" y2="{cy}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>'
         f'<line x1="{cx + R1}" y1="{cy}" x2="{cx + R2}" y2="{cy}" stroke="{BLU}" stroke-width="5" stroke-linecap="round"/>'
         f'<circle cx="{cx}" cy="{cy}" r="6" fill="{INK}" data-cell="0"/>')
    b += T(cx - R1 / 2, cy - 14, inner_lab or f"{r_in} cm", fs, fill=RED)
    b += T(cx + (R1 + R2) / 2, cy - 14, gap_lab or f"{gap} cm", fs, fill=BLU)
    return svgw(2 * cx, 2 * cy, b)


def strip(n_small, big_d=20, small_r=2, scale=16, fs=26):
    """a big circle (diameter big_d) with small circles (radius small_r) in a row along its diameter."""
    R = big_d / 2 * scale
    r = small_r * scale
    pad = 12
    cx = cy = pad + R
    b = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#fff4dc" stroke="{INK}" stroke-width="4"/>'
    b += f'<line x1="{cx - R}" y1="{cy}" x2="{cx + R}" y2="{cy}" stroke="{GRN}" stroke-width="3" stroke-dasharray="8 6"/>'
    for i in range(n_small):
        x = cx - R + r + i * 2 * r
        b += f'<circle cx="{x:.1f}" cy="{cy}" r="{r}" fill="#5fb5ee" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    b += T(cx, cy + R * 0.55, f"diameter {big_d} cm", fs, fill=GRN)
    return svgw(2 * cx, 2 * cy, b)


def vstack(pics, gap=24, write=False):
    """pictures one above the other, each centered."""
    Wd = max(_wh(p)[0] for p in pics)
    y, b = 0, ""
    for p in pics:
        w_, h_ = _wh(p)
        inner, _ = place(p, (Wd - w_) / 2, y)
        b += inner
        y += h_ + gap
    return svgw(Wd, y - gap, b, write)


TBOX = '<span class="box" style="height:15mm !important;width:24mm !important;vertical-align:middle"></span>'


def fixed(pic, w=80):
    """a picture at a fixed width in mm (in the work part of a cell, so the sheet never shrinks it)."""
    return (f'<div style="width:{w}mm;margin:1mm auto">'
            + pic.replace("<svg ", '<svg style="width:100%;height:auto;display:block" ', 1) + '</div>')


def tabh(heads, rows, fs=13, bold_last=True):
    """a table in HTML (prints at text size, never shrinks like a picture). None = an answer box; '3/8' prints stacked."""
    th = 'style="border:2px solid #333;padding:0.6mm 2.5mm;background:#dcebfa;font-weight:700;text-align:center"'
    td = lambda last: f'style="border:2px solid #333;padding:0.3mm 2.5mm;text-align:center;{"font-weight:700;background:#f4f6f8;" if last else ""}"'
    h = "<tr>" + "".join(f"<th {th}>{c}</th>" for c in heads) + "</tr>"
    body = ""
    for i, r in enumerate(rows):
        last = bold_last and i == len(rows) - 1
        body += "<tr>" + "".join(f"<td {td(last)}>{TBOX if c is None else c}</td>" for c in r) + "</tr>"
    return f'<table class="dtab" style="border-collapse:collapse;font-size:{fs}pt;margin:1mm auto">{h}{body}</table>'


def label_parts(r=130, bw=250, bh=62, fs=30):
    """WRM-style "label the parts": a circle with a red radius and a green diameter, and 4 empty boxes joined by thin
    lines to the center, the radius, the diameter and the edge (students write the names)."""
    gap = 70
    cx, cy = bw + gap + r, r + 30
    Wd, Hd = 2 * (bw + gap + r), 2 * r + 60
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="{BLU}" stroke-width="4"/>'
    x1, y1 = _pt(cx, cy, r, 110)
    b += f'<line x1="{cx}" y1="{cy}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>'
    xa, ya = _pt(cx, cy, r, 220)
    xb, yb = _pt(cx, cy, r, 40)
    b += f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke="{GRN}" stroke-width="5" stroke-linecap="round"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="7" fill="{INK}" data-cell="0"/>'
    boxes = [(4, 12), (4, Hd - bh - 12), (Wd - bw - 4, 12), (Wd - bw - 4, Hd - bh - 12)]
    xm, ym = _pt(cx, cy, r * 0.5, 220)            # on the diameter (lower left half)
    xr, yr = _pt(cx, cy, r * 0.6, 110)            # on the radius
    xe, ye = _pt(cx, cy, r, 300)                  # on the edge
    targets = [(xe, ye), (xm, ym), (cx, cy), (xr, yr)]   # top left: circumference, bottom left: diameter, top right: center, bottom right: radius
    for (bx, by), (tx, ty) in zip(boxes, targets):
        sx = bx + bw if bx < cx else bx
        b += f'<line x1="{sx:.1f}" y1="{by + bh / 2:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="#666" stroke-width="2"/>'
        b += f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="4" fill="#666"/>'
        b += _bx(bx, by, bw, bh)
    return svgw(Wd, Hd, b, True)
