"""Helpers for year batch yb26 (K and G1, W09: tens to 100, related facts, arrays, add across a 10, bonds to 100,
the 5 and 10 times-tables). Not auto-loaded as a lesson (name starts with _)."""
import svg
from lessons import BOX, SBOX, _gd
from defs._yb09 import add_intros, add_tools  # noqa: F401
from defs._yb22 import tf_rows, mc, calc, warm_text, warm_guide  # noqa: F401

INK = "#222"
F = 'font-family="Andika, sans-serif"'
RED, BLUE, YEL, GRN = "#e04848", "#2f6fd1", "#f2c300", "#3aa655"


def finish(L, student_intro, warm4, rotate, tier2, intros, tools=None):
    """New-design upgrade: spaced 4-box warm-up, student line, an Introduce line and a Tools row on every problem."""
    L["warm4"] = warm4
    L["student_intro"] = student_intro
    warm_text(L, rotate)
    L["warm_guide"] = warm_guide(tier2)
    add_intros(L, **intros)
    for kind, t in (tools or {}).items():
        add_tools(L, kind, t)


def W(q, a, slide, strand, when, calc=False):
    return dict(q=q, a=a, slide=slide, strand=strand, when=when, calc=calc)


def big(t):
    return f'<p class="big">{t}</p>'


def frame(t):
    return f'<p class="frame">{t}</p>'


def frames(*ts):
    return "".join(frame(t.replace("{B}", BOX).replace("{S}", SBOX)) for t in ts)


# ---------------------------------------------------------------- pictures
def _txt(x, y, s, fs=24, col=INK, w="400"):
    return f'<text x="{x}" y="{y}" {F} font-size="{fs}" font-weight="{w}" fill="{col}" text-anchor="middle">{s}</text>'


def arr(rows, cols, r=13, gap=36, color=RED, lines=None, ring=None):
    """counter array. lines 'rows'/'cols' draws a line through each row/column; ring 'rows'/'cols' loops each one."""
    body = ""
    W_, H_ = 16 + 2 * r + (cols - 1) * gap, 16 + 2 * r + (rows - 1) * gap
    if ring == "rows":
        for i in range(rows):
            y = 8 + r + i * gap
            body += f'<rect x="3" y="{y-r-4}" width="{W_-6}" height="{2*r+8}" rx="{r+4}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>'
    if ring == "cols":
        for j in range(cols):
            x = 8 + r + j * gap
            body += f'<rect x="{x-r-4}" y="3" width="{2*r+8}" height="{H_-6}" rx="{r+4}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>'
    for i in range(rows):
        for j in range(cols):
            body += f'<circle cx="{8+r+j*gap}" cy="{8+r+i*gap}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="1.4"/>'
    if lines == "rows":
        for i in range(rows):
            y = 8 + r + i * gap
            body += f'<line x1="2" y1="{y}" x2="{W_-2}" y2="{y}" stroke="{INK}" stroke-width="2.4"/>'
    if lines == "cols":
        for j in range(cols):
            x = 8 + r + j * gap
            body += f'<line x1="{x}" y1="2" x2="{x}" y2="{H_-2}" stroke="{INK}" stroke-width="2.4"/>'
    return svg._svg(W_, H_, body)


