"""Shared helpers for year batch yb31 (G4 W10: round to check answers, multiplicative comparison, solve problems with
multiplication; G5 W10: order of operations, primes to 100, rules of divisibility; K W15: add by counting on within 20,
compare lengths and heights, patterns with 2D and 3D shapes). Not a lesson (the leading underscore keeps it from
auto-loading). Builds on defs._yb18 (notes that remember their fields, upgrade(), 4-box warm-ups) and defs._yb24
(finish(): no slash fractions in teacher wording; work=True problems are never calc). Every picture uses svg._svg."""
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb18 import (gd, N, upgrade, attach, finish_warm, guide, vis, big, fr, frs, pick, TF, choices, wq, Wm,  # noqa: F401
                        calc, nc, W)
from defs._yb24 import finish  # noqa: F401

F = 'font-family="Andika, sans-serif"'
INK = "#222"


# ---------------------------------------------------------------- tools (each opens with the problem's numbers)
def ARR(r, c):
    return {"k": "array", "rows": r, "cols": c, "showTotal": True}


def MC(c, r=None):
    return {"k": "multchart", "col": c, **({"row": r} if r else {})}


def NL(a, b, step=1, labels=None):
    return {"k": "numberline", "from": a, "to": b, "step": step, "labels": labels or [a, b]}


def COL(op, a, b, mode="steps"):
    return {"k": "column", "op": op, "a": str(a), "b": str(b), "mode": mode}


def BAR(*bars):
    """compare bar model: bars = (label, value) pairs."""
    return {"k": "barmodel", "mode": "compare", "bars": [{"label": l, "value": v} for l, v in bars]}


def HUN(**k):
    return {"k": "hundred", "end": 100, **k}


def CNT(n, rows=None):
    return {"k": "counters", "n": n, **({"rows": rows} if rows else {})}


# ---------------------------------------------------------------- test formats
def mc(items, letters=True):
    """3 or 4 option multiple choice, a) b) c) d) (test format): students circle one."""
    return choices([f"{chr(97 + i)}) {t}" if letters else t for i, t in enumerate(items)])


def tf_line(eq):
    """a true / false equation (test format): the equation big, then True / False to circle."""
    return big(eq) + TF


def because(lead="I know because", n=1):
    """an 'Explain' frame: a sentence start and writing lines."""
    from lessons import lines
    return f'<p class="frame">{lead}</p>' + lines(n)
from defs._yb22 import big_boxes  # noqa: F401,E402


def done(L):
    """last pass: finish() (no slash fractions in teacher wording, work=True never calc) and multistep=True on every
    work=True problem. render_sheet2._cell replaces work=True with "" BEFORE it calls is_multistep(), so without the
    explicit flag a 2-number story ("How far does it fly?") loses its grid paper (reported to the lead)."""
    finish(L)
    for sec in ("prereq", "ido", "wedo", "youdo", "exit"):
        for p in L[sec]:
            if p.get("work") is True:
                p["multistep"] = True
    return L


def table_svg(head, rows, cw=None, rh=46, fs=24, hfill="#fdeebd", lfill="#e6f0fa"):
    """a plain data table: head = column titles (first one may be ""), rows = lists of cells (first = row label)."""
    n = len(head)
    cw = cw or [150] + [130] * (n - 1)
    b, y = "", 4
    for r, cells in enumerate([head] + rows):
        x = 4
        for c, t in enumerate(cells):
            fill = hfill if r == 0 and c > 0 else (lfill if c == 0 and r > 0 else "white")
            if not (r == 0 and c == 0 and not t):
                b += f'<rect x="{x}" y="{y}" width="{cw[c]}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
            b += (f'<text x="{x+cw[c]/2}" y="{y+rh/2+fs*0.36}" {F} font-size="{fs}" font-weight="{700 if r == 0 or c == 0 else 400}" '
                  f'text-anchor="middle">{t}</text>')
            x += cw[c]
        y += rh
    return svg._svg(8 + sum(cw), y + 4, b)


