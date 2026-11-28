"""Building blocks for unit-test items (UNIT_TEST_DESIGN.md "Content as data").

An item is a dict like a sheet problem (prompt, svg, work, a) plus the test fields:
    skill  the blueprint skill id ("S3"; a Ready item names the earlier unit: "G1.NBT.1:S2")
    part   ready / new / exam / explain
    form   A (pre), B (post), C (diagnostic)
    ccss   the CCSS code (default: the skill's)
    type   the coverage.json answer format ("fill blank", "symbol in circle", ...) (default: the skill's)
    exam   the coverage row it mirrors, e.g. "G2 NBT Q7" (exam-style items)
    stars  1 or 2 (key only, never printed)
    wrong  [(wrong answer, what it means), ...] for the key
    accept what else counts as right (key)
    points how many points (default: 1; Explain: 2)

Answers live in the markup, so they are typed once: B("47") is an answer box whose answer is 47, C("b) 38,062")
is a choice; the key reads them back in order (KEY markers are stripped from the student page).
All pictures are our own drawings (svg.py style); no WRM pictures, numbers or wording.
"""
import os, re, sys, math
B_ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if B_ not in sys.path: sys.path.insert(0, B_)
import svg as SV
import render_html as RH

F = 'font-family="Andika, sans-serif"'
INK = "#222"
ORANGE = "#c4560c"

# ------------------------------------------------------------------ answer markup
KEY_RE = re.compile(r'⟦k:(.*?)⟧')          # ⟦k:answer⟧ after a box: its answer (for the key)
CHO_RE = re.compile(r'⟦c⟧')                # ⟦c⟧ inside the right choice


def _fmt(a):
    return f"{a:,}" if isinstance(a, int) else str(a)


def B(a):
    """an answer box for a number answer (sized from the answer; 5+ characters or a decimal: a digit strip)."""
    a = _fmt(a)
    return f'<span class="box" data-an="{a}"></span>⟦k:{a}⟧'


def BS(a):
    """an answer box for a symbol (<, >, =): a plain landscape box."""
    return f'<span class="box"></span>⟦k:{a}⟧'


def BW(a, n=None):
    """an answer box for a word (wide, for handwriting)."""
    return f'<span class="box" data-aw="{n or max(4, len(a))}"></span>⟦k:{a}⟧'


def ch(*opts, right=None):
    """choices to circle: right = the index (0-based) of the right one (or a list of indexes for 'circle all')."""
    rs = right if isinstance(right, (list, tuple, set)) else [right]
    return '<p class="choices">' + ''.join(
        f'<span class="ch">{"⟦c⟧" if i in rs else ""}{o}</span>' for i, o in enumerate(opts)) + '</p>'


def frame(*parts):
    """one answer line (a sentence or a number sentence with boxes)."""
    return f'<p class="frame">{"".join(parts)}</p>'


def big(*parts):
    """one answer line in large type (a bare number line: a sequence, a comparison)."""
    return f'<p class="big">{"".join(parts)}</p>'


def lines_(*ls):
    return ''.join(frame(x) for x in ls)


FRK_RE = re.compile(r'⟦f:(.*?)⟧')          # ⟦f:3/4⟧ after a stacked pair of boxes: the fraction it answers


def FB(n, d, whole=None):
    """a stacked fraction answer: a numerator box over a denominator box (a mixed number: a box for the whole first)."""
    w = B(whole) if whole is not None else ''
    return f'{w}{RH.frac_html(B(n), B(d))}⟦f:{(str(whole) + " ") if whole is not None else ""}{n}/{d}⟧'


def strip_keys(html):
    return FRK_RE.sub('', CHO_RE.sub('', KEY_RE.sub('', html or '')))


def keys_of(html):
    return KEY_RE.findall(html or '')


def right_choices(html):
    return [re.sub(r'<[^>]+>', '', m) for m in re.findall(r'<span class="ch">⟦c⟧(.*?)</span>', html or '')]


def frac(n, d):
    return RH.frac_html(n, d)


def sup(base, e):
    return f'{base}<sup>{e}</sup>'


