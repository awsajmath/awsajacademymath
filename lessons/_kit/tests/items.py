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


def strip_keys(html):
    return CHO_RE.sub('', KEY_RE.sub('', html or ''))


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
    """a number line lo..hi with a check off every `step` (and every `minor`), labels at `labels` (default: the ends),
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
