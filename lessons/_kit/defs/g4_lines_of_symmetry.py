"""Grade 4 · Lines of symmetry.
Sources: WRM Y5 Summer Block 2 (Position and direction) Step 5 teaching slides and its Guide D teaching guide
(Curriculum Hub). A line of symmetry folds a shape into 2 matching halves: each side is a mirror image of the other, not
just the same size; lines can be vertical, horizontal or diagonal; a shape can have 0, 1 or many lines (a rectangle 2,
a square 4, a regular hexagon 6, a circle many); check with a fold or by counting squares on a grid.
CCSS 4.G.A.3. CCSS test types added (G test Q9, Q10): circle the shapes that have a line of symmetry; draw a line of
symmetry on each shape (circle, trapezoid, octagon, rhombus). Test formats: 4-option multiple choice, circle all,
True / False style Yes / No, "Explain why". Simplified for Grade 4 (SPED / ELL). Pictures are our own. Year build yb56."""
from defs._yb56 import (N, attach, finish_warm, guide, gd, big, fr, choices, wq, Wm, calc, mc, sshape, shapes_row, symgrid,
                        lines3, dotgrid, grid_plus, RED)

YN = choices(["Yes", "No"])
S2 = lambda *names: {"k": "shapes2d", "shapes": list(names), "show": ["symmetry"]}
GR = {"k": "grid", "cols": 8, "rows": 6}
GR9 = {"k": "grid", "cols": 9, "rows": 7}

WARM4 = [
    calc("9 × 7 =", "63", "Multiply", "fluency"),
    Wm(wq("A square has sides of 5 cm. Find the perimeter.", None, "{B} cm"), "20", "A square has sides of 5 cm. Find the perimeter.",
       "Perimeter", "last week"),   # off-grade audit 27 Nov: was a translation with coordinates (5.G.A.1, 8.G.A.1)
    Wm(wq("An angle is 120°. Circle its type.", None, None) + choices(["acute", "right", "obtuse"]), "obtuse", "120°: acute, right or obtuse?",
       "Angles", "last month"),
    Wm(wq("Write 25/100 as a decimal.", None, "{B}"), "0.25", "25 hundredths as a decimal?", "Decimals", "last month"),
]

