"""Shared helpers for year batch yb67 (G5 W33: formulae, recipes, substitution; G1 W34: four operations with mass,
measure in litres; G2 W34: measure capacity and volume in millilitres; G3 W34: tenths on a number line; G4 W34: add and
subtract decimals across 1, use known facts to add and subtract decimals within 1; G5 W34: solve 1-step equations).
Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb66 / yb65 note and sheet helpers and adds big, plain pictures: a dial scale with an object on it, flour
sacks with their mass, a bar model with units, an algebra balance (letter cubes and counters on 2 level pans), a recipe
card, ten frames of tenths, a hundred square shaded in 2 colors, a place value table (ones, tenths, hundredths) and a
decimal number line with labeled jumps of any size (bridging 1). Every picture uses svg._svg."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb66 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices,  # noqa: F401
                        raw_row, lettered_row, place, nc, W, T, INK, RED, YEL, GRN, BLU, tf_rows, vis, svgw, _lab, _wh,
                        FILL, GREY, GRIDC, BLUE_L, ORANGE, num, nline, xcubes, ebar, jug, jugw, L_lab, cq, MINUS, WATER)
from defs._yb65 import rtab  # noqa: F401
from defs._yb46 import beaker, dial2, labeled  # noqa: F401
from defs._yb38 import thing
from defs._g5_algebra import machine  # noqa: F401

PALE = "#fff8e1"
GREEN_L = "#cdeccb"


def _bx(x, y, w, h):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="white" stroke="#555" stroke-width="2.4"/>'


def flat(s):
    """turn every nested <svg x y width height viewBox> inside s into a <g transform> (the sheet sizes each <svg> it
    finds as its own picture, so a picture must be ONE svg)."""
    import re
    out, stack, pos, depth = [], [], 0, 0
    for m in re.finditer(r'<svg\b[^>]*>|</svg>', s):
        out.append(s[pos:m.start()])
        pos = m.end()
        tag = m.group(0)
        if tag == '</svg>':
            depth -= 1
            out.append(stack.pop())
            continue
        depth += 1
        if depth == 1:
            out.append(tag); stack.append('</svg>'); continue
        a = dict(re.findall(r'([\w-]+)="([^"]*)"', tag))
        x, y = float(a.get('x', 0)), float(a.get('y', 0))
        vb = [float(v) for v in a.get('viewBox', '0 0 1 1').split()]
        w, h = float(a.get('width', vb[2])), float(a.get('height', vb[3]))
        out.append(f'<g transform="translate({x:.1f},{y:.1f}) scale({w / vb[2]:.4f},{h / vb[3]:.4f}) translate({-vb[0]:g},{-vb[1]:g})">')
        stack.append('</g>')
    out.append(s[pos:])
    return ''.join(out)


def _g(s, x, y, k=1.0):
    """an svg's content as a <g> moved to (x, y) and scaled by k (no nested <svg>: the sheet sizes only the outer one)."""
    inner = s[s.index('>') + 1:s.rindex('</svg>')]
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({k:g})">{inner}</g>'


def hrow(pics, gap=50):
    """pictures side by side at their own size, bottoms lined up, as one flat svg."""
    H = max(_wh(p)[1] for p in pics)
    x, b = 0, ""
    for p in pics:
        w_, h_ = _wh(p)
        b += _g(p, x, H - h_)
        x += w_ + gap
    return flat(nc(svg._svg(round(x - gap), round(H), b)))


# ---------------------------------------------------------------- mass
def oscale(item, value, maxv=100, major=10, minor=5, unit="g", r=120, label_every=None, s=110, name=None, fs=26):
    """a dial kitchen scale with an object standing on its pan; red pointer at value (None = no pointer).
    name: a caption under the scale (e.g. "car")."""
    d = dial2(value, maxv=maxv, major=major, minor=minor, unit=unit, r=r, label_every=label_every)
    w_, h_ = _wh(d)
    top = s * 0.95
    b = _g(d, 0, top) + thing(item, w_ / 2, top + 6, s)
    Hd = top + h_
    if name:
        b += T(w_ / 2, Hd + fs + 4, name, fs + 4, fill=BLU)
        Hd += fs + 16
    return flat(nc(svg._svg(round(w_), round(Hd), b)))


