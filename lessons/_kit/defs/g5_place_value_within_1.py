"""Grade 5 · Place value within 1 (G5 W05).
Sources: WRM Year 6 Spring Block 3 (Decimals) Step 1 teaching slides and its Guide D teaching guide (Curriculum Hub).
A decimal less than 1 is made of tenths, hundredths and thousandths; 10 of one place make 1 of the place to its left.
Read and write numbers from a place value chart (counters and digits), use 0 as a placeholder, partition to
thousandths, give the value of a digit. Test formats practised: 4-option multiple choice, "circle all that apply",
True / False, "Explain". Simplified for Grade 5 (SPED / ELL). Year build yb73."""
from defs._yb73 import (N, attach, finish_warm, guide, gd, big, fr, frs, Wm, calc, mc, tf_rows, dchart, yes_no, lines,
                        PV_T)

C4 = ["O", "t", "h", "th"]
ch = lambda *v: dchart(C4, list(v), cw=118, r=23, short=True)
dg = lambda *v: dchart(C4, list(v), mode="digits", cw=130)
READ = ("{B} ones, {B} tenths, {B} hundredths, {B} thousandths", "The number is {B}.")
DG = lambda d: {"k": "decimalgrid", "shaded": d}
PVD = lambda d: PV_T(d, ["O", "t", "h", "th"])

WARM4 = [
    calc("7 × 8 =", "56", "Multiply", "fluency"),
    calc("4,236 ÷ 6 =", "706", "Divide", "last week"),
    Wm(fr("Round 3,748,215 to the nearest million: {B}"), "4,000,000", "Round 3,748,215 to the nearest million.", "Rounding", "last month"),
    calc("0.3 + 0.4 =", "0.7", "Add decimals", "last term"),
]

