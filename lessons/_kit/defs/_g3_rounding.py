"""Shared drawings for the G3 W13 place value lessons (WRM Y4 Autumn Block 1 Steps 8 to 17): big full-width
rounding number lines with the halfway mark shown clearly, the 1 / 10 / 100 / 1,000 more or less table,
a Roman numeral key and sentence frames. Not a lesson file (leading underscore)."""
import svg
from svg import _svg
BOX = '<span class="box"></span>'
from defs._g3_place_value import F, ORANGE, fmt, write

RED = "#c0392b"
GREEN = "#2e8b3a"


# ---------------------------------------------------------------- rounding number line
def rline(lo, hi, n=10, value=None, labels="all", end_boxes=False, half=True, half_box=False, arrow=None,
          W=760, fs=22, unit="", nearer=False, show_half_word=True):
    """A big rounding number line from lo to hi with n equal intervals.
    labels: "all", "ends", "none" or a list of values printed under their marks.
    end_boxes: empty write-in boxes under the two ends (students write the two multiples).
    half: the halfway mark is taller and red, with the word 'halfway' under it.
    half_box: an empty red box under the halfway mark instead of its number.
    value: draw an orange arrow to this value. arrow: None = the value is printed in the arrow box,
           '' = arrow only, '?' = an empty box to write in.
    nearer: a green arc from the value to the nearer end (used on answer pictures)."""
    L, R = 54, W - 54
    top = 66 if value is not None else 26
    y = top + 14
    step = (hi - lo) / n
    X = lambda v: L + (v - lo) / (hi - lo) * (R - L)
    marks = [lo + i * step for i in range(n + 1)]
    mid = (lo + hi) / 2
    if labels == "all": lab = set(marks)
    elif labels == "ends": lab = {lo, hi}
    elif labels == "none": lab = set()
    else: lab = set(labels)
    if end_boxes: lab -= {lo, hi}
    if half_box: lab.discard(mid)
    b = f'<line x1="{L-18}" y1="{y}" x2="{R+18}" y2="{y}" stroke="#222" stroke-width="3"/>'
    H = y + 20
    for v in marks:
        x = X(v)
        big = v in (lo, hi)
        hh = 17 if big else 12
        if half and abs(v - mid) < 1e-9:
            continue
        b += f'<line x1="{x:.1f}" y1="{y-hh}" x2="{x:.1f}" y2="{y+hh}" stroke="#222" stroke-width="{3 if big else 2.4}"/>'
    if half:
        x = X(mid)
        b += f'<line x1="{x:.1f}" y1="{y-24}" x2="{x:.1f}" y2="{y+24}" stroke="{RED}" stroke-width="4"/>'
    for v in marks:
        x = X(v)
        is_mid = half and abs(v - mid) < 1e-9
        if v in lab:
            t = fmt(int(round(v))) + (f" {unit}" if unit else "")
            col = RED if is_mid else "#111"
            wt = 700 if (is_mid or v in (lo, hi)) else 400
            f2 = fs if (is_mid or v in (lo, hi) or n <= 5) else fs - 3
            b += f'<text x="{x:.1f}" y="{y+48}" {F} font-size="{f2}" font-weight="{wt}" fill="{col}" text-anchor="middle">{t}</text>'
            H = max(H, y + 56)
    bw = 92
    # write-in boxes: one joined box with a space per digit of the number that goes there (Tim, 4 Dec; DESIGN_RULES 1):
    # a thick outer border, light gray dashed dividers, a comma on the divider before the last 3 digits
    def jrect(xc, yt, v, stroke="#111", maxw=None):
        t = f"{v:,}"; nd = sum(c.isdigit() for c in t)
        cw = 28 if maxw is None else max(18, min(28, (maxw - 6) / nd)); w = cw * nd; x0 = xc - w / 2; h = 38
        out = f'<rect x="{x0:.1f}" y="{yt}" width="{w:.1f}" height="{h}" rx="6" fill="white" stroke="{stroke}" stroke-width="2.6"/>'
        k = 0
        for i, c in enumerate(t):
            if not c.isdigit():
                out += f'<text x="{x0 + k * cw:.1f}" y="{yt + h + 2}" {F} font-size="22" font-weight="900" fill="#111" text-anchor="middle">,</text>'
                continue
            if k: out += f'<line x1="{x0 + k * cw:.1f}" y1="{yt + 4}" x2="{x0 + k * cw:.1f}" y2="{yt + h - 4}" stroke="#888" stroke-width="2" stroke-dasharray="4 3"/>'
            k += 1
        return out
    if end_boxes:
        for v in (lo, hi):
            b += jrect(X(v), y + 24, v, maxw=2 * (R - L) / n + 40)
        H = max(H, y + 66)
    if half and half_box:
        b += jrect(X(mid), y + 28, int(mid), stroke=RED)
        H = max(H, y + 70)
    if half and show_half_word:
        x = X(mid)
        yy = H + 20
        b += f'<text x="{x:.1f}" y="{yy}" {F} font-size="{fs-4}" font-weight="700" fill="{RED}" text-anchor="middle">halfway</text>'
        H = yy + 6
    if value is not None:
        x = X(value)
        if arrow != "":
            b += f'<rect x="{x-bw/2:.1f}" y="4" width="{bw}" height="38" rx="5" fill="white" stroke="#555" stroke-width="2"/>'
            if arrow is None:
                b += f'<text x="{x:.1f}" y="31" {F} font-weight="700" font-size="{fs+1}" text-anchor="middle">{fmt(value)}</text>'
        b += (f'<line x1="{x:.1f}" y1="{44 if arrow != "" else 14}" x2="{x:.1f}" y2="{y-12}" stroke="{ORANGE}" stroke-width="3.4"/>'
              f'<polygon points="{x-8:.1f},{y-20} {x+8:.1f},{y-20} {x:.1f},{y-6}" fill="{ORANGE}"/>')
        if nearer:
            to = lo if value - lo < hi - value else hi
            x2 = X(to)
            b += (f'<path d="M{x:.1f},{y+4} Q{(x+x2)/2:.1f},{y+40} {x2:.1f},{y+4}" fill="none" stroke="{GREEN}" '
                  f'stroke-width="3" stroke-dasharray="7 5"/>')
    s = _svg(W, H + 4, b)
    return write(s) if (end_boxes or half_box or arrow == "?") else s