def sack(label, x, y, w=120, h=140, col="#f3e2c0", fs=30):
    """a tied flour sack with its mass written on it."""
    return (f'<path d="M{x + w * .28:.1f},{y + h * .16:.1f} Q{x + w * .5:.1f},{y:.1f} {x + w * .72:.1f},{y + h * .16:.1f}" fill="none" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x + w * .22:.1f},{y + h * .18:.1f} L{x + w * .78:.1f},{y + h * .18:.1f} Q{x + w * 1.04:.1f},{y + h * .5:.1f} {x + w * .96:.1f},{y + h:.1f} '
            f'L{x + w * .04:.1f},{y + h:.1f} Q{x - w * .04:.1f},{y + h * .5:.1f} {x + w * .22:.1f},{y + h * .18:.1f} Z" fill="{col}" stroke="{INK}" stroke-width="3" data-cell="0"/>'
            f'<line x1="{x + w * .2:.1f}" y1="{y + h * .2:.1f}" x2="{x + w * .8:.1f}" y2="{y + h * .2:.1f}" stroke="#a0522d" stroke-width="5"/>'
            + T(x + w / 2, y + h * .66, label, fs))


def sacks(labels, w=120, h=140, gap=26, per=6, fs=30):
    """a row (or rows of `per`) of sacks, each with its label (e.g. "2 kg")."""
    b = ""
    for i, t in enumerate(labels):
        rr, cc = divmod(i, per)
        b += sack(t, 6 + cc * (w + gap), 6 + rr * (h + 20), w, h, fs=fs)
    cols = min(len(labels), per)
    rows_ = (len(labels) + per - 1) // per
    return nc(svg._svg(round(12 + cols * (w + gap) - gap), round(12 + rows_ * (h + 20) - 20), b))


def mbar(whole, parts, w=560, h=70, fs=32, unit="", fills=("#fde2c8", "#cfe6fa", GREEN_L)):
    """a bar model: the whole on top, the parts below (sized by value). whole / a part = a number (written with the
    unit), None = an empty box, "?" = a red ?. parts: list of numbers / None / "?"; sizes = values (unknown parts share
    what is left); a part may be a (value, size) pair to set its size."""
    def sz(p):
        return p[1] if isinstance(p, tuple) else (p if isinstance(p, (int, float)) else None)
    def val(p):
        return p[0] if isinstance(p, tuple) else p
    known = sum(sz(p) for p in parts if sz(p) is not None)
    tot = whole if isinstance(whole, (int, float)) else known * 1.6
    nunk = sum(1 for p in parts if sz(p) is None)
    rest = max(tot - known, tot * 0.25 * nunk) / nunk if nunk else 0
    full = known + rest * nunk
    lab = lambda v: f"{v:,g}{' ' + unit if unit else ''}"
    x0, y1, y2 = 6, 6, 6 + h + 10
    b = f'<rect x="{x0}" y="{y1}" width="{w}" height="{h}" fill="{PALE}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
    write = False
    if whole is None:
        b += _bx(x0 + w / 2 - 70, y1 + 10, 140, h - 20)
        write = True
    elif whole == "?":
        b += T(x0 + w / 2, y1 + h / 2 + fs * .36, "?", fs + 6, fill=RED)
    else:
        b += T(x0 + w / 2, y1 + h / 2 + fs * .36, lab(whole), fs)
    x = x0
    for i, p in enumerate(parts):
        v = sz(p) if sz(p) is not None else rest
        pw_ = w * v / full
        b += f'<rect x="{x:.1f}" y="{y2}" width="{pw_:.1f}" height="{h}" fill="{fills[i % len(fills)]}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        q = val(p)
        if q is None:
            bw = min(140, pw_ - 16)
            b += _bx(x + pw_ / 2 - bw / 2, y2 + 10, bw, h - 20)
            write = True
        elif q == "?":
            b += T(x + pw_ / 2, y2 + h / 2 + fs * .36, "?", fs + 6, fill=RED)
        else:
            t = lab(q)
            b += T(x + pw_ / 2, y2 + h / 2 + fs * .36, t, fs if pw_ > len(t) * fs * .62 else fs * .78)
        x += pw_
    return svgw(w + 12, y2 + h + 6, b, write)


