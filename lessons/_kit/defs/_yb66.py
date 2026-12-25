"""Shared helpers for year batch yb66 (G2 W33: divide a 2-digit number by a 1-digit number - no exchange, flexible
breaking apart, with remainders; add and subtract capacity and volume; G4 W33: cube numbers, multiply a 4-digit number
by a 2-digit number, round to the nearest whole number, round to 1 decimal place, understand negative numbers;
G5 W33: form equations). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb65 / yb58 note and sheet helpers, the yb08 sharing pictures (Tens | Ones chart with one row per group,
part-whole division) and the yb47 measuring pitcher, and adds big, plain pictures: equal groups with the remainder left
outside, number-line jumps, a general number line (decimals and negative numbers written with a true minus sign),
a thermometer below zero, a solid cube built from small cubes, a flat square of squares, long multiplication laid out
in place value columns, and cubes-and-counters for letters (1 cube = x). Every picture uses svg._svg."""
import math
import svg
from lessons import BOX, SBOX, coins_svg, notes_svg  # noqa: F401
from defs._yb65 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices,  # noqa: F401
                        raw_row, lettered_row, place, nc, W, T, INK, RED, YEL, GRN, BLU, tf_rows, vis, svgw, _lab, _wh,
                        FILL, GREY, GRIDC, BLUE_L, rbars, ORANGE)
from defs._yb08 import share, pwd, pw, bar  # noqa: F401
from defs._yb47 import jug, L_lab  # noqa: F401

MINUS = "−"
WATER = "#8cc8f0"
PV_COL = {"t": "#f2b705", "o": "#e04a3a"}


def num(v, dp=None):
    """a number as students read it: a true minus sign, thousands commas, dp decimal places (None = as short as it can)."""
    s = f"{abs(v):,.{dp}f}" if dp is not None else (f"{abs(v):,}" if float(v).is_integer() else f"{abs(v):,g}")
    if dp is None and float(v).is_integer():
        s = f"{int(abs(v)):,}"
    return (MINUS if v < 0 else "") + s


def _box(x, y, w, h):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="white" stroke="#555" stroke-width="2.2"/>'


