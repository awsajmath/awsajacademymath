"""Grade 3 · Divide a 3-digit number by a 1-digit number (G3 W32).
Sources: WRM Year 4 Spring Block 1 (Multiplication and division B) Step 13 teaching slides, worksheet, TA pre-teach,
answers and its Guide D teaching guide (Curriculum Hub). Divide by partitioning into hundreds, tens and ones that the
divisor divides (844 = 800 + 40 + 4; 576 = 400 + 160 + 16), divide each part and add; a remainder when the ones do not
divide (638 ÷ 3 = 212 r 2). Not the formal short division method yet. Pictures: big part-whole models.
Simplified for Grade 3 (SPED / ELL). Test formats practised: 4-option multiple choice, True / False, a 2-step word
problem with its own working grid, "Explain". Year build yb64."""
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, pwb,
                        MC_T, PV_T, PW_T, BAR_T, COL_T, BOX)

SP = "&nbsp;&nbsp;&nbsp;"
P3 = lambda *x: fr(SP.join(x))
PVH = ["H", "T", "O"]

WARM4 = [
    calc("7 × 8 =", "56", "Multiply", "fluency"),
    Wm(wq("Write &gt; or &lt;.", None, "4,305 {B} 4,350"), "&lt;", "4,305 ___ 4,350", "Compare numbers", "last week"),
    Wm(wq("Count the lines of symmetry in a square.", None, "{B} lines"), "4", "A square has ___ lines of symmetry.", "Shape", "last month"),
    Wm(wq("Convert.", None, "2 hours = {B} minutes"), "120", "2 hours = ___ minutes", "Time", "last term"),
]

