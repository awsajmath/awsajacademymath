"""Shared helpers for year batch yb46 (K W21: months of the year; G1 W21: compare lengths and heights, hours in a
day, minutes in an hour, measure in grams, measure in kilograms, measure in milliliters, tell time to the hour (the
"to" times); G2 W21: read time on a digital clock, tell the time to the minute). Not a lesson (the leading underscore
keeps it from auto-loading).
Re-exports the yb38 / yb23 / yb18 note and sheet helpers and adds big, plain pictures: analog clocks with large
numbers (hands, no hands to draw on, "past" and "to" halves, minute labels in 5s), digital clocks, month cards and
calendar pages, a 24-hour day bar, objects on a centimeter ruler, heights on one base line, balance scales with gram
or kilogram weights, dial scales and measuring beakers in milliliters. Every picture uses svg._svg."""
import math
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb38 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, pick, choices, TF, wq, Wm, nc, W,  # noqa: F401
                        labeled, calc, mc, tf_rows, T, balance, weights, weight, digital, dial2, glass, glasses, pics,
                        row, F, INK, RED, YEL, GRN, BLU, SHADE, group, towers)
from defs._cc_b3 import jug as _jug, _pencil

PAST_COL, TO_COL = "#dff0d8", "#fde9c4"
HOURC, MINC = INK, "#1f4e8c"


# ---------------------------------------------------------------- analog clocks
def clock(h=None, m=0, r=120, write=False, sides=False, fives=False, five_blanks=(), nums=True, label=None, fs_lab=30):
    """a big analog clock. h None = no hands (students draw them: write=True marks it as a picture to draw on).
    sides: shade the right half "past" (green) and the left half "to" (orange). fives: minute numbers 5 to 60 in blue
    outside the face; five_blanks: those minute numbers left as empty boxes to write in. label: text under the clock."""
    if not sides and not fives and not five_blanks and nums and label is None:   # the one shared clock (Tim, 4 Dec)
        from clock import clock_svg
        s = (clock_svg(h if h is not None else 12, m, size=max(200, 2 * r + 16), hands=h is not None).replace('px" height=', '" height=', 1).replace('px" role=', '" role=', 1))
        return W(s) if write else nc(s)
    out_r = r + (34 if fives else 0)
    c = out_r + 8
    b = ""
    if sides:
        b += (f'<path d="M{c},{c-r} A{r},{r} 0 0 1 {c},{c+r} Z" fill="{PAST_COL}" data-cell="0"/>'
              f'<path d="M{c},{c-r} A{r},{r} 0 0 0 {c},{c+r} Z" fill="{TO_COL}" data-cell="0"/>'
              + T(c + r * 0.45, c + r * 0.12, "past", r * 0.15, fill="#2c6e2c")
              + T(c - r * 0.45, c + r * 0.12, "to", r * 0.15, fill="#9a5a00"))
    b += f'<circle cx="{c}" cy="{c}" r="{r}" fill="{"none" if sides else "white"}" stroke="{INK}" stroke-width="4" data-cell="0"/>'
    if sides:
        b += f'<line x1="{c}" y1="{c-r}" x2="{c}" y2="{c+r}" stroke="#666" stroke-width="2" stroke-dasharray="6 5"/>'
    for i in range(60):
        a = math.radians(i * 6)
        lng = i % 5 == 0
        r1 = r - (13 if lng else 6)
        b += (f'<line x1="{c + r1 * math.sin(a):.1f}" y1="{c - r1 * math.cos(a):.1f}" x2="{c + (r - 2) * math.sin(a):.1f}" '
              f'y2="{c - (r - 2) * math.cos(a):.1f}" stroke="{INK}" stroke-width="{3 if lng else 1.4}"/>')
    fs = r * 0.2
    if nums:
        for n in range(1, 13):
            a = math.radians(n * 30)
            rr = r * 0.7
            b += T(c + rr * math.sin(a), c - rr * math.cos(a) + fs * 0.36, n, fs)
    if fives:
        f2 = r * 0.15
        for n in range(1, 13):
            a = math.radians(n * 30)
            rr = r + 20
            x, y = c + rr * math.sin(a), c - rr * math.cos(a)
            if n * 5 in five_blanks:
                bw, bh = f2 * 2.1, f2 * 1.5
                b += f'<rect x="{x-bw/2:.1f}" y="{y-bh/2:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="4" fill="white" stroke="{MINC}" stroke-width="2"/>'
            else:
                b += T(x, y + f2 * 0.36, n * 5, f2, fill=MINC)
    if h is not None:
        am = math.radians(m * 6)
        ah = math.radians((h % 12) * 30 + m * 0.5)
        b += (f'<line x1="{c}" y1="{c}" x2="{c + r * .5 * math.sin(ah):.1f}" y2="{c - r * .5 * math.cos(ah):.1f}" stroke="{HOURC}" '
              f'stroke-width="{r*0.075:.1f}" stroke-linecap="round"/>'
              f'<line x1="{c}" y1="{c}" x2="{c + r * .82 * math.sin(am):.1f}" y2="{c - r * .82 * math.cos(am):.1f}" stroke="{MINC}" '
              f'stroke-width="{r*0.045:.1f}" stroke-linecap="round"/>')
    b += f'<circle cx="{c}" cy="{c}" r="{r*0.06:.1f}" fill="{INK}" data-cell="0"/>'
    H = 2 * c
    if label:
        b += T(c, H + fs_lab, label, fs_lab)
        H += fs_lab + 12
    s = svg._svg(2 * c, H, svg.lift_numbers(b))
    return W(s) if write else nc(s)


