"""G5 · Classify two-dimensional figures in a hierarchy. Custom CCSS lesson (Our supplement, W29): 5.G.B.3, 5.G.B.4.
No White Rose step. Sources: the CCSS standards 5.G.B.3 ("Understand that attributes belonging to a category of
two-dimensional figures also belong to all subcategories of that category. For example, all rectangles have four right
angles and squares are rectangles, so all squares have four right angles") and 5.G.B.4 ("Classify two-dimensional
figures in a hierarchy based on properties"), and the EE M.EE.5.G.3 / M.EE.5.G.4 ("Sort two-dimensional figures and
identify the attributes, including number of angles, sides, or corners that they have in common") for the Tier 2
access. The hierarchy is the quadrilateral family: quadrilateral, parallelogram, rectangle and rhombus, square
(trapezoids and kites are shown only as quadrilaterals, so no definition question about trapezoids comes up).
Every picture is our own: shapes with equal-side tick marks (red), parallel arrows (blue) and right-angle squares."""
from lessons import BOX, SBOX, choices, lines, _gd  # noqa: F401
from defs._cc_b1 import dotgrid
from defs._cc_b6 import quad, quads_row, tree, cubes, triangle_angles, frame, vis, finish, sheet_guide, warm_guide
from defs._yb56 import big_pic

# picture fixes (G5): the shapes print large on the sheet, so their tick marks, arrows and right-angle marks can be read
_quad0, _quads_row0 = quad, quads_row
quad = lambda *a, **k: big_pic(_quad0(*a, **k), 4)
quads_row = lambda *a, **k: big_pic(_quads_row0(*a, **k), 4)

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
        dict(q=f'<p class="big">2/5 of 30 = {SBOX}</p>', a="12", slide="2/5 of 30 = ___", strand="Fractions", when="last term", calc=True),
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

