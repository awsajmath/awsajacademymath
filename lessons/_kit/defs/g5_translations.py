"""G5 · Translations. Standard lesson (G5 W29).
Sources: WRM Y6 Summer Block 2 (Position and direction) Step 4 teaching slides, worksheet, TA pre-teach, answers,
true or false and its Guide D teaching guide (Curriculum Hub). A translation slides a point or shape across a
four-quadrant grid: no turn, no flip, no change of size. Describe it as "___ squares right / left and ___ squares
up / down", move every vertex the same way, use corresponding vertices (never the gap between shapes), and link the
move to the coordinates (right / left changes x, up / down changes y). CCSS test type added (5.G.A.1): label the
x-axis, y-axis and origin of a blank grid, number the axes and plot points, one on an axis. Test formats: multiple
choice, circle all, True / False, explain why, multi-step on grid paper. Pictures are our own. Year build yb61."""
from defs._yb61 import (uniq, fr, frs, big, calc, Wm, vis, W, choices, tf_rows, big_boxes, finish, N, attach,
                        finish_warm, guide, gd, mc, pick)
from defs._yb13 import sized
from defs._yb61_a import nline, qgrid, bare_axes, move, SH_A, SH_B

G = lambda s, k=7: uniq(sized(W(s), k))
GW = G
GR = {"k": "grid", "cols": 10, "rows": 10}
CG = lambda pts=(), m=6: {"k": "coordgrid", "xmax": m, "ymax": m, "points": [list(p) for p in pts]}
NL = lambda a, b: {"k": "numberline", "from": a, "to": b, "step": 1, "labels": "all"}
XY = fr("({B}, {B})")
RU = fr("{B} squares right and {B} squares up")

TRI = [(-4, 1), (-2, 1), (-4, 4)]
SQA = [(-4, -4), (-2, -4), (-2, -2), (-4, -2)]
SQB = [(0, 0), (2, 0), (2, 2), (0, 2)]
TA = [(-4, 2), (-2, 2), (-4, 5)]
TB = move(TA, 5, 0)
TC = [(-4, -2), (-2, -2), (-4, -5)]
TD = move(TA, 6, -6)
REC = [(1, -4), (4, -4), (4, -2), (1, -2)]
T3 = [(1, 1), (2, 5), (3, 4)]
T5 = [(-4, -3), (-2, -3), (-4, 0)]
QD = [(-5, 5), (-5, 1), (-1, 2), (-1, 4)]

WARM4 = [
    calc("48 ÷ 6 =", "8", "Divide", "fluency"),
    Wm(f'Convert to centimeters.{big("7 m = {B} cm")}', "700", "7 m = ___ cm", "Measurement", "last week"),
    calc("180° − 90° − 35° =", "55°", "Angles", "last month"),
    calc("4,750 + 2,368 =", "7,118", "Addition", "last term"),
]