def dclock(txt, w=260, h=120, fs=64):
    """a digital clock: a dark frame, a light screen and big black digits ("3:10"). txt None = an empty screen."""
    b = (f'<rect x="4" y="4" width="{w}" height="{h}" rx="18" fill="#3b4a5a" stroke="{INK}" stroke-width="3" data-cell="0"/>'
         f'<rect x="{4+w*0.07:.1f}" y="{4+h*0.14:.1f}" width="{w*0.86:.1f}" height="{h*0.72:.1f}" rx="8" fill="#eef7e8" data-cell="0"/>')
    if txt:
        b += T(4 + w / 2, 4 + h / 2 + fs * 0.36, txt, fs, fill="#111")
    return nc(svg._svg(w + 8, h + 8, b))


def clock_pair(h, m, txt=None, r=100):
    """an analog clock and its digital clock side by side."""
    return nc(svg.side_by_side(clock(h, m, r=r), dclock(txt if txt is not None else f"{h}:{m:02d}"), gap=40))


def clocks(times, r=90, gap=30):
    """analog clocks in a row with a letter under each: times = [(h, m), ...]."""
    return labeled([clock(h, m, r=r) for h, m in times], gap=gap)


# ---------------------------------------------------------------- months and calendars
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November",
          "December"]
DAYS3 = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]


