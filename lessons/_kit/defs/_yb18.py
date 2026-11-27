"""Shared helpers for year batch yb18 (K W07: compare numbers within 10, compare and order numbers to 20, count from
20 to 50, 20 30 40 and 50, 1 more 1 less; G1 W07: compare objects, equal and unequal parts, find the whole, unit
fractions). Not a lesson (the leading underscore keeps it from auto-loading).
Teacher notes that remember their fields (so an older lesson can be upgraded in place), spaced 4-box warm-ups and big,
plain, uncluttered pictures for SPED / ELL students. Every picture uses svg._svg (width, height, viewBox)."""
import math
import re
import svg
from lessons import BOX, SBOX, _gd as _gd0  # noqa: F401
from defs.k_number_bonds_to_10 import wshapes, wtowers
from defs._w07_k import pencils, ribbons
from defs._k_w09 import tfn, trk
from defs._yb01 import group, nl100, two_rows

F = 'font-family="Andika, sans-serif"'
INK = "#222"
RED, YEL, GRN, BLU = "#d62828", "#f2c300", "#3f9b3a", "#2f6fd1"
SHADE = "#9ecbe8"


# ---------------------------------------------------------------- teacher notes
class G(str):
    """a Guide D note (html) that remembers its fields, so a later upgrade can add intro, steps and tools."""
    kw = {}


def gd(**k):
    s = G(_gd0(**k))
    s.kw = dict(k)
    return s


def N(intro, point, steps, ell, tier2, watch, tell=None, tools=None, **kw):
    d = dict(intro=intro, point=point, steps=steps, ell=ell, tier2=tier2, watch=watch)
    if tell: d["tell"] = tell
    if tools: d["tools"] = tools
    d.update(kw)
    return d


