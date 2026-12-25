"""Grade 3 · Describe translation on a grid (support-block lesson).
Sources: WRM Y4 Summer Block 6 (Position and direction) Step 5 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Describe a slide that has happened: count the squares across first (left or
right), then up or down, and say both: "3 squares right and 2 squares down". For a shape, count between the same
(matching) corner. The way back is the opposite: same numbers, opposite directions. First quadrant only. Simplified for
Grade 3 (SPED / ELL). Test formats practised: 4-option multiple choice, "circle all the true sentences", True / False
(the way back), 2-step items with their own working grid (multistep=True). Year build yb58."""
from defs._yb58 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices, cg, PAIR, BLU, RED)

LR = UD = ""
ONE = lambda d: fr("{S} squares {S}")
TWO = fr("{S} squares {S}") + fr("{S} squares {S}")
GM = lambda pts: [{"k": "coordgrid", "xmax": 8, "ymax": 6, "points": [list(p) for p in pts]}]
OR = "#e07b00"


def g(pts=(), shapes=(), xmax=8, ymax=6, write=False, names=()):
    """names: (x, y, letter, color), the name of a shape in the middle of a square inside it."""
    s = cg(xmax, ymax, 44, pts=pts, shapes=shapes, write=write)
    t = "".join(f'<text x="{52.8 + 44 * x:.1f}" y="{302.4 - 44 * y + 9.5:.1f}" font-family="Andika, sans-serif" font-size="28" '
                f'font-weight="700" fill="{c}" text-anchor="middle">{n}</text>' for x, y, n, c in names)
    return s[:s.rindex("</svg>")] + t + "</svg>" if t else s


TA = [(1, 1), (3, 1), (1, 3)]
TB = [(x + 4, y + 2) for x, y in TA]
RA = [(5, 4), (7, 4), (7, 5), (5, 5)]
RB = [(x - 4, y - 3) for x, y in RA]
TM = [(2, 1), (4, 1), (3, 3)]

WARM4 = [
    calc("7 × 6 =", "42", "Multiplication facts", "fluency"),
    Wm(wq("A movie starts at 3:15. It ends at 4:00. How many minutes long is it?") + fr("{B} minutes"), "45 minutes",
       "3:15 to 4:00. How many minutes?", "Problems with time", "last week") | dict(multistep=False),   # one step: no grid (lighter page 1)
    Wm(wq("Find the total of QR 250 and QR 125.") + fr("QR {B}"), "QR 375", "QR 250 + QR 125", "Money", "last month"),
    Wm(wq("Round 367 to the nearest 10.") + big("{B}"), "370", "Round 367 to the nearest 10.", "Rounding", "last term"),
]

