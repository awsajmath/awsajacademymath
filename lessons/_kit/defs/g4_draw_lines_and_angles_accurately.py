"""Grade 4 · Draw lines and angles accurately.
Sources: WRM Y5 Summer Block 1 (Shape) Step 5 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Drawing is the reverse of measuring: draw the line, put the center of the protractor on the end of
the line and the 0 line along it, choose the scale with a right-angle check, mark the degree, join with a ruler.
No reflex angles, no missing-angle sums. CCSS test type added (gaps_by_lesson.md, 4.MD.C.6 MD Q9): "Use a protractor.
Draw a 65° angle." Test formats: 3-option multiple choice, true or false, "Explain". Pictures are our own: a
protractor with an inner and an outer scale, start lines with a red dot at the vertex. Year build yb51 (24 Nov)."""
from defs._yb51 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, pick, choices, wq, Wm, calc, mc, tf_rows,
                        lines, yes_no, finish, protractor, angle, start_line, space, ruler_cm, angle_set)

SL = lambda left=True: start_line(L=300, dot_left=left)
PR = lambda d=60: {"k": "protractor", "deg": d, "protractor": True}
AN = lambda d=60: {"k": "angle", "deg": d}
RU = {"k": "ruler", "unit": "cm", "length": 15}

WARM4 = [
    calc("8 × 7 =", "56", "Multiplication", "fluency"),
    Wm(wq("Circle the obtuse angle.", angle_set([50, 120, 90], L=110)), "B (120°)", "Which angle is obtuse?", "Angles", "last week"),
    Wm(big("Perimeter of a square with 5 cm sides = {B} cm"), "20", "Perimeter of a square with 5 cm sides = ___ cm", "Perimeter", "last month"),
    calc("456 + 287 =", "743", "Addition", "last term"),
]

