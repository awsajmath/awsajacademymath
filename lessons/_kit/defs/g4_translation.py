"""Grade 4 · Translation.
Sources: WRM Y5 Summer Block 2 (Position and direction) Step 3 teaching slides, worksheet, answers, true / false and its
Guide D teaching guide (Curriculum Hub). A translation slides a shape: every vertex moves the same number of squares
left or right, then up or down. The shape keeps its size and the way it faces (no turn, no flip). Describe it as
"___ squares right and ___ squares down". No coordinates for the move yet (next step). Simplified for Grade 4 (SPED /
ELL). Test formats practised: "circle all that apply", Yes / No with "Explain", a 2-step translation with a working grid
(multistep=True). Year build yb55. The site lists this title in G4 W24."""
from defs._yb55 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices, tgrid, moved)

C1, C2, C3 = "#8fc3ef", "#f6b26b", "#93d18a"
LR = pick("left", "right")
UD = pick("up", "down")
GM = lambda route, start=(0, 0), cols=10, rows=7: {"k": "gridmap", "cols": cols, "rows": rows, "mode": "arrows", "start": list(start),
                                                    "route": route, "showRoute": False}
SQ = [(1, 1), (3, 1), (3, 3), (1, 3)]
TRI = [(6, 1), (8, 3), (6, 3)]
REC = [(1, 1), (4, 1), (4, 3), (1, 3)]
LSH = [(1, 1), (2, 1), (2, 2), (3, 2), (3, 3), (1, 3)]


def g(*shapes, dots=(), arrows=(), write=True, cols=11, rows=7, cell=40):
    return tgrid(cols, rows, cell, shapes=list(shapes), dots=list(dots), arrows=list(arrows), write=write)


WARM4 = [
    calc("7 × 8 =", "56", "Multiplication facts", "fluency"),
    calc("6 × 4 cm =", "24 cm", "Perimeter of regular polygons", "last week"),
    Wm(big("Write 0.35 as a percent.") + big("{B} %"), "35%", "0.35 = ___ %", "Percentages", "last month"),
    calc("3,456 + 2,378 =", "5,834", "Column addition", "last term"),
]

