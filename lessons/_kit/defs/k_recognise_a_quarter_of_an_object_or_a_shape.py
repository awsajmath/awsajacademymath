"""Kindergarten · Recognise a quarter of an object or a shape.
Sources: WRM Year 1 Summer Block 2 (Fractions) Step 5 teaching slides, worksheet, TA pre-teach, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: oranges, cakes, chocolate bars and flat shapes
cut into 4 parts (equal or not equal), some with one part shaded. No fraction symbol yet (WRM: a quarter is judged by
4 equal parts). Uses the half-drawing helpers in k_recognise_a_half_of_an_object_or_a_shape.py. Year build yb29."""
import svg
from lessons import _gd
from defs._cc_b1 import fr, big, choices, vis, w4
from defs._k_w09 import tfn, trk
from defs._yb01 import wcount, wshape, wcmp
from defs.k_recognise_a_half_of_an_object_or_a_shape import one, row, tool, clip, SH, OBJ, YN, TF, EQ, V, H, D, INK, SHADE, _F

CROSS = [(V, 0), (H, 0)]              # up and down + across, through the middle: 4 equal parts
XX = [(D, 0), (-D, 0)]                # corner to corner both ways: 4 equal parts
BAD = [(V, 0.42), (H, -0.38)]         # 4 parts that are not equal


def qpart(shape, cuts, sides):
    """one part (in units) of a shape cut by 2 lines: sides = (+1/-1, +1/-1), one per cut."""
    P = SH[OBJ[shape][0] if shape in OBJ else shape]
    for c, s in zip(cuts, sides):
        P = clip(P, c[0], c[1], s)
    return P


def Q(shape, cuts=CROSS, shade=None, **kw):
    """an item for row(): shape cut by `cuts`; shade = list of (side, side) parts to shade."""
    d = dict(shape=shape, cut=cuts, **kw)
    if shade:
        d["shade"] = [qpart(shape, cuts[:2], s) for s in shade]
    return d


def strips4(shape="rect", eq=True, shade=(), across=False, **kw):
    """a rectangle cut into 4 strips (eq=False: strips not equal); shade = indexes of strips to shade."""
    P = SH[shape]
    if across:
        lo, hi, a = min(p[1] for p in P), max(p[1] for p in P), H
    else:
        lo, hi, a = min(p[0] for p in P), max(p[0] for p in P), V
    w = hi - lo
    cuts_at = [lo + w * f for f in ((0.25, 0.5, 0.75) if eq else (0.12, 0.4, 0.82))]
    # angle V: side = -x - o, so the line x = c has o = -c; angle H: side = y - o, so the line y = c has o = c
    cuts = [(a, (c if across else -c)) for c in cuts_at]
    polys = []
    edges = [lo] + cuts_at + [hi]
    for i in shade:
        Pp = P
        Pp = clip(Pp, a, (edges[i] if across else -edges[i]), 1 if across else -1)
        Pp = clip(Pp, a, (edges[i + 1] if across else -edges[i + 1]), -1 if across else 1)
        polys.append(Pp)
    d = dict(shape=shape, cut=cuts, **kw)
    if polys:
        d["shade"] = polys
    return d


