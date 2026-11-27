"""Grade 3 · Compare and order angles.
Sources: WRM Y4 Summer Block 4 (Shape) Step 3 teaching slides, worksheet, answers, true / false and its Guide D teaching
guide (Curriculum Hub). The greater the turn, the greater the angle: acute &lt; right &lt; obtuse, and two angles of the
same kind can still differ. The length of the lines does not change an angle. No degrees yet. Simplified for Grade 3
(SPED / ELL). Test formats practised: "circle all that apply", True / False, "Explain", drawing an angle. Year build yb55.
Support-block lesson in G3 W24 (no CCSS code on the site; 4.MD.C.5 readiness)."""
from defs._yb55 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, choices, rect, angle, angles_row,
                        draw_space, raw_row, arow)

AK = lambda d: {"k": "angle", "deg": d, "hideDeg": True}
KIND = pick("acute", "right", "obtuse")
AB = choices(["A", "B"])
ABC = choices(["A", "B", "C"])
ABCD = choices(["A", "B", "C", "D"])

WARM4 = [
    calc("8 × 6 =", "48", "Multiplication facts", "fluency"),
<<<<<<< HEAD
    Wm(big("300 dh + 250 dh = {B} dh"), "550", "300 dh + 250 dh = ___ dh", "Money", "last week", calc=True),
    Wm(wq("Find the area. Count the squares.", rect(4, 3, labels="none", grid=True)) + big("{B} squares"), "12", "Count the squares.",
=======
    calc("QR 3 + QR 2 and 50 dh =", "QR 5 and 50 dh", "Money", "last week"),
    Wm(wq("Find the area. Count the squares.", rect(4, 3, labels="none", grid=True, fill="none")) + big("{B} squares"), "12", "Count the squares.",
>>>>>>> origin/qw4
       "Area", "last month"),
    calc("500 − 125 =", "375", "Subtract 3-digit numbers", "last term"),
]

L = dict(
    id="G3_Compare_and_order_angles", warm_h=30, check_h=46,
    tools=["angle", "shapes2d", "turns", "clock"],
    grade="Grade 3",
    title="Compare and order angles",
    ican="I can compare angles and put them in order from smallest to greatest.",
    ccss="4.MD.C.5 (readiness)",
    wrm="WRM Year 4 · Summer Block 4 · Step 3",
    prereq=[
        dict(q=wq("Circle the name of the angle.", angle(40, 10, R=130)) + fr(KIND), a="acute", slide="Is this angle acute, right or obtuse?"),
        dict(q=wq("Circle the name of the angle.", angle(130, 0, R=130)) + fr(KIND), a="obtuse", slide="Is this angle acute, right or obtuse?"),
        dict(q=wq("Circle the right angle.", arow([40, (90, 0), (120, 0)], gap=6)) + ABC, a="B", slide="Which angle is a quarter turn?"),
    ],
    intro=dict(
        vocab=[("greater angle", "a bigger turn"), ("smaller angle", "a smaller turn"), ("order", "put in size order, smallest to greatest")],
        svg=arow([40, 90, 140]),
        rule="The greater the turn, the greater the angle. acute &lt; right &lt; obtuse.",
        stem="Angle ___ is greater than angle ___ because it turns more.",
    ),
    ido=[
        dict(prompt="Circle the greater angle.", svg=arow([50, 120]), work=AB, a="B",
             notes="B is obtuse and A is acute. Obtuse angles are greater than acute angles."),
        dict(prompt="Circle the smaller angle.", svg=arow([70, 30]), work=AB, a="B",
             notes="Both are acute. Lay one on the other: B turns less."),
        dict(prompt="Write the letters in order. Start with the smallest angle.", svg=arow([130, 45, 90]),
             work=fr("{B}, {B}, {B}"), a="B, C, A", notes="acute, then right, then obtuse."),
    ],
    wedo=[
        dict(prompt="Tiny says: “B is greater. Its lines are longer.” Circle True or False.",
             svg=arow([60, 60], lens=[70, 160]), work=TF, a="False. They turn the same amount, so they are equal."),
        dict(wide=True, prompt="Circle the greatest angle.", svg=arow([80, 100, 35, 150]), work=ABCD, a="D"),
        dict(wide=True, prompt="Write the letters in order. Start with the greatest angle.", svg=arow([60, 160, 90, 20]),
             work=fr("{B}, {B}, {B}, {B}"), a="B, C, A, D"),
        dict(prompt="Circle True or False. All acute angles are the same size.", svg=arow([25, 75]), work=TF,
             a="False. A and B are both acute, but B turns more."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the greater angle.", svg=arow([100, 40]), work=AB, a="A"),
        dict(stars=1, prompt="Circle the smaller angle.", svg=arow([150, 115]), work=AB, a="B"),
        dict(stars=1, prompt="Circle the greater angle.", svg=arow([(90, 40), 110]), work=AB, a="B"),
        dict(stars=2, prompt="Write the letters in order. Start with the smallest angle.", svg=arow([120, 30, 75]),
             work=fr("{B}, {B}, {B}"), a="B, C, A"),
        dict(stars=2, wide=True, prompt="Circle all the angles greater than a right angle.", svg=arow([100, 80, 170, 45]),
             work=ABCD, a="A and C"),
        dict(stars=2, prompt="Tiny says: “A is greater. Its lines are longer.” Circle True or False.",
             svg=arow([50, 80], lens=[160, 70]), work=TF, a="False. B is greater: it turns more."),
        dict(stars=3, prompt="Draw an angle greater than A. It must be less than a right angle.", svg=arow([30]),
             work=draw_space(w=260, h=170), a="an acute angle that turns more than A"),
        dict(stars=3, prompt="Is every obtuse angle greater than every acute angle? Circle Yes or No. Explain.",
             work=fr(pick("Yes", "No")) + frs("Obtuse is {B} than a right angle.", "Acute is {B} than a right angle."), a="Yes. greater; less"),
    ],
    exit=[
        dict(wide=True, prompt="Write the letters in order. Start with the smallest angle.", svg=arow([90, 140, 40]),
             work=fr("{B}, {B}, {B}"), a="C, A, B"),
        dict(wide=True, prompt="Circle True or False. The angle with longer lines is always the greater angle.", work=TF,
             a="False. The length of the lines does not change the angle."),
    ],
)
L["student_intro"] = "In this lesson we will compare angles. We put angles in order from smallest to greatest."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, coins for box 2, a grid for box 3 and place value counters for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 4 · Step 3 · Compare and order angles"
L["guide_url"] = "https://drive.google.com/file/d/1Bm-vgEYUqUYmLezmFlCxHvdlo4fy8tfs/view"
L["guide"] = guide(
    one="Compare angles by the amount of turn: “the greater the turn, the greater the angle”, and acute &lt; right &lt; obtuse.",
    dnm="the length of the lines and the size of the arc do not change an angle. Two acute angles can still be different sizes.",
    model="An angle maker (2 card strips and a paper fastener) or tracing paper laid on top to compare the openings.",
    avoid="Degrees and the protractor (later); “longer lines make a bigger angle”.",
    strands=["multiplication facts (fluency)", "money (last week)", "area (last month)", "subtract 3-digit numbers (last term)"],
    checks=["Names an acute angle.", "Names an obtuse angle.", "Finds the right angle."],
    gate="if acute, right and obtuse are not secure, make a right angle checker and sort angle cards first.",
    vocab=[("greater angle", "a bigger turn"), ("smaller angle", "a smaller turn"), ("order", "smallest to greatest")],
    words=["“Which angle turns more?”", "“Look at the turn, not the lines.”", "“Order them: acute, then right, then obtuse.”"],
    routine="Make the turn with the angle maker, compare the openings, order, then say why.",
    route=["Recall acute, right, obtuse.", "Compare 2 angles of different kinds.", "Compare 2 angles of the same kind: lay one on the other.",
           "Line length does not matter: trace and check.", "Order 3, then 4 angles with acute &lt; right &lt; obtuse.", "Reason and draw."],
    ido_watch=["<b>Picks the angle with longer lines:</b> “Look at the turn, not the lines.”",
               "<b>Thinks all acute angles are equal:</b> “Lay one on the other. Which opens more?”"],
    talk="Partner A opens the angle maker to match one angle; partner B matches the other; they say “Angle ___ is greater because it turns more.”",
    wedo_watch=["<b>Agrees with Tiny:</b> “Trace A. Lay it on B. Do they match?”",
                "<b>Orders the wrong way round:</b> “Read the word: greatest first.”"],
    stuck="Compare just 2 angles first; cover the others with paper.",
    indep="Check every student's first ★ problem within 2 minutes. Each student has an angle maker or tracing paper.",
    skip="Protect: compare 2 angles and order 3. Leave the drawing and Explain items until it is secure.",
    exits=["C, A, B.", "False: the lines do not change the angle."],
    show="Show 2 equal angles, one with long lines. “Tiny says the long one is greater. Do you agree? How do you know?” (No, the turns are the same.)",
    stems="“Angle ___ is greater than angle ___ because it turns more.” “acute &lt; right &lt; obtuse.”",
    support="Angle makers, tracing paper, right angle checkers, angle cards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: greater angle, smaller angle, order.",
                      point="An angle is a turn, so we compare how far each angle turns. A right angle sits between acute and obtuse.",
                      ell="Open 2 fingers a little, then wide: “smaller angle, greater angle”. Students copy and say it.",
                      student="“Angle B is greater because it turns more.” Rehearse: choral, partner, on your own.",
                      tier2="Give an angle maker. Students open it to match each angle and compare.",
                      watch="Students who look at line length. Response: “Look at the turn, not the lines.”")

_NOTES = {
    "prereq": [
        N("In this problem we name an angle.", "It turns less than a right angle: acute.", ["Use the checker.", "Circle acute."],
          "Frame: “It is acute.”", "Use a right angle checker.", "Circling obtuse. Response: “Is it less than the checker?”", tools=[AK(40)]),
        N("In this problem we name an angle.", "It turns more than a right angle: obtuse.", ["Use the checker.", "Circle obtuse."],
          "Frame: “It is obtuse.”", "Use a right angle checker.", "Circling acute. Response: “Is it wider than the checker?”", tools=[AK(130)]),
        N("In this problem we find the right angle.", "B is a quarter turn: it matches the right angle checker. A turns less, C turns more.", ["Test each angle.", "Circle B."],
          "Frame: “B is a right angle.”", "Hold the checker on each angle.", "Circling A. Response: “Is A the same as the checker?”", tools=[AK(90)]),
    ],
    "ido": [
        N("In this problem we compare 2 angles.", "B is obtuse, A is acute. Obtuse is always greater than acute.", ["Name each angle.", "Obtuse is greater.", "Circle B."],
          "Frame: “B is greater because it turns more.”", "Open the angle maker for A, then for B.", "Circling A. Response: “Which one opens wider?”",
          say="“Which angle has the greater turn?”", tools=[AK(50), AK(120)]),
        N("In this problem both angles are acute.", "Same kind, different sizes: B turns less, so B is smaller.", ["Trace A.", "Lay it on B.", "B is inside A: B is smaller."],
          "Frame: “B is smaller because it turns less.”", "Use tracing paper.", "Saying they are the same. Response: “Lay one on the other.”", tools=[AK(70), AK(30)]),
        N("In this problem we order 3 angles.", "acute &lt; right &lt; obtuse, so B (acute), C (right), A (obtuse).", ["Name each angle.", "Write the acute one first.", "Then right, then obtuse."],
          "Frame: “B is the smallest. A is the greatest.”", "Write a, r, o under each angle first.", "Writing A first. Response: “Smallest first.”",
          student="“acute, right, obtuse”", tools=[AK(45), AK(90), AK(130)]),
    ],
    "wedo": [
        N("In this problem we check Tiny's idea.", "The 2 angles turn the same amount. Longer lines do not make a greater angle.",
          ["Trace A.", "Lay it on B.", "They match: False."], "Frame: “They are equal. The lines do not matter.”", "Cover the long lines with paper.",
          "Circling True. Response: “Look at the turn, not the lines.”", tools=[AK(60)]),
        N("In this problem we find the greatest angle.", "D is the widest obtuse turn.", ["Name each angle.", "Compare the obtuse ones.", "Circle D."],
          "Frame: “D is the greatest because it turns the most.”", "Use the angle maker on B and D.", "Circling B. Response: “Lay B on D.”", tools=[AK(100), AK(150)]),
        N("In this problem we order from greatest to smallest.", "B (obtuse), C (right), A (acute, 60), D (acute, 20).", ["Find the greatest.", "Then the right angle.", "Then the 2 acute angles: A is wider."],
          "Frame: “B is the greatest. D is the smallest.”", "Cross out each angle once it is written.", "Starting with the smallest. Response: “Read the word: greatest first.”",
          tools=[AK(160), AK(20)]),
        N("In this problem we check a statement.", "A and B are both acute, but B turns more. Acute angles can be different sizes.",
          ["Look at A and B.", "Both are acute.", "B turns more: False."], "Frame: “Acute angles can be different sizes.”", "Trace A and lay it on B.",
          "Circling True. Response: “Are they the same turn?”", tools=[AK(25), AK(75)]),
    ],
    "youdo": [
        N("In this problem we compare 2 angles.", "A is obtuse, B is acute: A is greater.", ["1. Name each angle.", "2. Circle the greater one."],
          "Frame: “A is greater.”", "Use the angle maker.", "Circling B. Response: “Which turns more?”", tell="“Look at the turn.”", tools=[AK(100), AK(40)]),
        N("In this problem both angles are obtuse.", "Same kind: B turns less, so B is smaller.", ["1. Trace one angle.", "2. Lay it on the other.", "3. Circle the smaller."],
          "Frame: “B is smaller.”", "Use tracing paper.", "Circling A. Response: “Which opens less?”", tell="“Both are obtuse. Compare the turn.”", tools=[AK(150), AK(115)]),
        N("In this problem the right angle is turned.", "A is a right angle (turned). B is obtuse, so B is greater.", ["1. Name A: right.", "2. Name B: obtuse.", "3. Circle B."],
          "Frame: “B is greater than a right angle.”", "Turn the checker to fit A.", "Circling A. Response: “Turned angles keep their size.”",
          tell="“A turned angle is the same angle.”", tools=[AK(90), AK(110)]),
        N("In this problem we order 3 angles.", "B (acute), C (acute but wider), A (obtuse).", ["1. Find the obtuse angle: last.", "2. Compare the 2 acute angles.", "3. Write the order."],
          "Frame: “B is the smallest.”", "Write a or o under each angle.", "Putting C first. Response: “Lay B on C.”", tell="“Smallest first.”", tools=[AK(30), AK(75), AK(120)]),
        N("In this problem we circle all the angles greater than a right angle.", "A and C are obtuse: greater than a right angle.",
          ["1. Test each angle with the checker.", "2. Circle the wider ones."], "Frame: “A is greater than a right angle.”", "Use the checker on each.",
          "Circling B (80). Response: “Check again with the checker.”", tell="“Circle all. There may be more than 1.”", tools=[AK(100), AK(170)]),
        N("In this problem we explain Tiny's mistake.", "B turns more, so B is greater. Long lines do not make a greater angle.",
          ["1. Look at the turns.", "2. B turns more.", "3. Circle False."], "Frame: “B is greater. It turns more.”", "Cover the long lines.",
          "Agreeing with Tiny. Response: “Look at the turn, not the lines.”", tell="“Look at the turn, not the lines.”", tools=[AK(50), AK(80)]),
        N("In this problem we draw an angle.", "The new angle must turn more than A but less than a right angle: acute.",
          ["1. Draw a line along the dots.", "2. Draw a second line a little wider than A.", "3. Check it is less than the checker."],
          "Frame: “My angle is greater than A and acute.”", "Open the angle maker past A, then trace it.", "Drawing a right or obtuse angle. Response: “Check with the checker.”",
          tell="“Wider than A, smaller than a right angle.”", reveals="Controls the size of a turn. Skip if overloaded.", tools=[AK(30), AK(60)]),
        N("In this problem we explain.", "Obtuse angles are greater than a right angle; acute angles are less. So every obtuse angle is greater.",
          ["1. Say what obtuse means.", "2. Say what acute means.", "3. Circle Yes."], "Frame: “Obtuse is greater than a right angle.”",
          "Show a right angle in the middle with your arms.", "Circling No. Response: “Where is the right angle?”", tell="“Use the right angle to compare.”",
          reveals="Uses the right angle to order the kinds. Skip if overloaded.", tools=[AK(90)]),
    ],
    "exit": [
        N("In this problem we order 3 angles.", "C acute, A right, B obtuse.", ["Name each angle."], "Read the question aloud.",
          "Read aloud; no prompting.", "Ordering by line length. Note it.", reveals="Orders acute &lt; right &lt; obtuse."),
        N("In this problem we check a statement.", "Line length does not change the angle: False.", ["Think about the turn."], "Read the question aloud.",
          "Read aloud.", "Circling True. Note it.", reveals="Knows line length does not change an angle."),
    ],
}

# Visual / concrete support card for every problem (26 Nov), in the order of the lists above.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
EX = "Exit ticket: support only after the student tries alone."
CHK = "Fold a paper corner to make a right angle checker."
_SUP = {
    "prereq": [
        S(["Fold a right angle checker.", "Put it on the angle.", "The angle is inside the checker: acute."], ["Draw a small square in the corner of a right angle.", "Draw this angle next to it.", "It is thinner."],
          "“Acute turns less than a right angle.”", CHK, [AK(40), AK(90)]),
        S(["Put the right angle checker on the angle.", "The angle opens past the checker: obtuse."], ["Draw a right angle.", "Draw this angle on top. It opens wider."],
          "“Obtuse turns more than a right angle.”", CHK, [AK(130), AK(90)]),
        S(["Put the checker on A, B and C.", "Which one fits exactly? B."], ["Draw the square corner mark on the angle that fits."],
          "“A right angle is a quarter turn. It fits the checker.”", "Make a quarter turn with your arm: up to the side.", [AK(90), {"k": "turns", "turn": "quarter"}]),
    ],
    "ido": [
        S(["Open the angle maker to match A.", "Open it to match B.", "B opens wider."], ["Trace A on tracing paper.", "Lay it on B.", "B sticks out: B is greater."],
          "“The greater angle turns more.”", "Use arms: open a little for A, wide for B.", [AK(50), AK(120)]),
        S(["Trace B on tracing paper.", "Lay it on A, corners together.", "B is inside A: B is smaller."], ["Draw both angles from the same corner.", "Color the smaller turn."],
          "“Both are acute. Lay one on the other to compare.”", "Use 2 angle makers side by side.", [AK(70), AK(30)]),
        S(["Make each angle with the angle maker.", "Put the angle makers in a line, smallest turn first."], ["Write a, r or o under each angle.", "Write the acute one first, then right, then obtuse."],
          "“acute &lt; right &lt; obtuse.”", "Cut out the 3 angles and move them into order.", [AK(45), AK(90), AK(130)]),
    ],
    "wedo": [
        S(["Trace A on tracing paper.", "Lay it on B, corners together.", "The turns match."], ["Cover the long lines of B with paper.", "Look only at the turn near the corner."],
          "“Long lines do not make a greater angle. Look at the turn.”", "Make the same angle with short and long straws.", [AK(60)]),
        S(["Make each angle with the angle maker.", "Find the 2 obtuse angles: B and D.", "Lay B on D: D is wider."], ["Write a or o under each angle.", "Ring the obtuse ones, then compare."],
          "“The greatest angle turns the most.”", "Compare only B and D.", [AK(100), AK(150)]),
        S(["Cut out the 4 angles.", "Put the widest first: B.", "Then the right angle C, then A, then D."], ["Write o, r, a, a under the angles.", "Compare the 2 acute angles: A is wider than D."],
          "“Greatest first. obtuse, then right, then acute.”", "Order 3 first: B, C, D. Then fit A in.", [AK(160), AK(90), AK(60), AK(20)]),
        S(["Make A with the angle maker.", "Make B. It opens more.", "Both are acute but not the same."], ["Trace A.", "Lay it on B: A is inside B."],
          "“Acute angles can be different sizes.”", "Open fingers a little, then more: both acute.", [AK(25), AK(75)]),
    ],
    "youdo": [
        S(["Open the angle maker to A, then to B.", "A opens wider."], ["Write a or o under each angle.", "Circle the obtuse one."],
          "“Obtuse is greater than acute.”", "Use the right angle checker on each.", [AK(100), AK(40)]),
        S(["Trace B.", "Lay it on A, corners together.", "B is inside A: B is smaller."], ["Draw both angles from 1 corner.", "Color the smaller turn."],
          "“Both are obtuse. Compare the turn.”", "Use 2 angle makers side by side.", [AK(150), AK(115)]),
        S(["Turn the checker to fit A: A is a right angle.", "Put the checker on B: B opens wider."], ["Mark the square corner on A.", "Write o under B."],
          "“A turned right angle is still a right angle. Obtuse is greater.”", "Turn the paper so A sits flat.", [AK(90), AK(110)]),
        S(["Cut out the 3 angles.", "Lay B on C: B is smaller.", "A is obtuse: last."], ["Write a, a, o under the angles.", "Write the smallest first."],
          "“Smallest first. Compare the 2 acute angles.”", "Order 2 first, then add the third.", [AK(30), AK(75), AK(120)]),
        S(["Put the right angle checker on each angle.", "Opens past the checker: circle it."], ["Draw the checker corner on each angle.", "Circle A and C."],
          "“Greater than a right angle means obtuse.”", "Check each angle, one at a time.", [AK(100), AK(80), AK(170), AK(45)]),
        S(["Trace A.", "Lay it on B.", "B opens more: B is greater."], ["Cover the long lines of A.", "Look at the turns."],
          "“Look at the turn, not the lines.”", "Make A with long straws and B with short straws.", [AK(50), AK(80)]),
        S(["Open the angle maker to match A.", "Open it a little more.", "Check it is still less than the checker.", "Trace it."],
          ["Draw A's first line.", "Draw a second line a bit wider than A.", "Check it with the checker."],
          "“Wider than A, smaller than a right angle.”", "Open arms: A, then a bit more, not to a square corner.", [AK(30), AK(60), AK(90)]),
        S(["Make a right angle with the angle maker.", "Make an acute angle: inside it.", "Make an obtuse angle: outside it."], ["Draw a right angle in the middle.", "Draw acute on the left, obtuse on the right."],
          "“Acute is less than a right angle. Obtuse is greater. So obtuse is always greater.”", "Arms: small, square, wide.", [AK(40), AK(90), AK(140)]),
    ],
    "exit": [
        S(["Make each angle with the angle maker.", "Put the smallest turn first."], ["Write a, r or o under each angle."],
          "“acute &lt; right &lt; obtuse.”", EX, [AK(90), AK(140), AK(40)]),
        S(["Make the same angle with short and long straws.", "Lay one on the other: they match."], ["Draw 2 equal angles, one with long lines."],
          "“Line length does not change the turn.”", EX, [AK(60)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
_NOTES["exit"][0]["tools"] = [AK(90), AK(140), AK(40)]
_NOTES["exit"][1]["tools"] = [AK(60)]
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply.", steps=["Read 8 × 6.", "Think 8 × 5 = 40.", "Add 1 more 8: 48."],
       point="8 × 6 is 8 groups of 6. 8 × 5 and 1 more group of 8.", ell="Frame: “8 × 6 = ___.”", tier2="Give a multiplication chart.",
       watch="Writing 14 (8 + 6). Response: “8 groups of 6.”", tools=[{"k": "multchart", "col": 6, "hit": [8, 6]}, {"k": "array", "rows": 8, "cols": 6, "split": 5, "showTotal": True}],
       support=S(["Make 8 rows of 6 counters.", "Count 8 rows of 5: 40.", "Add the last column: 48."], ["Draw an array, 8 rows of 6.", "Split it after 5 columns."],
                 "“8 × 5 = 40. 1 more 8 is 48.”", "Count in 8s on fingers to 48.", [{"k": "array", "rows": 8, "cols": 6, "split": 5, "showTotal": True}])),
    gd(intro="In this box we add money.", steps=["Add the riyals: QR 3 + QR 2 = QR 5.", "Keep the 50 dh.", "Write QR 5 and 50 dh."],
       point="Add riyals to riyals. The dirhams stay: QR 5 and 50 dh.", ell="Frame: “The total is QR ___ and ___ dh.”", tier2="Give play notes and coins.",
       watch="Writing QR 55 or QR 8. Response: “Riyals with riyals. Dirhams with dirhams.”", tools=[{"k": "coins", "bills": [1, 1, 1, 1, 1], "coins": [50]}],
       support=S(["Put out 3 QR 1 notes.", "Put out 2 QR 1 notes and a 50 dh coin.", "Count the notes: QR 5. Add the coin."], ["Draw the notes and the coin.", "Count the notes, then the coin."],
                 "“Count the riyals, then the dirhams.”", "Use only notes first: QR 3 + QR 2.", [{"k": "coins", "bills": [1, 1, 1, 1, 1], "coins": [50]}])),
    gd(intro="In this box we find the area.", steps=["Count the squares in 1 row: 4.", "Count the rows: 3.", "4 + 4 + 4 = 12 squares."],
       point="Area is how many squares cover the shape. 3 rows of 4 is 12.", ell="Frame: “The area is ___ squares.”", tier2="Give square tiles to cover a 4 by 3 rectangle.",
       watch="Counting the sides (14). Response: “Count the squares inside.”", tools=[{"k": "areatiles", "cols": 4, "rows": 3}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}],
       support=S(["Cover the rectangle with square tiles.", "Count the tiles: 12."], ["Draw the grid lines inside.", "Count row by row: 4, 8, 12."],
                 "“Area is the squares inside. 3 rows of 4.”", "Put a dot in each square as you count.", [{"k": "areatiles", "cols": 4, "rows": 3}])),
    gd(intro="In this box we subtract.", steps=["Write 500 − 125 in columns.", "Exchange: 5 hundreds is 4 hundreds, 9 tens, 10 ones.", "10 − 5 = 5, 9 − 2 = 7, 4 − 1 = 3: 375."],
       point="We exchange across the zeros because there are no tens or ones to take from.", ell="Frame: “500 − 125 = ___.”", tier2="Give base 10 blocks: 5 hundreds.",
       watch="Writing 425 (5 − 0 in the ones). Response: “Top number first: 0 − 5. Exchange.”",
       tools=[{"k": "column", "op": "-", "a": 500, "b": 125}, {"k": "numberline", "from": 370, "to": 500, "step": 10, "jumps": [[500, 400, "−100"], [400, 380, "−20"], [380, 375, "−5"]]}],
       support=S(["Make 500 with 5 hundred flats.", "Exchange 1 hundred for 10 tens, 1 ten for 10 ones.", "Take away 1 hundred, 2 tens, 5 ones.", "Count: 375."],
                 ["Draw a number line.", "Jump back 100, then 20, then 5."], "“Take away 125 in parts: 100, 20, 5.”", "Try 500 − 100 first.",
                 [{"k": "column", "op": "-", "a": 500, "b": 125}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
