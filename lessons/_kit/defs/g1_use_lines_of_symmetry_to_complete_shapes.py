"""G1 · Use lines of symmetry to complete shapes (W15).
Sources: WRM Y2 Autumn Block 3 Step 6 teaching slides, worksheet, answers, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Slides → I Do / We Do (complete a rectangle by counting squares, Eva's
sloped sides, is it complete, Tiny's copy, Teddy's 4 squares, Jack's shaded squares), worksheet → You Do (complete
rectangles, shade squares, triangle, trapezium, Kim's mistake, diamond, a house picture), Guide D exit ticket → Exit
(complete a rectangle; a shape with 3 squares on one side and 4 on the other is not symmetrical).
Still only the vertical line of symmetry, on squared paper: half shapes are drawn by defs/_g1_shapes.paper with the red
dashed line; shaded-square shapes by defs/_b011.cells. Answers give each reflected vertex by counting squares."""
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._cc_b1 import big, vis
from defs._cc_b5 import guide, P, finish5, warm_note
from defs._wk14g1 import frame, AR, learn5, mh
from defs._g1_shapes import paper, pic, TRAP
from defs._b011 import cells

GAP = '<span style="display:inline-block;min-width:30mm;border-bottom:1.5px solid #222"></span>'
REFL = "Arabic: reflection انعكاس (in'ikas)."      # not in the word bank yet (flagged for Tim)
S2 = lambda *n, **kw: dict({"k": "shapes2d", "shapes": list(n)}, **kw)


def half(pts, cols=8, rows=6, line=4, fill="blue", cell=30, extra=(), minh=46):
    """half a shape on squared paper, its straight side on the red line (x = line): students draw the other half."""
    return paper(cols, rows, cell, draw=[dict(p=pts, fill=fill)] + list(extra), vline=line, minh=minh)


def SYM(cells_, cols=10, rows=6):
    """the mirror and symmetry tool with the problem's own shaded squares."""
    return {"k": "symmetry", "cols": cols, "rows": rows, "cells": [list(c) for c in cells_]}


def strip():
    """5 by 3 squares: the red line on the left, a green dot in the middle row, 3 squares from the line."""
    import svg
    c, m = 40, 10
    b = "".join(f'<rect x="{m+i*c}" y="{m+j*c}" width="{c}" height="{c}" fill="none" stroke="#8d99a6" stroke-width="1.6"/>'
                for i in range(5) for j in range(3))
    b += f'<circle cx="{m+2.5*c}" cy="{m+1.5*c}" r="11" fill="#2a9d3a" stroke="#222" stroke-width="2"/>'
    b += f'<line x1="{m}" y1="2" x2="{m}" y2="{2*m+3*c-2}" stroke="#d62828" stroke-width="5" stroke-dasharray="9 6"/>'
    return svg._svg(5 * c + 2 * m, 3 * c + 2 * m, b)


GRID = lambda c=8, r=6: {"k": "grid", "cols": c, "rows": r}

