"""Shared drawings and tool setups for builder b019: G2 W16 Calculate perimeter (WRM Y3 Spring Block 2 Step 12) and
G3 W16 subtraction and estimating (WRM Y4 Autumn Block 2 Steps 6 to 9). Not a lesson (name starts with _).
shape(): a 2D shape drawn to scale from its vertices, every side labelled outside the shape ("5 cm", or a write-in box
for a missing side), optional squared grid behind it and tick marks for equal sides.
pvsub(): one Th | H | T | O row of place value counters for subtraction, with the counters taken away crossed out and an
exchange shown (1 counter crossed out, 10 counters added in the next place).
jumps(): an open number line with labelled jumps (counting on / counting back)."""
import math
from svg import _svg
from defs._g3_place_value import _counter, HEAD, F, fmt, write

INK = "#222"
BLUE = "#1f6fd1"
GRID = "#9fd3ea"
RED = "#d12f2f"
FILLS = {"blue": "#cfe0f5", "green": "#d6ecc4", "yellow": "#fff0a8", "pink": "#f9d0dc", "purple": "#e2d6f1", "orange": "#ffdcb5"}


def shape(pts, labs, ppu=40, fill="blue", grid=False, fs=42, ticks=(), name=None, pad=None):
    """pts: vertices in units (x right, y down). labs: one label per side (side i joins pts[i] and pts[i+1]);
    None = no label, '?' = a write-in box, 'a' (any one letter) = an italic letter. ticks: sides that get a tick mark
    (equal sides). grid: a 1-unit squared grid behind the shape. name: a big letter in the middle."""
    n = len(pts)
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    pad = pad if pad is not None else fs * 3.3
    ox, oy = pad - min(xs) * ppu, fs * 1.8 - min(ys) * ppu
    P = [(ox + x * ppu, oy + y * ppu) for x, y in pts]
    W = (max(xs) - min(xs)) * ppu + 2 * pad
    H = (max(ys) - min(ys)) * ppu + fs * 3.6
    area2 = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n))
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in P)
    b = f'<polygon points="{poly}" fill="{FILLS.get(fill, fill)}" stroke="none"/>'
    if grid:
        x0, x1 = ox + math.floor(min(xs)) * ppu, ox + math.ceil(max(xs)) * ppu
        y0, y1 = oy + math.floor(min(ys)) * ppu, oy + math.ceil(max(ys)) * ppu
        x = x0
        while x <= x1 + .1:
            b += f'<line x1="{x:.1f}" y1="{y0:.1f}" x2="{x:.1f}" y2="{y1:.1f}" stroke="{GRID}" stroke-width="1.4"/>'
            x += ppu
        y = y0
        while y <= y1 + .1:
            b += f'<line x1="{x0:.1f}" y1="{y:.1f}" x2="{x1:.1f}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1.4"/>'
            y += ppu
    b += f'<polygon points="{poly}" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    wr = False
    for i in range(n):
        (ax, ay), (bx, by) = P[i], P[(i + 1) % n]
        dx, dy = bx - ax, by - ay
        ln = math.hypot(dx, dy)
        nx, ny = (dy / ln, -dx / ln) if area2 > 0 else (-dy / ln, dx / ln)
        mx, my = (ax + bx) / 2, (ay + by) / 2
        if i in ticks:
            tx, ty = -dy / ln * 0, 0
            b += (f'<line x1="{mx - nx * 9:.1f}" y1="{my - ny * 9:.1f}" x2="{mx + nx * 9:.1f}" y2="{my + ny * 9:.1f}" '
                  f'stroke="{INK}" stroke-width="3"/>')
        lab = labs[i] if i < len(labs) else None
        if lab is None:
            continue
        horiz = abs(ny) > 0.9
        vert = abs(nx) > 0.9
        if lab == "?":
            wr = True
            bw, bh = fs * 2.3, fs * 1.45
            d = (bh / 2 + 8) if horiz else (bw / 2 + 8) if vert else (bw / 2 + 10)
            cx, cy = mx + nx * d, my + ny * d
            b += (f'<rect x="{cx - bw / 2:.1f}" y="{cy - bh / 2:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="4" fill="white" '
                  f'stroke="{BLUE}" stroke-width="3"/>')
            continue
        style = ' font-style="italic"' if len(lab) == 1 and lab.isalpha() else ""
        if horiz:
            cy = my + ny * (fs * 0.55 + 8) + fs * 0.36
            b += f'<text x="{mx:.1f}" y="{cy:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle"{style}>{lab}</text>'
        elif vert:
            anc = "start" if nx > 0 else "end"
            b += (f'<text x="{mx + nx * 10:.1f}" y="{my + fs * 0.36:.1f}" {F} font-size="{fs}" font-weight="700" '
                  f'text-anchor="{anc}"{style}>{lab}</text>')
        else:
            d = fs * 1.6
            anc = "start" if nx > 0.3 else "end" if nx < -0.3 else "middle"
            b += (f'<text x="{mx + nx * d * 0.5:.1f}" y="{my + ny * d * 0.7 + fs * 0.36:.1f}" {F} font-size="{fs}" '
                  f'font-weight="700" text-anchor="{anc}"{style}>{lab}</text>')
    if name:
        cx, cy = sum(p[0] for p in P) / n, sum(p[1] for p in P) / n
        b += f'<text x="{cx:.1f}" y="{cy + fs * 0.4:.1f}" {F} font-size="{fs * 1.2:.0f}" font-weight="700" text-anchor="middle">{name}</text>'
    s = _svg(round(W), round(H), b)
    return write(s) if wr else s


