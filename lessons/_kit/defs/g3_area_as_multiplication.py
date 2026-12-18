"""G3 · Area as multiplication. Custom CCSS lesson #28 · 3.MD.C.7, 3.MD.C.7.A, 3.MD.C.7.B.
No White Rose step exists. Sources: the CCSS standard 3.MD.C.7 (relate area to the operations of multiplication and
addition) with 3.MD.C.7.A (tile a rectangle and show the area is the same as multiplying the side lengths) and
3.MD.C.7.B (multiply side lengths to find areas of rectangles in real-world problems); the site lists no Essential
Element of its own for 3.MD.C.7 and refers to EE.4.MD.3 (determine the area of a square or rectangle by counting units
of measure (unit squares)), used for the SPED access notes; our own problems.
Pictures: rectangles of unit squares, then plain rectangles with side lengths, drawn with svg."""
from lessons import SBOX, BOX, choices, _gd
frac_html = lambda n, d: f'<span class="sfrac"><span class="fn">{n}</span><span class="fd">{d}</span></span>'  # stacked (render_html.frac_html)
from defs._cc_b3 import area, lab, row
from defs._w07_g3 import rparts
from defs._w10_g2g3 import arr

FR = lambda t: f'<p class="frame">{t}</p>'
RC = lambda r, c, u="square units": FR(f'{BOX} rows of {BOX} squares') + FR(f'{BOX} × {BOX}') + FR(f'= {BOX} {u}')
SQ = lambda u: FR(f'{BOX} × {BOX}') + FR(f'= {BOX} {u}')