L = dict(
    id="G5_Translations", warm_h=30, check_h=46,
    tools=["coordgrid", "grid", "numberline"],
    grade="Grade 5",
    title="Translations",
    ican="I can translate points and shapes and describe a translation.",
    ccss="5.G.A.1",
    wrm="WRM Year 6 · Summer Block 2 · Step 4",
    prereq=[
        dict(q=f'Write the coordinates of P.{vis(G(qgrid(-4, 4, -4, 4, cell=40, fs=24, pts=[(2, -3, "P")]), 6))}{XY}', a="(2, −3)",
             slide="Point P is 2 right and 3 down. What are its coordinates?"),
        dict(q=f'Count 2 left from 1.{vis(G(nline(-3, 3, mark=1), 3))}{big("{B}")}', a="−1",
             slide="What number is 2 left of 1?"),
        dict(q="A translation is a ... Circle one." + choices(["slide", "flip", "turn"]), a="slide",
             slide="Is a translation a slide, a flip or a turn?"),
    ],
    intro=dict(
        vocab=[("translate", "slide a shape: no turn, no flip, same size"), ("vertex", "a corner of a shape"),
               ("corresponding vertex", "the matching corner on the other shape")],
        svg=G(qgrid(-5, 5, -5, 5, cell=30, shapes=[(TRI, SH_A, "A"), (move(TRI, 5, -3), SH_B, "B")], arrows=[(-4, 1, 5, -3)])),
        rule="A translation slides a shape. It does not turn or flip. Every vertex moves the same way. Right and left change x. Up and down change y.",
        stem="Shape A is translated ___ squares right / left and ___ squares up / down.",
    ),
    ido=[
        dict(prompt="Complete the translation from P to Q.",
             svg=G(qgrid(-5, 5, -5, 5, cell=30, pts=[(-3, -1, "P"), (2, 1, "Q")], arrows=[(-3, -1, 5, 2)])), work=RU,
             a="5 squares right and 2 squares up"),
        dict(prompt="Translate the triangle 4 squares right and 3 squares down.",
             svg=GW(qgrid(-5, 5, -5, 5, cell=32, shapes=[(TRI, SH_A, "A")])), work="",
             a="New vertices (0, −2), (2, −2), (0, 1)."),
        dict(prompt="(2, 3) is translated 4 squares right and 5 squares down. Write the new coordinates.", svg=None, work=XY,
             a="(6, −2)"),
    ],
    wedo=[
        dict(prompt="Saad says: “A to B is 2 squares right and 2 squares up.” Circle Yes or No. Explain.",
             svg=G(qgrid(-5, 5, -5, 5, cell=30, shapes=[(SQA, SH_A, "A"), (SQB, SH_B, "B")])),
             work=f'<p class="frame">{pick("Yes", "No")}</p>',
             a="No. Saad counted the gap. Corresponding vertices: 4 squares right and 4 squares up."),
        dict(prompt="Translate the rectangle 3 squares left and 2 squares up.",
             svg=GW(qgrid(-5, 5, -5, 5, cell=32, shapes=[(REC, SH_A, "")])), work="",
             a="New vertices (−2, −2), (1, −2), (1, 0), (−2, 0)."),
        dict(wide=True, prompt="1. Label the x-axis, the y-axis and the origin. 2. Number each axis 0 to 6. 3. Plot A (0, 5) and B (3, 0).",
             svg=uniq(bare_axes(6, cell=44)), work="",
             a="x across, y up, origin (0, 0) at the corner; A on the y-axis at 5; B on the x-axis at 3."),
        dict(wide=True, prompt="Circle all the shapes that are translations of A.",
             svg=G(qgrid(-5, 5, -5, 5, cell=30, shapes=[(TA, SH_A, "A"), (TB, SH_B, "B"), (TC, SH_B, "C"), (TD, SH_B, "D")])),
             work=choices(["B", "C", "D"]), a="B and D. C is flipped, so it is not a translation."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the translation from P to Q.",
             svg=G(qgrid(-5, 5, -5, 5, cell=30, pts=[(-2, 3, "P"), (3, 3, "Q")])), work=fr("{B} squares right"), a="5 squares right"),
        dict(stars=1, prompt="Translate A 3 squares down. Write the new coordinates.",
             svg=GW(qgrid(-5, 5, -5, 5, cell=30, pts=[(1, 4, "A")])), work=XY, a="(1, 1)"),
        dict(stars=1, prompt="Translate the triangle 6 squares left.",
             svg=GW(qgrid(-5, 5, -5, 5, cell=32, shapes=[(T3, SH_A, "")])), work="", a="New vertices (−5, 1), (−4, 5), (−3, 4)."),
        dict(stars=2, prompt="(−1, 2) is translated 4 squares right and 3 squares down. Circle the new point.", svg=None,
             work=mc(["(3, −1)", "(−5, 5)", "(3, 5)", "(−1, −1)"]), a="a) (3, −1)"),
        dict(stars=2, prompt="Complete the translation from A to B. Use a corresponding vertex.",
             svg=G(qgrid(-5, 5, -5, 5, cell=30, shapes=[(T5, SH_A, "A"), (move(T5, 5, 4), SH_B, "B")])), work=RU,
             a="5 squares right and 4 squares up"),
        dict(stars=2, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows("A translation turns a shape.", "(2, 1) moved 3 left is (−1, 1).",
                          "Up and down change x."),
             a="False. True. False (up and down change y)."),
        dict(stars=3, prompt="A shape has vertices (−5, 5), (−5, 1), (−1, 2) and (−1, 4). Translate it 3 squares right and 4 squares down. Draw the new shape.",
             svg=GW(qgrid(-5, 5, -5, 5, cell=32, shapes=[(QD, SH_A, "")])), work="",
             a="New vertices (−2, 1), (−2, −3), (2, −2), (2, 0)."),
        dict(stars=3, work=True, multistep=True,
             prompt="A point is translated 4 squares left and 2 squares up. Now it is at (−1, 3). Find where it started.",
             a="Work backwards: 4 right, 2 down. −1 + 4 = 3, 3 − 2 = 1. It started at (3, 1)."),
    ],
    exit=[
        dict(wide=True, prompt="(1, 4) is translated 3 squares right and 6 squares down. Write the new coordinates.", work=XY, a="(4, −2)"),
        dict(wide=True, prompt="Complete the translation from (−1, 2) to (3, −1).", work=fr("{B} squares right and {B} squares down"),
             a="4 squares right and 3 squares down"),
    ],
)
L["student_intro"] = "In this lesson we will translate points and shapes. A translation is a slide."

