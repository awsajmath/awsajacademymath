"""Grade 2 · Divide a 2-digit number by a 1-digit number - no exchange.
Sources: WRM Y3 Spring Block 1 (Multiplication and division B) Step 7 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). Partition into tens and ones, divide the tens
first (a known fact: 6 tens ÷ 3 = 2 tens), then the ones, then add the 2 answers. Models: a Tens | Ones chart with one
row per group (every row worth the same) and a part-whole model with "÷" on each part. No short division, no
exchange, no remainders. Test formats: multiple choice, True / False with "Explain", a word problem with a hidden
divisor ("Omar and his 2 friends"). Year build yb66."""
from defs._yb66 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, share, pwd, cq)

PVC = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}
PW = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}
SH = lambda t, g: {"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": t // g}
MC = lambda col: {"k": "multchart", "col": col, "upTo": 10}

WARM4 = [
    calc("4 × 3 =", "12", "Multiplication facts", "fluency"),
    calc("23 × 3 =", "69", "Multiply 2-digit by 1-digit", "last week"),
    Wm(wq("Write the missing number.") + big("40 + {B} = 100"), "60", "40 + ___ = 100", "Number bonds to 100", "last month"),
    Wm(wq("Write the number. 3 hundreds, 4 tens and 6 ones.") + big("{B}"), "346", "3 hundreds, 4 tens and 6 ones. Write the number.",
       "Place value", "last term"),
]

L = dict(
    id="G2_Divide_2digit_by_1digit_no_exchange", warm_h=30, check_h=46,
    tools=["pvchart", "partwhole", "counters", "multchart", "barmodel"],
    grade="Grade 2",
    title="Divide a 2-digit number by a 1-digit number - no exchange",
    ican="I can divide a 2-digit number. I divide the tens first, then the ones.",
    ccss="3.OA.A.2, 4.NBT.B.6",
    wrm="WRM Year 3 · Spring Block 1 · Step 7",
    prereq=[
        dict(q=wq("Partition 63 into tens and ones.") + fr("63 = {B} + {B}"), a="60 + 3", slide="Partition 63 into tens and ones."),
        calc("6 ÷ 3 =", "2", "Divide", "check"),
        calc("60 ÷ 3 =", "20", "Divide", "check"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts: 63 = 60 + 3"), ("divide", "share into equal groups"),
               ("tens", "the 6 in 63 is 6 tens = 60")],
        svg=share(3, 2, 1),
        rule="63 ÷ 3: share the 6 tens, 2 tens in each row. Share the 3 ones, 1 in each row. Each row is 21.",
        stem="___ divided by ___ is equal to ___.",
    ),
    ido=[
        dict(prompt="Share 39 into 3 equal rows. Count 1 row.", svg=share(3, 1, 3), work=fr("39 ÷ 3 = {B}"), a="13",
             notes="3 tens: 1 ten in each row. 9 ones: 3 ones in each row. Each row is 10 + 3 = 13."),
        dict(prompt="Find 84 ÷ 4. Divide each part.", svg=pwd(84, [80, 4], 4), a="20 + 1 = 21",
             notes="84 is 80 and 4. 80 ÷ 4 = 20 (8 ÷ 4 = 2, so 8 tens ÷ 4 = 2 tens). 4 ÷ 4 = 1. 20 + 1 = 21."),
        dict(prompt="3 friends share 36 dates equally. How many dates does each friend get?", svg=pwd(36, [30, 6], 3),
             work=fr("Each friend gets {B} dates."), a="12 (30 ÷ 3 = 10, 6 ÷ 3 = 2)",
             notes="Share means divide: 36 ÷ 3. 30 ÷ 3 = 10 and 6 ÷ 3 = 2. 10 + 2 = 12 dates each."),
    ],
    wedo=[
        dict(prompt="Share 48 into 4 equal rows. Draw the counters.", svg=share(4, 1, 2, blank=True), work=fr("48 ÷ 4 = {B}"),
             a="12 (1 ten and 2 ones in each row)"),
        dict(prompt="Find 66 ÷ 2. Divide each part.", svg=pwd(66, [60, 6], 2), a="30 + 3 = 33"),
        dict(prompt="Tiny says: “44 ÷ 4 = 22.” Circle True or False. Explain.", work=TF + fr("44 ÷ 4 = {B}"),
             a="False. 4 tens ÷ 4 = 1 ten, 4 ones ÷ 4 = 1 one. 44 ÷ 4 = 11."),
        dict(prompt="Which fact helps you find 60 ÷ 3? Circle it.", work=mc(["6 + 3 = 9", "6 ÷ 3 = 2", "60 − 3 = 57"]),
             a="b) 6 ÷ 3 = 2, so 6 tens ÷ 3 = 2 tens = 20"),
    ],
    youdo=[
        dict(stars=1, prompt="Count 1 row. Complete.", svg=share(2, 3, 4), work=fr("68 ÷ 2 = {B}"), a="34"),
        dict(stars=1, prompt="Find 69 ÷ 3. Divide each part.", svg=pwd(69, [60, 9], 3), a="20 + 3 = 23"),
        dict(stars=1, prompt="Partition 86. Then divide each part by 2.", svg=pwd(86, [None, None], 2), a="80 and 6; 40 + 3 = 43"),
        cq("", "96 ÷ 3 =", "32 (90 ÷ 3 = 30, 6 ÷ 3 = 2)", stars=2),
        dict(stars=2, prompt="Circle all the answers that are 11.", work=mc(["22 ÷ 2", "55 ÷ 5", "64 ÷ 4", "88 ÷ 8"]),
             a="a) 22 ÷ 2, b) 55 ÷ 5 and d) 88 ÷ 8 (64 ÷ 4 = 16)"),
        dict(stars=2, prompt="4 teachers share 48 pencils equally. How many pencils does each teacher get?",
             work=fr("{B} pencils"), a="12 (40 ÷ 4 = 10, 8 ÷ 4 = 2)", multistep=True),
        dict(stars=3, prompt="Omar and his 2 friends share 63 stickers equally. How many stickers does each child get?",
             work=fr("{B} stickers"), a="21 (3 children: 60 ÷ 3 = 20, 3 ÷ 3 = 1)", multistep=True),
        dict(stars=3, prompt="Compare. Write <, > or =.", work=big("88 ÷ 4 {B} 66 ÷ 3"), a="= (both are 22)"),
    ],
    exit=[
        dict(wide=True, prompt="Find 64 ÷ 2. Divide each part.", svg=pwd(64, [60, 4], 2), a="30 + 2 = 32"),
        dict(wide=True, prompt="Do we divide the tens or the ones first? Circle it.", work=mc(["the tens", "the ones"]), a="a) the tens"),
    ],
)
L["student_intro"] = "In this lesson we will divide a 2-digit number. We divide the tens first, then the ones."
finish_warm(L, WARM4, "Give a multiplication chart for boxes 1 and 2, a 100 square for box 3 and base 10 for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 1 · Step 7 · Divide a 2-digit number by a 1-digit number - no exchange"
L["guide_url"] = "https://drive.google.com/file/d/1Lhcz-Z3YvkX0H0t6xLXZpGFbV6yIL8E_/view"
L["guide"] = guide(
    one="We partition into tens and ones, divide the tens first, then the ones, then add: “___ divided by ___ is equal to ___.”",
    dnm="tens first: 63 ÷ 3 is 60 ÷ 3 = 20 and 3 ÷ 3 = 1, so 21. Every group must be worth the same, not just have the same number of counters.",
    model="A Tens | Ones chart with one row per group (share the tens counters, then the ones), then a part-whole model with ÷ on each part.",
    avoid="Short division (the bus stop layout); numbers that need an exchange; remainders.",
    strands=["multiplication facts (fluency)", "multiply 2-digit by 1-digit (last week)", "number bonds to 100 (last month)",
             "place value (last term)"],
    checks=["63 = 60 + 3.", "6 ÷ 3 = 2.", "60 ÷ 3 = 20."],
    gate="if 60 ÷ 3 is shaky, stop. Build 6 tens with base 10 and share them into 3 rows: 2 tens = 20 in each row.",
    vocab=[("partition", "split a number into parts: 63 = 60 + 3"), ("divide", "share into equal groups"),
           ("tens", "the 6 in 63 is 6 tens = 60")],
    words=["“Partition it. How many tens? How many ones?”", "“Divide the tens first. Which fact helps you?”",
           "“Now divide the ones. Add the 2 answers.”", "“Is every row worth the same? How do you know?”"],
    routine="Partition, divide the tens, divide the ones, add, say the stem.",
    route=["Partition: “63 is 60 and 3.”", "Divide the tens with a fact: 6 ÷ 3 = 2, so 60 ÷ 3 = 20.", "Divide the ones: 3 ÷ 3 = 1.",
           "Add: 20 + 1 = 21.", "Say: “63 divided by 3 is equal to 21.”", "Show it on the chart, then on the part-whole model."],
    ido_watch=["<b>Starts with the ones:</b> “In division we share the tens first.”", "<b>Writes 20 and stops:</b> “Add the ones answer: 20 + 1.”"],
    talk="Partner A partitions and divides the tens. Partner B divides the ones and says the stem.",
    wedo_watch=["<b>Agrees with Tiny (22):</b> “Is each row worth 22? 44 is 4 tens and 4 ones. 1 ten and 1 one in each row.”",
                "<b>Circles 6 + 3:</b> “We divide. Which fact divides?”"],
    stuck="Give place value counters on a Tens | Ones chart. Share the tens one row at a time, then the ones.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Word problems have a grid to work on.",
    skip="Protect: partition, tens first, ones, add on one model. Leave the compare problem (★★★) until the method is secure.",
    exits=["64 ÷ 2 = 30 + 2 = 32.", "The tens first."],
    show="Show Tiny's “44 ÷ 4 = 22.” “Is Tiny correct? How do you know?”",
    stems="“___ is ___ tens and ___ ones.” “___ ÷ ___ = ___.” “___ divided by ___ is equal to ___.”",
    support="Place value counters, a Tens | Ones chart, a part-whole mat, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: partition, divide and tens.",
                      point="63 ÷ 3: the 6 tens share into 3 rows, 2 tens in each. The 3 ones share, 1 in each. Every row is worth 21, so 63 ÷ 3 = 21.",
                      ell="Point to the Tens column, then the Ones column. Say “tens”, “ones”. Students echo.",
                      student="“63 divided by 3 is equal to 21.” Choral, partner, alone.",
                      tier2="Build 63 with place value counters. Share the tens, then the ones, into 3 rows.",
                      watch="Students who count counters, not their value. Response: “What is this counter worth? 10.”")

attach(L, {
    "prereq": [
        N("In this problem we partition a number.", "63 is 6 tens and 3 ones: 60 + 3.", ["Find the tens: 6 tens = 60.", "Find the ones: 3."],
          "Frame: “63 is ___ tens and ___ ones.”", "Base 10: 6 rods and 3 cubes.", "Writing 6 + 3. Response: “6 tens is 60.”", tools=[PVC(63)]),
        N("In this problem we divide.", "6 shared into 3 equal groups: 2 in each.", ["Share 6 counters into 3 groups.", "2 in each."],
          "Frame: “6 ÷ 3 = 2.”", "6 counters and 3 circles.", "Writing 3. Response: “How many in each group?”", tools=[MC(3)]),
        N("In this problem we divide tens.", "6 tens ÷ 3 = 2 tens, so 60 ÷ 3 = 20. The fact 6 ÷ 3 helps.", ["Think 6 ÷ 3 = 2.", "6 tens ÷ 3 = 2 tens = 20."],
          "Frame: “6 tens ÷ 3 = 2 tens.”", "Share 6 ten rods into 3 groups.", "Writing 2. Response: “2 tens. What is 2 tens?”", tools=[PVC(60)]),
    ],
    "ido": [
        N("In this problem we share on a chart.", "3 tens share 1 to each row; 9 ones share 3 to each row. Every row is worth 13.",
          ["Share the tens: 1 ten in each row.", "Share the ones: 3 in each row.", "1 row: 10 + 3 = 13."], "Frame: “39 divided by 3 is equal to 13.”",
          "Real counters on a Tens | Ones mat, one row at a time.", "Writing 3 (one column only). Response: “Count the whole row.”",
          say="“Tens first. Then the ones. What is 1 row worth?”", tools=[PVC(39)]),
        N("In this problem we use a part-whole model.", "84 is 80 and 4. 8 tens ÷ 4 = 2 tens = 20. 4 ÷ 4 = 1. 20 + 1 = 21.",
          ["Partition: 80 and 4.", "80 ÷ 4 = 20.", "4 ÷ 4 = 1.", "20 + 1 = 21."], "Frame: “84 divided by 4 is equal to 21.”",
          "Cover the ones part while you divide the tens.", "Writing 2 for 80 ÷ 4. Response: “8 tens ÷ 4 = 2 tens. 2 tens is 20.”", tools=[PW(84, [80, 4])]),
        N("In this problem we share dates.", "Share equally means divide: 36 ÷ 3. 30 ÷ 3 = 10, 6 ÷ 3 = 2, so 12 each.",
          ["Write 36 ÷ 3.", "30 ÷ 3 = 10.", "6 ÷ 3 = 2.", "10 + 2 = 12."], "Point to “share equally”. Frame: “Each friend gets ___ dates.”",
          "Act it out: 3 students share 36 counters.", "Writing 33 (subtracted). Response: “Share means divide.”", tools=[SH(36, 3)]),
    ],
    "wedo": [
        N("In this problem we draw on a chart.", "4 tens: 1 ten in each of 4 rows. 8 ones: 2 in each row. Each row is 12.",
          ["Draw 1 ten in each row.", "Draw 2 ones in each row.", "1 row: 12."], "Frame: “48 divided by 4 is equal to 12.”",
          "Use real counters first, then draw.", "Drawing 4 ones in each row. Response: “8 ones into 4 rows: 2 each.”", tools=[PVC(48)]),
        N("In this problem we divide each part.", "66 is 60 and 6. 60 ÷ 2 = 30, 6 ÷ 2 = 3. 30 + 3 = 33.", ["60 ÷ 2 = 30.", "6 ÷ 2 = 3.", "30 + 3 = 33."],
          "Frame: “66 divided by 2 is equal to 33.”", "Halve: 6 tens in 2 groups is 3 tens.", "Writing 3 for 60 ÷ 2. Response: “6 tens ÷ 2 = 3 tens.”",
          tools=[PW(66, [60, 6])]),
        N("In this problem we test Tiny's answer.", "44 is 4 tens and 4 ones. In 4 rows each row gets 1 ten and 1 one: 11. Tiny counted 2 counters, not their value.",
          ["Partition: 40 and 4.", "40 ÷ 4 = 10. 4 ÷ 4 = 1.", "11. Circle False."], "Frame: “Tiny is wrong because ___.”",
          "Share 44 on the chart.", "Circling True. Response: “Is each row worth 22?”", tools=[PVC(44)]),
        N("In this problem we choose a helpful fact.", "60 ÷ 3 is 6 tens ÷ 3. The fact 6 ÷ 3 = 2 gives 2 tens = 20.",
          ["Look for ÷ 3.", "6 ÷ 3 = 2.", "Circle b)."], "Frame: “6 ÷ 3 = 2, so 60 ÷ 3 = 20.”", "Read each choice aloud. Point to the ÷ sign.",
          "Circling c). Response: “We divide. Find the ÷ fact.”"),
    ],
    "youdo": [
        N("In this problem we read a chart.", "Each row has 3 tens and 4 ones: 34.", ["Count the tens in 1 row: 30.", "Count the ones: 4.", "34."],
          "Frame: “1 row is ___.”", "Cover 1 row with a strip.", "Writing 68. Response: “That is all the rows. Count 1 row.”",
          tell="“Count 1 row only.”", tools=[PVC(68)]),
        N("In this problem we divide each part.", "69 is 60 and 9. 60 ÷ 3 = 20, 9 ÷ 3 = 3. 23.", ["60 ÷ 3 = 20.", "9 ÷ 3 = 3.", "20 + 3 = 23."],
          "Frame: “69 divided by 3 is equal to ___.”", "Multiplication chart: the 3 column.", "Writing 20 only. Response: “Add the ones answer.”",
          tell="“Tens first, then ones, then add.”", tools=[PW(69, [60, 9])]),
        N("In this problem we partition, then divide.", "86 is 80 and 6. 80 ÷ 2 = 40, 6 ÷ 2 = 3. 43.",
          ["Write 80 and 6 in the parts.", "80 ÷ 2 = 40.", "6 ÷ 2 = 3.", "40 + 3 = 43."], "Frame: “86 is ___ and ___.”",
          "Base 10: 8 rods and 6 cubes.", "Writing 8 and 6. Response: “8 tens is 80.”", tell="“The tens part ends in 0.”", tools=[PW(86, [80, 6])]),
        N("In this problem we divide on the grid.", "96 is 90 and 6. 90 ÷ 3 = 30, 6 ÷ 3 = 2. 32.", ["Partition: 90 and 6.", "90 ÷ 3 = 30.", "6 ÷ 3 = 2.", "32."],
          "Frame: “96 divided by 3 is equal to ___.”", "Draw a part-whole model on the grid.", "Writing 3 for 90 ÷ 3. Response: “9 tens ÷ 3 = 3 tens.”",
          tell="“Draw a part-whole model first.”", tools=[PW(96, [90, 6])]),
        N("In this problem we circle all the answers that are 11.", "22 ÷ 2, 55 ÷ 5 and 88 ÷ 8 are each 1 ten and 1 one. 64 ÷ 4 = 16.",
          ["Divide each one.", "Tens first, then ones.", "Circle every 11."], "Frame: “___ ÷ ___ = 11.”", "Do each on a part-whole mat.",
          "Circling only 1. Response: “There may be more than 1.”", tell="“Check every choice.”"),
        N("In this problem we share pencils.", "Share equally: 48 ÷ 4. 40 ÷ 4 = 10, 8 ÷ 4 = 2. 12 each.", ["Write 48 ÷ 4.", "40 ÷ 4 = 10.", "8 ÷ 4 = 2.", "12."],
          "Point to “share equally”. Frame: “Each teacher gets ___ pencils.”", "Act it out with 4 cups.", "Writing 44. Response: “Share means divide.”",
          tell="“Share equally means divide.”", tools=[SH(48, 4)]),
        N("In this problem we find the hidden number of children.", "Omar and his 2 friends are 3 children. 63 ÷ 3: 20 + 1 = 21.",
          ["Count the children: Omar + 2 = 3.", "63 ÷ 3.", "60 ÷ 3 = 20, 3 ÷ 3 = 1.", "21."], "Frame: “There are ___ children.”",
          "Draw 3 stick people.", "Dividing by 2. Response: “Count Omar too.”", tell="“Count Omar too.”", tools=[SH(63, 3)],
          reveals="Finds the hidden divisor (test format)."),
        N("In this problem we compare 2 divisions.", "88 ÷ 4 = 22 and 66 ÷ 3 = 22, so they are equal.", ["Find 88 ÷ 4 = 22.", "Find 66 ÷ 3 = 22.", "Write =."],
          "Frame: “___ is equal to ___.”", "Work each one on the grid first.", "Writing > because 88 is bigger. Response: “Work out both.”",
          tell="“Work out both sides first.”", reveals="Uses division to compare."),
    ],
    "exit": [
        N("In this problem we divide each part.", "60 ÷ 2 = 30, 4 ÷ 2 = 2. 32.", ["60 ÷ 2 = 30.", "4 ÷ 2 = 2.", "32."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 30 only. Note it.", reveals="Partition, divide each part, add."),
        N("In this problem we choose the first step.", "We share the tens first, then the ones.", ["Read both choices.", "Circle the tens."],
          "Read the choices aloud.", "Read aloud.", "Circling the ones. Note it.", reveals="Knows the order: tens first."),
    ],
})