L = dict(
    id="G4_Draw_lines_and_angles_accurately", warm_h=30, check_h=46,
    tools=["protractor", "angle", "ruler", "grid"],
    grade="Grade 4",
    title="Draw lines and angles accurately",
    ican="I can draw lines and angles with a ruler and a protractor.",
    ccss="4.G.A.1, 4.MD.C.6",
    wrm="WRM Year 5 · Summer Block 1 · Step 5",
    prereq=[
        dict(q=f'Is 100° bigger or smaller than a right angle?{choices(["bigger", "smaller"])}', a="bigger",
             slide="Is 100° bigger or smaller than a right angle (90°)?"),
        dict(q=wq("Read the angle.", protractor(50, R=170), "{B}°"), a="50°", slide="Read the angle on the protractor."),
        dict(q=wq("How long is the blue line?", ruler_cm(8, 0, 6, cm=40), "{B} cm"), a="6 cm", slide="How long is the blue line?"),
    ],
    intro=dict(
        vocab=[("protractor", "a tool to measure and draw angles"), ("vertex", "the point where 2 lines meet"),
               ("scale", "the numbers around the protractor")],
        svg=protractor(mark=50, R=200),
        rule="Draw the line. Put the center on the end of the line. Line up 0 along the line. Mark the degree. Join with a ruler.",
        stem="___° is bigger / smaller than 90°, so I use the scale that starts at 0 on my line.",
    ),
    ido=[
        dict(wide=True, prompt="Draw a 50° angle. Mark 50 on the scale that starts at 0 on the line.", svg=protractor(mark=50, R=200),
             work=fr("50° is smaller than 90°. The angle is") + choices(["acute", "obtuse"]),
             a="acute. Mark at 50 on the inner scale, take the protractor off, join the dot to the vertex.",
             notes="Line: 0 is on the right, on the line. Read that scale: 10, 20, 30, 40, 50. Dot. Join with a ruler."),
        dict(prompt="Draw a 100° angle. The vertex is the red dot.", svg=SL(False), a="An obtuse angle of 100° (check with a protractor)",
             notes="The dot is on the right, so 0 is on the left of the protractor. 100° is bigger than 90°: the arm leans past the middle."),
        dict(prompt="Draw a line 5 cm long. At the left end, draw a 70° angle. Make the new line 3 cm long.", svg=space(520, 230),
             a="A 5 cm line, a 70° angle at its left end, a 3 cm arm", notes="Ruler first (start at 0), then the protractor, then the ruler again."),
    ],
    wedo=[
        dict(prompt="Draw a 40° angle. The vertex is the red dot.", svg=SL(), a="An acute angle of 40°",
             notes="40° is smaller than 90°: the arm stays low. Count the scale that starts at 0 on the line."),
        dict(wide=True, prompt="Dawood wants a 30° angle. Dawood draws this. What went wrong? Circle one.", svg=protractor(150, R=170),
             work=mc(["Dawood read the wrong scale.", "Dawood used a ruler.", "Dawood drew a right angle."]),
             a="a) Dawood read the wrong scale. 30° is acute; this angle is 150°, obtuse.",
             notes="Right-angle check: 30° is smaller than 90°, so the angle must be sharp. This one is wide: 150°."),
        dict(prompt="Draw a 120° angle. The vertex is the red dot.", svg=SL(False), a="An obtuse angle of 120°",
             notes="The dot is on the right. Start at the 0 on the line, count up to 120. Bigger than 90°: wide."),
        dict(wide=True, prompt="Circle True or False.", work=tf_rows("65° is acute.", "130° is less than 90°.", "90° is a right angle."),
             a="True · False (130° is bigger than 90°) · True", notes="Compare each angle with 90°."),
    ],
    youdo=[
        dict(stars=1, prompt="Draw a 60° angle. The vertex is the red dot.", svg=SL(), a="An acute angle of 60°"),
        dict(stars=1, prompt="Draw a 90° angle. The vertex is the red dot.", svg=SL(), a="A right angle (90°)"),
        dict(stars=1, prompt="A 35° angle is smaller than 90°. Is it acute or obtuse? Circle one.", work=choices(["acute", "obtuse"]),
             a="acute"),
        dict(stars=2, prompt="Use a protractor. Draw a 65° angle.", svg=SL(False), a="An acute angle of 65° (check within 2°)"),
        dict(stars=2, prompt="Draw a 145° angle. The vertex is the red dot.", svg=SL(), a="An obtuse angle of 145°"),
        dict(stars=2, wide=True, prompt="Omar wants a 20° angle. Omar marks the red dot. Is Omar right? Explain.", svg=protractor(mark=160, R=170),
             work=yes_no() + fr("I know because ___.") + lines(1), a="No. The dot is at 160° on the scale from his line. The dot must be at 20° on that scale: on the right, not on the left."),
        dict(stars=3, wide=True, work=True, multistep=True, prompt="1. Draw a line 6 cm long. 2. At the right end, draw a 50° angle. 3. Make the new line 4 cm long.",
             a="A 6 cm line, a 50° angle at its right end, a 4 cm arm"),
        dict(stars=3, wide=True, prompt="Draw 3 angles of 55°. Turn each one a different way.", svg=space(560, 230),
             a="3 acute angles of 55° in different positions (turn the paper to draw each)"),
    ],
    exit=[
        dict(wide=True, prompt="Use a protractor. Draw a 75° angle on the line.", svg=start_line(L=300), a="An acute angle of 75° (within 2°)"),
        dict(wide=True, prompt="You draw a 110° angle. Is it acute or obtuse? Circle one.", work=choices(["acute", "obtuse"]),
             a="obtuse (110° is bigger than 90°)"),
    ],
)
L["student_intro"] = "In this lesson we will draw lines and angles. We use a ruler and a protractor."
finish_warm(L, WARM4, "Multiplication chart for box 1; a right-angle corner (paper) for box 2; cm grid paper for box 3; column method on grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 1 · Step 5 · Draw lines and angles accurately"
L["guide_url"] = "https://drive.google.com/file/d/1hbHPt67_RvXL8gM8cfGsOzPh1D-Jr5a8/view"
L["guide"] = guide(
    one="Drawing an angle is measuring in reverse: draw the line, line up the protractor, choose the scale, mark the degree, join: “I draw the line, line up the protractor, choose the scale, mark ___°, then join.”",
    dnm="the center of the protractor on the end of the line (the vertex) and 0 along the line. Check “bigger or smaller than 90°?” before you mark.",
    model="A protractor on a start line: the red dot is the vertex; count up from the 0 that sits on the line.",
    avoid="Freehand angles. Reflex angles and missing angle sums (later steps).",
    strands=["multiplication (fluency)", "angles (last week)", "perimeter (last month)", "addition (last term)"],
    checks=["100° is bigger than a right angle.", "Reads a protractor: 50°.", "Reads a ruler: 6 cm."],
    gate="if a student cannot measure an angle (yesterday's step), they cannot mark one. Re-model measuring with a display protractor first.",
    vocab=[("protractor", "a tool to measure and draw angles"), ("vertex", "the point where 2 lines meet"), ("scale", "the numbers around the protractor")],
    words=["“Draw the line first. How long?”", "“Where does the protractor sit on the line?”", "“Bigger or smaller than a right angle? So which scale?”",
           "“Mark it, take the protractor off, then join with the ruler.”"],
    routine="Draw it → line it up → choose the scale → mark it → join it. Keep the 5 steps on the board.",
    route=["Recap: draw a line to length with a ruler from 0.", "Draw 50°: center on the vertex, 0 on the line, count up from 0, mark, join.",
           "Draw 100° from a vertex on the right: use the other scale.", "Right-angle check stops the 30° / 150° mix-up.", "Build: line, angle, line."],
    ido_watch=["<b>Center not on the vertex:</b> “Move the center onto the red dot first.”", "<b>Counts from the wrong 0:</b> “Find the 0 that sits on your line. Count from there.”"],
    talk="Partner A says each step aloud; partner B does it. Swap for the next angle. Check each other with the protractor.",
    wedo_watch=["<b>Draws 150° for 30°:</b> “Bigger or smaller than 90°? Then which way does the arm go?”", "<b>Thinks the paper must stay still:</b> “Turn the paper. The angle stays the same.”"],
    stuck="Give a protractor with the inner scale circled in color; draw acute angles only first.",
    indep="Check every student's first ★ angle within 2 minutes with a protractor (within 2°). Rulers and protractors on every desk.",
    skip="Protect: draw one angle on a given line. Leave the line + angle + line build (★★★) and the turned angles until one angle is secure.",
    exits=["75° on the line: center, 0 line and scale right; mark within 2°.", "110°: bigger than 90°, so obtuse: uses the right-angle check."],
    show="Show Omar's dot at 160° for a 20° angle. “What has Omar done? How do you know before you measure?”",
    stems="“___° is bigger / smaller than 90°.” “The center is on the vertex.” “I count from the 0 on my line.” “I mark ___°, then join.”",
    support="Ruler, protractor (inner scale colored), display protractor, sharp pencil, paper to turn.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: protractor, vertex, scale.",
                      point="A protractor has 2 scales that run opposite ways. We read the one whose 0 is on our line, because the angle opens from that line.",
                      ell="Point and say: “center”, “vertex”, “0 line”. Students touch each on their own protractor and echo.",
                      student="“50° is smaller than 90°, so I use the scale that starts at 0 on my line.” Rehearse: choral, partner, on your own.",
                      tier2="Color the inner scale on a paper protractor. Draw only angles with the vertex on the left first.",
                      watch="Students who read the first number they see. Response: “Which 0 is on your line? Count up from that 0.”")

attach(L, {
    "prereq": [
        N("In this problem we compare an angle with a right angle.", "A right angle is 90°. 100 is more than 90, so 100° is bigger: an obtuse angle.",
          ["Say: a right angle is 90°.", "Compare 100 and 90.", "Circle bigger."], "Frame: “100° is bigger than 90°.”", "Hold a paper corner (90°) next to an open book.",
          "Circling smaller. Response: “Is 100 more or less than 90?”", tools=[AN(100)]),
        N("In this problem we read a protractor.", "The base arm sits on the 0 on the right, so count the inner scale up from 0: 50°.",
          ["Find the 0 on the line.", "Count up that scale.", "50°."], "Frame: “The angle is 50°.”", "Point to each 10 as you count.",
          "Reading 130. Response: “Is the angle sharp or wide? Then 50 or 130?”", stuck="Gate: if measuring is not secure, re-model with the angle tool first.", tools=[PR(50)]),
        N("In this problem we read a ruler.", "The line starts at 0 and ends at 6, so it is 6 cm long.", ["Check the start: 0.", "Read the end: 6.", "6 cm."],
          "Frame: “The line is 6 cm long.”", "Run a finger along the line on the ruler.", "Reading 7 (counts marks). Response: “Count the spaces, not the marks.”", tools=[{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6}]),
    ],
    "ido": [
        N("In this problem we draw a 50° angle.", "The angle opens from the line, so we count from the 0 on the line. 50 is smaller than 90, so the arm stays low.",
          ["Center on the red dot.", "0 line along the line.", "50° is smaller than 90°: count 10, 20 ... 50.", "Dot. Join with a ruler."],
          "Point to center, 0 line, scale. Students echo each word.", "Display protractor; students copy each step on their own.",
          "Marking 130. Response: “Bigger or smaller than 90? Low or high?”", say="“Where does the protractor sit on the line?”", student="“50° is smaller than 90°.”", tools=[PR(50)]),
        N("In this problem the vertex is on the right.", "The 0 on the line is now on the left of the protractor, so we read the other scale. 100° is wide.",
          ["Center on the red dot.", "0 along the line (on the left).", "100 is bigger than 90.", "Mark 100. Join."],
          "Frame: “I count from the 0 on my line.”", "Turn the paper so the dot is on the left, if needed.", "Drawing 80°. Response: “Is 100° wide or sharp?”", tools=[PR(100)]),
        N("In this problem we build a shape: line, angle, line.", "A drawing is accurate when each length and the angle match. Ruler, then protractor, then ruler.",
          ["Draw 5 cm from 0 on the ruler.", "Protractor on the left end: mark 70.", "Join, then measure 3 cm on the new line."],
          "Number the 3 steps on the board.", "Do step 1 together; students do steps 2 and 3.", "Starting the ruler at 1. Response: “Start at 0.”", tools=[RU, PR(70)]),
    ],
    "wedo": [
        N("In this problem we draw 40°.", "40 is smaller than 90, so the arm is close to the line.", ["Center on the dot.", "0 on the line.", "Mark 40.", "Join."],
          "Partner A says each step; B draws.", "Inner scale colored.", "Marking 140. Response: “Sharp or wide?”", tools=[PR(40)]),
        N("In this problem we find Dawood's mistake.", "30° is sharp. Dawood's angle is wide, so Dawood counted from the wrong 0: 150° = 180° − 30°.",
          ["Is 30° sharp or wide? Sharp.", "Is the drawn angle sharp? No.", "Circle a)."], "Read each choice aloud.", "Lay a paper right angle on the drawing.",
          "Choosing c). Response: “Is it exactly a square corner?”", reveals="Uses the right-angle check.", tools=[PR(150)]),
        N("In this problem we draw 120°, vertex on the right.", "Count from the 0 on the line (the left one). 120 is bigger than 90: wide.",
          ["Center on the dot.", "0 along the line.", "Count to 120.", "Join."], "Frame: “120° is bigger than 90°.”", "Turn the paper if needed.",
          "Drawing 60°. Response: “Which 0 is on your line?”", tools=[PR(120)]),
        N("In this problem we decide true or false.", "Acute angles are smaller than 90°; obtuse are bigger; 90° is a right angle.",
          ["65 < 90: acute. True.", "130 > 90. False.", "90° is a right angle. True."], "Read each sentence aloud twice.", "Use the paper right angle.",
          "Marking 130° as smaller. Response: “Is 130 more than 90?”", tools=[AN(130)]),
    ],
    "youdo": [
        N("In this problem we draw 60°.", "60 is smaller than 90: sharp.", ["Center on the dot.", "0 on the line.", "Mark 60.", "Join with a ruler."],
          "Frame: “60° is smaller than 90°.”", "Inner scale colored.", "Marking 120. Response: “Sharp or wide?”", tell="“Count from the 0 on your line.”", tools=[PR(60)]),
        N("In this problem we draw a right angle.", "90° is the middle of the protractor: a square corner.", ["Center on the dot.", "0 on the line.", "Mark 90.", "Join."],
          "Frame: “It is a right angle.”", "Check with a paper corner.", "A slanted line. Response: “Check with the paper corner.”", tell="“90 is in the middle.”", tools=[PR(90)]),
        N("In this problem we compare 35° with 90°.", "35 is less than 90, so the angle is acute.", ["Compare 35 and 90.", "Circle smaller.", "Circle acute."],
          "Pre-teach acute = smaller than 90°.", "Paper right angle.", "Circling obtuse. Response: “Smaller than 90 is acute.”", tell="“Acute is smaller than 90°.”", tools=[AN(35)]),
        N("In this problem we draw 65° (assessment question).", "The vertex is on the right, so we count from the 0 on the left. 65 is smaller than 90.",
          ["Center on the dot.", "0 on the line.", "Count to 65 (60, then 5 small marks).", "Join."], "Frame: “65° is smaller than 90°.”",
          "Show where 65 is: half way between 60 and 70.", "Marking 115. Response: “Which 0 is on your line?”", tell="“65 is half way from 60 to 70.”", tools=[PR(65)]),
        N("In this problem we draw 145°.", "145 is bigger than 90: wide. Count from 0 on the line to 140, then 5 more.",
          ["Center on the dot.", "0 on the line.", "Mark 145.", "Join."], "Frame: “145° is bigger than 90°.”", "Count by 10s, then 1s.",
          "Marking 35. Response: “Sharp or wide?”", tell="“Check: wide angle?”", tools=[PR(145)]),
        N("In this problem we check Omar's dot.", "The dot is at 160° from Omar's line. 20° must be sharp, so the dot is wrong.",
          ["Find the 0 on the line.", "Read the dot: 160.", "20 is not 160: no."], "Frame: “No, because the dot is at ___.”", "Lay a paper right angle on it.",
          "Saying yes (sees 20 on the outer scale). Response: “Which 0 is on the line?”", tell="“Start at the 0 on the line. Count up to 20.”", reveals="Reads from the right 0.", tools=[PR(20)]),
        N("In this problem we build a line, angle, line.", "Each length and the angle must match: 6 cm, 50°, 4 cm.",
          ["Draw 6 cm from 0.", "Protractor on the right end: mark 50.", "Join; measure 4 cm along it."], "Number the 3 steps.", "Do step 1 with the student.",
          "Starting at 1 on the ruler. Response: “Start at 0.”", tell="“Ruler, protractor, ruler.”", reveals="Combines tools. Skip if overloaded.", tools=[RU, PR(50)]),
        N("In this problem we draw 55° 3 ways.", "Turning the paper does not change the angle: 55° is 55° any way around.",
          ["Draw a line any way.", "Line up the protractor on it.", "Mark 55, join.", "Repeat, turned."], "Frame: “It is still 55°.”", "Turn the paper, not the protractor.",
          "Thinks a turned angle is different. Response: “Measure it. Still 55?”", tell="“Turn the paper.”", reveals="Angle size does not depend on position.", tools=[PR(55)]),
    ],
    "exit": [
        N("In this problem we draw 75° alone.", "75 is smaller than 90, so the arm is low: count from the 0 on the line to 75 (within 2°).", ["Line up.", "Mark 75.", "Join."], "Read the question aloud.", "Read aloud; no prompting.",
          "Marking 105. Note it.", reveals="Places the protractor and reads the right scale.", tools=[PR(75)]),
        N("In this problem we use the right-angle check.", "110 > 90: obtuse.", ["Compare with 90.", "Circle."], "Read aloud.", "Read aloud.",
          "Circling acute. Note it for tomorrow.", reveals="Uses the right-angle check.", tools=[AN(110)]),
    ],
})
from lessons import _gd as _gd0


def sup(c, v, say, tools):
    return dict(concrete=c, visual=v, say=say, tools=tools)


def dsup(d, side="left"):
    kind = "acute" if d < 90 else ("a right angle" if d == 90 else "obtuse")
    return sup(["Paper right-angle corner: is " + f"{d}° smaller or bigger than the corner?", "Put the protractor center on the red dot, 0 along the line.",
                f"Count from the 0 on the line to {d}; dot; join with a ruler."],
               [f"Sketch first: {d}° is {kind}, so the arm is " + ("low." if d < 90 else ("straight up." if d == 90 else "past the middle.")),
                "Then check the drawn angle with the protractor."],
               f"“{d}° is {'smaller' if d < 90 else ('the same as' if d == 90 else 'bigger')} than 90°. I count from the 0 on my line.”", [PR(d), AN(d)])


SUP = {
    "prereq": [
        sup(["Open a book wide; hold a paper corner (90°) against it.", "100° is wider than the corner."], ["Draw a right angle; draw a wider angle beside it."], "“Wider than a square corner is bigger than 90°.”", [AN(100), AN(90)]),
        sup(["Lay a real protractor on the picture: find the 0 on the base line.", "Count up in 10s to the arm: 50."], ["Ring the 0 on the line and the 50."], "“The 0 on the line tells us the scale.”", [PR(50)]),
        sup(["Lay a cm ruler on a 6 cm strip; start at 0."], ["Count the spaces, not the marks: 6."], "“Start at 0 and read the end.”", [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6}]),
    ],
    "ido": [dsup(50), dsup(100),
            sup(["Ruler: draw 5 cm from 0.", "Protractor on the left end: mark 70°.", "Ruler: draw 3 cm along the new arm."], ["Sketch first: a long base, a sharp angle, a short arm."], "“Ruler, protractor, ruler.”",
                [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 5}, PR(70), {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 3}])],
    "wedo": [dsup(40),
             sup(["Lay a paper right angle on Dawood's angle: it is wider, so not 30°.", "Show 30° and 150° on the angle tool: they make a straight line together."], ["Sketch 30° (sharp) beside 150° (wide)."], "“30° and 150° use the same mark on different scales.”", [PR(150), AN(30)]),
             dsup(120),
             sup(["Paper right-angle corner against 65°, 130° and 90° angles from the angle tool."], ["Sort: smaller than 90°, 90°, bigger than 90°."], "“Compare each angle with 90°.”", [AN(65), AN(130), AN(90)])],
    "youdo": [dsup(60), dsup(90),
              sup(["Show 35° on the angle tool; hold a paper corner on it."], ["Sketch 35°: a sharp angle."], "“Smaller than 90° is acute.”", [AN(35)]),
              dsup(65), dsup(145),
              sup(["Lay a protractor on Omar's picture: the 0 on his line is on the right; read the dot: 160.", "Show 20° on the angle tool."], ["Sketch 20°: a very low arm."], "“A 20° angle is sharp, so the dot must be close to the line.”", [PR(160), AN(20)]),
              sup(["Ruler: draw 6 cm from 0.", "Protractor on the right end: mark 50°.", "Ruler: 4 cm along the new arm."], ["Sketch first: base, sharp angle on the right, short arm."], "“Ruler, protractor, ruler.”",
                  [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6}, PR(50), {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 4}]),
              sup(["Cut out a 55° paper wedge; turn it 3 ways and trace it."], ["Draw 3 lines in different directions; draw 55° on each."], "“Turning does not change the angle.”", [PR(55)])],
    "exit": [dsup(75),
             sup(["Show 110° on the angle tool; hold a paper corner on it."], ["Sketch 110°: wider than a square corner."], "“Bigger than 90° is obtuse.”", [AN(110)])],
}
for sec, lst in SUP.items():
    assert len(lst) == len(L[sec]), (sec, len(lst))
    for p, sp in zip(L[sec], lst):
        p["guide"] = gd(**{**p["guide"].kw, "support": sp})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 8 × 7.", steps=["4 × 7 = 28.", "Double it: 56."], point="8 sevens is 2 lots of 4 sevens.", ell="Frame: “8 × 7 = 56.”",
         tier2="Multiplication chart: row 8, column 7.", watch="Writing 54. Response: “Double 28.”", tools=[{"k": "multchart", "hit": [8, 7]}],
         support=sup(["8 rows of 7 counters, split after 4 rows."], ["Draw an 8 by 7 array."], "“28 and 28 make 56.”", [{"k": "array", "rows": 8, "cols": 7, "showTotal": True}])),
    _gd0(intro="In this box we find the obtuse angle.", steps=["Hold a paper corner on each angle.", "Which one is wider than the corner?", "Circle B."], point="An obtuse angle is bigger than a right angle (90°).",
         ell="Frame: “B is obtuse. It is bigger than 90°.”", tier2="Paper right-angle corner.", watch="Circling C (the right angle). Response: “Is it wider than the corner?”", tools=[AN(120), AN(50), AN(90)],
         support=sup(["Paper corner on each angle: A is smaller, C matches, B is wider."], ["Sort the 3 angles: smaller, same, bigger than 90°."], "“Wider than a square corner is obtuse.”", [AN(120)])),
    _gd0(intro="In this box we find a perimeter.", steps=["A square has 4 equal sides.", "5 + 5 + 5 + 5 = 20.", "20 cm."], point="Perimeter is the distance all the way around: add all 4 sides.",
         ell="Frame: “The perimeter is 20 cm.”", tier2="Draw the square on cm grid paper.", watch="Writing 25 (area) or 10. Response: “Go all the way around.”", tools=[{"k": "grid", "cols": 7, "rows": 7}],
         support=sup(["Make the square with 4 straws of 5 cm; lay them end to end on a ruler."], ["Draw the square on cm grid paper; count around the edge."], "“4 sides of 5 cm make 20 cm.”", [{"k": "grid", "cols": 7, "rows": 7}, {"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 20}])),
    _gd0(intro="In this box we add 456 + 287.", steps=["Ones: 6 + 7 = 13: write 3, exchange 1 ten.", "Tens: 5 + 8 + 1 = 14: write 4, exchange 1 hundred.", "Hundreds: 4 + 2 + 1 = 7. Answer 743."],
         point="10 ones make a ten and 10 tens make a hundred.", ell="Frame: “456 plus 287 is 743.”", tier2="Base 10 blocks.", watch="Writing 633 (lost exchanges). Response: “Where did the 10 go?”",
         tools=[{"k": "column", "op": "+", "a": 456, "b": 287}],
         support=sup(["Base 10: build 456 and 287, join, exchange 10 ones and 10 tens."], ["Bar model: parts 456 and 287."], "“10 of one make 1 of the next.”", [{"k": "pvchart", "digits": 743}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [456, 287], "answer": 743}])),
]

finish(L)


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "column", "op": "x", "a": "8", "b": "7"}],
        [{"k": "angle", "deg": 120}, {"k": "protractor", "deg": 120}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "grid", "cols": 7, "rows": 7}, {"k": "array", "rows": 7, "cols": 7, "showTotal": True}, {"k": "areatiles", "cols": 7, "rows": 7}],
        [{"k": "column", "op": "+", "a": 456, "b": 287}, {"k": "base10", "a": 456, "b": 287, "op": "+"}, {"k": "pvchart", "digits": 743}],
    ],
    "prereq": [
        [{"k": "angle", "deg": 100}, {"k": "protractor", "deg": 100}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "protractor", "deg": 50, "protractor": True}, {"k": "angle", "deg": 50}],
        [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [6]}],
    ],
    "ido": [
        [{"k": "protractor", "deg": 50, "protractor": True}, {"k": "angle", "deg": 50}],
        [{"k": "protractor", "deg": 100, "protractor": True}, {"k": "angle", "deg": 100}],
        [{"k": "ruler", "unit": "cm", "length": 15}, {"k": "protractor", "deg": 70, "protractor": True}, {"k": "angle", "deg": 70}],
    ],
    "wedo": [
        [{"k": "protractor", "deg": 40, "protractor": True}, {"k": "angle", "deg": 40}],
        [{"k": "protractor", "deg": 150, "protractor": True}, {"k": "angle", "deg": 30}],
        [{"k": "protractor", "deg": 120, "protractor": True}, {"k": "angle", "deg": 120}],
        [{"k": "angle", "deg": 130}, {"k": "protractor", "deg": 130}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
    ],
    "youdo": [
        [{"k": "protractor", "deg": 60, "protractor": True}, {"k": "angle", "deg": 60}],
        [{"k": "protractor", "deg": 90, "protractor": True}, {"k": "angle", "deg": 90}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "angle", "deg": 35}, {"k": "protractor", "deg": 35}],
        [{"k": "protractor", "deg": 65, "protractor": True}, {"k": "angle", "deg": 65}],
        [{"k": "protractor", "deg": 145, "protractor": True}, {"k": "angle", "deg": 145}],
        [{"k": "protractor", "deg": 20, "protractor": True}, {"k": "angle", "deg": 20}],
        [{"k": "ruler", "unit": "cm", "length": 15}, {"k": "protractor", "deg": 50, "protractor": True}, {"k": "angle", "deg": 50}],
        [{"k": "protractor", "deg": 55, "protractor": True}, {"k": "angle", "deg": 55}],
    ],
    "exit": [
        [{"k": "protractor", "deg": 75, "protractor": True}, {"k": "angle", "deg": 75}],
        [{"k": "angle", "deg": 110}, {"k": "protractor", "deg": 110}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}),
        ({"k": "angle", "deg": 120}, {"k": "angle", "deg": 120}),
        ({"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 20}, {"k": "grid", "cols": 7, "rows": 7}),
        ([{"k": "base10", "a": 456, "b": 287, "op": "+"}, {"k": "pvchart", "digits": 743}], {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [456, 287], "answer": 743}),
    ],
    "prereq": [
        ({"k": "angle", "deg": 100}, {"k": "angle", "deg": 100}),
        ({"k": "protractor", "deg": 50, "protractor": True}, {"k": "angle", "deg": 50}),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [6]}),
    ],
    "ido": [
        ({"k": "protractor", "deg": 50, "protractor": True}, {"k": "angle", "deg": 50}),
        ({"k": "protractor", "deg": 100, "protractor": True}, {"k": "angle", "deg": 100}),
        ({"k": "protractor", "deg": 70, "protractor": True}, {"k": "angle", "deg": 70}),
    ],
    "wedo": [
        ({"k": "protractor", "deg": 40, "protractor": True}, {"k": "angle", "deg": 40}),
        ({"k": "protractor", "deg": 150, "protractor": True}, {"k": "angle", "deg": 30}),
        ({"k": "protractor", "deg": 120, "protractor": True}, {"k": "angle", "deg": 120}),
        ({"k": "angle", "deg": 65}, {"k": "angle", "deg": 130}),
    ],
    "youdo": [
        ({"k": "protractor", "deg": 60, "protractor": True}, {"k": "angle", "deg": 60}),
        ({"k": "protractor", "deg": 90, "protractor": True}, {"k": "angle", "deg": 90}),
        ({"k": "angle", "deg": 35}, {"k": "angle", "deg": 35}),
        ({"k": "protractor", "deg": 65, "protractor": True}, {"k": "angle", "deg": 65}),
        ({"k": "protractor", "deg": 145, "protractor": True}, {"k": "angle", "deg": 145}),
        ({"k": "protractor", "deg": 160, "protractor": True}, {"k": "angle", "deg": 20}),
        ({"k": "protractor", "deg": 50, "protractor": True}, {"k": "angle", "deg": 50}),
        ({"k": "angle", "deg": 55}, {"k": "protractor", "deg": 55, "protractor": True}),
    ],
    "exit": [
        ({"k": "protractor", "deg": 75, "protractor": True}, {"k": "angle", "deg": 75}),
        ({"k": "angle", "deg": 110}, {"k": "protractor", "deg": 110}),
    ],
})
# ---- end best tools ----
