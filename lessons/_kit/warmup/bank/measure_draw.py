"""Drawings for the Measurement bank (bank/measure.py): rulers, clocks, scales, pitchers, balances, coins and notes, bar
models, shapes with labeled sides, tables and time lines. All our own SVG (no White Rose, Corbett or K5 Learning art).

Rules (warmups-all brief, picture rules): the reading is exact (an object ends exactly on its length, a pointer exactly
on its mark); labels are 20 or more in the drawing's own units on drawings about 300 to 500 wide; nothing runs past the
viewBox; drawings are wider than tall (about 1.4 to 3.5 to 1) so they fill a warm-up or homework card.
The parts that solve() reads back carry a class: clock hands 'hh' / 'mh', ruler labels 'rl' and the object 'obj',
scale labels 'sl' and the pointer 'ptr', pitcher labels 'jl' and the water 'water', coin and note labels 'cn',
grid shapes 'gp' (with data-cell, the size of one square)."""
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from clock import clock_svg  # noqa: E402

INK, RED, BLUE, GREEN = '#222', '#C62828', '#1F4E8C', '#2e7d32'
F = 'font-family="Andika, sans-serif"'
WATER = '#8cc8f0'


def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">{body}</svg>'


def T(x, y, t, fs=22, anchor='middle', fill=INK, bold=False, cls=''):
    c = f' class="{cls}"' if cls else ''
    return (f'<text{c} x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs:.0f}"{" font-weight=\"700\"" if bold else ""} '
            f'fill="{fill}" text-anchor="{anchor}">{t}</text>')


def fmt(v):
    v = round(v, 6)
    if v == int(v): v = int(v)
    return f'{v:,}' if isinstance(v, int) else f'{v:g}'


# ---------------------------------------------------------------- objects to measure (drawn left to right, x0 to x1)
OBJ_COL = {'pencil': '#f2c300', 'crayon': '#d62828', 'ribbon': '#7b4fc9', 'straw': '#4fa3e0', 'eraser': '#f48fb1',
           'marker': '#2e7d32', 'key': '#c9a227', 'spoon': '#9aa3ad', 'stick': '#a0703c', 'rope': '#c98a3c'}


def obj(kind, x0, x1, y, h):
    """an object from x0 to x1 (exactly), centered on height y, h tall."""
    c = OBJ_COL.get(kind, '#f2c300')
    L = x1 - x0
    t, b = y - h / 2, y + h / 2
    k = f'stroke="{INK}" stroke-width="2" stroke-linejoin="round"'
    if kind == 'pencil':
        tip = min(h * 1.1, L * .3)
        s = (f'<rect x="{x0:.1f}" y="{t:.1f}" width="{L - tip:.1f}" height="{h:.1f}" fill="{c}" {k}/>'
             f'<rect x="{x0:.1f}" y="{t:.1f}" width="{min(h * .5, L * .12):.1f}" height="{h:.1f}" fill="#f48fb1" {k}/>'
             f'<polygon points="{x1 - tip:.1f},{t:.1f} {x1:.1f},{y:.1f} {x1 - tip:.1f},{b:.1f}" fill="#f4d9a6" {k}/>'
             f'<polygon points="{x1 - tip * .3:.1f},{y - h * .15:.1f} {x1:.1f},{y:.1f} {x1 - tip * .3:.1f},{y + h * .15:.1f}" fill="#555"/>')
    elif kind == 'crayon':
        tip = min(h * .8, L * .25)
        s = (f'<rect x="{x0:.1f}" y="{t:.1f}" width="{L - tip:.1f}" height="{h:.1f}" rx="3" fill="{c}" {k}/>'
             f'<rect x="{x0 + (L - tip) * .2:.1f}" y="{t:.1f}" width="{(L - tip) * .6:.1f}" height="{h:.1f}" fill="#f6b3b3" {k}/>'
             f'<polygon points="{x1 - tip:.1f},{t + h * .1:.1f} {x1:.1f},{y - h * .18:.1f} {x1:.1f},{y + h * .18:.1f} {x1 - tip:.1f},{b - h * .1:.1f}" fill="{c}" {k}/>')
    elif kind == 'key':
        rr = min(h * .55, L * .22)
        s = (f'<rect x="{x0 + rr * 1.6:.1f}" y="{y - h * .14:.1f}" width="{L - rr * 1.6:.1f}" height="{h * .28:.1f}" fill="{c}" {k}/>'
             f'<rect x="{x1 - L * .22:.1f}" y="{y + h * .14:.1f}" width="{L * .07:.1f}" height="{h * .26:.1f}" fill="{c}" {k}/>'
             f'<rect x="{x1 - L * .1:.1f}" y="{y + h * .14:.1f}" width="{L * .06:.1f}" height="{h * .2:.1f}" fill="{c}" {k}/>'
             f'<circle cx="{x0 + rr:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="{c}" {k}/>'
             f'<circle cx="{x0 + rr:.1f}" cy="{y:.1f}" r="{rr * .4:.1f}" fill="white" {k}/>')
    elif kind == 'spoon':
        bw = min(L * .3, h * 1.6)
        s = (f'<rect x="{x0:.1f}" y="{y - h * .13:.1f}" width="{L - bw * .9:.1f}" height="{h * .26:.1f}" rx="4" fill="{c}" {k}/>'
             f'<ellipse cx="{x1 - bw / 2:.1f}" cy="{y:.1f}" rx="{bw / 2:.1f}" ry="{h * .45:.1f}" fill="{c}" {k}/>')
    elif kind == 'straw':
        s = f'<rect x="{x0:.1f}" y="{y - h * .25:.1f}" width="{L:.1f}" height="{h * .5:.1f}" fill="white" {k}/>'
        n = max(2, int(L / 22))
        for i in range(n):
            xa = x0 + 6 + i * (L - 12) / n
            s += f'<rect x="{xa:.1f}" y="{y - h * .25 + 1:.1f}" width="{(L - 12) / n / 2:.1f}" height="{h * .5 - 2:.1f}" fill="{c}"/>'
        s += f'<rect x="{x0:.1f}" y="{y - h * .25:.1f}" width="{L:.1f}" height="{h * .5:.1f}" fill="none" {k}/>'
    elif kind in ('eraser', 'marker'):
        cap = L * .28 if kind == 'marker' else 0
        s = f'<rect x="{x0:.1f}" y="{t:.1f}" width="{L:.1f}" height="{h:.1f}" rx="6" fill="{c if kind == "eraser" else "white"}" {k}/>'
        if kind == 'marker':
            s += f'<rect x="{x1 - cap:.1f}" y="{t:.1f}" width="{cap:.1f}" height="{h:.1f}" rx="6" fill="{c}" {k}/>'
        else:
            s += f'<rect x="{x0 + L * .55:.1f}" y="{t:.1f}" width="{L * .45:.1f}" height="{h:.1f}" rx="6" fill="#4fa3e0" {k}/>'
    else:   # ribbon, stick, rope: a plain strip
        s = f'<rect x="{x0:.1f}" y="{y - h * .32:.1f}" width="{L:.1f}" height="{h * .64:.1f}" rx="3" fill="{c}" {k}/>'
    return f'<g class="obj">{s}</g>'


