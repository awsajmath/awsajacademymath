"""Kindergarten · Recognise a half of an object or a shape.
Sources: WRM Year 1 Summer Block 2 (Fractions) Step 1 teaching slides, worksheet, TA pre-teach, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: big oranges, cakes, chocolate bars, sandwiches
and flat shapes cut by one line into 2 equal (or not equal) parts, with one part shaded.
This file also holds the half-drawing helpers used by k_find_a_half_of_an_object_or_a_shape.py."""
import math
import svg
from lessons import _gd
from defs._cc_b1 import fr, big, choices, vis, w4
from defs._k_w09 import tfn, trk
from defs.k_number_bonds_to_10 import wshapes

INK = "#222"
RED = "#d62828"
_F = 'font-family="Andika, sans-serif"'
YN = '<p class="choices"><span class="ch">Yes</span><span class="ch">No</span></p>'
TF = '<p class="choices"><span class="ch">True</span><span class="ch">False</span></p>'
EQ = '<p class="choices"><span class="ch">equal</span><span class="ch">not equal</span></p>'


# ---------------------------------------------------------------- shapes in units, centered on (0, 0)
def _circ(n=72, rx=1.0, ry=1.0):
    return [(rx * math.cos(2 * math.pi * i / n), ry * math.sin(2 * math.pi * i / n)) for i in range(n)]


def _reg(n, rot=-90):
    return [(math.cos(math.radians(rot + 360 * i / n)), math.sin(math.radians(rot + 360 * i / n))) for i in range(n)]


SH = dict(
    circle=_circ(), square=[(-1, -1), (1, -1), (1, 1), (-1, 1)], rect=[(-1.7, -0.9), (1.7, -0.9), (1.7, 0.9), (-1.7, 0.9)],
    tall=[(-0.8, -1.4), (0.8, -1.4), (0.8, 1.4), (-0.8, 1.4)],
    tri=[(0, -1.1), (1.15, 0.95), (-1.15, 0.95)], hex=_reg(6, 0), house=[(0, -1.2), (1.1, -0.3), (1.1, 1.1), (-1.1, 1.1), (-1.1, -0.3)],
    diamond=[(0, -1.3), (1.5, 0), (0, 1.3), (-1.5, 0)], heart=None,
    cross=[(-0.4, -1.3), (0.4, -1.3), (0.4, -0.4), (1.3, -0.4), (1.3, 0.4), (0.4, 0.4), (0.4, 1.3), (-0.4, 1.3), (-0.4, 0.4),
           (-1.3, 0.4), (-1.3, -0.4), (-0.4, -0.4)],
    star=[(math.cos(math.radians(-90 + 30 * i)) * (1.25 if i % 2 == 0 else 0.62),
           math.sin(math.radians(-90 + 30 * i)) * (1.25 if i % 2 == 0 else 0.62)) for i in range(12)],
)
SH["heart"] = [(16 * math.sin(t) ** 3 / 15, -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 15 + 0.1)
               for t in [2 * math.pi * i / 80 for i in range(80)]]

# objects: (shape, fill, decoration kind)
OBJ = dict(orange=("circle", "#f7a23b", "orange"), cake=("circle", "#fbe3a8", "cake"), cookie=("circle", "#d9a35f", "cookie"),
           choc=("rect", "#7b4a2a", "choc"), sandwich=("square", "#f3d9a4", "sandwich"), ball=("circle", "white", "ball"),
           book=("tall", "#e0473f", "book"), bread=("circle", "#e8c07a", "bread"))
SHADE = "#8fc0ef"


def _side(p, n, o):
    return p[0] * n[0] + p[1] * n[1] - o


def clip(P, a, o, s):
    """keep the part of polygon P on side s (+1 or -1) of the line at angle a (degrees, 90 = up and down) and offset o."""
    n = (-math.sin(math.radians(a)), math.cos(math.radians(a)))
    out = []
    for i in range(len(P)):
        A, B = P[i], P[(i + 1) % len(P)]
        da, db = s * _side(A, n, o), s * _side(B, n, o)
        if da >= 0:
            out.append(A)
        if (da >= 0) != (db >= 0):
            t = da / (da - db)
            out.append((A[0] + t * (B[0] - A[0]), A[1] + t * (B[1] - A[1])))
    return out


def _seg(P, a, o):
    """the part of the cut line inside polygon P (from its first to its last crossing)."""
    d = (math.cos(math.radians(a)), math.sin(math.radians(a)))
    n = (-d[1], d[0])
    ts = []
    for i in range(len(P)):
        A, B = P[i], P[(i + 1) % len(P)]
        da, db = _side(A, n, o), _side(B, n, o)
        if (da >= 0) != (db >= 0):
            t = da / (da - db)
            X = (A[0] + t * (B[0] - A[0]), A[1] + t * (B[1] - A[1]))
            ts.append(X[0] * d[0] + X[1] * d[1])
    if not ts:
        return None
    c = (n[0] * o, n[1] * o)
    return [(c[0] + d[0] * t, c[1] + d[1] * t) for t in (min(ts), max(ts))]


def _pp(P):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in P)


