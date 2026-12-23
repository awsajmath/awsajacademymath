"""Kindergarten · Equal parts. Custom lesson, L8 build 3 (Tim, 12 Dec: "Build all 4 as shown"; mockup
/mnt/project-files/large/L8/build3/1-k-equal-parts.png). K has no fractions standard: this pre-teaches 1.G.A.3
(nearest K code K.G.B.6) and is the K step of the equal parts ladder, before the K half and fourth lessons and G1
Equal and unequal parts. One lesson for shapes and shared groups (Tim's choice 1): equal parts are the same size,
equal groups have the same number. Numbers within 10. The word "half" is never used: that is the next lesson.
Beyond the K standards, so it carries the Enrichment badge (like the K half lessons) and lives in the K intervention
pathway and as a support lesson for G1 week 16 (Tim's choice 2a). K-3 steps: Make it, See it, Write it.
Shape pictures: the cut-shape helpers of k_recognise_a_half_of_an_object_or_a_shape.py; plates of dates are our own."""
import svg
from lessons import _gd
from defs._cc_b1 import big, vis, w4
from defs._k_w09 import tfn, trk
from defs.k_number_bonds_to_10 import wshapes
from defs.k_recognise_a_half_of_an_object_or_a_shape import one, row, SH

INK = "#222"
_F = 'font-family="Andika, sans-serif"'
YN = '<p class="choices"><span class="ch">Yes</span><span class="ch">No</span></p>'
EQ = '<p class="choices"><span class="ch">equal</span><span class="ch">not equal</span></p>'
V, H = 90, 0
GREEN, RED = "#2e8b3a", "#d62828"


def _plate(cx, cy, n, R=62, name=None):
    """a plate (two circles) with n dates on it, in up to 2 rows."""
    b = (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="white" stroke="{INK}" stroke-width="3.5"/>'
         f'<circle cx="{cx}" cy="{cy}" r="{R - 9}" fill="none" stroke="#999" stroke-width="2"/>')
    per = n if n <= 3 else (n + 1) // 2
    rows_ = [per, n - per] if n > 3 else [n]
    gap = 26
    for r, k in enumerate(rows_):
        y = cy + (r - (len(rows_) - 1) / 2) * 34
        for i in range(k):
            x = cx + (i - (k - 1) / 2) * gap
            b += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="10" ry="15" fill="#7b3f12" stroke="{INK}" stroke-width="2"/>'
    if name:
        b += f'<text x="{cx}" y="{cy + R + 30}" {_F} font-size="26" font-weight="700" text-anchor="middle">{name}</text>'
    return b


