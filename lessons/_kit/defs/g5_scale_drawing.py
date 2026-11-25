"""Grade 5 · Scale drawing.
Sources: WRM Y6 Spring Block 1 (Ratio) Step 5 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A scale drawing keeps the same shape: every length changes the same way (it may
be turned). On squared paper the key says what 1 square represents: squares = real length ÷ scale, real length =
squares × scale. Pictures are our own: shapes on squared paper, a key, empty grids to draw on.
Test formats practised: multiple choice, "circle all that apply", True / False with "Explain", multi-step problems with
their own working grid (multistep=True). Year build yb65."""
from defs._yb65 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pick, table,
                        gshape, rect_cells, draw_grid, grid_rects)

GRID = lambda c, r: {"k": "grid", "cols": c, "rows": r}
MC = lambda col: {"k": "multchart", "col": col, "upTo": 12}
YN = pick("Yes", "No")


shapes3 = grid_rects


WARM4 = [
    calc("48 ÷ 6 =", "8", "Division facts", "fluency"),
    Wm(wq("Write the square number.") + big("6 × 6 = {B}"), "36", "6 squared: 6 × 6 = ___", "Square numbers", "last week"),
    calc("180 − 65 =", "115", "Angles on a line", "last month"),
    calc("2.5 × 4 =", "10", "Multiply decimals", "last term"),
]