# ------------------------------------------------------------------ item constructor
def I(skill, part, prompt, work='', svg=None, a=None, stars=1, **kw):
    it = dict(skill=skill, part=part, prompt=prompt, work=work, stars=stars, **kw)
    if svg: it['svg'] = svg
    ks = keys_of(work + (prompt or ''))
    rc = right_choices(work)
    it['keys'] = ks
    it['circle'] = rc
    fr = FRK_RE.findall(work + (prompt or ''))
    it['fracs'] = fr
    if a is None and fr and len(fr) * 2 >= len(ks) - sum(' ' in f for f in fr):
        a = ', '.join(fr + [f'circle {c}' for c in rc])
    if a is None:
        a = ', '.join(ks + [f'circle {c}' for c in rc]) if (ks or rc) else ''
    it['a'] = a
    if part == 'explain': it.setdefault('points', 2)
    return it


def Q(ccss, prompt, work='', svg=None, **kw):
    """a unit-test bank item (tests/banks/*.py, Tim 28 Nov): its lesson is the BANK key it sits under; ccss = one of
    that lesson's own codes (on or below the grade)."""
    return I('', 'new', prompt, work, svg, ccss=ccss, **kw)


# ------------------------------------------------------------------ number words (US: no "and")
ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
        "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]


def _w999(n):
    h, r = divmod(n, 100)
    out = []
    if h: out.append(ONES[h] + " hundred")
    if r:
        if r < 20: out.append(ONES[r])
        else:
            t, o = divmod(r, 10)
            out.append(TENS[t] + ("-" + ONES[o] if o else ""))
    return " ".join(out)


def words(n):
    if n == 0: return "zero"
    parts = []
    for scale, name in ((10 ** 6, "million"), (1000, "thousand"), (1, "")):
        q, n = divmod(n, scale)
        if q: parts.append((_w999(q) + (" " + name if name else "")).strip())
    return ", ".join(parts)


