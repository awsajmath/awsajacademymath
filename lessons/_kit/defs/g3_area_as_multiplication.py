"""G3 · Area as multiplication. Custom CCSS lesson #28 · 3.MD.C.7, 3.MD.C.7.A, 3.MD.C.7.B.
No White Rose step exists. Sources: the CCSS standard 3.MD.C.7 (relate area to the operations of multiplication and
addition) with 3.MD.C.7.A (tile a rectangle and show the area is the same as multiplying the side lengths) and
3.MD.C.7.B (multiply side lengths to find areas of rectangles in real-world problems); the site lists no Essential
Element of its own for 3.MD.C.7 and refers to EE.4.MD.3 (determine the area of a square or rectangle by counting units
of measure (unit squares)), used for the SPED access notes; our own problems.
Pictures: rectangles of unit squares, then plain rectangles with side lengths, drawn with svg."""
from lessons import SBOX, BOX, choices, _gd
from defs._cc_b3 import area, lab, row
from defs._w07_g3 import rparts
from defs._w10_g2g3 import arr

FR = lambda t: f'<p class="frame">{t}</p>'
RC = lambda r, c, u="square units": FR(f'{BOX} rows of {BOX} squares') + FR(f'{BOX} × {BOX}') + FR(f'= {BOX} {u}')
SQ = lambda u: FR(f'{BOX} × {BOX}') + FR(f'= {BOX} {u}')

