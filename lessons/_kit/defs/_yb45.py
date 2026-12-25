"""Shared helpers for year batch yb45 (G4 W20: understand percentages, percentages as fractions, percentages as
decimals; G5 W20: metric measures, convert metric measures, calculate with metric measures; K W21: measure mass,
measure capacity, before and after, days of the week). Not a lesson (the leading underscore keeps it from auto-loading).
Re-exports the yb18 / yb37 / yb38 note and sheet helpers and adds big, plain pictures: percent bars (10 parts with
10% or 0.1 labels), a three-column metric unit chart, a conversion ladder (× going down to the smaller unit, ÷ going
up), part-whole bars with measures, a measuring cup row next to a pitcher, routine picture cards in a row and a week strip
that starts on Sunday (the school week in Qatar; the weekend is Friday and Saturday). Every picture uses svg._svg."""
import re
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb18 import gd, N, attach, finish_warm, guide, nc, wq, TF, labeled, pick, choices  # noqa: F401
from defs._yb37 import (W, fr, frs, big, calc, Wm, vis, sf, sfrac, lines, yes_no, mc, tf_rows, big_boxes, finish,  # noqa: F401
                        bar_model, frac_bar)
from defs._yb37_dec import hsq, pvd, dline, tbar  # noqa: F401
from defs._yb38 import balance, glass, glasses, dial2, jug, weights, thing, pics  # noqa: F401
from defs._cc_b3 import icon  # noqa: F401
from defs._pk_b3 import act  # noqa: F401

FNT = 'font-family="Andika, sans-serif"'
INK = "#222"
BLUE, YEL, GRN, PNK, LBL = "#bfe0f5", "#ffd98a", "#cfe8c4", "#f8c4dc", "#dcebfa"


def T(x, y, s, fs=26, color=INK, weight="700", anchor="middle"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" {FNT} font-size="{fs}" font-weight="{weight}" fill="{color}" '
            f'text-anchor="{anchor}">{s}</text>')


def MS(**k):
    """a multi-step problem: grid paper beside it (multistep=True; work=True is cleared by the sheet)."""
    return dict(multistep=True, **k)


# ---------------------------------------------------------------- G4 percentages
def pbar(shade=0, parts=10, lab="pct", w=620, h=62, fs=None, top=None, write=False, blank=()):
    """a bar of `parts` equal parts, the first `shade` shaded. lab: "pct" (each part 10% for 10 parts, 25% for 4 ...),
    "dec" (0.1 ...), None. top: a label over the whole bar ("100%", "1"). blank: part indexes labeled with a box."""
    x0 = 8
    y0 = 52 if top else 8
    pw = (w - 2 * x0) / parts
    fs = fs or min(24, pw * 0.36)
    b = ""
    if top:
        b += (f'<path d="M{x0},{y0 - 8} v-12 H{w - x0} v12" fill="none" stroke="{INK}" stroke-width="2.4"/>'
              + T(w / 2, y0 - 26, top, 26))
    for i in range(parts):
        fill = BLUE if i < shade else "white"
        b += f'<rect x="{x0 + i * pw:.1f}" y="{y0}" width="{pw:.1f}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="2.4"/>'
        if i in blank:
            bw = min(pw - 10, 56)
            b += (f'<rect x="{x0 + i * pw + (pw - bw) / 2:.1f}" y="{y0 + 10}" width="{bw:.1f}" height="{h - 20}" rx="4" '
                  f'fill="white" stroke="#555" stroke-width="2"/>')
        elif lab:
            v = 100 // parts
            t = f"{v}%" if lab == "pct" else (f"{v / 100:g}" if lab == "dec" else lab)
            b += T(x0 + i * pw + pw / 2, y0 + h / 2 + fs * 0.36, t, fs)
    s = svg._svg(w, y0 + h + 8, b)
    return W(s) if (write or blank) else s


def hsq2(n, cell=24, n2=0):
    """a hundred square with n shaded blue then n2 shaded yellow (down the columns)."""
    return hsq(n, cell=cell, n2=n2)


