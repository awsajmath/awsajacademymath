"""G3 · Distributive and additive area. Custom CCSS lesson #29 · 3.MD.C.7, 3.MD.C.7.C, 3.MD.C.7.D.
No White Rose step exists. Sources: the CCSS standard 3.MD.C.7 (relate area to the operations of multiplication and
addition) with 3.MD.C.7.C (use tiling to show that the area of a rectangle a by b + c is the sum of a × b and a × c) and
3.MD.C.7.D (find areas of rectilinear figures by splitting them into non-overlapping rectangles and adding the areas);
the site lists no Essential Element of its own for 3.MD.C.7 and refers to EE.4.MD.3 (determine the area of a square or
rectangle by counting units of measure (unit squares)), used for the SPED access notes; our own problems.
Pictures: rectangles split into two colored parts and L shapes made of two rectangles, drawn with svg."""
import svg
from lessons import SBOX, BOX, choices, _gd
from defs._cc_b3 import area, lshape
from defs._w07_g3 import clock

FR = lambda t: f'<p class="frame">{t}</p>'
AB = lambda u=None: FR(f'A {BOX} + B {BOX}') + FR(f'= {BOX}' + (f' {u}' if u else ''))
SPL = lambda **k: area(s=34, **k)

L = dict(
    id="G3_Distributive_and_additive_area", warm_h=30, check_h=48,
    tools=["array", "grid", "multchart"],
    grade="Grade 3",
    title="Distributive and additive area",
    ican="I can split a shape into rectangles, find each area and add them.",
    ccss="3.MD.C.7, 3.MD.C.7.C, 3.MD.C.7.D",
    wrm="Custom CCSS lesson · #29",
    student_intro="In this lesson we will split shapes into 2 rectangles, find each area and add the areas.",
    warm4=[
        dict(q=f'<p class="big">56 + 27 = {SBOX}</p>', a="83", slide="56 + 27 = ___", strand="Addition", when="last week", calc=True),
        dict(q=f'Round 347 to the nearest 100.<div class="vis">{svg.round_line(300, 400, 347)}</div><p class="frame">{BOX}</p>', a="300", slide="Round 347 to the nearest 100.", strand="Place value", when="last month"),
        dict(q=f'Write the time.{clock(7, 15, r=60)}<p class="big">{SBOX}</p>', a="7:15 (quarter past 7)", slide="Write the time.", strand="Time", when="last term"),
        dict(q=f'<p class="big">8 × 7 = {SBOX}</p>', a="56", slide="8 × 7 = ___", strand="Multiplication", when="fluency", calc=True),
    ],
    warm_domains=["Addition", "Time"],
    prereq=[
        dict(q=f'<p class="big">6 × 3 = {SBOX}</p>', a="18", slide="6 × 3 = ___"),
        dict(q=f'Find the area.{area(2, 4, s=30)}<p class="big">{SBOX}</p>', a="8 square units", slide="Find the area: 2 rows of 4 squares."),
        dict(q=f'<p class="big">24 + 18 = {SBOX}</p>', a="42", slide="24 + 18 = ___"),
    ],
    intro=dict(
        vocab=[("split", "cut a shape into 2 rectangles"), ("rectilinear shape", "a shape made of rectangles, with square corners"),
               ("total area", "the areas of the parts added")],
        svg=SPL(rows=4, cols=7, split=4, ptop=("4", "3"), left="4", plabels=("A", "B")),
        rule="Split the shape into 2 rectangles. Find the area of each one. Add the areas.",
        stem="Area A is ___. Area B is ___. ___ + ___ = ___ square units.",
    ),
    ido=[
        dict(prompt="Find the area of each part. Add.", svg=SPL(rows=4, cols=7, split=4, ptop=("4", "3"), left="4", plabels=("A", "B")), work=AB(),
             a="A = 4 × 4 = 16. B = 4 × 3 = 12. 16 + 12 = 28 square units (= 4 × 7).",
             notes="SAY: 'The red line splits 4 × 7 into 4 × 4 and 4 × 3.' A: 16. B: 12. 16 + 12 = 28. CHECK: 4 × 7 = 28. 'Split, multiply each part, add: the same area.'"),
        dict(prompt="Split 3 × 8 into 3 × 5 and 3 × 3. Find the area.", svg=SPL(rows=3, cols=8, split=5, ptop=("5", "3"), left="3", plabels=("A", "B")), work=AB(),
             a="A = 15. B = 9. 15 + 9 = 24 square units.",
             notes="SAY: '3 × 8 is hard? Split 8 into 5 and 3.' 3 × 5 = 15, 3 × 3 = 9, 15 + 9 = 24. 'So 3 × 8 = 24.'"),
        dict(prompt="Find the area of the L shape.", svg=lshape(6, 2, 3, 3, s=30, inner=True), work=AB(),
             a="A = 6 × 2 = 12. B = 3 × 3 = 9. 12 + 9 = 21 square units.",
             notes="SAY: 'This shape is not a rectangle. The red line splits it into 2 rectangles.' A: 6 by 2 = 12. B: 3 by 3 = 9. Add: 21 square units."),
    ],
    wedo=[
        dict(prompt="Use the split to find 6 × 9.", svg=SPL(rows=6, cols=9, split=5, ptop=("5", "4"), left="6", grid=False, plabels=("A", "B")), work=AB(),
             a="A = 6 × 5 = 30. B = 6 × 4 = 24. 30 + 24 = 54. So 6 × 9 = 54.",
             notes="Partners: A finds 6 × 5, B finds 6 × 4. Add: 54. SAY: 'Two easy facts make a hard fact.'"),
        dict(prompt="Find the area of the L shape.", svg=lshape(5, 2, 2, 3, s=32, inner=True), work=AB(), a="A = 10. B = 6. 10 + 6 = 16 square units.",
             notes="ASK: 'Rectangle A: how long, how tall?' (5 by 2.) 'B?' (2 by 3.) 10 + 6 = 16."),
        dict(prompt="Find the area of the L shape.", svg=lshape(7, 3, 4, 2, s=30, grid=False, unit="m", inner=True), work=AB("square m"),
             a="A = 7 × 3 = 21. B = 4 × 2 = 8. 21 + 8 = 29 square m.",
             notes="No squares. ASK: 'Which side lengths go with A?' (7 m and 3 m.) 'With B?' (4 m and 2 m.) 21 + 8 = 29 square m."),
        dict(prompt="Circle the number sentence that matches the picture.", svg=SPL(rows=4, cols=6, split=4, ptop=("4", "2"), left="4"),
             work=choices(["4 × 4 + 4 × 2", "4 + 4 + 2", "4 × 6 + 4"]), a="4 × 4 + 4 × 2 (= 16 + 8 = 24)",
             notes="ASK: 'Part A is 4 rows of 4: 4 × 4. Part B?' (4 × 2.) 'Add them.' 16 + 8 = 24 = 4 × 6."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the area of each part. Add.", svg=SPL(rows=3, cols=6, split=4, ptop=("4", "2"), left="3", plabels=("A", "B")), work=AB(),
             a="A = 12. B = 6. 12 + 6 = 18 square units."),
        dict(stars=1, prompt="Find the area of the L shape.", svg=lshape(4, 2, 2, 2, s=34, inner=True), work=AB(), a="A = 8. B = 4. 8 + 4 = 12 square units."),
        dict(stars=1, prompt="Find the area of each part. Add.", svg=SPL(rows=2, cols=9, split=5, ptop=("5", "4"), left="2", plabels=("A", "B")), work=AB(),
             a="A = 10. B = 8. 10 + 8 = 18 square units."),
        dict(stars=2, prompt="Find the area of the L shape.", svg=lshape(6, 3, 3, 2, s=30, grid=False, unit="cm", inner=True), work=AB("square cm"),
             a="A = 6 × 3 = 18. B = 3 × 2 = 6. 18 + 6 = 24 square cm."),
        dict(stars=2, prompt="Use the split to find 7 × 8.", svg=SPL(rows=7, cols=8, split=5, ptop=("5", "3"), left="7", grid=False, plabels=("A", "B")), work=AB(),
             a="A = 7 × 5 = 35. B = 7 × 3 = 21. 35 + 21 = 56. So 7 × 8 = 56."),
        dict(stars=2, prompt="Find the area of the L shape.", svg=lshape(8, 2, 3, 4, s=28, grid=False, unit="m", inner=True), work=AB("square m"),
             a="A = 8 × 2 = 16. B = 3 × 4 = 12. 16 + 12 = 28 square m."),
        dict(stars=3, prompt="Draw a line to split the shape into 2 rectangles. Find the area.", svg=lshape(5, 3, 2, 2, s=32, split=False, write=True),
             work=AB(), a="e.g. A = 5 × 3 = 15, B = 2 × 2 = 4. 15 + 4 = 19 square units."),
        dict(stars=3, prompt="A room is an L shape. Find the area of the floor.", svg=lshape(9, 4, 5, 3, s=24, grid=False, unit="m", inner=True), work=AB("square m"),
             a="A = 9 × 4 = 36. B = 5 × 3 = 15. 36 + 15 = 51 square m."),
    ],
    exit=[
        dict(prompt="Find the area of each part. Add.", svg=SPL(rows=4, cols=8, split=5, ptop=("5", "3"), left="4", plabels=("A", "B")), work="",
             a="A = 20. B = 12. 20 + 12 = 32 square units."),
        dict(prompt="Find the area of the L shape.", svg=lshape(6, 2, 4, 3, s=30, grid=False, unit="cm", inner=True), work="",
             a="A = 6 × 2 = 12. B = 4 × 3 = 12. 12 + 12 = 24 square cm."),
    ],
)
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]