def rline(lo, hi, val, w=360, fs=30, step=None):
    """a rounding number line lo..hi (10 equal steps, halfway tick mark longer) with an orange arrow and label at val.
    Wide side margins so the end labels never clip (svg.round_line clips big labels)."""
    m = fs * 1.9
    X = lambda v: m + w * (v - lo) / (hi - lo)
    y = fs * 2.2 + 18
    b = f'<line x1="{m-12}" y1="{y}" x2="{m+w+12}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for i in range(11):
        x = m + w * i / 10
        t = 16 if i in (0, 10) else (13 if i == 5 else 8)
        b += f'<line x1="{x:.1f}" y1="{y-t}" x2="{x:.1f}" y2="{y+t}" stroke="{INK}" stroke-width="{3 if i in (0, 10) else 1.8}"/>'
    for v in (lo, hi):
        b += f'<text x="{X(v):.1f}" y="{y+20+fs}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{v:,}</text>'
    xv = X(val)
    b += (f'<text x="{xv:.1f}" y="{fs+2}" {F} font-size="{fs}" font-weight="700" fill="#c4560c" text-anchor="middle">{val:,}</text>'
          f'<line x1="{xv:.1f}" y1="{fs+10}" x2="{xv:.1f}" y2="{y-16}" stroke="#c4560c" stroke-width="3.5"/>'
          f'<polygon points="{xv-8:.1f},{y-24} {xv+8:.1f},{y-24} {xv:.1f},{y-8}" fill="#c4560c"/>')
    return svg._svg(w + 2 * m, y + 28 + fs, b)


def kbar(a, b, unit=30, h=70, fs=34, write=False):
    """a K bar model: a long blue box labeled a (the first amount), then b small yellow boxes (the more)."""
    wa = max(a * unit * 0.55, 120)
    bx = ""
    bx += f'<rect x="4" y="4" width="{wa:.0f}" height="{h}" fill="#9ecbe8" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
    bx += f'<text x="{4+wa/2:.0f}" y="{4+h/2+fs*0.36:.0f}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{a}</text>'
    for i in range(b):
        x = 4 + wa + i * unit
        bx += f'<rect x="{x:.0f}" y="4" width="{unit}" height="{h}" fill="#f2c300" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
    out = svg._svg(8 + wa + b * unit, h + 8, bx)
    return W(out) if write else out


def pad(s, px=30):
    """widen a picture's canvas by px on each side (a write-in box on the last check of a line is not clipped)."""
    import re as _re
    head = _re.match(r"<svg[^>]*>", s).group(0)
    m = _re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', head)
    if not m:
        return s
    w, h = float(m.group(1)), float(m.group(2))
    new = _re.sub(r'viewBox="[^"]*"', f'viewBox="{-px} 0 {w+2*px:.0f} {h:.0f}"', head)
    new = _re.sub(r'\bwidth="[0-9.]+"', f'width="{w+2*px:.0f}"', new)
    return s.replace(head, new, 1)


# ---------------------------------------------------------------- K length and height pictures
LCOL = ["#e85d9a", "#2f6fd1", "#f28c28", "#3f9b3a"]


def lens(items, unit=1.0, h=34, gap=26, fs=30, start=True, offsets=None, kind="bar", lw=None):
    """flat things one under another, lined up at a dashed start line (offsets = shift some to the right, NOT lined
    up). items = [(label, length px)]. kind: "bar" (ribbon), "pencil" (a pencil tip on the right), "cubes"
    (length = number of cubes)."""
    lw = lw if lw is not None else (max(len(t) for t, _ in items) * fs * 0.62 + 16 if any(t for t, _ in items) else 6)
    offsets = offsets or [0] * len(items)
    b, y = "", 6
    x0 = lw + 10
    mx = 0
    for i, ((t, n), off) in enumerate(zip(items, offsets)):
        col = LCOL[i % 4]
        x = x0 + off
        if t:
            b += f'<text x="{lw}" y="{y+h/2+fs*0.36}" {F} font-size="{fs}" font-weight="700" text-anchor="end">{t}</text>'
        if kind == "cubes":
            s = h
            for j in range(n):
                b += f'<rect x="{x+j*s}" y="{y}" width="{s}" height="{s}" fill="{col}" stroke="{INK}" stroke-width="1.8" data-cell="0"/>'
            end = x + n * s
        elif kind == "pencil":
            L = n * unit
            b += (f'<rect x="{x}" y="{y}" width="{L-h*0.9:.0f}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
                  f'<polygon points="{x+L-h*0.9:.0f},{y} {x+L:.0f},{y+h/2} {x+L-h*0.9:.0f},{y+h}" fill="#f5d9a8" stroke="{INK}" stroke-width="2"/>'
                  f'<polygon points="{x+L-h*0.3:.0f},{y+h/2-h*0.17} {x+L:.0f},{y+h/2} {x+L-h*0.3:.0f},{y+h/2+h*0.17}" fill="{INK}"/>')
            end = x + L
        else:
            L = n * unit
            b += f'<rect x="{x}" y="{y}" width="{L:.0f}" height="{h}" rx="7" fill="{col}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
            end = x + L
        mx = max(mx, end)
        y += h + gap
    if start:
        b += f'<line x1="{x0}" y1="0" x2="{x0}" y2="{y-gap+12}" stroke="#c4560c" stroke-width="2.5" stroke-dasharray="7 5"/>'
    return nc(svg._svg(mx + 10, y - gap + 14, b))


