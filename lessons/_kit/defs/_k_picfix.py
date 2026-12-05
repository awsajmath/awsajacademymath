"""Kindergarten picture fixes (4 Dec): small shared pictures for the K picture-fix rows.
New module (additive): only the K lessons that import it change."""
import svg

INK = "#222"
F = 'font-family="Andika,Lexend,sans-serif"'


def numcards(vals, w=92, h=86, gap=26, fs=52):
    """number (or word) choices drawn as separate rounded boxes in one row, as a picture, so the slide shows them too."""
    b = ""
    for i, v in enumerate(vals):
        x = 4 + i * (w + gap)
        b += (f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="14" fill="white" stroke="#9aa3ad" stroke-width="3" data-cell="0"/>'
              f'<text x="{x + w / 2}" y="{4 + h / 2 + fs * 0.35}" font-size="{fs}" text-anchor="middle" {F} fill="{INK}">{v}</text>')
    return svg._svg(8 + len(vals) * (w + gap) - gap, h + 8, b)


def beside(*pics, gap=50):
    """pictures side by side with their bottoms on one line (so sizes can be compared)."""
    import re
    dims, H = [], 0
    for p in pics:
        w = float(re.search(r'width="([\d.]+)"', p).group(1))
        h = float(re.search(r'height="([\d.]+)"', p).group(1))
        dims.append((w, h, re.search(r'viewBox="([^"]+)"', p).group(1), re.sub(r'^<svg[^>]*>|</svg>$', '', p)))
        H = max(H, h)
    out, x = "", 0
    for w, h, vb, inner in dims:
        out += f'<svg x="{x}" y="{H - h}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
        x += w + gap
    return svg._svg(x - gap, H, out)


def tenblocks(kind, n, s=40, gap=6, per_row=3, bgap=26, col=None, zoom=1.0):
    """n pictures in blocks of ten (2 rows of 5, like a ten frame), `per_row` blocks side by side, NOT circled:
    students circle the groups of ten. Wide and short, so a sheet draws each picture big enough to count."""
    from defs._cc_b1 import obj
    d = s + gap
    bw, bh = 5 * d - gap, 2 * d - gap
    p = 6 + max(0.0, (zoom * 0.92 - 1) * s / 2)      # room for pictures drawn bigger than their cell (zoom)
    b = ""
    for i in range(n):
        blk, j = divmod(i, 10)
        br, bc = divmod(blk, per_row)
        r, c = divmod(j, 5)
        x = 6 + bc * (bw + bgap) + c * d
        y = p + br * (bh + bgap) + r * d
        b += obj(kind, x + s / 2, y + s / 2, s * 0.92 * zoom, col)
    nb = (n + 9) // 10
    cols = min(nb, per_row)
    rows = (nb + per_row - 1) // per_row
    return nc(svg._svg(12 + cols * (bw + bgap) - bgap, 2 * p + rows * (bh + bgap) - bgap, b))


def hands_row(fingers, s=120, gap=12, nums=None, fs=26, tones=None, sides=None):
    """approved counting hands (defs/_hands.py, from handoff/mockups/hands/hands.js) in a row. fingers: a list, the
    number of fingers up on each hand. Tones mix light, brown, dark. nums: labels under each hand (None = empty box)."""
    from defs._hands import ahand_inner
    tones = tones or ["light", "brown", "dark"]
    hw = s * 0.75
    extra = (fs * 1.9 + 8) if nums is not None else 0
    b = ""
    for i, n in enumerate(fingers):
        x = 4 + i * (hw + gap)
        side = (sides[i] if sides else "R")
        b += nc(ahand_inner(n, x, 4, s, tones[i % len(tones)], side))
        if nums is not None:
            v = nums[i]
            bw = max(hw * 0.78, fs * 1.8)
            if v is None:
                b += (f'<rect x="{x + hw / 2 - bw / 2:.1f}" y="{s + 8:.1f}" width="{bw:.1f}" height="{fs * 1.7:.1f}" rx="5" '
                      f'fill="white" stroke="{INK}" stroke-width="2.2"/>')
            else:
                b += (f'<text x="{x + hw / 2:.1f}" y="{s + 8 + fs * 1.2:.1f}" font-size="{fs}" font-weight="700" '
                      f'text-anchor="middle" {F} fill="{INK}">{v}</text>')
    return svg._svg(8 + len(fingers) * (hw + gap) - gap, s + 8 + extra, b)


_pair_n = [0]


def hand_pair(a, b, s=146, gap=10):
    """one child's 2 hands (approved set): a fingers up on the left hand, b on the right, thumbs on the outside.
    One skin tone per pair; the tone changes from picture to picture (light, brown, dark brown)."""
    t = ["light", "brown", "dark"][_pair_n[0] % 3]
    _pair_n[0] += 1
    return hands_row([a, b], s=s, gap=gap, tones=[t, t], sides=["L", "R"])