def rect(w, h, top, side, ppu=40, all4=False, **kw):
    """a rectangle w by h units. top / side: labels for the top and left sides; all4: label all four sides."""
    pts = [(0, 0), (w, 0), (w, h), (0, h)]
    labs = [top, side if all4 else None, top if all4 else None, side]
    return shape(pts, labs, ppu=ppu, **kw)


def turned(w, h, deg, labs, ppu=40, **kw):
    """a rectangle w by h units turned by deg degrees."""
    a = math.radians(deg)
    c, s_ = math.cos(a), math.sin(a)
    pts = [(x * c - y * s_, x * s_ + y * c) for x, y in [(0, 0), (w, 0), (w, h), (0, h)]]
    return shape(pts, labs, ppu=ppu, **kw)


def kite(short, long_, ppu=40, labs=None, **kw):
    """a kite with two short sides and two long sides (to scale)."""
    hw = short * 0.8
    top = short * 0.6
    bot = top + math.sqrt(long_ ** 2 - hw ** 2)
    pts = [(0, 0), (hw, top), (0, bot), (-hw, top)]
    lb = labs or [f"{short} cm", f"{long_} cm", f"{long_} cm", f"{short} cm"]
    return shape(pts, lb, ppu=ppu, **kw)


# ---------------------------------------------------------------- G3: subtraction pictures
KINDS = ("th", "h", "t", "o")
LONG = ("Thousands", "Hundreds", "Tens", "Ones")


