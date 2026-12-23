"""Shared helpers for year batch yb02 (Grade 1, W11): compare number sentences, missing number problems,
the multiplication symbol, multiplication sentences, the 2 times-table, and the upgraded W11 place value and
2-digit add / subtract lessons. Not auto-loaded (leading underscore)."""
import svg
from lessons import BOX, SBOX

_F = 'font-family="Andika, sans-serif"'
YEL, RED, BLUE, GRN = "#f2c300", "#d62828", "#1f5fbf", "#3f9b3a"
BAR_A, BAR_B = "#d6ecd0", "#fde2a7"


def _w(s):
    """mark a picture students write into (the sheet gives it more room)."""
    return s if 'data-write' in s[:120] else s.replace('<svg ', '<svg data-write="1" ', 1)


def eq(text):
    """one big frame line: {B} = answer box, {S} = small box."""
    return f'<p class="frame">{text.replace("{B}", BOX).replace("{S}", SBOX)}</p>'


def eqs(*texts):
    return "".join(eq(t) for t in texts)


def calc(expr):
    """a bare calculation (option A grid cell: no answer box, the answer is written on the grid)."""
    return f'<p class="big">{expr} =</p>'


def picks(*words):
    return '<p class="choices">' + "".join(f'<span class="ch">{w}</span>' for w in words) + '</p>'


def W(q, a, slide, strand, when, calc=False):
    """one spaced warm-up box."""
    return dict(q=q, a=a, slide=slide, strand=strand, when=when, calc=calc)


# ---------------------------------------------------------------- bar models
def bars(rows, unit=9, h=50, fs=22, names=None, nw=0, blank=()):
    """Bar models one under another, all on one scale, so the longer bar shows the greater side.
    rows = [[part, part, ...], ...]; each part is a number (a segment that long, labeled) .
    names = a label on the left of each bar ("A", "13 + 5"); blank = {(row, part)} segments drawn without the number."""
    gap = 18
    lx = nw if names else 0
    body, y, Wmax = "", 4, 0
    for r, parts in enumerate(rows):
        x = lx + 4
        if names:
            body += f'<text x="{lx - 10}" y="{y + h / 2 + 8}" {_F} font-size="{fs}" font-weight="700" text-anchor="end">{names[r]}</text>'
        for i, p in enumerate(parts):
            w = p * unit
            fill = BAR_A if i % 2 == 0 else BAR_B
            body += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#222" stroke-width="2"/>'
            if (r, i) not in blank:
                body += f'<text x="{x + w / 2}" y="{y + h / 2 + fs * .36}" {_F} font-size="{fs}" text-anchor="middle">{p}</text>'
            x += w
        Wmax = max(Wmax, x)
        y += h + gap
    return svg._svg(Wmax + 6, y - gap + 6, body)


def bar_whole(parts, whole=None, unit=9, h=50, fs=22):
    """one bar of parts with a bracket and the whole above it (whole None = empty box to write in)."""
    x, body = 4, ""
    top = 50
    tot = sum(parts) * unit
    body += (f'<path d="M4,{top - 6} L4,{top - 18} L{4 + tot},{top - 18} L{4 + tot},{top - 6}" fill="none" stroke="#222" stroke-width="2"/>')
    if whole is None:
        body += f'<rect x="{4 + tot / 2 - 30}" y="2" width="60" height="30" rx="4" fill="white" stroke="#222" stroke-width="2"/>'
    else:
        body += f'<text x="{4 + tot / 2}" y="26" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{whole}</text>'
    for i, p in enumerate(parts):
        w = p * unit
        body += (f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="{BAR_A if i % 2 == 0 else BAR_B}" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x + w / 2}" y="{top + h / 2 + fs * .36}" {_F} font-size="{fs}" text-anchor="middle">{p}</text>')
        x += w
    s = svg._svg(tot + 10, top + h + 6, body)
    return _w(s) if whole is None else s