def flower(cx, base, h, col="#e04a3a"):
    r = max(h * 0.12, 9)
    return (f'<line x1="{cx}" y1="{base}" x2="{cx}" y2="{base-h+r}" stroke="#3f9b3a" stroke-width="5"/>'
            f'<ellipse cx="{cx+12}" cy="{base-h*0.35}" rx="12" ry="6" fill="#3f9b3a"/>'
            + "".join(f'<circle cx="{cx+r*0.9*dx:.1f}" cy="{base-h+r+r*0.9*dy:.1f}" r="{r*0.75:.1f}" fill="{col}" stroke="{INK}" stroke-width="1.4"/>'
                      for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)))
            + f'<circle cx="{cx}" cy="{base-h+r}" r="{r*0.6:.1f}" fill="#f2c300" stroke="{INK}" stroke-width="1.4"/>')


def tree(cx, base, h):
    tw = max(h * 0.09, 8)
    return (f'<rect x="{cx-tw/2}" y="{base-h*0.35}" width="{tw}" height="{h*0.35}" fill="#8a5a2b" stroke="{INK}" stroke-width="1.6"/>'
            f'<polygon points="{cx},{base-h} {cx+h*0.28},{base-h*0.3} {cx-h*0.28},{base-h*0.3}" fill="#3f9b3a" stroke="{INK}" stroke-width="2"/>')


def tall(items, H=230, gap=70, fs=30):
    """upright things standing on one base line, a letter or name under each. items = [(label, kind, height)],
    kind: "kid", "flower", "tree", "tower" (height = cubes)."""
    from defs._pk_b7 import kid
    shirts = ["#2f6fd1", "#e85d9a", "#f28c28", "#3f9b3a"]
    widths = {"kid": 0.45, "flower": 0.3, "tree": 0.6, "tower": None}
    b, x = "", 10
    base = H + 6
    for i, (t, k, hh) in enumerate(items):
        if k == "tower":
            s = 34
            w = s
            for j in range(hh):
                b += f'<rect x="{x}" y="{base-(j+1)*s}" width="{s}" height="{s}" fill="{LCOL[i % 4]}" stroke="{INK}" stroke-width="1.8" data-cell="0"/>'
        else:
            w = max(hh * widths[k], 50)
            cx = x + w / 2
            b += {"kid": lambda: kid(cx, base, hh, shirts[i % 4]), "flower": lambda: flower(cx, base, hh, ["#e04a3a", "#7b4fb3"][i % 2]),
                  "tree": lambda: tree(cx, base, hh)}[k]()
        b += f'<text x="{x+w/2}" y="{base+fs+10}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>'
        x += w + gap
    b = f'<line x1="2" y1="{base}" x2="{x-gap+18}" y2="{base}" stroke="#555" stroke-width="3"/>' + b
    return nc(svg._svg(x - gap + 22, base + fs + 18, b))


def elephant(s=1.0):
    g = "#9aa3ad"
    b = (f'<ellipse cx="{150*s}" cy="{110*s}" rx="{95*s}" ry="{60*s}" fill="{g}" stroke="{INK}" stroke-width="2.5"/>'
         + "".join(f'<rect x="{x*s}" y="{150*s}" width="{26*s}" height="{55*s}" rx="6" fill="{g}" stroke="{INK}" stroke-width="2.5"/>' for x in (75, 110, 170, 205))
         + f'<circle cx="{250*s}" cy="{85*s}" r="{45*s}" fill="{g}" stroke="{INK}" stroke-width="2.5"/>'
         + f'<ellipse cx="{232*s}" cy="{88*s}" rx="{22*s}" ry="{32*s}" fill="#b8c0c8" stroke="{INK}" stroke-width="2"/>'
         + f'<path d="M{285*s},{100*s} Q{305*s},{150*s} {290*s},{200*s}" fill="none" stroke="{g}" stroke-width="{18*s}" stroke-linecap="round"/>'
         + f'<path d="M{285*s},{100*s} Q{305*s},{150*s} {290*s},{200*s}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="0" opacity="0.4"/>'
         + f'<circle cx="{262*s}" cy="{72*s}" r="{5*s}" fill="{INK}"/>')
    return nc(svg._svg(330 * s, 215 * s, b))


