"""Shared drawings and helpers for CCSS build batch 5 (custom lessons, no White Rose step):
G4 customary length and weight, G4 measurement word problems, G5 digit values (x 10 and 1/10), G5 decimals in word and
expanded form, G5 multiplication as scaling, G5 area with fractional sides, G5 divide a whole number by a unit fraction,
G5 convert customary units of length.
Not a lesson (the leading underscore keeps it from auto-loading). Big, plain, uncluttered pictures for SPED / ELL students.
Every picture uses svg._svg (width, height, viewBox)."""
from fractions import Fraction as Fr
import svg
from lessons import BOX, SBOX, _gd  # noqa: F401
from defs._cc_b2 import fit, measure, table, finish, sheet_guide, warm_guide, WR  # noqa: F401
from defs._g2_w09 import frame, vis  # noqa: F401

F = 'font-family="Andika, sans-serif"'
INK = "#222"
RED = "#d12f2f"
BLUE = "#1f4e8c"
FILL = dict(blue="#cfe3f7", green="#cdeac0", yellow="#fff0a8", pink="#f9cfe0", purple="#ddd0f0", orange="#ffd9b0",
            grey="#e6e6e6")


def T(x, y, t, fs=22, w="400", fill=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


def fr_txt(x, y, n, d, fs=22, fill=INK, w="700"):
    """a stacked fraction n/d centered at x, the bar at y."""
    return (T(x, y - 5, n, fs, w, fill) + f'<line x1="{x - fs*0.45:.1f}" y1="{y:.1f}" x2="{x + fs*0.45:.1f}" y2="{y:.1f}" stroke="{fill}" stroke-width="2"/>'
            + T(x, y + fs * 0.95, d, fs, w, fill))


# ---------------------------------------------------------------- place value
PV_HEAD = {"Th": "Thousands", "H": "Hundreds", "T": "Tens", "O": "Ones", "t": "Tenths", "h": "Hundredths", "th": "Thousandths"}
PV_FILL = {"Th": "#e8def8", "H": "#d9ecf9", "T": "#dff2d8", "O": "#fff3c4", "t": "#fde0c8", "h": "#f9d6e2", "th": "#e2e2f6"}


def pv(cols, digits=None, cw=104, rh=62, fs=34, hfs=16, arrows=None, blank=(), point=True):
    """a place value chart: cols e.g. ["O", "t", "h", "th"]; digits = list of strings ("" = empty, None = write-in box).
    arrows = [(from_col, to_col, "× 10")]: curved arrows above the heads. A decimal point is drawn between O and t."""
    digits = digits or [""] * len(cols)
    top = 46 if arrows else 6
    W = len(cols) * cw + 8
    b = ""
    write = False
    for i, c in enumerate(cols):
        x = 4 + i * cw
        b += f'<rect x="{x}" y="{top}" width="{cw}" height="{38}" fill="{PV_FILL[c]}" stroke="{INK}" stroke-width="2"/>'
        b += T(x + cw / 2, top + 25, PV_HEAD[c], min(hfs, cw * 1.55 / len(PV_HEAD[c])), "700")
        b += f'<rect x="{x}" y="{top+38}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2"/>'
        d = digits[i]
        if d is None:
            write = True
            b += f'<rect x="{x+cw/2-24}" y="{top+38+8}" width="48" height="{rh-16}" rx="4" fill="white" stroke="{BLUE}" stroke-width="2.4"/>'
        elif d != "":
            col = RED if i in blank else INK
            b += T(x + cw / 2, top + 38 + rh / 2 + fs * 0.36, d, fs, "700", col)
    if point and "O" in cols and "t" in cols:
        xo = 4 + (cols.index("O") + 1) * cw
        b += f'<circle cx="{xo}" cy="{top+38+rh-12}" r="6" fill="{INK}"/>'
    for (a, z, lab) in (arrows or []):
        xa = 4 + cols.index(a) * cw + cw / 2
        xz = 4 + cols.index(z) * cw + cw / 2
        y = top - 4
        mid = (xa + xz) / 2
        b += (f'<path d="M{xa:.1f},{y} Q{mid:.1f},{y-34} {xz:.1f},{y}" fill="none" stroke="{RED}" stroke-width="2.6"/>'
              f'<path d="M{xz:.1f},{y} l{-8 if xz > xa else 8},-10 l{10 if xz > xa else -10},2 Z" fill="{RED}"/>')
        b += T(mid, y - 24, lab, 18, "700", RED)
    out = svg._svg(W, top + 38 + rh + 6, b)
    return WR(out) if write else out


def pv_two(cols, top_digits, bot_digits, cw=96, rh=54, fs=30, labels=("A", "B")):
    """two numbers in one place value chart (one row each), to compare digit values."""
    W = len(cols) * cw + 50
    b = ""
    for i, c in enumerate(cols):
        x = 44 + i * cw
        b += f'<rect x="{x}" y="4" width="{cw}" height="36" fill="{PV_FILL[c]}" stroke="{INK}" stroke-width="2"/>'
        b += T(x + cw / 2, 28, PV_HEAD[c], min(15, cw * 1.55 / len(PV_HEAD[c])), "700")
        for r, dg in enumerate((top_digits, bot_digits)):
            y = 40 + r * rh
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2"/>'
            if dg[i]:
                b += T(x + cw / 2, y + rh / 2 + fs * 0.36, dg[i], fs, "700")
    for r, lab in enumerate(labels):
        b += T(20, 40 + r * rh + rh / 2 + 8, lab, 22, "700", BLUE)
    if "O" in cols and "t" in cols:
        xo = 44 + (cols.index("O") + 1) * cw
        for r in range(2):
            b += f'<circle cx="{xo}" cy="{40 + r*rh + rh - 10}" r="5" fill="{INK}"/>'
    return svg._svg(W, 40 + 2 * rh + 6, b)


def place_strip(vals, hi=None, cw=112, h=58, fs=26, gap=64, lab="× 10", note=True):
    """a row of place values, with arrows from right to left labeled × 10: 0.01, 0.1, 1, 10."""
    n = len(vals)
    W = n * cw + (n - 1) * gap + 8
    top = 30
    b = ""
    for i, v in enumerate(vals):
        x = 4 + i * (cw + gap)
        fill = "#fff3c4" if hi == i else "white"
        b += f'<rect x="{x}" y="{top}" width="{cw}" height="{h}" rx="6" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
        b += T(x + cw / 2, top + h / 2 + fs * 0.36, v, fs, "700")
        if i < n - 1:
            xa, xb = x + cw + 6, x + cw + gap - 6
            y = top + h / 2
            b += (f'<line x1="{xb}" y1="{y}" x2="{xa+10}" y2="{y}" stroke="{RED}" stroke-width="2.6"/>'
                  f'<path d="M{xa},{y} l12,-7 l0,14 Z" fill="{RED}"/>')
            b += T((xa + xb) / 2, top - 8, lab, 17, "700", RED)
    H = top + h + 6
    if note:
        b += T(W / 2, top + h + 28, "Each place is 10 times the place to its right.", 17, "400", "#444")
        H += 30
    return svg._svg(W, H, b)


# ---------------------------------------------------------------- measurement
def conv_table(head, rows, hw=130, cw=96, rh=66, fs=32, **kw):
    """a conversion table laid out across (2 rows): head = (top unit, bottom unit), rows = [(top value, bottom value)];
    None = an empty cell to write in. Wide and short, so it fills a cell and leaves big write-in cells."""
    n = len(rows)
    W = hw + n * cw + 6
    b = ""
    write = False
    for r in range(2):
        y = 3 + r * rh
        b += f'<rect x="3" y="{y}" width="{hw}" height="{rh}" fill="#dcebfa" stroke="{INK}" stroke-width="2.4"/>'
        b += T(3 + hw / 2, y + rh / 2 + 10, head[r], 27, "700")
        for i, row in enumerate(rows):
            x = 3 + hw + i * cw
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
            v = row[r]
            if v is None:
                write = True
            else:
                b += T(x + cw / 2, y + rh / 2 + fs * 0.36, f"{v:,}" if isinstance(v, int) else v, fs, "400")
    out = svg._svg(W, 2 * rh + 6, b)
    return WR(out) if write else out


def yard_bar(yards=1, ft_w=130, h=50, inches=False):
    """1 yard = 3 feet: for each yard a row: the yard bar over its 3 foot parts (12 inch ticks per foot when inches=True)."""
    W = 3 * ft_w + 12
    b = ""
    for r in range(yards):
        y = 6 + r * (2 * h + 16)
        b += f'<rect x="6" y="{y}" width="{3*ft_w}" height="{h}" fill="{FILL["blue"]}" stroke="{INK}" stroke-width="2.4"/>'
        b += T(6 + 3 * ft_w / 2, y + h / 2 + 9, "1 yard", 26, "700")
        for i in range(3):
            x = 6 + i * ft_w
            b += f'<rect x="{x}" y="{y+h}" width="{ft_w}" height="{h}" fill="{FILL["yellow"]}" stroke="{INK}" stroke-width="2.4"/>'
            b += T(x + ft_w / 2, y + h + h / 2 + 8, "1 foot", 23)
            if inches:
                for k in range(1, 12):
                    xx = x + k * ft_w / 12
                    b += f'<line x1="{xx:.1f}" y1="{y+2*h}" x2="{xx:.1f}" y2="{y+2*h-12}" stroke="{INK}" stroke-width="1.4"/>'
    return WR(svg._svg(W, 6 + yards * (2 * h + 16) - 4, b))


def yard_row(yards=3, ft_w=92, h=56, fs=24):
    """yards side by side in ONE row (wide pictures fill a full-width cell): each yard bar over its 3 foot parts."""
    W = 3 * ft_w * yards + 12
    b = ""
    for r in range(yards):
        x0 = 6 + r * 3 * ft_w
        b += f'<rect x="{x0}" y="6" width="{3*ft_w}" height="{h}" fill="{FILL["blue"]}" stroke="{INK}" stroke-width="2.6"/>'
        b += T(x0 + 3 * ft_w / 2, 6 + h / 2 + fs * 0.4, "1 yard", fs + 4, "700")
        for i in range(3):
            x = x0 + i * ft_w
            b += f'<rect x="{x}" y="{6+h}" width="{ft_w}" height="{h}" fill="{FILL["yellow"]}" stroke="{INK}" stroke-width="2"/>'
            b += T(x + ft_w / 2, 6 + h + h / 2 + fs * 0.36, "1 foot", fs)
    return WR(svg._svg(W, 2 * h + 12, b))


def unit_bars(big, small, n, unit_w=None, h=44, W=520, big_n=1, label_small=None):
    """big unit on top (e.g. 1 pound), n small units below (16 ounces): shows how many small units make one big unit."""
    unit_w = (W - 12) / n
    b = f'<rect x="6" y="6" width="{n*unit_w:.1f}" height="{h}" fill="{FILL["green"]}" stroke="{INK}" stroke-width="2"/>'
    b += T(6 + n * unit_w / 2, 6 + h / 2 + 8, big, 22, "700")
    for i in range(n):
        x = 6 + i * unit_w
        b += f'<rect x="{x:.1f}" y="{6+h}" width="{unit_w:.1f}" height="{h}" fill="{FILL["orange"]}" stroke="{INK}" stroke-width="1.6"/>'
        if label_small and n <= 4:
            b += T(x + unit_w / 2, 6 + h + h / 2 + 7, label_small, 18)
    if label_small and n > 4:
        b += T(6 + n * unit_w / 2, 6 + 2 * h + 26, f'{n} {label_small}', 20, "700", BLUE)
        return svg._svg(W, 2 * h + 40, b)
    return svg._svg(W, 2 * h + 12, b)


def scale_pic(amount, unit="ounces", w=260):
    """a plain kitchen scale with a box on it and a big readout window."""
    b = (f'<rect x="{w/2-70}" y="6" width="140" height="66" rx="6" fill="{FILL["orange"]}" stroke="{INK}" stroke-width="2.4"/>'
         f'<rect x="16" y="74" width="{w-32}" height="12" rx="4" fill="#bbb" stroke="{INK}" stroke-width="2.4"/>'
         f'<rect x="30" y="86" width="{w-60}" height="70" rx="8" fill="#f3f3f3" stroke="{INK}" stroke-width="2.4"/>'
         f'<rect x="{w/2-90}" y="96" width="180" height="50" rx="4" fill="white" stroke="{INK}" stroke-width="2.4"/>'
         + T(w / 2, 131, f'{amount} {unit}', 28, "700"))
    return svg._svg(w, 162, b)


def line_seg(label_top, w=420, lab=None):
    """a road or path from A to B with its length written above (for distance problems)."""
    b = (f'<line x1="30" y1="40" x2="{w-30}" y2="40" stroke="{INK}" stroke-width="4"/>'
         f'<circle cx="30" cy="40" r="8" fill="{BLUE}"/><circle cx="{w-30}" cy="40" r="8" fill="{BLUE}"/>'
         + T(w / 2, 26, label_top, 21, "700"))
    if lab:
        b += T(30, 70, lab[0], 19, "700") + T(w - 30, 70, lab[1], 19, "700")
    return svg._svg(w, 78, b)


# ---------------------------------------------------------------- fractions: area, scaling, division
def area_rect(a, b, shade=True, cell=None, W=240, H=240, label=True, units=1, show_grid=True, sq_lab=False, fs=32):
    """a rectangle a × b (Fractions, each ≤ units) drawn inside a 1 by 1 unit square grid (units = 1 or 2 per side).
    The unit square is split into a.denominator columns and b.denominator rows; the a × b part is shaded.
    Labels: the side lengths under and beside the shaded part."""
    a, b = Fr(a), Fr(b)
    dc, dr = a.denominator, b.denominator
    if units == 2:
        W, H, fs = W * 1.5, H * 1.5, fs * 1.4
    ux = W / units
    uy = H / units
    x0, y0 = max(56, fs * 1.75), 6
    s = ""
    # unit squares outline
    for i in range(units):
        for j in range(units):
            s += f'<rect x="{x0+i*ux:.1f}" y="{y0+j*uy:.1f}" width="{ux:.1f}" height="{uy:.1f}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
    if shade:
        s += f'<rect x="{x0}" y="{y0+H-float(b)*uy:.1f}" width="{float(a)*ux:.1f}" height="{float(b)*uy:.1f}" fill="{FILL["blue"]}" stroke="{BLUE}" stroke-width="3"/>'
    if show_grid:
        for i in range(1, dc * units):
            x = x0 + i * ux / dc
            s += f'<line x1="{x:.1f}" y1="{y0}" x2="{x:.1f}" y2="{y0+H}" stroke="#777" stroke-width="1.2" stroke-dasharray="5 4"/>'
        for j in range(1, dr * units):
            y = y0 + j * uy / dr
            s += f'<line x1="{x0}" y1="{y:.1f}" x2="{x0+W}" y2="{y:.1f}" stroke="#777" stroke-width="1.2" stroke-dasharray="5 4"/>'
        for i in range(units + 1):
            s += f'<line x1="{x0+i*ux:.1f}" y1="{y0}" x2="{x0+i*ux:.1f}" y2="{y0+H}" stroke="{INK}" stroke-width="2.4"/>'
            s += f'<line x1="{x0}" y1="{y0+i*uy:.1f}" x2="{x0+W}" y2="{y0+i*uy:.1f}" stroke="{INK}" stroke-width="2.4"/>'
        if shade:
            s += f'<rect x="{x0}" y="{y0+H-float(b)*uy:.1f}" width="{float(a)*ux:.1f}" height="{float(b)*uy:.1f}" fill="none" stroke="{BLUE}" stroke-width="3.4"/>'
    if label:
        s += _flab(x0 + float(a) * ux / 2, y0 + H + fs * 0.85, a, BLUE, fs)
        s += _flab(x0 - fs * 0.85, y0 + H - float(b) * uy / 2 + 2, b, BLUE, fs)
    if sq_lab:
        s += T(x0 + W - 8, y0 + 24, "1 unit²" if units == 1 else "", 16, "700", "#555", "end")
    return WR(svg._svg(x0 + W + 8, y0 + H + fs * 2.2, s))


def _flab(x, y, v, fill=INK, fs=22):
    v = Fr(v)
    if v.denominator == 1:
        return T(x, y + 8, str(v.numerator), fs + 2, "700", fill)
    w, n = divmod(v.numerator, v.denominator)
    if w:
        return T(x - fs * 0.55, y + 8, str(w), fs + 2, "700", fill) + fr_txt(x + fs * 0.35, y, n, v.denominator, fs * 0.8, fill)
    return fr_txt(x, y, v.numerator, v.denominator, fs * 0.85, fill)


def rect_sides(a_txt, b_txt, W=300, H=170, fill=None, unit="", fs=40, name=None):
    """a plain rectangle with its two side lengths written (text, e.g. '3/4 m'). For You Do word problems.
    name: a big letter (A, B) inside the rectangle."""
    x0, y0 = 30 + fs * 2.6, 10
    s = (f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" fill="{fill or FILL["green"]}" stroke="{INK}" stroke-width="2.6"/>')
    if name: s += T(x0 + W / 2, y0 + H / 2 + fs * 0.4, name, fs * 1.1, "700")
    s += _ftxt(x0 + W / 2, y0 + H + fs * 1.4, a_txt, fs)
    s += _ftxt(x0 - fs * 1.7, y0 + H / 2 + 8, b_txt, fs)
    return svg._svg(x0 + W + 14, y0 + H + fs * 2.3, s)


def _ftxt(x, y, t, fs=24):
    """text like '3/4 m' or '2 1/2 ft' with real stacked fractions."""
    parts = t.split()
    unit = parts[-1] if parts and not any(ch.isdigit() for ch in parts[-1]) else ""
    nums = parts[:-1] if unit else parts
    v = sum(Fr(p) for p in nums)
    if v.denominator == 1:
        return T(x, y + 4, t, fs, "700")
    s = _flab(x - (14 if unit else 0), y - 6, v, INK, fs)
    if unit:
        s += T(x + fs * 0.9, y + 2, unit, fs - 2, "700", INK, "start")
    return s


def scale_bars(base, factor_txt, scaled, unit_w=None, h=64, base_lab="5", res_lab="?", top="Start", bot=None, W=None, span=300):
    """compare a bar of length base (units) with a scaled bar of length scaled (units), lined up at the left.
    Labels inside the bars; names on the left. span = drawing width of the longer bar."""
    unit_w = span / max(base, scaled)
    lw = 128
    W = W or (lw + max(base, scaled) * unit_w + 12)
    s = T(lw - 10, 6 + h / 2 + 9, top, 24, "700", INK, "end")
    s += f'<rect x="{lw}" y="6" width="{base*unit_w:.1f}" height="{h}" fill="{FILL["yellow"]}" stroke="{INK}" stroke-width="2.4"/>'
    s += T(lw + base * unit_w / 2, 6 + h / 2 + 10, base_lab, 28, "700")
    y2 = 6 + h + 26
    s += T(lw - 10, y2 + h / 2 + 9, bot or factor_txt, 24, "700", BLUE, "end")
    s += f'<rect x="{lw}" y="{y2}" width="{scaled*unit_w:.1f}" height="{h}" fill="{FILL["blue"]}" stroke="{INK}" stroke-width="2.4"/>'
    cx = (scaled / 2) if scaled <= base or abs(scaled / 2 - base) * unit_w > 50 else (base + scaled) / 2
    s += T(lw + cx * unit_w, y2 + h / 2 + 10, res_lab, 28, "700", RED if res_lab == "?" else INK)
    xe = lw + base * unit_w
    s += f'<line x1="{xe:.1f}" y1="2" x2="{xe:.1f}" y2="{y2+h+6}" stroke="{RED}" stroke-width="2.4" stroke-dasharray="6 5"/>'
    return svg._svg(W, y2 + h + 10, s)


def whole_bars(wholes, d, shade_all=False, uw=None, W=None, h=None, label=True, max_lab=8):
    """`wholes` bars, one under the other, each split into d equal parts (unit fractions 1/d), "1 whole" on the left.
    For whole number ÷ unit fraction: count the parts."""
    gap = 14
    W = W or (280 if wholes == 1 else 420)
    h = h or {1: 130, 2: 104}.get(wholes, 64)
    lw = 96 if label else 6
    uw = W - lw - 6
    s = ""
    for i in range(wholes):
        y = 6 + i * (h + gap)
        s += f'<rect x="{lw}" y="{y}" width="{uw:.1f}" height="{h}" fill="{FILL["yellow"] if not shade_all else FILL["blue"]}" stroke="{INK}" stroke-width="2.6"/>'
        for k in range(1, d):
            xx = lw + k * uw / d
            s += f'<line x1="{xx:.1f}" y1="{y}" x2="{xx:.1f}" y2="{y+h}" stroke="{INK}" stroke-width="1.8"/>'
        if label:
            s += T(lw - 10, y + h / 2 + 8, "1 whole", 21, "700", BLUE, "end")
        if d <= max_lab:
            f = 20 if uw / d >= 50 else 17
            for k in range(d):
                s += fr_txt(lw + (k + 0.5) * uw / d, y + h / 2 + 1, 1, d, f)
    return WR(svg._svg(W, 6 + wholes * (h + gap) - gap + 8, s))


def num_line_frac(wholes, d, W=380, jumps=True, fs=28):
    """a number line 0 to `wholes`, ticks at every 1/d, whole numbers labeled, hops of 1/d drawn above (red)."""
    x0, x1 = 20, W - 20
    n = wholes * d
    step = (x1 - x0) / n
    y = 96
    s = f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for i in range(n + 1):
        x = x0 + i * step
        big = i % d == 0
        s += f'<line x1="{x:.1f}" y1="{y-(16 if big else 9)}" x2="{x:.1f}" y2="{y+(16 if big else 9)}" stroke="{INK}" stroke-width="{3 if big else 2}"/>'
        if big:
            s += T(x, y + 48, str(i // d), fs + 4, "700")
        if jumps and i < n:
            s += f'<path d="M{x+1:.1f},{y-10} Q{x+step/2:.1f},{y-10-min(80, step*1.6):.1f} {x+step-1:.1f},{y-10}" fill="none" stroke="{RED}" stroke-width="2.4"/>'
    return WR(svg._svg(W, y + 60, s))


def vstack(*pics, gap=12):
    return svg.stack(*pics, gap=gap)


def hstack(*pics, gap=24):
    return svg.side_by_side(*pics, gap=gap)


# ---------------------------------------------------------------- notes and guide
def N(intro, point, steps, ell, tier2, watch, tell=None, tools=None, **kw):
    """one problem's Guide D note fields (finish() turns each into _gd)."""
    d = dict(intro=intro, point=point, steps=steps, ell=ell, tier2=tier2, watch=watch)
    if tell: d["tell"] = tell
    if tools: d["tools"] = tools
    d.update(kw)
    return d


def guide(one, dnm, model, avoid, strands, checks, gate, vocab, words, routine, route, ido_watch, talk, wedo_watch,
          stuck, indep, skip, exits, show, stems, support):
    """the lesson guide sections in the Guide D format."""
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    return {
        "Title": f"<h4>Lesson in one sentence</h4><p>{one}</p><div class=\"dnm\"><b>Do not miss:</b> {dnm}</div>"
                 f"<h4>Key model</h4><p>{model}</p><h4>Avoid</h4><p>{avoid}</p>",
        "Warm-up": f"<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Read every box aloud. Rotate: {', '.join(strands)}.</p>",
        "Check": f"<h4>Prerequisite check</h4><ul>{li(checks)}</ul><div class=\"dnm\"><b>Gate:</b> {gate}</div>",
        "Learn": f"<h4>Teach 3 words only</h4><ul>{li(f'<b>{w}</b> = {m}' for w, m in vocab)}</ul>"
                 f"<h4>Teacher words</h4><ul>{li(words)}</ul><h4>Routine</h4><p>{routine}</p>",
        "I Do": f"<h4>Teaching route</h4><ol>{li(route)}</ol><h4>Watch for</h4><ul>{li(ido_watch)}</ul>",
        "We Do": f"<h4>Partner talk</h4><p>{talk}</p><h4>Watch for</h4><ul>{li(wedo_watch)}</ul><h4>If stuck</h4><p>{stuck}</p>",
        "You Do": f"<h4>Independent work</h4><p>{indep}</p><h4>Skip if overloaded</h4><p>{skip}</p>",
        "Exit": f"<h4>Exit ticket (about 4 minutes)</h4><ul>{li(exits)}</ul><h4>Show call</h4><p>{show}</p>",
        "Sheet": sheet_guide(stems, support),
    }


def learn_guide(intro, point, ell, student, tier2, watch):
    return _gd(intro=intro, point=point, ell=ell, student=student, tier2=tier2, watch=watch)


def calc(q, a, slide=None, **kw):
    """a bare calculation: option A grid cell (no answer box)."""
    d = dict(q=f'<p class="big">{q}</p>', a=a, slide=slide or q + " ___", calc=True)
    d.update(kw)
    return d


def open_line(points, jumps=(), W=380, blank=False, fs=26):
    """an open number line (time, distance): points = [(label, position)], positions in any unit; jumps = labels for the
    arcs between neighboring points (None = a blank box to write in). blank=True: no jump labels and room to write."""
    lo, hi = points[0][1], points[-1][1]
    x0, x1 = 40, W - 40
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    y = 100
    s = f'<line x1="{x0-20}" y1="{y}" x2="{x1+20}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    write = blank
    for lab, v in points:
        x = X(v)
        s += f'<line x1="{x:.1f}" y1="{y-14}" x2="{x:.1f}" y2="{y+14}" stroke="{INK}" stroke-width="3"/>'
        s += T(x, y + 44, lab, fs, "700")
    if not blank:
        for i, jl in enumerate(jumps):
            a, b = X(points[i][1]), X(points[i + 1][1])
            s += f'<path d="M{a+2:.1f},{y-12} Q{(a+b)/2:.1f},{y-80} {b-2:.1f},{y-12}" fill="none" stroke="{RED}" stroke-width="2.8"/>'
            if jl is None:
                write = True
                s += f'<rect x="{(a+b)/2-40:.1f}" y="2" width="80" height="40" rx="4" fill="white" stroke="{BLUE}" stroke-width="2.4"/>'
            else:
                s += T((a + b) / 2, 34, jl, fs - 2, "700", RED)
    out = svg._svg(W, y + 54, s)
    return WR(out) if write else out


def tag(text, w=200, h=56, fs=24, fill="#fff3c4"):
    """a plain price tag or label card."""
    s = (f'<rect x="4" y="4" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{INK}" stroke-width="2.2"/>'
         f'<circle cx="22" cy="{4+h/2}" r="5" fill="white" stroke="{INK}" stroke-width="2"/>' + T(4 + w / 2 + 8, 4 + h / 2 + fs * 0.36, text, fs, "700"))
    return svg._svg(w + 8, h + 8, s)


def jug(ml, cap=1000, w=120, h=170, lab=None):
    """a measuring jug with a liquid level (mL) and a scale every 250 mL."""
    x0, y0 = 30, 10
    s = f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="8" fill="white" stroke="{INK}" stroke-width="2.4"/>'
    lv = h * ml / cap
    s += f'<rect x="{x0+2}" y="{y0+h-lv:.1f}" width="{w-4}" height="{lv-2:.1f}" fill="#bfe0f7"/>'
    for k in range(1, 4):
        yy = y0 + h - h * k / 4
        s += f'<line x1="{x0}" y1="{yy:.1f}" x2="{x0+22}" y2="{yy:.1f}" stroke="{INK}" stroke-width="2"/>'
        s += T(x0 + 26, yy + 6, f'{cap*k//4}', 15, "700", INK, "start")
    s += T(x0 + w / 2, y0 + h + 26, lab or f'{cap} mL', 18, "700", BLUE)
    return svg._svg(x0 + w + 20, y0 + h + 34, s)


# ---------------------------------------------------------------- teacher wording (Tim, 24 Nov), checked
# Arabic key words with an English-letter transliteration (key words only, never sentences). From wordbank.py where it has
# them; the customary units, "word form", "expanded form", "unit square" and "side length" are not in the word bank yet
# (flagged for Tim to check).
AR = {
    "place": "منزلة (manzila)", "value": "قيمة (qima)", "digit": "رقم (raqm)", "decimal": "عدد عشري ('adad 'ushri)",
    "tenths": "جزء من عشرة (juz' min 'ashara)", "hundredths": "جزء من مئة (juz' min mi'a)",
    "thousandths": "جزء من ألف (juz' min alf)", "multiply": "ضرب (darb)", "divide": "قسمة (qisma)",
    "fraction": "كسر (kasr)", "unit fraction": "كسر الوحدة (kasr al-wahda)", "product": "ناتج الضرب (natij ad-darb)",
    "factor": "عامل ('amil)", "area": "المساحة (al-misaha)", "length": "الطول (at-tul)", "width": "العرض (al-'ard)",
    "convert": "تحويل (tahwil)", "table": "جدول (jadwal)", "distance": "المسافة (al-masafa)", "mass": "الكتلة (al-kutla)",
    "capacity": "السعة (as-si'a)", "minutes": "دقيقة (daqiqa)", "hour": "ساعة (sa'a)", "total": "المجموع (al-majmu')",
    "change": "الباقي (al-baqi)", "numerator": "البسط (al-bast)", "denominator": "المقام (al-maqam)",
    "less than": "أصغر من (asghar min)", "greater than": "أكبر من (akbar min)", "equal": "يساوي (yusawi)",
    "compare": "مقارنة (muqarana)", "whole": "الكل (al-kull)", "equal parts": "أجزاء متساوية (ajza' mutasawiya)",
    "number line": "خط الأعداد (khatt al-a'dad)", "bar model": "نموذج الأشرطة (namudhaj al-ashrita)",
    "rectangle": "مستطيل (mustatil)", "square": "مربع (murabba')", "unit": "وحدة (wahda)", "cost": "التكلفة (at-taklifa)",
    "riyal": "ريال (riyal)", "dirham": "درهم (dirham)", "kilogram": "كيلوغرام (kilughram)", "liter": "لتر (litr)",
    "meter": "متر (mitr)", "add": "جمع (jam')", "subtract": "طرح (tarh)", "left": "الباقي (al-baqi)",
    "perimeter": "المحيط (al-muhit)", "angle": "زاوية (zawiya)", "check": "تحقق (tahaqquq)",
    # not in the word bank yet (flag for Tim)
    "inch": "بوصة (bawsa)", "foot": "قدم (qadam)", "yard": "ياردة (yarda)", "mile": "ميل (mil)", "pound": "رطل (ratl)",
    "ounce": "أونصة (unsa)", "word form": "الصيغة اللفظية (as-sigha al-lafziyya)",
    "expanded form": "الصيغة الموسعة (as-sigha al-muwassa'a)", "unit square": "مربع الوحدة (murabba' al-wahda)",
    "side length": "طول الضلع (tul ad-dil')",
}


def P(intro, point, steps, say, student, ell, tier2, watch, tools, ar=(), tell=None, **kw):
    """one problem's teacher wording, in the order the guide shows it: For the class (intro), Point, Do (steps), Say
    (say, student, tell), Watch for (error + Response line), ELL / Tier 2 (with Arabic key words), Tools."""
    if ar:
        ell = ell.rstrip(".") + ". Arabic: " + ", ".join(f"{w} {AR[w]}" for w in ar) + "."
    d = dict(intro=intro, point=point, steps=steps, say=say, student=student, ell=ell, tier2=tier2, watch=watch, tools=tools)
    if tell: d["tell"] = tell
    d.update(kw)
    return d


def check_notes(L, notes):
    """Tim's teacher wording rules, checked on every problem (raises on a miss)."""
    bad = []
    for sec, lst in notes.items():
        for i, d in enumerate(lst):
            w = f"{L['id']} {sec}[{i}]"
            if not d["intro"].startswith("In this problem we "): bad.append(f"{w}: intro must start 'In this problem we'")
            st = d["steps"]
            if not 2 <= len(st) <= 5: bad.append(f"{w}: {len(st)} steps (want 2 to 5)")
            for s in st:
                if len(s.split()) > 12: bad.append(f"{w}: step over 12 words: {s}")
            if "“" not in d["say"]: bad.append(f"{w}: say needs teacher words in curly quotes")
            if "“" not in d["student"]: bad.append(f"{w}: student needs a sentence frame in curly quotes")
            if "Response:" not in d["watch"]: bad.append(f"{w}: watch needs a Response line")
            if "Arabic:" not in d["ell"]: bad.append(f"{w}: ell needs an Arabic key word")
            if not 1 <= len(d["tools"]) <= 3: bad.append(f"{w}: {len(d['tools'])} tools (want 1 to 3)")
            if sec == "youdo" and not d.get("tell"): bad.append(f"{w}: You Do needs tell")
            if sec == "youdo" and "“" not in d.get("tell", ""): bad.append(f"{w}: tell needs curly quotes")
            for f, v in d.items():
                if isinstance(v, str) and "—" in v: bad.append(f"{w}: em dash in {f}")
    if bad:
        raise ValueError("teacher wording:\n" + "\n".join(bad))


def finish5(L, notes):
    check_notes(L, notes)
    return finish(L, notes)


def warm_note(strands, tier2):
    return _gd(intro="In this warm-up we practice 4 skills from before.",
               point="Review, not today's lesson. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder. Rotate: " + ", ".join(strands) + ".",
               steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
               say="“Start with box 1. Then try box 3.”", student="“My answer is ___.”",
               ell="Read each box aloud once. Point to the key word.", tier2=tier2,
               watch="Students who stop after box 1. Response: “Do box 2 next. Then try box 3.”")


def learn_note(words, point, say, student, tier2, watch, ar=()):
    ell = "Say each word. Students repeat. Point to the picture."
    if ar:
        ell += " Arabic: " + ", ".join(f"{w} {AR[w]}" for w in ar) + "."
    return _gd(intro=f"In this part we learn 3 words: {', '.join(words)}.", point=point,
               steps=["Say each word. Students repeat it.", "Point to the picture for each word.", "Read the rule together.",
                      "Say the stem: choral, partner, alone."],
               say=say, student=student, ell=ell, tier2=tier2, watch=watch)