L["guide_src"] = "Our custom guide (Guide D format) · 5.G.B.3, 5.G.B.4"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Quadrilaterals sit in a family tree: “A shape has all the properties of the shapes above it”, so one shape can have many names.</p>
<div class="dnm"><b>Do not miss:</b> a square is a rectangle (4 right angles) and a rhombus (4 equal sides). The arrow goes one way: all squares are rectangles, but not all rectangles are squares.</div>
<h4>Key model</h4><p>The family tree: quadrilateral, parallelogram, rectangle and rhombus, square. Shapes carry red tick marks for equal sides, blue arrows for parallel sides and small squares for right angles.</p>
<h4>Avoid</h4><p>Naming a shape by how it is turned (a square on its corner is still a square). Questions about whether a trapezoid is a parallelogram: books disagree, so we leave it out.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply, volume, angles, fractions.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Right angles: a rectangle has 4.</li><li>Parallel sides: the blue arrows show them.</li><li>Equal sides: the red tick marks show them.</li></ul>
<div class="dnm"><b>Gate:</b> if students do not know the marks, teach them first with a paper rectangle: fold to check equal sides, use a corner of paper to check right angles.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>quadrilateral</b> = a 2D shape with 4 sides</li><li><b>parallelogram</b> = a quadrilateral with 2 pairs of parallel sides</li><li><b>hierarchy</b> = a family tree of shapes</li></ul>
<h4>Teacher words</h4><ul><li>“What properties does it have?”</li><li>“Is it a rectangle? Check the right angles.”</li><li>“Is it a rhombus? Check the sides.”</li></ul>
<h4>Routine</h4><p>Count the sides, look for arrows, tick marks and right angles, then walk down the tree. Say the stem: choral, partner, alone.</p>""",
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
        dict(intro="We count the equal sides of a rhombus.", point="Red tick marks show equal sides.",
             steps=["Find the red tick marks.", "Count the sides with 1 tick mark: 4."], ell="Frame: “It has ___ equal sides.”",
             tier2="Measure each side with a strip of paper.", watch="Writing 2. Response: “Count every side with a tick mark.”",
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
             tier2="Name cards: yes pile and no pile.", watch="Circling square. Response: “Are all 4 sides equal? Look at the tick marks.”",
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
             watch="Circling rhombus. Response: “Are all 4 sides equal? Look at the tick marks.”", reveals="Checks each name against the properties.",
             tools=[S2("parallelogram")]),
        dict(intro="Think: are all squares rhombuses?", point="True: a rhombus needs only 4 equal sides, and every square has 4 equal sides.",
             ell="Frame: “All squares are rhombuses because ___.”", tier2="Point to the tick marks on both shapes.",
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


# ---- 27 Nov (QA qw7) ----
# The exit held 2 "draw 3 quadrilaterals" problems (the old dot-grid one and the test-format one): the old one is dropped.
L["exit"] = [L["exit"][0], L["exit"][2]]
# 23 Dec (final audit, Tim's pick): the exit ticket checks the hierarchy itself (is every rhombus a square, and why), not drawing.
L["exit"][0] = dict(wide=True, prompt="Circle True or False. All rhombuses are squares.", svg=quads_row(["rhombus", "square"], tags=False, labels=["rhombus", "square"]),
                    work=TF + '<p class="frame">A square must have 4 <span class="box"></span> angles.</p>', a="False. A square must have 4 right angles.", guide='<div class="gtools" data-tools="[{&quot;k&quot;: &quot;shapes2d&quot;, &quot;shapes&quot;: [&quot;rhombus&quot;, &quot;square&quot;], &quot;show&quot;: [&quot;sides&quot;, &quot;angles&quot;]}]"></div><h4>Introduce</h4><p>Think: are all rhombuses squares?</p><h4>Teaching point</h4><p>False: a square needs 4 equal sides and 4 right angles. A rhombus needs only 4 equal sides.</p><h4>How to do it</h4><ol><li>A rhombus has 4 equal sides.</li><li>A square has 4 equal sides and 4 right angles.</li><li>Look at the corners of this rhombus: no right angles.</li><li>So a rhombus is not always a square. Circle False.</li></ol><h4>ELL access</h4><p>Read the 2 sentences aloud.</p><h4>Tier 2-3 access</h4><p>Read aloud. Point to the corners of both shapes.</p><h4>Watch for</h4><p>Circling True because both shapes have 4 equal sides. Note it; do not correct during the exit ticket.</p><h4>This shows</h4><p>Knows what a square must have: 4 equal sides and 4 right angles. Students who circle True need the family tree again.</p>')
# exit_swap gave the moved parallelogram problem (now You Do 7) square-and-rhombus steps: its note is rebuilt for itself.
L["youdo"][6]["guide"] = _gd(
    intro="We find every name for a parallelogram.", point="★★ quadrilateral, parallelogram: 2 pairs of parallel sides, but no right angles and the sides are not all equal.",
    steps=["1. 4 sides: quadrilateral.", "2. 2 pairs of parallel sides: parallelogram.", "3. No right angles: not a rectangle or a square.", "4. Sides not all equal: not a rhombus."],
    tell="“Check each name. Is it true for this shape?”", ell="Read the names aloud. Frame: “It is not a ___ because ___.”", tier2="Name cards: yes pile and no pile.",
    watch="Circling rhombus. Response: “Are all 4 sides equal? Look at the tick marks.”", tools=[S2("parallelogram")])


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _names(shape, yes, no_why):
    """support for 'circle every name': test a paper shape against each property card."""
    return _sup([f"Hold up a paper {shape}. Lay 5 name cards in a row.", "Test each card: count the sides, check corners with a paper corner, measure sides with a strip, check parallel sides with 2 rulers.",
                 f"Keep the cards that fit: {yes}."],
                ["Draw the family tree. Color the boxes that fit.", f"Stop where it does not fit: {no_why}."],
                "“One shape can have many names. Check the property for each name.”", [S2(shape), S2("parallelogram", "rectangle", "rhombus", "square")])


def _tf(a, b, ans, why):
    return _sup([f"Get a pile of paper {a}s of different sizes.", f"Test each one for the {b} property: {why}.", f"Every one passes? True. One fails? False. Here: {ans}."],
                [f"Find {a} and {b} on the family tree.", f"Is {a} under {b}? Under means it has all its properties."],
                f"“Check the property, not how it looks.”", [S2(a, b, show=("sides", "angles"))])


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s_ in zip(L[sec], lst):
            p["guide"] = p.get("guide", "") + _gd(support=s_)


_add_support(L, {
    "prereq": [
        _sup(["Fold a sheet of paper to make a square corner.", "Test each corner of a paper rectangle: 4 fit."], ["Draw a small square in each corner that fits.", "Count the squares: 4."],
             "“A right angle is a square corner.”", [S2("rectangle", show=("angles",)), {"k": "angle", "deg": 90}]),
        _sup(["Lay 2 pencils along opposite sides of each paper shape.", "Slide one: if they stay the same distance apart, they are parallel.", "B has 2 pairs."],
             ["Trace each pair of parallel sides in its own color.", "A: 1 color. B: 2 colors."], "“Parallel sides never meet.”",
             [S2("trapezoid", "parallelogram", show=("sides",))]),
        _sup(["Cut a strip of paper the length of 1 side.", "Check the other sides: all 4 match."], ["Put a tick mark on each side that matches.", "Count the tick marks: 4."],
             "“Tick marks show sides of the same length.”", [S2("rhombus", show=("sides",))]),
    ],
    "ido": [
        _names("square", "all 5", "none: the square fits every box"),
        _sup(["Put 4 paper shapes on the table: parallelogram, rectangle, rhombus, square.", "Sort: right angles in one hoop, 4 equal sides in the other.", "The square goes in both hoops: it sits under both."],
             ["Draw the tree with 2 branches from parallelogram.", "Write rectangle (right angles) and rhombus (equal sides). Join both to square."],
             "“The square has right angles and equal sides, so it is under both.”", [S2("parallelogram", "rectangle", "rhombus", "square")]),
    ],
    "wedo": [
        _names("rectangle", "quadrilateral, parallelogram, rectangle", "rhombus and square need 4 equal sides"),
        _tf("square", "rectangle", "True", "4 right angles"), _tf("rectangle", "square", "False", "4 equal sides"),
        _sup(["Make parallelograms with 2 pairs of straws (2 long, 2 short) joined at the ends.", "Push them: the corners change, the sides stay parallel.", "Only “2 pairs of parallel sides” is always true."],
             ["Draw 3 different parallelograms.", "Mark the parallel sides with arrows: every one has 2 pairs."], "“A property for ALL must be true for every one.”",
             [S2("parallelogram", "rhombus", "rectangle", show=("sides", "angles"))]),
    ],
    "youdo": [
        _names("rhombus", "quadrilateral, parallelogram, rhombus", "no right angles, so not a rectangle or a square"),
        _tf("rhombus", "parallelogram", "True", "2 pairs of parallel sides"),
        _sup(["Hold a paper rectangle standing up.", "Test each corner with a paper corner: 4 fit.", "Turn it: still 4."], ["Draw a small square in each corner.", "Count: 4."],
             "“Turning a shape does not change its angles.”", [S2("rectangle", show=("angles",))]),
        _tf("parallelogram", "rectangle", "False", "4 right angles"),
        _sup(["Cut out the 5 shapes A to E.", "Lay 2 pencils on each pair of opposite sides: parallel?", "A, C and E have 2 parallel pairs."],
             ["Draw arrows on each pair of parallel sides.", "Circle each shape with 2 pairs of arrows."], "“Squares, rhombuses and rectangles are parallelograms too.”",
             [S2("square", "trapezoid", "rhombus", "kite", "rectangle", show=("sides",))]),
        _sup(["Turn a paper square on its corner.", "Measure the 4 sides with a strip: all equal.", "So it is a rhombus."], ["Put a tick mark on each side.", "4 tick marks: 4 equal sides: rhombus."],
             "“What makes a rhombus? 4 equal sides.”", [S2({"name": "square", "rotate": 45}, "rhombus", show=("sides",))]),
        _names("parallelogram", "quadrilateral, parallelogram", "no right angles and the sides are not all equal"),
        _sup(["Put a paper square on a paper rectangle at one corner.", "Test the square's corners with a paper corner: 4 right angles.", "A rectangle only needs 4 right angles."],
             ["Find square on the tree: it is under rectangle.", "Write the rectangle property: 4 right angles."], "“A square has every property of a rectangle.”",
             [S2("square", "rectangle", show=("angles",))]),
        _sup(["Make the shape with 4 equal straws.", "Push it so no corner is square.", "It is a rhombus, not a square."], ["Cross out names: square (needs right angles), rectangle (needs right angles).", "Lowest name left in the tree: rhombus."],
             "“The best name is the lowest one in the tree that still fits.”", [S2("rhombus", "square", show=("sides", "angles"))]),
    ],
    "exit": [
        _sup(["Make 3 shapes with 4 straws each on a geoboard or with dots.", "Change the sides or the corners each time.", "Test and name each one."],
             ["Draw on the dot grids: a square (2 by 2 dots), a long rectangle, a slanted parallelogram.", "Write the name under each."],
             "“Different properties, different names.”", [{"k": "dots"}, S2("square", "rectangle", "parallelogram", "trapezoid")]),
        _tf("square", "rhombus", "True", "4 equal sides"),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 6 × 9.", steps=["Find 5 × 9 = 45.", "Add 1 more 9: 54.", "Write 54."],
        point="6 × 9 is 6 groups of 9: 5 groups is 45, 1 more is 54.", ell="Frame: “6 times 9 is 54.”",
        tier2="Multiplication chart: read down the 6s column to 9.", watch="Writing 56 or 63. Response: “5 nines and 1 more nine.”",
        tools=[{"k": "multchart", "col": 6, "row": 9}, {"k": "array", "rows": 6, "cols": 9, "split": 5, "showTotal": True}],
        support=_sup(["Make 6 rows of 9 counters.", "5 rows: 45. 1 more row: 54."], ["Draw a 6 by 9 array split after 5 rows.", "45 + 9 = 54."],
                     "“6 nines: 5 nines and 1 more nine.”", [{"k": "array", "rows": 6, "cols": 9, "split": 5, "showTotal": True}])),
    _gd(intro="In this box we count the cubes in 2 parts.", steps=["Part A: 2 by 2 by 2 = 8.", "Part B: 2 by 2 by 1 = 4.", "8 + 4 = 12 cubes."],
        point="Count each part by layers, then add the parts.", ell="Frame: “A has 8. B has 4. 12 in all.”",
        tier2="Build it with real cubes.", watch="Counting only the faces you see (9 or 10). Response: “Count the cubes you cannot see too.”",
        tools=[{"k": "volume", "l": 2, "w": 2, "h": 2, "unit": "cubes"}, {"k": "volume", "l": 2, "w": 2, "h": 1, "unit": "cubes"}],
        support=_sup(["Build part A: 2 layers of 4 cubes = 8.", "Build part B: 1 layer of 4 cubes = 4.", "Join them: 12."], ["Draw the layers from the top: 4 and 4, then 4.", "8 + 4 = 12."],
                     "“Count by layers. Hidden cubes count too.”", [{"k": "volume", "l": 2, "w": 2, "h": 2, "layers": True, "unit": "cubes"}])),
    _gd(intro="In this box we find the missing angle in a triangle.", steps=["Add the known angles: 60 + 70 = 130.", "180 − 130 = 50.", "Write 50°."],
        point="The 3 angles in a triangle add to 180°.", ell="Frame: “The 3 angles make 180°.”",
        tier2="180° bar with 60 and 70.", watch="Writing 130. Response: “That is the 2 known angles. What is left?”",
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [60, 70, "?"]}],
        support=_sup(["Tear the 3 corners off a paper triangle.", "They make a straight line: 180°.", "180 − 60 − 70 = 50."], ["180° bar: 60, 70 and ?", "50 is left."],
                     "“The 3 angles fill a straight line.”", [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [60, 70, "?"], "answer": 50}, {"k": "angle", "deg": 180, "parts": [130, 50]}])),
    _gd(intro="In this box we find 2/5 of 30.", steps=["Find 1/5: 30 ÷ 5 = 6.", "2 fifths: 2 × 6 = 12.", "Write 12."],
        point="Fifths are 5 equal parts. 1 part is 6, so 2 parts are 12.", ell="Frame: “1 fifth is 6. 2 fifths are 12.”",
        tier2="Bar of 30 in 5 equal parts.", watch="Writing 6 (stopped at 1 fifth). Response: “We need 2 fifths.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 30, "groups": 5, "each": "?", "answer": 6}],
        support=_sup(["Share 30 counters into 5 equal groups: 6 each.", "Take 2 groups: 12."], ["Bar of 30 in 5 parts. Shade 2.", "2 × 6 = 12."],
                     "“Divide by the denominator. Multiply by the numerator.”", [{"k": "barmodel", "mode": "share", "total": 30, "groups": 5, "each": "?", "answer": 6}, {"k": "fractionbar", "den": 5, "shaded": 2}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# shapes2d geoboard angle dots (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "row": 9}, {"k": "array", "rows": 6, "cols": 9, "split": 5, "showTotal": True}, {"k": "areamodel", "a": 6, "b": 9, "split": [[6], [5, 4]]}],
        [{"k": "volume", "l": 2, "w": 2, "h": 2, "unit": "cubes"}, {"k": "array", "rows": 2, "cols": 2, "showTotal": True}, {"k": "multchart", "col": 2, "hit": [2, 2]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [60, 70, "?"]}, {"k": "barbuilder", "target": {"mode": "partwhole", "whole": 180, "parts": [60, 70, "?"], "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "share", "total": 30, "groups": 5, "each": "?", "answer": 6}, {"k": "fractionbar", "den": 5, "shaded": 2}, {"k": "barbuilder", "target": {"mode": "share", "total": 30, "groups": 5, "each": "?", "answer": 6, "k": "barmodel"}}],
    ],
    "prereq": [
        [{"k": "shapes2d", "shapes": ["rectangle"], "show": ["angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}, {"k": "angle", "deg": 90}],
        [{"k": "shapes2d", "shapes": ["trapezoid", "parallelogram"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[1, 0], [3, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
        [{"k": "shapes2d", "shapes": ["rhombus"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[2, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
    ],
    "ido": [
        [{"k": "shapes2d", "shapes": ["square"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
        [{"k": "shapes2d", "shapes": ["parallelogram", "rectangle", "rhombus", "square"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[1, 0], [5, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
    ],
    "wedo": [
        [{"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
        [{"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
        [{"k": "shapes2d", "shapes": ["rectangle", "square"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
        [{"k": "shapes2d", "shapes": ["parallelogram"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[1, 0], [5, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
    ],
    "youdo": [
        [{"k": "shapes2d", "shapes": ["rhombus"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[2, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
        [{"k": "shapes2d", "shapes": ["rhombus", "parallelogram"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[2, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
        [{"k": "shapes2d", "shapes": ["rectangle"], "show": ["angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
        [{"k": "shapes2d", "shapes": ["parallelogram", "rectangle"], "show": ["angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[1, 0], [5, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
        [{"k": "shapes2d", "shapes": ["square", "trapezoid", "rhombus", "kite", "rectangle"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
        [{"k": "shapes2d", "shapes": [{"name": "square", "rotate": 45}], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
        [{"k": "shapes2d", "shapes": ["parallelogram"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[1, 0], [5, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
        [{"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
        [{"k": "shapes2d", "shapes": ["rhombus", "square"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[2, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
    ],
    "exit": [
        [{"k": "shapes2d", "shapes": ["square", "rectangle", "trapezoid", "rhombus", "parallelogram"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}, {"k": "dots"}],
        [{"k": "shapes2d", "shapes": ["square", "rhombus"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 54, "rows": 9}, {"k": "array", "rows": 6, "cols": 9, "split": 5, "showTotal": True}),
        ({"k": "volume", "l": 2, "w": 2, "h": 2, "layers": True, "unit": "cubes"}, {"k": "array", "rows": 2, "cols": 2, "showTotal": True}),
        ({"k": "protractor", "deg": 180}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [60, 70, "?"], "answer": 50}),
        ({"k": "sharemat", "total": 30, "groups": 5, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 30, "groups": 5, "each": "?", "answer": 6}),
    ],
    "prereq": [
        ({"k": "protractor", "deg": 90}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["angles"]}),
        ({"k": "shapes2d", "shapes": ["trapezoid", "parallelogram"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[1, 0], [3, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}),
        ({"k": "shapes2d", "shapes": ["rhombus"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[2, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}),
    ],
    "ido": [
        ({"k": "shapes2d", "shapes": ["square"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["parallelogram", "rectangle", "rhombus", "square"], "show": ["sides", "angles"]}),
        ({"k": "shapes2d", "shapes": ["parallelogram", "rectangle", "rhombus", "square"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[1, 0], [5, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}),
    ],
    "wedo": [
        ({"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["parallelogram", "rectangle", "rhombus", "square"], "show": ["sides", "angles"]}),
        ({"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["angles"]}),
        ({"k": "shapes2d", "shapes": ["rectangle", "square"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["rectangle", "square"], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": ["parallelogram", "rhombus", "rectangle"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["parallelogram"], "show": ["sides", "angles"]}),
    ],
    "youdo": [
        ({"k": "shapes2d", "shapes": ["rhombus"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["parallelogram", "rectangle", "rhombus", "square"], "show": ["sides", "angles"]}),
        ({"k": "shapes2d", "shapes": ["rhombus", "parallelogram"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["rhombus", "parallelogram"], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": ["rectangle"], "show": ["angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}),
        ({"k": "shapes2d", "shapes": ["parallelogram", "rectangle"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["parallelogram", "rectangle"], "show": ["angles"]}),
        ({"k": "shapes2d", "shapes": ["square", "trapezoid", "rhombus", "kite", "rectangle"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}),
        ({"k": "shapes2d", "shapes": [{"name": "square", "rotate": 45}, "rhombus"], "show": ["sides"]}, {"k": "shapes2d", "shapes": [{"name": "square", "rotate": 45}], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": ["parallelogram"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["parallelogram", "rectangle", "rhombus", "square"], "show": ["sides", "angles"]}),
        ({"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}),
        ({"k": "shapes2d", "shapes": ["rhombus", "square"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[2, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}),
    ],
    "exit": [
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}, {"k": "dots"}),
        ({"k": "shapes2d", "shapes": ["square", "rhombus"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["square", "rhombus"], "show": ["sides"]}),
    ],
})