def rframe(unit):
    """the rounding routine as sentence frames."""
    return (f'<p class="frame">It is between {BOX} and {BOX}.</p>'
            f'<p class="frame">It rounds to {BOX}.</p>')


def round_to(v, u):
    """round half up, as taught in school."""
    return (v + u // 2) // u * u


# ---------------------------------------------------------------- more / less table
def ml_table(number, cols=("100 less", "10 less", None, "10 more", "100 more"), cw=128, fill=None):
    """a one-row table: headings across the top, the number in the middle (None column), blanks to write in.
    fill: dict col-heading -> text (to print some answers)."""
    fill = fill or {}
    hh, bh = 40, 56
    b = ""
    for i, c in enumerate(cols):
        x = 2 + i * cw
        head = "Number" if c is None else c
        hf = "#f9d65c" if c is None else ("#cfe0f5" if "less" in head else "#d6ecd2")
        b += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{hf}" stroke="#222" stroke-width="1.6"/>'
              f'<text x="{x+cw/2}" y="{2+hh/2+7}" {F} font-size="19" font-weight="700" text-anchor="middle">{head}</text>'
              f'<rect x="{x}" y="{2+hh}" width="{cw}" height="{bh}" fill="white" stroke="#222" stroke-width="1.6"/>')
        t = fmt(number) if c is None else fill.get(c, "")
        if t:
            b += f'<text x="{x+cw/2}" y="{2+hh+bh/2+9}" {F} font-size="25" font-weight="{700 if c is None else 400}" text-anchor="middle">{t}</text>'
    return write(_svg(4 + len(cols) * cw, 4 + hh + bh, b))


# ---------------------------------------------------------------- Roman numerals
ROMAN = [("I", 1), ("V", 5), ("X", 10), ("L", 50), ("C", 100)]


def roman(n):
    out = ""
    for s, v in (("C", 100), ("XC", 90), ("L", 50), ("XL", 40), ("X", 10), ("IX", 9), ("V", 5), ("IV", 4), ("I", 1)):
        while n >= v:
            out += s; n -= v
    return out