L = dict(
    id="G3_Area_as_multiplication", warm_h=30, check_h=48,
    tools=["array", "grid", "multchart", "areatiles"],
    grade="Grade 3",
    title="Area as multiplication",
    ican="I can multiply the side lengths of a rectangle to find its area.",
    ccss="3.MD.C.7, 3.MD.C.7.A, 3.MD.C.7.B",
    wrm="Custom CCSS lesson · #28",
    student_intro="In this lesson we will find the area of a rectangle by multiplying: rows × squares in each row.",
    warm4=[
        dict(q=f'<p class="big">48 ÷ 4 = {SBOX}</p>', a="12", slide="48 ÷ 4 = ___", strand="Division", when="last week", calc=True),
        dict(q=f'<p class="big">34 × 10 = {SBOX}</p>', a="340", slide="34 × 10 = ___", strand="Multiplication", when="last month", calc=True),
        dict(q=f'Write the fraction that is shaded.{rparts([0.25, 0.5, 0.75], w=240, h=70, shade={0, 1, 2})}<p class="big">{SBOX}</p>', a="3/4",
             slide="Write the fraction that is shaded.", strand="Fractions", when="last term"),
        dict(q=f'<p class="big">9 × 6 = {SBOX}</p>', a="54", slide="9 × 6 = ___", strand="Multiplication", when="fluency", calc=True),
    ],
    warm_domains=["Division", "Fractions"],
    prereq=[
        dict(q=f'<p class="big">4 × 6 = {SBOX}</p>', a="24", slide="4 × 6 = ___"),
        dict(q=f'Count the squares.{area(2, 3, s=34)}<p class="big">{SBOX}</p>', a="6", slide="Count the squares."),
        dict(q=f'Count the dots. 3 rows of 5.{arr(3, 5, r=9, gap=24)}<p class="big">{SBOX}</p>', a="15", slide="3 rows of 5 dots. 3 × 5 = ___"),
    ],
    intro=dict(
        vocab=[("area", "the space inside a shape, in squares"), ("square unit", "a square 1 unit long on each side"),
               ("side length", "how long one side is")],
        svg=area(3, 5, s=40, top="5 cm", left="3 cm"),
        rule="Area = rows × squares in each row. The side lengths tell us the rows and the squares in each row.",
        stem="There are ___ rows of ___ squares. ___ × ___ = ___ square units.",
    ),
    ido=[
        dict(prompt="Find the area. Count the rows. Count the squares in each row.", svg=area(3, 5, s=40),
             work=RC(3, 5), a="3 rows of 5 squares. 3 × 5 = 15 square units.",
             notes="DO: Count the squares one by one: 15. SAY: 'A faster way.' Count the rows: 3. Squares in each row: 5. '3 rows of 5: 3 × 5 = 15. The area is 15 square units.' Both ways give 15."),
        dict(prompt="Find the area. Use the side lengths.", svg=area(4, 6, s=38, top="6 cm", left="4 cm"),
             work=SQ("square cm"), a="4 × 6 = 24 square cm",
             notes="SAY: 'The top side is 6 cm: 6 squares in each row. The side is 4 cm: 4 rows.' 4 × 6 = 24. 'Each square is 1 square centimeter, so the area is 24 square cm.'"),
        dict(prompt="Find the area. There are no squares. Use the side lengths.", svg=area(3, 7, s=40, grid=False, top="7 m", left="3 m"),
             work=SQ("square m"), a="3 × 7 = 21 square m",
             notes="ASK: 'If we drew the squares, how many rows?' (3.) 'How many in each row?' (7.) Sketch 1 row lightly. SAY: 'We do not need to draw them: 3 × 7 = 21 square meters.'"),
    ],
    wedo=[
        dict(prompt="Find the area.", svg=area(5, 4, s=36), work=RC(5, 4), a="5 rows of 4 squares. 5 × 4 = 20 square units.",
             notes="Partners: A counts the rows (5), B counts the squares in a row (4). Both say: '5 × 4 = 20 square units.'"),
        dict(prompt="Find the area.", svg=area(2, 8, s=36, grid=False, top="8 cm", left="2 cm"), work=SQ("square cm"), a="2 × 8 = 16 square cm",
             notes="ASK: 'How many rows? How many squares in each row?' Multiply the side lengths: 2 × 8 = 16 square cm."),
        dict(prompt="Tiny says, “The area is 9 square units.” Circle Yes or No.", svg=area(3, 6, s=36, top="6", left="3"),
             work=choices(["Yes", "No"]) + SQ("square units"), a="No. Tiny added 3 + 6. 3 × 6 = 18 square units.",
             notes="ASK: 'How did Tiny get 9?' (3 + 6.) 'Count a row: 6. How many rows? 3.' SAY: 'Area: rows × squares in each row. 3 × 6 = 18.'"),
        dict(prompt="A rug is 4 m wide and 5 m long. Find the area.", svg=area(4, 5, s=40, grid=False, top="5 m", left="4 m"), work=SQ("square m"),
             a="4 × 5 = 20 square m",
             notes="SAY: 'A real rug: no squares drawn.' Multiply the side lengths: 4 × 5 = 20 square meters."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the area.", svg=area(2, 5, s=40), work=RC(2, 5), a="2 rows of 5. 2 × 5 = 10 square units."),
        dict(stars=1, prompt="Find the area.", svg=area(3, 4, s=40, top="4 cm", left="3 cm"), work=SQ("square cm"), a="3 × 4 = 12 square cm"),
        dict(stars=1, prompt="Find the area of the square.", svg=area(4, 4, s=36), work=RC(4, 4), a="4 rows of 4. 4 × 4 = 16 square units."),
        dict(stars=2, prompt="Find the area.", svg=area(6, 3, s=30, grid=False, top="3 cm", left="6 cm"), work=SQ("square cm"), a="6 × 3 = 18 square cm"),
        dict(stars=2, prompt="A garden is 5 m wide and 7 m long. Find the area.", svg=area(5, 7, s=32, grid=False, top="7 m", left="5 m"), work=SQ("square m"),
             a="5 × 7 = 35 square m"),
        dict(stars=2, wide=True, prompt="The area is 24 square cm. Find the missing side length.", svg=area(4, 6, s=36, grid=False, top="? cm", left="4 cm", inner="24 square cm"),
             work=FR(f'4 × {BOX} = 24') + FR(f'The side is {BOX} cm.'), a="4 × 6 = 24. The side is 6 cm."),
        dict(stars=3, prompt="Circle the 2 rectangles with an area of 12 square units.",
             svg=row(lab(area(3, 4, s=24), "A"), lab(area(2, 6, s=24), "B"), lab(area(3, 5, s=24), "C"), gap=24), work=choices(["A", "B", "C"]),
             a="A (3 × 4 = 12) and B (2 × 6 = 12). C is 15."),
        dict(stars=3, wide=True, prompt="A classroom floor is 9 m long and 6 m wide. Square meter tiles cover it. Find how many tiles.",
             svg=area(6, 9, s=30, grid=False, top="9 m", left="6 m"), work=SQ("tiles"), a="6 × 9 = 54 tiles"),
    ],
    exit=[
        dict(prompt="Find the area.", svg=area(3, 6, s=36), work="", a="3 × 6 = 18 square units"),
        dict(prompt="Find the area.", svg=area(4, 7, s=32, grid=False, top="7 cm", left="4 cm"), work="", a="4 × 7 = 28 square cm"),
    ],
)
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]

