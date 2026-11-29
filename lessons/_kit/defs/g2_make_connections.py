"""G2 · Make connections (support block lesson, W16).
Sources: WRM Y3 Autumn Block 2 (Addition and subtraction) Step 10 teaching slides, worksheet and its Guide D teaching
guide (Curriculum Hub), plus the G2 CCSS Number & Operations in Base Ten test item "Explain why 325 = 300 + 20 + 5"
(2.NBT.B.9). Pictures are redrawn (defs/_yb34.py): base 10 (tens rods, hundred flats), bar models for a fact family,
the column method. One known fact gives a family: same digits, the unit scaled (ones, tens, hundreds), and add and
subtract undo each other. Mental derivation, not the column method.
Built by year batch yb34 in the new design (warm4, intros, tools, calc cells, test formats)."""
from defs._yb34 import (lines, yes_no, Wm, wcalc, big, fr, frs, choices, mc, tf_rows, colc, len_bars, base10, hstack,
                        note, attach, guide, gd, finish_warm, COL, BAR_PW)

PV = lambda d, cols=("H", "T", "O"): {"k": "pvchart", "digits": d, "cols": list(cols)}

L = dict(
    id="G2_Make_connections", warm_h=30, check_h=46,
    tools=["pvchart", "barmodel", "partwhole", "column"],
    grade="Grade 2",
    title="Make connections",
    ican="I can use a fact I know to find related facts with tens and hundreds.",
    ccss="2.NBT.B.5, 2.NBT.B.9",
    wrm="WRM Year 3 · Autumn Block 2 · Step 10",
    prereq=[
        dict(q=big("8 − 3 ="), a="5", slide="8 − 3 = ___", calc=True),
        dict(q=fr("100 = {B} tens"), a="10 tens", slide="How many tens make 100?"),
        dict(q=fr("120 = 100 + {B}"), a="20", slide="120 = 100 + ___"),
    ],
    intro=dict(
        vocab=[("fact family", "the facts we get from one fact"), ("inverse", "the opposite: subtract undoes add"),
               ("tens", "groups of 10")],
        svg=hstack(base10(0, 5, 0, s=10), base10(0, 3, 0, s=10), gap=50),
        rule="If I know 5 + 3 = 8, I know 5 tens + 3 tens = 8 tens. Same digits, bigger unit. Subtract undoes add.",
        stem="___ ones + ___ ones = ___ ones, so ___ tens + ___ tens = ___ tens.",
    ),
    ido=[
        dict(calc=False, prompt="I know 5 + 3 = 8. Complete.", svg=hstack(base10(0, 5, 0, s=9), base10(0, 3, 0, s=9), gap=40),
             work=frs("50 + 30 = {B}", "500 + 300 = {B}"), a="80 (8 tens). 800 (8 hundreds).",
             notes="SAY: “5 ones + 3 ones = 8 ones, so 5 tens + 3 tens = 8 tens. 8 tens is 80.” Then hundreds: 8 hundreds is 800. ASK: “What stays the same? What changes?”"),
        dict(prompt="Use the bar model. Complete 2 facts.", svg=len_bars([(500, "500"), (400, "400")], "900", W=280),
             work=frs("500 + 400 = {B}", "900 − 500 = {B}"), a="900. 400. (Also 400 + 500 = 900 and 900 − 400 = 500.)",
             notes="SAY: “The whole is 900. The parts are 500 and 400.” Part + part = whole (2 ways). Whole − part = the other part (2 ways)."),
        dict(calc=False, prompt="Use the fact you know. Find the missing number.", work=frs("83 − 5 = 78", "830 − 50 = {B}"), a="780",
             notes="THINK ALOUD: “83 ones − 5 ones = 78 ones. 83 tens − 5 tens = 78 tens. 78 tens is 780.”"),
    ],
    wedo=[
        dict(calc=False, prompt="I know 7 + 2 = 9. Complete.", work=frs("70 + 20 = {B}", "700 + 200 = {B}"), a="90. 900.",
             notes="Choral: “7 tens + 2 tens = 9 tens: 90. 7 hundreds + 2 hundreds = 9 hundreds: 900.”"),
        dict(wide=True, prompt="Circle True or False for each one.", work=tf_rows("50 + 60 = 111", "70 − 30 = 40", "900 − 400 = 500"),
             a="False (5 tens + 6 tens = 11 tens = 110). True. True.",
             notes="ASK: “5 tens + 6 tens = 11 tens. Is 11 tens 111?” No: 110. Rows 2 and 3: 7 − 3 = 4 and 9 − 4 = 5, scaled."),
        dict(prompt="35 + 24 = 59. Use it. Add in columns.", svg=colc("350", "240", "+", n=3), work=fr("350 + 240 = {B}"), a="590",
             notes="Partners: A says the ones, B writes. 0 + 0 = 0, 5 + 4 = 9, 3 + 2 = 5: 590. “Same digits as 59, one place bigger.”"),
    ],
    youdo=[
        dict(calc=False, stars=1, prompt="I know 2 + 7 = 9. Complete.", work=frs("20 + 70 = {B}", "200 + 700 = {B}"), a="90. 900."),
        dict(stars=1, prompt="Use the bar model. Write 2 subtraction facts.", svg=len_bars([(40, "40"), (30, "30")], "70"),
             work=frs("70 − 40 = {B}", "70 − 30 = {B}"), a="30. 40."),
        dict(stars=2, prompt="15 − 8 = 7. Use it.", work=fr("150 − 80 = {B}") + fr("15 tens − 8 tens = {B} tens"), a="70. 7 tens."),
        dict(stars=2, prompt="What is 8 tens + 5 tens? Circle it.", work=mc(["13", "130", "1,300", "85"]), a="b) 130 (13 tens)"),
        dict(stars=2, prompt="Find the missing numbers.", work=frs("500 + {B} = 900", "{B} − 300 = 400"), a="400. 700."),
        dict(stars=3, prompt="Explain why 325 = 300 + 20 + 5.", svg=base10(3, 2, 5, s=8),
             work=fr("325 has {B} hundreds, {B} tens and {B} ones.") + fr("300 + 20 + 5 shows the same {B}.") ,
             a="3 hundreds, 2 tens, 5 ones. The same number (the same value)."),
        dict(stars=3, prompt="Tiny says 60 + 50 = 1,100. Is Tiny right? Explain.", work=yes_no() + fr("60 + 50 = {B}") + lines(1),
             a="No. 6 tens + 5 tens = 11 tens = 110."),
    ],
    exit=[
        dict(calc=False, wide=True, prompt="I know 6 + 4 = 10. Complete.", work=frs("60 + 40 = {B}", "600 + 400 = {B}"), a="100. 1,000."),
        dict(wide=True, prompt="Use 13 − 6 = 7. Find 130 − 60.", work=fr("130 − 60 = {B}") + fr("I know because 13 tens − 6 tens = {B} tens."), a="70. 7 tens."),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 10 · Make connections"
L["guide_url"] = "https://drive.google.com/file/d/1tn7qvg5QKRwdTyePRezTqy9xEYzZ42G4/view"
L["guide"] = guide(
    one="A known fact gives a family of related facts by scaling the place value and using add and subtract as inverses: “5 ones + 3 ones = 8 ones, so 5 tens + 3 tens = 8 tens.”",
    dnm="the digits stay, the unit changes (ones, tens, hundreds); 11 tens is 110, not 111.",
    model="Base 10 (ones, tens rods, hundred flats) to show the unit; a bar model to hold the fact family.",
    avoid="Calculating every fact from scratch or reaching for the column method. “Add a zero”: say “tens”.",
    strands=[], checks=["8 − 3 = 5.", "100 = 10 tens.", "120 = 100 + 20."],
    gate="if 10 tens = 1 hundred is not secure, the scaling collapses. Build it with base 10 first (10 rods on a flat).",
    vocab=[("fact family", "the facts we get from one fact"), ("inverse", "subtract undoes add"), ("tens", "groups of 10")],
    words=["“If you know 5 + 3 = 8, what else do you know?”", "“Which digits stay the same? Which unit has changed?”",
           "“Say it: 5 tens plus 3 tens is equal to 8 tens.”", "“Use the fact you know to find the missing part.”"],
    routine="Say the known fact → say it in units → scale to tens, then hundreds → turn it round (subtract) → use it.",
    route=["5 + 3 = 8 → 8 tens = 80 → 8 hundreds = 800.", "Bar model 900, 500, 400: the 4 facts.", "83 − 5 = 78, so 830 − 50 = 780."],
    ido_watch=["<b>50 + 60 = 111:</b> “5 tens + 6 tens = 11 tens. 11 tens is 110.”", "<b>Scales only one number:</b> “Both numbers become tens.”"],
    talk="A says the fact in ones. B says it in tens, then hundreds. Swap.",
    wedo_watch=["<b>Calls 50 + 60 = 111 true:</b> “Build 11 tens. What number is it?”", "<b>Lines up 350 + 240 wrongly:</b> “Hundreds under hundreds.”"],
    stuck="Use base 10: lay out 5 rods and 3 rods; count the rods, then say the number.",
    indep="Check every student's first ★ problem within 2 minutes. Base 10 and a place value chart on every table.",
    skip="Protect: scale a known fact to tens and hundreds; write the inverse. Leave ★★★ 8 (Tiny) for fast finishers.",
    exits=["6 + 4 = 10 → 100 and 1,000: scales a known fact.", "13 − 6 = 7 → 130 − 60 = 70 with a reason: derives and explains."],
    show="Show “50 + 60 = 111”. “What went wrong? What is 11 tens?”",
    stems="“___ ones + ___ ones = ___ ones, so ___ tens + ___ tens = ___ tens.” “325 has 3 hundreds, 2 tens and 5 ones.”",
    support="Base 10, a place value chart, part-whole and bar model mats.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: fact family, inverse and tens.",
                      point="One fact gives many facts: the digits stay the same and the unit gets bigger. Subtract undoes add.",
                      ell="Point to the rods: “5 tens and 3 tens make 8 tens.” Frame: “___ tens + ___ tens = ___ tens.”",
                      student="“5 ones + 3 ones = 8 ones, so 5 tens + 3 tens = 8 tens.” Choral, partner, alone.",
                      tier2="Build 5 + 3 with cubes, then with rods. Same count, bigger unit.")
finish_warm(L, [
    wcalc("9 + 6 =", "15", "Add", "fluency"),
    Wm(big("17 − 9 = {B}"), "8", "17 − 9 = ___", "Subtract", "last month"),
    Wm(f'Circle the longer length.{choices(["2 m", "150 cm"])}', "2 m (200 cm)", "Which is longer: 2 m or 150 cm?", "Compare lengths", "last week"),
    Wm(f'Count in 50s. What comes after 150?{fr("{B}")}', "200", "Count in 50s. What comes after 150?", "Count in 50s", "last term"),
], "Counters for box 1; a double ten frame for box 2; a meter stick for box 3; a number line in 50s for box 4.")

N = note
attach(L, {
    "prereq": [
        N("In this problem we subtract within 10.", "8 − 3 = 5: count back 3 from 8.", "Frame: “8 − 3 = 5.”", "Count back on fingers.",
          "Writing 11 (added). Response: “The sign is minus: take away.”", tools=[BAR_PW(8, [3, "?"])]),
        N("In this problem we say how many tens make 100.", "10 tens make 1 hundred.", "Frame: “10 tens = 100.”", "Lay 10 rods on a hundred flat.",
          "Writing 100 tens. Response: “Count the rods on the flat: 10.”", tools=[PV(100)]),
        N("In this problem we find a missing part of 120.", "120 is 100 and 20.", "Frame: “120 = 100 + 20.”", "Base 10: 1 flat and 2 rods.",
          "Writing 2. Response: “2 tens is 20.”", stuck="Gate: if 10 tens = 1 hundred is not secure, build it with base 10 first.", tools=[PV(120)]),
    ],
    "ido": [
        N("In this problem we scale 5 + 3 = 8 to tens and hundreds.", "Same digits, bigger unit: 8 tens = 80, 8 hundreds = 800.", "Frame: “5 tens + 3 tens = 8 tens.”",
          "Base 10: 5 rods and 3 rods, then 5 flats and 3 flats.", "Writing 8 for 50 + 30. Response: “8 what? 8 tens is 80.”",
          steps="1. Say 5 + 3 = 8. 2. Say it in tens: 8 tens. 3. 8 tens = 80. 4. In hundreds: 800.", student="“5 ones + 3 ones = 8 ones, so 5 tens + 3 tens = 8 tens.”",
          tools=[PV(80), PV(800)]),
        N("In this problem we write a fact family from a bar model.", "Whole 900, parts 500 and 400: 2 adds and 2 subtracts.", "Frame: “The whole is ___. The parts are ___ and ___.”",
          "Point: part + part = whole; whole − part = part.", "Writing 900 − 500 = 900. Response: “Whole take away a part leaves the other part.”",
          steps="1. Find the whole: 900. 2. Find the parts: 500, 400. 3. Add the parts 2 ways. 4. Subtract each part from the whole.",
          tools=[BAR_PW(900, [500, 400])]),
        N("In this problem we use 83 − 5 = 78 to find 830 − 50.", "83 tens − 5 tens = 78 tens = 780.", "Frame: “83 tens − 5 tens = 78 tens.”",
          "Place value chart: show 830 as 83 tens.", "Writing 825 or 330. Response: “Both numbers are tens. Use the fact you know.”",
          steps="1. Known: 83 − 5 = 78. 2. Say 830 as 83 tens, 50 as 5 tens. 3. 78 tens = 780.", tools=[PV(830)]),
    ],
    "wedo": [
        N("In this problem we scale 7 + 2 = 9.", "7 tens + 2 tens = 9 tens = 90; 9 hundreds = 900.", "Frame: “7 tens + 2 tens = 9 tens.”",
          "Base 10 rods, then flats.", "Writing 9. Response: “9 tens is 90.”", tools=[PV(90)]),
        N("In this problem we check 3 facts.", "11 tens is 110, so row 1 is false; rows 2 and 3 are true.", "Teach: True = right. False = not right.",
          "Build 50 + 60 with rods: 11 rods = 1 flat and 1 rod.", "Calling 111 true. Response: “11 tens: exchange 10 tens for a hundred. 110.”", tools=[PV(110)]),
        N("In this problem we use 35 + 24 = 59 to add in columns.", "350 + 240: the same digits in tens and hundreds: 590.", "Frame: “35 + 24 = 59, so 350 + 240 = 590.”",
          "Base 10 beside the columns.", "Lining up 240 under the wrong columns. Response: “Hundreds under hundreds.”", tools=[COL("+", 350, 240)]),
    ],
    "youdo": [
        N("In this problem we scale 2 + 7 = 9.", "9 tens = 90; 9 hundreds = 900.", "Frame: “2 tens + 7 tens = 9 tens.”", "Rods, then flats.",
          "Writing 9 or 99. Response: “9 tens is 90.”", steps="1. 2 + 7 = 9. 2. Tens: 90. 3. Hundreds: 900.", tell="“Same digits, bigger unit.”", tools=[PV(900)]),
        N("In this problem we write 2 subtraction facts.", "Whole 70 − part 40 = 30; 70 − 30 = 40.", "Frame: “Whole − part = part.”",
          "Cover one part of the bar with a hand.", "Writing 110 (added). Response: “Start with the whole and take away.”",
          steps="1. The whole is 70. 2. Take away 40: 30. 3. Take away 30: 40.", tell="“Start with the whole.”", tools=[BAR_PW(70, [40, 30])]),
        N("In this problem we use 15 − 8 = 7.", "15 tens − 8 tens = 7 tens = 70.", "Frame: “15 tens − 8 tens = 7 tens.”", "Place value chart: 150 as 15 tens.",
          "Writing 142. Response: “80 is 8 tens, not 8 ones.”", steps="1. Known: 15 − 8 = 7. 2. 150 is 15 tens, 80 is 8 tens. 3. 7 tens = 70.",
          tell="“Use the fact you know. Say it in tens.”", tools=[PV(150)]),
        N("In this problem we choose 8 tens + 5 tens.", "13 tens = 130: b).", "Read the 4 choices aloud.", "13 rods: exchange 10 for a flat.",
          "Circling 13. Response: “13 what? 13 tens.”", steps="1. 8 + 5 = 13. 2. 13 tens. 3. 13 tens = 130. 4. Circle b.", tell="“Look for 13 tens.”", tools=[PV(130)]),
        N("In this problem we find missing numbers with the inverse.", "500 + 400 = 900; 700 − 300 = 400.", "Frame: “The missing part is ___.”",
          "Bar model: whole and parts.", "Writing 1,400 for 500 + ? = 900. Response: “What do we add to 500 to make 900?”",
          steps="1. Find the whole and the part. 2. Use 5 + 4 = 9 and 7 − 3 = 4. 3. Scale to hundreds.", tell="“Draw a bar model.”",
          tools=[BAR_PW(900, [500, "?"]), BAR_PW("?", [300, 400])]),
        N("In this problem we explain 325 = 300 + 20 + 5.", "3 hundreds, 2 tens, 5 ones: each part is a digit's value.", "Frame: “325 has ___ hundreds, ___ tens and ___ ones.”",
          "Base 10: build 325 and point to each part.", "Writing 3, 2, 5 without the values. Response: “3 hundreds is worth 300.”",
          steps="1. Build 325. 2. Count the flats, rods, cubes. 3. Complete the frame. 4. Say: the same number.", tell="“Each digit has a value.”",
          reveals="Explains place value in words (the CCSS test format).", tools=[PV(325)]),
        N("In this problem we check Tiny's answer.", "6 tens + 5 tens = 11 tens = 110, not 1,100.", "Frame: “Tiny is not right because ___.”",
          "Build 11 rods. Exchange 10 for a flat.", "Agreeing with Tiny. Response: “Is 11 tens 1,100?”",
          steps="1. 6 + 5 = 11. 2. 11 tens. 3. 11 tens = 110. 4. Explain.", tell="“Say it in tens first.”", reveals="Scales across 100 correctly.", tools=[PV(110)]),
    ],
    "exit": [
        N("In this problem we scale 6 + 4 = 10.", "10 tens = 100; 10 hundreds = 1,000.", "Read it aloud.", "Allow base 10.",
          "Writing 1,000 for 60 + 40. Note it; reteach tens.", reveals="Scales a known fact across units."),
        N("In this problem we use 13 − 6 = 7 and explain.", "13 tens − 6 tens = 7 tens = 70.", "Read the frame aloud.", "Allow a place value chart.",
          "Writing 124. Note it; reteach saying numbers in tens.", reveals="Derives a related fact and explains it."),
    ],
})

L["student_intro"] = "In this lesson we will use a fact we know to find facts with tens and hundreds."


# ---- 27 Nov (new design): Visual / concrete support card on every problem; warm-up wording and tools (pre-loaded)
from defs._yb34s import S, add_support, warm_guides, BUN
from defs._yb34 import CONV, NL


def fact(a, b, op="+"):
    """support for: I know a op b, so a tens op b tens and a hundreds op b hundreds."""
    r = a + b if op == "+" else a - b
    w = "and" if op == "+" else "take away"
    return S([f"Make {a} {w} {b} with cubes: {r}.", f"Make the same with rods: {a} tens {w} {b} tens = {r} tens = {r * 10}.",
              f"Then with hundred flats: {r} hundreds = {r * 100:,}."],
             [f"Draw {a} {'+' if op == '+' else '−'} {b} = {r} 3 times: dots, sticks, squares.", "Write ones, tens, hundreds under each row."],
             f"“Same digits, bigger unit: {r} ones, {r} tens, {r} hundreds.”", [PV(r * 10), PV(r * 100)])


add_support(L, {
    "prereq": [
        S(["Make 8 cubes. Take away 3.", "Count what is left: 5."], ["Draw 8 dots. Cross out 3.", "Count the rest: 5."], "“8 take away 3 is 5.”",
          [BAR_PW(8, [3, "?"]), {"k": "tenframe", "count": 8}]),
        S(["Lay 10 rods on a hundred flat.", "They cover it: 10 tens = 100."], ["Draw a hundred square. Split it into 10 rows.", "Each row is 1 ten."],
          "“10 tens make 100.”", [PV(100), BUN(100)]),
        S(["Build 120 with 1 flat and 2 rods.", "Take away the flat: 2 rods = 20 is left."], ["Draw a part-whole model: 120 at the top, 100 and ? below."],
          "“120 is 100 and 20.”", [PV(120), {"k": "partwhole", "whole": 120, "parts": [100, "?"]}]),
    ],
    "ido": [fact(5, 3),
            S(["Build 500 and 400 with hundred flats.", "Put them together: 9 flats = 900.", "Take 5 flats away: 4 flats = 400."], ["Draw the bar model: 900 on top, 500 and 400 below.", "Cover one part: the other part is left."],
              "“The parts make the whole. Take a part away: the other part is left.”", [BAR_PW(900, [500, 400]), PV(900)]),
            S(["Build 83 with rods and cubes. Take away 5 cubes: 78.", "Build 830 with flats and rods. Take away 5 rods: 780."], ["Write 83 − 5 = 78.", "Under it: 83 tens − 5 tens = 78 tens = 780."],
              "“83 − 5 = 78, so 83 tens − 5 tens = 78 tens.”", [PV(830), PV(780)])],
    "wedo": [fact(7, 2),
             S(["Row 1: 5 rods and 6 rods = 11 rods = 110, not 111.", "Row 2: 7 rods take away 3 rods = 4 rods = 40.", "Row 3: 9 flats take away 4 flats = 5 flats = 500."],
               ["Write each row in tens or hundreds: 5 tens + 6 tens = 11 tens.", "Check each answer."], "“Say it in tens. Then check.”", [PV(110), PV(500)]),
             S(["Build 350 and 240 with base 10.", "Put them together: 5 flats, 9 rods, 0 ones = 590."], ["Write 35 + 24 = 59.", "Under it: 35 tens + 24 tens = 59 tens = 590."],
               "“35 + 24 = 59, so 350 + 240 = 590.”", [COL("+", 350, 240), PV(590)])],
    "youdo": [fact(2, 7),
              S(["Make a tower of 7 cubes: 4 red, 3 blue.", "Take the red away: 3 left. Take the blue away: 4 left.", "Now say it in tens: 70 − 40 = 30, 70 − 30 = 40."],
                ["Cover the 40 part of the bar: 30 is left.", "Cover the 30 part: 40 is left."], "“Whole take away a part is the other part.”", [BAR_PW(70, [40, 30]), PV(70)]),
              fact(15, 8, "−"),
              S(["Lay out 8 rods, then 5 more rods.", "Count the rods: 13 tens. Swap 10 rods for a flat: 130."], ["Draw 8 sticks and 5 sticks.", "Circle 10 sticks: 1 hundred. 3 tens left: 130."],
                "“13 tens is 130.”", [BUN(130), PV(130)]),
              S(["Use 5 + 4 = 9: build 500 and 400 with flats: 900.", "Use 7 − 3 = 4: 7 flats take away 3 flats: 400."], ["Draw a bar of 900: 500 and ?", "Draw a bar of ?: 300 and 400."],
                "“5 + 4 = 9, so 500 + 400 = 900.”", [BAR_PW(900, [500, "?"]), BAR_PW("?", [300, 400])]),
              S(["Build 325 with 3 flats, 2 rods and 5 cubes.", "Put each set on a card: 300, 20, 5."], ["Draw the place value chart: 3, 2, 5.", "Write 300 + 20 + 5 under it."],
                "“3 hundreds, 2 tens and 5 ones is 325.”", [PV(325), {"k": "partwhole", "whole": 325, "parts": [300, 20, 5]}]),
              S(["Lay 6 rods and 5 rods. Count: 11 rods.", "Swap 10 rods for a flat: 1 flat and 1 rod = 110."], ["Write 6 tens + 5 tens = 11 tens.", "11 tens = 110, not 1,100."],
                "“11 tens is 110.”", [BUN(110), PV(110)]),
              ],
    "exit": [fact(6, 4),
             fact(13, 6, "−")],
})

warm_guides(L, [
    dict(intro="In this box we add 9 and 6.", steps=["Make 10: 9 + 1 = 10.", "6 is 1 and 5.", "10 + 5 = 15."],
         point="Make 10 first: 9 + 6 = 10 + 5 = 15.", ell="Frame: “9 + 6 = 15.”", tier2="Fill a ten frame with 9 counters. Add 6.",
         watch="Writing 14. Response: “Count the counters again.”", tools=[{"k": "tenframe", "count": 9, "count2": 6, "frames": 2}],
         support=S(["Put 9 counters in a ten frame and 6 in the next.", "Move 1 counter to fill the first frame: 10 and 5."], ["Draw 2 ten frames.", "Fill the first. Count: 15."],
                   "“Make 10 first.”", [{"k": "tenframe", "count": 9, "count2": 6, "frames": 2}])),
    dict(intro="In this box we subtract 9 from 17.", steps=["Take 7 to get to 10.", "Take 2 more: 8.", "Write 8."],
         point="17 − 9: take 7 to make 10, then 2 more: 8.", ell="Frame: “17 − 9 = 8.”", tier2="Make 17 on a double ten frame. Take 9 away.",
         watch="Writing 26 (added) or 12. Response: “Minus: take away. Count what is left.”", tools=[{"k": "tenframe", "count": 17, "frames": 2}, NL(0, 20, 1, marks=[8, 17])],
         support=S(["Make 17 with counters: a full ten frame and 7.", "Take away 7, then 2 more. Count: 8."], ["Draw a number line. Start at 17.", "Jump back 7 to 10, then 2 to 8."],
                   "“Back to 10 first.”", [{"k": "tenframe", "count": 17, "frames": 2}, NL(0, 20, 1, marks=[8, 17])])),
    dict(intro="In this box we compare 2 m and 150 cm.", steps=["Change 2 m to cm: 200 cm.", "Compare 200 cm and 150 cm.", "Circle 2 m."],
         point="2 m = 200 cm, and 200 cm is longer than 150 cm.", ell="Frame: “2 m is longer than 150 cm.”", tier2="Lay 2 meter sticks next to 150 cm of string.",
         watch="Circling 150 cm (150 is bigger than 2). Response: “Same unit first.”", tools=[CONV("m-cm", [1, 2])],
         support=S(["Lay 2 meter sticks end to end.", "Lay 150 cm of string next to them: shorter."], ["Draw a bar of 200 cm and a bar of 150 cm.", "The 2 m bar is longer."],
                   "“Same unit, then compare.”", [CONV("m-cm", [1, 2])])),
    dict(intro="In this box we count in 50s.", steps=["Say 50, 100, 150.", "Add 50 more.", "Write 200."],
         point="Counting in 50s: each number is 50 more. 150 + 50 = 200.", ell="Frame: “After 150 comes 200.”", tier2="Count 50 dh coins in 50s.",
         watch="Writing 160. Response: “We count in 50s, not 10s.”", tools=[NL(0, 300, 50)],
         support=S(["Count 50 dh coins: 50, 100, 150, 200 dh."], ["Draw a number line in 50s.", "Jump from 150 to the next mark: 200."],
                   "“50 more each time.”", [NL(0, 300, 50), {"k": "coins", "coins": [50, 50, 50, 50], "total": True}])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The place value chart first, then base-ten blocks, then the bar model.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 9, "count2": 6, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [9, 6], "answer": 15}, {"k": "rekenrek", "beads": 20, "show": 15}],
        [{"k": "tenframe", "count": 17, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "marks": [8, 17]}, {"k": "partwhole", "whole": 17, "parts": [9, "?"], "answer": 8}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}],
        [{"k": "numberline", "from": 0, "to": 300, "step": 50}, {"k": "coins", "coins": [50, 50, 50, 50], "total": True}],
    ],
    "prereq": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [3, "?"]}, {"k": "partwhole", "whole": 8, "parts": [3, "?"], "answer": 5}, {"k": "tenframe", "count": 8}],
        [{"k": "pvchart", "digits": 100, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 100, "op": "show"}, {"k": "bundles", "tens": 10, "ones": 0}],
        [{"k": "pvchart", "digits": 120, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 120, "op": "show"}, {"k": "barmodel", "mode": "partwhole", "whole": 120, "parts": [100, "?"]}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": 80, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 80, "op": "show"}, {"k": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 900, "parts": [500, 400]}, {"k": "pvchart", "digits": 900, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 900, "op": "show"}],
        [{"k": "pvchart", "digits": 830, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 83, "b": 5, "op": "-"}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": 90, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 90, "op": "show"}, {"k": "partwhole", "whole": "?", "parts": [7, 2], "answer": 9}],
        [{"k": "pvchart", "digits": 110, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 110, "op": "show"}],
        [{"k": "column", "op": "+", "a": 350, "b": 240, "mode": "steps"}, {"k": "pvchart", "digits": 590, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 35, "b": 24, "op": "+"}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": 900, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 900, "op": "show"}, {"k": "partwhole", "whole": "?", "parts": [2, 7], "answer": 9}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 70, "parts": [40, 30]}, {"k": "pvchart", "digits": 70, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 70, "op": "show"}],
        [{"k": "pvchart", "digits": 150, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 150, "op": "show"}, {"k": "partwhole", "whole": 15, "parts": [8, "?"], "answer": 7}],
        [{"k": "pvchart", "digits": 130, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 130, "op": "show"}, {"k": "bundles", "tens": 13, "ones": 0}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 900, "parts": [500, "?"]}, {"k": "partwhole", "whole": 900, "parts": [500, "?"]}],
        [{"k": "pvchart", "digits": 325, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 325, "op": "show"}, {"k": "barmodel", "mode": "partwhole", "whole": 325, "parts": [300, 20, 5]}],
        [{"k": "pvchart", "digits": 110, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 60, "b": 50, "op": "+"}, {"k": "bundles", "tens": 11, "ones": 0}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": 100, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 100, "op": "show"}, {"k": "partwhole", "whole": "?", "parts": [6, 4], "answer": 10}],
        [{"k": "pvchart", "digits": 70, "cols": ["H", "T", "O"]}, {"k": "base10", "a": 70, "op": "show"}, {"k": "bundles", "tens": 7, "ones": 0}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "count2": 6, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [9, 6], "answer": 15}),
        ({"k": "tenframe", "count": 17, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "marks": [8, 17]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}]),
        ({"k": "coins", "coins": [50, 50, 50, 50], "total": True}, {"k": "numberline", "from": 0, "to": 300, "step": 50}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 8}, {"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [3, "?"]}),
        ([{"k": "base10", "a": 100, "op": "show"}, {"k": "pvchart", "digits": 100}], {"k": "pvchart", "digits": 100, "cols": ["H", "T", "O"]}),
        ([{"k": "base10", "a": 120, "op": "show"}, {"k": "pvchart", "digits": 120}], {"k": "partwhole", "whole": 120, "parts": [100, "?"]}),
    ],
    "ido": [
        ([{"k": "base10", "a": 80, "op": "show"}, {"k": "pvchart", "digits": 80}], {"k": "bundles", "tens": 8, "ones": 0}),
        ([{"k": "base10", "a": 900, "op": "show"}, {"k": "pvchart", "digits": 900}], {"k": "barmodel", "mode": "partwhole", "whole": 900, "parts": [500, 400]}),
        ([{"k": "base10", "a": 83, "b": 5, "op": "-"}, {"k": "bundles", "tens": 8, "ones": 3}], {"k": "pvchart", "digits": 830, "cols": ["H", "T", "O"]}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 90, "op": "show"}, {"k": "pvchart", "digits": 90}], {"k": "bundles", "tens": 9, "ones": 0}),
        ([{"k": "base10", "a": 110, "op": "show"}, {"k": "pvchart", "digits": 110}], {"k": "pvchart", "digits": 110, "cols": ["H", "T", "O"]}),
        ([{"k": "base10", "a": 35, "b": 24, "op": "+"}, {"k": "bundles", "tens": 3, "ones": 5}], {"k": "column", "op": "+", "a": 350, "b": 240, "mode": "steps"}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 900, "op": "show"}, {"k": "pvchart", "digits": 900}], {"k": "bundles", "tens": 9, "ones": 0}),
        ([{"k": "base10", "a": 70, "op": "show"}, {"k": "bundles", "tens": 7, "ones": 0}], {"k": "barmodel", "mode": "partwhole", "whole": 70, "parts": [40, 30]}),
        ([{"k": "base10", "a": 150, "op": "show"}, {"k": "pvchart", "digits": 150}], {"k": "bundles", "tens": 7, "ones": 0}),
        ([{"k": "base10", "a": 130, "op": "show"}, {"k": "pvchart", "digits": 130}], {"k": "bundles", "tens": 13, "ones": 0}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 900, "parts": [500, "?"]}, {"k": "partwhole", "whole": 900, "parts": [500, "?"]}),
        ([{"k": "base10", "a": 325, "op": "show"}, {"k": "pvchart", "digits": 325}], {"k": "pvchart", "digits": 325, "cols": ["H", "T", "O"]}),
        ([{"k": "base10", "a": 60, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 60}], {"k": "bundles", "tens": 11, "ones": 0}),
    ],
    "exit": [
        ([{"k": "base10", "a": 100, "op": "show"}, {"k": "pvchart", "digits": 100}], {"k": "pvchart", "digits": 100, "cols": ["H", "T", "O"]}),
        ([{"k": "base10", "a": 70, "op": "show"}, {"k": "pvchart", "digits": 70}], {"k": "bundles", "tens": 7, "ones": 0}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 6 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 9, 'count2': 6, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 17 − 9 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 17, 'frames': 2}),
        dict(mode='hold_up', card='word', prompt='Show the card: 2 m or 150 cm?', choices=['2 m', '150 cm'], answer='2 m', correct_when='Shows 2 m: 2 m (200 cm)', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [1, 2]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[100, 200, 300], answer=200, correct_when='Shows 200 (number cards, arrow cards or base ten): 200', tool={'k': 'numberline', 'from': 0, 'to': 300, 'step': 50}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 8 − 3 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 8, 'parts': [3, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many tens make 100 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 tens (fingers or the 10 card): 10 tens', tool={'k': 'pvchart', 'digits': 100, 'cols': ['H', 'T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'pvchart', 'digits': 120, 'cols': ['H', 'T', 'O']}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 500 + 300 with your number cards.', choices=[700, 800, 900], answer=800, correct_when='Shows 800 (number cards, arrow cards or base ten): 80 (8 tens). 800 (8 hundreds).', tool={'k': 'pvchart', 'digits': 80, 'cols': ['H', 'T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 500 + 400 with your number cards.', choices=[800, 900, 1000], answer=900, correct_when='Shows 900 (number cards, arrow cards or base ten): 900. 400. (Also 400 + 500 = 900 and 900 − 400 = 500.)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 900, 'parts': [500, 400]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 830 − 50 with your number cards.', choices=[770, 780, 790], answer=780, correct_when='Shows 780 (number cards, arrow cards or base ten): 780', tool={'k': 'pvchart', 'digits': 830, 'cols': ['H', 'T', 'O']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 700 + 200 with your number cards.', choices=[800, 900, 1000], answer=900, correct_when='Shows 900 (number cards, arrow cards or base ten): 90. 900.', tool={'k': 'pvchart', 'digits': 90, 'cols': ['H', 'T', 'O']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False (5 tens + 6 tens = 11 tens = 110). True. True.', tool={'k': 'pvchart', 'digits': 110, 'cols': ['H', 'T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 350 + 240 with your number cards.', choices=[580, 590, 600], answer=590, correct_when='Shows 590 (number cards, arrow cards or base ten): 590', tool={'k': 'pvchart', 'digits': 590, 'cols': ['H', 'T', 'O']}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 200 + 700 with your number cards.', choices=[800, 900, 1000], answer=900, correct_when='Shows 900 (number cards, arrow cards or base ten): 90. 900.', tool={'k': 'pvchart', 'digits': 900, 'cols': ['H', 'T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 70 − 40 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30. 40.', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 70, 'parts': [40, 30]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 150 − 80 with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70. 7 tens.', tool={'k': 'pvchart', 'digits': 150, 'cols': ['H', 'T', 'O']}),
        dict(mode='tap', card='number', prompt='Point to the right answer.', choices=[13, 130, 1300, 85], answer=130, correct_when='Points to or taps 130: b) 130 (13 tens)', tool={'k': 'pvchart', 'digits': 130, 'cols': ['H', 'T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [399, 400, 401], 'answer': 400, 'card': 'number'}, {'prompt': '400 and ___.', 'choices': [699, 700, 701], 'answer': 700, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 400. 700.', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 900, 'parts': [500, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ hundreds.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '___ tens.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '___ ones.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 3 hundreds, 2 tens, 5 ones (or holds up the number cards): 3 hundreds, 2 tens, 5 ones. The same number (the same value).', tool={'k': 'pvchart', 'digits': 325, 'cols': ['H', 'T', 'O']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 6 tens + 5 tens = 11 tens = 110.', tool={'k': 'pvchart', 'digits': 110, 'cols': ['H', 'T', 'O']}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 600 + 400 with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 100. 1,000.', tool={'k': 'pvchart', 'digits': 100, 'cols': ['H', 'T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 130 − 60 with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70. 7 tens.', tool={'k': 'pvchart', 'digits': 70, 'cols': ['H', 'T', 'O']}),
    ],
})
