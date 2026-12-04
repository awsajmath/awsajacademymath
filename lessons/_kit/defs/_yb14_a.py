"""Shared drawings for batch yb14 (builder a): Kindergarten "Subtraction - find a part" (WRM Y1 Aut B2 Step 12)
and "Sort objects" (WRM Y1 Aut B1 Step 1). Not a lesson (name starts with _).
Big, simple, uncluttered pictures for SPED/ELL Kindergarten students."""
import random
import re
import svg
from defs import _pk_b1  # noqa: F401  (registers the extra picture kinds: buttons, socks, shirts, leaves)
from defs._pk_a import pkpic
from defs._k_addition import RED, YEL, GRN, BLU, K

_F = 'font-family="Andika, sans-serif"'
INK = "#222"
MINUS = "−"
SKY = "#2f9be0"
PNK, PUR, ORG = "#e85d9a", "#7b4bb7", "#f28c28"


def W(s):
    """mark a picture students write into."""
    return s if 'data-write' in s[:160] else s.replace('<svg ', '<svg data-write="1" ', 1)


def _size(s):
    return float(re.search(r'width="([\d.]+)"', s).group(1)), float(re.search(r'height="([\d.]+)"', s).group(1))


def _place(s, x, y):
    w, h = _size(s)
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
    return f'<svg x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'


def side(*svgs, gap=30):
    sz = [_size(s) for s in svgs]
    H = max(h for _, h in sz)
    body, x = "", 0
    for s, (w, h) in zip(svgs, sz):
        body += _place(s, x, (H - h) / 2)
        x += w + gap
    return svg._svg(round(x - gap), round(H), body)


def stack(*svgs, gap=16):
    sz = [_size(s) for s in svgs]
    Wd = max(w for w, _ in sz)
    body, y = "", 0
    for s, (w, h) in zip(svgs, sz):
        body += _place(s, (Wd - w) / 2, y)
        y += h + gap
    return svg._svg(round(Wd), round(y - gap), body)