L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 2 · Step 4 · Translations"
L["guide_url"] = "https://drive.google.com/file/d/1IWKv2XCmP9pm4b4-mrKaXQW5bUFWByOZ/view"
L["guide"] = guide(
    one="A translation slides a point or shape a set number of squares, with no turn, no flip and no change of size: “Shape A is translated ___ squares right and ___ squares up.”",
    dnm="Count from one vertex to its corresponding vertex, never the gap between shapes. Say right or left first, then up or down. Right and left change x; up and down change y.",
    model="A four-quadrant grid and tracing paper: trace the shape, slide the paper the given squares, then mark each vertex.",
    avoid="Reflections and rotations (next steps). Measuring the gap between shapes. Dropping the direction word.",
    strands=["divide (fluency)", "measurement (last week)", "angles (last month)", "addition (last term)"],
    checks=["Read a point in 4 quadrants: (2, −3).", "Count left past 0: 2 left of 1 is −1.", "A translation is a slide."],
    gate="if plotting points with negative numbers is not secure, go back to reading and plotting in 4 quadrants. Run the instructional assistant pre-teach (translate points in the first quadrant) first.",
    vocab=[("translate", "slide a shape: no turn, no flip, same size"), ("vertex", "a corner of a shape"),
           ("corresponding vertex", "the matching corner on the other shape")],
    words=["“To translate means to slide: no turning, no flipping.”", "“How many squares right or left? How many up or down?”",
           "“Move 1 vertex, then move every vertex the same way.”", "“Is it the corresponding vertex, the same corner on both shapes?”",
           "“What happens to the x-coordinate? To the y-coordinate?”"],
    routine="Mark 1 vertex. Count right or left. Count up or down. Plot the new vertex. Repeat for every vertex. Join them. Say the translation.",
    route=["Recap: translate = slide, no turn or flip.", "Translate 1 point in 1 direction.", "Translate 1 point in 2 directions; say the stem.",
           "Translate a shape: every vertex the same way.", "Describe a shape's move with a corresponding vertex.",
           "Link to coordinates: x for right and left, y for up and down."],
    ido_watch=["<b>Counts the gap between shapes:</b> “Track 1 corner to its matching corner.”",
               "<b>Swaps left and right:</b> “Right or left? Up or down? Say both.”"],
    talk="Partner A slides a finger from a vertex and says the move. Partner B checks with a different vertex: “Every vertex moves ___ right and ___ up.” Swap.",
    wedo_watch=["<b>Agrees with Saad:</b> “Pick the bottom-left corner of A. Find the bottom-left corner of B. Count.”",
                "<b>Circles C:</b> “Is it the same way around? A flip is not a translation.”",
                "<b>Puts the origin in the middle:</b> “The origin is where the axes meet: (0, 0).”"],
    stuck="Translate 1 point first, then the whole shape. Use tracing paper: trace, slide, mark.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. The ★★★ backwards problem has grid paper.",
    skip="Protect: translate a point in 2 directions and translate a shape vertex by vertex. Leave the ★★★ problems until the vertex method is secure.",
    exits=["(1, 4) moved 3 right, 6 down = (4, −2): applies a translation to coordinates across 0.", "(−1, 2) to (3, −1): describes a move with both directions."],
    show="Show shapes A and C. “Is C a translation of A? How do you know?” (No: it is flipped. A translation keeps the same way around.)",
    stems="“Shape A is translated ___ squares right and ___ squares up.” “(__, __) translated ___ right is (__, __).” “I moved every vertex the same way.”",
    support="Tracing paper, the coordinate grid tool, a number line from −5 to 5, an arrow card for each direction.",
)
finish_warm(L, WARM4, "Counters in groups for box 1; a meter stick for box 2; a bar of 180 for box 3; place value counters for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: translate, vertex and corresponding vertex.",
                      point="A translation slides the whole shape, so every vertex moves the same number of squares the same way. The shape stays the same size and the same way around.",
                      ell="Slide a hand across the desk: “translate.” Touch a corner: “vertex.” Touch the same corner on 2 cards: “corresponding.” Students copy and echo.",
                      student="“Shape A is translated ___ squares right and ___ squares up.” Choral, partner, alone.",
                      tier2="Trace shape A on tracing paper. Slide it right, then down. Mark the corners. It still fits exactly.",
                      watch="Counting the gap between shapes. Response: “Pick 1 corner. Find the same corner on the other shape. Count from there.”")

