"""Shared helpers for year batch yb19 (G1 W07: calculate with money, the 10 times-table, count in fractions up to a
whole; G2 W07: compare numbers to 1,000, add 2-digit and 3-digit numbers, add / subtract two numbers across a 100,
multiples of 10, add money, find change). Not a lesson (the leading underscore keeps it from auto-loading).
Teacher-note helpers come from defs/_yb18.py; pictures here are big, plain and uncluttered for SPED / ELL students:
items with price tags, Qatari notes and coins (plain, no real designs), jars of 10, place value tables, fraction bars
and stacked fraction boxes (never a slash). Every picture uses svg._svg (width, height, viewBox)."""
import lessons  # noqa: F401  (load lessons first: avoids a circular import through defs._cc_b1)
import svg
from lessons import BOX, SBOX, money_svg, notes_svg, coins_svg, yes_no  # noqa: F401
from defs._yb18 import (gd, N, attach, finish_warm, guide, upgrade, vis, big, fr, frs, pick, wq, Wm, calc, nc, W,  # noqa: F401
                        TF, choices, cards, cbar, rect_parts, labeled, INK, SHADE, F, RED, YEL, GRN, BLU)

TAG = "#fff3a6"


# ---------------------------------------------------------------- stacked fractions (never a slash)
def sf(num, den):
    """a stacked fraction in a frame line; num / den may be a number, '{S}' (small box) or '{B}' (box)."""
    t = lambda v: str(v).replace("{S}", SBOX).replace("{B}", BOX)
    return f'<span class="sfrac fbox"><span class="fn">{t(num)}</span><span class="fd">{t(den)}</span></span>'


def frl(text, **fracs):
    """a frame line with stacked fractions: frl('{a} is shaded', a=('{S}', 4))."""
    for k, (n, d) in fracs.items():
        text = text.replace("{" + k + "}", sf(n, d))
    return f'<p class="frame">{text.replace("{B}", BOX).replace("{S}", SBOX)}</p>'


def fbar_row(den, counts, w=None, h=64, gap=26):
    """bars side by side, each split into `den` equal parts with counts[i] parts shaded (counting in fractions)."""
    w = w or max(120, 34 * den)
    return svg.side_by_side(*[rect_parts([1] * den, shaded=tuple(range(k)), w=w, h=h) for k in counts], gap=gap)


def fbar_col(den, counts, w=70, h=150, gap=24):
    """tall bars side by side, split into `den` parts from the bottom; counts[i] parts shaded from the bottom."""
    pics = []
    for k in counts:
        pics.append(rect_parts([1] * den, shaded=tuple(range(den - k, den)), w=w, h=h, vertical=False))
    return svg.side_by_side(*pics, gap=gap)


def fcards(items, w=70, h=100, fs=34, gap=16):
    """fraction cards in a row; an item is (num, den) or None (an empty card to write in)."""
    b = ""
    for i, it in enumerate(items):
        x = 4 + i * (w + gap)
        b += f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="10" fill="{"white" if it is None else "#fdf0c8"}" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
        if it is None:
            b += f'<line x1="{x+14}" y1="{4+h/2}" x2="{x+w-14}" y2="{4+h/2}" stroke="#999" stroke-width="2" stroke-dasharray="5 4"/>'
            continue
        n, d = it
        b += (f'<text x="{x+w/2}" y="{4+h*0.4}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{n}</text>'
              f'<line x1="{x+14}" y1="{4+h/2}" x2="{x+w-14}" y2="{4+h/2}" stroke="{INK}" stroke-width="3"/>'
              f'<text x="{x+w/2}" y="{4+h*0.86}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{d}</text>')
    out = svg._svg(8 + len(items) * (w + gap) - gap, h + 8, b)
    return W(out) if any(it is None for it in items) else out


