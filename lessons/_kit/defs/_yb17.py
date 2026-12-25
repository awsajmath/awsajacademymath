"""Shared helpers for year batch yb17 (G4 W14: WRM Y5 Autumn Block 4 Steps 10 to 13 and Y5 Summer Block 3 Step 9;
G5 W14: WRM Y6 Autumn Block 3 Steps 1 to 5). Not a lesson (name starts with _).
Big, plain pictures for SPED / ELL students: fraction bars that line up, equivalence arrows (× the same number
top and bottom), double number lines, decimal sequences as boxes with jumps, and the 4-box spaced warm-up."""
import re
import svg
from lessons import BOX, SBOX, choices, _gd  # noqa: F401
from defs._cc_b5 import finish, warm_guide, N, guide, learn_guide, calc, frame, vis  # noqa: F401
from defs._g4_fractions_b import xeq, fbars, R, nline, col, row, C1, C2, C3, C4, C5, order_row  # noqa: F401
from defs.g4_recognise_equivalent_fractions import _frac, _box, F

INK = "#222"
RED = "#C0392B"
BLUE = "#1f4e8c"
GRN = "#2e7d32"


def W(s):
    """mark a picture students write into."""
    return s if 'data-write' in s[:200] else s.replace('<svg ', '<svg data-write="1" ', 1)


