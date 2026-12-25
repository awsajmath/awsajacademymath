"""Shared helpers for year batch yb69 (G5 W35: understand percentages, fractions to percentages, equivalent fractions,
decimals and percentages, order fractions, decimals and percentages; G4 W35/W36: subtract decimals with the same number
of decimal places, efficient strategies for adding and subtracting decimals; K W36: order objects and numbers;
G1 W36: find three-quarters; G3 W36: interpret line graphs, draw line graphs). Not a lesson (the leading underscore
keeps it from auto-loading).
Re-exports the yb45 / yb61 / yb67 note and sheet helpers and adds big, plain pictures: a fraction scaled to hundredths
(the same ×k arrow on top and bottom), a 0 to 1 number line with fractions, decimals and percentages, decimal column
subtraction in place value columns, towers and number cards to order, shapes and counters split into quarters.
Every picture uses svg._svg."""
import svg
from defs._yb13 import sized
from lessons import BOX, SBOX, lines, yes_no  # noqa: F401
from defs._yb45 import (N, attach, finish_warm, guide, gd, fr, frs, big, calc, Wm, vis, sf, sfrac, mc, tf_rows,  # noqa: F401
                        choices, big_boxes, finish, hsq, pbar, pcards, MS, W, nc, pick, T, INK, dline)

F = 'font-family="Andika, sans-serif"'
RED, YEL, GRN, BLU, ORA = "#d62828", "#f2c300", "#3f9b3a", "#2f6fd1", "#e07b00"
BLUE_L = "#bfe0f5"