L = dict(
    id="G1_Use_lines_of_symmetry_to_complete_shapes", warm_h=30, check_h=46,
    tools=["symmetry", "grid", "shapes2d", "timer"],
    grade="Grade 1",
    title="Use lines of symmetry to complete shapes",
    ican="I can use a line of symmetry to complete a shape.",
    ccss="1.G.A.1, 4.G.A.3",
    wrm="WRM Year 2 · Autumn Block 3 · Step 6",
    student_intro="In this lesson we will complete shapes with a line of symmetry. We count the squares from the line. Then we count the same on the other side.",
    warm4=[
        dict(q='<p class="big">9 + 4 =</p>', a="13", slide="9 + 4 = ___", strand="Add facts", when="fluency", calc=True),
        dict(q=f'What is 10 more than 46?{big("{B}")}', a="56", slide="What is 10 more than 46?", strand="10 more, 10 less", when="last month"),
        dict(q=f'Circle the <b>smaller</b> number.{choices([62, 26])}', a="26", slide="Circle the smaller number: 62 or 26.", strand="Compare", when="last term"),
        dict(q='<p class="big">67 − 34 =</p>', a="33", slide="67 − 34 = ___", strand="Subtract", when="last month", calc=True),
    ],
    prereq=[
        dict(q=f'Is the red line a line of symmetry?{vis(pic(TRAP, 110, "yellow", vline=1.3, write=False))}{choices(["Yes", "No"])}', a="Yes",
             slide="Is the red line a line of symmetry?"),
        dict(q=f'Count the squares from the line to the dot.{vis(strip())}{choices([2, 3, 5])}', a="3",
             slide="How many squares from the line to the dot?"),
        dict(q=f'How many vertices?{vis(pic([(0, 0), (2, 0), (2, 1.4), (0, 1.4)], 110, "green", write=False))}{choices([2, 4, 6])}', a="4",
             slide="How many vertices does a rectangle have?"),
    ],
    intro=dict(
        vocab=[("line of symmetry", "the line where both halves match"), ("vertex", "a corner of a shape"), ("reflection", "the mirror image on the other side")],
        svg=paper(8, 5, 34, draw=[dict(p=[(1, 1), (4, 1), (4, 4), (1, 4)], fill="blue"), dict(p=[(4, 1), (7, 1), (7, 4), (4, 4)], fill="none", dash=True)], vline=4, write=False),
        rule="Count the squares from the line to each vertex. Count the same number on the other side. Then join the vertices.",
        stem="The vertex is ___ squares from the line. I count ___ squares on the other side.",
    ),
    ido=[
        dict(prompt="Complete the rectangle.", svg=half([(2, 1), (4, 1), (4, 5), (2, 5)]),
             work=frame(f'{BOX} squares'), a="2 squares. Draw the vertices 2 squares right of the line, at the top and bottom: a rectangle 4 squares wide."),
        dict(prompt="Eva says she cannot draw a sloped side. Complete the shape.", svg=half([(4, 1), (1, 1), (2, 4), (4, 4)], cols=8, rows=5, fill="pink"),
             work=frame(f'top: {BOX} squares'), a="3. Eva is wrong. Top vertex: 3 squares right. Bottom vertex: 2 squares right. Join them: the sloped side appears."),
    ],
    wedo=[
        dict(prompt="Has the shape been completed correctly?", svg=paper(8, 5, 30, draw=[dict(p=[(2, 1), (6, 1), (6, 4), (2, 4)], fill="green")], vline=4, minh=40, write=False),
             work=yes_no(), a="Yes. Both sides are 2 squares from the line."),
        dict(prompt="Tiny completed this triangle. Is Tiny right?",
             svg=paper(8, 6, 30, draw=[dict(p=[(4, 1), (2, 5), (4, 5)], fill="green"), dict(p=[(6, 1), (4, 5), (6, 5)], fill="yellow")], vline=4, minh=44, write=False),
             work=yes_no(), a="No. Tiny copied the half. The reflection goes from the top vertex down to 2 squares right of the line."),
        dict(prompt="Teddy completed this shape. Is it symmetrical?",
             svg=paper(10, 6, 28, draw=[dict(p=[(2, 1), (3, 1), (3, 4), (8, 4), (8, 1), (9, 1), (9, 5), (2, 5)], fill="blue")], vline=5, minh=44, write=False),
             work=yes_no(), a="No. The left side is 3 squares from the line. The right side is 4 squares."),
        dict(prompt="Jack says: “I need to shade 4 squares.” Shade the squares. Is Jack right?",
             svg=cells(10, 5, [(3, 1), (4, 1), (2, 2), (3, 2), (4, 2)], 5, minh=44), work=yes_no(),
             a="No. Jack needs to shade 5 squares: 2 in the top row and 3 in the next row, next to the line."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the rectangle.", svg=half([(3, 1), (4, 1), (4, 5), (3, 5)], fill="purple"),
             a="a rectangle 2 squares wide and 4 squares tall"),
        dict(stars=1, prompt="Complete the rectangle.", svg=half([(1, 2), (4, 2), (4, 4), (1, 4)], fill="yellow"),
             a="a rectangle 6 squares wide and 2 squares tall"),
        dict(stars=1, prompt="Shade the squares to complete the shape.", svg=cells(8, 5, [(3, 1), (3, 2), (2, 3), (3, 3)], 4, minh=44),
             a="shade 4 squares: 1 in row 1, 1 in row 2, 2 in row 3, next to the line (an upside-down T)"),
        dict(stars=2, prompt="Complete the triangle.", svg=half([(4, 1), (1, 5), (4, 5)], fill="green"),
             a="a vertex 3 squares right of the line at the bottom; join it to the top vertex"),
        dict(stars=2, prompt="Complete the shape.", svg=half([(4, 1), (3, 1), (2, 4), (4, 4)], cols=8, rows=5, fill="orange"),
             a="top vertex 1 square right, bottom vertex 2 squares right: a trapezium"),
        dict(stars=2, wide=True, prompt="Kim completed this triangle. What has Kim done wrong?",
             svg=paper(9, 4, 30, draw=[dict(p=[(4, 1), (1, 3), (8, 3)], fill="blue")], vline=4, minh=40, write=False),
             work=frame(f'Kim went {BOX} squares. It should be {BOX} squares.'), a="Kim went 4 squares to the right. It should be 3 squares."),
        dict(stars=3, prompt="Complete the shape.", svg=half([(4, 1), (2, 3), (4, 5)], cols=8, rows=6, fill="pink"),
             a="a vertex 2 squares right of the line, in the middle: the shape is a rhombus with 4 sides"),
        dict(stars=3, prompt="Complete the house.", svg=half([(5, 1), (2, 4), (2, 8), (5, 8)], cols=10, rows=9, line=5, cell=28, fill="orange",
                                                               extra=[dict(p=[(3, 5), (4, 5), (4, 6), (3, 6)], fill="blue")], minh=60),
             a="roof vertex 3 squares right at the bottom of the roof, wall down to the base; the window 1 to 2 squares right of the line"),
    ],
    exit=[
        dict(wide=True, prompt="Complete the rectangle.", svg=half([(3, 1), (6, 1), (6, 3), (3, 3)], cols=12, rows=4, line=6, cell=26, minh=None),
             a="a rectangle 6 squares wide and 2 squares tall"),
        dict(wide=True, prompt="Ali completed a shape. One side is 3 squares from the line. The other side is 4 squares. Is it symmetrical?",
             work=choices(["Yes", "No"]), a="No. The left side is 3 squares from the line. The right side is 4 squares."),
    ],
)

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 3 · Step 6 · Use lines of symmetry to complete shapes"
L["guide_url"] = "https://drive.google.com/file/d/1f0U7BSc9eF8bXzmJGe-fFZVjyQCB0s23/view"
L["guide"] = guide(
    one="We complete a shape across a vertical line of symmetry: count the squares from the line to each vertex, count the same on the other side, then join: “The vertex is ___ squares from the line. I count ___ squares on the other side.”",
    dnm="each vertex is the same number of squares from the line on both sides. The other half is a reflection, not a copy.",
    model="Squared paper with a red dashed line. Plot the vertices first by counting squares, then join them with a ruler.",
    avoid="Joining before plotting the vertices. Horizontal or diagonal lines of symmetry (still vertical only). Freehand lines.",
    strands=["add facts", "10 more, 10 less", "compare", "subtract"],
    checks=["Spot a vertical line of symmetry.", "Count squares from the line: 3.", "A rectangle has 4 vertices."],
    gate="if spotting a vertical line of symmetry (last week) is not secure, run the TA pre-teach first: fold paper shapes and check both halves match.",
    vocab=[("line of symmetry", "the line where both halves match"), ("vertex", "a corner of a shape"), ("reflection", "the mirror image on the other side")],
    words=["“How many squares is this vertex from the line?”", "“Count the same number on the other side.”",
           "“Plot the vertices first. Then join them.”", "“Check with a mirror: do both halves match?”"],
    routine="Count it, plot it, join it, check it.",
    route=["Recap: a symmetrical shape matches on both sides.", "Complete a rectangle: count squares each side.",
           "Plot each vertex by counting; only then join.", "Sloped sides (Eva), then check with a mirror."],
    ido_watch=["<b>Counts from the edge of the grid:</b> “Start at the line. Count to the vertex.”"],
    talk="A counts the squares to a vertex aloud. B plots the same number on the other side. Swap.",
    wedo_watch=["<b>Copies instead of reflecting (Tiny):</b> “It is a mirror image. Which way does it face?”",
                "<b>Miscounts (Teddy, 4 not 3):</b> “Start at the line. Count the squares again.”"],
    stuck="Plot the first vertex together. Then they count and plot the next one.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers and small mirrors on every table.",
    skip="Protect: count squares, plot vertices, join, check. Leave the sloped shapes and the house until rectangles are accurate.",
    exits=["A rectangle 6 squares wide. Shows: counts squares and reflects each vertex.", "No: 3 squares on the left, 4 on the right. Shows: spots a counting error."],
    show="Show Tiny's triangle. “What mistake did Tiny make? How do you know?”",
    stems="“The vertex is ___ squares from the line. I count ___ squares on the other side.” “It is symmetrical because both sides are the same.”",
    support="Squared paper, a ruler, a small mirror, the mirror and symmetry tool.",
)
L["warm_guide"] = warm_note(["add facts", "10 more, 10 less", "compare", "subtract"],
                            "Read every box aloud. Allow cubes for box 1, a 100 square for box 2, base 10 for box 3 and grid paper for box 4.")