def T(x, y, t, fs=26, w="700", fill=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{F}" font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


def stack(top, bottom, gap=18):
    """picture big on top, the number sentence under it (Tim, 24 Nov)."""
    return col(top, bottom, gap=gap)


# ---------------------------------------------------------------- equivalence arrows
def scale(n, d, f, n2="?", d2="?", op="×", fs=44, show_f=True):
    """n/d = n2/d2 with a curved arrow over the numerators and under the denominators, each labeled 'op f'.
    n2/d2 = None draws a write-in box; '?' fills in the right value. show_f=False puts boxes on the arrows."""
    if n2 == "?":
        n2 = n * f if op == "×" else n // f
    if d2 == "?":
        d2 = d * f if op == "×" else d // f
    gap = 150
    xa, xb = 70, 70 + gap
    cy = 120
    body = _frac(xa, cy, n, d, fs) + _frac(xb, cy, n2, d2, fs)
    body += T((xa + xb) / 2, cy + fs * 0.36, "=", fs)
    lab = f"{op} {f}" if show_f else None
    for top in (True, False):
        y0 = cy - fs * 1.05 if top else cy + fs * 1.05
        yc = y0 - 52 if top else y0 + 52
        body += (f'<path d="M {xa + 6:.1f} {y0:.1f} Q {(xa + xb) / 2:.1f} {yc:.1f} {xb - 10:.1f} {y0:.1f}" fill="none" '
                 f'stroke="{RED}" stroke-width="3.5"/>')
        ah = y0 + (-4 if top else 4)
        body += (f'<polygon points="{xb - 4:.1f},{ah + (6 if top else -6):.1f} {xb - 22:.1f},{ah - (2 if top else -2):.1f} '
                 f'{xb - 8:.1f},{ah - (14 if top else -14):.1f}" fill="{RED}"/>')
        ly = (yc + y0) / 2 + (-8 if top else 22)
        if lab:
            body += T((xa + xb) / 2, ly, lab, 28, "700", RED)
        else:
            body += _box((xa + xb) / 2 - 36, ly - 26, 72, 38)
    s = svg._svg(xb + 70, 240, body)
    return W(s) if (n2 is None or d2 is None or not show_f) else s


# ---------------------------------------------------------------- decimal sequences
def seq(terms, steps=None, fs=40, bw=None, bh=74, gap=64, step_fs=24):
    """a sequence as a row of term boxes with jump arrows between; None = blank box to write in.
    steps: labels for the jumps ('+ 0.2'); None in the list = blank label box; a single string labels every jump."""
    n = len(terms)
    if isinstance(steps, str) or steps is None:
        steps = [steps] * (n - 1)
    bw = bw or max(118, max(len(str(t)) for t in terms if t is not None) * fs * 0.62 + 30)
    top = 72
    body = ""
    write = False
    for i, t in enumerate(terms):
        x = 6 + i * (bw + gap)
        fill = "#ffffff" if t is None else "#eef5fc"
        cell = ' data-cell="1"' if t is None else ''
        body += f'<rect x="{x:.1f}" y="{top}" width="{bw:.1f}" height="{bh}" rx="10" fill="{fill}" stroke="{INK}" stroke-width="3"{cell}/>'
        if t is None:
            write = True
        else:
            body += T(x + bw / 2, top + bh / 2 + fs * 0.36, t, fs)
        if i < n - 1:
            a, b = x + bw * 0.62, x + bw + gap + bw * 0.38
            body += (f'<path d="M {a:.1f} {top - 4} Q {(a + b) / 2:.1f} {top - 58} {b:.1f} {top - 4}" fill="none" stroke="{RED}" '
                     f'stroke-width="3.2"/><polygon points="{b:.1f},{top - 2} {b - 14:.1f},{top - 10} {b - 4:.1f},{top - 20}" fill="{RED}"/>')
            lab = steps[i]
            if lab is None and steps != [None] * (n - 1):
                write = True
                body += _box((a + b) / 2 - 44, 2, 88, 40)
            elif lab:
                body += T((a + b) / 2, 30, lab, step_fs + 2, "700", RED)
    Wd = 12 + n * bw + (n - 1) * gap
    s = svg._svg(round(Wd), top + bh + 8, body)
    return W(s) if write else s


def dline(lo, hi, step, marks=(), jumps=(), labels="ends", fs=24, Wd=620, blank=(), dp=1):
    """a decimal number line lo..hi with tick marks every `step`; labels 'ends', 'all' or a list of values;
    marks: values with an orange dot; jumps: [(a, b, label)] red arcs above (label None = write-in box);
    blank: values with a write-in box under the check mark."""
    n = round((hi - lo) / step)
    x0, x1 = 30, Wd - 30
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    y = 96 if jumps else 40
    body = f'<line x1="{x0 - 14}" y1="{y}" x2="{x1 + 14}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    fmt = lambda v: f"{v:.{dp}f}"
    write = False
    for i in range(n + 1):
        v = round(lo + i * step, 4)
        x = X(v)
        whole = abs(v - round(v)) < 1e-9
        body += f'<line x1="{x:.1f}" y1="{y - (16 if whole else 11)}" x2="{x:.1f}" y2="{y + (16 if whole else 11)}" stroke="{INK}" stroke-width="{3 if whole else 2}"/>'
        show = labels == "all" or (labels == "ends" and i in (0, n)) or (isinstance(labels, (list, tuple, set)) and any(abs(v - L) < 1e-9 for L in labels))
        if any(abs(v - b) < 1e-9 for b in blank):
            write = True
            body += _box(x - 34, y + 20, 68, 38)
        elif show:
            body += T(x, y + 26 + fs, fmt(v), fs)
    for a, b, lab in jumps:
        xa, xb = X(a), X(b)
        body += (f'<path d="M {xa + 2:.1f} {y - 6} Q {(xa + xb) / 2:.1f} {y - 70} {xb - 2:.1f} {y - 6}" fill="none" stroke="{RED}" stroke-width="3"/>'
                 f'<polygon points="{xb:.1f},{y - 4} {xb - 13:.1f},{y - 12} {xb - 4:.1f},{y - 20}" fill="{RED}"/>')
        if lab is None:
            write = True
            body += _box((xa + xb) / 2 - 36, 2, 72, 36)
        else:
            body += T((xa + xb) / 2, 30, lab, fs - 2, "700", RED)
    for v in marks:
        body += f'<circle cx="{X(v):.1f}" cy="{y}" r="9" fill="#f39c34" stroke="{INK}" stroke-width="1.5"/>'
    s = svg._svg(Wd, y + 30 + fs + 12, body)
    return W(s) if write else s


def pvdec(rows, cols=("O", "t"), heads=None, cw=120, rh=78, fs=44):
    """a place value chart (ones, tenths, hundredths) with digits; a row is a tuple of digits ('' = empty, None = box)."""
    heads = heads or {"T": "Tens", "O": "Ones", "t": "Tenths", "h": "Hundredths"}
    nc = len(cols)
    hh = 46
    body = ""
    for j, c in enumerate(cols):
        x = 6 + j * cw
        body += f'<rect x="{x}" y="6" width="{cw}" height="{hh}" fill="#dcebfa" stroke="{INK}" stroke-width="2"/>'
        body += T(x + cw / 2, 38, heads[c], 22 if len(heads[c]) < 9 else 18)
    for i, r in enumerate(rows):
        y = 6 + hh + i * rh
        for j, dg in enumerate(r):
            x = 6 + j * cw
            body += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2"/>'
            if dg is None:
                body += _box(x + cw / 2 - 26, y + 14, 52, rh - 28)
            elif dg != "":
                body += T(x + cw / 2, y + rh / 2 + fs * 0.36, dg, fs)
    # decimal point line between ones and tenths
    if "O" in cols and "t" in cols:
        j = cols.index("t")
        x = 6 + j * cw
        body += f'<line x1="{x}" y1="6" x2="{x}" y2="{6 + hh + len(rows) * rh}" stroke="{INK}" stroke-width="4"/>'
    s = svg._svg(12 + nc * cw, 12 + hh + len(rows) * rh, body)
    return W(s) if any(None in r for r in rows) else s


# ---------------------------------------------------------------- factor lists (simplifying)
def flist(n, factors, fs=30, ring=(), lab=None, w=None):
    """'Factors of 12: 1 2 3 4 6 12' as a row of small circles; ring = factors drawn with a red ring."""
    lab = lab or f"Factors of {n}:"
    lw = len(lab) * fs * 0.5 + 16
    cw = fs * 1.7
    body = T(6, fs * 1.25, lab, fs * 0.8, "700", BLUE, "start")
    for i, f_ in enumerate(factors):
        x = lw + i * cw + cw / 2
        if f_ is None:
            body += _box(x - cw * 0.4, 6, cw * 0.8, fs * 1.3)
            continue
        body += T(x, fs * 1.25, f_, fs)
        if f_ in ring:
            body += f'<circle cx="{x:.1f}" cy="{fs * 0.95:.1f}" r="{fs * 0.72:.1f}" fill="none" stroke="{RED}" stroke-width="3"/>'
    s = svg._svg(round(w or lw + len(factors) * cw + 8), round(fs * 1.9), body)
    return W(s) if None in factors else s


def tools_fb(den, shaded, bars=None):
    d = {"k": "fractionbar", "den": den, "shaded": shaded}
    if bars:
        d["bars"] = bars
    return d


def tools_fl(dens, to=1, marks=None):
    d = {"k": "fractionlines", "dens": list(dens), "to": to}
    if marks:
        d["marks"] = marks
    return d


def tools_mx(whole, num, den, shape="square"):
    return {"k": "mixedfrac", "whole": whole, "num": num, "den": den, "shape": shape}


def tools_imp(num, den, shape="square"):
    return {"k": "mixedfrac", "num": num, "den": den, "shape": shape}


MC = lambda c, r=None: {"k": "multchart", "col": c, **({"row": r} if r else {})}


# ---------------------------------------------------------------- fraction text and note writers
from fractions import Fraction as Fr


def fs_(t):
    """(n, d) -> '3/4'; ('m', w, n, d) -> '2 3/4'; int -> '2'."""
    if isinstance(t, tuple) and t[0] == "m":
        return f"{t[1]} {t[2]}/{t[3]}"
    if isinstance(t, tuple):
        return f"{t[0]}/{t[1]}"
    return str(t)


def val(t):
    if isinstance(t, tuple) and t[0] == "m":
        return t[1] + Fr(t[2], t[3])
    if isinstance(t, tuple):
        return Fr(t[0], t[1])
    return Fr(t)


def mixed(n, d):
    """n/d (n >= d) as '1 3/6' text (not simplified)."""
    w, r = divmod(n, d)
    return f"{w}" if r == 0 else f"{w} {r}/{d}"


def conv(a, b):
    """two fractions with related denominators -> (D, (x, D), (y, D), f, which) with which = 0 or 1 = the one changed."""
    d1, d2 = a[-1], b[-1]
    D = max(d1, d2)
    assert D % d1 == 0 and D % d2 == 0, (a, b)
    x, y = a[-2] * (D // d1), b[-2] * (D // d2)
    which = 0 if d1 < d2 else (1 if d2 < d1 else None)
    f = D // min(d1, d2)
    return D, x, y, f, which


def n_add(a, b, you=True, tools=None, watch=None, tell=None, tier2=None, ell=None, intro=None, point=None, steps=None, **kw):
    """note for a + b (fractions with related denominators; the total may pass 1)."""
    D, x, y, f, which = conv(a, b)
    s = x + y
    ch = [a, b][which] if which is not None else None
    conv_txt = f"{fs_(ch)} = {ch[-2] * f}/{D}" if ch else ""
    over = s > D
    ans = f"{s}/{D}" + (f" = {mixed(s, D)}" if over else "")
    pt = (f"{D} is a multiple of {ch[-1]}, so make both denominators {D}: {conv_txt}. " if ch else "") + \
         f"The parts are now the same size, so add the numerators: {x}/{D} + {y}/{D} = {ans}." + \
         (f" {s}/{D} is more than 1 whole." if over else "")
    st = [f"Look at the denominators: {a[-1]} and {b[-1]}."]
    if ch:
        st.append(f"Change {fs_(ch)} to {ch[-2] * f}/{D}: × {f} top and bottom.")
    st.append(f"Add the numerators: {x} + {y} = {s}. Keep {D}.")
    if over:
        st.append(f"{s}/{D} is more than 1. Write {mixed(s, D)}.")
    st = [f"{i + 1}. {t}" for i, t in enumerate(st)] if you else st
    d = dict(intro=intro or f"We find {fs_(a)} + {fs_(b)}.", point=point or pt, steps=steps or st,
             ell=ell or (f"Point to each denominator: “Same or different?” Frame: “I change {fs_(ch)} to {ch[-2] * f}/{D}.”" if ch
                         else "Frame: “The denominators are the same, so I add the numerators.”"),
             tier2=tier2 or (f"Line up the bars: split each 1/{ch[-1]} into {f} equal parts to see {conv_txt}." if ch
                             else f"Shade {x} then {y} parts on one bar of {D}."),
             watch=watch or f"Adding the denominators ({a[-2] + b[-2]}/{a[-1] + b[-1]}). Response: “Do the parts change size? No. The denominator stays {D}.”",
             tools=tools or [tools_fb(D, s), tools_fl(sorted({a[-1], b[-1]}), to=2 if over else 1)])
    if you:
        d["tell"] = tell or "“Make the denominators the same first. Then add the numerators.”"
    elif tell:
        d["tell"] = tell
    d.update(kw)
    return d


def n_gen(intro, point, steps, ell, tier2, watch, tools, you=True, tell=None, **kw):
    """a note written by hand; steps numbered for You Do."""
    if you:
        steps = [f"{i + 1}. {t}" for i, t in enumerate(steps)]
    d = dict(intro=intro, point=point, steps=steps, ell=ell, tier2=tier2, watch=watch, tools=tools)
    if tell:
        d["tell"] = tell
    d.update(kw)
    return d


def addbars(a, b, total=True, unit=None, h=46, fs=30, lab_total="box", split=False):
    """a over b as fraction bars of the same length (a blue, b orange), then (total=True) one bar in the common
    denominator with both shaded; lab_total 'box' = a write-in label. split=True draws a's bar already cut into
    the common denominator (so the equivalence shows)."""
    D, x, y, f, which = conv(a, b)
    s = x + y
    nb = max(1, -(-s // D))
    unit = unit or (300 if nb == 1 else 170)
    rows = []
    for t, c, k in ((a, C1, x), (b, C2, y)):
        if split and t[-1] != D:
            rows.append(R(D, k, fill=c, lab=(t[-2], t[-1])))
        else:
            rows.append(R(t[-1], t[-2], fill=c, lab=(t[-2], t[-1])))
    if total:
        rows.append(R(D, s, segs=[(x, C1), (y, C2)], lab=lab_total, nb=nb))
    return fbars(rows, unit=unit, h=h, fs=fs, write=bool(total and lab_total == "box"))


def bar1(d, k, segs=None, unit=320, h=50, fs=30, lab=None, nb=None):
    r = R(d, k, segs=segs, lab=lab, nb=nb) if segs else R(d, k, lab=lab, nb=nb)
    return fbars([r], unit=unit, h=h, fs=fs, label=lab is not None)


def rect_grid(cols, rows, cell=34, fill="#cfe3f7"):
    """a rectangle of unit squares (area by counting)."""
    b = ""
    for i in range(rows):
        for j in range(cols):
            b += f'<rect x="{6 + j * cell}" y="{6 + i * cell}" width="{cell}" height="{cell}" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>'
    b += f'<rect x="6" y="6" width="{cols * cell}" height="{rows * cell}" fill="none" stroke="{INK}" stroke-width="3"/>'
    return svg._svg(12 + cols * cell, 12 + rows * cell, b)


def wcompare(a, b, unit=240, h=40, fs=28):
    """warm-up: two fraction bars and a < > = circle row."""
    return col(fbars([R(a[1], a[0], fill=C1), R(b[1], b[0], fill=C2)], unit=unit, h=h, fs=fs), xeq([a, "o", b], fs=34), gap=8)


# ---------------------------------------------------------------- write-in cells for the sheet layout
_BOXRX = re.compile(r'(<rect\b[^>]*rx="[34]"[^>]*?)(\s*/>)')
_WHITE = re.compile(r'(<rect\b[^>]*fill="(?:white|#fff|#ffffff)"[^>]*?)(\s*/>)')


def mark(s):
    """mark the real write-in boxes (data-cell="1") so the sheet does not size the picture by the white parts of
    fraction bars; a picture with no write-in box gets data-cell="0" on its white parts."""
    if '<svg' not in s:
        return s
    if 'rx="3"' in s or 'rx="4"' in s or 'data-cell="1"' in s:
        s = _BOXRX.sub(lambda m: m.group(1) + ('' if 'data-cell' in m.group(1) else ' data-cell="1"') + m.group(2), s)
        return s
    return _WHITE.sub(lambda m: m.group(1) + ('' if 'data-cell' in m.group(1) else ' data-cell="0"') + m.group(2), s)


def markall(L):
    """apply mark() to every picture string in a lesson."""
    def fix(d):
        for k, v in list(d.items()):
            if isinstance(v, str) and '<svg' in v:
                d[k] = _mark_each(v)
    def _walk(x):
        if isinstance(x, dict):
            fix(x)
            for v in x.values():
                if isinstance(v, (dict, list)):
                    _walk(v)
        elif isinstance(x, list):
            for v in x:
                _walk(v)
    for key in ("warm4", "prereq", "intro", "ido", "wedo", "youdo", "exit"):
        if key in L:
            _walk(L[key])
    return L


def _mark_each(html):
    """mark() each top-level svg of an html string on its own."""
    out, pos, depth, start = [], 0, 0, None
    for m in re.finditer(r'<svg\b|</svg>', html):
        if m.group(0) == '<svg':
            if depth == 0:
                start = m.start()
            depth += 1
        else:
            depth -= 1
            if depth == 0 and start is not None:
                out.append(html[pos:start]); out.append(mark(html[start:m.end()])); pos = m.end(); start = None
    out.append(html[pos:])
    return ''.join(out)


def eqa(a, b, fs=40, mixed_line=False, given=False, conv_line=False):
    """the working for a + b as 2 short lines: '1/3 = □/6' then '□/6 + 1/6 = □/6' (same denominators: one line).
    mixed_line=True adds a third line '= □ □/D' for a total over 1. given=True prints the changed numerator."""
    D, x, y, f, which = conv(a, b)
    lines = []
    if which is not None:
        ch = [a, b][which]
        if conv_line:
            lines.append(xeq([(ch[-2], ch[-1]), "=", ((x if which == 0 else y), D) if given else (None, D)], fs=fs))
        A = (None, D) if which == 0 else (a[-2], a[-1])
        B = (None, D) if which == 1 else (b[-2], b[-1])
    else:
        A, B = (a[-2], a[-1]), (b[-2], b[-1])
    lines.append(xeq([A, "+", B, "=", (None, D)], fs=fs))
    if mixed_line:
        lines.append(xeq(["=", ("m", None, None, D)], fs=fs))
    return W(col(*lines, gap=4))


def times_bars(n1, v, n2, k, unit=70, h=52, fs=26, ask=True):
    """multiplicative comparison: n1 has a bar of v; n2 has k bars of v (the total under a brace is '?')."""
    lw = max(len(n1), len(n2)) * fs * 0.6 + 14
    body = T(lw - 10, 6 + h / 2 + fs * 0.36, n1, fs, "700", INK, "end")
    body += f'<rect x="{lw}" y="6" width="{unit}" height="{h}" fill="{C1}" stroke="{INK}" stroke-width="2.4"/>' + T(lw + unit / 2, 6 + h / 2 + fs * 0.36, v, fs)
    y2 = 6 + h + 18
    body += T(lw - 10, y2 + h / 2 + fs * 0.36, n2, fs, "700", INK, "end")
    for i in range(k):
        body += f'<rect x="{lw + i * unit}" y="{y2}" width="{unit}" height="{h}" fill="{C2}" stroke="{INK}" stroke-width="2.4"/>' + T(lw + i * unit + unit / 2, y2 + h / 2 + fs * 0.36, v, fs)
    yb = y2 + h + 8
    x1 = lw + k * unit
    body += f'<path d="M {lw} {yb} Q {lw} {yb + 14} {lw + 12} {yb + 14} L {x1 - 12} {yb + 14} Q {x1} {yb + 14} {x1} {yb}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>'
    if ask:
        body += T((lw + x1) / 2, yb + 44, "?", 30, "700", BLUE)
    return svg._svg(round(x1 + 10), round(yb + 54), body)


def padd(f1, f2, bars=True, split=False, total=True, prompt=None, conv_line=False, **kw):
    """an addition problem dict: the bars on top (if any), the short working below (a mixed-number line when the
    total passes 1)."""
    D, x, y, f, which = conv(f1, f2)
    d = dict(prompt=prompt or f"Find {fs_(f1)} + {fs_(f2)}.", work=vis(eqa(f1, f2, mixed_line=x + y > D, conv_line=conv_line)))
    if bars:
        d["svg"] = stack(addbars(f1, f2, total=total, split=split, lab_total=None) if bars is True else bars, eqa(f1, f2, mixed_line=x + y > D, conv_line=conv_line), gap=22)
        del d["work"]
    else:
        d["svg"] = eqa(f1, f2, mixed_line=x + y > D, conv_line=conv_line)
        del d["work"]
    d.update(kw)
    return d


# ---------------------------------------------------------------- mixed numbers
def M(w, n, d):
    return ("m", w, n, d)


def mrow(t, fill=C1):
    """one fbars row for a mixed number, a fraction or a whole number of wholes (t = ('w', k, d))."""
    if t[0] == "m":
        _, w, n, d = t
        return R(d, w * d + n, fill=fill, lab=t, nb=w + (1 if n else 0))
    if t[0] == "w":
        _, k, d = t
        return R(d, k * d, fill=fill, lab=None, nb=k)
    return R(t[1], t[0], fill=fill, lab=t)


def mixbars(*items, unit=None, h=38, fs=28):
    rows = [mrow(t, c) for t, c in zip(items, (C1, C2, C3))]
    nb = max(r.get("nb") or 1 for r in rows)
    unit = unit or max(60, min(220, round(400 / nb)))
    return fbars(rows, unit=unit, h=h, fs=fs, bgap=10)


def madd(a, b):
    """a (mixed) + b (int, fraction or mixed) -> (D, parts) where parts describe the working."""
    _, w1, n1, d1 = a
    if isinstance(b, int):
        return dict(kind="whole", W=w1 + b, n=n1, D=d1, s=n1)
    if b[0] == "m":
        _, w2, n2, d2 = b
    else:
        w2, (n2, d2) = 0, b
    D = max(d1, d2)
    x, y = n1 * (D // d1), n2 * (D // d2)
    s = x + y
    W0 = w1 + w2
    return dict(kind="frac", W0=W0, x=x, y=y, s=s, D=D, W=W0 + s // D, n=s % D, f1=D // d1, f2=D // d2, cross=s >= D)


def mtxt(w, n, d):
    return f"{w}" if n == 0 else (f"{n}/{d}" if w == 0 else f"{w} {n}/{d}")


def mwork(a, b, fs=38):
    """the working lines for a + b (a mixed)."""
    r = madd(a, b)
    _, w1, n1, d1 = a
    if r["kind"] == "whole":
        return W(xeq([a, "+", str(b), "=", ("m", None, None, d1)], fs=fs))
    D = r["D"]
    lines = []
    if b[0] == "m":
        _, w2, n2, d2 = b
        lines.append(xeq([str(w1), "+", str(w2), "=", "box"], fs=fs))
        lines.append(xeq([(n1, D) if d1 == D else (None, D), "+", (n2, D) if d2 == D else (None, D), "=", (None, D)], fs=fs))
        lines.append(xeq(["=", ("m", None, None, D)] + (["=", ("m", None, None, D)] if r["cross"] else []), fs=fs))
    else:
        n2, d2 = b
        lines.append(xeq([("m", w1, n1 if d1 == D else None, D), "+", (n2, D) if d2 == D else (None, D), "=", ("m", None, None, D)], fs=fs))
        if r["cross"]:
            lines.append(xeq(["=", ("m", None, None, D)], fs=fs))
    return W(col(*lines, gap=4))


def pmix(m1, m2, bars=True, prompt=None, **kw):
    bt = ("w", m2, m1[3]) if isinstance(m2, int) else m2
    d = dict(prompt=prompt or f"Find {fs_(m1)} + {fs_(m2)}.", work=vis(mwork(m1, m2)))
    if bars:
        d["svg"] = stack((mixbars(m1) if isinstance(m2, int) else mixbars(m1, bt)) if bars is True else bars, mwork(m1, m2), gap=22)
        del d["work"]
    else:
        d["svg"] = mwork(m1, m2)
        del d["work"]
    d.update(kw)
    return d


def ans_mix(a, b):
    r = madd(a, b)
    if r["kind"] == "whole":
        return mtxt(r["W"], r["n"], r["D"])
    _, w1, n1, d1 = a
    if b[0] == "m":
        _, w2, n2, d2 = b
        s = f"{w1} + {w2} = {r['W0']}; {r['x']}/{r['D']} + {r['y']}/{r['D']} = {r['s']}/{r['D']}"
    else:
        s = f"{mtxt(w1, r['x'], r['D'])} + {r['y']}/{r['D']}"
    s += f" = {mtxt(r['W0'], r['s'], r['D'])}" if not b[0] == "m" else f"; {mtxt(r['W0'], r['s'], r['D'])}"
    if r["cross"]:
        s += f" = {mtxt(r['W'], r['n'], r['D'])}"
    return s


def n_mix(a, b, you=True, tools=None, **kw):
    """note for a + b where a is a mixed number and b a whole number, a fraction or a mixed number."""
    r = madd(a, b)
    _, w1, n1, d1 = a
    A = fs_(a)
    if r["kind"] == "whole":
        Bt = str(b)
        pt = f"Break apart {A} into {w1} and {n1}/{d1}. Add the wholes: {w1} + {b} = {r['W']}. The fraction stays {n1}/{d1}. Answer {mtxt(r['W'], n1, d1)}."
        st = [f"Break apart: {A} = {w1} + {n1}/{d1}.", f"Add the wholes: {w1} + {b} = {r['W']}.", f"Keep {n1}/{d1}: write {mtxt(r['W'], n1, d1)}."]
        ell = f"Frame: “The whole is ___. The fraction is ___.” Point to {w1}, then to {n1}/{d1}."
        tier2 = f"Bars: {w1} full bars and {n1}/{d1}; add {b} more full bars, then count the full bars."
        watch = f"Adding {b} to the numerator ({w1} {n1 + b}/{d1}). Response: “{b} is wholes. Add it to the wholes.”"
        tl = tools or [tools_mx(r["W"], n1, d1), tools_fb(d1, r["W"] * d1 + n1)]
    else:
        D = r["D"]
        mixed2 = b[0] == "m"
        Bt = fs_(b)
        conv_t = []
        if d1 != D:
            conv_t.append(f"{n1}/{d1} = {r['x']}/{D}")
        bn, bd = (b[2], b[3]) if mixed2 else b
        if bd != D:
            conv_t.append(f"{bn}/{bd} = {r['y']}/{D}")
        ct = (" Make the denominators the same: " + ", ".join(conv_t) + ".") if conv_t else ""
        if mixed2:
            pt = (f"Break apart both. Wholes: {w1} + {b[1]} = {r['W0']}.{ct} Parts: {r['x']}/{D} + {r['y']}/{D} = {r['s']}/{D}. "
                  f"Recombine: {mtxt(r['W0'], r['s'], D)}.")
            st = [f"Add the wholes: {w1} + {b[1]} = {r['W0']}."]
        else:
            pt = f"Keep the whole {w1}.{ct} Add the parts: {r['x']}/{D} + {r['y']}/{D} = {r['s']}/{D}. Answer {mtxt(r['W0'], r['s'], D)}."
            st = [f"Keep the whole: {w1}."]
        if conv_t:
            st.append("Change: " + ", ".join(conv_t) + ".")
        st.append(f"Add the parts: {r['x']} + {r['y']} = {r['s']}. Keep {D}.")
        if r["cross"]:
            pt += f" {r['s']}/{D} is more than 1: {r['s']}/{D} = 1 {r['n']}/{D}, so the total is {mtxt(r['W'], r['n'], D)}." if r['n'] else \
                  f" {r['s']}/{D} = 1 whole, so the total is {r['W']}."
            st.append(f"{r['s']}/{D} = 1 {r['n']}/{D}. Write {mtxt(r['W'], r['n'], D)}.")
        else:
            st.append(f"Write {mtxt(r['W0'], r['s'], D)}.")
        ell = ("Frame: “I add the wholes. Then I add the parts.”" if mixed2 else "Frame: “The whole stays ___. I add the parts.”") + \
              (f" Point to the denominators: “same or different?”" if conv_t else "")
        tier2 = (f"Bars: shade the parts in two colors and count them on a bar of {D}." if not r["cross"] else
                 f"Bars of {D}: shade {r['s']} parts, ring {D} of them (1 whole), count the {r['n']} left.")
        watch = (f"Adding the denominators ({n1 + bn}/{d1 + bd}). Response: “The denominator names the parts. It stays {D}.”" if not r["cross"]
                 else f"Leaving {mtxt(r['W0'], r['s'], D)}. Response: “{r['s']}/{D} is more than 1. Make 1 more whole.”")
        if not mixed2 and not r["cross"] and d1 == D == bd:
            watch = f"Dropping the whole ({r['s']}/{D}). Response: “Where did the {w1} go? Keep the whole.”"
        tl = tools or [tools_mx(r["W"], r["n"], D), tools_fb(D, r["s"])]
    if you:
        st = [f"{i + 1}. {t}" for i, t in enumerate(st)]
    d = dict(intro=f"We find {A} + {Bt}.", point=pt, steps=st, ell=ell, tier2=tier2, watch=watch, tools=tl)
    if you:
        d["tell"] = "“Wholes with wholes. Parts with parts.”"
    d.update(kw)
    return d


def part_mixed(m, fs=40):
    """part-whole picture of a mixed number: the mixed number on top, its whole and its fraction below."""
    from defs._g4_fractions import _tok, _tok_w
    _, w, n, d = m
    Wd = 360
    top_w = _tok_w(m, fs) + 30
    body = f'<rect x="{(Wd - top_w) / 2:.1f}" y="6" width="{top_w:.1f}" height="{fs * 2.5:.1f}" rx="14" fill="#eef5fc" stroke="{INK}" stroke-width="3"/>'
    body += _tok((Wd - top_w) / 2 + 15, 6 + fs * 1.25, m, fs)
    y2 = 6 + fs * 2.5 + 60
    for cx, it in ((90, str(w)), (270, (n, d))):
        bw = _tok_w(it, fs) + 40
        body += f'<line x1="{Wd / 2:.1f}" y1="{6 + fs * 2.5:.1f}" x2="{cx}" y2="{y2}" stroke="{INK}" stroke-width="3"/>'
        body += f'<rect x="{cx - bw / 2:.1f}" y="{y2}" width="{bw:.1f}" height="{fs * 2.5:.1f}" rx="14" fill="#fff6dc" stroke="{INK}" stroke-width="3"/>'
        body += _tok(cx - _tok_w(it, fs) / 2, y2 + fs * 1.25, it, fs)
    return svg._svg(Wd, round(y2 + fs * 2.5 + 8), body)


# ---------------------------------------------------------------- decimal sequence notes and tools
def nl_dec(lo, hi, step, jumps=(), places=1):
    return {"k": "numberline", "from": lo, "to": hi, "step": step, "decimals": places, "jumps": [list(j) for j in jumps]}


def pv_dec(n, cols=("O", "t")):
    return {"k": "pvchart", "cols": list(cols), "digits": n}


def n_seq(terms, step, ans, places=1, you=True, intro=None, watch=None, tell=None, tier2=None, ell=None, point=None, steps=None, **kw):
    """note for a decimal sequence: terms known, step (signed float), ans = the answer text."""
    inc = step > 0
    s = abs(step)
    f = lambda v: f"{v:.{places}f}"
    a, b = terms[0], terms[1]
    rule = f"{'add' if inc else 'subtract'} {f(s) if s < 1 else f(s)}"
    pt = point or (f"The terms are {'increasing' if inc else 'decreasing'}. {f(a)} to {f(b)} is {'+' if inc else '−'} {f(s)}, "
                   f"and it is the same every time, so the rule is {rule}. {ans}.")
    st = steps or [f"Is it increasing or decreasing? {'Increasing' if inc else 'Decreasing'}.",
                   f"Find the step: {f(a)} to {f(b)} is {'+' if inc else '−'} {f(s)}.",
                   f"Check the rule works for every term.", f"Use the rule: {ans}."]
    if you:
        st = [f"{i + 1}. {t}" for i, t in enumerate(st)]
    lo, hi = round(min(terms) - 2 * s, places), round(max(terms) + 2 * s, places)
    jumps = [[round(terms[i], places), round(terms[i] + step, places), ("+" if inc else "−") + " " + f(s)] for i in range(len(terms) - 1)]
    d = dict(intro=intro or f"We find the rule and the next term.", point=pt, steps=st,
             ell=ell or f"Frame: “The sequence is {'increasing' if inc else 'decreasing'}. The rule is {rule}. The next term is ___.”",
             tier2=tier2 or f"Number line: write {('+' if inc else '−')} {f(s)} above each jump, then count {'on' if inc else 'back'} from the last term.",
             watch=watch or f"Finding the rule from one gap only. Response: “Does {rule} work every time? Check all the terms.”",
             tools=[{"k": "numberline", "from": max(0, lo), "to": hi, "step": s, "decimals": places,
                     "labels": "ends", "jumps": jumps}, pv_dec(f(terms[-1]), ("O", "t", "h") if places == 2 else ("O", "t"))])
    if you:
        d["tell"] = tell or "“Find the step between two terms. That is the rule.”"
    elif tell:
        d["tell"] = tell
    d.update(kw)
    return d


# ---------------------------------------------------------------- G5: add / subtract with simplify, compare, number lines
from math import gcd


def simp(n, d):
    g = gcd(n, d)
    return n // g, d // g


def eqs2(a, b, op="+", fs=40, simp_line=True):
    """working for a op b: '□/D op b = □/D' then '= □/□' (the simplest form) when the answer simplifies."""
    D, x, y, f, which = conv(a, b)
    A = (None, D) if which == 0 else (a[-2], a[-1])
    B = (None, D) if which == 1 else (b[-2], b[-1])
    r = x + y if op == "+" else x - y
    lines = [xeq([A, op, B, "=", (None, D)], fs=fs)]
    if simp_line and simp(r, D) != (r, D):
        lines.append(xeq(["=", (None, None)], fs=fs))
    return W(col(*lines, gap=4))


def subbars(a, b, unit=300, h=46, fs=30, split=False):
    """a (blue), b (orange), then a bar in the common denominator with a shaded and b's parts crossed out."""
    D, x, y, f, which = conv(a, b)
    rows = [R(D, x, fill=C1, lab=(a[-2], a[-1])) if split and a[-1] != D else R(a[-1], a[-2], fill=C1, lab=(a[-2], a[-1])),
            R(D, y, fill=C2, lab=(b[-2], b[-1])) if split and b[-1] != D else R(b[-1], b[-2], fill=C2, lab=(b[-2], b[-1])),
            R(D, x, fill=C1, cross=y, lab=None)]
    return fbars(rows, unit=unit, h=h, fs=fs)


def pas(f1, f2, op="+", bars=True, split=False, prompt=None, simp_line=True, **kw):
    """add or subtract problem (G5 step 5): picture on top, working below, all in one picture."""
    D, x, y, f, which = conv(f1, f2)
    work = eqs2(f1, f2, op, simp_line=simp_line)
    d = dict(prompt=prompt or f"Find {fs_(f1)} {op} {fs_(f2)}.")
    if bars is True:
        top = addbars(f1, f2, total=False, split=split, lab_total=None, unit=230) if op == "+" else subbars(f1, f2, split=split, unit=230)
        d["svg"] = stack(top, work, gap=22)
    elif bars:
        d["svg"] = stack(bars, work, gap=22)
    else:
        d["svg"] = work
    d.update(kw)
    return d


def ans_as(a, b, op="+"):
    D, x, y, f, which = conv(a, b)
    r = x + y if op == "+" else x - y
    s = f"{x}/{D} {op} {y}/{D} = {r}/{D}"
    sn, sd = simp(r, D)
    if (sn, sd) != (r, D):
        s += f" = {sn}/{sd}"
    return s


def n_as(a, b, op="+", you=True, tools=None, **kw):
    """note for a op b (one denominator a multiple of the other), with the simplest form."""
    D, x, y, f, which = conv(a, b)
    r = x + y if op == "+" else x - y
    ch = [a, b][which] if which is not None else None
    sn, sd = simp(r, D)
    word = "Add" if op == "+" else "Subtract"
    pt = (f"{D} is a multiple of {ch[-1]}, so change {fs_(ch)} to {ch[-2] * f}/{D}. " if ch else "") + \
         f"The parts are the same size, so {word.lower()} the numerators: {x}/{D} {op} {y}/{D} = {r}/{D}." + \
         (f" {r} and {D} can both be divided by {r // sn}: {r}/{D} = {sn}/{sd}." if (sn, sd) != (r, D) else "")
    st = []
    if ch:
        st.append(f"Change {fs_(ch)} to {ch[-2] * f}/{D}: × {f} top and bottom.")
    st.append(f"{word} the numerators: {x} {op} {y} = {r}. Keep {D}.")
    if (sn, sd) != (r, D):
        st.append(f"Simplify: ÷ {r // sn} top and bottom: {sn}/{sd}.")
    else:
        st.append(f"Check: {r}/{D} is in its simplest form.")
    if you:
        st = [f"{i + 1}. {t}" for i, t in enumerate(st)]
    wrong = f"{a[-2] + b[-2]}/{a[-1] + b[-1]}" if op == "+" else f"{abs(a[-2] - b[-2])}/{abs(a[-1] - b[-1]) or a[-1]}"
    d = dict(intro=f"We find {fs_(a)} {op} {fs_(b)}.", point=pt, steps=st,
             ell=(f"Frame: “I change {fs_(ch)} to {ch[-2] * f}/{D}. {x}/{D} {op} {y}/{D} = ___.”" if ch else "Frame: “The denominators are the same.”"),
             tier2=f"Bars in {D} parts: shade {x}, then {'add' if op == '+' else 'cross out'} {y}.",
             watch=f"{'Adding' if op == '+' else 'Subtracting'} the denominators too ({wrong}). Response: “The denominator names the size of the parts. It stays {D}.”",
             tools=tools or [tools_fb(D, r if op == "+" else x), tools_fl(sorted({a[-1], b[-1]}))])
    if you:
        d["tell"] = kw.pop("tell", "“Make the denominators the same first. Then simplify.”")
    d.update(kw)
    return d


def cmp_work(a, b, D=None, fs=36, conv_line=True):
    """compare a and b: '2/3 = □/12   3/4 = □/12' then '2/3 ◯ 3/4' (D None: only the circle line)."""
    lines = []
    if D and conv_line:
        for t in (a, b):
            if t[-1] != D:
                lines.append(xeq([t, "=", (None, D)], fs=fs))
    lines.append(xeq([a, "o", b], fs=fs + 6))
    return W(col(*lines, gap=8))


def cmp_bars(a, b, D=None, unit=240, h=44, fs=30):
    """two bars of the same length (cut into D parts when D is given, so the parts line up)."""
    r1 = R(D, a[0] * D // a[1], fill=C1, lab=a) if D else R(a[1], a[0], fill=C1, lab=a)
    r2 = R(D, b[0] * D // b[1], fill=C2, lab=b) if D else R(b[1], b[0], fill=C2, lab=b)
    return fbars([r1, r2], unit=unit, h=h, fs=fs)


def pcmp(f1, f2, D=None, bars=True, prompt="Write &lt;, &gt; or =.", split=True, **kw):
    a, b = f1, f2
    work = cmp_work(a, b, D)
    d = dict(prompt=prompt)
    if bars is True:
        d["svg"] = stack(cmp_bars(a, b, D if split else None), work, gap=20)
    elif bars:
        d["svg"] = stack(bars, work, gap=20)
    else:
        d["svg"] = work
    d.update(kw)
    return d


def sym(a, b):
    va, vb = Fr(a[-2], a[-1]) if a[0] != "m" else val(a), Fr(b[-2], b[-1]) if b[0] != "m" else val(b)
    return "&lt;" if va < vb else ("&gt;" if va > vb else "=")


def symw(a, b):
    va, vb = val(a), val(b)
    return "less than" if va < vb else ("greater than" if va > vb else "equal to")


def dbl(d1, d2, hi=1, w=520, fs=26, lab1="all", lab2="all", marks1=(), marks2=(), boxes1=False, boxes2=False):
    """two number lines of the same length, one over the other, so equal points line up."""
    return col(nline(d1, hi=hi, w=w, fs=fs, labels=lab1, marks=marks1, tick_boxes=boxes1),
               nline(d2, hi=hi, w=w, fs=fs, labels=lab2, marks=marks2, tick_boxes=boxes2), gap=6)


def coord(x, y, label, xmax=6, ymax=5, cell=34):
    """warm-up: a point on a first-quadrant grid and '(□, □)' to write its coordinates."""
    from defs._g5_coordinates import grid, pair, hstack
    # picture fixes (G5): grid and answer side by side with big axis numbers, so the warm-up card does not shrink
    # the grid to a sliver (the card limits the picture's height)
    return hstack(grid(xmax, ymax, cell=cell, pts=[(x, y, label)], fs=26, dot=9), pair(label, None, None, fs=34, bw=52), gap=24)


def fl(d, hi=1, w=210, fs=34, k=None, box=True, lab=(), name=None, mixed=False, given=None):
    """a fraction number line 0..hi in steps of 1/d: whole numbers labeled, fraction labels at the steps in lab,
    check k marked (orange dot and arrow) with a write-in fraction under it (box=True), or a given label (given=(n, d)).
    name: a letter on the left (A, B) for a pair of lines. mixed=True writes labels past 1 as mixed numbers."""
    n = d * hi
    x0 = 30 + (40 if name else 0)
    x1 = x0 + w
    y = 34
    body = f'<line x1="{x0 - 12}" y1="{y}" x2="{x1 + 12}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    if name:
        body += T(16, y + 10, name, fs + 2, "700", BLUE, "start")
    st = w / n
    for i in range(n + 1):
        x = x0 + i * st
        whole = i % d == 0
        body += f'<line x1="{x:.1f}" y1="{y - (16 if whole else 11)}" x2="{x:.1f}" y2="{y + (16 if whole else 11)}" stroke="{INK}" stroke-width="{3 if whole else 2.2}"/>'
        if i == k:
            continue
        if whole:
            body += T(x, y + 28 + fs, str(i // d), fs + 4)
        elif i in lab:
            if mixed and i > d:
                body += T(x - fs * 0.45, y + 22 + fs * 1.2, str(i // d), fs + 2) + _frac(x + fs * 0.35, y + 22 + fs * 1.1, i % d, d, fs * 0.85)
            else:
                body += _frac(x, y + 22 + fs * 1.1, i, d, fs)
    if k is not None:
        x = x0 + k * st
        body += f'<circle cx="{x:.1f}" cy="{y}" r="9" fill="#f39c34" stroke="{INK}" stroke-width="1.5"/>'
        if given:
            body += _frac(x, y + 22 + fs * 1.1, given[0], given[1], fs)
        elif box:
            body += _frac(x, y + 26 + fs * 1.1, None, None, fs)
    H = y + 26 + fs * 2.4 + 14
    s = svg._svg(round(x1 + 30), round(H), body)
    return W(s) if (k is not None and box and not given) else s


def fl2(d1, d2, k1, k2, hi=1, w=210, fs=34, lab1=(), lab2=(), box1=True, box2=True, given1=None, given2=None):
    """two lines of the same length (A over B): the same point marked on both."""
    return col(fl(d1, hi, w, fs, k1, box1, lab1, "A", given=given1), fl(d2, hi, w, fs, k2, box2, lab2, "B", given=given2), gap=4)


def _work_ok():
    """work=True (multi-step grid area, Tim 24 Nov) only once the slide renderer accepts it (render_html.py)."""
    try:
        import os
        src = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "render_html.py"), encoding="utf-8").read()
        return "is True" in src and "work" in src[src.find("is True") - 200:src.find("is True") + 50]
    except Exception:
        return False


WORK = {"work": True} if _work_ok() else {}