# ---------------------------------------------------------------- ten frames side by side (two sides of =)
def tf(n, cell=30, col=RED, add=0, col2=YEL, frames=None):
    """ten frames with n counters, one under another; the last `add` in col2 (another color: a second part)."""
    total = n + add
    nf = frames or max(1, (total + 9) // 10)
    fw, fh, gx = 5 * cell, 2 * cell, 12
    body = ""
    for f in range(nf):
        x0, y0 = 4, 4 + f * (fh + gx)
        for i in range(10):
            k = f * 10 + i
            x, y = x0 + (i % 5) * cell, y0 + (i // 5) * cell
            body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="#222" stroke-width="2"/>'
            if k < total:
                c = col2 if k >= n else col
                body += f'<circle cx="{x + cell / 2}" cy="{y + cell / 2}" r="{cell * .37}" fill="{c}" stroke="#222" stroke-width="1.4"/>'
    return svg._svg(8 + fw, 8 + nf * fh + (nf - 1) * gx, body)


def sides(left, right, mid="=", gap=26, fs=40):
    """two pictures with a big sign between them (the two sides of a number sentence)."""
    import re
    def dims(s):
        return float(re.search(r'width="([\d.]+)"', s).group(1)), float(re.search(r'height="([\d.]+)"', s).group(1))
    (w1, h1), (w2, h2) = dims(left), dims(right)
    H = max(h1, h2)
    mw = fs + 2 * gap
    def place(s, x, w, h):
        vb = re.search(r'viewBox="([^"]+)"', s).group(1)
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
        return f'<svg x="{x}" y="{(H - h) / 2}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
    body = place(left, 0, w1, h1) + f'<text x="{w1 + mw / 2}" y="{H / 2 + fs * .36}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{mid}</text>' + place(right, w1 + mw, w2, h2)
    return svg._svg(w1 + mw + w2, H, body)


# ---------------------------------------------------------------- equal groups
_POS = {
    1: [(.5, .5)], 2: [(.3, .5), (.7, .5)], 3: [(.29, .66), (.5, .3), (.71, .66)],
    4: [(.31, .31), (.69, .31), (.31, .69), (.69, .69)], 5: [(.27, .27), (.73, .27), (.5, .5), (.27, .73), (.73, .73)],
    6: [(.27, .25), (.73, .25), (.27, .5), (.73, .5), (.27, .75), (.73, .75)],
}


def plates(n, per, r=12, per_row=5, gap=16, color=BLUE, shape="plate", labels=False):
    """n equal groups (plates, or boxes for shape="box"), `per` counters each in a dice pattern.
    labels=True writes the running count (2, 4, 6 ...) under each group."""
    S = 4.6 * r + 14 if per <= 4 else 5 * r + 18
    lab = 30 if labels else 0
    body = ""
    for g in range(n):
        x0 = 4 + (g % per_row) * (S + gap)
        y0 = 4 + (g // per_row) * (S + gap + lab)
        if shape == "plate":
            body += f'<circle cx="{x0 + S / 2}" cy="{y0 + S / 2}" r="{S / 2}" fill="#fff8e1" stroke="#222" stroke-width="2"/>'
        else:
            body += f'<rect x="{x0}" y="{y0}" width="{S}" height="{S}" rx="10" fill="#fff8e1" stroke="#222" stroke-width="2"/>'
        for fx, fy in _POS[per]:
            body += f'<circle cx="{x0 + fx * S}" cy="{y0 + fy * S}" r="{r}" fill="{color}" stroke="#222" stroke-width="1.3"/>'
        if labels:
            body += f'<text x="{x0 + S / 2}" y="{y0 + S + 24}" {_F} font-size="21" font-weight="700" text-anchor="middle">{(g + 1) * per}</text>'
    cols = min(n, per_row); rows = (n + per_row - 1) // per_row
    return svg._svg(8 + cols * S + (cols - 1) * gap, 8 + rows * (S + lab) + (rows - 1) * gap, body)


def share_start(total, n, r=12, per_row=5, gap=16, color=BLUE, shape="plate", row=10):
    """the start of a sharing problem: `total` loose counters in rows of `row` on top, then `n` EMPTY plates (or boxes)
    below to share them onto, so the picture does not give the answer (picture audit G1: "already shared")."""
    per = max(1, -(-total // n))
    S = 4.6 * r + 14 if per <= 4 else 5 * r + 18
    cols = min(n, per_row); prow = (n + per_row - 1) // per_row
    Wp = cols * S + (cols - 1) * gap
    step = 2 * r + 8
    cw = min(row, total) * step - 8
    W = max(Wp, cw)
    body = ""
    x0c = 4 + (W - cw) / 2
    for i in range(total):
        body += (f'<circle cx="{x0c + r + (i % row) * step:.1f}" cy="{4 + r + (i // row) * step:.1f}" r="{r}" fill="{color}" '
                 f'stroke="#222" stroke-width="1.3"/>')
    top = 4 + (-(-total // row)) * step + 18
    x0p = 4 + (W - Wp) / 2
    for g in range(n):
        x, y = x0p + (g % per_row) * (S + gap), top + (g // per_row) * (S + gap)
        if shape == "plate":
            body += f'<circle cx="{x + S / 2:.1f}" cy="{y + S / 2:.1f}" r="{S / 2:.1f}" fill="#fff8e1" stroke="#222" stroke-width="2"/>'
        else:
            body += f'<rect x="{x:.1f}" y="{y:.1f}" width="{S:.1f}" height="{S:.1f}" rx="10" fill="#fff8e1" stroke="#222" stroke-width="2"/>'
    return svg._svg(8 + W, top + prow * S + (prow - 1) * gap + 4, body)


def array(rows, cols, r=13, gap=36, color=BLUE):
    """an array: `rows` rows across, `cols` columns down."""
    body = ""
    for i in range(rows):
        for j in range(cols):
            body += f'<circle cx="{6 + r + j * gap}" cy="{6 + r + i * gap}" r="{r}" fill="{color}" stroke="#222" stroke-width="1.4"/>'
    return svg._svg(12 + 2 * r + (cols - 1) * gap, 12 + 2 * r + (rows - 1) * gap, body)


def pairs_of(n, kind="sock", s=1.0, per_row=6):
    """n pairs of shoes (2 in each pair), each pair inside a dashed ring: equal groups of 2."""
    w, h, gap = 92 * s, 74 * s, 14 * s
    body = ""
    for g in range(n):
        x0 = 4 + (g % per_row) * (w + gap)
        y0 = 4 + (g // per_row) * (h + gap)
        body += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="{14 * s}" fill="none" stroke="#666" stroke-width="2" stroke-dasharray="6,4"/>'
        for k in range(2):
            cx = x0 + w * (0.3 + 0.4 * k)
            # a simple shoe: a rounded body with a toe
            body += (f'<path d="M{cx - 13 * s},{y0 + 16 * s} L{cx + 2 * s},{y0 + 16 * s} L{cx + 2 * s},{y0 + 38 * s} '
                     f'Q{cx + 16 * s},{y0 + 42 * s} {cx + 16 * s},{y0 + 54 * s} L{cx - 13 * s},{y0 + 54 * s} Z" '
                     f'fill="{RED if kind == "sock" else BLUE}" stroke="#222" stroke-width="1.8"/>')
    cols = min(n, per_row); rows = (n + per_row - 1) // per_row
    return svg._svg(8 + cols * w + (cols - 1) * gap, 8 + rows * h + (rows - 1) * gap, body)


def line2s(to=20, step=2, blanks=(), unit=26, hops=0, fs=19):
    """a number line 0..to in 1s, every `step` labeled; jumps = number of +step arcs drawn from 0;
    blanks = values whose label is an empty box to write in."""
    y = 74
    Wd = to * unit + 40
    X = lambda v: 20 + v * unit
    body = f'<line x1="8" y1="{y}" x2="{Wd - 8}" y2="{y}" stroke="#222" stroke-width="2.5"/>'
    for v in range(to + 1):
        big = v % step == 0
        body += f'<line x1="{X(v)}" y1="{y - (10 if big else 6)}" x2="{X(v)}" y2="{y + (10 if big else 6)}" stroke="#222" stroke-width="{2.4 if big else 1.4}"/>'
        if big:
            if v in blanks:
                body += f'<rect x="{X(v) - 18}" y="{y + 14}" width="36" height="30" rx="4" fill="white" stroke="#222" stroke-width="1.8"/>'
            else:
                body += f'<text x="{X(v)}" y="{y + 36}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>'
    for i in range(hops):
        x1, x2 = X(i * step), X((i + 1) * step)
        body += (f'<path d="M{x1},{y - 6} Q{(x1 + x2) / 2},{y - 46} {x2},{y - 6}" fill="none" stroke="{RED}" stroke-width="2.5"/>'
                 f'<polygon points="{x2},{y - 5} {x2 - 8},{y - 14} {x2 + 1},{y - 15}" fill="{RED}"/>')
    s = svg._svg(Wd, y + 50, body)
    return _w(s) if blanks else s


def guides(L, key, notes):
    """attach one _gd note to each problem of a section."""
    assert len(notes) == len(L[key]), (key, len(notes), len(L[key]))
    for p, g in zip(L[key], notes):
        p["guide"] = g


def say(name, text, fs=24, w=None):
    """a big speech box: the name in bold, then the words; '|' starts a new line."""
    lines = [name + ":"] + text.split("|")
    w = w or int(max(len(l) for l in lines) * fs * 0.52 + 36)
    h = 18 + len(lines) * (fs + 10)
    body = f'<rect x="3" y="3" width="{w}" height="{h}" rx="14" fill="white" stroke="#222" stroke-width="2.4"/>'
    for i, ln in enumerate(lines):
        body += (f'<text x="18" y="{14 + (i + 1) * (fs + 10) - 6}" {_F} font-size="{fs}"'
                 f'{" font-weight=\"700\"" if i == 0 else ""}>{ln}</text>')
    return svg._svg(w + 6, h + 6, body)


DRAW = '<div class="drawbox"></div>'


def groups_frames(total=None):
    """There are ___ equal groups of ___.  /  ___ × ___ = ___"""
    t = "{B}" if total is None else str(total)
    return eq("There are {B} equal groups of {B}.") + eq(f"{{B}} × {{B}} = {t}")


def up(p, intro, tools=None, steps=None, point=None, say=None):
    """Upgrade an old problem note in place: put the student line (intro), the tools and, if given, the steps first;
    optionally replace the Teaching point and Teacher words lines (to say WHY, not only HOW)."""
    import re
    from lessons import _gd
    g = p.get("guide", "")
    if point:
        g = re.sub(r'<h4>Teaching point</h4><p>.*?</p>', lambda m: f'<h4>Teaching point</h4><p>{point}</p>', g, count=1)
    if say:
        if '<h4>Teacher words</h4>' in g:
            g = re.sub(r'<h4>Teacher words</h4><p>.*?</p>', lambda m: f'<h4>Teacher words</h4><p>{say}</p>', g, count=1)
        else:
            g = g.replace('<h4>ELL access</h4>', f'<h4>Teacher words</h4><p>{say}</p><h4>ELL access</h4>', 1)
    if steps and '<h4>How to do it</h4>' in g:
        steps = None                                   # keep the old steps (You Do already has them)
    p["guide"] = _gd(intro=intro, tools=tools, steps=steps) + g


def upall(L, spec):
    """spec = {section: [dict(intro=..., tools=..., steps=..., point=..., say=...), ...]} in problem order."""
    for sec, items in spec.items():
        assert len(items) == len(L[sec]), (L["id"], sec, len(items), len(L[sec]))
        for p, k in zip(L[sec], items):
            up(p, **k)


def pad_right(s, px=30):
    """widen a picture on the right (keeps a left-side sign from pushing the picture off center)."""
    import re
    w = float(re.search(r'width="([\d.]+)"', s).group(1))
    vb = re.search(r'viewBox="([^"]+)"', s).group(1).split()
    vb[2] = str(float(vb[2]) + px)
    s = re.sub(r'viewBox="[^"]+"', f'viewBox="{" ".join(vb)}"', s, count=1)
    return re.sub(r'width="[\d.]+"', f'width="{w + px}"', s, count=1)
