"""Grade 5 · Scale drawing.
Sources: WRM Y6 Spring Block 1 (Ratio) Step 5 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A scale drawing keeps the same shape: every length changes the same way (it may
be turned). On squared paper the key says what 1 square represents: squares = real length ÷ scale, real length =
squares × scale. Pictures are our own: shapes on squared paper, a key, empty grids to draw on.
Test formats practised: multiple choice, "circle all that apply", True / False with "Explain", multi-step problems with
their own working grid (multistep=True). Year build yb65."""
from defs._yb65 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pick, table,
                        gshape, rect_cells, draw_grid, grid_rects, W)

GRID = lambda c, r: {"k": "grid", "cols": c, "rows": r}
MC = lambda col: {"k": "multchart", "col": col, "upTo": 12}
YN = pick("Yes", "No")


shapes3 = grid_rects


WARM4 = [
    calc("48 ÷ 6 =", "8", "Division facts", "fluency"),
    calc("6 × 6 =", "36", "Square numbers", "last week"),
    calc("180 − 65 =", "115", "Angles on a line", "last month"),
    calc("1,205 × 4 =", "4,820", "Multiply", "last term"),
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
             a="B",
             notes="A is 3 by 2. B is 6 by 4: both sides × 2, the same shape. C is 6 by 2: only the length changed. B is a scale drawing."),
        dict(prompt="This is a plan of a classroom. Each square represents 5 m. Find the real length and width.",
             svg=gshape(rect_cells(4, 3), 6, 5, cell=34, at=(1, 1)), work=frs("length = {B} m", "width = {B} m"), a="20 m and 15 m",
             notes="Count the squares: 4 long, 3 wide. Each square is 5 m: 4 × 5 = 20 m, 3 × 5 = 15 m.", multistep=True),
    ],
    wedo=[
        dict(wide=True, prompt="Each square represents 3 cm. Draw a rectangle 30 cm long and 6 cm wide.", svg=draw_grid(12, 5, cell=34),
             work=frs("30 ÷ 3 = {B} squares", "6 ÷ 3 = {B} squares"), a="10 squares by 2 squares"),
        dict(prompt="B is turned. Reem says: “B is not a scale drawing of A.” Circle True or False. Explain.",
             svg=shapes3([(3, 1, (1, 1), "A"), (2, 6, (6, 1), "B")], 9, 8, cell=44, fs=32), work=TF, a="False. B is 6 by 2: both sides × 2. Turning keeps the shape."),
        dict(prompt="A square has sides of 12 cm. Complete the table.",
             svg=W(table(["1 square", "squares"], [["2 cm", "6"], ["3 cm", ""], ["4 cm", ""], ["12 cm", ""]], cw=[200, 200], rh=70, fs=42)),
             a="4; 3; 1"),
        dict(prompt="Each square represents 4 m. A wall is 5 squares long. Find the real wall. Circle it.", work=mc(["9 m", "20 m", "5 m", "1 m"]),
             a="b) 20 m"),
    ],
    youdo=[
        dict(stars=1, prompt="Each square represents 2 cm. A line is 10 cm. Find the squares.", work=fr("{B} squares"), a="5 squares"),
        dict(stars=1, wide=True, prompt="Each square represents 5 cm. Draw a square with sides of 15 cm.", svg=draw_grid(10, 5, cell=34),
             work=fr("15 ÷ 5 = {B} squares"), a="3 squares on each side"),
        dict(stars=1, prompt="This is a plan of a field. Each square represents 10 m. Find the real length.",
             svg=gshape(rect_cells(6, 3), 8, 5, cell=32, at=(1, 1)), work=fr("{B} m"), a="60 m"),
        dict(stars=2, wide=True, prompt="Each square represents 4 m. Draw a rectangle 20 m long and 8 m wide.", svg=draw_grid(10, 5, cell=34),
             work=frs("20 ÷ 4 = {B} squares", "8 ÷ 4 = {B} squares"), a="5 squares by 2 squares"),
        dict(stars=2, wide=True, prompt="Circle all the scale drawings of A.",
             svg=shapes3([(2, 1, (1, 2), "A"), (4, 2, (4, 2), "B"), (6, 3, (9, 2), "C"), (4, 1, (16, 2), "D"), (1, 2, (21, 2), "E")], 23, 6),
             a="B, C and E (D is stretched)"),
        dict(stars=2, prompt="Each square represents 2 m. Badr says: “A wall 3 m long cannot be drawn.” Circle True or False. Explain.",
             work=TF + fr("{B} squares"), a="False. 1 1/2 squares"),
        dict(stars=3, prompt="Each square represents 5 cm. A rectangle is 8 squares by 5 squares. Find the real perimeter.",
             work=fr("{B} cm"), a="130 cm", multistep=True),
        dict(stars=3, prompt="This is a plan of a room. Each square represents 2 m. Find the real length and width.",
             svg=gshape(rect_cells(6, 4), 8, 6, cell=30, at=(1, 1)), work=frs("length = {B} m", "width = {B} m"), a="12 m and 8 m", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Each square represents 2 cm. A square has sides of 8 cm. Find the squares on each side.", work=fr("{B} squares"), a="4"),
        dict(wide=True, prompt="Is B a scale drawing of A? Circle Yes or No. Explain.",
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
    strands=["division facts (fluency)", "square numbers (last week)", "angles on a line (last month)", "4-digit × 1-digit (last term)"],
    checks=["30 ÷ 5 = 6.", "Count the squares: 4.", "15 ÷ 2 = 7.5."],
    gate="if students do not read the key (“each square represents ___”), every drawing will be the wrong size. Read the key together before any drawing.",
    vocab=[("scale drawing", "the same shape: every length changes the same way"), ("scale", "1 square = a real length"), ("represents", "stands for")],
    words=["“What does 1 square represent here?”", "“How many squares for ___ cm? Length ÷ scale.”", "“Did the length AND the width change the same way?”",
           "“Is it still the same shape?”"],
    routine="Read the key, divide to find the squares, draw a side, check both sides changed the same way, say the stem.",
    route=["Sort pictures: same shape or stretched?", "Read the key: 1 square = 2 cm.", "Squares = length ÷ scale: 12 ÷ 2 = 6.",
           "Draw the same 12 cm square with 3 cm and 4 cm squares.", "Read a plan: squares × scale = real length.", "Then perimeter and Badr's half squares."],
    ido_watch=["<b>Draws 12 squares (1 square = 1 cm):</b> “Read the key first. 1 square is 2 cm.”", "<b>Picks C (stretched):</b> “Did the width change too?”"],
    talk="Partner A reads the key aloud. Partner B says the squares: “___ cm is ___ ÷ ___ = ___ squares.”",
    wedo_watch=["<b>Agrees with Reem (turned = not a scale drawing):</b> “Turn it back. Is it the same shape?”", "<b>Circles 9 m (added):</b> “5 squares of 4 m each.”"],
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
          "Frame: “The long side is 4 squares.”", "Check off each square as you count.", "Counting the lines (5). Response: “Count the squares, not the lines.”",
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
        N("In this problem we test Reem's idea.", "A is 3 by 1. B is 2 by 6 turned: 1 × 2 = 2 and 3 × 2 = 6. Turning keeps the shape.",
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
        N("In this problem we test Badr's idea.", "3 ÷ 2 = 1 1/2 squares: draw 1 whole square and half of the next.", ["3 ÷ 2 = 1 1/2.", "Half squares are fine.", "Circle False."],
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


# ---------- 26 Nov additions (qw6): support card on every problem, warm-up guides with tools ----------
from lessons import _gd


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def _cards(kind, cards):
    assert len(cards) == len(L[kind]), (kind, len(cards), len(L[kind]))
    for p, c in zip(L[kind], cards):
        p["guide"] = p.get("guide", "") + c


def _tools(kind, i, tools):
    """give a problem with no Tools row its pre-loaded tools (qw6)."""
    import json as _j, html as _h
    p = L[kind][i]
    if 'class="gtools"' not in p.get("guide", "").split("<h4>")[0]:
        p["guide"] = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>' + p.get("guide", "")


GR_ = lambda c, r: {"k": "grid", "cols": c, "rows": r}
NLS = lambda step, n: {"k": "numberline", "from": 0, "to": step * n, "step": step, "labels": "all", "marks": [step * n]}
_tools("prereq", 2, [{"k": "barmodel", "mode": "share", "total": 15, "groups": 2, "each": "?", "answer": 7.5}, {"k": "numberline", "from": 0, "to": 15, "step": 0.5, "labels": [0, 5, 7.5, 10, 15], "marks": [7.5]}])
_tools("ido", 1, [GR_(21, 6)])
_tools("wedo", 1, [GR_(12, 8)])
_tools("wedo", 2, [{"k": "datatable", "cols": ["1 square", "squares"], "rows": ["", "", "", ""], "data": [["2 cm", "6"], ["3 cm", "?"], ["4 cm", "?"], ["12 cm", "?"]], "answers": ["4", "3", "1"]}])
_tools("wedo", 3, [NLS(4, 5)])
_tools("youdo", 0, [NLS(2, 5)])
_tools("youdo", 2, [NLS(10, 6), GR_(8, 5)])
_tools("youdo", 4, [GR_(23, 6)])
_tools("youdo", 5, [{"k": "numberline", "from": 0, "to": 4, "step": 0.5, "labels": [0, 1, 2, 3, 4], "marks": [3]}])
_tools("youdo", 6, [GR_(10, 7), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [40, 25, 40, 25], "answer": 130}])
_tools("youdo", 7, [GR_(8, 6), NLS(2, 6)])
_tools("exit", 0, [NLS(2, 4), GR_(6, 6)])
_tools("exit", 1, [GR_(8, 6)])


def SQ(each, unit, real, sq, draw=None):
    """support: squares <-> real length."""
    return _sup([f"Use a strip of cubes: 1 cube stands for {each} {unit}.", f"Line up cubes until they make {real} {unit}: count in {each}s.",
                 f"{sq} cube{'s' if sq != 1 else ''}, so {sq} square{'s' if sq != 1 else ''}."] + ([draw] if draw else []),
                [f"Double number line: squares 0, 1, 2 ... {sq} on top; {unit} 0, {each}, {2 * each} ... {real} below."],
                f"“Each square stands for {each} {unit}. How many {each}s make {real}?”", [NLS(each, sq), GR_(max(sq, 2) + 2, 5)])


def SS(pairs, yes):
    """support: is it a scale drawing? pairs = [(name, w, h)]"""
    a = pairs[0]
    return _sup(["Build each rectangle with square tiles: " + ", ".join(f"{n} {w} by {h}" for n, w, h in pairs) + ".",
                 f"For a scale drawing, both sides of A ({a[1]} by {a[2]}) are multiplied by the same number.",
                 "Check each: same × on the length and the width? " + ", ".join(yes) + "."],
                ["Draw arrows from A's sides to each shape's sides and write the ×."], "“Same shape: every length changes the same way.”",
                [GR_(max(w for _, w, _ in pairs) * 2 + 6, 6)])


_cards("prereq", [
    _sup(["Take 30 counters. Make groups of 5: 6 groups."], ["Number line 0 to 30 in jumps of 5."], "“How many 5s make 30?”", [{"k": "equalgroups", "groups": 6, "each": 5, "total": 30}]),
    _sup(["Put a ruler along the long side of the shape.", "Touch each square and count: 4."], ["Number each square along the side."], "“Count the squares, not the lines.”", [GR_(6, 4)]),
    _sup(["Share 15 counters into 2 groups: 7 each and 1 left.", "Cut the last one in half: 7.5 each."], ["Number line 0 to 15: half way is 7.5."], "“Half of 1 is 0.5.”",
         [{"k": "barmodel", "mode": "share", "total": 15, "groups": 2, "each": "?", "answer": 7.5}]),
])
_cards("ido", [SQ(2, "cm", 12, 6, "Draw 6 squares on each side of the square."),
               SS([("A", 3, 2), ("B", 6, 4), ("C", 6, 2)], ["B: × 2 and × 2, yes", "C: × 2 and × 1, no"]),
               _sup(["Count the squares: 4 long, 3 wide.", "Each square is 5 m: 4 × 5 = 20 m, 3 × 5 = 15 m."], ["Write 5 m in each square along each side."],
                    "“Each square stands for 5 m.”", [NLS(5, 4), NLS(5, 3)])])
_cards("wedo", [SQ(3, "cm", 30, 10, "Width: 6 cm is 2 squares. Draw 10 by 2."),
                SS([("A", 3, 1), ("B", 6, 2)], ["B turned is 6 by 2: × 2 and × 2, yes"]),
                _sup(["Make a 12 cm strip of cubes.", "Group them in 2s: 6 squares. In 3s: 4. In 4s: 3. In 12s: 1."], ["Double number lines for each scale."],
                     "“A bigger square means fewer squares.”", [NLS(2, 6), NLS(3, 4), NLS(4, 3)]),
                SQ(4, "m", 20, 5)])
_cards("youdo", [SQ(2, "cm", 10, 5), SQ(5, "cm", 15, 3), SQ(10, "m", 60, 6), SQ(4, "m", 20, 5, "Width: 8 m is 2 squares. Draw 5 by 2."),
                 SS([("A", 2, 1), ("B", 4, 2), ("C", 6, 3), ("D", 4, 1), ("E", 1, 2)], ["B × 2, C × 3, E is A turned: yes", "D: × 2 and × 1, no"]),
                 _sup(["1 square is 2 m. 3 m is 1 square and 1 more meter.", "1 m is half a square: 1 1/2 squares.", "We can draw half a square."],
                      ["Number line 0 to 4 m with squares 0, 1, 2 under 0, 2, 4."], "“Half a square stands for 1 m.”",
                      [{"k": "numberline", "from": 0, "to": 4, "step": 0.5, "labels": [0, 1, 2, 3, 4], "marks": [3]}]),
                 _sup(["Real sides: 8 × 5 = 40 cm and 5 × 5 = 25 cm.", "Walk a string around: 40 + 25 + 40 + 25 = 130 cm."], ["Write the real length on each side of the drawing."],
                      "“Find the real sides first, then add all 4.”", [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [40, 25, 40, 25], "answer": 130}]),
                 _sup(["Count the squares: 6 long, 4 wide.", "Each square is 2 m: 12 m and 8 m."], ["Write 2 m in each square along the sides."], "“Each square stands for 2 m.”",
                      [NLS(2, 6), NLS(2, 4)])])
_cards("exit", [SQ(2, "cm", 8, 4), SS([("A", 2, 2), ("B", 2, 4)], ["B: × 1 and × 2, no"])])

L["warm4_guides"] = [
    _gd(intro="In this box we use a division fact.", steps=["6 × ? = 48.", "6 × 8 = 48.", "48 ÷ 6 = 8."], point="Division undoes multiplication.",
        ell="Frame: “48 divided by 6 is ___.”", tier2="Multiplication chart: column 6.", watch="Writing 7 or 9.", tools=[{"k": "multchart", "col": 6}],
        support=dict(concrete=["Take 48 counters. Make rows of 6: 8 rows."], visual=["Array 8 by 6."], say="“How many 6s make 48?”", tools=[{"k": "array", "rows": 8, "cols": 6, "showTotal": True}])),
    _gd(intro="In this box we find a square number.", steps=["6 × 6.", "36."], point="A square number makes a square array: 6 rows of 6.",
        ell="Frame: “6 squared is ___.”", tier2="6 by 6 grid.", watch="Writing 12 (6 + 6).", tools=[{"k": "array", "rows": 6, "cols": 6, "showTotal": True}],
        support=dict(concrete=["Make a 6 by 6 square with tiles.", "Count: 36."], visual=["6 by 6 grid."], say="“6 rows of 6 make a square.”", tools=[GR_(6, 6)])),
    _gd(intro="In this box we subtract from 180.", steps=["180 − 65.", "180 − 60 = 120.", "120 − 5 = 115."], point="Angles on a straight line make 180°, so the other angle is 180 − 65.",
        ell="Frame: “180 take away 65 is ___.”", tier2="Number line from 65 to 180.", watch="Writing 125.",
        tools=[{"k": "numberline", "from": 60, "to": 180, "step": 5, "labels": [65, 100, 180], "marks": [65, 180], "jumps": [[65, 100, "35"], [100, 180, "80"]]}],
        support=dict(concrete=["Make 180 with counters: 1 hundred, 8 tens.", "Exchange 1 ten for 10 ones. Take away 6 tens and 5 ones: 115."], visual=["Bar of 180: 65 and ?."],
                     say="“Count on from 65: 35 to 100, 80 to 180.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [65, "?"], "answer": 115}])),
    _gd(intro="In this box we multiply a 4-digit number by 4.", steps=["1,000 × 4 = 4,000.", "200 × 4 = 800. 5 × 4 = 20.", "4,000 + 800 + 20 = 4,820."],
        point="We multiply each place value, then add.", ell="Frame: “1,205 times 4 is ___.”", tier2="Place value counters.", watch="Writing 4,802 (forgetting the 0 tens).",
        tools=[{"k": "column", "op": "x", "a": "1,205", "b": 4}],
        support=dict(concrete=["Make 1,205 with place value counters 4 times.", "Exchange 20 ones for 2 tens."], visual=["Area model: 1,000 | 200 | 5 by 4."],
                     say="“4 groups of 1,205.”", tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "1,205"}, {"k": "column", "op": "x", "a": "1,205", "b": 4}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Scale drawings are Grade 7 (7.G.A.1)."