def roman_key(items=ROMAN, cw=104, hide=()):
    """two-row key: Roman letter on top, its value underneath (hide = values to leave blank)."""
    hh, bh = 56, 52
    b = ""
    for i, (s, v) in enumerate(items):
        x = 2 + i * cw
        b += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="#efe6f7" stroke="#222" stroke-width="1.6"/>'
              f'<text x="{x+cw/2}" y="{2+hh/2+13}" font-family="Georgia, serif" font-size="38" font-weight="700" text-anchor="middle">{s}</text>'
              f'<rect x="{x}" y="{2+hh}" width="{cw}" height="{bh}" fill="white" stroke="#222" stroke-width="1.6"/>')
        if v not in hide:
            b += f'<text x="{x+cw/2}" y="{2+hh+bh/2+10}" {F} font-size="28" text-anchor="middle">{v}</text>'
    s = _svg(4 + len(items) * cw, 4 + hh + bh, b)
    return write(s) if hide else s


def roman_cards(text, w=58, h=74, gap=8, col="#6a4c93"):
    """a Roman numeral built from letter cards, e.g. 'XXIII'."""
    b = ""
    for i, ch in enumerate(text):
        x = 2 + i * (w + gap)
        b += (f'<rect x="{x}" y="2" width="{w}" height="{h}" rx="7" fill="#f6f1fb" stroke="{col}" stroke-width="2.4"/>'
              f'<text x="{x+w/2}" y="{2+h/2+15}" font-family="Georgia, serif" font-size="44" font-weight="700" text-anchor="middle">{ch}</text>')
    return _svg(4 + len(text) * (w + gap) - gap, h + 4, b)


def roman_parts(text, groups):
    """a Roman numeral split into groups with the value of each group underneath: groups = [("XX", 20), ("III", 3)]."""
    w, h, gap, ggap = 52, 66, 6, 30
    b, x = "", 2
    for g, v in groups:
        x0 = x
        for ch in g:
            b += (f'<rect x="{x}" y="2" width="{w}" height="{h}" rx="7" fill="#f6f1fb" stroke="#6a4c93" stroke-width="2.4"/>'
                  f'<text x="{x+w/2}" y="{2+h/2+14}" font-family="Georgia, serif" font-size="40" font-weight="700" text-anchor="middle">{ch}</text>')
            x += w + gap
        xc = (x0 + x - gap) / 2
        b += (f'<path d="M{x0+2},{h+12} Q{xc},{h+30} {x-gap-2},{h+12}" fill="none" stroke="{GREEN}" stroke-width="2.4"/>'
              f'<text x="{xc}" y="{h+58}" {F} font-size="26" font-weight="700" text-anchor="middle">{v}</text>')
        x += ggap - gap
    return _svg(x - ggap + gap + 4, h + 66, b)


def clock_roman(hour, minute=0, r=96):
    """a clock face with Roman numerals I to XII."""
    import math
    cx = cy = r + 6
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="#222" stroke-width="4"/>'
    for k in range(60):
        a = math.radians(k * 6 - 90)
        r1 = r - (11 if k % 5 == 0 else 5)
        b += (f'<line x1="{cx+r1*math.cos(a):.1f}" y1="{cy+r1*math.sin(a):.1f}" x2="{cx+(r-2)*math.cos(a):.1f}" '
              f'y2="{cy+(r-2)*math.sin(a):.1f}" stroke="#222" stroke-width="{2.4 if k % 5 == 0 else 1}"/>')
    for h in range(1, 13):
        a = math.radians(h * 30 - 90)
        rr = r - 30
        b += (f'<text x="{cx+rr*math.cos(a):.1f}" y="{cy+rr*math.sin(a)+7:.1f}" font-family="Georgia, serif" font-size="{17 if len(roman(h)) > 3 else 19}" '
              f'font-weight="700" text-anchor="middle">{roman(h)}</text>')
    am = math.radians(minute * 6 - 90)
    ah = math.radians((hour % 12) * 30 + minute * 0.5 - 90)
    b += (f'<line x1="{cx}" y1="{cy}" x2="{cx+r*0.48*math.cos(ah):.1f}" y2="{cy+r*0.48*math.sin(ah):.1f}" stroke="#222" stroke-width="7" stroke-linecap="round"/>'
          f'<line x1="{cx}" y1="{cy}" x2="{cx+r*0.78*math.cos(am):.1f}" y2="{cy+r*0.78*math.sin(am):.1f}" stroke="#1f5fa8" stroke-width="4.5" stroke-linecap="round"/>'
          f'<circle cx="{cx}" cy="{cy}" r="6" fill="#222"/>')
    return _svg(2 * cx, 2 * cy, svg.lift_numbers(b))