def dashbox(w, h, label=""):
    """an empty dashed box to draw in (a write area on the sheet)."""
    t = (f'<text x="{w / 2 + 4}" y="{h / 2 + 18}" font-size="44" font-weight="700" text-anchor="middle" {F} fill="#9aa3ad">{label}</text>'
         if label else "")
    return svg._svg(w + 8, h + 8, f'<rect x="4" y="4" width="{w}" height="{h}" rx="14" fill="white" stroke="{INK}" '
                                  f'stroke-width="2.6" stroke-dasharray="10 8"/>{t}')


def parts_boxes(parts, r=22, gap=54, cols=4, col="#2f6fd1"):
    """the parts of a number bond as dots in dashed boxes side by side; a part of 0 is an EMPTY box the same size,
    so 0 shows as a part with nothing in it (8 and 0 make 8)."""
    mx = max(parts + [1])
    c = min(mx, cols)
    rows = (mx + c - 1) // c
    w, h = (c - 1) * gap + 2 * r + 20, (rows - 1) * gap + 2 * r + 20
    b, x = "", 4
    for n in parts:
        for i in range(n):
            b += (f'<circle cx="{x + 10 + r + (i % c) * gap}" cy="{4 + 10 + r + (i // c) * gap}" r="{r}" fill="{col}" '
                  f'stroke="#135" stroke-width="1.5" data-cell="0"/>')
        b += (f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="12" fill="none" stroke="#d62828" stroke-width="2.5" '
              f'stroke-dasharray="7 5" data-cell="0"/>')
        x += w + 30
    return svg._svg(x - 30 + 4, h + 8, b)