def _deco(kind, T, k):
    """little details that sit well inside the object."""
    b = ""
    if kind == "cake":
        for x, y in ((-0.5, -0.45), (0.45, -0.5), (0.0, 0.05), (-0.5, 0.45), (0.5, 0.42), (0, -0.7), (0, 0.72)):
            X, Y = T(x, y)
            b += f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{k*0.1:.1f}" fill="#e85d9a" stroke="{INK}" stroke-width="1.2"/>'
    elif kind == "cookie":
        for x, y in ((-0.45, -0.35), (0.35, -0.5), (0.05, 0.1), (-0.4, 0.5), (0.5, 0.35)):
            X, Y = T(x, y)
            b += f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{k*0.09:.1f}" fill="#4a2a10"/>'
    elif kind == "orange":
        X, Y = T(0, -1.0)
        b += f'<ellipse cx="{X+k*0.16:.1f}" cy="{Y-k*0.08:.1f}" rx="{k*0.2:.1f}" ry="{k*0.09:.1f}" fill="#4caf50" stroke="{INK}" stroke-width="1.5"/>'
        for x, y in ((-0.5, -0.3), (0.4, 0.4), (-0.2, 0.55), (0.55, -0.35)):
            X, Y = T(x, y)
            b += f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{k*0.035:.1f}" fill="#c96a10"/>'
    elif kind == "choc":
        for x in (-0.85, 0, 0.85):
            (X1, Y1), (X2, Y2) = T(x, -0.9), T(x, 0.9)
            b += f'<line x1="{X1:.1f}" y1="{Y1:.1f}" x2="{X2:.1f}" y2="{Y2:.1f}" stroke="#a8724c" stroke-width="2"/>'
        (X1, Y1), (X2, Y2) = T(-1.7, 0), T(1.7, 0)
        b += f'<line x1="{X1:.1f}" y1="{Y1:.1f}" x2="{X2:.1f}" y2="{Y2:.1f}" stroke="#a8724c" stroke-width="2"/>'
    elif kind == "sandwich":
        P = [T(x * 0.78, y * 0.78) for x, y in SH["square"]]
        b += f'<polygon points="{_pp(P)}" fill="#fff8e6" stroke="none"/>'
    elif kind == "ball":
        X, Y = T(0, 0)
        b += f'<polygon points="{_pp([T(0.3*math.cos(math.radians(-90+72*i)), 0.3*math.sin(math.radians(-90+72*i))) for i in range(5)])}" fill="#222"/>'
    elif kind == "book":
        (X1, Y1), (X2, Y2) = T(-0.6, -1.4), T(-0.6, 1.4)
        b += f'<line x1="{X1:.1f}" y1="{Y1:.1f}" x2="{X2:.1f}" y2="{Y2:.1f}" stroke="#8d1f1a" stroke-width="3"/>'
    elif kind == "bread":
        for x, y in ((-0.4, -0.3), (0.3, -0.4), (0.0, 0.3), (-0.35, 0.45), (0.45, 0.3)):
            X, Y = T(x, y)
            b += f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{k*0.07:.1f}" fill="#b5762c"/>'
    return b


def _body(shape, ox, oy, size, cut=None, shade=None, fill="white", dash=False, deco=None, labels=False, lw=4):
    """draw one shape or object in a size x size box at (ox, oy).
    cut = (angle, offset) or a list of cuts; shade = side (+1 / -1) of the first cut, or a list of polygons in units."""
    if shape in OBJ:
        shape, fill, deco = OBJ[shape]
    P = SH[shape]
    xs, ys = [p[0] for p in P], [p[1] for p in P]
    k = size / max(max(xs) - min(xs), max(ys) - min(ys))
    cx, cy = ox + size / 2 - (min(xs) + max(xs)) / 2 * k, oy + size / 2 - (min(ys) + max(ys)) / 2 * k
    T = lambda x, y: (cx + x * k, cy + y * k)
    st = f'stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"'
    b = f'<polygon points="{_pp([T(*p) for p in P])}" fill="{fill}" stroke="none"/>'
    cuts = [] if cut is None else (cut if isinstance(cut, list) else [cut])
    if shade is not None:
        polys = shade if isinstance(shade, list) else [clip(P, cuts[0][0], cuts[0][1], shade)]
        for Q in polys:
            b += f'<polygon points="{_pp([T(*p) for p in Q])}" fill="{SHADE}" stroke="none"/>'
    if deco:
        b += _deco(deco, T, k)
    b += f'<polygon points="{_pp([T(*p) for p in P])}" fill="none" {st}/>'
    for c in cuts:
        S = _seg(P, *c)
        if S:
            (x1, y1), (x2, y2) = T(*S[0]), T(*S[1])
            if dash:
                b += (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="3" '
                      f'stroke-dasharray="9 7" stroke-linecap="round"/>')
            else:
                b += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="{lw}" stroke-linecap="round"/>'
    if labels and cuts:
        a, o = cuts[0]
        n = (-math.sin(math.radians(a)), math.cos(math.radians(a)))
        for s in (1, -1):
            Q = clip(P, a, o, s)
            mx, my = sum(q[0] for q in Q) / len(Q), sum(q[1] for q in Q) / len(Q)
            X, Y = T(mx, my)
            b += (f'<text x="{X:.1f}" y="{Y+9:.1f}" {_F} font-size="26" font-weight="700" text-anchor="middle" '
                  f'stroke="white" stroke-width="5" paint-order="stroke">half</text>')
    return b


