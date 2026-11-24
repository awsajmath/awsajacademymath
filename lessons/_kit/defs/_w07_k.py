"""Shared drawings and frames for the Kindergarten W07 and W08 lessons (WRM Y1 Spring Block 1 Steps 11 and 12:
Compare numbers to 20, Order numbers to 20; Spring Block 3 Steps 1, 2, 6 and 7: Count from 20 to 50, 20, 30, 40
and 50, The number line to 50, Estimate on a number line to 50).
Not a lesson (name starts with _). Big, simple, organised pictures for SPED/ELL Kindergarten: named ten-frame
panels to 20, a 0 to 20 number line with ringed numbers, a write-in comparison circle, jars, tile rows,
scattered counters, labelled option panels, and warm-up pictures (pencils, ribbons, cube trains, groups)."""
import re
import svg
from lessons import BOX, SBOX
from defs._k_w10 import kpic
from defs._k_w09 import RED, YEL, BLU, ROD, HEAD

_F = 'font-family="Andika, sans-serif"'
INK = "#222"


def _w(s):
    return s if 'data-write' in s[:200] else s.replace('<svg ', '<svg data-write="1" ', 1)


def _size(s):
    return float(re.search(r'width="([\d.]+)"', s).group(1)), float(re.search(r'height="([\d.]+)"', s).group(1))


def _place(s, x, y):
    """put a whole svg inside another at (x, y)."""
    w, h = _size(s)
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'


