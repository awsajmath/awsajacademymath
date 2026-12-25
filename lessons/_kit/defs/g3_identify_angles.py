"""Grade 3 · Identify angles.
Sources: WRM Y4 Summer Block 4 (Shape) Step 2 teaching slides, worksheet, answers, true / false and its Guide D teaching
guide (Curriculum Hub). An angle is the amount of turn between 2 lines. Compare it with a right angle (a quarter turn):
less is acute, greater (but less than a half turn) is obtuse. The length of the lines does not change the angle; a
turned right angle is still a right angle. Simplified for Grade 3 (SPED / ELL). CCSS test types added: draw 2 acute
angles and draw 2 right angles (You Do). Test formats practised: 3-option multiple choice, "circle all that apply",
True / False, "Explain". Year build yb48. The site lists this title in G3 W21 (and in G4 W21)."""
from defs._yb48 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices, rect, angle, angles_row,
                        shape_angles, clock_turn, draw_space, raw_row, turn)

AK = lambda d: {"k": "angle", "deg": d}
KIND = pick("acute", "right", "obtuse")

WARM4 = [
    calc("9 × 6 =", "54", "Multiply", "fluency"),
    Wm(wq("Find the perimeter.", rect(7, 2)) + big("{B} cm"), "18 cm", "2 × (7 + 2) = ___", "Perimeter", "last week"),
    calc("72 ÷ 3 =", "24", "Divide 2-digit by 1-digit", "last month"),
    Wm(wq("Write the turn.", turn("up", 0.25, True, s=150)) + big("{B} turn"), "quarter", "The arrow makes a ___ turn clockwise.",
       "Turns", "last term"),
]

