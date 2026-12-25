"""Shared helpers for year batch yb49 (G5 W21: customary measures, miles and kilometres, shapes - same area; K W22:
hours, minutes and seconds; G1 W22: compare mass, compare amounts of money; G2 W22: hours and minutes (start and end
times, durations), days and hours, minutes and seconds). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb47 / yb38 note and sheet helpers and adds big, plain pictures: a stopwatch with a digital face,
a time line with jumps (durations), a 60-seconds bar model, mile and kilometer bars, activity cards (seconds,
minutes, hours), conversion tables with write-in boxes. Every picture uses svg._svg."""
import math
import svg
from lessons import BOX, SBOX, money_svg  # noqa: F401
from defs._yb47 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, pick, choices, TF, wq, Wm, nc, W,  # noqa: F401
                        labeled, calc, mc, tf_rows, T, F, INK, RED, YEL, GRN, BLU, clock, dclock, weeks, svgw)
from defs._yb38 import balance  # noqa: F401
from defs._yb24 import finish  # noqa: F401
from defs._yb48 import dnl, table  # noqa: F401
from defs._yb42_area import gmap, blank  # noqa: F401

ORANGE = "#e07a1f"
SOFT = "#fdf0c8"
LBLUE = "#dcebfa"


def _bx(x, y, w, h):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="white" stroke="{INK}" stroke-width="2.4"/>'


# ---------------------------------------------------------------- time
def stopwatch(txt, units=None, r=118, fs=None):
    """a round stopwatch with a digital face showing txt ("03:41" = minutes:seconds, "02:15:07" = h:m:s);
    the unit letters (m s, or h m s) are written under the digits."""
    parts = txt.split(":")
    units = units or (["m", "s"] if len(parts) == 2 else ["h", "m", "s"])
    fs = fs or (54 if len(parts) == 2 else 40)
    r = r if len(parts) == 2 else max(r, 132)
    c, cy = r + 8, r + 40
    b = (f'<rect x="{c - 22}" y="6" width="44" height="22" rx="5" fill="#9aa3ad" stroke="{INK}" stroke-width="2.5" data-cell="0"/>'
         f'<rect x="{c - 10}" y="26" width="20" height="18" fill="#9aa3ad" stroke="{INK}" stroke-width="2.5" data-cell="0"/>'
         f'<circle cx="{c}" cy="{cy}" r="{r}" fill="#2f6fd1" stroke="{INK}" stroke-width="4" data-cell="0"/>'
         f'<circle cx="{c}" cy="{cy}" r="{r - 16}" fill="#e7ebef" stroke="{INK}" stroke-width="2.5" data-cell="0"/>')
    w = r * 1.68
    h = fs * 1.9
    b += f'<rect x="{c - w / 2:.1f}" y="{cy - h / 2 - 8:.1f}" width="{w:.1f}" height="{h:.1f}" rx="10" fill="white" stroke="{INK}" stroke-width="3" data-cell="0"/>'
    n = len(parts)
    seg = w / n
    for i, (p, u) in enumerate(zip(parts, units)):
        x = c - w / 2 + seg * (i + 0.5)
        b += T(x, cy + fs * 0.2 - 8, p, fs, fill=INK)
        b += T(x, cy + fs * 0.2 + fs * 0.62, u, round(fs * 0.48), fill=BLU)
        if i < n - 1:
            b += T(c - w / 2 + seg * (i + 1), cy + fs * 0.12 - 8, ":", fs)
    return W(nc(svg._svg(2 * c, cy + r + 8, b)))