# ---------------------------------------------------------------- rulers
def ruler_pic(n, length, kind='pencil', start=0, minor=None, unit_txt='cm', guides=False, label_every=1, W=380, mult=1):
    """a ruler 0..n with the object from `start` to `start + length` above it (in ruler units). minor: tick marks per unit
    (10 = millimeters, 2 = half units). mult: the label of mark v is v * mult (10: a mm ruler, or a tape in 10 cm)."""
    m = 30
    ppu = (W - 2 * m) / n
    X = lambda v: m + v * ppu
    oy, oh = 36, 48
    ry, rh = 70, 84
    b = obj(kind, X(start), X(start + length), oy, oh)
    b += f'<rect x="{X(0) - 16:.1f}" y="{ry}" width="{X(n) - X(0) + 32:.1f}" height="{rh}" rx="6" fill="#fdf3c4" stroke="{INK}" stroke-width="2"/>'
    sub = minor or 1
    for i in range(n * sub + 1):
        x = X(i / sub)
        L = 26 if i % sub == 0 else (17 if sub == 10 and i % 5 == 0 else 11)
        b += f'<line x1="{x:.1f}" y1="{ry}" x2="{x:.1f}" y2="{ry + L}" stroke="{INK}" stroke-width="{2.2 if i % sub == 0 else 1.2}"/>'
    for v in range(0, n + 1, label_every):
        b += T(X(v), ry + 54, str(v * mult), 24 if len(str(v * mult)) < 3 else 20, cls='rl')
    b += T(X(n) + 12, ry + rh - 6, unit_txt, 18, anchor='end', fill='#555')
    if guides:
        for v in (start, start + length):
            b += f'<line x1="{X(v):.1f}" y1="{oy + oh / 2 + 2}" x2="{X(v):.1f}" y2="{ry}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="5 4"/>'
    return svg(W, ry + rh + 4, b)


def parcel(text, W=170, H=120):
    """a package with a mass tag (all options the same size)."""
    b = (f'<rect x="6" y="8" width="158" height="106" rx="6" fill="#d7a86e" stroke="{INK}" stroke-width="3"/>'
         f'<line x1="85" y1="8" x2="85" y2="114" stroke="#8d5a2b" stroke-width="6"/>'
         f'<rect x="16" y="36" width="138" height="50" rx="6" fill="white" stroke="{INK}" stroke-width="2"/>'
         + T(85, 72, text, 34, bold=True))
    return svg(W, H, b)


# ---------------------------------------------------------------- clocks (ONLY the shared lessons/_kit/clock.py)
def clock(h, m, key=False, label=None, size=200):
    """the shared clock (clock_svg: hour hand blue and short, minute hand red and long), with plain number width and
    height so the papers can scale it; label: a word under it (Start, End)."""
    s = clock_svg(h, m, size=size, key=key)
    s = re.sub(r'width="([\d.]+)px" height="([\d.]+)px"', r'width="\1" height="\2"', s, count=1)
    if not label:
        return s
    w, hh = [float(v) for v in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups()]
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
    return svg(w, hh + 34, f'<svg x="0" y="0" width="{w:.0f}" height="{hh:.0f}" viewBox="0 0 {w:.0f} {hh:.0f}">{inner}</svg>'
               + T(w / 2, hh + 28, label, 26, bold=True))


def clocks_pair(t1, t2, labels=('Start', 'End'), key=False):
    """two clocks side by side with a label under each (start and end of an activity)."""
    return side(clock(*t1, key=key, label=labels[0]), clock(*t2, key=key, label=labels[1]), gap=30)


def side(*svgs, gap=24):
    parts, x, H = [], 0, 0
    for s in svgs:
        w, h = [float(v) for v in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups()]
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
        parts.append((x, w, h, inner)); x += w + gap; H = max(H, h)
    body = ''.join(f'<svg x="{x0:.1f}" y="{(H - h) / 2:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="0 0 {w:.1f} {h:.1f}">{inner}</svg>'
                   for x0, w, h, inner in parts)
    return svg(x - gap, H, body)


def stack(*svgs, gap=12, align='center'):
    parts, y, W = [], 0, 0
    for s in svgs:
        w, h = [float(v) for v in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups()]
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
        parts.append((y, w, h, inner)); y += h + gap; W = max(W, w)
    body = ''.join(f'<svg x="{(W - w) / 2 if align == "center" else 0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="0 0 {w:.1f} {h:.1f}">{inner}</svg>'
                   for y0, w, h, inner in parts)
    return svg(W, y - gap, body)


