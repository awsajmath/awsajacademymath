"""Shared helpers for year batch yb65 (G5 W32: proportion problems, ratio problems, scale drawing, similar shapes;
K W33: count backward within 10, less than / greater than / equal to; G1 W33: break apart numbers to 100, in different ways
divide by 5, temperature; G2 W33: order numbers to 1,000). Not a lesson (the leading underscore keeps it from
auto-loading).
Re-exports the yb58 / yb48 note and sheet helpers and adds big, plain pictures: ratio tables with the same "× k" arrow
on both sides, ratio bar models (equal parts, one bar per thing), bead groups (for every 2 red there are 3 blue),
thermometers in °C with a marked scale, and a blank grid to draw on. Every picture uses svg._svg."""
import svg
from lessons import BOX, SBOX, coins_svg, notes_svg  # noqa: F401
from defs._yb58 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices, rect,  # noqa: F401
                        poly, raw_row, lettered_row, place, nc, W, T, INK, RED, YEL, GRN, BLU, tf_rows, vis, svgw,
                        _lab, _wh, FILL, GREY, GRIDC, BLUE_L)
from defs._yb48 import dnl, table  # noqa: F401
from defs._yb42_g5 import gshape, rect_cells, SHAPE, SHAPE2  # noqa: F401

ORANGE = "#e07b00"
PINK = "#f4b6c8"
GREEN_L = "#cdeccb"


def _box(x, y, w, h):
    return f'<rect x="{x + 10:.1f}" y="{y + 8:.1f}" width="{w - 20:.1f}" height="{h - 16:.1f}" rx="5" fill="white" stroke="#555" stroke-width="2.2"/>'


def rtab(heads, rows, arrows=(), cw=140, rh=64, fs=36, hfill="#dcebfa", both=True):
    """a ratio table: heads = column names; rows = lists of values (None = an empty box to write in, "?" = red ?).
    arrows: [(row_a, row_b, label)] a curved arrow from row a to row b with the label ("× 4", "÷ 2", "?" = a box) on the
    LEFT and (both=True) the same arrow on the RIGHT: whatever we do to one column we do to the other."""
    n = len(heads)
    # picture fixes (G5): arrows that start on the same row are nested (a longer arrow bulges further out), so each
    # label sits at its own arrow instead of 2 labels stacked at one spot
    lev, seen = [], {}
    for ra, rb, lab in arrows:
        lev.append(seen.get(ra, 0)); seen[ra] = seen.get(ra, 0) + 1
    aw = 100 + 84 * max(lev + [0])
    x0 = aw if both else 10
    Wd = x0 + n * cw + aw
    Hd = rh * (len(rows) + 1) + 8
    b = ""
    write = False
    for r, cells in enumerate([heads] + rows):
        y = 4 + r * rh
        for c, t in enumerate(cells):
            x = x0 + c * cw
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="{hfill if r == 0 else "white"}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
            if t is None:
                b += _box(x, y, cw, rh)
                write = True
            else:
                b += _lab(x + cw / 2, y + rh / 2, t, fs * (0.8 if r == 0 else 1), RED if str(t) == "?" else INK)
    for (ra, rb, lab), lv in zip(arrows, lev):
        ya, yb = 4 + (ra + 1) * rh + rh / 2, 4 + (rb + 1) * rh + rh / 2
        for side in ((-1, 1) if both else (1,)):
            xe = x0 - 8 if side < 0 else x0 + n * cw + 8
            k = (44 + 104 * lv) * side
            b += (f'<path d="M{xe},{ya} C{xe + k},{ya} {xe + k},{yb} {xe},{yb}" fill="none" stroke="{BLU}" stroke-width="3.4"/>'
                  f'<path d="M{xe + 11 * side},{yb - 8} L{xe},{yb} L{xe + 11 * side},{yb + 8}" fill="none" stroke="{BLU}" stroke-width="3.4"/>')
            lx = xe + (k if not lv else 0.75 * k) + 8 * side
            ym = (ya + yb) / 2
            if lab == "?":
                bx = lx if side > 0 else lx - 70
                b += f'<rect x="{bx:.1f}" y="{ym - 24:.1f}" width="70" height="48" rx="5" fill="white" stroke="#555" stroke-width="2.2"/>'
                write = True
            else:
                b += T(lx, ym + fs * 0.3, lab, fs * 0.8, fill=BLU, anchor="start" if side > 0 else "end")
    return svgw(Wd, Hd, b, write)