# ---------------------------------------------------------------- pictures
def xobj(kind, cx, cy, s=44, col=None):
    """one picture centered at (cx, cy), about s wide: flat shapes, cubes, fish tanks, children with hats,
    ice creams, then every _pk_a / _k_addition picture kind."""
    h = s / 2
    st = f'stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"'
    if kind == "circle":
        return f'<circle cx="{cx}" cy="{cy}" r="{h*0.85}" fill="{col or SKY}" {st}/>'
    if kind == "tri":
        return f'<polygon points="{cx},{cy-h*0.85} {cx+h*0.92},{cy+h*0.75} {cx-h*0.92},{cy+h*0.75}" fill="{col or SKY}" {st}/>'
    if kind == "square":
        return f'<rect x="{cx-h*0.75}" y="{cy-h*0.75}" width="{h*1.5}" height="{h*1.5}" fill="{col or SKY}" {st}/>'
    if kind == "rect":
        return f'<rect x="{cx-h*0.45}" y="{cy-h*0.9}" width="{h*0.9}" height="{h*1.8}" fill="{col or SKY}" {st}/>'
    if kind == "cube":
        c = col or RED
        d = h * 0.32
        x0, y0, a = cx - h * 0.72, cy - h * 0.5, h * 1.2
        return (f'<polygon points="{x0},{y0} {x0+d},{y0-d} {x0+a+d},{y0-d} {x0+a},{y0}" fill="{c}" {st} opacity="0.75"/>'
                f'<polygon points="{x0+a},{y0} {x0+a+d},{y0-d} {x0+a+d},{y0+a-d} {x0+a},{y0+a}" fill="{c}" {st} opacity="0.85"/>'
                f'<rect x="{x0}" y="{y0}" width="{a}" height="{a}" fill="{c}" {st}/>'
                f'<circle cx="{x0+a/2}" cy="{y0+a/2}" r="{a*0.16}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    if kind in ("tank", "tankfish"):
        body = (f'<rect x="{cx-h*0.95}" y="{cy-h*0.7}" width="{h*1.9}" height="{h*1.4}" rx="{h*0.08}" fill="#e8f6ff" {st}/>'
                f'<rect x="{cx-h*0.95}" y="{cy-h*0.4}" width="{h*1.9}" height="{h*1.1}" fill="#a9dcf7"/>'
                f'<rect x="{cx-h*0.95}" y="{cy-h*0.7}" width="{h*1.9}" height="{h*1.4}" rx="{h*0.08}" fill="none" {st}/>'
                f'<rect x="{cx-h*0.95}" y="{cy+h*0.5}" width="{h*1.9}" height="{h*0.2}" fill="#d9b779"/>')
        if kind == "tankfish":
            body += pkpic("fish", cx - h * 0.3, cy - h * 0.05, h * 0.8, ORG) + pkpic("fish", cx + h * 0.4, cy + h * 0.25, h * 0.7, ORG)
        return body
    if kind in ("kid", "kidhat"):
        body = pkpic("child", cx, cy + h * 0.15, s * 0.85, col or BLU)
        if kind == "kidhat":
            body += (f'<polygon points="{cx-h*0.36},{cy-h*0.42} {cx+h*0.36},{cy-h*0.42} {cx},{cy-h*0.9}" fill="{YEL}" {st}/>'   # hat lower:
                     f'<circle cx="{cx}" cy="{cy-h*0.92}" r="{h*0.08}" fill="{RED}" {st}/>')     # the bobble was cut
        return body
    if kind in ("ice", "icesp"):
        body = (f'<polygon points="{cx-h*0.42},{cy-h*0.1} {cx+h*0.42},{cy-h*0.1} {cx},{cy+h*0.95}" fill="#e3b36b" {st}/>'
                f'<circle cx="{cx}" cy="{cy-h*0.4}" r="{h*0.48}" fill="{col or "#fbe7c6"}" {st}/>')
        if kind == "icesp":
            for i, (dx, dy) in enumerate(((-0.25, -0.55), (0.15, -0.65), (0.25, -0.3), (-0.1, -0.3), (0.0, -0.75), (-0.3, -0.25))):
                c = (RED, BLU, GRN, PNK, PUR, ORG)[i]
                body += (f'<line x1="{cx+dx*h:.1f}" y1="{cy+dy*h:.1f}" x2="{cx+dx*h+h*0.12:.1f}" y2="{cy+dy*h+h*0.06:.1f}" '
                         f'stroke="{c}" stroke-width="{max(2.2, h*0.08):.1f}" stroke-linecap="round"/>')
        return body
    return pkpic(kind, cx, cy, s, col)


def it(t):
    """normalize an item: kind | (kind, color) | (kind, color, scale)."""
    if isinstance(t, str):
        return t, None, 1.0
    return t[0], t[1] if len(t) > 1 else None, t[2] if len(t) > 2 else 1.0


def prow(items, s=52, gap=12, bottom=False):
    """pictures in one row; items may carry a scale (big and small stand on one line when bottom=True)."""
    body, x = "", 4
    H = s * max(it(t)[2] for t in items)
    for t in items:
        k, c, f = it(t)
        w = s * f
        cy = 4 + (H - w / 2 if bottom else H / 2)
        body += xobj(k, x + w / 2, cy, w, c)
        x += w + gap
    return svg._svg(round(x - gap + 4), round(H + 8), body)


def clusters(groups, s=54, gap=60, per=3, seed=4):
    """groups of the same things, each in its own loose cluster with space between (to circle each group)."""
    rnd = random.Random(seed)
    body, x = "", 6
    rows_ = max((len(g) + per - 1) // per for g in groups)
    H = rows_ * (s + 8) + 12
    for g in groups:
        n = len(g)
        cols_ = min(per, n)
        for i, t in enumerate(g):
            k, c, f = it(t)
            r_, c_ = divmod(i, per)
            inrow = min(per, n - r_ * per)
            cx = x + s / 2 + (c_ + (cols_ - inrow) / 2) * (s + 6) + rnd.uniform(-3, 3)
            cy = 6 + s / 2 + r_ * (s + 8) + (H - 12 - ((n + per - 1) // per) * (s + 8)) / 2 + rnd.uniform(-3, 3)
            body += xobj(k, cx, cy, s * f, c)
        x += cols_ * (s + 6) + gap
    return W(svg._svg(round(x - gap + 6), round(H), body))


def mat(items, cols_=4, cell=60, s=48, seed=3):
    """a mixed group of things to sort, in a loose grid on a mat."""
    rnd = random.Random(seed)
    rows_ = (len(items) + cols_ - 1) // cols_
    body = (f'<rect x="3" y="3" width="{cols_*cell+18}" height="{rows_*cell+18}" rx="16" fill="#fbf7ee" '
            f'stroke="#8a7a5a" stroke-width="2.5"/>')
    for i, t in enumerate(items):
        k, c, f = it(t)
        r_, c_ = divmod(i, cols_)
        body += xobj(k, 12 + c_ * cell + cell / 2 + rnd.uniform(-4, 4), 12 + r_ * cell + cell / 2 + rnd.uniform(-4, 4), s * f, c)
    return svg._svg(cols_ * cell + 24, rows_ * cell + 24, body)


def hoops(groups, labels=None, w=220, h=160, gap=24, s=44, per=3, write=False):
    """sorting hoops with things in them: groups = lists of items (kind | (kind, color[, scale])).
    labels: words over the hoops (None = no words, the rule stays hidden)."""
    body = ""
    top = 32 if labels else 6
    for n, g in enumerate(groups):
        cx, cy = 6 + w / 2 + n * (w + gap), top + h / 2
        body += f'<ellipse cx="{cx}" cy="{cy}" rx="{w/2-2}" ry="{h/2-2}" fill="white" stroke="{INK}" stroke-width="3"/>'
        if labels and labels[n]:
            body += f'<text x="{cx}" y="24" {_F} font-size="23" font-weight="700" text-anchor="middle">{labels[n]}</text>'
        rows_ = max(1, (len(g) + per - 1) // per)
        cs = s + 10
        for i, t in enumerate(g):
            k, c, f = it(t)
            r_, c_ = divmod(i, per)
            inrow = min(per, len(g) - r_ * per)
            body += xobj(k, cx - (inrow - 1) * cs / 2 + c_ * cs, cy - (rows_ - 1) * cs / 2 + r_ * cs, s * f, c)
    out = svg._svg(round(12 + len(groups) * w + (len(groups) - 1) * gap), round(top + h + 6), body)
    return W(out) if write else out


def boxes(labels, w=210, h=150, gap=24, s=46):
    """empty sorting boxes to draw in, each with a picture label (an item) or a word on top."""
    body = ""
    for n, lab in enumerate(labels):
        x = 6 + n * (w + gap)
        body += f'<rect x="{x}" y="60" width="{w}" height="{h}" rx="14" fill="white" stroke="{ORG}" stroke-width="3.4"/>'
        if isinstance(lab, str) and lab.startswith("txt:"):
            body += f'<text x="{x+w/2}" y="44" {_F} font-size="26" font-weight="700" text-anchor="middle">{lab[4:]}</text>'
        else:
            k, c, f = it(lab)
            body += xobj(k, x + w / 2, 30, s * f, c)
    return W(svg._svg(round(12 + len(labels) * w + (len(labels) - 1) * gap), round(60 + h + 6), body))


RULE_ICON = {
    "color": [("circle", RED, 0.55), ("circle", YEL, 0.55), ("circle", SKY, 0.55)],
    "shape": [("circle", "white", 0.55), ("tri", "white", 0.6), ("square", "white", 0.55)],
    "size": [("ball", RED, 0.85), ("ball", RED, 0.45)],
    "kind": [("apple", None, 0.6), ("car", BLU, 0.7)],
    "holes": [("btn_round2", GRN, 0.7), ("btn_round4", GRN, 0.7)],
}


def rules(names, s=60, cw=180, ch=130, gap=26, vertical=False, icon_map=None):
    """rule cards to circle: each card has small pictures and the word (color, shape, size, kind, holes).
    vertical=True puts the cards in a column (to sit beside wide hoops). icon_map (picture fixes, 4 Dec): {name: pictures}
    to show on a card instead of the usual ones (e.g. fruit kinds when the things sorted are fruit)."""
    if vertical:
        return stack(*[rules([nm], s=s, cw=cw, ch=ch, icon_map=icon_map) for nm in names], gap=gap * 0.6)
    body = ""
    for n, nm in enumerate(names):
        x = 6 + n * (cw + gap)
        body += f'<rect x="{x}" y="4" width="{cw}" height="{ch}" rx="16" fill="#f4f8ff" stroke="#5b7fb5" stroke-width="2.6"/>'
        icons = (icon_map or {}).get(nm) or RULE_ICON[nm]
        tot = sum(s * f for _, _, f in icons) + 8 * (len(icons) - 1)
        px = x + (cw - tot) / 2
        base = 4 + 18 + s * 0.85
        for k, c, f in icons:
            w = s * f
            cy = base - w / 2 if nm == "size" else 4 + 18 + s * 0.45
            body += xobj(k, px + w / 2, cy, w, c)
            px += w + 8
        body += f'<text x="{x+cw/2}" y="{4+ch-16}" {_F} font-size="30" font-weight="700" text-anchor="middle">{nm}</text>'
    return W(svg._svg(round(12 + len(names) * cw + (len(names) - 1) * gap), ch + 8, body))


# ---------------------------------------------------------------- subtraction (part-whole)
def sent_labels(w, a, b, fs=56):
    """a subtraction sentence with "whole", "part", "part" written under its numbers (Learn picture)."""
    cw = fs * 0.62
    toks = [(str(w), "whole", "#b07a00"), (MINUS, None, None), (str(a), "part", BLU), ("=", None, None), (str(b), "part", BLU)]
    body, x = "", 8
    for t, lab, c in toks:
        tw = cw * len(t) + 26
        body += f'<text x="{x+tw/2}" y="{fs+4}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>'
        if lab:
            body += f'<text x="{x+tw/2}" y="{fs+40}" {_F} font-size="24" font-weight="700" fill="{c}" text-anchor="middle">{lab}</text>'
        x += tw
    return svg._svg(round(x + 8), fs + 50, body)


def pw_lab(whole, parts, r=46, fs=40):
    """part-whole model with the words "whole" and "part" beside the circles. None = empty circle."""
    gap = 40
    Wd = 4 * r + gap + 8 + 140
    ox = 70
    wx, wy, py = ox + 2 * r + gap / 2 + 4, 4 + r, 4 + r + 2.6 * r
    xs = [ox + 4 + r, ox + 4 + 3 * r + gap]
    body = "".join(f'<line x1="{wx}" y1="{wy}" x2="{x}" y2="{py}" stroke="{INK}" stroke-width="2.5"/>' for x in xs)

    def circ(cx, cy, v, fill):
        t = f'<text x="{cx}" y="{cy+fs*0.36}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>' if v is not None else ""
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>' + t
    body += circ(wx, wy, whole, "#fff8e1") + "".join(circ(x, py, v, "white") for x, v in zip(xs, parts))
    body += f'<text x="{wx+r+12}" y="{wy+9}" {_F} font-size="24" font-weight="700" fill="#b07a00">whole</text>'
    body += f'<text x="{xs[0]-r-8}" y="{py+9}" {_F} font-size="24" font-weight="700" fill="{BLU}" text-anchor="end">part</text>'
    body += f'<text x="{xs[1]+r+8}" y="{py+9}" {_F} font-size="24" font-weight="700" fill="{BLU}">part</text>'
    return W(svg._svg(round(Wd), round(py + r + 6), body))


def pw_small(whole, parts, r=34, fs=30, gap=18):
    """a compact part-whole model (whole on top). None = empty circle to write in."""
    Wd = 4 * r + gap + 8
    wx, wy, py = Wd / 2, 4 + r, 4 + r + 2.3 * r
    xs = [4 + r, 4 + 3 * r + gap]
    body = "".join(f'<line x1="{wx}" y1="{wy}" x2="{x}" y2="{py}" stroke="{INK}" stroke-width="2.5"/>' for x in xs)

    def circ(cx, cy, v, fill):
        t = f'<text x="{cx}" y="{cy+fs*0.36}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>' if v is not None else ""
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>' + t
    body += circ(wx, wy, whole, "#fff8e1") + "".join(circ(x, py, v, "white") for x, v in zip(xs, parts))
    return W(svg._svg(round(Wd), round(py + r + 4), body))


def pgrid(items, per=3, s=60, gap=14):
    """pictures in rows of `per` (squarer than one long row, so they print bigger)."""
    rows_ = [items[i:i + per] for i in range(0, len(items), per)]
    return stack(*[prow(r, s=s, gap=gap) for r in rows_], gap=gap)


def vtower(a, b, s=44, c1=RED, c2=GRN):
    """a cube tower standing up: a cubes of c1 at the bottom, b cubes of c2 on top."""
    n = a + b
    body = "".join(f'<rect x="4" y="{4+i*s}" width="{s}" height="{s}" fill="{c2 if i < b else c1}" stroke="{INK}" stroke-width="2"/>'
                   for i in range(n))
    return svg._svg(s + 8, n * s + 8, body)


def blank_sub(fs=46, bw=78, bh=62, write=True):
    """[ ] − [ ] = [ ] drawn as one picture (stays on one line in a narrow box)."""
    body, x = "", 4
    for t in ("B", MINUS, "B", "=", "B"):
        if t == "B":
            body += f'<rect x="{x}" y="4" width="{bw}" height="{bh}" rx="6" fill="white" stroke="{INK}" stroke-width="2.6"/>'
            x += bw + 10
        else:
            body += f'<text x="{x+16}" y="{4+bh/2+fs*0.36}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>'
            x += 42
    out = svg._svg(round(x - 6), bh + 8, body)
    return W(out) if write else out


def hoops_count(groups, labels=None, w=210, h=150, s=42, per=3):
    """sorting hoops with a box under each hoop to write how many."""
    hp = hoops(groups, labels=labels, w=w, h=h, s=s, per=per)
    HW, HH = _size(hp)
    body = _place(hp, 0, 0)
    for n in range(len(groups)):
        cx = 6 + w / 2 + n * (w + 24)
        body += f'<rect x="{cx-36}" y="{HH+10}" width="72" height="60" rx="6" fill="white" stroke="{INK}" stroke-width="2.6"/>'
    return W(svg._svg(round(HW), round(HH + 74), body))


def arrow(w=70, h=60):
    return svg._svg(w, h, f'<path d="M8,{h/2} H{w-14} M{w-28},{h/2-14} L{w-12},{h/2} L{w-28},{h/2+14}" fill="none" '
                          f'stroke="#1f5fbf" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