def frac_line(den, wholes=1, blanks=(), unit=None, fs=24):
    """a number line from 0 to `wholes`, each whole split into `den`; labels are stacked fractions (0 and whole
    numbers as numbers); a label index in `blanks` is an empty box to write in."""
    n = den * wholes
    unit = unit or max(56, min(90, 560 // n))
    x0, y0 = 30, 34
    b = f'<line x1="{x0-12}" y1="{y0}" x2="{x0+n*unit+12}" y2="{y0}" stroke="{INK}" stroke-width="3"/>'
    for i in range(n + 1):
        x = x0 + i * unit
        whole = i % den == 0
        b += f'<line x1="{x}" y1="{y0-(14 if whole else 10)}" x2="{x}" y2="{y0+(14 if whole else 10)}" stroke="{INK}" stroke-width="{2.8 if whole else 2.2}"/>'
        if i in blanks:
            b += f'<rect x="{x-20}" y="{y0+18}" width="40" height="66" fill="white" stroke="{INK}" stroke-width="2"/>'
            b += f'<line x1="{x-14}" y1="{y0+51}" x2="{x+14}" y2="{y0+51}" stroke="#999" stroke-width="2"/>'
        elif whole and (i == 0 or wholes > 1):
            b += f'<text x="{x}" y="{y0+56}" {F} font-size="{fs+4}" font-weight="700" text-anchor="middle">{i // den}</text>'
        else:
            b += (f'<text x="{x}" y="{y0+42}" {F} font-size="{fs}" text-anchor="middle">{i}</text>'
                  f'<line x1="{x-12}" y1="{y0+50}" x2="{x+12}" y2="{y0+50}" stroke="{INK}" stroke-width="2"/>'
                  f'<text x="{x}" y="{y0+76}" {F} font-size="{fs}" text-anchor="middle">{den}</text>')
    out = svg._svg(2 * x0 + n * unit, y0 + 92, b)
    return W(out) if blanks else out


def apples_halves(n, s=50, gap=14):
    """n half apples (the cut face showing)."""
    b = ""
    for i in range(n):
        cx, cy = 6 + s / 2 + i * (s / 2 + gap + 8), 10 + s / 2
        b += (f'<path d="M{cx},{cy-s/2} A{s/2},{s/2} 0 0 0 {cx},{cy+s/2} Z" fill="#5aa94a" stroke="{INK}" stroke-width="2.2"/>'
              f'<path d="M{cx},{cy-s/2+4} L{cx},{cy+s/2-4}" stroke="#f3f0c8" stroke-width="4"/>'
              f'<line x1="{cx}" y1="{cy-s/2}" x2="{cx+6}" y2="{cy-s/2-8}" stroke="#6b4a2b" stroke-width="3"/>')
    return nc(svg._svg(12 + n * (s / 2 + gap + 8), s + 20, b))


# ---------------------------------------------------------------- items with price tags
def _item(kind, cx, cy, s):
    """a plain picture of a shop item centered at cx, cy."""
    h = s / 2
    import pictures as _pics
    if kind in ("icecream", "parcel") and _pics.has(kind):         # Fluent Emoji pictures (G2 picture fixes)
        return _pics.draw(kind, cx, cy, s)
    if kind == "book":
        return (f'<rect x="{cx-h*0.75}" y="{cy-h}" width="{s*0.75}" height="{s}" rx="4" fill="{BLU}" stroke="{INK}" stroke-width="2.2"/>'
                f'<rect x="{cx-h*0.45}" y="{cy-h*0.55}" width="{s*0.45}" height="{s*0.2}" fill="white" stroke="{INK}" stroke-width="1.4"/>')
    if kind == "juice":
        return (f'<rect x="{cx-h*0.55}" y="{cy-h*0.75}" width="{s*0.55}" height="{s*0.85}" rx="3" fill="#f6a623" stroke="{INK}" stroke-width="2.2"/>'
                f'<line x1="{cx+h*0.2}" y1="{cy-h*0.75}" x2="{cx+h*0.35}" y2="{cy-h*1.05}" stroke="{INK}" stroke-width="3"/>'
                f'<circle cx="{cx}" cy="{cy}" r="{s*0.12}" fill="#ffd27a" stroke="{INK}" stroke-width="1.4"/>')
    if kind == "pencil":
        return (f'<rect x="{cx-h*0.95}" y="{cy-h*0.16}" width="{s*0.75}" height="{s*0.32}" fill="{YEL}" stroke="{INK}" stroke-width="2"/>'
                f'<polygon points="{cx+h*0.55},{cy-h*0.16} {cx+h*0.95},{cy} {cx+h*0.55},{cy+h*0.16}" fill="#f2d2a2" stroke="{INK}" stroke-width="2"/>')
    if kind == "cap":
        return (f'<path d="M{cx-h*0.8},{cy+h*0.3} A{h*0.8},{h*0.8} 0 0 1 {cx+h*0.8},{cy+h*0.3} Z" fill="{RED}" stroke="{INK}" stroke-width="2.2"/>'
                f'<rect x="{cx+h*0.4}" y="{cy+h*0.22}" width="{h*0.75}" height="{h*0.18}" rx="4" fill="{RED}" stroke="{INK}" stroke-width="2"/>')
    if kind == "kite":
        return (f'<polygon points="{cx},{cy-h} {cx+h*0.7},{cy-h*0.1} {cx},{cy+h} {cx-h*0.7},{cy-h*0.1}" fill="#7fc4e8" stroke="{INK}" stroke-width="2.2"/>'
                f'<line x1="{cx}" y1="{cy-h}" x2="{cx}" y2="{cy+h}" stroke="{INK}" stroke-width="1.4"/>'
                f'<line x1="{cx-h*0.7}" y1="{cy-h*0.1}" x2="{cx+h*0.7}" y2="{cy-h*0.1}" stroke="{INK}" stroke-width="1.4"/>')
    if kind == "bag":
        return (f'<rect x="{cx-h*0.8}" y="{cy-h*0.45}" width="{s*0.8}" height="{s*0.85}" rx="8" fill="#3f9b3a" stroke="{INK}" stroke-width="2.2"/>'
                f'<path d="M{cx-h*0.35},{cy-h*0.45} Q{cx},{cy-h*1.1} {cx+h*0.35},{cy-h*0.45}" fill="none" stroke="{INK}" stroke-width="3"/>')
    if kind == "ruler":
        b = f'<rect x="{cx-h}" y="{cy-h*0.2}" width="{s}" height="{s*0.2}" fill="#f2d36b" stroke="{INK}" stroke-width="2"/>'
        for i in range(1, 8):
            b += f'<line x1="{cx-h+i*s/8}" y1="{cy-h*0.2}" x2="{cx-h+i*s/8}" y2="{cy-h*0.2+(8 if i % 2 else 12)}" stroke="{INK}" stroke-width="1.3"/>'
        return b
    from defs._cc_b1 import obj
    return obj(kind, cx, cy, s * 0.9)


def shop(items, s=70, gap=26, tw=None, fs=22):
    """items in a row, each with a yellow price tag under it. items = [(kind, "25 dh"), ...]. A long price
    ("QR 2 and 20 dh") goes on 2 lines ("QR 2" over "and 20 dh") so the picture stays big."""
    rows = [p.split(" and ") if " and " in p else [p] for _, p in items]
    rows = [[r[0], "and " + r[1]] if len(r) == 2 else r for r in rows]
    nl = max(len(r) for r in rows)
    tw = tw or max(s + 10, max(len(t) for r in rows for t in r) * fs * 0.56 + 18)
    th = nl * (fs + 6) + 10
    pitch = max(s, tw) + gap
    b = ""
    for i, ((kind, _), r) in enumerate(zip(items, rows)):
        cx = 6 + max(s, tw) / 2 + i * pitch
        b += _item(kind, cx, 6 + s / 2, s)
        b += f'<rect x="{cx-tw/2}" y="{s+14}" width="{tw}" height="{th}" rx="6" fill="{TAG}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
        for j, t in enumerate(r):
            y = s + 14 + (th - len(r) * (fs + 6)) / 2 + (j + 1) * (fs + 6) - 6
            b += f'<text x="{cx}" y="{y}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>'
    return nc(svg._svg(12 + len(items) * pitch - gap, s + th + 20, b))


def menu(rows, w=360, fs=22, title=None):
    """a price board: rows = [("Waffles", "QR 4 and 75 dh"), ...]."""
    rh = fs + 18
    top = (rh + 4) if title else 6
    b = f'<rect x="4" y="4" width="{w}" height="{top+len(rows)*rh+8}" rx="10" fill="#fff8e6" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    if title:
        b += f'<text x="{4+w/2}" y="{4+rh*0.68}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{title}</text>'
    for i, (name, price) in enumerate(rows):
        y = 4 + top + i * rh + rh * 0.68
        b += (f'<text x="22" y="{y}" {F} font-size="{fs}">{name}</text>'
              f'<text x="{w-14}" y="{y}" {F} font-size="{fs}" font-weight="700" text-anchor="end">{price}</text>')
    return nc(svg._svg(w + 8, top + len(rows) * rh + 16, b))


def speech(name, words, w=300, fs=20):
    """a plain speech bubble with a name label."""
    lines_, cur = [], ""
    for wd in words.split():
        if len(cur + " " + wd) * fs * 0.5 > w - 30 and cur:
            lines_.append(cur); cur = wd
        else:
            cur = (cur + " " + wd).strip()
    lines_.append(cur)
    h = len(lines_) * (fs + 6) + 22
    b = f'<rect x="4" y="4" width="{w}" height="{h}" rx="18" fill="#eef6fb" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
    b += f'<polygon points="30,{h+2} 44,{h+2} 26,{h+22}" fill="#eef6fb" stroke="{INK}" stroke-width="2.2"/>'
    b += f'<line x1="31" y1="{h+3}" x2="43" y2="{h+3}" stroke="#eef6fb" stroke-width="4"/>'
    for i, t in enumerate(lines_):
        b += f'<text x="{4+w/2}" y="{4+16+fs*0.8+i*(fs+6)}" {F} font-size="{fs}" text-anchor="middle">{t}</text>'
    b += f'<text x="52" y="{h+4+fs}" {F} font-size="{fs}" font-weight="700">{name}</text>'
    return svg._svg(w + 8, h + 12 + fs, b)


# ---------------------------------------------------------------- tens
def jars(n, per=10, s=52, gap=16, label=True):
    """n jars of cookies, each with `per` written on the front."""
    b = ""
    for i in range(n):
        x = 6 + i * (s + gap)
        b += (f'<rect x="{x}" y="14" width="{s}" height="{s*1.15}" rx="10" fill="#eef3f6" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
              f'<rect x="{x+4}" y="4" width="{s-8}" height="14" rx="4" fill="{RED}" stroke="{INK}" stroke-width="2" data-cell="0"/>')
        if label:
            b += f'<text x="{x+s/2}" y="{14+s*0.62}" {F} font-size="{s*0.42:.0f}" font-weight="700" text-anchor="middle">{per}</text>'
        b += f'<circle cx="{x+s/2}" cy="{14+s*0.92}" r="{s*0.11}" fill="#c98b4a" stroke="{INK}" stroke-width="1.2" data-cell="0"/>'
    return nc(svg._svg(12 + n * (s + gap) - gap, 22 + s * 1.15, b))


def rods(n, cube=16, gap=14, ones=0):
    """n tens rods (10 cubes each, standing up) and `ones` loose cubes."""
    b = ""
    for i in range(n):
        x = 6 + i * (cube + gap)
        for j in range(10):
            b += f'<rect x="{x}" y="{6+j*cube}" width="{cube}" height="{cube}" fill="{YEL}" stroke="{INK}" stroke-width="1.4" data-cell="0"/>'
    for k in range(ones):
        x = 6 + n * (cube + gap) + 10 + (k % 2) * (cube + 4)
        y = 6 + 10 * cube - (k // 2 + 1) * (cube + 4)
        b += f'<rect x="{x}" y="{y}" width="{cube}" height="{cube}" fill="{RED}" stroke="{INK}" stroke-width="1.4" data-cell="0"/>'
    wd = 12 + n * (cube + gap) - gap + (2 * cube + 20 if ones else 0)
    return nc(svg._svg(wd, 12 + 10 * cube, b))


def bar10(n, whole=None, cw=56, h=50, fs=22):
    """a bar model of n parts of 10; whole above it (None = a box to write in, '' = nothing)."""
    w = n * cw
    top = 48 if whole != "" else 4
    b = ""
    if whole != "":
        b += (f'<rect x="4" y="4" width="{w}" height="{top-8}" fill="#fdeebd" stroke="{INK}" stroke-width="2" data-cell="0"/>')
        if whole is None:
            b += f'<rect x="{4+w/2-30}" y="8" width="60" height="{top-16}" fill="white" stroke="{INK}" stroke-width="2"/>'
        else:
            b += f'<text x="{4+w/2}" y="{4+(top-8)/2+fs*0.36}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{whole}</text>'
    for i in range(n):
        b += (f'<rect x="{4+i*cw}" y="{top}" width="{cw}" height="{h}" fill="#d6ecd0" stroke="{INK}" stroke-width="2" data-cell="0"/>'
              f'<text x="{4+i*cw+cw/2}" y="{top+h/2+fs*0.36}" {F} font-size="{fs}" text-anchor="middle">10</text>')
    out = svg._svg(w + 8, top + h + 6, b)
    return W(out) if whole is None else out


def tens_line(n, blanks=(), unit=56, fs=22, arcs=True, step=10):
    """a number line 0, 10, 20 ... n*step with jumps of `step`; an index in `blanks` is an empty box."""
    x0, y0 = 24, 70
    b = f'<line x1="{x0-10}" y1="{y0}" x2="{x0+n*unit+10}" y2="{y0}" stroke="{INK}" stroke-width="2.8"/>'
    for i in range(n + 1):
        x = x0 + i * unit
        b += f'<line x1="{x}" y1="{y0-10}" x2="{x}" y2="{y0+10}" stroke="{INK}" stroke-width="2.2"/>'
        if i in blanks:
            b += f'<rect x="{x-22}" y="{y0+16}" width="44" height="34" fill="white" stroke="{INK}" stroke-width="2"/>'
        else:
            b += f'<text x="{x}" y="{y0+38}" {F} font-size="{fs}" text-anchor="middle">{i*step}</text>'
        if arcs and i < n:
            b += (f'<path d="M{x+3},{y0-6} Q{x+unit/2},{y0-50} {x+unit-3},{y0-6}" fill="none" stroke="#1f8a8a" stroke-width="2.2"/>'
                  f'<text x="{x+unit/2}" y="{y0-34}" {F} font-size="15" fill="#1f8a8a" text-anchor="middle">+{step}</text>')
    out = svg._svg(2 * x0 + n * unit, y0 + 56, b)
    return W(out) if blanks else out


# ---------------------------------------------------------------- place value tables (compare to 1,000)
HEADC = ["#d6ecd0", "#fdeebd", "#f8cfca"]


def pvt(n, cw=62, rh=58, fs=36, blank=False):
    """an H T O table with the digits of n (blank=True: empty boxes to write in)."""
    s = f"{n:03d}" if isinstance(n, int) else str(n).rjust(3)
    b = ""
    for c in range(3):
        x = 4 + c * cw
        b += (f'<rect x="{x}" y="4" width="{cw}" height="32" fill="{HEADC[c]}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
              f'<text x="{x+cw/2}" y="27" {F} font-size="20" font-weight="700" text-anchor="middle">{"HTO"[c]}</text>'
              f'<rect x="{x}" y="36" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2" data-cell="0"/>')
        if not blank and s[c].strip():
            b += f'<text x="{x+cw/2}" y="{36+rh/2+fs*0.36}" {F} font-size="{fs}" text-anchor="middle">{s[c]}</text>'
    out = svg._svg(8 + 3 * cw, 40 + rh, b)
    return W(out) if blank else out


def pvt2(a, b, gap=90, fs=40):
    """two H T O tables with an empty circle between them (write <, > or =)."""
    A, B = pvt(a), pvt(b)
    wa = 8 + 3 * 62
    inner = lambda p: p[p.index('>') + 1:p.rindex('</svg>')]
    body = (inner(A) + f'<g transform="translate({wa+gap},0)">{inner(B)}</g>'
            f'<circle cx="{wa+gap/2}" cy="{36+29}" r="28" fill="white" stroke="{INK}" stroke-width="2.4"/>')
    return W(svg._svg(2 * wa + gap, 98, body))


def num_row(nums, fs=34, gap=40, per_row=3):
    """numbers spaced out in rows of `per_row`, to circle (no boxes)."""
    txt = [f"{v:,}" if isinstance(v, int) else str(v) for v in nums]
    cw = max(len(t) for t in txt) * fs * 0.62 + 24
    rows = [txt[i:i + per_row] for i in range(0, len(txt), per_row)]
    b = ""
    for r, row in enumerate(rows):
        for c, t in enumerate(row):
            b += f'<text x="{6+c*(cw+gap)+cw/2}" y="{12+fs+r*(fs+30)}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>'
    ncol = min(per_row, len(txt))
    return svg._svg(12 + ncol * (cw + gap) - gap, 26 + len(rows) * (fs + 30) - 30 + 6, b)


def cmp_line(a, b):
    """'476 ◯ 467': write <, > or =. (a box sized for one symbol)"""
    return f'<p class="big">{a} {SBOX} {b}</p>'


def col_sum(top, bot, op="+"):
    """a column addition or subtraction set out in H T O columns (test format), empty answer boxes."""
    from defs._w07_g2 import colm
    return colm(str(top), str(bot), op=op)


def named_rows(rows, fs=24, lw=80, gap=12):
    """rows of pictures with a name at the left of each: rows = [("Sara", svg), ("Omar", svg)]."""
    import re
    b, y, wmax = "", 4, 0
    for name, p in rows:
        m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', p)
        w, h = float(m.group(1)), float(m.group(2))
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p.strip())
        b += f'<text x="4" y="{y+h/2+fs*0.36}" {F} font-size="{fs}" font-weight="700">{name}</text>'
        b += f'<g transform="translate({lw},{y})">{inner}</g>'
        y += h + gap
        wmax = max(wmax, lw + w)
    return svg._svg(wmax + 4, y - gap + 4, b)


QD = "QR {S} and {S} dh"


def bar2(parts, whole=None, w=520, h=52, fs=20, colors=("#d6ecd0", "#fdeebd", "#cfe3f6")):
    """a part-whole bar: parts = labels (written in the parts, widths by text length); whole above (None = an
    empty bar to write the total in)."""
    tot = sum(max(len(p), 6) for p in parts)
    b = (f'<rect x="4" y="4" width="{w}" height="{h}" fill="white" stroke="{INK}" stroke-width="2" data-cell="0"/>')
    if whole is not None:
        b += f'<text x="{4+w/2}" y="{4+h/2+fs*0.36}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{whole}</text>'
    x = 4
    for i, p in enumerate(parts):
        pw = w * max(len(p), 6) / tot
        b += (f'<rect x="{x:.1f}" y="{4+h}" width="{pw:.1f}" height="{h}" fill="{colors[i % 3]}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
              f'<text x="{x+pw/2:.1f}" y="{4+h+h/2+fs*0.36}" {F} font-size="{fs}" text-anchor="middle">{p}</text>')
        x += pw
    out = svg._svg(w + 8, 2 * h + 8, b)
    return W(out) if whole is None else out


QD2 = '<p class="frame">QR&nbsp;' + SBOX + ' and ' + SBOX + '&nbsp;dh</p>'
_AMT = None


def keep_amounts(L):
    """amounts never break across lines (Tim, 24 Nov): 'QR 3 and 60 dh', 'QR 10', '25 dh' get non-breaking spaces in
    the prompt and in the text parts of q / work (never inside a picture)."""
    import re
    amt = re.compile(r'QR \d+(?: and \d+ dh)?|\b\d+ (?:dh|dirhams?)\b')

    def fix(s):
        if not isinstance(s, str): return s
        parts = re.split(r'(<svg\b.*?</svg>)', s, flags=re.S)
        return "".join(p if p.startswith("<svg") else amt.sub(lambda m: m.group(0).replace(" ", "&nbsp;"), p) for p in parts)
    for sec in ("prereq", "ido", "wedo", "youdo", "exit"):
        for p in L.get(sec, []):
            for k in ("prompt", "q", "work"):
                if k in p: p[k] = fix(p[k])
    for w in L.get("warm4", []):
        w["q"] = fix(w["q"])
    return L


def col(op, a, b):
    """the column method tool preloaded with this problem."""
    return {"k": "column", "op": op, "a": a, "b": b}


def pvx(n):
    return {"k": "pvchart", "digits": n}


def E(intro, *tools, **kw):
    """one upgrade entry for an older problem's note: its student line and tools (plus any changed field)."""
    d = dict(intro=intro, **kw)
    if tools: d["tools"] = list(tools)
    return d


def stack_all(L):
    """every a/b fraction in the teacher notes becomes a stacked fraction
    (Tim, 24 Nov: never a slash). Pictures (<svg>) are left alone."""
    import re
    frac = re.compile(r'(?<![\w/.\-])(\d+)/(\d+)(?![\w/])')
    skip = re.compile(r"<(svg|style|script)\b.*?</\1>|<[^>]+>|https?://\S+", re.S | re.I)

    def stack_fracs(h):
        if "/" not in h: return h
        out, i = [], 0
        one = lambda m: f'<span class="sfrac"><span class="fn">{m.group(1)}</span><span class="fd">{m.group(2)}</span></span>'
        for m in skip.finditer(h):
            out.append(frac.sub(one, h[i:m.start()])); out.append(m.group(0)); i = m.end()
        out.append(frac.sub(one, h[i:]))
        return "".join(out)

    def walk(o):
        if isinstance(o, str):
            out = stack_fracs(o)
            if out != o and hasattr(o, "kw"):              # a Guide D note that remembers its fields
                g = type(o)(out); g.kw = o.kw; return g
            return out
        if isinstance(o, list): return [walk(v) for v in o]
        if isinstance(o, dict): return {k: walk(v) for k, v in o.items()}
        return o
    for k in ("guide", "learn_guide", "warm_guide"):        # teacher notes are HTML; answers and slide lines are
        if k in L: L[k] = walk(L[k])                          # plain text the renderer stacks itself
    for sec in ("prereq", "ido", "wedo", "youdo", "exit"):
        for p in L.get(sec, []):
            if "guide" in p: p["guide"] = walk(p["guide"])
    return L


QDV = ('<p class="frame">QR&nbsp;' + SBOX + '</p><p class="frame">and&nbsp;' + SBOX + '&nbsp;dh</p>')   # narrow cells