def warm_guide(strands, tier2):
    return gd(intro="In this warm-up we practice 4 skills from before.",
              steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
              point="Warm-up is review, not new learning. Boxes 1 and 2 are easier, 3 and 4 harder. Rotate: " + ", ".join(strands) + ".",
              ell="Read each box aloud once. Point to the key word.", tier2=tier2,
              watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")


def upgrade(L, extra, warm4, student_intro, warm_tier2, learn=None, guide=None):
    """bring an older lesson to the 24 Nov design: 4-box spaced warm-up, student line, and intro / steps / tools (plus
    any changed field) on every problem's note. extra = {"prereq": [dict, ...], ...}, one dict per problem."""
    for sec, lst in extra.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, e in zip(L[sec], lst):
            kw = dict(getattr(p.get("guide"), "kw", {}) or {})
            kw.update(e)
            p["guide"] = gd(**kw)
    finish_warm(L, warm4, warm_tier2)
    L["student_intro"] = student_intro
    if learn:
        kw = dict(getattr(L.get("learn_guide"), "kw", {}) or {})
        kw.update(learn)
        L["learn_guide"] = gd(**kw)
    if guide:
        L["guide"].update(guide)
    return L


def finish_warm(L, warm4, warm_tier2):
    L["warm4"] = warm4
    L["warm"] = [dict(low={k: w[k] for k in ("q", "a", "slide")}, high={k: w[k] for k in ("q", "a", "slide")}) for w in warm4]
    L["warm_domains"] = [w["strand"] for w in warm4]
    L["warm_guide"] = warm_guide([w["strand"].lower() for w in warm4], warm_tier2)
    g = L.get("guide")
    if g is not None:
        g["Warm-up"] = (f"<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. "
                        f"Rotate: {', '.join(w['strand'].lower() + ' (' + w['when'] + ')' for w in warm4)}.</p>")
        if "Sheet" in g:
            g["Sheet"] = g["Sheet"].replace("warm-up (one side)", "the 4 warm-up boxes")


def attach(L, notes):
    for sec, lst in notes.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, g in zip(L[sec], lst):
            p["guide"] = gd(**g)


def guide(one, dnm, model, avoid, strands, checks, gate, vocab, words, routine, route, ido_watch, talk, wedo_watch,
          stuck, indep, skip, exits, show, stems, support):
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    return {
        "Title": f"<h4>Lesson in one sentence</h4><p>{one}</p><div class=\"dnm\"><b>Do not miss:</b> {dnm}</div>"
                 f"<h4>Key model</h4><p>{model}</p><h4>Avoid</h4><p>{avoid}</p>",
        "Warm-up": f"<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Read every box aloud. Rotate: {', '.join(strands)}.</p>",
        "Check": f"<h4>Prerequisite check</h4><ul>{li(checks)}</ul><div class=\"dnm\"><b>Gate:</b> {gate}</div>",
        "Learn": f"<h4>Teach 3 words only</h4><ul>{li(f'<b>{w}</b> = {m}' for w, m in vocab)}</ul>"
                 f"<h4>Teacher words</h4><ul>{li(words)}</ul><h4>Routine</h4><p>{routine}</p>",
        "I Do": f"<h4>Teaching route</h4><ol>{li(route)}</ol><h4>Watch for</h4><ul>{li(ido_watch)}</ul>",
        "We Do": f"<h4>Partner talk</h4><p>{talk}</p><h4>Watch for</h4><ul>{li(wedo_watch)}</ul><h4>If stuck</h4><p>{stuck}</p>",
        "You Do": f"<h4>Independent work</h4><p>{indep}</p><h4>Skip if overloaded</h4><p>{skip}</p>",
        "Exit": f"<h4>Exit ticket (about 4 minutes)</h4><ul>{li(exits)}</ul><h4>Show call</h4><p>{show}</p>",
        "Sheet": (f'<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, '
                  f'You Do from ★, and the exit ticket alone.</p><h4>Sentence stems</h4><p>{stems}</p><h4>Support</h4><p>{support}</p>'),
    }


# ---------------------------------------------------------------- sheet bits
def vis(s):
    return f'<div class="vis">{s}</div>'


def big(text):
    return f'<p class="big">{text.replace("{B}", SBOX)}</p>'


UNIT_BOX = '<span class="sfrac fbox"><span class="fn">1</span><span class="fd">' + SBOX + '</span></span>'


def fr(text):
    """one frame line: {B} = box, {S} = small box, 1/{S} = a stacked fraction with 1 over a box (never a/b)."""
    text = text.replace("1/{S}", UNIT_BOX)
    return f'<p class="frame">{text.replace("{B}", BOX).replace("{S}", SBOX)}</p>'


def frs(*texts):
    return "".join(fr(t) for t in texts)


def pick(*words):
    return " ".join(f'<span class="pick">{w}</span>' for w in words)


PH = pick("greater than", "less than", "equal to")
TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'


def choices(items):
    return '<p class="choices">' + "".join(f'<span class="ch">{n}</span>' for n in items) + '</p>'


def W(s):
    """mark a picture students write into."""
    return s if 'data-write' in s[:160] else s.replace('<svg ', '<svg data-write="1" ', 1)


def nc(s):
    """a picture with NO write-in cells (ten frame squares, cubes): the sheet then sizes it as a picture, not a track."""
    return re.sub(r'<(rect|circle)\b(?![^>]*data-cell)', r'<\1 data-cell="0"', s)


def wq(lead, pic=None, ans_line=None):
    out = lead + (vis(pic) if pic else "")
    if ans_line: out += big(ans_line)
    return out


def Wm(q, a, slide, strand, when, calc=False):
    return dict(q=q, a=a, slide=slide, strand=strand, when=when, calc=calc)


def calc(expr, a, strand, when):
    return dict(q=f'<p class="big">{expr}</p>', a=a, slide=expr + " ___", strand=strand, when=when, calc=True)


# ---------------------------------------------------------------- K pictures
def nl20(arrow=None, blank=None, lo=0, hi=20, unit=30, fs=19):
    """0 to 20 number line, every number labeled; a red arrow at `arrow`, or an empty box at `blank`."""
    n = hi - lo
    x0, y0 = 22, 56
    b = f'<line x1="{x0-10}" y1="{y0}" x2="{x0+n*unit+10}" y2="{y0}" stroke="{INK}" stroke-width="3"/>'
    for i in range(n + 1):
        x, v = x0 + i * unit, lo + i
        b += f'<line x1="{x}" y1="{y0-10}" x2="{x}" y2="{y0+10}" stroke="{INK}" stroke-width="2.2"/>'
        if v == blank:
            b += f'<rect x="{x-15}" y="{y0+13}" width="30" height="34" fill="white" stroke="{INK}" stroke-width="2.2"/>'
        else:
            b += f'<text x="{x}" y="{y0+14+fs}" {F} font-size="{fs}" text-anchor="middle">{v}</text>'
    if arrow is not None:
        ax = x0 + (arrow - lo) * unit
        b += (f'<line x1="{ax}" y1="6" x2="{ax}" y2="{y0-16}" stroke="{RED}" stroke-width="4"/>'
              f'<polygon points="{ax},{y0-10} {ax-8},{y0-24} {ax+8},{y0-24}" fill="{RED}"/>')
    return svg._svg(2 * x0 + n * unit, y0 + 52, b)


def dice(n, s=36):
    """one big dice face with n dots (1 to 6)."""
    P = {1: [(1, 1)], 2: [(0, 0), (2, 2)], 3: [(0, 0), (1, 1), (2, 2)], 4: [(0, 0), (2, 0), (0, 2), (2, 2)],
         5: [(0, 0), (2, 0), (1, 1), (0, 2), (2, 2)], 6: [(0, 0), (2, 0), (0, 1), (2, 1), (0, 2), (2, 2)]}
    side = 3 * s
    b = f'<rect x="4" y="4" width="{side}" height="{side}" rx="16" fill="#fafafa" stroke="{INK}" stroke-width="3"/>'
    for c, r in P[n]:
        b += f'<circle cx="{4+s/2+c*s}" cy="{4+s/2+r*s}" r="{s*0.3}" fill="{INK}"/>'
    return nc(svg._svg(side + 8, side + 8, b))


def pattern(seq, s=46, gap=14, blank=True):
    """a shape pattern in a row; the last place is a dashed empty square (what comes next?)."""
    b = ""
    for i, k in enumerate(seq + ([None] if blank else [])):
        cx, cy, h = 6 + s / 2 + i * (s + gap), 6 + s / 2, s / 2
        if k is None:
            b += f'<rect x="{cx-h}" y="{cy-h}" width="{s}" height="{s}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="6 5"/>'
        elif k == "circle":
            b += f'<circle cx="{cx}" cy="{cy}" r="{h*0.92}" fill="{RED}" stroke="{INK}" stroke-width="2"/>'
        elif k == "square":
            b += f'<rect x="{cx-h*0.85}" y="{cy-h*0.85}" width="{s*0.85}" height="{s*0.85}" fill="{BLU}" stroke="{INK}" stroke-width="2"/>'
        elif k == "tri":
            b += f'<polygon points="{cx},{cy-h*0.92} {cx+h*0.95},{cy+h*0.8} {cx-h*0.95},{cy+h*0.8}" fill="{GRN}" stroke="{INK}" stroke-width="2"/>'
    n = len(seq) + (1 if blank else 0)
    return nc(svg._svg(12 + n * (s + gap) - gap, s + 12, b))


def towers(*ns, s=30, gap=50, cols=(GRN, YEL, BLU), nums=False, fs=28):
    """cube towers standing on one base line, side by side (to compare). nums: the number under each tower."""
    H = max(ns) * s
    b = ""
    for i, n in enumerate(ns):
        x = 8 + i * (s + gap)
        for j in range(n):
            b += f'<rect x="{x}" y="{6+H-(j+1)*s}" width="{s}" height="{s}" fill="{cols[i % len(cols)]}" stroke="{INK}" stroke-width="1.8"/>'
        if nums:
            b += f'<text x="{x+s/2}" y="{6+H+fs+6}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{n}</text>'
    return nc(svg._svg(16 + len(ns) * s + (len(ns) - 1) * gap, H + 12 + (fs + 10 if nums else 0), b))


def towers_sym(a, b, sym=None, s=30, fs=46):
    """two cube towers (a symbol between them if sym), numbers under the towers."""
    H = max(a, b, 1) * s
    gap = 110 if sym else 70
    out = ""
    for i, (n, col) in enumerate(((a, GRN), (b, YEL))):
        x = 10 + i * (s + gap)
        for j in range(n):
            out += f'<rect x="{x}" y="{6+H-(j+1)*s}" width="{s}" height="{s}" fill="{col}" stroke="{INK}" stroke-width="1.8" data-cell="0"/>'
        out += f'<text x="{x+s/2}" y="{6+H+40}" {F} font-size="34" font-weight="700" text-anchor="middle">{n}</text>'
    cx, cy = 10 + s + gap / 2, 6 + H - 22
    if sym:
        out += f'<text x="{cx}" y="{cy+fs*0.35}" {F} font-size="{fs}" font-weight="700" text-anchor="middle" fill="{RED}">{sym}</text>'
    return svg._svg(20 + 2 * s + gap, H + 54, out)


def frames2(a, b, cell=30, gap=40):
    """two ten frames side by side (a and b counters, each up to 10), to compare."""
    out = ""
    for f, n in enumerate((a, b)):
        x0 = 4 + f * (5 * cell + gap)
        for i in range(10):
            x, y = x0 + (i % 5) * cell, 4 + (i // 5) * cell
            out += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="{INK}" stroke-width="2" data-cell="0"/>'
            if i < n:
                out += f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="{cell*0.37}" fill="{RED}" stroke="{INK}" stroke-width="1.4" data-cell="0"/>'
    return svg._svg(8 + 10 * cell + gap, 8 + 2 * cell, out)


def cards(items, w=96, h=60, fs=30, gap=18, fill="#eef4fb"):
    """statement cards in a row."""
    b = ""
    for i, t in enumerate(items):
        x = 4 + i * (w + gap)
        b += (f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
              f'<text x="{x+w/2}" y="{4+h/2+fs*0.36}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>')
    return svg._svg(8 + len(items) * (w + gap) - gap, h + 8, b)


def track(lo, hi, cell=40, fs=24):
    """a number track lo..hi, every box filled (students color or circle numbers)."""
    b = ""
    for i, v in enumerate(range(lo, hi + 1)):
        x = 4 + i * cell
        b += (f'<rect x="{x}" y="4" width="{cell}" height="{cell}" fill="#fffdf2" stroke="{INK}" stroke-width="2" data-cell="0"/>'
              f'<text x="{x+cell/2}" y="{4+cell/2+fs*0.36}" {F} font-size="{fs}" text-anchor="middle">{v}</text>')
    return W(svg._svg(8 + (hi - lo + 1) * cell, cell + 8, b))


# ---------------------------------------------------------------- G1 fraction pictures
def _poly(pts, fill="white"):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'


def rect_parts(widths, shaded=(), w=200, h=110, vertical=True, write=False):
    """a rectangle split into strips; widths = relative sizes ([1, 1] equal halves, [1, 2, 1] unequal)."""
    tot = sum(widths)
    b, pos = "", 0
    for i, k in enumerate(widths):
        if vertical:
            x, ww = 4 + w * pos / tot, w * k / tot
            b += f'<rect x="{x:.1f}" y="4" width="{ww:.1f}" height="{h}" fill="{SHADE if i in shaded else "white"}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        else:
            y, hh = 4 + h * pos / tot, h * k / tot
            b += f'<rect x="4" y="{y:.1f}" width="{w}" height="{hh:.1f}" fill="{SHADE if i in shaded else "white"}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        pos += k
    out = svg._svg(w + 8, h + 8, b)
    if len(widths) > 1 and len(set(widths)) == 1 and set(range(len(widths))) <= set(shaded): out = svg.whole_ring(out, 4, 4, w, h)
    return W(out) if write else out


def square_grid(r, c, shaded=(), s=110):
    """a square split into r x c equal parts; shaded = part indexes (row by row)."""
    b = ""
    for i in range(r * c):
        x, y = 4 + (i % c) * s / c, 4 + (i // c) * s / r
        b += f'<rect x="{x:.1f}" y="{y:.1f}" width="{s/c:.1f}" height="{s/r:.1f}" fill="{SHADE if i in shaded else "white"}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
    out = svg._svg(s + 8, s + 8, b)
    return svg.whole_ring(out, 4, 4, s, s) if r * c > 1 and set(range(r * c)) <= set(shaded) else out


def square_x(shaded=(), s=110):
    """a square split by both diagonals into 4 equal triangles."""
    c = 4 + s / 2
    P = [(4, 4), (4 + s, 4), (4 + s, 4 + s), (4, 4 + s)]
    return svg._svg(s + 8, s + 8, "".join(_poly([P[i], P[(i + 1) % 4], (c, c)], SHADE if i in shaded else "white") for i in range(4)))


def circle_parts(angles, shaded=(), r=58):
    """a circle split into sectors of the given sizes in degrees (they add to 360), from the top, clockwise."""
    cx = cy = r + 4
    b, a0 = "", -90
    if len(angles) == 1:
        return svg._svg(2 * r + 8, 2 * r + 8, f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="{INK}" stroke-width="2.6" data-cell="0"/>')
    for i, a in enumerate(angles):
        a1 = a0 + a
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        b += (f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {1 if a > 180 else 0} 1 {x1:.1f},{y1:.1f} Z" '
              f'fill="{SHADE if i in shaded else "white"}" stroke="{INK}" stroke-width="2.6"/>')
        a0 = a1
    out = svg._svg(2 * r + 8, 2 * r + 8, b)
    if len(set(angles)) == 1 and set(range(len(angles))) <= set(shaded): out = svg.whole_ring(out, 4, 4, 2 * r, 2 * r, shape="circle")
    return out


def tri4(shaded=(), s=130):
    """an equilateral triangle split into 4 equal triangles (midpoints)."""
    h = s * 0.866
    A, B, C = (4 + s / 2, 4), (4 + s, 4 + h), (4, 4 + h)
    mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    ab, bc, ca = mid(A, B), mid(B, C), mid(C, A)
    parts = [[A, ab, ca], [ab, B, bc], [ca, bc, C], [ab, bc, ca]]
    return svg._svg(s + 8, h + 8, "".join(_poly(p, SHADE if i in shaded else "white") for i, p in enumerate(parts)))


def tri_unequal(shaded=(), s=130):
    """a triangle split by one line from a corner to a point near one end of the far side (2 unequal parts)."""
    h = s * 0.866
    A, B, C = (4 + s / 2, 4), (4 + s, 4 + h), (4, 4 + h)
    P = (4 + s * 0.22, 4 + h)
    parts = [[A, P, C], [A, B, P]]
    return svg._svg(s + 8, h + 8, "".join(_poly(p, SHADE if i in shaded else "white") for i, p in enumerate(parts)))


def poly_parts(n, shaded=(), r=62):
    """a regular polygon with n sides split from the center into n equal parts."""
    c = r + 4
    P = [(c + r * math.cos(math.radians(-90 + 360 * i / n)), c + r * math.sin(math.radians(-90 + 360 * i / n))) for i in range(n)]
    return svg._svg(2 * r + 8, 2 * r + 8, "".join(_poly([P[i], P[(i + 1) % n], (c, c)], SHADE if i in shaded else "white") for i in range(n)))


def kite2(shaded=(0,), w=120, h=160):
    """a kite (diamond) split down the middle into 2 equal parts."""
    T, R, Bt, Lf = (4 + w / 2, 4), (4 + w, 4 + h * 0.42), (4 + w / 2, 4 + h), (4, 4 + h * 0.42)
    return svg._svg(w + 8, h + 8, _poly([T, Bt, Lf], SHADE if 0 in shaded else "white") + _poly([T, R, Bt], SHADE if 1 in shaded else "white"))


def blank(kind, s=110):
    """an empty shape for students to split (write-in)."""
    if kind == "square":
        b = f'<rect x="4" y="4" width="{s}" height="{s}" fill="white" stroke="{INK}" stroke-width="2.8" data-cell="0"/>'
        return W(svg._svg(s + 8, s + 8, b))
    if kind == "rect":
        b = f'<rect x="4" y="4" width="{s*1.8:.0f}" height="{s}" fill="white" stroke="{INK}" stroke-width="2.8" data-cell="0"/>'
        return W(svg._svg(s * 1.8 + 8, s + 8, b))
    b = f'<circle cx="{4+s/2}" cy="{4+s/2}" r="{s/2}" fill="white" stroke="{INK}" stroke-width="2.8" data-cell="0"/>'
    return W(svg._svg(s + 8, s + 8, b))


def labeled(items, gap=34, fs=26):
    """pictures side by side with a letter (A, B, C) under each."""
    sizes = []
    for p in items:
        m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', p)
        sizes.append((float(m.group(1)), float(m.group(2))))
    H = max(h for _, h in sizes)
    b, x = "", 4
    for i, (p, (w, h)) in enumerate(zip(items, sizes)):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', p.strip())
        b += f'<g transform="translate({x:.1f},{H-h:.1f})">{inner}</g>'
        b += f'<text x="{x+w/2:.1f}" y="{H+fs+8}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{chr(65+i)}</text>'
        x += w + gap
    return svg._svg(x - gap + 4, H + fs + 14, b)


def cbar(parts, fill=None, whole=None, cell=None, r=11, per=None, fs=28, bw=None, write=False, num=None):
    """a bar model: `parts` equal boxes. fill = counters in each box (a list; None = empty box).
    whole: the number above the bar with a brace (None = no brace, "?" = a write-in box). num: a number written
    in a box instead of counters (list like fill)."""
    n = parts
    fill = fill or [None] * n
    num = num or [None] * n
    k = max([f or 0 for f in fill] + [1])
    per = per or min(k, 3 if k <= 6 else 4)
    rows = (k + per - 1) // per
    cw = bw or max(per * (2 * r + 6) + 14, 76)
    ch = max(rows * (2 * r + 6) + 14, 64)
    top = 46 if whole is not None else 4
    b = ""
    for i in range(n):
        x = 4 + i * cw
        b += f'<rect x="{x}" y="{top}" width="{cw}" height="{ch}" fill="#fffdf2" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        if fill[i]:
            m = fill[i]
            rr = (m + per - 1) // per
            for j in range(m):
                cxx = x + cw / 2 + ((j % per) - (min(per, m - (j // per) * per) - 1) / 2) * (2 * r + 6)
                cyy = top + ch / 2 + ((j // per) - (rr - 1) / 2) * (2 * r + 6)
                b += f'<circle cx="{cxx:.1f}" cy="{cyy:.1f}" r="{r}" fill="{RED}" stroke="{INK}" stroke-width="1.4" data-cell="0"/>'
        if num[i] is not None:
            b += f'<text x="{x+cw/2}" y="{top+ch/2+fs*0.36}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{num[i]}</text>'
    W_ = 8 + n * cw
    if whole is not None:
        b += (f'<path d="M6,40 Q6,24 20,24 L{W_/2-12},24 Q{W_/2},24 {W_/2},12 Q{W_/2},24 {W_/2+12},24 L{W_-20},24 Q{W_-6},24 {W_-6},40" '
              f'fill="none" stroke="{INK}" stroke-width="2.4"/>')
        if whole == "?":
            b += f'<text x="{W_/2}" y="6" {F} font-size="{fs+4}" font-weight="700" text-anchor="middle" fill="{RED}">?</text>'
        else:
            b += f'<text x="{W_/2}" y="6" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{whole}</text>'
    y0 = -40 if whole is not None else 0
    out = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_}" height="{top+ch+8-y0}" viewBox="0 {y0} {W_} {top+ch+8-y0}">{b}</svg>'
    return W(out) if write else out


def plates(groups, kind="sweet", s=30, per=3):
    """plates (ellipses) side by side, each with a group of pictures on it."""
    from defs._cc_b1 import obj
    pw = per * (s + 6) + 26
    b = ""
    for i, n in enumerate(groups):
        x = 4 + i * (pw + 16)
        rows = (n + per - 1) // per
        ph = rows * (s + 4) + 30
        b += f'<ellipse cx="{x+pw/2}" cy="{4+ph/2}" rx="{pw/2}" ry="{ph/2}" fill="#f4f4f4" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
        for j in range(n):
            m = min(per, n - (j // per) * per)
            cx = x + pw / 2 + ((j % per) - (m - 1) / 2) * (s + 6)
            cy = 4 + ph / 2 + ((j // per) - (rows - 1) / 2) * (s + 4)
            b += obj(kind, cx, cy, s * 0.95)
    H = max(((n + per - 1) // per) * (s + 4) + 30 for n in groups)
    return nc(svg._svg(8 + len(groups) * (pw + 16) - 16, H + 8, b))


def frac_cards(fracs, w=64, h=96, fs=34, gap=18):
    """fraction cards (stacked numerator / denominator)."""
    b = ""
    for i, (n, d) in enumerate(fracs):
        x = 4 + i * (w + gap)
        b += (f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="10" fill="#fdf0c8" stroke="{INK}" stroke-width="2" data-cell="0"/>'
              f'<text x="{x+w/2}" y="{4+h*0.4}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{n}</text>'
              f'<line x1="{x+14}" y1="{4+h/2}" x2="{x+w-14}" y2="{4+h/2}" stroke="{INK}" stroke-width="3"/>'
              f'<text x="{x+w/2}" y="{4+h*0.86}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{d}</text>')
    return svg._svg(8 + len(fracs) * (w + gap) - gap, h + 8, b)


def obj_rows(kind, a, b, s=46, gap=10, cols=(None, None)):
    """two rows of pictures, lined up from the left (a on top, b below), to compare by matching."""
    from defs._cc_b1 import obj
    out = ""
    for r, (n, col) in enumerate(((a, cols[0]), (b, cols[1]))):
        for i in range(n):
            out += obj(kind, 6 + s / 2 + i * (s + gap), 6 + s / 2 + r * (s + 18), s * 0.9, col)
    return nc(svg._svg(12 + max(a, b) * (s + gap) - gap, 12 + 2 * s + 18, out))


def slots(n=3, w=64, h=52, gap=26, fs=34):
    """n empty write-in boxes in a row with commas between (write numbers in order); fewer than 4, so not a track."""
    b = ""
    for i in range(n):
        x = 4 + i * (w + gap)
        b += f'<rect x="{x}" y="4" width="{w}" height="{h}" fill="white" stroke="{INK}" stroke-width="2.4" data-cell="1"/>'
        if i < n - 1:
            b += f'<text x="{x+w+gap/2}" y="{4+h}" {F} font-size="{fs}" text-anchor="middle">,</text>'
    return W(svg._svg(8 + n * w + (n - 1) * gap, h + 8, b))


def unit_slots(labels=("A", "B", "C"), w=60, h=52, gap=60, fs=40):
    """stacked unit fractions to complete: 1 over a bar over an empty write-in box, one per label."""
    b = ""
    for i, lab in enumerate(labels):
        x = 4 + i * (w + gap)
        b += (f'<text x="{x+w/2}" y="{fs*0.9}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">1</text>'
              f'<line x1="{x}" y1="{fs*1.15}" x2="{x+w}" y2="{fs*1.15}" stroke="{INK}" stroke-width="3"/>'
              f'<rect x="{x}" y="{fs*1.3}" width="{w}" height="{h}" fill="white" stroke="{INK}" stroke-width="2.4" data-cell="1"/>'
              f'<text x="{x+w/2}" y="{fs*1.3+h+30}" {F} font-size="26" font-weight="700" text-anchor="middle">{lab}</text>')
    return W(svg._svg(8 + len(labels) * (w + gap) - gap, fs * 1.3 + h + 40, b))
