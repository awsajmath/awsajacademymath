"""G2 · Subtract lengths.
Sources: WRM Y3 Spring Block 2 (Length and perimeter) Step 9 teaching slides, worksheet and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn (defs/_yb34.py, defs/_yb16.py): objects on a ruler that do not start at 0
(end − start), comparison bars (the dashed gap is the difference), the column method with an exchange, and a running
track for the test's unknown-change problem (start 17, stop 54: how far?). Same unit first, then subtract.
Built by year batch yb34 in the new design (warm4, intros, tools, calc cells, test formats, work areas)."""
from defs._yb34 import (lines, yes_no, Wm, wcalc, big, fr, frs, choices, mc, tf_rows, colc, diff_bars, field_line,
                        note, attach, guide, gd, finish_warm, COL, BAR_CMP, BAR_PW, CONV, RULER, NL)
from defs._yb16 import on_ruler

L = dict(
    id="G2_Subtract_lengths", warm_h=30, check_h=46,
    tools=["ruler", "barmodel", "column", "convert", "numberline"],
    grade="Grade 2",
    title="Subtract lengths",
    ican="I can subtract lengths. I find the difference between 2 lengths.",
    ccss="2.MD.B.5",
    wrm="WRM Year 3 · Spring Block 2 · Step 9",
    prereq=[
        dict(q=f'How many mm make 3 cm?{fr("{B} mm")}', a="30 mm", slide="How many mm make 3 cm?"),
        dict(q=f'Find the difference between 2 and 6.{fr("{B}")}', a="4", slide="Find the difference between 2 and 6."),
        dict(q=big("72 − 45 ="), a="27", slide="72 − 45 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("difference", "how much longer or shorter: subtract"), ("convert", "change to another unit: 10 mm = 1 cm"),
               ("shorter", "less long")],
        svg=diff_bars(74, "74 cm", 38, "38 cm", "?"),
        rule="Check the units. Convert first. Subtract to find the difference.",
        stem="The difference between the lengths is ___.",
    ),
    ido=[
        dict(wide=True, prompt="The ribbon does not start at 0. Find its length.", svg=on_ruler(3, n=7, kind="ribbon", start=2, mm=False),
             work=frs("Start: {B} cm", "End: {B} cm", "5 − 2 = {B} cm"), a="2 cm, 5 cm. 3 cm.",
             notes="ASK: “Where does it start? Where does it end?” 2 and 5. “It is not 5 cm. 5 − 2 = 3 cm.”"),
        dict(wide=True, prompt="A red car is 4 m 50 cm long. A blue car is 145 cm long. Find the difference.",
             svg=colc("450", "145", "−", ans="305", exch={1: "4"}, gets={2}, n=3),
             work=frs("4 m 50 cm = {B} cm", "450 cm − 145 cm = {B} cm"), a="450 cm. 305 cm = 3 m and 5 cm.",
             notes="SAY: “Same unit first: 4 m 50 cm is 450 cm.” Ones: 0 − 5? Exchange 1 ten. 10 − 5 = 5. Tens: 4 − 4 = 0. Hundreds: 4 − 1 = 3. 305 cm."),
        dict(prompt="Subtract. Convert first.", work=frs("10 mm = {B} cm", "3 cm − 10 mm = {B} cm"), a="1 cm. 2 cm.",
             notes="ASK: “Are the units the same?” No. 10 mm is 1 cm. 3 − 1 = 2 cm."),
    ],
    wedo=[
        dict(prompt="A rope is 74 cm. A string is 38 cm. How much longer is the rope?", svg=diff_bars(74, "74 cm", 38, "38 cm", "?"),
             work=fr("74 cm − 38 cm = {B} cm"), a="36 cm",
             notes="ASK: “How much longer: add or subtract?” Subtract. The dashed gap is the difference. 74 − 38: exchange. 36 cm."),
        dict(wide=True, prompt="Ali starts on the 17 m line. He runs to the 54 m line. How far does he run?", svg=field_line(0, 60, 17, 54),
             work=fr("17 m + {B} m = 54 m"), a="37 m (54 − 17 = 37)",
             notes="SAY: “Start 17. Stop 54. How far is the gap?” Count on: 17 to 20 is 3, 20 to 50 is 30, 50 to 54 is 4. 37 m. Or 54 − 17 = 37."),
        dict(prompt="Subtract in columns. The lengths are in cm.", svg=colc("82", "36", "−", n=3), work=fr("82 cm − 36 cm = {B} cm"), a="46 cm",
             notes="Partners: A says “enough or not enough?”, B writes. 2 − 6? Exchange: 12 − 6 = 6. 7 − 3 = 4. 46 cm."),
        dict(prompt="Circle True or False for each one.", work=tf_rows("6 cm − 20 mm = 4 mm", "1 m − 30 cm = 70 cm"),
             a="False (20 mm = 2 cm, so 4 cm). True (100 − 30 = 70).",
             notes="ASK: “Same units?” Row 1: convert 20 mm to 2 cm: 4 cm, not 4 mm. False. Row 2: 1 m = 100 cm. 100 − 30 = 70. True."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="The pencil does not start at 0. Find its length.", svg=on_ruler(4, n=8, kind="pencil", start=3, mm=False),
             work=fr("{B} − {B} = {B} cm"), a="7 − 3 = 4 cm"),
        dict(stars=1, prompt="Subtract.", work=big("65 cm − 23 cm ="), a="42 cm", calc=True),
        dict(stars=1, prompt="Complete the column subtraction. The lengths are in cm.", svg=colc("94", "57", "−", n=3), work="", a="37 cm"),
        dict(stars=2, prompt="A rope is 2 m long. Sam cuts off 65 cm. Then he cuts off 40 cm. How much rope is left?", work=True,
             a="2 m = 200 cm. 200 − 65 = 135 cm. 135 − 40 = 95 cm."),
        dict(stars=2, prompt="Subtract. Convert first.", work=frs("30 mm = {B} cm", "8 cm − 30 mm = {B} cm"), a="3 cm. 5 cm."),
        dict(stars=2, prompt="A ribbon is 1 m long. 25 cm is cut off. How long is it now? Circle it.", work=mc(["75 cm", "125 cm", "85 cm", "75 m"]),
             a="a) 75 cm (100 − 25 = 75)"),
        dict(stars=3, prompt="Omar says the crayon is 7 cm long. Is Omar right? Explain.", svg=on_ruler(5, n=9, kind="crayon", start=2, mm=False),
             work=yes_no() + fr("The crayon is {B} cm.") + lines(1), a="No. It starts at 2, not 0. 7 − 2 = 5 cm."),
        dict(stars=3, prompt="Measure the length and the width of your book in cm. Find the difference.",
             work=frs("Length: {B} cm", "Width: {B} cm", "Difference: {B} cm"), a="Answers vary: length − width (for example 28 − 21 = 7 cm)."),
    ],
    exit=[
        dict(wide=True, prompt="A desk is 3 m 60 cm long. A table is 125 cm long. Find the difference.",
             work=frs("3 m 60 cm = {B} cm", "{B} cm − 125 cm = {B} cm"), a="360 cm. 360 − 125 = 235 cm (2 m and 35 cm)."),
        dict(wide=True, prompt="Subtract. Convert first.", work=fr("5 cm − 20 mm = {B} cm"), a="3 cm (20 mm = 2 cm)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 9 · Subtract lengths"
L["guide_url"] = "https://drive.google.com/file/d/1sIG-6BbEkCgyznJ30Uxj5AhhmZXNhuu4/view"
L["guide"] = guide(
    one="To subtract or compare lengths, put them in the same unit first, then subtract: “The difference between the lengths is ___.”",
    dnm="an object that does not start at 0 is end − start; convert before subtracting (3 cm − 10 mm = 2 cm).",
    model="Comparison bars (the dashed gap is the difference) beside the column method with an exchange; a ruler for end − start.",
    avoid="Reading only the end number on a ruler. Subtracting mixed units directly. “Borrow”: say “exchange”.",
    strands=[], checks=["3 cm = 30 mm.", "The difference between 2 and 6 is 4.", "72 − 45 = 27 (an exchange)."],
    gate="if mm, cm and m are not secure, stay here with a ruler and a meter stick. Every length must be in one unit.",
    vocab=[("difference", "how much longer or shorter"), ("convert", "change to another unit"), ("shorter", "less long")],
    words=["“Does it start at 0? If not, find the difference.”", "“Which unit does the answer need? Convert first.”",
           "“How much longer? We subtract.”", "“Not enough ones: exchange 1 ten for 10 ones.”"],
    routine="Read it → which unit? → convert → draw the bars → subtract → say the difference with its unit.",
    route=["A ribbon from 2 to 5 on a ruler: 5 − 2 = 3 cm.", "Cars: 4 m 50 cm = 450 cm; 450 − 145 = 305 cm.", "Mixed units: 3 cm − 10 mm = 2 cm."],
    ido_watch=["<b>Reads the end (5 cm):</b> “Where does it start? 2 to 5: subtract.”", "<b>3 cm − 10 mm = 2 (no unit or mm):</b> “10 mm = 1 cm, so 2 cm.”"],
    talk="A finds the start and the stop. B subtracts and says the stem. Swap.",
    wedo_watch=["<b>Adds for “how far” (17 + 54):</b> “Start to stop is the gap. Count on from 17.”", "<b>Forgets the exchange:</b> “Enough ones? No: exchange.”"],
    stuck="Draw the 2 bars. Count on along a number line from the shorter length to the longer one.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers on every table. Grid areas: write each step.",
    skip="Protect: convert, subtract the same unit, say the difference. Leave ★★★ 8 (measure your book) for a fast finisher or homework.",
    exits=["3 m 60 cm − 125 cm = 235 cm: converts, then subtracts with the column method.", "5 cm − 20 mm = 3 cm: converts before subtracting."],
    show="Show a van on a ruler from 2 to 5. “Is it 5 cm? Why not? What is it really?”",
    stems="“It does not start at 0, so I subtract.” “3 cm is the same as 30 mm.” “The difference between the lengths is ___.” “305 cm is 3 m and 5 cm.”",
    support="Rulers, a meter stick, a number line to count on, base 10 for the column method.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: difference, convert and shorter.",
                      point="The difference is the gap between 2 lengths. The bars show it: the long bar minus the short bar.",
                      ell="Gesture: 2 hands at 2 heights, then point to the gap: “difference”. Frame: “The difference between the lengths is ___.”",
                      student="“The difference between the lengths is ___.” Choral, partner, alone.",
                      tier2="Lay 2 strips side by side, ends lined up. Measure the part that sticks out.")
finish_warm(L, [
    wcalc("16 − 8 =", "8", "Subtract", "fluency"),
    Wm(f'How many m is 300 cm?{fr("{B} m")}', "3 m", "300 cm = ___ m", "Length", "last week"),
    wcalc("83 − 30 =", "53", "Subtract 10s", "last term"),
    Wm(big("45 cm + 30 cm = {B} cm"), "75 cm", "45 cm + 30 cm = ___ cm", "Add lengths", "last week"),
], "A double ten frame for box 1; a meter stick for box 2; base 10 for boxes 3 and 4.")

N = note
attach(L, {
    "prereq": [
        N("In this problem we say how many mm make 3 cm.", "1 cm is 10 mm, so 3 cm is 30 mm.", "Frame: “3 cm = 30 mm.”",
          "Count 10, 20, 30 along a ruler, one jump per cm.", "Writing 3 or 300. Response: “Each cm has 10 mm. 3 lots of 10.”", tools=[CONV("cm-mm", [1, 2, 3])]),
        N("In this problem we find a difference.", "The difference is the gap: count on from 2 to 6, or 6 − 2 = 4.", "Frame: “The difference is ___.”",
          "Number line 0 to 10: count the jumps from 2 to 6.", "Writing 8 (added). Response: “Difference means the gap. Count on.”", tools=[NL(0, 10, marks=[2, 6])]),
        N("In this problem we subtract with an exchange.", "2 − 5? Exchange 1 ten for 10 ones: 12 − 5 = 7. 6 − 4 = 2. 27.", "Frame: “Not enough ones, so I exchange.”",
          "Base 10: build 72, swap a ten for 10 ones.", "Writing 33 (5 − 2). Response: “Top minus bottom. 2 − 5: exchange.”",
          stuck="Gate: if the exchange is not secure, reteach with base 10 first.", tools=[COL("-", 72, 45)]),
    ],
    "ido": [
        N("In this problem we find a length that does not start at 0.", "Length = end − start: 5 − 2 = 3 cm.", "Point to the start, then the end: “from 2 to 5”.",
          "Count the cm spaces from 2 to 5 with a finger.", "Saying 5 cm. Response: “Where does it start? Not at 0.”",
          steps="1. Find the start: 2. 2. Find the end: 5. 3. Subtract: 5 − 2 = 3. 4. Write cm.", student="“It does not start at 0, so I subtract.”",
          tools=[RULER(2, 5, 10, "ribbon")]),
        N("In this problem we find the difference between 2 cars.", "Same unit first: 450 cm − 145 cm = 305 cm = 3 m and 5 cm.", "Frame: “4 m 50 cm is 450 cm.”",
          "Base 10 on a place value chart beside the column.", "Writing 315 (5 − 0). Response: “Top minus bottom: 0 − 5. Exchange.”",
          steps="1. Convert: 450 cm. 2. Line up the columns. 3. Ones: exchange, 10 − 5 = 5. 4. Tens: 4 − 4 = 0. 5. Hundreds: 3. 6. 305 cm.",
          tools=[COL("-", 450, 145), BAR_CMP("red car", 450, "blue car", 145, "?", "cm")]),
        N("In this problem we subtract cm and mm.", "10 mm = 1 cm, so 3 cm − 1 cm = 2 cm.", "Frame: “10 mm is the same as 1 cm.”",
          "Ruler: show 10 mm ends at the 1 cm mark.", "Writing 3 − 10 = ? or 7. Response: “Convert first. Same unit.”",
          steps="1. Units: cm and mm. 2. Convert: 10 mm = 1 cm. 3. Subtract: 3 − 1 = 2. 4. Write cm.", tools=[CONV("cm-mm", [1, 2, 3])]),
    ],
    "wedo": [
        N("In this problem we find how much longer the rope is.", "How much longer means subtract: 74 − 38 = 36 cm.", "Frame: “The rope is ___ cm longer.”",
          "Bars: cover the part that matches. Count what is left.", "Adding (112 cm). Response: “Longer: the gap. Subtract.”",
          tools=[BAR_CMP("rope", 74, "string", 38, "?", "cm"), COL("-", 74, 38)]),
        N("In this problem we find how far Ali runs.", "Start 17, stop 54: the gap is 54 − 17 = 37 m.", "Frame: “Ali starts at ___. He stops at ___. He runs ___ m.”",
          "Number line: jump 3 to 20, 30 to 50, 4 to 54. Add the jumps.", "Adding 17 + 54 = 71. Response: “How far is from start to stop. Find the gap.”",
          tools=[NL(10, 60, 1, marks=[17, 54], labels=[10, 17, 20, 30, 40, 50, 54, 60])]),
        N("In this problem we subtract 2 lengths in columns.", "Line up ones and tens. 2 − 6: exchange. 12 − 6 = 6. 7 − 3 = 4. 46 cm.", "Frame: “Not enough ones, so I exchange.”",
          "Base 10 beside the columns.", "Writing 54 (6 − 2). Response: “Always top minus bottom.”", tools=[COL("-", 82, 36)]),
        N("In this problem we check if each sentence is true.", "Row 1 is false: 4 cm, not 4 mm. Row 2 is true: 100 − 30 = 70.", "Teach: True = right. False = not right.",
          "Convert on a card first: 20 mm = 2 cm, 1 m = 100 cm.", "Calling row 1 true. Response: “Is the unit right? Convert first.”", tools=[CONV("m-cm", [1])]),
    ],
    "youdo": [
        N("In this problem we find the length of a pencil not at 0.", "End − start: 7 − 3 = 4 cm.", "Frame: “It starts at ___. It ends at ___.”",
          "Count the cm spaces from 3 to 7.", "Writing 7. Response: “Where does it start?”",
          steps="1. Find the start: 3. 2. Find the end: 7. 3. 7 − 3 = 4. 4. Write cm.", tell="“Look at both ends of the pencil.”", tools=[RULER(3, 7, 10, "pencil")]),
        N("In this problem we subtract 2 lengths in cm.", "Same unit: 65 − 23 = 42 cm.", "Read it aloud. Point to cm.", "Base 10: build 65, take 23 away.",
          "Leaving out cm. Response: “42 what? Write the unit.”", steps="1. Check: both cm. 2. Ones: 5 − 3. 3. Tens: 6 − 2. 4. Write cm.",
          tell="“Check the units. Write cm in your answer.”", tools=[COL("-", 65, 23)]),
        N("In this problem we complete a column subtraction.", "4 − 7: exchange. 14 − 7 = 7. 8 − 5 = 3. 37 cm.", "Frame: “Not enough ones, so I exchange.”",
          "Base 10 on a place value chart.", "Writing 43 (7 − 4). Response: “Top minus bottom: exchange.”",
          steps="1. Ones: 4 − 7? Exchange. 2. 14 − 7 = 7. 3. Tens: 8 − 5 = 3. 4. 37 cm.", tell="“Look out: is the top digit big enough?”", tools=[COL("-", 94, 57)]),
        N("In this problem we cut a rope 2 times.", "2 m = 200 cm. 200 − 65 = 135. 135 − 40 = 95 cm.", "Frame: “First ___. Then ___.”",
          "Draw a bar on the grid. Cross off each cut.", "Doing only one cut (135). Response: “Sam cuts 2 times.”",
          steps="1. Convert: 2 m = 200 cm. 2. Subtract the first cut: 135 cm. 3. Subtract the second cut: 95 cm.", tell="“Use the grid. 2 cuts: 2 steps.”",
          tools=[BAR_PW(200, [65, 40, "?"], "cm"), CONV("m-cm", [1, 2])]),
        N("In this problem we convert, then subtract.", "30 mm = 3 cm. 8 − 3 = 5 cm.", "Frame: “30 mm is the same as 3 cm.”",
          "Ruler: 30 mm ends at 3 cm.", "Writing 22 (30 − 8). Response: “Convert first.”",
          steps="1. Convert: 30 mm = 3 cm. 2. Subtract: 8 − 3 = 5. 3. Write cm.", tell="“mm and cm: make them the same.”", tools=[CONV("cm-mm", [1, 2, 3])]),
        N("In this problem we choose how long the ribbon is now.", "1 m = 100 cm. 100 − 25 = 75 cm: a).", "Read the 4 choices aloud.",
          "Meter stick: cover 25 cm, read what is left.", "Circling 125 cm (added). Response: “Cut off makes it shorter. Subtract.”",
          steps="1. 1 m = 100 cm. 2. 100 − 25 = 75. 3. Circle a.", tell="“Cut off means take away. Check the unit in each choice.”", tools=[CONV("m-cm", [1])]),
        N("In this problem we check Omar's answer and explain.", "The crayon starts at 2. 7 − 2 = 5 cm, not 7 cm.", "Frame: “Omar is not right because ___.”",
          "Count the cm spaces under the crayon.", "Agreeing with Omar. Response: “Where does the crayon start?”",
          steps="1. Find the start: 2. 2. Find the end: 7. 3. 7 − 2 = 5. 4. Explain with the frame.", tell="“Check where it starts before you agree.”",
          reveals="Reads a length that does not start at 0.", tools=[RULER(2, 7, 10, "crayon")]),
        N("In this problem we measure 2 lengths and find the difference.", "Measure each side from 0. Difference = length − width.",
          "Frame: “The length is ___ cm. The width is ___ cm.”", "Show where 0 goes. Measure one side together first.",
          "Not starting at 0. Response: “Line up 0 with the end of the book.”",
          steps="1. Line up 0. 2. Measure the length. 3. Measure the width. 4. Subtract: length − width.", tell="“Start at 0 every time.”",
          tools=[RULER(0, 28, 30, "stick")]),
    ],
    "exit": [
        N("In this problem we convert, then subtract.", "3 m 60 cm = 360 cm. 360 − 125 = 235 cm.", "Read it aloud.", "Allow base 10 and a meter stick.",
          "Writing 360 − 125 wrongly lined up. Note it; reteach the column method.", reveals="Converts and subtracts with an exchange."),
        N("In this problem we convert, then subtract.", "20 mm = 2 cm. 5 − 2 = 3 cm.", "Read it aloud. Point to mm.", "Allow a ruler.",
          "Writing 15 or 3 mm. Note it; reteach converting first.", reveals="Converts before subtracting."),
    ],
})

L["student_intro"] = "In this lesson we will subtract lengths. We find the difference between 2 lengths."


# ---- 27 Nov (new design): Visual / concrete support card on every problem; warm-up wording and tools (pre-loaded)
from defs._yb34s import S, add_support, warm_guides, BUN

add_support(L, {
    "prereq": [
        S(["Look at 1 cm on a ruler: 10 small marks.", "Count 3 cm in 10s: 10, 20, 30 mm."], ["Draw 3 cm on a ruler line.", "Write 10 mm under each cm."],
          "“Each cm is 10 mm.”", [CONV("cm-mm", [1, 2, 3])]),
        S(["Make a tower of 6 cubes and a tower of 2 cubes.", "Stand them side by side. Count the extra cubes: 4."], ["Draw 2 and 6 on a number line.", "Count the jumps from 2 to 6: 4."],
          "“The difference is the gap between them.”", [NL(0, 10, marks=[2, 6]), BAR_CMP("6", 6, "2", 2, "?")]),
        S(["Build 72 with base 10.", "Not enough ones: swap 1 ten for 10 ones.", "Take away 45: 27 is left."], ["Draw 7 sticks and 2 dots.", "Break a stick into 10 dots. Cross out 4 sticks and 5 dots."],
          "“Not enough ones? Exchange 1 ten.”", [BUN(72), COL("-", 72, 45)]),
    ],
    "ido": [
        S(["Put a ribbon on a ruler from 2 to 5.", "Slide it back to 0: it ends at 3."], ["Draw the ruler. Count the cm from 2 to 5: 3 jumps."],
          "“Count the gaps from start to end.”", [RULER(2, 5, 10, "ribbon")]),
        S(["Lay 4 meter sticks and 50 cm of string for the red car.", "Lay 145 cm of string for the blue car next to it.", "Measure the extra: 305 cm."], ["Draw a long bar of 450 and a short bar of 145.", "The gap is the difference."],
          "“Same unit first: 450 cm.”", [BAR_CMP("red car", 450, "blue car", 145, "?", "cm"), CONV("m-cm", [1, 4])]),
        S(["Put a 3 cm strip on a ruler.", "Cut off 10 mm (1 cm): 2 cm is left."], ["Draw 3 cm. Cross out 1 cm at the end.", "Write 10 mm = 1 cm."],
          "“Convert first, then subtract.”", [CONV("cm-mm", [1, 2, 3]), RULER(0, 3, 5, mm=True)]),
    ],
    "wedo": [
        S(["Lay a 74 cm rope and a 38 cm string side by side.", "Measure the part of the rope that sticks out: 36 cm."], ["Draw the 2 bars, lined up on the left.", "Write ? in the gap. 74 − 38."],
          "“How much longer? Find the gap.”", [BAR_CMP("rope", 74, "string", 38, "?", "cm"), BUN(74)]),
        S(["Put a mark at 17 and 54 on a tape on the floor.", "Walk 3 steps to 20, then 30 to 50, then 4 to 54."], ["Draw a number line. Jump 17 to 20, 20 to 50, 50 to 54.", "Add the jumps: 3 + 30 + 4 = 37."],
          "“Count on from 17 to 54.”", [NL(10, 60, 1, marks=[17, 54], labels=[10, 17, 20, 30, 40, 50, 54, 60])]),
        S(["Build 82 with base 10.", "Swap 1 ten for 10 ones: 12 ones.", "Take away 36: 46 is left."], ["Draw the place value chart.", "Break a ten. Cross out 3 tens and 6 ones."],
          "“2 − 6? Not enough. Exchange 1 ten.”", [COL("-", 82, 36), BUN(82)]),
        S(["Row 1: put a 6 cm strip on a ruler. Cut off 2 cm (20 mm): 4 cm.", "Row 2: cut 30 cm off a meter stick length of string: 70 cm."], ["Draw each row as a bar.", "Write each length in the same unit first."],
          "“Same unit? Then check the answer and its unit.”", [CONV("cm-mm", [1, 2]), CONV("m-cm", [1])]),
    ],
    "youdo": [
        S(["Put a pencil on a ruler from 3 to 7.", "Slide it back to 0: it ends at 4."], ["Draw the ruler. Count the jumps from 3 to 7: 4."],
          "“Start at 3, not 0. Count the gaps.”", [RULER(3, 7, 10, "pencil")]),
        S(["Build 65 with base 10.", "Take away 2 tens and 3 ones: 42."], ["Draw 6 sticks and 5 dots.", "Cross out 2 sticks and 3 dots."],
          "“Take away the ones, then the tens.”", [BUN(65), COL("-", 65, 23)]),
        S(["Build 94 with base 10.", "Swap 1 ten for 10 ones: 14 ones.", "Take away 57: 37 is left."], ["Draw the place value chart.", "Break a ten. Cross out 5 tens and 7 ones."],
          "“Not enough ones? Exchange 1 ten.”", [COL("-", 94, 57), BUN(94)]),
        S(["Lay 2 meter sticks of string: 200 cm.", "Cut off 65 cm. Then cut off 40 cm.", "Measure what is left: 95 cm."], ["Draw a bar of 200 cm.", "Cross out 65, then 40. The rest is ?"],
          "“2 m is 200 cm. Subtract one piece at a time.”", [BAR_PW(200, [65, 40, "?"], "cm"), CONV("m-cm", [1, 2])]),
        S(["Put an 8 cm strip on a ruler.", "30 mm is 3 cm. Cut off 3 cm: 5 cm."], ["Draw 8 cm. Cross out 3 cm.", "Write 30 mm = 3 cm."],
          "“30 mm is 3 cm. Then subtract.”", [CONV("cm-mm", [1, 2, 3]), RULER(0, 8, 10, mm=True)]),
        S(["Hold a 1 m string. Cut off 25 cm.", "Measure the rest: 75 cm."], ["Draw a bar of 100 cm.", "Cross out 25 cm. 75 cm is left."],
          "“1 m is 100 cm. 100 − 25 = 75.”", [BAR_PW(100, [25, "?"], "cm"), CONV("m-cm", [1])]),
        S(["Put a crayon on a ruler from 2 to 7.", "Slide it back to 0: it ends at 5."], ["Draw the ruler. Count the jumps from 2 to 7: 5."],
          "“The crayon starts at 2. 7 − 2 = 5.”", [RULER(2, 7, 10, "crayon")]),
        S(["Measure the book: line up 0 with the edge.", "Write the length and the width.", "Find the gap between them."], ["Draw 2 bars for the length and the width.", "The gap is the difference."],
          "“Subtract the shorter from the longer.”", [RULER(0, 28, 30, "stick"), BAR_CMP("length", 28, "width", 21, "?", "cm")]),
    ],
    "exit": [
        S(["3 meter sticks and 60 cm: 360 cm.", "Lay 125 cm next to it. Measure the extra: 235 cm."], ["Draw bars of 360 and 125.", "The gap is the difference."],
          "“Same unit first: 360 cm.”", [BAR_CMP("desk", 360, "table", 125, "?", "cm"), CONV("m-cm", [1, 3])]),
        S(["Put a 5 cm strip on a ruler.", "Cut off 20 mm (2 cm): 3 cm."], ["Draw 5 cm. Cross out 2 cm."],
          "“20 mm is 2 cm.”", [CONV("cm-mm", [1, 2]), RULER(0, 5, 6, mm=True)]),
    ],
})

warm_guides(L, [
    dict(intro="In this box we subtract 8 from 16.", steps=["Think: double 8 is 16.", "So 16 − 8 = 8.", "Write 8."],
         point="16 − 8 = 8, because 8 + 8 = 16.", ell="Frame: “16 take away 8 is 8.”", tier2="Fill 2 ten frames to 16. Take away 8.",
         watch="Writing 24 (added). Response: “Minus means take away.”", tools=[{"k": "tenframe", "count": 16, "frames": 2}],
         support=S(["Make 16 with counters in 2 ten frames.", "Take away 8 counters. Count what is left: 8."], ["Draw 16 dots. Cross out 8."],
                   "“8 + 8 = 16, so 16 − 8 = 8.”", [{"k": "tenframe", "count": 16, "frames": 2}])),
    dict(intro="In this box we change cm to m.", steps=["100 cm is 1 m.", "300 cm is 3 lots of 100 cm.", "Write 3 m."],
         point="Every 100 cm is 1 m, so 300 cm = 3 m.", ell="Frame: “300 cm = 3 m.”", tier2="Lay 3 meter sticks end to end.",
         watch="Writing 30 m. Response: “How many 100s in 300?”", tools=[CONV("m-cm", [1, 2, 3])],
         support=S(["Lay 3 meter sticks end to end.", "Count in 100s: 100, 200, 300 cm."], ["Draw 3 long bars. Write 100 cm in each."],
                   "“Each meter is 100 cm.”", [CONV("m-cm", [1, 2, 3])])),
    dict(intro="In this box we take away 3 tens.", steps=["83 is 8 tens and 3 ones.", "Take away 3 tens: 5 tens.", "The ones stay 3: 53."],
         point="Subtracting tens changes only the tens digit.", ell="Frame: “8 tens take away 3 tens is 5 tens.”", tier2="Build 83 with base 10. Take away 3 rods.",
         watch="Writing 80 (took 3 ones). Response: “30 is 3 tens. Take 3 rods.”", tools=[BUN(83), {"k": "hundred", "shade": [83, 73, 63, 53]}],
         support=S(["Build 83 with rods and cubes.", "Take away 3 rods. Count: 53."], ["Find 83 on a hundred square.", "Jump up 3 rows: 53."],
                   "“Only the tens change.”", [BUN(53), {"k": "hundred", "shade": [83, 73, 63, 53]}])),
    dict(intro="In this box we add 2 lengths.", steps=["Same unit: cm.", "Add 3 tens to 45.", "Write 75 cm."],
         point="Both are cm, so we add: 45 + 30 = 75 cm.", ell="Frame: “45 cm + 30 cm = 75 cm.”", tier2="Build 45 with base 10. Add 3 rods.",
         watch="Leaving out the unit. Response: “75 what? Write cm.”", tools=[BAR_PW("?", [45, 30], "cm"), BUN(75)],
         support=S(["Lay a 45 cm strip and a 30 cm strip end to end.", "Measure the whole: 75 cm."], ["Draw 2 bars end to end.", "Write ? over the whole."],
                   "“Same unit. Add.”", [BAR_PW("?", [45, 30], "cm")])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The bar model of the lengths first, then the ruler, then the column method.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 16, "frames": 2}, {"k": "partwhole", "whole": 16, "parts": [8, "?"], "answer": 8}, {"k": "rekenrek", "beads": 20, "show": 16}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200], [3, 300]]}],
        [{"k": "bundles", "tens": 8, "ones": 3}, {"k": "hundred", "shade": [83, 73, 63, 53]}, {"k": "base10", "a": 83, "b": 30, "op": "-"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [45, 30], "unit": "cm"}, {"k": "bundles", "tens": 7, "ones": 5}, {"k": "partwhole", "whole": "?", "parts": [45, 30]}],
    ],
    "prereq": [
        [{"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 30, "step": 10, "label": "mm"}, "pairs": [[1, 10], [2, 20], [3, 30]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "6", "value": 6}, {"label": "2", "value": 2}], "diff": "?"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "marks": [2, 6]}, {"k": "barbuilder", "story": "Find the difference between 2 and 6.", "target": {"mode": "compare", "bars": [{"label": "6", "value": 6}, {"label": "2", "value": 2}], "diff": "?"}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 72, "parts": [45, "?"], "answer": 27}, {"k": "column", "op": "-", "a": 72, "b": 45, "mode": "steps"}, {"k": "numberline", "from": 20, "to": 80, "step": 10, "labels": [20, 27, 32, 72, 80], "jumps": [[72, 32, "−40"], [32, 27, "−5"]]}],
    ],
    "ido": [
        [{"k": "ruler", "unit": "cm", "start": 2, "end": 5, "object": "ribbon", "length": 10}, {"k": "numberline", "from": 2, "to": 5, "step": 1, "labels": "all", "jumps": [[2, 5, "3 cm"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "red car", "value": 450}, {"label": "blue car", "value": 145}], "diff": "?", "unit": "cm"}, {"k": "column", "op": "-", "a": 450, "b": 145, "mode": "steps"}, {"k": "numberline", "from": 300, "to": 450, "step": 10, "labels": [300, 305, 350, 450], "jumps": [[450, 350, "−100"], [350, 305, "−45"]]}],
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 3, "object": "ribbon", "length": 5, "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3]}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "rope", "value": 74}, {"label": "string", "value": 38}], "diff": "?", "unit": "cm"}, {"k": "column", "op": "-", "a": 74, "b": 38, "mode": "steps"}, {"k": "numberline", "from": 30, "to": 80, "step": 10, "labels": [30, 36, 44, 74, 80], "jumps": [[74, 44, "−30"], [44, 36, "−8"]]}],
        [{"k": "numberline", "from": 10, "to": 60, "step": 1, "marks": [17, 54], "labels": [10, 17, 20, 30, 40, 50, 54, 60]}, {"k": "pvchart", "digits": 17}],
        [{"k": "column", "op": "-", "a": 82, "b": 36, "mode": "steps"}, {"k": "barmodel", "mode": "partwhole", "whole": 82, "parts": [36, "?"], "answer": 46}, {"k": "numberline", "from": 40, "to": 90, "step": 10, "labels": [40, 46, 52, 82, 90], "jumps": [[82, 52, "−30"], [52, 46, "−6"]]}],
        [{"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 100, "step": 100, "label": "cm"}, "pairs": [[1, 100]]}],
    ],
    "youdo": [
        [{"k": "ruler", "unit": "cm", "start": 3, "end": 7, "object": "pencil", "length": 10}, {"k": "numberline", "from": 3, "to": 7, "step": 1, "labels": "all", "jumps": [[3, 7, "4 cm"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 65, "parts": [23, "?"], "answer": 42}, {"k": "column", "op": "-", "a": 65, "b": 23, "mode": "steps"}, {"k": "numberline", "from": 42, "to": 65, "step": 1, "labels": [42, 45, 65], "jumps": [[65, 45, "−20"], [45, 42, "−3"]]}],
        [{"k": "column", "op": "-", "a": 94, "b": 57, "mode": "steps"}, {"k": "barmodel", "mode": "partwhole", "whole": 94, "parts": [57, "?"], "answer": 37}, {"k": "numberline", "from": 30, "to": 100, "step": 10, "labels": [30, 37, 44, 94, 100], "jumps": [[94, 44, "−50"], [44, 37, "−7"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 200, "parts": [65, 40, "?"], "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "barbuilder", "story": "A rope is 2&nbsp;m long. Sam cuts off 65&nbsp;cm. Then he cuts off 40&nbsp;cm. How much rope is left?", "target": {"mode": "partwhole", "whole": 200, "parts": [65, 40, "?"], "unit": "cm"}}],
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 8, "object": "ribbon", "length": 10, "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [25, "?"], "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "barbuilder", "story": "A ribbon is 1&nbsp;m long. 25&nbsp;cm is cut off. How long is it now? Circle it.", "target": {"mode": "partwhole", "whole": 100, "parts": [25, "?"], "unit": "cm"}}],
        [{"k": "ruler", "unit": "cm", "start": 2, "end": 7, "object": "crayon", "length": 10}, {"k": "numberline", "from": 2, "to": 7, "step": 1, "labels": "all", "jumps": [[2, 7, "5 cm"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "length", "value": 28}, {"label": "width", "value": 21}], "diff": "?", "unit": "cm"}, {"k": "ruler", "unit": "cm", "start": 0, "end": 28, "object": "stick", "length": 30}, {"k": "numberline", "from": 0, "to": 28, "step": 1, "labels": "all", "jumps": [[0, 28, "28 cm"]]}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "desk", "value": 360}, {"label": "table", "value": 125}], "diff": "?", "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [1, 3]}, {"k": "barbuilder", "story": "A desk is 3&nbsp;m 60&nbsp;cm long. A table is 125&nbsp;cm long. Find the difference.", "target": {"mode": "compare", "bars": [{"label": "desk", "value": 360}, {"label": "table", "value": 125}], "diff": "?", "unit": "cm"}}],
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 5, "object": "ribbon", "length": 6, "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 16, "frames": 2}, {"k": "partwhole", "whole": 16, "parts": [8, "?"], "answer": 8}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200], [3, 300]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}]),
        ([{"k": "base10", "a": 83, "b": 30, "op": "-"}, {"k": "bundles", "tens": 8, "ones": 3}], {"k": "numberline", "from": 80, "to": 60, "step": 1, "labels": [83, 73, 63, 53], "jumps": [[83, 73, "+-10"], [73, 63, "+-10"], [63, 53, "+-10"]]}),
        ({"k": "bundles", "tens": 7, "ones": 5}, {"k": "partwhole", "whole": "?", "parts": [45, 30]}),
    ],
    "prereq": [
        ({"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3]}),
        ({"k": "numberline", "from": 0, "to": 10, "step": 1, "marks": [2, 6]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "6", "value": 6}, {"label": "2", "value": 2}], "diff": "?"}),
        ({"k": "bundles", "tens": 7, "ones": 2}, {"k": "column", "op": "-", "a": 72, "b": 45, "mode": "steps"}),
    ],
    "ido": [
        ({"k": "ruler", "unit": "cm", "start": 2, "end": 5, "object": "ribbon", "length": 10}, {"k": "numberline", "from": 2, "to": 5, "step": 1, "labels": "all", "jumps": [[2, 5, "3 cm"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "red car", "value": 450}, {"label": "blue car", "value": 145}], "diff": "?", "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [1, 4]}),
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 3, "object": "ribbon", "length": 5, "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3]}),
    ],
    "wedo": [
        ({"k": "bundles", "tens": 7, "ones": 4}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "rope", "value": 74}, {"label": "string", "value": 38}], "diff": "?", "unit": "cm"}),
        ({"k": "numberline", "from": 10, "to": 60, "step": 1, "marks": [17, 54], "labels": [10, 17, 20, 30, 40, 50, 54, 60]}, {"k": "numberline", "from": 10, "to": 60, "step": 1, "marks": [17, 54], "labels": [10, 17, 20, 30, 40, 50, 54, 60]}),
        ({"k": "bundles", "tens": 8, "ones": 2}, {"k": "column", "op": "-", "a": 82, "b": 36, "mode": "steps"}),
        ({"k": "convert", "pair": "cm-mm", "rows": [1, 2]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2]}),
    ],
    "youdo": [
        ({"k": "ruler", "unit": "cm", "start": 3, "end": 7, "object": "pencil", "length": 10}, {"k": "numberline", "from": 3, "to": 7, "step": 1, "labels": "all", "jumps": [[3, 7, "4 cm"]]}),
        ({"k": "bundles", "tens": 6, "ones": 5}, {"k": "column", "op": "-", "a": 65, "b": 23, "mode": "steps"}),
        ({"k": "bundles", "tens": 9, "ones": 4}, {"k": "column", "op": "-", "a": 94, "b": 57, "mode": "steps"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 200, "parts": [65, 40, "?"], "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}),
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 8, "object": "ribbon", "length": 10, "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [25, "?"], "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [1]}),
        ({"k": "ruler", "unit": "cm", "start": 2, "end": 7, "object": "crayon", "length": 10}, {"k": "numberline", "from": 2, "to": 7, "step": 1, "labels": "all", "jumps": [[2, 7, "5 cm"]]}),
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 28, "object": "stick", "length": 30}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "length", "value": 28}, {"label": "width", "value": 21}], "diff": "?", "unit": "cm"}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "desk", "value": 360}, {"label": "table", "value": 125}], "diff": "?", "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [1, 3]}),
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 5, "object": "ribbon", "length": 6, "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 16 − 8 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 16, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 m (fingers or the 3 card): 3 m', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [1, 2, 3]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 83 − 30 with your number cards.', choices=[52, 53, 54], answer=53, correct_when='Shows 53 (the number cards): 53', tool={'k': 'bundles', 'tens': 8, 'ones': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 cm + 30 cm with your number cards.', choices=[74, 75, 76], answer=75, correct_when='Shows 75 cm (the number cards): 75 cm', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [45, 30], 'unit': 'cm'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show how many mm make 3 cm with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 mm (the number cards): 30 mm', tool={'k': 'convert', 'pair': 'cm-mm', 'rows': [1, 2, 3]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '6', 'value': 6}, {'label': '2', 'value': 2}], 'diff': '?'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 72 − 45 with your number cards.', choices=[26, 27, 28], answer=27, correct_when='Shows 27 (the number cards): 27', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 72, 'parts': [45, '?'], 'answer': 27}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 5 − 2 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 2 cm, 5 cm. 3 cm.', tool={'k': 'ruler', 'unit': 'cm', 'start': 2, 'end': 5, 'object': 'ribbon', 'length': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[440, 450, 460], answer=450, correct_when='Shows 450 cm (number cards, arrow cards or base ten): 450 cm. 305 cm = 3 m and 5 cm.', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'red car', 'value': 450}, {'label': 'blue car', 'value': 145}], 'diff': '?', 'unit': 'cm'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 and ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 1 cm. 2 cm.', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 3, 'object': 'ribbon', 'length': 5, 'mm': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 74 cm − 38 cm with your number cards.', choices=[35, 36, 37], answer=36, correct_when='Shows 36 cm (the number cards): 36 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'rope', 'value': 74}, {'label': 'string', 'value': 38}], 'diff': '?', 'unit': 'cm'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[36, 37, 38], answer=37, correct_when='Shows 37 m (the number cards): 37 m (54 − 17 = 37)', tool={'k': 'numberline', 'from': 10, 'to': 60, 'step': 1, 'marks': [17, 54], 'labels': [10, 17, 20, 30, 40, 50, 54, 60]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 82 cm − 36 cm with your number cards.', choices=[45, 46, 47], answer=46, correct_when='Shows 46 cm (the number cards): 46 cm', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 82, 'parts': [36, '?'], 'answer': 46}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False (20 mm = 2 cm, so 4 cm). True (100 − 30 = 70).', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [1]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 cm (fingers or the 4 card): 7 − 3 = 4 cm', tool={'k': 'ruler', 'unit': 'cm', 'start': 3, 'end': 7, 'object': 'pencil', 'length': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 65 cm − 23 cm with your number cards.', choices=[41, 42, 43], answer=42, correct_when='Shows 42 cm (the number cards): 42 cm', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 65, 'parts': [23, '?'], 'answer': 42}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[36, 37, 38], answer=37, correct_when='Shows 37 cm (the number cards): 37 cm', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 94, 'parts': [57, '?'], 'answer': 37}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[94, 95, 96], answer=95, correct_when='Shows 95 cm after the steps: 2 m = 200 cm. 200 − 65 = 135 cm. 135 − 40 = 95 cm.', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 200, 'parts': [65, 40, '?'], 'unit': 'cm'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 and ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 3 cm. 5 cm.', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 8, 'object': 'ribbon', 'length': 10, 'mm': True}),
        dict(mode='say', prompt='Tell me your answer.', frame='a) 75 cm (100 − 25 = ___).', correct_when='Says it (or points while the adult says it): a) 75 cm (100 − 25 = 75)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 100, 'parts': [25, '?'], 'unit': 'cm'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Omar right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. It starts at 2, not 0. 7 − 2 = 5 cm.', tool={'k': 'ruler', 'unit': 'cm', 'start': 2, 'end': 7, 'object': 'crayon', 'length': 10}),
        dict(mode='point', prompt='Point to the difference.', correct_when='Points to Answers vary: length − width (for example 28 − 21 = 7 cm).', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'length', 'value': 28}, {'label': 'width', 'value': 21}], 'diff': '?', 'unit': 'cm'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[350, 360, 370], answer=360, correct_when='Shows 360 cm (number cards, arrow cards or base ten): 360 cm. 360 − 125 = 235 cm (2 m and 35 cm).', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'desk', 'value': 360}, {'label': 'table', 'value': 125}], 'diff': '?', 'unit': 'cm'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 cm (fingers or the 3 card): 3 cm (20 mm = 2 cm)', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 5, 'object': 'ribbon', 'length': 6, 'mm': True}),
    ],
})
