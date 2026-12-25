"""G1 · Use lines of symmetry to complete shapes. WRM Y2 Autumn Block 3 (Shape) Step 6.
Sources: the step's teaching slides (complete rectangles by counting squares, Eman plots the vertices then joins a
diagonal edge, Ebtisam's lines do not meet the mirror line, Talal's side is 4 squares not 3) and worksheet (complete
shapes on grids, Khadija's mistake, half a star, complete a picture), plus its Guide D teaching guide.
Only the vertical line of symmetry, on squared grids (defs/_g1_shapes.py paper()).
CCSS tests (G Q9, Q10, 4.G.A.3): circle the shapes that have a line of symmetry; draw a line of symmetry on each figure.
Other test formats: true or false, explain."""
import svg
from lessons import BOX, choices
from defs._yb04 import finish, N, guide, warm_guide, gd, W, fr, big, vis
from defs._yb15 import track, poly
from defs._g1_shapes import (pic, pics, paper, RED, INK, SQUARE, PENT, HEX, RECT, HOUSE, ISO, DIAMOND, TRAP, PARA, KITE)

TF = choices(["True", "False"])
GT = lambda: {"k": "grid", "cols": 6, "rows": 6}


def half(pts, cols=6, rows=6, fill="blue", cell=32):
    """half a shape (filled) on squared paper with the red dashed mirror line at x = cols / 2: students draw the rest."""
    return paper(cols, rows, cell, draw=[dict(p=pts, fill=fill)], vline=cols // 2, minh=62)


def full(pts_l, pts_r, cols=6, rows=6, fill="blue", cell=30):
    """a shape drawn on both sides of the mirror line (to check)."""
    return paper(cols, rows, cell, draw=[dict(p=pts_l, fill=fill), dict(p=pts_r, fill=fill)], vline=cols // 2, write=False)


def vline_pic():
    return svg._svg(120, 120, f'<line x1="60" y1="10" x2="60" y2="110" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')


def mirror(pts):
    return [(6 - x, y) for x, y in pts]


DRAW_LINE = lambda *shapes: svg.side_by_side(*[pic(s, 110, c, write=False) for s, c in shapes], gap=40).replace('<svg ', '<svg data-write="1" ', 1)
LONG_TRI = [(0, 0), (0, 2), (1.2, 2)]      # legs that are not equal: no line of symmetry (two equal legs would have one)
SYM5 = lambda: pics([(LONG_TRI, "pink"), (RECT, "yellow"), (HOUSE, "green"), (PARA, "blue"), (HEX, "purple")], size=100, per=5, box="side")

L = dict(
    id="G1_Use_lines_of_symmetry_to_complete_shapes", warm_h=30, check_h=46,
    tools=["grid", "patternblocks", "timer"],
    grade="Grade 1",
    title="Use lines of symmetry to complete shapes",
    ican="I can use a line of symmetry to complete a shape.",
    ccss="1.G.A.1, 4.G.A.3",
    wrm="WRM Year 2 · Autumn Block 3 · Step 6",
    student_intro="In this lesson we will use a line of symmetry to complete a shape. We count the squares from the line.",
    warm4=[
        W(big("7 + 6 ="), "13", "7 + 6 = ___", "Add facts", "fluency", calc=True),
        W(f'Count the sides.{vis(poly(6, r=50))}{fr(BOX + " sides")}', "6 sides", "Count the sides of the shape.", "Shape", "last week"),
        W(big("50 − 20 ="), "30", "50 − 20 = ___", "Subtract 10s", "last month", calc=True),
        W(f'Count in 2s.{vis(track(["2", "4", "6", ""], w=74, h=60, fs=28))}', "8", "Count in 2s: 2, 4, 6, ___", "Count", "last term"),
    ],
    prereq=[
        dict(q=f'Is the line vertical?{vis(vline_pic())}{choices(["Yes", "No"])}', a="Yes", slide="Is the line vertical?"),
        dict(q=f'Do both halves match?{vis(pic(ISO, 100, "green", vline=1, write=False))}{choices(["Yes", "No"])}', a="Yes", slide="Fold on the line. Do both halves match?"),
        dict(q=f'How many squares from the line to the dot?{vis(paper(6, 4, 28, vline=3, start=(6, 2), write=False))}{fr(BOX)}', a="3",
             slide="How many squares from the line to the dot?"),
    ],
    intro=dict(
        vocab=[("line of symmetry", "the mirror line: both halves match"), ("vertex", "a corner of a shape"), ("reflection", "the mirror picture on the other side")],
        svg=paper(6, 6, 34, draw=[dict(p=[(3, 1), (1, 5), (3, 5)], fill="blue"), dict(p=[(3, 1), (5, 5), (3, 5)], fill="blue", dash=True)], vline=3, write=False),
        rule="Count the squares from the line to each vertex. Count the same on the other side. Mark the vertices. Then join them.",
        stem="The vertex is ___ squares from the line, so I count ___ squares on the other side.",
    ),
    ido=[
        dict(prompt="Complete the rectangle. Count the squares from the line.", wide=True, svg=half([(1, 1), (3, 1), (3, 5), (1, 5)]), work="",
             a="a rectangle 4 squares wide: the right side 2 squares from the line",
             notes="Point to a vertex: “2 squares from the line.” Count 2 squares on the other side. Mark it. Do the same for the bottom vertex. Join with a ruler. Check with a mirror."),
        dict(prompt="Complete the triangle. Mark the vertex. Then join.", wide=True, svg=half([(3, 1), (1, 5), (3, 5)]), work="",
             a="a triangle: the new vertex is 2 squares right of the line, on the bottom row; join it to the top vertex",
             notes="Eman's way: plot the vertex first: 2 squares from the line on the bottom row. Then join it to the top. SAY: “The slanted side appears when we join.”"),
    ],
    wedo=[
        dict(prompt="Complete the shape. Count the squares.", wide=True, svg=half([(1, 1), (3, 1), (3, 5), (2, 5), (2, 3), (1, 3)], fill="green"), work="",
             a="the mirror on the right: vertices 1 and 2 squares right of the line; a T shape",
             notes="Partners: A counts the squares to each vertex, B marks the vertex on the other side. Join with a ruler."),
        dict(prompt="Ebtisam completed the shape. Is Ebtisam right?", wide=True,
             svg=full([(3, 1), (1, 5), (3, 5)], [(5, 1), (3, 5), (5, 5)], fill="pink"), work=choices(["Yes", "No"]),
             a="No. Ebtisam drew the same half again (a copy), not a reflection.",
             notes="ASK: “Do both halves match when we fold?” No: Ebtisam copied the half. The reflection leans the other way."),
        dict(prompt="Circle the shapes that have a line of symmetry.", wide=True, svg=SYM5(), work="", a="B, C and E (rectangle, house, hexagon)",
             notes="Fold each in your mind. The right triangle and the parallelogram do not match when folded."),
        dict(prompt="Draw a line of symmetry on each shape.", wide=True, svg=DRAW_LINE(("circle", "blue"), (TRAP, "pink"), (DIAMOND, "yellow")), work="",
             a="a vertical line down the middle of each shape",
             notes="ASK: “Where is the middle? Straight up and down.” Draw with a ruler. Fold to check."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the rectangle.", svg=half([(1, 1), (3, 1), (3, 3), (1, 3)], fill="yellow"), work="", a="a rectangle 4 squares wide and 2 squares tall"),
        dict(stars=1, prompt="Complete the triangle.", svg=half([(3, 1), (2, 5), (3, 5)], fill="pink"), work="", a="a tall triangle: new vertex 1 square right of the line"),
        dict(stars=1, prompt="Complete the shape.", svg=half([(3, 1), (2, 1), (1, 5), (3, 5)], fill="green"), work="", a="a trapezoid: vertices 1 and 2 squares right"),
        dict(stars=2, wide=True, prompt="Draw a line of symmetry on each shape.", svg=DRAW_LINE((RECT, "blue"), (HEX, "green"), (KITE, "orange"), (ISO, "purple")), work="",
             a="a vertical line down the middle of each shape"),
        dict(stars=2, wide=True, prompt="Circle the shapes that have a line of symmetry.", svg=pics([(SQUARE, "blue"), (PARA, "green"), (PENT, "yellow"), (LONG_TRI, "pink"), ("circle", "orange")], size=100, per=5, box="side"),
             work="", a="A, C and E (square, pentagon, circle)"),
        dict(stars=2, prompt="Complete the shape.", svg=half([(1, 1), (3, 1), (3, 5), (1, 5), (1, 4), (2, 4), (2, 2), (1, 2)], fill="purple"), work="",
             a="the mirror on the right: an I shape"),
        dict(stars=3, prompt="Complete the arrow.", svg=half([(3, 0.5), (1, 2.5), (2, 2.5), (2, 5.5), (3, 5.5)], fill="orange"), work="",
             a="an arrow: vertices 2 and 1 squares right of the line"),
        dict(stars=3, prompt="True or false? A vertex 2 squares from the line goes 2 squares from the line on the other side.", work=TF,
             a="True: both halves are the same distance from the line"),
    ],
    exit=[
        dict(prompt="Complete the shape.", svg=half([(3, 1), (1, 3), (1, 5), (3, 5)], fill="blue"), work="", a="a house shape: vertices 2 squares right"),
        dict(prompt="Draw a line of symmetry on each shape.", svg=DRAW_LINE((TRAP, "green"), (RECT, "yellow")), work="", a="a vertical line down the middle of each"),
    ],
)

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 3 · Step 6 · Use lines of symmetry to complete shapes"
L["guide_url"] = "https://drive.google.com/file/d/1f0U7BSc9eF8bXzmJGe-fFZVjyQCB0s23/view"
L["guide"] = guide(
    one="To complete a shape across a vertical line of symmetry, count each vertex's squares from the line and count the same on the other side: “The vertex is ___ squares from the line, so I count ___ squares on the other side.”",
    dnm="the second half is a reflection, not a copy. Plot each vertex first, then join with a ruler; a slanted edge appears by itself.",
    model="Squared grid with a red dashed mirror line; a small mirror stood on the line to check.",
    avoid="Joining before plotting the vertices. Horizontal and diagonal lines of symmetry (vertical only).",
    strands=["add facts", "shape", "subtract 10s", "count in 2s"],
    checks=["Is the line vertical?", "Do both halves match?", "Count squares from the line to a dot."],
    gate="if spotting a vertical line of symmetry (Step 5) is not secure, do the instructional assistant pre-teach fold recap first.",
    vocab=[("line of symmetry", "the mirror line"), ("vertex", "a corner"), ("reflection", "the mirror picture on the other side")],
    words=["“How many squares is this vertex from the line?”", "“Count the same number on the other side.”",
           "“Plot the vertices first. Then join them.”", "“Check with the mirror: do both halves match?”"],
    routine="Point to a vertex, count squares to the line, count the same on the other side, mark it, join, check with a mirror.",
    route=["Complete a rectangle: count squares each side.", "Eman: plot the vertex, then join: a slanted side.", "Check with a mirror."],
    ido_watch=["<b>Miscounts</b>: “Touch each square. Start at the line.”", "<b>Copies the half</b> (Ebtisam): “Fold it. Does it match?”"],
    talk="Partner A counts squares to a vertex, partner B marks the vertex on the other side. Swap for the next vertex.",
    wedo_watch=["<b>Lines that do not meet the mirror line</b>: “The shape must touch the line.”", "<b>Circles the parallelogram</b>: “Fold it in your mind. Do the slants match?”"],
    stuck="Stand a mirror on the line. Look in it, then draw what you see.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers and small mirrors on the tables.",
    skip="Protect: count squares, mark vertices, join. Leave the arrow and the true or false for later.",
    exits=["Completes a shape across the line. Shows: counts squares to each vertex.", "Draws a line of symmetry on 2 shapes. Shows: finds the middle, vertical."],
    show="Show two completed triangles, one copied and one reflected. “Which is symmetrical? How do you know?”",
    stems="“The vertex is ___ squares from the line.” · “I count ___ squares on the other side.” · “One side is a reflection of the other.”",
    support="Squared paper, rulers, small mirrors, pattern blocks.")
L["warm_guide"] = warm_guide(["add facts", "shape", "subtract 10s", "count in 2s"],
                             "Read the boxes aloud. Have cubes and paper shapes on the table.")
L["learn_guide"] = gd(intro="In this lesson we will use a line of symmetry to complete a shape.",
    point="Each point on one side has a partner the same distance from the line on the other side, so counting squares finds every vertex.",
    ell="Pre-teach 3 words: line of symmetry, vertex, reflection. Stand a mirror on the line: “reflection”. Point to a corner: “vertex”.",
    student="“The vertex is ___ squares from the line, so I count ___ squares on the other side.” Choral, partner, alone.",
    tier2="Use a real mirror on the line first, then count squares.",
    watch="Students who draw a copy. Response: “Fold it. Does it land on top?”")

SQ = "Count squares from the line to each vertex"
finish(L, {
    "prereq": [
        N("In this problem we say if the line is vertical.", "Vertical means straight up and down, like a door edge.", ["Look at the line.", "Up and down? Yes.", "Circle Yes."],
          "Gesture: arm straight up and down for “vertical”.", "Hold a pencil up and down.", "Circling No. Response: “Is it up and down?”", tools=[GT()],
          stuck="Gate: if vertical is not secure, do the fold recap first."),
        N("In this problem we check if both halves match.", "Fold on the line: the halves land on top of each other, so the triangle is symmetrical.", ["Fold on the line.", "Do the halves match? Yes.", "Circle Yes."],
          "Frame: “Both halves match.”", "Fold a paper triangle.", "Circling No. Response: “Fold it and look.”", tools=[GT()]),
        N("In this problem we count squares from the line.", "Count the squares from the line to the dot: 3. We use this to find each vertex.", ["Start at the line.", "Touch and count: 1, 2, 3.", "Write 3."],
          "Frame: “The dot is ___ squares from the line.”", "Touch each square with a finger.", "Counting the lines (4). Response: “Count squares, not lines.”", tools=[GT()]),
    ],
    "ido": [
        N("In this problem we complete a rectangle.", "Each vertex is 2 squares from the line, so each new vertex is 2 squares on the other side.",
          [SQ + ": 2.", "Count 2 on the other side. Mark it.", "Do the other vertex.", "Join with a ruler."], "Frame: “The vertex is 2 squares from the line.”",
          "Stand a mirror on the line first.", "Drawing it 3 squares wide. Response: “Count again from the line.”", tools=[GT()],
          say="“Count the same number on the other side.”", student="“I count 2 squares on the other side.”"),
        N("In this problem we complete a triangle.", "Plot the vertex first (2 squares from the line), then join: the slanted side appears.",
          [SQ + ": 2.", "Mark the new vertex 2 squares right.", "Join it to the top vertex."], "Frame: “I plot the vertex first.”",
          "Mirror on the line.", "Drawing the slant first, guessing. Response: “Mark the vertex. Then join.”", tools=[GT()]),
    ],
    "wedo": [
        N("In this problem we complete an L shape.", "Every vertex has a partner the same number of squares from the line.", ["Count to each vertex.", "Mark each on the other side.", "Join in order."],
          "Partners say the stem.", "Mirror on the line.", "Missing a vertex. Response: “Count the vertices on each side.”", tools=[GT()]),
        N("In this problem we check Ebtisam's shape.", "Ebtisam copied the half; a reflection leans the other way. The halves do not match when folded.", ["Fold on the line.", "Do the halves match? No.", "Circle No."],
          "Frame: “Ebtisam is not right because ___.”", "Mirror on the line.", "Agreeing with Ebtisam. Response: “Fold it. Does it land on top?”", tools=[GT()]),
        N("In this problem we circle the shapes that have a line of symmetry.", "A shape has a line of symmetry when it folds onto itself: the rectangle, house and hexagon do.",
          ["Fold each in your mind.", "Do the halves match?", "Circle B, C, E."], "Frame: “___ has a line of symmetry.”", "Cut-out shapes to fold.",
          "Circling the parallelogram. Response: “Fold it. Do the slants match?”", tools=[{"k": "shapes2d", "shapes": ["right triangle", "rectangle", "pentagon", "parallelogram", "hexagon"], "show": ["symmetry"]}]),
        N("In this problem we draw a line of symmetry on each shape.", "The line goes straight down the middle, so both halves match.", ["Find the middle.", "Draw a vertical line with a ruler.", "Fold to check."],
          "Frame: “The line is in the middle.”", "Fold paper shapes.", "A line off the middle. Response: “Are both sides the same?”", tools=[GT()]),
    ],
    "youdo": [
        N("In this problem we complete a rectangle.", "Each vertex is 2 squares from the line: mark 2 squares on the other side.", ["1. " + SQ + ".", "2. Mark each new vertex.", "3. Join with a ruler."],
          "Frame: “The vertex is ___ squares from the line.”", "Mirror.", "Miscounting. Response: “Touch each square.”", tell="“Start counting at the line.”", tools=[GT()]),
        N("In this problem we complete a triangle.", "The bottom vertex is 1 square from the line: mark 1 square on the other side, then join to the top.",
          ["1. Count: 1 square.", "2. Mark the vertex.", "3. Join to the top."], "Frame: “I count 1 square.”", "Mirror.", "Copying the half. Response: “Reflect, do not copy.”",
          tell="“Mark the vertex first.”", tools=[GT()]),
        N("In this problem we complete a trapezoid.", "The top vertex is 1 square from the line, the bottom vertex 2 squares.", ["1. Top: 1 square.", "2. Bottom: 2 squares.", "3. Join."],
          "Frame: “The vertex is ___ squares from the line.”", "Mirror.", "Using the same count for both. Response: “Count each vertex.”", tell="“Each vertex has its own count.”", tools=[GT()]),
        N("In this problem we draw a line of symmetry on 4 shapes.", "A vertical line down the middle splits each shape into matching halves.", ["1. Find the middle.", "2. Draw straight up and down.", "3. Check: do the halves match?"],
          "Frame: “Both sides are the same.”", "Fold paper copies.", "A line not in the middle. Response: “Are both sides the same?”", tell="“Use a ruler.”", tools=[GT()],
          reveals="Draws lines of symmetry (assessment format)."),
        N("In this problem we circle the shapes that have a line of symmetry.", "Square, pentagon and circle fold onto themselves; the parallelogram and right triangle do not.",
          ["1. Fold each in your mind.", "2. Do the halves match?", "3. Circle A, C, E."], "Frame: “___ has a line of symmetry.”", "Cut-out shapes.",
          "Circling the parallelogram. Response: “Fold it. Do the slants match?”", tell="“More than one is right.”", tools=[{"k": "shapes2d", "shapes": ["square", "parallelogram", "pentagon", "right triangle", "circle"], "show": ["symmetry"]}], reveals="Identifies symmetric shapes (assessment format)."),
        N("In this problem we complete an I shape.", "Count to every vertex, including the inside corners.", ["1. Count to each vertex.", "2. Mark each on the other side.", "3. Join in order."],
          "Frame: “I count ___ squares.”", "Mirror.", "Missing the inside corners. Response: “Count all the vertices.”", tell="“Count every corner.”", tools=[GT()]),
        N("In this problem we complete an arrow.", "The arrow tip is on the line; the other vertices are 2 and 1 squares from the line.", ["1. Count to each vertex.", "2. Mark each on the other side.", "3. Join."],
          "Frame: “The vertex is ___ squares from the line.”", "Mirror.", "Drawing the arrow tip away from the line. Response: “The tip is on the line.”",
          tell="“Plot first, then join.”", tools=[GT()], reveals="Completes a shape with slanted edges."),
        N("In this problem we decide true or false about distance from the line.", "A reflection keeps each vertex the same distance from the line. True.", ["1. Think of the mirror.", "2. Same distance on both sides.", "3. Circle True."],
          "Frame: “It is true because ___.”", "Mirror and squared paper.", "Circling False. Response: “Look in the mirror. Is it the same distance?”",
          tell="“Think about the mirror.”", tools=[GT()], reveals="Explains the rule."),
    ],
    "exit": [
        N("In this problem we complete a house shape.", "The roof vertex and the bottom vertex are 2 squares from the line.", ["Count to each vertex.", "Mark them. Join."],
          "Read the prompt aloud once.", "No help: this is the check.", "Copying the half. Note it.", tools=[GT()], reveals="Completes a symmetric shape."),
        N("In this problem we draw a line of symmetry on 2 shapes.", "A vertical line down the middle of each.", ["Find the middle.", "Draw with a ruler."], "Frame: “The line is in the middle.”",
          "Ruler allowed.", "A line off the middle. Note it.", tools=[GT()], reveals="Draws lines of symmetry."),
    ],
})


# ---------- 26 Nov additions (qw2 part05): support cards, warm4_guides, tools pre-loaded ----------
from lessons import _gd as _gd26


def _s(c, v, say, tools, ideas=None):
    d = dict(concrete=c, visual=v, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add(sec, sups):
    assert len(sups) == len(L[sec]), (sec, len(sups), len(L[sec]))
    for p, s in zip(L[sec], sups): p["guide"] = p.get("guide", "") + _gd26(support=s)


GEO = {"k": "geoboard"}


def _comp(name, counts, extra=None):
    return _s([f"Make the half {name} on a geoboard with a band, a ruler on the line as the mirror.", "Stand a small mirror on the line and look in it.",
               f"Stretch a second band to match what you see: each peg {counts} from the line."],
              ["On squared paper, put a finger on a vertex. Count squares to the red line.", "Count the same squares on the other side. Mark a dot.", "Mark every vertex, then join the dots with a ruler."],
              "“Each vertex has a partner the same number of squares from the line. That is why the halves match.”", [GT(), GEO] + (extra or []),
              "Fold the paper on the line and hold it to the window to check.")


def _which(names):
    return _s(["Cut out the shapes on paper.", "Fold each one in half, up and down.", "Do the halves land on top? Then it has a line of symmetry."], ["Draw a dashed line down the middle of each shape.", "Do both sides look the same?"],
              "“A line of symmetry folds a shape onto itself.”", [{"k": "shapes2d", "shapes": names, "show": ["symmetry"]}, {"k": "patternblocks"}])


def _draw(names):
    return _s(["Fold a paper copy of each shape so the halves match.", "Open it: the fold is the line of symmetry.", "Draw on the fold with a ruler."], ["Find the middle of the top and the bottom. Join them with a ruler."],
              "“The line goes where the fold makes both halves match.”", [{"k": "shapes2d", "shapes": names, "show": ["symmetry"]}])


_add("prereq", [
    _s(["Hold a pencil straight up and down, like the edge of the door.", "Lay it on the picture: same way? Yes."], ["Draw a vertical line and a flat line. Point to the up and down one."], "“Vertical means straight up and down.”", [GT()]),
    _s(["Fold a paper triangle on the line.", "The halves land on top of each other."], ["Look in a mirror on the line: you see the whole triangle."], "“Both halves match, so the line is a line of symmetry.”", [{"k": "shapes2d", "shape": "isosceles triangle", "show": ["symmetry"]}]),
    _s(["Put a cube on each square from the line to the dot.", "Count the cubes: 3."], ["Touch each square from the line and count: 1, 2, 3."], "“We count squares, not lines.”", [GT()]),
])
_add("ido", [_comp("rectangle", "2 squares"), _comp("triangle", "2 squares")])
_add("wedo", [_comp("L shape", "1 or 2 squares"),
              _s(["Make Ebtisam's 2 halves with pattern blocks.", "Stand a mirror on the line: the reflection leans the other way.", "Ebtisam copied the half: No."], ["Fold the picture on the line: the halves do not match."], "“A reflection is a mirror picture, not a copy.”", [GT(), {"k": "patternblocks"}]),
              _which(["right triangle", "rectangle", "pentagon", "parallelogram", "hexagon"]), _draw(["circle", "trapezoid", "rhombus"])])
_add("youdo", [_comp("rectangle", "2 squares"), _comp("triangle", "1 square"), _comp("trapezoid", "1 and 2 squares"), _draw(["rectangle", "hexagon", "kite", "isosceles triangle"]),
               _which(["square", "parallelogram", "pentagon", "right triangle", "circle"]), _comp("I shape", "1 or 2 squares"), _comp("arrow", "2 and 1 squares"),
               _s(["Put a dot 2 squares from the line.", "Stand a mirror on the line: the mirror dot is 2 squares away too."], ["Draw the dot and its partner. Count both: 2 and 2."], "“A mirror keeps the same distance on both sides. True.”", [GT()])])
_add("exit", [_comp("house shape", "2 squares"), _draw(["trapezoid", "rectangle"])])

L["warm4_guides"] = [
    _gd26(intro="In this box we add 7 and 6.", steps=["7 needs 3 to make 10.", "6 is 3 and 3.", "10 + 3 = 13."], point="Make 10 first: 7 + 3 = 10, then 3 more is 13.",
          ell="Frame: “7 and 6 make ___.”", tier2="2 ten frames.", watch="Writing 12. Response: “6 is 3 and 3. 10 and 3?”",
          tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}],
          support=_s(["Put 7 counters on a ten frame.", "Add 6: 3 fill it, 3 go on the next frame.", "10 and 3: 13."], ["Draw a number line 6 to 14.", "Jump +3 to 10, then +3."], "“Fill the ten first.”",
                     [{"k": "tenframe", "count": 7}, {"k": "numberline", "from": 6, "to": 14, "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}])),
    _gd26(intro="In this box we count the sides.", steps=["Put a finger on one side.", "Count each side once: 6.", "Write 6."], point="A hexagon has 6 straight sides.",
          ell="Frame: “It has ___ sides.”", tier2="Check off each side as you count.", watch="Counting a side twice (7). Response: “Mark where you start.”",
          tools=[{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}],
          support=_s(["Take a hexagon pattern block.", "Run a finger along each side and count: 6."], ["Check off each side of the drawing as you count."], "“Each straight edge is a side. 6 sides.”", [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon"]}])),
    _gd26(intro="In this box we take 20 from 50.", steps=["50 is 5 tens. 20 is 2 tens.", "5 tens − 2 tens = 3 tens.", "Write 30."], point="We take away tens like ones: 5 − 2 = 3, so 5 tens − 2 tens = 3 tens.",
          ell="Frame: “5 tens − 2 tens = ___ tens.”", tier2="Ten rods.", watch="Writing 3. Response: “3 tens. What is that worth?”",
          tools=[{"k": "bundles", "tens": 5, "ones": 0}],
          support=_s(["Show 5 ten rods.", "Take away 2 rods.", "Count in tens: 10, 20, 30."], ["Draw a number line in tens. Jump back 10 two times from 50."], "“5 tens take away 2 tens is 3 tens: 30.”",
                     [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "jumps": [[50, 40, "−10"], [40, 30, "−10"]]}])),
    _gd26(intro="In this box we count in 2s.", steps=["Say 2, 4, 6.", "Add 2 more.", "Write 8."], point="Counting in 2s adds 2 each time.",
          ell="Frame: “After 6 comes ___.”", tier2="Counters in pairs.", watch="Writing 7. Response: “Jump 2, not 1.”",
          tools=[{"k": "numberline", "from": 0, "to": 10, "step": 2, "jumps": [[2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}],
          support=_s(["Put counters in pairs.", "Count the pairs in 2s: 2, 4, 6, 8."], ["Draw a number line 0 to 10. Jump 2 each time."], "“Each pair is 2 more.”", [{"k": "counters", "n": 8, "rows": 2}])),
]

for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Lines of symmetry are Grade 4 (4.G.A.3)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 6 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 sides', tool={'k': 'shapes2d', 'shape': 'hexagon', 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 − 20 with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the next number on your fingers or a card.', choices=[6, 8, 10], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 2, 'jumps': [[2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2']]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the line vertical?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: do both halves match?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'a rectangle ___ squares wide: the right side ... squares from the line.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'a rectangle 4 squares wide: the right side ___ squares from the line.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says it (or points while the adult says it): a rectangle 4 squares wide: the right side 2 squares from the ...', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='a triangle: the new vertex is ___ squares right of the line, on the bottom row; join it to the top...', correct_when='Says a triangle: the new vertex is 2 squares right of the line, on the bottom row; join it to the top vertex ...', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'the mirror on the right: vertices ___ and ... squares right of the line.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': 'the mirror on the right: vertices 1 and ___ squares right of the line.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 1 and 2 (or holds up the cards): the mirror on the right: vertices 1 and 2 squares right of the line; a ...', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Ebtisam right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Ebtisam drew the same half again (a copy), not a reflection.', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
        dict(mode='tap', card='word', prompt='Point to the shapes that have a line of symmetry.', choices=['A', 'B', 'C', 'D', 'E'], answers=['B', 'C', 'E'], correct_when='Points to B, C and E (rectangle, house, hexagon)', tool={'k': 'shapes2d', 'shapes': ['right triangle', 'rectangle', 'pentagon', 'parallelogram', 'hexagon'], 'show': ['symmetry']}),
        dict(mode='build', prompt='Use squares on the grid to show a line of symmetry on each shape.', correct_when='Builds it: a vertical line down the middle of each shape', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'a rectangle ___ squares wide and ... squares tall.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'a rectangle 4 squares wide and ___ squares tall.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says it (or points while the adult says it): a rectangle 4 squares wide and 2 squares tall', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): a tall triangle: new vertex 1 square right of the line', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'a trapezoid: vertices ___ and ... squares right.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': 'a trapezoid: vertices 1 and ___ squares right.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says it (or points while the adult says it): a trapezoid: vertices 1 and 2 squares right', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
        dict(mode='build', prompt='Use squares on the grid to show a line of symmetry on each shape.', correct_when='Builds it: a vertical line down the middle of each shape', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
        dict(mode='tap', card='word', prompt='Point to the shapes that have a line of symmetry.', choices=['A', 'B', 'C', 'D', 'E'], answers=['A', 'C', 'E'], correct_when='Points to A, C and E (square, pentagon, circle)', tool={'k': 'shapes2d', 'shapes': ['square', 'parallelogram', 'pentagon', 'right triangle', 'circle'], 'show': ['symmetry']}),
        dict(mode='say', prompt='Tell me the answer.', frame='It is ___.', correct_when='Says it (or points while the adult says it): the mirror on the right: an I shape', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'an arrow: vertices ___ and ... squares right of the line.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'an arrow: vertices 2 and ___ squares right of the line.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}], correct_when='Says it (or points while the adult says it): an arrow: vertices 2 and 1 squares right of the line', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True: both halves are the same distance from the line', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): a house shape: vertices 2 squares right', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
        dict(mode='build', prompt='Use squares on the grid to show a line of symmetry on each shape.', correct_when='Builds it: a vertical line down the middle of each', tool={'k': 'grid', 'cols': 6, 'rows': 6}),
    ],
})