# ------------------------------------------------------------------ pictures
def _svg(w, h, body, write=False):
    s = SV._svg(round(w, 1), round(h, 1), body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def b10(h, t, o, s=9):
    """flats, rods and cubes (hundreds, tens, ones) in order, left to right."""
    return SV.base10_hto(h, t, o, s=s)


def rods_rows(n, s=9, per_row=12):
    """n tens rods in rows (for 'how many groups of 100' items)."""
    body = ''
    rows = (n + per_row - 1) // per_row
    for i in range(n):
        r, c = divmod(i, per_row)
        body += SV._rod(4 + c * (s + 7), 4 + r * (10 * s + 12), s)
    return _svg(8 + min(n, per_row) * (s + 7), 8 + rows * (10 * s + 12) - 12, body)


def cubes_rows(n, s=20, per_row=10):
    """unit cubes in rows of 10 (the last row partial): count them."""
    body = ''
    rows = (n + per_row - 1) // per_row
    for i in range(n):
        r, c = divmod(i, per_row)
        x, y = 4 + c * (s + 3) + (8 if c >= 5 else 0), 4 + r * (s + 8)
        body += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#2f86d6" stroke="{INK}" stroke-width="1.6"/>'
    return _svg(8 + per_row * (s + 3) + 8, 8 + rows * (s + 8) - 8, body)


def counters(n, per_row=5, r=15, gap=40, color="#d62828"):
    """n counters in rows of 5 (count them)."""
    rows = (n + per_row - 1) // per_row
    body = ''
    for i in range(n):
        rr, c = divmod(i, per_row)
        cx, cy = 6 + r + c * gap, 6 + r + rr * gap
        body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="2"/>'
    return _svg(12 + 2 * r + (min(n, per_row) - 1) * gap, 12 + 2 * r + (rows - 1) * gap, body)


def stars_set(n, per_row=5, s=34, gap=46):
    """n stars in rows (count them)."""
    rows = (n + per_row - 1) // per_row
    body = ''
    for i in range(n):
        rr, c = divmod(i, per_row)
        cx, cy = 8 + s / 2 + c * gap, 8 + s / 2 + rr * gap
        pts = []
        for k in range(10):
            ang = math.pi / 2 + k * math.pi / 5
            rad = s / 2 if k % 2 == 0 else s / 5
            pts.append(f'{cx + rad * math.cos(ang):.1f},{cy - rad * math.sin(ang):.1f}')
        body += f'<polygon points="{" ".join(pts)}" fill="#f2c300" stroke="{INK}" stroke-width="2"/>'
    return _svg(16 + s + (min(n, per_row) - 1) * gap, 16 + s + (rows - 1) * gap, body)


def ten_frames(full, extra, cell=34, gap=22):
    """full ten frames (5 x 2, filled) side by side, then one frame with `extra` counters."""
    body, x = '', 4
    for f in range(full + (1 if extra is not None else 0)):
        n = 10 if f < full else extra
        for i in range(10):
            c, r = i % 5, i // 5
            cx, cy = x + c * cell, 4 + r * cell
            body += f'<rect x="{cx}" y="{cy}" width="{cell}" height="{cell}" fill="white" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
            if i < n:
                body += f'<circle cx="{cx + cell / 2}" cy="{cy + cell / 2}" r="{cell * .36:.1f}" fill="#d62828" stroke="{INK}" stroke-width="1.5"/>'
        x += 5 * cell + gap
    return _svg(x - gap + 4, 2 * cell + 8, body)


def nline(lo, hi, step, labels=None, arrow=None, unit=None, fs=24, W=560, fmt="{:,}", minor=None):
    """a number line lo..hi with a tick every `step` (and every `minor`), labels at `labels` (default: the ends),
    an orange arrow pointing down to `arrow`."""
    n = round((hi - lo) / step)
    labels = [lo, hi] if labels is None else labels
    edge = max(28, max(len(fmt.format(v)) for v in labels) * fs * .3 + 8)    # long end labels stay inside the picture
    x0, x1 = edge, W - edge
    X = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    y = fs + 40 if arrow is not None else 22
    b = f'<line x1="{x0 - 14}" y1="{y}" x2="{x1 + 14}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    if minor:
        m = round((hi - lo) / minor)
        for i in range(m + 1):
            x = X(lo + i * minor)
            b += f'<line x1="{x:.1f}" y1="{y - 7}" x2="{x:.1f}" y2="{y + 7}" stroke="{INK}" stroke-width="1.5"/>'
    for i in range(n + 1):
        x = X(lo + i * step)
        b += f'<line x1="{x:.1f}" y1="{y - 13}" x2="{x:.1f}" y2="{y + 13}" stroke="{INK}" stroke-width="2.6"/>'
    for v in labels:
        b += f'<text x="{X(v):.1f}" y="{y + 20 + fs}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{fmt.format(v)}</text>'
    if arrow is not None:
        xa = X(arrow)
        b += (f'<line x1="{xa:.1f}" y1="6" x2="{xa:.1f}" y2="{y - 20}" stroke="{ORANGE}" stroke-width="4"/>'
              f'<polygon points="{xa - 9:.1f},{y - 24} {xa + 9:.1f},{y - 24} {xa:.1f},{y - 8}" fill="{ORANGE}"/>')
    return _svg(W, y + 26 + fs, b)


def round_line(lo, hi, val, fs=24, W=520):
    """a number line from lo to hi (10 steps) with val marked: which end is it nearer?"""
    return SV.round_line(lo, hi, val, w=W - 60, fs=fs)


PV_HEAD = {"M": "#e3d7f2", "HTh": "#d6ecd0", "TTh": "#fdeebd", "Th": "#f8cfca", "H": "#d6ecd0", "T": "#fdeebd", "O": "#f8cfca"}


def pvchart(digits, heads=None, cw=70, rh=62, fs=40, hf=22):
    """a place value chart with the digits written in (digits: a string such as '304519')."""
    ds = str(digits)
    heads = heads or ["M", "HTh", "TTh", "Th", "H", "T", "O"][-len(ds):]
    b = ''
    for c, (hd, d) in enumerate(zip(heads, ds)):
        x = 4 + c * cw
        b += (f'<rect x="{x}" y="4" width="{cw}" height="38" fill="{PV_HEAD.get(hd, "#eee")}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
              f'<text x="{x + cw / 2}" y="{4 + 19 + hf * .36:.1f}" {F} font-size="{hf}" font-weight="700" text-anchor="middle">{hd}</text>'
              f'<rect x="{x}" y="42" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2" data-cell="0"/>'
              f'<text x="{x + cw / 2}" y="{42 + rh / 2 + fs * .36:.1f}" {F} font-size="{fs}" text-anchor="middle">{d}</text>')
    return _svg(8 + len(ds) * cw, 46 + rh, b)


def labeled(*pairs, gap=46, fs=34):
    """pictures side by side, each with a big letter under it: labeled(("A", svg1), ("B", svg2))."""
    parts, x, H = '', 0, 0
    sizes = []
    for lab, s in pairs:
        w = float(re.search(r'width="([\d.]+)"', s).group(1)); h = float(re.search(r'height="([\d.]+)"', s).group(1))
        sizes.append((w, h)); H = max(H, h)
    for (lab, s), (w, h) in zip(pairs, sizes):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
        vb = re.search(r'viewBox="([^"]+)"', s).group(1)
        parts += f'<svg x="{x}" y="{H - h}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
        parts += f'<text x="{x + w / 2}" y="{H + 12 + fs}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{lab}</text>'
        x += w + gap
    return _svg(x - gap, H + 22 + fs, parts)


def speech(name, text, fs=24, w=None):
    """a speech bubble: Name: "text" (one line)."""
    w = w or (len(name) + len(text) + 4) * fs * .5 + 30
    h = fs * 2.2
    b = (f'<rect x="3" y="3" width="{w:.0f}" height="{h:.0f}" rx="14" fill="white" stroke="{INK}" stroke-width="2.4"/>'
         f'<text x="16" y="{3 + h / 2 + fs * .36:.1f}" {F} font-size="{fs}"><tspan font-weight="700">{name}:</tspan> {text}</text>')
    return _svg(w + 6, h + 6, b)


def numbers_row(nums, fs=40, gap=46):
    """numbers spaced out in one row (to read, compare or order; no boxes)."""
    txt = [_fmt(v) for v in nums]
    cw = [len(t) * fs * .56 + 10 for t in txt]
    x, b = 6, ''
    for t, w in zip(txt, cw):
        b += f'<text x="{x + w / 2:.1f}" y="{fs + 6}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>'
        x += w + gap
    return _svg(x - gap + 6, fs * 1.5 + 8, b)


# ------------------------------------------------------------------ lesson test pictures (Phase 4, 28 Nov)
def fbar(d, shaded, W=360, H=54, color="#7fb3e6"):
    """a bar split into d equal parts, the first `shaded` filled (fractions of a whole)."""
    w = W / d
    body = ''.join(f'<rect x="{4 + i * w:.1f}" y="4" width="{w:.1f}" height="{H}" fill="{color if i < shaded else "#fff"}" '
                   f'stroke="{INK}" stroke-width="2.5"/>' for i in range(d))
    return _svg(W + 8, H + 8, body)


def fbars(*bars, gap=14, W=360, H=46):
    """bars under each other: fbars((4, 3), (8, 6)) = 3 of 4 parts, then 6 of 8 parts, same length."""
    out, y = [], 4
    for d, s in bars:
        w = W / d
        out += [f'<rect x="{4 + i * w:.1f}" y="{y}" width="{w:.1f}" height="{H}" fill="{"#7fb3e6" if i < s else "#fff"}" '
                f'stroke="{INK}" stroke-width="2.5"/>' for i in range(d)]
        y += H + gap
    return _svg(W + 8, y - gap + 4, ''.join(out))


def fline(d, wholes=1, arrow=None, W=520, fs=26, label_parts=False):
    """a number line 0..wholes cut into 1/d steps; whole numbers labeled; arrow above tick number `arrow` (in d-ths)."""
    n = d * wholes; x0, y = 24, 52; step = (W - 48) / n
    body = [f'<line x1="{x0}" y1="{y}" x2="{x0 + n * step:.1f}" y2="{y}" stroke="{INK}" stroke-width="3"/>']
    for i in range(n + 1):
        x = x0 + i * step; big_ = i % d == 0
        body.append(f'<line x1="{x:.1f}" y1="{y - (14 if big_ else 9)}" x2="{x:.1f}" y2="{y + (14 if big_ else 9)}" stroke="{INK}" stroke-width="{3 if big_ else 2}"/>')
        if big_: body.append(f'<text x="{x:.1f}" y="{y + 16 + fs}" font-size="{fs}" text-anchor="middle" {F}>{i // d}</text>')
    if arrow is not None:
        x = x0 + arrow * step
        body.append(f'<path d="M{x:.1f},{y - 18} l-9,-16 h18 z" fill="{ORANGE}"/>')
    return _svg(W, y + fs + 24, ''.join(body))


def grid_rect(cols, rows, cell=34, shade=True):
    """a rectangle of unit squares (area by counting)."""
    body = ''.join(f'<rect x="{4 + c * cell}" y="{4 + r * cell}" width="{cell}" height="{cell}" fill="{"#cfe3f7" if shade else "#fff"}" '
                   f'stroke="{INK}" stroke-width="2"/>' for r in range(rows) for c in range(cols))
    return _svg(cols * cell + 8, rows * cell + 8, body)


def shape_cells(cells, cell=34):
    """a shape made of unit squares: cells = [(col, row), ...]."""
    mc = max(c for c, r in cells) + 1; mr = max(r for c, r in cells) + 1
    body = ''.join(f'<rect x="{4 + c * cell}" y="{4 + r * cell}" width="{cell}" height="{cell}" fill="#cfe3f7" stroke="{INK}" stroke-width="2"/>'
                   for c, r in cells)
    return _svg(mc * cell + 8, mr * cell + 8, body)


def rect_lab(w, h, top, side, scale=None, fs=26, fill="#e8f1e4"):
    """a rectangle with its side lengths written on the top and the left side (labels are text, e.g. '6 cm')."""
    sc = scale or min(300 / w, 150 / h)
    W, Hh = w * sc, h * sc
    x0, y0 = 70, 40
    body = (f'<rect x="{x0}" y="{y0}" width="{W:.0f}" height="{Hh:.0f}" fill="{fill}" stroke="{INK}" stroke-width="3"/>'
            f'<text x="{x0 + W / 2:.0f}" y="{y0 - 10}" font-size="{fs}" text-anchor="middle" {F}>{top}</text>'
            f'<text x="{x0 - 8}" y="{y0 + Hh / 2 + fs / 3:.0f}" font-size="{fs}" text-anchor="end" {F}>{side}</text>')
    return _svg(x0 + W + 20, y0 + Hh + 14, body)


def poly_lab(pts, labels, fs=24, fill="#e8f1e4"):
    """a polygon (points in px) with a label at the middle of each side, pushed outwards."""
    n = len(pts)
    ox, oy = 80 - min(p[0] for p in pts), 40 - min(p[1] for p in pts)      # room for the labels on every side
    pts = [(x + ox, y + oy) for x, y in pts]
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    sg = 1 if area > 0 else -1
    body = [f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{fill}" stroke="{INK}" stroke-width="3"/>']
    for i, lab in enumerate(labels):
        if not lab: continue
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % n]
        dx, dy = x2 - x1, y2 - y1; L = max(1, (dx * dx + dy * dy) ** .5)
        nx, ny = sg * dy / L, -sg * dx / L                                   # outward normal
        mx, my = (x1 + x2) / 2 + nx * 12, (y1 + y2) / 2 + ny * 12
        anchor = 'start' if nx > .5 else 'end' if nx < -.5 else 'middle'
        ty = my + (fs * .35 if abs(ny) < .5 else (fs * .9 if ny > 0 else -4))
        body.append(f'<text x="{mx:.0f}" y="{ty:.0f}" font-size="{fs}" text-anchor="{anchor}" {F}>{lab}</text>')
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return _svg(max(xs) + 80, max(ys) + 40, ''.join(body))


def bar_chart(labels, values, step=2, top=None, W=440, H=220, fs=20, color="#7fb3e6"):
    """a vertical bar chart with a scale (gridlines every `step`)."""
    top = top or (max(values) + step - 1) // step * step
    x0, y0 = 50, 14; ph = H - 50; bw = (W - x0 - 10) / len(values)
    body = []
    for v in range(0, top + 1, step):
        y = y0 + ph - v / top * ph
        body.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{W - 6}" y2="{y:.1f}" stroke="#bbb" stroke-width="1"/>'
                    f'<text x="{x0 - 6}" y="{y + 6:.1f}" font-size="{fs}" text-anchor="end" data-fixed="1" {F}>{v}</text>')
    for i, (lab, v) in enumerate(zip(labels, values)):
        x = x0 + i * bw + bw * .18; h = v / top * ph
        body.append(f'<rect x="{x:.1f}" y="{y0 + ph - h:.1f}" width="{bw * .64:.1f}" height="{h:.1f}" fill="{color}" stroke="{INK}" stroke-width="2"/>'
                    f'<text x="{x + bw * .32:.1f}" y="{y0 + ph + fs + 6}" font-size="{fs}" text-anchor="middle" {F}>{lab}</text>')
    body.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 + ph}" stroke="{INK}" stroke-width="2.5"/>'
                f'<line x1="{x0}" y1="{y0 + ph}" x2="{W - 6}" y2="{y0 + ph}" stroke="{INK}" stroke-width="2.5"/>')
    return _svg(W, H, ''.join(body))