def _t(x, y, s, fs=26, color=INK, w="700", anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{w}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def _fr(x, y, n, d, fs=34, color=INK, box=False):
    """a stacked fraction centred at (x, y) (y = the bar). n or d None = an empty box."""
    wd = max(len(str(n or "")), len(str(d or "")), 2) * fs * 0.62 + 10
    b = f'<line x1="{x - wd / 2:.1f}" y1="{y:.1f}" x2="{x + wd / 2:.1f}" y2="{y:.1f}" stroke="{color}" stroke-width="3"/>'
    for v, yy in ((n, y - 8), (d, y + fs + 4)):
        if v is None:
            bw, bh = fs * 1.6, fs * 1.05
            top = (y - 8 - bh + 4) if yy < y else (y + 8)
            b += f'<rect x="{x - bw / 2:.1f}" y="{top:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="5" fill="white" stroke="#555" stroke-width="2.4"/>'
        else:
            b += _t(x, yy, v, fs, color)
    return b


def scale100(n, d, k, show=("k", "n2"), fs=40, pct=True):
    """the fraction n/d, a curved ×k arrow over the top and under the bottom, = ?/100 (= ?%). show: which parts are
    filled: "k" (the ×k labels), "n2" (the new numerator). Hidden parts are empty boxes (students write in)."""
    x1, x2, y = 90, 330, 140
    b = _fr(x1, y, n, d, fs) + _fr(x2, y, n * k if "n2" in show else None, 100 if "d2" not in show else None, fs)
    b += _t((x1 + x2) / 2, y + 14, "=", fs)
    lab = f"× {k}" if "k" in show else None
    for top in (True, False):
        yy = y - fs - 16 if top else y + fs + 26
        sweep = 1 if top else 0
        b += (f'<path d="M{x1 + 20},{yy} Q{(x1 + x2) / 2},{yy - 46 if top else yy + 46} {x2 - 24},{yy}" fill="none" stroke="{ORA}" '
              f'stroke-width="3.4"/>')
        hx = x2 - 24
        b += f'<path d="M{hx - 14},{yy - 10 if top else yy + 10} L{hx},{yy} L{hx - 16},{yy + 4 if top else yy - 4}" fill="none" stroke="{ORA}" stroke-width="3.4"/>'
        ly = yy - 30 if top else yy + 48
        if lab:
            b += _t((x1 + x2) / 2, ly, lab, fs * 0.75, ORA)
        else:
            b += f'<rect x="{(x1 + x2) / 2 - 50}" y="{ly - fs * 0.75}" width="100" height="{fs * 0.95}" rx="5" fill="white" stroke="#555" stroke-width="2.2"/>'
            b += _t((x1 + x2) / 2 - 64, ly, "×", fs * 0.75, ORA)
    wd = x2 + 70
    if pct:
        b += _t(x2 + 64, y + 14, "=", fs)
        if "n2" in show:
            b += _t(x2 + 150, y + 14, f"{n * k}%", fs)
        else:
            b += f'<rect x="{x2 + 96}" y="{y + 14 - fs * 0.9}" width="{fs * 1.7}" height="{fs * 1.15}" rx="5" fill="white" stroke="#555" stroke-width="2.4"/>'
            b += _t(x2 + 104 + fs * 1.7 + 14, y + 14, "%", fs)
        wd = x2 + 220
    s = svg._svg(wd, y + fs + 100, b)
    return W(s) if (set(show) != {"k", "n2"}) else nc(s)


def fdp_line(marks=(), boxes=(), w=600, fs=28, labels="ends", half=True):
    """a 0 to 1 number line with a tick mark at every tenth; marks: [(value, label html-free text)] shown as a red dot with the
    label above (labels may be '3/4' drawn stacked); boxes: values with an empty box above (students write the letter)."""
    x0, x1, y = 40, w - 40, 110
    X = lambda v: x0 + (x1 - x0) * v
    b = f'<line x1="{x0 - 14}" y1="{y}" x2="{x1 + 14}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for i in range(11):
        tall = 16 if i in (0, 10) or (half and i == 5) else 11
        b += f'<line x1="{X(i / 10):.1f}" y1="{y - tall}" x2="{X(i / 10):.1f}" y2="{y + tall}" stroke="{INK}" stroke-width="2.4"/>'
    for v, t in ((0, "0"), (1, "1")):
        b += _t(X(v), y + 22 + fs, t, fs)
    if half:
        b += _t(X(0.5), y + 22 + fs, "0.5", fs)
    for v, lab in marks:
        b += f'<circle cx="{X(v):.1f}" cy="{y}" r="8" fill="{RED}"/>'
        if "/" in lab:
            n, d = lab.split("/")
            b += _fr(X(v), y - 50, n, d, fs, RED)
        else:
            b += _t(X(v), y - 26, lab, fs, RED)
    for v in boxes:
        b += f'<line x1="{X(v):.1f}" y1="{y - 8}" x2="{X(v):.1f}" y2="{y - 30}" stroke="{RED}" stroke-width="3"/>'
        b += f'<rect x="{X(v) - 32:.1f}" y="{y - 96}" width="64" height="62" rx="5" fill="white" stroke="#555" stroke-width="2.2"/>'
    s = svg._svg(w, y + 30 + fs, b)
    return W(s) if boxes else nc(s)


def ftab(rows, heads=("Fraction", "Decimal", "Percent"), cw=190, rh=96, fs=36):
    """a table: one row per amount. A cell is text ("0.5", "25%"), a fraction (n, d) drawn stacked, or None (an empty
    box to write in; a None in the Fraction column is a stacked box over box)."""
    hh = 56
    b = ""
    for j, h in enumerate(heads):
        b += (f'<rect data-cell="0" x="{4 + j * cw}" y="4" width="{cw}" height="{hh}" fill="#dcebfa" stroke="{INK}" stroke-width="2.4"/>'
              + _t(4 + j * cw + cw / 2, 4 + hh / 2 + 10, h, 28))
    for i, r in enumerate(rows):
        y = 4 + hh + i * rh
        for j, v in enumerate(r):
            x = 4 + j * cw
            b += f'<rect data-cell="0" x="{x}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
            cx, cy = x + cw / 2, y + rh / 2
            if isinstance(v, tuple):
                b += _fr(cx, cy - 2, v[0], v[1], fs * 0.9)
            elif v is None and heads[j].lower().startswith("fraction"):
                b += _fr(cx, cy - 2, None, None, fs * 0.8)
            elif v is None:
                b += f'<rect x="{cx - 56}" y="{cy - 30}" width="112" height="60" rx="6" fill="white" stroke="#555" stroke-width="2.4"/>'
            else:
                b += _t(cx, cy + fs * 0.36, v, fs)
    s = svg._svg(8 + len(heads) * cw, 8 + hh + len(rows) * rh, b)
    return W(s) if any(v is None for r in rows for v in r) else nc(s)


PVH = {"T": ("Tens", "#e3d7f3"), "O": ("Ones", "#fdeebd"), "t": ("Tenths", "#d6ecd0"), "h": ("Hundredths", "#cfe6fa")}


def colsub(a, b, op="−", ans=None, cols=None, cw=112, rh=78, fs=52, exch=None, slash=None, size=5.5):
    """a column calculation of two decimals in place value columns (a header row: Tens, Ones, Tenths, Hundredths),
    decimal points lined up in one column, the sign in front of row 2 and an answer row of empty boxes (or the digits
    of `ans`). exch: {column index: small red digit} written above row 1 (an exchange); slash: column indexes whose
    row-1 digit is crossed out."""
    da, db = a.split("."), b.split(".")
    dp = max(len(da[1]), len(db[1]))
    wh = max(len(da[0]), len(db[0]), len(ans.split(".")[0]) if ans else 1)
    keys = cols or (["T"] * (wh > 1) + ["O"] + ["t", "h"][:dp])
    n = len(keys)
    x0, hh = 64, 56

    def digits(s):
        w, f = s.split(".")
        w = w.rjust(n - dp)
        f = f.ljust(dp)
        return list(w) + list(f)
    b_ = ""
    for c, k in enumerate(keys):
        nm, col = PVH[k]
        b_ += f'<rect data-cell="0" x="{x0 + c * cw}" y="4" width="{cw}" height="{hh}" fill="{col}" stroke="{INK}" stroke-width="2.2"/>'
        b_ += _t(x0 + c * cw + cw / 2, 4 + hh / 2 + 7, nm, 18 if len(nm) > 6 else 22)
    top = 4 + hh + (30 if exch else 10)
    rows = [digits(a), digits(b)]
    for r, ds in enumerate(rows):
        y = top + r * rh
        for c, d in enumerate(ds):
            if d.strip():
                b_ += _t(x0 + c * cw + cw / 2, y + rh * 0.72, d, fs)
                if r == 0 and slash and c in slash:
                    b_ += f'<line x1="{x0 + c * cw + cw / 2 - 20}" y1="{y + rh * 0.78}" x2="{x0 + c * cw + cw / 2 + 20}" y2="{y + rh * 0.22}" stroke="{RED}" stroke-width="3.4"/>'
        b_ += f'<circle cx="{x0 + (n - dp) * cw}" cy="{y + rh * 0.68}" r="6" fill="{INK}"/>'
    for c, t in (exch or {}).items():
        b_ += _t(x0 + c * cw + cw / 2 + (14 if len(str(t)) > 1 else 0), top + 6, t, 28, RED)
    b_ += _t(x0 / 2, top + rh + rh * 0.72, op, fs)
    yl = top + 2 * rh + 6
    b_ += f'<line x1="{x0 - 50}" y1="{yl}" x2="{x0 + n * cw}" y2="{yl}" stroke="{INK}" stroke-width="5"/>'
    ya = yl + 12
    if ans:
        for c, d in enumerate(digits(ans)):
            if d.strip():
                b_ += _t(x0 + c * cw + cw / 2, ya + rh * 0.72, d, fs, BLU)
    else:
        for c in range(n):
            b_ += f'<rect x="{x0 + c * cw + 10}" y="{ya + 4}" width="{cw - 20}" height="{rh - 8}" rx="6" fill="white" stroke="#555" stroke-width="2.4"/>'
    b_ += f'<circle cx="{x0 + (n - dp) * cw}" cy="{ya + rh * 0.68}" r="6" fill="{INK}"/>'
    s = svg._svg(x0 + n * cw + 10, ya + rh + 10, b_)
    return sized(s, size)


def ejumps(start, jumps, ask=(), ask_jump=(), w=640, fs=32, back=False, size=4.5):
    """an empty number line (not to scale, as in the WRM slides): it starts at `start` and makes the jumps in order,
    each arc the same width with its label above ("+ 1", "− 0.33"). The number under each point is written in; values
    listed in `ask` (point indexes, 0 = start) are empty boxes; `ask_jump` are jump indexes whose label is a box.
    back: the line is read right to left (subtraction): the start is on the right."""
    n = len(jumps)
    x0, x1, y = 70, w - 70, 130
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    if back:
        xs = xs[::-1]
    vals = [start]
    for lab, v in jumps:
        vals.append(v)
    b = (f'<line x1="{x0 - 30}" y1="{y}" x2="{x1 + 30}" y2="{y}" stroke="{INK}" stroke-width="3.4"/>')
    write = False
    for i, (x, v) in enumerate(zip(xs, vals)):
        b += f'<line x1="{x:.1f}" y1="{y - 14}" x2="{x:.1f}" y2="{y + 14}" stroke="{INK}" stroke-width="3"/>'
        if i in ask:
            b += f'<rect data-cell="1" x="{x - 50:.1f}" y="{y + 22}" width="100" height="{fs * 1.6:.0f}" rx="6" fill="white" stroke="#555" stroke-width="2.4"/>'
            write = True
        else:
            b += _t(x, y + 26 + fs, v, fs)
    for j, (lab, v) in enumerate(jumps):
        xa, xc = xs[j], xs[j + 1]
        hgt = 52
        b += f'<path d="M{xa:.1f},{y - 8} Q{(xa + xc) / 2:.1f},{y - 8 - 2 * hgt} {xc:.1f},{y - 8}" fill="none" stroke="{BLU}" stroke-width="3.6"/>'
        d = 1 if xc > xa else -1
        b += f'<polygon points="{xc:.1f},{y - 6} {xc - 14 * d:.1f},{y - 16} {xc - 4 * d:.1f},{y - 22}" fill="{BLU}"/>'
        if j in ask_jump:
            b += f'<rect data-cell="1" x="{(xa + xc) / 2 - 56:.1f}" y="{y - 8 - hgt - fs * 1.7:.1f}" width="112" height="{fs * 1.5:.0f}" rx="6" fill="white" stroke="#555" stroke-width="2.4"/>'
            write = True
        else:
            b += _t((xa + xc) / 2, y - hgt - 18, lab, fs, BLU)
    s = svg._svg(w, y + 40 + fs * 1.6, b)
    return sized(s, size) if write else nc(s)


def kgroups(specs, s=50, per=3, fs=36, gap=36):
    """K: groups of pictures side by side, each in a light box with its letter under it. specs = [(kind, n, letter)]."""
    from defs._yb01 import group
    from defs._yb54 import lettered
    pics = []
    rows = max((n + per - 1) // per for _, n, _ in specs)
    for kind, n, _ in specs:
        g = group(kind, n, s=s, per=per)
        m = __import__("re").search(r'width="([\d.]+)" height="([\d.]+)"', g)
        w_, h_ = float(m.group(1)), float(m.group(2))
        inner = __import__("re").sub(r'^<svg[^>]*>|</svg>$', '', g.strip())
        W_, H_ = per * (s + 10) + 22, rows * (s + 10) + 22
        box = (f'<rect data-cell="0" x="2" y="2" width="{W_ - 4}" height="{H_ - 4}" rx="14" fill="#f4f8fc" stroke="#9fb3c8" stroke-width="2.4"/>'
               f'<g transform="translate({(W_ - w_) / 2:.1f},{(H_ - h_) / 2:.1f})">{inner}</g>')
        pics.append(svg._svg(W_, H_, box))
    return nc(lettered(pics, letters=[l for _, _, l in specs], gap=gap, fs=fs))


def trains(ns, s=40, gap=22, fs=40, cols=(GRN, YEL, BLU), nums=True, blank_row=None):
    """K: cube trains, one row per number, lined up on the left (to compare lengths); the number at the right end.
    blank_row: a row index drawn as an empty dashed outline of 10 cubes (students draw their own train)."""
    n = len(ns)
    mx = max(max(ns), 1)
    lw = 0
    b = ""
    for i, k in enumerate(ns):
        y = 6 + i * (s + gap)
        if i == blank_row:
            b += f'<rect data-cell="0" x="8" y="{y}" width="{10 * s}" height="{s}" rx="6" fill="white" stroke="#9fb3c8" stroke-width="2.4" stroke-dasharray="8 6"/>'
            continue
        for j in range(k):
            b += f'<rect data-cell="0" x="{8 + j * s}" y="{y}" width="{s}" height="{s}" fill="{cols[i % len(cols)]}" stroke="{INK}" stroke-width="2"/>'
        if nums:
            b += _t(8 + k * s + 30, y + s / 2 + fs * 0.36, k, fs)
    W_ = 8 + (10 if blank_row is not None else mx) * s + (70 if nums else 10)
    return nc(svg._svg(W_, 12 + n * (s + gap) - gap, b))


_SF = __import__("re").compile(r'<span class="sfrac"><span class="fn">(\d+)</span><span class="fd">(\d+)</span></span>')


def unstack(L):
    """write given fractions (stacked HTML spans with digits only) back as plain "n/d" text in every problem, warm-up
    and check: the sheet and the slides both stack plain "n/d" text, but the slides drop the HTML spans (they show
    "17 20"). Fractions with an answer box stay as HTML (the sheet needs the box stacked)."""
    fix = lambda s: _SF.sub(r"\1/\2", s) if isinstance(s, str) else s
    for sec in ("prereq", "ido", "wedo", "youdo", "exit"):
        for p in L[sec]:
            for k in ("q", "work", "prompt"):
                if k in p: p[k] = fix(p[k])
    for w in L.get("warm4", []):
        w["q"] = fix(w["q"])
    for row in L.get("warm", []):
        for side in ("low", "high"):
            if side in row: row[side]["q"] = fix(row[side]["q"])
    return L