# ---------- ten frames to 20 ----------
def frames20(n, cell=26, col=RED, nf=None):
    """two ten frames, one above the other, holding n counters (n up to 20). The second frame is drawn only
    when n is more than 10 (or always, with nf=2)."""
    nf = nf or (2 if n > 10 else 1)
    fw, fh, gy = 5 * cell, 2 * cell, 12
    body = ""
    for f in range(nf):
        y0 = 4 + f * (fh + gy)
        for i in range(10):
            k = f * 10 + i
            x, y = 4 + (i % 5) * cell, y0 + (i // 5) * cell
            body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="{INK}" stroke-width="2"/>'
            if k < n:
                body += f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="{cell*0.37}" fill="{col}" stroke="{INK}" stroke-width="1.4"/>'
    return svg._svg(8 + fw, 8 + nf * fh + (nf - 1) * gy, body)


def named(items, cell=24, gap=26, show=False, write=False):
    """panels side by side: each has a name on top and ten frames under it. items = [(name, n)].
    show=True prints the number under each panel."""
    pics = [frames20(n, cell) for _, n in items]
    pw = max(max(_size(p)[0] for p in pics), 110)
    ph = max(_size(p)[1] for p in pics)
    body = ""
    for i, ((name, n), p) in enumerate(zip(items, pics)):
        x = 4 + i * (pw + gap)
        w, h = _size(p)
        body += (f'<rect x="{x}" y="4" width="{pw}" height="36" rx="6" fill="{HEAD}" stroke="{INK}" stroke-width="1.8"/>'
                 f'<text x="{x+pw/2}" y="30" {_F} font-size="22" font-weight="700" text-anchor="middle">{name}</text>')
        body += _place(p, x + (pw - w) / 2, 48)
        if show:
            body += f'<text x="{x+pw/2}" y="{48+ph+32}" {_F} font-size="28" font-weight="700" text-anchor="middle">{n}</text>'
    H = 48 + ph + (44 if show else 4)
    out = svg._svg(8 + len(items) * (pw + gap) - gap, H, body)
    return _w(out) if write else out


# ---------- 0 to 20 number line with ringed numbers ----------
def line20(lo=0, hi=20, ring=(), unit=34, fs=20, write=True, every=1):
    """a big number line lo..hi, every number labelled; numbers in `ring` are circled in blue."""
    n = hi - lo
    x0, y0 = 20, 18
    body = f'<line x1="{x0-10}" y1="{y0}" x2="{x0+n*unit+10}" y2="{y0}" stroke="{INK}" stroke-width="3"/>'
    for i in range(n + 1):
        x, v = x0 + i * unit, lo + i
        big = v % 5 == 0
        body += f'<line x1="{x}" y1="{y0-(12 if big else 9)}" x2="{x}" y2="{y0+(12 if big else 9)}" stroke="{INK}" stroke-width="{2.6 if big else 2}"/>'
        if i % every == 0:
            body += f'<text x="{x}" y="{y0+16+fs}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>'
        if v in ring:
            body += f'<circle cx="{x}" cy="{y0+16+fs*0.64}" r="{fs*0.82}" fill="none" stroke="{BLU}" stroke-width="3"/>'
    out = svg._svg(2 * x0 + n * unit, y0 + 26 + fs + 6, body)
    return _w(out) if write else out


# ---------- a write-in comparison: 15 ( ) 13 ----------
def cmpc(*pairs, fs=44, gap=70):
    """one or more comparisons side by side, each `a O b` with an empty circle to write < > or =."""
    body, x = "", 6
    for a, b in pairs:
        wa, wb = len(str(a)) * fs * 0.6, len(str(b)) * fs * 0.6
        body += f'<text x="{x+wa/2}" y="{fs*1.05}" {_F} font-size="{fs}" text-anchor="middle">{a}</text>'
        cx = x + wa + 14 + fs * 0.6
        body += f'<circle cx="{cx}" cy="{fs*0.7}" r="{fs*0.6}" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        bx = cx + fs * 0.6 + 14
        body += f'<text x="{bx+wb/2}" y="{fs*1.05}" {_F} font-size="{fs}" text-anchor="middle">{b}</text>'
        x = bx + wb + gap
    return _w(svg._svg(x - gap + 6, fs * 1.45, body))


def pick(*words):
    """words to circle inside a frame line."""
    return " ".join(f'<span class="pick">{w}</span>' for w in words)


def fr(text):
    """one big frame line: {B} = box, {S} = small box."""
    return f'<p class="frame">{text.replace("{B}", BOX).replace("{S}", SBOX)}</p>'


def frs(*texts):
    return "".join(fr(t) for t in texts)


PHRASES = pick("greater than", "less than", "equal to")


# ---------- jars, cards, tiles, towers ----------
def jars(vals, labels=("A", "B", "C"), w=96, h=120):
    """jars of sweets with a number (or ?) on each label and a letter under it."""
    body = ""
    for i, (v, lab) in enumerate(zip(vals, labels)):
        x = 6 + i * (w + 34)
        body += (f'<rect x="{x+w*0.2}" y="6" width="{w*0.6}" height="16" rx="4" fill="#b07a3a" stroke="{INK}" stroke-width="2"/>'
                 f'<rect x="{x}" y="22" width="{w}" height="{h}" rx="18" fill="#eaf6ff" stroke="{INK}" stroke-width="2.4"/>'
                 f'<rect x="{x+12}" y="{22+h/2-24}" width="{w-24}" height="48" rx="6" fill="white" stroke="{INK}" stroke-width="1.8"/>'
                 f'<text x="{x+w/2}" y="{22+h/2+12}" {_F} font-size="32" font-weight="700" text-anchor="middle">{v}</text>'
                 f'<text x="{x+w/2}" y="{22+h+30}" {_F} font-size="24" font-weight="700" text-anchor="middle">{lab}</text>')
    return svg._svg(12 + len(vals) * (w + 34) - 34, 22 + h + 40, body)


def cards(vals, w=70, h=62, fill="#fde2ef"):
    """number cards in a row; a value of None is an empty card (?)."""
    body = ""
    for i, v in enumerate(vals):
        x = 4 + i * (w + 14)
        body += f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="8" fill="{fill if v is not None else "white"}" stroke="{INK}" stroke-width="2"/>'
        body += f'<text x="{x+w/2}" y="{4+h/2+11}" {_F} font-size="30" font-weight="{700 if v is None else 400}" text-anchor="middle">{"?" if v is None else v}</text>'
    return svg._svg(8 + len(vals) * (w + 14) - 14, h + 8, body)


def word_cards(words, h=58):
    """cards with number words on them."""
    body, x = "", 4
    for wd in words:
        w = max(90, len(wd) * 15 + 30)
        body += (f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="8" fill="#e8f3e0" stroke="{INK}" stroke-width="2"/>'
                 f'<text x="{x+w/2}" y="{4+h/2+9}" {_F} font-size="26" text-anchor="middle">{wd}</text>')
        x += w + 14
    return svg._svg(x - 10, h + 8, body)


def tiles(rows, s=30, labels=("A", "B", "C")):
    """rows of square tiles to count, each row with a letter in front."""
    body = ""
    for r, n in enumerate(rows):
        y = 4 + r * (s + 16)
        body += f'<text x="16" y="{y+s*0.78}" {_F} font-size="24" font-weight="700" text-anchor="middle">{labels[r]}</text>'
        for i in range(n):
            x = 40 + i * (s + 4) + (i // 5) * 8
            body += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="3" fill="#f6b8d0" stroke="{INK}" stroke-width="1.8"/>'
    mx = max(rows)
    return _w(svg._svg(48 + mx * (s + 4) + ((mx - 1) // 5) * 8, 8 + len(rows) * (s + 16) - 16, body))


def ctowers(ns, s=22, gap=46, labels=None):
    """cube towers standing on one base line; every 5 cubes change colour (red, yellow) so they are easy to count.
    labels = text under each tower."""
    H = max(ns) * s
    body = ""
    for i, n in enumerate(ns):
        x = 8 + i * (s + gap)
        for j in range(n):
            c = RED if (j // 5) % 2 == 0 else YEL
            body += f'<rect x="{x}" y="{4+H-(j+1)*s}" width="{s}" height="{s}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
        if labels:
            body += f'<text x="{x+s/2}" y="{H+34}" {_F} font-size="22" font-weight="700" text-anchor="middle">{labels[i]}</text>'
    return svg._svg(16 + len(ns) * s + (len(ns) - 1) * gap, H + (44 if labels else 8), body)


def scatter(n, w=420, h=150, r=12, seed=7):
    """n counters spread out in a box (not in order), placed on a jittered grid so none overlap."""
    import random
    rnd = random.Random(seed)
    cols = max(1, round((n * w / h) ** 0.5))
    rows = (n + cols - 1) // cols
    cw, ch = (w - 20) / cols, (h - 20) / rows
    cells = [(c, r_) for r_ in range(rows) for c in range(cols)]
    rnd.shuffle(cells)
    body = f'<rect x="2" y="2" width="{w}" height="{h}" rx="10" fill="#f4f6f8" stroke="#888" stroke-width="1.6"/>'
    for c, r_ in cells[:n]:
        jx, jy = rnd.uniform(-0.22, 0.22) * cw, rnd.uniform(-0.22, 0.22) * ch
        body += f'<circle cx="{12+c*cw+cw/2+jx:.1f}" cy="{12+r_*ch+ch/2+jy:.1f}" r="{r}" fill="{RED}" stroke="{INK}" stroke-width="1.4"/>'
    return svg._svg(w + 4, h + 4, body)


def options(items, gap=24, write=True):
    """labelled picture options side by side (or in rows of 2): items = [(letter, svg)]."""
    pics = [p for _, p in items]
    pw = max(_size(p)[0] for p in pics) + 20
    ph = max(_size(p)[1] for p in pics) + 20
    per = 2 if len(items) > 2 else len(items)
    body = ""
    for i, (lab, p) in enumerate(items):
        x, y = 4 + (i % per) * (pw + gap), 4 + (i // per) * (ph + 44 + gap)
        w, h = _size(p)
        body += (f'<rect x="{x}" y="{y}" width="{pw}" height="{ph+44}" rx="10" fill="white" stroke="#777" stroke-width="1.8"/>'
                 f'<circle cx="{x+24}" cy="{y+22}" r="16" fill="{HEAD}" stroke="{INK}" stroke-width="1.6"/>'
                 f'<text x="{x+24}" y="{y+30}" {_F} font-size="22" font-weight="700" text-anchor="middle">{lab}</text>')
        body += _place(p, x + (pw - w) / 2, y + 44 + (ph - h) / 2)
    rows = (len(items) + per - 1) // per
    out = svg._svg(8 + per * (pw + gap) - gap, 8 + rows * (ph + 44 + gap) - gap, body)
    return _w(out) if write else out


def loose(n, s=13):
    """n single cubes in a row (not joined)."""
    body = "".join(f'<rect x="{4+i*(s+8)}" y="4" width="{s}" height="{s}" fill="{ROD}" stroke="{INK}" stroke-width="1.4"/>' for i in range(n))
    return svg._svg(8 + n * (s + 8) - 8, s + 8, body)


# ---------- warm-up pictures (length, counting, groups) ----------
def pencils(*lens, h=22, gap=18):
    """pencils lying flat, all starting at the same place, one under another."""
    cols = ["#f2c300", "#2f6fd1", "#3f9b3a", "#e85d9a"]
    body = ""
    for i, n in enumerate(lens):
        y = 6 + i * (h + gap)
        c = cols[i % len(cols)]
        body += (f'<rect x="10" y="{y}" width="16" height="{h}" rx="4" fill="#f4a6b8" stroke="{INK}" stroke-width="1.6"/>'
                 f'<rect x="24" y="{y}" width="{n-58}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
                 f'<polygon points="{n-34},{y} {n-6},{y+h/2} {n-34},{y+h}" fill="#f3d9b1" stroke="{INK}" stroke-width="1.6"/>'
                 f'<polygon points="{n-14},{y+h*0.36} {n-6},{y+h/2} {n-14},{y+h*0.64}" fill="#333"/>')
    return svg._svg(max(lens) + 12, 12 + len(lens) * (h + gap) - gap, body)


def ribbons(*lens, h=20, gap=20):
    """ribbons lying flat, all starting at the same place, one under another."""
    cols = ["#e85d9a", "#2f6fd1", "#f28c28", "#3f9b3a"]
    body = "".join(f'<rect x="10" y="{6+i*(h+gap)}" width="{n}" height="{h}" rx="6" fill="{cols[i % 4]}" stroke="{INK}" stroke-width="1.6"/>'
                   for i, n in enumerate(lens))
    return svg._svg(max(lens) + 20, 12 + len(lens) * (h + gap) - gap, body)


def trains(*ns, s=26, gap=16):
    """cube trains lying flat, all starting at the same place, one under another."""
    cols = ["#9ecbe8", "#f6b8d0", "#c8e6a0"]
    body = ""
    for i, n in enumerate(ns):
        y = 6 + i * (s + gap)
        body += "".join(f'<rect x="{10+j*s}" y="{y}" width="{s}" height="{s}" fill="{cols[i % 3]}" stroke="{INK}" stroke-width="1.5"/>' for j in range(n))
    return svg._svg(20 + max(ns) * s, 12 + len(ns) * (s + gap) - gap, body)


def objs(kind, n, per=5, s=42, col=None, gap=10):
    """n pictures in rows of `per` (star, ball, car, bird, balloon, apple ...)."""
    body = "".join(kpic(kind, 6 + s / 2 + (i % per) * (s + gap), 6 + s / 2 + (i // per) * (s + gap), s * 0.92, col) for i in range(n))
    rows = (n + per - 1) // per
    return svg._svg(12 + min(n, per) * (s + gap) - gap, 12 + rows * (s + gap) - gap, body)


def two_groups(kind, a, b, per=5, s=36, col=None):
    """two boxed groups side by side to compare (more / fewer)."""
    g1, g2 = objs(kind, a, per, s, col), objs(kind, b, per, s, col)
    w = max(_size(g1)[0], _size(g2)[0]) + 20
    h = max(_size(g1)[1], _size(g2)[1]) + 20
    body = ""
    for i, g in enumerate((g1, g2)):
        x = 4 + i * (w + 30)
        gw, gh = _size(g)
        body += f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="10" fill="white" stroke="#777" stroke-width="2"/>'
        body += _place(g, x + (w - gw) / 2, 4 + (h - gh) / 2)
    return svg._svg(8 + 2 * w + 30, h + 8, body)