def digital(t, w=300, h=120, fs=64):
    b = (f'<rect x="6" y="6" width="{w - 12}" height="{h - 12}" rx="16" fill="#263238" stroke="{INK}" stroke-width="3"/>'
         f'<rect x="20" y="20" width="{w - 40}" height="{h - 40}" rx="8" fill="#e8f5e9"/>'
         + T(w / 2, h / 2 + fs * .36, t, fs, bold=True))
    return svg(w, h, b)


# ---------------------------------------------------------------- scales (number lines on a measuring tool)
def nscale(lo, hi, n, at, labels='ends', unit='', W=380, lab=None, fs=28, y=70):
    """returns (body, height): a number-line scale lo..hi with n equal intervals; a red pointer at mark `at` (a
    number of intervals from lo). labels: 'ends', 'all', or a list of mark indexes."""
    lab = lab or (lambda v: fmt(v) + (f' {unit}' if unit else ''))
    m = 54
    step = (W - 2 * m) / n
    show = {0, n} if labels == 'ends' else set(range(n + 1)) if labels == 'all' else set(labels)
    b = f'<line x1="{m}" y1="{y}" x2="{W - m}" y2="{y}" stroke="{INK}" stroke-width="3.2"/>'
    # labels with a unit that would run into each other ("300 g400 g"): the numbers alone, the unit once at the end
    ks = sorted(show)
    wide = [len(lab(lo + (hi - lo) * k / n)) * fs * .56 for k in ks]
    once = bool(unit) and any((ks[i + 1] - ks[i]) * step < (wide[i] + wide[i + 1]) / 2 + 6 for i in range(len(ks) - 1))
    if once: lab = fmt
    for k in range(n + 1):
        x = m + k * step
        big = k in (0, n) or k in show
        b += f'<line x1="{x:.1f}" y1="{y - (16 if big else 11)}" x2="{x:.1f}" y2="{y + (16 if big else 11)}" stroke="{INK}" stroke-width="{3 if big else 2}"/>'
        if k in show:
            b += T(x, y + 26 + fs * .8, lab(lo + (hi - lo) * k / n), fs, cls='sl')
    if once: b += T(W - m + len(fmt(hi)) * fs * .3 + 4 + 8 * len(unit), y + 26 + fs * .8, unit, fs, cls='sl')
    if at is not None:
        x = m + at * step
        b += (f'<line x1="{x:.1f}" y1="{y - 58}" x2="{x:.1f}" y2="{y - 22}" stroke="{RED}" stroke-width="5"/>'
              f'<polygon class="ptr" points="{x:.2f},{y - 12} {x - 11:.1f},{y - 30} {x + 11:.1f},{y - 30}" fill="{RED}"/>')
    return b, y + 30 + fs


def scale_pic(lo, hi, n, at, labels='ends', unit='', lab=None, W=380):
    b, h = nscale(lo, hi, n, at, labels, unit, W, lab)
    return svg(W, h + 6, b)


def weigh_pic(lo, hi, n, at, labels='ends', unit='g', thing='box', lab=None, W=400):
    """a weighing scale: the thing on a tray on top, the scale window below with the red pointer."""
    b = ''
    ty = 96
    # the thing on the tray
    cx = W / 2
    if thing == 'melon':
        b += f'<ellipse cx="{cx}" cy="{ty - 34}" rx="62" ry="36" fill="#7cb342" stroke="{INK}" stroke-width="2.4"/>'
        b += ''.join(f'<path d="M{cx + d},{ty - 68} Q{cx + d * 1.6},{ty - 34} {cx + d},{ty + 1}" fill="none" stroke="#33691e" stroke-width="3"/>' for d in (-30, 0, 30))
    elif thing == 'apples':
        for dx in (-44, 0, 44):
            b += (f'<circle cx="{cx + dx}" cy="{ty - 26}" r="25" fill="#e53935" stroke="{INK}" stroke-width="2.2"/>'
                  f'<line x1="{cx + dx}" y1="{ty - 51}" x2="{cx + dx + 4}" y2="{ty - 62}" stroke="#5d4037" stroke-width="3"/>')
    elif thing == 'bag':
        b += (f'<path d="M{cx - 58},{ty} L{cx - 48},{ty - 62} L{cx + 48},{ty - 62} L{cx + 58},{ty} Z" fill="#f5e6c8" stroke="{INK}" stroke-width="2.4"/>'
              f'<path d="M{cx - 22},{ty - 62} Q{cx},{ty - 92} {cx + 22},{ty - 62}" fill="none" stroke="{INK}" stroke-width="3"/>')
    else:
        b += (f'<rect x="{cx - 64}" y="{ty - 64}" width="128" height="64" fill="#d7a86e" stroke="{INK}" stroke-width="2.4"/>'
              f'<line x1="{cx - 64}" y1="{ty - 44}" x2="{cx + 64}" y2="{ty - 44}" stroke="{INK}" stroke-width="1.6"/>')
    b += f'<rect x="{cx - 120}" y="{ty}" width="240" height="12" rx="5" fill="#9aa3ad" stroke="{INK}" stroke-width="2"/>'
    b += f'<rect x="{cx - 14}" y="{ty + 12}" width="28" height="16" fill="#9aa3ad" stroke="{INK}" stroke-width="2"/>'
    sb, sh = nscale(lo, hi, n, at, labels, unit, W - 24, lab, y=70)
    top = ty + 28
    b += f'<rect x="4" y="{top}" width="{W - 8}" height="{sh + 8}" rx="18" fill="#eceff1" stroke="{INK}" stroke-width="3"/>'
    b += f'<svg x="12" y="{top + 2}" width="{W - 24}" height="{sh}" viewBox="0 0 {W - 24} {sh}">{sb}</svg>'
    return svg(W, top + sh + 14, b)


def kg_lab(v):
    kg = int(v + 1e-9); g = round((v - kg) * 1000)
    return f'{kg} kg' if not g else (f'{kg} kg {g} g' if kg else f'{g} g')