attach(L, {
    "prereq": [
        N("In this problem we read a point.", "Right of 0 is positive x; below 0 is negative y, so P is (2, −3).", ["Start at 0.", "Count across: 2 right.", "Count down: 3, so −3."],
          "Frame: “P is at (2, −3).”", "Use a finger on the grid.", "Writing (−3, 2). Response: “Across first, then up or down.”", tools=[GR]),
        N("In this problem we count past 0.", "Left on the x-axis is counting back: 1, 0, −1.", ["Start at 1.", "Count 2 left: 0, −1."],
          "Frame: “2 left of 1 is −1.”", "Count on a number line.", "Saying 3. Response: “Left means count back.”", tools=[NL(-3, 3)]),
        N("In this problem we name a translation.", "A translation is a slide: the shape does not turn or flip.", ["Slide a book.", "Did it turn? No."],
          "Frame: “A translation is a slide.”", "Slide a card on the desk.", "Choosing flip. Response: “Does a slide flip it over?”",
          stuck="Gate: if 4-quadrant points are not secure, go back to plotting in 4 quadrants."),
    ],
    "ido": [
        N("In this problem we describe a point's move.", "The orange arrow is the right move, the green arrow the up move: P slides 5 right and 2 up to Q.",
          ["Start at P.", "Count right to Q's x: 5.", "Count up to Q: 2.", "Say the stem."], "Frame: “P is translated 5 squares right and 2 squares up.”",
          "Trace the arrows with a finger.", "Counting diagonally. Response: “Right first, then up.”", say="“How many squares right? How many up?”", tools=[GR]),
        N("In this problem we translate a shape.", "Every vertex moves 4 right and 3 down, so the shape stays the same size and way around.",
          ["Mark 1 vertex.", "Count 4 right, 3 down. Plot it.", "Repeat for each vertex.", "Join the new vertices."],
          "Frame: “I moved every vertex 4 right and 3 down.”", "Use tracing paper: trace, slide, mark.",
          "Moving only 1 vertex. Response: “Every vertex moves the same way.”", say="“Move 1 vertex, then move every vertex the same way.”", tools=[GR]),
        N("In this problem we link the move to coordinates.", "Right adds to x: 2 + 4 = 6. Down takes from y: 3 − 5 = −2. So (6, −2).",
          ["Right 4: x is 2 + 4 = 6.", "Down 5: y is 3 − 5 = −2.", "Write (6, −2)."], "Frame: “(2, 3) translated 4 right and 5 down is (6, −2).”",
          "Count down past 0 on the y-axis.", "Writing (6, 2). Response: “Count down past 0: 3, 2, 1, 0, −1, −2.”",
          say="“What happens to the x-coordinate? To the y-coordinate?”", tools=[GR, NL(-3, 4)]),
    ],
    "wedo": [
        N("In this problem we check what Saad says.", "Saad counted the gap. Corresponding vertices (bottom-left to bottom-left) move 4 right and 4 up.",
          ["Pick the bottom-left of A.", "Find the bottom-left of B.", "Count right: 4. Count up: 4.", "Saad is not right."],
          "Frame: “Saad is not right because ___.”", "Put a finger on the matching corners.", "Agreeing with Saad. Response: “Did you count from a corner to the same corner?”",
          tools=[GR]),
        N("In this problem we translate a rectangle.", "Left takes from x, up adds to y: (1, −4) goes to (−2, −2). Every vertex the same.",
          ["Mark 1 vertex.", "Count 3 left, 2 up.", "Repeat for all 4 vertices.", "Join them."],
          "Frame: “I moved every vertex 3 left and 2 up.”", "Use tracing paper.", "Going right. Response: “Left: count back toward the y-axis.”", tools=[GR]),
        N("In this problem we label and number a grid.", "The axes meet at the origin (0, 0). x goes across, y goes up. A point with x = 0 sits on the y-axis.",
          ["Write x on the across axis, y on the up axis.", "Write 0 where they meet: the origin.", "Number each axis 1 to 6.", "Plot A (0, 5): 0 across, 5 up.", "Plot B (3, 0): 3 across, 0 up."],
          "Frame: “The origin is (0, 0).”", "Point and say: across, up.", "Plotting A at (5, 0). Response: “0 across means you stay on the y-axis.”",
          tools=[CG([(0, 5, "A"), (3, 0, "B")])]),
        N("In this problem we find translations.", "B and D are the same shape, size and way around as A: slides. C is flipped.",
          ["Look at A's right angle corner.", "Check each shape: same way around?", "Circle every slide."],
          "Frame: “B and D are translations. C is not, because ___.”", "Trace A and slide the paper.", "Circling C. Response: “Is it flipped?”", tools=[GR]),
    ],
    "youdo": [
        N("In this problem we describe a move.", "★ Q is level with P, so only a right move: 5 squares.", ["Start at P.", "Count right to Q."],
          "Frame: “P is translated 5 squares right.”", "Use a finger.", "Counting the dots. Response: “Count the squares you jump.”",
          tell="“Count the jumps, not the dots.”", tools=[GR]),
        N("In this problem we translate a point.", "★ Down changes y only: 4 − 3 = 1, so (1, 1).", ["Count 3 down from A.", "Plot it.", "Write the coordinates."],
          "Frame: “A translated 3 down is (1, 1).”", "Count with a finger.", "Changing x. Response: “Down changes y.”",
          tell="“Down changes the second number.”", tools=[GR]),
        N("In this problem we translate a triangle.", "★ Each vertex moves 6 left: x goes down by 6.", ["Mark 1 vertex.", "Count 6 left. Plot.", "Repeat. Join."],
          "Frame: “I moved every vertex 6 left.”", "Use tracing paper.", "Moving 1 vertex. Response: “Every vertex.”",
          tell="“Move every corner. Then join them.”", tools=[GR]),
        N("In this problem we choose the new point.", "★★ x: −1 + 4 = 3. y: 2 − 3 = −1. So (3, −1).", ["Right 4: change x.", "Down 3: change y.", "Circle it."],
          "Frame: “The new point is (3, −1).”", "Count on a number line.", "Choosing (−5, 5). Response: “Right adds, down takes away.”",
          tell="“Right and left: x. Up and down: y.”", tools=[GR, NL(-5, 5)]),
        N("In this problem we describe a shape's move.", "★★ Corresponding vertex: bottom-left of A to bottom-left of B is 5 right and 4 up.",
          ["Pick 1 corner of A.", "Find the same corner on B.", "Count right, then up."], "Frame: “A is translated ___ right and ___ up.”",
          "Mark the matching corners.", "Counting the gap. Response: “Corner to the same corner.”", tell="“Use the same corner on both shapes.”", tools=[GR]),
        N("In this problem we check 3 sentences.", "★★ A translation never turns; left changes x; up and down change y.", ["Read 1 sentence.", "Test it on the grid.", "Circle True or False."],
          "Teach True = right, False = not right.", "Test each one with a finger.", "Calling sentence 3 true. Response: “Up and down: which number?”",
          tell="“Test each one on the grid.”", tools=[GR]),
        N("In this problem we translate from coordinates.", "★★★ Every vertex: x + 3, y − 4. (−5, 5) goes to (−2, 1).", ["Move 1 vertex 3 right, 4 down.", "Plot it.", "Repeat for the other 3.", "Join."],
          "Frame: “I moved every vertex 3 right and 4 down.”", "Plot 1 vertex at a time.", "Mixing x and y. Response: “Right changes x.”",
          tell="“1 vertex at a time.”", reveals="Translates a shape across 0. Skip if overloaded.", tools=[GR]),
        N("In this problem we work backwards.", "★★★ Undo the move: 4 right and 2 down. (−1 + 4, 3 − 2) = (3, 1).", ["Undo left: go right 4.", "Undo up: go down 2.", "Write the start."],
          "Frame: “It started at (3, 1).”", "Draw the point and move back.", "Moving left again. Response: “Undo means the opposite way.”",
          tell="“Step 1: undo left. Step 2: undo up.”", reveals="Reverses a translation. Skip if overloaded.", tools=[GR, NL(-5, 5)]),
    ],
    "exit": [
        N("In this problem we translate a point.", "x: 1 + 3 = 4. y: 4 − 6 = −2. (4, −2).", ["Change x, then y."], "Read the question aloud.", "Read aloud.",
          "Writing (4, 2). Note it; reteach counting past 0.", reveals="Applies a translation to coordinates."),
        N("In this problem we describe a move.", "4 right and 3 down.", ["Count x, then y."], "Read the question aloud.", "Read aloud.",
          "Saying up. Note it for tomorrow.", reveals="Describes a move with both directions."),
    ],
})
big_boxes(L)
finish(L)


