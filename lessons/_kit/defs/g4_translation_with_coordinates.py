"""Grade 4 · Translation with coordinates.
Sources: WRM Y5 Summer Block 2 (Position and direction) Step 4 teaching slides and its Guide D teaching guide
(Curriculum Hub). A translation slides a point or shape: left or right changes only the x-coordinate, up or down
changes only the y-coordinate; right and up add, left and down subtract; translate a shape by moving every vertex the
same way; work without a grid and backwards to the start. CCSS 4.G.A.1, 5.G.A.1. Test formats: 4-option multiple
choice, True / False, "Explain why", multi-step on grid paper. Simplified for Grade 4 (SPED / ELL).
Pictures are our own. Year build yb56."""
from defs._yb56 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc, mgrid, move, pbox, pboxes,
                        hstack, grid_plus)

CG = lambda pts=(), xm=10, ym=10: {"k": "coordgrid", "xmax": xm, "ymax": ym, "points": [list(p) for p in pts]}
GM = lambda start, route: {"k": "gridmap", "size": 10, "start": list(start), "coords": True, "mode": "arrows", "route": route}

TRI = [(1, 2), (3, 2), (1, 5)]
REC = [(1, 1), (4, 1), (4, 3), (1, 3)]

WARM4 = [
    calc("7 × 9 =", "63", "Multiply", "fluency"),
    Wm(wq("Convert.", None, "3 m = {B} cm"), "300", "3 m = ___ cm", "Length", "last week"),
    Wm(wq("An angle is 35°. Circle its type.", None, None) + choices(["acute", "right", "obtuse"]), "acute", "35°: acute, right or obtuse?", "Angles", "last month"),
    dict(q='<p class="big">23 × 4 =</p>', a="92", slide="23 × 4 = ___", strand="Multiply", when="last term", calc=True),
]