L = dict(
    id="G3_Divide_a_3_digit_number_by_a_1_digit_number", warm_h=30, check_h=46,
    tools=["partwhole", "pvchart", "multchart", "barmodel", "column"],
    grade="Grade 3",
    title="Divide a 3-digit number by a 1-digit number",
    ican="I can divide a 3-digit number by partitioning it into parts I can divide.",
    ccss="4.NBT.B.6",
    wrm="WRM Year 4 · Spring Block 1 · Step 13",
    prereq=[
        calc("80 ÷ 4 =", "20", "Divide tens", "check"),
        calc("600 ÷ 3 =", "200", "Divide hundreds", "check"),
        dict(q=wq("Partition 844.", None, "844 = {B} + {B} + {B}"), a="800 + 40 + 4", slide="844 = ___ + ___ + ___"),
    ],
    intro=dict(
        vocab=[("divide", "share into equal groups: ÷"), ("partition", "split a number into parts: 844 = 800 + 40 + 4"),
               ("remainder", "the amount left over: 638 ÷ 3 = 212 r 2")],
        svg=pwb(844, [800, 40, 4]),
        rule="Partition into parts you can divide. Divide each part. Add the answers.",
        stem="___ ÷ ___ = ___ + ___ + ___ = ___.",
    ),
    ido=[
        dict(prompt="Find 844 ÷ 4. Divide each part.", svg=pwb(844, [800, 40, 4]),
             work=P3("800 ÷ 4 = {B}", "40 ÷ 4 = {B}", "4 ÷ 4 = {B}") + fr("844 ÷ 4 = {B}"), a="200; 10; 1; 211",
             notes="8 hundreds ÷ 4 = 2 hundreds. 4 tens ÷ 4 = 1 ten. 4 ones ÷ 4 = 1 one. Add: 200 + 10 + 1 = 211."),
        dict(prompt="Find 576 ÷ 4. Partition into parts 4 divides.", svg=pwb(576, [400, 160, 16]),
             work=P3("400 ÷ 4 = {B}", "160 ÷ 4 = {B}", "16 ÷ 4 = {B}") + fr("576 ÷ 4 = {B}"), a="100; 40; 4; 144",
             notes="500 ÷ 4 does not work well, so use 400 + 160 + 16: 4 divides each part. 100 + 40 + 4 = 144."),
    ],
    wedo=[
        dict(prompt="Find 639 ÷ 3.", svg=pwb(639, [None, None, None]), work=fr("639 ÷ 3 = {B}"), a="600 + 30 + 9: 200 + 10 + 3 = 213"),
        dict(prompt="Find 456 ÷ 3. Use 456 = 300 + 150 + 6.", work=P3("300 ÷ 3 = {B}", "150 ÷ 3 = {B}", "6 ÷ 3 = {B}") + fr("456 ÷ 3 = {B}"),
             a="100; 50; 2; 152"),
        dict(prompt="Find 638 ÷ 3. Write the remainder.", work=P3("600 ÷ 3 = {B}", "30 ÷ 3 = {B}", "8 ÷ 3 = {B} r {B}") + fr("638 ÷ 3 = {B} r {B}"),
             a="200; 10; 2 r 2; 212 r 2"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 486 ÷ 2.", svg=pwb(486, [None, None, None]), work=fr("486 ÷ 2 = {B}"), a="400 + 80 + 6: 200 + 40 + 3 = 243"),
        dict(stars=1, prompt="Find the answers.", work=frs("963 ÷ 3 =", "848 ÷ 4 ="), a="321; 212"),
        dict(stars=1, prompt="Find 525 ÷ 5.", work=P3("500 ÷ 5 = {B}", "25 ÷ 5 = {B}") + fr("525 ÷ 5 = {B}"), a="100; 5; 105"),
        dict(stars=2, prompt="636 ÷ 6 = ? Circle the answer.", work=mc(["16", "106", "116", "1,006"]), a="b) 106"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("844 ÷ 2 = 422", "369 ÷ 3 = 123", "408 ÷ 4 = 12"), a="True, True, False (102)"),
        dict(stars=2, prompt="Find 375 ÷ 3. Use 375 = 300 + 60 + 15.", work=P3("300 ÷ 3 = {B}", "60 ÷ 3 = {B}", "15 ÷ 3 = {B}") + fr("375 ÷ 3 = {B}"),
             a="100; 20; 5; 125"),
        dict(stars=3, prompt="5 classes share 365 pencils equally. Each class gives 20 pencils to the office. How many pencils does each class have now?",
             work=frs("365 ÷ 5 = {B}", "{B} − 20 = {B} pencils"), a="73; 73 − 20 = 53 pencils", multistep=True),
        dict(stars=3, prompt="Tiny says: “317 ÷ 5 = 63 r 2.” Circle True or False. Explain how you know.",
             work=TF + fr("5 × 63 = {B}" + SP + "{B} + 2 = {B}"), a="True. 5 × 63 = 315; 315 + 2 = 317.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find 636 ÷ 6. Partition.", work=P3("600 ÷ 6 = {B}", "36 ÷ 6 = {B}", "636 ÷ 6 = {B}"), a="100; 6; 106"),
        dict(wide=True, prompt="A string is 848 cm long. It is cut into 4 equal pieces. How long is 1 piece?", work=fr("{B} cm"), a="212 cm"),
    ],
)
L["student_intro"] = "In this lesson we will divide a 3-digit number. We partition it, divide each part, then add."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a place value chart for box 2, a paper square for box 3 and a clock for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 13 · Divide a 3-digit number by a 1-digit number"
L["guide"] = guide(
    one="Divide a 3-digit number by partitioning it into hundreds, tens and ones that the divisor divides, dividing each part and adding: “___ ÷ ___ = ___ + ___ + ___ = ___.”",
    dnm="every part must be a multiple of the divisor (576 ÷ 4: use 400 + 160 + 16, not 500 + 70 + 6). A 0 digit stays a 0: 636 ÷ 6 = 106.",
    model="A big part-whole model: the whole on top, the parts the divisor divides below, the answer for each part under it.",
    avoid="The formal short division (bus stop) method; “add a zero”; dropping the 0 in 106.",
    strands=["multiply (fluency)", "compare numbers (last week)", "symmetry (last month)", "time (last term)"],
    checks=["80 ÷ 4 = 20 from 8 ÷ 4 = 2.", "600 ÷ 3 = 200 from 6 ÷ 3 = 2.", "844 = 800 + 40 + 4."],
    gate="if 80 ÷ 4 = 20 is not secure (8 tens ÷ 4 = 2 tens), stay with 2-digit division first (TA pre-teach: 84 ÷ 3 = 28).",
    vocab=[("divide", "share into equal groups"), ("partition", "split a number into parts"), ("remainder", "the amount left over")],
    words=["“Can 4 divide this part?”", "“8 hundreds ÷ 4 = 2 hundreds.”", "“Add the answers.”"],
    routine="Partition, check every part divides, divide each part, add, check with ×.",
    route=["844 ÷ 4: 800 + 40 + 4, 211.", "576 ÷ 4: 400 + 160 + 16, 144.", "639 ÷ 3 together.", "456 ÷ 3: 300 + 150 + 6.",
           "638 ÷ 3 = 212 r 2: the 8 ones leave 2."],
    ido_watch=["<b>Writes 2 for 800 ÷ 4:</b> “2 what? 2 hundreds.”", "<b>Partitions 576 as 500 + 70 + 6:</b> “Can 4 divide 500 into whole hundreds? Choose 400.”"],
    talk="Partner A chooses the parts; partner B checks each part divides. Then both divide and add.",
    wedo_watch=["<b>Says 150 ÷ 3 = 5:</b> “15 tens ÷ 3 = 5 tens = 50.”", "<b>Forgets the remainder:</b> “What is left over from 8?”"],
    stuck="Use place value counters on a chart: share the hundreds, then the tens, then the ones; exchange a leftover hundred for 10 tens.",
    indep="Check every student's first ★ problem within 2 minutes. Counters, charts and a multiplication chart on the tables.",
    skip="Protect: easy partitions (★). Leave flexible partitions and the word problem until the method is secure.",
    exits=["100, 6, 106. Shows: keeps the 0 in the tens.", "212 cm. Shows: division in a measure story."],
    show="Show the claim: “To divide 639 by 3 you must use short division.” “True or false? Show a quicker way.” (False: 600 + 30 + 9, 213.)",
    stems="“I partition ___ into ___, ___ and ___.” “___ ÷ ___ = ___.” “I add the answers: ___.”",
    support="Place value counters, an H T O chart, part-whole mats, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: divide, partition, remainder.",
                      point="Dividing 844 shares the hundreds, the tens and the ones. Each part is shared on its own, so we add the 3 answers.",
                      ell="Point to each part of the part-whole model. Students echo “800 and 40 and 4”.",
                      student="“844 ÷ 4 = 200 + 10 + 1 = 211.” Rehearse: choral, partner, on your own.",
                      tier2="Share real counters: 8 hundreds into 4 groups, then 4 tens, then 4 ones.",
                      watch="Students who divide only the hundreds. Response: “Divide every part.”")

attach(L, {
    "prereq": [
        N("In this problem we divide tens.", "8 tens ÷ 4 = 2 tens = 20.", ["8 ÷ 4 = 2.", "2 tens = 20."], "Frame: “8 tens ÷ 4 = ___ tens.”",
          "Tens rods in 4 groups.", "Writing 2. Response: “2 tens.”", stuck="Gate: if this is not secure, run the TA pre-teach.", tools=[PV_T(20, PVH)]),
        N("In this problem we divide hundreds.", "6 hundreds ÷ 3 = 2 hundreds = 200.", ["6 ÷ 3 = 2.", "2 hundreds = 200."], "Frame: “6 hundreds ÷ 3 = ___ hundreds.”",
          "Hundreds counters.", "Writing 2. Response: “2 hundreds.”", tools=[PV_T(200, PVH)]),
        N("In this problem we partition 844.", "844 = 8 hundreds, 4 tens, 4 ones = 800 + 40 + 4.", ["Hundreds: 800.", "Tens: 40.", "Ones: 4."],
          "Frame: “844 = ___ + ___ + ___.”", "Place value chart.", "Writing 8 + 4 + 4. Response: “8 hundreds is 800.”", tools=[PW_T(844, [800, 40, 4])]),
    ],
    "ido": [
        N("In this problem we divide each part.", "4 divides 800, 40 and 4, so we share each part: 200 + 10 + 1 = 211.",
          ["800 ÷ 4 = 200.", "40 ÷ 4 = 10.", "4 ÷ 4 = 1.", "Add: 211."], "Point to each part as you say it.", "Share counters on an H T O chart.",
          "Writing 2 + 1 + 1. Response: “2 hundreds, 1 ten, 1 one.”", say="“Can 4 divide this part?”", tools=[PW_T(844, [800, 40, 4]), PV_T(211, PVH)]),
        N("In this problem we choose the parts.", "4 does not divide 500 into whole hundreds, so take 400; 176 is left: 160 + 16. Each part divides by 4.",
          ["400 ÷ 4 = 100.", "160 ÷ 4 = 40.", "16 ÷ 4 = 4.", "Add: 144."], "Frame: “I choose ___ because 4 divides it.”",
          "Counters: exchange 1 hundred for 10 tens.", "Using 500 + 70 + 6. Response: “Can 4 divide 70?”", student="“Every part must divide.”",
          tools=[PW_T(576, [400, 160, 16]), MC_T(4)]),
    ],
    "wedo": [
        N("In this problem we divide 639 by 3.", "600 + 30 + 9; 200 + 10 + 3 = 213.", ["Partition.", "Divide each part.", "Add."],
          "Partners say the stem in turn.", "Counters on a chart.", "Writing 23. Response: “600 ÷ 3 = 200.”", tools=[PW_T(639, [600, 30, 9])]),
        N("In this problem we use 300 + 150 + 6.", "15 tens ÷ 3 = 5 tens = 50, so 100 + 50 + 2 = 152.", ["300 ÷ 3 = 100.", "150 ÷ 3 = 50.", "6 ÷ 3 = 2.", "Add."],
          "Frame: “15 tens ÷ 3 = ___ tens.”", "Multiplication chart, column 3.", "Writing 5 for 150 ÷ 3. Response: “5 tens.”", tools=[PW_T(456, [300, 150, 6])]),
        N("In this problem there is a remainder.", "8 ones ÷ 3 = 2 with 2 left over, so 638 ÷ 3 = 212 r 2.", ["600 ÷ 3 = 200.", "30 ÷ 3 = 10.", "8 ÷ 3 = 2 r 2.", "212 r 2."],
          "Frame: “___ is left over.”", "8 counters in 3 groups.", "Writing 212 (no remainder). Response: “What is left over?”",
          tools=[{"k": "equalgroups", "groups": 3, "each": 2, "total": 8, "remainder": 2}]),
    ],
    "youdo": [
        N("In this problem we divide 486 by 2.", "400 + 80 + 6; 200 + 40 + 3 = 243.", ["Partition.", "Divide each part.", "Add."], "Frame: “486 ÷ 2 = ___.”",
          "Counters.", "Writing 24 + 3. Response: “400 ÷ 2 = 200.”", tell="“Fill the part-whole first.”", tools=[PW_T(486, [400, 80, 6])]),
        N("In this problem we divide on grid paper.", "963 ÷ 3 = 300 + 20 + 1 = 321. 848 ÷ 4 = 200 + 10 + 2 = 212.", ["Partition.", "Divide each part.", "Add."],
          "Frame: “___ ÷ ___ = ___.”", "Draw a part-whole.", "Writing 32. Response: “Divide every part.”", tell="“Write the parts first.”",
          tools=[PW_T(963, [900, 60, 3]), PW_T(848, [800, 40, 8])]),
        N("In this problem the answer has a 0.", "500 ÷ 5 = 100; 25 ÷ 5 = 5; 105. There are 0 tens.", ["500 ÷ 5 = 100.", "25 ÷ 5 = 5.", "100 + 5 = 105."],
          "Frame: “There are 0 tens.”", "Place value chart.", "Writing 15. Response: “100 + 5.”", tell="“Keep the 0.”", tools=[PV_T(105, PVH)]),
        N("In this problem we choose the answer.", "600 ÷ 6 = 100; 36 ÷ 6 = 6; 106.", ["Partition 600 + 36.", "Divide each part.", "Circle b)."],
          "Frame: “636 ÷ 6 = ___.”", "Counters.", "Circling 16 (drops the hundreds). Response: “600 ÷ 6 = 100.”", tell="“Work it out first.”",
          tools=[PW_T(636, [600, 36])]),
        N("In this problem we check 3 facts.", "844 ÷ 2 = 422 (True); 369 ÷ 3 = 123 (True); 408 ÷ 4 = 102, not 12 (False).", ["Divide each one.", "Circle."],
          "Frame: “This is false because ___.”", "Place value chart.", "Circling True for 408 ÷ 4 = 12. Response: “400 ÷ 4 = 100.”", tell="“Check each line.”",
          tools=[MC_T(4)]),
        N("In this problem we use 300 + 60 + 15.", "100 + 20 + 5 = 125.", ["300 ÷ 3.", "60 ÷ 3.", "15 ÷ 3.", "Add."], "Frame: “15 ÷ 3 = ___.”",
          "Multiplication chart.", "Writing 2 for 60 ÷ 3. Response: “6 tens ÷ 3 = 2 tens.”", tell="“Each part divides by 3.”", tools=[PW_T(375, [300, 60, 15])]),
        N("In this problem pencils are shared, then given away.", "365 ÷ 5 = 73 (350 + 15: 70 + 3); 73 − 20 = 53.", ["365 ÷ 5 = 73.", "73 − 20 = 53.", "Write 53 pencils."],
          "Pre-teach “share equally”, “office”. Frame: “Each class has ___ pencils.”", "A bar model with 5 parts.", "Stopping at 73. Response: “They gave some away.”",
          tell="“2 steps: divide, then subtract.”", reveals="Divides in a 2-step story. Skip if overloaded.", tools=[BAR_T(365, 5, 73)]),
        N("In this problem we check with multiplication.", "5 × 63 = 315 and 315 + 2 = 317, so Tiny is right.", ["5 × 63 = 315.", "315 + 2 = 317.", "Circle True."],
          "Frame: “I know because 5 × 63 = ___.”", "Multiplication chart.", "Circling False without checking. Response: “Multiply to check.”",
          tell="“× is the inverse of ÷.”", reveals="Checks a remainder with ×. Skip if overloaded.", tools=[MC_T(5)]),
    ],
    "exit": [
        N("In this problem we divide 636 by 6.", "100 + 6 = 106.", ["Partition, divide, add."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 16. Note it.", reveals="Keeps the 0 in the tens."),
        N("In this problem a string is cut.", "848 ÷ 4 = 200 + 10 + 2 = 212 cm.", ["Divide each part."], "Read the question aloud.", "Read aloud.",
          "Writing 2,012 or 22. Note it.", reveals="Division in a measure story."),
    ],
})

# R7 (page cap: answer-sized boxes made the sheet longer; the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False