# ---------------------------------------------------------------- pitchers and glasses
def jug(value, maxv, n, labels, unit='mL', lab=None, w=150, h=230, fs=32):
    """a wide measuring pitcher, scale on the left side: 0..maxv in n intervals; water up to value. labels: mark
    indexes to number."""
    lab = lab or (lambda v: f'{fmt(v)} {unit}')
    x0 = round(max(len(lab(maxv * k / n)) for k in labels) * fs * .56 + 18) if labels else 30
    y0 = 18
    bot = y0 + h
    sh = h - 28
    b = (f'<path d="M{x0 + w} {y0 + 40} C{x0 + w + 50} {y0 + 40} {x0 + w + 50} {y0 + h * .6} {x0 + w} {y0 + h * .66}" fill="none" stroke="{INK}" stroke-width="11"/>'
         f'<path d="M{x0 + w} {y0 + 40} C{x0 + w + 50} {y0 + 40} {x0 + w + 50} {y0 + h * .6} {x0 + w} {y0 + h * .66}" fill="none" stroke="#eef3f8" stroke-width="5"/>')
    if value:
        lv = bot - sh * value / maxv
        b += (f'<rect class="water" x="{x0}" y="{lv:.2f}" width="{w}" height="{bot - lv:.2f}" fill="{WATER}"/>'
              f'<line x1="{x0}" y1="{lv:.2f}" x2="{x0 + w}" y2="{lv:.2f}" stroke="#2f7fc0" stroke-width="3"/>')
    b += f'<path d="M{x0 - 10} {y0} L{x0} {y0 + 16} L{x0} {bot} L{x0 + w} {bot} L{x0 + w} {y0}" fill="none" stroke="{INK}" stroke-width="4"/>'
    for k in range(1, n + 1):
        y = bot - sh * k / n
        big = k in labels
        b += f'<line x1="{x0}" y1="{y:.2f}" x2="{x0 + (44 if big else 30)}" y2="{y:.2f}" stroke="{INK}" stroke-width="{3 if big else 2}"/>'
        if big:
            b += f'<text class="jl" data-y="{y:.2f}" x="{x0 - 10}" y="{y + fs * .36:.1f}" {F} font-size="{fs}" text-anchor="end">{lab(maxv * k / n)}</text>'
    return svg(x0 + w + 58, bot + 10, b)


def glass(level, w=110, h=150):
    """a plain glass: level 0 (empty) to 1 (full)."""
    x0, y0 = 14, 12
    b = ''
    if level:
        lv = y0 + h - h * .92 * level
        b += f'<path d="M{x0 + 4 + (1 - (lv - y0) / h) * 0},{lv:.1f} L{x0 + w - 4},{lv:.1f} L{x0 + w - 14},{y0 + h - 2} L{x0 + 14},{y0 + h - 2} Z" fill="{WATER}"/>'
    b += f'<path d="M{x0},{y0} L{x0 + 12},{y0 + h} L{x0 + w - 12},{y0 + h} L{x0 + w},{y0}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    return svg(w + 2 * x0, h + 2 * y0, b)


def container(kind, s=1.0):
    """a container outline to compare how much it holds: 'cup', 'bucket', 'bottle', 'bath', 'spoon'."""
    k = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round"'
    W, H = 200, 170
    if kind == 'cup':
        b = (f'<path d="M70,70 L80,150 L130,150 L140,70 Z" fill="#ffe0b2" {k}/>'
             f'<path d="M140,85 Q165,90 158,115 Q152,132 135,130" fill="none" {k}/>')
    elif kind == 'bucket':
        b = (f'<path d="M30,40 L48,160 L152,160 L170,40 Z" fill="#90caf9" {k}/>'
             f'<path d="M30,40 Q100,-8 170,40" fill="none" {k}/>')
    elif kind == 'bottle':
        b = f'<path d="M88,14 L112,14 L112,44 Q140,56 140,80 L140,160 L60,160 L60,80 Q60,56 88,44 Z" fill="#b2dfdb" {k}/>'
    elif kind == 'bath':
        b = (f'<path d="M8,70 L192,70 L178,140 Q170,155 150,155 L50,155 Q30,155 22,140 Z" fill="#e1f5fe" {k}/>'
             f'<line x1="50" y1="155" x2="44" y2="166" {k}/><line x1="150" y1="155" x2="156" y2="166" {k}/>')
    elif kind == 'spoon':
        b = (f'<ellipse cx="62" cy="100" rx="34" ry="22" fill="#cfd8dc" {k}/>'
             f'<rect x="94" y="95" width="96" height="10" rx="5" fill="#cfd8dc" {k}/>')
    else:   # teapot / pitcher
        b = (f'<path d="M50,60 L150,60 L160,160 L40,160 Z" fill="#ffcdd2" {k}/>'
             f'<path d="M150,75 Q190,80 182,120 Q176,140 155,140" fill="none" {k}/>'
             f'<path d="M50,60 L30,45" {k}/>')
    return svg(W, H, b)


