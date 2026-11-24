"""Grade 2 · Measure and draw accurately.
Sources: WRM Y3 Summer Block 4 (Shape) Step 4 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Measure lines with a ruler in centimeters and millimeters (line the end up
with 0, or count the spaces when it does not start at 0), and draw lines and a rectangle to a given length with a real
ruler. 1 cm = 10 mm. Test formats added (2.MD.A.1): explain why (Tiny starts at 1), multiple choice, compare 2 lengths
(how much longer). Rulers on the sheet are pictures to read; drawing tasks use a real ruler in a large box.
Year build yb52 (24 Nov)."""
from lessons import yes_no
from defs._yb52 import (N, attach, finish_warm, guide, gd, finish, big, fr, wq, Wm, calc, choices, on_ruler, RUL, CMP)

DRAW = '<div class="drawbox"></div>'

WARM4 = [
    calc("10 × 6 =", "60", "Multiply by 10", "fluency"),
    Wm(wq("Count the circles. 1 circle = 2.") + fr("4 circles = {S}"), "8", "1 circle = 2. 4 circles = ___", "Pictograms", "last week"),
    calc("100 − 30 =", "70", "Subtract tens", "last month"),
    Wm(wq("Write the time 15 minutes later.") + fr("2:30 → {S}"), "2:45", "What time is 15 minutes after 2:30?", "Time", "last month"),
]

