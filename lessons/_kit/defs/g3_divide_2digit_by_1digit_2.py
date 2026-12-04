"""G3 · Divide a 2-digit number by a 1-digit number (2) (G3 W18).
Sources: WRM Year 4 Spring Block 1 (Multiplication and division B) Step 12 teaching slides, worksheet, TA pre-teach,
answers, true or false and its Guide D teaching guide (Curriculum Hub). This step adds remainders. Pictures are
redrawn: cubes in circled equal groups with the ones left over apart (defs/_yb39.groups), a Tens | Ones chart with
one row per group (defs/_yb08.share) and a "Left over" box beside it, and a part-whole model with ÷ on each part.
No formal short division (WRM: not yet)."""
from defs._yb39 import (BOX, big, fr, vis, groups, rem_box, share, share1, pwd, row, choices, mc, tf_rows, done, guide, C, Wb,
                        COL_T, EQG_T, MC_T, PV_T, PW_T, padx)
from defs._w07_g3 import clock

RB = f"{BOX} r {BOX}"
SH = lambda g, t, o, rt=0, ro=0: row(share1(g, t, o), rem_box(rt, ro, r=16), gap=26)
HT = ("T", "O")

L = dict(
    id="G3_Divide_2digit_by_1digit_2", warm_h=30, check_h=48,
    tools=["equalgroups", "pvchart", "partwhole", "multchart", "column"],
    grade="Grade 3",
    title="Divide a 2-digit number by a 1-digit number (2)",
    ican="I can divide a 2-digit number and say the remainder: the amount left over.",
    ccss="3.OA.B.5, 4.NBT.B.6",
    wrm="WRM Year 4 · Spring Block 1 · Step 12",
    student_intro="In this lesson we will divide when it does not share equally. What is left over is the remainder.",
    warm4=[
        C("8 × 7 =", "56", "Multiply", "fluency"),
        Wb(f'Circle the improper fraction.{choices(["3/4", "5/4", "1/4"])}', "5/4", "Which is the improper fraction: 3/4, 5/4 or 1/4?", "Fractions", "last month"),
        C("2,345 + 1,236 =", "3,581", "Add", "last term"),
        Wb(f'Write the time.{vis(clock(9, 40, r=70))}{big(f"{BOX} : {BOX}")}', "9:40", "What time does the clock show?", "Time", "last term"),
    ],
    prereq=[
        dict(q=f'72 ÷ 3 = ? Circle.{choices(["23", "24", "69"])}', a="24", slide="72 ÷ 3 = ? 23, 24 or 69?", calc=False),
        dict(q=f'Exchange 1 ten.{big(f"1 ten = {BOX} ones")}', a="10", slide="1 ten = ___ ones"),
        dict(q=f'Partition 73.{big(f"73 = 60 + {BOX}")}', a="13", slide="73 = 60 + ___"),
    ],
    intro=dict(
        vocab=[("remainder", "the amount left over"), ("exchange", "swap 1 ten for 10 ones"), ("divisor", "the number we divide by")],
        svg=groups(16, 5),
        rule="Make equal groups. What is left over is the remainder. The remainder is always less than the divisor.",
        stem="___ ÷ ___ = ___ remainder ___.",
    ),
    ido=[
        dict(prompt="Put 16 cubes in groups of 5.", svg=groups(16, 5), work=fr(f"16 ÷ 5 = {RB}"),
             a="3 groups of 5, 1 left over. 16 ÷ 5 = 3 r 1.",
             notes="SAY: “Make groups of 5: 1, 2, 3 groups. 1 cube is left over. It cannot make another group of 5.” “That is the remainder.” Write 16 ÷ 5 = 3 r 1. Say: “3 remainder 1.”"),
        dict(prompt="Share 73 into 3 equal rows.", svg=SH(3, 2, 4, 0, 1), work=fr(f"73 ÷ 3 = {RB}"),
             a="7 tens: 2 in each row, 1 ten left. Exchange: 13 ones, 4 in each row, 1 left. 24 r 1.",
             notes="SAY: “Share the tens: 2 tens in each row. 1 ten is left. Exchange it for 10 ones.” “13 ones: 4 in each row. 1 one is left over.” One row is 24. 73 ÷ 3 = 24 r 1."),
        dict(prompt="Find 87 ÷ 4. Use the part-whole model.", svg=pwd(87, [80, 7], 4, res=("20", "1 r 3"), show_eq=False), work=fr(f"87 ÷ 4 = {RB}"),
             a="80 ÷ 4 = 20. 7 ÷ 4 = 1 r 3. 87 ÷ 4 = 21 r 3.",
             notes="SAY: “87 = 80 + 7. 80 ÷ 4 = 20. 7 ÷ 4 = 1 group of 4 and 3 left over.” “20 + 1 = 21, remainder 3.” ASK: “Is 3 less than 4?” (Yes, so we are done.)"),
    ],
    wedo=[
        dict(prompt="Put 23 cubes in groups of 4.", svg=groups(23, 4), work=fr(f"23 ÷ 4 = {RB}"), a="5 r 3",
             notes="Partners count the groups: 5. Point to the cubes left over: 3. “23 ÷ 4 = 5 r 3.” ASK: “Can 3 make another group of 4?”"),
        dict(wide=True, prompt="Share 58 into 3 equal rows.", svg=SH(3, 1, 9, 0, 1), work=fr(f"58 ÷ 3 = {RB}"), a="19 r 1",
             notes="ASK: “5 tens into 3 rows?” (1 each, 2 left.) “Exchange 2 tens: 20 ones + 8 = 28 ones.” 28 ones: 9 in each row, 1 left. 19 r 1."),
        dict(wide=True, prompt="Tiny says, “56 ÷ 4 has remainder 2, because 6 ÷ 4 = 1 r 2.” Do you agree?",
             svg=SH(4, 1, 4), work=choices(["Agree", "Disagree"]) + fr(f"56 ÷ 4 = {BOX}"),
             a="Disagree. 1 ten is left: exchange it. 16 ones ÷ 4 = 4. 56 ÷ 4 = 14, no remainder.",
             notes="ASK: “What did Tiny do with the ten left over?” (Nothing.) SAY: “Exchange it: 16 ones. 4 in each row. No remainder.” 14."),
        dict(prompt="We divide by 4. What is the greatest remainder? Circle.", work=choices(["3", "4", "5"]),
             a="3. A remainder of 4 or more makes another group of 4.",
             notes="ASK: “If 4 are left, what can we do?” (Make 1 more group.) “So the remainder is always less than 4: 0, 1, 2 or 3.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Put 17 cubes in groups of 5.", svg=groups(17, 5), work=fr(f"17 ÷ 5 = {RB}"), a="3 r 2"),
        dict(stars=1, wide=True, prompt="Share 79 into 3 equal rows.", svg=SH(3, 2, 6, 0, 1), work=fr(f"79 ÷ 3 = {RB}"), a="26 r 1"),
        dict(stars=1, prompt="Find the answer.", work=big("65 ÷ 2 ="), calc=True, a="32 r 1"),
        dict(stars=2, prompt="Find 74 ÷ 3. Complete the part-whole model.", svg=pwd(74, [60, 14], 3), work="", a="20 and 4 r 2: 24 r 2"),
        dict(stars=2, prompt="Find the answer.", work=big("89 ÷ 4 ="), calc=True, a="22 r 1"),
        dict(stars=2, prompt="50 ÷ 6 = ? Circle the answer.", work=mc(["8 r 2", "7 r 8", "8 r 1", "9"]), a="a) 8 r 2"),
        dict(stars=3, prompt="Annie has 75 eggs. A box holds 6 eggs. How many boxes can Annie fill? How many eggs are left over?", work=True,
             a="75 ÷ 6 = 12 r 3. 12 full boxes, 3 eggs left over."),
        dict(stars=3, prompt="True or false? Circle.", work=tf_rows("29 ÷ 4 = 7 r 1", "38 ÷ 5 = 6 r 8"), a="True. False (38 ÷ 5 = 7 r 3)."),
    ],
    exit=[
        dict(wide=True, prompt="Find the answer.", work=big("47 ÷ 3 ="), calc=True, a="15 r 2"),
        dict(wide=True, prompt="Sara has 50 dates. 6 dates fit in a box. How many boxes can Sara fill?", work=fr(f"{BOX} full boxes"),
             a="8 full boxes (50 ÷ 6 = 8 r 2)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 12 · Divide a 2-digit number by a 1-digit number (2)"
L["guide_url"] = "https://drive.google.com/file/d/1gwgnVJBwVJBizao4-75o-PxSIf6iX47U/view"
L["guide"] = guide(
    one="A 2-digit number does not always divide equally: share the tens, exchange a leftover ten for 10 ones, share the ones, and what is left is the remainder: “___ ÷ ___ = ___ remainder ___.”",
    dnm="The remainder is always less than the divisor. A leftover TEN is exchanged, never left as the remainder.",
    model="Cubes in equal groups (16 ÷ 5), then place value counters in a Tens | Ones chart with a Left over box; part-whole into friendly multiples.",
    avoid="Short division (bus stop). A remainder as big as, or bigger than, the divisor. Dividing each digit without exchanging.",
    rotate="multiply facts (fluency), improper fractions (last month), adding 4-digit numbers (last term), time (last term)",
    checks=["72 ÷ 3 = 24 (no remainder).", "1 ten = 10 ones.", "73 = 60 + 13."],
    gate="if sharing tens then exchanging the spare ten is not secure, stay on the chart: 72 ÷ 3 first, then 73 ÷ 3 so only the leftover changes.",
    vocab=[("remainder", "the amount left over"), ("exchange", "swap 1 ten for 10 ones"), ("divisor", "the number we divide by")],
    words=["“Share the tens first. Any left over?”", "“One ten is left: exchange it for ten ones. Now share the ones.”",
           "“What is left over? That is the remainder.”", "“Can the remainder be as big as the number you divided by?”"],
    routine="Read it, model it (share and exchange), say the structure, solve it, justify the remainder.",
    route=["16 ÷ 5 with cubes: 3 r 1.", "73 ÷ 3 on the chart: exchange 1 ten, 24 r 1.", "87 ÷ 4 part-whole: 20 and 1 r 3, 21 r 3."],
    ido_watch=["<b>Remainder bigger than the divisor:</b> “Can you make one more group?”", "<b>Starts with the ones:</b> “For dividing we start with the tens.”"],
    talk="Partner A shares the counters, partner B points to what is left and says the stem. Swap.",
    wedo_watch=["<b>Tiny's error (56 ÷ 4 r 2):</b> “What happened to the ten left over? Exchange it.”", "<b>Remainder 4 when dividing by 4:</b> “4 makes another group.”"],
    stuck="No-remainder case first (72 ÷ 3), then change one digit (73 ÷ 3). Forced choice: “Another whole group, or left over?”",
    indep="Check every student's first ★ problem within 2 minutes. Cubes, place value counters and a Tens | Ones chart on the tables.",
    skip="Protect: share tens, exchange, share ones, name the remainder (★). Leave the ★★★ eggs problem until the chart method is secure.",
    exits=["47 ÷ 3 = 15 r 2. Shows: shares, exchanges and names the remainder.", "50 dates in boxes of 6: 8 full boxes. Shows: uses the remainder in a story."],
    show="Tiny says: “37 ÷ 5 = 6 r 7.” “Do you agree?” (No: 7 makes another group of 5. 7 r 2.)",
    stems="“___ ÷ ___ = ___ remainder ___.” “I exchange 1 ten for 10 ones.” “I partitioned ___ into ___ and ___.”",
    support="Cubes, place value counters, a Tens | Ones chart, a multiplication chart.",
)

for p, g in zip(L["prereq"], [
    dict(intro="In this problem we divide with no remainder.", point="72 ÷ 3: 6 tens share 2 each, 12 ones share 4 each: 24.", ell="Frame: “72 ÷ 3 = ___.”",
         tier2="Share counters on a chart.", watch="Circling 69 (72 − 3). Response: “÷ means share equally.”", stuck="Gate: re-run the instructional assistant pre-teach with 72 ÷ 3.",
         tools=[PV_T(72, HT), EQG_T(3, 24)]),
    dict(intro="In this problem we exchange 1 ten.", point="1 ten = 10 ones: this is the exchange we use today.", ell="Gesture: swap one hand for ten fingers.",
         tier2="Swap a ten counter for 10 ones.", watch="Writing 1. Response: “Count the ones in a ten.”", tools=[PV_T(10, HT)]),
    dict(intro="In this problem we partition 73.", point="73 = 60 + 13: both parts are in the 3 times table.", ell="Frame: “73 is 60 and ___.”",
         tier2="Build 73; swap 1 ten for ones.", watch="Writing 3. Response: “60 + 3 is 63. We need 73.”", tools=[PW_T(73, [60, 13])]),
]): p["g"] = g
for p, g in zip(L["ido"], [
    dict(intro="In this problem we put 16 cubes in groups of 5.", point="3 full groups of 5 use 15 cubes; 1 is left over and cannot make a group. That is the remainder.",
         steps=["Make a group of 5.", "Make more groups: 3.", "1 cube is left over.", "Write 16 ÷ 5 = 3 r 1."],
         say="“What is left over? That is the remainder.”", student="“16 ÷ 5 = 3 remainder 1.”",
         ell="Pre-teach “remainder” = left over. Hold up the 1 cube.", tier2="Real cubes, then the picture.",
         watch="Writing 3 only. Response: “Point to what is left. Write it as r 1.”", tools=[EQG_T(3, 5, 1)]),
    dict(intro="In this problem we share 73 into 3 rows.", point="The leftover ten is exchanged and shared; only the 1 one is left. One row shows the answer: 24.",
         steps=["Share 7 tens: 2 in each row. 1 ten left.", "Exchange it: 13 ones.", "Share 13 ones: 4 in each row. 1 left.", "24 r 1."],
         say="“One ten is left. Exchange it for ten ones.”", student="“7 tens shared into 3 groups is 2 tens, with 1 ten left.”",
         ell="Gesture: swap.", tier2="Real counters; physically exchange the ten.", watch="Writing 23 r 4 (no exchange). Response: “Exchange the ten first.”",
         tools=[PV_T(73, HT), EQG_T(3, 24, 1), COL_T("÷", "73", "3")]),
    dict(intro="In this problem we divide 87 by 4 with a part-whole model.", point="80 and 7: 80 ÷ 4 = 20 and 7 ÷ 4 = 1 r 3, so 21 r 3.",
         steps=["87 = 80 + 7.", "80 ÷ 4 = 20.", "7 ÷ 4 = 1 r 3.", "21 r 3."],
         say="“Is the remainder less than 4?”", student="“87 ÷ 4 = 21 remainder 3.”",
         ell="Frame: “___ ÷ 4 = ___ remainder ___.”", tier2="Multiplication chart, column 4.", watch="Writing 21 r 7. Response: “7 has one more group of 4.”",
         tools=[PW_T(87, [80, 7]), MC_T(4)]),
]): p["g"] = g
for p, g in zip(L["wedo"], [
    dict(intro="In this problem we put 23 cubes in groups of 4.", point="5 groups use 20; 3 are left: 5 r 3.",
         steps=["Count the groups: 5.", "Count the cubes left: 3.", "23 ÷ 4 = 5 r 3."],
         ell="Partners say the stem.", tier2="Real cubes.", watch="Writing 5 r 23. Response: “Count only the cubes outside the groups.”", tools=[EQG_T(5, 4, 3)]),
    dict(intro="In this problem we share 58 into 3 rows.", point="2 tens are left: exchange them for 20 ones. 28 ones: 9 each, 1 left.",
         steps=["5 tens: 1 in each row, 2 left.", "Exchange: 28 ones.", "9 in each row, 1 left.", "19 r 1."],
         ell="Frame: “I exchange ___ tens for ___ ones.”", tier2="Count the exchanged ones aloud.", watch="Forgets the 8 ones (20 ones). Response: “Add the ones you had.”",
         tools=[PV_T(58, HT), COL_T("÷", "58", "3")]),
    dict(intro="In this problem we check Tiny.", point="The leftover ten must be exchanged: 16 ones share into 4 rows exactly. No remainder.",
         steps=["5 tens: 1 in each row, 1 ten left.", "Exchange: 16 ones.", "16 ÷ 4 = 4.", "14. Disagree."],
         ell="Frame: “I disagree because ___.”", tier2="Swap the ten for 10 ones and share.", watch="Agreeing. Response: “Can 10 ones be shared? Try it.”",
         tools=[PV_T(56, HT), EQG_T(4, 14)]),
    dict(intro="In this problem we find the greatest remainder.", point="Dividing by 4, a remainder of 4 makes another group, so the greatest is 3.",
         steps=["Try 4 left: that is a group.", "So the remainder must be less than 4.", "Circle 3."],
         ell="Frame: “The remainder is less than ___.”", tier2="Cubes: make 4 left, then group them.", watch="Circling 5. Response: “5 is more than a group of 4.”",
         tools=[EQG_T(2, 4, 3)]),
]): p["g"] = g
for p, g in zip(L["youdo"], [
    dict(intro="In this problem we put 17 cubes in groups of 5.", point="3 groups of 5, 2 left: 3 r 2.",
         steps=["1. Count the groups: 3.", "2. Count the cubes left over: 2.", "3. Write 3 r 2."], tell="“Left over cubes are outside the groups.”",
         ell="Frame: “17 ÷ 5 = ___ remainder ___.”", tier2="Real cubes.", watch="Writing 2 r 3. Response: “Groups first, then left over.”", tools=[EQG_T(3, 5, 2)]),
    dict(intro="In this problem we read the sharing chart for 79 ÷ 3.", point="One row is 2 tens 6 ones = 26; 1 is left: 26 r 1.",
         steps=["1. Read one row: 2 tens and 6 ones.", "2. One row is 26.", "3. Left over: 1.", "4. 26 r 1."], tell="“Read ONE row. Then the Left over box.”",
         ell="Frame: “One row is ___.”", tier2="Cover all but one row.", watch="Writing 79. Response: “Read one row only.”", tools=[PV_T(79, HT), EQG_T(3, 26, 1)]),
    dict(intro="In this problem we find 65 ÷ 2 on the grid.", point="6 tens: 3 each. 5 ones: 2 each, 1 left. 32 r 1.",
         steps=["1. 6 tens ÷ 2 = 3 tens.", "2. 5 ones ÷ 2 = 2, 1 left.", "3. 32 r 1."], tell="“Start with the tens.”",
         ell="Say the stem aloud.", tier2="Draw 2 rows on the grid.", watch="Writing 32 r 2. Response: “2 makes another group of 2.”", tools=[COL_T("÷", "65", "2")]),
    dict(intro="In this problem we divide 74 by 3 with parts 60 and 14.", point="60 ÷ 3 = 20; 14 ÷ 3 = 4 r 2; so 24 r 2.",
         steps=["1. 60 ÷ 3 = 20.", "2. 14 ÷ 3 = 4 r 2.", "3. 20 + 4 = 24, r 2."], tell="“Divide each part. Add the answers.”",
         ell="Frame: “14 ÷ 3 = ___ remainder ___.”", tier2="Multiplication chart, column 3.", watch="Remainder 5 (14 − 9). Response: “Check: 3 × 4 = 12.”",
         tools=[PW_T(74, [60, 14]), MC_T(3)]),
    dict(intro="In this problem we find 89 ÷ 4 on the grid.", point="8 tens: 2 each; 9 ones: 2 each, 1 left. 22 r 1.",
         steps=["1. 8 tens ÷ 4 = 2 tens.", "2. 9 ones ÷ 4 = 2 r 1.", "3. 22 r 1."], tell="“Is your remainder less than 4?”",
         ell="Say the stem aloud.", tier2="Multiplication chart.", watch="22 r 5? Response: “5 has another 4.”", tools=[COL_T("÷", "89", "4")]),
    dict(intro="In this problem we choose the answer for 50 ÷ 6.", point="6 × 8 = 48, 2 left: 8 r 2. 7 r 8 has a remainder bigger than 6.",
         steps=["1. 6 × 8 = 48.", "2. 50 − 48 = 2.", "3. Circle a) 8 r 2."], tell="“A remainder must be less than 6.”",
         ell="Read the choices aloud.", tier2="Multiplication chart, column 6.", watch="Circling 7 r 8. Response: “8 is more than 6: another group.”", tools=[MC_T(6)]),
    dict(intro="In this problem Annie puts eggs in boxes.", point="75 ÷ 6 = 12 r 3: 12 full boxes; the remainder is the eggs left over.",
         steps=["1. Divide: 75 ÷ 6.", "2. 60 ÷ 6 = 10. 15 ÷ 6 = 2 r 3.", "3. 12 r 3.", "4. 12 boxes, 3 eggs left."], tell="“Two questions: boxes AND eggs left.”",
         ell="Pre-teach “box holds”. Frame: “Annie fills ___ boxes.”", tier2="Partition 75 = 60 + 15.", watch="Answering 13 boxes. Response: “Is box 13 full?”",
         reveals="Interprets the remainder.", tools=[EQG_T(12, 6, 3), PW_T(75, [60, 15])]),
    dict(intro="In this problem we decide true or false.", point="29 ÷ 4 = 7 r 1 is true. 38 ÷ 5 = 6 r 8 is false: 8 makes another 5. 7 r 3.",
         steps=["1. 4 × 7 = 28, 1 left. True.", "2. 5 × 7 = 35, 3 left.", "3. 6 r 8 is false."], tell="“Check the remainder is less than the divisor.”",
         ell="Frame: “It is false because ___.”", tier2="Multiplication chart.", watch="True for 6 r 8. Response: “Is 8 less than 5?”",
         reveals="Knows remainder is less than the divisor.", tools=[MC_T(5)]),
]): p["g"] = g
for p, g in zip(L["exit"], [
    dict(intro="In this problem we find 47 ÷ 3.", point="4 tens: 1 each, 1 left. 17 ones: 5 each, 2 left. 15 r 2.", ell="Read the task aloud once.",
         tier2="Counters allowed. No prompting.", watch="14 r 5 or no exchange. Note it.", reveals="Shares, exchanges, names the remainder.", tools=[COL_T("÷", "47", "3")]),
    dict(intro="In this problem Sara puts dates in boxes.", point="50 ÷ 6 = 8 r 2: 8 full boxes.", ell="Read the task aloud once.",
         tier2="No prompting.", watch="Answering 9 or 8 r 2. Note who uses the remainder well.", reveals="Interprets a remainder.", tools=[EQG_T(8, 6, 2)]),
]): p["g"] = g

done(L, ["multiply facts", "improper fractions", "add 4-digit numbers", "time"],
     "Read the boxes aloud. Have a multiplication chart, fraction strips, base 10 blocks and a real clock.",
     dict(intro="In this lesson we will divide when it does not share equally. What is left over is the remainder.",
          point="Dividing makes equal groups. Some numbers do not make equal groups exactly; what cannot make another whole group is the remainder, so it is always less than the divisor.",
          ell="Pre-teach 3 words with cubes: remainder (hold up the leftover), exchange (swap gesture), divisor (point to the number we divide by).",
          student="“___ ÷ ___ = ___ remainder ___.” Choral, partner, alone.",
          tier2="Cubes and place value counters in a chart before any picture. Start with no remainder, then change one digit.",
          watch="Students who leave a ten as the remainder. Response: “A ten can be shared. Exchange it.”"))

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wadd, PV, EG, MULT, COL, FB, CLK, PW  # noqa: E402

TO = ["T", "O"]


def share(t, d, word="rows"):
    """support card: share a 2-digit number t into d equal groups with place value counters (tens, then ones)."""
    tens, ones = divmod(t, 10)
    qt, rt = divmod(tens, d)
    left = rt * 10 + ones
    qo, r = divmod(left, d)
    q = qt * 10 + qo
    st = [f"Build {t} with {tens} tens and {ones} ones.", f"Share the tens into {d} {word}: {qt} in each" + (f", {rt} ten left." if rt else ".")]
    if rt: st.append(f"Exchange the {rt} ten{'s' if rt > 1 else ''} for {rt * 10} ones: {left} ones.")
    st.append(f"Share the {left} ones: {qo} in each" + (f", {r} left over." if r else ".") + f" {t} ÷ {d} = {q}" + (f" r {r}." if r else "."))
    return S(st, [f"Draw {d} {word}. Draw tens as sticks and ones as dots, one at a time.", "Cross out each piece as you share it."],
             "“Share the tens first. Exchange a ten you cannot share.”", [PV(t, TO), EG(d, q, t, r), COL("/", t, d)])


def groups(t, d):
    q, r = divmod(t, d)
    return S([f"Count out {t} cubes.", f"Make groups of {d} until you cannot: {q} groups.", f"{r} cube{'s' if r != 1 else ''} left over. {t} ÷ {d} = {q} r {r}."],
             [f"Draw {t} dots. Ring groups of {d}.", f"Count the rings: {q}. Count the dots left: {r}."],
             f"“The remainder is less than {d}.”", [EG(q, d, t, r), MULT(d, q)])


def pw(t, d, a, b):
    qa, (qb, r) = a // d, divmod(b, d)
    return S([f"Split {t} into {a} and {b} with counters.", f"Share {a} into {d} groups: {qa} each.", f"Share {b} into {d} groups: {qb} each, {r} left. {t} ÷ {d} = {qa + qb} r {r}."],
             [f"Draw a part-whole model: {t} = {a} + {b}.", f"Divide each part by {d}. Add the answers."], f"“Split into numbers you can divide by {d}.”",
             [PW(t, [a, b]), MULT(d), EG(d, qa + qb, t, r)])


done(L, warm=[
    wmul(8, 7),
    W("In this box we find the improper fraction.", ["Look at each fraction: is the top bigger than the bottom?", "5 quarters: 5 is more than 4.", "5/4 is improper."],
      "An improper fraction is more than 1 whole: the numerator is bigger.", "Frame: “5/4 is improper because 5 is more than 4.”", "Shade quarter strips: 5 quarters fill more than 1 strip.",
      "Circling 1/4. Response: “Is the top number bigger than the bottom?”", [FB(4, 5, bars=2)],
      S(["Fold 2 strips into quarters. Shade 5 quarters.", "1 strip fills up. 1 quarter goes on the next: more than 1."], ["Draw 3 quarters, 5 quarters and 1 quarter as bars.", "Only 5 quarters goes past 1 whole."],
        "“More than 1 whole is improper.”", [FB(4, 5, bars=2)])),
    wadd(2345, 1236),
    W("In this box we read the time 9:40.", ["The hour hand is between 9 and 10: 9.", "The minute hand is on 8: count in 5s to 40.", "9:40."],
      "Read the hour, then the minutes past.", "Frame: “It is ___ : ___.”", "Set a real clock to 9:40.",
      "Writing 10:40. Response: “Has the hour hand reached 10 yet?”", [CLK("9:40")],
      S(["Set a real clock to 9:40.", "Count the minute hand in 5s: 40. The hour hand has not reached 10."], ["Draw a clock. Write 5, 10 … 40 to the 8.", "Write 9:40."],
        "“Hour first. Then the minutes past.”", [CLK("9:40")])),
], sup={
    "prereq": [
        share(72, 3),
        S(["Take 1 ten rod. Break it into cubes.", "Count the cubes: 10 ones."], ["Draw 1 ten stick. Draw 10 dots next to it.", "1 ten = 10 ones."], "“1 ten is 10 ones.”", [PV(10, TO)]),
        S(["Build 73 with 7 tens and 3 ones.", "Take 1 ten and break it into 10 ones: 6 tens and 13 ones."], ["Draw a part-whole model: 73 = 60 + ?.", "73 − 60 = 13."], "“73 is 60 and 13.”", [PW(73, [60, 13])]),
    ],
    "ido": [groups(16, 5), share(73, 3), pw(87, 4, 80, 7)],
    "wedo": [
        groups(23, 4), share(58, 3),
        S(["Build 56: 5 tens, 6 ones. Share the tens into 4 groups: 1 each, 1 ten left.", "Exchange the ten: 16 ones. Share: 4 each, none left.", "56 ÷ 4 = 14."],
          ["Draw 4 groups. Share the tens, then the ones.", "Tiny forgot to exchange the ten that was left."], "“A ten left over is not a remainder. Exchange it.”", [PV(56, TO), EG(4, 14, 56), COL("/", 56, 4)]),
        S(["Share 11 cubes into groups of 4: 2 groups, 3 left.", "Add 1 more cube: 4 left makes a new group."], ["Draw groups of 4 dots.", "Leftovers: 1, 2 or 3. 4 makes a group."], "“The remainder is always less than 4.”", [EG(2, 4, 11, 3)]),
    ],
    "youdo": [
        groups(17, 5), share(79, 3), share(65, 2), pw(74, 3, 60, 14), share(89, 4), groups(50, 6),
        S(["Count 75 cubes (eggs). Fill boxes of 6.", "12 boxes, 3 eggs left."], ["Draw a part-whole model: 75 = 60 + 15.", "60 ÷ 6 = 10. 15 ÷ 6 = 2 r 3. 12 r 3."],
          "“Boxes of 6: how many full boxes? What is left?”", [EG(12, 6, 75, 3), PW(75, [60, 15]), MULT(6)]),
        S(["Check each with cubes: make groups.", "38 in groups of 5: 7 groups, 3 left. Not 7 r 2."], ["Read the 5 column of the chart: 35 is 7 × 5.", "38 − 35 = 3."], "“Find the biggest fact that fits. The rest is the remainder.”", [MULT(5, 7), EG(7, 5, 38, 3)]),
    ],
    "exit": [
        share(47, 3),
        S(["Count 50 dates. Fill boxes of 6.", "8 full boxes, 2 dates left."], ["Read the 6 column: 6 × 8 = 48.", "50 − 48 = 2. 8 boxes are full."], "“How many FULL boxes?”", [EG(8, 6, 50, 2), MULT(6, 8)]),
    ],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Division with remainders is Grade 4 (4.NBT.B.6, 4.OA.A.3)."

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
