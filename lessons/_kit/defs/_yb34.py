"""Shared helpers for year batch yb34 (G2 W16: make connections, add lengths, subtract lengths, what is perimeter?,
measure perimeter, calculate perimeter; G3 W16: estimate answers; G4 W16: multiply a non-unit fraction by an integer,
multiply a mixed number by an integer, calculate a fraction of a quantity). Not a lesson (the leading underscore keeps
it from auto-loading).
- note(): one problem's teacher note fields; attach() turns them into Guide D notes (fractions in words, never a/b).
- Pictures (all svg._svg with width, height, viewBox; big, plain, uncluttered):
  rect_lab / rpoly / reg_poly: shapes with a length on every side (outside the edge), equal-side ticks, "?" in red;
  grid_shape: a shape on squared paper (count the sides of the squares along the edge); open_closed: open or closed;
  len_bars: bar model for adding lengths (whole on top, parts below); diff_bars: a long and a short bar, the gap is the
  difference; frac_lots: bars of fraction lots (alternate colors, one color per lot); frac_jumps: a number line in
  fractions with equal jumps; mixed_tree: a part-whole tree for a mixed number; share_bar: a bar split into equal parts
  (a fraction of a quantity); base10: hundreds, tens, ones pictures in a row.
Stacked fractions in SVG are drawn with sfrac() (numerator over a bar over denominator)."""
import math
import re
from fractions import Fraction as Fr
import svg
from lessons import BOX, SBOX, _gd, lines, yes_no  # noqa: F401
from defs._yb18 import gd, guide, Wm, calc as wcalc, big, fr, frs, pick, TF, choices, W, vis, nc, finish_warm  # noqa: F401
from defs._yb24 import fwords, colm  # noqa: F401
from defs._yb22 import tf_rows, mc  # noqa: F401

F = 'font-family="Andika, sans-serif"'
INK, BLUE, RED, GRN = "#222", "#1f5fbf", "#d62828", "#3f9b3a"
FILL = "#cfe3f5"
LOT = ["#9ecbe8", "#f6c85f", "#a8d5a2", "#f4a6a0", "#c9b6e4", "#ffd59e", "#b5e3e0", "#e8c4a0"]