L = dict(
    id="G5_Scale_drawing", warm_h=30, check_h=46,
    tools=["grid", "multchart", "ruler", "numberline"],
    grade="Grade 5",
    title="Scale drawing",
    ican="I can read and draw scale drawings on squared paper.",
    ccss="6.RP.A.3",
    wrm="WRM Year 6 · Spring Block 1 · Step 5",
    prereq=[
        calc("30 ÷ 5 =", "6", "Divide", "check"),
        dict(q=wq("Count the squares along the long side.", gshape(rect_cells(4, 2), 6, 4, cell=34, at=(1, 1)), "{B} squares"), a="4",
             slide="How many squares long is the rectangle?"),
        calc("15 ÷ 2 =", "7.5", "Divide", "check"),
    ],
    intro=dict(
        vocab=[("scale drawing", "the same shape: every length changes the same way"), ("scale", "1 square = a real length"),
               ("represents", "stands for")],
        svg=gshape(rect_cells(4, 2), 6, 4, cell=48, at=(1, 1), labels=[(3, 0.5, "8 m"), (0.5, 2, "4 m")], fs=26),
        rule="Each square represents 2 m. The wall is 4 squares: 4 × 2 = 8 m. A 12 m wall needs 12 ÷ 2 = 6 squares.",
        stem="Each square represents ___ m, so ___ m is ___ ÷ ___ = ___ squares.",
    ),
    ido=[
        dict(wide=True, prompt="Each square represents 2 cm. Draw a square with sides of 12 cm.", svg=draw_grid(12, 7, cell=34),
             work=fr("12 ÷ 2 = {B} squares"), a="6 squares on each side",
             notes="Read the key first: 1 square is 2 cm. 12 ÷ 2 = 6 squares. Draw 6 squares along each side."),
        dict(wide=True, prompt="Which shape is a scale drawing of A? Circle it.", svg=shapes3([(3, 2, (1, 1), "A"), (6, 4, (6, 1), "B"), (6, 2, (14, 1), "C")], 21, 6),
             a="B (both sides × 2). C is stretched one way.",
             notes="A is 3 by 2. B is 6 by 4: both sides × 2, the same shape. C is 6 by 2: only the length changed. B is a scale drawing."),
        dict(prompt="This is a plan of a classroom. Each square represents 5 m. Find the real length and width.",
             svg=gshape(rect_cells(4, 3), 6, 5, cell=34, at=(1, 1)), work=frs("length = {B} m", "width = {B} m"), a="20 m and 15 m",
             notes="Count the squares: 4 long, 3 wide. Each square is 5 m: 4 × 5 = 20 m, 3 × 5 = 15 m.", multistep=True),
    ],
    wedo=[
        dict(wide=True, prompt="Each square represents 3 cm. Draw a rectangle 30 cm long and 6 cm wide.", svg=draw_grid(12, 5, cell=34),
             work=frs("30 ÷ 3 = {B} squares", "6 ÷ 3 = {B} squares"), a="10 squares by 2 squares"),
        dict(prompt="B is turned. Tiny says: “B is not a scale drawing of A.” Circle True or False. Explain.",
             svg=shapes3([(3, 1, (1, 1), "A"), (2, 6, (6, 1), "B")], 9, 8, cell=44, fs=32), work=TF, a="False. B is 6 by 2: both sides × 2. Turning keeps the shape."),
        dict(prompt="A square has sides of 12 cm. Complete the table.",
             svg=table(["1 square", "squares"], [["2 cm", "6"], ["3 cm", "?"], ["4 cm", "?"], ["12 cm", "?"]], cw=[170, 170], rh=52, fs=32),
             work=frs("3 cm: {B} squares", "4 cm: {B} squares", "12 cm: {B} squares"), a="4 · 3 · 1"),
        dict(prompt="Each square represents 4 m. A wall is 5 squares long. Find the real wall. Circle it.", work=mc(["9 m", "20 m", "5 m", "1 m"]),
             a="b) 20 m (5 × 4)"),
    ],
    youdo=[
        dict(stars=1, prompt="Each square represents 2 cm. A line is 10 cm. Find the squares.", work=fr("10 ÷ 2 = {B} squares"), a="5 squares"),
        dict(stars=1, wide=True, prompt="Each square represents 5 cm. Draw a square with sides of 15 cm.", svg=draw_grid(10, 5, cell=34),
             work=fr("15 ÷ 5 = {B} squares"), a="3 squares on each side"),
        dict(stars=1, prompt="This is a plan of a field. Each square represents 10 m. Find the real length.",
             svg=gshape(rect_cells(6, 3), 8, 5, cell=32, at=(1, 1)), work=fr("{B} m"), a="60 m (6 × 10)"),
        dict(stars=2, wide=True, prompt="Each square represents 4 m. Draw a rectangle 20 m long and 8 m wide.", svg=draw_grid(10, 5, cell=34),
             work=frs("20 ÷ 4 = {B} squares", "8 ÷ 4 = {B} squares"), a="5 squares by 2 squares"),
        dict(stars=2, wide=True, prompt="Circle all the scale drawings of A.",
             svg=shapes3([(2, 1, (1, 2), "A"), (4, 2, (4, 2), "B"), (6, 3, (9, 2), "C"), (4, 1, (16, 2), "D"), (1, 2, (21, 2), "E")], 23, 6),
             a="B, C and E (D is stretched)"),
        dict(stars=2, prompt="Each square represents 2 m. Tiny says: “A wall 3 m long cannot be drawn.” Circle True or False. Explain.",
             work=TF + fr("3 ÷ 2 = {B} squares"), a="False. 3 ÷ 2 = 1 1/2 squares. Half squares are fine."),
        dict(stars=3, prompt="Each square represents 5 cm. A rectangle is 8 squares by 5 squares. Find the real perimeter.",
             work=fr("{B} cm"), a="130 cm (26 squares × 5)", multistep=True),
        dict(stars=3, prompt="This is a plan of a room. Each square represents 2 m. Find the real length and width.",
             svg=gshape(rect_cells(6, 4), 8, 6, cell=30, at=(1, 1)), work=frs("length = {B} m", "width = {B} m"), a="12 m and 8 m", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Each square represents 2 cm. A square has sides of 8 cm. Find the squares on each side.", work=fr("{B} squares"), a="4 (8 ÷ 2)"),
        dict(wide=True, prompt="B is A stretched taller. Is B a scale drawing of A? Circle Yes or No. Explain.",
             svg=shapes3([(2, 2, (1, 1), "A"), (2, 4, (5, 1), "B")], 8, 6, cell=44, fs=32), work=fr(YN), a="No. Only the height changed."),
    ],
)
L["student_intro"] = "In this lesson we will read and draw scale drawings. 1 square stands for a real length."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a 6 by 6 grid for box 2, a 180° bar for box 3 and place value counters for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 1 · Step 5 · Scale drawing"
L["guide_url"] = "https://drive.google.com/file/d/1H-SA2KuFZ05Bf0oOceXhn6psgsb4xO0c/view"
L["guide"] = guide(
    one="A scale drawing keeps the same shape, and on squared paper each square represents a real length: “Each square represents ___ cm, so ___ cm is ___ ÷ ___ = ___ squares.”",
    dnm="read the key first: 1 square is a real length, not 1 cm. Squares = real length ÷ scale. Both sides change the same way.",
    model="A grid with a scale key and a strip: squares 1, 2, 3 ... under real cm 2, 4, 6 ...",
    avoid="Calling it “bigger” or “smaller” without the same shape; enlarging by a scale factor (next lesson); area scaling.",
    strands=["division facts (fluency)", "square numbers (last week)", "angles on a line (last month)", "multiply decimals (last term)"],
    checks=["30 ÷ 5 = 6.", "Count the squares: 4.", "15 ÷ 2 = 7.5."],
    gate="if students do not read the key (“each square represents ___”), every drawing will be the wrong size. Read the key together before any drawing.",
    vocab=[("scale drawing", "the same shape: every length changes the same way"), ("scale", "1 square = a real length"), ("represents", "stands for")],
    words=["“What does 1 square represent here?”", "“How many squares for ___ cm? Length ÷ scale.”", "“Did the length AND the width change the same way?”",
           "“Is it still the same shape?”"],
    routine="Read the key, divide to find the squares, draw a side, check both sides changed the same way, say the stem.",
    route=["Sort pictures: same shape or stretched?", "Read the key: 1 square = 2 cm.", "Squares = length ÷ scale: 12 ÷ 2 = 6.",
           "Draw the same 12 cm square with 3 cm and 4 cm squares.", "Read a plan: squares × scale = real length.", "Then perimeter and Tiny's half squares."],
    ido_watch=["<b>Draws 12 squares (1 square = 1 cm):</b> “Read the key first. 1 square is 2 cm.”", "<b>Picks C (stretched):</b> “Did the width change too?”"],
    talk="Partner A reads the key aloud. Partner B says the squares: “___ cm is ___ ÷ ___ = ___ squares.”",
    wedo_watch=["<b>Agrees with Tiny (turned = not a scale drawing):</b> “Turn it back. Is it the same shape?”", "<b>Circles 9 m (added):</b> “5 squares of 4 m each.”"],
    stuck="Give a strip: squares 1 to 6 above real lengths 2, 4, 6 ... 12. Read across.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Rulers out for the drawings.",
    skip="Protect: read the key and draw a square or rectangle to scale. Leave the perimeter and room plan (★★★) until drawing is secure.",
    exits=["4 squares (8 ÷ 2).", "No: only the height changed."],
    show="Show a rectangle 8 squares by 5 squares, 1 square = 5 cm. “Perimeter in squares? In real cm?” (26 squares, 130 cm.)",
    stems="“Each square represents ___.” “___ cm is ___ ÷ ___ = ___ squares.” “It is a scale drawing because both sides are × ___.”",
    support="Squared paper, rulers, a squares-to-cm strip for each key.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: scale drawing, scale and represents.",
                      point="Each square stands for 2 m. 4 squares stand for 4 × 2 = 8 m. A plan is small, but every length changes the same way, so the shape stays the same.",
                      ell="Point to 1 square: “This represents 2 meters.” Students echo “represents”. Gesture small to big with hands.",
                      student="“Each square represents 2 m.” Choral, partner, alone.",
                      tier2="Under the grid write 2, 4, 6, 8 below squares 1, 2, 3, 4.",
                      watch="Students who count squares as meters. Response: “Read the key: 1 square is 2 m.”")

attach(L, {
    "prereq": [
        N("In this problem we divide.", "How many 5s make 30? 6.", ["Count in 5s to 30.", "6 jumps."], "Frame: “30 ÷ 5 = 6.”",
          "Multiplication chart: the 5 column.", "Writing 25. Response: “How many groups of 5?”", tools=[MC(5)]),
        N("In this problem we count squares.", "The long side touches 4 squares.", ["Put a finger on the first square.", "Count along the long side."],
          "Frame: “The long side is 4 squares.”", "Tick each square as you count.", "Counting the lines (5). Response: “Count the squares, not the lines.”",
          tools=[GRID(6, 4)]),
        N("In this problem we halve an odd number.", "15 ÷ 2: 14 ÷ 2 = 7 and 1 ÷ 2 = 0.5, so 7.5.", ["14 ÷ 2 = 7.", "1 ÷ 2 = 0.5.", "7.5."],
          "Frame: “Half of 15 is 7.5.”", "Fold a 15-square paper strip.", "Writing 7 r1. Response: “Half a square is fine.”"),
    ],
    "ido": [
        N("In this problem we draw to a scale.", "1 square is 2 cm, so 12 cm needs 12 ÷ 2 = 6 squares. All 4 sides are 6 squares.",
          ["Read the key: 1 square = 2 cm.", "12 ÷ 2 = 6 squares.", "Draw 6 squares on each side."], "Frame: “12 cm is 12 ÷ 2 = 6 squares.”",
          "A strip: 2, 4, 6 ... 12 under the squares.", "Drawing 12 squares. Response: “Read the key first.”",
          say="“What does 1 square represent?”", tools=[GRID(12, 7)]),
        N("In this problem we spot a scale drawing.", "B is 6 by 4: both sides of A × 2, so the shape is the same. C only got longer.",
          ["Count A: 3 by 2.", "B: 6 by 4, both × 2.", "C: 6 by 2, only the length × 2."], "Frame: “B is a scale drawing because both sides are × 2.”",
          "Cut out A and lay it on B and C.", "Choosing C. Response: “Did the width change?”"),
        N("In this problem we read a plan.", "4 squares long, 3 wide. Each square is 5 m: 20 m by 15 m.", ["Count 4 by 3.", "4 × 5 = 20 m.", "3 × 5 = 15 m."],
          "Frame: “4 squares is 4 × 5 = 20 m.”", "Write 5 m in each square along the edge.", "Writing 4 m. Response: “Each square is 5 m.”",
          tools=[MC(5)]),
    ],
    "wedo": [
        N("In this problem we draw a rectangle to a scale.", "1 square is 3 cm: 30 ÷ 3 = 10 squares long, 6 ÷ 3 = 2 squares wide.",
          ["30 ÷ 3 = 10.", "6 ÷ 3 = 2.", "Draw 10 by 2."], "Frame: “30 cm is 30 ÷ 3 = 10 squares.”", "Count in 3s along the grid.",
          "Drawing 30 squares. Response: “1 square is 3 cm.”", tools=[GRID(12, 5)]),
        N("In this problem we test Tiny's idea.", "A is 3 by 1. B is 2 by 6 turned: 1 × 2 = 2 and 3 × 2 = 6. Turning keeps the shape.",
          ["Count A: 3 by 1.", "Count B: 6 by 2.", "Both × 2: circle False."], "Frame: “Turning keeps the shape.”", "Turn the paper so B lies flat.",
          "Circling True. Response: “Turn B. Compare the sides.”"),
        N("In this problem we use different scales.", "The same 12 cm side: 12 ÷ 3 = 4, 12 ÷ 4 = 3, 12 ÷ 12 = 1 square.",
          ["Divide 12 by each scale.", "4, 3, 1."], "Frame: “12 ÷ ___ = ___ squares.”", "Multiplication chart for the divisions.",
          "Writing bigger numbers for bigger squares. Response: “Bigger squares: fewer of them.”"),
        N("In this problem we choose the real length.", "5 squares of 4 m: 5 × 4 = 20 m.", ["5 squares.", "5 × 4 = 20.", "Circle b)."],
          "Frame: “5 squares is 5 × 4 = 20 m.”", "Write 4 m in 5 boxes.", "Circling 9 m (added). Response: “5 groups of 4.”"),
    ],
    "youdo": [
        N("In this problem we find squares.", "10 ÷ 2 = 5 squares.", ["Read the key.", "10 ÷ 2 = 5."], "Frame: “10 cm is 10 ÷ 2 = 5 squares.”",
          "Count in 2s to 10.", "Writing 10. Response: “1 square is 2 cm.”", tell="“Read the key first.”"),
        N("In this problem we draw a square.", "15 ÷ 5 = 3 squares on every side.", ["15 ÷ 5 = 3.", "Draw 3 squares on each side."],
          "Frame: “15 cm is 3 squares.”", "Count in 5s along the grid.", "Drawing 15 squares. Response: “1 square is 5 cm.”",
          tell="“A square has 4 equal sides.”", tools=[GRID(10, 5)]),
        N("In this problem we read a plan.", "6 squares × 10 m = 60 m.", ["Count the long side: 6.", "6 × 10 = 60."], "Frame: “6 squares is 60 m.”",
          "Count in 10s along the side.", "Writing 6. Response: “Each square is 10 m.”", tell="“Write the unit: m.”"),
        N("In this problem we draw a rectangle.", "20 ÷ 4 = 5 squares long, 8 ÷ 4 = 2 squares wide.", ["20 ÷ 4 = 5.", "8 ÷ 4 = 2.", "Draw 5 by 2."],
          "Frame: “20 m is 5 squares.”", "Count in 4s.", "Drawing 20 by 8. Response: “Divide by the scale.”", tell="“Divide both sides by 4.”",
          tools=[GRID(10, 5)]),
        N("In this problem we circle all the scale drawings.", "A is 2 by 1. B (4 by 2), C (6 by 3) and E (1 by 2, turned) keep the shape. D (4 by 1) is stretched.",
          ["Count each shape.", "Are both sides × the same?", "Circle all that work."], "Frame: “___ is a scale drawing because both sides are × ___.”",
          "Lay a cut-out A on each shape.", "Leaving out E. Response: “Turned shapes count.”", tell="“Turned shapes can still be scale drawings.”"),
        N("In this problem we test Tiny's idea.", "3 ÷ 2 = 1 1/2 squares: draw 1 whole square and half of the next.", ["3 ÷ 2 = 1 1/2.", "Half squares are fine.", "Circle False."],
          "Frame: “3 m is 1 1/2 squares.”", "Fold a paper square in half.", "Circling True. Response: “Can we draw half a square?”", tell="“Half squares are OK.”"),
        N("In this problem we find a real perimeter.", "Perimeter in squares: 8 + 5 + 8 + 5 = 26. Each square is 5 cm: 26 × 5 = 130 cm.",
          ["Add the 4 sides: 26 squares.", "26 × 5 = 130 cm."], "Frame: “26 squares is 130 cm.”", "Draw the rectangle first.",
          "Writing 26. Response: “Change squares to cm.”", tell="“Squares first, then × 5.”", reveals="Perimeter × scale. Skip if overloaded."),
        N("In this problem we read a room plan.", "6 squares long, 4 wide. × 2 m: 12 m and 8 m.", ["Count 6 by 4.", "6 × 2 = 12.", "4 × 2 = 8."],
          "Frame: “6 squares is 12 m.”", "Count in 2s along each side.", "Writing 6 and 4. Response: “Each square is 2 m.”", tell="“Both sides × 2.”",
          reveals="Reads both sides of a plan. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we find squares.", "8 ÷ 2 = 4 squares.", ["Read the key.", "8 ÷ 2 = 4."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 8 or 16. Note it.", reveals="Reads the key: length ÷ scale."),
        N("In this problem we spot a stretch.", "A is 2 by 2. B is 2 by 4: only the height changed, so it is not a scale drawing.",
          ["Count A and B.", "Only the height changed.", "Circle No."], "Read the question aloud.", "Read aloud.", "Circling Yes. Note it.",
          reveals="Knows a scale drawing keeps the shape."),
    ],
})