# ---------- 26 Nov: visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


# coordgrid has only the first quadrant (no xmin / ymin): points with a negative coordinate use 10 by 10 grid paper instead
C4 = lambda pts, m=5: ({"k": "coordgrid", "xmax": m, "ymax": m, "points": [list(p) for p in pts]} if all(p[0] >= 0 and p[1] >= 0 for p in pts) else GR)


def PT(p, dx, dy, say=None):
    """translate one point (on a 0 to 10 grid shifted by 5 for the gridmap) by dx, dy."""
    x, y = p
    q = (x + dx, y + dy)
    h = f"{abs(dx)} {'right' if dx >= 0 else 'left'}" if dx else ""
    v = f"{abs(dy)} {'up' if dy >= 0 else 'down'}" if dy else ""
    mv = " and ".join(m for m in (h, v) if m)
    return _S([f"Put a counter on ({x}, {y}) on a floor grid or grid board.", f"Slide it {mv}, one square at a time, counting aloud.", f"Read the new point: ({q[0]}, {q[1]})."],
              [f"Draw the move as 2 arrows: across, then up or down.", f"Right or left changes x: {x} → {q[0]}. Up or down changes y: {y} → {q[1]}."],
              say or f"“({x}, {y}) translated {mv} is ({q[0]}, {q[1]}).”",
              [C4([(x, y, "A"), (q[0], q[1], "B")]), {"k": "numberline", "from": -5, "to": 6, "step": 1, "labels": "all", "jumps": [[x, q[0], f"{dx:+d}"]] if dx else [[y, q[1], f"{dy:+d}"]]}])