# ---------------------------------------------------------------- algebra
def _pan_items(items, cx, base, s=56, r=20):
    """letter cubes ("x") and counters (an int n) side by side on a pan whose top is y = base."""
    toks = []
    for it in items:
        if isinstance(it, int):
            toks += ["o"] * it
        else:
            toks.append(it)
    cubes = [t for t in toks if t != "o"]
    ones = toks.count("o")
    per = 5
    w_c = len(cubes) * (s + 8)
    w_o = min(ones, per) * (2 * r + 4)
    tot = w_c + (12 if cubes and ones else 0) + w_o
    x = cx - tot / 2
    b = ""
    for t in cubes:
        b += (f'<rect x="{x:.1f}" y="{base - s - 2:.1f}" width="{s}" height="{s}" rx="4" fill="#4f8fcc" stroke="{INK}" stroke-width="2" data-cell="0"/>'
              + T(x + s / 2, base - s / 2 + 12, t, 34, fill="white"))
        x += s + 8
    if cubes and ones:
        x += 12
    for j in range(ones):
        rr, cc = divmod(j, per)
        b += f'<circle cx="{x + r + cc * (2 * r + 4):.1f}" cy="{base - r - 2 - rr * (2 * r + 3):.1f}" r="{r}" fill="{YEL}" stroke="{INK}" stroke-width="1.8" data-cell="0"/>'
    return b, max(s, ((ones + per - 1) // per) * (2 * r + 3))


def abal(left, right, W_=560, s=56, fs=34, caps=None):
    """a level algebra balance: left / right = lists of letter cubes ("x") and counters (int = that many counters).
    Both pans are level: both sides are worth the same. caps: (left text, right text) under the pans."""
    def width(items, r=20, per=5):             # the row _pan_items draws: cubes, a gap, up to 5 counters
        ones = sum(i for i in items if isinstance(i, int)); cubes = sum(1 for i in items if not isinstance(i, int))
        return cubes * (s + 8) + (12 if cubes and ones else 0) + min(ones, per) * (2 * r + 4)
    W_ = max(W_, 2 * max(width(left), width(right)) + 24)   # each pan's row stays inside the picture
    off = W_ / 4
    cx = W_ / 2
    lb, lh = _pan_items(left, cx - off, 0, s)
    rb, rh = _pan_items(right, cx + off, 0, s)
    top = max(lh, rh) + 16
    cy = top + 26
    pw = off - 24
    b = (f'<polygon points="{cx - 34},{cy + 96} {cx + 34},{cy + 96} {cx + 9},{cy} {cx - 9},{cy}" fill="#9aa3ad" stroke="{INK}" stroke-width="2" data-cell="0"/>'
         f'<line x1="{cx - off}" y1="{cy}" x2="{cx + off}" y2="{cy}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="{cx}" cy="{cy}" r="9" fill="{INK}" data-cell="0"/>')
    for x in (cx - off, cx + off):
        b += (f'<line x1="{x}" y1="{cy}" x2="{x}" y2="{cy + 12}" stroke="{INK}" stroke-width="3"/>'
              f'<path d="M{x - pw},{cy + 12} L{x + pw},{cy + 12} Q{x},{cy + 36} {x - pw},{cy + 12} Z" fill="#c9ccd1" stroke="{INK}" stroke-width="2" data-cell="0"/>')
    b += f'<g transform="translate(0,{cy + 12})">{lb}{rb}</g>'
    Hd = cy + 104
    if caps:
        b += T(cx - off, Hd + fs, caps[0], fs, fill=BLU) + T(cx + off, Hd + fs, caps[1], fs, fill=BLU)
        Hd += fs + 14
    return nc(svg._svg(round(W_), round(Hd), b))


def stable(heads, rows, cw=None, rh=64, fs=34, hfill="#dcebfa"):
    """a plain table (a substitution table, an input / output table): None = an empty box to write in."""
    n = len(heads)
    cws = cw or [max(130, max(len(str(r[c])) if r[c] is not None else 4 for r in [heads] + rows) * fs * 0.56 + 30) for c in range(n)]
    if isinstance(cws, (int, float)):
        cws = [cws] * n
    Wd = sum(cws) + 8
    b, write = "", False
    for r, cells in enumerate([heads] + rows):
        y = 4 + r * rh
        x = 4
        for c, t in enumerate(cells):
            b += f'<rect x="{x}" y="{y}" width="{cws[c]:.1f}" height="{rh}" fill="{hfill if r == 0 else "white"}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
            if t is None:
                b += _bx(x + 10, y + 8, cws[c] - 20, rh - 16)
                write = True
            else:
                b += _lab(x + cws[c] / 2, y + rh / 2, t, fs * (0.8 if r == 0 else 1), RED if str(t) == "?" else INK)
            x += cws[c]
    return svgw(Wd, rh * (len(rows) + 1) + 8, b, write)


def recipe(title, items, w=440, fs=30, lh=46):
    """a recipe card: a title (e.g. "Pancakes for 4 people") and one line per ingredient ("200 g flour")."""
    h = 70 + lh * len(items) + 14
    b = (f'<rect x="4" y="4" width="{w}" height="{h}" rx="14" fill="#fffdf4" stroke="{INK}" stroke-width="3" data-cell="0"/>'
         f'<rect x="4" y="4" width="{w}" height="58" rx="14" fill="#ffe3a3" stroke="{INK}" stroke-width="3" data-cell="0"/>'
         + T(4 + w / 2, 44, title, fs + 2))
    for i, it in enumerate(items):
        y = 62 + 14 + lh * i + lh * 0.62
        b += f'<circle cx="34" cy="{y - fs * 0.3:.1f}" r="6" fill="{ORANGE}" data-cell="0"/>' + T(52, y, it, fs, anchor="start")
    return nc(svg._svg(w + 8, h + 8, b))


# ---------------------------------------------------------------- decimals
def tframes(frames, cell=56, gap=30, r=None, lab="0.1", fs=17):
    """ten frames of tenths. frames = list of frames; a frame = list of (count, color) runs filling its 10 cells in
    order (2 rows of 5). Each counter is worth 0.1 (written on it)."""
    r = r or cell * 0.4
    b = ""
    for f, runs in enumerate(frames):
        x0 = 6 + f * (5 * cell + gap)
        b += f'<rect x="{x0}" y="6" width="{5 * cell}" height="{2 * cell}" fill="white" stroke="{INK}" stroke-width="3" data-cell="0"/>'
        for k in range(1, 5):
            b += f'<line x1="{x0 + k * cell}" y1="6" x2="{x0 + k * cell}" y2="{6 + 2 * cell}" stroke="{INK}" stroke-width="2"/>'
        b += f'<line x1="{x0}" y1="{6 + cell}" x2="{x0 + 5 * cell}" y2="{6 + cell}" stroke="{INK}" stroke-width="2"/>'
        i = 0
        for cnt, col in runs:
            for _ in range(cnt):
                rr, cc = divmod(i, 5)
                cx, cy = x0 + cc * cell + cell / 2, 6 + rr * cell + cell / 2
                b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{col}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
                if lab:
                    b += T(cx, cy + fs * 0.36, lab, fs, fill="white" if col in (RED, BLU) else INK)
                i += 1
    return nc(svg._svg(round(12 + len(frames) * (5 * cell + gap) - gap), round(12 + 2 * cell), b))


def hsq(runs, cell=26, gap=0, cross=0):
    """a hundred square (1 whole = 100 hundredths): runs = [(count, color)] shaded in order, down each column in turn
    (1 column = 1 tenth, as in the Decimal grid tool).
    cross: the last `cross` shaded squares get an X (taken away)."""
    b = ""
    tot = sum(c for c, _ in runs)
    i = 0
    for cnt, col in runs:
        for _ in range(cnt):
            cc, rr = divmod(i, 10)
            b += f'<rect x="{4 + cc * cell}" y="{4 + rr * cell}" width="{cell}" height="{cell}" fill="{col}" data-cell="0"/>'
            if cross and i >= tot - cross:
                x, y = 4 + cc * cell, 4 + rr * cell
                b += (f'<line x1="{x + 4}" y1="{y + 4}" x2="{x + cell - 4}" y2="{y + cell - 4}" stroke="{INK}" stroke-width="2.4"/>'
                      f'<line x1="{x + cell - 4}" y1="{y + 4}" x2="{x + 4}" y2="{y + cell - 4}" stroke="{INK}" stroke-width="2.4"/>')
            i += 1
    for k in range(11):
        sw = 3 if k in (0, 10) else (2.2 if k == 5 else 1.2)
        b += (f'<line x1="{4 + k * cell}" y1="4" x2="{4 + k * cell}" y2="{4 + 10 * cell}" stroke="{INK}" stroke-width="{sw}"/>'
              f'<line x1="4" y1="{4 + k * cell}" x2="{4 + 10 * cell}" y2="{4 + k * cell}" stroke="{INK}" stroke-width="{sw}"/>')
    return nc(svg._svg(8 + 10 * cell, 8 + 10 * cell, b))


PVC = {"Ones": _PVT["O"], "Tenths": _DECT["t"], "Hundredths": _DECT["h"]}


def pvtab(rows, heads=("Ones", "Tenths", "Hundredths"), sign=None, cw=150, rh=70, fs=44, line_after=None):
    """a place value table of digits, one number per row (a row = list of digits; None = an empty box; "" = blank).
    A decimal point is drawn between the Ones and Tenths columns on every row. sign: "+" or "−" in front of row 2;
    line_after: draw a thick answer line under that row index."""
    n = len(heads)
    x0 = 60 if sign else 8
    Wd = x0 + n * cw + 8
    b, write = "", False
    for c, h in enumerate(heads):
        x = x0 + c * cw
        b += f'<rect x="{x}" y="4" width="{cw}" height="{rh * 0.8:.1f}" fill="{PVC.get(h, "#dcebfa")}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        b += _lab(x + cw / 2, 4 + rh * 0.4, h, 26 if len(h) > 6 else 30)
    top = 4 + rh * 0.8
    for r, cells in enumerate(rows):
        y = top + r * rh
        for c, t in enumerate(cells):
            x = x0 + c * cw
            b += f'<rect x="{x}" y="{y:.1f}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
            if t is None:
                b += _bx(x + cw / 2 - 34, y + 8, 68, rh - 16)
                write = True
            elif t != "":
                b += _lab(x + cw / 2, y + rh / 2, t, fs)
        if heads[0] == "Ones" and n > 1:
            b += f'<circle cx="{x0 + cw}" cy="{y + rh - 14:.1f}" r="6" fill="{INK}" data-cell="0"/>'
        if sign and r == 1:
            b += _lab(x0 / 2 + 2, y + rh / 2, sign, fs)
    if line_after is not None:
        y = top + (line_after + 1) * rh
        b += f'<line x1="{x0 - 10}" y1="{y:.1f}" x2="{x0 + n * cw + 4}" y2="{y:.1f}" stroke="{INK}" stroke-width="6"/>'
    return svgw(Wd, top + len(rows) * rh + 8, b, write)


def hops(lo, hi, step, jumps=(), dp=1, w=680, fs=30, boxes=(), label_list=None, top=None, minor=None, mark=(), arrows=()):
    """a decimal number line from lo to hi with a mark every `step` and labeled jumps of any size:
    jumps = [(a, b, text)] a blue arc from a to b (b < a: a jump back) with its text above (None = an empty box).
    boxes: values whose number is an empty box. label_list: the only values to number (default: every mark).
    mark: values with a tall red mark (e.g. 1, the whole to bridge). arrows: [(value, text)] a red arrow down onto
    the value (text above it; None = an empty box above it)."""
    n = int(round((hi - lo) / step))
    x0, x1 = 34, w - 34
    unit = (x1 - x0) / (hi - lo)
    X = lambda v: x0 + (v - lo) * unit
    tall = max([min(70, abs(X(b_) - X(a)) * 0.55) for a, b_, _ in jumps] + [40 if arrows else 0])
    y = top or (int(tall) + fs + 40)
    b = (f'<line x1="{x0 - 22}" y1="{y}" x2="{x1 + 22}" y2="{y}" stroke="{INK}" stroke-width="3.4"/>'
         f'<polygon points="{x1 + 30},{y} {x1 + 16},{y - 8} {x1 + 16},{y + 8}" fill="{INK}"/>'
         f'<polygon points="{x0 - 30},{y} {x0 - 16},{y - 8} {x0 - 16},{y + 8}" fill="{INK}"/>')
    if minor:
        for i in range(int(round((hi - lo) / minor)) + 1):
            xv = X(lo + i * minor)
            b += f'<line x1="{xv:.1f}" y1="{y - 8}" x2="{xv:.1f}" y2="{y + 8}" stroke="{INK}" stroke-width="1.6"/>'
    write = False
    for i in range(n + 1):
        v = round(lo + i * step, 6)
        xv = X(v)
        b += f'<line x1="{xv:.1f}" y1="{y - 14}" x2="{xv:.1f}" y2="{y + 14}" stroke="{INK}" stroke-width="2.6"/>'
        if any(abs(v - q) < 1e-6 for q in boxes):
            bw = min(max(70, (len(num(v, dp)) + 1) * fs * 0.6), step * unit * 0.92)
            b += _bx(xv - bw / 2, y + 20, bw, fs * 1.5)
            write = True
        elif label_list is None or any(abs(v - q) < 1e-6 for q in label_list):
            t = num(v, dp) if not float(v).is_integer() else str(int(v))
            b += T(xv, y + 22 + fs, t, fs)
    for v in mark:
        xv = X(v)
        b += f'<line x1="{xv:.1f}" y1="{y - 24}" x2="{xv:.1f}" y2="{y + 24}" stroke="{RED}" stroke-width="4.4"/>'
    for v, t in arrows:
        xv = X(v)
        b += (f'<line x1="{xv:.1f}" y1="{y - 54}" x2="{xv:.1f}" y2="{y - 12}" stroke="{RED}" stroke-width="4"/>'
              f'<polygon points="{xv:.1f},{y - 6} {xv - 9:.1f},{y - 22} {xv + 9:.1f},{y - 22}" fill="{RED}"/>')
        if t is None:
            b += _bx(xv - 46, y - 58 - fs * 1.4, 92, fs * 1.3)
            write = True
        elif t:
            b += T(xv, y - 62, t, fs, fill=RED)
    for a, c, t in jumps:
        xa, xc = X(a), X(c)
        hgt = min(70, abs(xc - xa) * 0.55)
        b += (f'<path d="M{xa:.1f},{y - 6} Q{(xa + xc) / 2:.1f},{y - 6 - 2 * hgt:.1f} {xc:.1f},{y - 6}" fill="none" stroke="{BLU}" stroke-width="3.4"/>')
        d = 1 if c > a else -1
        b += f'<polygon points="{xc:.1f},{y - 5} {xc - 13 * d:.1f},{y - 15} {xc - 4 * d:.1f},{y - 20}" fill="{BLU}"/>'
        ty = y - 10 - hgt
        if t is None:
            b += _bx((xa + xc) / 2 - 46, ty - fs * 1.35, 92, fs * 1.3)
            write = True
        else:
            b += T((xa + xc) / 2, ty - 8, t, fs * 0.9, fill=BLU)
    return svgw(w, y + 22 + fs + 14, b, write)


def pwhole(whole, parts, r=58, fs=32):
    """a part-whole model: the whole circle on top, 2 parts below. None = an empty box in the circle."""
    cx = 3.2 * r
    pos = [(cx, r + 6), (r + 6, 3.4 * r), (2 * cx - r - 6, 3.4 * r)]
    b = ""
    for (x, y) in pos[1:]:
        b += f'<line x1="{cx}" y1="{r + 6}" x2="{x}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    write = False
    for (x, y), v in zip(pos, [whole] + list(parts)):
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{"#fff3c4" if (x, y) == pos[0] else "#e3effa"}" stroke="{INK}" stroke-width="3" data-cell="0"/>'
        if v is None:
            b += _bx(x - r * 0.7, y - r * 0.42, r * 1.4, r * 0.84)
            write = True
        else:
            b += _lab(x, y, v, fs)
    return svgw(2 * cx, 4.4 * r + 12, b, write)