def tri4(size=150, mid=True, write=False):
    """a triangle cut into 4 equal triangles (mid=True: lines join the middles of the sides);
    mid=False: cut by one line up and down and one line across (4 parts that are not equal)."""
    p, w = 12, size
    h = w * 0.87
    A, B, C = (p + w / 2, p), (p, p + h), (p + w, p + h)
    m = lambda u, v: ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2)
    body = f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="white" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    if mid:
        ab, bc, ca = m(A, B), m(B, C), m(C, A)
        body += f'<polygon points="{ab[0]:.1f},{ab[1]:.1f} {bc[0]:.1f},{bc[1]:.1f} {ca[0]:.1f},{ca[1]:.1f}" fill="none" stroke="{INK}" stroke-width="4"/>'
    else:
        yy = p + h * 0.55
        xl, xr = p + w / 2 - (yy - p) / h * w / 2, p + w / 2 + (yy - p) / h * w / 2
        body += (f'<line x1="{A[0]}" y1="{A[1]}" x2="{A[0]}" y2="{p+h}" stroke="{INK}" stroke-width="4"/>'
                 f'<line x1="{xl:.1f}" y1="{yy:.1f}" x2="{xr:.1f}" y2="{yy:.1f}" stroke="{INK}" stroke-width="4"/>')
    s = svg._svg(w + 2 * p, h + 2 * p, body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def lettered(*pics, gap=50):
    """pictures side by side, each with a letter above it (to circle)."""
    import re
    xs, body, x, Hm = [], "", 0, 0
    for i, pc in enumerate(pics):
        w = float(re.search(r'width="([\d.]+)"', pc).group(1)); h = float(re.search(r'height="([\d.]+)"', pc).group(1))
        vb = re.search(r'viewBox="([^"]+)"', pc).group(1)
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', pc)
        body += (f'<text x="{x + w / 2:.0f}" y="30" {_F} font-size="28" font-weight="700" text-anchor="middle">{chr(65 + i)}</text>'
                 f'<svg x="{x:.0f}" y="40" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>')
        x += w + gap; Hm = max(Hm, h)
    return svg._svg(round(x - gap), round(Hm + 44), body).replace('<svg ', '<svg data-write="1" ', 1)


QF = '<p class="frame"><span class="box sm"></span> quarters</p>'

W4, WARM = w4([
    wcount(7),
    wshape("circle", ("square", "tri", "circle"), "the circle (3rd shape)"),
    wcmp("smaller", [16, 12], 12),
    dict(q=f'Count in 10s.{vis(trk([10, 20, 30, None], cell=62, h=58, fs=27))}', a="40", slide="Count in 10s: 10, 20, 30, ___", strand="Count in 10s", when="last week"),
])

L = dict(
    id="K_Recognise_a_quarter_of_an_object_or_a_shape", warm_h=30, check_h=46,
    tools=["shapes2d", "patternblocks", "grid", "counters"],
    grade="Kindergarten",
    title="Recognize a quarter of an object or a shape",
    slug="k-recognise-a-quarter-of-an-object-or-a-shape",  # old title "Recognise a quarter of an object or a shape" (UK spelling): the slug keeps the live URL
    ican="I can tell if an object or a shape is cut into quarters.",
    ccss="1.G.A.3",
    wrm="WRM Year 1 · Summer Block 2 · Step 5",
    warm_domains=["Counting", "Shape", "Compare", "Count in 10s"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Count the parts.{vis(row([strips4("rect", fill="#fff0a8")], size=150, letters=False, write=False))}{big("{B}")}', a="4", slide="Count the parts."),
        dict(q=f'Are the parts equal?{vis(one("square", size=120, cut=BAD, fill="#cdeac0"))}{YN}', a="No", slide="Are the 4 parts the same size?"),
        dict(q=f'Is the circle cut in half?{vis(one("circle", size=120, cut=(V, 0), fill="#fbe3a8"))}{YN}', a="Yes", slide="Is the circle cut in half?"),
    ],
    intro=dict(
        vocab=[("whole", "all of it"), ("equal parts", "parts that are the same size"), ("quarter", "1 of 4 equal parts")],
        svg=one("orange", size=200, cut=CROSS),
        rule="The whole is split into 4 equal parts. Each part is a quarter. There are 4 quarters in a whole.",
        stem="The whole is split into 4 equal parts. This is a quarter because the parts are equal.",
    ),
    ido=[
        dict(prompt="Is the orange split into quarters?", svg=one("orange", size=170, cut=CROSS), work=YN,
             a="Yes. The whole is split into 4 equal parts.",
             notes="DO: Point to the whole orange. Count the parts: 1, 2, 3, 4. ASK: “Are the 4 parts the same size?” SAY: “Yes. 4 equal parts. Each part is a quarter.”"),
        dict(prompt="Ahmed says: “I cut the cake into quarters.” Is Ahmed right? Then circle equal or not equal.", svg=one("cake", size=170, cut=BAD), work=YN + EQ,
             a="No. There are 4 parts, but they are not equal.",
             notes="THINK ALOUD: “I count 4 parts. Is one part bigger? Yes. The parts are not equal, so they are not quarters.”"),
    ],
    wedo=[
        dict(prompt="Circle the squares split into quarters.", svg=row([Q("square"), dict(shape="square", cut=(D, 0)), Q("square", XX)], size=120, per=2),
             a="A and C", notes="ASK for each: “How many parts? Are they equal?” B has only 2 parts: halves. A and C have 4 equal parts."),
        dict(prompt="Circle the circles split into quarters.", svg=row([Q("circle", BAD), Q("circle", XX), dict(shape="circle", cut=(V, 0))], size=120, per=2),
             a="B", notes="A: 4 parts, not equal. B: 4 equal parts, cut on a slant. C: 2 parts. Only B shows quarters."),
        dict(prompt="Is one quarter shaded?", svg=one("circle", size=160, cut=CROSS, shade=[qpart("circle", CROSS, (1, -1))]), work=YN,
             a="Yes. 1 of 4 equal parts is shaded.",
             notes="Count the parts: 4. Equal? Yes. Count the shaded part: 1. “1 of 4 equal parts is a quarter.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the cake cut into 4 equal parts.", svg=row([Q("cake"), Q("cake", BAD)], size=140), a="A"),
        dict(stars=1, prompt="Majid says: “4 parts, so it shows quarters.” Is Majid right?", svg=row([strips4("rect", eq=False, fill="#cdeac0")], size=170, letters=False),
             work=YN, a="No. There are 4 parts, but they are not equal.",),
        dict(stars=1, prompt="Circle the bar split into quarters.", svg=row([strips4("rect", eq=False, fill="#c9764a"), strips4("rect", fill="#c9764a")], size=150, per=1), a="B"),
        dict(stars=2, prompt="Circle the shapes with one quarter shaded.",
             svg=row([Q("circle", shade=[(1, -1)]), Q("circle", shade=[(1, -1), (1, 1)]), dict(shape="circle", cut=(V, 0), shade=1)], size=120, per=2), a="A"),
        dict(stars=2, prompt="Circle the shapes with one quarter shaded.",
             svg=row([Q("square", XX, shade=[(1, 1)]), strips4("square", across=True, shade=(0,)), strips4("square", eq=False, across=True, shade=(0,))], size=120, per=2),
             a="A and B"),
        dict(stars=2, prompt="Count the quarters.", svg=one("circle", size=150, cut=CROSS, fill="#fbe3a8"), work=QF, a="4"),
        dict(stars=3, prompt="Wafa says: “This triangle is not cut into quarters.” Is Wafa right?", svg=tri4(), work=YN,
             a="No. The 4 small triangles are equal, so they are quarters."),
        dict(stars=3, prompt="True or false? This triangle is cut into quarters.", svg=tri4(mid=False), work=TF,
             a="False. There are 4 parts, but they are not equal."),
    ],
    exit=[
        dict(wide=True, prompt="Circle the shape split into quarters.", svg=row([Q("square", BAD), Q("square")], size=130), a="B"),
        dict(wide=True, prompt="How many equal parts are in quarters? Circle.", work=choices([2, 4]), a="4"),
    ],
)
L["student_intro"] = "In this lesson we will find out if a whole is cut into quarters. A quarter is 1 of 4 equal parts."

# ---------- Guide D (Y1 Sum B2 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 2 · Step 5 · Recognize a quarter of an object or a shape"
L["guide_url"] = "https://drive.google.com/file/d/1n2Sl-IyggVksHRF5CdwFyVI0zPQ7CV-k/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A quarter is 1 of 4 equal parts of a whole: “The whole is split into 4 equal parts. This is a quarter because the parts are equal.”</p>
<div class="dnm"><b>Do not miss:</b> 4 parts is not enough. The 4 parts must be the same size. A cut across, up and down, or corner to corner can all make quarters.</div>
<h4>Key model</h4><p>Paper circles and squares folded in half, then in half again: 4 equal parts.</p>
<h4>Avoid</h4><p>The fraction symbol, “divide by 4”, and calling 2 parts a quarter.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), shape (last term), compare (last month), count in 10s (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count 4 parts.</li><li>Equal or not equal parts.</li><li>Recognize a half: 2 equal parts.</li></ul>
<div class="dnm"><b>Gate:</b> if equal parts is not secure, stay here. Run the instructional assistant pre-teach: cut an apple into 4 equal parts and a doughnut into 4 parts that are not equal. “Which shows quarters? Why?”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all of it</li><li><b>equal parts</b> = parts that are the same size</li><li><b>quarter</b> = 1 of 4 equal parts</li></ul>
<h4>Teacher words</h4><ul><li>“How many parts is the whole split into?”</li><li>“Are all 4 parts equal? How do you know?”</li><li>“Fold it in half, then in half again.”</li></ul>
<h4>Routine</h4><p>Fold it, check the parts are equal, count 4, say “a quarter”. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Show a whole orange cut into 4 equal parts.</li><li>Count the parts: 4. Are they equal? Yes: each part is a quarter.</li><li>Ahmed's cake: 4 parts that are not equal. Not quarters.</li></ol>
<h4>Watch for</h4><ul><li><b>“4 parts = quarters”:</b> “Are the 4 parts equal? A quarter needs equal parts.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A counts the parts. B says “equal” or “not equal”. Together: “quarters” or “not quarters”. Swap.</p>
<h4>Watch for</h4><ul><li><b>Only the cross counts:</b> “Corner to corner also makes 4 equal parts.”</li><li><b>Calls 2 parts a quarter:</b> “How many equal parts for quarters? 4, not 2.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep paper shapes to fold on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: 4 equal parts are quarters; 4 parts that are not equal are not. Leave the ★★★ triangles until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>B: picks the square with 4 equal parts.</li><li>4: knows quarters are 4 equal parts.</li></ul>
<h4>Show call</h4><p>Show the triangle cut by one line up and down and one line across: “Is it in quarters?” (No. The 4 parts are not equal.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The whole is split into 4 equal parts.” “This is a quarter because the parts are equal.” “This is not a quarter because the parts are not equal.”</p><h4>Support</h4><p>Paper circles and squares to fold; scissors.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “There are ___.” “___ is smaller.”",
    tier2="Read every box aloud. Touch each counter once; trace each shape; find both numbers on a number track; count in 10s on a number track.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the parts.", steps=["Touch each part.", "Count: 1, 2, 3, 4.", "Write 4."], tools=[tool("rectangle")],
        point="Lines split a whole into parts.", say="“How many parts?”", ell="Touch and count aloud together.",
        tier2="Give a paper strip folded into 4.", watch="Counting the lines (3). Response: “Touch the parts, not the lines.”"),
    _gd(intro="In this problem we check if the parts are equal.", steps=["Look at the 4 parts.", "Is one part bigger?", "Circle yes or no."], tools=[tool("square")],
        point="Equal means the same size.", say="“Are the parts the same size?”", ell="Show “same size” with 2 level hands.",
        tier2="Cut the parts out of paper and lay them on top of each other.", watch="Saying yes because there are 4 parts. Response: “Is one part bigger?”",
        stuck="Gate: if equal parts is shaky, run the instructional assistant pre-teach (apple and doughnut) first."),
    _gd(intro="In this problem we check if the circle is cut in half.", steps=["Count the parts: 2.", "Are they equal? Yes.", "Circle yes."], tools=[tool("circle")],
        point="A half is 1 of 2 equal parts.", say="“2 equal parts: is it a half?”", ell="Frame: “It is cut in half.”",
        tier2="Fold a paper circle once.", watch="Saying no. Response: “Fold it. Do the parts match?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: whole, equal parts, quarter.",
                       point="A quarter is 1 of 4 equal parts. Fold in half, then in half again: the 4 parts match, so each is a quarter.",
                       ell="Pre-teach 3 words: whole, equal parts, quarter. Point to the whole orange, then to each quarter.",
                       student="“The whole is split into 4 equal parts. There are 4 quarters in a whole.” Rehearse: choral, partner, on your own.",
                       tier2="Model first: fold a paper square in half, then in half again. Open it: 4 equal parts.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we check if the orange is in quarters.", tools=[tool("circle")],
        steps=["Point to the whole orange.", "Count the parts: 1, 2, 3, 4.", "Ask: “Are the parts equal?”", "Say: “Yes. 4 equal parts. Each part is a quarter.”"],
        point="4 equal parts: each part is a quarter, because the parts are the same size.", say="“The whole is split into 4 equal parts.”",
        student="“There are 4 quarters in a whole.”", ell="Say “quarter” and point to each part; students echo.",
        tier2="Fold a paper circle in half, then in half again.", watch="Saying 2 quarters. Response: “Count the parts: 1, 2, 3, 4.”"),
    _gd(intro="In this problem we check Ahmed. Ahmed says the cake is in quarters.", tools=[tool("circle")],
        steps=["Count the parts: 4.", "Ask: “Are the parts equal?”", "No: one part is bigger.", "Say: “Not equal, so not quarters.”"],
        point="4 parts is not enough: they must be equal to be quarters.", say="“Is one part bigger?”", student="“No. The parts are not equal.”",
        ell="Teach “equal” (2 hands level) and “not equal” (hands at different heights).",
        tier2="Cut a paper circle off-center into 4; the parts do not match.", watch="Saying yes because there are 4 parts. Response: “Are the 4 parts equal?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the squares in quarters.", tools=[tool("square")],
        steps=["Count the parts in each square.", "Are they equal?", "Circle the squares with 4 equal parts."],
        point="Quarters can be cut with a cross or corner to corner: both make 4 equal parts.", say="“How many parts? Are they equal?”",
        student="“A and C show quarters.”", ell="Partners point and say “4 equal parts” or “not quarters”.", tier2="Fold paper squares both ways.",
        watch="Circling B. Response: “Count the parts. 2 parts is a half.”"),
    _gd(intro="In this problem we find the circle in quarters.", tools=[tool("circle")],
        steps=["Circle A: 4 parts, are they equal?", "Circle B: 4 parts, are they equal?", "Circle C: how many parts?", "Circle B."],
        point="Judge by equal parts, not by the direction of the lines.", say="“Are all 4 parts the same size?”", student="“B shows quarters because the parts are equal.”",
        ell="Frame: “___ shows quarters.”", tier2="Look at one circle at a time; cover the others.",
        watch="Circling A. Response: “Is one part of A bigger?”"),
    _gd(intro="In this problem we check if one quarter is shaded.", tools=[tool("circle")],
        steps=["Count the parts: 4.", "Are they equal? Yes.", "Count the shaded parts: 1.", "Circle yes."],
        point="1 of 4 equal parts is one quarter.", say="“How many parts are shaded?”", student="“1 of 4 equal parts is shaded.”",
        ell="Point: “shaded”, “white”.", tier2="Color 1 part of a folded paper circle.", watch="Circling no. Response: “4 equal parts. 1 is shaded. That is a quarter.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the cake cut into 4 equal parts.", tools=[tool("circle")],
        steps=["Count the parts in each cake.", "Are they equal?", "Circle the cake with 4 equal parts."],
        point="Equal parts are quarters.", tell="“Look for 4 parts that are the same size.”", ell="Frame: “A is cut into 4 equal parts.”",
        tier2="Forced choice: point to A or B.", watch="Circling B. Response: “Is one part of B bigger?”"),
    _gd(intro="In this problem we check Majid. Majid says 4 parts are quarters.", tools=[tool("rectangle")],
        steps=["Count the parts: 4.", "Are they equal? No.", "So Majid is not right.", "Circle no."],
        tell="“Count the parts. Then check: are they equal?”", point="Quarters must be 4 EQUAL parts. Counting 4 is not enough.", say="“Are the 4 parts the same size?”",
        student="“Majid is not right. The parts are not equal.”", ell="Thumbs up for right, down for not right.", tier2="Cut a paper strip into 4 parts that are not equal.",
        watch="Agreeing with Majid. Response: “Is the thin part the same as the wide part?”"),
    _gd(intro="In this problem we find the bar split into quarters.", tools=[tool("rectangle")],
        steps=["Count the parts in each bar: 4.", "Are they equal?", "Circle the bar with 4 equal parts."],
        point="Strips can be quarters too, if all 4 are the same size.", tell="“Both have 4 parts. Look at the sizes.”", ell="Point: “thin”, “wide”.",
        tier2="Lay a paper strip folded into 4 on each bar.", watch="Circling A. Response: “Are the strips in A the same size?”"),
    _gd(intro="In this problem we find one quarter shaded.", tools=[tool("circle")],
        steps=["Count the equal parts.", "Count the shaded parts.", "1 of 4 equal parts? Circle it."],
        point="★★ One quarter is 1 of 4 equal parts. 2 of 4 is a half, not a quarter.", tell="“Check 2 things: 4 equal parts, and 1 shaded.”",
        ell="Frame: “1 of 4 equal parts is shaded.”", tier2="Check one circle at a time.", watch="Circling B. Response: “How many parts are shaded in B?”"),
    _gd(intro="In this problem we find one quarter shaded in squares.", tools=[tool("square")],
        steps=["Count the parts in each square.", "Are they equal?", "Is 1 part shaded?", "Circle each one that shows a quarter."],
        point="★★ Quarters can be triangles or strips, as long as the 4 parts are equal.", tell="“There can be more than 1 answer.”",
        ell="Frame: “___ shows one quarter.”", tier2="Give paper squares to fold both ways.", watch="Circling C. Response: “Is the shaded strip in C the same size as the others?”"),
    _gd(intro="In this problem we count the quarters in a whole.", tools=[tool("circle")],
        steps=["Touch each part.", "Count: 1, 2, 3, 4.", "Write 4."],
        point="★★ There are 4 quarters in a whole.", tell="“Count every part once.”", ell="Frame: “There are 4 quarters in a whole.”",
        tier2="Fold and count paper quarters.", watch="Writing 2. Response: “Touch and count every part.”"),
    _gd(intro="In this problem we check Wafa. Wafa says the triangle is not in quarters.", tools=[tool("triangle"), {"k": "patternblocks"}],
        steps=["Count the small triangles: 4.", "Are they the same size? Yes.", "So they are quarters. Circle no."],
        point="★★★ 4 equal small triangles are quarters, even if the middle one is upside down.", tell="“Look at all 4 small triangles.”",
        ell="Frame: “Wafa is not right. The 4 parts are equal.”", tier2="Use 4 green triangle pattern blocks to cover a big triangle.",
        watch="Agreeing with Wafa. Response: “Turn the middle one. Is it the same as the others?”", reveals="Sees equal parts in any position. Skip if overloaded."),
    _gd(intro="In this problem we check if the triangle is in quarters.", tools=[tool("triangle")],
        steps=["Count the parts: 4.", "Are they equal? No: the bottom parts are bigger.", "Circle false."],
        point="★★★ 4 parts that are not equal are not quarters.", tell="“Compare the top parts and the bottom parts.”",
        ell="Teach “true” (thumbs up) and “false” (thumbs down).", tier2="Cut a paper triangle the same way and compare.",
        watch="Circling true. Response: “Is the top part the same size as the bottom part?”", reveals="Checks equal, not only 4. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find the square split into quarters.", tools=[tool("square")],
        steps=["Count the parts.", "Check: equal?", "Circle the square with 4 equal parts."],
        point="Judge by 4 equal parts.", reveals="B. Judges by equal parts, not only by 4 parts.", ell="Read the task aloud once.",
        tier2="Read aloud; no other help.", watch="Circling A. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we say how many equal parts make quarters.", tools=[tool("circle")],
        steps=["Think: a quarter is 1 of how many equal parts?", "Circle 4."],
        point="Quarters are 4 equal parts.", reveals="4. Students who circle 2 mix up half and quarter.", ell="Read the question aloud once.",
        tier2="Read aloud; no other help.", watch="Circling 2. Note it for tomorrow."),
]): p["guide"] = g


