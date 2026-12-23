"""G3 · Partition shapes into equal areas. Custom CCSS lesson #26 · 3.G.A.2.
No White Rose step exists. Sources: the CCSS standard 3.G.A.2 (partition shapes into parts with equal areas; express
the area of each part as a unit fraction of the whole: a shape cut into 4 parts of equal area, each part is 1/4 of
the area); its Essential Element EE.3.G.2 (recognize that shapes can be cut into equal parts) for the SPED access
notes; the MW4K sheets the site lists (halves, thirds and fourths sets; fractions divide and color), reworded and
redrawn. Upgraded 24 Nov: warm4, student intro, intro lines, Qatari money, stacked fraction boxes. Pictures: shapes made of grid squares cut into parts with thick lines, so students COUNT the squares to test
equal area (equal parts do not need the same shape), plus rectangles, circles, hexagons, squares and triangles cut
into equal and unequal parts (non-examples)."""
from lessons import SBOX, BOX, choices, _gd, money_svg
from defs._yb20 import big, fr, xeq, warm_guide, sheet_guide, NC
from defs._w07_g3 import clock
from defs._w07_g3 import gshape, rparts, cparts, hexparts, sqdiag, triparts, lab, row, col, C1, C2, C3, C4
from defs._w07_g3 import rect_cells
_rp, _gs = rparts, gshape          # plain pictures: their white squares are not write-in cells (the sheet sizes them as pictures)
rparts = lambda *a, **k: _rp(*a, **k) if k.get('write') else NC(_rp(*a, **k))
gshape = lambda *a, **k: _gs(*a, **k) if k.get('write') else NC(_gs(*a, **k))

PC = [C1, C2, C3, C4]
G = lambda parts, s=44, shade=None, **k: gshape(parts, s=s, shade=range(len(parts)) if shade is None else shade, fills=PC, **k)
ROWS4 = [[(r, c) for c in range(4)] for r in range(4)]                                       # 4 strips of 4
IOJL = [[(0, 0), (0, 1), (0, 2), (0, 3)], [(1, 0), (1, 1), (2, 0), (2, 1)],
        [(1, 2), (1, 3), (2, 3), (3, 3)], [(2, 2), (3, 0), (3, 1), (3, 2)]]                    # 4 different-looking quarters
SQ_STRIP = [[(0, 0), (0, 1), (1, 0), (1, 1)], [(2, 0), (2, 1), (3, 0), (3, 1)],
            [(r, 2) for r in range(4)], [(r, 3) for r in range(4)]]                            # 2 squares + 2 strips
UNEQ4 = [[(0, 0)], [(1, 0), (1, 1)], [(0, 1), (0, 2)], [(0, 3), (1, 2), (1, 3)]]              # 1, 2, 2, 3 squares
ILJ = [[(0, 0), (0, 1), (0, 2), (0, 3)], [(1, 0), (2, 0), (2, 1), (2, 2)], [(1, 1), (1, 2), (1, 3), (2, 3)]]
UNEQ3 = [[(0, 0), (1, 0)], [(0, 1), (1, 1)], [(0, 2), (0, 3), (1, 2), (1, 3)]]                # 2, 2, 4 squares
TLL = [[(0, 0), (0, 1), (0, 2)], [(1, 0), (2, 0), (2, 1)], [(1, 1), (1, 2), (2, 2)]]                # a strip + 2 L shapes, 3 squares each
EIGHTHS = [k / 8 for k in range(8)]
FR = lambda fs=40: xeq([(None, None)], fs=fs, write=True)
EQ = lambda: FR()
U1 = '<span class="sfrac"><span class="fn">1</span><span class="fd">___</span></span>'   # 1 over a blank, stacked

