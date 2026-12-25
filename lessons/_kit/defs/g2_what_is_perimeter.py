"""G2 · What is perimeter?
Sources: WRM Y3 Spring Block 2 (Length and perimeter) Step 10 teaching slides, worksheet and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn (defs/_yb34.py): open and closed shapes (a gap in the edge), shapes with a length
on every side, and shapes on squared paper (count the sides of the squares along the thick edge, never the squares
inside). Only what perimeter is: trace, count and add; no formula.
Built by year batch yb34 in the new design (warm4, intros, tools, calc cells, test formats, work areas)."""
from defs._yb34 import (lines, yes_no, Wm, wcalc, big, fr, frs, choices, rect_lab, rpoly, grid_shape, open_closed,
                        note, attach, guide, gd, finish_warm, GRID, W)
from defs._yb18 import labeled

U = "= 1 cm"
SQ = {"k": "shapes2d", "shape": "square", "show": ["sides"]}
RC = {"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}
TR = {"k": "shapes2d", "shape": "right triangle", "show": ["sides"]}


def two(a, b):
    return labeled([a, b], gap=60)


L = dict(
    id="G2_What_is_perimeter", warm_h=30, check_h=46,
    tools=["shapes2d", "grid", "ruler"],
    grade="Grade 2",
    title="What is perimeter?",
    ican="I can explain what perimeter is. I can find it by adding the sides.",
    ccss="2.MD.A.1, 3.MD.D.8",
    wrm="WRM Year 3 · Spring Block 2 · Step 10",
    prereq=[
        dict(q=big("6 + 6 ="), a="12", slide="6 + 6 = ___", calc=True),
        dict(q=fr("A rectangle has {B} sides."), a="4 sides", slide="How many sides does a rectangle have?"),
        dict(q=fr("A pentagon has {B} sides."), a="5 sides", slide="How many sides does a pentagon have?"),
    ],
    intro=dict(
        vocab=[("perimeter", "the total length all the way around the edge"), ("sides", "the straight edges of a shape"),
               ("closed", "no gaps: you can go all the way around")],
        svg=rect_lab(4, 2, "4 cm", "2 cm", "4 cm", "2 cm"),
        rule="Perimeter is the total length around the edge of a closed shape. Trace all the way around. Add all the sides.",
        stem="Perimeter is the total length around the edge.",
    ),
    ido=[
        dict(wide=True, prompt="Trace the edge with your finger. Which shape has a perimeter? Circle it.",
             svg=two(open_closed("square"), open_closed("square", gap=False)), work=choices(["A", "B"]), a="B. It is closed. A has a gap.",
             notes="DO: Trace shape A. “Stop! There is a gap. A is open: no perimeter.” Trace B back to the start: “B is closed. It has a perimeter.”"),
        dict(prompt="Each side is 2 cm. Find the perimeter.", svg=rect_lab(2, 2, "2 cm", "2 cm", "2 cm", "2 cm", ticks=[1, 1, 1, 1]),
             work=fr("2 + 2 + 2 + 2 = {B} cm"), a="8 cm",
             notes="SAY: “Start at the corner. Go all the way around: 2, 4, 6, 8. The perimeter is 8 cm.”"),
        dict(prompt="Count the sides of the squares on the edge. Find the perimeter.", svg=grid_shape([(1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (2, 3)], 4, 5, unit=U),
             work=fr("Perimeter = {B} cm"), a="10 cm (3 + 2 + 3 + 2)",
             notes="DO: Put a dot on each side of a square along the thick edge as you count: 1, 2, 3 along the top ... 10. SAY: “Count the edge, not the squares inside.”"),
    ],
    wedo=[
        dict(prompt="Find the perimeter. Add all the sides.", svg=rect_lab(5, 3, "5 cm", "3 cm", "5 cm", "3 cm"),
             work=fr("5 + 3 + 5 + 3 = {B} cm"), a="16 cm",
             notes="Trace and say each side: 5, 3, 5, 3. Add: 5 + 5 = 10, 3 + 3 = 6, 16 cm."),
        dict(prompt="Find the perimeter of the shape.", svg=grid_shape([(1, 1), (2, 1), (2, 2), (2, 3)], 4, 5, unit=U), work=fr("Perimeter = {B} cm"), a="10 cm",
             notes="Partners: A dots each side on the edge, B counts. Watch the corner squares: 2 sides each. 10 cm."),
        dict(wide=True, prompt="Which shapes have a perimeter? Circle all of them.",
             svg=labeled([open_closed("triangle", s=100, gap=False), open_closed("square", s=100), open_closed("pentagon", s=100, gap=False),
                          open_closed("triangle", s=100)], gap=40),
             work=choices(["A", "B", "C", "D"]), a="A and C (they are closed)",
             notes="ASK: “Can you go all the way around?” A yes, B gap, C yes, D gap. Circle A and C."),
    ],
    youdo=[
        dict(stars=1, prompt="Each side is 3 cm. Find the perimeter.", svg=rect_lab(3, 3, "3 cm", "3 cm", "3 cm", "3 cm", ticks=[1, 1, 1, 1]),
             work=fr("3 + 3 + 3 + 3 = {B} cm"), a="12 cm"),
        dict(stars=1, prompt="Find the perimeter.", svg=grid_shape([(1, 1), (1, 2), (2, 1), (2, 2)], 4, 4, unit=U), work=fr("Perimeter = {B} cm"), a="8 cm"),
        dict(stars=1, wide=True, prompt="Circle the closed shape.", svg=labeled([open_closed("pentagon", s=100), open_closed("L", s=100, gap=False),
                                                                              open_closed("triangle", s=100)], gap=50),
             work=choices(["A", "B", "C"]), a="B"),
        dict(stars=2, prompt="Find the perimeter. Add all the sides.", svg=rpoly([(0, 0), (0, 4), (3, 4)], ["4 cm", "3 cm", "5 cm"], scale=60, fs=30),
             work=fr("Perimeter = {B} cm"), a="12 cm (4 + 3 + 5)"),
        dict(stars=2, prompt="Find the perimeter.", svg=grid_shape([(1, c) for c in range(1, 5)] + [(2, c) for c in range(1, 5)], 4, 6, unit=U),
             work=fr("Perimeter = {B} cm"), a="12 cm (4 + 2 + 4 + 2)"),
        dict(stars=2, wide=True, prompt="Majid counts the squares inside. He says the perimeter is 6 cm. Is Majid right? Explain.",
             svg=grid_shape([(1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (2, 3)], 4, 5, cell=56, unit=U), work=yes_no() + fr("Perimeter = {B} cm") + lines(1),
             a="No. Majid counted the inside. Count the edge: 10 cm."),
        dict(stars=3, prompt="A garden is a rectangle. It is 6 m long and 4 m wide. Sara walks all the way around it. How far does she walk?",
             work=True, a="6 + 4 + 6 + 4 = 20 m"),
        dict(stars=3, prompt="This shape has a perimeter of 8 cm. Draw a different shape with a perimeter of 8 cm.",
             svg=W(grid_shape([(1, 1), (1, 2), (1, 3)], 4, 8, unit=U)), work="", a="For example a square of 2 by 2 squares (2 + 2 + 2 + 2 = 8 cm)."),
    ],
    exit=[
        dict(wide=True, prompt="Each side is 4 cm. Find the perimeter.", svg=rect_lab(4, 4, "4 cm", "4 cm", "4 cm", "4 cm", ticks=[1, 1, 1, 1], maxh=120),
             work=fr("Perimeter = {B} cm"), a="16 cm (4 + 4 + 4 + 4)"),
        dict(wide=True, prompt="Why does an open shape have no perimeter? Complete.", work=fr("An open shape has a {B}.") + fr("You cannot go all the way {B}."),
             a="gap. around."),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 10 · What is perimeter?"
L["guide_url"] = "https://drive.google.com/file/d/1o9Lgh-Po6o53JBvLVDTcdQ-qUCFPB7O4/view"
L["guide"] = guide(
    one="Perimeter is the total distance all the way around the edge of a closed shape: “Perimeter is the total length around the edge. This shape is closed, so it has a perimeter.”",
    dnm="only a closed shape has a perimeter; perimeter is the edge, not the space inside.",
    model="Finger-trace the outline, lay a string around the edge, count the sides of the squares along the edge on squared paper.",
    avoid="Counting or shading the squares inside (that is area, later). A “side × 4” rule: this step is what perimeter is, not a formula.",
    strands=[], checks=["6 + 6 = 12.", "A rectangle has 4 sides.", "A pentagon has 5 sides."],
    gate="if “closed or open” is not secure, stay here. Sort a few shape cards into closed and open before starting.",
    vocab=[("perimeter", "the length all the way around"), ("sides", "the straight edges of a shape"), ("closed", "no gaps")],
    words=["“Trace all the way around the edge with your finger.”", "“Is the shape closed? Then it has a perimeter.”",
           "“Add all the sides: that total is the perimeter.”", "“Count the squares along the edge, not inside.”"],
    routine="Is it closed? → trace the edge back to the start → lay the string → count or add the sides → say the perimeter with its unit.",
    route=["Open or closed: only B has a perimeter.", "A square of 2 cm sides: 2 + 2 + 2 + 2 = 8 cm.", "On squared paper: count each side on the edge once: 10 cm."],
    ido_watch=["<b>Counts the squares inside:</b> “Perimeter is the edge only. Trace the outline.”", "<b>Gives an open shape a perimeter:</b> “Is there a gap? Then no perimeter.”"],
    talk="A traces the edge and says “all the way around”. B counts or adds the sides. Swap.",
    wedo_watch=["<b>Misses a corner square's second side:</b> “Corner squares touch the edge on 2 sides.”", "<b>Skips a side:</b> “Start at a dot. Stop back at the dot.”"],
    stuck="Lay a string around the shape, then straighten it on a ruler to see the total length.",
    indep="Check every student's first ★ problem within 2 minutes. Squared paper, string and rulers on the tables.",
    skip="Protect: trace the edge, say “perimeter”, count or add round the edge. Leave ★★★ 8 (draw your own shape) until counting is secure.",
    exits=["A square with 4 cm sides: 16 cm. Adds every side.", "An open shape has a gap: you cannot go all the way around."],
    show="Display one closed and one open shape. “Which has a perimeter? Trace it. What does perimeter mean?”",
    stems="“The perimeter is the length all the way around.” “It is closed, so it has a perimeter.” “2 + 2 + 2 + 2 = 8, so the perimeter is 8 cm.”",
    support="String, rulers, squared paper, shape cards (open and closed).")
L["learn_guide"] = gd(intro="In this part we learn 3 words: perimeter, sides and closed.",
                      point="Perimeter is a length: the whole way around the edge. Only a closed shape has one, because we must get back to the start.",
                      ell="Gesture: trace a big rectangle in the air while saying “perimeter”. Frame: “Perimeter is the total length around the edge.”",
                      student="“Perimeter is the total length around the edge.” Choral, partner, alone.",
                      tier2="Lay a string around a book. Straighten it on a ruler: that length is the perimeter.")
finish_warm(L, [
    wcalc("5 + 5 + 5 + 5 =", "20", "Add", "fluency"),
    Wm(big("Double 30 = {B}"), "60", "Double 30 = ___", "Doubling", "last month"),
    Wm(f'Is 47 odd or even? Circle.{choices(["odd", "even"])}', "odd", "Is 47 odd or even?", "Odd and even", "last month"),
    Wm(big("82 cm − 40 cm = {B} cm"), "42 cm", "82 cm − 40 cm = ___ cm", "Subtract lengths", "last week"),
], "Counters for boxes 1 and 2; a hundred square for box 3; base 10 for box 4.")

N = note
attach(L, {
    "prereq": [
        N("In this problem we add 2 equal sides.", "Double 6 is 12: two sides of 6 cm make 12 cm.", "Frame: “6 + 6 = 12.”", "Count on from 6 with fingers.",
          "Writing 11. Response: “Start at 6. Count on 6 more.”", tools=[GRID(8, 4)]),
        N("In this problem we count the sides of a rectangle.", "A rectangle has 4 straight sides.", "Point and count: “1 side, 2 sides ...”",
          "Put a dot on each side as you count.", "Counting corners and sides together (8). Response: “Sides are the straight edges.”", tools=[RC]),
        N("In this problem we count the sides of a pentagon.", "A pentagon has 5 sides.", "Frame: “A pentagon has ___ sides.”",
          "Dot each side, then count the dots.", "Counting a side twice. Response: “Start at a dot. Stop when you get back.”",
          stuck="Gate: if students cannot find each side once, practice dotting sides before perimeter.", tools=[{"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}]),
    ],
    "ido": [
        N("In this problem we find which shape has a perimeter.", "Only a closed shape has a perimeter: we can go all the way around.", "Gesture: trace in the air. Frame: “It is closed, so it has a perimeter.”",
          "Trace both shapes with a finger on the sheet.", "Circling A. Response: “Trace A. Can you get back to the start?”",
          steps="1. Trace A: there is a gap. 2. Trace B: back to the start. 3. B is closed. 4. Circle B.", student="“B is closed, so it has a perimeter.”", tools=[SQ]),
        N("In this problem we add the 4 sides of a square.", "Go all the way around: 2 + 2 + 2 + 2 = 8 cm.", "Frame: “2 + 2 + 2 + 2 = 8, so the perimeter is 8 cm.”",
          "4 sticks of 2 cm: lay them in a square, count along.", "Adding only 2 sides (4). Response: “Go all the way around: 4 sides.”",
          steps="1. Start at a corner. 2. Say each side: 2, 2, 2, 2. 3. Add: 8. 4. Write cm.", tools=[SQ]),
        N("In this problem we count the edge on squared paper.", "Each side of a square on the edge is 1 cm. Count them once: 10 cm.", "Frame: “I counted the sides around the edge.”",
          "Put a dot on each side as you count. Stop at the first dot.", "Counting the 6 squares inside. Response: “Edge only, not inside.”",
          steps="1. Start at a corner. 2. Dot each side on the thick edge. 3. Count the dots: 10. 4. Perimeter 10 cm.", tools=[GRID(5, 4)]),
    ],
    "wedo": [
        N("In this problem we add the sides of a rectangle.", "5 + 3 + 5 + 3 = 16 cm. Opposite sides match.", "Frame: “The perimeter is ___ cm.”",
          "Check off each side as you add it.", "Adding 5 + 3 = 8 only. Response: “4 sides: trace all the way around.”", tools=[RC]),
        N("In this problem we count the edge of an L shape.", "Corner squares touch the edge on 2 or 3 sides. Count every side once: 10 cm.", "Frame: “I count the sides on the edge.”",
          "Dot the sides. Use a different color at the corners.", "Counting squares (4). Response: “Count the sides on the thick line.”", tools=[GRID(5, 4)]),
        N("In this problem we circle all the closed shapes.", "A and C are closed. B and D have gaps.", "Read “circle all”: more than one answer.",
          "Trace each shape with a finger: gap or no gap?", "Circling only one. Response: “All means every closed shape.”", tools=[SQ]),
    ],
    "youdo": [
        N("In this problem we add the 4 sides of a square.", "3 + 3 + 3 + 3 = 12 cm.", "Frame: “The perimeter is ___ cm.”", "Check off each side as you add.",
          "Adding 2 sides (6). Response: “A square has 4 sides.”", steps="1. Write 3 for each side. 2. Add: 3, 6, 9, 12. 3. Write cm.",
          tell="“Go all the way around. Use every side.”", tools=[SQ]),
        N("In this problem we count the edge of a square on squared paper.", "2 + 2 + 2 + 2 = 8 cm.", "Frame: “I counted ___ sides.”",
          "Dot each side on the edge.", "Writing 4 (the squares). Response: “Count the edge, not the squares.”",
          steps="1. Start at a corner. 2. Dot each side on the thick edge. 3. Count: 8. 4. Write cm.", tell="“Count the sides on the thick line.”", tools=[GRID(4, 4)]),
        N("In this problem we find the closed shape.", "Only B has no gap.", "Read the word “closed”: no gaps.", "Trace each with a finger.",
          "Circling A. Response: “Look for the gap.”", steps="1. Trace A. 2. Trace B. 3. Trace C. 4. Circle the one with no gap.",
          tell="“Closed means you get back to the start.”", tools=[SQ]),
        N("In this problem we add the sides of a triangle.", "4 + 3 + 5 = 12 cm.", "Frame: “The perimeter is ___ cm.”", "Check off each side as you add it.",
          "Adding only 2 sides. Response: “A triangle has 3 sides.”", steps="1. Find the 3 sides. 2. Add: 4 + 3 = 7. 3. 7 + 5 = 12. 4. Write cm.",
          tell="“Count the sides first: how many?”", tools=[TR]),
        N("In this problem we count the edge of a rectangle.", "4 + 2 + 4 + 2 = 12 cm.", "Frame: “I counted the sides on the edge.”",
          "Dot the sides; count the long sides, then the short sides.", "Writing 8 (the squares). Response: “Sides on the edge.”",
          steps="1. Count the top: 4. 2. The side: 2. 3. The bottom: 4. 4. The other side: 2. 5. Add: 12.", tell="“Do not count inside.”", tools=[GRID(6, 4)]),
        N("In this problem we check Majid's answer and explain.", "Majid counted the squares inside (area). The edge is 10 cm.", "Frame: “Majid is not right because ___.”",
          "Dot the edge, then compare with Majid's count.", "Agreeing with Majid. Response: “Perimeter is the edge, not inside.”",
          steps="1. Count the edge: 10. 2. Majid says 6. 3. Majid counted squares inside. 4. Explain.", tell="“Perimeter is around the edge.”",
          reveals="Separates perimeter from the space inside.", tools=[GRID(5, 4)]),
        N("In this problem we find how far Sara walks around a garden.", "Around means all 4 sides: 6 + 4 + 6 + 4 = 20 m.", "Frame: “Sara walks ___ m.”",
          "Draw the rectangle on the grid. Write 6 or 4 on each side.", "Adding 6 + 4 = 10. Response: “All the way around: 4 sides.”",
          steps="1. Draw a rectangle. 2. Label: 6, 4, 6, 4. 3. Add: 20. 4. Write m.", tell="“Draw it first. Label every side.”", tools=[RC]),
        N("In this problem we draw a shape with a perimeter of 8 cm.", "Many shapes work: a 2 by 2 square has 2 + 2 + 2 + 2 = 8.", "Frame: “My shape has a perimeter of 8 cm.”",
          "Give 8 short sticks to lay on the grid first.", "Drawing 8 squares (area). Response: “8 sides on the edge, not 8 squares.”",
          steps="1. Draw a shape on the lines. 2. Count the edge. 3. Change it until the edge is 8.", tell="“Count the edge of your shape.”", tools=[GRID(8, 4)]),
    ],
    "exit": [
        N("In this problem we find the perimeter of a square.", "4 + 4 + 4 + 4 = 16 cm.", "Read it aloud.", "Allow tick marks on each side.",
          "Writing 8 (2 sides). Note it; reteach “all the way around”.", reveals="Adds every side of the boundary."),
        N("In this problem we explain why an open shape has no perimeter.", "It has a gap: you cannot go all the way around.", "Read the frames aloud.",
          "Show an open shape to trace.", "Leaving it blank. Note it; trace an open shape together.", reveals="Uses the closed rule and the meaning of perimeter."),
    ],
})

L["student_intro"] = "In this lesson we will learn what perimeter is. Perimeter is the distance all the way around a shape."


# ---- 27 Nov (new design): Visual / concrete support card on every problem; warm-up wording and tools (pre-loaded)
from defs._yb34s import S, add_support, warm_guides, BUN, SHAPE, TILES
from defs._yb34 import RULER, BAR_PW

add_support(L, {
    "prereq": [
        S(["Put 6 counters in a ten frame and 6 in another.", "Fill the first frame: 10 and 2 more is 12."], ["Draw 2 rows of 6 dots.", "Count them all: 12."],
          "“Double 6 is 12.”", [{"k": "tenframe", "count": 6, "count2": 6, "frames": 2}]),
        S(["Hold a rectangle card.", "Run a finger along each side and count: 4."], ["Trace each side of a rectangle in a new color.", "Count the colors: 4."],
          "“A side is a straight edge.”", [SHAPE("rectangle")]),
        S(["Hold a pentagon card.", "Put a cube on each side. Count the cubes: 5."], ["Draw a pentagon.", "Number each side 1 to 5."],
          "“A pentagon has 5 sides.”", [SHAPE("pentagon")]),
    ],
    "ido": [
        S(["Make shape A and shape B with string on the table.", "Walk a toy car around each one.", "A has a gap: the car falls off."], ["Trace each shape with a finger.", "Circle the gap in A."],
          "“Closed: you can go all the way around.”", [GRID(8, 4)]),
        S(["Make a square with 4 straws of 2 cm.", "Lay the straws in a line and measure: 8 cm."], ["Draw the square. Write 2 cm on every side.", "Count on: 2, 4, 6, 8."],
          "“Go all the way around. Add every side.”", [SHAPE("square"), RULER(0, 8, 10)]),
        S(["Build the shape with 6 square tiles.", "Put a small counter on each edge of a tile on the outside.", "Count the counters: 10."], ["Put a dot on each square side along the thick edge.", "Count the dots: 10."],
          "“Count the edge, not the squares inside.”", [TILES(3, 2), GRID(5, 4)]),
    ],
    "wedo": [
        S(["Make the rectangle with straws of 5, 3, 5 and 3 cm.", "Lay them in a line and measure: 16 cm."], ["Trace each side and say it: 5, 3, 5, 3.", "Add: 5 + 5 = 10, 3 + 3 = 6, 16."],
          "“Add all 4 sides.”", [SHAPE("rectangle"), RULER(0, 16, 20)]),
        S(["Build the shape with 4 square tiles.", "Put a counter on each outside edge. Count: 10."], ["Put a dot on each square side on the edge.", "Corner squares have 2 or 3 dots."],
          "“Count every side on the outside edge.”", [TILES(3, 2), GRID(5, 4)]),
        S(["Make the 4 shapes with string.", "Walk a finger around each one. Stop at a gap."], ["Trace each shape.", "Put a cross on each gap. Circle the shapes with no cross."],
          "“No gap: closed. It has a perimeter.”", [SHAPE("triangle"), SHAPE("pentagon")]),
    ],
    "youdo": [
        S(["Make a square with 4 straws of 3 cm.", "Lay them in a line and measure: 12 cm."], ["Write 3 cm on every side.", "Count on: 3, 6, 9, 12."],
          "“4 sides of 3 cm.”", [SHAPE("square"), RULER(0, 12, 15)]),
        S(["Build a 2 by 2 square with tiles.", "Put a counter on each outside edge. Count: 8."], ["Put a dot on each square side on the edge.", "Count the dots: 8."],
          "“Count the edge, not the inside.”", [TILES(2, 2), GRID(4, 4)]),
        S(["Make the 3 shapes with string.", "Walk a finger around each. Which one has no gap?"], ["Trace each shape. Cross each gap.", "Circle the shape with no cross."],
          "“Closed means no gaps.”", [SHAPE("pentagon"), SHAPE("triangle")]),
        S(["Make the triangle with straws of 4, 3 and 5 cm.", "Lay them in a line and measure: 12 cm."], ["Trace each side and say it.", "Add: 4 + 3 + 5 = 12."],
          "“A triangle has 3 sides. Add all 3.”", [SHAPE("right triangle"), RULER(0, 12, 15)]),
        S(["Build a 4 by 2 rectangle with tiles.", "Put a counter on each outside edge. Count: 12."], ["Dot each square side on the edge.", "4 + 2 + 4 + 2 = 12."],
          "“Count the top, the side, the bottom, the other side.”", [TILES(4, 2), GRID(6, 4)]),
        S(["Build the shape with 6 tiles.", "Count the tiles: 6. Count the counters on the edge: 10."], ["Dot each square side on the edge: 10.", "6 is the inside, not the edge."],
          "“Perimeter is the edge, not the inside.”", [TILES(3, 2), GRID(5, 4)]),
        S(["Walk around a rectangle drawn on the floor.", "Say each side: 6, 4, 6, 4."], ["Draw the garden. Write 6 m and 4 m on all 4 sides.", "Add: 6 + 6 = 12, 4 + 4 = 8, 20."],
          "“All the way around: 4 sides.”", [SHAPE("rectangle")]),
        S(["Make a shape with 4 square tiles in a 2 by 2 block.", "Count the counters on the edge: 8."], ["Draw a 2 by 2 square on the grid.", "Dot each side on the edge: 8."],
          "“A different shape can have the same perimeter.”", [TILES(2, 2), GRID(8, 4)]),
    ],
    "exit": [
        S(["Make a square with 4 straws of 4 cm.", "Lay them in a line and measure: 16 cm."], ["Write 4 cm on every side.", "Count on: 4, 8, 12, 16."],
          "“4 sides of 4 cm.”", [SHAPE("square"), RULER(0, 16, 20)]),
        S(["Make an open shape with string.", "Walk a finger around: it stops at the gap."], ["Draw an open shape. Circle the gap."],
          "“An open shape has a gap. You cannot go all the way around.”", [SHAPE("rectangle")]),
    ],
})

warm_guides(L, [
    dict(intro="In this box we add four 5s.", steps=["5 + 5 = 10.", "10 + 5 = 15.", "15 + 5 = 20."],
         point="Count in 5s: 5, 10, 15, 20.", ell="Frame: “5 + 5 + 5 + 5 = 20.”", tier2="Hold up 4 hands. Count the fingers in 5s.",
         watch="Writing 25 (counted 5 fives). Response: “How many 5s? Touch each one.”", tools=[{"k": "equalgroups", "groups": 4, "each": 5, "total": 20, "item": "counters"}],
         support=S(["Make 4 groups of 5 counters.", "Count in 5s: 5, 10, 15, 20."], ["Draw 4 circles with 5 dots each.", "Count in 5s."],
                   "“4 fives make 20.”", [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20, "item": "counters"}])),
    dict(intro="In this box we double 30.", steps=["30 is 3 tens.", "Double 3 tens is 6 tens.", "Write 60."],
         point="Double 30 is 30 + 30 = 60.", ell="Frame: “Double 30 is 60.”", tier2="Lay out 3 rods, then 3 more rods.",
         watch="Writing 6. Response: “6 what? 6 tens.”", tools=[BUN(60)],
         support=S(["Lay out 3 rods. Lay out 3 more.", "Count in 10s: 60."], ["Draw 3 sticks and 3 more sticks.", "Count in 10s: 60."],
                   "“3 tens and 3 tens is 6 tens.”", [BUN(60)])),
    dict(intro="In this box we say if 47 is odd or even.", steps=["Look at the ones digit: 7.", "7 is odd.", "Circle odd."],
         point="The ones digit tells odd or even: 7 is odd, so 47 is odd.", ell="Frame: “47 is odd.”", tier2="Make 7 counters in pairs. 1 is left over.",
         watch="Circling even. Response: “Pair up 7 counters. Is one left over?”", tools=[{"k": "hundred", "multiples": 2}],
         support=S(["Make 7 with counters in pairs.", "1 counter has no partner: odd."], ["Draw 7 dots in pairs.", "Circle the dot with no partner."],
                   "“One left over means odd.”", [{"k": "counters", "n": 7, "rows": 2}])),
    dict(intro="In this box we take away 4 tens.", steps=["Same unit: cm.", "8 tens take away 4 tens is 4 tens.", "The ones stay 2: 42 cm."],
         point="82 − 40 = 42: only the tens change.", ell="Frame: “82 cm − 40 cm = 42 cm.”", tier2="Build 82 with base 10. Take away 4 rods.",
         watch="Writing 78 (took 4 ones). Response: “40 is 4 tens.”", tools=[BUN(82), BAR_PW(82, [40, "?"], "cm")],
         support=S(["Build 82 with rods and cubes.", "Take away 4 rods. Count: 42."], ["Draw 8 sticks and 2 dots.", "Cross out 4 sticks."],
                   "“Only the tens change.”", [BUN(42)])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Perimeter is Grade 3 (3.MD.D.8)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 + 5 + 5 + 5 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20, 'item': 'counters'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
        dict(mode='hold_up', card='word', prompt='Show the card: odd or even?', choices=['odd', 'even'], answer='odd', correct_when='Shows odd: odd', tool={'k': 'hundred', 'multiples': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 82 cm − 40 cm with your number cards.', choices=[41, 42, 43], answer=42, correct_when='Shows 42 cm (the number cards): 42 cm', tool={'k': 'bundles', 'tens': 8, 'ones': 2}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 6 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'grid', 'cols': 8, 'rows': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 sides (fingers or the 4 card): 4 sides', tool={'k': 'shapes2d', 'shape': 'rectangle', 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 sides (fingers or the 5 card): 5 sides', tool={'k': 'shapes2d', 'shape': 'pentagon', 'show': ['sides']}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): B. It is closed. A has a gap.', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 2 + 2 + 2 + 2 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 cm', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 cm (fingers or the 10 card): 10 cm (3 + 2 + 3 + 2)', tool={'k': 'grid', 'cols': 5, 'rows': 4}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 + 3 + 5 + 3 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16 cm', tool={'k': 'shapes2d', 'shape': 'rectangle', 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 cm (fingers or the 10 card): 10 cm', tool={'k': 'grid', 'cols': 5, 'rows': 4}),
        dict(mode='point', prompt='Point to all of them.', correct_when='Points to A and C (they are closed)', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides']}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 + 3 + 3 + 3 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12 cm', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 cm (fingers or the 8 card): 8 cm', tool={'k': 'grid', 'cols': 4, 'rows': 4}),
        dict(mode='point', prompt='Point to the closed shape.', correct_when='Points to B', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 cm (the number cards): 12 cm (4 + 3 + 5)', tool={'k': 'shapes2d', 'shape': 'right triangle', 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 cm (the number cards): 12 cm (4 + 2 + 4 + 2)', tool={'k': 'grid', 'cols': 6, 'rows': 4}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Majid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Majid counted the inside. Count the edge: 10 cm.', tool={'k': 'grid', 'cols': 5, 'rows': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 m (the number cards): 6 + 4 + 6 + 4 = 20 m', tool={'k': 'shapes2d', 'shape': 'rectangle', 'show': ['sides']}),
        dict(mode='build', prompt='Use the grid to show a different shape with a perimeter of 8 cm.', correct_when='Builds it: For example a square of 2 by 2 squares (2 + 2 + 2 + 2 = 8 cm).', tool={'k': 'grid', 'cols': 8, 'rows': 4}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 cm (the number cards): 16 cm (4 + 4 + 4 + 4)'),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): gap. around.'),
    ],
})
