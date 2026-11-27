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
        dict(q=f'Count the money.<div class="vis">{money_svg([1], [50, 25, 10], grade="Grade 3")}</div>{big(f"QR {BOX} and {BOX} dh")}', a="QR 1 and 85 dh",
             slide="Count the money: QR 1, 50 dh, 25 dh and 10 dh. QR ___ and ___ dh", strand="Money", when="last term"),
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
        stem="The shape is split into ___ equal parts. Each part is 1/___ of the area.",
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
        dict(stars=2, prompt="Tiny says, “This shape is split into thirds because it has 3 parts.” Is Tiny right?", svg=G(UNEQ3),
             work=choices(["Yes", "No"]), a="No. The parts have 2, 2 and 4 squares. They are not equal."),
        dict(stars=3, prompt="The squares are the same size. Amira and Omar each shaded 1/4. Who shaded more?",
             svg=row(lab(sqdiag(s=130, shade={0}), "Amira"), lab(rparts([0.25, 0.5, 0.75], w=130, h=130, vertical=False, shade={0}), "Omar"), gap=50),
             work=choices(["Amira", "Omar", "The same"]), a="The same. Both are 1/4 of the same square."),
        dict(stars=3, prompt="Split the rectangle into 3 equal parts. Make the parts different shapes.", svg=gshape([rect_cells(2, 6)], s=44, write=True),
             a="Each part has 4 squares, e.g. a 2 by 2 square, an L shape and another L shape."),
    ],
    exit=[
        dict(prompt="A rectangle is split into 3 equal parts. What fraction of the area is each part?", svg=rparts([1 / 3, 2 / 3], w=300, h=100),
             work=FR(), a="1/3"),
        dict(prompt="Count the squares. Are the parts equal? What fraction of the area is each part?",
             svg=G(TLL, s=46), work=choices(["equal", "not equal"]) + FR(), a="Yes: 3 squares each. Each part is 1/3 of the area."),
    ],
)

# ---------- Guide D (custom, 3.G.A.2), keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 3.G.A.2"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A shape can be split into parts with equal areas, and each part is a unit fraction of the whole: “The shape is split into ___ equal parts. Each part is 1/___ of the area.”</p>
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
<h4>Show call</h4><p>A 2 by 4 rectangle cut into two L shapes of 4 squares each. Ben says, “Not halves: halves must be rectangles.” “Is Ben right?” (No. 4 squares each: same area, so halves.)</p>""",
    "Sheet": sheet_guide("“The shape is split into ___ equal parts. Each part is 1/___ of the area.” “Each part has ___ squares.”", "Squared paper, scissors, paper shapes to fold, pattern blocks, colored pencils."),
}
L["warm_guide"] = warm_guide(["multiply facts", "place value", "money in QR", "time to 5 minutes"],
                             "Read the boxes aloud. Have a multiplication chart, base ten blocks, plain QR notes and coins, a real clock.")
L["learn_guide"] = _gd(intro="In this lesson we will split shapes into parts with the same area. Each equal part is a unit fraction of the whole.",
                       point="Equal parts have equal area: the same number of squares fits in each. They do not need the same shape. 4 equal parts each cover 1/4 of the whole.",
                       watch="Students who call 4 unequal parts fourths. Response: “Count the squares in each part. Equal?”",
                       ell="Pre-teach 3 words: area (sweep a hand over the inside), equal area, unit fraction. Students repeat and point.",
                       student="“The shape is split into ___ equal parts. Each part is 1/___ of the area.” Rehearse: choral, partner, alone.",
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
        tell="“Put a dot in each part as you count.”", ell="Frame: “The shaded part is 1/___ of the area.”",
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
    _gd(point="★★ 3 parts but not thirds.", student="“Tiny is wrong. The parts have 2, 2 and 4 squares.”",
        steps="1. Count the squares in each part. 2. Are they all the same? 3. If not, they are not thirds.",
        tell="“Thirds need 3 EQUAL parts.”", ell="Frame: “Tiny is not right because ___.”",
        tier2="Color each part; count.", watch="Agreeing with Tiny. Response: “Count each part. Same?”",
        reveals="Whether the student checks equal area, not just the number of parts."),
    _gd(point="★★★ 1/4 of the same whole is the same area, whatever the shape.", student="“The same. Both are 1/4 of the same square.”",
        steps="1. Each square is cut into 4 equal parts. 2. Each shaded part is 1/4. 3. Same square, so the same area.",
        tell="“Same whole, same fraction: same area.”", ell="Frame: “They are the same because ___.”",
        tier2="Cut two paper squares; fold one along the diagonals, one into strips. Cut a triangle and a strip and compare.",
        watch="Choosing Amira (the triangle looks bigger). Response: “Each is 1 of 4 equal parts of the same square.”",
        reveals="Equal area does not mean the same shape. Skip if overloaded."),
    _gd(point="★★★ Make equal parts that are different shapes.",
        steps="1. 12 squares in all. 2. 3 parts: 4 squares each. 3. Draw different shapes. 4. Count to check.",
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
INTROS = {
    "prereq": [("In this problem we count the squares that cover a rectangle.", GT(2, 4)), ("In this problem we find halves.", None),
               ("In this problem we name one fourth.", None)],
    "ido": [("In this problem we name each part of a rectangle.", None), ("In this problem we count squares to test equal parts.", GT(4, 4)),
            ("In this problem we check if 4 parts are fourths.", GT(2, 4))],
    "wedo": [("In this problem we split a rectangle into 3 equal parts.", GT(3, 6)), ("In this problem we name a part of a hexagon.", PB),
             ("In this problem we compare squares and strips.", GT(4, 4)), ("In this problem we check a circle for fourths.", None)],
    "youdo": [("Name the shaded part of the rectangle.", None), ("Name the shaded part of the circle.", None), ("Find the shapes with equal parts.", None),
              ("Count squares to test the parts.", GT(3, 4)), ("Split the rectangle into 4 equal parts.", GT(2, 8)), ("Check Tiny's thirds.", GT(2, 4)),
              ("Compare Amira's and Omar's shading.", None), ("Make 3 equal parts with different shapes.", GT(2, 6))],
    "exit": [("Name each part of the rectangle.", None), ("Count squares to test the parts.", GT(3, 3))],
}
for sec, lst in INTROS.items():
    assert len(lst) == len(L[sec]), sec
    for p, (t, tl) in zip(L[sec], lst):
        p["guide"] = _gd(intro=t, tools=tl) + p["guide"]
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
L["warm_domains"] = [w["strand"] for w in L["warm4"]]

from defs._yb20 import no_slash  # noqa: E402
no_slash(L, four="fourth")