L = dict(
    id="G4_Lines_of_symmetry", warm_h=30, check_h=46,
    tools=["shapes2d", "grid", "dots"],
    grade="Grade 4",
    title="Lines of symmetry",
    ican="I can find and draw lines of symmetry on 2D shapes.",
    ccss="4.G.A.3",
    wrm="WRM Year 5 · Summer Block 2 · Step 5",
    prereq=[
        dict(q="Is the dashed line a line of symmetry? Circle Yes or No." + f'<div class="vis">{sshape("square", s=80, lines=[0])}</div>' + YN,
             a="Yes", slide="Is the dashed line a line of symmetry?"),
        dict(q="Circle the vertical line." + f'<div class="vis">{lines3()}</div>' + choices(["A", "B", "C"]), a="B", slide="Which line is vertical: A, B or C?"),
        dict(q="Write the number of sides on a hexagon." + big("{B} sides"), a="6", slide="How many sides does a hexagon have?"),
    ],
    intro=dict(
        vocab=[("line of symmetry", "folds a shape into 2 matching halves"), ("vertical", "straight up and down"),
               ("horizontal", "straight across, side to side")],
        svg=sshape("rectangle", s=110, lines="all"),
        rule="Fold the shape on the line. If the 2 halves match, it is a line of symmetry. A shape can have 0, 1 or many lines.",
        stem="The shape has ___ lines of symmetry. Each side is a mirror image of the other.",
    ),
    ido=[
        dict(prompt="Draw all the lines of symmetry. Write how many.", svg=sshape("rectangle", s=110, write=True), work=fr("{B} lines"), a="2 (1 vertical, 1 horizontal)",
             notes="Fold top to bottom: the halves match. Fold left to right: they match. Corner to corner: they do not. 2 lines."),
        dict(prompt="Nouf drew a line in the middle. Is it a line of symmetry? Circle Yes or No.",
             svg=sshape("right triangle", s=110, extra=[((0, -1.15), (0, 1.15), RED)]), work=YN, a="No",
             notes="The 2 parts are not the same shape. They do not match when we fold. Nouf started in the middle, but that is not enough."),
        dict(prompt="Draw all the lines of symmetry. Write how many.", svg=sshape("square", s=110, write=True), work=fr("{B} lines"), a="4",
             notes="Vertical, horizontal and both diagonals: 4 lines. Fold to check each one."),
    ],
    wedo=[
        dict(prompt="Shade squares to make the shape symmetrical.", svg=symgrid(8, 6, [(1, 1), (2, 1), (3, 1), (3, 2), (2, 3), (3, 3), (3, 4)], ("v", 4), cell=44),
             work="", a="The mirror image on the right: each shaded square has a partner the same number of squares from the line (7 squares shaded)."),
        dict(wide=True, prompt="Circle the shapes that have a line of symmetry.", svg=shapes_row(["right triangle", "rectangle", "arrow", "parallelogram", "octagon"], s=62, write=False),
             work=choices(["A", "B", "C", "D", "E"]), a="B, C and E"),
        dict(wide=True, prompt="Draw a line of symmetry on each shape.", svg=shapes_row(["circle", "trapezoid", "octagon", "rhombus"], s=66),
             work="", a="A: any line through the center. B: vertical. C: any of 8 lines. D: vertical or horizontal."),
        dict(prompt="Is the dashed line a line of symmetry? Circle Yes or No.", svg=sshape("rectangle", s=110, extra=[((-1.15, -.7), (1.15, .7), RED)]), work=YN,
             a="No. A diagonal of a rectangle is not a line of symmetry: the halves do not match when we fold."),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the line of symmetry.", svg=sshape("triangle", s=110, write=True), work="", a="1 vertical line from the top vertex."),
        dict(stars=1, prompt="Is the dashed line a line of symmetry? Circle Yes or No.", svg=sshape("heart", s=100, lines="all"), work=YN, a="Yes"),
        dict(stars=1, prompt="Shade squares to make the shape symmetrical.", svg=symgrid(8, 6, [(1, 0), (2, 0), (1, 1), (4, 1), (5, 1), (2, 2), (3, 2), (4, 2)], ("h", 3), cell=44),
             work="", a="The mirror image below the line: each square has a partner the same number of rows below the line (8 squares shaded)."),
        dict(stars=2, prompt="Draw all the lines of symmetry. Write how many.", svg=sshape("hexagon", s=105, write=True).replace("233.4", "237.9").replace("60.6", "56.1"), work=fr("{B} lines"), a="6"),
        dict(stars=2, prompt="How many lines of symmetry does this pentagon have? Circle one.", svg=sshape("pentagon", s=95), work=mc(["1", "2", "4", "5"]), a="d) 5"),
        dict(stars=2, wide=True, prompt="Circle all the shapes with more than 1 line of symmetry.", svg=shapes_row(["kite", "square", "arrow", "hexagon"], s=66, write=False),
             work=choices(["A", "B", "C", "D"]), a="B and D"),
        dict(stars=3, prompt="Draw a shape with 4 sides and exactly 1 line of symmetry. Draw the line.", svg=dotgrid(9, 7, 40), work="",
             a="For example a kite or an isosceles trapezoid, with its 1 line drawn."),
        dict(stars=3, prompt="Talal says: “The line cuts the shape into 2 equal parts, so it is a line of symmetry.” Explain why Talal is wrong.",
             svg=sshape("parallelogram", s=100, extra=[((0, -.85), (0, .85), RED)]), work=fr("When I fold, the 2 parts do not {B}."), a="match"),
    ],
    exit=[
        dict(wide=True, prompt="Draw all the lines of symmetry. Write how many.", svg=sshape("house", s=95, write=True), work=fr("{B} lines"), a="1"),
        dict(wide=True, prompt="Is the dashed line a line of symmetry? Circle Yes or No.", svg=sshape("right triangle", s=95, extra=[((-.7, 1.1), (.22, -.3), RED)]), work=YN,
             a="No"),
    ],
)
L["student_intro"] = "In this lesson we will find lines of symmetry. We will fold and check that the halves match."
finish_warm(L, WARM4, "Give squared paper and a ruler for box 2, an angle card (right angle) for box 3 and a hundred square for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 2 · Step 5 · Lines of symmetry"
L["guide_url"] = "https://drive.google.com/file/d/1irJr_xvL1Vu2HnDQH33yZVpOcF3VaVab/view"
L["guide"] = guide(
    one="A line of symmetry folds a shape into 2 halves that match exactly, like a mirror image; a shape can have vertical, horizontal and diagonal lines, and more than one: “The shape has ___ lines of symmetry.”",
    dnm="2 equal parts are not enough: the halves must be mirror images (fold test). Look for horizontal and diagonal lines, not only vertical. Keep looking after the first line.",
    model="Fold a paper shape or put a mirror on the line; on a grid, count the squares from the line on each side.",
    avoid="Reflecting a shape across a line (next step). Saying “it looks even”. “Mirror line” (say line of symmetry).",
    strands=["multiply (fluency)", "perimeter (last week)", "angles (last month)", "decimals (last month)"],
    checks=["A vertical line of symmetry on a square.", "Knows vertical.", "A hexagon has 6 sides."],
    gate="if students only look for a vertical line, fold a paper square both ways (then corner to corner) before the lesson.",
    vocab=[("line of symmetry", "folds a shape into 2 matching halves"), ("vertical", "straight up and down"), ("horizontal", "straight across, side to side")],
    words=["“Fold it on the line. Do the halves match?”", "“Is there another line? Try horizontal. Try diagonal.”",
           "“Count the squares from the line on each side.”", "“Equal parts is not enough. Is it a mirror image?”"],
    routine="Trace the line with a finger, say vertical, horizontal or diagonal, fold or count squares to check, write how many.",
    route=["Mirror images: a flip, not just a copy.", "A line of symmetry: both sides are mirror images.", "Rectangle: find the vertical line, then the horizontal line.",
           "Name lines: vertical, horizontal, diagonal.", "Check a line: fold, or count squares on a grid.", "The trap: equal parts but no match (Nouf).",
           "Shapes with many lines; shapes with none."],
    ido_watch=["<b>Draws the diagonals of a rectangle:</b> “Fold corner to corner. Do the halves match?”",
               "<b>Stops at 1 line:</b> “Is there another line? Try the other way.”"],
    talk="Partner A traces a line and says “vertical / horizontal / diagonal”; partner B folds or counts squares and says “match” or “no match”.",
    wedo_watch=["<b>Shades the same squares (a copy, not a mirror):</b> “Count from the line: 1 square left means 1 square right.”",
                "<b>Circles the parallelogram:</b> “Cut it out and fold it. The corners do not meet.”"],
    stuck="Give the paper shape to fold; or a small mirror on the line. Ask: “Does the mirror show the whole shape?”",
    indep="Check every student's first ★ problem within 2 minutes. Paper shapes and mirrors on desks. Read each question aloud.",
    skip="Protect: the fold test, vertical and horizontal lines, more than one line. Leave the ★★★ drawing problem until the fold test is secure.",
    exits=["House shape: 1 line (vertical).", "The slanted line on a right triangle is not a line of symmetry."],
    show="“Is the diagonal of a rectangle a line of symmetry?” Fold a paper rectangle corner to corner to prove: no.",
    stems="“The shape has ___ lines of symmetry.” “When I fold, the 2 halves match.” “Equal parts is not enough: they must be mirror images.”",
    support="Paper shapes to fold, small mirrors, tracing paper, square grid paper.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: line of symmetry, vertical, horizontal.",
                      point="A line of symmetry is a fold line: the 2 halves land exactly on top of each other, so each half is a mirror image of the other.",
                      ell="Trace up and down in the air: “vertical”. Trace side to side: “horizontal”. Students copy and say it.",
                      student="“The rectangle has 2 lines of symmetry: 1 vertical and 1 horizontal.” Rehearse: choral, partner, on your own.",
                      tier2="Fold a paper rectangle both ways and corner to corner; students sort the folds into match / no match.",
                      watch="Students who think the diagonal of a rectangle is a line of symmetry. Response: “Fold it. Do the corners meet?”")

attach(L, {
    "prereq": [
        N("In this problem we check a line on a square.", "Folding the square on the vertical line makes 2 halves that match.", ["Fold in your head on the line.", "Do the halves match?", "Circle Yes."],
          "Frame: “The halves match, so it is a line of symmetry.”", "Fold a paper square.", "Circling No. Response: “Fold it. Do the sides meet?”", tools=[S2("square")]),
        N("In this problem we name a line.", "Vertical goes straight up and down, like a flagpole.", ["Trace each line in the air.", "Up and down: B.", "Circle B."],
          "Gesture up and down: “vertical”.", "Hold a ruler upright.", "Circling A. Response: “A goes side to side: horizontal.”"),
        N("In this problem we count sides.", "A hexagon has 6 straight sides.", ["Count the sides.", "Write 6."], "Frame: “A hexagon has 6 sides.”",
          "Show a hexagon pattern block and count.", "Writing 8. Response: “Octagon has 8. Hexagon has 6.”", tools=[S2("hexagon")]),
    ],
    "ido": [
        N("In this problem we find all the lines on a rectangle.", "Folding top to bottom and left to right gives matching halves; corner to corner does not.", ["Try vertical: match.", "Try horizontal: match.", "Try diagonal: no match. Write 2."],
          "Frame: “The rectangle has 2 lines of symmetry.”", "Fold a paper rectangle 3 ways.", "Drawing the diagonals. Response: “Fold corner to corner. Do the corners meet?”",
          say="“Is there another line? Try the other way.”", tools=[S2("rectangle")]),
        N("In this problem we check Nouf's line.", "The 2 parts are not mirror images, so it is not a line of symmetry, even though it is in the middle.", ["Look at each part.", "Fold in your head: do they match?", "Circle No."],
          "Frame: “The 2 parts do not match, so it is not a line of symmetry.”", "Cut out the triangle and fold on the line.", "Circling Yes (it is in the middle). Response: “Middle is not enough. Do they match?”",
          tools=[S2("right triangle")]),
        N("In this problem we find all the lines on a square.", "A square folds 4 ways: vertical, horizontal and 2 diagonals.", ["Vertical, horizontal.", "Both diagonals.", "Write 4."],
          "Frame: “The square has 4 lines of symmetry.”", "Fold a paper square 4 ways.", "Writing 2. Response: “Now try corner to corner.”", student="“A square has 4 lines.”",
          tools=[S2("square")]),
    ],
    "wedo": [
        N("In this problem we complete a symmetrical shape.", "Each shaded square has a mirror square the same distance on the other side of the line.", ["Pick a shaded square.", "Count squares to the line.", "Shade the same number on the other side."],
          "Frame: “This square is ___ from the line, so its mirror is ___ from the line.”", "Hold a mirror on the line.", "Copying the shape (a slide). Response: “Count from the line: next to the line stays next to the line.”",
          tools=[GR]),
        N("In this problem we circle all the symmetrical shapes.", "The rectangle, the arrow and the octagon fold into matching halves; the right triangle and the parallelogram do not.", ["Try a fold on each shape.", "Circle the ones that match.", "B, C and E."],
          "Frame: “Shape ___ has a line of symmetry.”", "Give paper copies to fold.", "Circling the parallelogram. Response: “Fold it. The corners do not meet.”",
          tools=[S2("right triangle", "rectangle", "parallelogram", "octagon")]),
        N("In this problem we draw a line on each shape.", "A circle folds through its center any way; the trapezoid folds only vertically; the rhombus folds both ways.", ["Find a fold for each shape.", "Draw it with a ruler.", "Check: the halves match."],
          "Frame: “I drew a ___ line.”", "Fold paper copies first.", "Drawing a slanted line on the trapezoid. Response: “Fold it: does it match?”", tools=[S2("circle", "trapezoid", "octagon", "rhombus")]),
        N("In this problem we check a diagonal.", "The diagonal cuts the rectangle into 2 equal triangles, but they are not mirror images.", ["Fold on the diagonal.", "The corners do not meet.", "Circle No."],
          "Frame: “Equal parts, but not a mirror image.”", "Fold a paper rectangle corner to corner.", "Circling Yes. Response: “Fold it and look at the corners.”", tools=[S2("rectangle")]),
    ],
    "youdo": [
        N("In this problem we draw 1 line.", "The triangle has 2 equal sides, so the line goes from the top vertex straight down.", ["Find the top vertex.", "Draw straight down to the middle.", "Check the halves match."],
          "Frame: “The line is vertical.”", "Fold a paper copy.", "Drawing a horizontal line. Response: “Fold it: does the top match the bottom?”", tell="“Use a ruler. Check with a fold.”", tools=[S2("triangle")]),
        N("In this problem we check a heart.", "The left and right halves of the heart are mirror images.", ["Fold on the line.", "The halves match.", "Circle Yes."], "Frame: “The halves match.”",
          "Hold a mirror on the line.", "Circling No. Response: “Look at both sides: same shape, flipped.”", tell="“Fold in your head.”"),
        N("In this problem we complete a shape below the line.", "Each square above the line has a mirror square the same distance below it.", ["Pick a square.", "Count rows to the line.", "Shade the same rows below."],
          "Frame: “It is ___ rows above, so it is ___ rows below.”", "Hold a mirror on the line.", "Copying the shape (a slide down). Response: “Next to the line stays next to the line.”",
          tell="“Count from the line, not from the edge.”", tools=[GR]),
        N("In this problem we find all the lines on a hexagon.", "A regular hexagon has 6 lines: 3 vertex to vertex, 3 side to side.", ["Vertex to vertex: 3.", "Middle of a side to middle of a side: 3.", "Write 6."],
          "Frame: “The hexagon has 6 lines of symmetry.”", "Use a hexagon pattern block and a mirror.", "Writing 2 or 3. Response: “Try side to side too.”", tell="“Look for more than 1 line.”",
          tools=[S2("hexagon")]),
        N("In this problem we count lines on a pentagon.", "A regular pentagon has 5 lines: each one goes from a vertex to the middle of the opposite side.", ["Start at a vertex.", "Go to the middle of the opposite side.", "5 vertices: 5 lines. Circle d."],
          "Frame: “The pentagon has 5 lines of symmetry.”", "Use the 2D shapes tool with symmetry on.", "Circling 1. Response: “Try each vertex.”", tell="“Read all 4 answers.”", tools=[S2("pentagon")]),
        N("In this problem we circle all with more than 1 line.", "The square (4) and the hexagon (6) have more than 1; the kite and the arrow have only 1.", ["Count the lines on each.", "More than 1: circle.", "B and D."],
          "Frame: “Shape ___ has more than 1 line.”", "Fold paper copies.", "Circling the kite. Response: “How many lines does a kite have?”", tell="“More than 1 means 2 or more.”",
          tools=[S2("kite", "square", "hexagon")]),
        N("In this problem we draw our own shape.", "A kite or a trapezoid with 2 equal slanted sides has exactly 1 line of symmetry.", ["Draw a vertical line first.", "Draw 2 sides on the left.", "Mirror them on the right."],
          "Frame: “My shape has 4 sides and 1 line of symmetry.”", "Start from the line: draw half, then mirror it.", "Drawing a square (4 lines). Response: “Exactly 1 line.”",
          tell="“Draw the line first. Then mirror.”", reveals="Builds a shape from its line. Skip if overloaded.", tools=[GR9]),
        N("In this problem Talal is wrong.", "The 2 parts of the parallelogram are equal but not mirror images, so they do not match when folded.", ["Fold on the line in your head.", "The corners do not meet.", "Write match."],
          "Frame: “When I fold, the 2 parts do not match.”", "Cut out a parallelogram and fold.", "Writing equal. Response: “Equal is not enough. Do they match?”",
          tell="“Think about folding.”", reveals="Explains equal parts versus symmetry. Skip if overloaded.", tools=[S2("parallelogram")]),
    ],
    "exit": [
        N("In this problem we draw lines on a house shape.", "Only the vertical line through the roof point folds it into matching halves: 1 line.", ["Try vertical, horizontal and diagonal folds."], "Read the question aloud.", "Read aloud; no prompting.",
          "Drawing a horizontal line or writing 2. Note it.", reveals="Checks every direction and keeps only lines that match.", tools=[{"k": "grid", "cols": 8, "rows": 8}]),
        N("In this problem we check a slanted line.", "The line cuts the right triangle into 2 triangles that are not mirror images: No.", ["Fold in your head."], "Read the question aloud.", "Read aloud.", "Circling Yes. Note it.",
          reveals="Rejects equal-looking parts; uses the fold test.", tools=[S2("right triangle")]),
    ],
})

# ---- 26 Nov: visual / concrete support card on every problem, warm-up wording + tools (def-only)
from lessons import _gd as _gd0


def SP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, d):
    for sec, lst in d.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            if "gsupport" not in g:
                p["guide"] = g + _gd0(support=s)