def one(shape, size=170, write=False, **kw):
    """one big shape or object."""
    pad = 14
    s = svg._svg(size + 2 * pad, size + 2 * pad, _body(shape, pad, pad, size, **kw))
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def row(items, size=140, gap=46, letters=True, write=True, per=None):
    """pictures in rows of `per` (default: all in one row), each with a letter above.
    items: dicts with shape= and the _body keywords."""
    per = per or len(items)
    lab = 40 if letters else 0
    body = ""
    xs, ys = [], []
    for i, it in enumerate(items):
        it = dict(it)
        shape = it.pop("shape")
        P = SH[OBJ[shape][0] if shape in OBJ else shape]
        w = max(p[0] for p in P) - min(p[0] for p in P)
        h = max(p[1] for p in P) - min(p[1] for p in P)
        ch = size * h / max(w, h)                       # the real height of this picture
        c, r = i % per, i // per
        inrow = min(per, len(items) - r * per)
        x0 = gap / 2 + c * (size + gap) + (per - inrow) * (size + gap) / 2
        y0 = r * (lab + ch + 24)
        if letters:
            body += f'<text x="{x0+size/2:.1f}" y="{y0+30:.1f}" {_F} font-size="28" font-weight="700" text-anchor="middle">{chr(65+i)}</text>'
        body += _body(shape, x0, y0 + lab + 6 - (size - ch) / 2, size, **it)
        ys.append(y0 + lab + ch + 16)
    s = svg._svg(round(per * (size + gap)), round(max(ys)), body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def strips(n=4, shaded=(0, 3), w=230, h=170, write=False):
    """a rectangle cut into n equal strips (top to bottom) with some strips shaded."""
    p = 12
    body = "".join(f'<rect x="{p}" y="{p + i*h/n:.1f}" width="{w}" height="{h/n:.1f}" fill="{SHADE if i in shaded else "white"}" stroke="{INK}" stroke-width="3"/>'
                   for i in range(n))
    body += f'<rect x="{p}" y="{p}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="4"/>'
    s = svg._svg(w + 2 * p, h + 2 * p, body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def piece(shape, a=90, s=-1, size=150, fill="#cfe3f7"):
    """one half piece on its own; the cut edge is dashed."""
    P = SH[shape]
    Q = clip(P, a, 0, s)
    pad = 14
    xs, ys = [p[0] for p in P], [p[1] for p in P]
    k = size / max(max(xs) - min(xs), max(ys) - min(ys))
    T = lambda x, y: (pad + (x - min(xs)) * k, pad + (y - min(ys)) * k)
    S = _seg(P, a, 0)
    body = f'<polygon points="{_pp([T(*q) for q in Q])}" fill="{fill}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    (x1, y1), (x2, y2) = T(*S[0]), T(*S[1])
    body += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="white" stroke-width="6"/>'
    body += (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="3" '
             f'stroke-dasharray="8 6"/>')
    return svg._svg(round((max(xs) - min(xs)) * k + 2 * pad), round((max(ys) - min(ys)) * k + 2 * pad), body)


def tool(shape="square"):
    """the player's 2D shape tool with its fold lines (lines of symmetry) on."""
    return {"k": "shapes2d", "shape": shape, "show": ["symmetry"]}


# ---------------------------------------------------------------- the lesson
V, H, D = 90, 0, 45          # cut angles: up and down, across, corner to corner
W4, WARM = w4([
    dict(q='<p class="big">5 + 3 =</p>', a="8", slide="5 + 3 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count the counters.{vis(tfn(9, cell=40))}', a="9", slide="Count the counters.", strand="Counting", when="last month"),
    dict(q=f'Circle the triangle.{vis(wshapes("circle", "square", "tri"))}', a="the triangle (3rd shape)", slide="Circle the triangle.", strand="Shape", when="last term"),
    dict(q=f'Count in 10s.{vis(trk([10, 20, 30, None], cell=62, h=58, fs=27))}', a="40", slide="Count in 10s: 10, 20, 30, ___", strand="Count in 10s", when="last week"),
])

L = dict(
    id="K_Recognise_a_half_of_an_object_or_a_shape", warm_h=30, check_h=46,
    tools=["shapes2d", "grid", "counters"],
    grade="Kindergarten",
    title="Recognize a half of an object or a shape",
    slug="k-recognise-a-half-of-an-object-or-a-shape",  # site title "Recognise ..."; US spelling on the page
    ican="I can tell if an object or a shape is cut in half.",
    ccss="1.G.A.3",
    wrm="WRM Year 1 · Summer Block 2 · Step 1",
    warm_domains=["Add", "Counting", "Shape", "Count in 10s"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Count the parts.{vis(one("rect", size=150, cut=(V, 0), fill="#fff0a8"))}{big("{B}")}', a="2", slide="Count the parts."),
        dict(q=f'Circle Yes or No. Are the 2 parts the same size?{vis(one("square", size=120, cut=(V, 0.55), fill="#cdeac0"))}{YN}', a="No", slide="Are the 2 parts the same size?"),
        dict(q=f'Circle the <b>whole</b> cookie.{vis(svg.side_by_side(piece("circle", size=110, fill="#d9a35f"), one("cookie", size=110), gap=40))}',
             a="the cookie on the right", slide="Circle the whole cookie."),
    ],
    intro=dict(
        vocab=[("whole", "all of it"), ("equal parts", "parts that are the same size"), ("half", "1 of 2 equal parts")],
        svg=one("orange", size=200, cut=(V, 0), labels=True),
        rule="The whole is split into 2 equal parts. Each part is a half.",
        stem="The whole is split into 2 equal parts. There are 2 halves in a whole.",
    ),
    ido=[
        dict(prompt="Circle Yes or No. Is the orange cut in half?", svg=one("orange", size=180, cut=(V, 0)), work=YN,
             a="Yes. The whole is split into 2 equal parts.",
             notes="DO: Point to the whole orange, then to each part. ASK: “Are the 2 parts the same size?” SAY: “Yes. 2 equal parts. Each part is a half.”"),
        dict(prompt="Eman says: “I cut the cake in half.” Is Eman right? Circle 2 answers.", svg=one("cake", size=180, cut=(H, 0.5)), work=YN + EQ,
             a="No. The parts are not equal.",
             notes="THINK ALOUD: “I see 2 parts. Is one part bigger? Yes. The parts are not equal, so it is not a half.” Fold a paper circle off-center to show it."),
    ],
    wedo=[
        dict(prompt="Circle the orange that is cut in half.", svg=row([dict(shape="orange", cut=(V, 0.5)), dict(shape="orange", cut=(V, 0))], size=150), a="B",
             notes="ASK for each: “Are the parts the same size?” Partners point and say “equal” or “not equal”. Circle B together."),
        dict(prompt="Khadija and Majid each shade a half. Circle who is right.",
             svg=row([dict(shape="circle", cut=(H, 0), shade=1), dict(shape="circle", cut=(-D, 0), shade=1)], size=150).replace(">A</text>", ">Khadija</text>").replace(">B</text>", ">Majid</text>"),
             work=choices(["Khadija", "Majid", "both"]), a="both",
             notes="SAY: “Khadija cut across. Majid cut on a slant.” ASK: “Are both cuts 2 equal parts?” Fold a paper circle both ways. Both show a half."),
        dict(prompt="Circle the shapes that show a half.", svg=row([dict(shape="square", cut=(D, 0), dash=True), dict(shape="circle", cut=(V, 0.45), dash=True),
                                                                   dict(shape="tri", cut=(V, 0), dash=True)], size=130), a="A and C",
             notes="ASK for each shape: “Fold on the line. Do the parts match?” Use paper shapes. A and C match. B does not."),
        dict(prompt="Is half of the square shaded? Circle Yes or No.", svg=one("square", size=160, cut=(H, -0.5), shade=-1), work=YN, a="No",
             notes="ASK: “Is the shaded part the same size as the white part?” (No, it is smaller.) SAY: “Not equal, so not a half.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the cake that is cut in half.", svg=row([dict(shape="cake", cut=(H, 0)), dict(shape="cake", cut=(H, 0.5))], size=150), a="A"),
        dict(stars=1, prompt="Circle the chocolate bar that is cut in half.", svg=row([dict(shape="choc", cut=(V, -1.1)), dict(shape="choc", cut=(V, 0))], size=200, gap=40, per=1), a="B"),
        dict(stars=1, prompt="Is the sandwich cut in half? Circle Yes or No.", svg=one("sandwich", size=170, cut=(D, 0)), work=YN, a="Yes"),
        dict(stars=2, prompt="Circle the shapes that show a half.", svg=row([dict(shape="circle", cut=(V, 0.5), shade=1), dict(shape="circle", cut=(H, 0), shade=1),
                                                                             dict(shape="circle", cut=(D, 0), shade=-1)], size=130, per=2), a="B and C"),
        dict(stars=2, prompt="Circle the shapes that show a half.", svg=row([dict(shape="square", cut=(D, 0), shade=1), dict(shape="square", cut=(-D, 0.95), shade=1),
                                                                             dict(shape="square", cut=(V, 0), shade=-1)], size=130, per=2), a="A and C"),
        dict(stars=2, prompt="Circle the triangle that shows a half.", svg=row([dict(shape="tri", cut=(H, -0.35), shade=-1), dict(shape="tri", cut=(V, 0), shade=-1)], size=150),
             a="B"),
        dict(stars=3, prompt="Is half of the shape shaded? Circle Yes or No.", svg=strips(), work=YN, a="Yes. 2 of the 4 equal parts are shaded: the same size as the white part."),
        dict(stars=3, prompt="Ahmed says: “2 parts is always a half.” Circle True or False.", svg=one("rect", size=170, cut=(V, 0.9), fill="#fff0a8"), work=TF,
             a="False. The 2 parts must be equal."),
    ],
    exit=[
        dict(wide=True, prompt="Circle the circle that shows a half.", svg=row([dict(shape="circle", cut=(V, -0.5), shade=-1), dict(shape="circle", cut=(V, 0), shade=-1)], size=140),
             a="B"),
        dict(wide=True, prompt="Is half of the square shaded? Circle 2 answers.", svg=one("square", size=140, cut=(D, 0), shade=1), work=YN + EQ, a="Yes. The 2 parts are equal."),
    ],
)
L["student_intro"] = "In this lesson we will find out if a whole is cut in half. A half is 1 of 2 equal parts."

# ---------- Guide D (Y1 Sum B2 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 2 · Step 1 · Recognize a half of an object or a shape"
L["guide_url"] = "https://drive.google.com/file/d/1fQJJ-JAS_4klF-CJZz3r-30wqsA2fU0N/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A half is 1 of 2 equal parts of a whole: “The whole is split into 2 equal parts. There are 2 halves in a whole.”</p>
<div class="dnm"><b>Do not miss:</b> 2 parts is not enough. The 2 parts must be the same size. Fold or match the parts to check.</div>
<h4>Key model</h4><p>Real objects and paper shapes cut by one line. Fold the paper: if the parts match, each part is a half.</p>
<h4>Avoid</h4><p>The fraction symbol ½, quarters, and “the bigger half” (halves are always equal).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, counting, shape, count in 10s.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count 2 parts.</li><li>Same size or not the same size.</li><li>The whole and a part.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot judge if 2 pieces are the same size, stay here. Run the instructional assistant pre-teach: cut an apple into 2 equal parts and a doughnut into 2 parts that are not equal. “Are both parts the same size?”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all of it</li><li><b>equal parts</b> = parts that are the same size</li><li><b>half</b> = 1 of 2 equal parts</li></ul>
<h4>Teacher words</h4><ul><li>“How many parts?”</li><li>“Are the 2 parts equal: the same size?”</li><li>“Is this a half? How do you know?”</li><li>“Fold it. Do the parts match?”</li></ul>
<h4>Routine</h4><p>Fold it, check the parts match, say “a half”, then circle. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Show a whole orange. Cut it into 2 equal parts.</li><li>Ask: are the parts the same size? Yes: each part is a half.</li><li>Eman's cake: 2 parts that are not equal. Not a half.</li></ol>
<h4>Watch for</h4><ul><li><b>“2 parts is a half”:</b> “Are the parts the same size? Fold and check.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to a part and says “equal” or “not equal”. B says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Only one cut is a half:</b> “Khadija cut across, Majid cut on a slant. Both make 2 equal parts.”</li><li><b>“The bigger half”:</b> “Halves are always equal. There is no bigger half.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep paper shapes to fold on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: 2 equal parts is a half; 2 parts that are not equal is not a half. Leave the 4 strips (★★★) until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>B: picks the circle with 2 equal parts.</li><li>Yes, equal: accepts a corner to corner cut as a half.</li></ul>
<h4>Show call</h4><p>Show Eman's cake. “Eman says, ‘I cut it in half.’ Do you agree?” (No. The parts are not equal.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The whole is split into 2 equal parts.” “This is a half because the parts are equal.” “This is not a half because the parts are not equal.”</p><h4>Support</h4><p>Paper circles, squares and rectangles to fold.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Let students point first. Help: count on fingers; touch each counter; trace each shape; count in 10s on a number track.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the parts.",
        steps=["Touch each part.", "Count: 1, 2.", "Write 2."], tools=[tool("rectangle")],
        point="A line splits a whole into parts.", say="“How many parts?”", ell="Touch and count aloud together.", tier2="Give a real paper rectangle folded once.",
        watch="Counting the line as a part. Response: “Touch the parts, not the line.”"),
    _gd(intro="In this problem we check if the 2 parts are the same size.",
        steps=["Look at the 2 parts.", "Is one part bigger?", "Circle yes or no."], tools=[tool("square")],
        point="Same size or not the same size.", say="“Are the 2 parts the same size?”", ell="Show “same size” with 2 equal hands, “not the same” with hands apart.",
        tier2="Cut 2 paper pieces and lay one on top of the other.", watch="Saying yes because there are 2 parts. Response: “Is one part bigger?”",
        stuck="Gate: if same size is shaky, run the instructional assistant pre-teach (apple and doughnut) first."),
    _gd(intro="In this problem we find the whole cookie.",
        steps=["Look at both cookies.", "Which one is all of it?", "Circle the whole cookie."], tools=[tool("circle"), {"k": "fractionbar", "den": 2, "shaded": 2}],
        point="The whole is all of it. A part is only some of it.", say="“Show me the whole. Show me a part.”", ell="Gesture: arms in a big circle for “whole”.",
        tier2="Use a real cookie or paper circle; break off a part.", watch="Circling the part. Response: “Is it all of the cookie?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: whole, equal parts, half.",
                       point="A half is 1 of 2 equal parts. The parts must be the same size, so they match when we fold.",
                       ell="Pre-teach 3 words: whole, equal parts, half. Point to the whole orange, then to each half.",
                       student="“The whole is split into 2 equal parts. There are 2 halves in a whole.” Rehearse: choral, partner, on your own.",
                       tier2="Model first: fold a paper circle so the 2 parts land on top of each other. “They match, so each part is a half.”")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we check if the orange is cut in half.",
        steps=["Point to the whole orange.", "Count the parts: 1, 2.", "Ask: “Are the parts the same size?”", "Say: “Yes. 2 equal parts. Each part is a half.”"],
        tools=[tool("circle")],
        point="2 equal parts: each part is a half. The parts are the same size, so they match when we fold.", say="“The whole is split into 2 equal parts.”",
        student="“There are 2 halves in a whole.”", ell="Say “half” and point to each part; students echo.",
        tier2="Fold a paper circle in half; lay the 2 parts on top of each other.", watch="Saying 1 half in the whole. Response: “Count the halves: 1, 2.”"),
    _gd(intro="In this problem we check Eman. Eman says the cake is cut in half.",
        steps=["Count the parts: 2.", "Ask: “Are the parts the same size?”", "No: one part is bigger.", "Say: “Not equal, so not a half.”"],
        tools=[tool("circle")],
        point="2 parts is not enough: they must be equal to be halves.", say="“Is one part bigger?”", student="“No. The parts are not equal.”",
        ell="Teach “equal” (2 hands level) and “not equal” (hands at different heights).",
        tier2="Cut a paper circle off-center; put the parts on top of each other: they do not match.",
        watch="Saying yes because there are 2 parts. Response: “Fold it. Do the parts match?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the orange that is cut in half.",
        steps=["Look at orange A. Are the parts equal?", "Look at orange B. Are the parts equal?", "Circle the orange with equal parts."], tools=[tool("circle")],
        point="Equal parts make halves.", say="“Are the parts the same size?”", student="“B is cut in half because the parts are equal.”",
        ell="Partners point and say “equal” or “not equal”.", tier2="Forced choice: “Is A equal or not equal?”",
        watch="Circling A. Response: “Is one part of A bigger?”"),
    _gd(intro="In this problem we check Khadija and Majid. They cut the circle in different ways.",
        steps=["Khadija cut across. Are the parts equal?", "Majid cut on a slant. Are the parts equal?", "Both are equal. Circle “both”."], tools=[tool("circle")],
        point="A half can be cut in different ways. Any line through the middle makes 2 equal parts.", say="“Is it still 2 equal parts?”",
        student="“Both show a half.”", ell="Gesture “across” and “slant” with a flat hand.",
        tier2="Fold 2 paper circles: one across, one on a slant.", watch="Saying only Khadija. Response: “Fold Majid's circle. Do the parts match?”"),
    _gd(intro="In this problem we find the shapes that show a half.",
        steps=["Look at the line in each shape.", "Fold on the line in your head. Do the parts match?", "Circle the shapes with equal parts."], tools=[tool("square"), tool("triangle")],
        point="Fold on the line: if the parts match, they are halves.", say="“Fold on the line. Do the parts match?”", student="“A and C show a half.”",
        ell="Say “match” and “do not match” with hands.", tier2="Give paper copies to fold.",
        watch="Circling B. Response: “Is the line in the middle? Is one part bigger?”"),
    _gd(intro="In this problem we check if half of the square is shaded.",
        steps=["Look at the shaded part.", "Look at the white part.", "Are they the same size? No.", "Circle no."], tools=[tool("square")],
        point="The shaded part and the white part must be the same size.", say="“Is the shaded part the same size as the white part?”",
        student="“No. The parts are not equal.”", ell="Point: “shaded”, “white”.", tier2="Cover the white part with the shaded part.",
        watch="Circling yes because a part is shaded. Response: “Compare the 2 parts.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the cake that is cut in half.",
        steps=["1. Look at cake A.", "2. Look at cake B.", "3. Circle the cake with 2 equal parts."], tools=[tool("circle")],
        point="Equal parts are halves.", ell="Frame: “A is cut in half.”", tier2="Forced choice: point to A or B.", tell="“Look for 2 parts that are the same size.”",
        watch="Circling B. Response: “Is one part of B bigger?”"),
    _gd(intro="In this problem we find the chocolate bar that is cut in half.",
        steps=["1. Look at the line in each bar.", "2. Is the line in the middle?", "3. Circle the bar with equal parts."], tools=[tool("rectangle")],
        point="The line must make 2 equal parts.", ell="Point: “middle”.", tier2="Give a paper strip to fold in half.",
        tell="“Check both parts. Are they the same size?”", watch="Circling A. Response: “Is the small piece the same as the big piece?”"),
    _gd(intro="In this problem we check if the sandwich is cut in half.",
        steps=["1. Count the parts: 2.", "2. Fold corner to corner in your head.", "3. The parts match. Circle yes."], tools=[tool("square")],
        point="A corner to corner cut makes 2 equal parts.", ell="Frame: “Yes. The parts are equal.”", tier2="Fold a paper square corner to corner.",
        tell="“A slant line can make a half too.”", watch="Circling no because the line is on a slant. Response: “Fold it. Do the parts match?”"),
    _gd(intro="In this problem we find the circles that show a half.",
        steps=["1. Look at each circle.", "2. Is the shaded part the same size as the white part?", "3. Circle each one with equal parts."], tools=[tool("circle")],
        point="★★ Halves can be across, up and down, or on a slant.", ell="Read “shaded” and “white” together.", tier2="Check one circle at a time; cover the others.",
        tell="“There can be more than 1 answer.”", watch="Circling only B. Response: “Fold C on its line. Do the parts match?”"),
    _gd(intro="In this problem we find the squares that show a half.",
        steps=["1. Look at each square.", "2. Compare the shaded part and the white part.", "3. Circle each square with equal parts."], tools=[tool("square")],
        point="★★ Equal parts, any way we cut.", ell="Frame: “A shows a half because the parts are equal.”", tier2="Give paper squares to fold.",
        tell="“Look out for a small corner. Is it a half?”", watch="Circling B. Response: “Is the shaded corner the same size as the white part?”"),
    _gd(intro="In this problem we find the triangle that shows a half.",
        steps=["1. Look at triangle A. Compare the parts.", "2. Look at triangle B. Compare the parts.", "3. Circle the triangle with equal parts."], tools=[tool("triangle")],
        point="★★ A line from the top to the middle of the bottom makes 2 equal parts.", ell="Point: “top”, “bottom”.", tier2="Fold a paper triangle top to bottom.",
        tell="“Fold in your head. Do the parts match?”", watch="Circling A. Response: “Is the small top part the same size as the rest?”"),
    _gd(intro="In this problem we check if half of the shape is shaded.",
        steps=["1. Count the shaded parts: 2.", "2. Count the white parts: 2.", "3. Move the shaded parts together in your head.", "4. Same size: circle yes."],
        tools=[{"k": "fractionbar", "den": 4, "shaded": 2}, tool("rectangle")],
        point="★★★ The shaded parts do not touch, but together they are the same size as the white part.", ell="Frame: “Yes. The shaded part is the same size as the white part.”",
        tier2="Cut the 4 strips out of paper and move them.", tell="“The shaded parts can be apart.”",
        watch="Saying no because the shaded parts are apart. Response: “Move them together. Are they the same as the white part?”",
        reveals="Sees a half that is not in one piece. Skip if overloaded."),
    _gd(intro="In this problem we check Ahmed. Ahmed says 2 parts is always a half.",
        steps=["1. Count the parts: 2.", "2. Are they the same size? No.", "3. So it is not a half. Circle false."], tools=[tool("rectangle")],
        point="★★★ 2 parts are halves only if they are equal.", ell="Teach “true” (thumbs up) and “false” (thumbs down).", tier2="Cut a paper strip into 2 parts that are not equal.",
        tell="“Look at the picture. Are the parts equal?”", watch="Circling true. Response: “Is the small part the same as the big part?”",
        reveals="Knows equal is needed for a half. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find the circle that shows a half.",
        steps=["Look at both circles.", "Compare the shaded and white parts.", "Circle the circle with equal parts."], tools=[tool("circle")],
        point="Equal parts are halves.", reveals="B. Knows a half is 1 of 2 equal parts.", ell="Read the task aloud once.", tier2="Read aloud; no other help.",
        watch="Circling A. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we check if half of the square is shaded.",
        steps=["Compare the shaded part and the white part.", "Circle yes or no.", "Circle equal or not equal."], tools=[tool("square")],
        point="A corner to corner cut makes a half.", reveals="Yes, equal. Accepts a slant cut and gives the reason “equal”.", ell="Read the task aloud once.",
        tier2="Read aloud; no other help.", watch="Circling no because of the slant line. Note it for tomorrow."),
]): p["guide"] = g


