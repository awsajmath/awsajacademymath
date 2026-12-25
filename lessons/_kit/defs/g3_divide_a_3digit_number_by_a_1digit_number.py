"""Grade 3 · Divide a 3-digit number by a 1-digit number (G3 W32).
Sources: WRM Year 4 Spring Block 1 (Multiplication and division B) Step 13 teaching slides, worksheet, TA pre-teach,
answers and its Guide D teaching guide (Curriculum Hub). Divide by breaking apart into hundreds, tens and ones that the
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
    Wm(wq("Write &gt; or &lt;.", None, "435 {B} 453"), "<", "435 ___ 453: write > or <", "Compare numbers", "last week"),
    Wm(wq("How many sides does a hexagon have?", None, "{B} sides"), "6", "A hexagon has ___ sides.", "Shape", "last month"),
    Wm(wq("Write the time 20 minutes after 3:30.", None, "{B}"), "3:50", "20 minutes after 3:30 is ___", "Time", "last term"),
]

L = dict(
    id="G3_Divide_a_3_digit_number_by_a_1_digit_number", warm_h=30, check_h=46,
    tools=["partwhole", "pvchart", "multchart", "barmodel", "column"],
    grade="Grade 3",
    title="Divide a 3-digit number by a 1-digit number",
    ican="I can divide a 3-digit number by breaking apart it into parts I can divide.",
    ccss="4.NBT.B.6",
    wrm="WRM Year 4 · Spring Block 1 · Step 13",
    prereq=[
        calc("80 ÷ 4 =", "20", "Divide tens", "check"),
        calc("600 ÷ 3 =", "200", "Divide hundreds", "check"),
        dict(q=wq("Break apart 844.", None, "844 = {B} + {B} + {B}"), a="800 + 40 + 4", slide="844 = ___ + ___ + ___"),
    ],
    intro=dict(
        vocab=[("divide", "share into equal groups: ÷"), ("partition", "split a number into parts: 844 = 800 + 40 + 4"),
               ("remainder", "the amount left over: 638 ÷ 3 = 212 r 2")],
        svg=pwb(844, [800, 40, 4]),
        rule="Break apart into parts you can divide. Divide each part. Add the answers.",
        stem="___ ÷ ___ = ___ + ___ + ___ = ___.",
    ),
    ido=[
        dict(prompt="Find 844 ÷ 4. Divide each part.", svg=pwb(844, [800, 40, 4], r=40),
             work=P3("800 ÷ 4 = {B}", "40 ÷ 4 = {B}", "4 ÷ 4 = {B}") + fr("844 ÷ 4 = {B}"), a="200; 10; 1; 211",
             notes="8 hundreds ÷ 4 = 2 hundreds. 4 tens ÷ 4 = 1 ten. 4 ones ÷ 4 = 1 one. Add: 200 + 10 + 1 = 211."),
        dict(prompt="Find 576 ÷ 4. Break apart into parts 4 divides.", svg=pwb(576, [400, 160, 16], r=40),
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
        dict(stars=1, prompt="Find the answers.", work=frs("963 ÷ 3 =", "884 ÷ 4 ="), a="321; 221"),
        dict(stars=1, prompt="Find 525 ÷ 5.", work=P3("500 ÷ 5 = {B}", "25 ÷ 5 = {B}") + fr("525 ÷ 5 = {B}"), a="100; 5; 105"),
        dict(stars=2, prompt="728 ÷ 7 = ? Circle the answer.", work=mc(["14", "104", "114", "1,004"]), a="b) 104"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("862 ÷ 2 = 431", "369 ÷ 3 = 123", "408 ÷ 4 = 12"), a="True, True, False (102)"),
        dict(stars=2, prompt="Find 375 ÷ 3. Use 375 = 300 + 60 + 15.", work=P3("300 ÷ 3 = {B}", "60 ÷ 3 = {B}", "15 ÷ 3 = {B}") + fr("375 ÷ 3 = {B}"),
             a="100; 20; 5; 125"),
        dict(stars=3, prompt="5 classes share 365 pencils equally. Each class gives 20 pencils to the office. How many pencils does each class have now?",
             work=frs("365 ÷ 5 = {B}", "{B} − 20 = {B} pencils"), a="73; 73 − 20 = 53 pencils", multistep=True),
        dict(stars=3, prompt="Jassim says: “317 ÷ 5 = 63 r 2.” Circle True or False. Explain how you know.",
             work=TF + fr("5 × 63 = {B}" + SP + "{B} + 2 = {B}"), a="True. 5 × 63 = 315; 315 + 2 = 317."),
    ],
    exit=[
        dict(wide=True, prompt="Find 636 ÷ 6. Break apart.", work=P3("600 ÷ 6 = {B}", "36 ÷ 6 = {B}", "636 ÷ 6 = {B}"), a="100; 6; 106"),
        dict(wide=True, prompt="A string is 848 cm long. It is cut into 4 equal pieces. How long is 1 piece?", work=fr("{B} cm"), a="212 cm"),
    ],
)
L["student_intro"] = "In this lesson we will divide a 3-digit number. We break it apart, divide each part, then add."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a place value chart for box 2, paper shapes for box 3 and a clock for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 13 · Divide a 3-digit number by a 1-digit number"
L["guide"] = guide(
    one="Divide a 3-digit number by breaking apart it into hundreds, tens and ones that the divisor divides, dividing each part and adding: “___ ÷ ___ = ___ + ___ + ___ = ___.”",
    dnm="every part must be a multiple of the divisor (576 ÷ 4: use 400 + 160 + 16, not 500 + 70 + 6). A 0 digit stays a 0: 636 ÷ 6 = 106.",
    model="A big part-whole model: the whole on top, the parts the divisor divides below, the answer for each part under it.",
    avoid="The formal short division method; “add a zero”; dropping the 0 in 106.",
    strands=["multiply (fluency)", "compare numbers (last week)", "shape (last month)", "time (last term)"],
    checks=["80 ÷ 4 = 20 from 8 ÷ 4 = 2.", "600 ÷ 3 = 200 from 6 ÷ 3 = 2.", "844 = 800 + 40 + 4."],
    gate="if 80 ÷ 4 = 20 is not secure (8 tens ÷ 4 = 2 tens), stay with 2-digit division first (instructional assistant pre-teach: 84 ÷ 3 = 28).",
    vocab=[("divide", "share into equal groups"), ("partition", "split a number into parts"), ("remainder", "the amount left over")],
    words=["“Can 4 divide this part?”", "“8 hundreds ÷ 4 = 2 hundreds.”", "“Add the answers.”"],
    routine="Break apart, check every part divides, divide each part, add, check with ×.",
    route=["844 ÷ 4: 800 + 40 + 4, 211.", "576 ÷ 4: 400 + 160 + 16, 144.", "639 ÷ 3 together.", "456 ÷ 3: 300 + 150 + 6.",
           "638 ÷ 3 = 212 r 2: the 8 ones leave 2."],
    ido_watch=["<b>Writes 2 for 800 ÷ 4:</b> “2 what? 2 hundreds.”", "<b>Breaks apart 576 as 500 + 70 + 6:</b> “Can 4 divide 500 into whole hundreds? Choose 400.”"],
    talk="Partner A chooses the parts; partner B checks each part divides. Then both divide and add.",
    wedo_watch=["<b>Says 150 ÷ 3 = 5:</b> “15 tens ÷ 3 = 5 tens = 50.”", "<b>Forgets the remainder:</b> “What is left over from 8?”"],
    stuck="Use place value counters on a chart: share the hundreds, then the tens, then the ones; exchange a leftover hundred for 10 tens.",
    indep="Check every student's first ★ problem within 2 minutes. Counters, charts and a multiplication chart on the tables.",
    skip="Protect: easy ways to break apart (★). Leave different ways to break apart and the word problem until the method is secure.",
    exits=["100, 6, 106. Shows: keeps the 0 in the tens.", "212 cm. Shows: division in a measure story."],
    show="Show the claim: “To divide 639 by 3 you must use short division.” “True or false? Show a quicker way.” (False: 600 + 30 + 9, 213.)",
    stems="“I break apart ___ into ___, ___ and ___.” “___ ÷ ___ = ___.” “I add the answers: ___.”",
    support="Place value counters, an H T O chart, part-whole mats, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: divide, break apart, remainder.",
                      point="Dividing 844 shares the hundreds, the tens and the ones. Each part is shared on its own, so we add the 3 answers.",
                      ell="Point to each part of the part-whole model. Students echo “800 and 40 and 4”.",
                      student="“844 ÷ 4 = 200 + 10 + 1 = 211.” Rehearse: choral, partner, on your own.",
                      tier2="Share real counters: 8 hundreds into 4 groups, then 4 tens, then 4 ones.",
                      watch="Students who divide only the hundreds. Response: “Divide every part.”")

_NOTES = {
    "prereq": [
        N("In this problem we divide tens.", "8 tens ÷ 4 = 2 tens = 20.", ["8 ÷ 4 = 2.", "2 tens = 20."], "Frame: “8 tens ÷ 4 = ___ tens.”",
          "Tens rods in 4 groups.", "Writing 2. Response: “2 tens.”", stuck="Gate: if this is not secure, run the instructional assistant pre-teach.", tools=[PV_T(20, PVH)]),
        N("In this problem we divide hundreds.", "6 hundreds ÷ 3 = 2 hundreds = 200.", ["6 ÷ 3 = 2.", "2 hundreds = 200."], "Frame: “6 hundreds ÷ 3 = ___ hundreds.”",
          "Hundreds counters.", "Writing 2. Response: “2 hundreds.”", tools=[PV_T(200, PVH)]),
        N("In this problem we break apart 844.", "844 = 8 hundreds, 4 tens, 4 ones = 800 + 40 + 4.", ["Hundreds: 800.", "Tens: 40.", "Ones: 4."],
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
        N("In this problem we divide 639 by 3.", "600 + 30 + 9; 200 + 10 + 3 = 213.", ["Break apart.", "Divide each part.", "Add."],
          "Partners say the stem in turn.", "Counters on a chart.", "Writing 23. Response: “600 ÷ 3 = 200.”", tools=[PW_T(639, [600, 30, 9])]),
        N("In this problem we use 300 + 150 + 6.", "15 tens ÷ 3 = 5 tens = 50, so 100 + 50 + 2 = 152.", ["300 ÷ 3 = 100.", "150 ÷ 3 = 50.", "6 ÷ 3 = 2.", "Add."],
          "Frame: “15 tens ÷ 3 = ___ tens.”", "Multiplication chart, column 3.", "Writing 5 for 150 ÷ 3. Response: “5 tens.”", tools=[PW_T(456, [300, 150, 6])]),
        N("In this problem there is a remainder.", "8 ones ÷ 3 = 2 with 2 left over, so 638 ÷ 3 = 212 r 2.", ["600 ÷ 3 = 200.", "30 ÷ 3 = 10.", "8 ÷ 3 = 2 r 2.", "212 r 2."],
          "Frame: “___ is left over.”", "8 counters in 3 groups.", "Writing 212 (no remainder). Response: “What is left over?”",
          tools=[{"k": "equalgroups", "groups": 3, "each": 2, "total": 8, "remainder": 2}]),
    ],
    "youdo": [
        N("In this problem we divide 486 by 2.", "400 + 80 + 6; 200 + 40 + 3 = 243.", ["Break apart.", "Divide each part.", "Add."], "Frame: “486 ÷ 2 = ___.”",
          "Counters.", "Writing 24 + 3. Response: “400 ÷ 2 = 200.”", tell="“Fill the part-whole first.”", tools=[PW_T(486, [400, 80, 6])]),
        N("In this problem we divide on grid paper.", "963 ÷ 3 = 300 + 20 + 1 = 321. 884 ÷ 4 = 200 + 20 + 1 = 221.", ["Break apart.", "Divide each part.", "Add."],
          "Frame: “___ ÷ ___ = ___.”", "Draw a part-whole.", "Writing 32. Response: “Divide every part.”", tell="“Write the parts first.”",
          tools=[PW_T(963, [900, 60, 3]), PW_T(884, [800, 80, 4])]),
        N("In this problem the answer has a 0.", "500 ÷ 5 = 100; 25 ÷ 5 = 5; 105. There are 0 tens.", ["500 ÷ 5 = 100.", "25 ÷ 5 = 5.", "100 + 5 = 105."],
          "Frame: “There are 0 tens.”", "Place value chart.", "Writing 15. Response: “100 + 5.”", tell="“Keep the 0.”", tools=[PV_T(105, PVH)]),
        N("In this problem we choose the answer.", "700 ÷ 7 = 100; 28 ÷ 7 = 4; 104.", ["Break apart 700 + 28.", "Divide each part.", "Circle b)."],
          "Frame: “728 ÷ 7 = ___.”", "Counters.", "Circling 14 (drops the hundreds). Response: “700 ÷ 7 = 100.”", tell="“Work it out first.”",
          tools=[PW_T(728, [700, 28]), MC_T(7)]),
        N("In this problem we check 3 facts.", "862 ÷ 2 = 431 (True); 369 ÷ 3 = 123 (True); 408 ÷ 4 = 102, not 12 (False).", ["Divide each one.", "Circle."],
          "Frame: “This is false because ___.”", "Place value chart.", "Circling True for 408 ÷ 4 = 12. Response: “400 ÷ 4 = 100.”", tell="“Check each line.”",
          tools=[MC_T(4)]),
        N("In this problem we use 300 + 60 + 15.", "100 + 20 + 5 = 125.", ["300 ÷ 3.", "60 ÷ 3.", "15 ÷ 3.", "Add."], "Frame: “15 ÷ 3 = ___.”",
          "Multiplication chart.", "Writing 2 for 60 ÷ 3. Response: “6 tens ÷ 3 = 2 tens.”", tell="“Each part divides by 3.”", tools=[PW_T(375, [300, 60, 15])]),
        N("In this problem pencils are shared, then given away.", "365 ÷ 5 = 73 (350 + 15: 70 + 3); 73 − 20 = 53.", ["365 ÷ 5 = 73.", "73 − 20 = 53.", "Write 53 pencils."],
          "Pre-teach “share equally”, “office”. Frame: “Each class has ___ pencils.”", "A bar model with 5 parts.", "Stopping at 73. Response: “They gave some away.”",
          tell="“2 steps: divide, then subtract.”", reveals="Divides in a 2-step story. Skip if overloaded.", tools=[BAR_T(365, 5, 73)]),
        N("In this problem we check with multiplication.", "5 × 63 = 315 and 315 + 2 = 317, so Jassim is right.", ["5 × 63 = 315.", "315 + 2 = 317.", "Circle True."],
          "Frame: “I know because 5 × 63 = ___.”", "Multiplication chart.", "Circling False without checking. Response: “Multiply to check.”",
          tell="“× is the inverse of ÷.”", reveals="Checks a remainder with ×. Skip if overloaded.", tools=[MC_T(5)]),
    ],
    "exit": [
        N("In this problem we divide 636 by 6.", "100 + 6 = 106.", ["Break apart, divide, add."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 16. Note it.", reveals="Keeps the 0 in the tens."),
        N("In this problem a string is cut.", "848 ÷ 4 = 200 + 10 + 2 = 212 cm.", ["Divide each part."], "Read the question aloud.", "Read aloud.",
          "Writing 2,012 or 22. Note it.", reveals="Division in a measure story."),
    ],
}

# Tools for the exits / T-F (26 Nov), and a visual / concrete support card for every problem.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
_NOTES["youdo"][4]["tools"] = [PW_T(862, [800, 60, 2]), PW_T(369, [300, 60, 9]), PW_T(408, [400, 8])]
_NOTES["youdo"][7]["tools"] = [{"k": "column", "op": "x", "a": 63, "b": 5}, {"k": "equalgroups", "groups": 5, "each": 63, "total": 317, "remainder": 2}]
_NOTES["exit"][0]["tools"] = [PW_T(636, [600, 36])]
_NOTES["exit"][1]["tools"] = [BAR_T(848, 4, 212), PW_T(848, [800, 40, 8])]
_NOTES["wedo"][2]["tools"] = [PW_T(638, [600, 30, 8]), {"k": "equalgroups", "groups": 3, "each": 2, "total": 8, "remainder": 2}]


def SD(n, d, parts, ans, extra=None):
    """support card: divide n by d by breaking apart into parts, with this problem's numbers."""
    names = " + ".join(str(p) for p in parts)
    return S([f"Make {n} with place value counters on an H T O chart.", f"Share each place into {d} equal groups: hundreds first, then tens, then ones.",
              f"Count 1 group: {ans}."] + ([extra] if extra else []),
             [f"Draw a part-whole model: {n} = {names}.", f"Write ÷ {d} under each part.", "Add the answers."],
             f"“{d} divides every part, so we share each part and add: {n} ÷ {d} = {ans}.”",
             f"Check with ×: {ans} × {d}.", [PW_T(n, list(parts)), PV_T(n, PVH)])