L = dict(
    id="G3_Identify_angles", warm_h=30, check_h=46,
    tools=["angle", "protractor", "shapes2d", "clock"],
    grade="Grade 3",
    title="Identify angles",
    ican="I can name an angle as acute, right or obtuse by comparing it with a right angle.",
    ccss="3.G.A.1, 4.MD.C.5",
    wrm="WRM Year 4 · Summer Block 4 · Step 2",
    prereq=[
        dict(q=wq("Circle the right angle.", angles_row([(90, 0), (50, 10), (130, 0)], R=100)) + choices(["A", "B", "C"]), a="A",
             slide="Which angle is a quarter turn?"),
        dict(q=wq("How many right angles does a rectangle have?", rect(5, 3, labels="none")) + big("{B}"), a="4",
             slide="Count the right angles in a rectangle."),
        dict(q=wq("Write the turn.", turn("up", 0.5, True, s=230)) + big("{B} turn"), a="half", slide="The arrow makes a ___ turn."),
    ],
    intro=dict(
        vocab=[("right angle", "a quarter turn"), ("acute angle", "less than a right angle"),
               ("obtuse angle", "greater than a right angle, less than a half turn")],
        svg=angles_row([(40, 0), (90, 0), (130, 0)], R=120, cols=3),
        rule="Compare with a right angle. Less is acute. Greater is obtuse.",
        stem="This angle is ___ than a right angle, so it is ___.",
    ),
    ido=[
        dict(prompt="Circle the name of the angle.", svg=angle(90), work=fr(KIND), a="right",
             notes="The square mark shows a right angle: a quarter turn."),
        dict(prompt="Circle the name of the angle.", svg=angle(40, 15), work=fr(KIND), a="acute",
             notes="Put a right angle checker on it: the angle is less, so it is acute."),
        dict(prompt="Circle the name of the angle.", svg=angle(125, 10), work=fr(KIND), a="obtuse",
             notes="The angle is greater than the checker but less than a straight line: obtuse."),
    ],
    wedo=[
        dict(prompt="Circle all the acute angles.", svg=angles_row([(60, 0), (90, 20), (30, 40), (150, 0)], R=100),
             work=choices(["A", "B", "C", "D"]), a="A and C"),
        dict(prompt="Write the letters of the angles.", svg=shape_angles("trap"),
             work=frs("Right angles: {B}", "Acute angle: {B}", "Obtuse angle: {B}"), a="a and d; c; b"),
        dict(prompt="Circle True or False. An obtuse angle is less than a right angle.", work=TF, a="False. It is greater."),
        dict(prompt="The clock shows 3 o'clock. Circle the name of the angle between the hands.", svg=clock_turn(0, 3),
             work=mc(["acute", "right", "obtuse"]), a="b) right"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the name of the angle.", svg=angle(70, 30), work=fr(KIND), a="acute"),
        dict(stars=1, prompt="Circle the name of the angle.", svg=angle(90, 45), work=fr(KIND), a="right"),
        dict(stars=1, prompt="Circle the name of the angle.", svg=angle(150, 0), work=fr(KIND), a="obtuse"),
        dict(stars=2, prompt="Draw 2 acute angles.", svg=draw_space(), work="", a="2 angles less than a right angle"),
        dict(stars=2, prompt="Draw 2 right angles.", svg=draw_space(), work="", a="2 angles of a quarter turn, with the square mark"),
        dict(stars=2, prompt="Circle all the obtuse angles.", svg=angles_row([(100, 10), (45, 0), (160, 0), (80, 30)], R=100),
             work=choices(["A", "B", "C", "D"]), a="A and C"),
        dict(stars=3, prompt="Count the angles in the shape.", svg=shape_angles("house"),
             work=frs("Right angles: {B}", "Obtuse angles: {B}"), a="2 right angles; 3 obtuse angles"),
        dict(stars=3, prompt="Majid says: “B is obtuse because its lines are longer.” Circle True or False. Explain.",
             svg=raw_row([angle(120, 0, R=70), angle(40, 10, R=170)]), work=TF + fr("Angle B is {B}."),
             a="False. B is acute: the size of the turn matters, not the length of the lines."),
    ],
    exit=[
        dict(wide=True, prompt="Circle acute, right or obtuse for each angle.", svg=angles_row([(40, 0), (90, 0), (130, 0)], R=110, cols=3),
             work="".join(fr(f"{x}&nbsp; " + KIND) for x in "ABC"), a="A acute, B right, C obtuse"),
        dict(wide=True, prompt="Circle True or False. An acute angle is a greater turn than a right angle.", work=TF,
             a="False. An acute angle is less than a quarter turn."),
    ],
)
L["student_intro"] = "In this lesson we will name angles. We compare each angle with a right angle."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, grid paper for box 2, place value counters for box 3 and an arrow card to turn for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 4 · Step 2 · Identify angles"
L["guide_url"] = "https://drive.google.com/file/d/12vLGoMG5O_9xWaN2WHgsE6HGvOid0j4v/view"
L["guide"] = guide(
    one="An angle is the amount of turn between 2 lines. Compare it with a right angle: “less is acute, greater is obtuse”.",
    dnm="a turned right angle is still a right angle, and longer lines do not make a bigger angle. Check with a right angle checker.",
    model="A right angle checker (a folded paper square) laid on each angle.",
    avoid="Degrees (next steps); calling an angle a “corner”; judging an angle by the length of its lines.",
    strands=["multiply (fluency)", "perimeter (last week)", "divide 2-digit by 1-digit (last month)", "turns (earlier grade)"],
    checks=["Finds the right angle among 3.", "A rectangle has 4 right angles.", "Names a half turn."],
    gate="if students cannot spot a right angle, make a checker and test the angles of classroom objects first.",
    vocab=[("right angle", "a quarter turn"), ("acute angle", "less than a right angle"),
           ("obtuse angle", "greater than a right angle, less than a half turn")],
    words=["“Put the checker on the angle. Is it the same, less or greater?”", "“Less than a right angle: acute.”",
           "“Greater than a right angle: obtuse.”"],
    routine="Find the point where the lines meet, put the checker there, compare, name it.",
    route=["Recall: a right angle is a quarter turn.", "Make a right angle checker by folding paper.",
           "Same as the checker: right angle.", "Less: acute. Greater but less than a straight line: obtuse.",
           "Find angles inside shapes.", "Then draw angles and fix wrong ideas (line length, turned angles)."],
    ido_watch=["<b>Says a turned right angle is not right:</b> “Turn the checker. Does it fit?”",
               "<b>Mixes acute and obtuse:</b> “Acute is a small, sharp turn. Obtuse is wide.”"],
    talk="Partner A holds the checker on the angle; partner B says “This angle is ___ than a right angle, so it is ___.”",
    wedo_watch=["<b>Misreads angles inside the shape:</b> “Put the checker inside the shape at each letter.”",
                "<b>Thinks the clock angle is acute:</b> “3 o'clock is a quarter of the way around.”"],
    stuck="Use 2 strips joined with a paper fastener to open and close an angle beside the checker.",
    indep="Check every student's first ★ problem within 2 minutes. Each student has a right angle checker.",
    skip="Protect: name acute, right, obtuse with a checker. Leave the shape and Explain items until it is secure.",
    exits=["A acute, B right, C obtuse.", "False: acute is less than a quarter turn."],
    show="Show a turned right angle. “Majid says it is acute. Is he right? How do you know?” (It is a right angle.)",
    stems="“This angle is ___ than a right angle, so it is ___.” “A right angle is a quarter turn.”",
    support="Right angle checkers, 2 strips with a paper fastener, shape cards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: right angle, acute angle, obtuse angle.",
                      point="A right angle is a quarter turn, so it is our measuring tool: every angle is less than it, the same, or greater.",
                      ell="Show with arms: a right angle, a small turn (acute), a wide turn (obtuse). Students copy and say each word.",
                      student="“This angle is less than a right angle, so it is acute.” Rehearse: choral, partner, on your own.",
                      tier2="Students fold a right angle checker and test 3 angle cards.",
                      watch="Students who judge by line length. Response: “Look at the turn, not the lines.”")

attach(L, {
    "prereq": [
        N("In this problem we find a right angle.", "A right angle is a quarter turn and has a square mark.", ["Look for the square mark.", "Circle A."],
          "Frame: “A is a right angle.”", "Use a folded paper checker.", "Circling C. Response: “Is it the same as the checker?”", tools=[AK(90)]),
        N("In this problem we count right angles.", "A rectangle has 4 right angles, one at each vertex.", ["Touch each vertex.", "Count: 4."],
          "Frame: “A rectangle has 4 right angles.”", "Put the checker in each one.", "Writing 2. Response: “Check all 4.”",
          tools=[{"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}]),
        N("In this problem we name a turn.", "The arrow turns from up to down: a half turn.", ["Look at the start.", "Look at the end.", "Write half."],
          "Frame: “It makes a half turn.”", "Turn your body with the arrow.", "Writing quarter. Response: “Where does it end?”", tools=[{"k": "turns", "start": "up"}]),
    ],
    "ido": [
        N("In this problem we name a right angle.", "The lines make a quarter turn: a right angle.", ["Find where the lines meet.", "See the square mark.", "Circle right."],
          "Frame: “It is a right angle.”", "Lay the checker on it.", "Circling acute. Response: “Is it less than the checker?”",
          say="“Put the checker on the angle. Is it the same, less or greater?”", tools=[AK(90)]),
        N("In this problem the angle is small.", "The turn is less than a right angle, so it is acute.", ["Put the checker on it.", "It is less.", "Circle acute."],
          "Frame: “It is less than a right angle, so it is acute.”", "Open 2 strips less than the checker.", "Circling obtuse. Response: “Is it bigger or smaller than the checker?”",
          tools=[AK(40)]),
        N("In this problem the angle is wide.", "The turn is greater than a right angle but less than a half turn: obtuse.", ["Put the checker on it.", "It is greater.", "Circle obtuse."],
          "Frame: “It is greater than a right angle, so it is obtuse.”", "Open 2 strips wider than the checker.", "Circling acute. Response: “The lines go past the checker.”",
          student="“Greater than a right angle is obtuse.”", tools=[AK(125)]),
    ],
    "wedo": [
        N("In this problem we circle all acute angles.", "A (60) and C (30) are less than a right angle.", ["Test each angle.", "Circle the ones that are less."],
          "Frame: “A is acute because ___.”", "Use the checker on each one.", "Circling B (a turned right angle). Response: “Turn the checker.”", tools=[AK(60), AK(30)]),
        N("In this problem we find angles in a shape.", "a and d are right angles, c is less (acute), b is greater (obtuse).", ["Put the checker inside at a.", "Do b, c, d.", "Write the letters."],
          "Frame: “Angle ___ is ___.”", "Check each angle with the checker.", "Checking outside the shape. Response: “Angles are inside.”",
          tools=[{"k": "shapes2d", "shape": "trapezoid", "show": ["angles"]}]),
        N("In this problem we check a statement.", "Obtuse is greater than a right angle, so it is false.", ["Say what obtuse means.", "Circle False."],
          "Frame: “Obtuse is greater than a right angle.”", "Show both with your arms.", "Circling True. Response: “Is obtuse wide or small?”", tools=[AK(120)]),
        N("In this problem the hands of a clock make an angle.", "From 12 to 3 is a quarter of the way around: a right angle.", ["Look at the hands.", "12 to 3 is a quarter turn.", "Circle right."],
          "Frame: “At 3 o'clock the hands make a right angle.”", "Use a clock; move one hand from 12 to 3.", "Circling acute. Response: “How far around is 12 to 3?”",
          tools=[{"k": "clock", "time": "3:00"}]),
    ],
    "youdo": [
        N("In this problem we name an angle.", "It is less than a right angle: acute.", ["Use the checker.", "Circle acute."], "Frame: “It is acute.”",
          "Use the checker.", "Circling right. Response: “Is it the same as the checker?”", tell="“Compare with a right angle.”", tools=[AK(70)]),
        N("In this problem the right angle is turned.", "A right angle is still a quarter turn when it is turned.", ["Turn the checker to fit.", "Circle right."],
          "Frame: “It is still a right angle.”", "Turn the paper so the angle looks upright.", "Circling acute. Response: “Turn the checker.”",
          tell="“Turned angles keep their name.”", tools=[AK(90)]),
        N("In this problem we name an angle.", "It is greater than a right angle: obtuse.", ["Use the checker.", "Circle obtuse."], "Frame: “It is obtuse.”",
          "Use the checker.", "Circling acute. Response: “Is it wider than the checker?”", tell="“Wide angles are obtuse.”", tools=[AK(150)]),
        N("In this problem we draw acute angles.", "Each angle must be less than a right angle.", ["Draw a line.", "Draw a second line from one end, a small turn.", "Do it again."],
          "Frame: “My angle is less than a right angle.”", "Draw along the checker, then turn in.", "Drawing obtuse angles. Response: “Check with the checker.”",
          tell="“Make 2 lines that meet.”", tools=[AK(45)]),
        N("In this problem we draw right angles.", "Each angle is a quarter turn; use the dots to help.", ["Draw a line along the dots.", "Draw a line straight up from one end.", "Add the square mark."],
          "Frame: “My angle is a right angle.”", "Draw along the edge of the checker.", "Lines that do not meet. Response: “The lines must meet at a point.”",
          tell="“Use the dots to draw straight lines.”", tools=[AK(90)]),
        N("In this problem we circle all obtuse angles.", "A (100) and C (160) are greater than a right angle.", ["Test each angle.", "Circle the greater ones."],
          "Frame: “A is obtuse because ___.”", "Use the checker on each.", "Circling D (80). Response: “Check again: is it less?”",
          tell="“Circle all. There may be more than 1.”", tools=[AK(100), AK(160)]),
        N("In this problem we count angles in a shape.", "The 2 bottom angles are right; the 3 at the top are obtuse.", ["Check each of the 5 angles.", "Count each kind."],
          "Frame: “There are ___ right angles.”", "Check off each angle after you check it.", "Missing the top angle. Response: “Count 5 angles.”",
          tell="“Check all 5 angles.”", reveals="Finds angles in shapes. Skip if overloaded.", tools=[{"k": "shapes2d", "shape": "pentagon", "show": ["angles"]}]),
        N("In this problem we explain Majid's mistake.", "The size of an angle is the turn; B has long lines but a small turn, so B is acute.",
          ["Check B with the checker.", "Circle False.", "Write acute."], "Frame: “B is acute because the turn is small.”",
          "Cover the long lines; look only near the point.", "Agreeing with Majid. Response: “Is the turn wide or small?”",
          tell="“Look at the turn, not the lines.”", reveals="Knows line length does not change an angle. Skip if overloaded.", tools=[AK(40)]),
    ],
    "exit": [
        N("In this problem we name 3 angles.", "A less, B the same, C greater than a right angle.", ["Compare each with a right angle."], "Read the question aloud.",
          "Read aloud; no prompting.", "Mixing acute and obtuse. Note it.", reveals="Classifies by comparing with a quarter turn."),
        N("In this problem we check a statement.", "Acute is less than a right angle: False.", ["Say what acute means."], "Read the question aloud.",
          "Read aloud.", "Circling True. Note it.", reveals="Knows acute is less than a right angle."),
    ],
})

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wdiv, ANG, SH, CLK, GRID  # noqa: E402


def name(deg, nm):
    """support card: name one angle by testing it with a paper right angle."""
    cmp = {"right": "It fits the corner exactly.", "acute": "It is smaller than the corner: it fits inside.", "obtuse": "It is bigger than the corner: it opens wider."}[nm]
    return S(["Fold a paper circle into quarters to make a right angle tester.", "Put the corner of the tester on the vertex. Line up one arm.", cmp],
             ["Trace the angle. Draw a square corner at the vertex in pencil.", f"Compare the arms with the square corner: {nm}."],
             "“Less than a right angle is acute. More is obtuse.”", [ANG(deg)])


TURN = lambda **k: dict({"k": "turns", "start": "up"}, **k)

done(L, warm=[
    wmul(9, 6),
    W("In this box we find the perimeter: 2 × (7 + 2).", ["Add one long side and one short side: 7 + 2 = 9.", "There are 2 of each: 2 × 9.", "18 cm."],
      "Perimeter of a rectangle: add a long side and a short side, then double.", "Frame: “The perimeter is ___ cm.”", "Draw a 7 by 2 rectangle on cm grid paper.",
      "Writing 14 or 16 (doubles one side only). Response: “Do the parentheses first: 7 + 2.”", [GRID(7, 2)],
      S(["Make the rectangle with straws: 2 of 7 cm and 2 of 2 cm.", "Lay them end to end: 18 cm."], ["Draw the rectangle. Write 7, 2, 7, 2 on the sides.", "7 + 2 + 7 + 2 = 18."], "“All 4 sides.”", [GRID(7, 2)])),
    wdiv(72, 3),
    W("In this box we name the turn of the arrow.", ["The arrow starts pointing up.", "It turns clockwise to point right.", "1 quarter turn."],
      "From up to right clockwise is a quarter turn.", "Frame: “It makes a ___ turn clockwise.”", "Stand up and face the front. Turn to face the right wall.",
      "Saying half turn. Response: “A half turn faces the back. Did it turn that far?”", [TURN(turn=1, dir="clockwise")],
      S(["Stand facing the board. Turn to face the right wall.", "That is 1 quarter of a full turn."], ["Draw a circle. Shade 1 quarter from 12 to 3.", "The arrow moves through 1 quarter."], "“A quarter turn is a right angle.”", [TURN(turn=1, dir="clockwise")])),
], sup={
    "prereq": [
        S(["Stand facing the front. Make a quarter turn.", "Find the angle that makes the same square corner."], ["Draw a square corner. Lay each angle on it.", "The one that matches is a quarter turn."], "“A quarter turn makes a right angle.”", [ANG(90)]),
        S(["Put a paper corner in each corner of a rectangle (a book).", "It fits 4 times."], ["Draw the rectangle. Draw a small square in each corner.", "Count: 4."], "“A rectangle has 4 right angles.”", [SH("rectangle", show=("angles",))]),
        S(["Stand facing the front. Turn until you face the back.", "That is 2 quarter turns: a half turn."], ["Draw a circle. Shade half of it.", "The arrow points the other way."], "“A half turn faces the opposite way.”", [TURN(turn="half")]),
    ],
    "ido": [name(90, "right"), name(40, "acute"), name(125, "obtuse")],
    "wedo": [
        S(["Test each angle with the paper right angle tester.", "A and C fit inside the corner: acute."], ["Trace each angle. Draw a square corner on each.", "Circle the ones smaller than the square corner."], "“Acute is less than a right angle.”", [ANG(60), ANG(30), ANG(90)]),
        S(["Test each corner of the shape with the tester.", "Sort: right, acute, obtuse."], ["Trace the shape. Mark each corner R, A or O.", "Write the letters in the table."], "“Test every corner.”", [SH("trapezoid", show=("angles",))]),
        S(["Make an obtuse angle with 2 straws.", "Lay the tester on it: the angle opens wider than the corner."], ["Draw a right angle and an obtuse angle from the same vertex.", "The obtuse one is bigger."], "“Obtuse is more than a right angle.”", [ANG(120), ANG(90)]),
        S(["Set a real clock to 3:00.", "Put the tester between the hands: it fits."], ["Draw the clock. Shade from 12 to 3: 1 quarter.", "The hands make a right angle."], "“A quarter of the clock is a right angle.”", [CLK("3:00"), ANG(90)]),
    ],
    "youdo": [
        name(70, "acute"), name(90, "right"), name(150, "obtuse"),
        S(["Open 2 straws less than the tester corner.", "Do it twice: 2 acute angles."], ["Draw a square corner lightly. Draw 2 arms inside it.", "Rub out the square corner."], "“Acute fits inside the corner.”", [ANG(45)]),
        S(["Use the corner of the tester to draw 2 right angles.", "Draw the small square at each vertex."], ["Draw along the edge of a ruler and the tester.", "Mark each with a small square."], "“A right angle is a square corner.”", [ANG(90)]),
        S(["Test each angle with the tester.", "A and C open wider than the corner: obtuse."], ["Trace each angle. Draw a square corner on each.", "Circle the ones bigger than the square corner."], "“Obtuse opens wider than a right angle.”", [ANG(100), ANG(160), ANG(90)]),
        S(["Test each corner of the shape with the tester.", "Count the right angles and the obtuse angles."], ["Trace the shape. Mark each corner R or O.", "Count each letter."], "“Test every corner.”", [SH("pentagon", show=("angles",))]),
        S(["Make angle B with 2 short straws, then with 2 long straws. Open them the same amount.", "The tester shows the same angle both times: acute."], ["Draw the same angle with short arms and long arms.", "The turn is the same."],
          "“The turn matters, not the length of the arms.”", [ANG(40)]),
    ],
    "exit": [
        S(["Test each angle with the paper tester.", "Inside: acute. Fits: right. Wider: obtuse."], ["Trace each angle. Draw a square corner on each.", "Write acute, right or obtuse."], "“Compare with a right angle.”", [ANG(50), ANG(90), ANG(130)]),
        S(["Make a right angle and an acute angle with straws.", "The acute angle turns less."], ["Draw both from one vertex.", "The acute angle is inside the right angle."], "“Acute is less than a quarter turn.”", [ANG(40), ANG(90)]),
    ],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Acute, right and obtuse angles are Grade 4 (4.G.A.1, 4.MD.C.5)."

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('exit', 0), ('prereq', 0), ('wedo', 1), ('youdo', 6)], 46, 170)

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