# ---------------------------------------------------------------- balances
def thing(kind, cx, by, s=1.0):
    """a small object standing on the line y = by, about 70*s wide."""
    k = f'stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"'
    if kind == 'apple':
        return (f'<circle cx="{cx}" cy="{by - 24 * s}" r="{24 * s}" fill="#e53935" {k}/>'
                f'<line x1="{cx}" y1="{by - 48 * s}" x2="{cx + 4 * s}" y2="{by - 60 * s}" stroke="#5d4037" stroke-width="3"/>')
    if kind == 'melon':
        return f'<ellipse cx="{cx}" cy="{by - 30 * s}" rx="{44 * s}" ry="{30 * s}" fill="#7cb342" {k}/>'
    if kind == 'feather':
        return (f'<path d="M{cx - 40 * s},{by - 6 * s} Q{cx},{by - 50 * s} {cx + 40 * s},{by - 34 * s} Q{cx + 4 * s},{by - 2 * s} {cx - 40 * s},{by - 6 * s} Z" fill="#fff9c4" {k}/>'
                f'<line x1="{cx - 44 * s}" y1="{by - 4 * s}" x2="{cx + 36 * s}" y2="{by - 30 * s}" {k}/>')
    if kind == 'brick':
        return f'<rect x="{cx - 40 * s}" y="{by - 34 * s}" width="{80 * s}" height="{34 * s}" fill="#c0573e" {k}/>'
    if kind == 'ball':
        return (f'<circle cx="{cx}" cy="{by - 22 * s}" r="{22 * s}" fill="#fdd835" {k}/>'
                f'<path d="M{cx - 22 * s},{by - 22 * s} Q{cx},{by - 10 * s} {cx + 22 * s},{by - 22 * s}" fill="none" {k}/>')
    if kind == 'book':
        return f'<rect x="{cx - 36 * s}" y="{by - 24 * s}" width="{72 * s}" height="{24 * s}" rx="3" fill="#5c6bc0" {k}/>'
    if kind == 'leaf':
        return f'<path d="M{cx - 34 * s},{by - 4 * s} Q{cx - 10 * s},{by - 44 * s} {cx + 34 * s},{by - 30 * s} Q{cx + 6 * s},{by} {cx - 34 * s},{by - 4 * s} Z" fill="#81c784" {k}/>'
    if kind == 'cube':
        return f'<rect x="{cx - 13 * s}" y="{by - 26 * s}" width="{26 * s}" height="{26 * s}" fill="#d62828" {k}/>'
    return f'<rect x="{cx - 30 * s}" y="{by - 40 * s}" width="{60 * s}" height="{40 * s}" fill="#d7a86e" {k}/>'


def balance(left, right, tip, W=440, cubes=0):
    """a pan balance: left / right = an object kind (or 'cubes' with `cubes` of them on that side).
    tip: 'left' or 'right' (that side is lower: heavier) or 'level'."""
    d = {'left': 22, 'right': -22, 'level': 0}[tip]
    cx, cy = W / 2, 120
    off = W / 2 - 100
    lx, ly, rx, ry = cx - off, cy + d, cx + off, cy - d
    b = (f'<polygon points="{cx - 40},{cy + 96} {cx + 40},{cy + 96} {cx + 10},{cy} {cx - 10},{cy}" fill="#9aa3ad" stroke="{INK}" stroke-width="2"/>'
         f'<line x1="{lx}" y1="{ly}" x2="{rx}" y2="{ry}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="{cx}" cy="{cy}" r="9" fill="{INK}"/>')
    for x, y, what in ((lx, ly, left), (rx, ry, right)):
        pw = 88
        b += (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 12}" stroke="{INK}" stroke-width="3"/>'
              f'<path d="M{x - pw},{y + 12} L{x + pw},{y + 12} Q{x},{y + 38} {x - pw},{y + 12} Z" fill="#c9ccd1" stroke="{INK}" stroke-width="2"/>')
        if what == 'cubes':
            per = min(cubes, 6)
            for i in range(cubes):
                r_, c_ = divmod(i, per)
                inrow = min(per, cubes - r_ * per)
                b += thing('cube', x + (c_ - (inrow - 1) / 2) * 27, y + 12 - r_ * 27)
        else:
            b += thing(what, x, y + 12)
    return svg(W, cy + 100, b)


# ---------------------------------------------------------------- money
CR = {1: 30, 5: 32, 10: 34, 25: 37, 50: 40}


def coin(cx, cy, v):
    r = CR[v]
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="#e0e0e0" stroke="#333" stroke-width="2.6"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r - 6}" fill="none" stroke="#9e9e9e" stroke-width="1.4"/>'
            f'<text class="cn" x="{cx:.1f}" y="{cy + 8:.1f}" {F} font-size="{24 if v < 10 else 22}" font-weight="700" fill="{INK}" text-anchor="middle">{v} dh</text>')


def note(x, y, v, w=126, h=68):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="6" fill="#f1f8e9" stroke="#333" stroke-width="2.6"/>'
            f'<rect x="{x + 7:.1f}" y="{y + 7:.1f}" width="{w - 14}" height="{h - 14}" rx="4" fill="none" stroke="#9e9e9e" stroke-width="1.4"/>'
            f'<text class="cn" x="{x + w / 2:.1f}" y="{y + h / 2 + 10:.1f}" {F} font-size="28" font-weight="700" fill="{INK}" text-anchor="middle">QR {v}</text>')


def money(notes=(), coins=(), per=None):
    """notes then coins in rows (per = items in a row; default: about 2 to 1 overall)."""
    items = [('n', v) for v in notes] + [('c', v) for v in coins]
    k = len(items)
    per = per or (k if k <= 4 else math.ceil(k / 2) if k <= 10 else math.ceil(k / 3))
    rows = [items[i:i + per] for i in range(0, k, per)]
    gap, rh = 14, 86
    widths = [sum((126 if t == 'n' else 2 * CR[v]) for t, v in r) + gap * (len(r) - 1) for r in rows]
    W = max(widths) + 16
    b = ''
    for j, r in enumerate(rows):
        x = (W - widths[j]) / 2
        y = 6 + j * rh
        for t, v in r:
            if t == 'n':
                b += note(x, y + 6, v); x += 126 + gap
            else:
                b += coin(x + CR[v], y + 40, v); x += 2 * CR[v] + gap
    return svg(W, 6 + len(rows) * rh + 2, b)


def money_groups(a, b_, op='+'):
    """two groups of dirham coins with + between them (Support addition)."""
    return side(money(coins=a, per=2), sign_pic(op), money(coins=b_, per=2), gap=10)


def sign_pic(op):
    return svg(44, 60, T(22, 44, op, 46, bold=True))