# ---------- custom guide (Guide D format), 3.MD.C.7.A and B / EE.4.MD.3 (referenced), keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 3.MD.C.7"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The area of a rectangle is rows × squares in each row, so we multiply the side lengths: “There are ___ rows of ___ squares. ___ × ___ = ___ square units.”</p>
<div class="dnm"><b>Do not miss:</b> show that counting and multiplying give the SAME area before dropping the squares. Area is in square units (square cm, square m), never just cm.</div>
<h4>Key model</h4><p>Rectangles of unit squares (an array), then plain rectangles with side lengths.</p>
<h4>Avoid</h4><p>Perimeter (next lessons). Do not add the sides.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, 4 minutes: 1 and 2 first, then 3 and 4. Divide (last week), × 10 (last month), fractions (last term), 9 × 6 (fluency).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>4 × 6 = 24.</li><li>Count the squares: 6.</li><li>3 rows of 5 dots: 15.</li></ul>
<div class="dnm"><b>Gate:</b> if counting squares is not secure, tile rectangles with square tiles and count before the lesson (EE.4.MD.3).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>area</b> = the space inside a shape, in squares</li><li><b>square unit</b> = a square 1 unit long on each side</li><li><b>side length</b> = how long one side is</li></ul>
<h4>Teacher words</h4><ul><li>“How many rows? How many squares in each row?”</li><li>“Rows × squares in each row.”</li><li>“Say the unit: square centimeters.”</li></ul>
<h4>Routine</h4><p>Find the rows, find the squares in a row, multiply, say the area with its unit.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count 15 squares, then 3 rows of 5: the same.</li><li>Side lengths give rows and squares: 4 × 6 = 24 square cm.</li><li>No squares drawn: 3 × 7 = 21 square m.</li></ol>
<h4>Watch for</h4><ul><li><b>Adding the sides:</b> “Area is rows × squares in each row.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A finds the rows, partner B the squares in a row; both say the multiplication.</p>
<h4>Watch for</h4><ul><li><b>Tiny's 3 + 6 = 9:</b> “Count a row. Count the rows. Multiply.”</li><li><b>Units “m” not “square m”:</b> “Area is in squares.”</li></ul>
<h4>If stuck</h4><p>Cover the rectangle with square tiles; then draw the row lines on a plain rectangle.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Square tiles, grid paper and a multiplication chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: area with squares, then with side lengths. Leave the missing side and ★★★ problems until multiplying is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3 × 6 = 18 square units. Shows: rows × squares.</li><li>4 × 7 = 28 square cm. Shows: multiplies side lengths, writes the unit.</li></ul>
<h4>Show call</h4><p>“A 2 by 9 rectangle and a 3 by 6 rectangle. Which has the greater area?” (The same: 18.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ rows of ___ squares. ___ × ___ = ___ square units.”</p><h4>Support</h4><p>Square tiles, grid paper, a multiplication chart.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 problems from earlier lessons.",
                      point="Warm-up is review, not new learning. Boxes 1 and 2 first, then 3 and 4.",
                      tier2="Read each box aloud. Counters for box 1, a multiplication chart for box 4.")
