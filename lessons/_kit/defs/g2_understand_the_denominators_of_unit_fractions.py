"""G2 · Understand the denominators of unit fractions (support block).
Sources: WRM Year 3 Spring Block 3 (Fractions A) Step 1 teaching slides, worksheet, answers, TA pre-teach, true or
false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: bars, circles, squares,
hexagons and triangles cut into equal (or not equal) parts with 1 part shaded, blank shapes to split.
Route (Guide D): name the whole, check the parts are equal, count the equal parts (the denominator), 1 part shaded
(numerator 1), say the stem, write the fraction. Unit fractions only (numerator 1).
CCSS test types added (tests/gaps_by_lesson.md, Geometry test W30): Q5 name the partition (halves, thirds or
fourths) in We Do and You Do; Q6 draw a circle and split it into 4 equal parts (fourths) in the Exit.
Built by year batch yb30 in the new design. Fractions are always stacked (never a slash)."""
import svg
from lessons import BOX, choices, coins_svg, _gd
from defs._yb20 import NC, WR, big, fr, xeq, cparts, hexparts, row, col, lab
from defs._w07_g3 import clock, sqdiag
from defs._yb18 import tri4, rect_parts
from defs._cc_b2 import finish, sheet_guide, warm_guide
from defs._yb30 import calc, mc, all_of

UF = f'<span class="sfrac fbox"><span class="fn">1</span><span class="fd">{BOX}</span></span>'   # 1 over a box
SPLIT = fr(f'{BOX} equal parts')
DEN = fr(f'denominator: {BOX}')
SH = fr(f'shaded: {UF}')
HTF = choices(["halves", "thirds", "fourths"])
BAR = lambda d, k=1, w=300, h=90, write=False: (rect_parts([1] * d, shaded=tuple(range(k)), w=w, h=h, write=True) if write
                                                 else NC(rect_parts([1] * d, shaded=tuple(range(k)), w=w, h=h)))
def BIG(s, mm=50):
    """a key picture that grows to fill its cell: an invisible white square counts as a write-in cell, so the sheet
    gives the picture about `mm` of height (the same trick as defs/_yb20.fnl grow=True)."""
    import re
    s = NC(s)
    vb = re.search(r'viewBox="[-0-9. ]*?([0-9.]+)[ ,]+([0-9.]+)"', s)
    q = max(23, min(130, round(float(vb.group(2)) * 13.5 / mm)))
    i = s.index('>') + 1
    return s[:i] + f'<rect x="0" y="0" width="{q}" height="{q}" fill="white" stroke="white" stroke-width="0"/>' + s[i:]
CIR = lambda d, k=1, r=70: NC(cparts([i / d for i in range(d)], r=r, shade=tuple(range(k))))
U = lambda d: xeq([(1, d)], fs=44, write=False)
FB = lambda d, k=1: {"k": "fractionbar", "den": d, "shaded": k}
PT = lambda shape=None: {"k": "shapes2d", "shape": shape} if shape else {"k": "shapes2d"}


def says(name, words, fs=26):
    """a speech bubble with large words: "Tiny: ..." (one line)."""
    w = round(len(name + words) * fs * 0.52 + 40)
    h = fs * 2 + 8
    b = (f'<rect x="3" y="3" width="{w}" height="{h}" rx="14" fill="white" stroke="#222" stroke-width="2.4"/>'
         f'<path d="M30,{h + 3} L24,{h + 20} L48,{h + 3}" fill="white" stroke="#222" stroke-width="2.4"/>'
         f'<rect x="31" y="{h}" width="16" height="5" fill="white"/>'
         f'<text x="20" y="{3 + h / 2 + fs * 0.36}" font-family="Andika, sans-serif" font-size="{fs}">'
         f'<tspan font-weight="700">{name}:</tspan> {words}</text>')
    return svg._svg(w + 8, h + 24, b)


def blank_draw(w=420, h=230):
    """an empty space to draw in (a picture students write into): a light dot marks the middle."""
    return WR(svg._svg(w, h, f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="white" stroke="#c9d1da" stroke-width="1.5" stroke-dasharray="6 5"/>'
                             f'<circle cx="{w / 2}" cy="{h / 2}" r="4" fill="#9aa6b2"/>'))


