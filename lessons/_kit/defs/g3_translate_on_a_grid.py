"""Grade 3 · Translate on a grid (support block: WRM Year 4 content, CCSS 4.G.A.1 / 5.G.A.1 as the nearest match).
Sources: WRM Y4 Summer Block 6 (Position and direction) Step 4 teaching slides, worksheet, true / false, TA pre-teach
and its Guide D teaching guide (Curriculum Hub). To translate is to slide a point or a shape a number of squares left
or right, then up or down. It does not turn, flip or change size. Every vertex moves the same way. Left or right
changes the first number (x), up or down changes the second number (y). Always with a grid for Grade 3 (SPED / ELL);
no negative coordinates. Test formats: 4-option multiple choice, True / False with "Explain", "circle all that apply",
a 4-vertex translation with a working grid (multistep=True). Year build yb59. The site lists this title in G3 W27."""
from defs._yb59 import N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc
from defs._yb59_geo import tg, move, pbox

CG = lambda pts=(), xm=8, ym=6: {"k": "coordgrid", "xmax": xm, "ymax": ym, "points": [list(p) for p in pts]}
GM = lambda start, route: {"k": "gridmap", "size": 10, "start": list(start), "coords": True, "mode": "arrows", "route": route}
PB = fr("( {B} , {B} )")

TRI = [(1, 1), (3, 1), (1, 4)]
REC = [(1, 1), (4, 1), (4, 3), (1, 3)]
SQ = [(1, 3), (3, 3), (3, 5), (1, 5)]

WARM4 = [
    calc("6 × 7 =", "42", "Multiplication facts", "fluency"),
    calc("72 ÷ 8 =", "9", "Division facts", "last week"),
    Wm(big("A rectangle is 5 cm long and 3 cm wide.") + big("Perimeter = {B} cm"), "16", "Perimeter of a 5 cm by 3 cm rectangle?", "Perimeter", "last month"),
    Wm(big("35 dh + 50 dh =") + big("{B} dh"), "85", "35 dh + 50 dh = ___ dh", "Money", "last term"),
]