# ---------- custom guide (Guide D format), 3.MD.C.7.C and D / EE.4.MD.3 (referenced), keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 3.MD.C.7"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Split a shape into 2 rectangles, find each area and add: “Area A is ___. Area B is ___. ___ + ___ = ___ square units.”</p>
<div class="dnm"><b>Do not miss:</b> each rectangle needs its OWN two side lengths. The parts must not overlap. Splitting a rectangle shows 4 × 7 = 4 × 4 + 4 × 3.</div>
<h4>Key model</h4><p>A rectangle split by a red line into two colored parts; an L shape split into rectangles A and B.</p>
<h4>Avoid</h4><p>Perimeter. Multiplying all the side lengths of the L shape together.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, 4 minutes: 1 and 2 first, then 3 and 4. 56 + 27 (last week), rounding (last month), the time (last term), 8 × 7 (fluency).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>6 × 3 = 18.</li><li>Area of 2 rows of 4: 8 square units.</li><li>24 + 18 = 42.</li></ul>
<div class="dnm"><b>Gate:</b> if area as rows × squares is not secure, reteach yesterday's tiles and arrays first (EE.4.MD.3).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>split</b> = cut a shape into 2 rectangles</li><li><b>rectilinear shape</b> = a shape made of rectangles, with square corners</li><li><b>total area</b> = the areas of the parts added</li></ul>
<h4>Teacher words</h4><ul><li>“Split it into 2 rectangles.”</li><li>“Which side lengths go with A? With B?”</li><li>“Add the areas.”</li></ul>
<h4>Routine</h4><p>Split, label A and B, find each area, add, say the total with its unit.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>4 × 7 = 4 × 4 + 4 × 3 on a split rectangle.</li><li>3 × 8 = 3 × 5 + 3 × 3.</li><li>An L shape: 12 + 9 = 21.</li></ol>
<h4>Watch for</h4><ul><li><b>Using the whole height for B:</b> “Which side lengths belong to B only?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A finds area A, partner B finds area B; together they add.</p>
<h4>Watch for</h4><ul><li><b>Adding the side lengths:</b> “Multiply inside each rectangle, then add the 2 areas.”</li></ul>
<h4>If stuck</h4><p>Cut the L shape out of grid paper and count each part's squares.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Grid paper, scissors and a multiplication chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: split rectangles with squares, L shapes with squares. Leave the ★★★ problems until both areas are found correctly.</p>""",
    "Exit": """<h4>Exit ticket (about 5 minutes)</h4><ul><li>20 + 12 = 32. Shows: splits a rectangle (4 × 8).</li><li>12 + 12 = 24 square cm. Shows: L shape without squares.</li></ul>
<h4>Show call</h4><p>“Split the L shape a different way. Is the area the same?” (Yes: the squares do not change.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“Area A is ___. Area B is ___. ___ + ___ = ___ square units.”</p><h4>Support</h4><p>Grid paper, colored pencils, scissors, a multiplication chart.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 problems from earlier lessons.",
                      point="Warm-up is review, not new learning. Boxes 1 and 2 first, then 3 and 4.",
                      tier2="Read each box aloud. Base 10 blocks for box 1, a geared clock for box 3.")
L["learn_guide"] = _gd(intro="In this lesson we will split shapes into 2 rectangles, find each area and add the areas.",
                       point="A big rectangle can be cut into 2 smaller ones. No squares are lost, so the 2 areas add to the whole area.",
                       ell="Pre-teach 3 words: split (a chopping gesture), rectilinear shape (trace the square corners), total area.",
                       student="“Area A is ___. Area B is ___. ___ + ___ = ___ square units.” Rehearse: choral, partner, alone.",
                       tier2="EE.4.MD.3 (area by counting unit squares): color A and B, count the squares in each part, then add.")
AR = lambda r, c, sp=None: {"k": "array", "rows": r, "cols": c, "showTotal": True, **({"split": sp} if sp else {})}
for p, g in zip(L["prereq"], [
    _gd(intro="We multiply 6 by 3.", steps=["6 × 3 is 6 groups of 3.", "Count in 3s: 18."], tools=[{"k": "multchart", "col": 6, "row": 3, "hit": [3, 6]}],
        point="6 groups of 3.", ell="Frame: “6 times 3 is 18.”", tier2="Count in 3s on fingers.", watch="Writing 9 (added). Response: “× means groups of.”"),
    _gd(intro="We find the area.", steps=["2 rows.", "4 in each row.", "2 × 4 = 8."], tools=[AR(2, 4)], point="2 rows of 4 squares: 2 × 4.",
        ell="Frame: “The area is ___ square units.”", tier2="Count the squares.", watch="Writing 6. Response: “Multiply rows and squares.”",
        stuck="Gate: if this is not secure, reteach area with tiles first."),
    _gd(intro="We add 24 and 18.", steps=["24 + 10 = 34.", "34 + 8 = 42."], tools=[{"k": "numberline", "from": 20, "to": 45, "jumps": [[24, 34, "+10"], [34, 42, "+8"]]}],
        point="24 + 18: add tens, then ones.", ell="Frame: “24 plus 18 is ___.”", tier2="Base 10 blocks.", watch="Writing 32 (no exchange). Response: “4 + 8 = 12: exchange.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="We split 4 × 7 into 2 parts.", steps=["A: 4 rows of 4: 4 × 4 = 16.", "B: 4 rows of 3: 4 × 3 = 12.", "Add: 16 + 12 = 28.", "Check: 4 × 7 = 28."],
        tools=[AR(4, 7, 4)], point="Cut 4 × 7 into 4 × 4 and 4 × 3. No squares are lost, so the parts add to 28.", say="“Split, multiply each part, add.”", student="“Area A is 16. Area B is 12. 16 + 12 = 28 square units.”",
        ell="Point to A, then B, as you say each area.", tier2="Color A and B; count each part's squares.", watch="Writing 4 + 7 = 11. Response: “Find each area first.”"),
    _gd(intro="We split 3 × 8 into easier facts.", steps=["Split 8 into 5 and 3.", "A: 3 × 5 = 15.", "B: 3 × 3 = 9.", "15 + 9 = 24."],
        tools=[AR(3, 8, 5)], point="3 × 8 is hard; 3 × 5 and 3 × 3 are easy. The 2 parts still cover every square.", say="“3 × 8 is hard? Split it.”", student="“3 × 8 = 15 + 9 = 24.”",
        ell="Frame: “Area A is ___. Area B is ___.”", tier2="Count in 5s, then 3s.", watch="Using 8 for B (3 × 8). Response: “B is only 3 wide.”"),
    _gd(intro="We find the area of an L shape.", steps=["The red line makes A and B.", "A: 6 × 2 = 12.", "B: 3 × 3 = 9.", "12 + 9 = 21 square units."],
        tools=[{"k": "grid", "rows": 5, "cols": 6}, AR(2, 6), AR(3, 3)], point="The L shape is not 1 rectangle, so cut it into 2 rectangles and add.",
        say="“Which side lengths belong to A? To B?”", student="“Area A is 12. Area B is 9. 21 square units.”", ell="Trace A with a finger, then B.",
        tier2="Cut the shape from grid paper and count.", watch="Using 5 for B's height (the whole side). Response: “B is only 3 tall.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We use a split to find 6 × 9.", steps=["Split 9 into 5 and 4.", "A: 6 × 5 = 30.", "B: 6 × 4 = 24.", "30 + 24 = 54."], tools=[AR(6, 9, 5)],
        point="6 × 9 = 6 × 5 + 6 × 4: the split cuts the rectangle, the area stays the same.", student="“6 × 9 = 30 + 24 = 54.”", ell="Partners: one says A, one says B.", tier2="Multiplication chart for each part.",
        watch="Adding 30 + 4 = 34. Response: “B is 6 × 4.”"),
    _gd(intro="We find the area of the L shape.", steps=["A: 5 × 2 = 10.", "B: 2 × 3 = 6.", "10 + 6 = 16."], tools=[AR(2, 5), AR(3, 2)],
        point="Cut the L into 2 rectangles; count rows × squares in each, then add.", student="“16 square units.”", ell="Frame: “Area A is ___. Area B is ___.”", tier2="Count squares in each part.", watch="Counting a square twice. Response: “Parts do not overlap.”"),
    _gd(intro="We find the area of the L shape with no squares.", steps=["A: 7 m by 3 m: 21.", "B: 4 m by 2 m: 8.", "21 + 8 = 29 square m."], tools=[AR(3, 7), AR(2, 4)],
        point="Use the side lengths to find each rectangle's rows and squares, then add.", student="“29 square m.”", ell="Frame: “___ + ___ = ___ square m.”", tier2="Sketch the squares in B.", watch="Using 5 m (the whole left side) for A. Response: “A is 3 m tall.”"),
    _gd(intro="Which number sentence matches?", steps=["A: 4 rows of 4: 4 × 4.", "B: 4 rows of 2: 4 × 2.", "Add: 4 × 4 + 4 × 2."], tools=[AR(4, 6, 4)],
        point="4 × 4 + 4 × 2: each part is rows × squares; together they make 4 × 6.", student="“4 × 4 + 4 × 2.”", ell="Forced choice between 2 cards.", tier2="Point to each part as you read.",
        watch="Choosing 4 + 4 + 2. Response: “Each part is rows × squares.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="We find each part and add.", steps=["A: 3 × 4 = 12.", "B: 3 × 2 = 6.", "12 + 6 = 18."], tools=[AR(3, 6, 4)], point="3 × 4 and 3 × 2 cover the whole 3 × 6 rectangle.",
        tell="“Find A, then B, then add.”", ell="Frame: “Area A is ___.”", tier2="Count squares.", watch="Writing 9 (adds sides). Response: “Multiply each part.”"),
    _gd(intro="We find the area of the L shape.", steps=["A: 4 × 2 = 8.", "B: 2 × 2 = 4.", "8 + 4 = 12."], tools=[AR(2, 4), AR(2, 2)], point="Cut the L into 2 rectangles; each one is rows × squares.",
        tell="“Count to check.”", ell="Frame: “Area B is ___.”", tier2="Color A and B.", watch="Writing 16 (4 × 4). Response: “Split first.”"),
    _gd(intro="We find each part and add.", steps=["A: 2 × 5 = 10.", "B: 2 × 4 = 8.", "10 + 8 = 18."], tools=[AR(2, 9, 5)], point="2 × 5 and 2 × 4 cover the whole 2 × 9 rectangle.",
        tell="“Both parts have 2 rows.”", ell="Frame: “___ + ___ = ___.”", tier2="Count in 2s.", watch="Writing 11. Response: “Multiply each part.”"),
    _gd(intro="We find the area of the L shape in cm.", steps=["A: 6 × 3 = 18.", "B: 3 × 2 = 6.", "18 + 6 = 24 square cm."], tools=[AR(3, 6), AR(2, 3)],
        point="★★ Find each rectangle from its side lengths; the parts make the L.", tell="“Match each rectangle to its 2 sides.”", ell="Frame: “Area A is ___ square cm.”", tier2="Sketch squares.", watch="Using 5 cm for A. Response: “A is 3 cm tall.”"),
    _gd(intro="We use a split to find 7 × 8.", steps=["Split 8 into 5 and 3.", "A: 7 × 5 = 35.", "B: 7 × 3 = 21.", "35 + 21 = 56."], tools=[AR(7, 8, 5)],
        point="★★ 7 × 8 = 7 × 5 + 7 × 3: two easy facts cover the same squares.", tell="“Use facts you know.”", ell="Frame: “7 × 8 = ___ + ___.”", tier2="Multiplication chart.", watch="Writing 35 + 3 = 38. Response: “B is 7 × 3.”"),
    _gd(intro="We find the area of the L shape in m.", steps=["A: 8 × 2 = 16.", "B: 3 × 4 = 12.", "16 + 12 = 28 square m."], tools=[AR(2, 8), AR(4, 3)],
        point="★★ Each part is rows × squares; add the parts.", tell="“Which sides belong to B?”", ell="Frame: “___ + ___ = ___ square m.”", tier2="Color A and B.", watch="Using 6 m for B's height. Response: “B is 4 m tall.”"),
    _gd(intro="We split the shape ourselves.", steps=["Draw a line to make 2 rectangles.", "A: 5 × 3 = 15.", "B: 2 × 2 = 4.", "15 + 4 = 19."], tools=[{"k": "grid", "rows": 5, "cols": 5}],
        point="★★★ Any split works if it makes 2 rectangles: the total area is the same.", student="“19 square units.”", tell="“Any split works if the parts are rectangles.”", ell="Frame: “I split it into ___ and ___.”",
        tier2="Count the squares to check.", watch="A line that makes a non-rectangle. Response: “Both parts need 4 square corners.”", reveals="Can decompose a rectilinear shape."),
    _gd(intro="We find the area of an L-shaped room.", steps=["A: 9 × 4 = 36.", "B: 5 × 3 = 15.", "36 + 15 = 51 square m."], tools=[AR(4, 9), AR(3, 5)],
        point="★★★ The floor is 2 rectangles; add their areas.", student="“The floor is 51 square m.”", tell="“Split, find each area, add.”", ell="Frame: “The floor is ___ square m.”",
        tier2="Multiplication chart.", watch="Adding the outside sides. Response: “Inside: multiply.”", reveals="Applies additive area."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="We find each part and add.", steps=["A: 4 × 5 = 20.", "B: 4 × 3 = 12.", "20 + 12 = 32."], tools=[AR(4, 8, 5)], point="4 × 5 and 4 × 3 cover the 4 × 8 rectangle.",
        ell="Read the task aloud once.", tier2="No prompting.", watch="Writing 12. Note who adds sides.", reveals="Distributive area."),
    _gd(intro="We find the area of the L shape.", steps=["A: 6 × 2 = 12.", "B: 4 × 3 = 12.", "12 + 12 = 24 square cm."], tools=[AR(2, 6), AR(3, 4)], point="Cut the L into 2 rectangles and add the areas.",
        ell="Read the task aloud once.", tier2="No prompting.", watch="Using 5 cm for B. Note it for tomorrow.", reveals="Additive area from side lengths."),
]): p["guide"] = g

# Visual / concrete support card for every problem (26 Nov), added to each problem's guide.
S = lambda concrete, visual, say, ideas, tools: _gd(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))
TILES = lambda shape: ["Build the shape with square tiles: " + shape + ".", "Push A and B apart. Count the tiles in each part.", "Push them back. Add the 2 counts."]
_SUP = {
    "prereq": [
        S(["Make 6 cups with 3 counters in each.", "Count in 3s: 3, 6 ... 18."], ["Draw 6 rows of 3 dots.", "Count in 3s."], "“6 × 3 is 6 groups of 3.”", "Use 5 × 3 = 15, then 3 more.", [{"k": "array", "rows": 6, "cols": 3, "showTotal": True}]),
        S(["Make 2 rows of 4 square tiles.", "Count the tiles: 8."], ["Draw 2 rows of 4 squares.", "Count by rows: 4, 8."], "“Area is how many squares cover the shape.”", "Write 2 × 4 under the tiles.", [AR(2, 4)]),
        S(["Make 24 and 18 with base 10 blocks.", "Put the ones together: 12 ones. Exchange 10 ones.", "Count: 4 tens and 2 ones."], ["Draw a number line.", "Jump 10 from 24 to 34.", "Jump 8 to 42."],
          "“10 ones make 1 ten.”", "Do 24 + 10 first.", [{"k": "numberline", "from": 20, "to": 45, "jumps": [[24, 34, "+10"], [34, 42, "+8"]]}]),
    ],
    "ido": [
        S(TILES("4 rows of 7, A is 4 columns, B is 3 columns"), ["Draw the 4 by 7 grid.", "Color 4 columns blue (A) and 3 orange (B).", "Write 4 × 4 and 4 × 3."],
          "“We cut the rectangle. No squares are lost.”", "Check: count all 28 squares in 4s.", [AR(4, 7, 4)]),
        S(TILES("3 rows of 8, A is 5 columns, B is 3 columns"), ["Draw 3 rows of 8 squares.", "Draw a line after 5 columns.", "Write 3 × 5 and 3 × 3."],
          "“3 × 5 and 3 × 3 are facts we know.”", "Count in 5s for A, 3s for B.", [AR(3, 8, 5)]),
        S(TILES("A is 2 rows of 6, B is 3 rows of 3 under it"), ["Draw the L on grid paper.", "Color A and B.", "Write 6 × 2 and 3 × 3."],
          "“The L is not 1 rectangle. Make it 2 rectangles.”", "Cut the L out of grid paper along the red line.", [AR(2, 6), AR(3, 3)]),
    ],
    "wedo": [
        S(TILES("6 rows of 9, A is 5 columns, B is 4 columns"), ["Draw a 6 by 9 rectangle.", "Split it after 5.", "Write 6 × 5 and 6 × 4."],
          "“Two easy facts make the hard fact 6 × 9.”", "Use 6 × 10 = 60 and take 6 away to check.", [AR(6, 9, 5)]),
        S(TILES("A is 2 rows of 5, B is 3 rows of 2 under it"), ["Draw the L on grid paper.", "Color A and B.", "Count each part."],
          "“Count each square once. The parts do not overlap.”", "Touch and count A, then B.", [AR(2, 5), AR(3, 2)]),
        S(["Build A: 3 rows of 7 tiles. Build B: 2 rows of 4 tiles.", "Put B under A to make the L.", "Count A, count B, add."], ["Sketch the L.", "Draw the squares inside A and B.", "Write 7 × 3 and 4 × 2."],
          "“Each rectangle uses its own 2 side lengths.”", "Point to the 2 sides of A, then the 2 sides of B.", [AR(3, 7), AR(2, 4)]),
        S(TILES("4 rows of 6, A is 4 columns, B is 2 columns"), ["Draw 4 rows of 6 squares.", "Split after 4 columns.", "Write rows × squares for each part."],
          "“Each part is rows × squares. Then add.”", "Read each card and point to the parts.", [AR(4, 6, 4)]),
    ],
    "youdo": [
        S(TILES("3 rows of 6, A is 4 columns, B is 2 columns"), ["Draw 3 rows of 6.", "Split after 4.", "Write 3 × 4 and 3 × 2."], "“Find A, find B, add.”", "Count in 3s down each column.", [AR(3, 6, 4)]),
        S(TILES("A is 2 rows of 4, B is 2 rows of 2 under it"), ["Draw the L on grid paper.", "Color A and B.", "Write 4 × 2 and 2 × 2."], "“2 rectangles. Find each area. Add.”", "Count the squares to check: 12.", [AR(2, 4), AR(2, 2)]),
        S(TILES("2 rows of 9, A is 5 columns, B is 4 columns"), ["Draw 2 rows of 9.", "Split after 5.", "Write 2 × 5 and 2 × 4."], "“2 × 9 is 2 × 5 and 2 × 4.”", "Count in 2s.", [AR(2, 9, 5)]),
        S(["Build A: 3 rows of 6 tiles. Build B: 2 rows of 3 tiles.", "Make the L. Count each part.", "Add: 18 + 6."], ["Sketch the L.", "Draw the squares in A and B.", "Write 6 × 3 and 3 × 2."],
          "“Match each rectangle to its 2 sides.”", "B is 2 cm tall, not 5 cm.", [AR(3, 6), AR(2, 3)]),
        S(TILES("7 rows of 8, A is 5 columns, B is 3 columns"), ["Draw a 7 by 8 rectangle.", "Split it after 5.", "Write 7 × 5 and 7 × 3."], "“7 × 5 and 7 × 3 are easier than 7 × 8.”", "Count in 5s for A.", [AR(7, 8, 5)]),
        S(["Build A: 2 rows of 8 tiles. Build B: 4 rows of 3 tiles.", "Make the L. Count each part.", "Add: 16 + 12."], ["Sketch the L.", "Draw the squares in A and B.", "Write 8 × 2 and 3 × 4."],
          "“Which 2 sides belong to B?”", "Cover A with paper. Look only at B.", [AR(2, 8), AR(4, 3)]),
        S(["Build the shape with tiles.", "Try a split: lift off a rectangle.", "Count both parts and add."], ["Draw the shape on grid paper.", "Draw a line that makes 2 rectangles.", "Color them and count."],
          "“Any split works if both parts are rectangles.”", "Try the other split too: 3 × 3 and 2 × 5. Same area.", [{"k": "grid", "rows": 5, "cols": 5}, AR(3, 5), AR(2, 2)]),
        S(["Build A: 4 rows of 9 tiles. Build B: 3 rows of 5 tiles.", "Make the L. Count each part.", "Add: 36 + 15."], ["Sketch the room.", "Draw squares in A and B.", "Write 9 × 4 and 5 × 3."],
          "“The floor is 2 rectangles. Add their areas.”", "Use a multiplication chart for 9 × 4.", [AR(4, 9), AR(3, 5)]),
    ],
    "exit": [
        S(TILES("4 rows of 8, A is 5 columns, B is 3 columns"), ["Draw 4 rows of 8.", "Split after 5.", "Write 4 × 5 and 4 × 3."], "“Find A, find B, add.”", "Exit ticket: support only after the student tries alone.", [AR(4, 8, 5)]),
        S(["Build A: 2 rows of 6 tiles. Build B: 3 rows of 4 tiles.", "Count each part and add."], ["Sketch the L.", "Draw squares in A and B."], "“Each rectangle uses its own 2 sides.”", "Exit ticket: support only after the student tries alone.", [AR(2, 6), AR(3, 4)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _p.get("guide", "") + _s

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we add 56 and 27.", steps=["Ones: 6 + 7 = 13. Exchange 10 ones.", "Tens: 5 + 2 + 1 = 8.", "Write 83."],
        point="13 ones is 1 ten and 3 ones, so the tens go up by 1.", ell="Frame: “56 + 27 = ___.”", tier2="Base 10 blocks.",
        watch="Writing 713 (no exchange). Response: “13 ones: exchange 10 ones for 1 ten.”", tools=[{"k": "column", "op": "+", "a": 56, "b": 27}, {"k": "numberline", "from": 50, "to": 90, "step": 1, "labels": [50, 56, 76, 83, 90], "jumps": [[56, 76, "+20"], [76, 83, "+7"]]}],
        support=dict(concrete=["Make 56 and 27 with base 10 blocks.", "Put the ones together: 13. Exchange 10 ones for 1 ten.", "Count: 8 tens and 3 ones."], visual=["Draw a number line.", "Jump 20 from 56 to 76.", "Jump 7 to 83."],
                     say="“Add the tens, then the ones.”", ideas="Round to check: 60 + 30 = 90, close.", tools=[{"k": "bundles", "tens": 5, "ones": 6}])),
    _gd(intro="In this box we round 347 to the nearest 100.", steps=["347 is between 300 and 400.", "Halfway is 350.", "347 is before 350: round down to 300."],
        point="347 is closer to 300 than to 400, so it rounds to 300.", ell="Frame: “347 rounds to ___.”", tier2="Number line 300 to 400 with 350 marked.",
        watch="Writing 350 or 400. Response: “Which hundred is closer?”", tools=[{"k": "numberline", "from": 300, "to": 400, "step": 10, "marks": [347, 350]}],
        support=dict(concrete=["Make 347 with blocks: 3 hundreds, 4 tens, 7 ones.", "Is 4 tens less than 5 tens? Yes: round down."], visual=["Draw a number line 300 to 400.", "Mark 350 in the middle.", "Mark 347."],
                     say="“Look at the tens digit. 4 is less than 5, so round down.”", ideas="Round 357 too: it rounds up.", tools=[{"k": "numberline", "from": 300, "to": 400, "step": 10, "marks": [347, 350]}])),
    _gd(intro="In this box we read the time.", steps=["The minute hand is on 3: 15 minutes.", "The hour hand is just past 7.", "Write 7:15."],
        point="The minute hand on 3 is a quarter of the way around: 15 minutes past 7.", ell="Frame: “It is quarter past ___.”", tier2="A geared clock. Count in 5s to 3.",
        watch="Writing 3:07. Response: “The short hand shows the hour.”", tools=[{"k": "clock", "time": "7:15"}],
        support=dict(concrete=["Use a real clock. Set it to 7:00.", "Move the minute hand to 3: count 5, 10, 15."], visual=["Draw a clock.", "Write 5, 10, 15 by 1, 2, 3."],
                     say="“The long hand shows the minutes. The short hand shows the hour.”", ideas="Show 7:30 too: half past 7.", tools=[{"k": "clock", "time": "7:15"}])),
    _gd(intro="In this box we multiply 8 by 7.", steps=["Read 8 × 7.", "Use 8 × 5 = 40.", "Add 8 × 2 = 16: 56."],
        point="7 is 5 and 2, so 8 × 7 is 8 × 5 and 8 × 2: today's split.", ell="Frame: “8 × 7 = ___.”", tier2="Multiplication chart.",
        watch="Writing 54 or 15. Response: “8 groups of 7. Split 7 into 5 and 2.”", tools=[{"k": "multchart", "hit": [8, 7]}, AR(8, 7, 5)],
        support=dict(concrete=["Make 8 rows of 7 counters.", "Lay a pencil after 5 columns.", "40 and 16: 56."], visual=["Draw an 8 by 7 array.", "Split it after 5 columns."],
                     say="“Split a hard fact into 2 easy facts.”", ideas="Count in 7s on fingers.", tools=[AR(8, 7, 5)])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "base10", "a": 56, "b": 27, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 56, "b": 27}, {"k": "numberline", "from": 50, "to": 90, "step": 1, "labels": [50, 56, 76, 83, 90], "jumps": [[56, 76, "+20"], [76, 83, "+7"]]}],
        [{"k": "numberline", "from": 300, "to": 400, "step": 10, "marks": [347, 350]}, {"k": "compare", "a": 347, "b": 350, "towers": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 347}],
        [{"k": "clock", "time": "7:15"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [3]}],
        [{"k": "array", "rows": 8, "cols": 7, "showTotal": True, "split": 5}, {"k": "countingstick", "step": 7, "ask": [8]}, {"k": "multchart", "hit": [8, 7]}],
    ],
    "prereq": [
        [{"k": "areamodel", "a": 6, "b": 3, "units": True}, {"k": "array", "rows": 6, "cols": 3, "showTotal": True}, {"k": "grid", "cols": 3, "rows": 6}],
        [{"k": "areamodel", "a": 2, "b": 4, "units": True}, {"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "grid", "cols": 4, "rows": 2}],
        [{"k": "numberline", "from": 20, "to": 45, "jumps": [[24, 34, "+10"], [34, 42, "+8"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [24, 18], "answer": 42}, {"k": "column", "op": "+", "a": 24, "b": 18, "mode": "steps"}],
    ],
    "ido": [
        [{"k": "areamodel", "a": 4, "b": 7, "units": True, "split": [[4], [4, 3]]}, {"k": "array", "rows": 4, "cols": 7, "showTotal": True, "split": 4}, {"k": "grid", "cols": 7, "rows": 4}],
        [{"k": "areamodel", "a": 3, "b": 8, "units": True, "split": [[3], [5, 3]]}, {"k": "array", "rows": 3, "cols": 8, "showTotal": True, "split": 5}, {"k": "grid", "cols": 8, "rows": 3}],
        [{"k": "areamodel", "a": 5, "b": 6, "units": True}, {"k": "array", "rows": 2, "cols": 6, "showTotal": True}, {"k": "grid", "rows": 5, "cols": 6}],
    ],
    "wedo": [
        [{"k": "areamodel", "a": 6, "b": 9, "units": True, "split": [[6], [5, 4]]}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True, "split": 5}, {"k": "grid", "cols": 9, "rows": 6}],
        [{"k": "areamodel", "a": 2, "b": 5, "units": True}, {"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "grid", "cols": 5, "rows": 2}],
        [{"k": "areamodel", "a": 3, "b": 7, "units": True}, {"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "grid", "cols": 7, "rows": 3}],
        [{"k": "areamodel", "a": 4, "b": 6, "units": True, "split": [[4], [4, 2]]}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True, "split": 4}, {"k": "grid", "cols": 6, "rows": 4}],
    ],
    "youdo": [
        [{"k": "areamodel", "a": 3, "b": 6, "units": True, "split": [[3], [4, 2]]}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True, "split": 4}, {"k": "grid", "cols": 6, "rows": 3}],
        [{"k": "areamodel", "a": 2, "b": 4, "units": True}, {"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "grid", "cols": 4, "rows": 2}],
        [{"k": "areamodel", "a": 2, "b": 9, "units": True, "split": [[2], [5, 4]]}, {"k": "array", "rows": 2, "cols": 9, "showTotal": True, "split": 5}, {"k": "grid", "cols": 9, "rows": 2}],
        [{"k": "areamodel", "a": 3, "b": 6, "units": True}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 6, "rows": 3}],
        [{"k": "areamodel", "a": 7, "b": 8, "units": True, "split": [[7], [5, 3]]}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True, "split": 5}, {"k": "grid", "cols": 8, "rows": 7}],
        [{"k": "areamodel", "a": 2, "b": 8, "units": True}, {"k": "array", "rows": 2, "cols": 8, "showTotal": True}, {"k": "grid", "cols": 8, "rows": 2}],
        [{"k": "areamodel", "a": 5, "b": 5, "units": True}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "grid", "rows": 5, "cols": 5}],
        [{"k": "areamodel", "a": 4, "b": 9, "units": True}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}, {"k": "grid", "cols": 9, "rows": 4}],
    ],
    "exit": [
        [{"k": "areamodel", "a": 4, "b": 8, "units": True, "split": [[4], [5, 3]]}, {"k": "array", "rows": 4, "cols": 8, "showTotal": True, "split": 5}, {"k": "grid", "cols": 8, "rows": 4}],
        [{"k": "areamodel", "a": 2, "b": 6, "units": True}, {"k": "array", "rows": 2, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 6, "rows": 2}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "base10", "a": 56, "b": 27, "op": "+", "cols": ["T", "O"]}, {"k": "numberline", "from": 50, "to": 90, "step": 1, "labels": [50, 56, 76, 83, 90], "jumps": [[56, 76, "+20"], [76, 83, "+7"]]}),
        ({"k": "base10", "a": 347, "op": "show", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "marks": [347, 350]}),
        ({"k": "clock", "time": "7:15"}, {"k": "clock", "time": "7:15"}),
        ({"k": "array", "rows": 8, "cols": 7, "showTotal": True, "split": 5}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True, "split": 5}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 6, "each": 3, "total": "?", "answer": 18}, {"k": "array", "rows": 6, "cols": 3, "showTotal": True}),
        ({"k": "areatiles", "cols": 4, "rows": 2}, {"k": "grid", "cols": 4, "rows": 2}),
        ({"k": "base10", "a": 24, "b": 18, "op": "+", "cols": ["T", "O"]}, {"k": "numberline", "from": 20, "to": 45, "jumps": [[24, 34, "+10"], [34, 42, "+8"]]}),
    ],
    "ido": [
        ({"k": "areatiles", "cols": 7, "rows": 4}, {"k": "grid", "cols": 7, "rows": 4}),
        ({"k": "areatiles", "cols": 8, "rows": 3}, {"k": "grid", "cols": 8, "rows": 3}),
        ({"k": "areatiles", "cols": 6, "rows": 5}, {"k": "grid", "rows": 5, "cols": 6}),
    ],
    "wedo": [
        ({"k": "areatiles", "cols": 9, "rows": 6}, {"k": "areamodel", "a": 6, "b": 9, "units": True, "split": [[6], [5, 4]]}),
        ({"k": "areatiles", "cols": 5, "rows": 2}, {"k": "grid", "cols": 5, "rows": 2}),
        ({"k": "areatiles", "cols": 7, "rows": 3}, {"k": "grid", "cols": 7, "rows": 3}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
    ],
    "youdo": [
        ({"k": "areatiles", "cols": 6, "rows": 3}, {"k": "areamodel", "a": 3, "b": 6, "units": True, "split": [[3], [4, 2]]}),
        ({"k": "areatiles", "cols": 4, "rows": 2}, {"k": "grid", "cols": 4, "rows": 2}),
        ({"k": "areatiles", "cols": 9, "rows": 2}, {"k": "areamodel", "a": 2, "b": 9, "units": True, "split": [[2], [5, 4]]}),
        ({"k": "areatiles", "cols": 6, "rows": 3}, {"k": "grid", "cols": 6, "rows": 3}),
        ({"k": "areatiles", "cols": 8, "rows": 7}, {"k": "areamodel", "a": 7, "b": 8, "units": True, "split": [[7], [5, 3]]}),
        ({"k": "areatiles", "cols": 8, "rows": 2}, {"k": "grid", "cols": 8, "rows": 2}),
        ({"k": "areatiles", "cols": 5, "rows": 5}, {"k": "grid", "rows": 5, "cols": 5}),
        ({"k": "areatiles", "cols": 9, "rows": 4}, {"k": "grid", "cols": 9, "rows": 4}),
    ],
    "exit": [
        ({"k": "areatiles", "cols": 8, "rows": 4}, {"k": "areamodel", "a": 4, "b": 8, "units": True, "split": [[4], [5, 3]]}),
        ({"k": "areatiles", "cols": 6, "rows": 2}, {"k": "grid", "cols": 6, "rows": 2}),
    ],
})

# Picture fixes G3 (pattern 7, also the assessment items made from these problems): print large on paper.
from defs._pic_size import enlarge as _enlarge2  # noqa: E402
_enlarge2(L, [('exit', 0), ('exit', 1)], 46, 150)

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
