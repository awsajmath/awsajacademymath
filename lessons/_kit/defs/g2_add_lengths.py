"""G2 · Add lengths.
Sources: WRM Y3 Spring Block 2 (Length and perimeter) Step 8 teaching slides, worksheet and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn (defs/_yb34.py): bar models (whole on top, the lengths below), the column method
on an H T O grid. Same unit first: convert mm to cm (10 mm = 1 cm) before adding; totals over 100 cm renamed in m and cm.
Built by year batch yb34 in the new design (warm4, intros, tools, calc cells, test formats, work areas)."""
from defs._yb34 import (BOX, lines, yes_no, Wm, wcalc, big, fr, frs, TF, choices, vis, mc, tf_rows, colc, len_bars,
                        note, attach, guide, gd, finish_warm, COL, BAR_PW, CONV, RULER, GRID)

L = dict(
    id="G2_Add_lengths", warm_h=30, check_h=46,
    tools=["barmodel", "column", "ruler", "convert", "grid"],
    grade="Grade 2",
    title="Add lengths",
    ican="I can add lengths. I check that the units are the same first.",
    ccss="2.MD.B.5",
    wrm="WRM Year 3 · Spring Block 2 · Step 8",
    prereq=[
        dict(q=f'How many mm make 1 cm?{fr("{B} mm")}', a="10 mm", slide="1 cm = ___ mm"),
        dict(q=f'How many cm make 1 m?{fr("{B} cm")}', a="100 cm", slide="1 m = ___ cm"),
        dict(q=big("53 + 18 ="), a="71", slide="53 + 18 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("total", "all the lengths added together"), ("convert", "change to another unit: 20 mm = 2 cm"),
               ("altogether", "added together")],
        svg=len_bars([(45, "45 cm"), (63, "63 cm")], "?"),
        rule="Check the units. Same unit? Add. Different units? Convert first, then add.",
        stem="The units are the same, so I can add. The total of the lengths is ___.",
    ),
    ido=[
        dict(prompt="A box is 53 cm tall. A box on top is 18 cm tall. Find the total height.",
             svg=colc("53", "18", "+", ans="71", carry={1: "1"}, n=3),
             work=fr("53 cm + 18 cm = {B} cm"), a="71 cm",
             notes="SAY: “Same unit: cm. We can add.” Ones: 3 + 8 = 11. Exchange 10 ones for 1 ten. Tens: 5 + 1 + 1 = 7. “The total of the lengths is 71 cm.”"),
        dict(prompt="Add 20 mm and 10 cm.", svg=len_bars([(2, "20 mm"), (10, "10 cm")], "?"),
             work=frs("20 mm = {B} cm", "{B} cm + 10 cm = {B} cm"), a="20 mm = 2 cm. 2 cm + 10 cm = 12 cm.",
             notes="ASK: “Are the units the same?” No. “10 mm is 1 cm, so 20 mm is 2 cm.” 2 cm + 10 cm = 12 cm. “It is not 30. We cannot add mm and cm.”"),
        dict(prompt="A mat is 45 cm long. A rug is 63 cm long. Find the total length.", svg=len_bars([(45, "45 cm"), (63, "63 cm")], "?"),
             work=frs("45 cm + 63 cm = {B} cm", "{B} cm = {B} m and {B} cm"), a="108 cm = 1 m and 8 cm",
             notes="Ones: 5 + 3 = 8. Tens: 4 + 6 = 10 tens. 108 cm. SAY: “100 cm is 1 m. 108 cm is 1 m and 8 cm.”"),
    ],
    wedo=[
        dict(prompt="Add 36 cm and 47 cm. Use the column method.", svg=colc("36", "47", "+", n=3),
             work=fr("36 cm + 47 cm = {B} cm"), a="83 cm",
             notes="Partners: A says the ones, B writes. 6 + 7 = 13: exchange. 3 + 4 + 1 = 8. 83 cm."),
        dict(prompt="Find the total length. Add 2 numbers that make 10 first.", work=big("23 cm + 17 cm + 12 cm") + big("= {B} cm"), a="52 cm (23 + 17 = 40, 40 + 12 = 52)",
             notes="ASK: “Which ones make 10?” 3 and 7. 23 + 17 = 40. Then 40 + 12 = 52 cm."),
        dict(prompt="Circle True or False for each one.", work=tf_rows("20 mm + 10 cm = 30 cm", "1 m 80 cm + 20 cm = 2 m"),
             a="False (20 mm = 2 cm, so 12 cm). True (80 cm + 20 cm = 100 cm = 1 m).",
             notes="ASK: “Are the units the same?” Row 1: no, convert: 12 cm, so False. Row 2: 80 + 20 = 100 cm = 1 m, so 2 m: True."),
    ],
    youdo=[
        dict(stars=1, prompt="Add the lengths.", q=None, work=big("34 cm + 25 cm ="), a="59 cm", calc=True),
        dict(stars=1, prompt="Complete the column addition. The lengths are in cm.", svg=colc("48", "35", "+", n=3), work="", a="83 cm"),
        dict(stars=1, prompt="A red ribbon is 26 cm. A blue ribbon is 14 cm. Find the total length.", svg=len_bars([(26, "26 cm"), (14, "14 cm")], "?"),
             work=fr("{B} cm"), a="40 cm"),
        dict(stars=2, prompt="A table is 85 cm long. A desk is 47 cm long. They are end to end. Find the total length in m and cm.",
             work=True, a="85 + 47 = 132 cm = 1 m and 32 cm"),
        dict(stars=2, prompt="Find the total. Convert first.", work=frs("40 mm = {B} cm", "40 mm + 5 cm = {B} cm"), a="4 cm. 9 cm."),
        dict(stars=2, prompt="Find the total of 60 cm and 50 cm. Circle it.", work=mc(["1 m 10 cm", "110 m", "1 m 1 cm", "11 cm"]),
             a="a) 1 m 10 cm (60 + 50 = 110 cm)"),
        dict(stars=3, prompt="Sara says 30 mm + 6 cm = 36 cm. Is Sara right? Explain.", work=yes_no() + fr("30 mm + 6 cm = {B} cm") + lines(1),
             a="No. 30 mm = 3 cm. 3 cm + 6 cm = 9 cm."),
        dict(stars=3, prompt="A pattern has 3 red sticks. Each is 9 cm. It has 2 blue sticks. Each is 12 cm. Find the total length.",
             work=True, a="9 + 9 + 9 = 27 cm. 12 + 12 = 24 cm. 27 + 24 = 51 cm."),
    ],
    exit=[
        dict(wide=True, prompt="A shelf is 54 cm long. A box is 72 cm long. Find the total length. Write it in m and cm.",
             work=frs("54 cm + 72 cm = {B} cm", "{B} cm = {B} m and {B} cm"), a="126 cm = 1 m and 26 cm"),
        dict(wide=True, prompt="Find the total. Convert first.", work=fr("50 mm + 8 cm = {B} cm"), a="13 cm (50 mm = 5 cm)"),
    ],
)
L["youdo"][0].pop("q")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 8 · Add lengths"
L["guide_url"] = "https://drive.google.com/file/d/1qCP7x06olZr3cRtIIvJ30F7yUS5R_YEr/view"
L["guide"] = guide(
    one="We add lengths only when they are in the same unit, so we convert first, then add: “The total of the lengths is ___.”",
    dnm="match the units before adding; 20 mm + 10 cm is 12 cm, not 30.",
    model="Bar model (the whole on top, the lengths below) beside the column method; part-whole to write cm as m and cm.",
    avoid="Calling this “perimeter” (that comes in 2 lessons). Adding numbers with different units.",
    strands=[], checks=["1 cm = 10 mm.", "1 m = 100 cm.", "53 + 18 = 71 (an exchange)."],
    gate="if 10 mm = 1 cm and 100 cm = 1 m are not secure, stay here with a ruler and a meter stick before adding.",
    vocab=[("total", "all the lengths added together"), ("convert", "change to another unit"), ("altogether", "added together")],
    words=["“Are the units the same? Then we can add.”", "“Different units: convert first. 10 mm is 1 cm.”", "“What is the total? Can we write it in m and cm?”"],
    routine="Read it → check the units → convert if needed → add (column method or bonds) → say the total with its unit.",
    route=["Same unit: 53 cm + 18 cm with an exchange.", "Mixed units: 20 mm + 10 cm = 12 cm.", "Total over 100 cm: 108 cm = 1 m and 8 cm."],
    ido_watch=["<b>20 mm + 10 cm = 30:</b> “Different units! 20 mm = 2 cm, so 12 cm.”", "<b>No exchange (61 cm):</b> “11 ones: exchange 10 ones for 1 ten.”"],
    talk="A checks the units and says “same” or “convert”. B adds and says the stem. Swap.",
    wedo_watch=["<b>Adds in any order with no bonds:</b> “Find 2 numbers that make 10 first.”", "<b>Leaves 108 cm when m and cm is asked:</b> “100 cm is 1 m.”"],
    stuck="Draw the bar model first. Then forced choice: “Is 30 mm equal to 3 cm or 30 cm?”",
    indep="Check every student's first ★ problem within 2 minutes. Rulers and a 10 mm = 1 cm card on every table. Grid areas: write each step.",
    skip="Protect: convert, add the same unit, say the total. Leave ★★★ 8 (the stick pattern) until single adds are secure.",
    exits=["54 cm + 72 cm = 126 cm = 1 m and 26 cm: adds and renames in m and cm.", "50 mm + 8 cm = 13 cm: converts before adding."],
    show="Display 20 mm + 10 cm. “Why is it not 30? Show the conversion.”",
    stems="“The units are the same, so I can add.” “20 mm is the same as 2 cm.” “The total of the lengths is ___.” “108 cm is 1 m and 8 cm.”",
    support="Rulers, a meter stick, base 10 on a place value chart, bar model strips.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: total, convert and altogether.",
                      point="We can only add lengths in the same unit. The bar model shows the whole length is the 2 lengths together.",
                      ell="Pre-teach with a gesture: put 2 hands end to end for “altogether”. Frame: “The total of the lengths is ___.”",
                      student="“The units are the same, so I can add.” Choral, partner, alone.",
                      tier2="Lay 2 real ribbons end to end on a meter stick. Read the total, then write it.")