L = dict(
    id="G3_Describe_translation_on_a_grid", warm_h=30, check_h=46,
    tools=["coordgrid", "gridmap", "grid"],
    grade="Grade 3",
    title="Describe translation on a grid",
    ican="I can describe a translation: how many squares left or right, then up or down.",
    ccss="",
    wrm="WRM Year 4 · Summer Block 6 · Step 5",
    prereq=[
        dict(q=wq("Write the coordinates of A.", g([(3, 2, "A")])) + big(PAIR), a="(3, 2)", slide="Write the coordinates of A."),
        dict(q=wq("A is at (1, 3). Move it 2 squares right. Write the new point.") + big(PAIR), a="(3, 3)", slide="A is at (1, 3). Move it 2 squares right."),
        dict(q=wq("Count the squares from A to B.", g([(1, 2, "A"), (5, 2, "B")])) + big("{B} squares"), a="4 squares", slide="Count the squares from A to B."),
    ],
    intro=dict(
        vocab=[("translation", "a slide: no turning, no flipping"), ("describe", "say the move in words"), ("vertex", "a corner of a shape")],
        svg=g([(1, 1, "A"), (4, 3, "B")]),
        rule="Count across first: left or right. Then count up or down. Write the number. Then write the arrow: ← left, → right, ↑ up, ↓ down.",
        stem="The translation is ___ squares right / left and ___ squares up / down.",
    ),
    ido=[
        dict(prompt="Describe the translation from A to B.", svg=g([(1, 4, "A"), (4, 4, "B")]), work=ONE(LR), a="3 squares right",
             notes="Put a finger on A. Count the jumps across to B: 1, 2, 3. It went right. No up or down."),
        dict(prompt="Describe the translation from B to C.", svg=g([(4, 4, "B"), (1, 2, "C")]), work=TWO, a="3 squares left and 2 squares down",
             notes="Across first: from 4 to 1 is 3 squares left. Then 4 to 2 is 2 squares down. Say both."),
        dict(prompt="Describe the translation of triangle A to triangle B. Use the same corner.", svg=g(shapes=[(TA, BLU), (TB, OR)], pts=[(1, 1, "", BLU), (5, 3, "", OR)], names=[(1.5, 1.5, "A", BLU), (5.5, 3.5, "B", OR)]),
             work=TWO, a="4 squares right and 2 squares up",
             notes="Pick one corner of A: the dot at (1, 1). Find the same corner of B: (5, 3). Count across 4 right, then 2 up."),
    ],
    wedo=[
        dict(prompt="Describe the translation from P to Q.", svg=g([(2, 1, "P"), (2, 5, "Q")]), work=ONE(UD), a="4 squares up"),
        dict(prompt="Describe the translation from D to E.", svg=g([(1, 5, "D"), (4, 2, "E")]), work=TWO, a="3 squares right and 3 squares down"),
        dict(prompt="A to B is 3 squares right and 2 squares up. Esraa says: “B to A is 3 squares right and 2 squares up.” Circle True or False.",
             svg=g([(2, 1, "A"), (5, 3, "B")]), work=TF, a="False. B to A is 3 squares left and 2 squares down."),
        dict(prompt="Which describes the translation from X to Y? Circle it.", svg=g([(1, 1, "X"), (5, 3, "Y")]),
             work=mc(["4 right and 2 up", "2 right and 4 up", "4 left and 2 up", "5 right and 3 up"]), a="a) 4 squares right and 2 squares up"),
    ],
    youdo=[
        dict(stars=1, prompt="Describe the translation from A to B.", svg=g([(2, 3, "A"), (6, 3, "B")], xmax=7), work=ONE(LR), a="4 squares right"),
        dict(stars=1, prompt="Describe the translation from C to D.", svg=g([(5, 5, "C"), (5, 2, "D")]), work=ONE(UD), a="3 squares down"),
        dict(stars=1, prompt="Describe the translation from E to F.", svg=g([(1, 1, "E"), (3, 4, "F")]), work=TWO, a="2 squares right and 3 squares up"),
        dict(stars=2, prompt="Describe the translation from G to H.", svg=g([(6, 5, "G"), (2, 3, "H")]), work=TWO, a="4 squares left and 2 squares down"),
        dict(stars=2, prompt="Describe the translation of rectangle A to rectangle B.", svg=g(shapes=[(RA, BLU), (RB, OR)], names=[(5.5, 4.5, "A", BLU), (1.5, 1.5, "B", OR)]), work=TWO,
             a="4 squares left and 3 squares down"),
        dict(stars=2, prompt="Circle all the true sentences.", svg=g([(1, 2, "A"), (4, 2, "B"), (4, 5, "C")]),
             work=choices(["A to B: 3 right", "B to C: 3 up", "A to C: 3 right and 3 up", "C to A: 3 right and 3 down"]),
             a="The first 3 are true. C to A is 3 left and 3 down."),
        dict(stars=3, prompt="1. Describe X to Y. 2. Describe Y to X.", svg=g([(2, 1, "X"), (4, 4, "Y")]),
             work=frs("X to Y: {B} right, {B} up", "Y to X: {B} left, {B} down"), a="X to Y: 2 right, 3 up. Y to X: 2 left, 3 down.", multistep=True),
        dict(stars=3, prompt="The triangle moves so that M goes to (5, 3). 1. Describe the translation. 2. Draw the new triangle.",
             svg=g(shapes=[(TM, BLU)], pts=[(2, 1, "M", BLU)]), work=TWO, a="3 squares right and 2 squares up; new vertices (5, 3), (7, 3), (6, 5)",
             multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Describe the translation from A to B.", svg=cg(6, 3, 40, pts=[(1, 1, "A"), (3, 1, "B")]), work=ONE(LR), a="2 squares right"),
        dict(wide=True, prompt="Describe the translation from X to Y.", svg=cg(6, 6, 34, pts=[(2, 1, "X"), (4, 6, "Y")]), work=TWO, a="2 squares right and 5 squares up"),
    ],
)
L["student_intro"] = "In this lesson we will describe translations on a grid. We count across, then up or down."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, plastic coins for box 3 and a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 6 · Step 5 · Describe translation on a grid"
L["guide_url"] = "https://drive.google.com/file/d/1SrfrA_-SKaBbIY1nlDTM2rPJ2yF-yEED/view"
L["guide"] = guide(
    one="To describe a translation, count from the start to where it moved: across first, then up or down: “The translation is ___ squares right / left and ___ squares up / down.”",
    dnm="say both directions when it moves both ways; start at the first point; for shapes, count between the SAME corner. The way back is the opposite.",
    model="A grid with the start and end points; a finger steps across (1, 2, 3 right), then up or down.",
    avoid="Saying “turned”; counting grid lines instead of jumps; negative numbers (first quadrant only).",
    strands=["multiplication facts (fluency)", "problems with time (last week)", "money (last month)", "rounding (last term)"],
    checks=["Reads A at (3, 2).", "Moves A 2 right: (3, 3).", "Counts 4 squares from A to B."],
    gate="if carrying out a translation (last step) is not secure, recap it first: move a point and name its new coordinates.",
    vocab=[("translation", "a slide: no turning, no flipping"), ("describe", "say the move in words"), ("vertex", "a corner of a shape")],
    words=["“How many squares, and which way?”", "“Count across first: left or right. Then up or down.”", "“Use the same corner in both shapes.”",
           "“What is the translation the other way?”"],
    routine="Finger on the start, count across (left or right), count up or down, say the whole sentence, check the way back.",
    route=["Recap: move a point; name the new coordinates.", "One direction: A to B, 3 right.", "Two directions: across first, then down.",
           "Shapes: use matching corners.", "The way back: same numbers, opposite directions.", "Practice with points, then shapes."],
    ido_watch=["<b>Gives one direction only:</b> “Did it also move up or down? Count both.”", "<b>Counts the lines, not the jumps:</b> “Count the jumps between lines.”"],
    talk="Partner A traces the move with a finger; partner B says the sentence. Then B says the way back.",
    wedo_watch=["<b>Agrees with Esraa:</b> “Start at B. Which way to A?”", "<b>Circles b):</b> “Across first. How many squares right?”"],
    stuck="Forced choice: “Left or right?” then count the squares together. Use the grid map tool to step it.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud.",
    skip="Protect: describe a point move in both directions. Leave the way back and drawing the new triangle until it is secure.",
    exits=["2 squares right.", "2 squares right and 5 squares up."],
    show="“A to B is 4 squares right. A to C is 2 left and 5 down. True?” Count to check each.",
    stems="“The translation is ___ squares ___ and ___ squares ___.” “I count across first, then up or down.” “The way back is the opposite.”",
    support="Grid paper, a counter to slide, the grid map tool, arrow cards (left, right, up, down).",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: translation, describe, vertex.",
                      point="A translation slides every point the same way, so one count across and one count up or down tell the whole move.",
                      ell="Slide a counter on the grid: “translation”. Point left, right, up, down; students echo.",
                      student="“The translation is 3 squares right and 2 squares up.” Rehearse: choral, partner, on your own.",
                      tier2="Slide a real counter square by square, counting aloud.",
                      watch="Students who start at the end point. Response: “Start at the first point.”")

attach(L, {
    "prereq": [
        N("In this problem we read coordinates.", "Across first, then up: A is at (3, 2).", ["Go across: 3.", "Go up: 2.", "Write (3, 2)."],
          "Frame: “A is at (3, 2).”", "Trace across, then up with a finger.", "Writing (2, 3). Response: “Across first.”", tools=GM([(3, 2, "A")])),
        N("In this problem we move a point.", "2 squares right: x goes from 1 to 3; y stays 3.", ["Start at A.", "Count 2 right.", "Write (3, 3)."],
          "Frame: “The new point is (3, 3).”", "Slide a counter.", "Writing (1, 5). Response: “Right is across.”", tools=GM([(1, 3, "A")])),
        N("In this problem we count squares.", "Count the jumps from A to B: 4.", ["Finger on A.", "Count the jumps: 4."],
          "Frame: “There are 4 squares.”", "Tap each jump.", "Writing 5 (counted lines). Response: “Count the jumps.”", tools=GM([(1, 2, "A"), (5, 2, "B")])),
    ],
    "ido": [
        N("In this problem the point moves one way.", "A to B: 3 squares right, no up or down.", ["Finger on A.", "Count across: 3 right.", "Any up or down? No."],
          "Frame: “The translation is 3 squares right.”", "Slide a counter from A to B.", "Saying 3 left. Response: “Which way did it go?”",
          say="“How many squares, and which way?”", tools=GM([(1, 4, "A"), (4, 4, "B")])),
        N("In this problem the point moves 2 ways.", "Across first: 3 left. Then 2 down.", ["Finger on B.", "Across: 3 left.", "Down: 2."],
          "Frame: “3 squares left and 2 squares down.”", "Use arrow cards.", "Only “3 left”. Response: “Did it go down too?”", tools=GM([(4, 4, "B"), (1, 2, "C")])),
        N("In this problem a shape moves.", "Every corner moves the same way; use one matching corner: (1, 1) to (5, 3) is 4 right and 2 up.",
          ["Pick a corner of A.", "Find the same corner of B.", "Count across, then up."], "Frame: “I use the matching corner.”",
          "Put a counter on the matching corners.", "Counting from different corners. Response: “Same corner in both.”",
          student="“I use the matching vertex to count.”", tools=GM([(1, 1, "A"), (5, 3, "B")])),
    ],
    "wedo": [
        N("In this problem the point moves up.", "P to Q: 4 squares up.", ["Across? No.", "Up: 4."], "Frame: “4 squares up.”",
          "Slide a counter.", "Writing 5. Response: “Count the jumps.”", tools=GM([(2, 1, "P"), (2, 5, "Q")])),
        N("In this problem the point moves 2 ways.", "D to E: 3 right, then 3 down.", ["Across: 3 right.", "Down: 3."], "Frame: “3 squares right and 3 squares down.”",
          "Arrow cards.", "Saying up. Response: “Is E higher or lower?”", tools=GM([(1, 5, "D"), (4, 2, "E")])),
        N("In this problem we check the way back.", "Back is the opposite: same numbers, opposite directions: 3 left and 2 down.",
          ["Start at B.", "Which way to A? Left and down.", "Circle False."], "Frame: “The way back is the opposite.”",
          "Slide a counter there and back.", "Circling True. Response: “Start at B. Which way?”", tools=GM([(2, 1, "A"), (5, 3, "B")])),
        N("In this problem we choose the description.", "X to Y: 4 right, then 2 up.", ["Count across: 4 right.", "Count up: 2.", "Circle a)."],
          "Frame: “The translation is 4 squares right and 2 squares up.”", "Cover the choices; count first.", "Circling b). Response: “Across first.”",
          tools=GM([(1, 1, "X"), (5, 3, "Y")])),
    ],
    "youdo": [
        N("In this problem the point moves right.", "A to B: 4 squares right.", ["Count across: 4.", "Write → (right)."], "Frame: “4 squares right.”",
          "Slide a counter.", "Writing 6 (the coordinate). Response: “Count the jumps.”", tell="“Count jumps, not lines.”", tools=GM([(2, 3, "A"), (6, 3, "B")])),
        N("In this problem the point moves down.", "C to D: 3 squares down.", ["Count down: 3.", "Write ↓ (down)."], "Frame: “3 squares down.”",
          "Slide a counter.", "Circling up. Response: “Is D higher or lower?”", tell="“Check the way.”", tools=GM([(5, 5, "C"), (5, 2, "D")])),
        N("In this problem the point moves 2 ways.", "E to F: 2 right and 3 up.", ["Across first: 2 right.", "Then up: 3."], "Frame: “2 squares right and 3 squares up.”",
          "Arrow cards.", "Only one direction. Response: “Count both.”", tell="“Across first, then up or down.”", tools=GM([(1, 1, "E"), (3, 4, "F")])),
        N("In this problem the point moves left and down.", "G to H: 4 left and 2 down.", ["Across: 4 left.", "Down: 2."], "Frame: “4 squares left and 2 squares down.”",
          "Arrow cards.", "Saying right. Response: “Is H to the left?”", tell="“Start at G.”", tools=GM([(6, 5, "G"), (2, 3, "H")])),
        N("In this problem a rectangle moves.", "Matching corners: (5, 4) to (1, 1): 4 left and 3 down.", ["Pick a corner.", "Find the same corner.", "Count across, then down."],
          "Frame: “I use the matching corner.”", "Counters on matching corners.", "Using different corners. Response: “Same corner.”",
          tell="“Use the same corner.”", tools=GM([(5, 4, "A"), (1, 1, "B")])),
        N("In this problem we circle all the true sentences.", "A to B is 3 right; B to C is 3 up; A to C is 3 right and 3 up. C to A goes left and down, so the last is false.",
          ["Check each sentence on the grid.", "Circle every true one."], "Frame: “It is true because ___.”", "Check one sentence at a time.",
          "Circling the last. Response: “From C, which way to A?”", tell="“There may be more than 1.”", tools=GM([(1, 2, "A"), (4, 2, "B"), (4, 5, "C")])),
        N("In this problem we go there and back.", "X to Y: 2 right, 3 up. Y to X is the opposite: 2 left, 3 down.", ["Describe X to Y.", "Swap each direction.", "Same numbers."],
          "Frame: “The way back is the opposite.”", "Slide a counter there and back.", "Writing the same both times. Response: “Start at Y.”",
          tell="“Same numbers, opposite way.”", reveals="Sees the inverse. Skip if overloaded.", tools=GM([(2, 1, "X"), (4, 4, "Y")])),
        N("In this problem we describe, then draw.", "M (2, 1) to (5, 3): 3 right and 2 up. Move every corner the same: (5, 3), (7, 3), (6, 5).",
          ["Count M to (5, 3).", "Move each corner 3 right and 2 up.", "Join the new corners."], "Frame: “Every vertex moves ___.”",
          "Move one corner at a time with a counter.", "Moving only M. Response: “Every corner moves the same.”",
          tell="“Move every corner the same way.”", reveals="Describes and draws a translation. Skip if overloaded.", tools=GM([(2, 1, "M"), (5, 3, "")])),
    ],
    "exit": [
        N("In this problem the point moves right.", "2 squares right.", ["Count across."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 3. Note it.", reveals="Describes a one-way move."),
        N("In this problem the point moves 2 ways.", "2 squares right and 5 squares up.", ["Across, then up."], "Read the question aloud.", "Read aloud.",
          "One direction only. Note it.", reveals="Describes a 2-way move."),
    ],
})

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wadd, CLK, NL  # noqa: E402


def CG(*pts):
    return {"k": "coordgrid", "xmax": 8, "ymax": 6, "points": [list(p) for p in pts]}


def mv(dx, dy):
    parts = []
    if dx: parts.append(f"{abs(dx)} square{'s' if abs(dx) > 1 else ''} {'right' if dx > 0 else 'left'}")
    if dy: parts.append(f"{abs(dy)} square{'s' if abs(dy) > 1 else ''} {'up' if dy > 0 else 'down'}")
    return " and ".join(parts)


def tr(a, b, na="A", nb="B", shape=False):
    """support card: describe the translation from point a to point b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    thing = f"a corner of {na}" if shape else na
    st = [f"Put a counter on {thing}."]
    if dx: st.append(f"Slide it {'right' if dx > 0 else 'left'} 1 square at a time. Count: {abs(dx)}.")
    if dy: st.append(f"Then slide it {'up' if dy > 0 else 'down'}. Count: {abs(dy)}.")
    st.append(f"It is on {nb}: {mv(dx, dy)}.")
    return S(st, [f"Draw an arrow across from {na}, then an arrow {'up' if dy > 0 else 'down'}." if dx and dy else f"Draw one arrow from {na} to {nb}.",
                  "Count the squares under each arrow, not the dots."],
             "“Across first, then up or down. Count the squares.”", [CG((*a, na), (*b, nb))])


done(L, warm=[
    wmul(7, 6),
    W("In this box we find the time from 3:15 to 4:00.", ["Start at 3:15.", "Count on to 4:00 in 15s: 3:30, 3:45, 4:00.", "45 minutes."],
      "Count on from the start time to the end time.", "Frame: “From 3:15 to 4:00 is ___ minutes.”", "Move the minute hand of a real clock from 3 to 12.",
      "Writing 15 or 85. Response: “Count on from 3:15 to the o'clock.”", [CLK("3:15", "4:00")],
      S(["Set a clock to 3:15.", "Move the minute hand to 12, counting in 5s: 45 minutes."], ["Draw a number line: 3:15, 3:30, 3:45, 4:00.", "3 jumps of 15: 45 minutes."],
        "“3 quarters of an hour is 45 minutes.”", [CLK("3:15", "4:00"), NL(0, 60, 15, labels="all", jumps=[[15, 30, "+15"], [30, 45, "+15"], [45, 60, "+15"]])])),
    wadd(250, 125, "dh"),
    W("In this box we round 367 to the nearest 10.", ["367 is between 360 and 370.", "The ones digit is 7: 5 or more rounds up.", "370."],
      "Find the 2 tens on each side. Which is nearer?", "Frame: “367 is nearer ___.”", "Use a number line from 360 to 370.",
      "Writing 400 (rounds to 100) or 360. Response: “Nearest 10: look at the ones.”", [NL(360, 370, 1, labels="ends", marks=[367])],
      S(["Make a floor line from 360 to 370. Stand on 367.", "Walk to the nearer end: 370."], ["Draw the line. Mark the halfway 365.", "367 is past halfway: round up."],
        "“367 is nearer 370.”", [NL(360, 370, 1, labels="ends", marks=[365, 367])])),
], sup={
    "prereq": [
        S(["Put a counter on 0. Walk it 3 across, then 2 up.", "Across first, then up: (3, 2)."], ["Draw a dashed line down from A to the bottom: 3.", "Draw a dashed line across to the side: 2."],
          "“Along the hallway, then up the stairs.”", [CG((3, 2, "A"))]),
        S(["Put a counter on (1, 3).", "Slide it 2 squares right: (3, 3)."], ["Draw an arrow 2 squares right.", "Only the first number changes."], "“Right adds to the first number.”", [CG((1, 3, "A"), (3, 3, "?"))]),
        S(["Put a counter on A. Slide it to B, counting each square.", "4 squares."], ["Draw the arrow from A to B.", "Count the squares, not the lines."], "“Count the jumps, not the dots.”", [CG((1, 2, "A"), (5, 2, "B"))]),
    ],
    "ido": [tr((1, 4), (4, 4), "A", "B"), tr((4, 4), (1, 2), "B", "C"), tr((1, 1), (5, 3), "triangle A", "triangle B", True)],
    "wedo": [
        tr((2, 1), (2, 5), "P", "Q"), tr((1, 5), (4, 2), "D", "E"),
        S(["Put a counter on B. Slide it back to A.", "Going back, every move turns around: left, not right; down, not up."], ["Draw the arrows from B to A.", "The arrows point the other way."],
          "“Going back, the directions swap.”", [CG((2, 1, "A"), (5, 3, "B"))]),
        tr((1, 1), (5, 3), "X", "Y"),
    ],
    "youdo": [
        tr((2, 3), (6, 3), "A", "B"), tr((5, 5), (5, 2), "C", "D"), tr((1, 1), (3, 4), "E", "F"), tr((6, 5), (2, 3), "G", "H"),
        tr((5, 4), (1, 1), "rectangle A", "rectangle B", True),
        S(["Put counters on A, B and C.", "Slide a counter for each sentence and check it.", "C to A: 3 left and 3 down."], ["Draw arrows for each move.", "Count the squares under each arrow."],
          "“Check each move with a counter.”", [CG((1, 2, "A"), (4, 2, "B"), (4, 5, "C"))]),
        S(["Slide a counter from X to Y: 2 right, 3 up.", "Slide it back from Y to X: 2 left, 3 down."], ["Draw the arrows both ways.", "The numbers stay. The directions swap."],
          "“Going back, the directions swap.”", [CG((2, 1, "X"), (4, 4, "Y"))]),
        S(["Put a counter on M at (2, 1). Slide it to (5, 3): 3 right, 2 up.", "Move each other corner the same way."], ["Draw the same arrows from each corner.", "Join the new corners."],
          "“Every corner moves the same way.”", [CG((2, 1, "M"), (5, 3, "M"))]),
    ],
    "exit": [
        S(["Put a counter on A.", "Slide it right 1 square at a time: 2."], ["Draw one arrow from A to B.", "Count the squares: 2."], "“Count the squares.”", [CG((1, 1, "A"), (3, 1, "B"))]),
        S(["Put a counter on X. Slide it right: 2.", "Then up: 5."], ["Draw an arrow across, then an arrow up.", "Count the squares under each arrow."], "“Across first, then up.”", [{"k": "coordgrid", "xmax": 8, "ymax": 7, "points": [[2, 1, "X"], [4, 6, "Y"]]}]),
    ],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Translation on a coordinate grid is Grade 5 (5.G.A.1) and transformations Grade 8 (8.G.A.1)."

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('prereq', 0), ('prereq', 2), ('wedo', 3), ('youdo', 2), ('youdo', 3), ('youdo', 5), ('youdo', 6)], 46, 150)