# ---- 26 Nov (qw7): Visual / concrete support card on every problem, warm-up teacher wording and tools
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


HALF = {"k": "fractionbar", "den": 2, "shaded": 1, "labelParts": False}
NOTH = {"k": "fractionbar", "den": 2}


def CHK(what, n_ok, say, tools):
    """cut paper copies, lay one part on the other to check."""
    return S([f"Cut out paper copies of the {what}.", "Cut each one on its line.", f"Lay one part on the other. {n_ok}"],
             [f"Draw the {what}.", "Color one part red and one part blue.", "Ring the ones where the parts are the same size."], say, tools)


add_support(L, {
    "prereq": [
        S(["Fold a paper rectangle once. Open it.", "Touch each part: 1, 2."], ["Draw the rectangle and its line.", "Write 1 and 2 in the parts."], "“1 line makes 2 parts.”", [tool("rectangle"), HALF]),
        S(["Cut a paper square like the picture.", "Lay the small part on the big part.", "They do not match: not the same size."], ["Draw the square.", "Ring the bigger part."],
          "“One part is bigger, so they are not the same size.”", [tool("square"), NOTH]),
        S(["Hold a whole paper circle and a broken piece.", "Put the piece on the circle: it covers only some of it."], ["Draw a whole circle.", "Draw a piece. Ring the whole."],
          "“The whole is all of it. A part is only some of it.”", [tool("circle"), {"k": "fractionbar", "den": 2, "shaded": 2}]),
    ],
    "ido": [
        S(["Cut a real orange or a paper circle in the middle.", "Lay one part on the other: they match."], ["Draw the orange and its line.", "Color one half."],
          "“2 equal parts. Each part is a half.”", [tool("circle"), HALF]),
        S(["Cut a paper circle off the middle, like Eman's cake.", "Lay one part on the other: they do not match."], ["Draw the cake.", "Ring the bigger part."],
          "“2 parts that are not equal are not halves. Eman is wrong.”", [tool("circle"), NOTH]),
    ],
    "wedo": [
        CHK("2 oranges", "Only B matches.", "“B has 2 equal parts, so B is cut in half.”", [tool("circle"), HALF]),
        S(["Fold one paper circle across. Fold another on a slant.", "Open each: the 2 parts match both times."], ["Draw 2 circles.", "Draw a line across one and a slant line in the other."],
          "“Any line through the middle makes 2 equal parts. Both are right.”", [tool("circle"), HALF]),
        CHK("3 shapes", "A and C match. B does not.", "“Fold on the line. If the parts match, they are halves.”", [tool("square"), tool("triangle"), HALF]),
        S(["Cut a paper square like the picture.", "Lay the shaded part on the white part.", "It is smaller: not a half."], ["Draw the square.", "Ring the bigger part."],
          "“The shaded part is smaller than the white part, so it is not half.”", [tool("square"), NOTH]),
    ],
    "youdo": [
        CHK("2 cakes", "Only A matches.", "“A has 2 equal parts.”", [tool("circle"), HALF]),
        CHK("2 chocolate bars", "Only B matches.", "“The line in the middle makes 2 equal parts: B.”", [tool("rectangle"), HALF]),
        S(["Fold a paper square corner to corner.", "Cut on the fold.", "Lay one triangle on the other: they match."], ["Draw the square.", "Draw a line corner to corner. Color one half."],
          "“A slant line can make 2 equal parts too.”", [tool("square"), HALF]),
        CHK("3 circles", "B and C match. A does not.", "“Across or on a slant, equal parts are halves.”", [tool("circle"), HALF]),
        CHK("3 squares", "A and C match. B does not.", "“A small corner is not a half. A and C are.”", [tool("square"), HALF]),
        CHK("2 triangles", "Only B matches.", "“The line from the top to the middle of the bottom makes 2 equal parts.”", [tool("triangle"), HALF]),
        S(["Cut a paper rectangle into the 4 strips.", "Put the 2 shaded strips together.", "Lay them on the 2 white strips: they match."], ["Draw the 4 strips.", "Draw the 2 shaded strips side by side, then the 2 white ones."],
          "“The shaded strips together are the same size as the white strips: half.”", [{"k": "fractionbar", "den": 4, "shaded": 2}, HALF]),
        S(["Cut a paper strip into 2 parts that are not equal.", "Lay one on the other: they do not match."], ["Draw the rectangle.", "Ring the bigger part."],
          "“2 parts are halves only if they are equal. Ahmed is wrong.”", [tool("rectangle"), NOTH]),
    ],
    "exit": [
        CHK("2 circles", "Only B matches.", "“B has 2 equal parts.”", [tool("circle"), HALF]),
        S(["Fold a paper square corner to corner.", "Lay one triangle on the other: they match."], ["Draw the square.", "Color one triangle."],
          "“Corner to corner makes 2 equal parts: half is shaded.”", [tool("square"), HALF]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we add 5 and 3.", steps=["Show 5 fingers.", "Put up 3 more.", "Count all: 8."],
        point="Adding puts 2 parts together: 5 and 3 make 8.", ell="Frame: “5 plus 3 is equal to 8.”", tier2="Count on from 5 with cubes.",
        watch="Writing 2 (takes away). Response: “Plus means put together.”", tools=[{"k": "fingers", "n": 8}, {"k": "partwhole", "whole": 8, "parts": [5, 3]}],
        support=S(["Put 5 red and 3 yellow counters on a ten frame.", "Count all: 8."], ["Draw 5 dots and 3 dots.", "Count all: 8."],
                  "“5 and 3 more is 8.”", [{"k": "tenframe", "count": 8}, {"k": "partwhole", "whole": 8, "parts": [5, 3]}])),
    _gd(intro="In this box we count counters.", steps=["Touch each counter once.", "Say one number for each.", "Write the last number: 9."],
        point="The last number we say tells how many: 9. 1 more makes a full ten frame.", ell="Frame: “There are 9 counters.”", tier2="Put real counters on a ten frame.",
        watch="Counting a counter twice. Response: “Touch each one once.”", tools=[{"k": "tenframe", "count": 9}],
        support=S(["Put 9 counters on a ten frame.", "Move each one as you count: 1 to 9."], ["Draw a ten frame with 9 dots.", "1 square is empty: 9."],
                  "“The last number tells how many: 9.”", [{"k": "tenframe", "count": 9}])),
    _gd(intro="In this box we find the triangle.", steps=["Look at the 3 shapes.", "Find 3 straight sides.", "Circle the triangle."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 sides.”",
        tier2="Trace each shape with a finger. Count the sides.", watch="Circling the square. Response: “Count the sides: 3 or 4?”",
        tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}],
        support=S(["Hold a circle, a square and a triangle block.", "Run a finger round each. Count the sides."], ["Draw a triangle.", "Number its 3 sides."],
                  "“3 sides, 3 corners: a triangle.”", [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}])),
    _gd(intro="In this box we count in 10s.", steps=["Say 10, 20, 30.", "Say the next ten.", "Write 40."],
        point="Counting in 10s adds 1 ten each time: 3 tens, then 4 tens.", ell="Frame: “10, 20, 30, 40.”", tier2="Count bundles of 10 straws.",
        watch="Writing 31. Response: “We count in 10s, not 1s.”", tools=[{"k": "hundred", "multiples": 10, "window": [1, 50]}],
        support=S(["Lay out bundles of 10 straws one at a time: 10, 20, 30.", "Add 1 more bundle: 40."], ["Point down the last column of the hundred square: 10, 20, 30.", "The next one: 40."],
                  "“1 more ten each time: 40.”", [{"k": "bundles", "tens": 4, "ones": 0}, {"k": "hundred", "multiples": 10, "window": [1, 50]}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Halves of shapes are Grade 1 (1.G.A.3)."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# A half is 1 of 2 EQUAL parts: cutting the shape into 2 parts (planned partition: equal, or the unequal non-example)
# first; the built picture of the same halves (fraction circle for round things, fraction bar for bars, the shape's line
# of symmetry for squares and triangles) second; folding paper and laying one part on the other (planned paperfold)
# third. Concrete: the paper fold (or cut circle), visual: the shape drawn with its line and one half coloured.
from lessons import set_best, set_support_tools  # noqa: E402
PT = lambda shape, eq=True, **k: dict({"k": "partition", "shape": shape, "parts": 2, "shade": 1}, **({} if eq else {"unequal": True}), **k)
SY = lambda shape: {"k": "shapes2d", "shape": shape, "show": ["symmetry"]}
FC = lambda: {"k": "fractioncircles", "den": 2, "shaded": 1}
FB = lambda den=2, sh=1: {"k": "fractionbar", "den": den, "shaded": sh}
PFs = lambda **k: dict({"k": "paperfold", "shape": "square", "folds": ["half"], "shade": 1}, **k)
PFr = lambda **k: dict({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, **k)
CIR = lambda eq=True: [PT("circle", eq), FC(), SY("circle")]
SQ = lambda eq=True: [PT("square", eq), SY("square"), PFs()]
RE = lambda eq=True: [PT("rectangle", eq), FB(), PFr()]
TR = lambda eq=True: [PT("triangle", eq), SY("triangle"), PFs(diagonal=True)]
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 5, "count2": 3}, {"k": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8}, {"k": "fingers", "n": 8}],
        [{"k": "tenframe", "count": 9}, {"k": "flashdots", "n": 9, "style": "tenframe", "seconds": 2}, {"k": "fingers", "n": 9}],
        [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"], "hideNames": True}, {"k": "patternblocks", "pieces": ["triangle", "square"]}],
        [{"k": "hundred", "multiples": 10, "window": [1, 50]}, {"k": "bundles", "tens": 4, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "marks": [10, 20, 30, {"at": 40, "show": "?", "answer": 40}]}],
    ],
    "prereq": [
        [PT("rectangle"), SY("rectangle"), PFr()],
        [PT("square", False), SY("square"), PFs()],
        [{"k": "partition", "shape": "circle", "parts": 2, "shade": 2}, {"k": "fractioncircles", "den": 2, "shaded": 2}, FB(2, 2)],
    ],
    "ido": [CIR(), CIR(False)],
    "wedo": [
        CIR(),
        [{"k": "partition", "shape": "circle", "parts": 2, "ways": 2}, FC(), SY("circle")],
        [PT("square", ways=2), SY("square"), PT("triangle")],
        SQ(False),
    ],
    "youdo": [
        CIR(), RE(), [PT("square"), SY("square"), PFs(diagonal=True)], [{"k": "partition", "shape": "circle", "parts": 2, "ways": 2}, FC(), PT("circle", False)],
        [{"k": "partition", "shape": "square", "parts": 2, "ways": 2}, SY("square"), PT("square", False)], TR(),
        [FB(4, 2), {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 2}, PFr(parts=4, shade=2)],
        RE(False),
    ],
    "exit": [CIR(), [PT("square"), SY("square"), PFs(diagonal=True)]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 5, "count2": 3}, {"k": "dotcards", "n": 8, "layout": "line", "parts": [5, 3]}),
        ({"k": "tenframe", "count": 9}, {"k": "tenframe", "count": 9}),
        ({"k": "patternblocks", "pieces": ["triangle", "square"]}, {"k": "shapes2d", "shape": "triangle", "show": ["sides"]}),
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "hundred", "multiples": 10, "window": [1, 50]}),
    ],
    "prereq": [(PFr(shade=0), PT("rectangle", shade=0)), (PT("square", False), SY("square")), ({"k": "partition", "shape": "circle", "parts": 2, "shade": 2}, {"k": "fractioncircles", "den": 2, "shaded": 2})],
    "ido": [(PT("circle"), FC()), (PT("circle", False), SY("circle"))],
    "wedo": [(PT("circle"), FC()), (PT("circle", ways=2), [FC(), SY("circle")]), (PT("square", ways=2), [SY("square"), SY("triangle")]), (PT("square", False), SY("square"))],
    "youdo": [(PT("circle"), FC()), (PFr(), FB()), (PFs(diagonal=True), SY("square")), (PT("circle", ways=2), FC()), (PFs(), SY("square")),
              (PT("triangle"), SY("triangle")), (PFr(parts=4, shade=2), FB(4, 2)), (PFr(unequal=True), PT("rectangle", False))],
    "exit": [(PT("circle"), FC()), (PFs(diagonal=True), SY("square"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 5, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='point', prompt='Point to the triangle.', at=3, correct_when='Points to the triangle (3rd shape)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[30, 40, 50], answer=40, correct_when='Shows the 40 card: 40', tool={'k': 'hundred', 'multiples': 10, 'window': [1, 50]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many parts with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the 2 parts the same size?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No', tool={'k': 'partition', 'shape': 'square', 'parts': 2, 'shade': 1, 'unequal': True}),
        dict(mode='point', prompt='Point to the whole cookie.', at='right', correct_when='Points to the cookie on the right', tool={'k': 'partition', 'shape': 'circle', 'parts': 2, 'shade': 2}),
    ],
    "ido": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the orange cut in half?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. The whole is split into 2 equal parts.', tool={'k': 'partition', 'shape': 'circle', 'parts': 2, 'shade': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Eman right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The parts are not equal.', tool={'k': 'partition', 'shape': 'circle', 'parts': 2, 'shade': 1, 'unequal': True}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the orange that is cut in half.', at=2, correct_when='Points to B', tool={'k': 'partition', 'shape': 'circle', 'parts': 2, 'shade': 1}),
        dict(mode='point', prompt='Point to who is right.', correct_when='Points to both', tool={'k': 'partition', 'shape': 'circle', 'parts': 2, 'ways': 2}),
        dict(mode='point', prompt='Point to the shapes that show a half.', correct_when='Points to A and C', tool={'k': 'partition', 'shape': 'square', 'parts': 2, 'shade': 1, 'ways': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is half of the square shaded?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No', tool={'k': 'partition', 'shape': 'square', 'parts': 2, 'shade': 1, 'unequal': True}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the cake that is cut in half.', at=1, correct_when='Points to A', tool={'k': 'partition', 'shape': 'circle', 'parts': 2, 'shade': 1}),
        dict(mode='point', prompt='Point to the chocolate bar that is cut in half.', at=2, correct_when='Points to B', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the sandwich cut in half?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'partition', 'shape': 'square', 'parts': 2, 'shade': 1}),
        dict(mode='tap', card='word', prompt='Point to the shapes that show a half.', choices=['A', 'B', 'C'], answers=['B', 'C'], correct_when='Points to B and C', tool={'k': 'partition', 'shape': 'circle', 'parts': 2, 'ways': 2}),
        dict(mode='point', prompt='Point to the shapes that show a half.', correct_when='Points to A and C', tool={'k': 'partition', 'shape': 'square', 'parts': 2, 'ways': 2}),
        dict(mode='point', prompt='Point to the triangle that shows a half.', at=2, correct_when='Points to B', tool={'k': 'partition', 'shape': 'triangle', 'parts': 2, 'shade': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is half of the shape shaded?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 2 of the 4 equal parts are shaded: the same size as the white part.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Ahmed right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The 2 parts must be equal.', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1, 'unequal': True}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the circle that shows a half.', at=2, correct_when='Points to B', tool={'k': 'partition', 'shape': 'circle', 'parts': 2, 'shade': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is half of the square shaded?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. The 2 parts are equal.', tool={'k': 'partition', 'shape': 'square', 'parts': 2, 'shade': 1}),
    ],
})
