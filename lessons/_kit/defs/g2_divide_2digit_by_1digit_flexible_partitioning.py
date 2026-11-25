"""Grade 2 · Divide a 2-digit number by a 1-digit number - flexible partitioning.
Sources: WRM Y3 Spring Block 1 (Multiplication and division B) Step 8 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). When the tens and ones split does not divide
(42 = 40 + 8, and 40 ÷ 3 has some left), partition another way so BOTH parts are multiples of the divisor
(42 = 30 + 12), divide each part, then add. Models: a part-whole model with ÷ on each part, a Tens | Ones chart with
one ten exchanged for 10 ones. No short division, no remainders. Test formats: multiple choice, "circle all that
apply", True / False with "Explain", a word problem with a hidden divisor. Year build yb66."""
from defs._yb66 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, pwd, cq)

PW = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}
SH = lambda t, g: {"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": t // g}
MC = lambda col: {"k": "multchart", "col": col, "upTo": 10}
PVC = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}

WARM4 = [
    calc("8 × 3 =", "24", "Multiplication facts", "fluency"),
    calc("84 ÷ 4 =", "21", "Divide 2-digit by 1-digit", "last week"),
    calc("24 × 3 =", "72", "Multiply 2-digit by 1-digit", "last month"),
    Wm(wq("Write the missing number.") + big("452 − {B} = 400"), "52", "452 − ___ = 400", "Add and subtract", "last term"),
]

