"""Shared helpers for year batch yb36 (G1 W17: find a half, recognise a quarter, find a quarter, make tally charts,
tables, block diagrams; G2 W17: pounds and pence (riyals and dirhams), scaling, unit fractions of a set of objects;
G3 W17: add and subtract word problems within 1,000 using bar models). Not a lesson (the leading underscore keeps it
from auto-loading).
Big, plain, uncluttered pictures for SPED / ELL students: counters shared onto plates, arrays split by a dashed line,
shapes in equal parts, tally marks in five-bar gates, tables, block diagrams with a scale, comparison bars for
"times as many". Fractions are never written with a slash: SF() writes a stacked fraction in HTML, sfrac() draws one
in SVG, and finish() turns any a/b left in teacher wording into words. Every picture uses svg._svg (width, height,
viewBox)."""
import math
import re
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb18 import (gd, N, attach, finish_warm, guide, vis, big, fr, frs, pick, wq, Wm, calc, nc, W, choices,  # noqa: F401
                        rect_parts, circle_parts, square_grid, square_x, tri4, poly_parts, cbar, labeled, blank, TF,
                        INK, SHADE, F, RED, YEL, GRN, BLU)
from defs._yb24 import finish as _finish24, fwords  # noqa: F401
from defs._cc_b1 import obj  # noqa: F401

ORANGE = "#E08A1E"


def finish(L):
    """teacher wording in words (no slash fractions); a multi-step problem (work=True) also gets multistep=True so the
    sheet gives it grid paper (render_sheet2._cell drops work=True before its multi-step check)."""
    _finish24(L)
    for sec in ("prereq", "ido", "wedo", "youdo", "exit"):
        for p in L[sec]:
            if p.get("work") is True: p["multistep"] = True
    return L
GRAY = "#f4f4f4"
HEADF = "#dcebfa"


# ---------------------------------------------------------------- stacked fractions
def SF(n, d):
    """a stacked fraction in student text (never a slash)."""
    return f'<span class="sfrac"><span class="fn">{n}</span><span class="fd">{d}</span></span>'


HALF, QUARTER = SF(1, 2), SF(1, 4)


def sfrac(x, y, n, d, fs=30, col=INK):
    """a stacked fraction drawn in SVG, centered on (x, y)."""
    w = fs * 0.62 * max(len(str(n)), len(str(d))) + 8
    return (f'<text x="{x:.1f}" y="{y - fs * 0.18:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle" fill="{col}">{n}</text>'
            f'<line x1="{x - w / 2:.1f}" y1="{y:.1f}" x2="{x + w / 2:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="2.6"/>'
            f'<text x="{x:.1f}" y="{y + fs * 0.88:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle" fill="{col}">{d}</text>')


def mc(*opts):
    """3 or 4 word choices with letters (test format): A one half, B one quarter ..."""
    return choices([f"{chr(65 + i)}. {o}" for i, o in enumerate(opts)])


# ---------------------------------------------------------------- counters, arrays, plates
def dot(cx, cy, r, col=RED):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'


def array(rows, cols, r=15, gap=10, split=None, col=RED, ring=None):
    """counters in rows and columns. split: "v" (a dashed line down the middle: 2 equal parts), "h" (across the middle),
    "vh" (both: 4 equal parts), "rows" (a dashed line between every row). ring: (r0, r1) rows to ring in orange."""
    sp = 2 * r + gap
    w, h = cols * sp + 16, rows * sp + 16
    b = ""
    for i in range(rows):
        for j in range(cols):
            b += dot(8 + sp / 2 + j * sp, 8 + sp / 2 + i * sp, r, col)
    dash = f'stroke="{BLU}" stroke-width="3.5" stroke-dasharray="9 6"'
    if split and "v" in split:
        x = 8 + cols * sp / 2
        b += f'<line x1="{x:.1f}" y1="2" x2="{x:.1f}" y2="{h - 2}" {dash}/>'
    if split and "h" in split and split != "rows":
        y = 8 + rows * sp / 2
        b += f'<line x1="2" y1="{y:.1f}" x2="{w - 2}" y2="{y:.1f}" {dash}/>'
    if split == "rows":
        for i in range(1, rows):
            y = 8 + i * sp
            b += f'<line x1="2" y1="{y:.1f}" x2="{w - 2}" y2="{y:.1f}" {dash}/>'
    if ring:
        r0, r1 = ring
        b += (f'<rect x="4" y="{6 + r0 * sp:.1f}" width="{w - 8}" height="{(r1 - r0) * sp + 4:.1f}" rx="16" fill="none" '
              f'stroke="{ORANGE}" stroke-width="4"/>')
    return nc(svg._svg(w, h, b))