def pvsub(n, take, exch=(), cw=160, r=14, per=4, show_take=True):
    """one Th | H | T | O row: the number n in counters after the exchanges in `exch` (place indexes 1..3: one counter of
    place i-1 is crossed out with an arrow and 10 counters are added in place i, drawn in a lighter row), then the digits
    of `take` crossed out from each place. Below: the number to take away, as text."""
    d = [int(c) for c in f"{n:04d}"]
    t = [int(c) for c in f"{take:04d}"]
    have = d[:]
    for i in exch:
        have[i - 1] -= 1
        have[i] += 10
    hh, dd = 40, 2 * r + 6
    nr = max(1, max(-(-(have[c] + (1 if c + 1 in exch else 0)) // per) for c in range(4)))
    h = nr * dd + 18
    b = ""
    for c in range(4):
        x = 2 + c * cw
        b += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{HEAD[KINDS[c]]}" stroke="{INK}" stroke-width="1.8"/>'
              f'<text x="{x + cw / 2}" y="{2 + hh / 2 + 7}" {F} font-size="20" text-anchor="middle">{LONG[c]}</text>'
              f'<rect x="{x}" y="{2 + hh}" width="{cw}" height="{h}" fill="white" stroke="{INK}" stroke-width="1.8"/>')
        # counters: the ones kept from the number, then (if exchanged in) 10 new ones; one extra crossed counter when this
        # place gave one away
        gave = (c + 1) in exch
        items = ["x"] * (1 if gave else 0)
        base = d[c] - (1 if gave else 0)
        got = 10 if c in exch else 0
        items = ["k"] * base + (["n"] * got) + items
        ntake = t[c] if show_take else 0
        # cross out the last `ntake` of the kept/new counters (not the exchanged one)
        live = [j for j, k in enumerate(items) if k != "x"]
        gone = set(live[len(live) - ntake:]) if ntake else set()
        k = min(per, len(items))
        for j, kind in enumerate(items):
            cx = x + cw / 2 + ((j % per) - (k - 1) / 2) * dd
            cy = 2 + hh + 9 + r + (j // per) * dd
            b += _counter(round(cx, 1), round(cy, 1), r, KINDS[c])
            if kind == "n":
                b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r + 2}" fill="none" stroke="{BLUE}" stroke-width="2.6"/>'
            if kind == "x" or j in gone:
                col = BLUE if kind == "x" else INK
                b += (f'<line x1="{cx - r - 3:.1f}" y1="{cy + r + 3:.1f}" x2="{cx + r + 3:.1f}" y2="{cy - r - 3:.1f}" '
                      f'stroke="{col}" stroke-width="3.2"/>')
    for i in exch:
        xa = 2 + (i - 1) * cw + cw - 18
        xb = 2 + i * cw + 18
        y = 2 + hh + h - 8
        b += (f'<path d="M{xa} {y} Q{(xa + xb) / 2} {y + 26} {xb} {y}" fill="none" stroke="{BLUE}" stroke-width="3"/>'
              f'<path d="M{xb - 10} {y + 2} L{xb} {y} L{xb - 3} {y + 10}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    return _svg(4 * cw + 4, hh + h + 30, b)


def jumps(points, labels, W=600, fs=26, above=True, back=False, boxes=(), even=True):
    """an open number line. points: the values at the ends of the jumps (in order). labels: one per jump ('+ 2' / '− 1,000'),
    None = a write-in box. boxes: indexes of points whose number is a write-in box."""
    lo, hi = min(points), max(points)
    x0, x1 = 40, W - 40
    if even:
        order = sorted(set(points))
        X = lambda v: x0 + order.index(v) / max(1, len(order) - 1) * (x1 - x0)
    else:
        X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0) if hi > lo else (x0 + x1) / 2
    y = 120
    b = f'<line x1="{x0 - 26}" y1="{y}" x2="{x1 + 26}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    wr = False
    for i, v in enumerate(points):
        x = X(v)
        b += f'<line x1="{x:.1f}" y1="{y - 14}" x2="{x:.1f}" y2="{y + 14}" stroke="{INK}" stroke-width="3"/>'
        if i in boxes:
            wr = True
            b += f'<rect x="{x - 52:.1f}" y="{y + 22}" width="104" height="44" rx="4" fill="white" stroke="{BLUE}" stroke-width="3"/>'
        else:
            b += f'<text x="{x:.1f}" y="{y + 52}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{fmt(v)}</text>'
    for i, lab in enumerate(labels):
        a, c = X(points[i]), X(points[i + 1])
        b += f'<path d="M{a:.1f},{y - 14} Q{(a + c) / 2:.1f},{y - 90} {c:.1f},{y - 14}" fill="none" stroke="{RED}" stroke-width="3"/>'
        tip = c
        sgn = 1 if c > a else -1
        b += f'<path d="M{tip - sgn * 12:.1f},{y - 26} L{tip:.1f},{y - 14} L{tip - sgn * 2:.1f},{y - 30}" fill="none" stroke="{RED}" stroke-width="3"/>'
        if lab is None:
            wr = True
            b += f'<rect x="{(a + c) / 2 - 56:.1f}" y="8" width="112" height="44" rx="4" fill="white" stroke="{BLUE}" stroke-width="3"/>'
        else:
            b += f'<text x="{(a + c) / 2:.1f}" y="{40}" {F} font-size="{fs}" font-weight="700" fill="{RED}" text-anchor="middle">{lab}</text>'
    s = _svg(W, y + 72, b)
    return write(s) if wr else s


def round_nl(lo, hi, val, step, W=600, fs=26, box=False):
    """a rounding number line from lo to hi in steps, the halfway point marked, val shown with an arrow."""
    x0, x1 = 40, W - 40
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    y = 70
    b = f'<line x1="{x0 - 20}" y1="{y}" x2="{x1 + 20}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    v = lo
    while v <= hi:
        big = v in (lo, hi, (lo + hi) // 2)
        b += f'<line x1="{X(v):.1f}" y1="{y - (16 if big else 9)}" x2="{X(v):.1f}" y2="{y + (16 if big else 9)}" stroke="{INK}" stroke-width="{3 if big else 2}"/>'
        if big:
            b += f'<text x="{X(v):.1f}" y="{y + 46}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{fmt(v)}</text>'
        v += step
    xv = X(val)
    b += (f'<path d="M{xv:.1f},{y - 14} L{xv - 9:.1f},{y - 32} L{xv + 9:.1f},{y - 32} Z" fill="{RED}"/>'
          f'<text x="{xv:.1f}" y="{y - 40}" {F} font-size="{fs}" font-weight="700" fill="{RED}" text-anchor="middle">{fmt(val)}</text>')
    return _svg(W, y + 60, b)


# ---------------------------------------------------------------- tool setups (TOOLS_SPEC.md)
def AT(cols, rows, trace=True):
    return {"k": "areatiles", "cols": cols, "rows": rows, "unit": "cm", "trace": trace}


def ATC(cells, trace=True):
    return {"k": "areatiles", "cells": cells, "unit": "cm", "trace": trace}


def SH(name, show="sides"):
    return {"k": "shapes2d", "shape": name, "show": [show]}


def RUL(n, unit="cm"):
    return {"k": "ruler", "unit": unit, "length": max(10, n + 2), "start": 0, "end": n}


def CMS(a, b, mode="steps"):
    return {"k": "columnmethod", "op": "-", "a": fmt(a), "b": fmt(b), "mode": mode}


def PVS(n):
    return {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": fmt(n)}


def NLJ(lo, hi, jumps_, step=None, labels=None):
    d = {"k": "numberline", "from": lo, "to": hi, "open": True, "jumps": jumps_}
    if step: d["step"] = step
    if labels: d["labels"] = labels
    return d


def NLR(lo, hi, val, step, answer=None):
    d = {"k": "numberline", "from": lo, "to": hi, "step": step, "labels": [lo, (lo + hi) // 2, hi], "marks": [val]}
    if answer is not None: d["answer"] = answer
    return d


def BMP(whole, parts, answer=None, unit=None):
    d = {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}
    if answer is not None: d["answer"] = answer
    if unit: d["unit"] = unit
    return d


SHORT = ("Th", "H", "T", "O")


def colsub(top, bot, ans=None, gives=(), gets=(), cs=56, name=None, blank=False, op="−"):
    """the written column method for subtraction on squared grid paper: a sign column, then Th H T O, with an exchange
    row above the first number. top / bot / ans: digit strings ('?' = a box for a missing digit, ' ' = empty; right-
    aligned). ans None = an empty answer row and a spare row. gives: places (0 = Th) that exchanged 1 away (the digit is
    crossed out, the new digit written small above). gets: places that got 10 (a small 1 written before the digit)."""
    cells = lambda v: list(v.replace(",", "").rjust(4))
    T = [" "] * 4 if blank else cells(top)
    Bt = [" "] * 4 if blank else cells(bot)
    A = [" "] * 4 if ans is None else cells(ans)
    rows = ["head", "ex", "top", "bot", "ans"] + (["spare"] if ans is None else [])
    ncol, x0 = 5, 4
    ty = 0
    b = ""
    if name:
        b += f'<text x="{x0 + ncol * cs / 2}" y="30" {F} font-size="26" font-weight="700" text-anchor="middle">{name}</text>'
        ty = 42
    H = ty + len(rows) * cs
    for i in range(ncol + 1):
        b += f'<line x1="{x0 + i * cs}" y1="{ty}" x2="{x0 + i * cs}" y2="{H}" stroke="{GRID}" stroke-width="1.6"/>'
    for j in range(len(rows) + 1):
        b += f'<line x1="{x0}" y1="{ty + j * cs}" x2="{x0 + ncol * cs}" y2="{ty + j * cs}" stroke="{GRID}" stroke-width="1.6"/>'
    fs = cs * 0.66
    wr = blank or ans is None
    X = lambda c: x0 + (c + 1.5) * cs
    for j, kind in enumerate(rows):
        y = ty + j * cs
        if kind == "head":
            for c in range(4):
                b += f'<text x="{X(c)}" y="{y + cs * 0.68}" {F} font-size="{cs * 0.44:.1f}" font-weight="700" text-anchor="middle">{SHORT[c]}</text>'
        if kind in ("top", "bot", "ans"):
            row = {"top": T, "bot": Bt, "ans": A}[kind]
            for c, v in enumerate(row):
                if v == "?":
                    wr = True
                    b += (f'<rect x="{X(c) - cs / 2 + 5}" y="{y + 5}" width="{cs - 10}" height="{cs - 10}" fill="white" '
                          f'stroke="{BLUE}" stroke-width="3"/>')
                elif v.strip():
                    b += f'<text x="{X(c)}" y="{y + cs * 0.75}" {F} font-size="{fs:.1f}" text-anchor="middle">{v}</text>'
                    if kind == "top" and c in gives:
                        b += (f'<line x1="{X(c) - cs * 0.3:.1f}" y1="{y + cs * 0.85:.1f}" x2="{X(c) + cs * 0.3:.1f}" '
                              f'y2="{y + cs * 0.15:.1f}" stroke="{RED}" stroke-width="3"/>')
                    if kind == "top" and c in gets and c not in gives:
                        b += (f'<text x="{X(c) - cs * 0.36:.1f}" y="{y + cs * 0.5}" {F} font-size="{cs * 0.36:.1f}" font-weight="700" '
                              f'fill="{BLUE}" text-anchor="middle">1</text>')
        if kind == "ex" and not blank:
            for c in gives:
                d = int(T[c]) - 1 + (10 if c in gets else 0)
                b += (f'<text x="{X(c)}" y="{y + cs * 0.78}" {F} font-size="{cs * 0.42:.1f}" font-weight="700" fill="{BLUE}" '
                      f'text-anchor="middle">{d}</text>')
        if kind == "bot":
            b += f'<text x="{x0 + cs / 2}" y="{y + cs * 0.75}" {F} font-size="{fs:.1f}" font-weight="700" text-anchor="middle">{op}</text>'
            b += f'<line x1="{x0 + cs * 0.8}" y1="{y + cs}" x2="{x0 + 5 * cs - 4}" y2="{y + cs}" stroke="{INK}" stroke-width="3"/>'
        if kind == "ans":
            b += f'<line x1="{x0 + cs * 0.8}" y1="{y + cs}" x2="{x0 + 5 * cs - 4}" y2="{y + cs}" stroke="{INK}" stroke-width="3"/>'
    s = _svg(x0 * 2 + ncol * cs, H + 2, b)
    return write(s) if wr else s


def pwbar(whole, parts, W=560, h=58, fs=28, labels=None):
    """a part-whole bar model: the whole bar on top, the parts below (sizes to scale; None or '?' shows '?').
    whole / parts: numbers or '?' (give `sizes` through the numbers that are known: a '?' part takes the rest)."""
    known = sum(p for p in parts if isinstance(p, (int, float)))
    tot = whole if isinstance(whole, (int, float)) else known * 1.6
    sizes = [p if isinstance(p, (int, float)) else (tot - known) / max(1, sum(1 for q in parts if not isinstance(q, (int, float))))
             for p in parts]
    x0 = 4
    b = (f'<rect x="{x0}" y="4" width="{W}" height="{h}" fill="#cfe0f5" stroke="{INK}" stroke-width="2.4"/>'
         f'<text x="{x0 + W / 2}" y="{4 + h / 2 + fs * 0.36}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">'
         f'{fmt(whole) if isinstance(whole, (int, float)) else "?"}</text>')
    x = x0
    cols = ("#fde8a8", "#d6ecc4", "#f9d0dc", "#e2d6f1")
    for i, (p, sz) in enumerate(zip(parts, sizes)):
        w = W * sz / tot
        lab = fmt(p) if isinstance(p, (int, float)) else "?"
        b += (f'<rect x="{x:.1f}" y="{h + 14}" width="{w:.1f}" height="{h}" fill="{cols[i % 4]}" stroke="{INK}" stroke-width="2.4"/>'
              f'<text x="{x + w / 2:.1f}" y="{h + 14 + h / 2 + fs * 0.36}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{lab}</text>')
        if labels:
            b += f'<text x="{x + w / 2:.1f}" y="{2 * h + 14 + fs + 6}" {F} font-size="{fs * 0.8:.0f}" text-anchor="middle">{labels[i]}</text>'
        x += w
    return _svg(W + 8, 2 * h + 20 + (fs + 12 if labels else 0), b)