L["learn_guide"] = _gd(
    intro="In this part we learn 3 words: line of symmetry, vertex, reflection.",
    point="Each vertex is the same number of squares from the line on both sides.",
    steps=["Say each word. Students repeat it.", "Point to the picture for each word.", "Read the rule together.",
           "Say the stem: choral, partner, alone."],
    say="“This vertex is 3 squares from the line. Count 3 on the other side.”", student="“The vertex is ___ squares from the line.”",
    ell="Say each word. Students repeat. Point to the picture. " + AR("line of symmetry", "vertex") + " " + REFL,
    tier2="Stand a small mirror on the red line. Students look, then count the squares.",
    watch="Drawing a copy that faces the same way. Response: “Is it a mirror image? Which way does it face?”")

finish5(L, {
    "prereq": [
        P("In this problem we check a line of symmetry.", "Both halves match, so it is a line of symmetry.", ["Look at the left half.", "Look at the right half.", "They match. Circle Yes."],
          "“Fold on the line. Do the halves match?”", "“Yes. Both sides are the same.”", "Gesture: fold your hands together. " + AR("line of symmetry", "symmetrical"),
          "Fold a paper trapezium on the line.", "Circling No. Response: “Fold it. Do the halves land on top?”",
          [S2("trapezium", show=["symmetry"])], stuck="Gate: if this is shaky, run the TA pre-teach fold recap first."),
        P("In this problem we count squares from the line.", "Start at the line. Count each square to the dot.", ["Put your finger on the line.", "Count each square: 1, 2, 3.", "Circle 3."],
          "“Start at the line. Count the squares.”", "“The dot is ___ squares from the line.”", "Count aloud together. " + AR("count", "line"),
          "Touch each square with a finger.", "Writing 5 (counting from the edge). Response: “Start at the red line.”",
          [GRID(7, 3)]),
        P("In this problem we count the vertices of a rectangle.", "A vertex is a corner. A rectangle has 4.", ["Touch each corner.", "Count: 1, 2, 3, 4.", "Circle 4."],
          "“Touch each vertex once.”", "“A rectangle has ___ vertices.”", "Point to each corner and say “vertex”. " + AR("vertex", "rectangle"),
          "Put a sticker on each corner.", "Writing 2. Response: “Count all the corners, top and bottom.”",
          [S2("rectangle", show=["vertices"])]),
    ],
    "ido": [
        P("In this problem we complete a rectangle.", "Count the squares to the vertex. Count the same on the other side.",
          ["Count from the line to the top vertex: 2.", "Count 2 squares on the other side. Plot it.", "Do the same at the bottom.", "Join the vertices with a ruler."],
          "“How many squares is this vertex from the line?”", "“The vertex is 2 squares from the line. I count 2 on the other side.”",
          "Count aloud, finger on each square. " + AR("vertex", "rectangle", "line of symmetry"),
          "Stand a mirror on the line first.", "Counting from the edge of the grid. Response: “Start at the line.”",
          [SYM([(2, 1), (3, 1), (2, 2), (3, 2), (2, 3), (3, 3), (2, 4), (3, 4)], 8, 6), GRID()]),
        P("In this problem we complete a shape with a sloped side.", "Plot the vertices first. The sloped side joins them.",
          ["Top vertex: 3 squares from the line.", "Plot it 3 squares on the other side.", "Bottom vertex: 2 squares. Plot 2.", "Join the vertices."],
          "“Do we copy the slope, or plot the vertices?”", "“The top vertex is 3 squares from the line.”",
          "Frame: “Eva is wrong because ___.” " + AR("vertex", "line"),
          "Use dot stickers for the vertices first.", "Drawing the slope leaning the same way. Response: “Plot the vertices. Then join.”",
          [GRID(8, 5), S2("trapezium", show=["symmetry"])]),
    ],
    "wedo": [
        P("In this problem we check a finished rectangle.", "Both sides are 2 squares from the line.", ["Count the squares on the left: 2.", "Count the squares on the right: 2.", "The same. Circle Yes."],
          "“Count both sides. Are they the same?”", "“Yes. Both sides are 2 squares from the line.”", "Partners: A counts left, B counts right. " + AR("symmetrical", "count"),
          "Stand a mirror on the line.", "Circling No (the shape looks big). Response: “Count the squares on each side.”",
          [SYM([(2, 1), (3, 1), (2, 2), (3, 2), (2, 3), (3, 3)], 8, 5)]),
        P("In this problem we check Tiny's triangle.", "A reflection faces the other way. A copy does not.",
          ["Look at the green half: it slopes left.", "Tiny's yellow half also slopes left.", "It is a copy. Circle No."],
          "“Which way should it face?”", "“Tiny is wrong. Tiny made a copy, not a reflection.”", "Gesture: mirror your hands. " + REFL,
          "Put a mirror on the line. Compare.", "Circling Yes. Response: “Hold the mirror. Does it match the yellow?”",
          [GRID(8, 6), S2("triangle", show=["symmetry"])]),
        P("In this problem we check Teddy's shape.", "Each side must be the same number of squares from the line.",
          ["Count from the line to the left side: 3.", "Count from the line to the right side: 4.", "3 is not 4. Circle No."],
          "“Count both sides. Are they the same?”", "“It is not symmetrical. One side is 3 squares, one side is 4.”",
          "Frame on the board. " + AR("symmetrical", "count"),
          "Touch each square while counting.", "Circling Yes (it looks like a U). Response: “Count the squares on each side.”",
          [GRID(10, 6)]),
        P("In this problem we shade squares to complete a shape.", "Each shaded square has a partner the same distance from the line.",
          ["Row 1: 2 squares, next to the line.", "Shade 2 on the other side.", "Row 2: 3 squares. Shade 3.", "Count: 5 squares, not 4. Circle No."],
          "“How many squares in each row?”", "“Jack is wrong. Jack needs ___ squares.”", "Count each row aloud. " + AR("count", "half"),
          "Use the mirror and symmetry tool. Do one row at a time.", "Shading only 4. Response: “Count row 2 again: 3 squares.”",
          [SYM([(3, 1), (4, 1), (2, 2), (3, 2), (4, 2)], 10, 5)]),
    ],
    "youdo": [
        P("In this problem we complete a thin rectangle.", "★ The vertex is 1 square from the line.", ["Count: the vertex is 1 square from the line.", "Plot 1 square on the other side, top and bottom.", "Join with a ruler."],
          "“How many squares from the line?”", "“The vertex is 1 square from the line.”", "Count aloud. " + AR("rectangle", "vertex"),
          "Use the mirror and symmetry tool first.", "Drawing it 2 squares wide on the right. Response: “Count the left side again: 1.”",
          [SYM([(3, 1), (3, 2), (3, 3), (3, 4)], 8, 6)], tell="“Start counting at the red line.”"),
        P("In this problem we complete a long rectangle.", "★ The vertex is 3 squares from the line.", ["Count: the vertex is 3 squares from the line.", "Plot 3 squares on the other side.", "Do the top and the bottom. Join."],
          "“Count the squares to the vertex.”", "“I count 3 squares on the other side.”", "Count aloud. " + AR("rectangle", "count"),
          "Touch each square with a finger.", "Plotting 2. Response: “Count again from the line: 1, 2, 3.”",
          [SYM([(1, 2), (2, 2), (3, 2), (1, 3), (2, 3), (3, 3)], 8, 6)], tell="“Count the squares at the top and at the bottom.”"),
        P("In this problem we shade squares to complete the shape.", "★ Shade each square's partner, row by row.", ["Row 1: 1 square next to the line. Shade 1.", "Row 2: 1 square. Shade 1.", "Row 3: 2 squares. Shade 2."],
          "“How many in this row? Shade the same.”", "“Row 3 has ___ squares.”", "Point to each row. " + AR("count", "symmetrical"),
          "Use the mirror and symmetry tool.", "Shading row 3 next to the line only. Response: “Row 3 has 2 squares. Shade 2.”",
          [SYM([(3, 1), (3, 2), (2, 3), (3, 3)], 8, 5)], tell="“Do one row at a time.”"),
        P("In this problem we complete a triangle.", "★★ Only the bottom vertex is off the line.", ["Count: the bottom vertex is 3 squares from the line.", "Plot 3 squares on the other side.", "Join it to the top vertex."],
          "“Which vertex is not on the line?”", "“The vertex is 3 squares from the line.”", "Point and count. " + AR("triangle", "vertex"),
          "Put a dot sticker where the vertex goes.", "Joining to the wrong place. Response: “The top vertex is on the line. Join to it.”",
          [GRID(), S2("triangle", show=["symmetry"])], tell="“Plot the vertex first. Then join.”"),
        P("In this problem we complete a shape with a sloped side.", "★★ Plot 2 vertices, then join them.", ["Top vertex: 1 square. Plot 1 square across.", "Bottom vertex: 2 squares. Plot 2 squares across.", "Join the vertices with a ruler."],
          "“How far is each vertex from the line?”", "“The top vertex is 1 square. The bottom vertex is 2.”", "Count aloud. " + AR("vertex", "line"),
          "Do one vertex at a time.", "Making the slope lean the same way. Response: “Plot both vertices first.”",
          [GRID(8, 5), S2("trapezium", show=["symmetry"])], tell="“The top and the bottom are different. Count each one.”"),
        P("In this problem we find Kim's mistake.", "★★ Count each side from the line.", ["Count the left: 3 squares.", "Count the right: 4 squares.", "Kim went 4. It should be 3."],
          "“Count from the line on each side.”", "“Kim went ___ squares. It should be ___.”", "Frame on the board. " + AR("count", "symmetrical"),
          "Touch each square with a finger.", "Writing 3 and 4 the wrong way. Response: “Which side did Kim draw? The right.”",
          [GRID(9, 4)], tell="“Count both sides from the red line.”"),
        P("In this problem we complete a shape with 2 sloped sides.", "★★★ Plot the middle vertex, then join to the top and bottom.",
          ["The middle vertex is 2 squares from the line.", "Plot 2 squares on the other side.", "Join it to the top and the bottom vertex."],
          "“Which vertex is off the line?”", "“The vertex is 2 squares from the line.”", "Point and count. " + AR("vertex", "line of symmetry"),
          "Use a mirror to check.", "Drawing a triangle that points left. Response: “It is a reflection. It points the other way.”",
          [GRID(), S2("rhombus", show=["symmetry"])], tell="“Look: the new half points the other way.”", reveals="Reflects sloped sides. Skip if overloaded."),
        P("In this problem we complete a house picture.", "★★★ Reflect the outline, then the window.",
          ["Plot the roof vertex: 3 squares across.", "Draw the wall and the base.", "The window is 1 to 2 squares from the line.", "Draw the window on the other side."],
          "“Do the outline first. Then the window.”", "“The window is ___ squares from the line.”", "Point to each part: roof, wall, window. " + AR("line of symmetry", "square"),
          "Do the outline only. Leave the window.", "Putting the window next to the line. Response: “Count: 1 square gap, then the window.”",
          [GRID(10, 9), SYM([(3, 5)], 10, 9)], tell="“Count the gap between the line and the window.”", reveals="Reflects a picture, not just a shape. Skip if overloaded."),
    ],
    "exit": [
        P("In this problem we complete a rectangle.", "Reflect each vertex the same number of squares.", ["Count: the vertex is 3 squares from the line.", "Plot 3 squares on the other side, top and bottom.", "Join with a ruler."],
          "“Count, plot, join.”", "“The vertex is 3 squares from the line.”", "Read the prompt aloud. " + AR("rectangle", "vertex"),
          "Allow a ruler and a mirror.", "Drawing 2 squares wide. Response: note it; tomorrow count with a finger.",
          [SYM([(3, 1), (4, 1), (5, 1), (3, 2), (4, 2), (5, 2)], 12, 4)], reveals="6 by 2 rectangle. Counts squares and reflects each vertex."),
        P("In this problem we check Ali's shape.", "Both sides must be the same number of squares from the line.", ["Read: 3 squares on one side.", "Read: 4 squares on the other side.", "Not the same. Circle No."],
          "“Are both sides the same?”", "“It is not symmetrical. One side is 3 squares, one side is 4.”", "Read the prompt aloud. " + AR("symmetrical", "count"),
          "Allow a mirror.", "Circling Yes. Response: note it; tomorrow count both sides with a finger.",
          [GRID(13, 3)], reveals="No. Spots a counting error."),
    ],
})
