"""Grade 2 · Link multiplication and division (G2 W32).
Sources: WRM Year 3 Spring Block 1 (Multiplication and division B) Step 6 teaching slides, worksheet, TA pre-teach,
answers and its Guide D teaching guide (Curriculum Hub). One array shows a fact family (3 × 4, 4 × 3, 12 ÷ 3, 12 ÷ 4);
swap the ones counters for tens counters to get the related tens facts (3 × 40 = 120, 120 ÷ 3 = 40). Only ONE number
becomes 10 times bigger. Simplified for Grade 2 (SPED / ELL). Test formats practised: 4-option multiple choice,
"circle all that are true", True / False, missing numbers, "Explain". Year build yb64."""
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, arr, pvc,
                        ARR_T, MC_T, PV_T, EQG_T, BAR_T, coins_svg, BOX)

TENS = lambda rows, k: pvc([(k, 0)] * rows, n=2, sign="", cw=150, r=13)
SP = "&nbsp;&nbsp;&nbsp;"
F4 = lambda a, b: fr(SP.join((f"{a} × {b} = {{B}}", f"{b} × {a} = {{B}}", f"{a * b} ÷ {a} = {{B}}", f"{a * b} ÷ {b} = {{B}}")))

WARM4 = [
    calc("8 × 4 =", "32", "Multiply", "fluency"),
    Wm(wq("Share 24 into 4 equal groups.", None, "24 ÷ 4 = {B}"), "6", "24 ÷ 4 = ___", "Divide", "last week"),
    Wm(wq("Find the total.", coins_svg([50, 25, 10], grade="Grade 2"), "{B} dh"), "85 dh", "Find the total: 50 dh, 25 dh, 10 dh.", "Money", "last term"),
    calc("346 + 237 =", "583", "Add 3-digit numbers", "last month"),
]