def _obj(kind, cx, cy, s):
    """small plain objects for arrays: apple, cake, star, egg, sweet, flower."""
    if kind == "apple":
        return (f'<circle cx="{cx}" cy="{cy+2}" r="{s*0.42}" fill="{RED}" stroke="{INK}" stroke-width="1.4"/>'
                f'<line x1="{cx}" y1="{cy-s*0.38}" x2="{cx+3}" y2="{cy-s*0.55}" stroke="#6b3e12" stroke-width="2.4"/>'
                f'<ellipse cx="{cx+s*0.16}" cy="{cy-s*0.42}" rx="{s*0.13}" ry="{s*0.07}" fill="{GRN}"/>')
    if kind == "star":
        import math
        pts = []
        for k in range(10):
            rr = s * 0.48 if k % 2 == 0 else s * 0.2
            a = -math.pi / 2 + k * math.pi / 5
            pts.append(f"{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}")
        return f'<polygon points="{" ".join(pts)}" fill="{YEL}" stroke="{INK}" stroke-width="1.4"/>'
    if kind == "egg":
        return f'<ellipse cx="{cx}" cy="{cy}" rx="{s*0.32}" ry="{s*0.42}" fill="#fff6e0" stroke="{INK}" stroke-width="1.6"/>'
    if kind == "cake":
        return (f'<rect x="{cx-s*0.4}" y="{cy-s*0.12}" width="{s*0.8}" height="{s*0.5}" rx="3" fill="#f6c1bd" stroke="{INK}" stroke-width="1.4"/>'
                f'<path d="M{cx-s*0.42},{cy-s*0.1} Q{cx},{cy-s*0.62} {cx+s*0.42},{cy-s*0.1} Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
                f'<circle cx="{cx}" cy="{cy-s*0.4}" r="{s*0.08}" fill="{RED}"/>')
    if kind == "flower":
        out = "".join(f'<circle cx="{cx+s*0.22*dx}" cy="{cy+s*0.22*dy}" r="{s*0.16}" fill="#f7a8d0" stroke="{INK}" stroke-width="1"/>'
                      for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        return out + f'<circle cx="{cx}" cy="{cy}" r="{s*0.13}" fill="{YEL}" stroke="{INK}" stroke-width="1"/>'
    # sweet
    return (f'<polygon points="{cx-s*0.5},{cy-s*0.2} {cx-s*0.28},{cy} {cx-s*0.5},{cy+s*0.2}" fill="{BLUE}" stroke="{INK}" stroke-width="1.2"/>'
            f'<polygon points="{cx+s*0.5},{cy-s*0.2} {cx+s*0.28},{cy} {cx+s*0.5},{cy+s*0.2}" fill="{BLUE}" stroke="{INK}" stroke-width="1.2"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{s*0.3}" ry="{s*0.22}" fill="{BLUE}" stroke="{INK}" stroke-width="1.4"/>')


def objarr(rows, cols, kind="apple", s=40, gap=12):
    body = "".join(_obj(kind, 6 + s / 2 + j * (s + gap), 6 + s / 2 + i * (s + gap), s) for i in range(rows) for j in range(cols))
    return svg._svg(12 + cols * s + (cols - 1) * gap, 12 + rows * s + (rows - 1) * gap, body)


def blankbox(w=300, h=150, label=""):
    """an empty box to draw in."""
    body = f'<rect x="3" y="3" width="{w}" height="{h}" rx="8" fill="white" stroke="{INK}" stroke-width="2"/>'
    if label: body += _txt(w / 2 + 3, 26, label, 18, "#666")
    return svg._svg(w + 6, h + 6, body).replace('<svg ', '<svg data-write="1" ', 1)


def scatter(n, r=13, color=RED, w=300, h=130, seed=3):
    import random
    rnd = random.Random(seed)
    pts = []
    while len(pts) < n:
        x, y = rnd.uniform(r + 6, w - r - 6), rnd.uniform(r + 6, h - r - 6)
        if all((x - a) ** 2 + (y - b) ** 2 > (2.4 * r) ** 2 for a, b in pts): pts.append((x, y))
    body = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="1.4"/>' for x, y in pts)
    return svg._svg(w, h, body)


def bar2(whole, a, b, unit=11, h=52, fs=24, top_whole=True):
    """a bar model: the whole bar on top (or below), the two parts under it. None = an empty box to write in."""
    tot = (whole if isinstance(whole, int) else (a or 0) + (b or 0))
    W_ = max(240, tot * unit)
    wa = W_ * ((a if a is not None else tot - (b or 0)) / tot)
    body = ""
    def cell(x, y, w, v, col):
        s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
        if v is None:
            s += f'<rect x="{x+w/2-26}" y="{y+7}" width="52" height="{h-14}" fill="white" stroke="{INK}" stroke-width="1.8"/>'
        else:
            s += _txt(x + w / 2, y + h / 2 + fs * 0.36, v, fs)
        return s
    y1, y2 = (4, 4 + h) if top_whole else (4 + h, 4)
    body += cell(4, y1, W_, whole, "#fbe3a6")
    body += cell(4, y2, wa, a, "#cfe2f6") + cell(4 + wa, y2, W_ - wa, b, "#f6c1bd")
    out = svg._svg(W_ + 8, 2 * h + 8, body)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if None in (whole, a, b) else out


def tens_bar(values, cell=56, h=52, fs=24):
    """a number track of boxes; None = blank."""
    body = ""
    for i, v in enumerate(values):
        x = 4 + i * cell
        body += f'<rect x="{x}" y="4" width="{cell}" height="{h}" fill="white" stroke="{INK}" stroke-width="2"/>'
        if v is not None: body += _txt(x + cell / 2, 4 + h / 2 + fs * 0.36, v, fs)
    out = svg._svg(8 + len(values) * cell, h + 8, body)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if None in values else out


def nline(step, n, blanks=(), unit=58, arcs=True, fs=22):
    """number line 0, step, 2*step ... with jumps; blanks = indexes shown as boxes."""
    L_, y = 24, 80
    body = f'<line x1="{L_-10}" y1="{y}" x2="{L_+n*unit+10}" y2="{y}" stroke="{INK}" stroke-width="2.4"/>'
    for i in range(n + 1):
        x = L_ + i * unit
        body += f'<line x1="{x}" y1="{y-10}" x2="{x}" y2="{y+10}" stroke="{INK}" stroke-width="2.2"/>'
        if i in blanks:
            body += f'<rect x="{x-22}" y="{y+16}" width="44" height="36" fill="white" stroke="{INK}" stroke-width="2"/>'
        else:
            body += _txt(x, y + 40, i * step, fs)
        if arcs and i < n:
            x2 = x + unit
            body += (f'<path d="M{x+3},{y-6} Q{x+unit/2},{y-56} {x2-3},{y-6}" fill="none" stroke="#1b8a8a" stroke-width="2.4"/>'
                     + _txt(x + unit / 2, y - 36, f"+{step}", 15, "#1b8a8a"))
    out = svg._svg(L_ + n * unit + 24, y + 58, body)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if blanks else out


def hands(n, s=34):
    """n hands of 5 fingers (simple mitten outlines) in a row: counting in 5s."""
    body = ""
    for i in range(n):
        x = 6 + i * (s * 2.1)
        body += f'<rect x="{x}" y="{s*1.1}" width="{s*1.7}" height="{s*1.2}" rx="{s*0.4}" fill="#f3cfa4" stroke="{INK}" stroke-width="1.6"/>'
        for k in range(4):
            fx = x + s * 0.1 + k * s * 0.4
            body += f'<rect x="{fx}" y="{s*0.15}" width="{s*0.32}" height="{s*1.2}" rx="{s*0.16}" fill="#f3cfa4" stroke="{INK}" stroke-width="1.6"/>'
        body += f'<rect x="{x+s*1.55}" y="{s*0.9}" width="{s*0.55}" height="{s*0.3}" rx="{s*0.15}" fill="#f3cfa4" stroke="{INK}" stroke-width="1.6" transform="rotate(-35 {x+s*1.6} {s*1.05})"/>'
    return svg._svg(int(12 + n * s * 2.1), int(s * 2.45), body)


def coins_row(n, val, r=30, gap=12):
    """n plain gray coins, each labelled e.g. '5 dh' (K to G2: whole dirhams)."""
    body = "".join(f'<circle cx="{6+r+i*(2*r+gap)}" cy="{6+r}" r="{r}" fill="#d9d9d9" stroke="{INK}" stroke-width="2"/>'
                   + _txt(6 + r + i * (2 * r + gap), 6 + r + 7, f"{val} dh", 19, INK, "700") for i in range(n))
    return svg._svg(12 + n * 2 * r + (n - 1) * gap, 12 + 2 * r, body)


def vtab(heads, rows, cw=150, rh=50, fs=22, hh=None):
    """a simple table; rows = lists of cell texts, None = a cell to write in (white, empty)."""
    hh = hh or rh
    nc = len(heads)
    body = ""
    for c, t in enumerate(heads):
        body += f'<rect x="{4+c*cw}" y="4" width="{cw}" height="{hh}" fill="#fbe3a6" stroke="{INK}" stroke-width="2"/>' + _txt(4 + c * cw + cw / 2, 4 + hh / 2 + 7, t, 19, INK, "700")
    for r_, row in enumerate(rows):
        y = 4 + hh + r_ * rh
        for c, t in enumerate(row):
            body += f'<rect x="{4+c*cw}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2"/>'
            if t is not None: body += _txt(4 + c * cw + cw / 2, y + rh / 2 + fs * 0.36, t, fs)
    out = svg._svg(8 + nc * cw, 8 + hh + len(rows) * rh, body)
    return out.replace('<svg ', '<svg data-write="1" ', 1)


def nowrite(s):
    """a picture with white cells that are NOT for writing (empty ten-frame cells, given labels): off-white, so the
    sheet does not size it up as a write-in picture."""
    import re
    return re.sub(r'fill="(?:white|#fff|#ffffff)"', 'fill="#fffffe"', s)


def colsum(top, bot, op="+", heads="TO", cw=64, rh=64, fs=42):
    """A column (vertical) + or − to write in (test format): the given digits sit in off-white squares, only the
    answer row is write-in, so the sheet sizes it as one problem (not a number track)."""
    import re
    from defs._yb20 import vcol
    s = vcol(str(top), str(bot), op, heads=heads, cw=cw, rh=rh, fs=fs)
    n = 2 * max(len(heads or ""), len(str(top)), len(str(bot)))
    k = [0]
    def sub(m):
        k[0] += 1
        return m.group(0).replace('fill="white"', 'fill="#fffffe"') if k[0] <= n else m.group(0)
    return re.sub(r'<rect\b[^>]*fill="white"[^>]*>', sub, s)


def ones2(a, b, s=26, gap=4):
    """a red cubes + b green cubes in a row, with a plus sign (ones beside the tens picture)."""
    body = "".join(f'<rect x="{4+i*(s+gap)}" y="4" width="{s}" height="{s}" fill="{RED}" stroke="{INK}" stroke-width="1.4"/>' for i in range(a))
    x0 = 4 + a * (s + gap) + 30
    body += _txt(x0 - 15, 4 + s / 2 + 11, "+", 30, INK, "700")
    body += "".join(f'<rect x="{x0+i*(s+gap)}" y="4" width="{s}" height="{s}" fill="#8fd18a" stroke="{INK}" stroke-width="1.4"/>' for i in range(b))
    return svg._svg(x0 + b * (s + gap) + 4, s + 8, body)