L = dict(
    id="G3_Area_as_multiplication", warm_h=30, check_h=48,
    tools=["array", "grid", "multchart", "ruler"],
    grade="Grade 3",
    title="Area as multiplication",
    ican="I can multiply the side lengths of a rectangle to find its area.",
    ccss="3.MD.C.7, 3.MD.C.7.A, 3.MD.C.7.B",
    wrm="Custom CCSS lesson · #28",
    student_intro="In this lesson we will find the area of a rectangle by multiplying: rows × squares in each row.",
    warm4=[
        dict(q=f'<p class="big">48 ÷ 4 = {SBOX}</p>', a="12", slide="48 ÷ 4 = ___", strand="Division", when="last week", calc=True),
        dict(q=f'<p class="big">4 × 30 = {SBOX}</p>', a="120", slide="4 × 30 = ___", strand="Multiply by 10s", when="last month", calc=True),
        dict(q=f'Write the fraction that is shaded.{rparts([0.25, 0.5, 0.75], w=240, h=70, shade={0, 1, 2})}<p class="big">{SBOX}</p>', a="3/4",
             slide="Write the fraction that is shaded.", strand="Fractions", when="last term"),
        dict(q=f'<p class="big">52 − 27 = {SBOX}</p>', a="25", slide="52 − 27 = ___", strand="Subtraction", when="fluency", calc=True),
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
        dict(prompt="Bilal says, “The area is 9 square units.” Circle Yes or No.", svg=area(3, 6, s=36, top="6", left="3"),
             work=choices(["Yes", "No"]) + FR(f"Area = {BOX} square units"), a="No. Bilal added 3 + 6. 3 × 6 = 18 square units.",
             notes="ASK: 'How did Bilal get 9?' (3 + 6.) 'Count a row: 6. How many rows? 3.' SAY: 'Area: rows × squares in each row. 3 × 6 = 18.'"),
        dict(prompt="A rug is 4 m wide and 5 m long. Find the area.", svg=area(4, 5, s=40, grid=False, top="5 m", left="4 m"), work=SQ("square m"),
             a="4 × 5 = 20 square m",
             notes="SAY: 'A real rug: no squares drawn.' Multiply the side lengths: 4 × 5 = 20 square meters."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the area.", svg=area(2, 5, s=40), work=RC(2, 5), a="2 rows of 5. 2 × 5 = 10 square units."),
        dict(stars=1, prompt="Find the area.", svg=area(3, 4, s=40, top="4 cm", left="3 cm"), work=SQ("square cm"), a="3 × 4 = 12 square cm"),
        dict(stars=1, prompt="Find the area of the square.", svg=area(4, 4, s=36), work=RC(4, 4), a="4 rows of 4. 4 × 4 = 16 square units."),
        dict(stars=2, prompt="Find the area.", svg=area(2, 7, s=40, grid=False, top="7 cm", left="2 cm"), work=SQ("square cm"), a="2 × 7 = 14 square cm"),
        dict(stars=2, prompt="A garden is 5 m wide and 7 m long. Find the area.", svg=area(5, 7, s=32, grid=False, top="7 m", left="5 m"), work=SQ("square m"),
             a="5 × 7 = 35 square m"),
        dict(stars=2, wide=True, prompt="The area is 24 square cm. Find the missing side length.", svg=area(3, 8, s=36, grid=False, top="? cm", left="3 cm", inner="24 square cm"),
             work=FR(f'3 × {BOX} = 24') + FR(f'The side is {BOX} cm.'), a="3 × 8 = 24. The side is 8 cm."),
        dict(stars=3, wide=True, prompt="Circle the 2 rectangles with an area of 12 square units.",
             svg=row(lab(area(3, 4, s=32), "A"), lab(area(2, 6, s=32), "B"), lab(area(3, 5, s=32), "C"), gap=28), work=choices(["A", "B", "C"]),
             a="A (3 × 4 = 12) and B (2 × 6 = 12). C is 15."),
        dict(stars=3, wide=True, prompt="A classroom floor is 9 m long and 6 m wide. Square meter tiles cover it. Find how many tiles.",
             svg=area(6, 9, s=30, grid=False, top="9 m", left="6 m"), work=SQ("tiles"), a="6 × 9 = 54 tiles"),
    ],
    exit=[
        dict(prompt="Find the area.", svg=area(5, 6, s=26), work=FR(f"Area = {BOX} square units"), a="30 square units (5 × 6)"),
        dict(prompt="Find the area.", svg=area(4, 7, s=32, grid=False, top="7 cm", left="4 cm"), work=SQ("square cm"), a="4 × 7 = 28 square cm"),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, 4 minutes: 1 and 2 first, then 3 and 4. Divide (last week), multiply by 10s (last month), fractions (last term), subtract (fluency).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>4 × 6 = 24.</li><li>Count the squares: 6.</li><li>3 rows of 5 dots: 15.</li></ul>
<div class="dnm"><b>Gate:</b> if counting squares is not secure, tile rectangles with square tiles and count before the lesson (EE.4.MD.3).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>area</b> = the space inside a shape, in squares</li><li><b>square unit</b> = a square 1 unit long on each side</li><li><b>side length</b> = how long one side is</li></ul>
<h4>Teacher words</h4><ul><li>“How many rows? How many squares in each row?”</li><li>“Rows × squares in each row.”</li><li>“Say the unit: square centimeters.”</li></ul>
<h4>Routine</h4><p>Find the rows, find the squares in a row, multiply, say the area with its unit.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count 15 squares, then 3 rows of 5: the same.</li><li>Side lengths give rows and squares: 4 × 6 = 24 square cm.</li><li>No squares drawn: 3 × 7 = 21 square m.</li></ol>
<h4>Watch for</h4><ul><li><b>Adding the sides:</b> “Area is rows × squares in each row.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A finds the rows, partner B the squares in a row; both say the multiplication.</p>
<h4>Watch for</h4><ul><li><b>Bilal's 3 + 6 = 9:</b> “Count a row. Count the rows. Multiply.”</li><li><b>Units “m” not “square m”:</b> “Area is in squares.”</li></ul>
<h4>If stuck</h4><p>Cover the rectangle with square tiles; then draw the row lines on a plain rectangle.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Square tiles, grid paper and a multiplication chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: area with squares, then with side lengths. Leave the missing side and ★★★ problems until multiplying is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5 × 6 = 30 square units. Shows: rows × squares.</li><li>9 × 8 = 72 square feet. Shows: multiplies side lengths with no picture, writes the unit.</li></ul>
<h4>Show call</h4><p>“A 2 by 9 rectangle and a 3 by 6 rectangle. Which has the greater area?” (The same: 18.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ rows of ___ squares. ___ × ___ = ___ square units.”</p><h4>Support</h4><p>Square tiles, grid paper, a multiplication chart.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 problems from earlier lessons.",
                      point="Warm-up is review, not new learning. Boxes 1 and 2 first, then 3 and 4.",
                      tier2="Read each box aloud. Counters for box 1, base 10 for boxes 2 and 4.")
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
    _gd(intro="Bilal says the area is 9. Is Bilal right?", steps=["Bilal added 3 + 6.", "Count: 3 rows of 6.", "3 × 6 = 18. Circle No."], tools=[AR(3, 6)],
        point="3 + 6 counts only the sides. The inside is 3 rows of 6 squares, so 3 × 6.", student="“No. 3 × 6 = 18 square units.”", ell="Thumbs up or down, then the frame.", tier2="Count the squares to check.", watch="Agreeing with Bilal. Response: “Count them.”"),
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
    _gd(intro="No squares: 2 cm and 7 cm.", steps=["2 rows.", "7 in each row.", "2 × 7 = 14 square cm."], tools=[AR(2, 7), GR(2, 7)], point="2 cm down and 7 cm along: 2 rows of 7 squares, so 2 × 7 counts them.",
        tell="“Imagine the squares.”", ell="Frame: “___ × ___ = ___.”", tier2="Draw the squares lightly.", watch="Writing 9 (7 + 2). Response: “Multiply the sides.”"),
    _gd(intro="A garden is 5 m by 7 m.", steps=["5 rows of 7.", "5 × 7 = 35 square m."], tools=[AR(5, 7), {"k": "multchart", "col": 5, "row": 7, "hit": [7, 5]}],
        point="★★ The garden is 5 rows of 7 square meters.", tell="“Area is the space inside.”", ell="Frame: “The garden is ___ square m.”", tier2="Multiplication chart.", watch="Writing 24 (perimeter). Response: “Inside: multiply.”"),
    _gd(intro="Find the missing side: area 24, one side 3 cm.", steps=["3 rows.", "3 × ? = 24.", "3 × 8 = 24.", "The side is 8 cm."], tools=[AR(3, 8), {"k": "multchart", "col": 3, "hit": [8, 3]}],
        point="The area is 3 rows of squares. 3 rows of how many make 24? Division undoes ×: 24 ÷ 3 = 8.", tell="“3 times what is 24?”", ell="Frame: “The side is ___ cm.”", tier2="Build 24 tiles in 3 rows.", watch="Writing 21 (24 − 3). Response: “3 × ? = 24.”"),
    _gd(intro="Which rectangles have area 12?", steps=["A: 3 × 4 = 12.", "B: 2 × 6 = 12.", "C: 3 × 5 = 15.", "Circle A and B."], tools=[AR(3, 4), AR(2, 6), AR(3, 5)],
        point="★★★ Different rows and columns can cover the same number of squares.", student="“A and B have area 12.”", tell="“Find each area first.”", ell="Frame: “___ has area ___.”",
        tier2="Build 12 tiles in two ways.", watch="Choosing C (looks bigger). Response: “Multiply to check.”", reveals="Area is the number of squares, not the shape."),
    _gd(intro="How many 1 square m tiles cover the floor?", steps=["9 m by 6 m.", "6 rows of 9 tiles.", "6 × 9 = 54 tiles."], tools=[AR(6, 9), {"k": "multchart", "col": 6, "row": 9, "hit": [9, 6]}],
        point="★★★ Each tile is 1 square meter, so the tiles count the area: 6 rows of 9.", student="“54 tiles.”", tell="“One tile is 1 square m.”", ell="Frame: “___ tiles cover the floor.”", tier2="Count by rows of 9.",
        watch="Writing 30 (adds the sides twice). Response: “Tiles cover the inside.”", reveals="Links tiling to multiplying."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="We find the area.", steps=["5 rows of 6.", "5 × 6 = 30 square units."], tools=[AR(5, 6)], point="5 rows of 6 squares: 5 × 6 counts every square.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Writing 11 (5 + 6). Note who adds.", reveals="Multiplies rows and squares."),
    _gd(intro="We find the area from side lengths.", steps=["4 × 7 = 28.", "Write square cm."], tools=[AR(4, 7)], point="4 cm and 7 cm mean 4 rows of 7 squares.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Writing 22 (perimeter). Note it for tomorrow.", reveals="Multiplies side lengths, writes the unit."),
]): p["guide"] = g

# ---------- CCSS test gap (G3 MD test Q8): area word problem with NO picture (branch tgaps) ----------
from defs._tgaps import exit_swap
exit_swap(L, dict(prompt="A rug is 9 feet wide and 8 feet long. Find its area.", work=FR(f"Area = {BOX} square feet"),
    a="9 × 8 = 72 square feet",
    guide=_gd(intro="In this problem there is no picture. We use the 2 side lengths to find the area of the rug.",
        steps=["Picture the rug, or sketch a rectangle. Label 9 ft and 8 ft.", "Area = width × length: 9 × 8.", "9 × 8 = 72. Write 72 square feet."],
        tools=[GR(9, 8), {"k": "multchart", "col": 8, "hit": [9, 8]}],
        point="Area is rows × squares in each row: 9 rows of 8 square feet. The side lengths give the rows and columns, so we do not need the squares drawn.",
        reveals="72 square feet. Students who write 17 add the sides (that is not area); students who write 34 find the distance around.",
        ell="Read aloud. Show “feet” on a ruler. Frame: “The area is ___ square feet.”", tier2="Read aloud; let them sketch a rectangle on grid paper.",
        watch="Adding 9 + 8. Note it for tomorrow.")))

# The old exit 2 (4 × 7 from side lengths) that exit_swap moved to You Do repeats the ★★ side-length problems and pushed
# We Do 3 and 4 off the Extra Practice PDF (slides only): take it out again.
L["youdo"] = [q for q in L["youdo"] if "4 × 7 = 28" not in q["a"]]

# ---------- Visual / concrete support card for every problem, warm-up guides with tools (26 Nov) ----------
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
TL = lambda r, c: S([f"Cover the rectangle with square tiles: {r} rows of {c}.", f"Count 1 row: {c}. Count the rows: {r}.", f"Count all the tiles in {c}s: {r * c}."],
                    [f"Draw {r} rows of {c} squares on grid paper.", f"Write {r} × {c} under it.", "Count by rows to check."],
                    f"“{r} rows of {c} squares. {r} × {c} counts every square.”", f"Count the tiles 1 by 1 first, then by rows: the same {r * c}.", [AR(r, c), GR(r, c)])
SL = lambda r, c, u: S([f"Put square tiles along the {c} side: {c} in a row.", f"Make {r} rows like that.", f"Count the tiles: {r * c}."],
                       [f"Draw the rectangle on grid paper: {r} squares down, {c} along.", "Draw the row lines.", f"Write {r} × {c} = {r * c} {u}."],
                       f"“The side lengths tell the rows and the squares in each row: {r} × {c}.”", "Sketch only the first row, then count the rows.", [AR(r, c), GR(r, c)])
_SUP = {
    "prereq": [
        S(["Make 4 groups of 6 counters.", "Count in 6s: 6, 12, 18, 24."], ["Draw 4 rows of 6 dots.", "Count each row in 6s."], "“4 × 6 is 4 groups of 6.”",
          "Use 2 × 6 = 12, then double it.", [AR(4, 6)]),
        S(["Put a counter on each square.", "Count the counters: 6."], ["Draw a dot in each square as you count."], "“Count each square once.”", "Count the top row, then the bottom row.", [GR(2, 3)]),
        S(["Make 3 rows of 5 counters.", "Count in 5s: 5, 10, 15."], ["Ring each row of 5.", "Count in 5s."], "“3 rows of 5 is 3 × 5.”", "Count the dots 1 by 1 to check.", [AR(3, 5)]),
    ],
    "ido": [TL(3, 5), SL(4, 6, "square cm"), SL(3, 7, "square m")],
    "wedo": [TL(5, 4), SL(2, 8, "square cm"),
             S(["Cover the 3 by 6 rectangle with square tiles.", "Count them: 18, not 9.", "Show 3 + 6 = 9 counts only 2 sides."], ["Draw the 6 squares in 1 row.", "Draw 3 rows.", "Write 3 × 6 = 18."],
               "“Area is the squares inside, not the sides added.”", "Count 1 row of 6, then add rows: 6, 12, 18.", [AR(3, 6), GR(3, 6)]),
             SL(4, 5, "square m")],
    "youdo": [TL(2, 5), SL(3, 4, "square cm"), TL(4, 4), SL(2, 7, "square cm"), SL(5, 7, "square m"),
              S(["Take 24 square tiles.", "Make 3 rows, all the same.", "Count 1 row: 8."], ["Draw 3 rows on grid paper.", "Shade squares row by row until you have 24.", "Count the squares in 1 row."],
                "“3 rows of how many make 24? 24 ÷ 3 = 8.”", "Use the 3s column of the multiplication chart: find 24.", [AR(3, 8), {"k": "multchart", "col": 3}]),
              S(["Take 12 square tiles.", "Make 3 rows of 4. Then 2 rows of 6.", "Try 3 rows of 5: 15, too many."], ["Write the area under each rectangle: A, B and C.", "Circle each 12."],
                "“Different rectangles can have the same area.”", "Find the area of A first, then B, then C.", [AR(3, 4), AR(2, 6), AR(3, 5)]),
              SL(6, 9, "tiles")],
    "exit": [TL(5, 6),
             S(["Sketch the rug on grid paper: 9 squares by 8 squares.", "Count by rows of 8."], ["Draw a rectangle. Label 9 ft and 8 ft.", "Write 9 × 8 = 72."],
               "“The rug is 9 rows of 8 square feet.”", "Exit ticket: support only after the student tries alone.", [GR(9, 8), AR(9, 8)])],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), (_sec, len(_ss), len(L[_sec]))
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we divide.", steps=["Read 48 ÷ 4.", "Think: 4 × what is 48?", "4 × 12 = 48.", "Write 12."], point="48 shared into 4 equal groups is 12 in each: 4 × 12 = 48.",
        ell="Frame: “48 ÷ 4 = ___.”", tier2="Give 4 tens and 8 ones to share.", watch="Writing 44 (48 − 4). Response: “Share into 4 equal groups.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 48, "groups": 4, "each": "?", "answer": 12}, {"k": "bundles", "tens": 4, "ones": 8}],
        support=S(["Make 48 with 4 bundles of 10 and 8 ones.", "Share into 4 groups: 1 ten and 2 ones each.", "Each group is 12."], ["Draw a bar of 48 in 4 equal parts.", "Write 12 in each part."],
                  "“Share the tens, then share the ones.”", "Do 40 ÷ 4 = 10 and 8 ÷ 4 = 2 first.", [{"k": "bundles", "tens": 4, "ones": 8}])),
    _gd(intro="In this box we multiply by a multiple of 10.", steps=["Read 4 × 30.", "30 is 3 tens.", "4 × 3 tens = 12 tens.", "Write 120."], point="4 × 30 is 4 groups of 3 tens: 12 tens is 120.",
        ell="Frame: “4 × 30 = ___.”", tier2="Give 4 groups of 3 ten rods.", watch="Writing 12 (forgets the tens). Response: “12 tens is 120.”",
        tools=[{"k": "equalgroups", "groups": 4, "each": 30, "total": 120}, {"k": "pvchart", "digits": 120}],
        support=S(["Make 4 groups of 3 ten rods.", "Count the rods: 12 tens.", "12 tens is 120."], ["Draw 4 circles with 3 rods in each.", "Count in 30s: 30, 60, 90, 120."],
                  "“4 × 3 = 12, so 4 × 3 tens = 12 tens.”", "Count in 30s on fingers.", [{"k": "equalgroups", "groups": 4, "each": 30, "total": 120}])),
    _gd(intro="In this box we write a fraction.", steps=["Count all the equal parts: 4.", "Count the shaded parts: 3.", "Write 3 over 4."], point="The bar has 4 equal parts and 3 are shaded: 3 fourths.",
        ell="Frame: “___ out of 4 parts are shaded.”", tier2="Give a fraction bar of 4 parts.", watch="Writing 4 over 3. Response: “Shaded parts on top, all parts below.”",
        tools=[{"k": "fractionbar", "den": 4, "shaded": 3}],
        support=S(["Fold a paper strip into 4 equal parts.", "Color 3 parts.", "Count: 3 out of 4."], ["Draw a bar with 4 equal parts.", "Shade 3."],
                  "“The bottom number is all the parts. The top number is the shaded parts.”", "Start with 1 shaded part: 1 fourth.", [{"k": "fractionbar", "den": 4, "shaded": 3}])),
    _gd(intro="In this box we subtract.", steps=["Write 52 − 27 in columns.", "Ones: 2 − 7? Exchange 1 ten for 10 ones.", "12 − 7 = 5.", "4 tens − 2 tens = 2 tens: 25."],
        point="There are not enough ones, so we exchange 1 ten for 10 ones.", ell="Frame: “52 − 27 = ___.”", tier2="Give base 10 to make 52.",
        watch="Writing 35 (7 − 2 in the ones). Response: “Top number first: 2 − 7. Exchange a ten.”",
        tools=[{"k": "column", "op": "-", "a": 52, "b": 27}, {"k": "numberline", "from": 20, "to": 55, "step": 5, "jumps": [[52, 32, "−20"], [32, 25, "−7"]]}],
        support=S(["Make 52 with 5 tens and 2 ones.", "Exchange 1 ten for 10 ones.", "Take away 2 tens and 7 ones.", "Count what is left: 25."],
                  ["Draw a number line.", "Jump back 20 from 52 to 32.", "Jump back 7 from 32 to 25."], "“We need 7 ones but have 2, so we exchange a ten.”",
                  "Do 52 − 20 first, then take 7 more.", [{"k": "column", "op": "-", "a": 52, "b": 27}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "barmodel", "mode": "share", "total": 48, "groups": 4, "each": "?", "answer": 12}, {"k": "array", "rows": 4, "cols": 12, "showTotal": True}, {"k": "sharemat", "total": 48, "groups": 4, "mode": "share", "answer": 12}],
        [{"k": "equalgroups", "groups": 4, "each": 30, "total": 120}, {"k": "pvchart", "digits": 120}, {"k": "barmodel", "mode": "group", "total": 120, "groups": 4, "each": 30}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4", "show": "?"}]}],
        [{"k": "base10", "a": 52, "b": 27, "op": "-", "cols": ["T", "O"]}, {"k": "column", "op": "-", "a": 52, "b": 27}, {"k": "numberline", "from": 20, "to": 55, "step": 5, "jumps": [[52, 32, "−20"], [32, 25, "−7"]]}],
    ],
    "prereq": [
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "areamodel", "a": 4, "b": 6, "units": True}, {"k": "grid", "cols": 6, "rows": 4}],
        [{"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "areamodel", "a": 2, "b": 3, "units": True}, {"k": "grid", "rows": 2, "cols": 3}],
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "areamodel", "a": 3, "b": 5, "units": True}, {"k": "grid", "cols": 5, "rows": 3}],
    ],
    "ido": [
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "areamodel", "a": 3, "b": 5, "units": True}, {"k": "grid", "rows": 3, "cols": 5}],
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "areamodel", "a": 4, "b": 6, "units": True}, {"k": "grid", "rows": 4, "cols": 6}],
        [{"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "areamodel", "a": 3, "b": 7, "units": True}, {"k": "grid", "rows": 3, "cols": 7}],
    ],
    "wedo": [
        [{"k": "array", "rows": 5, "cols": 4, "showTotal": True}, {"k": "areamodel", "a": 5, "b": 4, "units": True}, {"k": "grid", "rows": 5, "cols": 4}],
        [{"k": "array", "rows": 2, "cols": 8, "showTotal": True}, {"k": "areamodel", "a": 2, "b": 8, "units": True}, {"k": "grid", "rows": 2, "cols": 8}],
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "areamodel", "a": 3, "b": 6, "units": True}, {"k": "grid", "rows": 3, "cols": 6}],
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "areamodel", "a": 4, "b": 5, "units": True}, {"k": "grid", "rows": 4, "cols": 5}],
    ],
    "youdo": [
        [{"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "areamodel", "a": 2, "b": 5, "units": True}, {"k": "grid", "rows": 2, "cols": 5}],
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "areamodel", "a": 3, "b": 4, "units": True}, {"k": "grid", "rows": 3, "cols": 4}],
        [{"k": "array", "rows": 4, "cols": 4, "showTotal": True}, {"k": "areamodel", "a": 4, "b": 4, "units": True}, {"k": "grid", "rows": 4, "cols": 4}],
        [{"k": "array", "rows": 2, "cols": 7, "showTotal": True}, {"k": "areamodel", "a": 2, "b": 7, "units": True}, {"k": "grid", "rows": 2, "cols": 7}],
        [{"k": "array", "rows": 5, "cols": 7, "showTotal": True}, {"k": "areamodel", "a": 5, "b": 7, "units": True}, {"k": "grid", "rows": 5, "cols": 7}],
        [{"k": "array", "rows": 3, "cols": 8, "showTotal": True}, {"k": "areamodel", "a": 3, "b": 8, "units": True}, {"k": "grid", "cols": 8, "rows": 3}],
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "areamodel", "a": 3, "b": 4, "units": True}, {"k": "grid", "cols": 4, "rows": 3}],
        [{"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "areamodel", "a": 6, "b": 9, "units": True}, {"k": "grid", "rows": 6, "cols": 9}],
    ],
    "exit": [
        [{"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "areamodel", "a": 5, "b": 6, "units": True}, {"k": "grid", "rows": 5, "cols": 6}],
        [{"k": "array", "rows": 9, "cols": 8, "showTotal": True}, {"k": "areamodel", "a": 9, "b": 8, "units": True}, {"k": "grid", "rows": 9, "cols": 8}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "bundles", "tens": 4, "ones": 8}, {"k": "barmodel", "mode": "share", "total": 48, "groups": 4, "each": "?", "answer": 12}),
        ({"k": "base10", "a": 120, "op": "show", "cols": ["H", "T", "O"]}, {"k": "equalgroups", "groups": 4, "each": 30, "total": 120}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "column", "op": "-", "a": 52, "b": 27}, {"k": "numberline", "from": 20, "to": 55, "step": 5, "jumps": [[52, 32, "−20"], [32, 25, "−7"]]}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 4, "each": 6, "total": "?", "answer": 24}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "grid", "rows": 2, "cols": 3}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "areamodel", "a": 3, "b": 5, "units": True}),
    ],
    "ido": [
        ({"k": "areatiles", "cols": 5, "rows": 3}, {"k": "grid", "rows": 3, "cols": 5}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "grid", "rows": 4, "cols": 6}),
        ({"k": "areatiles", "cols": 7, "rows": 3}, {"k": "grid", "rows": 3, "cols": 7}),
    ],
    "wedo": [
        ({"k": "areatiles", "cols": 4, "rows": 5}, {"k": "grid", "rows": 5, "cols": 4}),
        ({"k": "areatiles", "cols": 8, "rows": 2}, {"k": "grid", "rows": 2, "cols": 8}),
        ({"k": "areatiles", "cols": 6, "rows": 3}, {"k": "grid", "rows": 3, "cols": 6}),
        ({"k": "areatiles", "cols": 5, "rows": 4}, {"k": "grid", "rows": 4, "cols": 5}),
    ],
    "youdo": [
        ({"k": "areatiles", "cols": 5, "rows": 2}, {"k": "grid", "rows": 2, "cols": 5}),
        ({"k": "areatiles", "cols": 4, "rows": 3}, {"k": "grid", "rows": 3, "cols": 4}),
        ({"k": "areatiles", "cols": 4, "rows": 4}, {"k": "grid", "rows": 4, "cols": 4}),
        ({"k": "areatiles", "cols": 7, "rows": 2}, {"k": "grid", "rows": 2, "cols": 7}),
        ({"k": "areatiles", "cols": 7, "rows": 5}, {"k": "grid", "rows": 5, "cols": 7}),
        ({"k": "areatiles", "cols": 8, "rows": 3}, {"k": "grid", "cols": 8, "rows": 3}),
        ({"k": "areatiles", "cols": 4, "rows": 3}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "areatiles", "cols": 9, "rows": 6}, {"k": "grid", "rows": 6, "cols": 9}),
    ],
    "exit": [
        ({"k": "areatiles", "cols": 6, "rows": 5}, {"k": "grid", "rows": 5, "cols": 6}),
        ({"k": "grid", "rows": 9, "cols": 8}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}),
    ],
})
