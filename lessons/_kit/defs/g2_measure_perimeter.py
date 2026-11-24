"""G2 · Measure perimeter (WRM Y3 Spring Block 2 Step 11; site block 5 step 11).
Sources: the step's teaching slides (starter: a perimeter in squares, a line 9 cm and 5 mm, 6 + 6 + 4 + 4; a rectangle
measured with two rulers: 9 + 13 + 9 + 13 = 44 cm; a square with 6 m sides: measure one side, 6 m × 4 = 24 m; draw
a square with a perimeter of 20 cm (5 cm sides); rectangles with a perimeter of 20 cm), the worksheet (measure
rectangles, a hexagon, label each side, a triangle and a pentagon, draw a 20 cm square, Tiny's wrong measures, draw
rectangles with a 16 cm perimeter) and its Guide D (exit ticket: a 9 cm by 13 cm rectangle; a square with a
perimeter of 20 cm). Simplified for SPED/ELL: every shape is drawn on its rulers (0 at the end of the side), so the
sheet works at any print size; whole cm only; add the sides; no formula. Qatari names."""
import math
import svg
from lessons import BOX, choices
from defs._cc_b5 import frame, guide, P, finish5, warm_note, calc
from defs._wk14g2 import on_ruler
from defs._b018 import shape, grid_shape, rect_cells, draw_grid, rect_on_rulers, ar, learn_note4

