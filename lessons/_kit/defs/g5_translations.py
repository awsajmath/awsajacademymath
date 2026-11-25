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
    Wm(f'Write the coordinates of A.{vis(G(qgrid(-4, 4, -4, 4, cell=30, pts=[(-3, 2, "A")]), 6))}{XY}', "(−3, 2)",
       "Point A is 3 left and 2 up. What are its coordinates?", "Coordinates", "last week"),
    calc("180° − 90° − 35° =", "55°", "Angles", "last month"),
    calc("3.6 × 4 =", "14.4", "Decimals", "last term"),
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
        dict(q=f'Write the coordinates of P.{vis(G(qgrid(-4, 4, -4, 4, cell=30, pts=[(2, -3, "P")]), 6))}{XY}', a="(2, −3)",
             slide="Point P is 2 right and 3 down. What are its coordinates?"),
        dict(q=f'Count 2 left from 1.{vis(uniq(nline(-3, 3, mark=1)))}{big("{B}")}', a="−1",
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
        dict(prompt="Tiny says: “A to B is 2 squares right and 2 squares up.” Is Tiny right? Explain.",
             svg=G(qgrid(-5, 5, -5, 5, cell=30, shapes=[(SQA, SH_A, "A"), (SQB, SH_B, "B")])),
             work=f'<p class="frame">{pick("Yes", "No")}</p>',
             a="No. Tiny counted the gap. Corresponding vertices: 4 squares right and 4 squares up."),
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
        dict(wide=True, prompt="(2, 3) is translated 4 squares right and 5 squares down. Write the new coordinates.", work=XY, a="(6, −2)"),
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
    strands=["divide (fluency)", "coordinates (last week)", "angles (last month)", "decimals (last term)"],
    checks=["Read a point in 4 quadrants: (2, −3).", "Count left past 0: 2 left of 1 is −1.", "A translation is a slide."],
    gate="if plotting points with negative numbers is not secure, go back to reading and plotting in 4 quadrants. Run the TA pre-teach (translate points in the first quadrant) first.",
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
    wedo_watch=["<b>Agrees with Tiny:</b> “Pick the bottom-left corner of A. Find the bottom-left corner of B. Count.”",
                "<b>Circles C:</b> “Is it the same way round? A flip is not a translation.”",
                "<b>Puts the origin in the middle:</b> “The origin is where the axes meet: (0, 0).”"],
    stuck="Translate 1 point first, then the whole shape. Use tracing paper: trace, slide, mark.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. The ★★★ backwards problem has grid paper.",
    skip="Protect: translate a point in 2 directions and translate a shape vertex by vertex. Leave the ★★★ problems until the vertex method is secure.",
    exits=["(2, 3) moved 4 right, 5 down: applies a translation to coordinates across 0.", "(−1, 2) to (3, −1): describes a move with both directions."],
    show="Show shapes A and C. “Is C a translation of A? How do you know?” (No: it is flipped. A translation keeps the same way round.)",
    stems="“Shape A is translated ___ squares right and ___ squares up.” “(__, __) translated ___ right is (__, __).” “I moved every vertex the same way.”",
    support="Tracing paper, the coordinate grid tool, a number line from −5 to 5, an arrow card for each direction.",
)
finish_warm(L, WARM4, "Counters in groups for box 1; a finger on the grid for box 2; a number line for boxes 3 and 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: translate, vertex and corresponding vertex.",
                      point="A translation slides the whole shape, so every vertex moves the same number of squares the same way. The shape stays the same size and the same way round.",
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
        N("In this problem we translate a shape.", "Every vertex moves 4 right and 3 down, so the shape stays the same size and way round.",
          ["Mark 1 vertex.", "Count 4 right, 3 down. Plot it.", "Repeat for each vertex.", "Join the new vertices."],
          "Frame: “I moved every vertex 4 right and 3 down.”", "Use tracing paper: trace, slide, mark.",
          "Moving only 1 vertex. Response: “Every vertex moves the same way.”", say="“Move 1 vertex, then move every vertex the same way.”", tools=[GR]),
        N("In this problem we link the move to coordinates.", "Right adds to x: 2 + 4 = 6. Down takes from y: 3 − 5 = −2. So (6, −2).",
          ["Right 4: x is 2 + 4 = 6.", "Down 5: y is 3 − 5 = −2.", "Write (6, −2)."], "Frame: “(2, 3) translated 4 right and 5 down is (6, −2).”",
          "Count down past 0 on the y-axis.", "Writing (6, 2). Response: “Count down past 0: 3, 2, 1, 0, −1, −2.”",
          say="“What happens to the x-coordinate? To the y-coordinate?”", tools=[GR, NL(-3, 4)]),
    ],
    "wedo": [
        N("In this problem we check what Tiny says.", "Tiny counted the gap. Corresponding vertices (bottom-left to bottom-left) move 4 right and 4 up.",
          ["Pick the bottom-left of A.", "Find the bottom-left of B.", "Count right: 4. Count up: 4.", "Tiny is not right."],
          "Frame: “Tiny is not right because ___.”", "Put a finger on the matching corners.", "Agreeing with Tiny. Response: “Did you count from a corner to the same corner?”",
          tools=[GR]),
        N("In this problem we translate a rectangle.", "Left takes from x, up adds to y: (1, −4) goes to (−2, −2). Every vertex the same.",
          ["Mark 1 vertex.", "Count 3 left, 2 up.", "Repeat for all 4 vertices.", "Join them."],
          "Frame: “I moved every vertex 3 left and 2 up.”", "Use tracing paper.", "Going right. Response: “Left: count back toward the y-axis.”", tools=[GR]),
        N("In this problem we label and number a grid.", "The axes meet at the origin (0, 0). x goes across, y goes up. A point with x = 0 sits on the y-axis.",
          ["Write x on the across axis, y on the up axis.", "Write 0 where they meet: the origin.", "Number each axis 1 to 6.", "Plot A (0, 5): 0 across, 5 up.", "Plot B (3, 0): 3 across, 0 up."],
          "Frame: “The origin is (0, 0).”", "Point and say: across, up.", "Plotting A at (5, 0). Response: “0 across means you stay on the y-axis.”",
          tools=[CG([(0, 5, "A"), (3, 0, "B")])]),
        N("In this problem we find translations.", "B and D are the same shape, size and way round as A: slides. C is flipped.",
          ["Look at A's right angle corner.", "Check each shape: same way round?", "Circle every slide."],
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
        N("In this problem we translate a point.", "(6, −2).", ["Change x, then y."], "Read the question aloud.", "Read aloud.",
          "Writing (6, 2). Note it; reteach counting past 0.", reveals="Applies a translation to coordinates."),
        N("In this problem we describe a move.", "4 right and 3 down.", ["Count x, then y."], "Read the question aloud.", "Read aloud.",
          "Saying up. Note it for tomorrow.", reveals="Describes a move with both directions."),
    ],
})
big_boxes(L)
finish(L)