def plates(a, b_, names=None, R=62, gap=50, write=False, fruit="date"):
    """2 plates side by side with a and b_ dates (or fruit="grape")."""
    W = 4 * R + gap + 16
    Hh = 2 * R + 16 + (40 if names else 0)
    body = _plate(8 + R, 8 + R, a, R, names and names[0]) + _plate(8 + 3 * R + gap, 8 + R, b_, R, names and names[1])
    if fruit == "grape":                          # round and purple, so they are not dates
        body = body.replace('rx="10" ry="15" fill="#7b3f12"', 'rx="12" ry="12" fill="#7d4bb0"')
    s = svg._svg(W, Hh, body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def mark(ok, x, y):
    """a big green tick or red cross."""
    if ok:
        return f'<path d="M{x - 18} {y} l12 14 l26 -30" fill="none" stroke="{GREEN}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    return (f'<path d="M{x - 16} {y - 16} l32 32 M{x + 16} {y - 16} l-32 32" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>')


def learn_pic():
    """equal (left) and not equal (right): a cut square and 2 plates each."""
    import re
    inner = lambda s: re.sub(r'^<svg[^>]*>|</svg>$', '', s)
    dim = lambda s: (float(re.search(r'width="([\d.]+)"', s).group(1)), float(re.search(r'height="([\d.]+)"', s).group(1)))
    sq1, sq2 = one("square", size=120, cut=(V, 0), fill="#cfe3f7"), one("square", size=120, cut=(V, 0.55), fill="#ffd9b0")
    p1, p2 = plates(3, 3, R=46, gap=16), plates(4, 2, R=46, gap=16)
    (ws, hs), (wp, hp) = dim(sq1), dim(p1)
    colw = max(ws, wp) + 50
    b = (f'<text x="{colw / 2}" y="28" {_F} font-size="28" font-weight="700" fill="{GREEN}" text-anchor="middle">equal</text>'
         f'<text x="{colw * 1.5 + 30}" y="28" {_F} font-size="28" font-weight="700" fill="{RED}" text-anchor="middle">not equal</text>'
         f'<line x1="{colw + 15}" y1="10" x2="{colw + 15}" y2="{48 + hs + hp + 20}" stroke="#999" stroke-width="2" stroke-dasharray="6 6"/>')
    for k, (sq, pl, ok) in enumerate(((sq1, p1, True), (sq2, p2, False))):
        x0 = k * (colw + 30)
        b += f'<svg x="{x0 + (colw - 50 - ws) / 2:.0f}" y="40" width="{ws}" height="{hs}" viewBox="0 0 {ws} {hs}">{inner(sq)}</svg>'
        b += mark(ok, x0 + colw - 30, 40 + hs / 2)
        b += f'<svg x="{x0 + (colw - 50 - wp) / 2:.0f}" y="{50 + hs}" width="{wp}" height="{hp}" viewBox="0 0 {wp} {hp}">{inner(pl)}</svg>'
        b += mark(ok, x0 + colw - 30, 50 + hs + hp / 2)
    return svg._svg(2 * colw + 30, 60 + hs + hp, b)


def msw(a, b_, names=("Sara", "Omar")):
    """the We Do picture: 1 Make it (counters), 2 See it (plates), 3 Write it."""
    W, Hh = 250, 200
    head = lambda x, t, col: f'<text x="{x + W / 2}" y="30" {_F} font-size="22" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    b = ""
    cols = [("1 · MAKE IT", "#fff6e5", "#b36b00"), ("2 · SEE IT", "#eaf3fb", "#1f4e8c"), ("3 · WRITE IT", "#eaf7ea", "#2e7d32")]
    for k, (t, bg, fg) in enumerate(cols):
        x = k * (W + 16)
        b += f'<rect x="{x + 2}" y="2" width="{W}" height="{Hh}" rx="10" fill="{bg}" stroke="{fg}" stroke-width="2.4"/>' + head(x, t, fg)
    for i in range(a + b_):                               # Make it: the counters to share
        cx, cy = 44 + (i % 4) * 54, 72 + (i // 4) * 50
        b += f'<circle cx="{cx}" cy="{cy}" r="19" fill="#e74c3c" stroke="{INK}" stroke-width="2"/>'
    b += f'<text x="{2 + W / 2}" y="{Hh - 16}" {_F} font-size="19" text-anchor="middle">Share {a + b_} counters.</text>'
    x1 = W + 16
    b += _plate(x1 + 66, 100, a, 48, names[0]) + _plate(x1 + 186, 100, b_, 48, names[1])
    x2 = 2 * (W + 16)
    for k, xx in enumerate((x2 + 30, x2 + 140)):
        b += f'<rect x="{xx}" y="60" width="72" height="60" rx="6" fill="white" stroke="{INK}" stroke-width="2.4"/>'
    b += f'<text x="{x2 + 121}" y="98" {_F} font-size="20" text-anchor="middle">and</text>'
    b += f'<text x="{x2 + W / 2 + 2}" y="160" {_F} font-size="21" text-anchor="middle">equal or not equal?</text>'
    return svg._svg(3 * W + 36, Hh + 6, b)


W4, WARM = w4([
    dict(q='<p class="big">4 + 2 =</p>', a="6", slide="4 + 2 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count the counters.{vis(tfn(7, cell=40))}', a="7", slide="Count the counters.", strand="Counting", when="last month"),
    dict(q=f'Circle the square.{vis(wshapes("circle", "square", "tri"))}', a="the square (2nd shape)", slide="Circle the square.", strand="Shape", when="last term"),
    dict(q=f'What comes next?{vis(trk([5, 6, 7, None], cell=62, h=58, fs=27))}', a="8", slide="5, 6, 7, ___", strand="Count", when="last week"),
])

L = dict(
    id="K_Equal_parts", warm_h=30, check_h=46,
    tools=["shapes2d", "counters", "tenframe"],
    grade="Kindergarten",
    title="Equal parts",
    ican="I can tell if parts are equal: the same size.",
    ccss="K.G.B.6",
    wrm="Custom lesson · L8 build 3 · pre-teaches 1.G.A.3",
    warm_domains=["Add", "Counting", "Shape", "Count"],
    warm4=W4, warm=WARM,
    student_intro="In this lesson we will find out if parts are equal: the same size. Equal groups have the same number.",
    prereq=[
        dict(q=f'Count the parts.{vis(one("rect", size=150, cut=(V, 0), fill="#fff0a8"))}{big("{B}")}', a="2", slide="Count the parts."),
        dict(q=f'Count the dates.{vis(plates(5, 0, R=60)[:0] or svg._svg(140, 140, _plate(70, 70, 5, 62)))}{big("{B}")}', a="5", slide="Count the dates."),
        dict(q=f'Count the parts.{vis(one("square", size=130, cut=[(V, 0), (H, 0)], fill="#cdeac0"))}{big("{B}")}', a="4", slide="Count the parts."),
    ],
    intro=dict(
        vocab=[("equal", "the same size"), ("part", "a piece of the whole"), ("equal parts", "parts that are the same size")],
        svg=learn_pic(),
        rule="Equal parts are the same size. Equal groups have the same number.",
        stem="The parts are equal. They are the same size.",
    ),
    ido=[
        dict(prompt="Are the parts equal? Circle equal or not equal.", svg=one("square", size=190, cut=(V, 0), fill="#cfe3f7"), work=EQ, a="equal. The 2 parts are the same size."),
        dict(prompt="Sara and Omar share 6 dates. Are the groups equal?", svg=plates(4, 2, names=("Sara", "Omar")), work=EQ, a="not equal. 4 and 2 are not the same number."),
    ],
    wedo=[
        dict(wide=True, prompt="Sara and Omar share 8 dates. Are the groups equal?", svg=msw(5, 3), work=EQ, a="5 and 3. not equal."),
        dict(prompt="Circle the shape with equal parts.", svg=row([dict(shape="rect", cut=(V, 0), fill="#fff0a8"), dict(shape="rect", cut=(V, 0.9), fill="#fff0a8")], size=150), a="A"),
        dict(prompt="Ali and Noor share 6 grapes. Are the groups equal?", svg=plates(3, 3, names=("Ali", "Noor"), fruit="grape"), work=EQ, a="equal. 3 and 3 are the same number."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the shape with equal parts.", svg=row([dict(shape="circle", cut=(V, 0.5), fill="#cdeac0"), dict(shape="circle", cut=(V, 0), fill="#cdeac0")], size=150), a="B"),
        dict(stars=1, prompt="Are the groups equal? Circle.", svg=plates(2, 2), work=EQ, a="equal (2 and 2)"),
        dict(stars=2, wide=True, prompt="Circle the shapes with equal parts.",
             svg=row([dict(shape="circle", cut=(V, 0), fill="#a8d98a"), dict(shape="square", cut=(V, 0.6), fill="#f6b26b"),
                      dict(shape="rect", cut=(H, 0), fill="#8ec5ee"), dict(shape="tri", cut=(H, 0.2), fill="#f4a6c0")], size=130),
             work=big("{B} shapes have equal parts."), a="2 shapes: A and C"),
        dict(stars=2, prompt="Are the groups equal? Circle.", svg=plates(4, 3), work=EQ, a="not equal (4 and 3)"),
        dict(stars=2, prompt="Circle the square with 4 equal parts.", svg=row([dict(shape="square", cut=[(V, 0), (H, 0)], fill="#cfe3f7"), dict(shape="square", cut=[(V, 0.5), (H, -0.4)], fill="#cfe3f7")], size=150),
             a="A"),
        dict(stars=3, prompt="Draw a line to make 2 equal parts.", svg=one("square", size=170, write=True, fill="#fff0a8"), a="a line through the middle (up and down, across or corner to corner)"),
        dict(stars=3, prompt="Share 10 dates equally on 2 plates. Draw them. How many on each plate?", svg=plates(0, 0, write=True), work=big("{B}"), a="5"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the shape with equal parts.", svg=row([dict(shape="square", cut=(V, 0.5), fill="#8ec5ee"), dict(shape="square", cut=(V, 0), fill="#8ec5ee")], size=140),
             a="B (the second shape)"),
        dict(wide=True, prompt="Are the groups equal? Circle.", svg=plates(4, 4, R=56), work=YN, a="Yes. 4 and 4."),
    ],
)
L["prereq"][1]["q"] = f'Count the dates.{vis(svg._svg(140, 140, _plate(70, 70, 5, 62)))}{big("{B}")}'

L["guide_src"] = "Awsaj custom guide (Guide D format) · pre-teaches 1.G.A.3 (K.G.B.6)"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Equal parts are the same size; equal groups have the same number. Look, then say “equal” or “not equal”.</p>
<div class="dnm"><b>Do not miss:</b> do not say “half” yet: that is the next lesson. Check by laying one part on the other, or by counting each group.</div>
<h4>Key model</h4><p>A paper shape cut on a line (lay one part on the other) and 2 plates of dates (count each plate).</p>
<h4>Avoid</h4><p>“2 parts means equal.” Two parts can be different sizes. Ask: “Are they the same size?”</p>""",
    "Warm-up": "<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Read every box aloud: add, count, shape, count on.</p>",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count the parts: 2.</li><li>Count the dates: 5.</li><li>Count the parts: 4.</li></ul>
<div class="dnm"><b>Gate:</b> if counting to 10 is not secure, count each group with counters first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equal</b> = the same size</li><li><b>part</b> = a piece of the whole</li><li><b>equal parts</b> = parts that are the same size</li></ul>
<h4>Teacher words</h4><ul><li>“Are the parts the same size?”</li><li>“Count each plate. Same number?”</li><li>“Equal or not equal?”</li></ul>
<h4>Routine</h4><p>Make it, See it, Write it: cut or share with real things, look at the picture, then circle equal or not equal.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A square cut in the middle: lay one part on the other. Equal.</li><li>6 dates shared 4 and 2: count each plate. Not equal.</li></ol>
<h4>Watch for</h4><ul><li><b>Says equal because there are 2 parts:</b> “Are they the same size? Lay one on the other.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A shares the counters, B counts each plate. Both say “equal” or “not equal”.</p>
<h4>Watch for</h4><ul><li><b>Counts all 8 dates, not each plate:</b> “Count Sara's plate. Now count Omar's plate.”</li></ul>
<h4>If stuck</h4><p>Real paper shapes to fold and cut; real counters on 2 paper plates.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Paper shapes, counters and 2 plates on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: one shape and one pair of plates. Drawing the line and sharing 10 (★★★) are the Harder level.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>The second square has equal parts. Shows: same size.</li><li>4 and 4: yes, equal. Shows: same number.</li></ul>
<h4>Show call</h4><p>Cut a paper strip off the middle: “2 parts. Equal?” (No: one is bigger.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The parts are equal. They are the same size.” “The groups are not equal. 4 and 2.”</p><h4>Support</h4><p>Paper shapes and scissors, counters, 2 paper plates per pair.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.", point="Review, not today's lesson. Boxes 1 and 2 first, then 3 and 4.",
                      ell="Read each box aloud once. Point as you read.", tier2="Give counters and a ten frame.", watch="Students who stop at box 1. Response: “Do box 2 next.”")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: equal, part, equal parts.",
                       point="Equal parts are the same size. Equal groups have the same number. 2 parts are not always equal.",
                       ell="Show each word with a real thing: cut a paper square in the middle (equal) and off the middle (not equal). Frame: “The parts are equal.”",
                       student="“Equal parts are the same size.” Choral, partner, alone.",
                       tier2="Lay one cut part on the other: same size or not.",
                       watch="“2 parts, so equal.” Response: “Are they the same size?”")


def S(concrete, visual, say, tools):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools)


PT = lambda shape, eq=True, parts=2: dict({"k": "partition", "shape": shape, "parts": parts, "shade": 0}, **({} if eq else {"unequal": True}))
SY = lambda shape: {"k": "shapes2d", "shape": shape, "show": ["symmetry"]}
SM = lambda t: {"k": "sharemat", "total": t, "groups": 2, "mode": "share"}
CT = lambda a, b: {"k": "counters", "n": a + b, "groups": [a, b]}


def shp(shape, eq, letter=None):
    return S([f"Make it: cut a paper {shape} on its line.", "Lay one part on the other."], ["See it: look at the 2 parts.", "Same size, or one bigger?"],
             "“Equal parts are the same size.”" if eq else "“One part is bigger: not equal.”", [PT(shape, eq), SY(shape)])


def grp(a, b, tools=None):
    return S([f"Make it: share {a + b} counters on 2 plates: {a} and {b}.", "Count each plate."], ["See it: look at the 2 plates.", f"{a} and {b}."],
             "“Same number: equal.”" if a == b else "“Not the same number: not equal.”", tools or [SM(a + b)])


_N = lambda intro, steps, point, ell, tier2, watch, **k: dict(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, **k)
NOTES = {
    "prereq": [
        _N("We count the parts.", ["Touch each part.", "Count: 1, 2.", "Write 2."], "1 line makes 2 parts.", "Frame: “There are 2 parts.”", "Fold a paper rectangle once. Count the parts.",
           "Counting the line. Response: “Touch the parts, not the line.”", tools=[PT("rectangle")], support=shp("rectangle", True)),
        _N("We count the dates.", ["Touch each date once.", "Count: 1 to 5.", "Write 5."], "The last number we say is how many: 5.", "Frame: “There are 5 dates.”", "Put 5 counters on a plate.",
           "Counting a date twice. Response: “Touch each one once.”", tools=[{"k": "counters", "n": 5}], support=S(["Put 5 counters on a plate.", "Count them."], ["Count the dates on the plate."], "“The last number tells how many.”", [{"k": "tenframe", "count": 5}])),
        _N("We count the parts.", ["Touch each part.", "Count: 1, 2, 3, 4.", "Write 4."], "2 lines make 4 parts.", "Frame: “There are 4 parts.”", "Fold a paper square 2 times. Count the parts.",
           "Writing 2 (counts the lines). Response: “Count the parts.”", tools=[PT("square", parts=4)], support=shp("square", True)),
    ],
    "ido": [
        _N("We check if the parts are equal.", ["Make it: cut a paper square in the middle.", "See it: lay one part on the other. They match.", "Write it: circle equal."],
           "The 2 parts are the same size: equal parts.", "Frame: “The parts are equal.”", "Fold and cut a paper square.", "Circling not equal. Response: “Lay one on the other. Same size?”",
           tools=[PT("square"), SY("square")], best=[PT("square"), SY("square"), {"k": "paperfold", "shape": "square", "folds": ["half"], "shade": 0}],
           say="“Same size: equal.”", support=shp("square", True)),
        _N("We check if the groups are equal.", ["Make it: share 6 counters on 2 plates: 4 and 2.", "See it: count each plate: 4 and 2.", "Write it: circle not equal."],
           "4 and 2 are not the same number, so the groups are not equal.", "Frame: “The groups are not equal.”", "Real counters on 2 paper plates.",
           "Counting all 6. Response: “Count Sara's plate. Now Omar's.”", tools=[SM(6), CT(4, 2)], best=[SM(6), CT(4, 2)], say="“Not the same number: not equal.”", support=grp(4, 2)),
    ],
    "wedo": [
        _N("Sara and Omar share 8 dates.", ["Make it: share 8 counters: 5 and 3.", "See it: count each plate: 5 and 3.", "Write it: 5 and 3. Circle not equal."],
           "5 and 3 are not the same number: not equal. Equal groups would be 4 and 4.", "Frame: “5 and 3. Not equal.”", "Real counters on 2 paper plates.",
           "Circling equal (both have dates). Response: “Same number on each plate?”", tools=[SM(8), CT(5, 3)], best=[SM(8), CT(5, 3)], support=grp(5, 3)),
        _N("We find the shape with equal parts.", ["Make it: cut 2 paper strips like the pictures.", "See it: lay the parts on top. A matches.", "Write it: circle A."],
           "A is cut in the middle: 2 parts the same size.", "Point and say: “A: equal. B: not equal.”", "Cut paper strips.", "Circling B. Response: “Is one part bigger?”",
           tools=[PT("rectangle"), PT("rectangle", False)], best=[PT("rectangle"), PT("rectangle", False), SY("rectangle")], support=shp("rectangle", True)),
        _N("Ali and Noor share 6 grapes.", ["Make it: share 6 counters: 3 and 3.", "See it: count each plate: 3 and 3.", "Write it: circle equal."],
           "3 and 3 are the same number: equal groups.", "Frame: “3 and 3. Equal.”", "Share counters 1 at a time.", "Circling not equal. Response: “Count each plate.”",
           tools=[SM(6), CT(3, 3)], best=[SM(6), CT(3, 3)], support=grp(3, 3)),
    ],
    "youdo": [
        _N("We find the circle with equal parts.", ["Make it: fold a paper circle in the middle.", "See it: B matches.", "Write it: circle B."], "★ B is cut in the middle: equal parts.",
           "Point and say: “equal”.", "Fold a paper circle.", "Circling A. Response: “Is one part bigger?”", tell="“Look for the same size.”", tools=[PT("circle"), SY("circle")], support=shp("circle", True)),
        _N("We check 2 plates.", ["Make it: 2 counters on each plate.", "See it: 2 and 2.", "Write it: circle equal."], "★ 2 and 2: the same number.", "Frame: “2 and 2. Equal.”", "Counters on plates.",
           "Circling not equal. Response: “Count each plate.”", tell="“Count each plate.”", tools=[SM(4)], support=grp(2, 2)),
        _N("We find the shapes with equal parts.", ["Make it: cut paper copies on their lines.", "See it: A and C match. B and D do not.", "Write it: 2 shapes."],
           "★★ The circle and the long rectangle are cut in the middle. The square and the triangle are not.", "Point to each: “equal” or “not equal”.", "Paper shapes to fold.",
           "Writing 4 (all have 2 parts). Response: “Are both parts the same size?”", tell="“Check every shape.”", tools=[PT("circle"), PT("square", False)], support=shp("circle", True)),
        _N("We check 2 plates.", ["Make it: 4 and 3 counters.", "See it: 4 and 3.", "Write it: circle not equal."], "★★ 4 and 3 are not the same number.", "Frame: “4 and 3. Not equal.”", "Counters on plates.",
           "Circling equal. Response: “Count each plate.”", tell="“Same number?”", tools=[SM(7)], support=grp(4, 3)),
        _N("We find the square with 4 equal parts.", ["Make it: fold a paper square 2 times.", "See it: A has 4 parts the same size.", "Write it: circle A."],
           "★★ A is cut in the middle both ways: 4 equal parts. B has parts of different sizes.", "Point and say: “A: equal.”", "Fold a paper square 2 times.",
           "Circling B (it has 4 parts). Response: “Are all 4 the same size?”", tell="“4 parts, all the same size.”", tools=[PT("square", parts=4)], support=shp("square", True)),
        _N("We draw a line to make 2 equal parts.", ["Make it: fold a paper square so the sides match.", "See it: the fold is in the middle.", "Write it: draw a line in the middle."],
           "★★★ A line through the middle makes 2 parts the same size (up and down, across or corner to corner).", "Frame: “I draw a line in the middle.”", "Fold a paper square first.",
           "A line near the edge. Response: “Are the parts the same size?”", tell="“Fold first. Draw on the fold.”", tools=[SY("square")], support=shp("square", True)),
        _N("We share 10 dates equally.", ["Make it: share 10 counters, 1 at a time, on 2 plates.", "See it: 5 and 5.", "Write it: 5."],
           "★★★ Sharing equally gives the same number on each plate: 5 and 5.", "Frame: “5 on each plate.”", "Share 10 counters 1 at a time.",
           "Writing 10. Response: “How many on ONE plate?”", tell="“Share 1 at a time.”", tools=[SM(10)], support=grp(5, 5)),
    ],
    "exit": [
        _N("We find the shape with equal parts.", ["See it: B is cut in the middle.", "Circle B."], "B has 2 parts the same size.", "Read the task aloud once.", "Read aloud; no other help.",
           "Circling A. Note it for tomorrow.", reveals="Sees same size.", tools=[PT("square"), PT("square", False)], support=shp("square", True)),
        _N("We check 2 plates.", ["Count each plate: 4 and 4.", "Circle yes."], "4 and 4: the same number, equal.", "Read the task aloud once.", "Read aloud; no other help.",
           "Circling no. Note who counts all 8.", reveals="Sees same number.", tools=[SM(8)], support=grp(4, 4)),
    ],
}
for _sec, _lst in NOTES.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _g in zip(L[_sec], _lst):
        _p["guide"] = _gd(**_g)

L["warm4_guides"] = [
    _gd(intro="In this box we add 4 and 2.", steps=["Show 4 fingers.", "Put up 2 more.", "Count all: 6."], point="Adding puts 2 parts together: 4 and 2 make 6.", ell="Frame: “4 plus 2 is 6.”",
        tier2="Count on from 4 with cubes.", watch="Writing 2 (takes away). Response: “Plus means put together.”", tools=[{"k": "tenframe", "count": 4, "count2": 2}],
        support=S(["Put 4 red and 2 yellow counters on a ten frame.", "Count all: 6."], ["Draw 4 dots and 2 dots.", "Count all."], "“4 and 2 more is 6.”", [{"k": "tenframe", "count": 6}])),
    _gd(intro="In this box we count counters.", steps=["Touch each counter once.", "Say one number for each.", "Write 7."], point="The last number we say tells how many: 7.", ell="Frame: “There are 7 counters.”",
        tier2="Put real counters on a ten frame.", watch="Counting a counter twice. Response: “Touch each one once.”", tools=[{"k": "tenframe", "count": 7}],
        support=S(["Put 7 counters on a ten frame.", "Count them."], ["Draw a ten frame with 7 dots."], "“The last number tells how many.”", [{"k": "tenframe", "count": 7}])),
    _gd(intro="In this box we find the square.", steps=["Look at the 3 shapes.", "Find 4 sides the same.", "Circle the square."], point="A square has 4 straight sides, all the same length.",
        ell="Frame: “This is a square.”", tier2="Trace each shape with a finger.", watch="Circling the triangle. Response: “Count the sides: 3 or 4?”",
        tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}],
        support=S(["Hold a circle, a square and a triangle block.", "Count the sides."], ["Draw a square. Number its 4 sides."], "“4 sides the same: a square.”", [{"k": "shapes2d", "shape": "square", "show": ["sides"]}])),
    _gd(intro="In this box we count on.", steps=["Say 5, 6, 7.", "Say the next number.", "Write 8."], point="Counting on adds 1 each time: 7, then 8.", ell="Frame: “5, 6, 7, 8.”",
        tier2="A number track 1 to 10.", watch="Writing 6. Response: “What comes after 7?”", tools=[{"k": "numbertrack", "from": 1, "to": 10}],
        support=S(["Make towers of 5, 6, 7 cubes.", "Add 1 more cube: 8."], ["Point along a number track: 5, 6, 7, 8."], "“1 more each time.”", [{"k": "numbertrack", "from": 1, "to": 10}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade (Tim, 27 Nov: off-grade material is enrichment and is not assessed); README choice 2a
L["enrichment"] = "Beyond the Kindergarten CCSS: equal parts of shapes are Grade 1 (1.G.A.3). Pre-teaches the K half lessons."

# ---------- No-pencil way (handoff/team/NOPENCIL.md): every problem can also be answered without writing ----------
from lessons import set_nopencil  # noqa: E402
_eq = lambda prompt, ans, why, tool: dict(mode='hold_up', card='yesno', prompt=prompt, choices=['yes', 'no'], answer=ans,
                                         correct_when=f'Shows {ans} ({"card or thumb up" if ans == "yes" else "card or thumb down"}): {why}', tool=tool)
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 4, 'count2': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='point', prompt='Point to the square.', at=2, correct_when='Points to the square (2nd shape)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'hideNames': True}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[7, 8, 9], answer=8, correct_when='Shows the 8 card: 8', tool={'k': 'numbertrack', 'from': 1, 'to': 10}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many parts with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool=PT("rectangle")),
        dict(mode='hold_up', card='fingers', prompt='Show how many dates with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'counters', 'n': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show how many parts with your fingers or a card.', choices=[2, 3, 4], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool=PT("square", parts=4)),
    ],
    "ido": [
        _eq('Show yes or no: are the parts equal?', 'yes', 'equal. The 2 parts are the same size.', PT("square")),
        _eq('Show yes or no: are the groups equal?', 'no', 'not equal. 4 and 2.', SM(6)),
    ],
    "wedo": [
        _eq('Show yes or no: are the groups equal?', 'no', '5 and 3. not equal.', SM(8)),
        dict(mode='point', prompt='Point to the shape with equal parts.', at=1, correct_when='Points to A', tool=PT("rectangle")),
        _eq('Show yes or no: are the groups equal?', 'yes', 'equal. 3 and 3.', SM(6)),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the shape with equal parts.', at=2, correct_when='Points to B', tool=PT("circle")),
        _eq('Show yes or no: are the groups equal?', 'yes', 'equal (2 and 2)', SM(4)),
        dict(mode='point', prompt='Point to the shapes with equal parts.', correct_when='Points to A and C', tool=PT("circle")),
        _eq('Show yes or no: are the groups equal?', 'no', 'not equal (4 and 3)', SM(7)),
        dict(mode='point', prompt='Point to the square with 4 equal parts.', at=1, correct_when='Points to A', tool=PT("square", parts=4)),
        dict(mode='point', prompt='Fold a paper square so the 2 parts match.', correct_when='Shows a fold through the middle', tool=SY("square")),
        dict(mode='hold_up', card='fingers', prompt='Share 10 counters on 2 plates and show how many on one plate.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool=SM(10)),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the shape with equal parts.', at=2, correct_when='Points to B', tool=PT("square")),
        _eq('Show yes or no: are the groups equal?', 'yes', 'Yes. 4 and 4.', SM(8)),
    ],
})