def tags(texts, op='+'):
    """amounts on price tags, one under the other, the sign (+ or −) at the left of the last one (column style)."""
    n = max(len(t) for t in texts)
    w = 17 * n + 44
    rows = []
    for i, t in enumerate(texts):
        sg = T(22, 54, op, 44, bold=True) if (i == len(texts) - 1 and len(texts) > 1) else ''
        rows.append(svg(w + 56, 82, sg + f'<g transform="translate(50 0)"><path d="M4,10 L{w - 16},10 L{w + 2},41 L{w - 16},72 L4,72 Z" fill="#fff8e1" '
                                    f'stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/><circle cx="{w - 14}" cy="41" r="5" fill="white" '
                                    f'stroke="{INK}" stroke-width="2"/>' + T((w - 12) / 2 + 2, 52, t, 28, bold=True) + '</g>'))
    return stack(*rows, gap=8)


def shop(item, price, paid_notes=(), paid_coins=()):
    """an item with its price tag and the money paid (for change)."""
    tg = tags([price])
    pay = money(paid_notes, paid_coins)
    k = f'stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"'
    icon = {'pen': f'<rect x="20" y="40" width="120" height="20" rx="6" fill="#2f6fd1" {k}/><polygon points="140,40 162,50 140,60" fill="#ddd" {k}/>',
            'book': f'<rect x="40" y="10" width="90" height="80" rx="4" fill="#ef6c00" {k}/><line x1="54" y1="10" x2="54" y2="90" {k}/>',
            'juice': f'<rect x="56" y="22" width="60" height="70" rx="4" fill="#ffca28" {k}/><rect x="80" y="6" width="8" height="18" fill="#e53935" {k}/>',
            'toy car': f'<rect x="26" y="42" width="120" height="32" rx="8" fill="#e53935" {k}/><circle cx="56" cy="78" r="12" fill="#333" {k}/><circle cx="118" cy="78" r="12" fill="#333" {k}/><rect x="52" y="24" width="62" height="22" rx="6" fill="#ef9a9a" {k}/>',
            'ball': f'<circle cx="86" cy="52" r="40" fill="#fdd835" {k}/><path d="M46,52 Q86,74 126,52" fill="none" {k}/>'}[item]
    ic = svg(172, 100, icon)
    top = side(ic, tg, gap=6)
    return stack(top, side(svg(70, 60, T(35, 40, 'pay', 24, fill=BLUE, bold=True)), pay, gap=6), gap=10)


# ---------------------------------------------------------------- bar models
def bars(parts, whole, unit='', W=340, h=58, fs=28, top_label=True):
    """a part-whole bar model: the whole bar on top, the parts under it sized by value. parts: list of (value, text)."""
    tot = sum(v for v, _ in parts)
    x0 = 8
    b = (f'<rect x="{x0}" y="8" width="{W - 16}" height="{h}" fill="#fff8e1" stroke="{INK}" stroke-width="2.6"/>'
         + T(W / 2, 8 + h / 2 + fs * .36, whole, fs + (6 if whole == '?' else 0), fill=RED if whole == '?' else INK, bold=True))
    x = x0
    for v, t in parts:
        pw = (W - 16) * v / tot
        q = t == '?'
        b += (f'<rect x="{x:.1f}" y="{h + 18}" width="{pw:.1f}" height="{h}" fill="{"white" if q else "#d6ecd0"}" stroke="{INK}" stroke-width="2.6"/>'
              + T(x + pw / 2, h + 18 + h / 2 + fs * .36, t, fs + (6 if q else 0), fill=RED if q else INK, bold=True))
        x += pw
    return svg(W, 2 * h + 26, b)


def compare_bars(a, b_, la, lb, ta, tb, diff='?', W=360, h=56, fs=28):
    """a comparison bar model: bar a (longer) over bar b, with the difference marked with a bracket. la/lb: names
    at the left; ta/tb: the text in each bar ('?' for unknown)."""
    nm = 96
    L = W - nm - 16
    sc = L / max(a, b_)
    b = ''
    for i, (v, name, t) in enumerate(((a, la, ta), (b_, lb, tb))):
        y = 8 + i * (h + 14)
        q = t == '?'
        b += T(nm - 8, y + h / 2 + 8, name, 22 if len(name) <= 6 else 19, anchor='end', bold=True)
        b += f'<rect x="{nm}" y="{y}" width="{v * sc:.1f}" height="{h}" fill="{"white" if q else ("#d6ecd0" if i == 0 else "#bbdefb")}" stroke="{INK}" stroke-width="2.6"/>'
        b += T(nm + v * sc / 2, y + h / 2 + fs * .36, t, fs + (6 if q else 0), fill=RED if q else INK, bold=True)
    x1, x2 = nm + b_ * sc, nm + a * sc
    yb = 8 + 2 * h + 14 + 6
    b += (f'<line x1="{x1:.1f}" y1="{8 + h + 14:.1f}" x2="{x1:.1f}" y2="{yb + 8}" stroke="{RED}" stroke-width="2" stroke-dasharray="4 3"/>'
          f'<path d="M{x1:.1f},{yb} L{x1:.1f},{yb + 8} L{x2:.1f},{yb + 8} L{x2:.1f},{yb}" fill="none" stroke="{RED}" stroke-width="3"/>'
          + T((x1 + x2) / 2, yb + 38, diff, fs + (6 if diff == '?' else 0), fill=RED, bold=True))
    return svg(W, yb + 48, b)


def strips(n, each, W=360, fs=26, label='cm'):
    """n equal strips end to end, each labeled (a times-table length picture)."""
    m = 8
    sw = (W - 2 * m) / n
    b = ''
    for i in range(n):
        b += (f'<rect x="{m + i * sw:.1f}" y="10" width="{sw:.1f}" height="46" rx="3" fill="{"#7b4fc9" if i % 2 == 0 else "#b39ddb"}" stroke="{INK}" stroke-width="2"/>'
              + T(m + i * sw + sw / 2, 88, f'{each} {label}', fs if sw > 70 else fs - 4, bold=True))
    b += (f'<path d="M{m},112 L{m},120 L{W - m},120 L{W - m},112" fill="none" stroke="{RED}" stroke-width="3"/>'
          + T(W / 2, 150, '?', 32, fill=RED, bold=True))
    return svg(W, 160, b)