def table_svg(rows, cw=110, rh=44, fs=24, head=True):
    """a small table (list of rows of strings); first row shaded as a header."""
    nc = max(len(r) for r in rows)
    body = []
    for i, r in enumerate(rows):
        for j, t in enumerate(r):
            body.append(f'<rect x="{4 + j * cw}" y="{4 + i * rh}" width="{cw}" height="{rh}" fill="{"#eef2f7" if head and i == 0 else "#fff"}" '
                        f'stroke="{INK}" stroke-width="2"/><text x="{4 + j * cw + cw / 2}" y="{4 + i * rh + rh / 2 + fs / 3}" '
                        f'font-size="{fs}" text-anchor="middle" {F}>{t}</text>')
    return _svg(nc * cw + 8, len(rows) * rh + 8, ''.join(body))


def clock(h, m, r=62):
    """an analog clock; its dial numerals are marked data-fixed (not problem numbers for the exam-repeat check)."""
    return SV.clock(h, m, r=r).replace('<text ', '<text data-fixed="1" ')


def lineplot(labels, counts, cw=86, fs=24, mark="X"):
    """a line plot: labels under the line (strings, fractions as 'a b/c' are drawn small), a column of X marks above each."""
    n = len(labels); top = max(counts) * 30 + 20; y = top + 10
    body = [f'<line x1="10" y1="{y}" x2="{n * cw + 10}" y2="{y}" stroke="{INK}" stroke-width="3"/>']
    for i, (lab, c) in enumerate(zip(labels, counts)):
        x = 10 + cw / 2 + i * cw
        body.append(f'<line x1="{x}" y1="{y - 8}" x2="{x}" y2="{y + 8}" stroke="{INK}" stroke-width="2.5"/>'
                    f'<text x="{x}" y="{y + 12 + fs}" font-size="{fs}" text-anchor="middle" {F}>{lab}</text>')
        for k in range(c):
            body.append(f'<text x="{x}" y="{y - 16 - k * 30}" font-size="{fs + 2}" font-weight="700" text-anchor="middle" fill="#1f5fa8" {F}>{mark}</text>')
    return _svg(n * cw + 20, y + fs + 26, ''.join(body))