def pcards(vals, w=118, h=74, fs=32, gap=18, per=None, letters=False):
    """value cards in a row, or in rows of `per` (to order or circle): '30%', '0.3', a stacked fraction as (n, d).
    letters: a letter A, B, C ... in the corner of each card."""
    per = per or len(vals)
    b = ""
    for i, v in enumerate(vals):
        x, y = 4 + (i % per) * (w + gap), 4 + (i // per) * (h + gap)
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff6d6" stroke="{INK}" stroke-width="2.4"/>'
        if isinstance(v, tuple):
            b += sfrac(x + w / 2, y + h / 2 + 2, v[0], v[1], fs * 0.8)
        else:
            b += T(x + w / 2, y + h / 2 + fs * 0.36, v, fs)
        if letters:
            b += T(x + 16, y + 26, chr(65 + i), 22, "#2f6fd1")
    rows = (len(vals) + per - 1) // per
    return svg._svg(min(per, len(vals)) * (w + gap) - gap + 8, rows * (h + gap) - gap + 8, b)


# ---------------------------------------------------------------- G5 metric measures
UNITS = [("Length", ["mm", "cm", "m", "km"]), ("Mass", ["g", "kg", "t"]), ("Capacity", ["mL", "L"])]


def unit_chart(w=600, fs=26, blanks=False, cols=UNITS):
    """the three-column metric unit chart: Length (mm cm m km), Mass (g kg t), Capacity (mL L).
    blanks=True: empty columns to sort units into."""
    cw = w / len(cols)
    rh = 46
    rows = max(len(u) for _, u in cols)
    H = 54 + rows * rh + 12
    fills = [BLUE, YEL, GRN]
    b = ""
    for i, (head, units) in enumerate(cols):
        x = 4 + i * cw
        b += (f'<rect x="{x:.1f}" y="4" width="{cw - 8:.1f}" height="48" rx="8" fill="{fills[i % 3]}" stroke="{INK}" stroke-width="2.4"/>'
              + T(x + (cw - 8) / 2, 38, head, fs))
        b += f'<rect x="{x:.1f}" y="56" width="{cw - 8:.1f}" height="{rows * rh + 6}" rx="8" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        if not blanks:
            for j, u in enumerate(units):
                b += T(x + (cw - 8) / 2, 56 + j * rh + rh * 0.72, u, fs + 2)
    s = svg._svg(w, H, b)
    return W(s) if blanks else s


def ladder(units, factors, w=640, fs=28, show=True, ask=None):
    """a conversion ladder in a row: units big to small, left to right. factors between them (1000, 100, 10).
    Above each gap: an arrow right "× f" (to the smaller unit); below: an arrow left "÷ f" (to the bigger unit).
    ask: gap index whose labels are boxes to fill."""
    n = len(units)
    bw = 92
    gap = (w - 8 - n * bw) / (n - 1)
    y0, bh = 62, 62
    b = ('<defs><marker id="ahb45" markerUnits="userSpaceOnUse" markerWidth="14" markerHeight="14" refX="12" refY="7" orient="auto">'
         '<path d="M0,0 L14,7 L0,14 Z" fill="#2f6fd1"/></marker><marker id="ahr45" markerUnits="userSpaceOnUse" markerWidth="14" '
         'markerHeight="14" refX="12" refY="7" orient="auto"><path d="M0,0 L14,7 L0,14 Z" fill="#c0392b"/></marker></defs>')
    for i, u in enumerate(units):
        x = 4 + i * (bw + gap)
        b += f'<rect x="{x:.1f}" y="{y0}" width="{bw}" height="{bh}" rx="10" fill="{LBL}" stroke="{INK}" stroke-width="2.6"/>'
        b += T(x + bw / 2, y0 + bh / 2 + fs * 0.36, u, fs + 4)
    for i, f in enumerate(factors):
        xa = 4 + i * (bw + gap) + bw + 6
        xb = xa + gap - 12
        b += (f'<path d="M{xa:.1f},{y0 - 8} Q{(xa + xb) / 2:.1f},{y0 - 34} {xb:.1f},{y0 - 8}" fill="none" stroke="#2f6fd1" stroke-width="3" marker-end="url(#ahb45)"/>'
              f'<path d="M{xb:.1f},{y0 + bh + 8} Q{(xa + xb) / 2:.1f},{y0 + bh + 34} {xa:.1f},{y0 + bh + 8}" fill="none" stroke="#c0392b" stroke-width="3" marker-end="url(#ahr45)"/>')
        if not show:
            continue
        if ask == i:
            for yy in (2, y0 + bh + 30):
                b += f'<rect x="{(xa + xb) / 2 - 46:.1f}" y="{yy}" width="92" height="34" rx="5" fill="white" stroke="#555" stroke-width="2"/>'
        else:
            b += T((xa + xb) / 2, y0 - 32, f"× {f:,}", fs - 4, "#2f6fd1")
            b += T((xa + xb) / 2, y0 + bh + 52, f"÷ {f:,}", fs - 4, "#c0392b")
    s = svg._svg(w, y0 + bh + 66, b)
    return W(s) if ask is not None else s


def mbar(total, parts, w=620, h=64, fs=26, cols=(BLUE, YEL, GRN, PNK)):
    """a part-whole bar with measures. total: label over the whole ('?' draws a box). parts: [(share, label)], share =
    the part's relative width, label a measure or '?' (a box)."""
    x0, y0 = 10, 58
    tot = sum(s for s, _ in parts)
    b = f'<path d="M{x0},{y0 - 10} v-12 H{w - x0} v12" fill="none" stroke="{INK}" stroke-width="2.4"/>'
    if total == "?":
        b += f'<rect x="{w / 2 - 50:.1f}" y="2" width="100" height="40" rx="5" fill="white" stroke="#555" stroke-width="2"/>'
    else:
        b += T(w / 2, y0 - 28, total, fs)
    x, below = x0, False
    for i, (sh, lab) in enumerate(parts):
        pw = (w - 2 * x0) * sh / tot
        b += f'<rect x="{x:.1f}" y="{y0}" width="{pw:.1f}" height="{h}" fill="{cols[i % len(cols)]}" stroke="{INK}" stroke-width="2.4"/>'
        if lab == "?":
            bw = min(pw - 14, 100)
            b += f'<rect x="{x + (pw - bw) / 2:.1f}" y="{y0 + 10}" width="{bw:.1f}" height="{h - 20}" rx="4" fill="white" stroke="#555" stroke-width="2"/>'
        elif len(str(lab)) * fs * 0.56 > pw - 8:      # too wide for its part ("200 mL" in 1 tenth): write it under the bar
            b += T(x + pw / 2, y0 + h + fs + 4, lab, fs); below = True
        else:
            b += T(x + pw / 2, y0 + h / 2 + fs * 0.36, lab, fs)
        x += pw
    s = svg._svg(w, y0 + h + 8 + (fs + 8 if below else 0), b)
    return W(s) if (total == "?" or any(l == "?" for _, l in parts)) else s


def objrow(names, s=100, gap=36, labels=None, fs=26):
    """object pictures (defs._cc_b3.icon) side by side, a word or letter under each."""
    items = [icon(n, s=s) for n in names]
    if labels is None:
        return labeled(items, gap=gap)
    sizes = [tuple(float(v) for v in re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', p).groups()) for p in items]
    H = max(h for _, h in sizes)
    b, x = "", 4
    for p, (w, h), lab in zip(items, sizes, labels):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p.strip())
        b += f'<g transform="translate({x:.1f},{H - h:.1f})">{inner}</g>' + T(x + w / 2, H + fs + 8, lab, fs)
        x += w + gap
    return svg._svg(x - gap + 8, H + fs + 16, b)


def ruler_cm(length=10, start=0, end=7, w=620, fs=20, obj_lab=None):
    """a centimeter ruler with mm marks and a bar (the object) from start to end."""
    x0, unit = 20, (w - 40) / length
    y = 70
    b = f'<rect x="{x0 - 10}" y="{y}" width="{w - 20}" height="66" rx="6" fill="#fff3c4" stroke="{INK}" stroke-width="2.4"/>'
    for i in range(length * 10 + 1):
        xx = x0 + i * unit / 10
        hh = 26 if i % 10 == 0 else 18 if i % 5 == 0 else 11
        b += f'<line x1="{xx:.1f}" y1="{y}" x2="{xx:.1f}" y2="{y + hh}" stroke="{INK}" stroke-width="{2 if i % 10 == 0 else 1.2}"/>'
        if i % 10 == 0:
            b += T(xx, y + 50, i // 10, fs)
    b += f'<rect x="{x0 + start * unit:.1f}" y="20" width="{(end - start) * unit:.1f}" height="40" rx="8" fill="#f28c28" stroke="{INK}" stroke-width="2.4"/>'
    if obj_lab:
        b += T(x0 + (start + end) / 2 * unit, 48, obj_lab, 22, "white")
    return svg._svg(w, y + 74, b)


# ---------------------------------------------------------------- K capacity: cups next to a container
def cups_fill(kind, n, full=True, s=0.8, cups_per_row=5, level=1.0):
    """a container (glass kind) on the left, '=' and n cups on the right (full: water to the top; else half full)."""
    c = glass(level, kind, s=s * 1.25)
    cw, ch = [float(v) for v in re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', c).groups()]
    cup = glass(1.0 if full else 0.55, "cup", s=s)
    uw, uh = [float(v) for v in re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', cup).groups()]
    rows = (n + cups_per_row - 1) // cups_per_row
    per = min(n, cups_per_row)
    H = max(ch, rows * (uh + 8))
    b = f'<g transform="translate(0,{H - ch:.1f})">{re.sub(r"^<svg[^>]*>|</svg>$", "", c.strip())}</g>'
    b += T(cw + 30, H / 2 + 14, "=", 48)
    x1 = cw + 62
    for i in range(n):
        r, k = i // cups_per_row, i % cups_per_row
        b += f'<g transform="translate({x1 + k * (uw + 4):.1f},{H - (rows - r) * (uh + 8) + 4:.1f})">{re.sub(r"^<svg[^>]*>|</svg>$", "", cup.strip())}</g>'
    return nc(svg._svg(x1 + per * (uw + 4) + 4, H + 6, b))


def cupline(n, full=True, s=0.9):
    """n cups in a row (full or not full)."""
    cup = glass(1.0 if full else 0.55, "cup", s=s)
    return nc(svg.side_by_side(*([cup] * n), gap=8))


# ---------------------------------------------------------------- K time: routine cards and the week
NIGHT = {"bed", "pjs"}


def rcards(kinds, s=170, gap=22, labels=None, fs=28, nums=False, night=()):
    """routine picture cards in a row (day sky or night sky), a letter or word under each (labels), or none.
    night: other cards that also get the night sky."""
    items = [act(k, night=k in NIGHT or k in night, s=s) for k in kinds]
    w, h = s, s * 0.85
    lab = labels if labels is not None else ([chr(65 + i) for i in range(len(kinds))] if not nums else None)
    b, x = "", 4
    for i, it in enumerate(items):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', it.strip())
        b += f'<g transform="translate({x:.1f},4)">{inner}</g>'
        if lab:
            b += T(x + w / 2, h + fs + 12, lab[i], fs)
        x += w + gap
    return nc(svg._svg(x - gap + 8, h + (fs + 20 if lab else 8), b))


def rbox_row(kinds, s=150, gap=20):
    """routine cards with an empty box under each (write 1, 2, 3 to order them)."""
    items = [act(k, night=k in NIGHT, s=s) for k in kinds]
    w, h = s, s * 0.85
    b, x = "", 4
    for it in items:
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', it.strip())
        b += f'<g transform="translate({x:.1f},4)">{inner}</g>'
        k = kinds[len(re.findall(r'<rect x="[0-9.]+" y="[0-9.]+" width="68"', b))]
        b += T(x + w / 2, h + 34, WORD.get(k, k), 24)
        b += f'<rect x="{x + w / 2 - 34:.1f}" y="{h + 46:.1f}" width="68" height="60" rx="8" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        x += w + gap
    return W(svg._svg(x - gap + 8, h + 114, b))


DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
SHORT = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]


def wstrip(hl=None, blanks=(), short=True, s=88, fs=26, weekend=True, start=0, n=7, mark=None):
    """the week strip, Sunday first (as the school week in Qatar). hl: index (0 = Sunday) shaded yellow ("today");
    blanks: indexes shown as an empty box to fill; weekend: Friday and Saturday shaded pink. start/n: show n days
    from start (wraps round to the next week). mark: {index: word} written under a day (e.g. "today")."""
    names = SHORT if short else DAYS
    b = ""
    for j in range(n):
        i = (start + j) % 7
        x = 4 + j * s
        fill = "#fff3a8" if hl == i else (PNK if weekend and i in (5, 6) else LBL)
        b += f'<rect x="{x}" y="4" width="{s}" height="66" fill="{fill}" stroke="{INK}" stroke-width="2.4"/>'
        if i in blanks:
            b += f'<rect x="{x + 8}" y="14" width="{s - 16}" height="46" rx="6" fill="white" stroke="#555" stroke-width="2"/>'
        else:
            b += T(x + s / 2, 46, names[i], fs)
        if mark and i in mark:
            b += T(x + s / 2, 100, mark[i], fs - 4, "#2f6fd1")
    out = svg._svg(n * s + 8, 108 if mark else 76, b)
    return W(out) if blanks else out


def dcards(names, w=170, h=64, fs=28, gap=16, per=None):
    """day-name cards in a row (or in rows of `per`)."""
    per = per or len(names)
    b = ""
    for i, d in enumerate(names):
        r, c = i // per, i % per
        x, y = 4 + c * (w + gap), 4 + r * (h + gap)
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{LBL}" stroke="{INK}" stroke-width="2.4"/>'
        b += T(x + w / 2, y + h / 2 + fs * 0.36, d, fs)
    rows = (len(names) + per - 1) // per
    return svg._svg(min(len(names), per) * (w + gap) - gap + 8, rows * (h + gap) - gap + 8, b)


WORD = {"wake": "wake up", "bowl": "breakfast", "school": "school", "bed": "bed", "brush": "brush teeth", "play": "play",
        "pjs": "pajamas", "book": "read"}


def rc(kinds, s=170, letters=False, **k):
    """routine cards with their words under them (or letters A, B, C)."""
    return rcards(kinds, s=s, labels=None if letters else [WORD[x] for x in kinds], **k)


def dbox(w=560, h=230):
    """an empty box to draw in."""
    return W(svg._svg(w + 8, h + 8, f'<rect x="4" y="4" width="{w}" height="{h}" rx="16" fill="white" stroke="{INK}" stroke-width="3"/>'))
