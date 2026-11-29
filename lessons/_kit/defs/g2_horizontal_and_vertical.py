"""Grade 2 · Horizontal and vertical (support block).
Sources: WRM Y3 Summer Block 4 (Shape) Step 5 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Pictures redrawn: lines in a row with letters (across, up and down, slanted,
curved), shapes with straight sides, shapes with dashed lines of symmetry, square grid paper to draw on, big capital
letters. Test formats added: circle all that apply, 3-option multiple choice, true or false with "Explain why".
Year build yb53 (24 Nov)."""
from defs._yb53 import (gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, keep_amounts,
                        lineset, tri, row, grid, letters, mc, lines, clk)
from defs._yb44 import clocks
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
    Wm(wq("Find how many minutes from 2:10 to 2:45.", clocks(clk(2, 10, r=70), clk(2, 45, r=70)), "{B} minutes"), "35", "Find how many minutes from 2:10 to 2:45.", "Time", "last week"),
    calc("34 + 25 =", "59", "Addition", "last month"),
    Wm(wq("Count the corners.", tri(TRAP, s=50), "{B} corners"), "4 corners", "Count the corners of the shape.", "Shape", "last term"),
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
        dict(q=wq("Is this line straight?", lineset(["c"], box=90, letters=False), pick("yes", "no")), a="no", slide="Is this line straight? (a curved line)"),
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
        dict(stars=2, prompt="Circle True or False. A long slanted line is horizontal. Explain why.", svg=lineset(["s"], box=140, letters=False),
             work=TF + fr("because") + lines(1), a="False. It slopes, so it is neither. Length does not matter."),
        dict(stars=2, prompt="Circle the shape that has horizontal and vertical lines.",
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
finish_warm(L, WARM4, "Count in 4s for 6 × 4; count on in 5s on a clock; add the tens, then the ones; touch and count each corner.")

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


# ---------- 26 Nov: Visual / concrete support card on every problem; warm-up wording and tools ----------
from lessons import _gd as _gdl
def _sup(p, concrete, visual, say, tools, ideas=None):
    s = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: s["ideas"] = ideas
    p["guide"] = str(p.get("guide", "")) + _gdl(support=s)
HV90 = {"k": "angle", "deg": 90, "label": "Horizontal base, vertical arm"}
RUL = ["Hold a ruler flat (horizontal) beside each line.", "Then hold it upright (vertical).", "Which one matches the line?"]
STR = ["Hang a string with a weight: it hangs vertical.", "Lay a pencil flat on the table: it is horizontal."]
for p, s in zip(L["prereq"] + L["ido"] + L["wedo"] + L["youdo"] + L["exit"], [
    (["Fold a paper to make a square corner.", "Put it in the angle: it fits exactly."], ["Draw a small square in the corner.", "That box means a right angle."], "“A square corner is a right angle.”", [{"k": "angle", "deg": 90}]),
    (["Put the paper square corner on each angle.", "B is smaller than the corner: acute."], ["Draw the square corner over each angle.", "The angle inside the corner is acute."], "“Acute is smaller than a right angle.”", [{"k": "angle", "deg": 50}, {"k": "angle", "deg": 130}]),
    (["Lay a ruler on the line.", "The ruler is straight, the line bends: not straight."], ["Draw a straight line next to it with a ruler.", "Compare: the curve bends."], "“A straight line does not bend.”", [{"k": "shapes2d", "shapes": ["circle", "square"], "show": ["sides"]}]),
    (RUL, ["Draw the horizon of the sea.", "Draw an arrow straight across under B and C."], "“Straight across, like the horizon: horizontal.”", [HV90, GRID]),
    (STR + ["Hold the string beside A and C: they match."], ["Draw a door.", "Its sides go straight up and down, like A and C."], "“The top is right above the bottom: vertical.”", [HV90, GRID]),
    (RUL + ["Lay the ruler along each side of the 4 shapes."], ["Color horizontal sides red and vertical sides blue.", "Count the colors on each shape."], "“Turning a shape changes its sides.”", [S2D("rectangle", "square", "right triangle", "trapezoid"), {"k": "shapes2d", "shapes": [{"name": "square", "rotate": 45}]}]),
    (["Cut out the 3 shapes in paper.", "Fold each on the dashed line: the halves match.", "Hold the fold up: across, up and down, or sloping?"], ["Draw an arrow along each dashed line.", "Across: horizontal. Up and down: vertical. Corner to corner: neither."], "“A fold line can go any way.”", [{"k": "shapes2d", "shapes": ["rectangle", "isosceles triangle", "square"], "show": ["symmetry"]}]),
    (["Put a finger on a grid corner.", "Slide it straight across 4 squares.", "Draw along that grid line with a ruler."], ["Count the squares under the line: 1, 2, 3, 4."], "“Straight across, 4 squares.”", [GRID]),
    (["Make each letter with straws.", "Hold the string beside each straw.", "T, L and H have a straw that matches."], ["Trace the up and down part of each letter in blue."], "“O and S curve: no vertical line.”", [GRID]),
    (RUL, ["Draw an arrow straight across under A and D.", "D is short but still across."], "“Short or long, straight across is horizontal.”", [HV90]),
    (STR + ["Hold the string beside B and C: they match."], ["Draw an arrow straight up and down beside B and C."], "“Straight up and down: vertical.”", [HV90]),
    (["Put a finger on a grid corner.", "Slide it straight down 3 squares.", "Draw along that grid line with a ruler."], ["Count the squares beside the line: 1, 2, 3."], "“Straight down, 3 squares.”", [GRID]),
    (RUL, ["Draw arrows: A slopes, B across, C up and down."], "“Slopes means neither.”", [HV90]),
    (["Lay a long ruler slanted on the table.", "Then lay it flat along the table edge.", "Only the flat one is horizontal."], ["Draw a short horizontal line and a long slanted line.", "The long one slopes: neither."], "“Length does not decide it. Direction does.”", [HV90]),
    (["Cut out the 3 shapes.", "Hold a ruler flat, then upright, beside each side.", "Only B has both."], ["Color horizontal sides red and vertical sides blue.", "Only B has red and blue."], "“The turned square has no horizontal sides.”", [S2D("rectangle", "isosceles triangle"), {"k": "shapes2d", "shapes": [{"name": "square", "rotate": 45}]}]),
    (["Make the shape with 4 straws: 2 across, 2 up and down.", "Copy it on the grid lines."], ["Draw along the grid lines: across, down, across, up."], "“2 across and 2 up and down make a rectangle or a square.”", [GRID, S2D("rectangle", "square")]),
    (["Cut out a paper rectangle.", "Fold it top to bottom, then side to side.", "Open it: 1 fold across, 1 fold up and down."], ["Draw both folds as dashed lines.", "Name them: horizontal, vertical."], "“Each fold makes 2 halves that match.”", [{"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}]),
    (["Sweep a hand across the page: horizontal.", "Move it down the page: vertical."], ["Draw an arrow across and an arrow down."], "“Across: horizontal. Down: vertical.”", [HV90]),
    (["Lay one straw across and one straw up and down.", "Copy them on the grid lines."], ["Draw along one grid line across and one grid line down."], "“One across, one up and down.”", [GRID, HV90]),
]):
    _sup(p, *s)

L["warm4_guides"] = [
    _gdl(intro="In this box we find 6 × 4.", steps=["6 groups of 4.", "Count in 4s: 4, 8, 12, 16, 20, 24.", "Write 24."],
         point="6 × 4 is 6 groups of 4. Double 3 × 4 = 12 to get 24.", ell="Frame: “6 groups of 4 is ___.”",
         tier2="Use a multiplication chart: the 4 column.", watch="Writing 10 (adds). Response: “6 groups of 4. Count in 4s.”",
         tools=[{"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [6, 4]}],
         support=dict(concrete=["Make 6 rows of 4 counters.", "Count in 4s: 24."], visual=["Draw a 6 by 4 array.", "Count in 4s down the rows."],
                      say="“6 fours is 24.”", tools=[{"k": "array", "rows": 6, "cols": 4}])),
    _gdl(intro="In this box we find the minutes from 2:10 to 2:45.", steps=["Start at 2:10.", "Count on in 5s to 2:45.", "7 jumps of 5: 35 minutes."],
         point="The minute hand moves from 2 to 9: 7 jumps of 5 minutes is 35 minutes.", ell="Frame: “From 2:10 to 2:45 is ___ minutes.”",
         tier2="Move the hand of a clock in 5s.", watch="Writing 45 (the end time). Response: “Count from 2:10, not from 2:00.”",
         tools=[{"k": "clock", "time": "2:10", "to": "2:45"}],
         support=dict(concrete=["Set a clock to 2:10.", "Move the minute hand in 5s to 2:45, counting jumps."], visual=["Time number line 2:10 to 2:45.", "Jump in 5s: 7 jumps, 35 minutes."],
                      say="“2:10 to 2:45 is 35 minutes.”", tools=[{"k": "clock", "time": "2:10", "to": "2:45"}])),
    _gdl(intro="In this box we find 34 + 25.", steps=["Add the tens: 30 + 20 = 50.", "Add the ones: 4 + 5 = 9.", "Write 59."],
         point="Tens join tens and ones join ones: 5 tens and 9 ones is 59.", ell="Frame: “34 + 25 = ___.”",
         tier2="Build both numbers with base 10.", watch="Writing 5 + 9 = 14. Response: “5 tens is 50.”",
         tools=[{"k": "bundles", "tens": 5, "ones": 9}, {"k": "numberline", "from": 30, "to": 60, "step": 10, "labels": "all", "open": True, "jumps": [[34, 54, "+20"], [54, 59, "+5"]]}],
         support=dict(concrete=["Build 34 and 25 with rods and cubes.", "Push the rods together: 5 tens. Cubes: 9."], visual=["Open number line from 34.", "Jump +20 to 54, then +5 to 59."],
                      say="“5 tens and 9 ones is 59.”", tools=[{"k": "bundles", "tens": 5, "ones": 9}])),
    _gdl(intro="In this box we count the corners of a shape.", steps=["Put a dot on one corner.", "Count each corner once.", "Write 4."],
         point="A corner is where 2 sides meet. This shape has 4 sides, so it has 4 corners.", ell="Frame: “It has ___ corners.”",
         tier2="Touch each corner as you count.", watch="Counting a corner twice. Response: “Start at the dot. Stop when you get back.”",
         tools=[{"k": "shapes2d", "shape": "trapezoid", "show": ["vertices"]}],
         support=dict(concrete=["Make the shape on a geoboard.", "Touch each corner peg: 4."], visual=["Number each corner 1 to 4 on the picture."],
                      say="“4 sides meet at 4 corners.”", tools=[{"k": "shapes2d", "shape": "trapezoid", "show": ["vertices"]}])),
]

# every problem gets a Tools row: problems without one take the pre-loaded tools of their support card
import re as _re
for _k in ("prereq", "ido", "wedo", "youdo", "exit"):
    for _p in L[_k]:
        _g = str(_p.get("guide", ""))
        if "data-tools" not in _g.split("<details")[0]:
            _m = _re.search(r'<details class="gsupport"><summary>[^<]*</summary><div class="gtools" data-tools="([^"]*)"', _g)
            if _m: _p["guide"] = f'<div class="gtools" data-tools="{_m.group(1)}"></div>' + _g


# ---- 27 Nov (player QA gaps): each warm-up box shows its own wording, tools and support card (L['warm4_guides'])
from defs._g2gap import close_gaps  # noqa: E402
close_gaps(L)

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Horizontal and vertical lines are not named in the K-5 CCSS; the lesson names lines of symmetry (4.G.A.3) and acute angles (4.G.A.1), Grade 4."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 4 with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24', tool={'k': 'array', 'rows': 6, 'cols': 4, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'clock', 'time': '2:10', 'to': '2:45'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 34 + 25 with your number cards.', choices=[58, 59, 60], answer=59, correct_when='Shows 59 (the number cards): 59', tool={'k': 'bundles', 'tens': 5, 'ones': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 corners (fingers or the 4 card): 4 corners', tool={'k': 'shapes2d', 'shape': 'trapezoid', 'show': ['vertices']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is this a right angle?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: yes', tool={'k': 'angle', 'deg': 90}),
        dict(mode='point', prompt='Point to the acute angle: A 130°, B 50°, C 90°.', correct_when='Points to B', tool={'k': 'angle', 'deg': 50}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is this line straight?', choices=['yes', 'no'], answer='no', correct_when='Shows no: no', tool={'k': 'shapes2d', 'shapes': ['circle', 'square'], 'show': ['sides']}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the horizontal lines.', choices=['A', 'B', 'C', 'D'], answers=['B', 'C'], correct_when='Points to B and C', tool={'k': 'shapes2d', 'shapes': ['square']}),
        dict(mode='point', prompt='Point to the vertical lines.', correct_when='Points to A and C', tool={'k': 'angle', 'deg': 90, 'label': 'Horizontal base, vertical arm'}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me your answer.', frame='A both, B neither, C both, D ___.', correct_when='Says it (or points while the adult says it): A both, B neither, C both, D H', tool={'k': 'shapes2d', 'shapes': ['rectangle', 'square', 'right triangle', 'trapezoid']}),
        dict(mode='say', prompt='Tell me your answer.', frame='A vertical, B horizontal, C ___.', correct_when='Says it (or points while the adult says it): A vertical, B horizontal, C neither', tool={'k': 'shapes2d', 'shapes': ['rectangle', 'isosceles triangle', 'square'], 'show': ['symmetry']}),
        dict(mode='build', prompt='Use the grid to show a horizontal line 4 squares long.', correct_when='Builds it: a line straight across, 4 squares long', tool={'k': 'grid', 'cols': 10, 'rows': 6}),
        dict(mode='point', prompt='Point to all the letters that have a vertical line.', correct_when='Points to T, L, H', tool={'k': 'grid', 'cols': 10, 'rows': 6}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the horizontal lines.', correct_when='Points to A and D', tool={'k': 'angle', 'deg': 90, 'label': 'Horizontal base, vertical arm'}),
        dict(mode='tap', card='word', prompt='Point to the vertical lines.', choices=['A', 'B', 'C', 'D'], answers=['B', 'C'], correct_when='Points to B and C', tool={'k': 'angle', 'deg': 90, 'label': 'Horizontal base, vertical arm'}),
        dict(mode='build', prompt='Use the grid to show a vertical line 3 squares long.', correct_when='Builds it: a line straight up and down, 3 squares long', tool={'k': 'grid', 'cols': 10, 'rows': 6}),
        dict(mode='say', prompt='Tell me your answer.', frame='A neither, B horizontal, C ___.', correct_when='Says it (or points while the adult says it): A neither, B horizontal, C vertical', tool={'k': 'angle', 'deg': 90, 'label': 'Horizontal base, vertical arm'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. It slopes, so it is neither. Length does not matter.', tool={'k': 'angle', 'deg': 90, 'label': 'Horizontal base, vertical arm'}),
        dict(mode='point', prompt='Point to the shape that has horizontal and vertical lines.', correct_when='Points to B', tool={'k': 'shapes2d', 'shapes': ['rectangle', 'square', 'isosceles triangle']}),
        dict(mode='build', prompt='Use the grid to show a shape with 2 horizontal sides and 2 vertical sides.', correct_when='Builds it: a rectangle or a square, sides on grid lines', tool={'k': 'grid', 'cols': 10, 'rows': 6}),
        dict(mode='say', prompt='Tell me your answer.', frame='one horizontal line, one vertical ___.', correct_when='Says it (or points while the adult says it): one horizontal line, one vertical line', tool={'k': 'shapes2d', 'shape': 'rectangle', 'show': ['symmetry']}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me your answer.', frame='My answer is ___.', correct_when='Says it (or points while the adult says it): horizontal; vertical', tool={'k': 'angle', 'deg': 90, 'label': 'Horizontal base, vertical arm'}),
        dict(mode='build', prompt='Use the grid to show 1 horizontal line and 1 vertical line.', correct_when='Builds it: one line straight across, one straight up and down', tool={'k': 'grid', 'cols': 10, 'rows': 6}),
    ],
})