def rbars(rows, unit=50, h=54, fs=32, total=None, lw=None, cols=(BLUE_L, "#ffe3a3", GREEN_L, PINK)):
    """a ratio bar model: one bar per thing, made of equal parts. rows = [(label, parts, value)] where value is the
    text in every part (None = empty parts, "?" = a red ? in each part). total: a text on a brace to the right of all
    the bars (e.g. "35 in all")."""
    lw = lw or max(len(str(r[0])) for r in rows) * fs * 0.56 + 20
    x0 = lw
    nmax = max(r[1] for r in rows)
    gap = 18
    Hd = len(rows) * (h + gap) - gap + 8
    Wd = x0 + nmax * unit + 12
    b = ""
    for i, (lab, n, v) in enumerate(rows):
        y = 4 + i * (h + gap)
        b += T(x0 - 14, y + h / 2 + fs * 0.36, lab, fs, anchor="end")
        for k in range(n):
            x = x0 + k * unit
            b += f'<rect x="{x}" y="{y}" width="{unit}" height="{h}" fill="{cols[i % len(cols)]}" stroke="{INK}" stroke-width="2.8" data-cell="0"/>'
            if v is not None:
                b += _lab(x + unit / 2, y + h / 2, v, fs, RED if str(v) == "?" else INK)
    if total:
        xb = x0 + nmax * unit + 14
        y1, y2 = 4, Hd - 4
        b += (f'<path d="M{xb},{y1} C{xb + 14},{y1} {xb + 10},{(y1 + y2) / 2} {xb + 24},{(y1 + y2) / 2} '
              f'C{xb + 10},{(y1 + y2) / 2} {xb + 14},{y2} {xb},{y2}" fill="none" stroke="{INK}" stroke-width="3"/>')
        b += T(xb + 32, (y1 + y2) / 2 + fs * 0.36, total, fs, anchor="start", fill=RED if "?" in total else INK)
        Wd = xb + 40 + len(total) * fs * 0.58
    return svgw(Wd, Hd, b)


