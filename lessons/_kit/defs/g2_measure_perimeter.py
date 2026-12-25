"""G2 · Measure perimeter.
Sources: WRM Y3 Spring Block 2 (Length and perimeter) Step 11 teaching slides, worksheet and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn (defs/_yb34.py): rectangles with a cm ruler under the bottom side and one up the
left side (0 at the corner), so the side lengths are read from the rulers on any printer; squares with equal-side tick marks.
Real measuring is done on real objects (a sticky note, an eraser) with the students' own rulers. Measure each side,
then add; equal sides measured once. No formula yet.
Built by year batch yb34 in the new design (warm4, intros, tools, calc cells, test formats, work areas)."""
from defs._yb34 import (lines, yes_no, Wm, wcalc, big, fr, frs, choices, mc, tf_rows, rect_lab, rect_rulers, grid_shape,
                        note, attach, guide, gd, finish_warm, GRID, RULER, W)
from defs._yb16 import on_ruler

U = "= 1 cm"
SQ = {"k": "shapes2d", "shape": "square", "show": ["sides"]}
RC = {"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}


def draw_grid(cols=8, rows=5):
    return W(grid_shape([], rows, cols, cell=40, unit=U))


L = dict(
    id="G2_Measure_perimeter", warm_h=30, check_h=46,
    tools=["ruler", "shapes2d", "grid"],
    grade="Grade 2",
    title="Measure perimeter",
    ican="I can measure each side of a shape. I add the sides to find the perimeter.",
    ccss="2.MD.A.1, 3.MD.D.8",
    wrm="WRM Year 3 · Spring Block 2 · Step 11",
    prereq=[
        dict(q=fr("A square has {B} sides."), a="4 sides", slide="How many sides does a square have?"),
        dict(q=big("22 + 22 ="), a="44", slide="22 + 22 = ___", calc=True),
        dict(q=f'A ruler: where do you start? Circle.{choices(["0", "1"])}', a="0", slide="Where do you start measuring on a ruler: 0 or 1?"),
    ],
    intro=dict(
        vocab=[("measure", "find the length with a ruler"), ("side", "one straight edge of a shape"), ("total", "all the sides added together")],
        svg=rect_rulers(6, 4),
        rule="Line up 0 with the end of a side. Read the cm. Measure every side. Add all the sides.",
        stem="I measured each side and added them.",
    ),
    ido=[
        dict(wide=True, prompt="Read the rulers. Find the perimeter of the rectangle.", svg=rect_rulers(6, 4),
             work=frs("6 + 4 + 6 + 4 = {B} cm"), a="20 cm",
             notes="SAY: “The bottom ruler starts at 0 at the corner. It ends at 6: 6 cm. The side ruler ends at 4: 4 cm.” “Opposite sides are the same: 6, 4, 6, 4.” 10 + 10 = 20 cm."),
        dict(prompt="All the sides of the square are 6 m. Find the perimeter.", svg=rect_lab(6, 6, "6 m", None, None, None, ticks=[1, 1, 1, 1], maxh=140),
             work=fr("6 + 6 + 6 + 6 = {B} m"), a="24 m",
             notes="ASK: “Do we need to measure every side? How do you know?” The marks show the sides are equal. 6, 12, 18, 24 m."),
    ],
    wedo=[
        dict(wide=True, prompt="Read the rulers. Find the perimeter.", svg=rect_rulers(5, 3), work=fr("Perimeter = {B} cm"), a="16 cm (5 + 3 + 5 + 3)",
             notes="Partners: A reads the bottom ruler (5 cm), B reads the side ruler (3 cm). Both say “5, 3, 5, 3”. 16 cm."),
        dict(prompt="Use your ruler. Measure each side of a sticky note. Find the perimeter.", work=frs("Side: {B} cm", "Side: {B} cm", "Perimeter: {B} cm"),
             a="A small sticky note: about 8 cm each side, 8 + 8 + 8 + 8 = 32 cm (answers vary).",
             notes="Model 0 at the corner. Students measure 2 sides, then say: “Opposite sides are the same.” Add all 4 sides."),
        dict(prompt="Faisal measures a rectangle. Faisal says the top is 8 cm and the bottom is 6 cm. Can Faisal be right? Explain.",
             work=yes_no() + lines(1), a="No. Opposite sides of a rectangle are equal. Measure again.",
             notes="ASK: “What do we know about opposite sides of a rectangle?” They are equal. “Faisal did not start at 0. Measure again.”"),
        dict(prompt="A square has sides of 4 cm. Find the perimeter. Circle it.", work=mc(["8 cm", "12 cm", "16 cm", "4 cm"]), a="c) 16 cm",
             notes="ASK: “How many sides? All the same?” 4 + 4 + 4 + 4 = 16. Why not 8? 8 adds only 2 sides."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Read the rulers. Find the perimeter.", svg=rect_rulers(4, 2), work=fr("Perimeter = {B} cm"), a="12 cm (4 + 2 + 4 + 2)"),
        dict(wide=True, stars=1, prompt="All the sides are equal. Read the ruler. Find the perimeter.", svg=rect_rulers(3, 3, square=True),
             work=fr("Perimeter = {B} cm"), a="12 cm (3 + 3 + 3 + 3)"),
        dict(stars=1, prompt="Add the sides.", work=big("7 + 3 + 7 + 3 ="), a="20", calc=True),
        dict(stars=2, prompt="A rectangle is 8 cm long and 5 cm wide. Find the perimeter.", work=True, a="8 + 5 + 8 + 5 = 26 cm"),
        dict(stars=2, prompt="Use your ruler. Measure your eraser. Find the perimeter.", work=frs("Length: {B} cm", "Width: {B} cm", "Perimeter: {B} cm"),
             a="Answers vary: length + width + length + width."),
        dict(stars=2, prompt="Circle True or False for each one.", work=tf_rows("A square with 5 cm sides has a perimeter of 20 cm.", "A 6 cm by 2 cm rectangle has a perimeter of 8 cm."),
             a="True. False (6 + 2 + 6 + 2 = 16 cm)."),
        dict(stars=3, prompt="Draw a square with a perimeter of 12 cm.", svg=draw_grid(8, 5), work=fr("Each side is {B} cm."), a="3 cm"),
        dict(stars=3, prompt="Draw 2 different rectangles. Each has a perimeter of 12 cm.", svg=draw_grid(10, 6), work="",
             a="For example 1 by 5, 2 by 4 (or a 3 by 3 square)."),
    ],
    exit=[
        dict(wide=True, prompt="Read the rulers. Find the perimeter.", svg=rect_rulers(5, 2), work=fr("Perimeter = {B} cm"), a="14 cm (5 + 2 + 5 + 2)"),
        dict(wide=True, prompt="A square has a perimeter of 16 cm. How long is one side?", work=fr("One side is {B} cm."), a="4 cm (4 + 4 + 4 + 4 = 16)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 11 · Measure perimeter"
L["guide_url"] = "https://drive.google.com/file/d/1Xwo3lN7o8Wzx4VJY462BXb1hvMRAzwCd/view"
L["guide"] = guide(
    one="To find a perimeter, measure every side with a ruler and add them all: “I measured each side and added them: 6 + 4 + 6 + 4 = 20 cm.”",
    dnm="0 lines up with the end of the side; measure every side once (check it off); opposite sides of a rectangle are equal.",
    model="A ruler laid along one side at a time (0 at the corner), the lengths written on the sides, then added.",
    avoid="Guessing lengths. A “× 4” or “2 × (l + w)” rule: that is the next step.",
    strands=[], checks=["A square has 4 sides.", "22 + 22 = 44.", "A ruler starts at 0."],
    gate="ruler use must be secure: 0 at the end of the side. If students start at 1 or at the ruler's edge, reteach 0 first.",
    vocab=[("measure", "find the length with a ruler"), ("side", "one straight edge"), ("total", "all the sides added")],
    words=["“Line up 0 with the corner.”", "“Read the cm at the other end.”", "“Check off each side as you measure it.”", "“Add all the sides.”"],
    routine="Line up 0 → read the cm → write it on the side → check it off → move around → add all the sides.",
    route=["Rectangle with rulers: 6, 4, 6, 4 = 20 cm.", "Square of 6 m: equal sides, 6 + 6 + 6 + 6 = 24 m.", "Then (You Do ★★★): draw a square with a given perimeter."],
    ido_watch=["<b>Starts at 1:</b> “Where is 0? Put 0 on the corner.”", "<b>Adds only 2 sides:</b> “Perimeter is all the sides: 4 of them.”"],
    talk="A measures and says the length. B writes it on the side and checks it. Swap for the next side.",
    wedo_watch=["<b>Opposite sides not equal (Faisal):</b> “Opposite sides of a rectangle are equal: measure again.”", "<b>Circles 8 cm:</b> “Count the sides you added.”"],
    stuck="Give the shape with 2 sides already labeled; the student finds the other 2 and adds.",
    indep="Check every student's first ★ problem within 2 minutes. Every student has a cm ruler, a sticky note and an eraser.",
    skip="Protect: measure from 0, write each side, add all sides. Leave ★★★ 8 (2 rectangles) for fast finishers.",
    exits=["Rulers 5 and 2: 14 cm. Reads lengths and adds all 4 sides.", "Square, perimeter 16 cm: one side 4 cm. Works back from the total."],
    show="Show a ruler laid from 1, not 0. “What did they do? What is the real length?”",
    stems="“I measured each side and added them.” “The opposite sides are the same.” “The perimeter is ___ cm.”",
    support="cm rulers, sticky notes, erasers, squared paper, a shape with sides labeled.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: measure, side and total.",
                      point="The perimeter is all the side lengths added. A ruler gives each length; 0 must sit on the corner.",
                      ell="Gesture: slide a finger along one side for “side”. Frame: “I measured each side and added them.”",
                      student="“I measured each side and added them.” Choral, partner, alone.",
                      tier2="Measure a real sticky note together: one side at a time, a tick mark on each.")
finish_warm(L, [
    wcalc("7 + 7 =", "14", "Doubles", "fluency"),
    Wm(big("36 cm + 20 cm = {B} cm"), "56 cm", "36 cm + 20 cm = ___ cm", "Add lengths", "last week"),
    Wm(big("5, 10, 15, {B}"), "20", "5, 10, 15, ___", "Count in 5s", "last month"),
    Wm(f'Is 63 odd or even? Circle.{choices(["odd", "even"])}', "odd", "Is 63 odd or even?", "Odd and even", "last month"),
], "A double ten frame for box 1; base 10 for box 2; a hundred square for boxes 3 and 4.")

N = note
attach(L, {
    "prereq": [
        N("In this problem we say how many sides a square has.", "A square has 4 equal sides.", "Frame: “A square has 4 sides.”",
          "Dot each side of a square card.", "Writing 2. Response: “Trace it. Count every side.”", tools=[SQ]),
        N("In this problem we double 22.", "22 + 22 = 44: 2 tens + 2 tens, 2 ones + 2 ones.", "Frame: “22 + 22 = 44.”",
          "Base 10: build 22 two times.", "Writing 4 or 404. Response: “Tens with tens, ones with ones.”", tools=[GRID(8, 4)]),
        N("In this problem we say where to start on a ruler.", "We start at 0: the length is the space from 0 to the end.", "Frame: “I start at 0.”",
          "Put a real ruler on a pencil: line up 0 with the tip.", "Circling 1. Response: “From 1 to 2 is only 1 cm. Start at 0.”",
          stuck="Gate: if 0 on the ruler is not secure, reteach measuring before the lesson.", tools=[RULER(0, 5, 10, "pencil")]),
    ],
    "ido": [
        N("In this problem we read 2 rulers and add the sides.", "Bottom 6 cm, side 4 cm; opposite sides match: 6 + 4 + 6 + 4 = 20 cm.", "Frame: “The bottom is ___ cm. The side is ___ cm.”",
          "Point to 0 on each ruler, then to the end.", "Reading the end of the ruler strip, not the corner. Response: “Read where the side ends.”",
          steps="1. Find 0 at the corner. 2. Read the bottom: 6 cm. 3. Read the side: 4 cm. 4. Write all 4 sides. 5. Add: 20 cm.",
          student="“I measured each side and added them.”", tools=[RULER(0, 6, 10, "stick"), RC]),
        N("In this problem we use equal sides.", "The marks show 4 equal sides: measure one, use it 4 times. 24 m.", "Frame: “All the sides are the same.”",
          "Write 6 m on every side first.", "Writing 6 m. Response: “That is one side. Perimeter is all 4.”",
          steps="1. Read one side: 6 m. 2. The marks: all equal. 3. Add 4 sides: 6, 12, 18, 24. 4. Write m.", tools=[SQ]),
    ],
    "wedo": [
        N("In this problem we read the rulers and find the perimeter.", "5 + 3 + 5 + 3 = 16 cm.", "Frame: “The perimeter is ___ cm.”",
          "Write each length on its side before adding.", "Adding 5 + 3 only (8). Response: “4 sides: say all 4.”", tools=[RULER(0, 5, 10, "stick"), RC]),
        N("In this problem we measure a real sticky note.", "Measure from 0 at the corner. Add all 4 sides.", "Frame: “I measured each side and added them.”",
          "Hold the ruler with the student; mark 0 with a finger.", "Starting at 1. Response: “Where is 0?”", tools=[RULER(0, 8, 15, "stick")]),
        N("In this problem we check Faisal's measuring.", "Opposite sides of a rectangle are equal, so 8 and 6 cannot both be right.", "Frame: “Faisal is not right because ___.”",
          "Fold a paper rectangle: the opposite sides match.", "Saying yes. Response: “Fold it. Are the top and bottom the same?”", tools=[RC]),
        N("In this problem we choose the perimeter of a square.", "4 + 4 + 4 + 4 = 16 cm: c).", "Read the 4 choices aloud.",
          "Write 4 on each side of a square sketch.", "Circling 8 cm (2 sides). Response: “How many sides did you add?”", tools=[SQ]),
    ],
    "youdo": [
        N("In this problem we read the rulers.", "4 + 2 + 4 + 2 = 12 cm.", "Frame: “The perimeter is ___ cm.”", "Write each length on its side.",
          "Adding 2 sides (6). Response: “All 4 sides.”", steps="1. Read the bottom: 4. 2. Read the side: 2. 3. Write all 4 sides. 4. Add: 12 cm.",
          tell="“Read where the side ends. Add all 4 sides.”", tools=[RULER(0, 4, 10, "stick")]),
        N("In this problem we find the perimeter of a square.", "One side 3 cm; 4 equal sides: 12 cm.", "Frame: “All the sides are ___ cm.”",
          "Write 3 on each side.", "Writing 3. Response: “That is one side. Add 4 sides.”", steps="1. Read the ruler: 3 cm. 2. All 4 sides are 3. 3. 3 + 3 + 3 + 3 = 12 cm.",
          tell="“The marks mean the sides are equal.”", tools=[SQ]),
        N("In this problem we add 4 sides.", "7 + 3 + 7 + 3 = 20. Pair the 7s and the 3s: 14 + 6.", "Frame: “7 + 7 = 14. 3 + 3 = 6.”",
          "Add the same numbers first.", "Writing 10 (2 sides). Response: “Add all 4 numbers.”", steps="1. 7 + 7 = 14. 2. 3 + 3 = 6. 3. 14 + 6 = 20.",
          tell="“Add the pairs first.”", tools=[GRID(10, 5)]),
        N("In this problem we find the perimeter from 2 lengths.", "The 2 sides we do not see are the same: 8 + 5 + 8 + 5 = 26 cm.", "Frame: “Opposite sides are the same.”",
          "Draw the rectangle on the grid. Label all 4 sides.", "Adding 8 + 5 = 13. Response: “A rectangle has 4 sides. Draw it.”",
          steps="1. Draw a rectangle. 2. Label 8, 5, 8, 5. 3. Add: 26 cm.", tell="“Draw it. Label every side.”", tools=[RC]),
        N("In this problem we measure a real eraser.", "Measure length and width from 0. Perimeter = length + width + length + width.", "Frame: “The length is ___ cm.”",
          "Mark 0 at the corner with a finger.", "Measuring only 2 sides for the perimeter. Response: “Add all 4 sides.”",
          steps="1. 0 at the corner. 2. Measure the length. 3. Measure the width. 4. Add all 4 sides.", tell="“0 at the corner every time.”", tools=[RULER(0, 6, 10, "stick")]),
        N("In this problem we check 2 sentences.", "5 + 5 + 5 + 5 = 20: True. 6 + 2 + 6 + 2 = 16, not 8: False.", "Teach: True = right. False = not right.",
          "Sketch each shape. Label the sides.", "Calling the second true. Response: “8 is only 2 sides. Add all 4.”",
          steps="1. Sketch the shape. 2. Label every side. 3. Add. 4. Same number? True. Not the same? False.", tell="“Check every side.”", tools=[SQ, RC]),
        N("In this problem we draw a square with a perimeter of 12 cm.", "4 equal sides make 12, so each side is 3 cm.", "Frame: “Each side is ___ cm.”",
          "Share 12 counters into 4 equal groups.", "Drawing 12 squares. Response: “12 is the edge.”",
          steps="1. 4 equal sides. 2. Try 3: 3 + 3 + 3 + 3 = 12. 3. Draw 3 along each side. 4. Check: 12.", tell="“Count the edge of your square.”", tools=[GRID(8, 5)]),
        N("In this problem we draw 2 rectangles with a perimeter of 12 cm.", "Length + width must be 6: 1 and 5, 2 and 4 (3 and 3 is a square).", "Frame: “My rectangle is ___ by ___.”",
          "Give 12 short sticks to build rectangles first.", "Making 12 squares. Response: “Count the edge, not the inside.”",
          steps="1. Draw a rectangle. 2. Count the edge. 3. Change it until it is 12. 4. Draw a different one.", tell="“Length and width add to 6.”", tools=[GRID(10, 6)]),
    ],
    "exit": [
        N("In this problem we read the rulers and add.", "5 + 2 + 5 + 2 = 14 cm.", "Read it aloud.", "Allow a finger on each ruler.",
          "Writing 7. Note it; reteach all 4 sides.", reveals="Reads lengths and adds all the sides."),
        N("In this problem we find one side of a square.", "4 equal sides make 16: 4 cm.", "Read it aloud.", "Allow 16 counters to share into 4.",
          "Writing 16 or 12. Note it; reteach equal sides.", reveals="Works back from a perimeter to a side."),
    ],
})

L["student_intro"] = "In this lesson we will measure each side of a shape. We add the sides to find the perimeter."


# ---- 27 Nov (new design): Visual / concrete support card on every problem; warm-up wording and tools (pre-loaded)
from defs._yb34s import S, add_support, warm_guides, BUN, SHAPE, TILES
from defs._yb34 import BAR_PW


def rr(w, h, sq=False):
    """support for reading the rulers of a w x h rectangle and adding the 4 sides."""
    p = 2 * (w + h)
    return S([f"Make the shape with straws or paper strips: {w}, {h}, {w}, {h} cm." if not sq else f"Make the square with 4 straws of {w} cm.",
              f"Lay the 4 straws in a line on a ruler: {p} cm."],
             ["Read each ruler from 0 to the end of the side.", "Write the length on every side. Add: " + " + ".join(str(x) for x in ([w, h, w, h])) + f" = {p}."],
             "“Start at 0. Read the end. Add every side.”", [RULER(0, w, 10, "stick"), SHAPE("square" if sq else "rectangle")])


add_support(L, {
    "prereq": [
        S(["Hold a square card.", "Put a cube on each side. Count: 4."], ["Draw a square. Number each side 1 to 4."], "“A square has 4 equal sides.”", [SHAPE("square")]),
        S(["Build 22 twice with base 10.", "Count the tens: 4. Count the ones: 4. 44."], ["Draw 2 sticks and 2 dots, twice.", "Count all: 44."],
          "“2 tens and 2 tens, 2 ones and 2 ones.”", [BUN(44)]),
        S(["Put a pencil on a ruler. Line up the end with 0.", "Read the number at the other end."], ["Draw a ruler. Circle the 0.", "Draw an arrow from 0 to the end of the pencil."],
          "“We start at 0, not 1.”", [RULER(0, 5, 10, "pencil")]),
    ],
    "ido": [rr(6, 4),
            S(["Mark a 6 m square on the playground with cones.", "Walk around it: 6, 12, 18, 24 steps of 1 m."], ["Draw the square. Write 6 m on all 4 sides.", "Count on: 6, 12, 18, 24."],
              "“4 equal sides of 6 m.”", [SHAPE("square"), BAR_PW("?", [6, 6, 6, 6], "m")])],
    "wedo": [rr(5, 3),
             S(["Line up 0 with one edge of the sticky note.", "Read the other edge. Do the next side.", "Add all 4 sides."], ["Draw the sticky note. Write each side you measure.", "Add the 4 sides."],
               "“Measure each side, then add them all.”", [RULER(0, 8, 15, "stick"), SHAPE("square")]),
             S(["Cut a paper rectangle. Fold it so the top meets the bottom.", "They match: the same length."], ["Draw a rectangle. Mark the top and bottom with the same tick mark.", "8 and 6 cannot both be right."],
               "“Opposite sides of a rectangle are equal.”", [SHAPE("rectangle")]),
             S(["Make a square with 4 straws of 4 cm.", "Lay them in a line on a ruler: 16 cm."], ["Draw the square. Write 4 cm on each side.", "Count on: 4, 8, 12, 16."],
               "“4 sides of 4 cm.”", [SHAPE("square"), RULER(0, 16, 20, "stick")])],
    "youdo": [rr(4, 2), rr(3, 3, sq=True),
              S(["Lay straws of 7, 3, 7 and 3 cm end to end.", "Measure them all: 20 cm."], ["Pair the 7s and the 3s.", "7 + 7 = 14, 3 + 3 = 6, 14 + 6 = 20."],
                "“Add pairs: 7 and 7, 3 and 3.”", [BAR_PW("?", [7, 3, 7, 3])]),
              S(["Make the rectangle with strips of 8, 5, 8 and 5 cm.", "Lay the strips end to end on a ruler: 26 cm."], ["Draw the rectangle on the grid. Label all 4 sides.", "8 + 8 = 16, 5 + 5 = 10, 26."],
                "“Draw it. Label every side. Add.”", [SHAPE("rectangle"), BAR_PW("?", [8, 5, 8, 5], "cm")]),
              S(["Line up 0 with one end of the eraser.", "Measure the length, then the width.", "Add length + width + length + width."], ["Draw the eraser. Write the length and width on all 4 sides.", "Add the 4 sides."],
                "“Opposite sides are equal. Add all 4.”", [RULER(0, 6, 10, "stick"), SHAPE("rectangle")]),
              S(["Row 1: make a square with 4 straws of 5 cm. Measure: 20 cm.", "Row 2: make 6, 2, 6, 2 cm. Measure: 16 cm."], ["Draw each shape. Label every side.", "Add the sides. Compare with the sentence."],
                "“Add all 4 sides, not 2.”", [SHAPE("square"), SHAPE("rectangle")]),
              S(["Take 12 cubes. Share them into 4 equal sides.", "Each side gets 3 cubes."], ["Draw a 3 by 3 square on the grid.", "Count the edge: 3 + 3 + 3 + 3 = 12."],
                "“4 equal sides make 12. Each side is 3.”", [{"k": "equalgroups", "groups": 4, "each": 3, "total": 12, "item": "cm"}, GRID(8, 5)]),
              S(["Take a 12 cm piece of string. Make a rectangle with it.", "Measure the sides. Make a different one."], ["Draw a 1 by 5 rectangle on the grid. Count the edge: 12.", "Then draw 2 by 4."],
                "“Long side + short side = 6, because half of 12 is 6.”", [TILES(5, 1), TILES(4, 2), GRID(10, 6)]),
              ],
    "exit": [rr(5, 2),
             S(["Take 16 cubes. Share them into 4 equal sides.", "Each side gets 4 cubes."], ["Draw a square. Write ? on each side.", "? + ? + ? + ? = 16. Try 4."],
               "“4 equal sides make 16. Each side is 4 cm.”", [{"k": "equalgroups", "groups": 4, "each": 4, "total": 16, "item": "cm"}, SHAPE("square")])],
})

warm_guides(L, [
    dict(intro="In this box we double 7.", steps=["7 + 7.", "Make 10: 7 + 3 = 10.", "4 more: 14."],
         point="Double 7 is 7 + 7 = 14.", ell="Frame: “7 + 7 = 14.”", tier2="Put 7 counters in each ten frame.",
         watch="Writing 77 or 13. Response: “Show 7 and 7. Count them.”", tools=[{"k": "tenframe", "count": 7, "count2": 7, "frames": 2}],
         support=S(["Put 7 counters in each ten frame.", "Move 3 to fill the first frame: 10 and 4."], ["Draw 2 ten frames with 7 dots each.", "Count: 10 and 4 is 14."],
                   "“7 and 7 is 14.”", [{"k": "tenframe", "count": 7, "count2": 7, "frames": 2}])),
    dict(intro="In this box we add 2 lengths.", steps=["Same unit: cm.", "Add 2 tens to 36: 56.", "Write 56 cm."],
         point="Both lengths are cm, so we add: 36 + 20 = 56 cm.", ell="Frame: “36 cm + 20 cm = 56 cm.”", tier2="Build 36 with base 10. Add 2 rods.",
         watch="Writing 38 (added 2 ones). Response: “20 is 2 tens.”", tools=[BUN(36), BAR_PW("?", [36, 20], "cm")],
         support=S(["Lay a 36 cm strip and a 20 cm strip end to end.", "Measure the whole: 56 cm."], ["Draw 2 bars end to end.", "Count on in 10s from 36: 46, 56."],
                   "“Same unit. Add the tens.”", [BAR_PW("?", [36, 20], "cm")])),
    dict(intro="In this box we count in 5s.", steps=["Say 5, 10, 15.", "Add 5 more.", "Write 20."],
         point="Counting in 5s: each number is 5 more.", ell="Frame: “After 15 comes 20.”", tier2="Count fingers on hands in 5s.",
         watch="Writing 16. Response: “We count in 5s, not 1s.”", tools=[{"k": "hundred", "multiples": 5}],
         support=S(["Hold up hands one at a time.", "Count the fingers in 5s: 5, 10, 15, 20."], ["Shade 5, 10, 15 on a hundred square.", "Find the next shaded number."],
                   "“5 more each time.”", [{"k": "hundred", "multiples": 5}])),
    dict(intro="In this box we say if 63 is odd or even.", steps=["Look at the ones digit: 3.", "3 is odd.", "Circle odd."],
         point="The ones digit tells odd or even: 3 is odd, so 63 is odd.", ell="Frame: “63 is odd.”", tier2="Make 3 counters in pairs. 1 is left over.",
         watch="Circling even (looking at the 6). Response: “Look at the ones digit.”", tools=[{"k": "hundred", "multiples": 2}],
         support=S(["Make 3 with counters in pairs.", "1 counter has no partner: odd."], ["Draw 3 dots in pairs.", "Circle the dot with no partner."],
                   "“One left over means odd.”", [{"k": "counters", "n": 3, "rows": 2}])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Perimeter is Grade 3 (3.MD.D.8)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 7 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 7, 'count2': 7, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 36 cm + 20 cm with your number cards.', choices=[55, 56, 57], answer=56, correct_when='Shows 56 cm (the number cards): 56 cm', tool={'k': 'bundles', 'tens': 3, 'ones': 6}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'hundred', 'multiples': 5}),
        dict(mode='hold_up', card='word', prompt='Show the card: odd or even?', choices=['odd', 'even'], answer='odd', correct_when='Shows odd: odd', tool={'k': 'hundred', 'multiples': 2}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 sides (fingers or the 4 card): 4 sides', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 22 + 22 with your number cards.', choices=[43, 44, 45], answer=44, correct_when='Shows 44 (the number cards): 44', tool={'k': 'grid', 'cols': 8, 'rows': 4}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[0, 1], answer=0, correct_when='Points to or taps 0: 0', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 5, 'object': 'pencil', 'length': 10}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 4 + 6 + 4 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20 cm', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 6, 'object': 'stick', 'length': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 6 + 6 + 6 with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24 m', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 cm (the number cards): 16 cm (5 + 3 + 5 + 3)', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 5, 'object': 'stick', 'length': 10}),
        dict(mode='point', prompt='Point to the perimeter.', correct_when='Points to A small sticky note: about 8 cm each side, 8 + 8 + 8 + 8 = 32 cm (answers vary).', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 8, 'object': 'stick', 'length': 15}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can Faisal be right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Opposite sides of a rectangle are equal. Measure again.', tool={'k': 'shapes2d', 'shape': 'rectangle', 'show': ['sides']}),
        dict(mode='point', prompt='Point to the perimeter.', correct_when='Points to c) 16 cm', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides']}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 cm (the number cards): 12 cm (4 + 2 + 4 + 2)', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 4, 'object': 'stick', 'length': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 cm (the number cards): 12 cm (3 + 3 + 3 + 3)', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 3 + 7 + 3 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'grid', 'cols': 10, 'rows': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[25, 26, 27], answer=26, correct_when='Shows 26 cm (the number cards): 8 + 5 + 8 + 5 = 26 cm', tool={'k': 'shapes2d', 'shape': 'rectangle', 'show': ['sides']}),
        dict(mode='point', prompt='Point to the perimeter.', correct_when='Points to Answers vary: length + width + length + width.', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 6, 'object': 'stick', 'length': 10}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. False (6 + 2 + 6 + 2 = 16 cm).', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides']}),
        dict(mode='build', prompt='Use the grid to show a square with a perimeter of 12 cm.', correct_when='Builds it: 3 cm', tool={'k': 'grid', 'cols': 8, 'rows': 5}),
        dict(mode='build', prompt='Use the grid to show 2 different rectangles.', correct_when='Builds it: For example 1 by 5, 2 by 4 (or a 3 by 3 square).', tool={'k': 'grid', 'cols': 10, 'rows': 6}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 cm (the number cards): 14 cm (5 + 2 + 5 + 2)'),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 cm (fingers or the 4 card): 4 cm (4 + 4 + 4 + 4 = 16)'),
    ],
})