def tline(points, jumps, w=600, fs=28, minw=120):
    """a time line for a duration. points = [(minutes from the start, label or None)] (None = a write-in box under the
    mark); jumps = one label per gap ("+ 25 min", or None = a write-in box above the arc). Gaps are drawn in proportion
    but never narrower than minw, so labels never touch."""
    mins = [p[0] for p in points]
    gaps = [b_ - a for a, b_ in zip(mins, mins[1:])]
    tot = sum(gaps) or 1
    x0, x1 = 64, w - 64
    span = x1 - x0
    ws = [max(g / tot * span, minw) for g in gaps]
    ws = [x * span / sum(ws) for x in ws]
    xs = [x0]
    for x in ws: xs.append(xs[-1] + x)
    y = 128
    b = f'<line x1="{x0 - 20}" y1="{y}" x2="{x1 + 20}" y2="{y}" stroke="{INK}" stroke-width="3.2"/>'
    for (m, lab), x in zip(points, xs):
        b += f'<line x1="{x:.1f}" y1="{y - 13}" x2="{x:.1f}" y2="{y + 13}" stroke="{INK}" stroke-width="3"/>'
        if lab is None:
            b += _bx(x - 56, y + 20, 112, fs * 1.6)
        else:
            b += T(x, y + 20 + fs, lab, fs)
    for (a, c_), lab in zip(zip(xs, xs[1:]), jumps):
        mid = (a + c_) / 2
        hh = min(78, (c_ - a) * 0.5 + 24)
        b += f'<path d="M{a + 4:.1f},{y - 6} Q{mid:.1f},{y - hh * 1.6:.1f} {c_ - 4:.1f},{y - 6}" fill="none" stroke="{ORANGE}" stroke-width="3.5"/>'
        b += f'<polygon points="{c_ - 3:.1f},{y - 5} {c_ - 16:.1f},{y - 14} {c_ - 5:.1f},{y - 20}" fill="{ORANGE}"/>'
        ty = y - hh * 0.8 - 14
        if lab is None:
            b += _bx(mid - 50, ty - fs * 1.05, 100, fs * 1.5)
        else:
            b += T(mid, ty, lab, fs - 2, fill=ORANGE)
    return W(svg._svg(w, y + 26 + fs * 1.7, b)) if any(p[1] is None for p in points) or None in jumps else svg._svg(w, y + 26 + fs * 1.7, b)


def bar60(parts, top=None, w=560, h=70, fs=30, unit="seconds"):
    """a bar model: blocks of 60 (1 minute each) and the extra seconds. parts = [60, 60, 17]; the last block is drawn
    in proportion and yellow. top = label over the whole bar (or None)."""
    tot = sum(parts)
    y0 = fs * 1.7 if top else 6
    b = ""
    if top:
        b += T(10 + w / 2, fs * 1.0, top, fs)
    x = 10
    for i, p in enumerate(parts):
        pw = max(w * p / tot, fs * 2.2)
        pw = pw if i < len(parts) - 1 else (10 + w - x)
        fill = "#e6d6f2" if p == 60 else "#fff3b0"
        b += f'<rect x="{x:.1f}" y="{y0:.1f}" width="{pw:.1f}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        b += T(x + pw / 2, y0 + h / 2 + fs * 0.36, p if p is not None else "?", fs, fill=INK if p is not None else RED)
        x += pw
    return svg._svg(w + 20, y0 + h + 8, b)


def dur_bars(rows, unit=60, w=540, fs=28, h=54):
    """2 or more labeled bars to compare durations: rows = [(name, minutes)] drawn to one scale."""
    mx = max(v for _, v in rows)
    lw = 120
    b = ""
    for i, (name, v) in enumerate(rows):
        y = 8 + i * (h + 18)
        bw = (w - lw) * v / mx
        b += T(lw - 12, y + h / 2 + fs * 0.36, name, fs, anchor="end")
        b += f'<rect x="{lw}" y="{y}" width="{bw:.1f}" height="{h}" fill="{["#cfe0f5", "#fde2c8", "#cfe8c8"][i % 3]}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    return svg._svg(w + 10, 8 + len(rows) * (h + 18), b)