L = dict(
    id="G3_Partition_shapes_into_equal_areas", warm_h=30, check_h=48,
    tools=["grid", "dots", "counters", "cube"],
    grade="Grade 3",
    title="Partition shapes into equal areas",
    ican="I can split a shape into parts with equal areas and name each part as a unit fraction.",
    ccss="3.G.A.2",
    wrm="Custom CCSS lesson · #26",
    student_intro="In this lesson we will split shapes into parts with the same area. Each equal part is a unit fraction of the whole.",
    warm4=[
        dict(q=big("4 × 9 ="), a="36", slide="4 × 9 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=big("503 − 10 ="), a="493", slide="503 − 10 = ___", strand="Place value", when="last month", calc=True),
        dict(q=f'Count the money.<div class="vis">{money_svg([1], [50, 25, 10], grade="Grade 2")}</div>{big(f"QR {BOX} and {BOX} dh")}', a="QR 1 and 85 dh",
             slide="Count the money: QR 1, 50 dh, 25 dh and 10 dh.", strand="Money", when="last term"),
        dict(q=f'Write the time.<div class="vis">{clock(6, 40, r=70)}</div>{big(f"{BOX} : {BOX}")}', a="6:40",
             slide="What time does the clock show?", strand="Time", when="last term"),
    ],
    prereq=[
        dict(q=f'Count the squares.<div class="vis">{NC(gshape([rect_cells(2, 4)], s=40))}</div>{big(BOX)}', a="8", slide="How many squares cover the rectangle?"),
        dict(q=f'Which shape is cut into halves? {row(lab(rparts([0.5], w=130, h=80), "A"), lab(rparts([0.3], w=130, h=80), "B"), gap=30)}{choices(["A", "B"])}',
             a="A", slide="Which shape is cut into halves? A or B?"),
        dict(q=f'1 of 4 equal parts is shaded. {cparts([0, 0.25, 0.5, 0.75], r=46, shade={0})}{choices(["one half", "one third", "one fourth"])}',
             a="one fourth", slide="1 of 4 equal parts is shaded. What is it called?"),
    ],
    intro=dict(
        vocab=[("area", "the space inside a shape"), ("equal area", "the same amount of space"), ("unit fraction", "1 of the equal parts: 1/4")],
        svg=row(lab(G(ROWS4, s=38, shade={0}), "4 squares"), lab(G(IOJL, s=38, shade={1}), "4 squares"), gap=40),
        rule="Equal parts have the same area. They do not have to be the same shape. If a shape is cut into 4 equal parts, each part is 1/4 of the area.",
        stem=f"The shape is split into ___ equal parts. Each part is {U1} of the area.",
    ),
    ido=[
        dict(prompt="The rectangle is split into equal parts. What fraction of the area is each part?", svg=rparts([0.25, 0.5, 0.75], w=360, h=120, shade={0}),
             work=EQ(), a="4 equal parts. Each part is 1/4 of the area.",
             notes="DO: Touch and count the parts: 1, 2, 3, 4. ASK: 'Are they the same size?' (Yes.) SAY: 'The shape is split into 4 equal parts. Each part is 1/4 of the area.' Write 1/4: '1 part out of 4 equal parts.'"),
        dict(prompt="Count the squares in each part. Are the 4 parts equal?", svg=G(IOJL),
             work=choices(["equal", "not equal"]) + FR(),
             a="Each part has 4 squares. Equal. Each part is 1/4 of the area.",
             notes="THINK ALOUD: 'The parts look different. Are they equal?' Count the squares in each color: 4, 4, 4, 4. SAY: 'Same number of squares, so the same area. Equal parts can be different shapes.' Each part is 1/4."),
        dict(prompt="Is each part 1/4 of the area?", svg=G(UNEQ4),
             work=choices(["Yes", "No"]),
             a="No. The parts have 1, 2, 2 and 3 squares. They are not equal.",
             notes="SAY: 'There are 4 parts. Are they fourths?' Count: 1, 2, 2, 3. 'The areas are different, so the parts are not equal. They are not fourths.' Stress: 4 parts is not enough; they must be equal."),
    ],
    wedo=[
        dict(prompt="Split the rectangle into 3 equal parts. Shade 1/3.", svg=gshape([rect_cells(3, 6)], s=40, write=True),
             a="Each part has 6 squares (e.g. 3 parts of 2 columns). Shade 1 part: 1/3.",
             notes="ASK: 'How many squares in all?' (18.) 'Share them into 3 equal parts: how many in each?' (6.) Partners draw the lines, then count to check: 6, 6, 6. Shade one part. Say: 'Each part is 1/3 of the area.'"),
        dict(prompt="What fraction of the area is shaded?", svg=hexparts(r=80, shade={0}), work=EQ(), a="6 equal parts. The shaded part is 1/6 of the area.",
             notes="Partner A counts the parts; partner B checks they are equal (same triangles). Both say: 'The hexagon is split into 6 equal parts. The shaded part is 1/6 of the area.'"),
        dict(prompt="Count the squares. Are the 4 parts equal?", svg=G(SQ_STRIP),
             work=choices(["equal", "not equal"]) + FR(), a="Equal: 4 squares each. Each part is 1/4 of the area.",
             notes="ASK: 'Two squares and two long strips. Can they all be fourths?' Count: 4, 4, 4, 4. SAY: 'Same area, different shapes. Each part is 1/4.'"),
        dict(prompt="Is the circle split into fourths?", svg=cparts([0, 0.2, 0.5, 0.65], r=80), work=choices(["Yes", "No"]),
             a="No. The 4 parts are not equal.",
             notes="ASK: 'How many parts?' (4.) 'Are they the same size?' (No.) SAY: '4 parts, but not equal parts, so they are not fourths.' Thumbs up or down first, then the reason."),
    ],
    youdo=[
        dict(stars=1, prompt="What fraction of the area is the shaded part?", svg=rparts([k / 6 for k in range(1, 6)], w=360, h=110, shade={0}), work=EQ(),
             a="6 equal parts. The shaded part is 1/6 of the area."),
        dict(stars=1, prompt="What fraction of the area is the shaded part?", svg=cparts(EIGHTHS, r=80, shade={0}), work=EQ(),
             a="8 equal parts. The shaded part is 1/8 of the area."),
        dict(stars=1, prompt="Which shapes are split into equal parts?",
             svg=row(lab(sqdiag(s=100), "A"), lab(rparts([0.3, 0.55], w=130, h=100), "B"), lab(cparts([0, 0.5], r=52), "C"), lab(triparts(0.25, w=120, h=100), "D"), gap=22),
             work=choices(["A", "B", "C", "D"]), a="A and C"),
        dict(stars=2, prompt="Count the squares. Are the parts equal? What fraction of the area is each part?", svg=G(ILJ),
             work=choices(["equal", "not equal"]) + EQ(), a="Equal: 4 squares each. 3 equal parts: each is 1/3 of the area."),
        dict(stars=2, prompt="Split the rectangle into 4 equal parts. Shade 1/4.", svg=gshape([rect_cells(2, 8)], s=40, write=True),
             a="Each part has 4 squares (e.g. 4 squares of 2 by 2). Shade 1 part."),
        dict(stars=2, prompt="Rashid says, “This shape is split into thirds because it has 3 parts.” Is Rashid right?", svg=G(UNEQ3),
             work=choices(["Yes", "No"]), a="No. The parts have 2, 2 and 4 squares. They are not equal."),
        dict(stars=3, prompt="The squares are the same size. Amira and Omar each shaded 1/4. Who shaded more?",
             svg=row(lab(sqdiag(s=130, shade={0}), "Amira"), lab(rparts([0.25, 0.5, 0.75], w=130, h=130, vertical=False, shade={0}), "Omar"), gap=50),
             work=choices(["Amira", "Omar", "The same"]), a="The same. Both are 1/4 of the same square."),
        dict(stars=3, prompt="Split the rectangle into 3 equal parts. Make at least 2 different shapes.", svg=gshape([rect_cells(2, 6)], s=44, write=True),
             a="Each part has 4 squares, e.g. a 2 by 2 square, an L shape and another L shape."),
    ],
    exit=[
        dict(prompt="A rectangle is split into 3 equal parts. What fraction of the area is each part?", svg=None,
             work=FR(), a="1/3"),
        dict(prompt="Count the squares in each part. Are the 3 parts equal?",
             svg=G(TLL, s=32), work=choices(["equal", "not equal"]), a="Equal: 3 squares in each part (each part is 1/3 of the area)."),
    ],
)

# ---------- Guide D (custom, 3.G.A.2), keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 3.G.A.2"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A shape can be split into parts with equal areas, and each part is a unit fraction of the whole: “The shape is split into ___ equal parts. Each part is """ + U1 + """ of the area.”</p>
<div class="dnm"><b>Do not miss:</b> equal parts must have the same AREA, not the same look. Count the squares to check. Parts that are not equal are not fourths (or thirds), even if there are 4 (or 3).</div>
<h4>Key model</h4><p>Shapes made of grid squares, cut with thick lines. Count the squares in each part.</p>
<h4>Avoid</h4><p>Non-unit fractions (next lesson), formal area units (W19). Do not accept “4 parts, so fourths” without checking the parts are equal.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, place value, money in QR, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count the squares that cover a rectangle: 8.</li><li>Halves: equal parts only (A).</li><li>Name one of 4 equal parts: one fourth.</li></ul>
<div class="dnm"><b>Gate:</b> if students choose B (unequal parts) as halves, stop. Fold paper squares into equal and unequal parts and lay them on top of each other before the lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>area</b> = the space inside a shape</li><li><b>equal area</b> = the same amount of space</li><li><b>unit fraction</b> = 1 of the equal parts, like 1/4</li></ul>
<h4>Teacher words</h4><ul><li>“How many parts? Are they equal?”</li><li>“Count the squares in each part.”</li><li>“Same area, different shape: still equal.”</li></ul>
<h4>Routine</h4><p>Count the parts, check they are equal (count squares or match), say the stem, write 1/n.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A rectangle in 4 equal strips: 1/4.</li><li>4 different-looking parts with 4 squares each: still 1/4.</li><li>4 parts with 1, 2, 2 and 3 squares: not fourths.</li></ol>
<h4>Watch for</h4><ul><li><b>“Different shapes, so not equal”:</b> “Count the squares. Same number, same area.”</li><li><b>“4 parts, so fourths”:</b> “Are the parts equal? Count.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A counts the parts, partner B checks they are equal; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Lines that make unequal parts:</b> “Count the squares in each part. Same?”</li><li><b>Naming a fraction for unequal parts:</b> “Only equal parts have a fraction name.”</li></ul>
<h4>If stuck</h4><p>Halves and fourths of a 2 by 4 rectangle first. Cut paper grids and lay parts on top of each other.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Squared paper and colored pencils on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count parts, check equal, name 1/n. Leave the ★★★ problems (same area, different shapes) until equal parts are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3 equal parts: 1/3. Shows: names the unit fraction.</li><li>A strip of 3 squares and two L shapes of 3 squares: equal, 1/3 each. Shows: equal area with different shapes.</li></ul>
<h4>Show call</h4><p>A 2 by 4 rectangle cut into two L shapes of 4 squares each. Bilal says, “Not halves: halves must be rectangles.” “Is Bilal right?” (No. 4 squares each: same area, so halves.)</p>""",
    "Sheet": sheet_guide(f"“The shape is split into ___ equal parts. Each part is {U1} of the area.” “Each part has ___ squares.”", "Squared paper, scissors, paper shapes to fold, pattern blocks, colored pencils."),
}
L["warm_guide"] = warm_guide(["multiply facts", "place value", "money in QR", "time to 5 minutes"],
                             "Read the boxes aloud. Have a multiplication chart, base ten blocks, a QR 1 note and 50, 25 and 10 dh coins, a real clock.")
L["learn_guide"] = _gd(intro="In this lesson we will split shapes into parts with the same area. Each equal part is a unit fraction of the whole.",
                       point="Equal parts have equal area: the same number of squares fits in each. They do not need the same shape. 4 equal parts each cover 1/4 of the whole.",
                       watch="Students who call 4 unequal parts fourths. Response: “Count the squares in each part. Equal?”",
                       ell="Pre-teach 3 words: area (sweep a hand over the inside), equal area, unit fraction. Students repeat and point.",
                       student=f"“The shape is split into ___ equal parts. Each part is {U1} of the area.” Rehearse: choral, partner, alone.",
                       tier2="EE.3.G.2: fold paper shapes into equal parts and lay the parts on top of each other. Count grid squares with a finger.")
for p, g in zip(L["prereq"], [
    _gd(point="Count the squares that cover a rectangle.", say="“Count each square once.”",
        ell="Frame: “There are ___ squares.”", tier2="Touch and count each square; mark it with a dot.",
        watch="Counting the lines (5 or 10). Response: “Count the boxes, not the lines.”"),
    _gd(point="Halves are 2 EQUAL parts.", say="“Are the 2 parts the same size?”",
        ell="Forced choice: “equal or not equal?”", tier2="Fold paper strips: one in half, one off-center.",
        watch="Choosing B. Response: “B has 2 parts, but are they equal?”",
        stuck="Gate: if equal parts are not secure, fold and compare paper shapes before the lesson."),
    _gd(point="One of 4 equal parts is one fourth.", say="“4 equal parts: each is a fourth.”",
        ell="Chorus: “4 equal parts, one fourth.”", tier2="Fold a paper circle in half, then in half again.",
        watch="Saying one half (1 shaded). Response: “How many equal parts in the whole?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="4 equal parts: each is 1/4 of the area.", say="“The shape is split into 4 equal parts.”", student="“Each part is 1/4 of the area.”",
        ell="Point to each part as you count; students echo the stem.", tier2="Fold a paper rectangle into 4 strips.",
        watch="Writing 1/5 (counts the lines). Response: “Count the parts, not the lines.”"),
    _gd(point="Equal area, different shapes.", say="“They look different. Count the squares.”", student="“Each part has 4 squares, so the parts are equal.”",
        ell="Frame: “Each part has ___ squares.”", tier2="Cut the 4 pieces out of squared paper and count the squares.",
        watch="Saying not equal because the shapes differ. Response: “Count. 4, 4, 4, 4: same area.”"),
    _gd(point="4 parts is not enough: they must be equal.", say="“Count the squares in each part.”", student="“No. The parts are not equal.”",
        ell="Frame: “The parts have ___, ___, ___ and ___ squares.”", tier2="Color each part and count its squares.",
        watch="Saying yes because there are 4 parts. Response: “Are they equal? Count.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Make 3 equal parts: 18 squares, 6 in each.", say="“How many squares? Share into 3.”", student="“Each part has 6 squares. One part is 1/3.”",
        ell="Frame: “Each part has ___ squares.”", tier2="Give 18 cubes to share into 3 groups first.",
        watch="Drawing 3 lines (4 parts). Response: “3 parts needs 2 lines.”"),
    _gd(point="6 equal triangles: each is 1/6.", say="“Are the triangles the same size?”", student="“The shaded part is 1/6 of the area.”",
        ell="Partners count aloud; one checks equal.", tier2="Use pattern blocks: 6 triangles cover a hexagon.",
        watch="Writing 1/5 (counts the unshaded parts). Response: “Count ALL the parts.”"),
    _gd(point="Squares and strips can be equal parts.", say="“Two squares and two strips. Count.”", student="“They are equal. Each has 4 squares.”",
        ell="Frame: “They are equal because ___.”", tier2="Count each part with a finger; write the number inside.",
        watch="“Strips are bigger.” Response: “Count the squares: 4 and 4.”"),
    _gd(point="Unequal parts are not fourths.", say="“4 parts. Are they the same size?”", student="“No. The parts are not equal.”",
        ell="Thumbs up or down first, then the stem.", tier2="Trace one part and lay it on another.",
        watch="Saying yes (counts 4 parts). Response: “Fourths are 4 EQUAL parts.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Name the unit fraction: 6 equal parts.",
        steps="1. Count the parts: 6. 2. Check they are equal. 3. Each part is 1/6.",
        tell="“Count the parts, not the lines.”", ell="Frame: “There are ___ equal parts.”",
        tier2="Number the parts 1 to 6.", watch="Writing 1/5 (counts the lines inside). Response: “Count the spaces.”"),
    _gd(point="Circle in 8 equal parts: 1/8.",
        steps="1. Count the parts: 8. 2. They are equal. 3. The shaded part is 1/8.",
        tell="“Put a dot in each part as you count.”", ell=f"Frame: “The shaded part is {U1} of the area.”",
        tier2="Count the parts with a finger.", watch="Writing 1/7 (counts unshaded). Response: “Count all the parts.”"),
    _gd(point="Sort equal from unequal.",
        steps="1. Look at one shape at a time. 2. Are the parts the same size? 3. Circle the letter if yes.",
        tell="“Equal parts: the same size.”", ell="Forced choice for each shape: “equal or not equal?”",
        tier2="Trace a part and lay it on the others.", watch="Choosing D (the line looks straight). Response: “Is the line in the middle?”"),
    _gd(point="★★ Equal area, different shapes: thirds.",
        steps="1. Count the squares in each part: 4, 4, 4. 2. Equal. 3. 3 parts: each is 1/3.",
        tell="“Write the number of squares in each part.”", ell="Frame: “Each part has ___ squares.”",
        tier2="Color each part a different color as you count.", watch="Saying not equal (different shapes). Response: “Count the squares.”"),
    _gd(point="★★ Make 4 equal parts of 16 squares.",
        steps="1. 16 squares in all. 2. 4 parts: 4 squares each. 3. Draw the lines. 4. Count to check. 5. Shade 1 part.",
        tell="“Every part needs 4 squares.”", ell="Frame: “Each part has ___ squares.”",
        tier2="Share 16 cubes into 4 groups first.", watch="Parts of 3, 4, 4, 5. Response: “Count each part. All 4?”"),
    _gd(point="★★ 3 parts but not thirds.", student="“Rashid is wrong. The parts have 2, 2 and 4 squares.”",
        steps="1. Count the squares in each part. 2. Are they all the same? 3. If not, they are not thirds.",
        tell="“Thirds need 3 EQUAL parts.”", ell="Frame: “Rashid is not right because ___.”",
        tier2="Color each part; count.", watch="Agreeing with Rashid. Response: “Count each part. Same?”",
        reveals="Whether the student checks equal area, not just the number of parts."),
    _gd(point="★★★ 1/4 of the same whole is the same area, whatever the shape.", student="“The same. Both are 1/4 of the same square.”",
        steps="1. Each square is cut into 4 equal parts. 2. Each shaded part is 1/4. 3. Same square, so the same area.",
        tell="“Same whole, same fraction: same area.”", ell="Frame: “They are the same because ___.”",
        tier2="Cut two paper squares; fold one along the diagonals, one into strips. Cut a triangle and a strip and compare.",
        watch="Choosing Amira (the triangle looks bigger). Response: “Each is 1 of 4 equal parts of the same square.”",
        reveals="Equal area does not mean the same shape. Skip if overloaded."),
    _gd(point="★★★ Make equal parts that are different shapes.",
        steps="1. 12 squares in all. 2. 3 parts: 4 squares each. 3. Draw at least 2 different shapes. 4. Count to check.",
        tell="“Every part needs 4 squares. The shapes can be different.”", ell="Frame: “Each part has ___ squares.”",
        tier2="Give 3 sets of 4 paper squares to arrange.", watch="Parts of 3 and 5 squares. Response: “Count each part.”",
        reveals="Can design equal areas, not just copy strips."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="3 equal parts: 1/3.", ell="Read the task aloud once.",
        tier2="Shape on the sheet; no prompting.", watch="Writing 3 or 1/2. Note who cannot name the unit fraction.",
        reveals="Names the unit fraction from equal parts."),
    _gd(point="Equal area with different shapes.", ell="Read the task aloud once.",
        tier2="No adult prompting.", watch="Saying not equal (a strip and L shapes). Note it for tomorrow.",
        reveals="Checks equal area by counting squares: 1/3 each."),
]): p["guide"] = g

# ---------- 24 Nov upgrade: the student-facing intro line (and tools) first in every note ----------
GT = lambda r, c: [{"k": "grid", "rows": r, "cols": c}]
PB = [{"k": "patternblocks", "set": "blocks"}]
FB = lambda d, sh=1: [{"k": "fractionbar", "den": d, "shaded": sh, "bars": 1}]
FC = lambda d, sh=1: [{"k": "fractioncircles", "den": d, "shaded": sh}]
INTROS = {
    "prereq": [("In this problem we count the squares that cover a rectangle.", GT(2, 4)), ("In this problem we find halves.", FB(2, 1)),
               ("In this problem we name one fourth.", FC(4))],
    "ido": [("In this problem we name each part of a rectangle.", FB(4, 1)), ("In this problem we count squares to check equal parts.", GT(4, 4)),
            ("In this problem we check if 4 parts are fourths.", GT(2, 4))],
    "wedo": [("In this problem we split a rectangle into 3 equal parts.", GT(3, 6)), ("In this problem we name a part of a hexagon.", PB),
             ("In this problem we compare squares and strips.", GT(4, 4)), ("In this problem we check a circle for fourths.", FC(4))],
    "youdo": [("Name the shaded part of the rectangle.", FB(6, 1)), ("Name the shaded part of the circle.", FC(8)),
              ("Find the shapes with equal parts.", [{"k": "shapes2d", "shapes": ["square", "rectangle", "circle", "triangle"]}] + FC(2)),
              ("Count squares to test the parts.", GT(3, 4)), ("Split the rectangle into 4 equal parts.", GT(2, 8)), ("Check Rashid's thirds.", GT(2, 4)),
              ("Compare Amira's and Omar's shading.", GT(4, 4) + FB(4, 1)), ("Make 3 equal parts with at least 2 different shapes.", GT(2, 6))],
    "exit": [("Name each part of the rectangle.", FB(3, 1)), ("Count squares to test the parts.", GT(3, 3))],
}
for sec, lst in INTROS.items():
    assert len(lst) == len(L[sec]), sec
    for p, (t, tl) in zip(L[sec], lst):
        p["guide"] = _gd(intro=t, tools=tl) + p["guide"]
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
L["warm_domains"] = [w["strand"] for w in L["warm4"]]

from defs._yb20 import no_slash  # noqa: E402
no_slash(L, four="fourth")

# Visual / concrete support card for every problem (27 Nov), appended to each problem's note. Fractions in words.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
_NAME = {2: "half", 3: "third", 4: "fourth", 6: "sixth", 8: "eighth"}
_UF = lambda n, shape, tools: S([f"Fold a paper {shape} into {n} equal parts.", "Open it. Lay the parts on top of each other: they match.", f"Color 1 part: 1 {_NAME[n]}."],
                                ["Touch and count the parts on the picture.", "Check they are the same size.", f"Write 1 on top and {n} below."],
                                f"“{n} equal parts. Each part is 1 {_NAME[n]} of the area.”", "Count the parts, not the lines.", tools)
_SQ = lambda counts, eq, tools: S(["Build each part with square tiles, one color for each part.", "Count the tiles in each part: " + ", ".join(map(str, counts)) + ".",
                                   "Same number in every part: equal area." if eq else "Not the same number: not equal parts."],
                                  ["Write the number of squares inside each part.", "Compare the numbers."],
                                  "“Equal parts have the same area. They can be different shapes.”" if eq else "“The number of parts is not enough. The parts must be equal.”",
                                  "Cut the parts out of squared paper and lay them side by side.", tools)
_SUP = {
    "prereq": [
        S(["Cover a 2 by 4 rectangle with square tiles.", "Count the tiles: 8."], ["Put a dot in each square as you count."], "“Count each square once.”",
          "Count the rows: 4 and 4.", GT(2, 4)),
        _UF(2, "rectangle", FB(2, 1)),
        _UF(4, "circle", FC(4)),
    ],
    "ido": [
        _UF(4, "rectangle", FB(4, 1)),
        _SQ([4, 4, 4, 4], True, GT(4, 4)),
        _SQ([1, 2, 2, 3], False, GT(2, 4)),
    ],
    "wedo": [
        S(["Take 18 square tiles in a 3 by 6 rectangle.", "Share them into 3 groups: 6 in each.", "Draw lines around each group of 6. Shade 1 group."],
          ["Draw 2 lines down the rectangle, 2 columns apart.", "Count 6 squares in each part."], "“3 equal parts: each part has 6 squares. 1 part is 1 third.”",
          "Share 18 cubes into 3 cups first.", GT(3, 6)),
        S(["Cover a hexagon pattern block with 6 green triangles.", "Take 1 triangle away: that is 1 sixth."], ["Count the triangles: 6.", "Check they match."],
          "“6 equal parts. The shaded part is 1 sixth of the area.”", "Count all the parts, shaded and not shaded.", PB),
        _SQ([4, 4, 4, 4], True, GT(4, 4)),
        S(["Cut a paper circle along the lines.", "Lay the parts on top of each other: they do not match."], ["Look at the biggest and the smallest part.", "Are they the same size?"],
          "“Fourths are 4 equal parts. 4 parts is not enough.”", "Fold a paper circle into real fourths and compare.", FC(4)),
    ],
    "youdo": [
        _UF(6, "strip", FB(6, 1)),
        _UF(8, "circle", FC(8)),
        S(["Use paper copies of the 4 shapes.", "Fold each along its lines: do the parts match?"], ["Trace 1 part and lay it on the other parts."],
          "“Equal parts are the same size.”", "Check one shape at a time.", FC(2)),
        _SQ([4, 4, 4], True, GT(3, 4)),
        S(["Take 16 square tiles in a 2 by 8 rectangle.", "Share them into 4 groups of 4.", "Draw lines around each group. Shade 1 group."],
          ["Draw lines every 2 columns.", "Count 4 squares in each part."], "“4 equal parts: 4 squares in each. 1 part is 1 fourth.”", "Share 16 cubes into 4 cups first.", GT(2, 8)),
        _SQ([2, 2, 4], False, GT(2, 4)),
        S(["Cut 2 paper squares the same size.", "Fold one along both diagonals, the other into 4 strips.", "Cut out 1 triangle and 1 strip. Cut and rearrange to compare."],
          ["Both squares are split into 4 equal parts.", "1 part of the same whole is the same area."], "“The same whole and 1 fourth each: the same area.”",
          "Cover each shaded part with the same number of small squares.", GT(4, 4) + FB(4, 1)),
        S(["Take 12 square tiles in a 2 by 6 rectangle.", "Make 3 groups of 4 tiles.", "Make at least 2 different shapes."],
          ["Draw a 2 by 2 square.", "Draw 2 L shapes of 4 squares.", "Count 4 in each part."], "“Every part needs 4 squares. The shapes can be different.”",
          "Start with 3 equal strips, then change 2 of them.", GT(2, 6)),
    ],
    "exit": [
        dict(_UF(3, "rectangle", FB(3, 1)), ideas="Exit ticket: support only after the student tries alone."),
        dict(_SQ([3, 3, 3], True, GT(3, 3)), ideas="Exit ticket: support only after the student tries alone."),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _p["guide"] + _gd(support=_s)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we multiply.", steps=["Read 4 × 9.", "Double 9 is 18.", "Double 18 is 36.", "Write 36."],
        point="4 × 9 is 4 groups of 9. × 4 is double, then double again.", ell="Frame: “4 × 9 = ___.”", tier2="Give a multiplication chart, 9s column.",
        watch="Writing 13 (4 + 9). Response: “4 groups of 9, not 4 + 9.”", tools=[{"k": "multchart", "hit": [4, 9]}, {"k": "equalgroups", "groups": 4, "each": 9, "total": 36}],
        support=S(["Make 4 groups of 9 counters.", "Count in 9s: 9, 18, 27, 36."], ["Draw 4 rows of 9 dots."], "“× 4 is double double.”", "Start with 2 × 9 = 18.",
                  [{"k": "equalgroups", "groups": 4, "each": 9, "total": 36}])),
    _gd(intro="In this box we subtract 10.", steps=["Read 503 − 10.", "503 has 0 tens.", "Exchange 1 hundred for 10 tens.", "Take 1 ten: 493."],
        point="Subtracting 10 takes away 1 ten. With 0 tens we exchange 1 hundred for 10 tens.", ell="Frame: “10 less than 503 is ___.”", tier2="Give base 10 blocks.",
        watch="Writing 403 or 593. Response: “Only 1 ten goes. Exchange a hundred.”", tools=[{"k": "pvchart", "digits": 503}],
        support=S(["Make 503 with base 10.", "Exchange 1 flat for 10 rods.", "Take 1 rod away: 493."], ["Draw a number line from 490 to 510.", "Jump back 10 from 503."],
                  "“− 10 is 1 less ten.”", "Do 53 − 10 first.", [{"k": "numberline", "from": 490, "to": 510, "step": 1, "labels": [490, 500, 510], "marks": [503], "jumps": [[503, 493, "−10"]]}])),
    _gd(intro="In this box we count money.", steps=["Count the note: QR 1.", "Count the coins: 50 dh, 75 dh, 85 dh.", "Write QR 1 and 85 dh."],
        point="Count the notes (riyals) first, then the coins (dirhams), biggest coin first.", ell="Frame: “There is QR ___ and ___ dh.”", tier2="Give play notes and coins.",
        watch="Writing QR 86 (counts the note as 1 and adds). Response: “QR 1 is a note. The coins are dirhams.”", tools=[{"k": "coins", "bills": [1], "coins": [50, 25, 10], "grade": "Grade 2"}],
        support=S(["Put out a play QR 1 note and 50, 25 and 10 dh coins.", "Count on from the biggest coin: 50, 75, 85."], ["Draw the note and coins.", "Write the running total under each coin."],
                  "“Riyals first, then dirhams. 100 dh is QR 1.”", "Count only the coins first.", [{"k": "coins", "bills": [1], "coins": [50, 25, 10], "grade": "Grade 2"}])),
    _gd(intro="In this box we read the time.", steps=["The hour hand is past 6.", "Count the minutes in 5s: 40.", "Write 6:40."],
        point="The short hand shows the hour. The long hand shows the minutes: count in 5s.", ell="Frame: “It is ___ : ___.”", tier2="Give a clock with movable hands.",
        watch="Writing 7:40 (the hour hand is near 7). Response: “The hand has not reached 7 yet.”", tools=[{"k": "clock", "time": "6:40"}],
        support=S(["Set a clock to 6:40.", "Move the long hand from 12 in 5s to 8: 40 minutes."], ["Draw a clock.", "Write 5, 10 ... 40 by the numbers."],
                  "“Count the minutes in 5s.”", "Ask: “Has the hour hand reached 7?”", [{"k": "clock", "time": "6:40"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 4, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9}, {"k": "multchart", "hit": [4, 9]}],
        [{"k": "pvchart", "digits": 503}, {"k": "base10", "a": 503, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 503, "split": True}],
        [{"k": "coins", "bills": [1], "coins": [50, 25, 10], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 190, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 175, "+25"], [175, 185, "+10"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [["QR 1 and 85 dh", "?"]], "answers": [185]}],
        [{"k": "clock", "time": "6:40"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 40, "show": "?", "answer": 40}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [8]}],
    ],
    "prereq": [
        [{"k": "partition", "shape": "rectangle", "parts": 2, "ways": 2}, {"k": "grid", "rows": 2, "cols": 4}, {"k": "areatiles", "cols": 4, "rows": 2}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "circle", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1, "labelParts": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
    ],
    "ido": [
        [{"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1, "bars": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 4, "ways": 2}, {"k": "grid", "rows": 4, "cols": 4}, {"k": "areatiles", "cols": 4, "rows": 4}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "ways": 2}, {"k": "grid", "rows": 2, "cols": 4}, {"k": "areatiles", "cols": 4, "rows": 2}],
    ],
    "wedo": [
        [{"k": "partition", "shape": "rectangle", "parts": 3, "ways": 2}, {"k": "grid", "rows": 3, "cols": 6}, {"k": "areatiles", "cols": 6, "rows": 3}],
        [{"k": "patternblocks", "outline": "hexagon", "pieces": ["triangle", "triangle", "triangle", "triangle", "triangle", "triangle"]}, {"k": "partition", "shape": "hexagon", "parts": 6, "shade": 1}, {"k": "fractionbar", "den": 6, "shaded": 1, "labelParts": True}],
        [{"k": "partition", "shape": "rectangle", "parts": 4, "ways": 2}, {"k": "grid", "rows": 4, "cols": 4}, {"k": "areatiles", "cols": 4, "rows": 4}],
        [{"k": "partition", "shape": "circle", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1, "labelParts": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
    ],
    "youdo": [
        [{"k": "partition", "shape": "rectangle", "parts": 6, "shade": 1}, {"k": "fractionbar", "den": 6, "shaded": 1, "bars": 1}, {"k": "paperfold", "shape": "strip", "parts": 6, "shade": 1}],
        [{"k": "partition", "shape": "circle", "parts": 8, "shade": 1}, {"k": "fractionbar", "den": 8, "shaded": 1, "labelParts": True}, {"k": "fractioncircles", "den": 8, "shaded": 1}],
        [{"k": "partition", "shape": "circle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1, "labelParts": True}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "ways": 2}, {"k": "grid", "rows": 3, "cols": 4}, {"k": "areatiles", "cols": 4, "rows": 3}],
        [{"k": "partition", "shape": "rectangle", "parts": 4, "ways": 2}, {"k": "grid", "rows": 2, "cols": 8}, {"k": "areatiles", "cols": 8, "rows": 2}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "ways": 2}, {"k": "grid", "rows": 2, "cols": 4}, {"k": "areatiles", "cols": 4, "rows": 2}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "ways": 2}, {"k": "grid", "rows": 4, "cols": 4}, {"k": "fractionbar", "den": 4, "shaded": 1, "bars": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 3, "ways": 2}, {"k": "grid", "rows": 2, "cols": 6}, {"k": "areatiles", "cols": 6, "rows": 2}],
    ],
    "exit": [
        [{"k": "partition", "shape": "rectangle", "parts": 3, "shade": 1}, {"k": "fractionbar", "den": 3, "shaded": 1, "bars": 1}, {"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 3, "ways": 2}, {"k": "grid", "rows": 3, "cols": 3}, {"k": "areatiles", "cols": 3, "rows": 3}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 4, "each": 9, "total": 36}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}),
        ({"k": "base10", "a": 503, "op": "show", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 490, "to": 510, "step": 1, "labels": [490, 500, 510], "marks": [503], "jumps": [[503, 493, "−10"]]}),
        ({"k": "coins", "bills": [1], "coins": [50, 25, 10], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 190, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 175, "+25"], [175, 185, "+10"]], "label": "dh"}),
        ({"k": "clock", "time": "6:40"}, {"k": "clock", "time": "6:40"}),
    ],
    "prereq": [
        ({"k": "areatiles", "cols": 4, "rows": 2}, {"k": "partition", "shape": "rectangle", "parts": 2, "ways": 2}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "partition", "shape": "circle", "parts": 4, "shade": 1}),
    ],
    "ido": [
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}),
        ({"k": "areatiles", "cols": 4, "rows": 4}, {"k": "grid", "rows": 4, "cols": 4}),
        ({"k": "areatiles", "cols": 4, "rows": 2}, {"k": "grid", "rows": 2, "cols": 4}),
    ],
    "wedo": [
        ({"k": "areatiles", "cols": 6, "rows": 3}, {"k": "grid", "rows": 3, "cols": 6}),
        ({"k": "patternblocks", "set": "blocks"}, {"k": "partition", "shape": "hexagon", "parts": 6, "shade": 1}),
        ({"k": "areatiles", "cols": 4, "rows": 4}, {"k": "grid", "rows": 4, "cols": 4}),
        ({"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "partition", "shape": "circle", "parts": 4, "shade": 1}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 6, "shade": 1}, {"k": "partition", "shape": "rectangle", "parts": 6, "shade": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 1}, {"k": "partition", "shape": "circle", "parts": 8, "shade": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "partition", "shape": "circle", "parts": 2, "shade": 1}),
        ({"k": "areatiles", "cols": 4, "rows": 3}, {"k": "grid", "rows": 3, "cols": 4}),
        ({"k": "areatiles", "cols": 8, "rows": 2}, {"k": "grid", "rows": 2, "cols": 8}),
        ({"k": "areatiles", "cols": 4, "rows": 2}, {"k": "grid", "rows": 2, "cols": 4}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "grid", "rows": 4, "cols": 4}),
        ({"k": "areatiles", "cols": 6, "rows": 2}, {"k": "grid", "rows": 2, "cols": 6}),
    ],
    "exit": [
        ({"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}, {"k": "partition", "shape": "rectangle", "parts": 3, "shade": 1}),
        ({"k": "areatiles", "cols": 3, "rows": 3}, {"k": "grid", "rows": 3, "cols": 3}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
