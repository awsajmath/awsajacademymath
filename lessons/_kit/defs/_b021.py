"""Shared helpers for the G4 W16 fraction-multiplication lessons (WRM Y5 Spring Block 2 Steps 1 to 4):
Multiply a unit fraction by an integer, Multiply a non-unit fraction by an integer, Multiply a mixed number by an
integer, Calculate a fraction of a quantity.
Not a lesson (the leading underscore keeps it from auto-loading). Builds on defs/_b014.py (equation rows E, fraction
bars, tool setups, mixed number tokens) and defs/_cc_b5.py (teacher wording P, guide, finish5, warm_note).
Pictures: fraction bars to shade, number lines with equal jumps, a part-whole tree for a mixed number, a bar model
with the whole on top (fraction of an amount), counters shared into equal groups."""
import math
import svg
from lessons import BOX, SBOX, _gd, choices  # noqa: F401
from defs._b014 import (xeq, fbars, R, cards2, bubble, row, C1, C2, C3, C4, C5, guide, finish5, warm_note,  # noqa: F401
                        rect_sides, frame, vis, T, INK, M, MIX, NAME, FB, FL, NL, PW, MC, grid_rect, AR3)
from defs._g4_fractions_b import nline  # noqa: F401
from defs._g4_fractions import _tok, _tok_w
from defs._g3_fractions import pwf  # noqa: F401
from defs._cc_b5 import P as _P
import wordbank as W

RED = "#C0392B"


def E(*items, fs=44, gap=10):
    """an equation row (defs/_b014.E) cropped to its fractions: no empty band above and below, so the sheet can
    print 3 rows of working in a smaller cell."""
    import re
    s = xeq(list(items), fs=fs, gap=gap)
    cy = fs * 1.3 + 4
    y0 = round(cy - fs * 1.05 - 10)
    h = round(2 * (fs * 1.05 + 10))
    W_ = re.search(r'viewBox="0 0 ([\d.]+) [\d.]+"', s).group(1)
    return re.sub(r'viewBox="0 0 [\d.]+ [\d.]+" width="([\d.]+)" height="[\d.]+"',
                  f'viewBox="0 {y0} {W_} {h}" width="\\1" height="{h}"', s, count=1)

# Arabic key words (key words only) from the word bank. "quantity" is not in the word bank: written here, flagged for Tim.
AR4 = dict(AR3)
for _t in ["integer", "unit fraction", "non-unit fraction", "numerator", "denominator", "multiply", "divide", "mixed number",
           "improper fraction", "repeated addition", "whole number", "partition", "equal parts", "bar model", "number line",
           "fraction", "product", "total"]:
    if W.ar(_t):
        AR4[_t] = f"{W.ar(_t)} ({W.translit(_t)})"
AR4.setdefault("quantity", "كمية (kammiyya)")


def _arabic(ar):
    return "Arabic: " + ", ".join(f"{w} {AR4[w]}" for w in ar) + "."


def P(intro, point, steps, say, student, ell, tier2, watch, tools, ar=(), tell=None, **kw):
    """_cc_b5.P with this batch's Arabic list."""
    if ar:
        ell = ell.rstrip(".") + ". " + _arabic(ar)
    return _P(intro, point, steps, say, student, ell, tier2, watch, tools, tell=tell, **kw)


def learn_note(words, point, say, student, tier2, watch, ar=()):
    ell = "Say each word. Students repeat. Point to the picture."
    if ar:
        ell += " " + _arabic(ar)
    return _gd(intro=f"In this part we learn 3 words: {', '.join(words)}.", point=point,
               steps=["Say each word. Students repeat it.", "Point to the picture for each word.", "Read the rule together.",
                      "Say the stem: choral, partner, alone."],
               say=say, student=student, ell=ell, tier2=tier2, watch=watch)


# ---------------------------------------------------------------- text
def nm(d):
    return NAME.get(d, f"{d}ths")


def mx(w, n, d):
    if n == 0:
        return str(w)
    return f"{w} {n}/{d}" if w else f"{n}/{d}"


