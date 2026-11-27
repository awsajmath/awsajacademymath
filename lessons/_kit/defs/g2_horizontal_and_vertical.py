"""Grade 2 · Horizontal and vertical (support block).
Sources: WRM Y3 Summer Block 4 (Shape) Step 5 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Pictures redrawn: lines in a row with letters (across, up and down, slanted,
curved), shapes with straight sides, shapes with dashed lines of symmetry, square grid paper to draw on, big capital
letters. Test formats added: circle all that apply, 3-option multiple choice, true or false with "Explain why".
Year build yb53 (24 Nov)."""
from defs._yb53 import (gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, keep_amounts,
                        lineset, tri, row, grid, letters, mc, lines, clk)
from defs._yb48 import angle, angles_row

RECT = [(0, 0), (3, 0), (3, 2), (0, 2)]
TILT = [(1, 0), (2, 1), (1, 2), (0, 1)]
RTRI = [(0, 0), (0, 2), (2.6, 2)]
TRAP = [(0.8, 0), (2.2, 0), (3, 1.6), (0, 1.6)]
ISO = [(1, 0), (2, 2), (0, 2)]
S2D = lambda *names: {"k": "shapes2d", "shapes": list(names)}
GRID = {"k": "grid", "cols": 10, "rows": 6}
HV = fr("horizontal: {S}") + fr("vertical: {S}") + fr("neither: {S}")

WARM4 = [
    calc("6 × 4 =", "24", "Multiplication", "fluency"),
    Wm(wq("How many minutes from 2:10 to 2:45?", None, "{B} minutes"), "35", "How many minutes from 2:10 to 2:45?", "Time", "last week"),
    calc("340 + 250 =", "590", "Addition", "last month"),
    Wm(wq("Is this a right angle?", angle(90, R=90), pick("yes", "no")), "yes", "Is this a right angle?", "Shape", "last term"),
]