# ---------------------------------------------------------------- unit bars (1 m = 100 cm ...)
def unit_bars(k, big, small, W=380):
    """k bars, each labeled `big` inside and `small` under it (1 m / 100 cm)."""
    m = 8
    bw = min(200, (W - 2 * m - (k - 1) * 10) / k)
    Wd = 2 * m + k * bw + (k - 1) * 10
    b = ''
    for i in range(k):
        x = m + i * (bw + 10)
        b += (f'<rect x="{x:.1f}" y="10" width="{bw:.1f}" height="56" rx="4" fill="#fdeebd" stroke="{INK}" stroke-width="2.4"/>'
              + T(x + bw / 2, 50, big, 30, bold=True) + T(x + bw / 2, 102, small, 26 if len(small) < 7 else 22, fill=BLUE, bold=True))
    return svg(max(Wd, 220), 112, b)


def mm_zoom(k, W=380):
    """k centimeters drawn big, each with its 10 millimeter tick marks (1 cm = 10 mm)."""
    m = 24
    pc = (W - 2 * m) / k
    b = f'<rect x="{m - 10}" y="10" width="{W - 2 * m + 20}" height="70" rx="6" fill="#fdf3c4" stroke="{INK}" stroke-width="2"/>'
    for i in range(k * 10 + 1):
        x = m + i * pc / 10
        L = 30 if i % 10 == 0 else (20 if i % 5 == 0 else 12)
        b += f'<line x1="{x:.1f}" y1="10" x2="{x:.1f}" y2="{10 + L}" stroke="{INK}" stroke-width="{2.2 if i % 10 == 0 else 1.2}"/>'
    for i in range(k + 1):
        b += T(m + i * pc, 70, f'{i} cm' if i else '0', 22, bold=True)
    for i in range(k):
        b += T(m + i * pc + pc / 2, 112, '10 mm', 24 if k <= 3 else 20, fill=BLUE, bold=True)
    return svg(W, 122, b)