L["learn_guide"] = _gd(intro="In this lesson we will find the area of a rectangle by multiplying: rows × squares in each row.",
                       point="Area counts the squares inside. The squares make rows, so rows × squares in each row counts them all.",
                       ell="Pre-teach 3 words: area (sweep a hand over the inside), square unit (show a 1 cm tile), side length (run a finger along a side).",
                       student="“There are ___ rows of ___ squares. ___ × ___ = ___ square units.” Rehearse: choral, partner, alone.",
                       tier2="EE.4.MD.3 (area by counting unit squares): cover each rectangle with square tiles and count, then count again by rows.")
AR = lambda r, c, **k: {"k": "array", "rows": r, "cols": c, "showTotal": True, **k}
GR = lambda r, c: {"k": "grid", "rows": r, "cols": c}
for p, g in zip(L["prereq"], [
    _gd(intro="We multiply 4 by 6.", steps=["4 × 6 is 4 groups of 6.", "Count in 6s: 6, 12, 18, 24."], tools=[{"k": "multchart", "col": 4, "row": 6, "hit": [6, 4]}],
        point="4 groups of 6: count on in 6s or use a fact you know.", ell="Frame: “4 times 6 is 24.”", tier2="Count in 6s on fingers.", watch="Writing 10 (added). Response: “× means groups of.”"),
    _gd(intro="We count the squares.", steps=["Touch each square once.", "Count: 1 to 6."], tools=[GR(2, 3)],
        point="Area is how many squares cover the inside: count each square once.", ell="Frame: “There are ___ squares.”", tier2="Put a counter on each square.",
        watch="Counting lines. Response: “Count the boxes, not the lines.”", stuck="Gate: if this is not secure, tile rectangles with square tiles first."),
    _gd(intro="We write 3 rows of 5 as a multiplication.", steps=["3 rows.", "5 in each row.", "3 × 5 = 15."], tools=[AR(3, 5)],
        point="3 rows of 5 dots is 3 groups of 5, so 3 × 5.", ell="Frame: “3 rows of 5 is 15.”", tier2="Count each row: 5, 10, 15.", watch="Writing 8. Response: “3 rows OF 5.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="We find the area two ways.", steps=["Count every square: 15.", "Count the rows: 3.", "Count the squares in each row: 5.", "3 × 5 = 15 square units. The same."],
        tools=[AR(3, 5), GR(3, 5)], point="The squares sit in 3 rows of 5, so 3 × 5 counts them as fast as counting 1 by 1.", say="“A faster way: rows × squares in each row.”",
        student="“There are 3 rows of 5 squares. 3 × 5 = 15 square units.”", ell="Point to a row as you say “row”.", tier2="Square tiles on the rectangle.",
        watch="Counting the squares in 1 row and stopping. Response: “How many rows?”"),
    _gd(intro="We use the side lengths.", steps=["Top side 6 cm: 6 squares in each row.", "Side 4 cm: 4 rows.", "4 × 6 = 24.", "Say: “24 square cm.”"],
        tools=[AR(4, 6), {"k": "multchart", "col": 4, "row": 6, "hit": [6, 4]}], point="6 cm along the top means 6 squares in each row; 4 cm down means 4 rows.", say="“Each square is 1 square centimeter.”",
        student="“The area is 24 square cm.”", ell="Frame: “___ × ___ = ___ square cm.”", tier2="Count the squares along each side.", watch="Writing 24 cm. Response: “Area is in SQUARE cm.”"),
    _gd(intro="No squares are drawn. We use the side lengths.", steps=["Side 3 m: 3 rows.", "Side 7 m: 7 in each row.", "3 × 7 = 21.", "Say: “21 square m.”"],
        tools=[AR(3, 7), GR(3, 7)], point="No squares drawn, but 3 m by 7 m still means 3 rows of 7 square m.", say="“If we drew the squares, how many rows?”",
        student="“3 × 7 = 21 square m.”", ell="Sketch 1 row lightly.", tier2="Draw the squares on the rectangle first.", watch="Writing 10 or 20 (adds). Response: “Rows × squares in each row.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We find the area of a 5 by 4 rectangle.", steps=["Count the rows: 5.", "Count the squares in a row: 4.", "5 × 4 = 20 square units."], tools=[AR(5, 4)],
        point="5 rows of 4 squares: 5 × 4 counts every square.", student="“5 rows of 4 squares. 20 square units.”", ell="Partners say the stem.", tier2="Tiles.", watch="Writing 9. Response: “Multiply, do not add.”"),
    _gd(intro="We multiply the side lengths.", steps=["2 rows.", "8 in each row.", "2 × 8 = 16 square cm."], tools=[AR(2, 8)],
        point="The sides tell us 2 rows of 8 squares, even with no grid.", student="“The area is 16 square cm.”", ell="Frame: “___ × ___ = ___ square cm.”", tier2="Draw the squares.", watch="Writing 10. Response: “Multiply the sides.”"),
    _gd(intro="Tiny says the area is 9. Is Tiny right?", steps=["Tiny added 3 + 6.", "Count: 3 rows of 6.", "3 × 6 = 18. Circle No."], tools=[AR(3, 6)],
        point="3 + 6 counts only the sides. The inside is 3 rows of 6 squares, so 3 × 6.", student="“No. 3 × 6 = 18 square units.”", ell="Thumbs up or down, then the frame.", tier2="Count the squares to check.", watch="Agreeing with Tiny. Response: “Count them.”"),
    _gd(intro="We find the area of a rug.", steps=["4 m: 4 rows.", "5 m: 5 in each row.", "4 × 5 = 20 square m."], tools=[AR(4, 5)],
        point="The rug is covered by 4 rows of 5 square meters.", student="“The rug is 20 square m.”", ell="Gesture: a flat hand sweeps the rug.", tier2="Sketch 1 m squares.", watch="Writing 18 (perimeter). Response: “Inside, not around.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="We find the area of a 2 by 5 rectangle.", steps=["2 rows.", "5 squares in each row.", "2 × 5 = 10."], tools=[AR(2, 5)], point="2 rows of 5 squares: 2 × 5.",
        tell="“Count the rows, then 1 row.”", ell="Frame: “___ rows of ___ squares.”", tier2="Count all the squares to check.", watch="Writing 7. Response: “Multiply.”"),
    _gd(intro="We use side lengths 3 cm and 4 cm.", steps=["3 rows.", "4 in each row.", "3 × 4 = 12 square cm."], tools=[AR(3, 4)], point="4 cm along means 4 squares in each row; 3 cm down means 3 rows.",
        tell="“Write square cm.”", ell="Frame: “___ × ___ = ___ square cm.”", tier2="Count to check.", watch="Writing 12 cm. Response: “Square cm.”"),
    _gd(intro="We find the area of a square.", steps=["4 rows.", "4 in each row.", "4 × 4 = 16."], tools=[AR(4, 4)], point="A square has 4 rows of 4: the same number each way.",
        tell="“A square is a rectangle too.”", ell="Frame: “4 rows of 4 squares.”", tier2="Count by rows: 4, 8, 12, 16.", watch="Writing 8. Response: “4 rows OF 4.”"),
    _gd(intro="No squares: 6 cm and 3 cm.", steps=["6 rows.", "3 in each row.", "6 × 3 = 18 square cm."], tools=[AR(6, 3)], point="★★ 6 cm down and 3 cm along: 6 rows of 3 squares.",
        tell="“Imagine the squares.”", ell="Frame: “___ × ___ = ___.”", tier2="Draw the squares lightly.", watch="Writing 9. Response: “Multiply the sides.”"),
    _gd(intro="A garden is 5 m by 7 m.", steps=["5 rows of 7.", "5 × 7 = 35 square m."], tools=[AR(5, 7), {"k": "multchart", "col": 5, "row": 7, "hit": [7, 5]}],
        point="★★ The garden is 5 rows of 7 square meters.", tell="“Area is the space inside.”", ell="Frame: “The garden is ___ square m.”", tier2="Multiplication chart.", watch="Writing 24 (perimeter). Response: “Inside: multiply.”"),
    _gd(intro="Find the missing side: area 24, one side 4 cm.", steps=["4 rows.", "4 × ? = 24.", "4 × 6 = 24.", "The side is 6 cm."], tools=[AR(4, 6), {"k": "multchart", "col": 4}],
        point="★★ 4 rows of how many make 24? 4 × ? = 24.", tell="“4 times what is 24?”", ell="Frame: “The side is ___ cm.”", tier2="Build 24 tiles in 4 rows.", watch="Writing 20 (24 − 4). Response: “4 × ? = 24.”"),
    _gd(intro="Which rectangles have area 12?", steps=["A: 3 × 4 = 12.", "B: 2 × 6 = 12.", "C: 3 × 5 = 15.", "Circle A and B."], tools=[AR(3, 4), AR(2, 6), AR(3, 5)],
        point="★★★ Different rows and columns can cover the same number of squares.", student="“A and B have area 12.”", tell="“Find each area first.”", ell="Frame: “___ has area ___.”",
        tier2="Build 12 tiles in two ways.", watch="Choosing C (looks bigger). Response: “Multiply to check.”", reveals="Area is the number of squares, not the shape."),
    _gd(intro="How many 1 square m tiles cover the floor?", steps=["9 m by 6 m.", "6 rows of 9 tiles.", "6 × 9 = 54 tiles."], tools=[AR(6, 9), {"k": "multchart", "col": 6, "row": 9, "hit": [9, 6]}],
        point="★★★ Each tile is 1 square meter, so the tiles count the area: 6 rows of 9.", student="“54 tiles.”", tell="“One tile is 1 square m.”", ell="Frame: “___ tiles cover the floor.”", tier2="Count by rows of 9.",
        watch="Writing 30 (adds the sides twice). Response: “Tiles cover the inside.”", reveals="Links tiling to multiplying."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="We find the area.", steps=["3 rows of 6.", "3 × 6 = 18."], tools=[AR(3, 6)], point="3 rows of 6 squares: 3 × 6.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Writing 9. Note who adds.", reveals="Multiplies rows and squares."),
    _gd(intro="We find the area from side lengths.", steps=["4 × 7 = 28.", "Write square cm."], tools=[AR(4, 7)], point="4 cm and 7 cm mean 4 rows of 7 squares.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Writing 22 (perimeter). Note it for tomorrow.", reveals="Multiplies side lengths, writes the unit."),
]): p["guide"] = g

# ---------- CCSS test gap (G3 MD test Q8): area word problem with NO picture (branch tgaps) ----------
from defs._tgaps import exit_swap
exit_swap(L, dict(wide=True, prompt="A classroom rug is 9 feet wide and 8 feet long. Find its area.", work=SQ("square feet"),
    a="9 × 8 = 72 square feet",
    guide=_gd(intro="In this problem there is no picture. We use the 2 side lengths to find the area of the rug.",
        steps=["Picture the rug, or sketch a rectangle. Label 9 ft and 8 ft.", "Area = width × length: 9 × 8.", "9 × 8 = 72. Write 72 square feet."],
        tools=[GR(9, 8), {"k": "multchart", "col": 8, "hit": [9, 8]}],
        point="Area is rows × squares in each row: 9 rows of 8 square feet. The side lengths give the rows and columns, so we do not need the squares drawn.",
        reveals="72 square feet. Students who write 17 add the sides (that is not area); students who write 34 find the distance around.",
        ell="Read aloud. Show “feet” on a ruler. Frame: “The area is ___ square feet.”", tier2="Read aloud; let them sketch a rectangle on grid paper.",
        watch="Adding 9 + 8. Note it for tomorrow.")))