def mixed(n, d):
    """n/d as a mixed number text (no simplifying)."""
    return mx(n // d, n % d, d)


def fpos(i, d):
    """a point i/d on a number line as text: 0, 1/4, 1, 1 1/4."""
    return mixed(i, d) if i else "0"


# ---------------------------------------------------------------- tools (TOOLS_SPEC.md)
def hops(k, n, d):
    """number line tool jumps: k equal jumps of n/d from 0."""
    return [[fpos(i * n, d), fpos((i + 1) * n, d), f"+{n}/{d}"] for i in range(k)]


def NLJ(k, n, d):
    """number line tool with k jumps of n/d from 0."""
    return NL(d, max(1, math.ceil(k * n / d)), 0, jumps=hops(k, n, d))


def EQ(groups, each, item=None):
    d = {"k": "equalgroups", "groups": groups, "each": each, "total": groups * each}
    if item:
        d["item"] = item
    return d


def SH(total, groups, unit=""):
    """bar model tool: share a total into equal groups."""
    d = {"k": "barmodel", "mode": "share", "total": total, "groups": groups, "each": total // groups}
    if unit:
        d["unit"] = unit
    return d


def CT(n, rows=None):
    d = {"k": "counters", "n": n, "color": "red"}
    if rows:
        d["rows"] = rows
    return d


def PV(digits):
    return {"k": "pvchart", "cols": ["T", "O"] if digits < 100 else ["H", "T", "O"], "digits": digits}


# ---------------------------------------------------------------- pictures
def col(*svgs, gap=10):
    """Pictures one under another, centered, drawn as groups (not nested svgs) so the sheet finds every write-in cell
    when it sizes the picture. Keeps data-write if any part has it."""
    import re
    dims = [(float(re.search(r'width="([\d.]+)"', x).group(1)), float(re.search(r'height="([\d.]+)"', x).group(1))) for x in svgs]
    W_ = max(w for w, _ in dims)
    parts, y = "", 0
    for sv, (w, h) in zip(svgs, dims):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', sv)
        vx, vy = (float(v) for v in re.search(r'viewBox="([-\d.]+) ([-\d.]+)', sv).groups())
        parts += f'<g transform="translate({(W_ - w) / 2 - vx:.1f},{y - vy:.1f})">{inner}</g>'
        y += h + gap
    out = svg._svg(round(W_), round(y - gap), parts)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if any('data-write' in x for x in svgs) else out


def bar(d, k=0, nb=None, unit=380, h=54, write=None, lab=None):
    """one row of fraction bars (d parts each), k parts shaded. No label unless lab is given. write: room to shade."""
    nb = nb or max(1, math.ceil(k / d))
    r = R(d, k, nb=nb, lab=lab)
    w = (k == 0) if write is None else write
    # unshaded parts are near-white: they are parts to shade, not write-in cells (the sheet sizes pictures by its cells)
    return fbars([r], unit=unit, h=h, label=lab is not None, write=w, bgap=16).replace('fill="white"', 'fill="#fefefe"')


def jumps(k, n, d, hi=None, w=560, fs=26, labels="ends", show=True):
    """a number line 0 to hi in 1/d steps with k jumps of n/d (show=False: no jumps, students draw them)."""
    hi = hi or max(1, math.ceil(k * n / d))
    pal = [C1, C2]
    hp = [(n, pal[i % 2], "") for i in range(k)] if show else ()
    s = nline(d, hi=hi, w=w, fs=fs, labels=labels, hops=hp)
    if not show:
        return s.replace('<svg ', '<svg data-write="1" ', 1)
    import re
    y0 = round(fs * 2.6 + 70 - (30 + min(30, n * 6)) - 12)          # crop the empty band above the jumps
    W_, H_ = (float(v) for v in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups())
    return s.replace(f'viewBox="0 0 {W_:g} {H_:g}" width="{W_:g}" height="{H_:g}"',
                     f'viewBox="0 {y0} {W_:g} {H_ - y0:g}" width="{W_:g}" height="{H_ - y0:g}"', 1)


def radd(k, n, d, fs=40, ans=True):
    """repeated addition row n/d + n/d + ... (k times) = __/d."""
    items = []
    for i in range(k):
        items += [(n, d), "+"]
    items = items[:-1] + (["=", (None, d)] if ans else [])
    return E(*items, fs=fs, gap=8)


def tree(w, n, d, k, fs=30, r=62):
    """part-whole tree for w n/d × k: the mixed number on top, its whole number and fraction below, each with '× k'."""
    W_ = 2 * r * 2 + 120 + 200
    cx, cy = W_ / 2 - 60, r + 6
    lx, rx, by = cx - r - 70, cx + r + 70, cy + 2.7 * r
    body = (f'<line x1="{cx}" y1="{cy}" x2="{lx}" y2="{by}" stroke="{INK}" stroke-width="2.4"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{rx}" y2="{by}" stroke="{INK}" stroke-width="2.4"/>')

    def circ(x, y, it, fill):
        tw = _tok_w(it, fs)
        return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2.4"/>'
                + _tok(x - tw / 2, y, it, fs))
    body += circ(cx, cy, ("m", w, n, d), "#fff8e1")
    body += circ(lx, by, str(w), "white") + circ(rx, by, (n, d), "white")
    for x in (lx, rx):
        body += T(x + r + 12, by + fs * 0.45, f"× {k}", fs * 1.05, "700", RED, "start")
    return svg._svg(round(rx + r + 20 + fs * 2.4), round(by + r + 6), body)


def mxw(w, n, d, k, fs=42, first="mixed", unit=None):
    """write-in working for w n/d × k by partitioning: whole numbers, fractions, (convert), answer."""
    l1 = [str(w), "×", str(k), "=", "box"]
    l2 = [(n, d), "×", str(k), "=", (None, d)]
    if n * k >= d:
        l2 += ["=", MIX(d)]
    l3 = ["=", MIX(d)] + ([unit] if unit else [])
    return col(wline(l1, fs), E(*l2, fs=fs, gap=6), E(*l3, fs=fs, gap=6), gap=0)


def wline(items, fs=46, gap=6):
    """an equation row of whole numbers only (no fractions): E cropped to the height of its boxes."""
    import re
    s = xeq(list(items), fs=fs, gap=gap)
    cy = fs * 1.3 + 4
    y0, h = round(cy - fs * 0.95), round(fs * 1.9)
    W_ = re.search(r'viewBox="0 0 ([\d.]+) [\d.]+"', s).group(1)
    return re.sub(r'viewBox="0 0 [\d.]+ [\d.]+" width="([\d.]+)" height="[\d.]+"',
                  f'viewBox="0 {y0} {W_} {h}" width="\\1" height="{h}"', s, count=1)


def qbar(total, d, k=0, vals=None, write=False, unit=560, h=74, fs=34, lab=None):
    """a bar model for a fraction of an amount: the whole (total) over a bracket on top, the bar cut into d equal parts,
    k parts shaded. vals: text in each part ('box' = a write-in box), lab: text under the shaded parts (e.g. '?')."""
    x0, top = 12, fs * 1.5 + 18
    cw = unit / d
    body = (f'<path d="M{x0},{top - 4} L{x0},{top - 16} L{x0 + unit},{top - 16} L{x0 + unit},{top - 4}" fill="none" '
            f'stroke="{INK}" stroke-width="2.4"/>' + T(x0 + unit / 2, fs * 1.1, str(total), fs * 1.15, "700"))
    for i in range(d):
        fill = C2 if i < k else "#fefefe"
        body += f'<rect x="{x0 + i * cw:.1f}" y="{top}" width="{cw:.1f}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="2.2"/>'
        v = vals[i] if vals else None
        if v == "box":
            bw = min(cw - 12, fs * 1.8)
            body += (f'<rect x="{x0 + i * cw + (cw - bw) / 2:.1f}" y="{top + (h - fs * 1.4) / 2:.1f}" width="{bw:.1f}" '
                     f'height="{fs * 1.4:.1f}" rx="3" fill="white" stroke="{INK}" stroke-width="2"/>')
        elif v:
            body += T(x0 + i * cw + cw / 2, top + h / 2 + fs * 0.36, str(v), fs, "700")
    body += f'<rect x="{x0}" y="{top}" width="{unit}" height="{h}" fill="none" stroke="{INK}" stroke-width="3"/>'
    H = top + h + 8
    if lab and k:
        y = top + h + 8
        body += (f'<path d="M{x0},{y + 4} L{x0},{y + 16} L{x0 + k * cw:.1f},{y + 16} L{x0 + k * cw:.1f},{y + 4}" fill="none" '
                 f'stroke="{RED}" stroke-width="2.4"/>' + T(x0 + k * cw / 2, y + 18 + fs * 1.1, lab, fs, "700", RED))
        H = y + 22 + fs * 1.3
    s = mark(svg._svg(round(unit + 2 * x0), round(H), body))
    return s.replace('<svg ', '<svg data-write="1" ', 1) if (write or (vals and "box" in vals)) else s


def dots(n, per_row=None, r=15, gap=12, color="#e0473c"):
    """n counters in rows."""
    per_row = per_row or n
    rows = math.ceil(n / per_row)
    body = ""
    for i in range(n):
        x = 6 + r + (i % per_row) * (2 * r + gap)
        y = 6 + r + (i // per_row) * (2 * r + gap)
        body += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="1.6"/>'
    return svg._svg(round(12 + per_row * (2 * r + gap) - gap), round(12 + rows * (2 * r + gap) - gap), body)


def groups(g, each=0, per_row=None, r=14, gap=10, box_w=None, box_h=None, shade=0, write=None):
    """g group boxes side by side, each with `each` counters (each=0: empty boxes to draw in). shade: the first
    `shade` boxes get a light fill (the parts we take)."""
    per_row = per_row or max(1, min(each, 3)) if each else 3
    rows = math.ceil(each / per_row) if each else 2
    bw = box_w or (per_row * (2 * r + gap) + gap + 8)
    bh = box_h or (rows * (2 * r + gap) + gap + 8)
    body = ""
    for j in range(g):
        x0 = 6 + j * (bw + 16)
        fill = "#fff0a8" if j < shade else "#fefefe"
        body += f'<rect x="{x0}" y="6" width="{bw}" height="{bh}" rx="10" fill="{fill}" stroke="#7a5aa8" stroke-width="2.6"/>'
        for i in range(each):
            cx = x0 + (bw - (per_row * (2 * r + gap) - gap)) / 2 + r + (i % per_row) * (2 * r + gap)
            cy = 6 + (bh - (rows * (2 * r + gap) - gap)) / 2 + r + (i // per_row) * (2 * r + gap)
            body += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="#e0473c" stroke="{INK}" stroke-width="1.6"/>'
    s = svg._svg(round(12 + g * (bw + 16) - 16), round(bh + 12), body)
    w = (each == 0) if write is None else write
    return s.replace('<svg ', '<svg data-write="1" ', 1) if w else s


def array(rows, cols, r=15, gap=12, split=None):
    """an array of counters; split = column count after which a dashed line splits the array into equal groups."""
    body = ""
    for i in range(rows):
        for j in range(cols):
            x = 6 + r + j * (2 * r + gap)
            y = 6 + r + i * (2 * r + gap)
            body += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e0473c" stroke="{INK}" stroke-width="1.6"/>'
    W_ = 12 + cols * (2 * r + gap) - gap
    H_ = 12 + rows * (2 * r + gap) - gap
    if split:
        for c in range(split, cols, split):
            x = 6 + c * (2 * r + gap) - gap / 2
            body += f'<line x1="{x}" y1="0" x2="{x}" y2="{H_}" stroke="{INK}" stroke-width="2.4" stroke-dasharray="7 5"/>'
    return svg._svg(round(W_), round(H_), body)


def ofw(n, d, total, fs=42, unit=None):
    """write-in working for n/d of total: '÷ denominator' line, '× numerator' line (unit fractions: one line)."""
    u = [unit] if unit else []
    l1 = [str(total), "÷", str(d), "=", "box"]
    if n == 1:
        return mark(col(wline(l1, fs), E((1, d), "of", str(total), "=", "box", *u, fs=fs, gap=8), gap=4))
    l2 = ["box", "×", str(n), "=", "box"]
    return mark(col(wline(l1, fs), wline(l2, fs), E((n, d), "of", str(total), "=", "box", *u, fs=fs, gap=8), gap=4))


def mark(s, k=2):
    """mark the first k write-in boxes as the picture's cells (data-cell): the sheet sizes the picture by them and
    does not take a row of equal boxes for a number track (which would force the whole page width)."""
    import re
    n = [0]

    def f(m):
        if n[0] >= k:
            return m.group(0)
        n[0] += 1
        return m.group(0).replace('<rect ', '<rect data-cell="1" ', 1)
    return re.sub(r'<rect [^>]*fill="white"[^>]*stroke="#222"[^>]*>', f, s)


def fw(k, n, d, first="int", fs=46, unit=None, mix=None):
    """write-in working for k × n/d (first='int') or n/d × k: one row '= __/d'; when the answer is over 1 (or mix=True)
    a second row '= __ __/d' for the mixed number."""
    a, b = (str(k), (n, d)) if first == "int" else ((n, d), str(k))
    u = [unit] if unit else []
    over = (k * n >= d) if mix is None else mix
    if not over:
        return E(a, "×", b, "=", (None, d), *u, fs=fs, gap=8)
    return col(E(a, "×", b, "=", (None, d), fs=fs, gap=8), E("=", MIX(d), *u, fs=fs, gap=8), gap=0)


def gbar(d, n, k, unit=380, h=54):
    """fraction bars in d parts with k groups of n parts shaded, the groups in turn blue and orange (k × n/d)."""
    segs = [(n, C1 if i % 2 == 0 else C2) for i in range(k)]
    r = R(d, n * k, segs=segs, nb=max(1, math.ceil(n * k / d)))
    return fbars([r], unit=unit, h=h, label=False, bgap=16).replace('fill="white"', 'fill="#fefefe"')


def hrow(*svgs, gap=30):
    """Pictures side by side, centered vertically, drawn as groups (see col)."""
    import re
    dims = [(float(re.search(r'width="([\d.]+)"', x).group(1)), float(re.search(r'height="([\d.]+)"', x).group(1))) for x in svgs]
    H_ = max(h for _, h in dims)
    parts, x = "", 0
    for sv, (w, h) in zip(svgs, dims):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', sv)
        vx, vy = (float(v) for v in re.search(r'viewBox="([-\d.]+) ([-\d.]+)', sv).groups())
        parts += f'<g transform="translate({x - vx:.1f},{(H_ - h) / 2 - vy:.1f})">{inner}</g>'
        x += w + gap
    out = svg._svg(round(x - gap), round(H_), parts)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if any('data-write' in s for s in svgs) else out