L = dict(
    id="G5_Place_value_within_1", warm_h=30, check_h=46,
    tools=["pvchart", "decimalgrid", "numberline", "counters"],
    grade="Grade 5",
    title="Place value within 1",
    ican="I can read and write numbers less than 1 with tenths, hundredths and thousandths.",
    ccss="5.NBT.A.1, 5.NBT.A.3",
    wrm="WRM Year 6 · Spring Block 3 · Step 1",
    prereq=[
        dict(q=big("10 tenths = {B} one"), a="1", slide="10 tenths = ___ one"),
        dict(q=big("0.5 = {B} tenths"), a="5", slide="0.5 = ___ tenths"),
        dict(q=big("0.34 = 3 tenths and {B} hundredths"), a="4", slide="0.34 = 3 tenths and ___ hundredths"),
    ],
    intro=dict(
        vocab=[("tenth", "1 whole split into 10 equal parts: 0.1"), ("hundredth", "1 whole split into 100 equal parts: 0.01"),
               ("thousandth", "1 whole split into 1,000 equal parts: 0.001")],
        svg=ch(0, 2, 4, 1),
        rule="10 of a place make 1 of the place to its left. Read the chart from left to right.",
        stem="There are ___ ones, ___ tenths, ___ hundredths and ___ thousandths. The number is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Complete the sentences.", svg=ch(0, 3, 5, 2), work=frs(*READ), a="0, 3, 5, 2. 0.352.",
             notes="No ones: 0. Then 3 tenths, 5 hundredths, 2 thousandths: 0.352."),
        dict(wide=True, prompt="Complete. 10 counters make 1 counter to the left.",
             work=frs("10 thousandths = {B} hundredth", "10 hundredths = {B} tenth", "10 tenths = {B} one"), a="1; 1; 1",
             notes="0.001 × 10 = 0.01. 0.01 × 10 = 0.1. 0.1 × 10 = 1."),
    ],
    wedo=[
        dict(wide=True, prompt="Write the number. Why do we write a 0?", svg=ch(0, 0, 6, 3), work=fr("The number is {B}.") + lines(1),
             a="0.063. There are no tenths, so we write 0 in the tenths."),
        dict(prompt="Partition 0.381.", work=big("0.381 = {B} + {B} + {B}"), a="0.3 + 0.08 + 0.001"),
        dict(prompt="Write 0.208 in the chart.", svg=dg(None, None, None, None), a="0, 2, 0, 8"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the number.", svg=ch(0, 2, 5, 7), work=fr("The number is {B}."), a="0.257"),
        dict(stars=1, prompt="Write the number.", svg=ch(0, 7, 0, 4), work=fr("The number is {B}."), a="0.704"),
        dict(stars=1, prompt="Write the value of the 9.", work=big("0.392") + fr("The 9 is worth {B}."), a="0.09 (9 hundredths)"),
        dict(stars=2, prompt="Complete.", work=frs("0.648 = 0.6 + {B} + 0.008", "0.405 = {B} + 0.005"), a="0.04; 0.4"),
        dict(stars=2, prompt="Circle all that have 3 hundredths.", work=mc(["0.135", "0.03", "0.3", "0.703"]),
             a="a) and b). 0.3 has 3 tenths. 0.703 has 3 thousandths."),
        dict(stars=2, wide=True, prompt="Circle True or False.", work=tf_rows("0.07 = 7 tenths", "10 thousandths = 1 hundredth", "0.4 = 0.400"),
             a="False (7 hundredths). True. True."),
        dict(stars=3, prompt="Use each digit once: 0, 3, 5, 8. Make the smallest number less than 1 with 3 decimal places.",
             work=fr("The number is {B}.") + lines(1), a="0.358 (0 ones, then 3, 5, 8 from the smallest).", multistep=True),
        dict(stars=3, wide=True, prompt="Tiny says: “0.07 is greater than 0.1 because 7 is greater than 1.” Explain why Tiny is wrong.",
             work=big("0.1 = {B} hundredths") + big("0.07 = {B} hundredths") + lines(1), a="10; 7. 0.1 is 10 hundredths, so 0.1 is greater."),
    ],
    exit=[
        dict(wide=True, prompt="Write the number.", svg=ch(0, 4, 6, 3), work=fr("The number is {B}."), a="0.463"),
        dict(wide=True, prompt="Partition 0.573.", work=big("0.573 = {B} + {B} + {B}"), a="0.5 + 0.07 + 0.003"),
    ],
)
L["student_intro"] = "In this lesson we will read and write numbers less than 1. We use tenths, hundredths and thousandths."
L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 3 · Step 1 · Place value within 1"
L["guide_url"] = "https://drive.google.com/file/d/1F5JVbkNN5d1-W_YZnGOFwTSW_MFWKWCB/view"
L["guide"] = guide(
    one="A decimal less than 1 is built from tenths, hundredths and thousandths, and 10 of one place make 1 of the place to its left: “There are ___ ones, ___ tenths, ___ hundredths and ___ thousandths. The number is ___.”",
    dnm="An empty column still needs a 0 (0.063). The column gives the value: the 7 in 0.07 is 7 hundredths, not 7 tenths.",
    model="A place value chart (Ones . Tenths Hundredths Thousandths) with place value counters, then digits.",
    avoid="“More digits means bigger” (0.07 > 0.1); dropping the 0 placeholder (0.63 for 0.063).",
    strands=["multiply (fluency)", "divide (last week)", "rounding (last month)", "add decimals (last term)"],
    checks=["10 tenths = 1 one.", "0.5 = 5 tenths.", "0.34 = 3 tenths and 4 hundredths."],
    gate="if a student cannot read tenths and hundredths, stop: build 0.34 with counters and a hundred square first.",
    vocab=[("tenth", "1 whole in 10 equal parts: 0.1"), ("hundredth", "1 whole in 100 equal parts: 0.01"), ("thousandth", "1 whole in 1,000 equal parts: 0.001")],
    words=["“Which column is it in?”", "“What is it worth?”", "“Why do we need the 0?”"],
    routine="Point to each column → say its name → count the counters → write 1 digit per column → read the number.",
    route=["Exchange: 10 thousandths = 1 hundredth, 10 hundredths = 1 tenth.", "Read counters into the stem: 0.352.",
           "An empty column: write 0 (0.063).", "Partition: 0.381 = 0.3 + 0.08 + 0.001.", "Value of a digit: the 9 in 0.392 is 0.09."],
    ido_watch=["<b>Writes 0.35 2 or 352:</b> “1 digit in each column, then the decimal point after the ones.”",
               "<b>Says 10 thousandths = 10 hundredths:</b> “10 small counters make 1 counter to the left.”"],
    talk="Partner A points to a column and says its name. Partner B says the digit and its value: “6 hundredths: 0.06.” Swap.",
    wedo_watch=["<b>Writes 0.63 for 0.063:</b> “How many tenths? Write that 0.”", "<b>Partitions 0.381 as 0.3 + 0.8 + 0.1:</b> “Which column is the 8 in?”"],
    stuck="Go back to real counters on a chart mat. Say each column name before writing.",
    indep="Check every student's first ★ problem within 2 minutes. Chart mats and counters on the tables.",
    skip="Protect: read a chart and the value of a digit (★). Leave the ★★★ problems if needed.",
    exits=["0.463. Shows: reads a chart to thousandths.", "0.5 + 0.07 + 0.003. Shows: partitions to thousandths."],
    show="A chart with 0 tenths, 6 hundredths, 3 thousandths. “What is the number, and why do we need the 0?”",
    stems="“There are ___ tenths, ___ hundredths and ___ thousandths.” “The ___ is worth ___.” “We write 0 because ___.”",
    support="Place value chart mats, place value counters (1, 0.1, 0.01, 0.001), a hundred square, digit cards.",
)
finish_warm(L, WARM4, "A times-table chart for box 1; grid paper for box 2; a place value chart for box 3; a hundred square for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: tenth, hundredth, thousandth.",
                      point="Each place is 10 times smaller than the place to its left: 1 one = 10 tenths, 1 tenth = 10 hundredths, 1 hundredth = 10 thousandths. That is why 10 counters exchange for 1 counter to the left.",
                      ell="Point along the chart: tenths, hundredths, thousandths. Stress the “-th” ending. Choral, partner, alone.",
                      student="“There are 0 ones, 2 tenths, 4 hundredths and 1 thousandth. The number is 0.241.”",
                      tier2="Chart mat and real counters. Cover all columns but one; say its name and count it.",
                      watch="Students who think more digits means bigger. Response: “Which column? 10 thousandths only make 1 hundredth.”")

