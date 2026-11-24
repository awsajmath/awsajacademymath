"""G2 · What is perimeter? (WRM Y3 Spring Block 2 Step 10; site block 5 step 10).
Sources: the step's teaching slides (starter: measure a rectangle 11 cm, 9 + 4 + 9 + 4, multiples of 4; perimeter is
the total length around the edge of a 2D shape, a ribbon round a rectangle 22 cm; a square of 2 cm sticks:
2 + 2 + 2 + 2 = 8 cm; an open shape has no perimeter; shapes on squared paper, 18 and 14 squares), the worksheet
(which shape has a perimeter, draw open and closed shapes, Max, Jo and Alex, smallest and greatest perimeter, Teddy,
Sam and Amir count squares, perimeters on a grid, the moon shape and string) and its Guide D (exit ticket: a square
with 2 cm sides; why an open shape has no perimeter). Simplified for SPED/ELL: trace the edge, check the shape is
closed, add the sides or count the 1 cm sides on a grid; no formula. Qatari names."""
import svg
from lessons import BOX, choices, coins_svg
from defs._cc_b5 import frame, guide, P, finish5, warm_note, calc
from defs._wk14g2 import on_ruler
from defs._b018 import shape, lettered, grid_shape, rect_cells, draw_grid, ar, learn_note4

RECT = lambda w, h, s=40: shape([(0, 0), (w, 0), (w, h), (0, h)], [f"{w} cm", f"{h} cm", f"{w} cm", f"{h} cm"], s=s)
OPEN = lambda s=40: shape([(0, 0), (0, 3), (3, 3), (3, 0)], closed=False, s=s)
TILES = lambda c, r: {"k": "areatiles", "cols": c, "rows": r, "unit": "cm", "trace": True}
CELLS = lambda cells: {"k": "areatiles", "cells": [list(c) for c in cells], "unit": "cm", "trace": True}
GEO = lambda pts: {"k": "geoboard", "pegs": 6, "shape": [list(p) for p in pts]}
S2 = lambda *names: {"k": "shapes2d", "shapes": list(names)}
ADD = lambda parts, ans: {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": parts, "unit": "cm", "answer": ans}
L_CELLS = [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)]