L = dict(
    id="G2_Horizontal_and_vertical", warm_h=30, check_h=46,
    tools=["shapes2d", "grid", "angle"],
    grade="Grade 2",
    title="Horizontal and vertical",
    ican="I can find and draw horizontal and vertical lines.",
    ccss="",
    wrm="WRM Year 3 · Summer Block 4 · Step 5",
    prereq=[
        dict(q=wq("Is this a right angle?", angle(90, rot=0, R=80), pick("yes", "no")), a="yes", slide="Is this a right angle?"),
        dict(q=wq("Circle the acute angle.", angles_row([130, 50, 90], R=60, fs=30)), a="B", slide="Circle the acute angle: A 130°, B 50°, C 90°."),
        dict(q=wq("Is this line straight?", lineset(["c"], box=90, letters=False)), a="no", slide="Is this line straight? (a curved line)"),
    ],
    intro=dict(
        vocab=[("horizontal", "straight across, like the horizon"), ("vertical", "straight up and down"),
               ("line of symmetry", "a fold line; both halves match")],
        svg=lineset(["h", "v", "s"], box=140),
        rule="A is horizontal: it goes straight across. B is vertical: it goes straight up and down. C is neither: it slopes.",
        stem="This line is horizontal / vertical / neither because it goes ___.",
    ),
    ido=[
        dict(prompt="Circle the horizontal lines.", svg=lineset(["s", "h", "hs", "c"], box=90, gap=14), work=fr("{S} and {S}"), a="B and C",
             notes="B and C go straight across. Short or long, they are horizontal. A slopes. D curves."),
        dict(prompt="Circle the vertical lines.", svg=lineset(["vs", "d", "v", "h"], box=90, gap=14), work=fr("{S} and {S}"), a="A and C",
             notes="A and C go straight up and down: the top is right above the bottom. B slopes. D goes across."),
    ],
    wedo=[
        dict(prompt="Write H (horizontal), V (vertical), both or neither under each shape.", svg=row([tri(RECT, s=56), tri(TILT, s=56), tri(RTRI, s=56), tri(TRAP, s=50)], gap=24),
             work=fr("A {S}  B {S}  C {S}  D {S}"), a="A both, B neither, C both, D H",
             notes="A has sides across and up and down. B is turned: every side slopes. C has 1 across, 1 up and down. D: only the top and bottom go across."),
        dict(prompt="Is the dashed line of symmetry horizontal, vertical or neither?",
             svg=row([tri(RECT, s=46, dash=[((1.5, -0.3), (1.5, 2.3))]), tri([(0, 0), (2.4, 1), (0, 2)], s=46, dash=[((-0.3, 1), (2.7, 1))]),
                      tri([(0, 0), (2, 0), (2, 2), (0, 2)], s=46, dash=[((-0.2, -0.2), (2.2, 2.2))])], gap=40),
             work=fr("A {S}") + fr("B {S}") + fr("C {S}"), a="A vertical, B horizontal, C neither",
             notes="A: the fold line goes up and down. B: across. C: corner to corner, it slopes, so neither."),
        dict(prompt="Draw a horizontal line 4 squares long.", work=big("4 squares"), calc=True, a="a line straight across, 4 squares long",
             notes="Put the pencil on a corner. Go straight across along a grid line for 4 squares."),
        dict(prompt="Circle all the letters that have a vertical line.", svg=letters("TLOSH"), work=fr("{S}, {S}, {S}"), a="T, L, H",
             notes="T, L and H each have a straight up and down line. O and S curve."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the horizontal lines.", svg=lineset(["h", "v", "d", "hs"], box=90, gap=14), work=fr("{S} and {S}"), a="A and D"),
        dict(stars=1, prompt="Circle the vertical lines.", svg=lineset(["s", "v", "vs", "h"], box=90, gap=14), work=fr("{S} and {S}"), a="B and C"),
        dict(stars=1, prompt="Draw a vertical line 3 squares long.", work=big("3 squares"), calc=True, a="a line straight up and down, 3 squares long"),
        dict(stars=2, prompt="Write horizontal, vertical or neither for each line.", svg=lineset(["d", "hs", "v"], box=110),
             work=fr("A {B}") + fr("B {B}") + fr("C {B}"), a="A neither, B horizontal, C vertical"),
        dict(stars=2, prompt="True or false? A long slanted line is horizontal. Explain why.", svg=lineset(["s"], box=140, letters=False),
             work=TF + fr("because") + lines(1), a="False. It slopes, so it is neither. Length does not matter."),
        dict(stars=2, prompt="Which shape has horizontal and vertical lines? Circle the letter.",
             svg=row([tri(TILT, s=60), tri(RECT, s=60), tri(ISO, s=60)], gap=24), work=choices(["A", "B", "C"]), a="B"),
        dict(stars=3, prompt="Draw a shape with 2 horizontal sides and 2 vertical sides.", work=big("Draw here."), calc=True, a="a rectangle or a square, sides on grid lines"),
        dict(stars=3, prompt="Draw 2 lines of symmetry on the rectangle. Name each line.", svg=tri(RECT, s=60, write=True),
             work=fr("Line 1 is {B}") + fr("Line 2 is {B}"), a="one horizontal line, one vertical line"),
    ],
    exit=[
        dict(wide=True, prompt="Complete the sentences.", work=fr("A line across the page is " + pick("horizontal", "vertical") + ".")
             + fr("A line down the page is " + pick("horizontal", "vertical") + "."), a="horizontal; vertical"),
        dict(prompt="Draw 1 horizontal line and 1 vertical line.", work=big("Draw here."), calc=True, a="one line straight across, one straight up and down"),
    ],
)
L["student_intro"] = "In this lesson we will find and draw horizontal and vertical lines."
finish_warm(L, WARM4, "Count in 4s for 6 × 4; count on in 5s on a clock; add the hundreds, then the tens; check the corner with a paper square.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 4 · Step 5 · Horizontal and vertical"
L["guide_url"] = "https://drive.google.com/file/d/1Vjx1IT0asgHI7qNQLgLhTpKi8plj61FF/view"
L["guide"] = guide(
    one="A horizontal line goes straight across like the horizon; a vertical line goes straight up and down; a slanted or curved line is neither: “This line is ___ because it goes ___.”",
    dnm="horizontal is tied to the horizon (flat, across). Length never decides it. Slanted lines are neither.",
    model="A photo of the sea's horizon, window blinds and tall buildings; a ruler held flat, then upright, beside each line.",
    avoid="Letting length or thickness decide. Saying every line of symmetry is vertical. New words like diagonal (slanted lines are just “neither”).",
    strands=["multiplication (fluency)", "time (last week)", "addition (last month)", "shape (last term)"],
    checks=["A right angle: yes.", "The acute angle is B.", "A curved line is not straight."],
    gate="if a student swaps horizontal and vertical, stop and fix the anchor: horizon, horizontal, flat and across.",
    vocab=[("horizontal", "straight across, like the horizon"), ("vertical", "straight up and down"), ("line of symmetry", "a fold line; both halves match")],
    words=["“Does it go straight across, like the horizon?”", "“Is the top right above the bottom?”",
           "“Horizontal, vertical or neither? How do you know?”", "“Does the length change it?” (No.)"],
    routine="Look at the line, gesture its direction (sweep across or up and down), name it, say why.",
    route=["Anchor horizontal to the horizon: flat, straight across.", "Sort lines: does it go straight across?",
           "Anchor vertical to blinds and buildings: straight up and down.", "Slanted or curved: neither.",
           "Find horizontal and vertical sides in shapes.", "Lines of symmetry: horizontal, vertical, both or neither.", "Draw horizontal and vertical lines on grid paper."],
    ido_watch=["<b>Swaps the 2 words:</b> “Horizon, horizontal: flat and across.”",
               "<b>Says the short line is not horizontal:</b> “Short or long, it still goes straight across.”"],
    talk="Partner A sweeps a hand along a line. Partner B names it. Together: “It is ___ because it goes ___.” Swap.",
    wedo_watch=["<b>Calls the turned square's sides horizontal:</b> “Hold a ruler flat beside it. Does the side match?”",
                "<b>Thinks every fold line is vertical:</b> “Is this fold across or up and down?”"],
    stuck="Hold a ruler flat (horizontal), then upright (vertical) beside the line. Which one matches?",
    indep="Check every student's first ★ problem within 2 minutes. Rulers on the tables. Read each question aloud.",
    skip="Protect: name horizontal, vertical, neither and draw each line. Leave the lines of symmetry (★★★) until naming is secure.",
    exits=["horizontal; vertical: names lines by direction.", "Draws one line straight across and one straight up and down."],
    show="Show a slanted line. “Horizontal, vertical or neither? How do you know?” (Neither: it slopes.)",
    stems="“This line is horizontal because it goes straight across.” “This line is vertical because it goes up and down.” “This line is neither because it slopes.”",
    support="Rulers, a horizon photo, a string with a weight (it hangs vertical), mirrors for symmetry.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: horizontal, vertical, line of symmetry.",
                      point="Lines are named by direction. Across like the horizon: horizontal. Straight up and down: vertical. A sloping line is neither, however long it is.",
                      ell="Sweep a hand across: “horizontal”. Move a hand up and down: “vertical”. Fold paper: “line of symmetry”. Students echo with the gesture.",
                      student="“A is horizontal. B is vertical. C is neither: it slopes.” Choral, partner, alone.",
                      tier2="Lay a ruler on each line, then hold it flat or upright: which way matches?")

attach(L, {
    "prereq": [
        N("In this problem we check a right angle.", "A right angle is a square corner, like the corner of a book.",
          ["Put a paper corner in the angle.", "It fits exactly.", "Yes."], "Frame: “It is a right angle.”",
          "Use a paper square corner.", "Saying no because it is not turned. Response: “Check with the corner.”", tools=[{"k": "angle", "deg": 90}]),
        N("In this problem we find an acute angle.", "An acute angle is smaller than a right angle.",
          ["Check each with a paper corner.", "B is smaller than the corner.", "Circle B."], "Frame: “B is acute.”",
          "Use a paper square corner.", "Circling A (long arms). Response: “Look at the turn, not the arms.”", tools=[{"k": "angle", "deg": 50}]),
        N("In this problem we check a straight line.", "A straight line does not bend; this one curves.",
          ["Lay a ruler on it.", "It does not match.", "No."], "Frame: “It is not straight. It curves.”",
          "Lay a ruler on the line.", "Saying yes. Response: “Does the ruler touch all of it?”", stuck="Gate: practise straight lines with a ruler first."),
    ],
    "ido": [
        N("In this problem we find horizontal lines.", "Horizontal lines go straight across like the horizon, long or short.",
          ["Sweep across each line.", "B and C go straight across.", "A slopes. D curves.", "Circle B and C."],
          "Gesture: sweep a flat hand across.", "Hold a ruler flat beside each line.", "Leaving out C (short). Response: “Short or long, it goes across.”",
          say="“Does it go straight across, like the horizon?”", student="“B and C are horizontal.”", tools=[S2D("square")]),
        N("In this problem we find vertical lines.", "Vertical lines go straight up and down: the top is right above the bottom.",
          ["Move a hand up and down.", "A and C go straight up and down.", "B slopes. D goes across.", "Circle A and C."],
          "Gesture: move a hand straight up and down.", "Hang a string with a weight beside each line.", "Circling B. Response: “Is the top right above the bottom?”"),
    ],
    "wedo": [
        N("In this problem we look at sides of shapes.", "A shape can have horizontal sides, vertical sides, both or neither. Turning a shape changes it.",
          ["A: across and up and down: both.", "B: all sides slope: neither.", "C: one across, one up and down: both.", "D: only top and bottom: H."],
          "Frame: “Shape ___ has ___.”", "Lay a ruler along each side.", "Calling B both (it is a square). Response: “Hold the ruler flat. Does a side match?”",
          tools=[S2D("rectangle", "square", "right triangle", "trapezoid")]),
        N("In this problem we name lines of symmetry.", "A line of symmetry can go across, up and down, or slope.",
          ["A: the fold goes up and down: vertical.", "B: across: horizontal.", "C: corner to corner: neither."],
          "Frame: “The line of symmetry is ___.”", "Fold paper copies of the shapes.", "Saying all are vertical. Response: “Which way does this fold go?”"),
        N("In this problem we draw a horizontal line.", "Follow a grid line straight across for 4 squares.",
          ["Start on a corner.", "Go straight across along a grid line.", "Count 4 squares.", "Stop."], "Frame: “My line goes straight across.”",
          "Hold a ruler on the grid line.", "Counting dots, not squares (5 squares). Response: “Count the squares, not the lines.”", tools=[GRID]),
        N("In this problem we circle all that apply.", "More than 1 answer can be right. Look for a straight up and down part in each letter.",
          ["T: yes.", "L: yes.", "O: no, it curves.", "S: no.", "H: yes."], "Frame: “___ has a vertical line.”",
          "Trace each letter with a finger.", "Circling only 1 letter. Response: “Circle all that have one.”"),
    ],
    "youdo": [
        N("In this problem we find horizontal lines.", "Straight across, long or short.", ["Sweep across each line.", "A and D go across.", "Circle A and D."],
          "Gesture across.", "Hold a ruler flat.", "Missing D (short). Response: “Short lines count too.”", tell="“Straight across, like the sea.”"),
        N("In this problem we find vertical lines.", "Straight up and down, long or short.", ["Move up and down each line.", "B and C.", "Circle them."],
          "Gesture up and down.", "Hang a string beside each.", "Circling A (it slopes). Response: “Is the top right above the bottom?”", tell="“Straight up and down only.”"),
        N("In this problem we draw a vertical line.", "Follow a grid line straight down for 3 squares.", ["Start on a corner.", "Go straight down a grid line.", "Count 3 squares."],
          "Frame: “My line goes up and down.”", "Use a ruler on the grid line.", "Drawing across. Response: “Up and down, like a door.”",
          tell="“Use a ruler. Count the squares.”", tools=[GRID]),
        N("In this problem we name each line.", "Look at the direction, not the length.", ["A slopes: neither.", "B goes across: horizontal.", "C goes up and down: vertical."],
          "Frame: “A is ___.”", "Cover all lines but one.", "Calling A vertical (it is nearly up and down). Response: “Nearly is not enough: neither.”",
          tell="“Slopes? Then it is neither.”"),
        N("In this problem we check a statement.", "Length never decides it; a slanted line is neither, however long.",
          ["Does it go straight across? No.", "It slopes: neither.", "False."], "Frame: “It is false because it slopes.”",
          "Hold a ruler flat beside it.", "Circling true (it is long). Response: “Does a long line have to go across?”", tell="“Look at the direction. Then decide.”"),
        N("In this problem we choose a shape.", "Only the rectangle has sides across and up and down.",
          ["A: turned, all sides slope.", "B: both.", "C: only the bottom is horizontal.", "Circle B."], "Frame: “B has both.”",
          "Lay a ruler on each side.", "Circling A (it is a square). Response: “The square is turned. Check the sides.”",
          tell="“Check every side with a ruler.”", tools=[S2D("rectangle", "square", "isosceles triangle")]),
        N("In this problem we draw a shape.", "A shape with 2 sides across and 2 up and down is a rectangle or square.",
          ["Draw 1 side across.", "Draw 2 sides down.", "Join with 1 more across."], "Frame: “I drew a ___.”",
          "Follow the grid lines with a ruler.", "Drawing a turned square. Response: “Use the grid lines.”",
          tell="“Draw along the grid lines.”", reveals="Links sides to direction.", tools=[GRID]),
        N("In this problem we draw lines of symmetry.", "A rectangle folds in half across and up and down: 1 horizontal, 1 vertical line of symmetry.",
          ["Find the middle of the top and bottom: draw down.", "Find the middle of the sides: draw across.", "Name each line."],
          "Frame: “Line 1 is ___.”", "Fold a paper rectangle both ways.", "Drawing a corner to corner line. Response: “Fold it: do the halves match?”",
          tell="“Fold it in your head. Do the halves match?”", reveals="Names symmetry lines by direction. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we name lines.", "horizontal; vertical.", ["Across: horizontal.", "Down: vertical."], "Read the sentences aloud.", "Read aloud.",
          "Swapping the words. Note it; do not correct now.", reveals="Names lines by direction."),
        N("In this problem we draw lines.", "One across, one up and down.", ["Follow the grid lines."], "Read the question aloud.", "Read aloud.",
          "Drawing a slanted line. Note it for tomorrow.", reveals="Draws horizontal and vertical lines."),
    ],
})
keep_amounts(L)