def first_then(kind, a, b, s=52, per=6):
    """'First a birds. Then b more come.': the first group, a + sign, then the group that comes."""
    from defs._cc_b1 import obj

    def grp(n):
        cols = min(n, per)
        rows = (n + per - 1) // per
        body = "".join(obj(kind, 6 + s / 2 + (i % per) * (s + 8), 6 + s / 2 + (i // per) * (s + 8), s * 0.92) for i in range(n))
        return svg._svg(12 + cols * (s + 8) - 8, 12 + rows * (s + 8) - 8, body)
    plus = svg._svg(60, s + 12, f'<text x="30" y="{s * 0.5 + 20}" font-size="44" font-weight="700" text-anchor="middle" {F} fill="{INK}">+</text>')
    return nc(beside(grp(a), plus, grp(b), gap=14))


def _bottom(markup):
    """the lowest y a picture's markup reaches (circles, ellipses, rects, nested svgs, path and polygon points)."""
    import re
    m0 = re.match(r'\s*<svg\b([^>]*)>(.*)</svg>\s*$', markup, re.S)
    if m0:                                           # a placed picture: map its own drawing into the page
        a = dict(re.findall(r'(\w+)="([-\d.]+)"', m0.group(1)))
        vb = re.search(r'viewBox="([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+)"', m0.group(1))
        inner = _bottom(m0.group(2))
        if vb and inner is not None and "y" in a and "height" in a:
            return float(a["y"]) + (inner - float(vb.group(2))) / float(vb.group(4)) * float(a["height"])
    ys = []
    for t in re.finditer(r'<(circle|ellipse)\b[^>]*>', markup):
        a = dict(re.findall(r'(\w+)="([-\d.]+)"', t.group(0)))
        if "cy" in a:
            ys.append(float(a["cy"]) + float(a.get("ry", a.get("r", 0))))
    for t in re.finditer(r'<(rect|svg)\b[^>]*>', markup):
        a = dict(re.findall(r'(\w+)="([-\d.]+)"', t.group(0)))
        if "y" in a and "height" in a:
            ys.append(float(a["y"]) + float(a["height"]))
    for t in re.finditer(r'\b(?:points|d)="([^"]*)"', markup):
        nums = [float(v) for v in re.findall(r'-?\d+\.?\d*', t.group(1))]
        ys += nums[1::2]
    return max(ys) if ys else None


def kbalance(left, right, tip="left", s=92, W=360):
    """the balance scale of defs/_yb38.balance, but every object rests IN its pan (its lowest point on the pan floor),
    as the picture rules ask (picture fixes, 4 Dec). left / right: a kind or a list of kinds ('cube' stacks);
    tip 'left' / 'right' (that side is down: heavier) or 'level'."""
    from defs._yb38 import thing, RED
    left = [left] if isinstance(left, str) else list(left)
    right = [right] if isinstance(right, str) else list(right)
    d = {"left": 22, "right": -22, "level": 0}[tip]
    top = s * 1.05 + 26
    cx, cy = W / 2, top + 30
    off = W / 2 - s * 0.82
    lx, ly, rx, ry = cx - off, cy + d, cx + off, cy - d
    b = (f'<polygon points="{cx-34},{cy+92} {cx+34},{cy+92} {cx+9},{cy} {cx-9},{cy}" fill="#9aa3ad" stroke="{INK}" stroke-width="2" data-cell="0"/>'
         f'<line x1="{lx}" y1="{ly}" x2="{rx}" y2="{ry}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="{cx}" cy="{cy}" r="9" fill="{INK}" data-cell="0"/>')
    for x, y, kk in ((lx, ly, left), (rx, ry, right)):
        pw = s * 0.8
        floor = y + 22                                   # the pan's inside floor
        b += (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+12}" stroke="{INK}" stroke-width="3"/>'
              f'<path d="M{x-pw},{y+12} L{x+pw},{y+12} Q{x},{y+36} {x-pw},{y+12} Z" fill="#c9ccd1" stroke="{INK}" stroke-width="2"/>')
        cubes = [k for k in kk if k == "cube"]
        other = [k for k in kk if k != "cube"]
        if other:
            n = len(other)
            ss = s if n == 1 else s * 0.62
            for i, k in enumerate(other):
                m = thing(k, x + (i - (n - 1) / 2) * ss * 0.95, 1000, ss)
                bot = _bottom(m)
                dy = (floor - bot) if bot is not None else (floor - 1000)
                b += f'<g transform="translate(0,{dy:.1f})">{m}</g>'
        if cubes:
            c = s * 0.34
            per = 3
            for j in range(len(cubes)):
                col, row = j % per, j // per
                nn = min(len(cubes), per)
                bx = x - nn * c / 2 + col * c
                b += f'<rect x="{bx:.1f}" y="{floor-(row+1)*c:.1f}" width="{c:.1f}" height="{c:.1f}" fill="{RED}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
        b += f'<path d="M{x-pw},{y+12} Q{x},{y+36} {x+pw},{y+12}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
    return nc(svg._svg(W, cy + 98, b))


def bigpic(s):
    """mark a picture as one the sheet draws large (the write-picture size, 1.25 x the picture size): used for clocks,
    which must be at least 3.5 cm across on paper (Tim, 4 Dec)."""
    i = s.find('<svg')
    if i < 0 or 'data-write' in s[i:s.find('>', i)]:
        return s
    return s[:i] + '<svg data-write="1"' + s[i + 4:]


def kclk(h=None, m=0, r=92, hands=True, write=False, hdeg=None, **kw):
    """the ONE shared clock (lessons/_kit/clock.py clock_svg) for the K time lessons, drawn at the large picture size
    (Tim, 4 Dec: at least 3.5 cm on paper; hour hand blue, short, thick; minute hand red, long). Same call as
    defs/_yb43.clk. hdeg (a WRONG hour hand to spot) keeps the old drawing, which can point the hour hand anywhere."""
    if hdeg is not None or kw.get("shade") or kw.get("five") or kw.get("arc"):
        from defs._yb43 import clk as _old
        return bigpic(_old(h, m, r=r, hands=hands, write=write, hdeg=hdeg, **kw))
    from clock import clock_svg
    s = clock_svg(h if h is not None else 12, m, size=max(170, round(2 * r + 16)), hands=bool(hands and h is not None),
                  hour_hand=not kw.get("min_only"), minute_hand=not kw.get("hour_only"), key=True)
    import re
    s = re.sub(r'(<svg[^>]*?\b(?:width|height)=")([\d.]+)px"', r'\1\2"', s, count=1)
    s = re.sub(r'(<svg[^>]*?\b(?:width|height)=")([\d.]+)px"', r'\1\2"', s, count=1)   # plain numbers: helpers read them
    return bigpic(nc(s))


def kblank(r=92):
    """a blank face (no hands) to draw the hands on: the shared clock, large."""
    return kclk(None, hands=False, r=r)


def kclocks(times, r=70, gap=40, letters=True, **kw):
    """a row of shared clocks with A, B, C under them (times = [(h, m), ...])."""
    from defs._yb43 import labeled
    pics = [kclk(h, m, r=r, **kw) for h, m in times]
    return bigpic(labeled(pics, gap=gap) if letters else svg.side_by_side(*pics, gap=gap))


def nc(s):
    """a picture with no write-in cells."""
    import re
    return re.sub(r'<(rect|circle)\b(?![^>]*data-cell)', r'<\1 data-cell="0"', s)