# ---------------------------------------------------------------- K activity cards
def _act(kind, cx, cy, s):
    """a simple drawn activity picture centered on (cx, cy), about s wide."""
    k = s / 100
    if kind == "clap":       # two hands meeting
        return (f'<ellipse cx="{cx - 14 * k:.1f}" cy="{cy:.1f}" rx="{20 * k:.1f}" ry="{34 * k:.1f}" transform="rotate(-18 {cx - 14 * k:.1f} {cy:.1f})" fill="#f2c9a0" stroke="{INK}" stroke-width="2.5"/>'
                f'<ellipse cx="{cx + 14 * k:.1f}" cy="{cy:.1f}" rx="{20 * k:.1f}" ry="{34 * k:.1f}" transform="rotate(18 {cx + 14 * k:.1f} {cy:.1f})" fill="#f2c9a0" stroke="{INK}" stroke-width="2.5"/>'
                + "".join(f'<line x1="{cx + dx * k:.1f}" y1="{cy - 44 * k:.1f}" x2="{cx + dx * 1.5 * k:.1f}" y2="{cy - 58 * k:.1f}" stroke="{ORANGE}" stroke-width="3"/>' for dx in (-22, 0, 22)))
    if kind == "blink":      # an eye
        return (f'<path d="M{cx - 44 * k:.1f},{cy:.1f} Q{cx:.1f},{cy - 40 * k:.1f} {cx + 44 * k:.1f},{cy:.1f} Q{cx:.1f},{cy + 40 * k:.1f} {cx - 44 * k:.1f},{cy:.1f} Z" fill="white" stroke="{INK}" stroke-width="3"/>'
                f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{16 * k:.1f}" fill="#5b3a1e"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{7 * k:.1f}" fill="{INK}"/>')
    if kind == "sleep":      # a bed and a moon
        return (f'<rect x="{cx - 46 * k:.1f}" y="{cy:.1f}" width="{92 * k:.1f}" height="{22 * k:.1f}" fill="#9ecbe8" stroke="{INK}" stroke-width="2.5"/>'
                f'<rect x="{cx - 50 * k:.1f}" y="{cy - 22 * k:.1f}" width="{8 * k:.1f}" height="{58 * k:.1f}" fill="#b98a5e" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{cx + 42 * k:.1f}" y="{cy - 4 * k:.1f}" width="{8 * k:.1f}" height="{40 * k:.1f}" fill="#b98a5e" stroke="{INK}" stroke-width="2"/>'
                f'<ellipse cx="{cx - 28 * k:.1f}" cy="{cy - 6 * k:.1f}" rx="{14 * k:.1f}" ry="{9 * k:.1f}" fill="white" stroke="{INK}" stroke-width="2"/>'
                f'<circle cx="{cx + 22 * k:.1f}" cy="{cy - 36 * k:.1f}" r="{16 * k:.1f}" fill="#f4e9a8"/><circle cx="{cx + 30 * k:.1f}" cy="{cy - 40 * k:.1f}" r="{14 * k:.1f}" fill="white"/>')
    if kind == "school":     # a school building
        return (f'<polygon points="{cx - 50 * k:.1f},{cy - 8 * k:.1f} {cx:.1f},{cy - 46 * k:.1f} {cx + 50 * k:.1f},{cy - 8 * k:.1f}" fill="#d62828" stroke="{INK}" stroke-width="2.5"/>'
                f'<rect x="{cx - 44 * k:.1f}" y="{cy - 8 * k:.1f}" width="{88 * k:.1f}" height="{52 * k:.1f}" fill="#f6d28b" stroke="{INK}" stroke-width="2.5"/>'
                f'<rect x="{cx - 10 * k:.1f}" y="{cy + 14 * k:.1f}" width="{20 * k:.1f}" height="{30 * k:.1f}" fill="#8a5a2b" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{cx - 36 * k:.1f}" y="{cy + 2 * k:.1f}" width="{16 * k:.1f}" height="{14 * k:.1f}" fill="#9ecbe8" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{cx + 20 * k:.1f}" y="{cy + 2 * k:.1f}" width="{16 * k:.1f}" height="{14 * k:.1f}" fill="#9ecbe8" stroke="{INK}" stroke-width="2"/>')
    if kind == "teeth":      # a toothbrush
        return (f'<rect x="{cx - 46 * k:.1f}" y="{cy - 6 * k:.1f}" width="{70 * k:.1f}" height="{12 * k:.1f}" rx="6" fill="#2f6fd1" stroke="{INK}" stroke-width="2.5" transform="rotate(-20 {cx:.1f} {cy:.1f})"/>'
                f'<rect x="{cx + 20 * k:.1f}" y="{cy - 26 * k:.1f}" width="{28 * k:.1f}" height="{18 * k:.1f}" fill="white" stroke="{INK}" stroke-width="2.5" transform="rotate(-20 {cx:.1f} {cy:.1f})"/>')
    if kind == "eat":        # a plate with food
        return (f'<ellipse cx="{cx:.1f}" cy="{cy + 10 * k:.1f}" rx="{48 * k:.1f}" ry="{20 * k:.1f}" fill="white" stroke="{INK}" stroke-width="2.5"/>'
                f'<circle cx="{cx - 12 * k:.1f}" cy="{cy:.1f}" r="{14 * k:.1f}" fill="#d62828" stroke="{INK}" stroke-width="2"/>'
                f'<circle cx="{cx + 14 * k:.1f}" cy="{cy + 2 * k:.1f}" r="{12 * k:.1f}" fill="#3f9b3a" stroke="{INK}" stroke-width="2"/>')
    if kind == "write":      # a pencil writing a name
        return (f'<line x1="{cx - 44 * k:.1f}" y1="{cy + 26 * k:.1f}" x2="{cx + 20 * k:.1f}" y2="{cy + 26 * k:.1f}" stroke="{INK}" stroke-width="2"/>'
                f'<text x="{cx - 12 * k:.1f}" y="{cy + 20 * k:.1f}" {F} font-size="{30 * k:.0f}" font-weight="700" text-anchor="middle" fill="{BLU}">Ali</text>'
                f'<polygon points="{cx + 22 * k:.1f},{cy + 24 * k:.1f} {cx + 30 * k:.1f},{cy + 10 * k:.1f} {cx + 52 * k:.1f},{cy - 30 * k:.1f} {cx + 44 * k:.1f},{cy - 34 * k:.1f} {cx + 22 * k:.1f},{cy + 6 * k:.1f}" fill="#f2c300" stroke="{INK}" stroke-width="2"/>')
    if kind == "jump":       # a child jumping (stick figure)
        return (f'<circle cx="{cx:.1f}" cy="{cy - 34 * k:.1f}" r="{12 * k:.1f}" fill="#f2c9a0" stroke="{INK}" stroke-width="2.5"/>'
                f'<line x1="{cx:.1f}" y1="{cy - 22 * k:.1f}" x2="{cx:.1f}" y2="{cy + 10 * k:.1f}" stroke="{INK}" stroke-width="4"/>'
                f'<line x1="{cx:.1f}" y1="{cy - 14 * k:.1f}" x2="{cx - 24 * k:.1f}" y2="{cy - 34 * k:.1f}" stroke="{INK}" stroke-width="4"/>'
                f'<line x1="{cx:.1f}" y1="{cy - 14 * k:.1f}" x2="{cx + 24 * k:.1f}" y2="{cy - 34 * k:.1f}" stroke="{INK}" stroke-width="4"/>'
                f'<line x1="{cx:.1f}" y1="{cy + 10 * k:.1f}" x2="{cx - 18 * k:.1f}" y2="{cy + 34 * k:.1f}" stroke="{INK}" stroke-width="4"/>'
                f'<line x1="{cx:.1f}" y1="{cy + 10 * k:.1f}" x2="{cx + 18 * k:.1f}" y2="{cy + 34 * k:.1f}" stroke="{INK}" stroke-width="4"/>'
                f'<line x1="{cx - 40 * k:.1f}" y1="{cy + 44 * k:.1f}" x2="{cx + 40 * k:.1f}" y2="{cy + 44 * k:.1f}" stroke="#8d98a4" stroke-width="3"/>')
    raise KeyError(kind)


ACT_WORDS = {"clap": "clap 1 time", "blink": "blink", "sleep": "sleep at night", "school": "a school day",
             "teeth": "brush teeth", "eat": "eat lunch", "write": "write your name", "jump": "jump 1 time"}


def acts(kinds, s=150, gap=26, fs=24, words=True, per=4):
    """activity cards side by side (rows of `per`): a drawing in a rounded box and its words under it."""
    rows = [kinds[i:i + per] for i in range(0, len(kinds), per)]
    hh = s + (fs + 14 if words else 0)
    b = ""
    for ri, row in enumerate(rows):
        for i, k in enumerate(row):
            x, y = 4 + i * (s + gap), 4 + ri * (hh + gap)
            b += f'<rect x="{x}" y="{y}" width="{s}" height="{hh}" rx="14" fill="white" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
            b += _act(k, x + s / 2, y + s / 2 + 4, s * 0.8)
            if words:
                t = ACT_WORDS[k]
                b += T(x + s / 2, y + s + fs * 0.6, t, round(min(fs, s * 1.7 / len(t))))
    n = min(len(kinds), per)
    return nc(svg._svg(8 + n * s + (n - 1) * gap, 8 + len(rows) * hh + (len(rows) - 1) * gap, b))


def act(kind, s=190, fs=28):
    return acts([kind], s=s, fs=fs)


def unit_cards(words=("seconds", "minutes", "hours"), w=170, h=70, fs=30, gap=30):
    """the 3 time-unit word cards in a row (shortest to longest)."""
    b = ""
    cols = ["#fff3b0", "#cfe8c8", "#cfe0f5"]
    for i, t in enumerate(words):
        x = 4 + i * (w + gap)
        b += f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="10" fill="{cols[i % 3]}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        b += T(x + w / 2, 4 + h / 2 + fs * 0.36, t, fs)
    return nc(svg._svg(8 + len(words) * w + (len(words) - 1) * gap, h + 8, b))


def race(rows, fs=30, cw=(170, 190)):
    """a race results table: rows = [(name, "24 seconds")]."""
    return table(["Name", "Time"], [list(r) for r in rows], cw=list(cw), fs=fs, rh=58)


# ---------------------------------------------------------------- length / units
def mk_bars(miles=5, km=8, w=560, h=56, fs=24):
    """5 mile blocks over 8 kilometer blocks, the same total length: 1 mile is longer than 1 km."""
    b = ""
    for i in range(miles):
        x = 10 + w * i / miles
        b += f'<rect x="{x:.1f}" y="6" width="{w / miles:.1f}" height="{h}" fill="#e6d6f2" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        b += T(x + w / miles / 2, 6 + h / 2 + fs * 0.36, "1 mile", fs)
    for i in range(km):
        x = 10 + w * i / km
        b += f'<rect x="{x:.1f}" y="{12 + h}" width="{w / km:.1f}" height="{h}" fill="#fff3b0" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        b += T(x + w / km / 2, 12 + h * 1.5 + fs * 0.36, "1 km", fs)
    return svg._svg(w + 20, 2 * h + 20, b)


def ctable(head, rows, cw=None, rh=60, fs=30, hfill=LBLUE):
    """a conversion (ratio) table: head = [unit names]; a None cell is a write-in box; arrows "× 2" can be put in
    a third column by the caller as plain text."""
    nc_ = len(head)
    cw = cw or [190] * nc_
    Wd, Hd = sum(cw) + 8, rh * (len(rows) + 1) + 8
    b, y = "", 4
    for r, cells in enumerate([head] + rows):
        x = 4
        for c, t in enumerate(cells):
            b += f'<rect x="{x}" y="{y}" width="{cw[c]}" height="{rh}" fill="{hfill if r == 0 else "white"}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
            if t is None:
                b += _bx(x + cw[c] / 2 - 46, y + 8, 92, rh - 16)
            else:
                b += T(x + cw[c] / 2, y + rh / 2 + fs * 0.36, t, fs)
            x += cw[c]
        y += rh
    out = svg._svg(Wd, Hd, b)
    return W(out) if any(t is None for row in rows for t in row) else out


def facts_box(lines_, fs=28, w=520):
    """a yellow fact box: one fact per line."""
    lh = fs * 1.55
    h = len(lines_) * lh + 20
    b = f'<rect x="4" y="4" width="{w}" height="{h:.1f}" rx="12" fill="{SOFT}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    for i, t in enumerate(lines_):
        b += T(4 + w / 2, 14 + lh * (i + 0.72), t, fs)
    return nc(svg._svg(w + 8, h + 8, b))


def sign(num, unit="mph", r=70, fs=None):
    """a round speed-limit sign: a red ring, the number and the unit under it."""
    fs = fs or r * 0.8
    c = r + 6
    b = (f'<circle cx="{c}" cy="{c}" r="{r}" fill="white" stroke="{RED}" stroke-width="{r * 0.2:.0f}" data-cell="0"/>'
         + T(c, c + fs * 0.3, num, round(fs)) + T(c, c + r * 0.62, unit, round(fs * 0.3)))
    return nc(svg._svg(2 * c, 2 * c + 4, b))


def named(items, names, gap=40, fs=28):
    """pictures side by side, each with a word under it ("start", "finish")."""
    import re
    sizes = []
    for p in items:
        m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', p)
        sizes.append((float(m.group(1)), float(m.group(2))))
    H = max(h for _, h in sizes)
    b, x = "", 4
    for p, (w, h), nm in zip(items, sizes, names):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p.strip())
        b += f'<g transform="translate({x:.1f},{(H - h) / 2:.1f})">{inner}</g>'
        b += T(x + w / 2, H + fs + 8, nm, fs, fill=BLU)
        x += w + gap
    return nc(svg._svg(x - gap + 4, H + fs + 16, b))