RECT = lambda w, h, labs=None, s=40: shape([(0, 0), (w, 0), (w, h), (0, h)], labs or [f"{w} cm", f"{h} cm", f"{w} cm", f"{h} cm"], s=s)
RL = lambda end, obj="ribbon", n=10: {"k": "ruler", "unit": "cm", "length": n, "start": 0, "end": end, "object": obj}
TILES = lambda c, r: {"k": "areatiles", "cols": c, "rows": r, "unit": "cm", "trace": True}
ADD = lambda parts, ans: {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": parts, "unit": "cm", "answer": ans}
S2 = lambda *names: {"k": "shapes2d", "shapes": list(names)}
PENT = [(1.5 + 1.7 * math.sin(math.radians(72 * i)), 1.6 - 1.7 * math.cos(math.radians(72 * i))) for i in range(5)]
TRI10 = [(0, 2.236), (4, 2.236), (2, 0)]           # sides 4 cm, 3 cm, 3 cm
TRAP = [(0, 0), (2, 0), (5, 4), (0, 4)]             # sides 2 cm, 5 cm, 5 cm, 4 cm

L = dict(
    id="G2_Measure_perimeter", warm_h=30, check_h=46,
    tools=["ruler", "areatiles", "shapes2d", "grid", "barmodel"],
    grade="Grade 2",
    title="Measure perimeter",
    ican="I can measure each side with a ruler. I add the sides to find the perimeter.",
    ccss="2.MD.A.1, 3.MD.D.8",
    wrm="WRM Year 3 · Spring Block 2 · Step 11",
    student_intro="In this lesson we will measure every side of a shape with a ruler. We add the sides to find the perimeter.",
    warm4=[
        calc("7 + 6 =", "13", slide="7 + 6 = ___", strand="Add", when="fluency"),
        dict(q=f'Complete.<div class="vis">{svg.dot_array(3, 5)}</div><p class="frame">3 × 5 = {BOX}</p>', a="15",
             slide="3 rows of 5. 3 × 5 = ___", strand="Multiply", when="last month", calc=False),
        dict(q=f'Circle the smaller number.{choices(["391", "319"])}', a="319", slide="Which is smaller: 391 or 319?",
             strand="Place value", when="last term", calc=False),
        dict(q=f'Write the time.<div class="vis">{svg.clock(7, 0)}</div><p class="frame">{BOX} o\'clock</p>', a="7 o'clock",
             slide="The clock shows ___ o'clock.", strand="Time", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Each square side is 1 cm. Count the cm around the edge.<div class="vis">{grid_shape(rect_cells(4, 1, 1, 1), 6, 3)}</div><p class="frame">{BOX} cm</p>',
             a="10 cm", slide="Count the cm around the edge: ___ cm"),
        dict(q=f'Find the length of the line.<div class="vis">{on_ruler(7, n=8)}</div><p class="frame">{BOX} cm</p>', a="7 cm", slide="The line is ___ cm long."),
        calc("12 + 8 =", "20", slide="12 + 8 = ___"),
    ],
    intro=dict(
        vocab=[("measure", "find a length with a ruler"), ("side", "one straight edge"), ("perimeter", "all the sides added")],
        svg=rect_on_rulers(5, 3),
        rule="Put 0 at the end of a side. Read the cm. Measure every side. Add them all: 5 + 3 + 5 + 3 = 16 cm.",
        stem="I measured each side and added them: ___ cm.",
    ),
    ido=[
        dict(prompt="Read the rulers. Find the perimeter of the rectangle.", svg=rect_on_rulers(6, 2),
             work=frame(f'Perimeter: {BOX} cm'), a="6 cm and 2 cm; 6 + 2 + 6 + 2 = 16 cm"),
        dict(prompt="All 4 sides of a square are equal. Measure one side. Find the perimeter.", svg=rect_on_rulers(2, 2, fill="#cfe3f5"),
             work=frame(f'One side: {BOX} cm') + frame(f'Perimeter: {BOX} cm'), a="2 cm; 2 + 2 + 2 + 2 = 8 cm"),
    ],
    wedo=[
        dict(prompt="Omar measured the sides of the triangle. Find the perimeter.", svg=shape([(0, 6), (8, 6), (8, 0)], ["8 cm", "6 cm", "10 cm"], s=24, fill="#fff3c4"),
             work=frame(f'Perimeter: {BOX} cm'), a="8 + 6 + 10 = 24 cm"),
        dict(prompt="Read the rulers. Find the perimeter of the rectangle.", svg=rect_on_rulers(7, 3, fill="#d6ecd0"),
             work=frame(f'Perimeter: {BOX} cm'), a="7 + 3 + 7 + 3 = 20 cm"),
        dict(prompt="Tiny measured a rectangle. Tiny is wrong. Why?", svg=RECT(5, 2, ["15 cm", "20 cm", "50 cm", "20 cm"]),
             work=choices(["The opposite sides must be equal.", "A rectangle has 3 sides."]), a="The opposite sides must be equal (15 cm and 50 cm are not)."),
        dict(prompt="All 5 sides are 3 cm. Find the perimeter.", svg=shape(PENT, ["3 cm"] * 5, s=48, fill="#e6d6f2"),
             work=frame(f'Perimeter: {BOX} cm'), a="3 + 3 + 3 + 3 + 3 = 15 cm"),
    ],
    youdo=[
        dict(stars=1, prompt="Read the rulers. Find the perimeter.", svg=rect_on_rulers(8, 3),
             work=frame(f'Perimeter: {BOX} cm'), a="8 + 3 + 8 + 3 = 22 cm"),
        dict(stars=1, prompt="The shape is a square. Measure one side. Find the perimeter.", svg=rect_on_rulers(4, 4, fill="#cfe3f5"),
             work=frame(f'Perimeter: {BOX} cm'), a="4 + 4 + 4 + 4 = 16 cm"),
        dict(stars=1, prompt="Noora measured the sides. Find the perimeter of the triangle.", svg=shape(TRI10, ["4 cm", "3 cm", "3 cm"], s=50, fill="#d6ecd0"),
             work=frame(f'Perimeter: {BOX} cm'), a="4 + 3 + 3 = 10 cm"),
        dict(stars=2, prompt="Hamad measured the sides. Find the perimeter of the shape.", svg=shape(TRAP, ["2 cm", "5 cm", "5 cm", "4 cm"], s=34, fill="#e6d6f2"),
             work=frame(f'Perimeter: {BOX} cm'), a="2 + 5 + 5 + 4 = 16 cm"),
        dict(stars=2, prompt="Read the rulers. Find the perimeter.", svg=rect_on_rulers(9, 4, fill="#f8cfb0"),
             work=frame(f'Perimeter: {BOX} cm'), a="9 + 4 + 9 + 4 = 26 cm"),
        dict(stars=2, prompt="Draw a square with a perimeter of 16 cm. Each square side is 1 cm.", svg=draw_grid(10, 5),
             work=frame(f'One side: {BOX} cm'), a="4 cm (4 + 4 + 4 + 4 = 16)"),
        dict(stars=3, prompt="Draw a rectangle with a perimeter of 12 cm. Each square side is 1 cm.", svg=draw_grid(10, 5),
             work="", a="4 cm by 2 cm, or 5 cm by 1 cm"),
        dict(stars=3, prompt="A rectangle is 6 cm long and 2 cm wide. Ali says the perimeter is 8 cm. Is Ali right?",
             svg=RECT(6, 2, ["6 cm", "", "", "2 cm"], s=36),
             work=frame(f'Perimeter: {BOX} cm') + choices(["Ali is right.", "Ali is wrong."]), a="16 cm, so Ali is wrong (Ali added only 2 sides)."),
    ],
    exit=[
        dict(wide=True, prompt="A rectangle is 13 cm long and 9 cm wide. Find the perimeter.", svg=RECT(13, 9, s=16),
             work=frame(f'Perimeter: {BOX} cm'), a="13 + 9 + 13 + 9 = 44 cm"),
        dict(wide=True, prompt="A square has a perimeter of 20 cm. How long is one side?", svg=shape([(0, 0), (2, 0), (2, 2), (0, 2)], ["?", "", "", ""], s=60, fill="#cfe3f5"),
             work=frame(f'One side: {BOX} cm'), a="5 cm (5 + 5 + 5 + 5 = 20)"),
    ],
)

# ---------- Guide D (Y3 Spr B2 Step 11), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 11 · Measure perimeter"
L["guide_url"] = "https://drive.google.com/file/d/1Xwo3lN7o8Wzx4VJY462BXb1hvMRAzwCd/view"
L["guide"] = guide(
    one="To find a perimeter we measure every side with a ruler (0 at the end of the side) and add them all: “I measured each side and added them: 9 + 13 + 9 + 13 = 44 cm.”",
    dnm="line up 0 with the end of the side, measure every side and tick it, then add all the sides. Opposite sides of a rectangle are equal; all sides of a square are equal.",
    model="A ruler laid along one side at a time (start at 0), the length written on the side, a tick, then add. Pair equal sides (6 + 6, 2 + 2).",
    avoid="Measuring from 1 or the end of the ruler. Adding only 2 sides. A “length × 4” or “2 × (length + width)” rule (that is the next step).",
    strands=["add", "multiply", "place value", "time"],
    checks=["Count the cm around a shape on a grid (10 cm).", "Measure a line from 0 (7 cm).", "12 + 8 = 20."],
    gate="ruler use must be secure: 0 lined up with the end of the side. If students measure from 1 or the ruler edge, re-teach this first.",
    vocab=[("measure", "find a length with a ruler"), ("side", "one straight edge"), ("perimeter", "all the sides added")],
    words=["“Line up zero with the end of the side.”", "“Measure every side, then add them all.”", "“These sides are equal. Do you need to measure both?”"],
    routine="Line up 0. Read the cm. Write the side. Tick it. Add all the sides. Rehearse the stem: choral, partner, alone.",
    route=["Rectangle on 2 rulers: 6 cm and 2 cm, so 6 + 2 + 6 + 2 = 16 cm.", "Square: measure one side (2 cm), all 4 are equal: 8 cm.",
           "Then add sides someone else measured: a triangle, a shape with 5 equal sides."],
    ido_watch=["<b>Measures from 1:</b> “Put zero exactly at the end of the side.”",
               "<b>Adds only 2 sides (8 cm):</b> “Perimeter is all the sides. Add all 4.”"],
    talk="A reads one ruler and says the side. B writes it and ticks the side. Both say “I measured each side and added them: ___ cm.” Swap.",
    wedo_watch=["<b>Misses a side of the triangle (14 cm):</b> “Tick each side. How many sides altogether?”",
                "<b>Accepts 15 cm and 50 cm:</b> “In a rectangle the opposite sides are equal. Measure again.”"],
    stuck="Give a shape with the sides already marked so they only add first. Then measure a new one.",
    indep="Check every student's first ★ problem within 2 minutes. Real rulers on every table.",
    skip="Protect: measure each side from 0, then add all the sides. Leave the ★★★ drawing and Ali's error until measuring and adding are secure.",
    exits=["13 cm by 9 cm: 13 + 9 + 13 + 9 = 44 cm. Shows: uses all 4 sides and adds.",
           "A square with a perimeter of 20 cm has 5 cm sides. Shows: works back from a total to a side."],
    show="Show a rectangle with its sides marked. “Find the perimeter. Show me your addition.” (Pair the equal sides.)",
    stems="“I lined up zero and read the ruler.” “I measured every side and added them.” “The opposite sides are equal, so I measured once.”",
    support="Real cm rulers, 1 cm squared paper, shape cards to measure, and string to check.",
)
L["warm_guide"] = warm_note(["add", "multiply", "place value", "time"], "Give counters for box 2, base ten for box 3 and a clock for box 4.")
L["learn_guide"] = learn_note4(
    ["measure", "side", "perimeter"], "Measure every side from 0, then add them all: 5 + 3 + 5 + 3 = 16 cm.",
    say="“Line up zero with the end of the side.”", student="“I measured each side and added them: ___ cm.”",
    tier2="Measure a real card with a ruler. Write each side on a sticky note, then add.",
    watch="Reading the ruler from 1. Response: “Start at 0. Count the cm spaces.”", ar_words=("measure", "side", "perimeter"))

finish5(L, {
    "prereq": [
        P("In this problem we count the cm around a shape on a grid.", "Count each 1 cm side on the edge.", ["Start at a corner.", "Count each side along the edge.", "Write 10."],
          "“Count the edge, not the inside.”", "“I counted ___ cm around the edge.”",
          "Trace the edge. " + ar("perimeter", "edge"), "Mark each side with a dot as you count.",
          "Writing 4 (the squares). Response: “Count the sides on the edge.”", [TILES(4, 1)],
          stuck="Gate: trace the edge and say “perimeter” (last lesson)."),
        P("In this problem we measure a line.", "Start at 0. Read the end.", ["The line starts at 0.", "Read the end: 7.", "Write 7 cm."],
          "“Line up zero. Where does it end?”", "“The line is ___ cm long.”",
          "Point to 0, then 7. " + ar("ruler", "measure"), "Use a real ruler on the line.",
          "Writing 8 (counts the marks). Response: “Start at 0. Count the spaces.”", [RL(7, "ribbon", 10)],
          stuck="Gate: re-model 0 at the end of a line before the lesson."),
        P("In this problem we add 12 and 8.", "2 + 8 makes a 10.", ["Add the ones: 2 + 8 = 10.", "10 + 10 = 20.", "Write 20."],
          "“Can you see a number bond to 10?”", "“12 + 8 = ___.”",
          "Point to the 2 and the 8. " + ar("add", "total"), "Use a ten frame: 2 and 8.",
          "Writing 110. Response: “2 ones and 8 ones make 1 ten.”", [{"k": "numberline", "from": 10, "to": 22, "step": 1, "labels": "all", "jumps": [[12, 20, "+8"]]}, {"k": "tenframe", "count": 10}]),
    ],
    "ido": [
        P("In this problem we read 2 rulers to find a perimeter.", "Measure 2 sides; opposite sides are equal.", ["Bottom ruler: 6 cm.", "Side ruler: 2 cm.", "Opposite sides are equal.", "Add: 6 + 2 + 6 + 2 = 16 cm."],
          "“Line up zero with the end of the side.”", "“I measured each side and added them: 16 cm.”",
          "Point to 0 on each ruler. " + ar("measure", "side"), "Measure a real 6 cm by 2 cm card.",
          "Writing 8 (2 sides). Response: “Perimeter is all 4 sides. Add all 4.”", [TILES(6, 2), RL(6), ADD([6, 2, 6, 2], 16)]),
        P("In this problem we measure one side of a square.", "All 4 sides of a square are equal.", ["Read the ruler: 2 cm.", "All sides are 2 cm.", "Add: 2 + 2 + 2 + 2 = 8 cm."],
          "“These sides are equal. Do you need to measure all of them?”", "“All the sides are ___ cm, so the perimeter is ___ cm.”",
          "Point to each equal side. " + ar("square", "equal"), "Measure a real square sticky note.",
          "Writing 2. Response: “2 cm is one side. Add all 4 sides.”", [TILES(2, 2), RL(2), ADD([2, 2, 2, 2], 8)]),
    ],
    "wedo": [
        P("In this problem we add the 3 sides Omar measured.", "A triangle has 3 sides. Add all 3.", ["Read the sides: 8 cm, 6 cm, 10 cm.", "Tick each side.", "Add: 8 + 6 + 10 = 24 cm."],
          "“Tick each side so you do not miss one.”", "“I measured each side and added them: ___ cm.”",
          "Partners read the sides aloud. " + ar("triangle", "measure"), "Tick each side on the shape as it is read.",
          "Adding 2 sides (14). Response: “A triangle has 3 sides. Add all 3.”", [ADD([8, 6, 10], 24), S2("right triangle")]),
        P("In this problem we read 2 rulers to find a perimeter.", "Opposite sides are equal: 7, 3, 7, 3.", ["Bottom ruler: 7 cm.", "Side ruler: 3 cm.", "Add: 7 + 3 + 7 + 3 = 20 cm."],
          "“Pair the equal sides: 7 + 7 and 3 + 3.”", "“The perimeter is ___ cm.”",
          "Partners point to the equal sides. " + ar("rectangle", "side"), "Write each side on the shape first.",
          "Writing 10. Response: “That is 2 sides. A rectangle has 4.”", [TILES(7, 3), ADD([7, 3, 7, 3], 20)]),
        P("In this problem we find Tiny's mistake.", "Opposite sides of a rectangle are equal.", ["Look at the top: 15 cm.", "Look at the bottom: 50 cm.", "They must be equal. Tiny is wrong."],
          "“In a rectangle the opposite sides are equal.”", "“Tiny is wrong because the opposite sides must be equal.”",
          "Point to the top and the bottom. " + ar("rectangle", "equal"), "Fold a paper rectangle: the top and bottom match.",
          "Choosing “3 sides”. Response: “Count the sides: 4. Now look at the top and bottom.”", [TILES(5, 2), S2("rectangle")]),
        P("In this problem we find the perimeter of a shape with 5 equal sides.", "5 sides, each 3 cm.", ["Count the sides: 5.", "Each side is 3 cm.", "Count in 3s: 3, 6, 9, 12, 15."],
          "“How many sides? Count in 3s.”", "“The perimeter is ___ cm.”",
          "Count the sides aloud together. " + ar("side", "perimeter"), "Tick each side as you count in 3s.",
          "Writing 12 (4 sides). Response: “Tick each side. There are 5.”", [S2("pentagon"), ADD([3, 3, 3, 3, 3], 15)]),
    ],
    "youdo": [
        P("In this problem we read 2 rulers to find a perimeter.", "★ 8, 3, 8, 3.", ["Read the rulers: 8 cm and 3 cm.", "Add: 8 + 3 + 8 + 3 = 22 cm."],
          "“Add all 4 sides.”", "“The perimeter is ___ cm.”",
          "Point to each ruler. " + ar("measure", "side"), "Write each side on the shape first.",
          "Writing 11. Response: “That is 2 sides. Add all 4.”", [TILES(8, 3), ADD([8, 3, 8, 3], 22)],
          tell="“Write each side on the shape. Then add all 4.”"),
        P("In this problem we measure one side of a square.", "★ 4 equal sides of 4 cm.", ["Read the ruler: 4 cm.", "Add: 4 + 4 + 4 + 4 = 16 cm."],
          "“All the sides of a square are equal.”", "“The perimeter is ___ cm.”",
          "Point to the 4 sides. " + ar("square", "equal"), "Count in 4s on fingers.",
          "Writing 4. Response: “That is 1 side. A square has 4.”", [TILES(4, 4), ADD([4, 4, 4, 4], 16)],
          tell="“A square has 4 equal sides.”"),
        P("In this problem we add the 3 sides of a triangle.", "★ 4, 3, 3.", ["Read the 3 sides.", "Add: 4 + 3 + 3 = 10 cm."],
          "“Tick each side.”", "“The perimeter is ___ cm.”",
          "Read each side aloud. " + ar("triangle", "side"), "Tick each side on the triangle.",
          "Writing 7 (2 sides). Response: “A triangle has 3 sides.”", [ADD([4, 3, 3], 10), S2("isosceles triangle")],
          tell="“Tick each side when you add it.”"),
        P("In this problem we add the 4 sides of a shape.", "★★ 2, 5, 5, 4.", ["Read the 4 sides.", "Add: 2 + 5 + 5 + 4 = 16 cm."],
          "“How many sides? Did you add all of them?”", "“I measured each side and added them: ___ cm.”",
          "Read each side aloud. " + ar("side", "total"), "Tick each side. Add 5 + 5 first.",
          "Missing a side (11 or 14). Response: “Tick each side. There are 4.”", [ADD([2, 5, 5, 4], 16), S2("trapezoid")],
          tell="“The shape is not a rectangle. Add all 4 sides.”"),
        P("In this problem we read 2 rulers for a bigger rectangle.", "★★ 9, 4, 9, 4.", ["Read the rulers: 9 cm and 4 cm.", "Pair: 9 + 9 = 18 and 4 + 4 = 8.", "Add: 18 + 8 = 26 cm."],
          "“Pair the equal sides.”", "“The perimeter is ___ cm.”",
          "Point to the equal sides. " + ar("rectangle", "equal"), "Write each side on the shape. Use a number line to add.",
          "Writing 13. Response: “Add all 4 sides: 9, 4, 9, 4.”", [TILES(9, 4), ADD([9, 4, 9, 4], 26)],
          tell="“Pair the equal sides to add.”"),
        P("In this problem we draw a square with a perimeter of 16 cm.", "★★ 4 equal sides add to 16.", ["Try 4 cm sides.", "Check: 4 + 4 + 4 + 4 = 16.", "Draw a 4 cm by 4 cm square.", "Write 4."],
          "“How long is each side?”", "“Each side is ___ cm.”",
          "Count in 4s aloud. " + ar("square", "side"), "Use 16 sticks. Share them into 4 sides.",
          "Drawing 16 squares inside. Response: “The edge is 16 cm, not the inside.”", [TILES(4, 4), {"k": "grid", "cols": 10, "rows": 5}],
          tell="“Draw on the grid lines. All 4 sides are the same.”"),
        P("In this problem we draw a rectangle with a perimeter of 12 cm.", "★★★ The 4 sides add to 12.", ["Try 4 cm and 2 cm.", "4 + 2 + 4 + 2 = 12.", "Draw it on the grid."],
          "“Which 2 sides add to 6?”", "“My rectangle is ___ cm by ___ cm.”",
          "Count the sides aloud. " + ar("rectangle", "perimeter"), "Use 12 sticks of 1 cm to build it first.",
          "Drawing 4 by 3 (14 cm). Response: “Add all 4 sides. Is it 12?”", [TILES(4, 2), TILES(5, 1)],
          tell="“Check: add all 4 sides. Is it 12?”", reveals="Builds a rectangle to a perimeter. Skip if overloaded."),
        P("In this problem we check Ali's perimeter.", "★★★ Perimeter is all 4 sides.", ["Write all 4 sides: 6, 2, 6, 2.", "Add: 16 cm.", "Ali added 2 sides. Ali is wrong."],
          "“Perimeter is ALL the sides.”", "“Ali is wrong because ___.”",
          "Point to the 2 sides with no labels. " + ar("perimeter", "side"), "Write the missing side lengths on the shape first.",
          "Agreeing with Ali. Response: “Trace the edge. How many sides?”", [TILES(6, 2), ADD([6, 2, 6, 2], 16)],
          tell="“Write the missing sides first.”", reveals="Knows perimeter uses all the sides. Skip if overloaded."),
    ],
    "exit": [
        P("In this problem we find the perimeter of a 13 cm by 9 cm rectangle.", "Add all 4 sides.", ["Sides: 13, 9, 13, 9.", "Pair: 13 + 13 = 26 and 9 + 9 = 18.", "Add: 26 + 18 = 44 cm."],
          "“Add all 4 sides.”", "“The perimeter is ___ cm.”",
          "Read the prompt aloud once. " + ar("rectangle", "perimeter"), "Allow a number line.",
          "Writing 22 (2 sides). Response: “All 4 sides.”", [TILES(13, 9), ADD([13, 9, 13, 9], 44)],
          reveals="Uses all the sides and adds."),
        P("In this problem we find one side of a square from its perimeter.", "4 equal sides make 20.", ["4 equal sides make 20 cm.", "Try 5: 5 + 5 + 5 + 5 = 20.", "One side is 5 cm."],
          "“4 equal sides. What number 4 times makes 20?”", "“One side is ___ cm.”",
          "Read the prompt aloud once. " + ar("square", "side"), "Allow 20 counters shared into 4 groups.",
          "Writing 20 or 16. Response: “20 is all 4 sides. Share it into 4.”", [TILES(5, 5), ADD([5, 5, 5, 5], 20)],
          reveals="Works back from a perimeter to a side."),
    ],
})