_SUP = {
    "prereq": [
        S(["Take 8 ten rods.", "Share them into 4 groups: 2 rods each.", "2 tens = 20."], ["Draw 8 tens.", "Ring 4 equal groups."],
          "“8 tens ÷ 4 = 2 tens. The place stays tens.”", "Do 8 ÷ 4 with counters first.", [PV_T(80, PVH)]),
        S(["Take 6 hundred flats.", "Share them into 3 groups: 2 flats each.", "2 hundreds = 200."], ["Draw 6 hundred squares.", "Ring 3 equal groups."],
          "“6 hundreds ÷ 3 = 2 hundreds.”", "Do 6 ÷ 3 with counters first.", [PV_T(600, PVH)]),
        S(["Make 844 with counters: 8 hundreds, 4 tens, 4 ones.", "Push each place apart: 800, 40, 4."], ["Write 844 in an H T O chart.", "Write the value of each digit."],
          "“Each digit has a value: 8 hundreds is 800.”", "Use arrow cards 800, 40 and 4.", [PW_T(844, [800, 40, 4]), PV_T(844, PVH)]),
    ],
    "ido": [
        SD(844, 4, [800, 40, 4], 211),
        SD(576, 4, [400, 160, 16], 144, "1 hundred is left: exchange it for 10 tens. Share the 17 tens: 4 each, 1 ten left. Exchange it for 10 ones: 16 ones, 4 each."),
    ],
    "wedo": [
        SD(639, 3, [600, 30, 9], 213),
        SD(456, 3, [300, 150, 6], 152, "1 hundred is left: exchange it for 10 tens. 15 tens shared into 3 groups is 5 tens each."),
        S(["Make 638 with counters.", "Share into 3 groups: 2 hundreds, 1 ten, 2 ones each.", "2 ones are left over: the remainder."],
          ["Draw a part-whole model: 600 + 30 + 8.", "8 ÷ 3: draw 8 dots in 3 groups of 2. Circle the 2 left."],
          "“The 8 ones do not share equally into 3. The 2 left over is the remainder.”", "Share 8 counters into 3 cups first.",
          [{"k": "equalgroups", "groups": 3, "each": 2, "total": 8, "remainder": 2}, PW_T(638, [600, 30, 8])]),
    ],
    "youdo": [
        SD(486, 2, [400, 80, 6], 243),
        SD(963, 3, [900, 60, 3], 321, "Then 884 ÷ 4: 800 + 80 + 4, so 200 + 20 + 1 = 221."),
        S(["Make 525 with counters.", "Exchange the 2 tens for 20 ones: 25 ones.", "Share 5 hundreds and 25 ones into 5 groups: 1 hundred and 5 ones each."],
          ["Draw a part-whole model: 500 + 25.", "500 ÷ 5 = 100, 25 ÷ 5 = 5."], "“There are no tens in each group, so the tens digit is 0: 105.”",
          "Check: 105 × 5 = 525.", [PW_T(525, [500, 25]), PV_T(105, PVH)]),
        SD(728, 7, [700, 28], 104, "There are no tens in each group: write 0 tens."),
        S(["Make each number with counters.", "Share into the groups. Count 1 group.", "408 ÷ 4: 1 hundred, 0 tens, 2 ones each = 102."],
          ["Draw a part-whole model for each.", "862 = 800 + 60 + 2; 369 = 300 + 60 + 9; 408 = 400 + 8."],
          "“Work each one out, then compare with the answer given.”", "Check with ×: 12 × 4 is only 48.", [PW_T(408, [400, 8]), PV_T(102, PVH)]),
        SD(375, 3, [300, 60, 15], 125),
        S(["Take 365 counters (or place value counters).", "Share them into 5 cups: 73 each.", "Take 20 away from 1 cup: 53."],
          ["Draw a bar of 365 with 5 equal parts of 73.", "Draw 1 part and cross out 20."], "“Share first. Then each class gives 20 away: subtract.”",
          "Break apart 365 = 350 + 15: 70 + 3.", [BAR_T(365, 5, 73), PW_T(365, [350, 15])]),
        S(["Make 5 groups of 63 with place value counters.", "Count: 315.", "Add 2 more: 317."], ["Draw a bar of 5 parts of 63 and a small part of 2.", "The whole is 317."],
          "“Multiply to check: 5 × 63 + 2 = 317, so Jassim is right.”", "5 × 60 = 300 and 5 × 3 = 15.", [{"k": "column", "op": "x", "a": 63, "b": 5}]),
    ],
    "exit": [
        S(["Make 636 with counters.", "Share into 6 groups: 1 hundred, 0 tens, 1 one each."], ["Draw a part-whole model: 600 + 36."],
          "“6 divides 600 and 36.”", "Exit ticket: support only after the student tries alone.", [PW_T(636, [600, 36])]),
        S(["Use a strip of paper for 848 cm.", "Fold it into 4 equal pieces."], ["Draw a bar of 848 with 4 equal parts.", "848 = 800 + 40 + 8."],
          "“Cut into 4 equal pieces: divide by 4.”", "Exit ticket: support only after the student tries alone.", [BAR_T(848, 4, 212)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply 7 by 8.", steps=["Read 7 × 8.", "5 × 8 = 40 and 2 × 8 = 16.", "40 + 16 = 56."],
       point="7 × 8 is 7 groups of 8: split 7 into 5 and 2.", ell="Frame: “7 × 8 = ___.”", tier2="Give a multiplication chart, 8s column.",
       watch="Writing 15 (7 + 8). Response: “7 groups of 8.”", tools=[MC_T(8), {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}],
       support=S(["Make 7 rows of 8 counters.", "Count 5 rows: 40. Count 2 rows: 16. Add: 56."], ["Draw an array 7 by 8.", "Split after 5 rows."],
                 "“5 eights and 2 eights make 7 eights.”", "Count in 8s on the chart.", [{"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}])),
    gd(intro="In this box we compare 435 and 453.", steps=["Hundreds: 4 and 4, the same.", "Tens: 3 and 5. 3 is less.", "Write <."],
       point="Compare from the greatest place; the first place that is different decides.", ell="Frame: “435 is less than 453.”", tier2="Give a place value chart.",
       watch="Writing > (5 ones is more than 3 ones). Response: “Compare the tens first.”", tools=[{"k": "compare", "a": 435, "b": 453}, PV_T(435, PVH)],
       support=S(["Make 435 and 453 with base 10 blocks.", "Hundreds are equal. Count the tens: 3 and 5."], ["Mark 435 and 453 on a number line from 400 to 500.", "435 is further left: less."],
                 "“Same hundreds, so look at the tens.”", "Open arms toward the greater number.", [{"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "all", "marks": [435, 453]}])),
    gd(intro="In this box we count the sides of a hexagon.", steps=["Put a finger on 1 side.", "Count each side round: 6.", "Write 6."],
       point="A hexagon is a shape with 6 straight sides.", ell="Frame: “A hexagon has ___ sides.”", tier2="Give a hexagon shape to hold.",
       watch="Counting a side twice. Response: “Mark the side you start on.”", tools=[{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}],
       support=S(["Hold a hexagon pattern block.", "Put a dot sticker on each side as you count."], ["Draw a hexagon.", "Number each side 1 to 6."],
                 "“Hexa means 6: 6 sides.”", "Compare with a pentagon: 5 sides.", [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}])),
    gd(intro="In this box we find a time 20 minutes later.", steps=["Show 3:30 on the clock.", "Count on 20 minutes: 3:40, 3:50.", "Write 3:50."],
       point="Count on in minutes from the start time.", ell="Frame: “20 minutes after 3:30 is ___.”", tier2="Give a clock to move the hands.",
       watch="Writing 3:20 (counting back). Response: “After means later: count on.”", tools=[{"k": "clock", "time": "3:30", "to": "3:50"}],
       support=S(["Set a clock to 3:30.", "Move the minute hand 4 jumps of 5 minutes.", "Read 3:50."], ["Draw a time line from 3:30.", "Jump + 10, + 10."],
                 "“20 minutes later: the minute hand moves on 20.”", "Count on in 10s.", [{"k": "clock", "time": "3:30", "to": "3:50"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# R7 (page cap: answer-sized boxes made the sheet longer; the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False   # (picture fixes G3 tried it back on the sheet: it makes a 6th page, so it stays on the slides)

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: 3-digit ÷ 1-digit is Grade 4 (4.NBT.B.6)."