L = dict(
    id="G2_Link_multiplication_and_division", warm_h=30, check_h=46,
    tools=["array", "pvchart", "multchart", "equalgroups"],
    grade="Grade 2",
    title="Link multiplication and division",
    ican="I can use a fact I know to find related multiplication and division facts.",
    ccss="3.OA.B.6, 3.OA.C.7",
    wrm="WRM Year 3 · Spring Block 1 · Step 6",
    prereq=[
        dict(q=wq("Count. 2 rows of 5.", arr(2, 5), "2 × 5 = {B}"), a="10", slide="2 rows of 5: 2 × 5 = ___"),
        calc("3 × 4 =", "12", "Multiply", "check"),
        calc("12 ÷ 3 =", "4", "Divide", "check"),
    ],
    intro=dict(
        vocab=[("array", "equal rows and columns"), ("related fact", "a fact I get from a fact I know"),
               ("inverse", "÷ undoes ×: 3 × 4 = 12, so 12 ÷ 4 = 3")],
        svg=arr(3, 4),
        rule="1 array gives 4 facts. Tens counters give the tens facts: only 1 number is 10 times bigger.",
        stem="___ × ___ = ___, so ___ ÷ ___ = ___.",
    ),
    ido=[
        dict(prompt="Write 4 facts for the array.", svg=arr(3, 4, r=34, gap=18), work=F4(3, 4),
             a="12; 12; 4; 3", notes="3 rows of 4 is 12. Turn it: 4 columns of 3 is 12. Share 12 into 3 rows: 4 each. Into 4 columns: 3 each."),
        dict(prompt="The counters are tens. Write the facts.", svg=TENS(3, 4), work=frs("3 × 40 = {B}", "120 ÷ 3 = {B}"),
             a="120; 40", notes="Same array, but each counter is 10. 3 × 4 tens = 12 tens = 120. 12 tens ÷ 3 = 4 tens = 40."),
    ],
    wedo=[
        dict(prompt="Write 4 facts for the array.", svg=arr(2, 6, r=26, gap=14), work=F4(2, 6),
             a="12; 12; 6; 2"),
        dict(prompt="Use 6 ÷ 3 = 2.", work=frs("6 tens ÷ 3 = {B} tens", "60 ÷ 3 = {B}"), a="2; 20"),
        dict(prompt="Tiny says: “240 ÷ 80 = 30.” Circle True or False.", work=TF + fr("24 ÷ 8 = {B}, so 240 ÷ 80 = {B}"), a="False. 24 ÷ 8 = 3, so 240 ÷ 80 = 3."),
    ],
    youdo=[
        dict(stars=1, prompt="Write 4 facts for the array.", svg=arr(5, 4, r=30, gap=14), work=F4(5, 4),
             a="20; 20; 4; 5"),
        dict(stars=1, prompt="Use 5 × 4 = 20.", work=frs("5 × 40 = {B}", "50 × 4 = {B}"), a="200; 200"),
        dict(stars=1, prompt="Use 9 ÷ 3 = 3.", work=fr("90 ÷ 3 = {B}"), a="30"),
        dict(stars=2, prompt="Write the missing numbers.", work=frs("{B} × 4 = 80", "60 ÷ {B} = 20"), a="20; 3"),
        dict(stars=2, prompt="80 ÷ 4 = ? Circle the answer.", work=mc(["2", "20", "200", "320"]), a="b) 20"),
        dict(stars=2, prompt="3 × 6 = 18. Circle all that are true.", work=mc(["30 × 6 = 180", "3 × 60 = 180", "30 × 60 = 180", "6 × 30 = 180"]),
             a="a), b) and d). 30 × 60 is 1,800."),
        dict(stars=3, prompt="150 pencils go into 5 boxes. Each box has the same. How many pencils are in 1 box?",
             work=frs("15 ÷ 5 = {B}", "150 ÷ 5 = {B}"), a="3; 30 pencils", multistep=True),
        dict(stars=3, prompt="Amir says: “4 × 3 = 12, so 40 × 30 = 120.” Explain why Amir is wrong.",
             work=frs("40 × 3 = {B}", "40 × 30 = {B}"), a="120; 1,200. Only 1 number may be 10 times bigger.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Use 8 ÷ 2 = 4.", work=frs("80 ÷ 2 = {B}", "80 ÷ 4 = {B}"), a="40; 20"),
        dict(wide=True, prompt="Circle True or False.", work=tf_rows("240 ÷ 80 = 30"), a="False. 240 ÷ 80 = 3."),
    ],
)
L["student_intro"] = "In this lesson we will use 1 fact to find more facts. We use arrays and tens."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, 24 counters for box 2, coins for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 1 · Step 6 · Link multiplication and division"
L["guide"] = guide(
    one="One known fact gives a family of facts: an array shows 4 facts, and tens counters give the tens facts: “6 ones ÷ 3 = 2 ones, so 6 tens ÷ 3 = 2 tens: 60 ÷ 3 = 20.”",
    dnm="use the fact you know, do not work it out again. Only ONE number becomes 10 times bigger (30 × 6, not 30 × 60).",
    model="The same array with ones counters, then with tens counters (a tens and ones chart).",
    avoid="“Add a zero” (say “tens”); scaling both numbers (30 × 60 = 180); long division.",
    strands=["multiply (fluency)", "divide (last week)", "money (last term)", "add 3-digit numbers (last month)"],
    checks=["2 rows of 5: 2 × 5 = 10.", "3 × 4 = 12.", "12 ÷ 3 = 4."],
    gate="if a student does not see × and ÷ in one array, run the TA pre-teach first: build 3 rows of 4 and write 4 facts.",
    vocab=[("array", "equal rows and columns"), ("related fact", "a fact I get from a fact I know"), ("inverse", "÷ undoes ×")],
    words=["“What 4 facts does this array show?”", "“What if the counters were tens?”", "“Which number is 10 times bigger: one, or both?”"],
    routine="Say the fact you know, change ones to tens, say the new fact, check only 1 number changed.",
    route=["Array 3 rows of 4: 4 facts.", "Same array, tens counters: 3 × 40 = 120, 120 ÷ 3 = 40.",
           "8 ÷ 2 = 4, so 8 tens ÷ 2 = 4 tens = 40.", "Which are true? Only 1 number is 10 times bigger."],
    ido_watch=["<b>Writes 12 ÷ 3 = 12:</b> “Share 12 into 3 rows. How many in each row?”", "<b>Writes 12 for 3 × 40:</b> “12 what? 12 tens.”"],
    talk="Partner A says the fact: “3 × 4 = 12.” Partner B says the tens fact: “3 × 40 = 120.” Swap.",
    wedo_watch=["<b>Circles 30 × 60 = 180:</b> “Both numbers are 10 times bigger. Is it 10 times or 100 times?”",
                "<b>Agrees with Tiny:</b> “24 tens ÷ 8 tens. How many 8 tens in 24 tens?”"],
    stuck="Go back to the array with ones counters. Then put tens counters on top of each one.",
    indep="Check every student's first ★ problem within 2 minutes. Arrays and tens counters on the tables.",
    skip="Protect: the 4 array facts and the tens facts (★). Leave the Explain problem until the tens facts are secure.",
    exits=["40 and 20. Shows: uses 8 ÷ 2 = 4 for the tens facts.", "False: 240 ÷ 80 = 3. Shows: only 1 number is 10 times bigger."],
    show="Write 150 ÷ 5. “What fact helps?” (15 ÷ 5 = 3, so 15 tens ÷ 5 = 3 tens = 30.)",
    stems="“___ × ___ = ___, so ___ ÷ ___ = ___.” “___ ones ÷ ___ = ___ ones, so ___ tens ÷ ___ = ___ tens.”",
    support="Counters, tens counters (or base 10 rods), an array mat, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: array, related fact, inverse.",
                      point="An array shows × and ÷ at the same time: 3 rows of 4 is 12, and 12 shared into 3 rows is 4. That is why the facts are related.",
                      ell="Point to a row, then a column. Students echo “3 rows of 4”.",
                      student="“3 × 4 = 12, so 12 ÷ 3 = 4.” Rehearse: choral, partner, on your own.",
                      tier2="Build the array with real counters. Cover it with a hand to share.",
                      watch="Students who think the division is a new fact. Response: “Look: it is the same array.”")