def loose(n, per=6, r=15, gap=10, col=RED):
    """n counters in rows of `per` (a set to share)."""
    rows = math.ceil(n / per)
    sp = 2 * r + gap
    b = ""
    for k in range(n):
        b += dot(8 + sp / 2 + (k % per) * sp, 8 + sp / 2 + (k // per) * sp, r, col)
    return nc(svg._svg(min(n, per) * sp + 16, rows * sp + 16, b))


def plates(groups, ring=(), r=13, per=None, col=RED, kind=None, s=34, empty=False):
    """plates (round) side by side with counters (or pictures of `kind`) on each; ring = plate indexes ringed in orange.
    empty=True: plates with nothing on them, to draw on (write-in)."""
    k = max(groups) if groups else 0
    per = per or (2 if k <= 4 else 3 if k <= 9 else 4)
    rows = max(1, math.ceil(k / per))
    sp = (s + 6) if kind else (2 * r + 8)
    inner_w, inner_h = per * sp, rows * sp
    R = max(inner_w, inner_h) / 2 + 18
    if empty: R = max(R, 70)                 # room to draw counters on (picture audit G1: empty plates too small on paper)
    b, gap = "", 18
    for i, n in enumerate(groups):
        cx, cy = 6 + R + i * (2 * R + gap), 6 + R
        b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R:.1f}" fill="{GRAY}" stroke="#888" stroke-width="2.4" data-cell="0"/>'
        if i in ring:
            b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R + 5:.1f}" fill="none" stroke="{ORANGE}" stroke-width="4.5"/>'
        if empty: continue
        rr = math.ceil(n / per)
        for j in range(n):
            m = min(per, n - (j // per) * per)
            x = cx + ((j % per) - (m - 1) / 2) * sp
            y = cy + ((j // per) - (rr - 1) / 2) * sp
            b += obj(kind, x, y, s * 0.95) if kind else dot(x, y, r, col)
    out = nc(svg._svg(12 + len(groups) * (2 * R + gap) - gap, 12 + 2 * R + 4, b))
    return W(out) if empty else out


def objs(kind, n, per=6, s=46, gap=12, cols=None):
    """n pictures of `kind` in rows of `per`."""
    rows = math.ceil(n / per)
    b = ""
    for k in range(n):
        b += obj(kind, 6 + s / 2 + (k % per) * (s + gap), 6 + s / 2 + (k // per) * (s + gap), s * 0.9, cols[k] if cols else None)
    return nc(svg._svg(12 + min(n, per) * (s + gap) - gap, 12 + rows * (s + gap) - gap, b))


def numbar(parts, vals=None, whole=None, w=360, h=64, fs=30, shade=(), qcol=RED):
    """a bar model in `parts` equal boxes; vals = text in each box (None = empty, "?" = red ?); whole = number over the
    bar with a brace ("?" = red ?). shade = box indexes shaded."""
    vals = vals or [None] * parts
    top = 48 if whole is not None else 4
    cw = w / parts
    b = ""
    for i in range(parts):
        x = 6 + i * cw
        b += f'<rect x="{x:.1f}" y="{top}" width="{cw:.1f}" height="{h}" fill="{SHADE if i in shade else "#fffdf2"}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        v = vals[i]
        if v is not None:
            b += f'<text x="{x + cw / 2:.1f}" y="{top + h / 2 + fs * 0.36:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle" fill="{qcol if v == "?" else INK}">{v}</text>'
    if whole is not None:
        W_ = w + 12
        b += (f'<path d="M8,42 Q8,28 22,28 L{W_/2-12},28 Q{W_/2},28 {W_/2},16 Q{W_/2},28 {W_/2+12},28 L{W_-22},28 Q{W_-8},28 {W_-8},42" '
              f'fill="none" stroke="{INK}" stroke-width="2.4"/>')
        b += f'<text x="{W_/2}" y="12" {F} font-size="{fs}" font-weight="700" text-anchor="middle" fill="{qcol if whole == "?" else INK}">{whole}</text>'
    y0 = -8 if whole is not None else 0
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w + 12}" height="{top + h + 6 - y0}" viewBox="0 {y0} {w + 12} {top + h + 6 - y0}">{b}</svg>'


# ---------------------------------------------------------------- shapes in parts (pictures to shade or name)
def bar_parts(d, k=0, w=300, h=70, write=False):
    """one bar in d equal parts, the first k shaded."""
    out = rect_parts([1] * d, shaded=tuple(range(k)), w=w, h=h)
    return W(out) if write else out


def pie(d, k=0, r=64, write=False, shaded=None):
    out = circle_parts([360 / d] * d, shaded=shaded if shaded is not None else tuple(range(k)), r=r)
    return W(out) if write else out


# ---------------------------------------------------------------- tally marks, tables, block diagrams
def tally_marks(n, h=44, step=12, gx=20, x0=0, y0=0, col=INK):
    """tally marks as SVG body (no svg wrapper): groups of 5 (4 lines and a 5th across: a five-bar gate). Returns (body, width)."""
    b, x = "", x0
    while n > 0:
        k = min(5, n)
        for i in range(min(4, k)):
            b += f'<line x1="{x + i * step:.1f}" y1="{y0:.1f}" x2="{x + i * step:.1f}" y2="{y0 + h:.1f}" stroke="{col}" stroke-width="3.2" stroke-linecap="round"/>'
        if k == 5:
            b += (f'<line x1="{x - 6:.1f}" y1="{y0 + h * 0.82:.1f}" x2="{x + 3 * step + 6:.1f}" y2="{y0 + h * 0.18:.1f}" '
                  f'stroke="{col}" stroke-width="3.2" stroke-linecap="round"/>')
            x += 4 * step + gx
        else:
            x += k * step + gx * 0.3
        n -= k
    return b, max(0, x - x0 - (gx if k == 5 else gx * 0.3))


def tally(n, h=50, step=13, gx=22):
    """tally marks for n on their own."""
    b, w = tally_marks(n, h, step, gx, 10, 8)
    return nc(svg._svg(w + 22, h + 16, b))


def tally_w(n, step=12, gx=20):
    g, r = divmod(n, 5)
    return g * (3 * step + gx + step) + r * step


def dtable(headers, rows, widths=None, rh=52, fs=26, hfs=None, cells=None):
    """a data table. headers: column names. rows: lists of cells; a cell is text/number, None (an empty box to write in),
    ("t", n) (tally marks for n), or ("", ) for a blank grey cell. widths: column widths."""
    cols = len(headers)
    widths = widths or [150] * cols
    hfs = hfs or fs
    Wt, Ht = sum(widths) + 4, (len(rows) + 1) * rh + 4
    b, x = "", 2
    for j, hd in enumerate(headers):
        b += f'<rect x="{x}" y="2" width="{widths[j]}" height="{rh}" fill="{HEADF}" stroke="{INK}" stroke-width="2.2"/>'
        b += f'<text x="{x + widths[j] / 2}" y="{2 + rh / 2 + hfs * 0.36:.1f}" {F} font-size="{hfs}" font-weight="700" text-anchor="middle">{hd}</text>'
        x += widths[j]
    write = False
    for i, r in enumerate(rows):
        y, x = 2 + (i + 1) * rh, 2
        for j, v in enumerate(r):
            b += f'<rect x="{x}" y="{y}" width="{widths[j]}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2.2"/>'
            if v is None:
                write = True
                b += f'<rect x="{x + 6}" y="{y + 6}" width="{widths[j] - 12}" height="{rh - 12}" fill="white" stroke="{INK}" stroke-width="1.2" stroke-dasharray="4 4" data-cell="1"/>'
            elif isinstance(v, tuple) and v and v[0] == "t":
                tb, tw = tally_marks(v[1], rh * 0.62, 11, 17, 0, 0)
                b += f'<g transform="translate({x + (widths[j] - tw) / 2:.1f},{y + rh * 0.19:.1f})">{tb}</g>'
            elif isinstance(v, tuple):
                pass
            else:
                bold = ' font-weight="700"' if j == 0 else ''
                b += f'<text x="{x + widths[j] / 2}" y="{y + rh / 2 + fs * 0.36:.1f}" {F} font-size="{fs}"{bold} text-anchor="middle">{v}</text>'
            x += widths[j]
    out = svg._svg(Wt, Ht, b)
    return W(out) if write else out


def blocks(cats, vals, top=10, cw=72, bh=26, fs=22, shade=None, cols=None, blank_cols=(), lab_fs=None, every=1):
    """a block diagram: one column of blocks per category, each block = 1. vals = heights (None = an empty column to
    shade). Scale 0..top up the left side, category names along the bottom. cols = fill color per column."""
    lab_fs = lab_fs or fs
    x0, y0 = 46, 14 + fs / 2
    n = len(cats)
    Hg = top * bh
    b = ""
    palette = cols or ["#ffd84d", "#f6a04d", "#ef7f6c", "#5fb5ee", "#8fd18a", "#c59be6"]
    for i in range(n):
        x = x0 + i * cw
        v = vals[i]
        for k in range(top):
            y = y0 + Hg - (k + 1) * bh
            filled = v is not None and k < v
            b += (f'<rect x="{x}" y="{y}" width="{cw}" height="{bh}" fill="{palette[i % len(palette)] if filled else "white"}" '
                  f'stroke="{INK if filled else "#9a9a9a"}" stroke-width="{1.8 if filled else 1.2}" data-cell="0"/>')
        b += f'<text x="{x + cw / 2}" y="{y0 + Hg + lab_fs + 8}" {F} font-size="{lab_fs}" font-weight="700" text-anchor="middle">{cats[i]}</text>'
    b += f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 + Hg}" stroke="{INK}" stroke-width="2.6"/>'
    b += f'<line x1="{x0}" y1="{y0 + Hg}" x2="{x0 + n * cw}" y2="{y0 + Hg}" stroke="{INK}" stroke-width="2.6"/>'
    for k in range(0, top + 1, every):
        y = y0 + Hg - k * bh
        b += f'<text x="{x0 - 8}" y="{y + fs * 0.36:.1f}" {F} font-size="{fs}" text-anchor="end">{k}</text>'
    out = svg._svg(x0 + n * cw + 8, y0 + Hg + lab_fs + 16, b)
    return W(out) if any(v is None for v in vals) else nc(out)


# ---------------------------------------------------------------- shapes to sort and count
def _shape(kind, cx, cy, s, col):
    h = s / 2
    if kind == "square":
        return f'<rect x="{cx - h * 0.85:.1f}" y="{cy - h * 0.85:.1f}" width="{s * 0.85:.1f}" height="{s * 0.85:.1f}" fill="{col}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    if kind == "triangle":
        return f'<polygon points="{cx:.1f},{cy - h:.1f} {cx + h:.1f},{cy + h * 0.8:.1f} {cx - h:.1f},{cy + h * 0.8:.1f}" fill="{col}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    if kind == "circle":
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{h * 0.88:.1f}" fill="{col}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    if kind == "star":
        pts = " ".join(f"{cx + (h if i % 2 == 0 else h * 0.45) * math.cos(math.radians(-90 + 36 * i)):.1f},"
                       f"{cy + (h if i % 2 == 0 else h * 0.45) * math.sin(math.radians(-90 + 36 * i)):.1f}" for i in range(10))
        return f'<polygon points="{pts}" fill="{col}" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
    return obj(kind, cx, cy, s * 0.95)


SHCOL = {"square": "#5fb5ee", "triangle": "#8fd18a", "circle": "#ffd84d", "star": "#f6a04d"}


def mixed(counts, per=6, s=48, gap=14, seed=3):
    """a mixed set of shapes (or pictures) to count: counts = [("square", 5), ("circle", 3), ...], shuffled in a grid."""
    import random
    items = [k for k, n in counts for _ in range(n)]
    random.Random(seed).shuffle(items)
    rows = math.ceil(len(items) / per)
    b = ""
    for i, k in enumerate(items):
        cx = 8 + s / 2 + (i % per) * (s + gap)
        cy = 8 + s / 2 + (i // per) * (s + gap)
        b += _shape(k, cx, cy, s, SHCOL.get(k, "#ddd"))
    return nc(svg._svg(16 + min(len(items), per) * (s + gap) - gap, 16 + rows * (s + gap) - gap, b))


# ---------------------------------------------------------------- comparison bars (times as many)
def cmp_bars(rows, unit=64, h=54, fs=26, lab_w=110, whole=None, gap=18):
    """comparison bar model: rows = [(label, n_boxes, text_in_each or list, ) ...]; each box is one equal part.
    whole = (row_index, text): a brace under that row with the text ("?" in red)."""
    b, y = "", 6
    maxn = max(r[1] for r in rows)
    for ri, row in enumerate(rows):
        lab, n, txt = row[0], row[1], row[2] if len(row) > 2 else None
        b += f'<text x="{lab_w - 12}" y="{y + h / 2 + fs * 0.36:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="end">{lab}</text>'
        for i in range(n):
            t = txt[i] if isinstance(txt, list) else txt
            x = lab_w + i * unit
            b += f'<rect x="{x}" y="{y}" width="{unit}" height="{h}" fill="{"#e6dcf5" if ri == 0 else "#f8d7d4"}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
            if t is not None and t != "":
                b += f'<text x="{x + unit / 2}" y="{y + h / 2 + fs * 0.36:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle" fill="{RED if t == "?" else INK}">{t}</text>'
        y += h + gap
        if whole and whole[0] == ri:
            x1, x2 = lab_w, lab_w + n * unit
            b += (f'<path d="M{x1},{y - gap + 6} Q{x1},{y - gap + 20} {x1 + 14},{y - gap + 20} L{(x1 + x2) / 2 - 12},{y - gap + 20} '
                  f'Q{(x1 + x2) / 2},{y - gap + 20} {(x1 + x2) / 2},{y - gap + 32} Q{(x1 + x2) / 2},{y - gap + 20} {(x1 + x2) / 2 + 12},{y - gap + 20} '
                  f'L{x2 - 14},{y - gap + 20} Q{x2},{y - gap + 20} {x2},{y - gap + 6}" fill="none" stroke="{INK}" stroke-width="2.4"/>')
            b += f'<text x="{(x1 + x2) / 2}" y="{y - gap + 36 + fs}" {F} font-size="{fs + 2}" font-weight="700" text-anchor="middle" fill="{RED if whole[1] == "?" else INK}">{whole[1]}</text>'
            y += 40 + fs
    return nc(svg._svg(lab_w + maxn * unit + 8, y - gap + 6, b))


def ribbons(a, b_, unit=26, h=30, la="", lb="", fs=24, lab_w=90):
    """two ribbons (bars) of lengths a and b_ (whole units) with a scale of unit marks, lined up at the left."""
    out, y = "", 6
    for lab, n, col in ((la, a, "#f2b705"), (lb, b_, "#3f9b3a")):
        out += f'<text x="{lab_w - 10}" y="{y + h / 2 + fs * 0.36:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="end">{lab}</text>'
        out += f'<rect x="{lab_w}" y="{y}" width="{n * unit}" height="{h}" rx="6" fill="{col}" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
        y += h + 16
    return nc(svg._svg(lab_w + max(a, b_) * unit + 10, y - 10, out))
