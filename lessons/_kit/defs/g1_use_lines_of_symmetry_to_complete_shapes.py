"""G1 · Use lines of symmetry to complete shapes. WRM Y2 Autumn Block 3 (Shape) Step 6.
Sources: the step's teaching slides (complete rectangles by counting squares, Eva plots the vertices then joins a
diagonal edge, Tiny's lines do not meet the mirror line, Teddy's side is 4 squares not 3) and worksheet (complete
shapes on grids, Kim's mistake, half a star, complete a picture), plus its Guide D teaching guide.
Only the vertical line of symmetry, on squared grids (defs/_g1_shapes.py paper()).
CCSS tests (G Q9, Q10, 4.G.A.3): circle the shapes that have a line of symmetry; draw a line of symmetry on each figure.
Other test formats: true or false, explain."""
import svg
from lessons import BOX, choices
from defs._yb04 import finish, N, guide, warm_guide, gd, W, fr, big, vis
from defs._yb15 import track, poly
from defs._g1_shapes import (pic, pics, paper, RED, INK, SQUARE, PENT, HEX, RECT, HOUSE, RIGHT_TRI, ISO, DIAMOND, TRAP, PARA, KITE)

TF = choices(["True", "False"])
GT = lambda: {"k": "grid"}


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
SYM5 = lambda: pics([(RIGHT_TRI, "pink"), (RECT, "yellow"), (HOUSE, "green"), (PARA, "blue"), (HEX, "purple")], size=100, per=5, box="side")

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
        W(big("56 − 20 ="), "36", "56 − 20 = ___", "Subtract 10s", "last month", calc=True),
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
             notes="Eva's way: plot the vertex first: 2 squares from the line on the bottom row. Then join it to the top. SAY: “The slanted side appears when we join.”"),
    ],
    wedo=[
        dict(prompt="Complete the shape. Count the squares.", wide=True, svg=half([(1, 1), (3, 1), (3, 5), (2, 5), (2, 3), (1, 3)], fill="green"), work="",
             a="the mirror: vertices at 4 and 5 squares; an upside-down L on each side",
             notes="Partners: A counts the squares to each vertex, B marks the vertex on the other side. Join with a ruler."),
        dict(prompt="Tiny completed the shape. Is Tiny right?", wide=True,
             svg=full([(3, 1), (1, 5), (3, 5)], [(5, 1), (3, 5), (5, 5)], fill="pink"), work=choices(["Yes", "No"]),
             a="No. Tiny drew the same half again (a copy), not a reflection.",
             notes="ASK: “Do both halves match when we fold?” No: Tiny copied the half. The reflection leans the other way."),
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
        dict(stars=2, wide=True, prompt="Circle the shapes that have a line of symmetry.", svg=pics([(SQUARE, "blue"), (PARA, "green"), (PENT, "yellow"), (RIGHT_TRI, "pink"), ("circle", "orange")], size=100, per=5, box="side"),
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
    gate="if spotting a vertical line of symmetry (Step 5) is not secure, do the TA pre-teach fold recap first.",
    vocab=[("line of symmetry", "the mirror line"), ("vertex", "a corner"), ("reflection", "the mirror picture on the other side")],
    words=["“How many squares is this vertex from the line?”", "“Count the same number on the other side.”",
           "“Plot the vertices first. Then join them.”", "“Check with the mirror: do both halves match?”"],
    routine="Point to a vertex, count squares to the line, count the same on the other side, mark it, join, check with a mirror.",
    route=["Complete a rectangle: count squares each side.", "Eva: plot the vertex, then join: a slanted side.", "Check with a mirror."],
    ido_watch=["<b>Miscounts</b>: “Touch each square. Start at the line.”", "<b>Copies the half</b> (Tiny): “Fold it. Does it match?”"],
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
        N("In this problem we check Tiny's shape.", "Tiny copied the half; a reflection leans the other way. The halves do not match when folded.", ["Fold on the line.", "Do the halves match? No.", "Circle No."],
          "Frame: “Tiny is not right because ___.”", "Mirror on the line.", "Agreeing with Tiny. Response: “Fold it. Does it land on top?”", tools=[GT()]),
        N("In this problem we circle the shapes that have a line of symmetry.", "A shape has a line of symmetry when it folds onto itself: the rectangle, house and hexagon do.",
          ["Fold each in your mind.", "Do the halves match?", "Circle B, C, E."], "Frame: “___ has a line of symmetry.”", "Cut-out shapes to fold.",
          "Circling the parallelogram. Response: “Fold it. Do the slants match?”", tools=[{"k": "patternblocks"}]),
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
          reveals="Draws lines of symmetry (test format)."),
        N("In this problem we circle the shapes that have a line of symmetry.", "Square, pentagon and circle fold onto themselves; the parallelogram and right triangle do not.",
          ["1. Fold each in your mind.", "2. Do the halves match?", "3. Circle A, C, E."], "Frame: “___ has a line of symmetry.”", "Cut-out shapes.",
          "Circling the parallelogram. Response: “Fold it. Do the slants match?”", tell="“More than one is right.”", tools=[{"k": "patternblocks"}], reveals="Identifies symmetric shapes (test format)."),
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