def butterfly(s=1.0):
    b = (f'<ellipse cx="{45*s}" cy="{45*s}" rx="{36*s}" ry="{30*s}" fill="#f28c28" stroke="{INK}" stroke-width="2"/>'
         f'<ellipse cx="{115*s}" cy="{45*s}" rx="{36*s}" ry="{30*s}" fill="#f28c28" stroke="{INK}" stroke-width="2"/>'
         f'<ellipse cx="{52*s}" cy="{92*s}" rx="{26*s}" ry="{22*s}" fill="#f2c300" stroke="{INK}" stroke-width="2"/>'
         f'<ellipse cx="{108*s}" cy="{92*s}" rx="{26*s}" ry="{22*s}" fill="#f2c300" stroke="{INK}" stroke-width="2"/>'
         f'<rect x="{74*s}" y="{25*s}" width="{12*s}" height="{90*s}" rx="6" fill="{INK}"/>'
         f'<path d="M{78*s},{27*s} Q{68*s},{8*s} {58*s},{6*s} M{82*s},{27*s} Q{92*s},{8*s} {102*s},{6*s}" fill="none" stroke="{INK}" stroke-width="2"/>')
    return nc(svg._svg(160 * s, 122 * s, b))


WORDS6 = ["short", "long", "heavy", "light", "large", "small"]


def words6():
    """the 6 describing words of the K measurement test, 3 per line, to circle all that fit."""
    return (f'<p class="frame">{pick(*WORDS6[:3])}</p><p class="frame">{pick(*WORDS6[3:])}</p>')


# ---------------------------------------------------------------- K patterns with 2D and 3D shapes
SHC = {"red": "#e04a3a", "yellow": "#f2c300", "blue": "#2f6fd1", "green": "#3f9b3a", "purple": "#7b4fb3", "orange": "#f28c28"}
FLAT = ("circle", "square", "tri", "rect")


def flat(kind, color="red", s=70):
    """one plain 2D shape about s high (rect is wider than tall)."""
    c = SHC.get(color, color)
    if kind == "circle":
        b = f'<circle cx="{s/2+3}" cy="{s/2+3}" r="{s/2}" fill="{c}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        return svg._svg(s + 6, s + 6, b)
    if kind == "square":
        return svg._svg(s + 6, s + 6, f'<rect x="3" y="3" width="{s}" height="{s}" fill="{c}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>')
    if kind == "rect":
        return svg._svg(s * 1.6 + 6, s * 0.8 + 6, f'<rect x="3" y="3" width="{s*1.6}" height="{s*0.8}" fill="{c}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>')
    b = f'<polygon points="{s/2+3},3 {s+3},{s+3} 3,{s+3}" fill="{c}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    return svg._svg(s + 6, s + 6, b)


def gap_box(s=70):
    """a dashed empty box: draw the next shape here."""
    return svg._svg(s + 10, s + 10, f'<rect x="4" y="4" width="{s+2}" height="{s+2}" rx="6" fill="white" stroke="{INK}" stroke-width="2.4" stroke-dasharray="8 6" data-cell="1"/>')


def shape(kind, color="red", s=70):
    if kind in FLAT:
        return flat(kind, color, s)
    from defs._pk_b8 import solid
    return nc(solid(kind, size=s * 1.25, color=color))


def prow(items, blanks=0, s=70, gap=14):
    """a pattern row: items = [(kind, color)], then `blanks` dashed empty boxes to draw in."""
    from defs._yb14_b import hstack
    parts = [shape(k, c, s) for k, c in items] + [gap_box(s) for _ in range(blanks)]
    out = hstack(*parts, gap=gap, write=bool(blanks))
    return out if blanks else nc(out)