L = dict(
    id="G3_Translate_on_a_grid", warm_h=30, check_h=46,
    tools=["coordgrid", "gridmap", "grid"],
    grade="Grade 3",
    title="Translate on a grid",
    ican="I can translate a point or a shape on a grid and write the new coordinates.",
    ccss="4.G.A.1, 5.G.A.1",
    wrm="WRM Year 4 · Summer Block 6 · Step 4",
    prereq=[
        dict(q=wq("Write the coordinates of A.", tg(5, 4, cell=56, pts=[(4, 3, "A")], sz=False)) + f'<div class="vis">{pbox("", bh=60, fs=32)}</div>', a="(4, 3)", slide="What are the coordinates of A?"),
        dict(q=wq("Count the squares from A to B.", tg(7, 3, cell=40, pts=[(1, 2, "A"), (6, 2, "B")], sz=False)) + big("{B} squares"), a="5",
             slide="How many squares from A to B?"),
        dict(q="Circle the word for a slide." + choices(["turn", "translate", "flip"]), a="translate", slide="Which word means slide?"),
    ],
    intro=dict(
        vocab=[("translate", "slide: no turn, no flip"), ("coordinates", "(across, up): the place of a point"),
               ("vertex", "a corner point of a shape")],
        svg=tg(8, 6, cell=40, shape=TRI, image=move(TRI, 4, 1), path=[(1, 1), (5, 1), (5, 2)]),
        rule="Move across first: left or right. Then move up or down. Every vertex moves the same way.",
        stem="It has been translated ___ squares ___ and ___ squares ___. The new coordinates are (___, ___).",
    ),
    ido=[
        dict(prompt="Translate (2, 4) 4 squares right. Write the new coordinates.", svg=tg(8, 6, cell=40, pts=[(2, 4, "A")], path=[(2, 4), (6, 4)]),
             work=PB, a="(6, 4)", notes="Count 4 jumps right. Right changes the first number: 2 becomes 6. Up stays 4."),
        dict(prompt="Translate (2, 4) 3 squares down. Write the new coordinates.", svg=tg(8, 6, cell=40, pts=[(2, 4, "A")], path=[(2, 4), (2, 1)]),
             work=PB, a="(2, 1)", notes="Count 3 jumps down. Down changes the second number: 4 becomes 1. Across stays 2."),
        dict(prompt="Translate the rectangle 2 squares right and 3 squares up.", svg=tg(8, 7, cell=40, shape=REC, write=True), work="",
             a="new vertices (3, 4), (6, 4), (6, 6), (3, 6)", notes="Move one vertex: (1, 1) goes 2 right, 3 up to (3, 4). Every vertex moves the same. Join them."),
    ],
    wedo=[
        dict(prompt="Translate B 2 squares right and 3 squares down. Mark it. Write the new coordinates.", svg=tg(7, 6, cell=40, pts=[(2, 4, "B")], write=True),
             work=PB, a="(4, 1)"),
        dict(prompt="Translate the triangle 4 squares right.", svg=tg(8, 5, cell=40, shape=TRI, write=True), work="", a="new vertices (5, 1), (7, 1), (5, 4)"),
        dict(prompt="Describe the translation from A to B.", svg=tg(8, 6, cell=40, pts=[(1, 2, "A"), (6, 5, "B")]),
             work=frs("{B} squares right", "{B} squares up"), a="5; 3"),
        dict(prompt="Amal says: “I translated the square 3 squares right.” True or False? Explain.",
             svg=tg(9, 6, cell=38, shape=SQ, image=[(4, 3), (7, 3), (7, 5), (4, 5)]),
             work=TF + fr("Every vertex must move {B} squares."), a="False. The yellow shape is wider, not the same size. Every vertex must move 3 squares."),
    ],
    youdo=[
        dict(stars=1, prompt="Translate (1, 3) 3 squares right. Write the new coordinates.", svg=tg(6, 5, cell=40, pts=[(1, 3, "A")], write=True), work=PB,
             a="(4, 3)"),
        dict(stars=1, prompt="Translate (3, 1) 2 squares up. Write the new coordinates.", svg=tg(6, 5, cell=40, pts=[(3, 1, "C")], write=True), work=PB,
             a="(3, 3)"),
        dict(stars=1, prompt="Translate (5, 1) 2 squares left. Circle the new coordinates.", svg=tg(6, 4, cell=40, pts=[(5, 1, "D")]),
             work=mc(["(7, 1)", "(3, 1)", "(5, 3)", "(3, 3)"]), a="b) (3, 1)"),
        dict(stars=2, prompt="Translate (1, 2) 5 squares right and 2 squares up. Write the new coordinates.", svg=tg(7, 5, cell=40, pts=[(1, 2, "E")], write=True),
             work=PB, a="(6, 4)"),
        dict(stars=2, prompt="Translate the square 3 squares right and 1 square down.", svg=tg(8, 6, cell=40, shape=SQ, write=True), work="",
             a="new vertices (4, 2), (6, 2), (6, 4), (4, 4)"),
        dict(stars=2, prompt="Describe the translation from A to B.", svg=tg(8, 6, cell=40, pts=[(6, 5, "A"), (2, 1, "B")]),
             work=frs("{B} squares left", "{B} squares down"), a="4; 4"),
        dict(stars=3, wide=True, prompt="Circle all the moves that take (2, 1) to (5, 4).",
             svg=tg(7, 5, cell=36, pts=[(2, 1, "A"), (5, 4, "B")]),
             work=choices(["3 right, 3 up", "3 up, 3 right", "5 right, 4 up", "3 left, 3 down"]), a="3 right, 3 up and 3 up, 3 right"),
        dict(stars=3, wide=True, prompt="A rectangle has vertices (1, 2), (3, 2), (3, 4) and (1, 4). Translate it 3 squares right and 2 squares up. "
                                        "Write the 4 new vertices.", svg=None, work=True, multistep=True,
             a="(4, 4), (6, 4), (6, 6), (4, 6)"),
    ],
    exit=[
        dict(prompt="Translate (2, 5) 4 squares right and 2 squares down. Write the new coordinates.",
             svg=tg(7, 6, cell=36, pts=[(2, 5, "A")], write=True), work=PB, a="(6, 3)"),
        dict(prompt="A is at (1, 1). B is at (4, 3). Describe the translation from A to B.",
             work=fr("{B} squares right") + fr("{B} squares up"), a="3; 2"),
    ],
)
L["student_intro"] = "In this lesson we will translate points and shapes on a grid. We will write the new coordinates."
finish_warm(L, WARM4, "Give a multiplication chart for boxes 1 and 2, a rectangle with sides marked for box 3 and dirham coins for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 6 · Step 4 · Translate on a grid"
L["guide_url"] = "https://drive.google.com/file/d/1I_IkBqZZDAI6q4R4Ijw6m_Cbc-cd22UX/view"
L["guide"] = guide(
    one="To translate is to slide a point or shape “___ squares right or left and ___ squares up or down”; it does not turn, and every point moves the same way.",
    dnm="move across first, then up or down. Count the jumps, not the lines. Left or right changes the first number; up or down changes the second.",
    model="A first-quadrant grid with the move drawn in red from the point: across, then up or down. Tracing paper to slide a shape.",
    avoid="Negative coordinates; turning or flipping the shape; describing the move as one diagonal step.",
    strands=["multiplication facts (fluency)", "division facts (last week)", "perimeter (last month)", "money (last term)"],
    checks=["Reads (4, 3) on a grid.", "Counts 5 squares from A to B.", "Knows translate means slide."],
    gate="if reading or plotting coordinates is shaky, stay on the check: across first, then up. Then move point A down 3 on a grid.",
    vocab=[("translate", "slide: no turn, no flip"), ("coordinates", "(across, up)"), ("vertex", "a corner point")],
    words=["“Translate means slide. Does it turn? No.”", "“Across first, then up or down.”", "“What stayed the same? What changed?”",
           "“Every vertex moves the same way.”"],
    routine="Put a finger on the point, count the jumps across, count the jumps up or down, mark it, read the new coordinates.",
    route=["Recap: read and plot (x, y).", "Slide a point right: the first number changes, the second stays.", "Slide a point down: the second number changes.",
           "Name it: “translated ___ squares ___.”", "Two moves: across, then up or down.", "Shapes: move each vertex the same way, then join.",
           "Describe a move from A to B."],
    ido_watch=["<b>Counts the start point as 1:</b> “Count the jumps between the lines.”", "<b>Changes the wrong number:</b> “Right is across: the first number.”"],
    talk="Partner A says the move (“2 right, 3 down”); partner B moves a counter on the grid and says the new coordinates. Swap.",
    wedo_watch=["<b>Moves only one vertex of the triangle:</b> “Every vertex moves. Check off each one.”",
                "<b>Agrees with Amal:</b> “Is the yellow shape the same size as the blue one?”"],
    stuck="Use a counter on the grid map tool; say each jump aloud; do one direction at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. Tracing paper on every desk.",
    skip="Protect: translate a point in 1 and 2 directions and write the coordinates; translate one shape. Leave the ★★★ problems until counting is secure.",
    exits=["(6, 3): 4 right makes 2 into 6; 2 down makes 5 into 3.", "3 squares right and 2 squares up."],
    show="Show Amal's yellow shape. “Is this a translation? How do you know?” (No: it changed size, so the vertices moved different amounts.)",
    stems="“It has been translated ___ squares ___ and ___ squares ___.” “The new coordinates are (___, ___).”",
    support="Grid paper, counters, tracing paper, the grid map tool, red and green pens for the across and up moves.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: translate, coordinates, vertex.",
                      point="A translation moves every point the same way, so the shape stays the same size and faces the same way.",
                      ell="Slide a book across the desk without turning it: “translate”. Point to each corner: “vertex”.",
                      student="“It has been translated 4 squares right and 1 square up.” Rehearse: choral, partner, on your own.",
                      tier2="Give a paper triangle on a grid mat to slide with a finger, counting each jump aloud.",
                      watch="Students who think translate means “change language”. Response: “In math, translate means slide.”")

_NOTES = {
    "prereq": [
        N("In this problem we read a point.", "Across 4, up 3, so A is (4, 3).", ["Across: 4.", "Up: 3.", "Write (4, 3)."], "Frame: “Across 4, up 3.”",
          "Trace across, then up, with a finger.", "Writing (3, 4). Response: “Across first.”", tools=[CG([(4, 3, "A")], 6, 5)]),
        N("In this problem we count squares.", "From A to B is 5 jumps along the line.", ["Put a finger on A.", "Count each jump to B: 5."],
          "Frame: “B is 5 squares right of A.”", "Jump a finger, one jump at a time.", "Writing 6. Response: “Start counting after A.”", tools=[GM((1, 2), "5 right")]),
        N("In this problem we choose a word.", "Translate means slide: no turn, no flip.", ["Read the 3 words.", "Circle translate."], "Gesture a slide on the table.",
          "Slide a book, turn a book, flip a book.", "Circling turn. Response: “Did the book turn when it slid?”"),
    ],
    "ido": [
        N("In this problem we slide a point right.", "4 jumps right, so the first number grows: 2 to 6. Up stays 4: (6, 4).",
          ["Count 4 jumps right.", "Read across: 6.", "Up is still 4."], "Frame: “It moved right, so the first number changed.”",
          "Move a counter along the red line.", "Writing (2, 8). Response: “Right is across: the first number.”", say="“What stayed the same? What changed?”",
          tools=[GM((2, 4), "4 right")]),
        N("In this problem we slide a point down.", "3 jumps down, so the second number gets smaller: 4 to 1. Across stays 2: (2, 1).",
          ["Count 3 jumps down.", "Read up: 1.", "Across is still 2."], "Frame: “It moved down, so the second number changed.”",
          "Move a counter down the red line.", "Writing (2, 7). Response: “Down makes the number smaller.”", tools=[GM((2, 4), "3 down")]),
        N("In this problem we slide a shape.", "Each vertex moves 2 right and 3 up, so the rectangle keeps its size and shape.",
          ["Move one vertex 2 right, 3 up.", "Move the other 3 vertices.", "Join them."], "Frame: “Every vertex moved 2 right and 3 up.”",
          "Trace the rectangle and slide the tracing.", "Moving only one vertex. Response: “Every vertex moves.”", student="“Same shape, same size, just moved.”",
          tools=[CG(REC, 8, 7)]),
    ],
    "wedo": [
        N("In this problem the move has 2 parts.", "2 right makes 2 into 4; 3 down makes 4 into 1: (4, 1).", ["Count 2 right.", "Count 3 down.", "Mark it and read it."],
          "Frame: “B moved 2 right and 3 down. It is at (4, 1).”", "Draw the path in red first.", "Going up. Response: “Down is toward the x-axis.”",
          tools=[GM((2, 4), "2 right, 3 down")]),
        N("In this problem we slide a triangle.", "Each vertex moves 4 right, so the triangle stays the same.", ["Move each vertex 4 right.", "Mark the new vertices.", "Join them."],
          "Frame: “Each vertex moved 4 squares right.”", "Check off each vertex after it moves.", "Drawing it bigger. Response: “Count 4 from every vertex.”", tools=[CG(TRI, 8, 5)]),
        N("In this problem we describe a move.", "From A: 5 jumps right, then 3 jumps up to B.", ["Count across from A: 5.", "Count up to B: 3."],
          "Frame: “A has been translated 5 squares right and 3 squares up.”", "Trace the path with a finger: across, then up.",
          "Writing 3 right, 5 up. Response: “Across first.”", tools=[GM((1, 2), "5 right, 3 up")]),
        N("In this problem we check Amal.", "The yellow shape is wider, so the vertices did not all move 3. Not a translation.",
          ["Compare the sizes.", "Count the move of each vertex.", "Circle False."], "Frame: “It is false because the shape changed size.”",
          "Trace the blue square and slide it 3 right.", "Circling True. Response: “Is it the same size?”", tools=[CG(SQ, 9, 6)]),
    ],
    "youdo": [
        N("In this problem we slide right.", "3 right: the first number goes 1 to 4. Up stays 3.", ["1. Count 3 right.", "2. Mark it.", "3. Write (4, 3)."],
          "Frame: “It moved right, so the first number changed.”", "Move a counter.", "Writing (1, 6). Response: “Right is across.”", tell="“Count jumps, not lines.”",
          tools=[GM((1, 3), "3 right")]),
        N("In this problem we slide up.", "2 up: the second number goes 1 to 3. Across stays 3.", ["1. Count 2 up.", "2. Mark it.", "3. Write (3, 3)."],
          "Frame: “It moved up, so the second number changed.”", "Move a counter.", "Writing (5, 1). Response: “Up is the second number.”",
          tell="“Up or down changes the second number.”", tools=[GM((3, 1), "2 up")]),
        N("In this problem we choose the answer.", "2 left: 5 becomes 3. Up stays 1: (3, 1).", ["1. Count 2 left.", "2. Read the point.", "3. Circle b."],
          "Frame: “The new point is (3, 1).”", "Jump on the grid.", "Circling (7, 1). Response: “Left makes the first number smaller.”", tell="“Read all 4 answers first.”",
          tools=[GM((5, 1), "2 left")]),
        N("In this problem the move has 2 parts.", "5 right: 1 to 6. 2 up: 2 to 4. (6, 4).", ["1. Count 5 right.", "2. Count 2 up.", "3. Write the point."],
          "Frame: “It moved 5 right and 2 up.”", "Draw the path in red.", "Writing (6, 2). Response: “Did you do the up part?”", tell="“Across first, then up.”",
          tools=[GM((1, 2), "5 right, 2 up")]),
        N("In this problem we slide a square.", "Each vertex: 3 right, then 1 down.", ["1. Move one vertex 3 right, 1 down.", "2. Do the others.", "3. Join them."],
          "Frame: “Every vertex moved 3 right and 1 down.”", "Use tracing paper.", "Moving up. Response: “Down is toward the x-axis.”",
          tell="“Same move for every vertex.”", tools=[CG(SQ, 8, 6)]),
        N("In this problem we describe a move.", "From A to B: 4 left and 4 down.", ["1. Start at A.", "2. Count across to B: 4.", "3. Count down: 4."],
          "Frame: “A has been translated 4 squares left and 4 squares down.”", "Trace the path with a finger.", "Counting from B. Response: “Start at A.”",
          tell="“Start at A. End at B.”", tools=[GM((6, 5), "4 left, 4 down")]),
        N("In this problem we circle all that apply.", "A to B is 3 right and 3 up. The order does not change where it ends.",
          ["1. Count across: 3.", "2. Count up: 3.", "3. Circle every move that matches."], "Frame: “3 right and 3 up lands on B.”",
          "Try each move with a counter.", "Circling only one. Response: “Circle all that work.”", tell="“There may be more than one.”",
          reveals="Sees that across then up and up then across land on the same point. Skip if overloaded.", tools=[GM((2, 1), "3 right, 3 up")]),
        N("In this problem we move 4 vertices.", "Add 3 to each first number and 2 to each second number.",
          ["1. Draw the rectangle on the grid.", "2. Move each vertex 3 right, 2 up.", "3. Write the 4 new points."],
          "Frame: “(1, 2) moves to (4, 4).”", "Make a table: old point, new point.", "Moving only 1 vertex. Response: “Every vertex moves.”",
          tell="“Draw it first. Then write.”", reveals="Translates a whole shape and records all vertices. Skip if overloaded.", tools=[CG([(1, 2), (3, 2), (3, 4), (1, 4)], 8, 6)]),
    ],
    "exit": [
        N("In this problem we translate a point.", "4 right: 2 to 6. 2 down: 5 to 3. (6, 3).", ["Across, then down."], "Read the question aloud.",
          "Read aloud; no prompting.", "Swapping the numbers. Note it.", reveals="Translates a point in 2 directions."),
        N("In this problem we describe a move.", "The first number goes 1 to 4: 3 right. The second goes 1 to 3: 2 up.", ["Compare the first numbers: 1 to 4.", "Compare the second numbers: 1 to 3."], "Read the question aloud.", "Read aloud.",
          "Writing 2 and 3. Note it.", reveals="Describes a translation in words."),
    ],
}

# Exits had no tools; Visual / concrete support card for every problem (27 Nov).
_NOTES["prereq"][2]["tools"] = [{"k": "shapes2d", "shape": "triangle"}]
_NOTES["exit"][0]["tools"] = [GM((2, 5), "4 right, 2 down")]
_NOTES["exit"][1]["tools"] = [GM((1, 1), "3 right, 2 up")]
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
def PT(start, route, end):
    return S([f"Put a counter on {start} on a floor grid or grid mat.", f"Slide it: {route}. Say each jump aloud.", f"Read where it lands: {end}."],
             [f"Mark {start} on grid paper.", "Draw the move in red: across first, then up or down.", "Mark the new point."],
             "“Translate means slide. Left or right changes the first number. Up or down changes the second.”", "Do one direction at a time.",
             [GM(tuple(int(v) for v in start.strip("()").split(", ")), route)])
def SH(pts, route):
    return S(["Cut out the shape from grid paper.", f"Slide it {route}. Do not turn it.", "Draw around it."],
             ["Mark each vertex.", f"Move each vertex {route}.", "Join the new vertices."],
             "“Every vertex moves the same way. The shape does not change.”", "Check off each vertex after it moves.", [CG(pts, 8, 7)])
_SUP = {
    "prereq": [
        S(["Walk on a floor grid: 4 steps across, 3 steps up.", "Stand on A."], ["Trace across from 0 to under A, then up."], "“Across first, then up: (4, 3).”", "Across number goes first in the parentheses.", [CG([(4, 3, "A")], 6, 5)]),
        S(["Put a counter on A.", "Jump it to B. Count each hop: 5."], ["Draw the jumps as arcs.", "Count the arcs."], "“Count the jumps, not the lines.”", "Start counting after A.", [GM((1, 2), "5 right")]),
        S(["Slide a book across the desk.", "Turn a book. Flip a book.", "Which one is a slide?"], ["Draw a shape and the same shape moved along."], "“Translate means slide: no turn, no flip.”", "Use hand actions for each word.", [{"k": "shapes2d", "shape": "triangle"}]),
    ],
    "ido": [PT("(2, 4)", "4 right", "(6, 4)"), PT("(2, 4)", "3 down", "(2, 1)"), SH(REC, "2 right and 3 up")],
    "wedo": [PT("(2, 4)", "2 right, 3 down", "(4, 1)"), SH(TRI, "4 right"), PT("(1, 2)", "5 right, 3 up", "(6, 5)"),
             S(["Cut out the blue square.", "Slide it 3 right.", "Does it cover the yellow shape? No: the yellow shape is wider."], ["Count the width of each shape.", "Compare: 2 squares and 3 squares."],
               "“A translation keeps the same size.”", "Ask: “Is it the same size?”", [CG(SQ, 9, 6)])],
    "youdo": [PT("(1, 3)", "3 right", "(4, 3)"), PT("(3, 1)", "2 up", "(3, 3)"), PT("(5, 1)", "2 left", "(3, 1)"), PT("(1, 2)", "5 right, 2 up", "(6, 4)"),
              SH(SQ, "3 right and 1 down"), PT("(6, 5)", "4 left, 4 down", "(2, 1)"),
              S(["Put a counter on (2, 1).", "Move 3 right, 3 up. Then start again: 3 up, 3 right.", "Both land on (5, 4)."], ["Draw both paths in 2 colors."], "“The order does not change where it ends.”", "Try each choice with the counter.",
                [GM((2, 1), "3 right, 3 up")]),
              S(["Plot the 4 vertices on grid paper.", "Move each 3 right and 2 up.", "Write each new point."], ["Make a table: old point, new point.", "Add 3 to the first number, 2 to the second."],
                "“Every vertex moves the same way.”", "Do (1, 2) first: (4, 4).", [CG([(1, 2), (3, 2), (3, 4), (1, 4)], 8, 6)])],
    "exit": [PT("(2, 5)", "4 right, 2 down", "(6, 3)") | {"ideas": "Exit ticket: support only after the student tries alone."},
             S(["Put a counter on A. Slide it to B.", "Count across, then up."], ["Draw the path: across, then up."], "“Across first, then up.”", "Exit ticket: support only after the student tries alone.", [GM((1, 1), "3 right, 2 up")])],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply.", steps=["Read 6 × 7.", "5 × 7 = 35, then 1 more 7.", "Write 42."],
       point="6 × 7 is 6 groups of 7.", ell="Frame: “6 × 7 = ___.”", tier2="Give a multiplication chart.",
       watch="Writing 13 (6 + 7). Response: “6 groups of 7.”", tools=[{"k": "multchart", "hit": [6, 7]}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}],
       support=S(["Make 6 rows of 7 counters.", "Count 5 rows (35), then 1 more row: 42."], ["Draw the array.", "Split it after 5 rows."], "“6 × 7 is 5 × 7 and 1 more 7.”", "5 × 7 = 35 first.",
                 [{"k": "array", "rows": 6, "cols": 7, "showTotal": True}])),
    gd(intro="In this box we divide.", steps=["Read 72 ÷ 8.", "Think: 8 × what = 72?", "8 × 9 = 72. Write 9."],
       point="÷ undoes ×: 8 × 9 = 72, so 72 ÷ 8 = 9.", ell="Frame: “72 ÷ 8 = ___.”", tier2="Give a multiplication chart.",
       watch="Writing 64 or 8. Response: “8 times what makes 72?”", tools=[{"k": "multchart", "col": 8}, {"k": "barmodel", "mode": "share", "total": 72, "groups": 8, "each": "?", "answer": 9}],
       support=S(["Take 72 counters.", "Share them into 8 cups.", "Count 1 cup: 9."], ["Draw a bar of 72 with 8 equal parts."], "“Think 8 × what.”", "8 × 10 = 80, then 1 eight less.",
                 [{"k": "barmodel", "mode": "share", "total": 72, "groups": 8, "each": "?", "answer": 9}])),
    gd(intro="In this box we find the perimeter.", steps=["The sides are 5, 3, 5 and 3 cm.", "5 + 3 + 5 + 3.", "Write 16 cm."],
       point="Perimeter is the distance all the way around: add all 4 sides.", ell="Frame: “The perimeter is ___ cm.”", tier2="Give a rectangle with sides marked.",
       watch="Writing 8 (2 sides) or 15 (area). Response: “Go all the way around: 4 sides.”", tools=[{"k": "grid", "cols": 5, "rows": 3}],
       support=S(["Make the rectangle with 5 cm and 3 cm straws.", "Lay all 4 straws in a line and measure: 16 cm."], ["Draw the rectangle.", "Write 5, 3, 5, 3 on the sides.", "Add them."],
                 "“Perimeter: all the way around.”", "Trace around the edge with a finger.", [{"k": "grid", "cols": 5, "rows": 3}])),
    gd(intro="In this box we add money.", steps=["35 dh + 50 dh.", "50 + 30 = 80, then 5 more.", "Write 85 dh."],
       point="We add the dirhams like any 2-digit numbers.", ell="Frame: “35 dh + 50 dh = ___ dh.”", tier2="Give dirham coins.",
       watch="Writing 8 or 805. Response: “5 tens and 3 tens make 8 tens.”", tools=[{"k": "coins", "coins": [25, 10, 50], "total": True}],
       support=S(["Make 35 dh with a 25 dh and a 10 dh coin.", "Add a 50 dh coin.", "Count: 85 dh."], ["Draw a number line.", "Jump 50 from 35 to 85."], "“Count the coins: biggest first.”", "Start from 50 and count on 35.",
                 [{"k": "coins", "coins": [25, 10, 50], "total": True}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Translation on a coordinate grid is Grade 5 (5.G.A.1) and transformations Grade 8 (8.G.A.1)."

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('prereq', 0), ('exit', 0)], 46, 150)