L = dict(
    id="G4_Translation", warm_h=30, check_h=46,
    tools=["gridmap", "coordgrid", "grid", "shapes2d"],
    grade="Grade 4",
    title="Translation",
    ican="I can translate a shape on a grid and describe the translation.",
    ccss="4.G.A.1, 5.G.A.1",
    wrm="WRM Year 5 · Summer Block 2 · Step 3",
    prereq=[
        dict(q=wq("Count the squares from A to B.", g(dots=[(1, 2, "A"), (6, 2, "B")], write=False, cols=8, rows=4)) + big("{B} squares right"),
             a="5", slide="How many squares from A to B?"),
        dict(q=wq("Circle the way the arrow points.", g(arrows=[((5, 2), (1, 2))], write=False, cols=6, rows=4)) + fr(pick("left", "right", "up", "down")),
             a="left", slide="Which way does the arrow point?"),
        dict(q=wq("Move the point 3 squares down. Mark it.", g(dots=[(2, 1, "A")], cols=4, rows=5, cell=50)), a="the point 3 squares below A",
             slide="Move A 3 squares down."),
    ],
    intro=dict(
        vocab=[("translate", "slide a shape: no turn, no flip"), ("vertex", "a corner point of a shape"),
               ("left, right, up, down", "the 4 ways to move on a grid")],
        svg=g((SQ, C1, "A"), (moved(SQ, 5, 2), C2, "B"), arrows=[((3, 3), (8, 3)), ((8, 3), (8, 5))], write=False),
        rule="Move every vertex the same number of squares. Across first, then up or down.",
        stem="Shape A has been translated ___ squares to the ___ and ___ squares ___.",
    ),
    ido=[
        dict(prompt="Translate the point 4 squares right and 2 squares up. Mark it.", svg=g(dots=[(1, 4, "A")], arrows=[((1, 4), (5, 4)), ((5, 4), (5, 2))], cols=7, rows=5),
             work="", a="the point at 4 right, 2 up from A", notes="Across first: 4 right. Then up: 2. The arrows show the path."),
        dict(prompt="Translate the square 3 squares right.", svg=g((SQ, C1, "A"), cols=8, rows=4), work="", a="the same square, 3 squares to the right",
             notes="Move each vertex 3 right. Join the new vertices. Same size, same way up."),
        dict(prompt="Describe the translation from A to B.", svg=g((SQ, C1, "A"), (moved(SQ, 4, 2), C2, "B"), write=False, cols=8, rows=6),
             work=fr("{B} squares right and {B} squares down"), a="4; 2", notes="Pick one vertex of A. Count to the same vertex of B."),
    ],
    wedo=[
        dict(prompt="Translate the triangle 5 squares left.", svg=g((TRI, C3, "A"), cols=9, rows=4), work="", a="each vertex 5 squares left"),
        dict(prompt="Translate the rectangle 2 squares right and 3 squares down.", svg=g((REC, C1, "A"), cols=8, rows=7), work="",
             a="the same rectangle, 2 squares right and 3 squares down", multistep=False),
        dict(prompt="Describe the translation from A to B.", svg=g((moved(TRI, 1, 2), C3, "A"), (moved(TRI, -2, 1), C2, "B"), write=False),
             work=frs(f"{{B}} squares {LR}", f"{{B}} squares {UD}"), a="3 left; 1 up"),
        dict(prompt="Tiny says: “I translated A 3 squares right.” Is Tiny correct? Circle Yes or No. Explain.",
             svg=g((SQ, C1, "A"), ([(4, 1), (7, 1), (7, 3), (4, 3)], C2, "B"), write=False),
             work=fr(pick("Yes", "No")) + fr("Every vertex must move {B} squares."), a="No. B is bigger: the vertices moved different amounts. 3"),
    ],
    youdo=[
        dict(stars=1, prompt="Translate the point 3 squares right and 1 square down. Mark it.", svg=g(dots=[(2, 2, "A")], cols=7, rows=4), work="",
             a="the point 3 right and 1 down from A"),
        dict(stars=1, prompt="Translate the square 4 squares left.", svg=g((moved(SQ, 5, 0), C1, "A"), cols=9, rows=4), work="", a="each vertex 4 squares left"),
        dict(stars=1, prompt="A moves right to B. How many squares?", svg=g((SQ, C1, "A"), (moved(SQ, 5, 0), C2, "B"), write=False, cols=9, rows=4),
             work=big("{B} squares"), a="5"),
        dict(stars=2, prompt="Translate the triangle 3 squares right and 2 squares up.", svg=g((moved(TRI, -5, 2), C3, "A"), cols=7, rows=6), work="",
             a="each vertex 3 right and 2 up"),
        dict(stars=2, prompt="Describe the translation from A to B.", svg=g((moved(REC, 5, 0), C1, "A"), (moved(REC, 3, 3), C2, "B"), write=False),
             work=frs(f"{{B}} squares {LR}", f"{{B}} squares {UD}"), a="2 left; 3 down"),
        dict(stars=2, wide=True, prompt="Circle all the shapes that are translations of A.",
             svg=tgrid(16, 6, 36, shapes=[(LSH, C1, "A"), (moved(LSH, 4, 2), C2, "B"), ([(9, 1), (11, 1), (11, 2), (10, 2), (10, 3), (9, 3)], C2, "C"),
                                          (moved(LSH, 12, 2), C2, "D")]),
             work=choices(["B", "C", "D"]), a="B and D (C is flipped)"),
        dict(stars=3, prompt="A moves 4 squares right and 1 square up. Then it moves 2 squares left and 3 squares down. Describe the whole translation.",
             svg=g((moved(SQ, 1, 1), C1, "A"), write=True, cols=9, rows=7), work=frs(f"{{B}} squares {LR}", f"{{B}} squares {UD}"), a="2 right; 2 down",
             multistep=True),
        dict(stars=3, prompt="B is A translated 3 squares right and 2 squares down. Describe the translation from B back to A. Explain.",
             svg=g((SQ, C1, "A"), (moved(SQ, 3, 2), C2, "B"), write=False, cols=7, rows=6),
             work=frs(f"{{B}} squares {LR}", f"{{B}} squares {UD}"), a="3 left; 2 up. Same squares, opposite way."),
    ],
    exit=[
        dict(wide=True, prompt="Translate the shape 5 squares right and 3 squares down.", svg=g((LSH, C1, "A"), cols=9, rows=7), work="",
             a="each vertex 5 right and 3 down"),
        dict(wide=True, prompt="Describe the translation from A to B.", svg=g((moved(TRI, -5, -1), C3, "A"), (moved(TRI, -2, 3), C2, "B"), write=False),
             work=frs(f"{{B}} squares {LR}", f"{{B}} squares {UD}"), a="3 right; 4 down"),
    ],
)
L["student_intro"] = "In this lesson we will translate shapes on a grid. We slide every vertex the same way."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a hexagon card for box 2, a hundred grid for box 3 and place value counters for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 2 · Step 3 · Translation"
L["guide_url"] = "https://drive.google.com/file/d/1I85NuWmmMwELCk-eUI3PVZRg_olHa94K/view"
L["guide"] = guide(
    one="A translation slides a shape: every vertex moves “___ squares left or right and ___ squares up or down”, and the shape keeps its size and the way it faces.",
    dnm="move EVERY vertex the same amount, across first, then up or down. The shape does not turn, flip or change size.",
    model="A square grid with red arrows from one vertex: across, then up or down. Tracing paper to slide the shape.",
    avoid="Coordinates for the move (next step); rotating or reflecting the shape.",
    strands=["multiplication facts (fluency)", "perimeter of regular polygons (last week)", "percentages (last month)", "column addition (last term)"],
    checks=["Counts squares between 2 points.", "Names a direction.", "Moves a point down."],
    gate="if moving one point is not secure, translate single points before whole shapes.",
    vocab=[("translate", "slide: no turn, no flip"), ("vertex", "a corner point"), ("left, right, up, down", "the 4 ways")],
    words=["“Translate means slide. Does the shape turn? No.”", "“Move across first, then up or down.”", "“Move every vertex the same number of squares.”"],
    routine="Pick a vertex, count across, count up or down, mark it, do every vertex, join, check size and way up.",
    route=["Move one point: across, then up or down.", "Move every vertex of a shape the same way.", "Join the new vertices; check size and way up.",
           "Describe a translation: pick one vertex, count to the same vertex.", "Spot wrong translations (size changed, turned, flipped).", "Back the other way: same squares, opposite way."],
    ido_watch=["<b>Counts lines from the vertex itself as 1:</b> “Count the jumps, not the dots.”",
               "<b>Moves only one vertex:</b> “Every vertex moves. Tick each one.”"],
    talk="Partner A moves one vertex and says the move; partner B checks with tracing paper.",
    wedo_watch=["<b>Mixes left and right:</b> “Point with your finger first, then count.”",
                "<b>Accepts Tiny's B:</b> “Is B the same size as A?”"],
    stuck="Use tracing paper: trace A, slide it along the arrows, then mark the vertices.",
    indep="Check every student's first ★ problem within 2 minutes. Give tracing paper to all.",
    skip="Protect: translate a point and a shape in 1 and 2 directions; describe one. Leave the 2-step and the back-again items until it is secure.",
    exits=["each vertex 5 right and 3 down.", "3 right and 4 down."],
    show="Show Tiny's bigger B. “Is this a translation? How do you know?” (No, the size changed: the vertices moved different amounts.)",
    stems="“Shape A has been translated ___ squares to the ___ and ___ squares ___.” “I moved every vertex the same amount.”",
    support="Grid paper, tracing paper, pattern blocks to slide, a pointer to show the direction.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: translate, vertex, left / right / up / down.",
                      point="A translation moves every point of the shape the same way, so the shape stays the same size and faces the same way.",
                      ell="Slide a book across the desk without turning it: “translate”. Point to each vertex: “vertex”.",
                      student="“Shape A has been translated 4 squares right and 2 squares down.” Rehearse: choral, partner, on your own.",
                      tier2="Give a shape cut-out on a grid mat to slide with a finger.",
                      watch="Students who think translate means “change language”. Response: “In math, translate means slide.”")

