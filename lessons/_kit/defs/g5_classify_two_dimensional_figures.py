"""G5 · Classify two-dimensional figures in a hierarchy. Custom CCSS lesson (Awsaj supplement, W29): 5.G.B.3, 5.G.B.4.
No White Rose step. Sources: the CCSS standards 5.G.B.3 ("Understand that attributes belonging to a category of
two-dimensional figures also belong to all subcategories of that category. For example, all rectangles have four right
angles and squares are rectangles, so all squares have four right angles") and 5.G.B.4 ("Classify two-dimensional
figures in a hierarchy based on properties"), and the EE M.EE.5.G.3 / M.EE.5.G.4 ("Sort two-dimensional figures and
identify the attributes, including number of angles, sides, or corners that they have in common") for the Tier 2
access. The hierarchy is the quadrilateral family: quadrilateral, parallelogram, rectangle and rhombus, square
(trapezoids and kites are shown only as quadrilaterals, so no definition question about trapezoids comes up).
Every picture is our own: shapes with equal-side ticks (red), parallel arrows (blue) and right-angle squares."""
from lessons import BOX, SBOX, choices, lines, _gd  # noqa: F401
from defs._cc_b1 import dotgrid
from defs._cc_b6 import quad, quads_row, tree, cubes, triangle_angles, frame, vis, finish, sheet_guide, warm_guide

NAMES = ["quadrilateral", "parallelogram", "rectangle", "rhombus", "square"]
TF = choices(["True", "False"])


def S2(*names, show=("sides", "angles")):
    return {"k": "shapes2d", "shapes": list(names), "show": list(show)}