L = dict(
    id="G2_Understand_the_denominators_of_unit_fractions", warm_h=30, check_h=48,
    tools=["fractionbar", "shapes2d", "fractioncircles", "grid"],
    grade="Grade 2",
    title="Understand the denominators of unit fractions",
    ican="I can say how many equal parts the whole is split into. That is the denominator.",
    ccss="2.G.A.3, 3.NF.A.1",
    wrm="WRM Year 3 · Spring Block 3 · Step 1",
    student_intro="In this lesson we will count the equal parts in a whole. The number of equal parts is the denominator.",
    warm4=[
        dict(q=f'Write the number.{big(f"300 + 40 + 6 = {BOX}")}', a="346", slide="300 + 40 + 6 = ___",
             strand="Place value", when="last month", calc=False),
        dict(q=calc("64 − 23 ="), a="41", slide="64 − 23 = ___", strand="Subtract", when="last week", calc=True),
        dict(q=f'Count the money.<div class="vis">{coins_svg([50, 25, 10], grade="Grade 2")}</div>{big(f"{BOX} dirhams")}',
             a="85 dirhams", slide="Count the money: 50 dh, 25 dh, 10 dh.", strand="Money", when="last term", calc=False),
        dict(q=f'Write the time.<div class="vis">{clock(4, 15, r=84)}</div>{big(f"{BOX} : {BOX}")}', a="4:15",
             slide="What time does the clock show?", strand="Time", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Circle the shape with 1 half shaded.<div class="vis">{NC(row(lab(BAR(2, 1, w=120, h=110), "A"), lab(BAR(3, 1, w=120, h=110), "B"), lab(NC(rect_parts([1, 2], (0,), w=120, h=110)), "C"), gap=16))}</div>{choices(["A", "B", "C"])}',
             a="A", slide="Which shape has 1 half shaded: A, B or C?"),
        dict(q=f'Are the parts equal?<div class="vis">{NC(rect_parts([1, 3, 2], w=220, h=80))}</div>{choices(["Yes", "No"])}',
             a="No", slide="Are the parts equal?"),
        dict(q=f'Count the equal parts.<div class="vis">{BAR(4, 0, w=220, h=70)}</div>{big(BOX)}', a="4", slide="How many equal parts are in the bar?"),
    ],
    intro=dict(
        vocab=[("whole", "all of the shape"), ("equal parts", "parts that are the same size"),
               ("denominator", "the number of equal parts in the whole")],
        svg=NC(row(BAR(4, 1, w=360, h=90), U(4), gap=40)),
        rule="Check the parts are equal. Count ALL the equal parts: that is the denominator.",
        stem="The whole is split into ___ equal parts. The denominator is ___.",
    ),
    ido=[
        dict(prompt="Complete the sentences.", svg=BIG(CIR(3, r=74), 26), work=DEN + SH, a="3 equal parts. Denominator 3. 1 third"),
        dict(prompt="Complete the sentences.", svg=BIG(hexparts(r=76, shade=(1,)), 26), work=DEN + SH, a="6 equal parts. Denominator 6. 1 sixth"),
    ],
    wedo=[
        dict(prompt="Complete the sentences.", svg=NC(sqdiag(s=120, shade=(2,))), work=DEN + SH, a="4 equal parts. Denominator 4. 1 fourth"),
        dict(prompt="Is the shape split into halves, thirds or fourths? Circle.", svg=BIG(BAR(3, 0, w=240, h=110), 30), work=HTF,
             a="thirds (3 equal parts)"),
        dict(wide=True, prompt="Circle all the shapes split into 4 equal parts.",
             svg=NC(row(lab(NC(rect_parts([1, 1, 1, 1], w=150, h=110)), "A"), lab(NC(rect_parts([1, 2, 1, 3], w=150, h=110)), "B"),
                        lab(CIR(4, k=0, r=58), "C"), lab(NC(sqdiag(s=112)), "D"), gap=34)),
             work=all_of(["A", "B", "C", "D"]), a="A, C and D (B has 4 parts, but they are not equal)"),
        dict(prompt="Tiny says the denominator is 3. Do you agree? Circle.",
             svg=col(NC(rect_parts([2, 1, 1], shaded=(2,), w=330, h=100)), says("Tiny", "The denominator is 3."), gap=14),
             work=choices(["Yes", "No"]) + fr(f'The parts are not {BOX}.'), a="No. The parts are not equal, so it is not 1 third."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the fraction shaded.", svg=BIG(BAR(2, 1, w=200, h=130), 21), work=SH, a="1 half (1 over 2)"),
        dict(stars=1, prompt="Write the denominator.", svg=BIG(BAR(5, 1, w=240, h=100), 21), work=DEN, a="Denominator 5"),
        dict(stars=1, prompt="Is the circle split into halves, thirds or fourths? Circle.", svg=CIR(4, k=0, r=60), work=HTF,
             a="fourths (4 equal parts)"),
        dict(stars=2, prompt="Circle all the shapes with 1 third shaded.",
             svg=NC(col(row(lab(BAR(3, 1, w=150, h=90), "A"), lab(NC(rect_parts([1, 1, 2], shaded=(0,), w=150, h=90)), "B"), gap=30),
                        row(lab(CIR(3, r=50), "C"), lab(BAR(4, 1, w=150, h=90), "D"), gap=30), gap=8)),
             work=all_of(["A", "B", "C", "D"]), a="A and C (B: parts not equal. D: 1 fourth)"),
        dict(stars=2, prompt="A whole is split into 6 equal parts. What is the denominator? Circle.", svg=BIG(BAR(6, 1, w=240, h=90), 30),
             work=mc(["1", "5", "6", "7"]), a="c) 6"),
        dict(stars=2, prompt="Is the square split into halves, thirds or fourths? Circle.", svg=NC(rect_parts([1, 1], w=120, h=120, vertical=False)),
             work=HTF, a="halves (2 equal parts)"),
        dict(stars=3, prompt="Tiny says 1 third is shaded. Do you agree? Explain why.",
             svg=col(NC(tri4(shaded=(2,), s=150)), says("Tiny", "1 third is shaded."), gap=12),
             work=choices(["Yes", "No"]) + SPLIT, a="No. The whole is split into 4 equal parts, so 1 fourth is shaded."),
        dict(stars=3, prompt="Split each rectangle into 4 equal parts. Use different ways. Shade 1 part.",
             svg=NC(col(rect_parts([1], w=220, h=120), rect_parts([1], w=220, h=120), gap=24)),
             work=fr(f'1 part is {UF}'), a="Any 4 equal parts (e.g. 4 strips, or a 2 by 2 grid). 1 part is 1 fourth."),
    ],
    exit=[
        dict(wide=True, prompt="Draw a circle. Split it into 4 equal parts (fourths).", svg=blank_draw(),
             work="", a="A circle cut by 2 lines through the middle (like a plus sign) into 4 equal parts."),
        dict(prompt="Complete the sentences.", svg=BIG(hexparts(r=70, shade=(0,)), 26), work=DEN + SH, a="Denominator 6. 1 sixth"),
    ],
)

# ---------- Guide D (Y3 Spr B3 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 1 · Understand the denominators of unit fractions"
L["guide_url"] = "https://drive.google.com/file/d/1vs5-DTk1ZepHrN_crOQyyC5rvPxRTdBs/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The denominator of a unit fraction tells how many equal parts the whole is split into: “The whole is split into ___ equal parts. The denominator is ___.”</p>
<div class="dnm"><b>Do not miss:</b> check the parts are EQUAL first. If they are not equal, it is not a unit fraction. Count ALL the equal parts, not only the shaded one.</div>
<h4>Key model</h4><p>One whole (bar, circle, square, hexagon) split into equal parts, 1 part shaded.</p>
<h4>Avoid</h4><p>Non-unit fractions (numerator more than 1). Calling unequal parts a fraction. “Equal means the same shape.”</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: place value (last month), subtract (last week), money in dirhams (last term), time (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>1 half shaded: A.</li><li>Equal parts? No.</li><li>Count the equal parts: 4.</li></ul>
<div class="dnm"><b>Gate:</b> students must judge equal parts first. If not, fold paper strips into 2, 3 and 4 equal parts (instructional assistant pre-teach) before the I Do.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all of the shape</li><li><b>equal parts</b> = parts that are the same size</li><li><b>denominator</b> = how many equal parts the whole is split into</li></ul>
<h4>Teacher words</h4><ul><li>“Is the whole split into equal parts? How do you know?”</li><li>“How many equal parts are there?”</li><li>“What is the denominator? How do you know?”</li></ul>
<h4>US words</h4><p>2 equal parts: halves. 3: thirds. 4: fourths (WRM says quarters; the assessment says fourths).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the whole.</li><li>Check the parts are equal.</li><li>Count ALL the equal parts: the denominator.</li><li>1 part shaded: the numerator is 1.</li><li>Say the stem, write the fraction.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts only the white parts:</b> “Count ALL the equal parts.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A checks the parts are equal, B counts them and says the denominator. Swap.</p>
<h4>Watch for</h4><ul><li><b>Counts unequal parts:</b> “Are the parts equal? If not, it is not a unit fraction.”</li><li><b>Square cut corner to corner looks odd:</b> “Same size? Then they are equal parts.”</li></ul>
<h4>If stuck</h4><p>Fold a paper strip into 2, then 3, then 4 equal parts.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips and paper shapes on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: equal parts, count them, denominator, write 1 over the denominator. Leave Tiny's triangle and the draw-your-own (★★★) until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Draw a circle split into 4 equal parts. Shows: makes fourths (assessment item).</li><li>Hexagon in 6 equal parts: denominator 6, 1 sixth. Shows: reads the denominator.</li></ul>
<h4>Show call</h4><p>A shape with 4 parts that are not equal. “Is it split into fourths?” (No: the parts are not equal.)</p>""",
    "Sheet": sheet_guide("“The whole is split into ___ equal parts.” “The denominator is ___.” “The parts must be equal.”",
                         "Fraction strips, paper circles and squares to fold, colored pencils."),
}
L["warm_guide"] = warm_guide(["place value (last month)", "subtract (last week)", "money in dirhams (last term)", "time (last term)"],
                             "Read the boxes aloud. Have base 10, grid paper, plain dirham coins and a real clock on the table.")
L["learn_guide"] = _gd(intro="In this lesson we will count the equal parts in a whole. The number of equal parts is the denominator.",
    point="A fraction names equal parts of one whole. The denominator says how many equal parts make the whole, so we count ALL of them.",
    ell="Pre-teach 3 words: whole (sweep a hand round the shape), equal parts (two hands level), denominator (point to the bottom number).",
    student="“The whole is split into ___ equal parts. The denominator is ___.” Choral, partner, alone.",
    tier2="Fold a paper strip into 4 equal parts. Shade 1. Count all 4 parts: the denominator is 4.",
    watch="Students who count only the white parts. Response: “Count ALL the equal parts.”")

finish(L, {
    "prereq": [
        dict(intro="In this problem we find 1 half.", point="1 half: the whole is split into 2 equal parts and 1 is shaded.",
             say="“How many equal parts? Is 1 shaded?”", ell="Frame: “Shape ___ has 2 equal parts.”",
             tier2="Fold a paper rectangle in half and shade 1 part.",
             watch="Circling C (2 parts, not equal). Response: “Are the 2 parts the same size?”", tools=[FB(2)]),
        dict(intro="In this problem we check the parts are equal.", point="Fractions need equal parts. These 3 parts are not the same size.",
             say="“Are all the parts the same size?”", ell="Forced choice: “equal or not equal?” Two hands level for equal.",
             tier2="Lay a strip of paper over one part and compare.", watch="Saying Yes (3 parts). Response: “Same size? Look at the middle part.”",
             stuck="Gate: if equal parts are not secure, fold paper strips first."),
        dict(intro="In this problem we count equal parts.", point="The bar has 4 equal parts: we count the spaces, not the lines.",
             say="“Touch each part and count.”", ell="Frame: “There are ___ equal parts.”", tier2="Touch each part once; put a counter in each.",
             watch="Writing 5 (counts lines). Response: “Count the spaces, not the lines.”", tools=[FB(4, 0)]),
    ],
    "ido": [
        dict(intro="In this problem we find the denominator of a circle.",
             point="The circle is split into 3 equal parts, so the denominator is 3. 1 part is shaded, so the fraction is 1 third.",
             steps=["Name the whole: the circle.", "Check the parts are equal.", "Count all the equal parts: 3.", "Denominator 3. Write 1 over 3."],
             say="“How many equal parts is the whole split into?”", student="“The whole is split into 3 equal parts. The denominator is 3.”",
             ell="Point and count with students. Echo the stem.", tier2="A paper circle cut in 3 equal parts. Shade 1.",
             watch="Writing 2 (counts the white parts). Response: “Count ALL the equal parts: shaded and white.”",
             tools=[{"k": "fractioncircles", "den": 3, "shaded": 1}, FB(3)]),
        dict(intro="In this problem we find the denominator of a hexagon.",
             point="A new shape works the same way: 6 equal triangles make the whole hexagon, so the denominator is 6.",
             steps=["Name the whole: the hexagon.", "Check the 6 triangles are the same size.", "Count all the equal parts: 6.", "Write 1 over 6."],
             say="“Different shape. Same question: how many equal parts?”", student="“The denominator is 6. 1 sixth is shaded.”",
             ell="Frame: “The whole is split into ___ equal parts.”", tier2="Pattern blocks: 6 green triangles on 1 yellow hexagon.",
             watch="Saying 1 sixth is the 6 (mixing up the numbers). Response: “Bottom number: all the equal parts. Top: the 1 shaded part.”",
             tools=[{"k": "patternblocks", "outline": "hexagon", "pieces": ["triangle"]}, FB(6)]),
    ],
    "wedo": [
        dict(intro="In this problem we find the denominator of a square cut corner to corner.",
             point="The 4 triangles are the same size, so they are equal parts even though the cut looks new: denominator 4.",
             steps=["Partner A checks the parts are the same size.", "Partner B counts all the parts: 4.", "Both write 1 over 4."],
             ell="Partners say the stem in turn.", tier2="Cut a paper square on both diagonals; lay the 4 triangles on top of each other.",
             watch="“The lines are slanted, so it is not fourths.” Response: “Are the parts the same size? Then they are equal.”",
             tools=[FB(4), PT("square")]),
        dict(intro="In this problem we name the parts: halves, thirds or fourths.",
             point="3 equal parts are called thirds, because the denominator is 3. 2 equal parts are halves, 4 are fourths.",
             steps=["Check the parts are equal.", "Count the equal parts: 3.", "3 equal parts are thirds. Circle thirds."],
             say="“2 parts: halves. 3 parts: thirds. 4 parts: fourths.”", student="“It is split into thirds.”",
             ell="Show 2, 3, 4 fingers as you say halves, thirds, fourths. Choral.",
             tier2="Fold strips into 2, 3 and 4; label each strip halves, thirds, fourths.",
             watch="Circling fourths (counts 4 lines). Response: “Count the parts, not the lines.”", tools=[FB(3, 0)]),
        dict(intro="In this problem we circle all the shapes with 4 equal parts.",
             point="Fourths need 4 EQUAL parts. B has 4 parts that are not the same size, so it is not fourths. More than one answer is right.",
             steps=["Look at each shape.", "Count the parts.", "Check they are the same size.", "Circle A, C and D."],
             ell="Frame: “___ has 4 equal parts.” / “___ is not equal.”", tier2="Forced choice for each shape: “equal or not equal?”",
             watch="Circling B (it has 4 parts). Response: “Are the 4 parts the same size?”", tools=[FB(4, 0)]),
        dict(intro="In this problem we check Tiny's answer.",
             point="Tiny counted 3 parts, but the parts are not equal, so the denominator cannot be 3. A fraction needs equal parts.",
             steps=["Look at the parts.", "Are they the same size? No.", "Circle No.", "Write: the parts are not equal."],
             ell="Frame: “No, because the parts are not ___.”", tier2="Lay a paper strip over the parts to compare sizes.",
             watch="Agreeing with Tiny (3 parts). Response: “Is the big part the same size as the small parts?”"),
    ],
    "youdo": [
        dict(intro="In this problem we find 1 half of a bar.", point="2 equal parts, 1 shaded: 1 half. The denominator is 2.",
             steps=["1. Check the 2 parts are equal.", "2. Count all the parts: 2.", "3. 1 part is shaded: write 1 over 2."],
             tell="“Count ALL the parts, not just the shaded one.”", ell="Frame: “The whole is split into 2 equal parts. 1 half is shaded.”",
             tier2="Fold a paper strip in half.", watch="Writing 1 (counts the shaded part). Response: “How many parts altogether?”", tools=[FB(2)]),
        dict(intro="In this problem we find the denominator of a bar.", point="5 equal parts, so the denominator is 5: 1 fifth is shaded.",
             steps=["1. Check the parts are equal.", "2. Count all the equal parts: 5.", "3. Write 5."],
             tell="“Touch each part as you count.”", ell="Frame: “The denominator is ___.”",
             tier2="Put a counter in each part, then count.", watch="Writing 4 (white parts). Response: “Count the shaded part too.”", tools=[FB(5)]),
        dict(intro="In this problem we name the parts of a circle.", point="4 equal parts are fourths.",
             steps=["1. Check the parts are equal.", "2. Count the parts: 4.", "3. Circle fourths."],
             tell="“2 parts halves, 3 parts thirds, 4 parts fourths.”", ell="Hold up 4 fingers: “fourths”.",
             tier2="A paper circle folded in half, then in half again.", watch="Circling halves (2 lines). Response: “Count the parts, not the lines.”",
             tools=[{"k": "fractioncircles", "den": 4, "shaded": 0}]),
        dict(intro="In this problem we circle all the shapes with 1 third shaded.",
             point="1 third needs 3 EQUAL parts with 1 shaded. B has 3 parts that are not equal; D has 4 parts.",
             steps=["1. Count the parts in each shape.", "2. Check they are equal.", "3. 3 equal parts and 1 shaded? Circle it."],
             tell="“More than one can be right. Check every shape.”", ell="Frame: “___ shows 1 third because ___.”",
             tier2="Forced choice for each shape: “3 equal parts? Yes or no.”",
             watch="Circling B (3 parts). Response: “Are the 3 parts the same size?”", tools=[FB(3)]),
        dict(intro="In this problem we choose the denominator.", point="The whole is split into 6 equal parts, so the denominator is 6.",
             steps=["1. Read: 6 equal parts.", "2. The denominator is the number of equal parts.", "3. Circle c) 6."],
             tell="“The denominator is ALL the equal parts.”", ell="Read the 4 choices aloud. Frame: “The denominator is ___.”",
             tier2="Count the parts in the bar with a finger.", watch="Circling 5 (white parts) or 1 (shaded). Response: “ALL the parts: 6.”",
             tools=[FB(6)]),
        dict(intro="In this problem we name the parts of a square.", point="2 equal parts are halves.",
             steps=["1. Check the parts are equal.", "2. Count the parts: 2.", "3. Circle halves."],
             tell="“2 equal parts are called halves.”", ell="Hold up 2 fingers: “halves”.",
             tier2="Fold a paper square in half.", watch="Circling thirds. Response: “Count the parts: 1, 2.”", tools=[FB(2, 0)]),
        dict(intro="In this problem we check Tiny's answer and explain.",
             point="The triangle is split into 4 equal triangles, so 1 part is 1 fourth, not 1 third. Tiny forgot to count all the parts.",
             steps=["1. Count all the small triangles: 4.", "2. Check they are equal.", "3. Circle No.", "4. Write 4 in the box."],
             tell="“Count every small triangle, the middle one too.”", ell="Frame: “No, because the whole is split into ___ equal parts.”",
             tier2="Pattern blocks: 4 green triangles make the big triangle.",
             watch="Agreeing with Tiny (missing the middle triangle). Response: “Count again. Touch the middle one.”",
             reveals="Counts all the equal parts and explains why.", tools=[{"k": "patternblocks", "outline": "triangle", "big": True}, FB(4)]),
        dict(intro="In this problem we split rectangles into 4 equal parts in 2 ways.",
             point="Fourths can look different (4 strips or a 2 by 2 grid) but each part is the same size, so each is 1 fourth.",
             steps=["1. Draw lines to make 4 equal parts.", "2. Do it a different way in the next rectangle.", "3. Shade 1 part in each.", "4. Write 4 in the box."],
             tell="“Make the parts the same size. Use a ruler.”", ell="Frame: “I split it into 4 equal parts.”",
             tier2="Fold paper rectangles first, then draw on the folds.", watch="Parts that are not equal. Response: “Are your parts the same size?”",
             reveals="Makes fourths in more than one way.", tools=[{"k": "grid", "cols": 8, "rows": 4}, FB(4)]),
    ],
    "exit": [
        dict(intro="In this problem we draw a circle and split it into fourths.",
             point="Fourths are 4 equal parts: 2 lines through the middle make 4 equal parts.",
             ell="Read the task aloud once. Show 4 fingers: fourths.", tier2="No prompting. A round lid to draw round is fine.",
             watch="4 parts that are not equal. Note it for tomorrow.", reveals="Makes 4 equal parts of a circle (assessment item).",
             tools=[{"k": "fractioncircles", "den": 4, "shaded": 0}]),
        dict(intro="In this problem we find the denominator of a hexagon.", point="6 equal parts: the denominator is 6, 1 sixth is shaded.",
             ell="Read the task aloud once.", tier2="No prompting.", watch="Writing 5 (white parts). Note it for tomorrow.",
             reveals="Reads the denominator from equal parts.", tools=[FB(6)]),
    ],
})

# the name-the-partition item (CCSS G test Q5) first among the ★ You Do, so it stays on the student sheet
L["youdo"][0], L["youdo"][2] = L["youdo"][2], L["youdo"][0]

# ---------- qw3 (27 Nov): visual / concrete support card on every problem, warm-up guides, tools preloaded ----------
from lessons import _gd as _g0  # noqa: E402


def _S(c, v, s, *t, i=None):
    d = dict(concrete=c, visual=v, say=s, tools=list(t))
    if i: d["ideas"] = i
    return d


def _sup(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = getattr(p.get("guide"), "kw", None)
            if kw is not None:
                kw = dict(kw); kw.setdefault("tools", s["tools"])
                p["guide"] = _g0(**{**kw, "support": s})
            else:
                p["guide"] = p.get("guide", "") + _g0(support=s)


NM = {2: "half", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth"}
NMS = {2: "halves", 3: "thirds", 4: "fourths", 5: "fifths", 6: "sixths"}


def _den(d, shape="paper strip", tool=None):
    """support card: count the equal parts of a whole split into d"""
    return _S([f"Fold a {shape} into {d} equal parts. Open it.", "Lay the parts on top of each other: same size? Then they are equal.", f"Put a counter on every part. Count: {d}."],
              [f"Draw the whole. Number every part 1 to {d}.", f"Write 1 over {d} under the shaded part."],
              f"“The whole is split into {d} equal parts, so each part is 1 {NM[d]}. The denominator is {d}.”", tool or FB(d), FB(d))


def _neq():
    return _S(["Cut the parts out of a paper copy.", "Lay them on top of each other. Are they the same size?"], ["Draw the shape. Color the parts that are not the same size."],
              "“A fraction needs equal parts. Not equal: it is not a unit fraction.”", FB(3, 0))


_sup(L, {
    "prereq": [_S(["Fold 3 paper strips: into 2 equal parts, into 3 parts, into 2 parts that are not equal.", "Which one is 2 equal parts with 1 shaded?"],
                  ["Draw a bar split into 2 equal parts. Shade 1."], "“1 half: 2 equal parts, 1 shaded.”", FB(2)),
               _neq(), _den(4)],
    "ido": [_den(3, "paper circle", {"k": "fractioncircles", "den": 3, "shaded": 1}), _den(6, "hexagon of 6 pattern-block triangles", {"k": "patternblocks", "outline": "hexagon", "pieces": ["triangle"]})],
    "wedo": [_den(4, "paper square (corner to corner, twice)", PT("square")), _den(3),
             _S(["Cut out each shape from a paper copy. Fold or cut the parts.", "Stack the 4 parts: same size? Then it is fourths."],
                 ["Count the parts in each shape. Mark the ones that are not equal."], "“4 equal parts are fourths. 4 parts that are not equal are not fourths.”", FB(4, 0),
                 {"k": "fractioncircles", "den": 4, "shaded": 0}),
             _neq()],
    "youdo": [_den(4, "paper circle", {"k": "fractioncircles", "den": 4, "shaded": 0}), _den(5), _den(2),
              _S(["Fold strips into 3 equal parts and into 4 equal parts. Shade 1 part of each.", "Compare with A, B, C, D: 3 equal parts and 1 shaded?"],
                 ["Count the parts in each shape. Check they are equal."], "“1 third: 3 equal parts, 1 shaded.”", FB(3), {"k": "fractioncircles", "den": 3, "shaded": 1}),
              _den(6), _den(2, "paper square"),
              _S(["Put 4 green pattern-block triangles on the big triangle.", "Count every small triangle, the middle one too: 4."], ["Draw the triangle. Number every part 1 to 4."],
                 "“4 equal parts, so 1 part is 1 fourth, not 1 third.”", {"k": "patternblocks", "outline": "triangle", "big": True}, FB(4)),
              _S(["Fold one paper rectangle into 4 strips.", "Fold another in half, then in half the other way (2 by 2).", "Stack the parts: all the same size."],
                 ["Draw 4 strips in one rectangle and a 2 by 2 grid in the other.", "Shade 1 part of each."], "“Fourths can look different. Each part is still 1 of 4 equal parts.”",
                 {"k": "grid", "cols": 8, "rows": 4}, FB(4))],
    "exit": [_den(4, "paper circle", {"k": "fractioncircles", "den": 4, "shaded": 0}), _den(6, "hexagon of 6 pattern-block triangles", {"k": "patternblocks", "outline": "hexagon", "pieces": ["triangle"]})],
})

L["warm4_guides"] = [
    _g0(intro="We put the parts together.", steps=["3 hundreds: 3.", "4 tens: 4.", "6 ones: 6. Write 346."],
        point="Each part goes in its place, so 300 + 40 + 6 is 346.", ell="Frame: “300 and 40 and 6 is ___.”", tier2="Build it with base 10.",
        watch="Writing 30046. Response: “One digit in each place.”", tools=[{"k": "pvchart", "digits": 346}],
        support=_S(["Build 300, 40 and 6 with flats, rods and cubes.", "Put them on a chart. Read the number."], ["Use arrow cards: lay 40 and 6 on top of 300."], "“3 hundreds, 4 tens, 6 ones: 346.”",
                   {"k": "pvchart", "digits": 346})),
    _g0(intro="We subtract 23 from 64.", steps=["Ones: 4 − 3 = 1.", "Tens: 6 − 2 = 4.", "Write 41."],
        point="Ones from ones, tens from tens, because they are different sizes.", ell="Frame: “64 take away 23 is ___.”", tier2="Build 64 with rods and cubes.",
        watch="Writing 87 (added). Response: “Take away.”", tools=[{"k": "column", "op": "-", "a": 64, "b": 23}],
        support=_S(["Build 64: 6 rods, 4 cubes.", "Take away 2 rods and 3 cubes."], ["Draw 6 sticks and 4 dots. Cross out 2 sticks and 3 dots."], "“4 tens and 1 one: 41.”",
                   {"k": "bundles", "tens": 6, "ones": 4})),
    _g0(intro="We count coins.", steps=["Start with 50.", "Count on 25: 75.", "Count on 10: 85."],
        point="We count the value of each coin, biggest first.", ell="Frame: “There are ___ dirhams.”", tier2="Touch each coin and say the total so far.",
        watch="Writing 3 (counted coins). Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [50, 25, 10]}],
        support=_S(["Lay out 50 dh, 25 dh, 10 dh.", "Count on from 50."], ["Draw a number line. Jump +25 and +10 from 50."], "“We count the value: 85 dirhams.”",
                   {"k": "numberline", "from": 50, "to": 90, "step": 5, "labels": "all", "jumps": [[50, 75, "+25"], [75, 85, "+10"]]})),
    _g0(intro="We read the clock.", steps=["The short hand is just past 4: the hour is 4.", "The long hand is on 3: 15 minutes.", "Write 4:15."],
        point="The long hand counts minutes in 5s; on the 3 it is 15 minutes, a quarter past.", ell="Frame: “It is ___ : ___.”", tier2="Count in 5s to the 3.",
        watch="Writing 3:20. Response: “Short hand: the hour. Long hand: the minutes.”", tools=[{"k": "clock", "time": "4:15"}],
        support=_S(["Set a clock to 4:00. Move the long hand to the 3, counting 5, 10, 15."], ["Draw the clock. Write 5, 10, 15 by the 1, 2, 3."], "“A quarter past 4 is 4:15.”", {"k": "clock", "time": "4:15"})),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Fraction notation, numerator and denominator are Grade 3 (3.NF.A.1); Grade 2 uses the words halves, thirds, fourths (2.G.A.3)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 300 + 40 + 6 with your number cards.', choices=[345, 346, 347], answer=346, correct_when='Shows 346 (number cards, arrow cards or base ten): 346', tool={'k': 'pvchart', 'digits': 346}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 64 − 23 with your number cards.', choices=[40, 41, 42], answer=41, correct_when='Shows 41 (the number cards): 41'),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['75 dirhams', '85 dirhams', '95 dirhams'], answer='85 dirhams', correct_when='Points to or taps 85 dirhams: 85 dirhams', tool={'k': 'coins', 'coins': [50, 25, 10]}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['4:10', '4:15', '4:20'], answer='4:15', correct_when='Points to or taps 4:15: 4:15', tool={'k': 'clock', 'time': '4:15'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='word', prompt='Show the card: A, B or C?', choices=['A', 'B', 'C'], answer='A', correct_when='Shows A: A', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the parts equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No'),
        dict(mode='hold_up', card='fingers', prompt='Show how many equal parts on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'fractionbar', 'den': 4, 'shaded': 0}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 third after the steps: 3 equal parts. Denominator 3. 1 third', tool={'k': 'fractioncircles', 'den': 3, 'shaded': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 sixth after the steps: 6 equal parts. Denominator 6. 1 sixth', tool={'k': 'patternblocks', 'outline': 'hexagon', 'pieces': ['triangle']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 fourth after the steps: 4 equal parts. Denominator 4. 1 fourth', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='hold_up', card='word', prompt='Show the card: halves, thirds or fourths?', choices=['halves', 'thirds', 'fourths'], answer='thirds', correct_when='Shows thirds: thirds (3 equal parts)', tool={'k': 'fractionbar', 'den': 3, 'shaded': 0}),
        dict(mode='tap', card='word', prompt='Point to all the shapes split into 4 equal parts.', choices=['A', 'B', 'C', 'D'], answers=['A', 'C', 'D'], correct_when='Points to A, C and D (B has 4 parts, but they are not equal)', tool={'k': 'fractionbar', 'den': 4, 'shaded': 0}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: do you agree?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The parts are not equal, so it is not 1 third.'),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the card: halves, thirds or fourths?', choices=['halves', 'thirds', 'fourths'], answer='fourths', correct_when='Shows fourths: fourths (4 equal parts)', tool={'k': 'fractioncircles', 'den': 4, 'shaded': 0}),
        dict(mode='say', prompt='Tell me your answer.', frame='Denominator ___.', correct_when='Says it (or points while the adult says it): Denominator 5', tool={'k': 'fractionbar', 'den': 5, 'shaded': 1}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 half', '2 halves'], answer='1 half', correct_when='Points to or taps 1 half: 1 half (1 over 2)', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='point', prompt='Point to all the shapes with 1 third shaded.', correct_when='Points to A and C (B: parts not equal. D: 1 fourth)', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='tap', card='number', prompt='Point to the right answer.', choices=[1, 5, 6, 7], answer=6, correct_when='Points to or taps 6: c) 6', tool={'k': 'fractionbar', 'den': 6, 'shaded': 1}),
        dict(mode='hold_up', card='word', prompt='Show the card: halves, thirds or fourths?', choices=['halves', 'thirds', 'fourths'], answer='halves', correct_when='Shows halves: halves (2 equal parts)', tool={'k': 'fractionbar', 'den': 2, 'shaded': 0}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: do you agree?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The whole is split into 4 equal parts, so 1 fourth is shaded.', tool={'k': 'patternblocks', 'outline': 'triangle', 'big': True}),
        dict(mode='build', prompt='Use the grid to show 1 part.', correct_when='Builds it: Any 4 equal parts (e.g. 4 strips, or a 2 by 2 grid). 1 part is 1 fourth.', tool={'k': 'grid', 'cols': 8, 'rows': 4}),
    ],
    "exit": [
        dict(mode='build', prompt='Use fraction circles to split it into 4 equal parts (fourths).', correct_when='Builds it: A circle cut by 2 lines through the middle (like a plus sign) into 4 equal parts.', tool={'k': 'fractioncircles', 'den': 4, 'shaded': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 sixth after the steps: Denominator 6. 1 sixth', tool={'k': 'fractionbar', 'den': 6, 'shaded': 1}),
    ],
})