attach(L, {
    "prereq": [
        N("In this problem we count squares.", "From A to B is 5 jumps along the grid line.", ["Put a finger on A.", "Count each jump to B: 5."],
          "Frame: “B is 5 squares right of A.”", "Count the jumps, not the dots.", "Writing 6. Response: “Start counting after A.”", tools=[GM("5 right", (1, 2), 8, 4)]),
        N("In this problem we name a direction.", "The arrow points to the left.", ["Look at the arrow head.", "Circle left."], "Frame: “It points left.”",
          "Hold up your left hand (L shape).", "Circling right. Response: “Which hand makes the L?”", tools=[{"k": "turns"}]),
        N("In this problem we move a point.", "Down 3 squares: 3 jumps down the grid line.", ["Put a finger on A.", "Count 3 jumps down.", "Mark the point."],
          "Frame: “I moved A 3 squares down.”", "Move a counter on the grid.", "Moving up. Response: “Down is toward you.”", tools=[GM("3 down", (3, 4), 6, 4)]),
    ],
    "ido": [
        N("In this problem we translate a point.", "4 right then 2 up: the arrows show the path.", ["Count 4 right.", "Count 2 up.", "Mark the point."],
          "Frame: “I moved A 4 squares right and 2 squares up.”", "Move a counter along the arrows.", "Going up first and losing count. Response: “Across first.”",
          say="“Move across first, then up or down.”", tools=[GM("4 right, 2 up", (2, 2), 11, 7)]),
        N("In this problem we translate a square.", "Every vertex moves 3 right, so the square stays the same size.", ["Move one vertex 3 right.", "Move the other 3 vertices.", "Join them."],
          "Frame: “Every vertex moved 3 squares right.”", "Tick each vertex after it moves.", "Moving one vertex only. Response: “Every vertex moves.”",
          tools=[GM("3 right", (1, 6), 11, 7)]),
        N("In this problem we describe a translation.", "Pick the same vertex on A and B: 4 right, 2 down.", ["Pick the top-left vertex of A.", "Count right to B: 4.", "Count down: 2."],
          "Frame: “A has been translated 4 squares right and 2 squares down.”", "Put a counter on the vertex and move it.", "Counting from different vertices. Response: “Use the same vertex.”",
          student="“4 squares right and 2 squares down.”", tools=[GM("4 right, 2 down", (1, 6), 11, 7)]),
    ],
    "wedo": [
        N("In this problem we translate a triangle left.", "Each vertex moves 5 squares left.", ["Move each vertex 5 left.", "Join them."],
          "Frame: “Each vertex moved 5 squares left.”", "Use tracing paper.", "Moving right. Response: “Point left first.”", tools=[GM("5 left", (8, 6), 11, 7)]),
        N("In this problem the move has 2 parts.", "2 right, then 3 down, for every vertex.", ["Move one vertex 2 right, 3 down.", "Do the other vertices.", "Join them."],
          "Frame: “I moved it 2 squares right and 3 squares down.”", "Draw the arrows from one vertex first.", "Doing only the right part. Response: “Now the down part.”",
          tools=[GM("2 right, 3 down", (1, 6), 11, 7)]),
        N("In this problem we describe a translation.", "Same vertex: 3 squares left and 1 square up.", ["Pick one vertex of A.", "Count across, circle left.", "Count up, circle up."],
          "Frame: “A has been translated 3 squares left and 1 square up.”", "Trace the path with a finger.", "Circling right. Response: “Is B to the left or the right of A?”",
          tools=[GM("3 left, 1 up", (7, 4), 11, 7)]),
        N("In this problem we check Tiny's work.", "B is bigger than A, so it is not a translation. Every vertex must move 3.",
          ["Compare the sizes.", "Count each vertex move.", "Circle No."], "Frame: “It is not a translation because B is bigger.”", "Trace A and slide it 3 right.",
          "Circling Yes. Response: “Is B the same size?”", tools=[GM("3 right", (1, 6), 11, 7)]),
    ],
    "youdo": [
        N("In this problem we translate a point.", "3 right, then 1 down.", ["1. Count 3 right.", "2. Count 1 down.", "3. Mark it."], "Frame: “I moved A 3 right and 1 down.”",
          "Move a counter.", "Going up. Response: “Down is toward you.”", tell="“Across first, then down.”", tools=[GM("3 right, 1 down", (2, 5), 11, 7)]),
        N("In this problem we translate a square.", "Each vertex moves 4 left.", ["1. Move each vertex 4 left.", "2. Join them."], "Frame: “Every vertex moved 4 left.”",
          "Use tracing paper.", "Moving right. Response: “Point left.”", tell="“Tick each vertex when it moves.”", tools=[GM("4 left", (6, 5), 11, 7)]),
        N("In this problem we describe a translation.", "Same vertex: 5 squares right.", ["1. Pick a vertex of A.", "2. Count right to the same vertex of B."],
          "Frame: “A has been translated 5 squares right.”", "Put a counter on the vertex.", "Writing 7 (counting to the far side). Response: “Use the same vertex.”",
          tell="“Count from the same vertex.”", tools=[GM("5 right", (1, 6), 11, 7)]),
        N("In this problem we translate a triangle.", "Every vertex: 3 right, then 2 up.", ["1. Move one vertex 3 right, 2 up.", "2. Do the others.", "3. Join them."],
          "Frame: “I moved it 3 squares right and 2 squares up.”", "Draw the arrows from one vertex.", "Moving down. Response: “Up is away from you.”",
          tell="“Same move for every vertex.”", tools=[GM("3 right, 2 up", (1, 4), 11, 7)]),
        N("In this problem we describe a translation.", "Same vertex: 2 squares left and 3 squares down.", ["1. Pick one vertex.", "2. Count across: circle left.", "3. Count down: circle down."],
          "Frame: “A has been translated 2 squares left and 3 squares down.”", "Trace the path with a finger.", "Circling right. Response: “Where is B?”",
          tell="“Say the way, then the number.”", tools=[GM("2 left, 3 down", (6, 6), 11, 7)]),
        N("In this problem we circle all the translations.", "B and D are the same shape, same size, same way up. C is flipped.",
          ["1. Trace A.", "2. Slide it onto each shape.", "3. Circle the ones that fit without a flip."], "Frame: “B is a translation of A.”", "Use tracing paper.",
          "Circling C. Response: “Did you have to flip the paper?”", tell="“Circle all. A translation never flips.”", tools=[{"k": "shapes2d"}]),
        N("In this problem there are 2 moves.", "4 right then 2 left is 2 right. 1 up then 3 down is 2 down.", ["1. Draw the first move on the grid.", "2. Draw the second move.", "3. Compare A with the end."],
          "Frame: “The whole move is 2 squares right and 2 squares down.”", "Move a counter on the vertex, one move at a time.", "Adding all the numbers (10). Response: “Left undoes right.”",
          tell="“Do one move at a time.”", reveals="Combines 2 translations. Skip if overloaded.", tools=[GM("4 right, 1 up, 2 left, 3 down", (2, 4), 11, 7)]),
        N("In this problem we go back.", "Back to A is the same number of squares the opposite way: 3 left, 2 up.", ["1. Start at a vertex of B.", "2. Count to the same vertex of A.", "3. Circle left and up."],
          "Frame: “Back is the same squares, the opposite way.”", "Slide tracing paper from B to A.", "Writing 3 right, 2 down. Response: “Which way is A from B?”",
          tell="“Start at B this time.”", reveals="Knows the inverse move. Skip if overloaded.", tools=[GM("3 left, 2 up", (4, 3), 11, 7)]),
    ],
    "exit": [
        N("In this problem we translate a shape.", "Every vertex 5 right and 3 down.", ["Move every vertex."], "Read the question aloud.",
          "Read aloud; no prompting.", "Shape changes size. Note it.", reveals="Slides the whole shape correctly."),
        N("In this problem we describe a translation.", "3 right and 4 down.", ["Use the same vertex."], "Read the question aloud.",
          "Read aloud.", "Swapping up and down. Note it.", reveals="Describes a translation in words."),
    ],
})