finish_warm(L, [
    Wm(big("1 m = {B} cm<br>2 m = {B} cm"), "100 cm. 200 cm.", "1 m = ___ cm. 2 m = ___ cm.", "Length", "last week"),
    wcalc("8 + 8 =", "16", "Doubles", "last month"),
    wcalc("47 + 30 =", "77", "Add tens", "last term"),
    Wm(f'Circle the longer length.{choices(["90 cm", "1 m"])}', "1 m (1 m = 100 cm)", "Which is longer: 90 cm or 1 m?", "Compare lengths", "last week"),
], "Meter stick for boxes 1 and 4; ten frames for box 2; base 10 for box 3.")

N = note
attach(L, {
    "prereq": [
        N("In this problem we say how many mm make 1 cm.", "10 mm make 1 cm: the small marks on a ruler.", "Frame: “1 cm = 10 mm.”",
          "Show 1 cm on a ruler. Count the 10 small marks.", "Writing 100. Response: “Count the small marks inside 1 cm.”", tools=[RULER(0, 1, 5, mm=True)]),
        N("In this problem we say how many cm make 1 m.", "100 cm make 1 m.", "Frame: “1 m = 100 cm.”",
          "Lay 1 m stick next to 10 rulers of 10 cm.", "Writing 10. Response: “A meter stick has 100 cm marks.”", tools=[CONV("m-cm", [1, 2])]),
        N("In this problem we add with an exchange.", "Ones: 3 + 8 = 11, exchange 10 ones for 1 ten. 71.", "Frame: “I exchange 10 ones for 1 ten.”",
          "Base 10: build 53 and 18, swap 10 ones for a ten.", "Writing 61. Response: “Add the ten you exchanged.”",
          stuck="Gate: if the exchange is not secure, reteach with base 10 first.", tools=[COL("+", 53, 18)]),
    ],
    "ido": [
        N("In this problem we add 2 heights in cm.", "Same unit (cm), so add: 53 + 18 = 71 cm.", "Point to “cm” in both numbers. Say “same unit”.",
          "Base 10 on a place value chart beside the column.", "No exchange (61). Response: “11 ones. Make a ten.”",
          steps="1. Check: both cm. 2. Add the ones: 11. 3. Exchange: 1 ten, 1 one. 4. Add the tens: 7. 5. 71 cm.",
          student="“The units are the same, so I can add. The total of the lengths is 71 cm.”", tools=[COL("+", 53, 18), BAR_PW("?", [53, 18], "cm")]),
        N("In this problem we add mm and cm.", "Different units: convert 20 mm to 2 cm, then add: 12 cm.", "Frame: “20 mm is the same as 2 cm.”",
          "Ruler: show 20 mm ends at the 2 cm mark.", "Writing 30. Response: “mm and cm are not the same size. Convert first.”",
          steps="1. Check the units: mm and cm. 2. Convert: 20 mm = 2 cm. 3. Add: 2 + 10 = 12. 4. Say the unit: cm.",
          say="“Are the units the same? No. Convert first.”", tools=[CONV("cm-mm", [1, 2]), RULER(0, 12, 15, mm=True)]),
        N("In this problem we add and write the total in m and cm.", "45 + 63 = 108 cm. 100 cm is 1 m, so 1 m and 8 cm.", "Frame: “108 cm is 1 m and 8 cm.”",
          "Part-whole: 108 splits into 100 and 8.", "Writing 1 m 80 cm. Response: “108 is 100 and 8, not 100 and 80.”",
          steps="1. Same unit: cm. 2. Add: 108 cm. 3. Split: 100 cm and 8 cm. 4. 100 cm = 1 m. 5. 1 m and 8 cm.",
          tools=[BAR_PW("?", [45, 63], "cm"), CONV("m-cm", [1])]),
    ],
    "wedo": [
        N("In this problem we add 2 lengths in columns.", "Line up ones under ones. 6 + 7 = 13: exchange. 83 cm.", "Frame: “6 ones and 7 ones is 13 ones.”",
          "Base 10 beside the columns.", "Writing 713. Response: “13 ones: write 3, exchange 1 ten.”", tools=[COL("+", 36, 47)]),
        N("In this problem we add 3 lengths with a bond to 10.", "23 + 17 = 40 (3 + 7 makes 10), then + 12 = 52 cm.", "Frame: “3 and 7 make 10.”",
          "Circle the 2 numbers that make a ten first.", "Adding left to right with errors. Response: “Find the bond to 10 first.”", tools=[BAR_PW("?", [23, 17, 12], "cm")]),
        N("In this problem we check if each sentence is true.", "Row 1 is false (12 cm). Row 2 is true (1 m 80 cm + 20 cm = 2 m).", "Teach: True = right. False = not right.",
          "Check one row at a time. Cover the other.", "Saying row 1 is true. Response: “Are the units the same?”", tools=[CONV("m-cm", [1, 2])]),
    ],
    "youdo": [
        N("In this problem we add 2 lengths in cm.", "Same unit: 34 + 25 = 59 cm.", "Read it aloud. Point to cm.", "Base 10 to build both numbers.",
          "Leaving out the unit. Response: “59 what? Write cm.”", steps="1. Check: both cm. 2. Add the ones. 3. Add the tens. 4. Write cm.",
          tell="“Check the units first. Write the unit in your answer.”", tools=[COL("+", 34, 25)]),
        N("In this problem we complete a column addition.", "8 + 5 = 13: exchange. 4 + 3 + 1 = 8. 83 cm.", "Frame: “13 ones: 1 ten and 3 ones.”",
          "Base 10 on a place value chart.", "Forgetting the exchanged ten (73). Response: “Add the small 1.”",
          steps="1. Add the ones: 13. 2. Write 3, exchange 1 ten. 3. Add the tens and the 1. 4. Read: 83 cm.", tell="“Look out for 10 or more ones.”",
          tools=[COL("+", 48, 35)]),
        N("In this problem we find the total of 2 ribbons.", "The bar model: the whole is both ribbons. 26 + 14 = 40 cm.", "Frame: “The total of the lengths is ___.”",
          "Real ribbons end to end on a ruler.", "Subtracting (12). Response: “Total means add.”",
          steps="1. Read the 2 lengths. 2. Same unit: cm. 3. Add: 6 + 4 = 10, exchange. 4. 40 cm.", tell="“Total means altogether: add.”",
          tools=[BAR_PW("?", [26, 14], "cm")]),
        N("In this problem we add 2 lengths and write m and cm.", "85 + 47 = 132 cm = 1 m and 32 cm. 2 steps: add, then rename.",
          "Frame: “132 cm is 1 m and ___ cm.”", "Draw the bar model on the grid first.", "Writing 1 m 132 cm. Response: “100 cm became the 1 m.”",
          steps="1. Add: 85 + 47 = 132 cm. 2. Split 132 into 100 and 32. 3. 100 cm = 1 m. 4. Write 1 m and 32 cm.",
          tell="“Use the grid. Add first. Then write m and cm.”", tools=[BAR_PW("?", [85, 47], "cm"), COL("+", 85, 47)]),
        N("In this problem we convert mm to cm, then add.", "40 mm = 4 cm. 4 + 5 = 9 cm.", "Frame: “40 mm is the same as 4 cm.”",
          "Ruler: count 4 cm marks to 40 mm.", "Writing 45. Response: “Convert first.”",
          steps="1. Different units. 2. 40 mm = 4 cm. 3. Add: 4 + 5 = 9. 4. Write cm.", tell="“Look out: mm and cm. Make them the same.”",
          tools=[CONV("cm-mm", [1, 2, 3, 4])]),
        N("In this problem we choose the right total.", "60 + 50 = 110 cm = 1 m and 10 cm: a).", "Read the 4 choices aloud.",
          "Write 110 cm first, then split it: 100 and 10.", "Circling 110 m. Response: “We added cm. Is it 110 m or 110 cm?”",
          steps="1. Add: 110 cm. 2. Split: 100 cm and 10 cm. 3. 1 m 10 cm. 4. Circle a.", tell="“Find the total first. Then look at the choices.”",
          tools=[CONV("m-cm", [1])]),
        N("In this problem we check Sara's answer and explain.", "Sara did not convert. 30 mm = 3 cm. 3 + 6 = 9 cm.", "Frame: “Sara is not right because ___.”",
          "Ruler: show 30 mm is 3 cm.", "Agreeing with Sara. Response: “Are mm and cm the same size?”",
          steps="1. Check the units. 2. Convert 30 mm to 3 cm. 3. Add: 9 cm. 4. Explain with the frame.", tell="“Check the units before you agree.”",
          reveals="Knows why units must match.", tools=[CONV("cm-mm", [1, 2, 3])]),
        N("In this problem we add many sticks in 2 steps.", "Red: 9 + 9 + 9 = 27 cm. Blue: 12 + 12 = 24 cm. 27 + 24 = 51 cm.",
          "Frame: “The red sticks are ___ cm. The blue sticks are ___ cm.”", "Draw the 5 sticks on the grid. Label each one.",
          "Adding only 9 + 12 = 21. Response: “How many red sticks? How many blue?”",
          steps="1. Add the red sticks: 27 cm. 2. Add the blue sticks: 24 cm. 3. Add both: 51 cm.", tell="“Draw the sticks. Count every stick.”",
          tools=[BAR_PW("?", [9, 9, 9, 12, 12], "cm")]),
    ],
    "exit": [
        N("In this problem we add and write m and cm.", "54 + 72 = 126 cm = 1 m and 26 cm.", "Read it aloud.", "Allow a ruler and base 10.",
          "Writing 126 m. Note it; reteach 100 cm = 1 m.", reveals="Adds same-unit lengths and renames in m and cm."),
        N("In this problem we convert, then add.", "50 mm = 5 cm. 5 + 8 = 13 cm.", "Read it aloud. Point to mm.", "Allow a ruler.",
          "Writing 58. Note it; reteach converting first.", reveals="Converts before adding."),
    ],
})