# ---- 26 Nov additions: visual / concrete support card on every problem, warm-up teacher wording and tools
FB = lambda sh=0: {"k": "fractionbar", "den": 4, "shaded": sh, "bars": 1}


def _rq(what, ok, shaded=None, n=4):
    """support: is it in quarters? (ok: 4 equal parts)."""
    con = [f"Give a paper copy of the {what}. Cut out the parts.", "Lay the parts on top of each other.",
           ("They all match: 4 equal parts, quarters." if ok else ("Only 2 parts: halves, not quarters." if n == 2 else "They do not match: not equal, not quarters."))]
    vis = ["Count the parts on the picture.", ("Fold lines go through the middle: the parts match." if ok else "Ring the part that is bigger or smaller."),
           ("1 of 4 equal parts is a quarter." if ok else "Not 4 equal parts: not quarters.")]
    if shaded:
        vis[2] = f"{shaded} of 4 equal parts is shaded" + (": one quarter." if shaded == 1 else ": that is not one quarter.")
    say = "“4 equal parts. Each part is a quarter.”" if ok else ("“2 parts is a half, not a quarter.”" if n == 2 else "“4 parts, but not equal. Not quarters.”")
    return dict(concrete=con, visual=vis, say=say, ideas="Fold a paper circle or square in half, then in half again, to make true quarters to compare.",
                tools=[FB(shaded or 0), {"k": "shapes2d", "shape": "circle" if what in ("circle", "orange", "cake") else ("triangle" if what == "triangle" else "square"), "show": ["symmetry"]}])