def month_cards(items, w=190, h=66, gap=14, per=3, fs=30, nums=False):
    """month name cards in rows of `per` ('' = an empty card to write in). nums: the month's number on the card."""
    b = ""
    for i, t in enumerate(items):
        x, y = 4 + (i % per) * (w + gap), 4 + (i // per) * (h + gap)
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{"#fff8e1" if t else "white"}" stroke="{INK}" stroke-width="2.6"/>'
        if t:
            b += T(x + w / 2, y + h / 2 + fs * 0.36, t, fs)
            if nums:
                b += T(x + 18, y + 22, MONTHS.index(t) + 1, 16, fill="#777")
    n = min(len(items), per)
    rows = (len(items) + per - 1) // per
    s = svg._svg(8 + n * w + (n - 1) * gap, 8 + rows * h + (rows - 1) * gap, b)
    return W(s) if "" in items else nc(s)


def year_wheel(r=200, hi=None, blanks=()):
    """the 12 months round an oval in order (a year comes round again). hi: a month to color; blanks: empty boxes."""
    rx = r * 1.5
    cx, c = rx + 90, r + 34
    b = f'<ellipse cx="{cx}" cy="{c}" rx="{rx}" ry="{r}" fill="none" stroke="#bbb" stroke-width="3" stroke-dasharray="8 6"/>'
    b += T(cx, c - 6, "1 year", 34) + T(cx, c + 32, "12 months", 28, fill="#555")
    for i, mname in enumerate(MONTHS):
        a = math.radians(i * 30)
        x, y = cx + rx * math.sin(a), c - r * math.cos(a)
        bw, bh = 160, 46
        fill = "#fde9c4" if mname == hi else "white"
        b += f'<rect x="{x-bw/2:.1f}" y="{y-bh/2:.1f}" width="{bw}" height="{bh}" rx="10" fill="{fill}" stroke="{INK}" stroke-width="2.4"/>'
        if mname not in blanks:
            b += T(x, y + 9, mname, 25)
    s = svg._svg(2 * cx, 2 * c, b)
    return W(s) if blanks else nc(s)


def calendar(month, first, ndays, mark=(), cw=62, ch=50, fs=24, blank=()):
    """one calendar page: the month name, 7 day columns (Sunday first, as in Qatar), dates 1 to ndays. first = the
    column of the 1st (0 = Sunday). mark: dates circled in red. blank: dates left as empty squares."""
    W_ = 7 * cw
    b = (f'<rect x="4" y="4" width="{W_}" height="54" fill="#d6ecd0" stroke="{INK}" stroke-width="2.4"/>'
         + T(4 + W_ / 2, 42, month, 32))
    y0 = 58
    for j, d in enumerate(DAYS3):
        b += f'<rect x="{4+j*cw}" y="{y0}" width="{cw}" height="36" fill="#f3f3f3" stroke="{INK}" stroke-width="1.6"/>'
        b += T(4 + j * cw + cw / 2, y0 + 26, d, 19)
    y1 = y0 + 36
    rows = (first + ndays + 6) // 7
    for k in range(rows * 7):
        x, y = 4 + (k % 7) * cw, y1 + (k // 7) * ch
        b += f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="white" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
        d = k - first + 1
        if 1 <= d <= ndays and d not in blank:
            b += T(x + cw / 2, y + ch / 2 + fs * 0.36, d, fs)
            if d in mark:
                b += f'<circle cx="{x+cw/2}" cy="{y+ch/2}" r="{ch*0.42:.1f}" fill="none" stroke="{RED}" stroke-width="3.4"/>'
    return nc(svg._svg(W_ + 8, y1 + rows * ch + 6, b))


# ---------------------------------------------------------------- a day of 24 hours
def day_bar(parts, w=560, h=70, fs=24, whole="1 day = 24 hours"):
    """a bar for one day cut into parts: parts = [(hours, label, color), ...] (hours add to 24, or leave a "?" part)."""
    tot = sum(p[0] for p in parts)
    b = (f'<rect x="4" y="4" width="{w}" height="{h*0.8:.1f}" fill="#fff8e1" stroke="{INK}" stroke-width="2.4"/>'
         + T(4 + w / 2, 4 + h * 0.4 + fs * 0.36, whole, fs))
    x, y = 4, 4 + h * 0.8 + 10
    for hrs, lab, col in parts:
        pw = w * hrs / tot
        b += f'<rect x="{x:.1f}" y="{y:.1f}" width="{pw:.1f}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="2.4"/>'
        if lab == "?":
            b += T(x + pw / 2, y + h / 2 + fs * 0.4, "?", fs * 1.1)
        else:
            b += T(x + pw / 2, y + h * 0.42, lab, fs * 0.8)
            b += T(x + pw / 2, y + h * 0.42 + fs, f"{hrs} hours", fs * 0.8)
        x += pw
    return nc(svg._svg(w + 8, y + h + 6, b))


def min_bar(parts, w=520, h=64, fs=26, whole="?"):
    """a bar model in minutes: the whole on top, the parts below sized by value. parts = [(value, text), ...]."""
    tot = sum(p[0] for p in parts)
    b = (f'<rect x="4" y="4" width="{w}" height="{h}" fill="#fff8e1" stroke="{INK}" stroke-width="2.4"/>'
         + T(4 + w / 2, 4 + h / 2 + fs * 0.36, whole, fs))
    x, y = 4, 4 + h + 10
    for v, t in parts:
        pw = w * v / tot
        b += f'<rect x="{x:.1f}" y="{y}" width="{pw:.1f}" height="{h}" fill="#d6ecd0" stroke="{INK}" stroke-width="2.4"/>'
        b += T(x + pw / 2, y + h / 2 + fs * 0.36, t, fs)
        x += pw
    return nc(svg._svg(w + 8, y + h + 6, b))


# ---------------------------------------------------------------- length: centimeter rulers
COLS = {"pencil": "#f2c300", "ribbon": "#d62828", "crayon": "#2f6fd1", "straw": "#3f9b3a", "key": "#9aa3ad", "worm": "#e7a46b"}


def _object(kind, x1, x2, y, h):
    if kind in ("pencil", "crayon"):
        return _pencil(x1, x2, y, h=h, fill=COLS[kind])
    if kind == "worm":
        return f'<rect x="{x1:.1f}" y="{y:.1f}" width="{x2-x1:.1f}" height="{h}" rx="{h/2}" fill="{COLS[kind]}" stroke="{INK}" stroke-width="2.4"/>'
    return f'<rect x="{x1:.1f}" y="{y:.1f}" width="{x2-x1:.1f}" height="{h}" rx="4" fill="{COLS.get(kind, "#c8a2d6")}" stroke="{INK}" stroke-width="2.4"/>'


def ruler_cm(kind, cm, n=None, u=36, h=30, label=None, fs=22):
    """one object lying on a centimeter ruler, its left end at 0 (dashed line from its right end down to the ruler).
    n: the ruler length in cm (default cm + 2). label: a letter or name on the left."""
    n = n or cm + 2
    lx = 60 if label else 14
    y = 8
    b = ""
    if label:
        b += T(26, y + h / 2 + 10, label, 30)
    b += _object(kind, lx, lx + cm * u, y, h)
    b += f'<line x1="{lx+cm*u}" y1="{y+h}" x2="{lx+cm*u}" y2="{y+h+18}" stroke="{RED}" stroke-width="2.4" stroke-dasharray="5 4"/>'
    ry = y + h + 18
    b += f'<rect x="{lx-10}" y="{ry}" width="{n*u+54}" height="64" rx="4" fill="#fdf3c8" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    for i in range(n + 1):
        x = lx + i * u
        b += f'<line x1="{x}" y1="{ry}" x2="{x}" y2="{ry+24}" stroke="{INK}" stroke-width="2.2"/>'
        b += T(x, ry + 24 + fs, i, fs)
        if i < n:
            b += f'<line x1="{x+u/2}" y1="{ry}" x2="{x+u/2}" y2="{ry+12}" stroke="{INK}" stroke-width="1.2"/>'
    b += T(lx + n * u + 26, ry + 40, "cm", 18, fill="#555")
    return nc(svg._svg(lx + n * u + 54, ry + 70, b))


def rulers(items, n=None, u=36, h=30, fs=22):
    """two or three objects lined up at 0 above ONE centimeter ruler (dashed lines down from their ends), labeled A, B, C."""
    n = n or max(c for _, c in items) + 1
    lx = 60
    b = ""
    y = 8
    for i, (k, c) in enumerate(items):
        b += T(26, y + h / 2 + 10, "ABC"[i], 30)
        b += _object(k, lx, lx + c * u, y, h)
        y += h + 12
    ry = y + 14
    for k, c in items:
        b += f'<line x1="{lx+c*u}" y1="8" x2="{lx+c*u}" y2="{ry}" stroke="{RED}" stroke-width="2" stroke-dasharray="5 4"/>'
    b += f'<line x1="{lx}" y1="4" x2="{lx}" y2="{ry}" stroke="{INK}" stroke-width="2" stroke-dasharray="5 4"/>'
    b += f'<rect x="{lx-10}" y="{ry}" width="{n*u+54}" height="64" rx="4" fill="#fdf3c8" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    for i in range(n + 1):
        x = lx + i * u
        b += f'<line x1="{x}" y1="{ry}" x2="{x}" y2="{ry+24}" stroke="{INK}" stroke-width="2.2"/>'
        b += T(x, ry + 24 + fs, i, fs)
        if i < n:
            b += f'<line x1="{x+u/2}" y1="{ry}" x2="{x+u/2}" y2="{ry+12}" stroke="{INK}" stroke-width="1.2"/>'
    b += T(lx + n * u + 26, ry + 40, "cm", 18, fill="#555")
    return nc(svg._svg(lx + n * u + 54, ry + 70, b))


def strips(items, u=30, h=40, fs=26, unit="cm"):
    """plain colored strips (to compare lengths) with their lengths written on them, lined up on the left."""
    b = f'<line x1="70" y1="0" x2="70" y2="{len(items)*(h+18)+6}" stroke="{INK}" stroke-width="3"/>'
    for i, (lab, v, col) in enumerate(items):
        y = 6 + i * (h + 18)
        b += T(30, y + h / 2 + 10, lab, 30)
        b += f'<rect x="70" y="{y}" width="{v*u}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        b += T(70 + v * u / 2, y + h / 2 + fs * 0.36, f"{v} {unit}", fs, fill="white" if col in (RED, BLU, GRN) else INK)
    wmax = max(v for _, v, _ in items) * u
    return nc(svg._svg(80 + wmax, len(items) * (h + 18) + 6, b))


def _tall(kind, x, base, hh, w):
    """an object standing on base, hh tall, about w wide, centered on x."""
    if kind == "tower":
        s = w * 0.7
        n = max(1, round(hh / s))
        return "".join(f'<rect x="{x-s/2:.1f}" y="{base-(j+1)*hh/n:.1f}" width="{s:.1f}" height="{hh/n:.1f}" fill="{GRN if j % 2 else YEL}" stroke="{INK}" stroke-width="2"/>' for j in range(n))
    if kind == "plant":
        pot = min(60, hh * 0.3)
        return (f'<polygon points="{x-w*0.35:.1f},{base-pot:.1f} {x+w*0.35:.1f},{base-pot:.1f} {x+w*0.25:.1f},{base} {x-w*0.25:.1f},{base}" fill="#c96f3b" stroke="{INK}" stroke-width="2.2"/>'
                f'<line x1="{x}" y1="{base-pot}" x2="{x}" y2="{base-hh+14:.1f}" stroke="{GRN}" stroke-width="6"/>'
                f'<ellipse cx="{x-16}" cy="{base-pot-(hh-pot)*0.4:.1f}" rx="18" ry="9" fill="{GRN}"/>'
                f'<ellipse cx="{x+16}" cy="{base-pot-(hh-pot)*0.65:.1f}" rx="18" ry="9" fill="{GRN}"/>'
                f'<circle cx="{x}" cy="{base-hh+14:.1f}" r="14" fill="{RED}" stroke="{INK}" stroke-width="2"/>')
    if kind == "bottle":
        nw = w * 0.3
        return (f'<path d="M{x-nw/2:.1f},{base-hh:.1f} L{x-nw/2:.1f},{base-hh*0.8:.1f} Q{x-w/2:.1f},{base-hh*0.72:.1f} {x-w/2:.1f},{base-hh*0.6:.1f} '
                f'L{x-w/2:.1f},{base} L{x+w/2:.1f},{base} L{x+w/2:.1f},{base-hh*0.6:.1f} Q{x+w/2:.1f},{base-hh*0.72:.1f} {x+nw/2:.1f},{base-hh*0.8:.1f} '
                f'L{x+nw/2:.1f},{base-hh:.1f} Z" fill="#cfe8f7" stroke="{INK}" stroke-width="2.6"/>')
    if kind == "tree":
        return (f'<rect x="{x-w*0.1:.1f}" y="{base-hh*0.35:.1f}" width="{w*0.2:.1f}" height="{hh*0.35:.1f}" fill="#8a5a2b" stroke="{INK}" stroke-width="2"/>'
                f'<ellipse cx="{x}" cy="{base-hh*0.65:.1f}" rx="{w/2:.1f}" ry="{hh*0.35:.1f}" fill="{GRN}" stroke="{INK}" stroke-width="2"/>')
    if kind == "door":
        return (f'<rect x="{x-w/2:.1f}" y="{base-hh:.1f}" width="{w}" height="{hh}" fill="#b07a4a" stroke="{INK}" stroke-width="2.6"/>'
                f'<circle cx="{x+w*0.3:.1f}" cy="{base-hh*0.48:.1f}" r="5" fill="{INK}"/>')
    if kind == "building":
        b = f'<rect x="{x-w/2:.1f}" y="{base-hh:.1f}" width="{w}" height="{hh}" fill="#c9d3de" stroke="{INK}" stroke-width="2.6"/>'
        for r_ in range(int(hh // 40)):
            for c_ in (-1, 1):
                b += f'<rect x="{x+c_*w*0.22-9:.1f}" y="{base-hh+12+r_*40:.1f}" width="18" height="18" fill="#8cc8f0" stroke="{INK}" stroke-width="1.4"/>'
        return b
    return f'<rect x="{x-w/2:.1f}" y="{base-hh:.1f}" width="{w}" height="{hh}" fill="#c8a2d6" stroke="{INK}" stroke-width="2.4"/>'


def heights(items, H=220, w=90, gap=50, fs=26, letters=True):
    """objects standing on one base line, drawn to scale; items = [(kind, value, label_text)], label_text written
    above each (e.g. "30 cm", or "?" / None)."""
    vmax = max(v for _, v, _ in items)
    top = fs + 16
    base = top + H
    b = f'<line x1="0" y1="{base}" x2="{len(items)*(w+gap)-gap+20}" y2="{base}" stroke="{INK}" stroke-width="3"/>'
    for i, (k, v, lab) in enumerate(items):
        x = 10 + w / 2 + i * (w + gap)
        hh = H * v / vmax
        b += _tall(k, x, base, hh, w)
        if lab:
            b += T(x, base - hh - 10, lab, fs)
        if letters:
            b += T(x, base + fs + 10, "ABCD"[i], fs + 2)
    return nc(svg._svg(len(items) * (w + gap) - gap + 20, base + (fs + 18 if letters else 8), b))


# ---------------------------------------------------------------- mass: weights on a balance
def _wt(x, by, txt, s):
    """one weight standing on the line by (bigger s = bigger weight), its mass written on it."""
    w, h = 52 * s, 40 * s
    return (f'<path d="M{x-w*0.15:.1f},{by-h:.1f} Q{x:.1f},{by-h-12*s:.1f} {x+w*0.15:.1f},{by-h:.1f}" fill="none" stroke="{INK}" stroke-width="3"/>'
            f'<polygon points="{x-w*0.32:.1f},{by-h:.1f} {x+w*0.32:.1f},{by-h:.1f} {x+w/2:.1f},{by} {x-w/2:.1f},{by}" fill="#4a4f57" stroke="{INK}" stroke-width="2" data-cell="0"/>'
            + T(x, by - h * 0.28, txt, 17 * s, fill="white"))


def wbal(item, wts, tip="level", s=110, W_=400, item_s=None):
    """a balance: an object on the left pan, labeled weights on the right pan (wts = ["10 g", "2 g", ...]).
    Big object and big weights so the labels read on a sheet."""
    from defs._yb38 import thing
    d = {"left": 16, "right": -16, "level": 0}[tip]
    n = len(wts)
    ws = 1.7 if n <= 2 else 1.4 if n <= 3 else 1.15
    rows_ = (n + 2) // 3
    top = max((item_s or s * 1.25), rows_ * 46 * ws) + 20
    cx, cy = W_ / 2, top + 20
    off = W_ / 2 - s
    lx, ly, rx, ry = cx - off, cy + d, cx + off, cy - d
    b = (f'<polygon points="{cx-30},{cy+80} {cx+30},{cy+80} {cx+8},{cy} {cx-8},{cy}" fill="#9aa3ad" stroke="{INK}" stroke-width="2" data-cell="0"/>'
         f'<line x1="{lx}" y1="{ly}" x2="{rx}" y2="{ry}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="{cx}" cy="{cy}" r="9" fill="{INK}" data-cell="0"/>')
    pw = s * 0.95
    for x, y in ((lx, ly), (rx, ry)):
        b += (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+10}" stroke="{INK}" stroke-width="3"/>'
              f'<path d="M{x-pw},{y+10} L{x+pw},{y+10} Q{x},{y+32} {x-pw},{y+10} Z" fill="#c9ccd1" stroke="{INK}" stroke-width="2"/>')
    b += thing(item, lx, ly + 10, item_s or s * 1.25)
    for i, t in enumerate(wts):
        col, rw = i % 3, i // 3
        nn = min(n - rw * 3, 3)
        x = rx + (col - (nn - 1) / 2) * 58 * ws
        b += _wt(x, ry + 10 - rw * 46 * ws, t, ws)
    return nc(svg._svg(W_, cy + 84, b))


def beaker(value, maxv=100, major=10, minor=10, label_every=20, h=230, w=230, write=False, unit="mL", fs=32):
    """a wide measuring beaker: lines every `minor` mL (long lines every `major`), numbers every `label_every` on the
    left, water up to value (None or 0 = empty). write: students draw the level."""
    x0, y0 = 80, 16
    bot = y0 + h
    sh = h - 24
    b = ""
    if value:
        lv = bot - sh * value / maxv
        b += f'<rect x="{x0}" y="{lv:.1f}" width="{w}" height="{bot-lv:.1f}" fill="#9fd0f2" data-cell="0"/>'
        b += f'<line x1="{x0}" y1="{lv:.1f}" x2="{x0+w}" y2="{lv:.1f}" stroke="#2f7fc0" stroke-width="3"/>'
    b += f'<path d="M{x0-10},{y0-8} L{x0},{y0+4} L{x0},{bot} L{x0+w},{bot} L{x0+w},{y0}" fill="none" stroke="{INK}" stroke-width="4"/>'
    n = int(round(maxv / minor))
    for i in range(1, n + 1):
        v = i * minor
        y = bot - sh * v / maxv
        lg = abs(v / major - round(v / major)) < 1e-9
        b += f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + (44 if lg else 24)}" y2="{y:.1f}" stroke="{INK}" stroke-width="{3 if lg else 2}"/>'
        if abs(v / label_every - round(v / label_every)) < 1e-9:
            b += T(x0 - 10, y + fs * 0.36, f"{v:g}", fs, anchor="end")
    b += T(x0 - 10, bot + fs * 0.36, "0", fs, anchor="end")
    b += T(x0 + w - 12, bot - 14, unit, 26, fill="#555", anchor="end")
    s = svg._svg(x0 + w + 12, bot + 10, b)
    return W(s) if write else nc(s)


def beakers(vals, gap=30, **k):
    return labeled([beaker(v, **k) for v in vals], gap=gap)


def week_row(month, first_date, mark=None, cw=96, fs=34):
    """one week of a calendar (Sunday to Saturday): the month name on top, the day names, then 7 dates from first_date
    (the Sunday). mark: the date circled in red. Wide and short, so it stays big on a sheet."""
    W_ = 7 * cw
    b = (f'<rect x="4" y="4" width="{W_}" height="50" fill="#d6ecd0" stroke="{INK}" stroke-width="2.4"/>' + T(4 + W_ / 2, 41, month, 32))
    for j, d in enumerate(DAYS3):
        x = 4 + j * cw
        b += f'<rect x="{x}" y="54" width="{cw}" height="44" fill="#f3f3f3" stroke="{INK}" stroke-width="1.8"/>' + T(x + cw / 2, 86, d, 26)
        b += f'<rect x="{x}" y="98" width="{cw}" height="70" fill="white" stroke="{INK}" stroke-width="1.8" data-cell="0"/>'
        n = first_date + j
        b += T(x + cw / 2, 133 + fs * 0.36, n, fs)
        if n == mark:
            b += f'<circle cx="{x+cw/2}" cy="133" r="29" fill="none" stroke="{RED}" stroke-width="4"/>'
    return nc(svg._svg(W_ + 8, 172, b))
