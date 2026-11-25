"""Grade 2 · Multiply a 2-digit number by a 1-digit number - no exchange (G2 W32).
Sources: WRM Year 3 Spring Block 1 (Multiplication and division B) Step 4 teaching slides, worksheet, TA pre-teach,
answers and its Guide D teaching guide (Curriculum Hub). Multiply a multiple of 10 first (3 × 30 = 90), then partition
a 2-digit number into tens and ones, multiply each part and add the parts (24 × 2 = 40 + 8 = 48). No exchange.
Pictures: a Tens | Ones chart with one row of counters for each group, a part-whole split, and a column grid with
the 2 partial products labeled. Simplified for Grade 2 (SPED / ELL). Test formats practised: a column grid, 4-option
multiple choice, True / False, a 2-step word problem with its own working grid, "Explain". Year build yb64."""
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, pvc, cg, pwb,
                        MC_T, PV_T, EQG_T, COL_T, PW_T, BOX)

SP = "&nbsp;&nbsp;&nbsp;"
CH = lambda t, o, k: pvc([(t, o)] * k, n=2, sign="", cw=150, r=13)
EXP = lambda a, k, p1, p2, tot: cg([str(a), str(k), p1, p2, tot], n=3, op={1: "×"}, lines=(1, 3),
                                   side={2: f"{a % 10} × {k}", 3: f"{a // 10 * 10} × {k}"})

WARM4 = [
    calc("4 × 8 =", "32", "Multiply", "fluency"),
    calc("32 ÷ 8 =", "4", "Divide", "last week"),
    Wm(wq("Write the number.", None, "XI = {B}"), "11", "XI = ___", "Roman numerals", "last term"),
    calc("572 − 348 =", "224", "Subtract 3-digit numbers", "last month"),
]