def rows_shape(*rows, cell=34):
    """a shape of unit squares from row lengths (left aligned): rows_shape(4, 4, 2)."""
    return shape_cells([(c, r) for r, n in enumerate(rows) for c in range(n)], cell=cell)


def cells_perimeter(*rows):
    cells = {(c, r) for r, n in enumerate(rows) for c in range(n)}
    return sum((c + dc, r + dr) not in cells for c, r in cells for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1)))


def mixed(w, n, d):
    """a mixed number, stacked: mixed(2, 3, 4) = 2 and 3 fourths."""
    return RH.frac_html(n, d, whole=w)


def hgrid(n, cell=16):
    """a hundred grid (10 x 10) with the first n squares shaded, column by column (tenths are columns)."""
    body = ''.join(f'<rect x="{4 + c * cell}" y="{4 + r * cell}" width="{cell}" height="{cell}" fill="{"#7fb3e6" if c * 10 + r < n else "#fff"}" '
                   f'stroke="{INK}" stroke-width="1.5"/>' for c in range(10) for r in range(10))
    return _svg(10 * cell + 8, 10 * cell + 8, body + f'<rect x="4" y="4" width="{10 * cell}" height="{10 * cell}" fill="none" stroke="{INK}" stroke-width="3"/>')


def lineray(kind, W=300):
    """'line' (arrows at both ends), 'segment' (a dot at each end) or 'ray' (a dot, then an arrow)."""
    y = 30; x1, x2 = 20, W - 20
    body = [f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{INK}" stroke-width="3"/>']
    arrow = lambda x, d: f'<path d="M{x},{y} l{-14 * d},-9 v18 z" fill="{INK}"/>'
    dot = lambda x: f'<circle cx="{x}" cy="{y}" r="6" fill="{INK}"/>'
    if kind == 'line': body += [arrow(x2, 1), arrow(x1, -1)]
    elif kind == 'segment': body += [dot(x1), dot(x2)]
    else: body += [dot(x1), arrow(x2, 1)]
    return _svg(W, 60, ''.join(body))


def angle_pic(deg, r=120, parts=None, labels=None, fs=22):
    """an angle with a horizontal arm and an arc; parts = [a, b] splits it with a middle arm; labels on each part."""
    cx, cy = 30, 20 + r
    pt = lambda a, L: (cx + L * math.cos(math.radians(a)), cy - L * math.sin(math.radians(a)))
    xs = [cx, cx + r, pt(deg, r)[0]]; 
    body = [f'<line x1="{cx}" y1="{cy}" x2="{cx + r}" y2="{cy}" stroke="{INK}" stroke-width="3"/>']
    x2, y2 = pt(deg, r)
    body.append(f'<line x1="{cx}" y1="{cy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="3"/>')
    def arc(a0, a1, rr, col):
        p0, p1 = pt(a0, rr), pt(a1, rr)
        return f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{rr},{rr} 0 {1 if a1 - a0 > 180 else 0} 0 {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{col}" stroke-width="2.5"/>'
    if deg == 90 and not parts:
        body.append(f'<path d="M{cx + 18},{cy} v-18 h-18" fill="none" stroke="{ORANGE}" stroke-width="2.5"/>')
    elif not parts:
        body.append(arc(0, deg, 34, ORANGE))
    if parts:
        a = parts[0]; xm, ym = pt(a, r)
        body.append(f'<line x1="{cx}" y1="{cy}" x2="{xm:.1f}" y2="{ym:.1f}" stroke="{INK}" stroke-width="3"/>')
        body += [arc(0, a, 40, ORANGE), arc(a, deg, 52, "#1f5fa8")]
        for (a0, a1), lab, rr in zip(((0, a), (a, deg)), labels or [], (64, 78)):
            if lab: 
                tx, ty = pt((a0 + a1) / 2, rr)
                body.append(f'<text x="{tx:.0f}" y="{ty + fs / 3:.0f}" font-size="{fs}" text-anchor="middle" {F}>{lab}</text>')
    minx = min(cx - 10, x2 - 10); maxx = max(cx + r, x2) + 14
    return f'<svg viewBox="{minx:.0f} 0 {maxx - minx:.0f} {cy + 14}" width="{maxx - minx:.0f}" height="{cy + 14}" xmlns="http://www.w3.org/2000/svg">{"".join(body)}</svg>'


def sym_pic(pts, line, fill="#e8f1e4"):
    """a polygon with a dashed line (two points): is it a line of symmetry?"""
    (a, b), (c, d) = line
    body = (f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{fill}" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="10,7"/>')
    xs = [p[0] for p in pts] + [a, c]; ys = [p[1] for p in pts] + [b, d]
    return _svg(max(xs) + 10, max(ys) + 10, body)


def reg_pts(n, r=80, cx=100, cy=95):
    return [(round(cx + r * math.sin(2 * math.pi * i / n)), round(cy - r * math.cos(2 * math.pi * i / n))) for i in range(n)]


def cuboid(l, w, h, s=26):
    """a cuboid of unit cubes (oblique view): l long, w deep, h high; every cube edge drawn on the 3 visible faces."""
    dx, dy = s * .5, s * .4                    # depth offset per cube
    X0, Y0 = 8, 8 + w * dy
    out = []
    face = lambda pts, col: out.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{col}" stroke="{INK}" stroke-width="1.6"/>')
    for i in range(l):                         # front
        for j in range(h):
            x, y = X0 + i * s, Y0 + (h - 1 - j) * s
            face([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], "#cfe3f7")
    for i in range(l):                         # top
        for k in range(w):
            x, y = X0 + i * s + k * dx, Y0 - k * dy
            face([(x, y), (x + s, y), (x + s + dx, y - dy), (x + dx, y - dy)], "#eaf3fb")
    for k in range(w):                         # right side
        for j in range(h):
            x, y = X0 + l * s + k * dx, Y0 + (h - 1 - j) * s - k * dy
            face([(x, y), (x + dx, y - dy), (x + dx, y - dy + s), (x, y + s)], "#a9c8e8")
    return _svg(X0 + l * s + w * dx + 8, Y0 + h * s + 8, ''.join(out))


def dual_bar(labels, a, b, names=("Grade 4", "Grade 5"), step=2, W=470, H=250, fs=18):
    """a dual bar chart (two groups per label) with a legend."""
    top = (max(a + b) + step - 1) // step * step
    x0, y0 = 46, 34; ph = H - 76; gw = (W - x0 - 10) / len(labels)
    cols = ("#7fb3e6", "#f2b45a")
    body = [f'<rect x="{x0 + 10}" y="6" width="16" height="16" fill="{cols[0]}" stroke="{INK}"/><text x="{x0 + 32}" y="20" font-size="{fs}" {F}>{names[0]}</text>'
            f'<rect x="{x0 + 160}" y="6" width="16" height="16" fill="{cols[1]}" stroke="{INK}"/><text x="{x0 + 182}" y="20" font-size="{fs}" {F}>{names[1]}</text>']
    for v in range(0, top + 1, step):
        y = y0 + ph - v / top * ph
        body.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{W - 6}" y2="{y:.1f}" stroke="#bbb"/><text x="{x0 - 6}" y="{y + 6:.1f}" font-size="{fs}" text-anchor="end" data-fixed="1" {F}>{v}</text>')
    for i, lab in enumerate(labels):
        for k, v in enumerate((a[i], b[i])):
            x = x0 + i * gw + gw * (.14 + .36 * k); h = v / top * ph
            body.append(f'<rect x="{x:.1f}" y="{y0 + ph - h:.1f}" width="{gw * .34:.1f}" height="{h:.1f}" fill="{cols[k]}" stroke="{INK}" stroke-width="1.5"/>')
        body.append(f'<text x="{x0 + i * gw + gw / 2:.1f}" y="{y0 + ph + fs + 6}" font-size="{fs}" text-anchor="middle" {F}>{lab}</text>')
    body.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 + ph}" stroke="{INK}" stroke-width="2.5"/><line x1="{x0}" y1="{y0 + ph}" x2="{W - 6}" y2="{y0 + ph}" stroke="{INK}" stroke-width="2.5"/>')
    return _svg(W, H, ''.join(body))


def line_graph(ys, xlab="Week", ylab="cm", step=2, W=440, H=250, fs=18):
    """a line graph of ys at x = 0, 1, 2, ... with a grid."""
    top = (max(ys) + step - 1) // step * step
    x0, y0 = 50, 12; pw, ph = W - x0 - 16, H - 60; n = len(ys) - 1
    body = []
    for v in range(0, top + 1, step):
        y = y0 + ph - v / top * ph
        body.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + pw}" y2="{y:.1f}" stroke="#bbb"/><text x="{x0 - 6}" y="{y + 6:.1f}" font-size="{fs}" text-anchor="end" data-fixed="1" {F}>{v}</text>')
    pts = []
    for i, v in enumerate(ys):
        x = x0 + i / n * pw; y = y0 + ph - v / top * ph; pts.append((x, y))
        body.append(f'<line x1="{x:.1f}" y1="{y0}" x2="{x:.1f}" y2="{y0 + ph}" stroke="#ddd"/><text x="{x:.1f}" y="{y0 + ph + fs + 4}" font-size="{fs}" text-anchor="middle" data-fixed="1" {F}>{i}</text>')
    body.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="#1f5fa8" stroke-width="3"/>')
    body += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#1f5fa8"/>' for x, y in pts]
    body.append(f'<text x="{x0 + pw / 2:.0f}" y="{H - 4}" font-size="{fs}" text-anchor="middle" {F}>{xlab}</text>'
                f'<text x="8" y="{y0 + 4}" font-size="{fs}" {F}>{ylab}</text>'
                f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 + ph}" stroke="{INK}" stroke-width="2.5"/><line x1="{x0}" y1="{y0 + ph}" x2="{x0 + pw}" y2="{y0 + ph}" stroke="{INK}" stroke-width="2.5"/>')
    return _svg(W, H, ''.join(body))


def coord_grid(points, n=8, cell=30, fs=18):
    """a first-quadrant grid 0..n with labeled points {'A': (3, 5), ...}."""
    x0, y0 = 34, 10; S = n * cell
    body = []
    for i in range(n + 1):
        body.append(f'<line x1="{x0 + i * cell}" y1="{y0}" x2="{x0 + i * cell}" y2="{y0 + S}" stroke="#bbb"/>'
                    f'<line x1="{x0}" y1="{y0 + S - i * cell}" x2="{x0 + S}" y2="{y0 + S - i * cell}" stroke="#bbb"/>'
                    f'<text x="{x0 + i * cell}" y="{y0 + S + fs + 2}" font-size="{fs}" text-anchor="middle" data-fixed="1" {F}>{i}</text>'
                    f'<text x="{x0 - 8}" y="{y0 + S - i * cell + 6}" font-size="{fs}" text-anchor="end" data-fixed="1" {F}>{i}</text>')
    body.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 + S}" stroke="{INK}" stroke-width="2.5"/><line x1="{x0}" y1="{y0 + S}" x2="{x0 + S}" y2="{y0 + S}" stroke="{INK}" stroke-width="2.5"/>')
    for lab, (x, y) in points.items():
        cx, cy = x0 + x * cell, y0 + S - y * cell
        body.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="{ORANGE}"/><text x="{cx + 8}" y="{cy - 8}" font-size="{fs + 4}" font-weight="700" {F}>{lab}</text>')
    return _svg(x0 + S + 24, y0 + S + fs + 10, ''.join(body))