L = dict(
    id="G2_Measure_and_draw_accurately", warm_h=30, check_h=46,
    tools=["ruler", "grid", "barmodel"],
    grade="Grade 2",
    title="Measure and draw accurately",
    ican="I can measure a line with a ruler. I can draw a line of a given length.",
    ccss="2.MD.A.1, 3.MD.B.4",
    wrm="WRM Year 3 · Summer Block 4 · Step 4",
    prereq=[
        dict(q=wq("How long is the line?", on_ruler(5, n=8, ppc=40, mm=False)) + fr("{S} cm"), a="5 cm", slide="The line starts at 0. How long is it?"),
        dict(q=wq("1 cm is how many mm?") + fr("{S} mm"), a="10", slide="1 cm = ___ mm"),
        dict(q=big("40 + 6 = {B}"), a="46", slide="40 + 6 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("ruler", "a tool to measure length"), ("centimeter (cm)", "a unit of length"), ("millimeter (mm)", "a small unit: 10 mm = 1 cm")],
        svg=on_ruler(7, n=10, ppc=46),
        rule="Line up the end of the line with 0. Read the number at the other end. 1 cm = 10 mm.",
        stem="The line is ___ cm long. It is ___ mm long.",
    ),
    ido=[
        dict(prompt="How long is the line?", wide=True, svg=on_ruler(8, n=12, ppc=48), work=big("{B} cm"), a="8 cm",
             notes="SAY: “The line starts at 0.” Follow the dashed line down from the other end: 8."),
        dict(prompt="How long is the line in millimeters?", wide=True, svg=on_ruler(4.5, n=8, ppc=60), work=big("{B} mm"), a="45 mm",
             notes="4 cm is 40 mm. Count the small marks after 4: 5 more mm. 40 + 5 = 45 mm."),
    ],
    wedo=[
        dict(prompt="Tiny says: “The line is 8 cm long.” Is Tiny right? Explain why.", wide=True, svg=on_ruler(6, n=10, ppc=46, start=2),
             work=yes_no() + fr("The line is {S} cm long."), a="No. The line starts at 2, not 0. It is 6 cm long.",
             notes="Count the spaces from 2 to 8: 6. Or 8 − 2 = 6."),
        dict(prompt="How long is the line in millimeters?", wide=True, svg=on_ruler(6.3, n=9, ppc=56), work=big("{B} mm"), a="63 mm",
             notes="6 cm is 60 mm, and 3 more small marks: 63 mm."),
        dict(prompt="Use your ruler. Draw a line 6 cm long.", wide=True, work=DRAW, a="a 6 cm line",
             notes="Mark a dot. Put 0 on the dot. Mark 6. Join the dots with the ruler held still."),
        dict(prompt="Use your ruler. Draw a line 40 mm long.", wide=True, work=DRAW, a="a 4 cm line (40 mm = 4 cm)",
             notes="40 mm is 4 cm: draw from 0 to 4."),
    ],
    youdo=[
        dict(stars=1, prompt="How long is the line?", wide=True, svg=on_ruler(9, n=12, ppc=46), work=big("{B} cm"), a="9 cm"),
        dict(stars=1, prompt="How long is the line?", svg=on_ruler(3, n=6, ppc=50), work=big("{B} cm"), a="3 cm"),
        dict(stars=1, prompt="Use your ruler. Draw a line 7 cm long.", wide=True, work=DRAW, a="a 7 cm line"),
        dict(stars=2, prompt="How long is the line in millimeters?", wide=True, svg=on_ruler(5.6, n=8, ppc=60), work=big("{B} mm"), a="56 mm"),
        dict(stars=2, prompt="The line does not start at 0. How long is the line?", wide=True, svg=on_ruler(4, n=9, ppc=48, start=3),
             work=big("{B} cm"), a="4 cm (from 3 to 7)"),
        dict(stars=2, prompt="Use your ruler. Draw a line 80 mm long.", wide=True, work=DRAW, a="an 8 cm line (80 mm = 8 cm)"),
        dict(stars=3, prompt="Use your ruler. Draw a rectangle 6 cm long and 3 cm wide.", wide=True, work=DRAW, a="a 6 cm by 3 cm rectangle"),
        dict(stars=3, prompt="Line A is 4 cm long. Line B is 30 mm long. Which line is longer? How much longer?", work=True,
             a="Line A. 4 cm = 40 mm. 40 − 30 = 10 mm longer (1 cm)."),
    ],
    exit=[
        dict(prompt="How long is the line?", svg=on_ruler(7, n=9, ppc=46), work=big("{B} cm"), a="7 cm"),
        dict(prompt="Use your ruler. Draw a line 5 cm long.", work=DRAW, a="a 5 cm line"),
    ],
)
L["student_intro"] = "In this lesson we will measure lines with a ruler. We will draw lines of a given length."
finish_warm(L, WARM4, "Count in 10s; skip count in 2s for box 2; count back in 10s on a number line; use a clock for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 4 · Step 4 · Measure and draw accurately"
L["guide_url"] = "https://drive.google.com/file/d/1fF9EDcP_3hFRVVR-eSnzOYsmqdV4mRN1/view"
L["guide"] = guide(
    one="We measure lines with a ruler by lining one end up with 0 and reading the other end, in cm and in mm (1 cm = 10 mm), and we draw lines and shapes to a given length.",
    dnm="start at 0, not at the end of the ruler or at 1. If a line starts at another number, count the spaces (or subtract). 40 mm = 4 cm.",
    model="A real ruler on the line; a dashed line down from each end to the scale.",
    avoid="Measuring from the edge of the ruler; mixing cm and mm in one answer.",
    strands=["multiply by 10 (fluency)", "pictograms (last week)", "subtract tens (last month)", "time (last month)"],
    checks=["A 5 cm line starting at 0.", "1 cm = 10 mm.", "40 + 6 = 46."],
    gate="if students start counting at 1 or at the edge of the ruler, stop: practise lining up with 0 using a real ruler and strips of paper.",
    vocab=[("ruler", "a tool to measure length"), ("centimeter (cm)", "a unit of length"), ("millimeter (mm)", "a small unit: 10 mm = 1 cm")],
    words=["“Where is 0? Put the end of the line on 0.”", "“Read the number at the other end.”", "“How many cm? So how many mm?”",
           "“Hold the ruler still. Draw along the edge.”"],
    routine="Find 0, line up, read the end, say the length with the unit.",
    route=["Line up with 0 and read cm.", "Read mm: whole cm as tens of mm, then the small marks.", "A line that does not start at 0: count the spaces.",
           "Draw a line: dot, 0 on the dot, mark the length, join.", "Draw a line given in mm: change to cm first.", "Draw a rectangle; compare 2 lengths."],
    ido_watch=["<b>Starts at 1:</b> “Is the end of the line on 0?”", "<b>Writes 4.5 mm for 45 mm:</b> “4 cm is 40 mm, then 5 more.”"],
    talk="Partner A measures a line. Partner B checks with a real ruler and says “The line is ___ cm long.” Swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Where does the line start? Count the spaces.”", "<b>Draws 40 cm for 40 mm:</b> “40 mm is 4 cm.”"],
    stuck="Give a strip of paper the length of the line; lay it on the ruler from 0.",
    indep="Check every student's first ★ problem within 2 minutes. Real rulers and sharp pencils on the tables.",
    skip="Protect: line up with 0, read cm, draw a line in cm. Leave the rectangle and comparing cm and mm until measuring is secure.",
    exits=["7 cm: reads a ruler from 0.", "A 5 cm line: draws with a ruler."],
    show="Show Tiny's line from 2 to 8. “Is it 8 cm? How do you know?” (No: count the spaces, 6 cm.)",
    stems="“The line is ___ cm long.” “It is ___ mm long.” “The line starts at ___, so I count the spaces.”",
    support="Real 15 cm rulers, strips of paper, sharp pencils, a large ruler for the board.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: ruler, centimeter, millimeter.",
                      point="A ruler counts equal units from 0, so the number at the end of the line is its length; each cm holds 10 mm.",
                      ell="Point to 0 and say “start at 0”. Point to the end and say “read the number”. Students repeat with a real ruler.",
                      student="“The line is 7 cm long. It is 70 mm long.” Rehearse: choral, partner, on your own.",
                      tier2="Use a ruler with 0 colored in. Lay a paper strip first.",
                      watch="Students who start at the edge of the ruler. Response: “Where is 0?”")

attach(L, {
    "prereq": [
        N("In this problem we read a ruler.", "The line starts at 0 and ends at 5: 5 cm.", ["Find 0.", "Read the end: 5."], "Frame: “The line is 5 cm long.”",
          "Real ruler.", "Writing 6. Response: “Read the end of the line.”", tools=[RUL(0, 5, mm=False)],
          stuck="Gate: if lining up with 0 is not secure, practise with a real ruler first."),
        N("In this problem we change cm to mm.", "Each cm has 10 small mm marks.", ["Count the small marks in 1 cm.", "10."], "Frame: “1 cm is 10 mm.”",
          "Look at a real ruler.", "Writing 100. Response: “Count the small marks.”", tools=[RUL(0, 1)]),
        N("In this problem we add 40 and 6.", "4 tens and 6 ones: 46.", ["40 and 6.", "46."], "Frame: “40 and 6 is 46.”",
          "Base ten.", "Writing 10. Response: “Tens and ones.”", tools=[{"k": "bundles", "tens": 4, "ones": 6}]),
    ],
    "ido": [
        N("In this problem we measure in cm.", "The end of the line is on 0, so the other end tells the length: 8 cm.", ["Check the start: 0.", "Follow the end down.", "Read 8."],
          "Frame: “The line is 8 cm long.”", "Real ruler on the board.", "Starting at 1. Response: “Where is 0?”",
          say="“Where is 0? Read the other end.”", tools=[RUL(0, 8)]),
        N("In this problem we measure in mm.", "4 cm is 40 mm, then 5 small marks: 45 mm.", ["Whole cm: 4 is 40 mm.", "Count small marks: 5.", "40 + 5 = 45."],
          "Frame: “The line is 45 mm long.”", "Count by 10s along the cm marks.", "Writing 4.5 mm. Response: “4 cm is 40 mm.”", tools=[RUL(0, 4.5)]),
    ],
    "wedo": [
        N("In this problem the line starts at 2.", "From 2 to 8 is 6 spaces: 6 cm, not 8.", ["Find the start: 2.", "Find the end: 8.", "Count the spaces: 6.", "Circle No."],
          "Frame: “No. The line starts at 2. It is 6 cm.”", "Count each cm space with a finger.", "Agreeing with Tiny. Response: “Where does it start?”",
          tools=[RUL(2, 8)]),
        N("In this problem we measure in mm.", "6 cm is 60 mm and 3 more: 63 mm.", ["6 cm: 60 mm.", "3 small marks.", "63 mm."], "Partner checks with a real ruler.",
          "Count in 10s along the cm marks.", "Writing 6.3. Response: “Write mm.”", tools=[RUL(0, 6.3)]),
        N("In this problem we draw a 6 cm line.", "Start at 0 and stop at 6.", ["Mark a dot.", "Put 0 on the dot.", "Mark 6.", "Join with the ruler."],
          "Frame: “My line is 6 cm long.”", "Ruler with 0 colored.", "Starting at the ruler's edge. Response: “Start at 0.”", tools=[RUL(0, 6)]),
        N("In this problem we draw 40 mm.", "40 mm = 4 cm: draw from 0 to 4.", ["40 mm is 4 cm.", "Draw from 0 to 4."], "Frame: “40 mm is 4 cm.”",
          "Count 10 mm in each cm.", "Drawing 40 cm. Response: “mm is the small unit.”", tools=[{"k": "convert", "pair": "cm-mm"}, RUL(0, 4)]),
    ],
    "youdo": [
        N("In this problem we measure a line.", "Starts at 0, ends at 9: 9 cm.", ["Check 0.", "Read 9."], "Frame: “The line is 9 cm long.”",
          "Real ruler.", "Writing 10. Response: “Read the end.”", tell="“Start at 0.”", tools=[RUL(0, 9)]),
        N("In this problem we measure a short line.", "0 to 3: 3 cm.", ["Check 0.", "Read 3."], "Frame: “The line is 3 cm long.”",
          "Real ruler.", "Writing 4. Response: “Read the end.”", tell="“Read the number at the end.”", tools=[RUL(0, 3)]),
        N("In this problem we draw a 7 cm line.", "0 to 7.", ["Dot.", "0 on the dot.", "Mark 7.", "Join."], "Frame: “My line is 7 cm.”",
          "Ruler with 0 colored.", "Wobbly line. Response: “Hold the ruler still.”", tell="“Hold the ruler still.”", tools=[RUL(0, 7)]),
        N("In this problem we measure in mm.", "★★ 5 cm is 50 mm and 6 more: 56 mm.", ["5 cm: 50 mm.", "6 small marks.", "56 mm."], "Frame: “The line is 56 mm.”",
          "Count in 10s.", "Writing 5.6. Response: “Write mm.”", tell="“1 cm = 10 mm.”", tools=[RUL(0, 5.6)]),
        N("In this problem the line starts at 3.", "★★ 3 to 7 is 4 spaces: 4 cm.", ["Start: 3.", "End: 7.", "7 − 3 = 4."], "Frame: “The line is 4 cm long.”",
          "Count spaces with a finger.", "Writing 7. Response: “Where does it start?”", tell="“Count the spaces.”", tools=[RUL(3, 7)]),
        N("In this problem we draw 80 mm.", "★★ 80 mm = 8 cm.", ["Change: 80 mm is 8 cm.", "Draw 0 to 8."], "Frame: “80 mm is 8 cm.”",
          "Count 10s of mm.", "Drawing 80 cm. Response: “mm is small.”", tell="“Change mm to cm first.”", tools=[{"k": "convert", "pair": "cm-mm"}, RUL(0, 8)]),
        N("In this problem we draw a rectangle.", "★★★ 2 long sides of 6 cm, 2 short sides of 3 cm, square corners.", ["Draw 6 cm.", "Draw 3 cm up from each end.", "Join the top."],
          "Frame: “My rectangle is 6 cm long and 3 cm wide.”", "Draw on cm grid paper first.", "Sides not straight. Response: “Use the ruler for every side.”",
          tell="“Measure every side.”", reveals="Draws a shape to size. Skip if overloaded.", tools=[{"k": "grid", "cols": 8, "rows": 5}]),
        N("In this problem we compare cm and mm.", "★★★ 4 cm = 40 mm; 40 − 30 = 10 mm: A is longer by 10 mm.", ["Change A: 4 cm = 40 mm.", "Compare: 40 and 30.", "40 − 30 = 10 mm."],
          "Frame: “Line A is longer by 10 mm.”", "Draw both lines with a ruler.", "Saying B (30 > 4). Response: “Same unit first.”",
          tell="“Use the same unit.”", reveals="Compares lengths in 2 units. Skip if overloaded.", tools=[CMP(40, 30, "A (mm)", "B (mm)")]),
    ],
    "exit": [
        N("In this problem we measure a line.", "0 to 7: 7 cm.", ["Read the end."], "Read aloud.", "Read aloud; no prompting.",
          "Writing 8. Note it.", reveals="Reads a ruler from 0.", tools=[RUL(0, 7)]),
        N("In this problem we draw a 5 cm line.", "0 to 5.", ["Draw it."], "Read aloud.", "Read aloud.", "Starting at 1. Note it.",
          reveals="Draws to a given length.", tools=[RUL(0, 5)]),
    ],
})
finish(L)