attach(L, {
    "prereq": [
        N("In this problem we exchange tenths.", "10 tenths fill 1 whole, so 10 tenths = 1 one.", ["Count tenths: 0.1, 0.2 ... 1.", "Write 1."],
          "Frame: “10 tenths = 1 one.”", "A 10 grid: shade 10 columns.", "Writing 10. Response: “10 tenths make 1 one.”", tools=[DG(100)]),
        N("In this problem we read tenths.", "0.5 has 5 in the tenths column: 5 tenths.", ["Find the tenths column.", "Read the digit: 5."],
          "Frame: “0.5 = ___ tenths.”", "Hundred square: shade 5 columns.", "Writing 50. Response: “Which column is the 5 in?”", tools=[DG(50)]),
        N("In this problem we read hundredths.", "0.34 is 3 tenths and 4 hundredths.", ["3 in tenths.", "4 in hundredths."], "Frame: “3 tenths and ___ hundredths.”",
          "Hundred square: 3 columns and 4 squares.", "Writing 34. Response: “How many hundredths are left after the tenths?”",
          stuck="Gate: if hundredths are not secure, build 0.34 with counters first.", tools=[DG(34)]),
    ],
    "ido": [
        N("In this problem we read a chart.", "Each counter is worth its column: 3 counters of 0.1, 5 of 0.01, 2 of 0.001. Together 0.352.",
          ["Count the ones: 0.", "Count the tenths: 3.", "Hundredths: 5. Thousandths: 2.", "Write 0.352."],
          "Point to each column and say its name. Frame: “There are ___ tenths.”", "Chart mat and counters.",
          "Writing 352. Response: “Is there a whole one? Then where does the decimal point go?”", say="“Which column is it in?”", tools=[PVD("0.352")]),
        N("In this problem we exchange.", "Each place is 10 times the place to its right, so 10 counters make 1 counter to the left.",
          ["10 × 0.001 = 0.01.", "10 × 0.01 = 0.1.", "10 × 0.1 = 1."], "Frame: “10 ___ make 1 ___.”",
          "Real counters: swap 10 thousandths for 1 hundredth.", "Writing 10. Response: “10 small counters swap for 1 counter.”",
          say="“What is it worth?”", tools=[PVD("0.01")]),
    ],
    "wedo": [
        N("In this problem we use a 0.", "There are no tenths, so the tenths column needs a 0 to keep 6 in the hundredths: 0.063.",
          ["Ones: 0. Tenths: 0.", "Hundredths: 6. Thousandths: 3.", "Write 0.063.", "Say why the 0 is needed."],
          "Frame: “We write 0 because there are no tenths.”", "Point to the empty column.", "Writing 0.63. Response: “Then the 6 is in the tenths. Is that right?”",
          tools=[PVD("0.063")]),
        N("In this problem we partition.", "0.381 is 3 tenths, 8 hundredths, 1 thousandth: 0.3 + 0.08 + 0.001.", ["3 tenths = 0.3.", "8 hundredths = 0.08.", "1 thousandth = 0.001."],
          "Frame: “0.381 = ___ + ___ + ___.”", "Digit cards in a chart.", "Writing 0.3 + 0.8 + 0.1. Response: “Which column is the 8 in?”", tools=[PVD("0.381")]),
        N("In this problem we write digits in a chart.", "0.208: 0 ones, 2 tenths, 0 hundredths, 8 thousandths.", ["Say each digit and its column.", "Write 1 digit per box."],
          "Frame: “The 2 is in the tenths.”", "Read the number aloud digit by digit.", "Leaving hundredths empty. Response: “Write the 0.”", tools=[PVD("0.208")]),
    ],
    "youdo": [
        N("In this problem we read a chart.", "2 tenths, 5 hundredths, 7 thousandths: 0.257.", ["Count each column.", "Write 1 digit per place.", "0.257."],
          "Frame: “The number is ___.”", "Counters on a mat.", "Writing 257. Response: “Ones first: 0.”", tell="“Start with the ones.”", tools=[PVD("0.257")]),
        N("In this problem we read a chart with an empty column.", "No hundredths, so write 0 there: 0.704.", ["Tenths: 7.", "Hundredths: 0.", "Thousandths: 4."],
          "Frame: “There are 0 hundredths.”", "Point to the empty column.", "Writing 0.74. Response: “Where did the 0 hundredths go?”",
          tell="“An empty column needs a 0.”", tools=[PVD("0.704")]),
        N("In this problem we find a digit's value.", "The 9 is in the hundredths column, so it is worth 9 hundredths: 0.09.", ["Find the 9.", "Say the column: hundredths.", "0.09."],
          "Frame: “The 9 is worth ___.”", "Write 0.392 in a chart.", "Writing 9 or 0.9. Response: “Which column is it in?”",
          tell="“Look at the column, not just the digit.”", tools=[PVD("0.392")]),
        N("In this problem we complete partitions.", "0.648 = 0.6 + 0.04 + 0.008. 0.405 = 0.4 + 0.005 (0 hundredths).", ["Find the missing column.", "Write its value."],
          "Frame: “The 4 is worth ___.”", "Chart and digit cards.", "Writing 0.4 for the first. Response: “The 4 is in the hundredths.”",
          tell="“Check which column is missing.”", tools=[PVD("0.648")]),
        N("In this problem we circle all with 3 hundredths.", "0.135 and 0.03 have 3 in the hundredths column. 0.3 is tenths; 0.703 is thousandths.",
          ["Write each in a chart.", "Look at the hundredths column.", "Circle a) and b)."], "Frame: “The 3 is in the ___ column.”",
          "A chart for each number.", "Circling 0.3. Response: “0.3: which column is the 3 in?”", tell="“Check every one.”", tools=[PVD("0.135")]),
        N("In this problem we check 3 sentences.", "0.07 is 7 hundredths (false). 10 thousandths = 1 hundredth (true). 0.4 = 0.400: 0 hundredths and 0 thousandths add nothing (true).",
          ["Check each in a chart.", "Circle False, True, True."], "Frame: “It is false because ___.”", "Chart mat.",
          "Circling False for 0.4 = 0.400. Response: “What do the 0s add?”", tell="“Use the chart to check.”", tools=[PVD("0.4")]),
        N("In this problem we make the smallest number.", "Less than 1 means 0 ones. The smallest digit goes in the biggest place: 0.358.",
          ["Put 0 in the ones.", "Smallest digit in tenths: 3.", "Then 5, then 8.", "0.358."], "Frame: “The smallest digit goes in the tenths.”",
          "Digit cards on a chart.", "Writing 0.853. Response: “Which place is worth most?”", tell="“The tenths are worth the most.”",
          reveals="Uses place value to order. Skip if overloaded.", tools=[PVD("0.358")]),
        N("In this problem we explain Tiny's mistake.", "0.1 = 10 hundredths and 0.07 = 7 hundredths, so 0.1 is greater. Compare the same place.",
          ["0.1 = 10 hundredths.", "0.07 = 7 hundredths.", "10 > 7."], "Frame: “Tiny is wrong because ___.”", "Hundred square: shade both.",
          "Agreeing with Tiny. Response: “Which is bigger: 1 tenth or 7 hundredths? Shade them.”", tell="“Compare the same column.”",
          reveals="Compares by place value. Skip if overloaded.", tools=[DG(10)]),
    ],
    "exit": [
        N("In this problem we read a chart.", "4 tenths, 6 hundredths, 3 thousandths: 0.463.", ["Count each column."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 463. Note it.", reveals="Reads a chart to thousandths."),
        N("In this problem we partition.", "0.573 = 0.5 + 0.07 + 0.003.", ["Say each column."], "Read the question aloud.",
          "Read aloud.", "Writing 0.5 + 0.7 + 0.3. Note it.", reveals="Knows the value of each digit."),
    ],
})