def se_clocks(h1, m1, h2, m2, r=100):
    """a start clock and a finish clock, labeled."""
    return W(named([clock(h1, m1, r=r), clock(h2, m2, r=r)], ["start", "finish"]))


def se_digital(t1, t2, fs=48):
    """a start and a finish digital clock, labeled."""
    return named([dclock(t1, w=230, fs=fs), dclock(t2, w=230, fs=fs)], ["start", "finish"])


def dnl2(top, bottom, unit_top="miles", unit_bot="km", w=600, fs=30):
    """a double number line with the unit names in a column on the left (never on the line). None = a red "?"."""
    n = len(top)
    lw = fs * 0.6 * max(len(unit_top), len(unit_bot)) + 16
    x0, x1 = lw + 24, w - 30
    yt, yb = fs * 1.6, fs * 1.6 + 66
    b = (f'<line x1="{x0 - 14}" y1="{yt}" x2="{x1 + 14}" y2="{yt}" stroke="{INK}" stroke-width="3"/>'
         f'<line x1="{x0 - 14}" y1="{yb}" x2="{x1 + 14}" y2="{yb}" stroke="{INK}" stroke-width="3"/>')
    b += T(lw, yt + fs * 0.36, unit_top, fs, fill=BLU, anchor="end") + T(lw, yb + fs * 0.36, unit_bot, fs, fill=BLU, anchor="end")
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(n - 1, 1)
        for y in (yt, yb):
            b += f'<line x1="{x:.1f}" y1="{y - 11}" x2="{x:.1f}" y2="{y + 11}" stroke="{INK}" stroke-width="2.6"/>'
        tv, bv = top[i], bottom[i]
        b += T(x, yt - 16, "?" if tv is None else f"{tv:,g}" if not isinstance(tv, str) else tv, fs, fill=RED if tv is None else INK)
        b += T(x, yb + 16 + fs * 0.75, "?" if bv is None else f"{bv:,g}" if not isinstance(bv, str) else bv, fs, fill=RED if bv is None else INK)
    return W(svg._svg(w, yb + fs * 1.4, b))