def SH(pts, dx, dy, say=None):
    """translate a shape: tracing paper and a counter on each vertex."""
    new = [(x + dx, y + dy) for x, y in pts]
    h = f"{abs(dx)} {'right' if dx >= 0 else 'left'}" if dx else ""
    v = f"{abs(dy)} {'up' if dy >= 0 else 'down'}" if dy else ""
    mv = " and ".join(m for m in (h, v) if m)
    return _S(["Trace the shape on tracing paper and mark each vertex.", f"Slide the paper {mv}. Do not turn it.", "Put a counter on each new vertex, then join them."],
              [f"Move 1 vertex at a time: {pts[0]} → {new[0]}.", "Draw the new shape. Check it is the same size and way around."],
              say or f"“Every vertex moves {mv}.”", [C4([(x, y, "") for x, y in pts] + [(x, y, "") for x, y in new])])


_add_support(L, {
    "prereq": [
        _S(["Walk on a floor grid from the origin: 2 steps right, 3 steps down.", "Stand on P."], ["Draw arrows: across 2, down 3. Write (2, −3)."], "“Across first, then up or down.”",
           [C4([(2, -3, "P")])]),
        _S(["Put a counter on 1 on a floor number line.", "Jump 2 left: 0, −1."], ["Number line −3 to 3: jump back 2."], "“Left means count back, past 0.”",
           [{"k": "numberline", "from": -3, "to": 3, "step": 1, "labels": "all", "jumps": [[1, -1, "− 2"]]}]),
        _S(["Slide a book across the desk: it does not turn or flip.", "Flip it, then turn it: compare."], ["Draw a shape and its slide with an arrow."], "“A translation is a slide.”",
           [{"k": "shapes2d", "shape": "right triangle"}]),
    ],
    "ido": [PT((-3, -1), 5, 2), SH(TRI, 4, -3), PT((2, 3), 4, -5)],
    "wedo": [
        _S(["Cut out shape A on tracing paper. Put a counter on its bottom-left vertex.", "Slide it onto B. Count the squares the counter moved: 4 right, 4 up."],
           ["Draw an arrow from A's bottom-left corner to B's bottom-left corner."], "“Count from a corner to the same corner, not the gap.”", [C4([(-4, -4, "A"), (0, 0, "B")])]),
        SH(REC, -3, 2),
        _S(["Lay 2 rulers as axes on squared paper. Write x across and y up.", "Put a counter where they meet: the origin (0, 0).", "Count 5 up the y-axis for A, 3 across for B."],
           ["Draw the axes, number them 0 to 6, mark A and B."], "“A point with x = 0 sits on the y-axis.”", [C4([(0, 5, "A"), (3, 0, "B")], 6)]),
        _S(["Trace A. Slide the tracing paper onto B, C and D.", "It fits B and D without flipping. For C you must flip it."], ["Mark the right-angle corner on each shape."], "“A slide keeps the shape the same way around.”",
           [C4([(-4, 2, "A"), (1, 2, "B"), (-4, -2, "C"), (2, -4, "D")])]),
    ],
    "youdo": [PT((-2, 3), 5, 0), PT((1, 4), 0, -3), SH(T3, -6, 0), PT((-1, 2), 4, -3),
              _S(["Put a counter on A's bottom-left vertex.", "Slide it to B's bottom-left vertex: 5 right, 4 up."], ["Draw the arrow corner to corner."], "“Use a corresponding vertex.”",
                 [C4([(-4, -3, "A"), (1, 1, "B")])]),
              _S(["Slide a paper shape: does it turn? No.", "Put a counter on (2, 1). Slide 3 left: (−1, 1).", "Slide it up: only the second number changes."], ["Draw each test on the grid."],
                 "“Right and left change x. Up and down change y.”", [C4([(2, 1, "A"), (-1, 1, "B")])]),
              SH(QD, 3, -4),
              _S(["Put a counter on (−1, 3).", "Undo the move: slide 4 right and 2 down.", "Read the start: (3, 1)."], ["Draw the move backwards with arrows."], "“Undo: go the opposite way.”",
                 [C4([(-1, 3, "end"), (3, 1, "start")])])],
    "exit": [PT((1, 4), 3, -6), PT((-1, 2), 4, -3, "“From (−1, 2) to (3, −1): 4 right and 3 down.”")],
})

