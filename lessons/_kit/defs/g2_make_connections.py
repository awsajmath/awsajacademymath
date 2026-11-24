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
    Wm(big("3 × 7 = {B}"), "21", "3 × 7 = ___", "3 times table", "last month"),
    Wm(f'Circle the longer length.{choices(["2 m", "150 cm"])}', "2 m (200 cm)", "Which is longer: 2 m or 150 cm?", "Compare lengths", "last week"),
    Wm(f'Count in 50s. What comes after 150?{fr("{B}")}', "200", "Count in 50s. What comes after 150?", "Count in 50s", "last term"),
], "Counters for box 1; a 3 times table chart for box 2; a meter stick for box 3; a number line in 50s for box 4.")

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