def ml_vtable(heads, hw=150, bw=130, rh=46):
    """a vertical write-in table: one row per heading (e.g. '1,000 more'), an empty box to the right."""
    b = ""
    for i, h in enumerate(heads):
        y = 2 + i * rh
        hf = "#cfe0f5" if "less" in h else "#d6ecd2"
        b += (f'<rect x="2" y="{y}" width="{hw}" height="{rh}" fill="{hf}" stroke="#222" stroke-width="1.6"/>'
              f'<text x="{2+hw/2}" y="{y+rh/2+7}" {F} font-size="20" font-weight="700" text-anchor="middle">{h}</text>'
              f'<rect x="{2+hw}" y="{y}" width="{bw}" height="{rh}" fill="white" stroke="#222" stroke-width="1.6"/>')
    return write(_svg(4 + hw + bw, 4 + len(heads) * rh, b))


def machine(inp, op, out=None, plus=True):
    """a function machine: input -> operation -> output box (out None = empty box to write in)."""
    col = "#cfe0f5" if plus else "#f6d3cf"
    b = (f'<rect x="2" y="10" width="130" height="56" rx="28" fill="#fff6d6" stroke="#222" stroke-width="2"/>'
         f'<text x="67" y="47" font-family="Georgia, serif" font-size="28" font-weight="700" text-anchor="middle">{inp}</text>'
         f'<path d="M138,38 H168" stroke="{RED}" stroke-width="3.4"/><polygon points="168,30 182,38 168,46" fill="{RED}"/>'
         f'<rect x="186" y="10" width="92" height="56" rx="6" fill="{col}" stroke="#222" stroke-width="2"/>'
         f'<text x="232" y="47" {F} font-size="26" font-weight="700" text-anchor="middle">{op}</text>'
         f'<path d="M284,38 H314" stroke="{RED}" stroke-width="3.4"/><polygon points="314,30 328,38 314,46" fill="{RED}"/>'
         f'<rect x="332" y="6" width="150" height="64" rx="6" fill="white" stroke="#222" stroke-width="2.6"/>')
    if out:
        b += f'<text x="407" y="47" font-family="Georgia, serif" font-size="28" font-weight="700" text-anchor="middle">{out}</text>'
    s = _svg(486, 76, b)
    return s if out else write(s)


def trio(rows, cw=(110, 200, 160), rh=62):
    """table Number | Words | Roman numeral; rows of (number, words, roman), None = empty cell to write in."""
    heads = ("Number", "Words", "Roman numeral")
    b, x0 = "", 2
    xs = [2, 2 + cw[0], 2 + cw[0] + cw[1]]
    for i, h in enumerate(heads):
        b += (f'<rect x="{xs[i]}" y="2" width="{cw[i]}" height="40" fill="#efe6f7" stroke="#222" stroke-width="1.6"/>'
              f'<text x="{xs[i]+cw[i]/2}" y="29" {F} font-size="{22 if i < 2 else 19}" font-weight="700" text-anchor="middle">{h}</text>')
    for r, row in enumerate(rows):
        y = 42 + r * rh
        for i, v in enumerate(row):
            b += f'<rect x="{xs[i]}" y="{y}" width="{cw[i]}" height="{rh}" fill="white" stroke="#222" stroke-width="1.6"/>'
            if v is not None:
                fam = 'font-family="Georgia, serif" font-weight="700"' if i == 2 else F
                b += f'<text x="{xs[i]+cw[i]/2}" y="{y+rh/2+9}" {fam} font-size="{30 if i != 1 else 24}" text-anchor="middle">{v}</text>'
    return write(_svg(4 + sum(cw), 44 + len(rows) * rh, b))