# ---------------------------------------------------------------- shapes with sides
def poly_labeled(pts, labels, unit='cm', fs=32, fill='#e3effa'):
    """a polygon (pts in drawing units, any size) with a label outside the middle of each side."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    mx, my = 30 + fs * .56 * 5, fs + 22
    P = [(x - min(xs) + mx, y - min(ys) + my) for x, y in pts]
    W, H = max(xs) - min(xs) + 2 * mx, max(ys) - min(ys) + 2 * my
    b = f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="{fill}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
    area2 = sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))
    sg = 1 if area2 > 0 else -1
    for i, lab in enumerate(labels):
        if lab is None: continue
        (x1, y1), (x2, y2) = P[i], P[(i + 1) % len(P)]
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        ln = math.hypot(dx, dy) or 1
        nx, ny = sg * dy / ln, -sg * dx / ln
        t = f'{lab} {unit}' if lab != '?' else '?'
        tw = len(t) * fs * .5
        # push the label out until its box clears the side
        d = 12 + abs(nx) * tw / 2 + abs(ny) * fs * .55
        b += T(cx + nx * d, cy + ny * d + fs * .36, t, fs, bold=True, fill=RED if lab == '?' else INK)
    return svg(W, H, b)


def grid_shape(cells, cell=40, W=None):
    """a shape made of whole squares on a square grid (each square 1 cm). cells: set of (col, row)."""
    cols = max(c for c, r in cells) + 1
    rows = max(r for c, r in cells) + 1
    gr = rows + 2
    gc = max(cols + 2, round(gr * 1.5))
    sh = (gc - cols) // 2 - 1          # shift the shape to the middle
    cells = {(c + sh, r) for c, r in cells}
    m = 10
    b = ''
    for i in range(gc + 1):
        b += f'<line x1="{m + i * cell}" y1="{m}" x2="{m + i * cell}" y2="{m + gr * cell}" stroke="#b0bec5" stroke-width="1.4"/>'
    for j in range(gr + 1):
        b += f'<line x1="{m}" y1="{m + j * cell}" x2="{m + gc * cell}" y2="{m + j * cell}" stroke="#b0bec5" stroke-width="1.4"/>'
    for c, r in cells:
        b += f'<rect x="{m + (c + 1) * cell}" y="{m + (r + 1) * cell}" width="{cell}" height="{cell}" fill="#bbdefb"/>'
    # the outline: every square edge that is not shared
    segs = []
    for c, r in cells:
        for dc, dr, x1, y1, x2, y2 in ((0, -1, 0, 0, 1, 0), (1, 0, 1, 0, 1, 1), (0, 1, 0, 1, 1, 1), (-1, 0, 0, 0, 0, 1)):
            if (c + dc, r + dr) not in cells:
                segs.append((c + 1 + x1, r + 1 + y1, c + 1 + x2, r + 1 + y2))
    for x1, y1, x2, y2 in segs:
        b += f'<line class="gp" x1="{m + x1 * cell}" y1="{m + y1 * cell}" x2="{m + x2 * cell}" y2="{m + y2 * cell}" stroke="{INK}" stroke-width="4" stroke-linecap="round" data-cell="{cell}"/>'
    b += T(m + gc * cell - 4, m + gr * cell + 28, '= 1 cm', 24, anchor='end', fill='#555')
    b += f'<rect x="{m + gc * cell - 112}" y="{m + gr * cell + 8}" width="24" height="24" fill="#bbdefb" stroke="#b0bec5"/>'
    return svg(2 * m + gc * cell, m + gr * cell + 40, b)


# ---------------------------------------------------------------- tables, strips, lines
def table(head, rows, colw=(170, 140), rh=50, fs=28):
    W = sum(colw) + 8
    b = ''
    y = 4
    for j, row in enumerate([head] + rows):
        x = 4
        for i, cell in enumerate(row):
            b += f'<rect x="{x}" y="{y}" width="{colw[i]}" height="{rh}" fill="{"#d6ecd0" if j == 0 else "white"}" stroke="{INK}" stroke-width="2"/>'
            b += T(x + colw[i] / 2, y + rh / 2 + fs * .36, cell, fs, bold=j == 0)
            x += colw[i]
        y += rh
    return svg(W, y + 4, b)


def cells_strip(n, per_row, labels=None, fill='#fff3c4', cw=None, ch=46, W=460, fs=20, alt=None):
    """n cells in rows of per_row (24 hours, 7 days ...); labels: text in each cell; alt: a second fill for cells
    i with alt(i) True (night hours)."""
    cw = cw or (W - 8) / per_row
    rows = math.ceil(n / per_row)
    b = ''
    for i in range(n):
        r, c = divmod(i, per_row)
        f_ = '#3949ab' if alt and alt(i) else fill
        b += f'<rect x="{4 + c * cw:.1f}" y="{4 + r * (ch + 8)}" width="{cw:.1f}" height="{ch}" fill="{f_}" stroke="{INK}" stroke-width="2"/>'
        if labels:
            b += T(4 + c * cw + cw / 2, 4 + r * (ch + 8) + ch / 2 + fs * .36, labels[i], fs, bold=True, fill='white' if alt and alt(i) else INK)
    return svg(8 + per_row * cw, 4 + rows * (ch + 8), b)


def time_line(h, start_m, W=400):
    """a time line from h:00 to (h+1):00, a check off every 5 minutes, labeled every 15; a green dot at the start."""
    m = 40
    X = lambda mm: m + (W - 2 * m) * mm / 60
    y = 50
    b = f'<line x1="{m}" y1="{y}" x2="{W - m}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for mm in range(0, 61, 5):
        big = mm % 15 == 0
        b += f'<line x1="{X(mm):.1f}" y1="{y - (14 if big else 8)}" x2="{X(mm):.1f}" y2="{y + (14 if big else 8)}" stroke="{INK}" stroke-width="{2.6 if big else 1.6}"/>'
        if big:
            hh = h if mm < 60 else h % 12 + 1
            b += T(X(mm), y + 44, f'{hh}:{mm % 60:02d}', 24, bold=True)
    b += f'<circle cx="{X(start_m):.1f}" cy="{y}" r="9" fill="{GREEN}" stroke="{INK}" stroke-width="2"/>'
    b += T(X(start_m), y - 22, 'start', 20, fill=GREEN, bold=True)
    return svg(W, y + 54, b)


def jumps_line(start, jumps, W=400):
    """an open number line: start, then jumps (+10, +1, −10 ...) drawn as arcs, each labeled; the end is a box."""
    tot = sum(abs(j) for j in jumps)
    m = 34
    sc = (W - 2 * m) / tot
    back = jumps[0] < 0
    x = W - m if back else m
    y = 112
    b = f'<line x1="{m - 14}" y1="{y}" x2="{W - m + 14}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    b += f'<line x1="{x}" y1="{y - 12}" x2="{x}" y2="{y + 12}" stroke="{INK}" stroke-width="3"/>' + T(x, y + 40, str(start), 24, bold=True, cls='js')
    for j in jumps:
        x2 = x + j * sc
        mid = (x + x2) / 2
        hgt = min(70, 18 + abs(x2 - x) * .45)
        b += f'<path d="M{x:.1f},{y - 4} Q{mid:.1f},{y - 4 - 2 * hgt:.1f} {x2:.1f},{y - 4}" fill="none" stroke="{BLUE}" stroke-width="2.6"/>'
        b += f'<polygon points="{x2:.1f},{y - 4} {x2 - (5 if j > 0 else -5) - 4:.1f},{y - 14} {x2 + 4 - (5 if j > 0 else -5):.1f},{y - 16}" fill="{BLUE}"/>'
        b += T(mid, y - 10 - hgt, f'{"+" if j > 0 else "−"}{abs(j)}', 20 if abs(j) >= 10 else 18, fill=BLUE, bold=True, cls='jj')
        b += f'<line x1="{x2:.1f}" y1="{y - 8}" x2="{x2:.1f}" y2="{y + 8}" stroke="{INK}" stroke-width="2"/>'
        x = x2
    b += f'<rect x="{x - 26:.1f}" y="{y + 16}" width="52" height="36" fill="white" stroke="{RED}" stroke-width="2.6"/>' + T(x, y + 42, '?', 26, fill=RED, bold=True)
    return svg(W, y + 58, b)


# ---------------------------------------------------------------- PK / K pictures
def strip_opt(length, total, off=0, kind='ribbon', W=440, h=44, line=True):
    """one strip (pencil, ribbon) of `length` out of `total` units, starting `off` units in; all options share W, h.
    line: the dashed start line at the left edge (lined up)."""
    m = 10
    ppu = (W - 2 * m) / total
    b = obj(kind, m + off * ppu, m + (off + length) * ppu, h / 2 + 6, h)
    if line: b += f'<line x1="{m - 2}" y1="0" x2="{m - 2}" y2="{h + 12}" stroke="#888" stroke-width="2" stroke-dasharray="5 4"/>'
    return svg(W, h + 12, b)


def ruler_strip(length, total, off, kind='ribbon', W=460):
    """one option for 'circle the longer' on Core: a strip offset on its own cm ruler (same scale for every option)."""
    return ruler_pic(total, length, kind, start=off, W=W)


def tower(n, W=120, H=260, s=30, col='#4fa3e0'):
    """n cubes stacked from the ground, in a box of fixed size W x H (all options the same size)."""
    b = f'<line x1="4" y1="{H - 6}" x2="{W - 4}" y2="{H - 6}" stroke="{INK}" stroke-width="3"/>'
    for i in range(n):
        b += f'<rect x="{W / 2 - s / 2}" y="{H - 6 - (i + 1) * s}" width="{s}" height="{s}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
    return svg(W, H, b)