L = dict(
    id="G2_Multiply_a_2digit_number_by_a_1digit_number_no_exchange", warm_h=30, check_h=46,
    tools=["pvchart", "column", "partwhole", "multchart", "equalgroups"],
    grade="Grade 2",
    title="Multiply a 2-digit number by a 1-digit number - no exchange",
    ican="I can multiply a 2-digit number by a 1-digit number: multiply the ones, multiply the tens, then add.",
    ccss="3.OA.B.5, 4.NBT.B.5",
    wrm="WRM Year 3 · Spring Block 1 · Step 4",
    prereq=[
        calc("3 × 30 =", "90", "Multiply tens", "check"),
        dict(q=wq("Partition 24.", pwb(24, [None, None], r=44), None), a="20 and 4", slide="24 = ___ + ___"),
        calc("2 × 4 =", "8", "Multiply", "check"),
    ],
    intro=dict(
        vocab=[("multiply", "make equal groups: ×"), ("partition", "split into tens and ones: 24 = 20 + 4"),
               ("partial product", "the answer for one part")],
        svg=CH(2, 4, 2),
        rule="Multiply the ones. Multiply the tens. Add the 2 parts.",
        stem="___ ones × ___ = ___. ___ tens × ___ = ___ tens. ___ + ___ = ___.",
    ),
    ido=[
        dict(prompt="3 classes have 30 pupils each. Find 3 × 30.", svg=CH(3, 0, 3), work=fr("3 × 30 = {B}"), a="90",
             notes="3 rows of 3 tens. 3 × 3 tens = 9 tens = 90."),
        dict(prompt="Find 24 × 2. Use the chart.", svg=CH(2, 4, 2), work=fr(SP.join(["2 × 4 = {B}", "2 × 20 = {B}", "24 × 2 = {B}"])),
             a="8; 40; 48", notes="Ones: 2 × 4 = 8. Tens: 2 × 2 tens = 4 tens = 40. Add the parts: 40 + 8 = 48."),
    ],
    wedo=[
        dict(prompt="Find 31 × 3. Use the chart.", svg=CH(3, 1, 3), work=fr(SP.join(["3 × 1 = {B}", "3 × 30 = {B}", "31 × 3 = {B}"])),
             a="3; 90; 93"),
        dict(prompt="Find 22 × 4. Complete the column method.", svg=EXP(22, 4, "?", "??", "??"), work="", a="8; 80; 88"),
        dict(prompt="Tiny says: “34 × 2 = 14.” Circle True or False.", work=TF + fr(SP.join(["4 × 2 = {B}", "30 × 2 = {B}", "34 × 2 = {B}"])),
             a="False. 8 + 60 = 68."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 32 × 3. Use the chart.", svg=CH(3, 2, 3), work=fr(SP.join(["3 × 2 = {B}", "3 × 30 = {B}", "32 × 3 = {B}"])),
             a="6; 90; 96"),
        dict(stars=1, prompt="Find 21 × 4. Complete the column method.", svg=EXP(21, 4, "?", "??", "??"), work="", a="4; 80; 84"),
        dict(stars=1, prompt="Find the answers.", work=frs("43 × 2 =", "12 × 4 ="), a="86; 48"),
        dict(stars=2, prompt="33 × 3 = ? Circle the answer.", work=mc(["66", "99", "36", "909"]), a="b) 99"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("11 × 5 = 55", "41 × 2 = 82", "23 × 3 = 66"), a="True, True, False (69)"),
        dict(stars=3, prompt="1 box has 13 pens. Mr. Ali buys 3 boxes. He gives away 9 pens. How many pens does he have now?",
             work=frs("13 × 3 = {B}", "{B} − 9 = {B} pens"), a="39; 39 − 9 = 30 pens", multistep=True),
        dict(stars=3, prompt="Find the missing digit. Explain how you know.", work=fr("2{B} × 3 = 69"), a="3. 20 × 3 = 60, so the ones give 9: 3 × 3 = 9.",
             multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find 24 × 2. Partition.", work=fr(SP.join(["2 × 20 = {B}", "2 × 4 = {B}", "24 × 2 = {B}"])), a="40; 8; 48"),
        dict(wide=True, prompt="Find the answer.", work=big("32 × 3 ="), calc=True, a="96"),
    ],
)
L["student_intro"] = "In this lesson we will multiply a 2-digit number. We multiply the ones, then the tens, then add."
finish_warm(L, WARM4, "Give a multiplication chart for boxes 1 and 2, a Roman numerals card for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 1 · Step 4 · Multiply a 2-digit number by a 1-digit number - no exchange"
L["guide"] = guide(
    one="Multiply a 2-digit number by partitioning it into tens and ones, multiplying each part and adding: “___ ones × ___ = ___ ones, ___ tens × ___ = ___ tens, so ___ × ___ = ___.”",
    dnm="the tens digit is TENS: 3 tens × 2 = 6 tens = 60, not 6. Multiply BOTH parts, then add.",
    model="Place value counters in a Tens | Ones chart (one row per group), then the column method with the 2 partial products.",
    avoid="Exchange (next lesson); the short method before the parts make sense; “add a zero” (say “tens”).",
    strands=["multiply (fluency)", "divide by 8 (last week)", "Roman numerals (last term)", "subtract 3-digit numbers (last month)"],
    checks=["3 × 30 = 90 from 3 × 3 = 9.", "24 = 20 + 4.", "2 × 4 = 8."],
    gate="if a student cannot say 3 × 30 = 90 from 3 × 3 = 9, stay with tens counters (TA pre-teach) before 2-digit numbers.",
    vocab=[("multiply", "make equal groups"), ("partition", "split into tens and ones"), ("partial product", "the answer for one part")],
    words=["“How many tens? How many ones?”", "“Multiply the ones. Multiply the tens.”", "“Add the 2 parts.”"],
    routine="Build it, multiply the ones, multiply the tens, add, check with the chart.",
    route=["3 × 30 = 90 with tens counters.", "24 × 2: 2 × 4 = 8, 2 × 20 = 40, 48.", "31 × 3 in the chart.", "22 × 4 in columns: 8 + 80 = 88."],
    ido_watch=["<b>Writes 9 for 3 × 30:</b> “9 what? 9 tens.”", "<b>Multiplies only the ones:</b> “What about the tens?”"],
    talk="Partner A multiplies the ones, partner B multiplies the tens, both add. Swap each problem.",
    wedo_watch=["<b>Agrees with Tiny (14):</b> “The 3 is 3 tens. 30 × 2 = 60.”", "<b>Writes the tens product in the ones:</b> “80 has 8 tens.”"],
    stuck="Go back to the chart: build each group, count the ones, count the tens.",
    indep="Check every student's first ★ problem within 2 minutes. Counters, charts and a multiplication chart on the tables.",
    skip="Protect: the chart and column ★ problems. Leave the word problem and missing digit until the method is secure.",
    exits=["40, 8, 48. Shows: partitions and multiplies each part.", "96. Shows: the method without a picture."],
    show="Show Tiny: 34 × 2 = 14. “What did Tiny forget about the 3?” (The 3 is 30: 30 × 2 = 60; 60 + 8 = 68.)",
    stems="“24 is 2 tens and 4 ones.” “4 ones × 2 = 8 ones.” “2 tens × 2 = 4 tens.” “40 + 8 = 48.”",
    support="Place value counters, a Tens | Ones chart, base 10 blocks, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: multiply, partition, partial product.",
                      point="24 × 2 is 2 groups of 24. Each group has 2 tens and 4 ones, so we multiply the tens and the ones and add them.",
                      ell="Point to the tens column, then the ones column. Students echo “2 tens and 4 ones”.",
                      student="“4 ones × 2 = 8 ones. 2 tens × 2 = 4 tens.” Rehearse: choral, partner, on your own.",
                      tier2="Build 24 twice with real counters on a paper chart.",
                      watch="Students who multiply only the ones. Response: “What about the tens?”")

attach(L, {
    "prereq": [
        N("In this problem we multiply tens.", "3 × 3 tens = 9 tens = 90.", ["3 × 3 = 9.", "9 tens = 90."], "Frame: “3 × 3 tens = ___ tens.”",
          "3 rows of 3 tens rods.", "Writing 9. Response: “9 tens.”", stuck="Gate: if this is not secure, run the TA pre-teach.", tools=[PV_T(90, ["T", "O"])]),
        N("In this problem we partition 24.", "24 = 2 tens and 4 ones = 20 + 4.", ["Tens: 20.", "Ones: 4."], "Frame: “24 is ___ and ___.”",
          "Build 24 with base 10 blocks.", "Writing 2 and 4. Response: “2 tens is 20.”", tools=[PW_T(24, [20, 4])]),
        N("In this problem we recall a fact.", "2 × 4 = 8.", ["Count in 4s: 4, 8."], "Frame: “2 × 4 = ___.”", "Use the multiplication chart.",
          "Writing 6. Response: “× means groups of.”", tools=[MC_T(2)]),
    ],
    "ido": [
        N("In this problem we multiply a multiple of 10.", "3 groups of 3 tens is 9 tens: 90. The fact 3 × 3 = 9 helps.",
          ["Build 3 rows of 3 tens.", "3 × 3 = 9.", "9 tens = 90."], "Pre-teach “class”, “pupils”. Frame: “3 × 3 tens = 9 tens.”",
          "Tens rods.", "Writing 9. Response: “9 tens. What number is 9 tens?”", say="“3 groups of 30.”", tools=[EQG_T(3, 30)]),
        N("In this problem we find 24 × 2.", "2 groups of 24: 2 × 4 ones = 8 ones and 2 × 2 tens = 4 tens. 40 + 8 = 48.",
          ["Ones: 2 × 4 = 8.", "Tens: 2 × 20 = 40.", "Add: 40 + 8 = 48."], "Point to each column as you say it.", "Real counters on a chart.",
          "Writing 4 + 8 = 12. Response: “4 tens is 40.”", say="“Multiply the ones. Multiply the tens. Add.”", student="“24 × 2 = 48.”",
          tools=[PV_T(48, ["T", "O"]), EQG_T(2, 24)]),
    ],
    "wedo": [
        N("In this problem we find 31 × 3.", "3 × 1 = 3 ones; 3 × 3 tens = 9 tens; 90 + 3 = 93.", ["Ones: 3 × 1.", "Tens: 3 × 30.", "Add."],
          "Partners say the stem in turn.", "Counters on a chart.", "Writing 33. Response: “Multiply the tens too.”", tools=[PV_T(93, ["T", "O"])]),
        N("In this problem we use the column method.", "Each row is a partial product: 2 × 4 = 8, 20 × 4 = 80. Add: 88.",
          ["2 × 4 = 8.", "20 × 4 = 80.", "8 + 80 = 88."], "Point to the side labels.", "Build 22 four times.",
          "Writing 8 in the tens. Response: “8 ones goes in the ones.”", tools=[COL_T("×", "22", "4")]),
        N("In this problem we check Tiny.", "Tiny did 3 × 2 + 4 × 2 = 14. The 3 is 3 tens: 30 × 2 = 60. 60 + 8 = 68.",
          ["4 × 2 = 8.", "30 × 2 = 60.", "60 + 8 = 68. False."], "Frame: “I disagree because ___.”", "Build 34 twice.",
          "Agreeing. Response: “Is 14 bigger than 34?”", tools=[PV_T(68, ["T", "O"])]),
    ],
    "youdo": [
        N("In this problem we find 32 × 3.", "6 ones and 9 tens: 96.", ["Ones: 3 × 2.", "Tens: 3 × 30.", "Add."], "Frame: “___ ones × 3 = ___.”",
          "Counters.", "Writing 9 for 3 × 30. Response: “9 tens.”", tell="“Multiply the ones and the tens.”", tools=[PV_T(96, ["T", "O"])]),
        N("In this problem we use the column method.", "1 × 4 = 4; 20 × 4 = 80; 84.", ["1 × 4 = 4.", "20 × 4 = 80.", "Add: 84."],
          "Frame: “20 × 4 = ___.”", "Build 21 four times.", "Writing 8 for 20 × 4. Response: “2 tens × 4 = 8 tens.”", tell="“Ones first.”",
          tools=[COL_T("×", "21", "4")]),
        N("In this problem we multiply on grid paper.", "43 × 2: 6 + 80 = 86. 12 × 4: 8 + 40 = 48.", ["Partition.", "Multiply each part.", "Add."],
          "Frame: “___ × ___ = ___.”", "Draw the chart.", "Writing 46 or 16. Response: “Multiply the tens too.”", tell="“Write the 2 parts.”",
          tools=[COL_T("×", "43", "2"), COL_T("×", "12", "4")]),
        N("In this problem we choose the answer.", "3 × 3 = 9 ones; 30 × 3 = 90; 99.", ["Ones: 9.", "Tens: 90.", "Circle b)."],
          "Frame: “33 × 3 = ___.”", "Counters.", "Circling 909 (writes 9 and 90 side by side). Response: “Add the parts.”", tell="“Work it out first.”",
          tools=[PV_T(99, ["T", "O"])]),
        N("In this problem we check 3 facts.", "11 × 5 = 55 (True); 41 × 2 = 82 (True); 23 × 3 = 69, not 66 (False).", ["Work out each one.", "Circle."],
          "Frame: “This is false because ___.”", "Charts.", "Circling True for 23 × 3 = 66. Response: “3 × 3 = 9 ones.”", tell="“Check each line.”",
          tools=[MC_T(3)]),
        N("In this problem pens are bought and given away.", "13 × 3 = 39 pens; 39 − 9 = 30 pens.", ["13 × 3 = 39.", "39 − 9 = 30.", "Write 30 pens."],
          "Pre-teach “gives away”. Frame: “He has ___ pens now.”", "A bar model: 3 parts of 13.", "Stopping at 39. Response: “Did he give some away?”",
          tell="“2 steps: multiply, then subtract.”", reveals="Uses × in a 2-step story. Skip if overloaded.", tools=[EQG_T(3, 13)]),
        N("In this problem we find a missing digit.", "20 × 3 = 60, so the ones must make 9: 3 × 3 = 9. The digit is 3.",
          ["20 × 3 = 60.", "69 − 60 = 9.", "? × 3 = 9, so 3."], "Frame: “I know because ___.”", "Try digits 1, 2, 3.", "Writing 9. Response: “Check: 29 × 3.”",
          tell="“Do the tens first.”", reveals="Reasons with partial products. Skip if overloaded.", tools=[MC_T(3)]),
    ],
    "exit": [
        N("In this problem we partition 24.", "40 + 8 = 48.", ["Tens, ones, add."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 4 for 2 × 20. Note it.", reveals="Partitions and multiplies each part."),
        N("In this problem we multiply.", "6 + 90 = 96.", ["Ones, tens, add."], "Read the question aloud.", "Read aloud.",
          "Writing 36 or 66. Note it.", reveals="The method without a picture."),
    ],
})