L["student_intro"] = "In this lesson we will add lengths. We check the units are the same first."


# ---- 27 Nov (new design): Visual / concrete support card on every problem; warm-up wording and tools (pre-loaded)
from defs._yb34s import S, add_support, warm_guides, BUN
from defs._yb34 import BAR_PW, BAR_CMP, COL, RULER, CONV

add_support(L, {
    "prereq": [
        S(["Look at 1 cm on a ruler.", "Count the small marks inside it: 10."], ["Draw 1 cm. Draw 10 small marks inside it."],
          "“10 mm make 1 cm.”", [RULER(0, 1, 5, mm=True)]),
        S(["Lay 10 rulers of 10 cm along a meter stick.", "Count in 10s: 10, 20 ... 100."], ["Draw a long bar for 1 m.", "Split it into 10 parts of 10 cm."],
          "“100 cm make 1 m.”", [CONV("m-cm", [1, 2])]),
        S(["Build 53 and 18 with base 10.", "Put the ones together: 11. Swap 10 ones for 1 ten.", "Count: 7 tens, 1 one."], ["Draw sticks and dots for 53 and 18.", "Circle 10 dots: 1 new ten. 71."],
          "“10 ones make 1 ten.”", [BUN(71), COL("+", 53, 18)]),
    ],
    "ido": [
        S(["Stack 2 boxes, or 2 books.", "Measure each one in cm. Add the 2 heights."], ["Draw a bar of 53 and a bar of 18 end to end.", "The whole bar is 71 cm."],
          "“Same unit, cm. We can add.”", [BAR_PW("?", [53, 18], "cm"), BUN(71)]),
        S(["Cut a 2 cm strip and a 10 cm strip.", "Lay them end to end on a ruler: 12 cm."], ["Draw the 2 bars on a ruler line.", "Write 20 mm = 2 cm under the short bar."],
          "“mm and cm are not the same size. Convert first.”", [RULER(0, 12, 15, mm=True), CONV("cm-mm", [1, 2])]),
        S(["Lay a meter stick on the floor.", "Put a 45 cm strip and a 63 cm strip end to end next to it.", "It goes past 1 m by 8 cm."], ["Draw a bar of 108 cm.", "Mark 100 cm: that part is 1 m. 8 cm is left."],
          "“100 cm is 1 m. 108 cm is 1 m and 8 cm.”", [BAR_PW("?", [45, 63], "cm"), CONV("m-cm", [1])]),
    ],
    "wedo": [
        S(["Build 36 and 47 with base 10.", "13 ones: swap 10 ones for 1 ten.", "Count: 8 tens, 3 ones."], ["Draw the place value chart.", "Draw the ones, circle 10, move 1 ten across."],
          "“13 ones is 1 ten and 3 ones.”", [COL("+", 36, 47), BUN(83)]),
        S(["Cut strips of 23, 17 and 12 cm.", "Lay 23 and 17 end to end first: 40 cm.", "Add the 12 cm strip: 52 cm."], ["Draw 3 bars end to end.", "Loop 23 and 17: 40. Then 40 + 12."],
          "“3 and 7 make 10. Add those first.”", [BAR_PW("?", [23, 17, 12], "cm")]),
        S(["Row 1: lay a 2 cm strip and a 10 cm strip on a ruler: 12 cm.", "Row 2: lay 1 m 80 cm of string, add 20 cm: 2 m."], ["Draw each row as a bar.", "Write each length in cm first."],
          "“Make the units the same, then check.”", [CONV("cm-mm", [1, 2]), CONV("m-cm", [1, 2])]),
    ],
    "youdo": [
        S(["Build 34 and 25 with base 10.", "Count the tens: 5. Count the ones: 9."], ["Draw sticks and dots for both.", "Count all: 59 cm."],
          "“Same unit. Add the ones, then the tens.”", [COL("+", 34, 25), BUN(59)]),
        S(["Build 48 and 35 with base 10.", "13 ones: swap 10 for 1 ten. 83."], ["Draw the dots in the ones column.", "Circle 10 dots. Write the small 1 in the tens."],
          "“Look out for 10 or more ones.”", [COL("+", 48, 35), BUN(83)]),
        S(["Lay a 26 cm ribbon and a 14 cm ribbon end to end.", "Measure the whole: 40 cm."], ["Draw the 2 bars end to end.", "Write ? over the whole. 26 + 14 = 40."],
          "“Total means add.”", [BAR_PW("?", [26, 14], "cm")]),
        S(["Lay strips of 85 cm and 47 cm next to a meter stick.", "It goes past 1 m by 32 cm."], ["Draw a bar of 132 cm.", "Mark 100 cm: 1 m. 32 cm is left."],
          "“Add first. Then 100 cm is 1 m.”", [BAR_PW("?", [85, 47], "cm"), COL("+", 85, 47)]),
        S(["Look at 40 mm on a ruler: it ends at 4 cm.", "Add a 5 cm strip: 9 cm."], ["Draw a ruler line. Mark 40 mm at 4 cm.", "Jump on 5 cm to 9 cm."],
          "“40 mm is 4 cm. Then add.”", [CONV("cm-mm", [1, 2, 3, 4]), RULER(0, 9, 12, mm=True)]),
        S(["Lay 60 cm and 50 cm strips by a meter stick.", "1 m and 10 cm more."], ["Draw a bar of 110 cm.", "Split it: 100 cm and 10 cm."],
          "“110 cm is 1 m and 10 cm.”", [BAR_PW("?", [60, 50], "cm"), CONV("m-cm", [1])]),
        S(["Put a 30 mm strip on a ruler: it ends at 3 cm.", "Add a 6 cm strip: it ends at 9 cm."], ["Draw both strips on a ruler line.", "Write 30 mm = 3 cm."],
          "“Check the units before you agree.”", [CONV("cm-mm", [1, 2, 3]), RULER(0, 9, 12, mm=True)]),
        S(["Lay out 3 red sticks and 2 blue sticks.", "Add the red: 27 cm. Add the blue: 24 cm.", "Add both: 51 cm."], ["Draw 5 bars end to end. Label each one.", "Loop the red, then the blue."],
          "“Count every stick. Add in 2 steps.”", [BAR_PW("?", [9, 9, 9, 12, 12], "cm")]),
    ],
    "exit": [
        S(["Lay 54 cm and 72 cm strips by a meter stick.", "1 m and 26 cm more."], ["Draw a bar of 126 cm.", "Split it: 100 cm and 26 cm."],
          "“100 cm is 1 m.”", [BAR_PW("?", [54, 72], "cm"), CONV("m-cm", [1])]),
        S(["Look at 50 mm on a ruler: it ends at 5 cm.", "Add an 8 cm strip: 13 cm."], ["Draw a ruler line. Mark 5 cm.", "Jump on 8 cm to 13 cm."],
          "“Convert first, then add.”", [CONV("cm-mm", [1, 5]), RULER(0, 13, 15, mm=True)]),
    ],
})