L = dict(
    id="G4_Translation_with_coordinates", warm_h=30, check_h=46,
    tools=["coordgrid", "gridmap", "grid"],
    grade="Grade 4",
    title="Translation with coordinates",
    ican="I can translate points and shapes and write the new coordinates.",
    ccss="4.G.A.1, 5.G.A.1",
    wrm="WRM Year 5 · Summer Block 2 · Step 4",
    prereq=[
        dict(q=wq("Write the coordinates of A.", grid_plus(6, 6, cell=34, pts=[(4, 3, "A")]), None) + f'<div class="vis">{pbox("A", bh=60, fs=30)}</div>',
             a="(4, 3)", slide="What are the coordinates of A?"),
        dict(q="A translation is a ... Circle one." + choices(["slide", "flip", "turn"]), a="slide", slide="Is a translation a slide, a flip or a turn?"),
        dict(q=wq("Count the squares from A to B.", grid_plus(8, 5, cell=30, pts=[(2, 3, "A"), (6, 3, "B")]), "{B} squares"), a="4", slide="How many squares from A to B?"),
    ],
    intro=dict(
        vocab=[("translate", "slide a shape: no turn, no flip"), ("x-coordinate", "the first number: how far across"),
               ("y-coordinate", "the second number: how far up")],
        svg=mgrid(10, 6, cell=34, shape=TRI, image=move(TRI, 5, 0)),
        rule="Left or right changes the x-coordinate. Up or down changes the y-coordinate. Right and up: add. Left and down: subtract.",
        stem="(x, y) moves ___ right and ___ up. The new point is (___, ___).",
    ),
    ido=[
        dict(prompt="Translate A 4 squares right. Write the new coordinates.",
             svg=grid_plus(8, 6, cell=32, pts=[(1, 4, "A")], write=True), work=f'<div class="vis">{pbox("", bh=64, fs=32)}</div>', a="(5, 4)",
             notes="Right changes x: 1 + 4 = 5. Up and down did not happen, so y stays 4: (5, 4)."),
        dict(prompt="Translate B 1 square right and 2 squares up. Write the new coordinates.",
             svg=grid_plus(12, 10, cell=26, pts=[(9, 6, "B")], write=True), work=f'<div class="vis">{pbox("", bh=64, fs=32)}</div>', a="(10, 8)",
             notes="Right 1: x is 9 + 1 = 10. Up 2: y is 6 + 2 = 8. (10, 8)."),
        dict(prompt="Translate the rectangle 3 squares right and 5 squares up.", svg=mgrid(10, 9, cell=30, shape=REC, write=True), work="",
             a="Image vertices (4, 6), (7, 6), (7, 8), (4, 8).", notes="Move 1 vertex: (1, 1) goes to (4, 6). Every vertex moves the same way, so the rest follow."),
    ],
    wedo=[
        dict(prompt="Translate (9, 6) 1 square left and 2 squares down. Write the new coordinates.", svg=None, work=f'<div class="vis">{pbox("", bh=64, fs=34)}</div>', a="(8, 4)"),
        dict(prompt="Translate (2, 7) 4 squares right and 3 squares down. Write the new coordinates.", svg=None, work=f'<div class="vis">{pbox("", bh=64, fs=34)}</div>', a="(6, 4)"),
        dict(prompt="Badr translates (3, 2) 4 squares right. Badr says: “The new point is (3, 6).” Circle True or False.", svg=None, work=TF,
             a="False. Right changes x: (7, 2). Badr changed y."),
        dict(prompt="A point is translated 5 right and 2 up. Now it is at (8, 9). Find where it started.", svg=None, work=True, multistep=True,
             a="Work backwards: 5 left, 2 down. 8 − 5 = 3, 9 − 2 = 7. It started at (3, 7)."),
    ],
    youdo=[
        dict(stars=1, prompt="Translate (2, 3) 3 squares right. Write the new coordinates.", svg=None, work=f'<div class="vis">{pbox("", bh=64, fs=34)}</div>', a="(5, 3)"),
        dict(stars=1, prompt="Translate (6, 7) 2 squares down. Write the new coordinates.", svg=None, work=f'<div class="vis">{pbox("", bh=64, fs=34)}</div>', a="(6, 5)"),
        dict(stars=1, prompt="Translate the triangle 4 squares right.", svg=mgrid(10, 6, cell=32, shape=TRI, write=True), work="",
             a="Image vertices (5, 2), (7, 2), (5, 5)."),
        dict(stars=2, prompt="(4, 5) is translated 2 left and 3 up. Circle the new point.", svg=None, work=mc(["(6, 8)", "(2, 8)", "(2, 2)", "(7, 3)"]), a="b) (2, 8)"),
        dict(stars=2, prompt="Translate (15, 20) 10 right and 5 down. Write the new coordinates.", svg=None, work=f'<div class="vis">{pbox("", bh=64, fs=34)}</div>',
             a="(25, 15)"),
        dict(stars=2, prompt="Describe the translation from A to B.", svg=grid_plus(8, 6, cell=30, pts=[(2, 3, "A"), (6, 5, "B")]), work=fr("{B} right and {B} up"),
             a="4 right and 2 up"),
        dict(stars=3, prompt="A rectangle has vertices (2, 1), (6, 1), (6, 4) and (2, 4). It is translated 3 right and 4 up. Write the new vertices.", svg=None,
             work=True, multistep=True, a="(5, 5), (9, 5), (9, 8), (5, 8)"),
        dict(stars=3, prompt="Ahmed says: “(3, 8) translated 5 right is (3, 13).” Explain why Ahmed is wrong.", svg=None,
             work=fr("Right changes the {B}-coordinate.") + fr("The new point is ({B}, {B})."), a="x; (8, 8)"),
    ],
    exit=[
        dict(wide=True, prompt="Translate (5, 3) 2 right and 4 up. Write the new coordinates.", svg=None, work=f'<div class="vis">{pbox("", bh=60, fs=32)}</div>', a="(7, 7)"),
        dict(wide=True, prompt="Translate (8, 6) 3 left and 5 down. Write the new coordinates.", svg=None, work=f'<div class="vis">{pbox("", bh=60, fs=32)}</div>', a="(5, 1)"),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
TRI2 = [(2, 1), (5, 1), (2, 4)]
L["youdo"] += [
    dict(stars=1, extra=True, prompt="Translate (3, 4) 5 squares right. Write the new coordinates.", svg=None, work=f'<div class="vis">{pbox("", bh=64, fs=34)}</div>', a="(8, 4)"),
    dict(stars=1, extra=True, prompt="Translate (7, 9) 3 squares down. Write the new coordinates.", svg=None, work=f'<div class="vis">{pbox("", bh=64, fs=34)}</div>', a="(7, 6)"),
    dict(stars=2, extra=True, prompt="Translate the triangle 2 squares right and 3 squares up.", svg=mgrid(10, 8, cell=30, shape=TRI2, write=True), work="",
         a="Image vertices (4, 4), (7, 4), (4, 7)."),
    dict(stars=2, extra=True, prompt="(8, 6) is translated 3 left and 4 down. Circle the new point.", svg=None, work=mc(["(11, 2)", "(5, 2)", "(5, 10)", "(2, 5)"]), a="b) (5, 2)"),
    dict(stars=3, extra=True, prompt="Mona says: “(6, 2) translated 4 up is (10, 2).” Explain why Mona is wrong.", svg=None,
         work=fr("Up changes the {B}-coordinate.") + fr("The new point is ({B}, {B})."), a="y; (6, 6)"),
]
L["student_intro"] = "In this lesson we will slide points and shapes on a grid. We will write the new coordinates."
finish_warm(L, WARM4, "Give a meter stick for box 2, an angle card for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 2 · Step 4 · Translation with coordinates"
L["guide_url"] = "https://drive.google.com/file/d/1NxvIQRO-gsYNQwbfIBaE47HQzm7GVXnd/view"
L["guide"] = guide(
    one="A translation slides a point or shape: left or right changes only the x-coordinate, up or down changes only the y-coordinate: “(x, y) moves ___ right and ___ up. The new point is (___, ___).”",
    dnm="Right and left go with x (the first number); up and down go with y. Count the jumps, not the start square. Every vertex of a shape moves the same way.",
    model="A first-quadrant grid with an orange arrow across and a green arrow up; then the same move as add or subtract without a grid.",
    avoid="Reflection and symmetry (next steps). Turning or flipping the shape. The add / subtract rule before grid counting is secure.",
    strands=["multiply (fluency)", "length (last week)", "angles (last month)", "multiply (last term)"],
    checks=["Reads (4, 3) on a grid.", "A translation is a slide.", "Counts 4 squares from A to B."],
    gate="if students cannot plot (x, y) across first and then up, practice plotting before translating.",
    vocab=[("translate", "slide a shape: no turn, no flip"), ("x-coordinate", "the first number: how far across"), ("y-coordinate", "the second number: how far up")],
    words=["“Did it move left or right? Then x changes.”", "“Did it move up or down? Then y changes.”", "“Right and up: add. Left and down: subtract.”",
           "“Move 1 vertex. Do the others move the same way?”"],
    routine="Read the move, change x for left or right, change y for up or down, write the new point, check on the grid.",
    route=["Recap: plot (x, y), across then up.", "Slide a point right: x changes, y stays.", "Slide a point up: y changes, x stays.",
           "Count the jumps on the grid to read the new point.", "Combine: right and up in one move.", "Shapes: move 1 vertex, the rest follow.", "No grid: add or subtract; work backwards."],
    ido_watch=["<b>Changes y for a right move:</b> “Right is across: the first number.”",
               "<b>Counts the start square as 1:</b> “Count the jumps between the lines.”"],
    talk="Partner A reads the move; partner B says “x changes by ___, y changes by ___” and writes the point. Swap.",
    wedo_watch=["<b>Agrees with Badr (3, 6):</b> “Right is across. Which number changes?”",
                "<b>Adds when working backwards:</b> “To undo 5 right, move 5 left: subtract.”"],
    stuck="Use the grid map tool to move the bug; say each jump aloud. Do 1 direction at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Grids on desks for checking. Read each question aloud.",
    skip="Protect: right/left changes x, up/down changes y, with a grid. Leave the no-grid ★★ and the ★★★ problems until counting is secure.",
    exits=["(5, 3) → (7, 7): right adds to x, up adds to y.", "(8, 6) → (5, 1): left and down subtract."],
    show="“(9, 6) moved 1 right, 2 up. Where is it now?” (10, 8) “Which number changed first?”",
    stems="“When (x, y) is translated ___ right and ___ up, the new coordinates are (___, ___).” “Right changes x. Up changes y.”",
    support="Coordinate grids (x numbers blue, y numbers red), the grid map tool, counters to slide, orange and green arrows.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: translate, x-coordinate, y-coordinate.",
                      point="In a slide every point moves the same way, so the shape stays the same; moving across only changes how far across (x).",
                      ell="Slide a book on the table: “translate”. Sweep a hand across: “x”. Lift it up: “y”. Students copy.",
                      student="“It moved 5 right, so x changed. y stayed the same.” Rehearse: choral, partner, on your own.",
                      tier2="Put a counter on a grid point and slide it 5 right; students say the old and new point.",
                      watch="Students who swap x and y. Response: “Across first, then up.”")

attach(L, {
    "prereq": [
        N("In this problem we read a point.", "Across 4, up 3: (4, 3).", ["Across: 4.", "Up: 3.", "Write (4, 3)."], "Frame: “Across 4, up 3.”", "Trace with a finger.",
          "Writing (3, 4). Response: “Across first.”", tools=[CG([(4, 3, "A")], 6, 6)]),
        N("In this problem we recall a translation.", "A translation slides a shape; it does not turn or flip.", ["Think: slide, flip or turn?", "Circle slide."], "Gesture a slide on the table.",
          "Slide a book.", "Circling flip. Response: “A flip is a reflection.”"),
        N("In this problem we count squares.", "From x = 2 to x = 6 is 4 jumps.", ["Count the jumps, not the dots.", "Write 4."], "Frame: “A to B is 4 squares.”", "Jump a finger along the line.",
          "Writing 5 (counting the start). Response: “Count the jumps.”", tools=[CG([(2, 3, "A"), (6, 3, "B")], 8, 5)]),
    ],
    "ido": [
        N("In this problem we slide a point right.", "Right is across, so only x changes: 1 + 4 = 5; y stays 4.", ["Right: x changes.", "1 + 4 = 5.", "y stays: (5, 4)."], "Frame: “It moved 4 right, so x changed.”",
          "Jump the point 4 jumps on the grid.", "Writing (1, 8). Response: “Right is across: the first number.”", say="“Did it move left or right? Then x changes.”",
          tools=[GM((1, 4), "4 right")]),
        N("In this problem we slide right and up.", "Right 1 changes x (9 → 10); up 2 changes y (6 → 8).", ["Right 1: x = 10.", "Up 2: y = 8.", "Write (10, 8)."], "Frame: “(9, 6) moves 1 right and 2 up: (10, 8).”",
          "Draw an orange arrow across, then a green arrow up.", "Writing (11, 7). Response: “Which number goes with up?”", tools=[GM((9, 6), "1 right, 2 up")]),
        N("In this problem we slide a shape.", "Every vertex moves 3 right and 5 up; move 1 vertex and the rest follow.", ["(1, 1) → (4, 6).", "Do each vertex the same.", "Draw the rectangle."],
          "Frame: “Every vertex moves the same way.”", "Trace the rectangle and slide the tracing.", "Turning the rectangle. Response: “A slide keeps the same shape the same way up.”",
          student="“Each vertex moved 3 right and 5 up.”", tools=[CG([(1, 1), (4, 1), (4, 3), (1, 3)], 10, 9)]),
    ],
    "wedo": [
        N("In this problem we slide left and down.", "Left subtracts from x (9 − 1 = 8); down subtracts from y (6 − 2 = 4).", ["Left 1: 9 − 1 = 8.", "Down 2: 6 − 2 = 4.", "Write (8, 4)."],
          "Frame: “Left and down: subtract.”", "Check on a grid.", "Adding: (10, 8). Response: “Left and down make the numbers smaller.”", tools=[GM((9, 6), "1 left, 2 down")]),
        N("In this problem there is no grid.", "Right 4: 2 + 4 = 6. Down 3: 7 − 3 = 4.", ["x: 2 + 4 = 6.", "y: 7 − 3 = 4.", "Write (6, 4)."], "Frame: “x changes by 4. y changes by 3.”",
          "Sketch a quick grid if needed.", "Writing (6, 10). Response: “Down subtracts.”", tools=[GM((2, 7), "4 right, 3 down")]),
        N("In this problem we check Badr.", "Right changes x, so (3, 2) becomes (7, 2), not (3, 6).", ["Right: x changes.", "3 + 4 = 7.", "Circle False."], "Frame: “Right changes the x-coordinate.”",
          "Jump it on the grid.", "Circling True. Response: “Did it go up?”", tools=[GM((3, 2), "4 right")]),
        N("In this problem we work backwards.", "To undo 5 right and 2 up, go 5 left and 2 down: (3, 7).", ["Undo right: 8 − 5 = 3.", "Undo up: 9 − 2 = 7.", "Write (3, 7)."],
          "Frame: “To undo a move, do the opposite.”", "Draw a grid on the work paper and jump back.", "Adding: (13, 11). Response: “Go back the other way.”", tools=[CG([(8, 9, "end")], 10, 10)]),
    ],
    "youdo": [
        N("In this problem we slide right.", "Right 3: 2 + 3 = 5; y stays 3.", ["x: 2 + 3 = 5.", "Write (5, 3)."], "Frame: “It moved right, so x changed.”", "Jump on a grid.",
          "Writing (2, 6). Response: “Right is across.”", tell="“Right changes the first number.”", tools=[GM((2, 3), "3 right")]),
        N("In this problem we slide down.", "Down 2: 7 − 2 = 5; x stays 6.", ["y: 7 − 2 = 5.", "Write (6, 5)."], "Frame: “It moved down, so y changed.”", "Jump on a grid.",
          "Writing (4, 7). Response: “Down is the second number.”", tell="“Down: subtract from y.”", tools=[GM((6, 7), "2 down")]),
        N("In this problem we slide a triangle.", "Each vertex moves 4 right: (1, 2) → (5, 2), (3, 2) → (7, 2), (1, 5) → (5, 5).", ["Move each vertex 4 right.", "Mark them.", "Join."],
          "Frame: “Every vertex moves 4 right.”", "Slide a tracing of the triangle.", "Moving only 1 vertex. Response: “Every vertex moves.”", tell="“Same move for every vertex.”",
          tools=[CG([(1, 2), (3, 2), (1, 5)], 10, 6)]),
        N("In this problem we choose the new point.", "Left 2: 4 − 2 = 2. Up 3: 5 + 3 = 8. (2, 8).", ["x: 4 − 2 = 2.", "y: 5 + 3 = 8.", "Circle b."], "Frame: “The new point is (2, 8).”",
          "Check on a grid.", "Circling (6, 8). Response: “Left subtracts.”", tell="“Read all 4 answers.”", tools=[GM((4, 5), "2 left, 3 up")]),
        N("In this problem the numbers are big.", "No grid: 15 + 10 = 25, 20 − 5 = 15.", ["x: 15 + 10 = 25.", "y: 20 − 5 = 15.", "Write (25, 15)."], "Frame: “Right adds. Down subtracts.”",
          "Write x and y in 2 colors first.", "Writing (25, 25). Response: “Down subtracts.”", tell="“No grid: add or subtract.”"),
        N("In this problem we describe a move.", "A (2, 3) to B (6, 5): x went up 4 (right), y went up 2 (up).", ["Count across: 4.", "Count up: 2.", "Write 4 right and 2 up."],
          "Frame: “A moved ___ right and ___ up.”", "Draw the arrows on the grid.", "Writing 2 right and 4 up. Response: “Across first.”", tell="“Across first, then up.”",
          tools=[CG([(2, 3, "A"), (6, 5, "B")], 8, 6)]),
        N("In this problem we translate 4 vertices.", "Add 3 to each x and 4 to each y.", ["(2, 1) → (5, 5).", "(6, 1) → (9, 5), (6, 4) → (9, 8).", "(2, 4) → (5, 8)."],
          "Frame: “Add 3 to x. Add 4 to y.”", "Use a table: old x, new x, old y, new y.", "Adding 4 to x. Response: “Right goes with x.”",
          tell="“Make a table on the grid.”", reveals="Translates a shape without a grid. Skip if overloaded.", tools=[CG([(2, 1), (6, 1), (6, 4), (2, 4)], 10, 10)]),
        N("In this problem Ahmed is wrong.", "Right changes x, so (3, 8) becomes (8, 8), not (3, 13).", ["Right: x changes.", "3 + 5 = 8.", "Write (8, 8)."], "Frame: “Right changes the x-coordinate.”",
          "Jump it on a grid.", "Writing y. Response: “Is right across or up?”", tell="“Check which number changes.”", reveals="Explains the x and y rule. Skip if overloaded.",
          tools=[GM((3, 8), "5 right")]),
        N("In this problem we slide right.", "Right 5: 3 + 5 = 8; y stays 4.", ["x: 3 + 5 = 8.", "Write (8, 4)."], "Frame: “It moved right, so x changed.”", "Jump on a grid.",
          "Writing (3, 9). Response: “Right is across.”", tell="“Right changes the first number.”", tools=[GM((3, 4), "5 right")]),
        N("In this problem we slide down.", "Down 3: 9 − 3 = 6; x stays 7.", ["y: 9 − 3 = 6.", "Write (7, 6)."], "Frame: “It moved down, so y changed.”", "Jump on a grid.",
          "Writing (4, 9). Response: “Down is the second number.”", tell="“Down: subtract from y.”", tools=[GM((7, 9), "3 down")]),
        N("In this problem we slide a triangle right and up.", "★★ Each vertex moves 2 right and 3 up: (2, 1) → (4, 4), (5, 1) → (7, 4), (2, 4) → (4, 7).",
          ["Move 1 vertex: (2, 1) → (4, 4).", "Move the other 2 the same way.", "Join."], "Frame: “Every vertex moves 2 right and 3 up.”",
          "Slide a tracing of the triangle.", "Moving only right. Response: “Did you move it up too?”", tell="“Same move for every vertex.”",
          tools=[CG(TRI2, 10, 8)]),
        N("In this problem we choose the new point.", "★★ Left 3: 8 − 3 = 5. Down 4: 6 − 4 = 2. (5, 2).", ["x: 8 − 3 = 5.", "y: 6 − 4 = 2.", "Circle b."], "Frame: “The new point is (5, 2).”",
          "Check on a grid.", "Circling (11, 2). Response: “Left subtracts.”", tell="“Read all 4 answers.”", tools=[GM((8, 6), "3 left, 4 down")]),
        N("In this problem Mona is wrong.", "★★★ Up changes y, so (6, 2) becomes (6, 6), not (10, 2).", ["Up: y changes.", "2 + 4 = 6.", "Write (6, 6)."], "Frame: “Up changes the y-coordinate.”",
          "Jump it on a grid.", "Writing x. Response: “Is up across or up?”", tell="“Check which number changes.”", reveals="Explains the x and y rule. Skip if overloaded.",
          tools=[GM((6, 2), "4 up")]),
    ],
    "exit": [
        N("In this problem we slide right and up.", "5 + 2 = 7, 3 + 4 = 7: (7, 7).", ["Add to x and y."], "Read the question aloud.", "Read aloud; no prompting.", "Swapping the numbers. Note it.",
          reveals="Right changes x; up changes y."),
        N("In this problem we slide left and down.", "8 − 3 = 5, 6 − 5 = 1: (5, 1).", ["Subtract from x and y."], "Read the question aloud.", "Read aloud.", "Adding. Note it.",
          reveals="Left and down subtract."),
    ],
})


# ---------- QA qw5 b07 (27 Nov): tools pre-loaded, Visual / concrete support cards, warm-up teacher wording ----------
from lessons import _gd as _gd0


def _qa(p, tools, concrete, visual, say, ideas=None):
    """this problem's pre-loaded tools first in its note, then the Visual / concrete support card."""
    import re as _re
    g = _re.sub(r'^<div class="gtools"[^>]*></div>', '', str(p.get("guide", "")))
    p["guide"] = _gd0(tools=tools) + g + _gd0(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))


def _pt(x, y, dx, dy, xm=10, ym=10):
    """support for translating (x, y) by dx right (negative: left) and dy up (negative: down)."""
    h = f"{abs(dx)} {'right' if dx > 0 else 'left'}" if dx else ""
    v = f"{abs(dy)} {'up' if dy > 0 else 'down'}" if dy else ""
    route = ", ".join(t for t in (h, v) if t)
    nx, ny = x + dx, y + dy
    steps_c = [f"Put a counter on ({x}, {y}) on a grid mat."]
    if dx: steps_c.append(f"Slide it {h}: count {abs(dx)} jumps. x is now {nx}.")
    if dy: steps_c.append(f"Slide it {v}: count {abs(dy)} jumps. y is now {ny}.")
    steps_c.append(f"Read the new point: ({nx}, {ny}).")
    steps_v = [f"Draw an arrow {h} on the grid (orange)." if dx else "No move across: x stays the same.",
               f"Draw an arrow {v} (green)." if dy else "No move up or down: y stays the same.",
               f"Write x: {x} {'+' if dx >= 0 else '−'} {abs(dx)} = {nx}. Write y: {y} {'+' if dy >= 0 else '−'} {abs(dy)} = {ny}."]
    tools = [{"k": "gridmap", "size": max(xm, ym, nx, ny) + 1 if max(xm, ym, nx, ny) < 15 else 15, "start": [x, y], "coords": True,
              "mode": "arrows", "route": route, "goal": [nx, ny]}]
    return (tools, steps_c, steps_v, "“Across changes x. Up or down changes y. Right and up add, left and down subtract.”")


_SUP = {
    "prereq": [
        ([CG([(4, 3, "A")], 6, 6)], ["Put a counter on the grid at 0.", "Walk it 4 across, then 3 up.", "Say: across 4, up 3: (4, 3)."],
         ["Trace a line from A down to the x-axis: 4.", "Trace a line from A across to the y-axis: 3.", "Write (4, 3)."],
         "“Across first, then up.”"),
        ([GM((2, 2), "3 right")], ["Put a book on the table.", "Slide it without turning it.", "Compare: a flip turns it over, a turn spins it."],
         ["Draw a shape and the same shape a little to the right.", "Draw an arrow between them.", "Same size, same way up: a slide."],
         "“A translation is a slide. The shape does not turn or flip.”"),
        ([CG([(2, 3, "A"), (6, 3, "B")], 8, 5)], ["Put a counter on A.", "Jump it along the line to B, counting each jump.", "4 jumps."],
         ["Draw jump arcs from A to B on the line.", "Count the arcs: 4.", "Do not count the start dot."],
         "“We count the jumps, not the dots.”"),
    ],
    "ido": [_pt(1, 4, 4, 0, 8, 6), _pt(9, 6, 1, 2, 12, 10),
            ([CG([(1, 1), (4, 1), (4, 3), (1, 3)], 10, 9), GM((1, 1), "3 right, 5 up")],
             ["Cut out a paper rectangle the same size.", "Put it on the grid. Slide it 3 right, then 5 up.", "Read each corner: (4, 6), (7, 6), (7, 8), (4, 8)."],
             ["Move 1 vertex: (1, 1) to (4, 6).", "Move the other 3 the same way.", "Join the 4 new points."],
             "“Every vertex moves 3 right and 5 up. The shape stays the same.”")],
    "wedo": [_pt(9, 6, -1, -2), _pt(2, 7, 4, -3),
             ([GM((3, 2), "4 right"), CG([(3, 2, ""), (7, 2, ""), (3, 6, "")], 10, 8)],
              ["Put a counter on (3, 2).", "Slide it 4 right: (7, 2).", "Badr's point (3, 6) is 4 up, not 4 right."],
              ["Mark (3, 2), (7, 2) and (3, 6) on a grid.", "Draw the arrow 4 right.", "It ends at (7, 2): False."],
              "“Right changes x. Badr changed y.”"),
             ([{"k": "gridmap", "size": 10, "start": [8, 9], "coords": True, "mode": "arrows", "route": "5 left, 2 down", "goal": [3, 7]}],
              ["Put a counter on (8, 9).", "Undo the move: slide it 5 left and 2 down.", "It lands on (3, 7)."],
              ["Draw (8, 9) on a grid.", "Draw arrows the opposite way: 5 left, 2 down.", "Check: (3, 7) + 5 right, 2 up = (8, 9)."],
              "“To go back, do the opposite move: left instead of right, down instead of up.”")],
    "youdo": [_pt(2, 3, 3, 0), _pt(6, 7, 0, -2),
              ([CG([(1, 2), (3, 2), (1, 5)], 10, 6), GM((1, 2), "4 right")],
               ["Cut out a paper triangle the same size.", "Slide it 4 right on the grid.", "Read each corner: (5, 2), (7, 2), (5, 5)."],
               ["Move each vertex 4 right.", "Mark the 3 new points.", "Join them with a ruler."],
               "“Every vertex moves 4 right. y stays the same.”"),
              _pt(4, 5, -2, 3),
              ([{"k": "numberline", "from": 10, "to": 30, "step": 1, "labels": [10, 15, 20, 25, 30], "jumps": [[15, 25, "+ 10"]]},
                {"k": "numberline", "from": 10, "to": 25, "step": 1, "labels": [10, 15, 20, 25], "jumps": [[20, 15, "− 5"]]}],
               ["Write x = 15 and y = 20 on 2 cards.", "Right 10: count on 10 from 15 on a number line: 25.", "Down 5: count back 5 from 20: 15."],
               ["Draw an x number line: jump + 10 from 15 to 25.", "Draw a y number line: jump − 5 from 20 to 15.", "Write (25, 15)."],
               "“No grid: right adds to x, down subtracts from y.”"),
              ([CG([(2, 3, "A"), (6, 5, "B")], 8, 6), GM((2, 3), "4 right, 2 up")],
               ["Put a counter on A.", "Slide it across to under B: count 4.", "Slide it up to B: count 2."],
               ["Draw an orange arrow across from A.", "Draw a green arrow up to B.", "Write 4 right and 2 up."],
               "“Across first, then up.”"),
              ([CG([(2, 1), (6, 1), (6, 4), (2, 4)], 10, 10), GM((2, 1), "3 right, 4 up")],
               ["Make the rectangle with a paper cutout on a grid.", "Slide it 3 right and 4 up.", "Read the 4 corners."],
               ["Make a table: old x, new x, old y, new y.", "Add 3 to each x. Add 4 to each y.", "(5, 5), (9, 5), (9, 8), (5, 8)."],
               "“Same move for every vertex.”"),
              _pt(3, 8, 5, 0, 10, 10),
              _pt(3, 4, 5, 0), _pt(7, 9, 0, -3),
              ([CG(TRI2, 10, 8), GM((2, 1), "2 right, 3 up")],
               ["Cut out a paper triangle the same size.", "Slide it 2 right, then 3 up on the grid.", "Read each corner: (4, 4), (7, 4), (4, 7)."],
               ["Move 1 vertex: (2, 1) to (4, 4).", "Move the other 2 the same way.", "Join the 3 new points with a ruler."],
               "“Every vertex moves 2 right and 3 up. The shape stays the same.”"),
              _pt(8, 6, -3, -4), _pt(6, 2, 0, 4)],
    "exit": [_pt(5, 3, 2, 4), _pt(8, 6, -3, -5)],
}
for _k, _rows in _SUP.items():
    for _p_, (_t, _c, _v, _s) in zip(L[_k], _rows):
        _qa(_p_, _t, _c, _v, _s)

L["warm4_guides"] = [
    _gd0(intro="In this box we recall a multiplication fact.", steps=["Read 7 × 9.", "Use 7 × 10 = 70, then take away 7.", "Write 63."],
         point="7 groups of 9 is 7 groups of 10 take away 7 ones: 70 − 7 = 63.",
         ell="Frame: “7 times 9 is ___.”", tier2="Multiplication chart: column 9, down to row 7.",
         watch="Writing 56 or 72. Response: “7 tens is 70. Take away 7.”", tools=[{"k": "multchart", "col": 9, "row": 7}],
         support=dict(concrete=["Make 7 rows of 10 cubes: 70.", "Take 1 cube off each row.", "Count: 63."],
                      visual=["Draw a 7 by 10 array.", "Cross out the last column.", "70 − 7 = 63."],
                      say="“9 is 1 less than 10, so 7 × 9 is 7 less than 70.”", tools=[{"k": "array", "rows": 7, "cols": 9, "showTotal": True}])),
    _gd0(intro="In this box we convert meters to centimeters.", steps=["1 m = 100 cm.", "3 m = 3 × 100 cm.", "Write 300."],
         point="A centimeter is much smaller than a meter: 100 centimeters make 1 meter.",
         ell="Frame: “3 meters equal ___ centimeters.”", tier2="Meter stick with centimeters marked.",
         watch="Writing 30 or 3,000. Response: “1 meter is 100 cm. How many meters?”", tools=[{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}],
         support=dict(concrete=["Lay 3 meter sticks end to end.", "Each stick is 100 cm.", "Count in 100s: 300 cm."],
                      visual=["Draw 3 bars, each 100 cm.", "Add: 100 + 100 + 100.", "300 cm."],
                      say="“Each meter is 100 centimeters.”", tools=[{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}])),
    _gd0(intro="In this box we name an angle.", steps=["A right angle is 90°.", "35° is less than 90°.", "Circle acute."],
         point="An acute angle is less than a right angle (90°); 35° is much smaller.",
         ell="Frame: “35° is acute because it is less than 90°.”", tier2="A paper right-angle corner to compare.",
         watch="Circling obtuse. Response: “Is 35 more or less than 90?”", tools=[{"k": "angle", "deg": 35}],
         support=dict(concrete=["Make 35° with 2 straws or the angle maker.", "Hold a paper corner (90°) on it.", "The angle is inside the corner: acute."],
                      visual=["Draw a right angle and a 35° angle.", "Compare the openings.", "35° is smaller: acute."],
                      say="“Smaller than a right angle is acute.”", tools=[{"k": "protractor", "deg": 35, "protractor": True}])),
    _gd0(intro="In this box we multiply a 2-digit number.", steps=["Split 23 into 20 and 3.", "20 × 4 = 80. 3 × 4 = 12.", "80 + 12 = 92."],
         point="We multiply the tens and the ones, then add the parts.",
         ell="Frame: “23 times 4 is ___.”", tier2="Grid paper; place value counters.",
         watch="Writing 812 (writing 80 and 12 side by side). Response: “Add the parts: 80 + 12.”",
         tools=[{"k": "column", "op": "×", "a": "23", "b": "4"}],
         support=dict(concrete=["Make 23 with place value counters 4 times.", "Count the tens: 8 tens = 80. Count the ones: 12.", "80 + 12 = 92."],
                      visual=["Draw an array 4 rows of 23, split into 20 and 3.", "20 × 4 = 80, 3 × 4 = 12.", "Add: 92."],
                      say="“4 groups of 23: 4 groups of 20 and 4 groups of 3.”",
                      tools=[{"k": "equalgroups", "groups": 4, "each": 23, "total": 92}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):   # render_site.py reads each warm-up box's note from warm4[i]["guide"]
    _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Coordinates are Grade 5 (5.G.A.1); translations Grade 8 (8.G.A.1)."