# ---------------------------------------------------------------- equal groups with a remainder
def groups(total, size, r=15, gap=6, per=None, col=RED, loop=True, sep=22):
    """`total` counters made into groups of `size` (each group in a dashed loop); the counters that cannot make another
    group (the remainder) sit on the right, outside any loop, in blue."""
    per = per or (size if size <= 5 else (size + 1) // 2)
    rows_in = (size + per - 1) // per
    gw = per * (2 * r + gap) - gap + 18
    gh = rows_in * (2 * r + gap) - gap + 18
    ng, rem = divmod(total, size)
    gpr = 4 if ng > 4 else ng
    b = ""
    for g in range(ng):
        x0 = 4 + (g % max(gpr, 1)) * (gw + sep)
        y0 = 4 + (g // max(gpr, 1)) * (gh + sep)
        if loop:
            b += f'<rect x="{x0}" y="{y0}" width="{gw}" height="{gh}" rx="16" fill="none" stroke="#7a8794" stroke-width="2.4" stroke-dasharray="7 5"/>'
        for k in range(size):
            rr, cc = divmod(k, per)
            b += f'<circle cx="{x0 + 9 + r + cc * (2 * r + gap)}" cy="{y0 + 9 + r + rr * (2 * r + gap)}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    xr = 4 + max(gpr, 1) * (gw + sep) + 6
    for k in range(rem):
        rr, cc = divmod(k, 2)
        b += f'<circle cx="{xr + r + cc * (2 * r + gap)}" cy="{4 + 9 + r + rr * (2 * r + gap)}" r="{r}" fill="{BLU}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    Wd = xr + (2 * (2 * r + gap) if rem else 0) + 4
    Hd = 8 + ((ng + max(gpr, 1) - 1) // max(gpr, 1)) * (gh + sep) - sep
    Hd = max(Hd, 8 + ((rem + 1) // 2) * (2 * r + gap) + 18)
    return nc(svg._svg(round(Wd), round(Hd), b))


def loose(total, r=15, gap=6, per=10, col=RED):
    """`total` counters in rows of `per` (to put into groups)."""
    b = ""
    for k in range(total):
        rr, cc = divmod(k, per)
        b += f'<circle cx="{4 + r + cc * (2 * r + gap)}" cy="{4 + r + rr * (2 * r + gap)}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    rows_ = (total + per - 1) // per
    return nc(svg._svg(8 + min(total, per) * (2 * r + gap) - gap, 8 + rows_ * (2 * r + gap) - gap, b))


# ---------------------------------------------------------------- number lines
def nline(lo, hi, step, label_every=None, dp=None, w=680, fs=30, arrows=(), boxes=(), mid=None, jumps=None, hl=None,
          top=None, letters=(), ends_only=False, label_list=None, minor=None, hide=()):
    """a general number line from lo to hi with a mark every `step`; numbers on every `label_every` (default every
    mark), written with a true minus sign and dp decimal places. arrows: [(value, text)] a red arrow down onto the
    value with the text above it. boxes: values whose number is an empty box. mid: a value drawn as a tall dashed blue
    mark (the halfway point). jumps: (start, size, count) blue arcs above the line (size < 0 jumps back).
    hl: (a, b) a thick green band on the line from a to b. letters: [(value, letter)] a letter above a point."""
    # hide: values whose number is left out (the student reads it)
    label_every = label_every or step
    n = int(round((hi - lo) / step))
    edge = max(34, max(len(num(lo, dp)), len(num(hi, dp))) * fs * 0.3 + 10)
    x0, x1 = edge, w - edge
    top = top or (fs * 2 + 34 if (arrows and any(t for _, t in arrows)) or letters else (64 if jumps or arrows else 40))
    unit = (x1 - x0) / (hi - lo)
    X = lambda v: x0 + (v - lo) * unit
    y = top
    b = ""
    if hl:
        b += f'<line x1="{X(hl[0]):.1f}" y1="{y}" x2="{X(hl[1]):.1f}" y2="{y}" stroke="{GRN}" stroke-width="12" stroke-linecap="round"/>'
    b += f'<line x1="{x0 - 22}" y1="{y}" x2="{x1 + 22}" y2="{y}" stroke="{INK}" stroke-width="3.4"/>'
    b += f'<polygon points="{x1 + 30},{y} {x1 + 16},{y - 8} {x1 + 16},{y + 8}" fill="{INK}"/>'
    b += f'<polygon points="{x0 - 30},{y} {x0 - 16},{y - 8} {x0 - 16},{y + 8}" fill="{INK}"/>'
    if minor:
        m = int(round((hi - lo) / minor))
        for i in range(m + 1):
            xv = X(lo + i * minor)
            b += f'<line x1="{xv:.1f}" y1="{y - 9}" x2="{xv:.1f}" y2="{y + 9}" stroke="{INK}" stroke-width="1.8"/>'
    lab_y = y + 22 + fs
    for i in range(n + 1):
        v = round(lo + i * step, 6)
        xv = X(v)
        major = abs(((v - lo) / label_every) - round((v - lo) / label_every)) < 1e-6
        L_ = 16 if major else 11
        b += f'<line x1="{xv:.1f}" y1="{y - L_}" x2="{xv:.1f}" y2="{y + L_}" stroke="{INK}" stroke-width="{3 if major else 2.2}"/>'
        show = major and (not ends_only or i in (0, n))
        if label_list is not None:
            show = any(abs(v - q) < 1e-6 for q in label_list)
        if any(abs(v - q) < 1e-6 for q in boxes):
            bw = max(64, (len(num(v, dp)) + 1) * fs * 0.58)
            b += _box(xv - bw / 2, y + 20, bw, fs * 1.5)
        elif show and not any(abs(v - q) < 1e-6 for q in hide):
            b += T(xv, lab_y, num(v, dp), fs)
    if mid is not None:
        xm = X(mid)
        b += f'<line x1="{xm:.1f}" y1="{y - 34}" x2="{xm:.1f}" y2="{y + 18}" stroke="{BLU}" stroke-width="3.4" stroke-dasharray="6 4"/>'
    for v, t in arrows:
        xv = X(v)
        b += (f'<line x1="{xv:.1f}" y1="{y - 50}" x2="{xv:.1f}" y2="{y - 12}" stroke="{RED}" stroke-width="4"/>'
              f'<polygon points="{xv:.1f},{y - 6} {xv - 9:.1f},{y - 22} {xv + 9:.1f},{y - 22}" fill="{RED}"/>')
        if t:
            b += T(xv, y - 58, t, fs, fill=RED)
    for v, t in letters:
        xv = X(v)
        b += f'<circle cx="{xv:.1f}" cy="{y}" r="7" fill="{RED}"/>' + T(xv, y - 22, t, fs, fill=RED)
    if jumps:
        s0, sz, cnt = jumps
        for k in range(cnt):
            a, c = X(s0 + k * sz), X(s0 + (k + 1) * sz)
            hgt = min(46, abs(c - a) * 0.6)
            b += (f'<path d="M{a:.1f},{y - 4} Q{(a + c) / 2:.1f},{y - 4 - 2 * hgt:.1f} {c:.1f},{y - 4}" fill="none" '
                  f'stroke="{BLU}" stroke-width="3.2"/>')
            b += f'<polygon points="{c:.1f},{y - 4} {c - (7 if sz > 0 else -7):.1f},{y - 16} {c + (3 if sz > 0 else -3):.1f},{y - 15}" fill="{BLU}"/>'
    Hd = lab_y + 14
    return svgw(w, Hd, b, write=bool(boxes))


def therm(lo, hi, step, label_every=None, value=None, h=340, fs=28, boxes=(), name=None, arrow=None):
    """a big vertical thermometer in °C from lo to hi (lo may be below 0), marks every `step`, numbers every
    `label_every` written with a true minus sign; 0 is drawn as a thick line. value: the red liquid up to it.
    boxes: mark values left as an empty box. arrow: a blue arrow pointing at that temperature."""
    label_every = label_every or step
    tx, tw = 46, 34
    top, bot = 40, 40 + h
    by = bot + 34
    unit = h / (hi - lo)
    Y = lambda v: bot - (v - lo) * unit
    b = (f'<rect x="{tx}" y="{top - 16}" width="{tw}" height="{bot - top + 20}" rx="17" fill="white" stroke="{INK}" stroke-width="3" data-cell="0"/>'
         f'<circle cx="{tx + tw / 2}" cy="{by}" r="30" fill="{RED if value is not None else "white"}" stroke="{INK}" stroke-width="3" data-cell="0"/>')
    if value is not None:
        b += f'<rect x="{tx + 8}" y="{Y(value):.1f}" width="{tw - 16}" height="{by - Y(value):.1f}" fill="{RED}" data-cell="0"/>'
        b += f'<circle cx="{tx + tw / 2}" cy="{by}" r="22" fill="{RED}" data-cell="0"/>'
    n = int(round((hi - lo) / step))
    for i in range(n + 1):
        v = round(lo + i * step, 6)
        y = Y(v)
        major = abs(((v - lo) / label_every) - round((v - lo) / label_every)) < 1e-6
        L_ = 30 if major else 18
        sw = 5 if v == 0 else (3 if major else 2)
        b += f'<line x1="{tx + tw}" y1="{y:.1f}" x2="{tx + tw + L_}" y2="{y:.1f}" stroke="{INK}" stroke-width="{sw}"/>'
        if major:
            if any(abs(v - q) < 1e-6 for q in boxes):
                b += _box(tx + tw + 38, y - 21, 76, 42)
            else:
                b += T(tx + tw + 40, y + fs * 0.36, num(v), fs, anchor="start")
    if arrow is not None:
        y = Y(arrow)
        b += (f'<line x1="2" y1="{y:.1f}" x2="{tx - 8}" y2="{y:.1f}" stroke="{BLU}" stroke-width="5"/>'
              f'<polygon points="{tx - 2},{y:.1f} {tx - 16},{y - 9:.1f} {tx - 16},{y + 9:.1f}" fill="{BLU}" data-cell="0"/>')
    b += T(tx + tw / 2, top - 24, "°C", fs * 0.9, fill="#555")
    Hd = by + 40
    if name:
        b += T(tx + tw / 2 + 40, Hd + fs * 0.6, name, fs)
        Hd += fs * 1.4
    return svgw(tx + tw + 140, Hd, b, write=bool(boxes))


def therms(specs, gap=30):
    """several thermometers side by side with a letter under each; specs = dicts of therm() keywords."""
    return raw_row([therm(**s) for s in specs], gap=gap, fs=40, letters=True)


# ---------------------------------------------------------------- cubes and squares
def _cube(x, y, s, d, fill=("#7fb6e8", "#4f8fcc", "#a9cff2")):
    """one small cube with its front-bottom-left corner at (x, y): s = edge, d = depth offset."""
    f, side, top = fill
    st = f'stroke="{INK}" stroke-width="1.6" stroke-linejoin="round" data-cell="0"'
    return (f'<polygon points="{x:.1f},{y:.1f} {x + s:.1f},{y:.1f} {x + s:.1f},{y - s:.1f} {x:.1f},{y - s:.1f}" fill="{f}" {st}/>'
            f'<polygon points="{x + s:.1f},{y:.1f} {x + s + d:.1f},{y - d:.1f} {x + s + d:.1f},{y - s - d:.1f} {x + s:.1f},{y - s:.1f}" fill="{side}" {st}/>'
            f'<polygon points="{x:.1f},{y - s:.1f} {x + s:.1f},{y - s:.1f} {x + s + d:.1f},{y - s - d:.1f} {x + d:.1f},{y - s - d:.1f}" fill="{top}" {st}/>')


def solid(n, m=None, k=None, s=40, label=None, fs=30, fill=None):
    """a solid built from small cubes: n wide, m deep, k high (default a cube n × n × n). label: text under it."""
    m = n if m is None else m
    k = n if k is None else k
    d = s * 0.5
    Wd = n * s + m * d + 10
    Hd = k * s + m * d + 10
    b = ""
    fill = fill or ("#7fb6e8", "#4f8fcc", "#a9cff2")
    for z in range(m - 1, -1, -1):          # back to front
        for h in range(k):
            for x in range(n):
                X0 = 5 + x * s + z * d
                Y0 = Hd - 5 - h * s - z * d
                b += _cube(X0, Y0, s, d, fill)
    if label:
        lw = len(label) * fs * 0.56 + 10
        if lw > Wd:
            b = f'<g transform="translate({(lw - Wd) / 2:.1f},0)">{b}</g>'
            Wd = lw
        b += T(Wd / 2, Hd + fs + 6, label, fs)
        Hd += fs + 16
    return nc(svg._svg(round(Wd), round(Hd), b))


def flat(n, s=40, label=None, fs=30):
    """a flat n × n square of squares (a square number)."""
    b = ""
    for r in range(n):
        for c in range(n):
            b += f'<rect x="{5 + c * s}" y="{5 + r * s}" width="{s}" height="{s}" fill="#f6c17a" stroke="{INK}" stroke-width="1.8" data-cell="0"/>'
    Wd = Hd = n * s + 10
    if label:
        lw = len(label) * fs * 0.56 + 10
        if lw > Wd:
            b = f'<g transform="translate({(lw - Wd) / 2:.1f},0)">{b}</g>'
            Wd = lw
        b += T(Wd / 2, Hd + fs + 6, label, fs)
        Hd += fs + 16
    return nc(svg._svg(round(Wd), round(Hd), b))


def side(*pics, gap=50):
    """pictures side by side, bottoms lined up (no letters)."""
    return raw_row(list(pics), gap=gap, letters=False)


# ---------------------------------------------------------------- long multiplication
def longmult(a, b, show=("a", "b", "p1", "p2", "t"), blanks=(), cw=46, rh=56, fs=36, n=None, carry1=None, carry2=None,
             heads=True, red0=True):
    """long multiplication in place value columns: a over × b, a line, the 2 partial products (a × ones, then a × tens
    with the 0 placeholder in red), a line, the total. show: which rows have digits (others are empty rows to write in).
    blanks: rows drawn with an empty box in every column they need. carry1/carry2: small exchanged digits written above
    a row ({col_from_right: digit})."""
    ones, tens = b % 10, b // 10 * 10
    p1, p2, t = a * ones, a * tens, a * b
    n = n or max(len(str(t)), len(str(p2)))
    keys = ["HTh", "TTh", "Th", "H", "T", "O"][-n:] if n <= 6 else ["M"] + ["HTh", "TTh", "Th", "H", "T", "O"]
    heads_col = {"O": "#f8cfca", "T": "#fdeebd", "H": "#d6ecd0", "Th": "#d3e3f8", "TTh": "#e6dcf3", "HTh": "#f3e0cf"}
    lx = 50
    y = 4
    body = ""
    if heads:
        for c, k in enumerate(keys):
            body += (f'<rect x="{lx + c * cw}" y="{y}" width="{cw}" height="32" fill="{heads_col.get(k, "#eee")}" stroke="{INK}" stroke-width="1.6"/>'
                     + T(lx + c * cw + cw / 2, y + 23, k, 18 if len(k) < 3 else 15))
        y += 32
    rows = [("a", str(a), ""), ("b", str(b), "×"), ("p1", str(p1), ""), ("p2", str(p2), "+"), ("t", str(t), "")]
    carries = {"p1": carry1 or {}, "p2": carry2 or {}}
    write = False
    for key, digits, op in rows:
        crow = 20 if carries.get(key) else 0
        hgt = rh + crow
        for c in range(n):
            body += f'<rect x="{lx + c * cw}" y="{y}" width="{cw}" height="{hgt}" fill="#fefefe" stroke="#9aa3ad" stroke-width="1.1"/>'
        for col_r, dgt in carries.get(key, {}).items():
            cx = lx + (n - 1 - col_r) * cw + cw / 2
            body += T(cx, y + 17, dgt, 18, fill=BLU)
        if op:
            body += T(lx / 2, y + crow + rh / 2 + fs * 0.36, op, fs)
        if key in show:
            pad = digits.rjust(n)
            for c, ch in enumerate(pad):
                if ch.strip():
                    is0 = red0 and key == "p2" and c == n - 1
                    body += T(lx + c * cw + cw / 2, y + crow + rh / 2 + fs * 0.36, ch, fs, fill=RED if is0 else INK)
        elif key in blanks:
            write = True
            need = len(digits)
            for c in range(n - need, n):
                body += _box(lx + c * cw + 5, y + crow + 6, cw - 10, rh - 12)
        y += hgt
        if key in ("b", "p2"):
            body += f'<line x1="{lx - 8}" y1="{y}" x2="{lx + n * cw + 4}" y2="{y}" stroke="{INK}" stroke-width="3.4"/>'
    return svgw(lx + n * cw + 10, y + 6, body, write)


# ---------------------------------------------------------------- algebra: cubes and counters
def xcubes(k, ones=0, letter="x", s=80, r=28, gap=16, total=None, fs=46):
    """k cubes (each cube is worth `letter`, written on it) and `ones` counters (each worth 1). total: a text on the
    right: "= 11"."""
    b = ""
    x = 4
    for i in range(k):
        b += _cube(x, 8 + s + s * 0.3, s, s * 0.3, ("#7fb6e8", "#4f8fcc", "#a9cff2"))
        b += T(x + s / 2, 8 + s * 0.3 + s / 2 + fs * 0.36, letter, fs, fill="white")
        x += s * 1.3 + gap
    if ones:
        x += 10
        per = 5
        for j in range(ones):
            rr, cc = divmod(j, per)
            cy = 8 + s * 0.3 + s / 2 + (rr - (((ones - 1) // per) / 2)) * (2 * r + 8)
            b += f'<circle cx="{x + r + cc * (2 * r + 8):.1f}" cy="{cy:.1f}" r="{r}" fill="{YEL}" stroke="{INK}" stroke-width="1.8" data-cell="0"/>'
        x += min(ones, per) * (2 * r + 8) + 4
    Hd = 16 + s * 1.3 + (max(0, (ones - 1) // 5) * (2 * r + 8) if ones else 0)
    if total is not None:
        b += T(x + 16, Hd / 2 + fs * 0.36, total, fs * 1.2, anchor="start")
        x += 30 + len(total) * fs * 0.7
    return nc(svg._svg(round(x + 4), round(Hd), b))


def ebar(parts, whole, unit=None, h=92, fs=46, w=480, fills=("#cfe6fa", "#ffe3a3", "#cdeccb")):
    """an equation bar model: the whole (a number or a box) as a bar on top, the parts below. parts: list of
    (label, length); a letter part is blue, a number part is yellow."""
    tot = sum(L_ for _, L_ in parts)
    x0 = 6
    b = f'<rect x="{x0}" y="4" width="{w}" height="{h}" fill="#f4f4f4" stroke="{INK}" stroke-width="2.6"/>'
    if whole is None:
        b += _box(x0 + w / 2 - 50, 4 + h / 2 - 24, 100, 48)
    else:
        b += T(x0 + w / 2, 4 + h / 2 + fs * 0.36, whole, fs)
    x = x0
    for lab, L_ in parts:
        pw_ = w * L_ / tot
        isnum = any(ch.isdigit() for ch in str(lab))
        b += f'<rect x="{x:.1f}" y="{8 + h}" width="{pw_:.1f}" height="{h}" fill="{fills[1] if isnum else fills[0]}" stroke="{INK}" stroke-width="2.6"/>'
        b += T(x + pw_ / 2, 8 + h + h / 2 + fs * 0.36, lab, fs, fill=INK if isnum else BLU)
        x += pw_
    return svgw(w + 12, 2 * h + 14, b, write=whole is None)


def jugw(value, maxv=1000, n=10, labels=None, fs=30, h=280, w=140, pad=40, name=None):
    """the yb47 measuring pitcher in mL with room on the left so "1,000 mL" never crosses the edge; name: a letter under it."""
    s = jug(value, maxv=maxv, n=n, labels=labels, fs=fs, h=h, w=w)
    w_, h_ = _wh(s)
    body = s[s.index('>') + 1:s.rindex('</svg>')]
    inner = f'<g transform="translate({pad},0)">{body}</g>'
    Hd = h_
    if name:
        inner += _lab((w_ + pad) / 2, h_ + fs * 0.7, name, fs * 1.2)
        Hd += fs * 1.5
    return svgw(w_ + pad, Hd, inner)


def cq(prompt, expr, a, **kw):
    """a bare calculation problem (option A grid cell): the expression in large type, the answer written on the grid."""
    return dict(prompt=prompt, work=f'<p class="big">{expr}</p>', calc=True, a=a, **kw)


def htherm(lo, hi, step, label_every=None, value=None, w=600, fs=34, name=None):
    """a horizontal thermometer in °C (fits a wide cell): the bulb on the left, numbers under the marks (true minus
    sign), 0 drawn thick, red liquid up to value."""
    label_every = label_every or step
    bx, tube_y, th = 40, 46, 30
    x0, x1 = bx + 46, w - 30
    unit = (x1 - x0) / (hi - lo)
    X = lambda v: x0 + (v - lo) * unit
    b = (f'<rect x="{bx}" y="{tube_y - th / 2}" width="{x1 - bx + 18}" height="{th}" rx="15" fill="white" stroke="{INK}" stroke-width="3" data-cell="0"/>'
         f'<circle cx="{bx}" cy="{tube_y}" r="30" fill="{RED if value is not None else "white"}" stroke="{INK}" stroke-width="3" data-cell="0"/>')
    if value is not None:
        b += f'<rect x="{bx}" y="{tube_y - th / 2 + 7}" width="{X(value) - bx:.1f}" height="{th - 14}" fill="{RED}" data-cell="0"/>'
        b += f'<circle cx="{bx}" cy="{tube_y}" r="22" fill="{RED}" data-cell="0"/>'
    n = int(round((hi - lo) / step))
    for i in range(n + 1):
        v = round(lo + i * step, 6)
        x = X(v)
        major = abs(((v - lo) / label_every) - round((v - lo) / label_every)) < 1e-6
        L_ = 26 if major else 16
        sw = 5 if v == 0 else (3 if major else 2)
        b += f'<line x1="{x:.1f}" y1="{tube_y + th / 2}" x2="{x:.1f}" y2="{tube_y + th / 2 + L_}" stroke="{INK}" stroke-width="{sw}"/>'
        if major:
            b += T(x, tube_y + th / 2 + L_ + fs + 2, num(v), fs)
    b += T(w - 6, tube_y - th / 2 - 8, "°C", fs * 0.8, fill="#555", anchor="end")
    Hd = tube_y + th / 2 + 30 + fs + 12
    return svgw(w, Hd, b)