warm_guides(L, [
    dict(intro="In this box we change meters to cm.", steps=["1 m is 100 cm.", "2 m is 2 groups of 100 cm.", "Write 200 cm."],
         point="1 m = 100 cm, so 2 m = 200 cm.", ell="Frame: “1 m = 100 cm.”", tier2="Show a meter stick. Count in 10s to 100.",
         watch="Writing 10 cm. Response: “Look at the meter stick. Count the cm.”", tools=[CONV("m-cm", [1, 2])],
         support=S(["Lay 2 meter sticks end to end.", "Count in 100s: 100, 200."], ["Draw 2 long bars. Write 100 cm in each."],
                   "“Each meter is 100 cm.”", [CONV("m-cm", [1, 2])])),
    dict(intro="In this box we double 8.", steps=["Double means 2 lots of the same.", "8 + 8.", "Write 16."],
         point="Double 8 is 8 + 8 = 16.", ell="Frame: “Double 8 is 16.”", tier2="Fill 2 ten frames with 8 counters each.",
         watch="Writing 88 or 10. Response: “Show 8 and 8 more. Count them.”", tools=[{"k": "tenframe", "count": 8, "count2": 8, "frames": 2}],
         support=S(["Put 8 counters in each ten frame.", "Move 2 counters to fill the first frame: 10 and 6."], ["Draw 2 ten frames with 8 dots each.", "Count: 10 and 6 is 16."],
                   "“8 and 8 is 16.”", [{"k": "tenframe", "count": 8, "count2": 8, "frames": 2}])),
    dict(intro="In this box we add 3 tens.", steps=["47 is 4 tens and 7 ones.", "Add 3 tens: 7 tens.", "The ones stay 7: 77."],
         point="Adding tens changes only the tens digit: 47 + 30 = 77.", ell="Frame: “4 tens and 3 tens is 7 tens.”", tier2="Build 47 with base 10. Add 3 rods.",
         watch="Writing 50 (added 3 ones). Response: “30 is 3 tens. Add 3 rods.”", tools=[BUN(47), {"k": "hundred", "shade": [47, 57, 67, 77]}],
         support=S(["Build 47 with rods and cubes.", "Add 3 more rods. Count in 10s from 47: 57, 67, 77."], ["Find 47 on a hundred square.", "Jump down 3 rows: 77."],
                   "“Only the tens change.”", [BUN(77), {"k": "hundred", "shade": [47, 57, 67, 77]}])),
    dict(intro="In this box we compare 90 cm and 1 m.", steps=["Change 1 m to cm: 100 cm.", "Compare 90 cm and 100 cm.", "Circle 1 m."],
         point="1 m is 100 cm, and 100 cm is longer than 90 cm.", ell="Frame: “1 m is longer than 90 cm.”", tier2="Lay a meter stick and a 90 cm string side by side.",
         watch="Circling 90 cm (90 is bigger than 1). Response: “Same unit first. 1 m is 100 cm.”", tools=[CONV("m-cm", [1])],
         support=S(["Lay a 90 cm string by a meter stick.", "The stick is longer."], ["Draw a bar of 100 cm and a bar of 90 cm.", "The 1 m bar is longer."],
                   "“Change to the same unit, then compare.”", [BAR_CMP("1 m", 100, "90 cm", 90, unit="cm")])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The bar model of the lengths first, then the ruler (real lengths), then the column method or conversion.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}],
        [{"k": "tenframe", "count": 8, "count2": 8, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [8, 8], "answer": 16}, {"k": "rekenrek", "beads": 20, "show": 16}],
        [{"k": "bundles", "tens": 4, "ones": 7}, {"k": "hundred", "shade": [47, 57, 67, 77]}, {"k": "base10", "a": 47, "b": 30, "op": "+"}],
        [{"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "1 m", "value": 100}, {"label": "90 cm", "value": 90}], "diff": "?", "unit": "cm"}],
    ],
    "prereq": [
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 1, "object": "ribbon", "length": 5, "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3]}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [53, 18], "answer": 71}, {"k": "column", "op": "+", "a": 53, "b": 18, "mode": "steps"}, {"k": "numberline", "from": 53, "to": 71, "step": 1, "labels": [53, 63, 71], "jumps": [[53, 63, "+10"], [63, 71, "+8"]]}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [53, 18], "unit": "cm"}, {"k": "column", "op": "+", "a": 53, "b": 18, "mode": "steps"}, {"k": "numberline", "from": 53, "to": 71, "step": 1, "labels": [53, 63, 71], "jumps": [[53, 63, "+10"], [63, 71, "+8"]]}],
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 12, "object": "ribbon", "length": 15, "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [45, 63], "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "barbuilder", "story": "A mat is 45&nbsp;cm long. A rug is 63&nbsp;cm long. Find the total length.", "target": {"mode": "partwhole", "whole": "?", "parts": [45, 63], "unit": "cm"}}],
    ],
    "wedo": [
        [{"k": "column", "op": "+", "a": 36, "b": 47, "mode": "steps"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [36, 47], "answer": 83}, {"k": "numberline", "from": 30, "to": 90, "step": 10, "labels": [30, 36, 76, 83, 90], "jumps": [[36, 76, "+40"], [76, 83, "+7"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [23, 17, 12], "unit": "cm"}, {"k": "barbuilder", "story": "Find the total length. Add 2 numbers that make 10 first.", "target": {"mode": "partwhole", "whole": "?", "parts": [23, 17, 12], "unit": "cm"}}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [34, 25], "answer": 59}, {"k": "column", "op": "+", "a": 34, "b": 25, "mode": "steps"}, {"k": "numberline", "from": 34, "to": 59, "step": 1, "labels": [34, 54, 59], "jumps": [[34, 54, "+20"], [54, 59, "+5"]]}],
        [{"k": "column", "op": "+", "a": 48, "b": 35, "mode": "steps"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [48, 35], "answer": 83}, {"k": "numberline", "from": 40, "to": 90, "step": 10, "labels": [40, 48, 78, 83, 90], "jumps": [[48, 78, "+30"], [78, 83, "+5"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [26, 14], "unit": "cm"}, {"k": "barbuilder", "story": "A red ribbon is 26&nbsp;cm. A blue ribbon is 14&nbsp;cm. Find the total length.", "target": {"mode": "partwhole", "whole": "?", "parts": [26, 14], "unit": "cm"}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [85, 47], "unit": "cm"}, {"k": "column", "op": "+", "a": 85, "b": 47, "mode": "steps"}, {"k": "numberline", "from": 80, "to": 140, "step": 10, "labels": [80, 85, 125, 132, 140], "jumps": [[85, 125, "+40"], [125, 132, "+7"]]}],
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 9, "object": "ribbon", "length": 12, "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3, 4]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 50], "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "barbuilder", "story": "Find the total of 60&nbsp;cm and 50&nbsp;cm. Circle it.", "target": {"mode": "partwhole", "whole": "?", "parts": [60, 50], "unit": "cm"}}],
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 9, "object": "ribbon", "length": 12, "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [9, 9, 9, 12, 12], "unit": "cm"}, {"k": "barbuilder", "story": "A pattern has 3 red sticks. Each is 9&nbsp;cm. It has 2 blue sticks. Each is 12&nbsp;cm. Find the total length.", "target": {"mode": "partwhole", "whole": "?", "parts": [9, 9, 9, 12, 12], "unit": "cm"}}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [54, 72], "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "barbuilder", "story": "A shelf is 54&nbsp;cm long. A box is 72&nbsp;cm long. Find the total length. Write it in m and cm.", "target": {"mode": "partwhole", "whole": "?", "parts": [54, 72], "unit": "cm"}}],
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 13, "object": "ribbon", "length": 15, "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 5]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}]),
        ({"k": "tenframe", "count": 8, "count2": 8, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [8, 8], "answer": 16}),
        ([{"k": "base10", "a": 47, "b": 30, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 7}], {"k": "numberline", "from": 40, "to": 80, "step": 1, "labels": [47, 57, 67, 77], "jumps": [[47, 57, "+10"], [57, 67, "+10"], [67, 77, "+10"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "1 m", "value": 100}, {"label": "90 cm", "value": 90}], "diff": "?", "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [1]}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 1, "object": "ribbon", "length": 5, "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}),
        ({"k": "bundles", "tens": 7, "ones": 1}, {"k": "column", "op": "+", "a": 53, "b": 18, "mode": "steps"}),
    ],
    "ido": [
        ({"k": "bundles", "tens": 7, "ones": 1}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [53, 18], "unit": "cm"}),
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 12, "object": "ribbon", "length": 15, "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [45, 63], "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [1]}),
    ],
    "wedo": [
        ({"k": "bundles", "tens": 8, "ones": 3}, {"k": "column", "op": "+", "a": 36, "b": 47, "mode": "steps"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [23, 17, 12], "unit": "cm"}, [{"k": "barbuilder", "story": "Find the total length. Add 2 numbers that make 10 first.", "target": {"mode": "partwhole", "whole": "?", "parts": [23, 17, 12], "unit": "cm"}}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [23, 17, 12], "unit": "cm"}]),
        ({"k": "convert", "pair": "cm-mm", "rows": [1, 2]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2]}),
    ],
    "youdo": [
        ({"k": "bundles", "tens": 5, "ones": 9}, {"k": "column", "op": "+", "a": 34, "b": 25, "mode": "steps"}),
        ({"k": "bundles", "tens": 8, "ones": 3}, {"k": "column", "op": "+", "a": 48, "b": 35, "mode": "steps"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [26, 14], "unit": "cm"}, [{"k": "barbuilder", "story": "A red ribbon is 26&nbsp;cm. A blue ribbon is 14&nbsp;cm. Find the total length.", "target": {"mode": "partwhole", "whole": "?", "parts": [26, 14], "unit": "cm"}}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [26, 14], "unit": "cm"}]),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [85, 47], "unit": "cm"}, {"k": "column", "op": "+", "a": 85, "b": 47, "mode": "steps"}),
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 9, "object": "ribbon", "length": 12, "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3, 4]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 50], "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [1]}),
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 9, "object": "ribbon", "length": 12, "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [9, 9, 9, 12, 12], "unit": "cm"}, [{"k": "barbuilder", "story": "A pattern has 3 red sticks. Each is 9&nbsp;cm. It has 2 blue sticks. Each is 12&nbsp;cm. Find the total length.", "target": {"mode": "partwhole", "whole": "?", "parts": [9, 9, 9, 12, 12], "unit": "cm"}}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [9, 9, 9, 12, 12], "unit": "cm"}]),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [54, 72], "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [1]}),
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 13, "object": "ribbon", "length": 15, "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 5]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [99, 100, 101], 'answer': 100, 'card': 'number'}, {'prompt': '100 and ___.', 'choices': [199, 200, 201], 'answer': 200, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 100 cm. 200 cm.', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [1, 2]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 8 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'tenframe', 'count': 8, 'count2': 8, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 47 + 30 with your number cards.', choices=[76, 77, 78], answer=77, correct_when='Shows 77 (the number cards): 77', tool={'k': 'bundles', 'tens': 4, 'ones': 7}),
        dict(mode='hold_up', card='word', prompt='Show the card: 90 cm or 1 m?', choices=['90 cm', '1 m'], answer='1 m', correct_when='Shows 1 m: 1 m (1 m = 100 cm)', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [1]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 mm (fingers or the 10 card): 10 mm', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 1, 'object': 'ribbon', 'length': 5, 'mm': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 cm (number cards, arrow cards or base ten): 100 cm', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [1, 2]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 53 + 18 with your number cards.', choices=[70, 71, 72], answer=71, correct_when='Shows 71 (the number cards): 71', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [53, 18], 'answer': 71}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 53 cm + 18 cm with your number cards.', choices=[70, 71, 72], answer=71, correct_when='Shows 71 cm (the number cards): 71 cm', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [53, 18], 'unit': 'cm'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 cm after the steps: 20 mm = 2 cm. 2 cm + 10 cm = 12 cm.', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 12, 'object': 'ribbon', 'length': 15, 'mm': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 cm + 63 cm with your number cards.', choices=[107, 108, 109], answer=108, correct_when='Shows 108 cm (number cards, arrow cards or base ten): 108 cm = 1 m and 8 cm', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [45, 63], 'unit': 'cm'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 36 cm + 47 cm with your number cards.', choices=[82, 83, 84], answer=83, correct_when='Shows 83 cm (the number cards): 83 cm', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [36, 47], 'answer': 83}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 23 cm + 17 cm + 12 cm with your number cards.', choices=[51, 52, 53], answer=52, correct_when='Shows 52 cm (the number cards): 52 cm (23 + 17 = 40, 40 + 12 = 52)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [23, 17, 12], 'unit': 'cm'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False (20 mm = 2 cm, so 12 cm). True (80 cm + 20 cm = 100 cm = 1 m).', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [1, 2]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 34 cm + 25 cm with your number cards.', choices=[58, 59, 60], answer=59, correct_when='Shows 59 cm (the number cards): 59 cm', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [34, 25], 'answer': 59}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[82, 83, 84], answer=83, correct_when='Shows 83 cm (the number cards): 83 cm', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [48, 35], 'answer': 83}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 cm (the number cards): 40 cm', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [26, 14], 'unit': 'cm'}),
        dict(mode='point', prompt='Point to the total length in m and cm.', correct_when='Points to 85 + 47 = 132 cm = 1 m and 32 cm', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [85, 47], 'unit': 'cm'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 and ___.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 4 cm. 9 cm.', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 9, 'object': 'ribbon', 'length': 12, 'mm': True}),
        dict(mode='point', prompt='Point to the total of 60 cm and 50 cm.', correct_when='Points to a) 1 m 10 cm (60 + 50 = 110 cm)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [60, 50], 'unit': 'cm'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Sara right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 30 mm = 3 cm. 3 cm + 6 cm = 9 cm.', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 9, 'object': 'ribbon', 'length': 12, 'mm': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 51, 52], answer=51, correct_when='Shows 51 cm after the steps: 9 + 9 + 9 = 27 cm. 12 + 12 = 24 cm. 27 + 24 = 51 cm.', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [9, 9, 9, 12, 12], 'unit': 'cm'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 54 cm + 72 cm with your number cards.', choices=[125, 126, 127], answer=126, correct_when='Shows 126 cm (number cards, arrow cards or base ten): 126 cm = 1 m and 26 cm', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [54, 72], 'unit': 'cm'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 cm (the number cards): 13 cm (50 mm = 5 cm)', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 13, 'object': 'ribbon', 'length': 15, 'mm': True}),
    ],
})
