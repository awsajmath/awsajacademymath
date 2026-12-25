"""Shared helpers for year batch yb77 (K W01 count objects from a larger group; G2 W01 represent numbers to 100;
G4 W02 10/100/1,000/10,000/100,000 more or less, compare and order to 100,000, number line to 1,000,000, break apart to
1,000,000; G5 W02 add and subtract integers, compare and order any integers, number line to 10,000,000, round any
integer). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb66 note and sheet helpers and adds big, plain pictures: a place value chart with any columns (digits or
counters, one column highlighted), a number line with any start, end and number of intervals (labels, red arrows,
answer boxes), mixed-color cube rows and object groups to circle from. Every picture uses svg._svg."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb66 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices,  # noqa: F401
                        nc, W, T, INK, RED, YEL, GRN, BLU, vis, svgw, _wh, place)
from defs._yb01 import group  # noqa: F401
from defs._yb40 import tf1, cubes_row, rods, labeled  # noqa: F401

F = 'font-family="Andika, sans-serif"'
HFILL = "#dcebfa"
HOT = "#fff1a8"
CC = {"M": "#c9b6ea", "HTh": "#f6c7d6", "TTh": "#bfe3c4", "Th": "#e3d7f3", "H": "#d6ecd0", "T": "#fdeebd", "O": "#f8cfca"}
CR = dict(_PV)
VAL = {"M": "1,000,000", "HTh": "100,000", "TTh": "10,000", "Th": "1,000", "H": "100", "T": "10", "O": "1"}
COLS6 = ("HTh", "TTh", "Th", "H", "T", "O")
COLS7 = ("M", "HTh", "TTh", "Th", "H", "T", "O")
COLS5 = ("TTh", "Th", "H", "T", "O")


def _t(x, y, s, fs=30, color=INK, weight="700", anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs:.0f}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def fmt(n):
    return f"{n:,}"


def digits_for(n, cols):
    """the digit string of n right-aligned in len(cols) columns ('' = empty column)."""
    s = str(n)
    pad = len(cols) - len(s)
    return [""] * pad + list(s)


# ---------------------------------------------------------------- place value charts
def pvchart(rows, cols=COLS6, cw=96, rh=74, fs=44, hot=None, blank=(), labels=None, lw=0, write=False):
    """a place value chart. rows: numbers (int) or lists of digit strings (None = an empty box to write in).
    hot: a column name to highlight in yellow (the column that changes or decides). blank: (row, col) cells left empty
    for students (a white box). labels: a name at the left of each row (e.g. "A")."""
    lw = lw or (70 if labels else 0)
    n = len(cols)
    Wd, Hd = lw + n * cw + 8, rh * (len(rows) + 1) + 8
    b = ""
    for c, name in enumerate(cols):
        x = lw + 4 + c * cw
        b += f'<rect x="{x}" y="4" width="{cw}" height="{rh}" fill="{CC.get(name, HFILL)}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        b += _t(x + cw / 2, 4 + rh / 2 + fs * 0.3, name, fs * 0.72)
    for r, row in enumerate(rows):
        y = 4 + rh * (r + 1)
        ds = digits_for(row, cols) if isinstance(row, int) else row
        if labels:
            b += _t(lw / 2, y + rh / 2 + fs * 0.34, labels[r], fs * 0.85, BLU)
        for c, d in enumerate(ds):
            x = lw + 4 + c * cw
            fill = HOT if hot == cols[c] else "white"
            empty = d is None or (r, c) in blank
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="2.4" data-cell="{1 if empty else 0}"/>'
            if not empty and d != "":
                b += _t(x + cw / 2, y + rh / 2 + fs * 0.35, d, fs)
    out = svg._svg(Wd, Hd, b)
    return W(out) if write or blank or any(isinstance(r, list) and None in r for r in rows) else nc(out)


def pvcount(n, cols=COLS6, r=15, gap=5, cw=None, rh=None, hot=None, add=None, take=None, per=5):
    """place value counters in a chart: one counter per unit of each digit (counters arranged in columns of 3 x 3 + 1).
    add: a column name where 1 extra counter is drawn with a green ring (the counter added).
    take: a column name where 1 counter is crossed out (the counter taken away)."""
    ds = digits_for(n, cols)
    d = 2 * r + gap
    most = max((int(x) if x else 0) + (1 if add == c else 0) for x, c in zip(ds, cols))
    cw = cw or per * d + 16
    rh = rh or max(1, -(-most // per)) * d + 14
    hh = 46
    Wd, Hd = len(cols) * cw + 8, hh + rh + 8
    b = ""
    for c, name in enumerate(cols):
        x = 4 + c * cw
        b += f'<rect x="{x}" y="4" width="{cw}" height="{hh}" fill="{CC.get(name, HFILL)}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        b += _t(x + cw / 2, 4 + hh / 2 + 10, name, 28)
        fill = HOT if hot == name else "white"
        b += f'<rect x="{x}" y="{4 + hh}" width="{cw}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        k = int(ds[c]) if ds[c] else 0
        extra = 1 if add == name else 0
        lab = VAL[name]
        # picture fixes (G4): the value fills the counter ("1,000" was too small to read); it still fits inside
        fsz = r * min(0.95, 1.62 / (0.55 * len(lab)))
        for i in range(k + extra):
            rr, cc = divmod(i, per)
            cx = x + 8 + r + cc * d + (cw - 16 - per * d) / 2 + gap / 2
            cy = 4 + hh + 8 + r + rr * d
            ring = GRN if i >= k else CR[name]
            sw = 4 if i >= k else 2.2
            b += (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{CC[name]}" stroke="{ring}" stroke-width="{sw}" data-cell="0"/>'
                  + _t(cx, cy + fsz * 0.36, lab, fsz))
            if i >= k:      # picture fixes (G4): the added counter carries a green "+" badge, so the chart shows n + 1 counter
                bx, by_, br = cx + r * 0.78, cy - r * 0.78, max(9, r * 0.42)
                b += (f'<circle cx="{bx:.1f}" cy="{by_:.1f}" r="{br:.1f}" fill="{GRN}" stroke="white" stroke-width="2"/>'
                      f'<path d="M{bx - br * 0.55:.1f},{by_:.1f} H{bx + br * 0.55:.1f} M{bx:.1f},{by_ - br * 0.55:.1f} V{by_ + br * 0.55:.1f}" '
                      f'stroke="white" stroke-width="{max(2.5, br * 0.28):.1f}" stroke-linecap="round"/>')
            if take == name and i == k - 1:
                b += (f'<line x1="{cx - r}" y1="{cy - r}" x2="{cx + r}" y2="{cy + r}" stroke="{RED}" stroke-width="4"/>'
                      f'<line x1="{cx - r}" y1="{cy + r}" x2="{cx + r}" y2="{cy - r}" stroke="{RED}" stroke-width="4"/>')
    return nc(svg._svg(Wd, Hd, b))


# ---------------------------------------------------------------- number lines
def nl(lo, hi, n, labels="ends", arrows=(), boxes=(), w=700, fs=None, small=0, mid_ticks=False, arrow_labels=None, hl=None):
    """a number line from lo to hi with n equal intervals.
    labels: "ends" (only the ends), "all" (every mark), or a set of mark indexes to label.
    arrows: values to point at with a red arrow from above (an arrow at a value between marks is fine).
    arrow_labels: letters over the arrows (e.g. "A"). boxes: mark indexes with an empty answer box under them.
    small: small tick marks inside each interval (e.g. 1 = one midpoint check). hl: (i, j) shade intervals i..j in blue."""
    fs = fs or (24 if max(len(fmt(lo)), len(fmt(hi))) > 7 else 27)
    mg = max(60, max(len(fmt(int(lo))), len(fmt(int(hi)))) * fs * 0.3 + 12)
    x0, x1 = mg, w - mg
    y = 86
    step = (hi - lo) / n
    pos = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    b = ""
    if hl:
        i, j = hl
        b += f'<rect x="{pos(lo + i * step):.1f}" y="{y - 14}" width="{pos(lo + (j + 1) * step) - pos(lo + i * step):.1f}" height="28" fill="#bfe0f5" data-cell="0"/>'
    b += (f'<line x1="{x0 - 30}" y1="{y}" x2="{x1 + 30}" y2="{y}" stroke="{INK}" stroke-width="3.2"/>'
          f'<polygon points="{x0 - 40},{y} {x0 - 26},{y - 8} {x0 - 26},{y + 8}" fill="{INK}"/>'
          f'<polygon points="{x1 + 40},{y} {x1 + 26},{y - 8} {x1 + 26},{y + 8}" fill="{INK}"/>')
    write = False
    placed, rows2 = [], [False]
    for i in range(n + 1):
        x = pos(lo + i * step)
        b += f'<line x1="{x:.1f}" y1="{y - 16}" x2="{x:.1f}" y2="{y + 16}" stroke="{INK}" stroke-width="3"/>'
        if i < n and small:
            for k in range(1, small + 1):
                xs = x + (pos(lo + (i + 1) * step) - x) * k / (small + 1)
                b += f'<line x1="{xs:.1f}" y1="{y - 9}" x2="{xs:.1f}" y2="{y + 9}" stroke="{INK}" stroke-width="2"/>'
        lab = labels == "all" or (labels == "ends" and i in (0, n)) or (isinstance(labels, (set, list, tuple)) and i in labels)
        if i in boxes:
            bw = max(fs * 0.62 * len(fmt(int(hi))) + 16, 90)
            xb = min(max(x, bw / 2 + 4), w - bw / 2 - 4)
            # row 0 under the line; drop to row 1 when it would touch an end label or the box before it
            lw_ = lambda v: fs * 0.62 * len(fmt(int(v))) / 2 + 6
            hit_end = (0 not in boxes and xb - bw / 2 < x0 + lw_(lo)) or (n not in boxes and xb + bw / 2 > x1 - lw_(hi))
            hit_prev = bool(placed) and placed[-1][1] == 0 and xb - bw / 2 < placed[-1][0] + 4
            row = 1 if hit_end or hit_prev else 0
            yb = y + 24 + row * (fs + 30)
            if row:
                b += f'<line x1="{x:.1f}" y1="{y + 18}" x2="{xb:.1f}" y2="{yb}" stroke="#888" stroke-width="1.6" stroke-dasharray="4 3"/>'
                rows2[0] = True
            placed.append((xb + bw / 2, row))
            b += f'<rect x="{xb - bw / 2:.1f}" y="{yb}" width="{bw:.1f}" height="{fs + 20}" rx="5" fill="white" stroke="#555" stroke-width="2.2" data-cell="1"/>'
            write = True
        elif lab:
            v = lo + i * step
            b += _t(x, y + 26 + fs, fmt(int(round(v))), fs)
    for k, v in enumerate(arrows):
        x = pos(v)
        b += (f'<line x1="{x:.1f}" y1="{y - 64 if arrow_labels else y - 56}" x2="{x:.1f}" y2="{y - 24}" stroke="{RED}" stroke-width="4"/>'
              f'<polygon points="{x:.1f},{y - 18} {x - 9:.1f},{y - 32} {x + 9:.1f},{y - 32}" fill="{RED}"/>')
        if arrow_labels:
            b += _t(x, y - 68, arrow_labels[k], 26, RED)
    out = svg._svg(w, y + fs + 52 + (fs + 30 if rows2[0] else 0), b)
    return W(out) if write else nc(out)


# ---------------------------------------------------------------- K pictures
def mixcubes(cols, s=62):
    """a row of cubes in the given colors (count only one color)."""
    return cubes_row(cols, s=s, gap=6)


def ten_mix(n1, c1, n2, c2, cell=60):
    """a ten frame: n1 counters of color c1 then n2 counters of color c2."""
    return nc(tf1(n1, cell=cell, col=c1, col2=c2, n2=n2))


# ---------------------------------------------------------------- G2 pictures
def beads(n, r=13, gap=2, per=50):
    """a bead string of n beads in groups of 10 (red ten, blue ten, red ten ...), rows of `per`."""
    d = 2 * r + gap
    rows = (n + per - 1) // per
    wd = min(n, per) * d + (min(n, per) - 1) // 10 * 8 + 20
    b = ""
    for rr in range(rows):
        y = 10 + r + rr * (d + 18)
        k = min(per, n - rr * per)
        b += f'<line x1="4" y1="{y}" x2="{wd - 4}" y2="{y}" stroke="#555" stroke-width="2.4"/>'
        for i in range(k):
            j = rr * per + i
            x = 10 + r + i * d + (i // 10) * 8
            col = RED if (j // 10) % 2 == 0 else BLU
            b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    return nc(svg._svg(wd, rows * (d + 18) + 2, b))


def tens_rods(tens, ones, s=22, gap=12):
    """base 10: ten rods standing up, then loose ones cubes (a ten looks 10 times as long as a one)."""
    return rods(tens, ones, s=s)


def ld(tens, ones, h=110, gap=34, r=9):
    """lines and dots: a line for each ten, a dot for each one."""
    b = ""
    for i in range(tens):
        x = 12 + i * gap
        b += f'<line x1="{x}" y1="8" x2="{x}" y2="{8 + h}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    x0 = 12 + tens * gap + (14 if tens else 0)
    for i in range(ones):
        c, rr = divmod(i, 5)
        b += f'<circle cx="{x0 + c * 28}" cy="{8 + h - 10 - rr * 24}" r="{r}" fill="{INK}" data-cell="0"/>'
    wd = x0 + ((ones + 4) // 5) * 28 + 6 if ones else x0
    return nc(svg._svg(max(wd, 60), h + 16, b))


def drawbox(w=520, h=200, label=None):
    """an empty frame to draw in (lines and dots, base 10)."""
    b = f'<rect x="4" y="4" width="{w - 8}" height="{h - 8}" rx="12" fill="white" stroke="{INK}" stroke-width="2.4"/>'
    if label:
        b += _t(w / 2, 34, label, 24, "#777")
    return W(svg._svg(w, h, b))


def lettered(pics, gap=40, fs=34):
    """pictures in a row, each with a letter (A, B, C) above it."""
    import re
    dims = [_wh(p) for p in pics]
    H = max(h for _, h in dims) + fs + 14
    b, x = "", 4
    for i, (p, (w, h)) in enumerate(zip(pics, dims)):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p.strip())
        b += _t(x + w / 2, fs, "ABCD"[i], fs, BLU) + f'<g transform="translate({x:.1f},{fs + 12})">{inner}</g>'
        x += w + gap
    return nc(svg._svg(x - gap + 8, H, b))


def hrods(tens, ones, s=20, gap=8):
    """base 10 lying down: ten rods one under another, then the ones cubes in a row underneath (short and wide)."""
    ROD = "#f2c300"
    b = ""
    for t in range(tens):
        y = 4 + t * (s + gap)
        b += f'<rect x="4" y="{y}" width="{10 * s}" height="{s}" fill="{ROD}" stroke="{INK}" stroke-width="1.8" data-cell="0"/>'
        b += "".join(f'<line x1="{4 + i * s}" y1="{y}" x2="{4 + i * s}" y2="{y + s}" stroke="#8a6d00" stroke-width="1"/>' for i in range(1, 10))
    y = 4 + tens * (s + gap) + (6 if tens else 0)
    for i in range(ones):
        b += f'<rect x="{4 + i * (s + 6)}" y="{y}" width="{s}" height="{s}" fill="#e04a3a" stroke="{INK}" stroke-width="1.8" data-cell="0"/>'
    return nc(svg._svg(10 * s + 8, y + (s + 4 if ones else 0), b))


# ---------------------------------------------------------------- title guard
# The site title "10 / 100 / 1,000 / 10,000 / 100,000 more or less" is a list of powers of 10, not fractions, but the
# shared fraction stacker turns "10 / 100" into a stacked fraction on the sheet title. Leave exactly this title alone
# (reported to the lead; remove once render_html.stack_fracs skips it).
POW10_TITLE = "10 / 100 / 1,000 / 10,000 / 100,000 more or less"


def _guard_title():
    import sys
    rh = sys.modules.get("render_html")
    f = getattr(rh, "stack_fracs", None)
    if f is None or getattr(f, "_yb77", False):
        return
    def _stack(html, _o=f):
        if not html or POW10_TITLE not in html:
            return _o(html)
        key = "\x00YB77TITLE\x00"
        return _o(html.replace(POW10_TITLE, key)).replace(key, POW10_TITLE)
    _stack._yb77 = True
    rh.stack_fracs = _stack


class _GuardHook:
    """render_html is still loading when the defs load (it imports lessons), so apply the guard as soon as the sheet
    builder (render_sheet2) or the checker is imported, when render_html is complete."""
    def find_spec(self, name, path=None, target=None):
        _guard_title()
        return None


import sys as _sys  # noqa: E402
if not any(type(h).__name__ == "_GuardHook" for h in _sys.meta_path):
    _sys.meta_path.insert(0, _GuardHook())
_guard_title()


def wb(n=8, sm=False):
    """an answer box wide enough for an answer of n characters (e.g. 7 for "260,000")."""
    return f'<span class="box{" sm" if sm else ""}" data-aw="{n}"></span>'


def pw(whole, parts, bw=150, bh=64, gap=18, fs=30):
    """a part-whole model for big numbers: the whole in a wide box on top, the parts in boxes below, joined by lines.
    None = an empty box to write in. Numbers are written with commas."""
    n = len(parts)
    Wd = n * bw + (n - 1) * gap + 8
    ww = max(bw * 1.4, 200)
    b = ""
    wx, wy = Wd / 2, 4
    py = wy + bh + 60
    for i in range(n):
        px = 4 + i * (bw + gap) + bw / 2
        b += f'<line x1="{wx}" y1="{wy + bh}" x2="{px}" y2="{py}" stroke="{INK}" stroke-width="2.4"/>'
    def box(cx, y, w, v, fill):
        out = f'<rect x="{cx - w / 2:.1f}" y="{y}" width="{w:.1f}" height="{bh}" rx="10" fill="{fill}" stroke="{INK}" stroke-width="2.4" data-cell="{1 if v is None else 0}"/>'
        if v is not None:
            out += _t(cx, y + bh / 2 + fs * 0.36, fmt(v) if isinstance(v, int) else v, fs)
        return out
    b += box(wx, wy, ww, whole, "#fff8e1")
    for i, p in enumerate(parts):
        b += box(4 + i * (bw + gap) + bw / 2, py, bw, p, "white")
    out = svg._svg(Wd, py + bh + 6, b)
    return W(out) if whole is None or None in parts else nc(out)


def colcalc(a, b, op="+", cols=COLS6, ans=None, cw=80, rh=64, fs=40):
    """a column calculation set out in a place value chart: a over b with the sign at the left, then an answer row
    (empty boxes to write in, or the answer). The ones line up under the ones."""
    last = digits_for(ans, cols) if ans is not None else [None] * len(cols)
    if ans is None:
        n = len(str(max(a, b) if op != "+" else a + b))
        last = [""] * (len(cols) - n) + [None] * n
    return pvchart([a, b, last], cols=cols, labels=["", op, "="], cw=cw, rh=rh, fs=fs)


def slots(n=4, w=96, h=76, gap=46, labels=("1st", "2nd", "3rd", "4th", "5th")):
    """n empty answer boxes in a row (for letters or short answers), a small label under each; scales to fit its cell."""
    b = ""
    for i in range(n):
        x = 4 + i * (w + gap)
        b += f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="6" fill="white" stroke="#555" stroke-width="2.4" data-cell="1"/>'
        b += _t(x + w / 2, h + 34, labels[i], 24, "#666", "400")
        if i < n - 1:
            b += _t(x + w + gap / 2, h - 4, ",", 40)
    return W(svg._svg(8 + n * w + (n - 1) * gap, h + 44, b))


def order_pic(items, cw=None, ch=80, gap=18, fs=38):
    """number cards labeled A, B, C, D in a row on top, and 1st to 4th answer boxes underneath (write the letters)."""
    n = len(items)
    cw = cw or max(len(str(t)) for t in items) * fs * 0.6 + 70
    Wd = n * cw + (n - 1) * gap + 8
    b = ""
    for i, t in enumerate(items):
        x = 4 + i * (cw + gap)
        b += f'<rect x="{x:.1f}" y="4" width="{cw:.1f}" height="{ch}" rx="10" fill="#eef4fb" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
        b += _t(x + 26, 4 + ch / 2 + fs * 0.36, "ABCD"[i], fs, BLU)
        b += _t(x + 46 + (cw - 46) / 2, 4 + ch / 2 + fs * 0.36, t, fs)
    s = slots(n)
    sw, sh = _wh(s)
    import re
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s.strip())
    b += f'<g transform="translate({(Wd - sw) / 2:.1f},{ch + 30})">{inner}</g>'
    return W(svg._svg(max(Wd, sw), ch + 30 + sh, b))


def ans_table(labels, cols=1, lw=300, bw=260, rh=72, fs=32):
    """a table of answers to write: each cell has a label ("nearest 100") and an empty box, `cols` cells a row."""
    rows = -(-len(labels) // cols)
    cw = lw + bw + 20
    b = ""
    for i, t in enumerate(labels):
        r, c = divmod(i, cols)
        x, y = 4 + c * cw, 4 + r * rh
        b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="#f4f8fc" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
        b += _t(x + 14, y + rh / 2 + fs * 0.36, t, fs, INK, "700", "start")
        b += f'<rect x="{x + lw}" y="{y + 12}" width="{bw}" height="{rh - 24}" rx="5" fill="white" stroke="#555" stroke-width="2.2" data-cell="1"/>'
    return W(svg._svg(cols * cw + 8, rows * rh + 8, b))