attach(L, {
    "prereq": [
        N("In this problem we read an array.", "2 rows of 5 is 2 × 5 = 10.", ["Count the rows: 2.", "Count in each row: 5.", "2 × 5 = 10."],
          "Frame: “___ rows of ___.”", "Point and count each row.", "Writing 2 + 5. Response: “2 rows of 5: multiply.”", tools=[ARR_T(2, 5)]),
        N("In this problem we recall a fact.", "3 × 4 = 12.", ["Count in 4s: 4, 8, 12."], "Frame: “3 × 4 = ___.”", "Use the multiplication chart.",
          "Writing 7. Response: “× means groups of.”", tools=[MC_T(3)]),
        N("In this problem we divide.", "12 ÷ 3 = 4 because 3 × 4 = 12.", ["Think: 3 × ? = 12.", "Write 4."], "Frame: “12 ÷ 3 = ___.”",
          "Share 12 counters into 3 groups.", "Writing 9. Response: “Share, do not subtract.”", stuck="Gate: if this is not secure, run the TA pre-teach.",
          tools=[EQG_T(3, 4)]),
    ],
    "ido": [
        N("In this problem we write 4 facts for 1 array.", "3 rows of 4 and 4 columns of 3 are the same 12 counters, so 1 array gives 2 × facts and 2 ÷ facts.",
          ["Count the rows: 3 × 4 = 12.", "Count the columns: 4 × 3 = 12.", "Share into rows: 12 ÷ 3 = 4.", "Share into columns: 12 ÷ 4 = 3."],
          "Point to the rows, then the columns. Frame: “3 rows of 4 is 12.”", "Real counters; cover the columns with paper.",
          "Writing 12 ÷ 3 = 12. Response: “How many in each row?”", say="“What 4 facts does this array show?”", tools=[ARR_T(3, 4)]),
        N("In this problem the counters are tens.", "Each counter is 10, so 3 × 4 tens = 12 tens = 120. 12 tens ÷ 3 = 4 tens = 40.",
          ["Same array: 3 rows of 4.", "Each counter is 10.", "3 × 40 = 120.", "120 ÷ 3 = 40."],
          "Frame: “3 × 4 tens = 12 tens.”", "Put a tens rod on each counter.", "Writing 12. Response: “12 tens. What is 12 tens?”",
          say="“What if the counters were tens?”", tools=[PV_T(120, ["H", "T", "O"]), ARR_T(3, 4)]),
    ],
    "wedo": [
        N("In this problem we write 4 facts.", "2 rows of 6 = 12; 6 columns of 2 = 12; 12 ÷ 2 = 6; 12 ÷ 6 = 2.", ["Rows: 2 × 6.", "Columns: 6 × 2.", "Share: 12 ÷ 2, 12 ÷ 6."],
          "Partners say the 4 facts in turn.", "Real counters.", "Mixing up 12 ÷ 2 and 12 ÷ 6. Response: “How many groups? How many in each?”", tools=[ARR_T(2, 6)]),
        N("In this problem we use 6 ÷ 3 = 2.", "6 tens ÷ 3 = 2 tens = 20.", ["Say the fact.", "Say it in tens.", "2 tens = 20."], "Frame: “6 tens ÷ 3 = ___ tens.”",
          "6 tens rods into 3 groups.", "Writing 2. Response: “2 tens is 20.”", tools=[EQG_T(3, 20)]),
        N("In this problem we check Tiny.", "24 tens ÷ 8 tens = 3, the same as 24 ÷ 8 = 3. Both numbers are tens, so the answer is 3, not 30.",
          ["24 ÷ 8 = 3.", "240 is 24 tens. 80 is 8 tens.", "How many 8 tens in 24 tens? 3.", "Circle False."],
          "Frame: “I disagree because ___.”", "Count in 80s: 80, 160, 240.", "Circling True. Response: “3 × 80 = 240. Check it.”", tools=[MC_T(8)]),
    ],
    "youdo": [
        N("In this problem we write 4 facts.", "5 rows of 4 = 20.", ["Rows: 5 × 4.", "Columns: 4 × 5.", "Share: 20 ÷ 5, 20 ÷ 4."],
          "Frame: “5 rows of 4 is ___.”", "Real counters.", "Writing 20 ÷ 5 = 20. Response: “How many in each row?”", tell="“Count the rows first.”", tools=[ARR_T(5, 4)]),
        N("In this problem we use 5 × 4 = 20.", "5 × 4 tens = 20 tens = 200. 5 tens × 4 = 20 tens = 200.", ["5 × 4 = 20.", "20 tens = 200."],
          "Frame: “5 × 4 tens = ___ tens.”", "Tens rods.", "Writing 20. Response: “20 tens.”", tell="“Say it in tens.”", tools=[PV_T(200, ["H", "T", "O"])]),
        N("In this problem we use 9 ÷ 3 = 3.", "9 tens ÷ 3 = 3 tens = 30.", ["9 ÷ 3 = 3.", "3 tens = 30."], "Frame: “9 tens ÷ 3 = ___ tens.”",
          "9 tens rods in 3 groups.", "Writing 3. Response: “3 tens.”", tell="“Use the fact.”", tools=[EQG_T(3, 30)]),
        N("In this problem we find missing numbers.", "2 tens × 4 = 8 tens, so 20 × 4 = 80. 6 tens ÷ 3 = 2 tens, so 60 ÷ 3 = 20.",
          ["Think: ? × 4 = 8, so ? tens × 4 = 8 tens.", "Think: 6 ÷ ? = 2."], "Frame: “___ × 4 = 80.”", "Use the multiplication chart.",
          "Writing 2 for the first. Response: “2 or 2 tens?”", tell="“Check: put your number in. Is it true?”", tools=[MC_T(4)]),
        N("In this problem we choose the answer.", "8 ÷ 4 = 2, so 8 tens ÷ 4 = 2 tens = 20.", ["8 ÷ 4 = 2.", "2 tens = 20.", "Circle b)."],
          "Frame: “80 ÷ 4 = ___.”", "8 tens rods in 4 groups.", "Circling 320 (multiplies). Response: “÷ means share.”", tell="“Is it × or ÷?”",
          tools=[EQG_T(4, 20)]),
        N("In this problem we circle all the true facts.", "30 × 6, 3 × 60 and 6 × 30 have 1 number 10 times bigger: 180. 30 × 60 has 2: 1,800.",
          ["Check each one.", "Which number is 10 times bigger?", "Circle a), b) and d)."], "Frame: “Only 1 number is 10 times bigger.”",
          "Underline the number with a 0.", "Circling 30 × 60. Response: “Both numbers changed.”", tell="“Check every one.”", tools=[MC_T(6)]),
        N("In this problem we share pencils.", "150 is 15 tens. 15 ÷ 5 = 3, so 15 tens ÷ 5 = 3 tens = 30.", ["15 ÷ 5 = 3.", "15 tens ÷ 5 = 3 tens.", "30 pencils."],
          "Pre-teach “each box has the same”. Frame: “There are ___ pencils in 1 box.”", "A bar model with 5 equal parts.",
          "Writing 3. Response: “3 pencils or 3 tens?”", tell="“Share means ÷.”", reveals="Uses a fact in a story. Skip if overloaded.",
          tools=[BAR_T(150, 5, 30)]),
        N("In this problem we explain Amir's mistake.", "40 × 30 makes BOTH numbers 10 times bigger: 4 × 3 = 12, 40 × 3 = 120, 40 × 30 = 1,200.",
          ["40 × 3 = 120.", "Only 1 number is 10 times bigger.", "40 × 30 is 1,200."], "Frame: “Only 1 number is 10 times bigger.”",
          "Tens rods: 4 tens × 3.", "Agreeing with Amir. Response: “How many numbers got a 0?”", tell="“Look at both numbers.”",
          reveals="Sees only 1 number scales. Skip if overloaded.", tools=[MC_T(4)]),
    ],
    "exit": [
        N("In this problem we use 8 ÷ 2 = 4.", "8 tens ÷ 2 = 4 tens = 40; 8 tens ÷ 4 = 2 tens = 20.", ["Say it in tens."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 4 and 2. Note it.", reveals="Derives tens facts."),
        N("In this problem we check a fact.", "24 tens ÷ 8 tens = 3. False.", ["Check with 3 × 80."], "Read the question aloud.", "Read aloud.",
          "Circling True. Note it.", reveals="Only 1 number scales."),
    ],
})