def labmap(rows, top=None, left=None, cell=40, fs=28, fill="#9ecbe8"):
    """a shape on squared paper from a text map ('#' = a shaded 1 cm square, '.' = an empty square), with an
    optional length label over the top ("5 cm") and a height label at the left ("4 cm"), with arrows."""
    h, w = len(rows), max(len(r) for r in rows)
    ox = (fs * 0.62 * len(left) + 30) if left else 6
    oy = (fs + 24) if top else 6
    b = ""
    for i, r in enumerate(rows):
        for j, ch in enumerate(r):
            x, y = ox + j * cell, oy + i * cell
            b += (f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{fill if ch == "#" else "white"}" '
                  f'stroke="{INK if ch == "#" else "#b8b8b8"}" stroke-width="{2.2 if ch == "#" else 1.3}" data-cell="0"/>')
    if top:
        y = oy - 12
        b += (f'<line x1="{ox}" y1="{y}" x2="{ox + w * cell}" y2="{y}" stroke="{INK}" stroke-width="2"/>'
              f'<polygon points="{ox},{y} {ox + 10},{y - 5} {ox + 10},{y + 5}" fill="{INK}"/>'
              f'<polygon points="{ox + w * cell},{y} {ox + w * cell - 10},{y - 5} {ox + w * cell - 10},{y + 5}" fill="{INK}"/>'
              + T(ox + w * cell / 2, y - 8, top, fs))
    if left:
        x = ox - 12
        b += (f'<line x1="{x}" y1="{oy}" x2="{x}" y2="{oy + h * cell}" stroke="{INK}" stroke-width="2"/>'
              f'<polygon points="{x},{oy} {x - 5},{oy + 10} {x + 5},{oy + 10}" fill="{INK}"/>'
              f'<polygon points="{x},{oy + h * cell} {x - 5},{oy + h * cell - 10} {x + 5},{oy + h * cell - 10}" fill="{INK}"/>'
              + T(x - 8, oy + h * cell / 2 + fs * 0.36, left, fs, anchor="end"))
    return nc(svg._svg(ox + w * cell + 8, oy + h * cell + 8, b))


def maps_row(maps, cell=30, gap=36, fs=30):
    """several shapes on squared paper side by side, a letter under each (A, B, C, D), bottoms lined up."""
    pics = [labmap(m, cell=cell) for m in maps]
    return W(labeled(pics, gap=gap, fs=fs))