def T(x, y, s, fs=26, fw="400", col=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{fw}" fill="{col}" text-anchor="{anchor}">{s}</text>'


def lab_col(s):
    return RED if str(s).strip().startswith("?") else INK


# ---------------------------------------------------------------- notes
def note(intro, point, ell, tier2, watch, steps=None, tell=None, tools=None, **kw):
    d = dict(intro=intro, point=point, ell=ell, tier2=tier2, watch=watch)
    if steps: d["steps"] = steps
    if tell: d["tell"] = tell
    if tools: d["tools"] = tools
    d.update(kw)
    return d


def attach(L, notes):
    """notes = {"prereq": [dict, ...], ...}: one dict per problem (note()). Then the last pass: teacher wording in words
    (no slash fractions), multi-step problems (work=True) never calc."""
    for sec, lst in notes.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, d in zip(L[sec], lst):
            p["guide"] = gd(**d)
    for sec in ("prereq", "ido", "wedo", "youdo", "exit"):
        for p in L[sec]:
            for f in ("prompt", "work", "q"):
                if isinstance(p.get(f), str): p[f] = keep_amounts(p[f])
            if p.get("guide"): p["guide"] = fwords(p["guide"])
            if p.get("notes"): p["notes"] = fwords(p["notes"])
            if p.get("work") is True:
                p["calc"] = False
                p["wide"] = True          # a full row: the problem on the left, grid paper on the right
                p["multistep"] = True     # render_sheet2._cell blanks work=True before is_multistep() reads it
    for k in ("warm_guide", "learn_guide"):
        if L.get(k): L[k] = fwords(L[k])
    if L.get("guide"):
        L["guide"] = {k: fwords(v) for k, v in L["guide"].items()}
    return L


AMT = re.compile(r"(?<![\w.])(QR) (?=\d)|(\d) (cm|mm|m|km|in|ft|kg|g|ml|l|dh|dirhams)\b")


def keep_amounts(html):
    """amounts never break across lines (Tim, 24 Nov): "12 cm", "QR 1.35" get a no-break space; SVG is left alone."""
    out, i = [], 0
    for m in re.finditer(r"<svg\b.*?</svg>|<[^>]+>", html, re.S):
        out.append(AMT.sub(lambda k: (k.group(1) + "&nbsp;") if k.group(1) else (k.group(2) + "&nbsp;" + k.group(3)), html[i:m.start()]))
        out.append(m.group(0)); i = m.end()
    out.append(AMT.sub(lambda k: (k.group(1) + "&nbsp;") if k.group(1) else (k.group(2) + "&nbsp;" + k.group(3)), html[i:]))
    return "".join(out)


# ---------------------------------------------------------------- tools
def BAR_PW(whole, parts, unit=None):
    t = {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}
    if unit: t["unit"] = unit
    return t


def BAR_CMP(a, av, b, bv, diff="?", unit=None):
    t = {"k": "barmodel", "mode": "compare", "bars": [{"label": a, "value": av}, {"label": b, "value": bv}], "diff": diff}
    if unit: t["unit"] = unit
    return t


def COL(op, a, b, mode="steps"):
    return {"k": "column", "op": op, "a": a, "b": b, "mode": mode}


def RULER(start, end, length=None, obj="ribbon", mm=False):
    t = {"k": "ruler", "unit": "cm", "start": start, "end": end, "object": obj}
    if length: t["length"] = length
    if mm: t["mm"] = True
    return t


def CONV(pair, rows):
    return {"k": "convert", "pair": pair, "rows": rows}


def GRID(cols=10, rows=8):
    return {"k": "grid", "cols": cols, "rows": rows}


def FBAR(den, shaded, bars=None):
    t = {"k": "fractionbar", "den": den, "shaded": shaded}
    if bars: t["bars"] = bars
    return t


def NLF(to, den, jumps=None, marks=None):
    t = {"k": "numberline", "from": 0, "to": to, "den": den}
    if jumps: t["jumps"] = jumps
    if marks: t["marks"] = marks
    return t


def MIX(num, den, whole=None, show=None):
    t = {"k": "mixedfrac", "num": num, "den": den}
    if whole is not None: t["whole"] = whole
    if show: t["show"] = show
    return t


def CNT(n, rows=None):
    t = {"k": "counters", "n": n}
    if rows: t["rows"] = rows
    return t


def NL(a, b, step=1, marks=None, labels=None):
    t = {"k": "numberline", "from": a, "to": b, "step": step}
    if marks: t["marks"] = marks
    if labels: t["labels"] = labels
    return t


# ---------------------------------------------------------------- shapes with side lengths
def _poly_path(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"


def _tick(x1, y1, x2, y2, n=1):
    """n small equal-side marks across the middle of an edge."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    L = math.hypot(x2 - x1, y2 - y1) or 1
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    nx, ny = -uy, ux
    out = ""
    for k in range(n):
        off = (k - (n - 1) / 2) * 7
        cx, cy = mx + ux * off, my + uy * off
        out += (f'<line x1="{cx-nx*9:.1f}" y1="{cy-ny*9:.1f}" x2="{cx+nx*9:.1f}" y2="{cy+ny*9:.1f}" '
                f'stroke="{INK}" stroke-width="2.6"/>')
    return out


def rpoly(pts, labels, scale=40, fs=26, fill=FILL, ticks=None, pad=None, write=False, name=None):
    """a polygon from points in units (x right, y down), drawn at `scale` px per unit. labels: one per edge (edge i runs
    from point i to point i+1); None = no label, "?" (red) = unknown, "" = an empty box to write in. ticks: one count per
    edge (equal-side marks) or None. Labels sit outside the shape, at the middle of each edge. The picture is cropped
    to what is drawn (shape and labels), so it scales up big in its cell."""
    n = len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    sgn = 1 if area > 0 else -1          # screen coords: area > 0 = clockwise
    P = [(x * scale, y * scale) for x, y in pts]
    bx = [p[0] for p in P]; by = [p[1] for p in P]
    box = [min(bx) - 12, min(by) - 12, max(bx) + 12, max(by) + 12]

    def grow(x0, y0, x1, y1):
        box[0] = min(box[0], x0); box[1] = min(box[1], y0); box[2] = max(box[2], x1); box[3] = max(box[3], y1)
    body = f'<path d="{_poly_path(P)}" fill="{fill}" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"/>'
    wr = False
    for i in range(n):
        (x1, y1), (x2, y2) = P[i], P[(i + 1) % n]
        if ticks and ticks[i]:
            body += _tick(x1, y1, x2, y2, ticks[i])
        lab = labels[i] if i < len(labels) else None
        if lab is None:
            continue
        L = math.hypot(x2 - x1, y2 - y1) or 1
        nx, ny = sgn * (y2 - y1) / L, -sgn * (x2 - x1) / L     # outward normal
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        tw = len(str(lab)) * fs * .56
        if lab == "":
            wr = True
            bw, bh = 74, 44
            off = bh / 2 + 12 if abs(ny) > .5 else bw / 2 + 12
            cx, cy = mx + nx * off, my + ny * off
            body += f'<rect x="{cx-bw/2:.1f}" y="{cy-bh/2:.1f}" width="{bw}" height="{bh}" rx="5" fill="white" stroke="#555" stroke-width="2"/>'
            grow(cx - bw / 2 - 4, cy - bh / 2 - 4, cx + bw / 2 + 4, cy + bh / 2 + 4)
            continue
        if abs(ny) >= abs(nx):        # horizontal edge: label above or below
            ty = my + (-14 if ny < 0 else fs + 8)
            body += T(mx, ty, lab, fs, "700", lab_col(lab))
            grow(mx - tw / 2 - 4, ty - fs - 4, mx + tw / 2 + 4, ty + 8)
        else:                          # vertical (or steep) edge: label left or right
            tx = mx + (12 if nx > 0 else -12)
            body += T(tx, my + fs * 0.36, lab, fs, "700", lab_col(lab), "start" if nx > 0 else "end")
            grow(tx - (0 if nx > 0 else tw) - 4, my - fs, tx + (tw if nx > 0 else 0) + 4, my + fs)
    if name:
        cx = sum(p[0] for p in P) / n; cy = sum(p[1] for p in P) / n
        body += T(cx, cy + fs * 0.36, name, fs + 2, "700")
    w, h = box[2] - box[0], box[3] - box[1]
    s = svg._svg(round(w), round(h), f'<g transform="translate({-box[0]:.1f},{-box[1]:.1f})">{body}</g>')
    return W(s) if (write or wr) else s


def rect_lab(w, h, top=None, right=None, bottom=None, left=None, scale=None, fs=26, fill=FILL, ticks=None, name=None, maxw=300, maxh=170):
    """a rectangle w x h (in units) with labels on its sides (clockwise from the top edge)."""
    scale = scale or min(maxw / w, maxh / h)
    pts = [(0, 0), (w, 0), (w, h), (0, h)]
    return rpoly(pts, [top, right, bottom, left], scale=scale, fs=fs, fill=fill, ticks=ticks, name=name)


def reg_poly(n, labels, r=80, fs=26, fill=FILL, ticks=True, rot=None):
    """a regular polygon with n sides; labels: one string for one side (the bottom one) or a list for every side."""
    rot = rot if rot is not None else (math.pi / 2 + math.pi / n)
    pts = [(math.cos(rot + 2 * math.pi * i / n), math.sin(rot + 2 * math.pi * i / n)) for i in range(n)]
    pts = [(x * r / 40, y * r / 40) for x, y in pts]
    if isinstance(labels, str) or labels is None:
        # put the one label on the bottom edge (largest mid y)
        mids = [((pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
        b = mids.index(max(mids))
        labels = [labels if i == b else None for i in range(n)]
    return rpoly(pts, labels, scale=40, fs=fs, fill=fill, ticks=[1] * n if ticks else None)


def grid_shape(cells, rows, cols, cell=38, fill="#f6c85f", unit=None):
    """squared paper rows x cols with a shape made of the listed (row, col) squares; the edge of the shape is thick.
    unit: a small key "1 square side = 1 cm" written under the grid."""
    S = set(cells)
    x0, y0 = 6, 6
    body = ""
    for r in range(rows):
        for c in range(cols):
            f = fill if (r, c) in S else "white"
            body += f'<rect x="{x0+c*cell}" y="{y0+r*cell}" width="{cell}" height="{cell}" fill="{f}" stroke="#9aa3ad" stroke-width="1.2" data-cell="0"/>'
    for (r, c) in S:
        x, y = x0 + c * cell, y0 + r * cell
        if (r - 1, c) not in S: body += f'<line x1="{x}" y1="{y}" x2="{x+cell}" y2="{y}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
        if (r + 1, c) not in S: body += f'<line x1="{x}" y1="{y+cell}" x2="{x+cell}" y2="{y+cell}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
        if (r, c - 1) not in S: body += f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+cell}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
        if (r, c + 1) not in S: body += f'<line x1="{x+cell}" y1="{y}" x2="{x+cell}" y2="{y+cell}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    h = y0 * 2 + rows * cell
    if unit:
        body += (f'<line x1="{x0}" y1="{h+14}" x2="{x0+cell}" y2="{h+14}" stroke="{RED}" stroke-width="4"/>'
                 + T(x0 + cell + 10, h + 22, unit, 22, "400", INK, "start"))
        h += 34
    return svg._svg(x0 * 2 + cols * cell, h, body)


def open_closed(kind, s=120, gap=True):
    """a shape outline: kind "square", "triangle", "pentagon" or "curve"; gap=True leaves an opening (open shape)."""
    if kind == "square":
        pts = [(10, 10), (10 + s, 10), (10 + s, 10 + s), (10, 10 + s)]
    elif kind == "triangle":
        pts = [(10 + s / 2, 10), (10 + s, 10 + s), (10, 10 + s)]
    elif kind == "pentagon":
        pts = [(10 + s / 2 + s / 2 * math.cos(-math.pi / 2 + 2 * math.pi * i / 5), 10 + s / 2 + s / 2 * math.sin(-math.pi / 2 + 2 * math.pi * i / 5)) for i in range(5)]
    else:  # an L shape
        pts = [(10, 10), (10 + s * .5, 10), (10 + s * .5, 10 + s * .5), (10 + s, 10 + s * .5), (10 + s, 10 + s), (10, 10 + s)]
    if gap:
        (x1, y1), (x2, y2) = pts[-1], pts[0]
        ax, ay = x1 + (x2 - x1) * .62, y1 + (y2 - y1) * .62
        d = "M" + f"{ax:.1f},{ay:.1f} L" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f" L{x1 + (x2-x1)*.38:.1f},{y1 + (y2-y1)*.38:.1f}"
        body = f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
    else:
        body = f'<path d="{_poly_path(pts)}" fill="{FILL}" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'
    return svg._svg(round(max(p[0] for p in pts) + 12), round(max(p[1] for p in pts) + 12), body)


# ---------------------------------------------------------------- length bars
def len_bars(parts, total="?", W=340, h=56, fs=26, labels=None, fills=("#a8d5a2", "#9ecbe8", "#f6c85f", "#f4a6a0")):
    """bar model: the whole on top (total label inside, "?" red), the parts below, each as long as its value.
    parts: [(value, label)]; value sets the drawn length (numbers), label is the text ("45 cm", "?")."""
    vals = [v for v, _ in parts]
    tot = sum(vals)
    x0, y0 = 6, 6
    body = (f'<rect x="{x0}" y="{y0}" width="{W}" height="{h}" fill="#fff6d8" stroke="{INK}" stroke-width="2.4"/>'
            + T(x0 + W / 2, y0 + h / 2 + fs * .36, total, fs, "700", lab_col(total)))
    x = x0
    y = y0 + h + 8
    minw = [max(fs * .62 * len(str(lab)) + 16, 0) for _, lab in parts]
    ws = [W * v / tot for v in vals]
    short = [i for i in range(len(ws)) if ws[i] < minw[i]]
    if short:   # a part too small for its label: give it room, take it from the others
        need = sum(minw[i] - ws[i] for i in short)
        rest = sum(ws[i] for i in range(len(ws)) if i not in short)
        ws = [minw[i] if i in short else ws[i] * (rest - need) / rest for i in range(len(ws))]
    for i, (v, lab) in enumerate(parts):
        w = ws[i]
        body += f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{fills[i % len(fills)]}" stroke="{INK}" stroke-width="2.4"/>'
        body += T(x + w / 2, y + h / 2 + fs * .36, lab, fs, "700", lab_col(lab))
        x += w
    return svg._svg(W + 12, 2 * h + 20, body)


def diff_bars(a, alab, b, blab, diff="?", W=340, h=54, fs=26, names=None):
    """comparison: a long bar (a) on top, a short bar (b) below, the dashed gap at the end is the difference."""
    x0 = 6 + (100 if names else 0)
    y0 = 6
    big = max(a, b)
    wa, wb = W * a / big, W * b / big
    body = ""
    if names:
        body += T(x0 - 10, y0 + h / 2 + 9, names[0], 24, "700", INK, "end") + T(x0 - 10, y0 + h + 10 + h / 2 + 9, names[1], 24, "700", INK, "end")
    body += f'<rect x="{x0}" y="{y0}" width="{wa:.1f}" height="{h}" fill="#a8d5a2" stroke="{INK}" stroke-width="2.4"/>' + T(x0 + wa / 2, y0 + h / 2 + fs * .36, alab, fs, "700", lab_col(alab))
    y = y0 + h + 10
    body += f'<rect x="{x0}" y="{y}" width="{wb:.1f}" height="{h}" fill="#9ecbe8" stroke="{INK}" stroke-width="2.4"/>' + T(x0 + wb / 2, y + h / 2 + fs * .36, blab, fs, "700", lab_col(blab))
    if a > b:
        body += f'<rect x="{x0+wb:.1f}" y="{y}" width="{wa-wb:.1f}" height="{h}" fill="white" stroke="{RED}" stroke-width="2.4" stroke-dasharray="7 5"/>'
        if diff is not None:
            body += T(x0 + wb + (wa - wb) / 2, y + h / 2 + fs * .36, diff, fs, "700", lab_col(diff))
    return svg._svg(round(x0 + W + 8), 2 * h + 22, body)


# ---------------------------------------------------------------- base 10
def base10(h, t, o, s=9):
    return nc(svg.base10_hto(h, t, o, s=s))


# ---------------------------------------------------------------- fractions in pictures
def sfrac(x, y, n, d, fs=24, col=INK, whole=None, fw="700"):
    """a stacked fraction centered at x; y = the fraction bar. whole: a whole number written in front (mixed number)."""
    out = ""
    fx = x
    if whole:
        ww = len(str(whole)) * fs * .62
        fx = x + ww / 2 + 4
        out += T(x - (len(str(n)) * fs * .3) - 2, y + fs * .42, whole, fs * 1.25, fw, col)
    bw = max(len(str(n)), len(str(d))) * fs * .62 + 8
    out += (T(fx, y - 5, n, fs, fw, col) + f'<line x1="{fx-bw/2:.1f}" y1="{y:.1f}" x2="{fx+bw/2:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="2.4"/>'
            + T(fx, y + fs * .95, d, fs, fw, col))
    return out


def frac_lots(n, d, lots, cell=None, W=380, h=46, gap=14, labels=True, fs=20):
    """bars of d equal parts (as many wholes as needed); the product n x lots is shaded, one color per lot of n."""
    total = n * lots
    wholes = max(1, -(-total // d))
    cell = cell or W / d
    body = ""
    y = 6
    k = 0
    for b in range(wholes):
        for i in range(d):
            col = LOT[(k // n) % len(LOT)] if k < total else "white"
            body += f'<rect x="{8+i*cell:.1f}" y="{y}" width="{cell:.1f}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="2.2"/>'
            if labels and k < total and cell >= 30:
                body += sfrac(8 + i * cell + cell / 2, y + h / 2 + 2, 1, d, fs)
            k += 1
        body += f'<rect x="8" y="{y}" width="{d*cell:.1f}" height="{h}" fill="none" stroke="{INK}" stroke-width="3.4"/>'
        y += h + gap
    return svg._svg(round(16 + d * cell), round(y - gap + 6), body)


def frac_jumps(n, d, lots, wholes=None, W=340, fs=26, land=True):
    """a number line from 0 in steps of 1 over d, whole numbers labeled big, `lots` jumps of n over d drawn above in
    red, the landing point labeled as a stacked fraction (land=True)."""
    wholes = wholes or max(1, -(-n * lots // d))
    x0, x1 = 24, W - 24
    N = wholes * d
    step = (x1 - x0) / N
    y = 150
    s = f'<line x1="{x0-8}" y1="{y}" x2="{x1+8}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for i in range(N + 1):
        x = x0 + i * step
        bigt = i % d == 0
        s += f'<line x1="{x:.1f}" y1="{y-(16 if bigt else 9)}" x2="{x:.1f}" y2="{y+(16 if bigt else 9)}" stroke="{INK}" stroke-width="{3 if bigt else 2}"/>'
        if bigt:
            s += T(x, y + 46, str(i // d), fs + 6, "700")
    for j in range(lots):
        a, b = x0 + j * n * step, x0 + (j + 1) * n * step
        hh = min(70, (b - a) * .6 + 18)
        s += (f'<path d="M{a+2:.1f},{y-10} Q{(a+b)/2:.1f},{y-10-hh*1.5:.1f} {b-2:.1f},{y-10}" fill="none" stroke="{RED}" stroke-width="2.8"/>'
              f'<path d="M{b-2:.1f},{y-10} l-9,-6 M{b-2:.1f},{y-10} l-1,-11" stroke="{RED}" stroke-width="2.8" fill="none"/>')
    if land:
        xe = x0 + n * lots * step
        if (n * lots) % d:     # the landing point, in blue above the last jump (whole numbers stay below the line)
            s += (f'<line x1="{xe:.1f}" y1="{y-6}" x2="{xe:.1f}" y2="{y-40}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="4 3"/>'
                  + sfrac(xe, 30, "?", d, fs - 2, BLUE) if land == "?" else
                  f'<line x1="{xe:.1f}" y1="{y-6}" x2="{xe:.1f}" y2="{y-40}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="4 3"/>'
                  + sfrac(xe, 30, n * lots, d, fs - 2, BLUE))
    return svg._svg(W, y + 66, s)


def mixed_tree(whole, n, d, parts=True, fs=30):
    """part-whole tree: the mixed number on top, the whole part and the fraction part below (parts=False: empty
    circles to write in)."""
    W, H = 300, 210
    cx, top = W / 2, 52
    r = 44
    body = (f'<line x1="{cx}" y1="{top+r-6}" x2="{70}" y2="{150-r+10}" stroke="{INK}" stroke-width="2.6"/>'
            f'<line x1="{cx}" y1="{top+r-6}" x2="{W-70}" y2="{150-r+10}" stroke="{INK}" stroke-width="2.6"/>'
            f'<circle cx="{cx}" cy="{top}" r="{r+6}" fill="#fff6d8" stroke="{INK}" stroke-width="2.6"/>'
            f'<circle cx="70" cy="150" r="{r}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
            f'<circle cx="{W-70}" cy="150" r="{r}" fill="white" stroke="{INK}" stroke-width="2.6"/>')
    body += sfrac(cx + 4, top + 2, n, d, fs * .7, whole=whole)
    if parts:
        body += T(70, 150 + fs * .36, whole, fs + 4, "700")
        body += sfrac(W - 70, 150 + 2, n, d, fs * .75)
    s = svg._svg(W, H, body)
    return s if parts else W_(s)


def W_(s):
    return W(s)


def share_bar(total, d, n=None, each=None, W=300, h=76, fs=30, counters=False, ask_total=False):
    """a fraction of a quantity: the whole bar (total written above) split into d equal parts; the first n parts
    shaded; each = the value written in every part (None = empty, "?" = red ? in the first part only)."""
    x0, y0 = 8, max(44, round(fs * 0.82) + 28)   # the total's digits (baseline y0-24) stay inside the top edge
    cw = W / d
    body = (f'<path d="M{x0},{y0-8} L{x0},{y0-18} L{x0+W},{y0-18} L{x0+W},{y0-8}" fill="none" stroke="{INK}" stroke-width="2.2"/>'
            + T(x0 + W / 2, y0 - 24, ("?" if ask_total else total), fs, "700", RED if ask_total else INK))
    for i in range(d):
        sh = n is not None and i < n
        body += f'<rect x="{x0+i*cw:.1f}" y="{y0}" width="{cw:.1f}" height="{h}" fill="{"#f6c85f" if sh else "white"}" stroke="{INK}" stroke-width="2.4"/>'
        if counters and isinstance(each, int) and each <= 12:
            per = min(each, 4 if cw < 90 else 6)
            rows = -(-each // per)
            rr = min(8, (cw - 8) / (per * 2.4), (h - 8) / (rows * 2.4))
            for k in range(each):
                cx = x0 + i * cw + cw / 2 + (k % per - (per - 1) / 2) * rr * 2.4
                cy = y0 + h / 2 + (k // per - (rows - 1) / 2) * rr * 2.4
                body += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr:.1f}" fill="{RED}" stroke="{INK}" stroke-width="1"/>'
        elif each is not None and (each != "?" or i == 0):
            body += T(x0 + i * cw + cw / 2, y0 + h / 2 + fs * .36, each, fs, "700", lab_col(each))
    body += f'<rect x="{x0}" y="{y0}" width="{W}" height="{h}" fill="none" stroke="{INK}" stroke-width="3.4"/>'
    return svg._svg(W + 16, y0 + h + 8, body)


def colc(*a, **k):
    """the column method (defs/_yb24.colm) moved a little right: the + or - sign on the left made it look off center."""
    s = colm(*a, **k)
    m = re.match(r'(<svg\b[^>]*viewBox="0 0 )([\d.]+) ([\d.]+)(" width=")([\d.]+)("[^>]*>)(.*)</svg>$', s, re.S)
    if not m: return s
    w = float(m.group(2)) + 12
    return f'{m.group(1)}{w:g} {m.group(3)}{m.group(4)}{w:g}{m.group(6)}<g transform="translate(12,0)">{m.group(7)}</g></svg>'



def hstack(*pics, gap=30):
    return svg.side_by_side(*pics, gap=gap)


def vstack(*pics, gap=12):
    return svg.stack(*pics, gap=gap)


def field_line(lo, hi, a, b, step=10, unit="m", W=380, fs=26, show_b=True):
    """a running track as a number line (lo to hi in meters): a green START flag at a, a red STOP flag at b, and a
    dashed bracket with a red ? over the distance run (the unknown change)."""
    x0, x1 = 24, W - 24
    sc = (x1 - x0) / (hi - lo)
    X = lambda v: x0 + (v - lo) * sc
    y = 112
    s = f'<rect x="{x0-10}" y="{y-16}" width="{x1-x0+20}" height="32" fill="#cfe8c4" stroke="none"/>'
    s += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    v = lo
    while v <= hi:
        s += f'<line x1="{X(v):.1f}" y1="{y-12}" x2="{X(v):.1f}" y2="{y+12}" stroke="{INK}" stroke-width="2.4"/>' + T(X(v), y + 38, f"{v}", fs)
        v += step
    for val, col, word, show in ((a, GRN, "start", True), (b, RED, "stop", show_b)):
        xv = X(val)
        s += (f'<line x1="{xv:.1f}" y1="{y}" x2="{xv:.1f}" y2="{y-58}" stroke="{col}" stroke-width="3"/>'
              f'<path d="M{xv:.1f},{y-58} l28,8 l-28,8 Z" fill="{col}"/>'
              f'<circle cx="{xv:.1f}" cy="{y}" r="7" fill="{col}"/>' + T(xv, y - 66, f"{word} {val if show else '?'}", fs - 2, "700", col))
    s += (f'<path d="M{X(a):.1f},{y+50} L{X(a):.1f},{y+60} L{X(b):.1f},{y+60} L{X(b):.1f},{y+50}" fill="none" stroke="{RED}" stroke-width="2.4" stroke-dasharray="6 4"/>'
          + T((X(a) + X(b)) / 2, y + 86, "? m", fs + 2, "700", RED))
    return svg._svg(W, y + 96, s)


def _ruler_h(x0, y, n, ppc, h=40, fs=18):
    """a horizontal cm ruler, 0 at x0, top edge at y (numbers under the marks)."""
    s = f'<rect x="{x0-12}" y="{y}" width="{n*ppc+24}" height="{h}" rx="4" fill="#fbe7a1" stroke="{INK}" stroke-width="1.6"/>'
    for i in range(n + 1):
        x = x0 + i * ppc
        s += f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+16}" stroke="{INK}" stroke-width="2"/>' + T(x, y + 34, i, fs)
        if i < n:
            s += f'<line x1="{x+ppc/2}" y1="{y}" x2="{x+ppc/2}" y2="{y+9}" stroke="{INK}" stroke-width="1.4"/>'
    return s


def _ruler_v(x, y0, n, ppc, w=40, fs=18):
    """a vertical cm ruler on the left of x (its right edge at x), 0 at y0 (the bottom), numbers up the side."""
    s = f'<rect x="{x-w}" y="{y0-n*ppc-12}" width="{w}" height="{n*ppc+24}" rx="4" fill="#fbe7a1" stroke="{INK}" stroke-width="1.6"/>'
    for i in range(n + 1):
        y = y0 - i * ppc
        s += f'<line x1="{x}" y1="{y}" x2="{x-16}" y2="{y}" stroke="{INK}" stroke-width="2"/>' + T(x - 27, y + 6, i, fs)
        if i < n:
            s += f'<line x1="{x}" y1="{y-ppc/2}" x2="{x-9}" y2="{y-ppc/2}" stroke="{INK}" stroke-width="1.4"/>'
    return s


def rect_rulers(w, h, ppc=34, fill=FILL, square=False):
    """a w x h cm rectangle with a cm ruler under its bottom side and one up its left side (0 at the bottom left corner),
    so students read the side lengths. square=True: only the bottom ruler (all 4 sides are equal, tick marks)."""
    x0, gap = (30 if square else 70), 8
    top = 14
    y0 = top + h * ppc
    s = f'<rect x="{x0}" y="{top}" width="{w*ppc}" height="{h*ppc}" fill="{fill}" stroke="{INK}" stroke-width="3.2"/>'
    if square:
        for (a, b, c, d) in ((x0, top, x0 + w * ppc, top), (x0 + w * ppc, top, x0 + w * ppc, y0), (x0, y0, x0 + w * ppc, y0), (x0, top, x0, y0)):
            s += _tick(a, b, c, d)
    else:
        s += _ruler_v(x0 - gap, y0, h, ppc)
    s += _ruler_h(x0, y0 + gap, w, ppc)
    return svg._svg(x0 + w * ppc + 30, y0 + gap + 48, s)


SFB = f'<span class="sfrac fbox"><span class="fn">{BOX}</span><span class="fd">{BOX}</span></span>'   # fraction answer box
MIXB = f'{BOX}{SFB}'                                                                                  # mixed number answer box


def fnum(d):
    """a fraction with a box for the numerator over d."""
    return f'<span class="sfrac fbox"><span class="fn">{BOX}</span><span class="fd">{d}</span></span>'


def ffr(text):
    """a frame line with {F} = fraction box, {M} = mixed number box, {B} = box."""
    return f'<p class="frame">{text.replace("{F}", SFB).replace("{M}", MIXB).replace("{B}", BOX)}</p>'


def ffrs(*t):
    return "".join(ffr(x) for x in t)