FOLD = "Fold the paper shape on the line. Hold it up to the light."
add_support(L, {
    "prereq": [
        SP(["Cut out a paper square.", "Fold it on the dashed line.", "Do the edges meet exactly? Yes."], ["Draw the square.", "Color the left half blue.", "Is the right half the same shape, flipped? Yes."],
           "“Fold it. If the halves land on top of each other, it is a line of symmetry.”", [S2("square")]),
        SP(["Hold a pencil straight up, like a flagpole: vertical.", "Lay it flat across the desk: horizontal.", "Match the pencil to line B."], ["Draw a flagpole next to line B.", "Draw the ground next to line A."],
           "“Vertical stands up. Horizontal lies down.”", []),
        SP(["Take a hexagon pattern block.", "Touch each side and count: 1 to 6."], ["Draw a hexagon.", "Number each side 1 to 6."], "“Hexa means 6. A hexagon has 6 sides.”", [S2("hexagon")]),
    ],
    "ido": [
        SP(["Cut out a paper rectangle.", "Fold it 3 ways: up and down, side to side, corner to corner.", "Keep only the folds where the edges meet: 2."], ["Draw the rectangle.", "Draw each fold line in a different color.", "Cross out the diagonal: the halves do not match."],
           "“A fold that matches is a line of symmetry. We count only those.”", [S2("rectangle")]),
        SP(["Cut out the right triangle.", "Fold it on Nouf's line.", "The 2 parts do not land on each other: No."], ["Trace the left part.", "Flip the tracing paper over the line.", "It does not cover the right part."],
           "“The line is in the middle, but the parts do not match. Middle is not enough.”", [S2("right triangle")]),
        SP(["Cut out a paper square.", "Fold it 4 ways: up and down, side to side, 2 corner to corner.", "Every fold matches: 4."], ["Draw the square.", "Draw the 4 fold lines.", "Count them: 4."],
           "“A square has equal sides and equal corners, so it folds 4 ways.”", [S2("square")]),
    ],
    "wedo": [
        SP(["Put square tiles on grid paper like the picture.", "Stand a small mirror on the red line.", "Copy what you see in the mirror with more tiles."], ["Point to a blue square.", "Count squares to the red line.", "Shade a square the same count on the other side."],
           "“Close to the line stays close to the line. Far stays far.”", [GR]),
        SP(["Give paper copies of the 5 shapes.", "Fold each one.", "Circle the ones where the halves match: B, C, E."], ["Draw a dashed line on each shape where you think it folds.", "Check: is each side a mirror image?"],
           "“If any fold matches, the shape has a line of symmetry.”", [S2("right triangle", "rectangle", "parallelogram", "octagon")]),
        SP(["Give paper copies of the 4 shapes.", "Fold each one until the halves match.", "Draw on the fold line with a ruler."], ["Circle: through the middle. Trapezoid: up and down.", "Octagon: corner to corner. Rhombus: up and down."],
           "“Find a fold that matches. Draw along the fold.”", [S2("circle", "trapezoid", "octagon", "rhombus")]),
        SP(["Cut out a paper rectangle.", "Fold it corner to corner.", "The corners stick out: No."], ["Draw the rectangle and its diagonal.", "Trace one triangle and flip it over the line.", "It does not cover the other triangle."],
           "“2 equal triangles, but not a mirror image. Equal is not enough.”", [S2("rectangle")]),
    ],
    "youdo": [
        SP(["Cut out the triangle.", "Fold it so the 2 equal sides meet.", "Draw on the fold: top vertex straight down."], ["Mark the top vertex.", "Mark the middle of the bottom side.", "Join them with a ruler."],
           "“The 2 equal sides fold onto each other.”", [S2("triangle")]),
        SP(["Cut out a paper heart.", "Fold it on the dashed line.", "The halves match: Yes."], ["Color the left half.", "Is the right half the same, flipped? Yes."], "“Each side is a mirror image of the other.”", [{"k": "grid", "cols": 8, "rows": 8}]),
        SP(["Put square tiles on grid paper like the picture.", "Stand a mirror on the red line.", "Copy the mirror image below the line."], ["Point to a blue square.", "Count rows up to the line.", "Shade the same number of rows below the line."],
           "“1 row above the line means 1 row below the line.”", [GR]),
        SP(["Take a hexagon pattern block and a mirror.", "Stand the mirror corner to corner: 3 ways.", "Stand it side to side: 3 more ways. 6 lines."], ["Draw the hexagon.", "Join opposite corners: 3 lines.", "Join middles of opposite sides: 3 lines."],
           "“Corner to corner, then side to side. Count them all.”", [S2("hexagon")]),
        SP(["Cut out the pentagon.", "Fold from each corner to the middle of the opposite side.", "5 corners, 5 folds."], ["Draw the pentagon.", "From each corner draw a line to the opposite side.", "Count: 5."],
           "“Every corner gives 1 line: 5 corners, 5 lines.”", [S2("pentagon")]),
        SP(["Give paper copies of the kite, square, arrow and hexagon.", "Fold each one every way you can.", "Count the folds that match."], ["Write the number of lines under each shape: 1, 4, 1, 6.", "Circle the numbers more than 1."],
           "“More than 1 means 2 or more lines.”", [S2("kite", "square", "hexagon")]),
        SP(["Fold a paper square in half.", "Cut a shape with 2 straight cuts from the fold.", "Open it: a kite with 1 line."], ["Draw a vertical line on the dot grid.", "Draw 2 sides on the left.", "Draw the mirror sides on the right."],
           "“Draw the line first. Then make each side a mirror image.”", [GR9]),
        SP(["Cut out a paper parallelogram.", "Fold it on the line.", "The corners do not meet: the parts do not match."], ["Trace the left part.", "Flip the tracing over the line.", "It does not cover the right part."],
           "“Equal parts can be a turn, not a flip. Symmetry needs a flip that matches.”", [S2("parallelogram")]),
    ],
    "exit": [
        SP(["Cut out the house shape.", "Fold it up and down: match.", "Fold side to side: no match. 1 line."], ["Draw the house.", "Draw a vertical line through the roof point.", "Try other lines: they do not match."],
           "“Only one fold matches.”", [{"k": "grid", "cols": 8, "rows": 8}]),
        SP(["Cut out the right triangle.", "Fold it on the dashed line.", "The parts do not match: No."], ["Trace one part.", "Flip the tracing over the line.", "It does not cover the other part."],
           "“Fold it. Do the parts land on each other?”", [S2("right triangle")]),
    ],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 9 × 7.", steps=["Find the 9 column on the multiplication chart.", "Read down to 7: 63.", "Write 63."],
         point="9 × 7 is 9 groups of 7. 10 groups of 7 is 70, so 9 groups is 70 − 7 = 63.",
         ell="Frame: “9 times 7 is ___.”", tier2="Count 7 rows of 9 on an array.", watch="Writing 56 or 72. Response: “Use 10 × 7 = 70. Take away 1 group of 7.”",
         tools=[{"k": "multchart", "col": 9, "hit": [7, 9]}],
         support=SP(["Make 9 rows of 7 counters.", "Count in 7s: 7, 14, ... 63."], ["Draw a 9 by 7 array.", "Split it: 10 × 7 = 70, take 1 row: 63."], "“9 groups of 7 is 1 group less than 70.”",
                    [{"k": "array", "rows": 9, "cols": 7, "showTotal": True}])),
    _gd0(intro="In this box we find the perimeter of a square.", steps=["A square has 4 equal sides.", "4 sides of 5 cm: 5 + 5 + 5 + 5.", "4 × 5 = 20. Write 20 cm."],
         point="Perimeter is the distance all the way around: add every side. A square's 4 sides are equal, so 4 × the side.",
         ell="Frame: “The perimeter is ___ cm.”", tier2="Draw the square. Write 5 cm on every side.", watch="Writing 25 (5 × 5, the area). Response: “Perimeter goes around the outside: add the 4 sides.”",
         tools=[{"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}],
         support=SP(["Make a square with 4 straws of 5 cm.", "Lay the straws end to end: 20 cm."], ["Draw the square. Label every side 5 cm.", "Add the 4 sides."], "“Round the outside: 5, 10, 15, 20.”",
                    [{"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}])),
    _gd0(intro="In this box we name a 120° angle.", steps=["Compare 120° with a right angle, 90°.", "120 is more than 90.", "Circle obtuse."],
         point="An obtuse angle is bigger than a right angle (90°) and less than 180°. 120° is between them.",
         ell="Frame: “120° is more than 90°, so it is ___.”", tier2="Hold a right-angle card on the angle.", watch="Circling acute. Response: “Is 120 more or less than 90?”",
         tools=[{"k": "angle", "deg": 120}],
         support=SP(["Open 2 rulers to a right angle.", "Open them wider to 120°.", "Wider than a right angle: obtuse."], ["Draw a right angle.", "Draw a wider angle next to it."], "“More than a right angle is obtuse.”",
                    [{"k": "angle", "deg": 120}])),
    _gd0(intro="In this box we write 25/100 as a decimal.", steps=["25/100 means 25 out of 100.", "25 hundredths.", "Write 0.25."],
         point="25/100 is 25 out of 100: 25 hundredths, 0.25.",
         ell="Frame: “25/100 is 25 hundredths. It is ___.”", tier2="Shade 25 squares on a hundred grid.", watch="Writing 25.0 or 2.5. Response: “25 out of 100: how many hundredths?”",
         tools=[{"k": "decimalgrid", "shaded": 25}],
         support=SP(["Take a hundred grid.", "Shade 25 squares.", "25 of 100 squares: 0.25."], ["Draw a 10 by 10 grid.", "Shade 2 columns and 5 squares."], "“Hundredths: 100 equal parts.”",
                    [{"k": "decimalgrid", "shaded": 25}])),
]

# ---- 27 Nov (content gaps): a tools row on the 2 problems that had none
from defs._gapg1 import set_tools as _set_tools  # noqa: E402
_set_tools(L, "prereq", 1, [{"k": "shapes2d", "shapes": ["rectangle"], "show": ["symmetry"]}, {"k": "grid", "cols": 6, "rows": 6}])
_set_tools(L, "youdo", 1, [{"k": "grid", "cols": 8, "rows": 8}, {"k": "shapes2d", "shapes": ["kite"], "show": ["symmetry"]}])


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "hit": [7, 9]}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}, {"k": "hundred", "end": 100, "shade": [0, 5, 10, 15, 20], "window": [1, 20]}, {"k": "ruletable", "rule": "+ 5", "inputs": [0, 5, 10, 15], "outputs": [5, 10, 15, 20]}],
        [{"k": "angle", "deg": 120}, {"k": "protractor", "deg": 120}],
        [{"k": "decimalgrid", "shaded": 25}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.25"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.25"]}],
    ],
    "prereq": [
        [{"k": "shapes2d", "shapes": ["square"], "show": ["symmetry"]}, {"k": "symmetry", "shape": "square", "line": "vertical"}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": ["rectangle"], "show": ["symmetry"]}, {"k": "symmetry", "shape": "rectangle", "line": "vertical"}, {"k": "grid", "cols": 6, "rows": 6}],
        [{"k": "shapes2d", "shapes": ["hexagon"], "show": ["symmetry"]}, {"k": "symmetry", "shape": "hexagon", "line": "vertical"}, {"k": "geoboard", "size": 5}],
    ],
    "ido": [
        [{"k": "shapes2d", "shapes": ["rectangle"], "show": ["symmetry"]}, {"k": "symmetry", "shape": "rectangle", "line": "vertical"}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": ["right triangle"], "show": ["symmetry"]}, {"k": "symmetry", "shape": "right triangle", "line": "vertical"}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": ["square"], "show": ["symmetry"]}, {"k": "symmetry", "shape": "square", "line": "vertical"}, {"k": "geoboard", "size": 5}],
    ],
    "wedo": [
        [{"k": "grid", "cols": 8, "rows": 6}, {"k": "symmetry", "line": "vertical", "complete": True}],
        [{"k": "shapes2d", "shapes": ["right triangle", "rectangle", "parallelogram", "octagon"], "show": ["symmetry"]}, {"k": "symmetry", "shape": "right triangle", "line": "vertical"}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": ["circle", "trapezoid", "octagon", "rhombus"], "show": ["symmetry"]}, {"k": "symmetry", "shape": "circle", "line": "vertical"}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": ["rectangle"], "show": ["symmetry"]}, {"k": "symmetry", "shape": "rectangle", "line": "vertical"}, {"k": "geoboard", "size": 5}],
    ],
    "youdo": [
        [{"k": "shapes2d", "shapes": ["triangle"], "show": ["symmetry"]}, {"k": "symmetry", "shape": "triangle", "line": "vertical"}, {"k": "geoboard", "size": 5}],
        [{"k": "grid", "cols": 8, "rows": 8}, {"k": "symmetry", "line": "vertical", "complete": True}, {"k": "shapes2d", "shapes": ["kite"], "show": ["symmetry"]}],
        [{"k": "grid", "cols": 8, "rows": 6}, {"k": "symmetry", "line": "vertical", "complete": True}],
        [{"k": "shapes2d", "shapes": ["hexagon"], "show": ["symmetry"]}, {"k": "symmetry", "shape": "hexagon", "line": "vertical"}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": ["pentagon"], "show": ["symmetry"]}, {"k": "symmetry", "shape": "pentagon", "line": "vertical"}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": ["kite", "square", "hexagon"], "show": ["symmetry"]}, {"k": "symmetry", "shape": "kite", "line": "vertical"}, {"k": "geoboard", "size": 5}],
        [{"k": "grid", "cols": 9, "rows": 7}, {"k": "symmetry", "line": "vertical", "complete": True}],
        [{"k": "shapes2d", "shapes": ["parallelogram"], "show": ["symmetry"]}, {"k": "symmetry", "shape": "parallelogram", "line": "vertical"}, {"k": "geoboard", "size": 5}],
    ],
    "exit": [
        [{"k": "grid", "cols": 8, "rows": 8}, {"k": "symmetry", "line": "vertical", "complete": True}],
        [{"k": "shapes2d", "shapes": ["right triangle"], "show": ["symmetry"]}, {"k": "symmetry", "shape": "right triangle", "line": "vertical"}, {"k": "geoboard", "size": 5}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}),
        ({"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}, {"k": "hundred", "end": 100, "shade": [0, 5, 10, 15, 20], "window": [1, 20]}),
        ({"k": "angle", "deg": 120}, {"k": "angle", "deg": 120}),
        ({"k": "decimalgrid", "shaded": 25}, {"k": "decimalgrid", "shaded": 25}),
    ],
    "prereq": [
        ([{"k": "symmetry", "shape": "square", "line": "vertical"}, {"k": "shapes2d", "shapes": ["square"], "show": ["symmetry"]}], {"k": "shapes2d", "shapes": ["square"], "show": ["symmetry"]}),
        ({"k": "shapes2d", "shapes": ["rectangle"], "show": ["symmetry"]}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["symmetry"]}),
        ({"k": "shapes2d", "shapes": ["hexagon"], "show": ["symmetry"]}, [{"k": "symmetry", "shape": "hexagon", "line": "vertical"}, {"k": "shapes2d", "shapes": ["hexagon"], "show": ["symmetry"]}]),
    ],
    "ido": [
        ([{"k": "symmetry", "shape": "rectangle", "line": "vertical"}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["symmetry"]}], {"k": "shapes2d", "shapes": ["rectangle"], "show": ["symmetry"]}),
        ([{"k": "symmetry", "shape": "right triangle", "line": "vertical"}, {"k": "shapes2d", "shapes": ["right triangle"], "show": ["symmetry"]}], {"k": "shapes2d", "shapes": ["right triangle"], "show": ["symmetry"]}),
        ([{"k": "symmetry", "shape": "square", "line": "vertical"}, {"k": "shapes2d", "shapes": ["square"], "show": ["symmetry"]}], {"k": "shapes2d", "shapes": ["square"], "show": ["symmetry"]}),
    ],
    "wedo": [
        ({"k": "areatiles", "cols": 8, "rows": 6}, {"k": "grid", "cols": 8, "rows": 6}),
        ([{"k": "symmetry", "shape": "right triangle", "line": "vertical"}, {"k": "shapes2d", "shapes": ["right triangle", "rectangle", "parallelogram", "octagon"], "show": ["symmetry"]}], {"k": "shapes2d", "shapes": ["right triangle", "rectangle", "parallelogram", "octagon"], "show": ["symmetry"]}),
        ([{"k": "symmetry", "shape": "circle", "line": "vertical"}, {"k": "shapes2d", "shapes": ["circle", "trapezoid", "octagon", "rhombus"], "show": ["symmetry"]}], {"k": "shapes2d", "shapes": ["circle", "trapezoid", "octagon", "rhombus"], "show": ["symmetry"]}),
        ([{"k": "symmetry", "shape": "rectangle", "line": "vertical"}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["symmetry"]}], {"k": "shapes2d", "shapes": ["rectangle"], "show": ["symmetry"]}),
    ],
    "youdo": [
        ([{"k": "symmetry", "shape": "triangle", "line": "vertical"}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["symmetry"]}], {"k": "shapes2d", "shapes": ["triangle"], "show": ["symmetry"]}),
        ([{"k": "symmetry", "line": "vertical", "complete": True}, {"k": "shapes2d", "shapes": ["kite"], "show": ["symmetry"]}], {"k": "grid", "cols": 8, "rows": 8}),
        ({"k": "areatiles", "cols": 8, "rows": 6}, {"k": "grid", "cols": 8, "rows": 6}),
        ([{"k": "symmetry", "shape": "hexagon", "line": "vertical"}, {"k": "shapes2d", "shapes": ["hexagon"], "show": ["symmetry"]}], {"k": "shapes2d", "shapes": ["hexagon"], "show": ["symmetry"]}),
        ([{"k": "symmetry", "shape": "pentagon", "line": "vertical"}, {"k": "shapes2d", "shapes": ["pentagon"], "show": ["symmetry"]}], {"k": "shapes2d", "shapes": ["pentagon"], "show": ["symmetry"]}),
        ([{"k": "symmetry", "shape": "kite", "line": "vertical"}, {"k": "shapes2d", "shapes": ["kite", "square", "hexagon"], "show": ["symmetry"]}], {"k": "shapes2d", "shapes": ["kite", "square", "hexagon"], "show": ["symmetry"]}),
        ([{"k": "symmetry", "line": "vertical", "complete": True}, {"k": "grid", "cols": 9, "rows": 7}], {"k": "grid", "cols": 9, "rows": 7}),
        ([{"k": "symmetry", "shape": "parallelogram", "line": "vertical"}, {"k": "shapes2d", "shapes": ["parallelogram"], "show": ["symmetry"]}], {"k": "shapes2d", "shapes": ["parallelogram"], "show": ["symmetry"]}),
    ],
    "exit": [
        ([{"k": "symmetry", "line": "vertical", "complete": True}, {"k": "grid", "cols": 8, "rows": 8}], {"k": "grid", "cols": 8, "rows": 8}),
        ([{"k": "symmetry", "shape": "right triangle", "line": "vertical"}, {"k": "shapes2d", "shapes": ["right triangle"], "show": ["symmetry"]}], {"k": "shapes2d", "shapes": ["right triangle"], "show": ["symmetry"]}),
    ],
})
# ---- end best tools ----