L["warm4_guides"] = [
    gd(intro="In this box we divide 48 by 6.", steps=["Think: 6 times what is 48?", "6 × 8 = 48.", "Write 8."],
       point="Division undoes multiplication: 48 shared into 6 equal groups is 8 each.", ell="Frame: “48 divided by 6 is ___.”", tier2="Multiplication chart: column 6, find 48.",
       watch="Writing 7 or 9. Response: “Check: 6 × 8 = 48.”", tools=[{"k": "multchart", "col": 6, "hit": [8, 6]}, {"k": "array", "rows": 6, "cols": 8}],
       support=_S(["Take 48 counters. Share into 6 rows.", "Count one row: 8."], ["Draw 48 as 6 rows of 8."], "“How many 6s make 48?”", [{"k": "array", "rows": 6, "cols": 8}])),
    gd(intro="In this box we convert 7 meters to centimeters.", steps=["1 m = 100 cm.", "7 m = 7 × 100 cm.", "Write 700."],
       point="Each meter is 100 centimeters, so 7 meters is 7 groups of 100.", ell="Frame: “7 meters is ___ centimeters.”", tier2="Conversion table: 1 to 7 m.",
       watch="Writing 70 or 7,000. Response: “1 meter is 100 centimeters.”", tools=[{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4, 5, 6, 7]}],
       support=_S(["Lay 7 meter sticks end to end.", "Count in 100s to 700."], ["Draw 7 bars of 100 cm."], "“7 meters is 7 hundred centimeters.”",
                  [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4, 5, 6, 7]}])),
    gd(intro="In this box we find the missing angle in a triangle.", steps=["The angles in a triangle sum to 180°.", "180 − 90 = 90.", "90 − 35 = 55°."],
       point="The 3 angles of a triangle make a straight line: 180°.", ell="Frame: “The missing angle is ___°.”", tier2="A bar of 180: 90, 35 and ?.",
       watch="Writing 145 (180 − 35). Response: “Take away both angles.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [90, 35, "?"], "answer": 55}, {"k": "angle", "deg": 55}],
       support=_S(["Tear the 3 corners off a paper right triangle: they make a straight line.", "Take away 90 and 35: 55 is left."], ["Bar of 180: 90, 35, 55."], "“180 − 90 − 35 = 55.”",
                  [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [90, 35, "?"], "answer": 55}])),
    gd(intro="In this box we add 4,750 + 2,368.", steps=["Ones: 0 + 8 = 8.", "Tens: 5 + 6 = 11. Exchange 10 tens.", "Hundreds: 7 + 3 + 1 = 11. Exchange.", "Thousands: 4 + 2 + 1 = 7. Write 7,118."],
       point="10 in a place makes 1 of the next place.", ell="Frame: “4,750 plus 2,368 is ___.”", tier2="Place value counters on a chart.",
       watch="Writing 6,018 (no exchanges). Response: “11 tens: exchange 10 for 1 hundred.”", tools=[{"k": "column", "op": "+", "a": "4,750", "b": "2,368"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4750}],
       support=_S(["Show both numbers with place value counters.", "Join each place, ones first.", "Exchange 10 for 1 in the next place."], ["Column method on squared paper."],
                  "“We exchange when a place has 10 or more.”", [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4750}, {"k": "column", "op": "+", "a": "4,750", "b": "2,368"}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Translations in four quadrants are Grade 8 (8.G.A.1, 8.G.A.3) with Grade 6 coordinates (6.NS.C.6)."