L = dict(
    id="G2_What_is_perimeter", warm_h=30, check_h=46,
    tools=["areatiles", "shapes2d", "geoboard", "ruler", "grid"],
    grade="Grade 2",
    title="What is perimeter?",
    ican="I can explain what perimeter is. I find the length all the way around the edge.",
    ccss="2.MD.A.1, 3.MD.D.8",
    wrm="WRM Year 3 · Spring Block 2 · Step 10",
    student_intro="In this lesson we will learn what perimeter is. We go all the way around the edge of a shape.",
    warm4=[
        calc("8 + 5 =", "13", slide="8 + 5 = ___", strand="Add", when="fluency"),
        dict(q=f'Count in 4s.<p class="frame">4, 8, 12, {BOX}</p>', a="16", slide="Count in 4s: 4, 8, 12, ___",
             strand="Multiply", when="last month", calc=False),
        dict(q=f'Write the number.<div class="vis">{svg.base10_hto(2, 1, 6)}</div><p class="frame">{BOX}</p>', a="216", slide="2 hundreds, 1 ten, 6 ones = ___", strand="Place value", when="last term", calc=False),
        dict(q=f'Count the money.<div class="vis">{coins_svg([50, 10, 1], grade="Grade 2")}</div><p class="frame">{BOX} dirhams</p>', a="61 dirhams",
             slide="Count the money: 50 dh, 10 dh, 1 dh. ___ dirhams", strand="Money", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Is the shape closed or open?<div class="vis">{OPEN(30)}</div>{choices(["closed", "open"])}', a="open", slide="Is the shape closed or open?"),
        calc("5 + 2 + 5 =", "12", slide="5 + 2 + 5 = ___"),
        dict(q=f'Find the length of the line.<div class="vis">{on_ruler(6, n=7)}</div><p class="frame">{BOX} cm</p>', a="6 cm", slide="The line is ___ cm long."),
    ],
    intro=dict(
        vocab=[("perimeter", "the length all the way around the edge"), ("edge", "the outline of a shape: all its sides"), ("closed", "no gaps in the edge")],
        svg=shape([(0, 0), (7, 0), (7, 4), (0, 4)], ["7 cm", "4 cm", "7 cm", "4 cm"], s=40, trace=True),
        rule="Perimeter is the total length around the edge of a 2D shape. Only a closed shape has a perimeter. Add all the sides: 7 + 4 + 7 + 4 = 22 cm.",
        stem="The perimeter is ___ cm.",
    ),
    ido=[
        dict(prompt="Trace the edge. Add the sides to find the perimeter.", svg=RECT(6, 3), work=frame(f'Perimeter: {BOX} cm'), a="6 + 3 + 6 + 3 = 18 cm"),
        dict(prompt="Each side of the square is 3 cm. Find the perimeter.",
             svg=shape([(0, 0), (3, 0), (3, 3), (0, 3)], ["3 cm", "3 cm", "3 cm", "3 cm"], s=44), work=frame(f'Perimeter: {BOX} cm'), a="3 + 3 + 3 + 3 = 12 cm"),
        dict(prompt="Each square side is 1 cm. Count the cm around the edge.", svg=grid_shape(rect_cells(3, 2, 1, 1), 5, 4, key=True),
             work=frame(f'Perimeter: {BOX} cm'), a="10 cm"),
    ],
    wedo=[
        dict(prompt="Which shape has a perimeter? Circle the letter.",
             svg=lettered(shape([(0, 3), (0, 1), (1.5, 0), (3, 1), (3, 3)], s=34, fill="#cfe3f5"), shape([(0, 0), (0, 3), (3, 3), (3, 0)], closed=False, s=34)),
             work=choices(["A", "B"]), a="A (it is closed)"),
        dict(prompt="Add the sides to find the perimeter.", svg=RECT(5, 2), work=frame(f'Perimeter: {BOX} cm'), a="5 + 2 + 5 + 2 = 14 cm"),
        dict(prompt="Each square side is 1 cm. Count the cm around the edge.", svg=grid_shape(rect_cells(4, 2, 1, 1), 6, 4, key=True, fill="#d6ecd0"),
             work=frame(f'Perimeter: {BOX} cm'), a="12 cm"),
        dict(prompt="Ali shaded the inside. Omar traced the edge. Who shows the perimeter?",
             svg=lettered(shape([(0, 2.6), (1.5, 0), (3, 2.6)], s=40, fill="#2e8b3e"), shape([(0, 2.6), (1.5, 0), (3, 2.6)], s=40, fill="#fff", trace=True)),
             work=choices(["A: Ali", "B: Omar"]), a="B: Omar"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the letters of the shapes that have a perimeter.",
             svg=lettered(shape([(0, 2.6), (1.5, 0), (3, 2.6)], s=34, fill="#fff3c4"), shape([(0, 0), (0, 3), (3, 3), (3, 0)], closed=False, s=34),
                          shape([(0, 0), (4, 0), (4, 2.6), (0, 2.6)], s=34, fill="#e6d6f2")),
             work=choices(["A", "B", "C"]), a="A and C"),
        dict(stars=1, prompt="Add the sides to find the perimeter.", svg=shape([(0, 3), (4, 3), (4, 0)], ["4 cm", "3 cm", "5 cm"], s=42),
             work=frame(f'Perimeter: {BOX} cm'), a="4 + 3 + 5 = 12 cm"),
        dict(stars=1, prompt="Each square side is 1 cm. Count the cm around the edge.", svg=grid_shape(rect_cells(3, 3, 1, 1), 5, 5, key=True),
             work=frame(f'Perimeter: {BOX} cm'), a="12 cm"),
        dict(stars=2, prompt="Find the perimeter of A and B. Each square side is 1 cm.",
             svg=grid_shape(rect_cells(3, 2, 0, 0) + rect_cells(4, 1, 4, 3), 8, 4, fill="#fff3c4"),
             work=frame(f'A: {BOX} cm{"&nbsp;" * 3}B: {BOX} cm') + choices(["the same", "not the same"]), a="A: 10 cm, B: 10 cm, the same"),
        dict(stars=2, prompt="Each square side is 1 cm. Count the cm around the edge.", svg=grid_shape(L_CELLS, 4, 4, fill="#f8cfb0"),
             work=frame(f'Perimeter: {BOX} cm'), a="12 cm"),
        dict(stars=2, prompt="Draw a closed shape with a perimeter of 8 cm. Each square side is 1 cm.", svg=draw_grid(8, 4),
             work="", a="a square 2 cm by 2 cm, or a rectangle 3 cm by 1 cm"),
        dict(stars=3, prompt="Which shape has the greater perimeter? Each square side is 1 cm.",
             svg=lettered(grid_shape(rect_cells(3, 2), 3, 2, fill="#cfe3f5"), grid_shape(L_CELLS, 3, 3, fill="#d6ecd0")),
             work=frame(f'A: {BOX} cm{"&nbsp;" * 3}B: {BOX} cm') + choices(["A", "B"]), a="A: 10 cm, B: 12 cm, so B"),
        dict(stars=3, prompt="Add all the sides to find the perimeter.",
             svg=shape([(0, 0), (5, 0), (5, 2), (2, 2), (2, 5), (0, 5)], ["5 cm", "2 cm", "3 cm", "3 cm", "2 cm", "5 cm"], s=60),
             work=frame(f'Perimeter: {BOX} cm'), a="5 + 2 + 3 + 3 + 2 + 5 = 20 cm"),
    ],
    exit=[
        dict(wide=True, prompt="Each side of the square is 2 cm. Find the perimeter.",
             svg=shape([(0, 0), (2, 0), (2, 2), (0, 2)], ["2 cm", "2 cm", "2 cm", "2 cm"], s=50), work=frame(f'Perimeter: {BOX} cm'), a="2 + 2 + 2 + 2 = 8 cm"),
        dict(wide=True, prompt="Does this shape have a perimeter? Circle.", svg=shape([(0, 0), (0, 2), (4, 2), (4, 0)], closed=False, s=40),
             work=choices(["Yes, it is closed.", "No, it has a gap."]), a="No, it has a gap (it is open)."),
    ],
)

# ---------- Guide D (Y3 Spr B2 Step 10), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 10 · What is perimeter?"
L["guide_url"] = "https://drive.google.com/file/d/1o9Lgh-Po6o53JBvLVDTcdQ-qUCFPB7O4/view"
L["guide"] = guide(
    one="Perimeter is the total length all the way around the edge of a closed 2D shape: “The perimeter is ___ cm. This shape is closed, so it has a perimeter.”",
    dnm="perimeter is the edge, not the space inside. Only a closed shape has a perimeter. On a grid, count each 1 cm side along the edge once (corners have 2 sides).",
    model="Finger-trace the outline, then lay a string or ribbon round the edge; add the sides; on squared paper count the 1 cm sides round the edge.",
    avoid="Counting or shading the squares inside (that is area, later). Giving an open shape a perimeter. A “length × 4” rule (that comes later).",
    strands=["add", "multiply", "place value", "money"],
    checks=["Closed or open shape.", "5 + 2 + 5 = 12.", "Measure a line with a ruler (6 cm)."],
    gate="if closed and open are not secure, stay here. Sort a few shape cards into closed and open before starting.",
    vocab=[("perimeter", "the length all the way around the edge"), ("edge", "the outline of a shape: all its sides"), ("closed", "no gaps in the edge")],
    words=["“Trace all the way around the edge with your finger.”", "“Is the shape closed? Then it has a perimeter.”", "“Add all the sides. That total is the perimeter.”"],
    routine="Trace it. Check it is closed. Say “around the edge”. Add the sides or count the cm. Write the total. Rehearse: choral, partner, alone.",
    route=["Rectangle 6 cm by 3 cm: trace, then 6 + 3 + 6 + 3 = 18 cm.", "Square with 3 cm sides: 3 + 3 + 3 + 3 = 12 cm.",
           "Rectangle on a 1 cm grid: count the sides round the edge: 10 cm."],
    ido_watch=["<b>Counts the squares inside (6):</b> “Perimeter is the edge only. Count the sides round the edge.”",
               "<b>Adds only 2 sides (9 cm):</b> “Trace all the way round. How many sides?”"],
    talk="A traces the edge with a finger. B says the side lengths. Both say “The perimeter is ___ cm.” Swap.",
    wedo_watch=["<b>Gives the open shape a perimeter:</b> “Is there a gap? Then there is no perimeter.”",
                "<b>Misses a corner on the grid:</b> “A corner square has 2 sides on the edge. Count both.”"],
    stuck="Forced choice: “Edge or inside?” Lay a string round the edge, then straighten it on a ruler.",
    indep="Check every student's first ★ problem within 2 minutes. Keep a traced rectangle with its sides labelled on the board.",
    skip="Protect: trace the edge, say “perimeter”, add the sides or count round the edge. Leave the ★★★ compare and the 6-sided shape until tracing and counting are secure.",
    exits=["Square with 2 cm sides: 2 + 2 + 2 + 2 = 8 cm. Shows: adds the sides round the edge.",
           "The open shape has no perimeter: it has a gap. Shows: uses the closed rule."],
    show="Show one closed and one open shape. “Which has a perimeter? Trace it and tell me what perimeter means.”",
    stems="“The perimeter is the length all the way around.” “It is closed, so it has a perimeter.” “___ + ___ + ___ + ___ = ___, so the perimeter is ___ cm.”",
    support="String or ribbon, rulers, 1 cm squared paper, shape cards (closed and open) and a geoboard.",
)
L["warm_guide"] = warm_note(["add", "multiply", "place value", "money"], "Give counters for box 2, base ten for box 3 and play coins for box 4.")
L["learn_guide"] = learn_note4(
    ["perimeter", "edge", "closed"], "Perimeter is the total length around the edge of a closed shape: 7 + 4 + 7 + 4 = 22 cm.",
    say="“Trace all the way around the edge with your finger.”", student="“The perimeter is ___ cm.”",
    tier2="Lay a ribbon round a paper rectangle. Straighten it on a ruler: 22 cm.",
    watch="Pointing to the inside. Response: “Perimeter is the edge only. Trace it.”", ar_words=("perimeter", "edge", "closed"))

finish5(L, {
    "prereq": [
        P("In this problem we say if a shape is closed or open.", "Closed: no gaps. Open: a gap.", ["Trace the edge with a finger.", "Look for a gap.", "There is a gap: circle open."],
          "“Can you go all the way round with no gap?”", "“The shape is ___.”",
          "Show “closed” with a closed hand, “open” with an open hand. " + ar("closed", "open"), "Trace the shape with a finger. Stop at the gap.",
          "Circling closed. Response: “Trace it. Do you get back to the start?”", [GEO([[0, 0], [0, 3], [3, 3], [3, 0]]), S2("square")],
          stuck="Gate: sort shape cards into closed and open first."),
        P("In this problem we add 3 numbers.", "Add the 5s first: 5 + 5 = 10.", ["Add 5 + 5 = 10.", "Add 2 more: 12.", "Write 12."],
          "“Which 2 numbers make 10?”", "“5 + 2 + 5 = ___.”",
          "Touch each number as you add. " + ar("add", "total"), "Use counters: 5, 2 and 5.",
          "Writing 7 (adds 2 numbers). Response: “There are 3 numbers. Add all 3.”", [{"k": "numberline", "from": 0, "to": 14, "step": 1, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 12, "+2"]]}, {"k": "counters", "n": 12, "rows": 5}]),
        P("In this problem we measure a line.", "Start at 0. Read the end.", ["The line starts at 0.", "Read the end: 6.", "Write 6 cm."],
          "“Where does the line start? Where does it end?”", "“The line is ___ cm long.”",
          "Point to 0 and to 6. " + ar("ruler", "length"), "Use a real ruler on the line.",
          "Writing 7 (counts the marks). Response: “Start at 0. Count the spaces.”", [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6}]),
    ],
    "ido": [
        P("In this problem we find the perimeter of a rectangle.", "Trace the edge, then add the 4 sides.", ["Trace the edge. Count 4 sides.", "Say each side: 6, 3, 6, 3.", "Add: 6 + 3 + 6 + 3 = 18.", "Write 18 cm."],
          "“Trace all the way around the edge.”", "“6 + 3 + 6 + 3 = 18, so the perimeter is 18 cm.”",
          "Trace in the air. " + ar("perimeter", "side"), "Lay a string round a paper rectangle.",
          "Writing 9 (2 sides). Response: “Trace all the way round. There are 4 sides.”", [TILES(6, 3), ADD([6, 3, 6, 3], 18)]),
        P("In this problem we find the perimeter of a square.", "4 sides, each 3 cm.", ["Count the sides: 4.", "Each side is 3 cm.", "Add: 3 + 3 + 3 + 3 = 12 cm."],
          "“How many sides? How long is each side?”", "“The perimeter is ___ cm.”",
          "Point to each side as you say 3. " + ar("square", "side"), "Make the square with 4 sticks of 3 cm.",
          "Writing 3 (one side). Response: “Perimeter is all the sides. Add 4 of them.”", [TILES(3, 3), ADD([3, 3, 3, 3], 12)]),
        P("In this problem we count the cm around a shape on a grid.", "Count each 1 cm side on the edge once.", ["Put a finger on a corner.", "Count each side along the edge.", "Stop at the start: 10.", "Write 10 cm."],
          "“Count the sides along the edge, not the squares inside.”", "“I counted ___ cm around the edge.”",
          "Trace the edge with a finger. " + ar("edge", "perimeter"), "Mark each side with a dot as you count.",
          "Writing 6 (the squares inside). Response: “Perimeter is the edge. Count the sides.”", [TILES(3, 2), {"k": "grid", "cols": 5, "rows": 4}]),
    ],
    "wedo": [
        P("In this problem we find the shape that has a perimeter.", "Only a closed shape has a perimeter.", ["Trace shape A: no gap.", "Trace shape B: a gap.", "Circle A."],
          "“Is the shape closed? Then it has a perimeter.”", "“Shape ___ is closed, so it has a perimeter.”",
          "Partners trace each shape. " + ar("closed", "open", "perimeter"), "Use a string. Can it go all the way round?",
          "Circling B. Response: “Is there a gap? Then there is no perimeter.”", [GEO([[0, 2], [0, 4], [2, 5], [4, 4], [4, 2]]), S2("pentagon")]),
        P("In this problem we add the sides of a rectangle.", "4 sides: 5, 2, 5, 2.", ["Trace the edge.", "Add: 5 + 2 + 5 + 2.", "Write 14 cm."],
          "“Which sides have we added? Did we add all 4?”", "“The perimeter is ___ cm.”",
          "Partners point to each side and say it. " + ar("perimeter", "rectangle"), "Make the rectangle on a geoboard.",
          "Writing 7. Response: “That is 2 sides. Trace all the way round.”", [TILES(5, 2), ADD([5, 2, 5, 2], 14)]),
        P("In this problem we count the cm around a rectangle on a grid.", "4 cm, 2 cm, 4 cm, 2 cm.", ["Start at a corner.", "Count each 1 cm side on the edge.", "Write 12 cm."],
          "“Count the sides along the edge.”", "“I counted ___ cm around the edge.”",
          "Count aloud together. " + ar("edge", "perimeter"), "Tick each side with a pencil as you count.",
          "Writing 8 (the squares inside). Response: “Count the edge, not the inside.”", [TILES(4, 2)]),
        P("In this problem we find who shows the perimeter.", "Perimeter is the edge, not the inside.", ["Look at A: the inside is shaded.", "Look at B: the edge is traced.", "Circle B: Omar."],
          "“Edge or inside?”", "“Omar is right because perimeter is the edge.”",
          "Run a finger round the edge. " + ar("edge", "inside"), "Forced choice: “Edge or inside?”",
          "Circling Ali. Response: “Shading is the inside. Perimeter is the edge.”", [S2("triangle"), GEO([[0, 0], [2, 4], [4, 0]])]),
    ],
    "youdo": [
        P("In this problem we find the shapes that have a perimeter.", "★ Closed shapes have a perimeter.", ["Trace each shape.", "Look for a gap.", "Circle A and C."],
          "“Is it closed?”", "“Shape ___ is closed, so it has a perimeter.”",
          "Point to each gap. " + ar("closed", "open"), "Trace each shape with a finger.",
          "Circling B. Response: “B has a gap. It is open.”", [S2("triangle", "rectangle")],
          tell="“Look for a gap. A shape with a gap has no perimeter.”"),
        P("In this problem we add the sides of a triangle.", "★ 3 sides: 4, 3, 5.", ["Count the sides: 3.", "Add: 4 + 3 + 5 = 12.", "Write 12 cm."],
          "“How many sides does a triangle have?”", "“The perimeter is ___ cm.”",
          "Point to each side. " + ar("triangle", "side"), "Tick each side as you add it.",
          "Adding a 4th side. Response: “A triangle has 3 sides.”", [ADD([4, 3, 5], 12), S2("right triangle")],
          tell="“Tick each side when you add it.”"),
        P("In this problem we count the cm around a square on a grid.", "★ 3 + 3 + 3 + 3.", ["Start at a corner.", "Count each 1 cm side on the edge.", "Write 12 cm."],
          "“Count the edge, not the inside.”", "“I counted ___ cm around the edge.”",
          "Trace the edge. " + ar("edge", "square"), "Mark each side with a dot.",
          "Writing 9 (the squares inside). Response: “Count the sides on the edge.”", [TILES(3, 3)],
          tell="“Count the sides on the edge. Do not count the squares inside.”"),
        P("In this problem we find 2 perimeters on a grid.", "★★ Count each shape's edge.", ["Count round A: 10 cm.", "Count round B: 10 cm.", "Circle “the same”."],
          "“Do different shapes have the same perimeter?”", "“A is ___ cm. B is ___ cm. They are ___.”",
          "Point to A, then B. " + ar("perimeter", "equal"), "Cut out the shapes. Lay string round each one.",
          "Saying B is longer, so B is more. Response: “Count both edges. 10 and 10.”", [CELLS(rect_cells(3, 2)), CELLS(rect_cells(4, 1))],
          tell="“Count each shape's edge. Then compare.”"),
        P("In this problem we count the cm around an L shape.", "★★ Count each side on the edge once.", ["Start at the top corner.", "Count each 1 cm side round the edge.", "Back at the start: 12."],
          "“Follow every side. Do not skip a turn.”", "“I counted ___ cm around the edge.”",
          "Trace the L shape. " + ar("edge", "shape"), "Mark each side with a dot.",
          "Writing 10 (skips the inside corner). Response: “Follow every side round the turn.”", [CELLS(L_CELLS)],
          tell="“Look out for the corners. Count every side.”"),
        P("In this problem we draw a shape with a perimeter of 8 cm.", "★★ The sides must add to 8.", ["Draw on the grid lines.", "Try a 2 cm by 2 cm square.", "Count the edge: 8 cm.", "Close the shape."],
          "“Do the sides add to 8? Is it closed?”", "“My shape has a perimeter of 8 cm.”",
          "Count the sides aloud. " + ar("closed", "perimeter"), "Build it with 8 sticks of 1 cm, then draw it.",
          "Drawing 8 squares inside. Response: “Count the edge, not the squares.”", [TILES(2, 2), {"k": "grid", "cols": 8, "rows": 4}],
          tell="“Draw on the lines. Close the shape.”"),
        P("In this problem we compare 2 perimeters.", "★★★ Count round A and B, then compare.", ["Count round A: 10 cm.", "Count round B: 12 cm.", "12 is greater: circle B."],
          "“Which has the greater perimeter?”", "“B has the greater perimeter because ___.”",
          "Point to the edges. " + ar("greater than", "perimeter"), "Lay string round both. Compare the strings.",
          "Choosing A (it looks bigger). Response: “Count the edges. 10 and 12.”", [CELLS(rect_cells(3, 2)), CELLS(L_CELLS)],
          tell="“Count both edges before you choose.”", reveals="Counts round two shapes and compares. Skip if overloaded."),
        P("In this problem we add 6 sides.", "★★★ Add all 6 sides.", ["Count the sides: 6.", "Tick each side as you add it.", "Add 5 + 5, 2 + 2 and 3 + 3.", "10 + 4 + 6 = 20 cm."],
          "“How many sides? Did you add all of them?”", "“The perimeter is ___ cm.”",
          "Point to each side and say it. " + ar("side", "total"), "Tick each side. Add 2 at a time.",
          "Writing 14 (misses 2 sides). Response: “Tick each side. There are 6.”", [CELLS(rect_cells(5, 2) + rect_cells(2, 3, 0, 2)), ADD([5, 2, 3, 3, 2, 5], 20)],
          tell="“Tick each side when you add it.”", reveals="Adds every side of a shape with 6 sides. Skip if overloaded."),
    ],
    "exit": [
        P("In this problem we find the perimeter of a square.", "4 sides, each 2 cm.", ["Count the sides: 4.", "Add: 2 + 2 + 2 + 2 = 8.", "Write 8 cm."],
          "“Add all the sides.”", "“The perimeter is ___ cm.”",
          "Read the prompt aloud once. " + ar("perimeter", "square"), "Allow 4 sticks of 2 cm.",
          "Writing 2 or 4. Response: “Perimeter is all 4 sides added.”", [TILES(2, 2), ADD([2, 2, 2, 2], 8)],
          reveals="Adds the sides round the edge."),
        P("In this problem we decide if an open shape has a perimeter.", "A shape with a gap has no perimeter.", ["Trace the shape.", "Find the gap.", "Circle “No, it has a gap.”"],
          "“Can you go all the way round?”", "“It has no perimeter because it has a gap.”",
          "Read the choices aloud. " + ar("open", "gap"), "Trace the shape with a finger.",
          "Circling yes. Response: “Is there a gap? Then there is no perimeter.”", [GEO([[0, 0], [0, 2], [4, 2], [4, 0]])],
          reveals="Applies the closed rule and the meaning of perimeter."),
    ],
})