def _pick(what, letters, desc):
    """support: circle the pictures that show quarters."""
    return dict(concrete=[f"Give paper copies of {', '.join(letters)}.", "Cut each one along its lines and stack the parts.", desc],
                visual=["Write the number of parts under each picture.", "Check the sizes: same or not?", "Circle the ones with 4 equal parts."],
                say="“Quarters are 4 EQUAL parts. 4 parts is not enough.”", tools=[FB(1), FB(0)])


_SUP = {
    "prereq": [dict(concrete=["Fold a paper strip in half, then in half again.", "Open it: count the parts, 1, 2, 3, 4."], visual=["Touch each part, not the lines.", "Write 4."],
                    say="“3 lines make 4 parts.”", tools=[FB(0)]),
               _rq("square", False), _rq("circle", False, n=2) | dict(say="“2 equal parts: a half.”", concrete=["Fold a paper circle once.", "Open it: 2 parts that match.", "It is cut in half."])],
    "ido": [_rq("orange", True), _rq("cake", False)],
    "wedo": [_pick("squares", ["A", "B", "C"], "A and C: 4 parts that match. B: 2 parts, a half."),
             _pick("circles", ["A", "B", "C"], "B: 4 parts that match. A: not equal. C: 2 parts."),
             _rq("circle", True, shaded=1)],
    "youdo": [_pick("cakes", ["A", "B"], "A: 4 parts that match. B: parts not equal."), _rq("bar", False),
              _pick("bars", ["A", "B"], "B: 4 strips that match. A: strips of different sizes."),
              _pick("circles", ["A", "B", "C"], "A: 1 of 4 equal parts shaded. B: 2 shaded. C: a half."),
              _pick("squares", ["A", "B", "C"], "A and B: 1 of 4 equal parts shaded. C: strips not equal."),
              dict(concrete=["Fold a paper circle into quarters.", "Cut the 4 parts out.", "Count them: 4 quarters make the whole."],
                   visual=["Touch and count each part.", "Write 4."], say="“There are 4 quarters in a whole.”", tools=[FB(4)]),
              dict(_rq("triangle", True), concrete=["Cover a big triangle with 4 green triangle pattern blocks.", "Turn the middle one: it is the same.", "4 equal parts: Wafa is not right."],
                   tools=[{"k": "patternblocks", "pieces": ["triangle", "triangle", "triangle", "triangle"]}, {"k": "shapes2d", "shape": "triangle"}]),
              _rq("triangle", False)],
    "exit": [_pick("squares", ["A", "B"], "B: 4 parts that match. A: not equal."),
             dict(concrete=["Fold a paper square in half, then in half again.", "Count the parts: 4."], visual=["Draw a square with a + through the middle.", "Count: 4 equal parts."],
                  say="“Quarters: 4 equal parts. Halves: 2.”", tools=[FB(1)])],
}
for _sec, _lst in _SUP.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we count counters on a ten frame.", steps=["Count the top row: 5.", "Count on: 6, 7.", "Write 7."], point="5 and 2 more is 7.",
        ell="Frame: “There are 7 counters.”", tier2="Real counters on a ten frame.", watch="Counting empty boxes. Response: “Count only the counters.”",
        tools=[{"k": "tenframe", "count": 7}],
        support=dict(concrete=["Put 7 counters on a ten frame.", "Count on from 5: 6, 7."], visual=["Cross each dot as you count."], say="“5 and 2 more is 7.”", tools=[{"k": "tenframe", "count": 7}])),
    _gd(intro="In this box we find the circle.", steps=["Look at each shape.", "Find the round one.", "Circle it."], point="A circle is round with no corners.",
        ell="Frame: “This is a circle.”", tier2="Trace real shapes.", watch="Circling the square. Response: “Does it have corners?”",
        tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "hideNames": True}],
        support=dict(concrete=["Give a square, triangle and circle block.", "Feel for corners.", "No corners: circle."], visual=["Dot each corner. No dots: circle."],
                     say="“A circle is round.”", tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["vertices"]}])),
    _gd(intro="In this box we find the smaller number.", steps=["Read 16 and 12.", "Both have 1 ten. Compare the ones: 6 and 2.", "Circle 12."],
        point="12 comes before 16 when we count, so 12 is smaller.", ell="Frame: “12 is smaller than 16.”", tier2="Find both on a number track.",
        watch="Circling 16. Response: “Which comes first when we count?”", tools=[{"k": "compare", "a": 16, "b": 12}],
        support=dict(concrete=["Make 16 and 12 with a full ten frame and loose counters.", "Compare the loose counters: 6 and 2.", "12 has fewer: it is smaller."],
                     visual=["Ring 12 and 16 on a track.", "12 comes first."], say="“12 is smaller than 16.”",
                     tools=[{"k": "compare", "a": 16, "b": 12}, {"k": "numbertrack", "from": 10, "to": 17}])),
    _gd(intro="In this box we count in 10s.", steps=["Read 10, 20, 30.", "Add 1 more ten.", "Write 40."], point="Counting in 10s adds a whole ten each time: 30 and 10 more is 40.",
        ell="Frame: “After 30 comes 40.”", tier2="Put out ten rods one at a time.", watch="Writing 31. Response: “1 more ten, not 1 more one.”",
        tools=[{"k": "hundred", "window": [1, 50], "shade": [10, 20, 30]}],
        support=dict(concrete=["Put out 3 ten rods: 10, 20, 30.", "Add 1 more rod: 40."], visual=["Point down the 10s column of a hundred square.", "The next one: 40."],
                     say="“10, 20, 30, 40.”", tools=[{"k": "bundles", "tens": 4, "ones": 0}, {"k": "hundred", "window": [1, 50], "shade": [10, 20, 30]}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Quarters of shapes are Grade 1 (1.G.A.3)."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# A quarter is 1 of 4 EQUAL parts: cutting the shape into 4 (planned partition: equal, several ways, or the unequal
# non-example) first; the built picture of quarters (fraction circle in 4 for round things, fraction bar in 4 for bars,
# a 2 by 2 grid for a square, 4 pattern-block triangles for a triangle) second; folding paper in half and in half again
# (planned paperfold) third.
from lessons import set_best, set_support_tools  # noqa: E402
PT = lambda shape, eq=True, shade=1, **k: dict({"k": "partition", "shape": shape, "parts": 4, "shade": shade}, **({} if eq else {"unequal": True}), **k)
FC = lambda sh=1: {"k": "fractioncircles", "den": 4, "shaded": sh}
FB = lambda sh=1: {"k": "fractionbar", "den": 4, "shaded": sh}
GR = {"k": "grid", "cols": 2, "rows": 2}
TRI = {"k": "patternblocks", "pieces": ["triangle", "triangle", "triangle", "triangle"]}
PFs = lambda **k: dict({"k": "paperfold", "shape": "square", "folds": ["half", "half"], "shade": 1}, **k)
PFr = lambda **k: dict({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, **k)
BUILT = {"circle": FC, "rectangle": FB, "square": lambda sh=1: GR, "triangle": lambda sh=1: TRI}
Q = lambda shape, eq=True, sh=1, **k: [PT(shape, eq, sh, **k), BUILT[shape](sh), PFr(shade=sh) if shape == "rectangle" else PFs(shade=sh)]
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 7}, {"k": "flashdots", "n": 7, "style": "tenframe", "seconds": 2}, {"k": "fingers", "n": 7}],
        [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["vertices"], "hideNames": True}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "compare", "a": 16, "b": 12}, {"k": "tenframe", "count": 12, "frames": 2}, {"k": "numbertrack", "from": 10, "to": 17, "marker": 12}],
        [{"k": "hundred", "window": [1, 50], "shade": [10, 20, 30], "hide": [40]}, {"k": "rod", "n": 4}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "marks": [10, 20, 30, {"at": 40, "show": "?", "answer": 40}]}],
    ],
    "prereq": [
        Q("rectangle", sh=0),
        Q("square", False, 0),
        [{"k": "partition", "shape": "circle", "parts": 2, "shade": 1}, {"k": "fractioncircles", "den": 2, "shaded": 1}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}],
    ],
    "ido": [Q("circle", sh=0), Q("circle", False, 0)],
    "wedo": [
        [PT("square", ways=2, shade=0), GR, {"k": "partition", "shape": "square", "parts": 2, "shade": 0}],
        [PT("circle", shade=0), FC(0), PT("circle", False, 0)],
        Q("circle"),
    ],
    "youdo": [
        [PT("circle", shade=0), FC(0), PT("circle", False, 0)],
        Q("rectangle", False, 0),
        [PT("rectangle", shade=0), FB(0), PT("rectangle", False, 0)],
        [PT("circle"), FC(1), FC(2)],
        [PT("square", ways=2), GR, PT("rectangle", False)],
        [PT("circle", shade=4), FC(4), PFs(shade=4)],
        [PT("triangle", shade=0), TRI, {"k": "shapes2d", "shape": "triangle"}],
        Q("triangle", False, 0),
    ],
    "exit": [[PT("square", shade=0), GR, PT("square", False, 0)], [PT("square", shade=0), PFs(shade=0), {"k": "partition", "shape": "square", "parts": 2, "shade": 0}]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 7}, {"k": "dotcards", "n": 7, "layout": "frame"}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["vertices"]}),
        ({"k": "tenframe", "count": 16, "frames": 2}, {"k": "numbertrack", "from": 10, "to": 17, "marker": 12}),
        ({"k": "rod", "n": 4}, {"k": "hundred", "window": [1, 50], "shade": [10, 20, 30]}),
    ],
    "prereq": [(PFr(shade=0), FB(0)), (PT("square", False, 0), {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}),
               ({"k": "partition", "shape": "circle", "parts": 2, "shade": 0}, {"k": "fractioncircles", "den": 2, "shaded": 0})],
    "ido": [(PT("circle", shade=0), FC(0)), (PT("circle", False, 0), {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]})],
    "wedo": [(PFs(shade=0), [GR, {"k": "partition", "shape": "square", "parts": 2, "shade": 0}]), (PT("circle", shade=0), [FC(0), PT("circle", False, 0)]), (PT("circle"), FC(1))],
    "youdo": [(PT("circle", shade=0), [FC(0), PT("circle", False, 0)]), (PT("rectangle", False, 0), FB(0)), (PFr(shade=0), [FB(0), PT("rectangle", False, 0)]),
              (PT("circle"), [FC(1), FC(2)]), (PFs(), [GR, PT("rectangle", False)]), (PT("circle", shade=4), FC(4)), (TRI, PT("triangle", shade=0)),
              (PT("triangle", False, 0), {"k": "shapes2d", "shape": "triangle", "show": ["symmetry"]})],
    "exit": [(PFs(shade=0), [GR, PT("square", False, 0)]), (PFs(shade=0), GR)],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='point', prompt='Point to the circle.', at=3, correct_when='Points to the circle (3rd shape)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'show': ['vertices'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[16, 12], answer=12, correct_when='Points to or taps 12: 12', tool={'k': 'compare', 'a': 16, 'b': 12}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[30, 40, 50], answer=40, correct_when='Shows the 40 card: 40', tool={'k': 'hundred', 'window': [1, 50], 'shade': [10, 20, 30], 'hide': [40]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many parts with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 4, 'shade': 0}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the parts equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No', tool={'k': 'partition', 'shape': 'square', 'parts': 4, 'shade': 0, 'unequal': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the circle cut in half?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'partition', 'shape': 'circle', 'parts': 2, 'shade': 1}),
    ],
    "ido": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the orange split into quarters?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. The whole is split into 4 equal parts.', tool={'k': 'partition', 'shape': 'circle', 'parts': 4, 'shade': 0}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Ahmed right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. There are 4 parts, but they are not equal.', tool={'k': 'partition', 'shape': 'circle', 'parts': 4, 'shade': 0, 'unequal': True}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the squares split into quarters.', correct_when='Points to A and C', tool={'k': 'partition', 'shape': 'square', 'parts': 4, 'shade': 0, 'ways': 2}),
        dict(mode='point', prompt='Point to the circles split into quarters.', at=2, correct_when='Points to B', tool={'k': 'partition', 'shape': 'circle', 'parts': 4, 'shade': 0}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is one quarter shaded?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 1 of 4 equal parts is shaded.', tool={'k': 'partition', 'shape': 'circle', 'parts': 4, 'shade': 1}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the cake cut into 4 equal parts.', at=1, correct_when='Points to A', tool={'k': 'partition', 'shape': 'circle', 'parts': 4, 'shade': 0}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Majid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. There are 4 parts, but they are not equal.', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 4, 'shade': 0, 'unequal': True}),
        dict(mode='point', prompt='Point to the bar split into quarters.', at=2, correct_when='Points to B', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 4, 'shade': 0}),
        dict(mode='point', prompt='Point to the shapes with one quarter shaded.', at=1, correct_when='Points to A', tool={'k': 'partition', 'shape': 'circle', 'parts': 4, 'shade': 1}),
        dict(mode='point', prompt='Point to the shapes with one quarter shaded.', correct_when='Points to A and B', tool={'k': 'partition', 'shape': 'square', 'parts': 4, 'shade': 1, 'ways': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many quarters with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'partition', 'shape': 'circle', 'parts': 4, 'shade': 4}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Wafa right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The 4 small triangles are equal, so they are quarters.', tool={'k': 'partition', 'shape': 'triangle', 'parts': 4, 'shade': 0}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. There are 4 parts, but they are not equal.', tool={'k': 'partition', 'shape': 'triangle', 'parts': 4, 'shade': 0, 'unequal': True}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the shape split into quarters.', at=2, correct_when='Points to B', tool={'k': 'partition', 'shape': 'square', 'parts': 4, 'shade': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'partition', 'shape': 'square', 'parts': 4, 'shade': 0}),
    ],
})