L = dict(
    id="G2_Divide_2digit_by_1digit_flexible_partitioning", warm_h=30, check_h=46,
    tools=["partwhole", "multchart", "pvchart", "counters", "barmodel"],
    grade="Grade 2",
    title="Divide a 2-digit number by a 1-digit number - flexible partitioning",
    ican="I can partition a number in a new way to divide it.",
    ccss="3.OA.A.2, 4.NBT.B.6",
    wrm="WRM Year 3 · Spring Block 1 · Step 8",
    prereq=[
        dict(q=wq("Circle all the multiples of 3.") + mc(["12", "18", "20", "30"]), a="12, 18 and 30",
             slide="Circle all the multiples of 3: 12, 18, 20, 30."),
        calc("12 ÷ 3 =", "4", "Divide", "check"),
        calc("63 ÷ 3 =", "21", "Divide", "check"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts: 42 = 30 + 12"), ("multiple", "a number in the times table: 30 and 12 are multiples of 3"),
               ("divide", "share into equal groups")],
        svg=pwd(42, [30, 12], 3, res=(10, 4), ans=14),
        rule="42 = 40 + 2 does not work for ÷ 3. Partition 42 into 30 and 12. Both are multiples of 3. 10 + 4 = 14.",
        stem="___ can be partitioned into ___ and ___, as these are both multiples of ___.",
    ),
    ido=[
        dict(prompt="Find 42 ÷ 3. 40 ÷ 3 does not work. Partition 42 into 30 and 12.", svg=pwd(42, [30, 12], 3), a="10 + 4 = 14",
             notes="4 tens do not share into 3 equal groups. Exchange 1 ten for 10 ones: 30 and 12. 30 ÷ 3 = 10, 12 ÷ 3 = 4. 14."),
        dict(prompt="Find 51 ÷ 3. Partition 51 into 30 and 21.", svg=pwd(51, [30, 21], 3), a="10 + 7 = 17",
             notes="30 and 21 are both in the 3 times table. 30 ÷ 3 = 10, 21 ÷ 3 = 7. 17."),
        dict(prompt="Find 96 ÷ 4. Partition 96 into 80 and 16.", svg=pwd(96, [80, 16], 4), a="20 + 4 = 24",
             notes="9 tens do not share into 4 groups. 80 and 16 are multiples of 4. 80 ÷ 4 = 20, 16 ÷ 4 = 4. 24."),
    ],
    wedo=[
        dict(prompt="Find 48 ÷ 3. Partition 48 into 30 and 18.", svg=pwd(48, [30, 18], 3), a="10 + 6 = 16"),
        dict(prompt="Find 72 ÷ 4. Complete the parts.", svg=pwd(72, [40, None], 4), a="32; 10 + 8 = 18"),
        dict(prompt="Which partition helps you find 54 ÷ 3? Circle it.", work=mc(["50 and 4", "30 and 24", "40 and 14"]),
             a="b) 30 and 24 (both multiples of 3: 10 + 8 = 18)"),
        dict(prompt="Tiny says: “54 ÷ 3 = 17. I did 50 ÷ 3 and 4 ÷ 3.” Circle True or False. Explain.",
             work=TF + fr("54 ÷ 3 = {B}"), a="False. 50 and 4 are not multiples of 3. 30 and 24: 10 + 8 = 18."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 45 ÷ 3. Partition 45 into 30 and 15.", svg=pwd(45, [30, 15], 3), a="10 + 5 = 15"),
        dict(stars=1, prompt="Find 56 ÷ 4. Partition 56 into 40 and 16.", svg=pwd(56, [40, 16], 4), a="10 + 4 = 14"),
        dict(stars=1, prompt="Find 38 ÷ 2. Complete the parts.", svg=pwd(38, [20, None], 2), a="18; 10 + 9 = 19"),
        dict(stars=2, prompt="Circle all the ways to partition 64 for ÷ 4.", work=mc(["60 and 4", "40 and 24", "32 and 32", "50 and 14"]),
             a="b) 40 and 24 and c) 32 and 32 (64 ÷ 4 = 16)"),
        cq("", "57 ÷ 3 =", "19 (30 ÷ 3 = 10, 27 ÷ 3 = 9)", stars=2),
        dict(stars=2, prompt="5 boxes hold 75 crayons. Each box holds the same. How many crayons are in each box?",
             work=fr("{B} crayons"), a="15 (50 ÷ 5 = 10, 25 ÷ 5 = 5)", multistep=True),
        dict(stars=3, prompt="Huda and her 3 friends share 92 beads equally. How many beads does each girl get?",
             work=fr("{B} beads"), a="23 (4 girls: 80 ÷ 4 = 20, 12 ÷ 4 = 3)", multistep=True),
        dict(stars=3, prompt="Jack partitions 48 into 40 and 8 to divide by 3. Explain a better way.",
             work=fr("Partition 48 into {B} and {B}.") + fr("48 ÷ 3 = {B}"), a="30 and 18 (both multiples of 3); 10 + 6 = 16"),
    ],
    exit=[
        dict(wide=True, prompt="Find 42 ÷ 3. Partition 42 into 2 multiples of 3.", svg=pwd(42, [None, None], 3), a="30 and 12; 10 + 4 = 14"),
        dict(wide=True, prompt="Why partition 48 into 30 and 18 to divide by 3? Circle it.",
             work=mc(["30 and 18 are multiples of 3", "30 and 18 are even", "48 is big"]), a="a) both are multiples of 3"),
    ],
)
L["student_intro"] = "In this lesson we will partition a number in a new way. Each part divides with none left."
finish_warm(L, WARM4, "Give a multiplication chart for boxes 1 and 2, base 10 for box 3 and a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 1 · Step 8 · Divide a 2-digit number by a 1-digit number - flexible partitioning"
L["guide_url"] = "https://drive.google.com/file/d/1HYXlsk8qb5urBO4-CXbCr_oGdLQUkw1s/view"
L["guide"] = guide(
    one="When tens and ones do not divide, we partition so both parts are multiples of the number we divide by: “___ can be partitioned into ___ and ___, as these are both multiples of ___.”",
    dnm="each part must be a multiple of the divisor (42 ÷ 3: 30 and 12, not 40 and 2). Then divide each part and add.",
    model="A part-whole model with ÷ on each part. Show why on a Tens | Ones chart: 1 ten is exchanged for 10 ones.",
    avoid="Short division; remainders; insisting on the tens and ones split every time.",
    strands=["multiplication facts (fluency)", "divide 2-digit by 1-digit (last week)", "multiply 2-digit by 1-digit (last month)",
             "add and subtract (last term)"],
    checks=["12, 18 and 30 are multiples of 3.", "12 ÷ 3 = 4.", "63 ÷ 3 = 21."],
    gate="if students cannot list multiples of 3 and 4, stop. Count in 3s on a number line and ring the multiples first.",
    vocab=[("partition", "split a number into parts: 42 = 30 + 12"), ("multiple", "a number in the times table: 30 and 12 are multiples of 3"),
           ("divide", "share into equal groups")],
    words=["“Try tens and ones. Does each part divide?”", "“Partition so each part is a multiple of ___.”",
           "“Divide each part. Then add.”", "“Is there another way? How do you know it works?”"],
    routine="Try tens and ones, test each part, partition again into multiples, divide each part, add.",
    route=["Try the usual split: “42 is 40 and 2.”", "Test it: “Does 40 divide by 3? No, 1 ten is left.”",
           "Exchange that ten for 10 ones: “42 is 30 and 12.”", "Check: both are multiples of 3.", "Divide each: 10 and 4. Add: 14.",
           "Say the stem. Then show that more than 1 split can work (96 = 80 + 16)."],
    ido_watch=["<b>Keeps 40 and 2:</b> “Does 40 share into 3 equal groups? Find a part in the 3 times table.”",
               "<b>Forgets to add:</b> “Put the 2 answers together.”"],
    talk="Partner A says the partition and why it works. Partner B divides each part and adds.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Is 50 a multiple of 3? Count in 3s: 48, 51.”", "<b>Circles 50 and 4:</b> “Test each part. Does 4 divide by 3?”"],
    stuck="Give a multiplication chart. Read down the column for the divisor and find 2 numbers that add to the whole.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Word problems have a grid to work on.",
    skip="Protect: partition into multiples, divide, add, on one model. Leave the Jack problem (★★★) until the split is secure.",
    exits=["42 = 30 + 12; 10 + 4 = 14.", "Both parts are multiples of 3."],
    show="Show Jack: “48 ÷ 3, I partition 40 and 8.” “Improve Jack's method.”",
    stems="“___ can be partitioned into ___ and ___.” “Both are multiples of ___.” “___ ÷ ___ = ___.”",
    support="Base 10, a part-whole mat, a multiplication chart, a list of multiples.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: partition, multiple and divide.",
                      point="40 ÷ 3 leaves 1 ten. Exchange it for 10 ones: 42 is 30 and 12. Both are in the 3 times table, so both divide with none left.",
                      ell="Point to 30, then 12: “multiple of 3”. Students echo. Count in 3s on fingers to 12.",
                      student="“42 can be partitioned into 30 and 12.” Choral, partner, alone.",
                      tier2="Base 10: 4 rods and 2 cubes. Share into 3 groups. Exchange the last rod for 10 cubes.",
                      watch="Students who split into tens and ones every time. Response: “Does each part divide? Test it.”")

attach(L, {
    "prereq": [
        N("In this problem we find multiples of 3.", "Multiples of 3 are in the 3 times table: 3, 6, 9, 12, 15, 18 ... 30.",
          ["Count in 3s.", "Circle each number you say.", "20 is not there."], "Frame: “___ is a multiple of 3.”", "Multiplication chart: the 3 column.",
          "Circling 20. Response: “Count in 3s: 18, 21. Is 20 there?”", tools=[MC(3)]),
        N("In this problem we divide.", "12 shared into 3 groups: 4 in each.", ["Share 12 counters into 3 groups.", "4 each."], "Frame: “12 ÷ 3 = 4.”",
          "12 counters and 3 circles.", "Writing 9. Response: “How many in each group?”", tools=[MC(3)]),
        N("In this problem we divide tens and ones.", "60 ÷ 3 = 20, 3 ÷ 3 = 1. 21.", ["Partition: 60 and 3.", "20 + 1 = 21."],
          "Frame: “63 divided by 3 is equal to 21.”", "Part-whole mat.", "Writing 20. Response: “Divide the ones too.”", tools=[PW(63, [60, 3])]),
    ],
    "ido": [
        N("In this problem we partition in a new way.", "4 tens do not share into 3 equal groups: 1 ten is left. Exchange it for 10 ones: 30 and 12. Both divide by 3.",
          ["Try 40 and 2. 40 ÷ 3 does not work.", "Use 30 and 12.", "30 ÷ 3 = 10, 12 ÷ 3 = 4.", "10 + 4 = 14."],
          "Frame: “42 can be partitioned into 30 and 12.”", "Base 10: share 4 rods into 3 groups, exchange the last rod.",
          "Writing 13 (40 ÷ 3 as 13). Response: “Does 40 share equally? Test it with rods.”", say="“Does each part divide by 3?”",
          tools=[PVC(42), PW(42, [30, 12])]),
        N("In this problem we partition into multiples of 3.", "51 = 30 + 21. 30 ÷ 3 = 10, 21 ÷ 3 = 7. 17.", ["30 ÷ 3 = 10.", "21 ÷ 3 = 7.", "10 + 7 = 17."],
          "Frame: “51 divided by 3 is equal to 17.”", "Multiplication chart: find 21 in the 3 column.", "Writing 17 for 21 ÷ 3. Response: “How many 3s make 21?”",
          tools=[PW(51, [30, 21])]),
        N("In this problem we partition into multiples of 4.", "9 tens do not share into 4 groups. 80 and 16 are multiples of 4: 20 + 4 = 24.",
          ["80 ÷ 4 = 20.", "16 ÷ 4 = 4.", "20 + 4 = 24."], "Frame: “96 can be partitioned into 80 and 16.”", "Count in 4s to 16.",
          "Writing 2 for 80 ÷ 4. Response: “8 tens ÷ 4 = 2 tens = 20.”", tools=[PW(96, [80, 16])]),
    ],
    "wedo": [
        N("In this problem we divide each part.", "30 and 18 are multiples of 3. 10 + 6 = 16.", ["30 ÷ 3 = 10.", "18 ÷ 3 = 6.", "16."],
          "Frame: “48 divided by 3 is equal to 16.”", "Multiplication chart: 18 in the 3 column.", "Writing 6 only. Response: “Add the tens answer.”",
          tools=[PW(48, [30, 18])]),
        N("In this problem we find the missing part.", "72 − 40 = 32. 40 ÷ 4 = 10, 32 ÷ 4 = 8. 18.", ["Missing part: 72 − 40 = 32.", "40 ÷ 4 = 10, 32 ÷ 4 = 8.", "18."],
          "Frame: “72 is 40 and ___.”", "Count on from 40 to 72 on a number line.", "Writing 2 (tens and ones). Response: “40 and what make 72?”",
          tools=[PW(72, [40, 32])]),
        N("In this problem we choose a partition.", "Both parts must be multiples of 3. 30 and 24 are; 50 and 4 are not; 40 and 14 are not.",
          ["Test each part.", "30 and 24 both divide by 3.", "Circle b)."], "Frame: “___ and ___ are both multiples of 3.”",
          "Multiplication chart: is the number in the 3 column?", "Circling a). Response: “Does 4 divide by 3?”", tools=[MC(3)]),
        N("In this problem we test Tiny's way.", "50 and 4 are not multiples of 3, so they do not divide. 30 and 24 do: 10 + 8 = 18.",
          ["Is 50 a multiple of 3? No.", "Use 30 and 24.", "18. Circle False."], "Frame: “Tiny is wrong because ___.”", "Count in 3s to 54.",
          "Circling True. Response: “Does 4 share into 3 groups?”", tools=[PW(54, [30, 24])]),
    ],
    "youdo": [
        N("In this problem we divide each part.", "30 ÷ 3 = 10, 15 ÷ 3 = 5. 15.", ["30 ÷ 3 = 10.", "15 ÷ 3 = 5.", "10 + 5 = 15."],
          "Frame: “45 divided by 3 is equal to ___.”", "Multiplication chart: the 3 column.", "Writing 5. Response: “Add the 2 answers.”",
          tell="“Divide each part. Then add.”", tools=[PW(45, [30, 15])]),
        N("In this problem we divide each part.", "40 ÷ 4 = 10, 16 ÷ 4 = 4. 14.", ["40 ÷ 4 = 10.", "16 ÷ 4 = 4.", "14."],
          "Frame: “56 divided by 4 is equal to ___.”", "Count in 4s to 16.", "Writing 4. Response: “What about the 40?”",
          tell="“2 answers, then add.”", tools=[PW(56, [40, 16])]),
        N("In this problem we find the missing part.", "38 − 20 = 18. 20 ÷ 2 = 10, 18 ÷ 2 = 9. 19.", ["38 − 20 = 18.", "10 + 9 = 19."],
          "Frame: “38 is 20 and ___.”", "Base 10: 3 rods, 8 cubes. Exchange 1 rod.", "Writing 8. Response: “20 and 8 is only 28.”",
          tell="“The 2 parts add to 38.”", tools=[PW(38, [20, 18])]),
        N("In this problem we circle all the good partitions.", "40 and 24, and 32 and 32, are multiples of 4. 60 and 4: 60 ÷ 4 does not share into tens. 50 and 14 are not multiples of 4.",
          ["Test each part: in the 4 times table?", "Circle every pair that works."], "Frame: “___ and ___ are multiples of 4.”",
          "Multiplication chart: the 4 column.", "Circling only 1. Response: “More than 1 split can work.”", tell="“More than 1 answer.”", tools=[MC(4)]),
        N("In this problem we divide on the grid.", "57 = 30 + 27. 10 + 9 = 19.", ["Partition: 30 and 27.", "30 ÷ 3 = 10.", "27 ÷ 3 = 9.", "19."],
          "Frame: “57 can be partitioned into ___ and ___.”", "Draw a part-whole model on the grid.", "Using 50 and 7. Response: “Is 7 a multiple of 3?”",
          tell="“Find 2 multiples of 3.”", tools=[PW(57, [30, 27])]),
        N("In this problem we share crayons.", "Each box holds the same: 75 ÷ 5. 50 ÷ 5 = 10, 25 ÷ 5 = 5. 15.", ["Write 75 ÷ 5.", "50 and 25.", "10 + 5 = 15."],
          "Point to “the same”. Frame: “Each box holds ___ crayons.”", "Draw 5 boxes.", "Writing 70. Response: “Share means divide.”",
          tell="“The same in each means divide.”", tools=[SH(75, 5)]),
        N("In this problem we find the hidden number of girls.", "Huda and her 3 friends are 4 girls. 92 ÷ 4: 80 and 12. 20 + 3 = 23.",
          ["Count: Huda + 3 = 4.", "92 = 80 + 12.", "20 + 3 = 23."], "Frame: “There are ___ girls.”", "Draw 4 stick people.",
          "Dividing by 3. Response: “Count Huda too.”", tell="“Count Huda too.”", tools=[SH(92, 4)], reveals="Finds the hidden divisor (test format)."),
        N("In this problem we improve Jack's method.", "40 and 8 are not multiples of 3. 30 and 18 are: 10 + 6 = 16.", ["Test 40 and 8: no.", "Use 30 and 18.", "16."],
          "Frame: “A better way is ___ and ___ because ___.”", "Count in 3s to 18.", "Writing 40 and 8. Response: “Does 8 divide by 3?”",
          tell="“Both parts must be in the 3 times table.”", reveals="Explains the flexible partition."),
    ],
    "exit": [
        N("In this problem we partition and divide.", "30 and 12 are multiples of 3. 10 + 4 = 14.", ["Choose 30 and 12.", "10 + 4 = 14."], "Read the question aloud.",
          "Read aloud; no prompting.", "Using 40 and 2. Note it.", reveals="Chooses a multiple split and adds."),
        N("In this problem we explain the partition.", "30 and 18 are both multiples of 3, so both divide with none left.", ["Read the choices.", "Circle a)."],
          "Read the choices aloud.", "Read aloud.", "Circling b). Note it.", reveals="Justifies the flexible split."),
    ],
})