L = dict(
    id="G5_Classify_two_dimensional_figures_in_a_hierarchy", warm_h=30, check_h=48,
    tools=["shapes2d", "grid", "dots", "angle"],
    grade="Grade 5",
    title="Classify two-dimensional figures in a hierarchy",
    ican="I can sort quadrilaterals by their properties and use the family tree.",
    ccss="5.G.B.3, 5.G.B.4",
    wrm="Custom CCSS lesson · #64",
    student_intro="In this lesson we will sort quadrilaterals by their sides and angles. We will see that one shape can have many names.",
    warm4=[
        dict(q=f'<p class="big">6 × 9 = {SBOX}</p>', a="54", slide="6 × 9 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Count the cubes.<div class="vis">{cubes([(0, 0, 0, 2, 2, 2, "A"), (2, 0, 0, 4, 2, 1, "B")], s=30)}</div><p class="frame">{BOX} cubes</p>',
             a="12 cubes", slide="Count the cubes.", strand="Volume", when="last month", calc=False),
        dict(q=f'Find the missing angle.<div class="vis">{triangle_angles(60, 70)}</div><p class="frame">{BOX}°</p>', a="50°",
             slide="Find the missing angle.", strand="Angles", when="last week", calc=False),
        dict(q=f'<p class="big">⅖ of 30 = {SBOX}</p>', a="12", slide="⅖ of 30 = ___", strand="Fractions", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Count the right angles.<div class="vis">{quad("rectangle", marks=["right"])}</div><p class="frame">{BOX}</p>',
             a="4", slide="Count the right angles in the rectangle."),
        dict(q=f'Circle the shape with 2 pairs of parallel sides.<div class="vis">{quads_row(["trapezoid", "parallelogram"], marks=["arrows"], gap=14)}</div>'
               f'{choices(["A", "B"])}', a="B", slide="Which shape has 2 pairs of parallel sides? A or B?"),
        dict(q=f'Count the equal sides.<div class="vis">{quad("rhombus", marks=["ticks"])}</div><p class="frame">{BOX}</p>',
             a="4", slide="Count the equal sides of the rhombus."),
    ],
    intro=dict(
        vocab=[("quadrilateral", "a 2D shape with 4 sides"), ("parallelogram", "a quadrilateral with 2 pairs of parallel sides"),
               ("hierarchy", "a family tree of shapes: each shape has the properties of the shapes above it")],
        svg=tree(),
        rule="A shape has all the properties of the shapes above it in the tree. A square is a rectangle and a rhombus.",
        stem="A ___ is a ___ because it has ___.",
    ),
    ido=[
        dict(prompt="Circle every name for this square.", svg=quad("square"), work=choices(NAMES),
             a="quadrilateral, parallelogram, rectangle, rhombus, square (all 5)"),
        dict(wide=True, prompt="Write rectangle and rhombus in the family tree.", svg=tree(blanks=["rectangle", "rhombus"]), work="",
             a="rectangle and rhombus in the 2 middle boxes (under parallelogram, above square)"),
    ],
    wedo=[
        dict(prompt="Circle every name for this rectangle.", svg=quad("rectangle"), work=choices(NAMES),
             a="quadrilateral, parallelogram, rectangle"),
        dict(prompt="Circle True or False. All squares are rectangles.", svg=quads_row(["square", "rectangle"], tags=False, labels=["square", "rectangle"]),
             work=TF, a="True: a square has 4 right angles, so it is a rectangle."),
        dict(prompt="Circle True or False. All rectangles are squares.", svg=quads_row(["rectangle", "square"], tags=False, labels=["rectangle", "square"]),
             work=TF, a="False: a rectangle does not always have 4 equal sides."),
        dict(prompt="Circle the property that all parallelograms have.", svg=quad("parallelogram"),
             work=choices(["4 right angles", "2 pairs of parallel sides", "4 equal sides"]), a="2 pairs of parallel sides"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle every name for this rhombus.", svg=quad("rhombus"), work=choices(NAMES),
             a="quadrilateral, parallelogram, rhombus"),
        dict(stars=1, prompt="Circle True or False. All rhombuses are parallelograms.", svg=quads_row(["rhombus", "parallelogram"], tags=False, labels=["rhombus", "parallelogram"]),
             work=TF, a="True: a rhombus has 2 pairs of parallel sides."),
        dict(stars=1, prompt="Count the right angles in the rectangle.", svg=quad("rectangle", marks=["right"]),
             work=frame(f'{BOX}'), a="4 right angles"),
        dict(stars=2, prompt="Circle True or False. All parallelograms are rectangles.", svg=quads_row(["parallelogram", "rectangle"], tags=False, labels=["parallelogram", "rectangle"]),
             work=TF, a="False: a parallelogram does not always have right angles."),
        dict(stars=2, wide=True, prompt="Circle the shapes that are parallelograms.", svg=quads_row(["square", "trapezoid", "rhombus", "kite", "rectangle"], scale=0.8),
             work=choices(["A", "B", "C", "D", "E"]), a="A, C and E (square, rhombus, rectangle)"),
        dict(stars=2, prompt="Circle. A square is a rhombus because it has ___.", svg=quad("square", rot=45, scale=0.9),
             work=choices(["4 equal sides", "4 right angles"]), a="4 equal sides"),
        dict(stars=3, prompt="Sara says a square is not a rectangle. Explain why Sara is wrong.", svg=tree(highlight="square"),
             work=frame("A square is a rectangle because it has") + lines(1),
             a="A square has 4 right angles (and 2 pairs of parallel sides), so it is a rectangle."),
        dict(stars=3, prompt="I have 4 equal sides. I have no right angles. Circle my best name.",
             work=choices(["square", "rhombus", "rectangle", "parallelogram"]),
             a="rhombus (a parallelogram too, but rhombus is the best name)"),
    ],
    exit=[
        dict(wide=True, prompt="Draw 3 different quadrilaterals on the dots. Write the name under each one.", svg=dotgrid(12, 5, 36),
             a="any 3 different quadrilaterals, each named, for example a square, a rectangle and a parallelogram (or a trapezoid, a kite)"),
        dict(wide=True, prompt="Circle every name for this parallelogram.", svg=quad("parallelogram"), work=choices(NAMES),
             a="quadrilateral, parallelogram"),
        dict(wide=True, prompt="Circle True or False. All squares are rhombuses.", svg=quads_row(["square", "rhombus"], tags=False, labels=["square", "rhombus"]),
             work=TF, a="True: a square has 4 equal sides."),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.G.B.3, 5.G.B.4"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Quadrilaterals sit in a family tree: “A shape has all the properties of the shapes above it”, so one shape can have many names.</p>
<div class="dnm"><b>Do not miss:</b> a square is a rectangle (4 right angles) and a rhombus (4 equal sides). The arrow goes one way: all squares are rectangles, but not all rectangles are squares.</div>
<h4>Key model</h4><p>The family tree: quadrilateral, parallelogram, rectangle and rhombus, square. Shapes carry red ticks for equal sides, blue arrows for parallel sides and small squares for right angles.</p>
<h4>Avoid</h4><p>Naming a shape by how it is turned (a square on its corner is still a square). Questions about whether a trapezoid is a parallelogram: books disagree, so we leave it out.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply, volume, angles, fractions.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Right angles: a rectangle has 4.</li><li>Parallel sides: the blue arrows show them.</li><li>Equal sides: the red ticks show them.</li></ul>
<div class="dnm"><b>Gate:</b> if students do not know the marks, teach them first with a paper rectangle: fold to check equal sides, use a corner of paper to check right angles.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>quadrilateral</b> = a 2D shape with 4 sides</li><li><b>parallelogram</b> = a quadrilateral with 2 pairs of parallel sides</li><li><b>hierarchy</b> = a family tree of shapes</li></ul>
<h4>Teacher words</h4><ul><li>“What properties does it have?”</li><li>“Is it a rectangle? Check the right angles.”</li><li>“Is it a rhombus? Check the sides.”</li></ul>
<h4>Routine</h4><p>Count the sides, look for arrows, ticks and right angles, then walk down the tree. Say the stem: choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>One square, 5 names: check each box of the tree.</li><li>Fill the tree: rectangle (right angles) and rhombus (equal sides) both lead to square.</li></ol>
<h4>Watch for</h4><ul><li><b>“It is a square, not a rectangle”</b>: “Does it have 4 right angles? Then it is a rectangle too.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says a property, partner B finds it on the shape. Stem: “A ___ is a ___ because it has ___.”</p>
<h4>Watch for</h4><ul><li><b>Turning the statement around:</b> all squares are rectangles is true; all rectangles are squares is false.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. The family tree stays on the board.</p>
<h4>Skip if overloaded</h4><p>Protect: every name for one shape, and true or false with squares and rectangles. Leave the ★★★ explain and riddle for later.</p>""",
    "Exit": """<h4>Exit ticket (about 6 minutes)</h4><ul><li>3 different quadrilaterals, each named. Shows: knows the properties well enough to draw them.</li><li>Quadrilateral, parallelogram. Shows: no right angles and sides not all equal, so not a rectangle or rhombus.</li><li>True. Shows: a square has 4 equal sides, so it is a rhombus.</li></ul>
<h4>Show call</h4><p>Show a rhombus turned on its side. “Is it a square?” (No: no right angles.) “Is it a parallelogram?” (Yes: 2 pairs of parallel sides.)</p>""",
    "Sheet": sheet_guide("“A ___ is a ___ because it has ___.” “All ___ are ___.”",
                         "Paper shapes (square, rectangle, rhombus, parallelogram, trapezoid, kite), a paper corner to test right angles, a ruler."),
}
L["warm_guide"] = warm_guide(["multiply", "volume", "angles", "fractions"],
                             "Allow a times table square for boxes 1 and 4. Box 3: “The 3 angles make 180°.”")
L["learn_guide"] = _gd(
    intro="In this lesson we will sort quadrilaterals by their properties and use the family tree.",
    point="A shape has all the properties of the shapes above it, so a square is also a rectangle, a rhombus, a parallelogram and a quadrilateral.",
    ell="Pre-teach quadrilateral, parallelogram, hierarchy. Point to each box of the tree. Frame: “A ___ is a ___ because it has ___.”",
    student="“A square is a rectangle and a rhombus.” Choral, partner, alone.",
    tier2="EE access (M.EE.5.G.3, sort by sides and angles): give paper shapes; sort into 2 hoops: “4 right angles” and “4 equal sides”. The square goes in both.",
    watch="Students who think a shape has only one name. Response: “Check each box of the tree. Does it have those properties?”")

finish(L, {
    "prereq": [
        dict(intro="We count the right angles in a rectangle.", point="A right angle is a square corner.",
             steps=["Find the small squares in the corners.", "Count them: 4."], ell="Frame: “It has ___ right angles.”",
             tier2="Test each corner with the corner of a sheet of paper.", watch="Counting 2 (only the bottom). Response: “Check every corner.”",
             tools=[S2("rectangle", show=("angles",))], stuck="Gate: if right angles are new, test real corners in the room first."),
        dict(intro="We find the shape with 2 pairs of parallel sides.", point="Arrows show parallel sides: 2 pairs of arrows.",
             steps=["Look at the arrows on each shape.", "A: 1 pair. B: 2 pairs.", "Circle B."],
             ell="Gesture: 2 arms side by side, never meeting: “parallel”.", tier2="Trace each pair of arrows in a different color.",
             watch="Circling A (one pair). Response: “How many pairs of arrows? We need 2.”", tools=[S2("trapezoid", "parallelogram", show=("sides",))]),
        dict(intro="We count the equal sides of a rhombus.", point="Red ticks show equal sides.",
             steps=["Find the red ticks.", "Count the sides with 1 tick: 4."], ell="Frame: “It has ___ equal sides.”",
             tier2="Measure each side with a strip of paper.", watch="Writing 2. Response: “Count every side with a tick.”",
             tools=[S2("rhombus", show=("sides",))]),
    ],
    "ido": [
        dict(intro="We find every name for a square.", point="A square has all the properties above it: 5 names.",
             steps=["4 sides: quadrilateral.", "2 pairs of parallel sides: parallelogram.", "4 right angles: rectangle.", "4 equal sides: rhombus.", "Both: square."],
             say="“Is it a rectangle? Check the right angles.”", student="“A square is a rectangle because it has 4 right angles.”",
             ell="Point to each name and each mark. Frame: “It is a ___ because it has ___.”",
             tier2="Give 5 name cards. Hold each card next to the shape: yes or no.",
             watch="Circling only square. Response: “Check each name. Does it have those properties?”", tools=[S2("square")]),
        dict(intro="We fill the family tree.", point="Rectangle and rhombus both come from parallelogram and both lead to square.",
             steps=["Read the top: quadrilateral, then parallelogram.", "One branch: right angles: rectangle.", "Other branch: equal sides: rhombus.", "Both meet at square."],
             say="“A square has right angles and equal sides, so it sits under both.”", student="“A square is a rectangle and a rhombus.”",
             ell="Gesture the tree going down. Frame: “Under parallelogram are ___ and ___.”",
             tier2="Give the 2 word cards to place.", watch="Putting square at the top. Response: “The top box holds every shape. Is every quadrilateral a square?”",
             tools=[S2("parallelogram", "rectangle", "rhombus", "square")]),
    ],
    "wedo": [
        dict(intro="We find every name for a rectangle.", point="4 sides, 2 pairs of parallel sides, 4 right angles: 3 names.",
             steps=["Quadrilateral: yes.", "Parallelogram: yes.", "Rectangle: yes.", "Rhombus: the sides are not all equal: no.", "Square: no."],
             ell="Partners: A reads a name, B checks the marks. Frame: “It is not a ___ because ___.”",
             tier2="Name cards: yes pile and no pile.", watch="Circling square. Response: “Are all 4 sides equal? Look at the ticks.”",
             tools=[S2("rectangle")]),
        dict(intro="We think: are all squares rectangles?", point="True: every square has 4 right angles.",
             steps=["What makes a rectangle? 4 right angles.", "Does every square have 4 right angles? Yes.", "Circle True."],
             ell="Frame: “All squares are rectangles because they have ___.”", tier2="Put a paper square on a paper rectangle: check the corners.",
             watch="False, because it is called a square. Response: “Check the property, not the name.”", tools=[S2("square", "rectangle", show=("angles",))]),
        dict(intro="We think: are all rectangles squares?", point="False: a rectangle does not always have 4 equal sides.",
             steps=["What makes a square? 4 right angles and 4 equal sides.", "Does every rectangle have 4 equal sides? No.", "Circle False."],
             ell="Frame: “Not all rectangles are squares because ___.”", tier2="Measure a long rectangle's sides with a strip.",
             watch="True, because the last one was true. Response: “The order matters. Check the sides.”", tools=[S2("rectangle", "square", show=("sides",))]),
        dict(intro="We find the property all parallelograms have.", point="2 pairs of parallel sides.",
             steps=["Read each property.", "Check the parallelogram: no right angles, sides not all equal.", "Circle 2 pairs of parallel sides."],
             ell="Point to the blue arrows. Frame: “All parallelograms have ___.”", tier2="Forced choice from 2 properties.",
             watch="4 right angles. Response: “Look at the corners. Are they square corners?”", tools=[S2("parallelogram", show=("sides", "angles"))]),
    ],
    "youdo": [
        dict(intro="Circle every name for the rhombus.", point="★ quadrilateral, parallelogram, rhombus: it has 4 sides, 2 pairs of parallel sides and 4 equal sides, but no right angles, so it is not a rectangle or a square.",
             steps=["1. Check 4 sides.", "2. Check parallel arrows.", "3. Check right angles.", "4. Check equal sides."],
             tell="“Check each name. A rhombus has no right angles.”", ell="Frame: “It is a ___ because it has ___.”",
             tier2="Name cards: yes and no piles.", watch="Circling square. Response: “Square needs right angles. Are there any?”", tools=[S2("rhombus")]),
        dict(intro="Think: are all rhombuses parallelograms?", point="★ True: a rhombus has 2 pairs of parallel sides.",
             steps=["1. What makes a parallelogram?", "2. Does every rhombus have it?", "3. Circle."],
             tell="“Look for 2 pairs of blue arrows.”", ell="Frame: “All rhombuses are parallelograms because ___.”",
             tier2="Point to the arrows on the rhombus.", watch="False, because the shapes look different. Response: “Check the property, not the look.”",
             tools=[S2("rhombus", "parallelogram", show=("sides",))]),
        dict(intro="Count the right angles in the rectangle.", point="★ 4: every rectangle has 4 right angles. Turning a shape does not change its angles.",
             steps=["1. Find the small squares.", "2. Count them."], tell="“The rectangle is standing up. It still has 4 right angles.”",
             ell="Frame: “Every rectangle has ___ right angles.”", tier2="Test the corners with a paper corner.",
             watch="Writing 2 because it is turned. Response: “Turning does not change the angles.”", tools=[S2("rectangle", show=("angles",))]),
        dict(intro="Think: are all parallelograms rectangles?", point="★★ False: not all parallelograms have right angles.",
             steps=["1. What makes a rectangle? 4 right angles.", "2. Does every parallelogram have them? No.", "3. Circle False."],
             tell="“The order matters: rectangles are parallelograms, but not all parallelograms are rectangles.”",
             ell="Frame: “Not all parallelograms are rectangles because ___.”", tier2="Look at the corners of the parallelogram picture.",
             watch="True. Response: “Look at the parallelogram's corners. Square corners?”", tools=[S2("parallelogram", "rectangle", show=("angles",))]),
        dict(intro="Circle the shapes that are parallelograms.", point="★★ A, C, E: each has 2 pairs of parallel sides, so each is a parallelogram, even with another name.",
             steps=["1. Look at each shape.", "2. Find 2 pairs of parallel sides.", "3. Circle each letter that has them."],
             tell="“Squares, rhombuses and rectangles are parallelograms too.”", ell="Frame: “___ is a parallelogram because it has ___.”",
             tier2="Lay a ruler along opposite sides to check they never meet.", watch="Circling only C. Response: “Check the square and the rectangle too.”",
             tools=[S2("square", "trapezoid", "rhombus", "kite", "rectangle", show=("sides",))]),
        dict(intro="Complete: a square is a rhombus because it has ...", point="★★ 4 equal sides: that is what makes a rhombus, and every square has it.",
             steps=["1. What makes a rhombus? 4 equal sides.", "2. Does the square have them? Yes.", "3. Circle 4 equal sides."],
             tell="“The square is turned. It is still a square.”", ell="Frame: “A square is a rhombus because it has ___.”",
             tier2="Measure the sides with a strip.", watch="Circling 4 right angles. Response: “That makes it a rectangle. What makes a rhombus?”",
             tools=[S2({"name": "square", "rotate": 45}, show=("sides",))]),
        dict(intro="Explain why a square is a rectangle.", point="★★★ a rectangle needs 4 right angles. A square has 4 right angles, so it is a rectangle too.",
             steps=["1. What makes a rectangle?", "2. Does a square have it?", "3. Write: “it has 4 right angles.”"],
             tell="“Use the family tree. Square is under rectangle.”", ell="Frame: “A square is a rectangle because it has ___.”",
             tier2="Give the word cards: 4 right angles, 4 equal sides.", watch="Writing “it has 4 sides”. Response: “Every quadrilateral has 4 sides. What makes a rectangle?”",
             tools=[S2("square", "rectangle", show=("angles",))], reveals="Uses a property to explain a hierarchy fact."),
        dict(intro="Find my best name: 4 equal sides, no right angles.", point="★★★ rhombus: 4 equal sides makes it a rhombus; no right angles means it cannot be a square.",
             steps=["1. 4 equal sides: rhombus or square.", "2. No right angles: not a square.", "3. Circle rhombus."],
             tell="“The best name is the one lowest in the tree that still fits.”", ell="Frame: “It is a ___ because ___.”",
             tier2="Cross out names one clue at a time.", watch="Circling square. Response: “A square has right angles. Read clue 2.”",
             tools=[S2("rhombus", "square")], reveals="Uses 2 properties to place a shape in the tree."),
    ],
    "exit": [
        dict(intro="Draw 3 different quadrilaterals. Name each one.", point="Every quadrilateral has 4 sides; its other properties give its name, so 3 different sets of properties make 3 names.",
             ell="Frame: “This is a ___. It has ___.” Show the name cards.", tier2="Allow the family tree poster. Start with a square: 2 dots by 2 dots.",
             watch="Drawing the same square 3 times in different sizes. Response: “Same properties, same name. Change the sides or the angles.”",
             reveals="Uses properties to draw and name quadrilaterals.", tools=[{"k": "dots"}, S2("square", "rectangle", "parallelogram")]),
        dict(intro="Circle every name for the parallelogram.", point="Quadrilateral, parallelogram: 2 pairs of parallel sides, but no right angles and sides not all equal.",
             ell="Read the names aloud.", tier2="Allow the family tree poster.",
             watch="Circling rhombus. Response: “Are all 4 sides equal? Look at the ticks.”", reveals="Checks each name against the properties.",
             tools=[S2("parallelogram")]),
        dict(intro="Think: are all squares rhombuses?", point="True: a rhombus needs only 4 equal sides, and every square has 4 equal sides.",
             ell="Frame: “All squares are rhombuses because ___.”", tier2="Point to the ticks on both shapes.",
             watch="False because the rhombus has no right angles. Response: “Does a rhombus need right angles? No, only equal sides.”",
             reveals="Uses the property that defines the category.", tools=[S2("square", "rhombus", show=("sides",))]),
    ],
})

# ---------- CCSS test gap (G5 G test Q4): draw 3 different quadrilaterals and name each (branch tgaps) ----------
from defs._tgaps import exit_swap, dot_panels
exit_swap(L, dict(wide=True, prompt="Draw 3 different quadrilaterals. Write the name under each one.", svg=dot_panels(3),
    a="Any 3 different quadrilaterals with correct names, e.g. square, rectangle, trapezoid (also rhombus, parallelogram, kite)",
    guide=_gd(intro="In this problem we draw 3 different shapes with 4 sides on the dot grids and name them.",
        steps=["Join 4 dots with straight lines: a closed shape with 4 sides.", "Make each shape different: check the sides and angles.",
               "Name each one with its best name: square, rectangle, rhombus, parallelogram, trapezoid or kite."],
        tools=[{"k": "dots"}, {"k": "shapes2d", "shapes": ["square", "rectangle", "trapezoid", "rhombus", "parallelogram"]}],
        point="Every quadrilateral has 4 sides. Its sides and angles decide its best name, so 3 different names need 3 different sets of properties.",
        reveals="3 correct shapes and names. Students who draw a triangle or an open shape need the meaning of quadrilateral again.",
        ell="Word bank on the board: square, rectangle, rhombus, parallelogram, trapezoid, kite.", tier2="Read aloud; give the shape cards to copy.",
        watch="3 squares of different sizes. Note it: “different” means a different name.")), tell="“Check the properties. Is it true for every one?”", steps=["A rhombus has 4 equal sides.", "Does every square have 4 equal sides? Yes.", "So every square is a rhombus. Circle True."])
# This sheet's exit ticket holds 1 problem: the test-format problem goes first (the other exit problem prints on Extra Practice).
L["exit"][0], L["exit"][1] = L["exit"][1], L["exit"][0]