def beads(groups, a, b, r=17, gap=6, ca=RED, cb=BLU, per_row=3, sep=26, write_last=False):
    """`groups` groups of beads, each group = a red then b blue beads in a dashed loop (for every a red there are b
    blue). per_row groups in a row."""
    gw = (a + b) * (2 * r + gap) - gap + 20
    gh = 2 * r + 20
    rows_ = (groups + per_row - 1) // per_row
    cols_ = min(groups, per_row)
    out = ""
    for g in range(groups):
        x0 = 4 + (g % per_row) * (gw + sep)
        y0 = 4 + (g // per_row) * (gh + sep)
        out += f'<rect x="{x0}" y="{y0}" width="{gw}" height="{gh}" rx="{gh / 2}" fill="none" stroke="#7a8794" stroke-width="2.4" stroke-dasharray="7 5"/>'
        for k in range(a + b):
            cx = x0 + 10 + r + k * (2 * r + gap)
            col = ca if k < a else cb
            out += f'<circle cx="{cx}" cy="{y0 + gh / 2}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    return nc(svg._svg(8 + cols_ * (gw + sep) - sep, 8 + rows_ * (gh + sep) - sep, out))


def thermo(hi, step, label_every=None, lo=0, value=None, arrow=None, h=360, fs=26, blank_label=None, liquid=True, name=None):
    """a big vertical thermometer in °C. Marks every `step` from lo to hi, a number on every `label_every` (default: every
    mark). value: the red liquid up to that temperature. arrow: a blue arrow pointing at that temperature (no liquid).
    blank_label: a mark value whose number is left as an empty box. name: a word under the bulb."""
    label_every = label_every or step
    tx, tw = 60, 34
    top, bot = 30, 30 + h
    by = bot + 34
    unit = h / (hi - lo)
    Y = lambda v: bot - (v - lo) * unit
    b = (f'<rect x="{tx}" y="{top - 16}" width="{tw}" height="{bot - top + 20}" rx="17" fill="white" stroke="{INK}" stroke-width="3" data-cell="0"/>'
         f'<circle cx="{tx + tw / 2}" cy="{by}" r="30" fill="{RED if liquid and value is not None else "white"}" stroke="{INK}" stroke-width="3" data-cell="0"/>')
    if value is not None and liquid:
        b += f'<rect x="{tx + 8}" y="{Y(value):.1f}" width="{tw - 16}" height="{by - Y(value):.1f}" fill="{RED}" data-cell="0"/>'
        b += f'<circle cx="{tx + tw / 2}" cy="{by}" r="22" fill="{RED}" data-cell="0"/>'
    v = lo
    k = 0
    while v <= hi + 1e-9:
        y = Y(v)
        major = abs(((v - lo) / label_every) - round((v - lo) / label_every)) < 1e-9
        L_ = 30 if major else 18
        b += f'<line x1="{tx + tw}" y1="{y:.1f}" x2="{tx + tw + L_}" y2="{y:.1f}" stroke="{INK}" stroke-width="{3 if major else 2}"/>'
        if major:
            if blank_label is not None and abs(v - blank_label) < 1e-9:
                b += f'<rect x="{tx + tw + 38}" y="{y - 21:.1f}" width="64" height="42" rx="5" fill="white" stroke="#555" stroke-width="2.2"/>'
            else:
                b += T(tx + tw + 40, y + fs * 0.36, f"{v:g}", fs, anchor="start")
        v = round(v + step, 6)
        k += 1
    if arrow is not None:
        y = Y(arrow)
        b += (f'<line x1="4" y1="{y:.1f}" x2="{tx - 8}" y2="{y:.1f}" stroke="{BLU}" stroke-width="5"/>'
              f'<polygon points="{tx - 4},{y:.1f} {tx - 20},{y - 10:.1f} {tx - 20},{y + 10:.1f}" fill="{BLU}" data-cell="0"/>')
    b += T(tx + tw / 2, top - 22, "°C", fs * 0.9, fill="#555")
    Hd = by + 40
    if name:
        b += T(tx + tw / 2 + 30, Hd + fs * 0.6, name, fs)
        Hd += fs * 1.4
    return svgw(tx + tw + 130, Hd, b, write=blank_label is not None)


def thermos(specs, gap=30, fs=26, letters=True):
    """several thermometers side by side with a letter under each; specs = dicts of thermo() keywords."""
    return raw_row([thermo(**s) for s in specs], gap=gap, fs=40, letters=letters)


def draw_grid(gw, gh, cell=34):
    """an empty square grid to draw a shape on (students draw into it)."""
    return gshape([], gw, gh, cell=cell, write=True)


def grid_rects(specs, gw, gh, cell=26, fs=24):
    """several rectangles on one sheet of squared paper: specs = [(w, h, (x, y), letter)]; the letter sits above each
    shape. The first shape is blue, the others yellow."""
    first = specs[0]
    extra = [(rect_cells(w, h), SHAPE2, at) for (w, h, at, _) in specs[1:]]
    labels = [(at[0] + w / 2, at[1] - 0.5, t) for (w, h, at, t) in specs]
    return gshape(rect_cells(first[0], first[1]), gw, gh, cell=cell, at=first[2], extra=extra, labels=labels, fs=fs)


def dnl2(top, bot, ut, ub, step=120, fs=34, gap=70, scale=False):
    """a double number line: top values (ut, e.g. "pens") over bottom values (ub, e.g. "QR"), the pairs lined up at
    equal marks. A value "?" is red; None is left blank. The unit names sit in a column at the left, clear of the lines.
    scale=True (picture fixes, G5): the marks are spaced to scale by the top values (0, 1, 3, 7 are not evenly
    spaced), the line long enough that neighboring labels do not touch."""
    n = len(top)
    lw = max(len(ut), len(ub)) * fs * 0.58 + 24
    x0 = lw + 30
    pos = [i * step for i in range(n)]
    if scale and n > 1 and all(isinstance(v, (int, float)) for v in top) and top[-1] > top[0]:
        tw = lambda v: (len(str(v)) if v is not None else 0) * fs * 0.6
        span = top[-1] - top[0]
        L = (n - 1) * step
        for i in range(n - 1):
            need = max(tw(top[i]) + tw(top[i + 1]), tw(bot[i]) + tw(bot[i + 1])) / 2 + fs * 1.1
            frac = (top[i + 1] - top[i]) / span
            if frac > 0:
                L = max(L, need / frac)
        L = min(L, 1100)
        pos = [(v - top[0]) / span * L for v in top]
    Wd = x0 + pos[-1] + 50
    yt = fs * 1.5
    yb = yt + gap
    b = ""
    for y, u in ((yt, ut), (yb, ub)):
        b += f'<line x1="{lw + 6}" y1="{y}" x2="{Wd - 8}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
        b += T(lw - 4, y + fs * 0.3, u, fs * 0.85, fill=BLU, anchor="end")
    for i in range(n):
        x = x0 + pos[i]
        for y in (yt, yb):
            b += f'<line x1="{x}" y1="{y - 11}" x2="{x}" y2="{y + 11}" stroke="{INK}" stroke-width="2.6"/>'
        for v, y in ((top[i], yt - fs * 0.75), (bot[i], yb + fs * 1.15)):
            if v is not None:
                b += _lab(x, y, v, fs, RED if str(v) == "?" else INK)
    return svgw(Wd, yb + fs * 1.9, b)


def rpair(a, b, k=34, fs=40, gap=50, names=("A", "B"), labs=None):
    """2 labeled rectangles side by side, bottoms lined up, drawn to scale (k px per cm): a, b = (length, width).
    labs: [(top, left), (top, left)] label texts (default "3 cm"). The letter goes under each rectangle."""
    labs = labs or [(f"{a[0]} cm", f"{a[1]} cm"), (f"{b[0]} cm", f"{b[1]} cm")]
    H = max(a[1], b[1]) * k + fs * 1.4
    x, out = 6, ""
    for (L_, W_), (lt, ll), nm, fl in ((a, labs[0], names[0], SHAPE), (b, labs[1], names[1], SHAPE2)):
        lw = len(ll) * fs * 0.56 + 10
        x0 = x + lw
        w, h = L_ * k, W_ * k
        y0 = H - h
        out += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{fl}" stroke="{INK}" stroke-width="3" data-cell="0"/>'
        out += _lab(x0 + w / 2, y0 - fs * 0.6, lt, fs, RED if "?" in lt else INK)
        out += T(x0 - 8, y0 + h / 2 + fs * 0.33, ll, fs, anchor="end", fill=RED if "?" in ll else INK)
        out += _lab(x0 + w / 2, H + fs * 0.8, nm, fs)
        x = x0 + max(w, len(lt) * fs * 0.56) + gap
    return svgw(x - gap + 6, H + fs * 1.5, out)


def hthermo(hi, step, label_every=None, lo=0, value=None, arrow=None, w=380, fs=36, liquid=True, write=False):
    """a big HORIZONTAL thermometer in °C (fits a sheet cell better than a tall one): the bulb on the left, the tube to
    the right, marks every `step` below the tube, a number on every `label_every`. value: red liquid up to it.
    arrow: a blue arrow (from above) pointing at that temperature. write: students color it (data-write)."""
    label_every = label_every or step
    bx, ty, th = 40, 46, 30
    x0, x1 = 92, 92 + w
    unit = w / (hi - lo)
    X = lambda v: x0 + (v - lo) * unit
    b = (f'<rect x="{bx}" y="{ty}" width="{x1 - bx + 26}" height="{th}" rx="15" fill="white" stroke="{INK}" stroke-width="3" data-cell="0"/>'
         f'<circle cx="{bx}" cy="{ty + th / 2}" r="32" fill="{RED if liquid and value is not None else "white"}" stroke="{INK}" stroke-width="3" data-cell="0"/>')
    if value is not None and liquid:
        b += f'<rect x="{bx}" y="{ty + 8}" width="{X(value) - bx:.1f}" height="{th - 16}" fill="{RED}" data-cell="0"/>'
        b += f'<circle cx="{bx}" cy="{ty + th / 2}" r="24" fill="{RED}" data-cell="0"/>'
    yb = ty + th
    v = lo
    while v <= hi + 1e-9:
        x = X(v)
        major = abs(((v - lo) / label_every) - round((v - lo) / label_every)) < 1e-9
        L_ = 26 if major else 15
        b += f'<line x1="{x:.1f}" y1="{yb}" x2="{x:.1f}" y2="{yb + L_}" stroke="{INK}" stroke-width="{3 if major else 2}"/>'
        if major:
            b += T(x, yb + 30 + fs * 0.85, f"{v:g}", fs)
        v = round(v + step, 6)
    if arrow is not None:
        x = X(arrow)
        b += (f'<line x1="{x:.1f}" y1="2" x2="{x:.1f}" y2="{ty - 14}" stroke="{BLU}" stroke-width="5"/>'
              f'<polygon points="{x:.1f},{ty - 2} {x - 10:.1f},{ty - 18} {x + 10:.1f},{ty - 18}" fill="{BLU}" data-cell="0"/>')
    b += T(x1 + 52, ty + th / 2 + fs * 0.33, "°C", fs, fill="#555")
    return svgw(x1 + 84, yb + 30 + fs * 1.3, b, write)


def hthermos(specs, gap=26, fs=40):
    """horizontal thermometers stacked one under the other, a big letter at the left of each."""
    pics = [hthermo(**s) for s in specs]
    y, out, Wd = 0, "", 0
    for i, p in enumerate(pics):
        w_, h_ = _wh(p)
        inner, _ = place(p, fs * 1.2, y)
        out += inner + _lab(fs * 0.5, y + h_ * 0.4, "AB"[i], fs)
        y += h_ + gap
        Wd = max(Wd, w_ + fs * 1.2)
    return svgw(Wd, y - gap, out)
