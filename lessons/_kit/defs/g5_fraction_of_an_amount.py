"""G5 · Fraction of an amount (G5 W18).
Sources: WRM Year 6 Autumn Block 4 (Fractions B) Step 6 teaching slides, worksheet, TA pre-teach, answers, true or
false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb39.py): bar models split into
the denominator's equal parts, the whole above, the value of each part written in, the parts we need shaded. Route
(Guide D): divide by the denominator to find one part, then multiply by the numerator. Money is in riyals (QR).
Multi-step problems (fraction of the remainder) get grid paper (work=True)."""
from defs._yb39 import (BOX, SFB, big, fr, vis, fbar, choices, mc, tf_rows, done, guide, C, Wb, BAR_T, FB_T, MC_T, COL_T)

FD = lambda d: f'<span class="sfrac fbox"><span class="fn">{BOX}</span><span class="fd">{d}</span></span>'

L = dict(
    id="G5_Fraction_of_an_amount", warm_h=30, check_h=48,
    tools=["barmodel", "fractionbar", "multchart", "column"],
    grade="Grade 5",
    title="Fraction of an amount",
    ican="I can find a fraction of an amount: divide by the denominator, then multiply by the numerator.",
    ccss="5.NF.B.4",
    wrm="WRM Year 6 · Autumn Block 4 · Step 6",
    student_intro="In this lesson we will find fractions of amounts, like 5/6 of 30. We find one part, then the parts we need.",
    warm4=[
        C("56 ÷ 8 =", "7", "Divide", "fluency"),
        C("4.2 × 10 =", "42", "Decimals", "last month"),
        Wb(f'Write 11/4 as a mixed number.{big(f"11/4 = {BOX} {SFB}")}', "2 3/4", "Write 11/4 as a mixed number.", "Fractions", "last month"),
        Wb(f'Round 3.468 to 1 decimal place.{big(BOX)}', "3.5", "Round 3.468 to 1 decimal place.", "Rounding", "last term"),
    ],
    prereq=[
        dict(q=f'2,100 ÷ 7 = ? Circle.{choices(["30", "300", "3,000"])}', a="300", slide="2,100 ÷ 7 = ? 30, 300 or 3,000?"),
        dict(q=f'1/3 of 12 = ? Circle.{choices(["3", "4", "36"])}', a="4", slide="1/3 of 12 = ? 3, 4 or 36?"),
        dict(q=f'In 5/6, which number is the denominator? Circle.{choices(["5", "6"])}', a="6", slide="In 5/6, which number is the denominator?"),
    ],
    intro=dict(
        vocab=[("denominator", "the number of equal parts in the whole"), ("numerator", "the number of parts we need"),
               ("equal parts", "parts that are the same size")],
        svg=fbar(6, 30, parts=["5"] * 6, shade=5, w=480),
        rule="Divide by the denominator to find one part. Multiply by the numerator.",
        stem="The whole is divided into ___ equal parts. Each part is worth ___. ___ parts are worth ___.",
    ),
    ido=[
        dict(prompt="Find 1/6 of 30.", svg=fbar(6, 30, parts=["5"] + [""] * 5, shade=1, w=480), work=fr(f"1/6 of 30 = {BOX}"), a="30 ÷ 6 = 5",
             notes="SAY: “The denominator is 6: 6 equal parts.” “30 ÷ 6 = 5. Each part is worth 5.” “1/6 of 30 is 5.”"),
        dict(prompt="Find 5/6 of 30.", svg=fbar(6, 30, parts=["5"] * 6, shade=5, w=480), work=fr(f"5/6 of 30 = {BOX}"), a="5 × 5 = 25",
             notes="SAY: “One part is 5. We need 5 parts.” “5 × 5 = 25.” ASK: “Why divide by 6 but multiply by 5?” (6 parts in the whole; we need 5 of them.)"),
        dict(prompt="Find 3/8 of QR 176.", svg=fbar(8, "QR 176", parts=["22"] * 8, shade=3, w=520), work=fr(f"QR {BOX}"), a="176 ÷ 8 = 22. 22 × 3 = 66. QR 66.",
             notes="SAY: “176 ÷ 8: 160 ÷ 8 = 20, 16 ÷ 8 = 2. 22.” “3 parts: 22 × 3 = 66.” Answer in riyals: QR 66."),
    ],
    wedo=[
        dict(prompt="Find 2/3 of 36.", svg=fbar(3, 36, parts=[None] * 3, w=440), work=fr(f"2/3 of 36 = {BOX}"), a="36 ÷ 3 = 12. 12 × 2 = 24.",
             notes="Partner A divides (36 ÷ 3 = 12) and writes 12 in each part. Partner B multiplies (2 × 12 = 24). Swap."),
        dict(prompt="Find 4/5 of 300.", svg=fbar(5, 300, parts=[None] * 5, w=480), work=fr(f"4/5 of 300 = {BOX}"), a="300 ÷ 5 = 60. 60 × 4 = 240.",
             notes="ASK: “300 ÷ 5?” (60.) “4 parts?” (240.) Check: the 1 part left is 60; 240 + 60 = 300."),
        dict(prompt="Find 7/10 of 490 g.", work=big("7/10 of 490 g ="), calc=True, a="490 ÷ 10 = 49. 49 × 7 = 343 g.",
             notes="SAY: “Divide by 10: 49.” “Multiply by 7: 49 × 7 = 343.” Use the column method for 49 × 7 on the grid."),
        dict(prompt="Dora has QR 120. She spends 1/2 of it. Then she spends 1/4 of what is left. How much does Dora have now?", work=True,
             a="1/2 of 120 = 60, so 60 is left. 1/4 of 60 = 15. 60 − 15 = QR 45.",
             notes="SAY: “Step 1: half of 120 is 60. 60 is left.” “Step 2: draw a NEW bar for 60. 1/4 of 60 = 15.” “60 − 15 = 45.” Do not use 120 in step 2."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 1/4 of 28.", svg=fbar(4, 28, parts=[None] * 4, w=440), work=fr(f"1/4 of 28 = {BOX}"), a="7"),
        dict(stars=1, prompt="Find 3/4 of 28.", svg=fbar(4, 28, parts=["7"] * 4, shade=3, w=440), work=fr(f"3/4 of 28 = {BOX}"), a="21"),
        dict(stars=1, prompt="Find the answer.", work=big("2/5 of 45 ="), calc=True, a="18 (45 ÷ 5 = 9, 9 × 2 = 18)"),
        dict(stars=2, prompt="Find the answer.", work=big("5/8 of 96 ="), calc=True, a="60 (96 ÷ 8 = 12, 12 × 5 = 60)"),
        dict(stars=2, prompt="3/7 of 63 = ? Circle.", work=mc(["27", "9", "21", "147"]), a="a) 27 (63 ÷ 7 = 9, 9 × 3 = 27)"),
        dict(stars=2, prompt="Find the missing numerator.", work=big(f"{FD(12)} of 960 = 560"), a="7 (960 ÷ 12 = 80, 560 ÷ 80 = 7)"),
        dict(stars=3, prompt="A school has 540 students. 4/9 of them are girls. 1/2 of the boys play football. How many boys play football?", work=True,
             a="540 ÷ 9 = 60, 4 × 60 = 240 girls. 540 − 240 = 300 boys. 1/2 of 300 = 150 boys."),
        dict(stars=3, prompt="True or false? Circle.", work=tf_rows("2/3 of 18 = 12", "3/4 of 20 = 16"), a="True. False (3/4 of 20 = 15)."),
    ],
    exit=[
        dict(wide=True, prompt="Find the answer.", work=big("3/5 of 200 ="), calc=True, a="120 (200 ÷ 5 = 40, 40 × 3 = 120)"),
        dict(wide=True, prompt="Find 5/6 of 240 m. Use the bar.", svg=fbar(6, "240 m", parts=[None] * 6, w=480), work=fr(f"{BOX} m"), a="200 m (240 ÷ 6 = 40, 40 × 5)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 4 · Step 6 · Fraction of an amount"
L["guide_url"] = "https://drive.google.com/file/d/1bNquxP_zyPj2eFRvGaM5VGFuXSPFHy4M/view"
L["guide"] = guide(
    one="To find a fraction of an amount, divide by the denominator to find one part, then multiply by the numerator: “The whole is divided into ___ equal parts. Each part is worth ___.”",
    dnm="Divide by the DENOMINATOR (the parts in the whole), multiply by the NUMERATOR (the parts we need). In 2-step problems, the second fraction is of what is LEFT.",
    model="A bar model split into the denominator's equal parts, the whole above, each part labeled, the parts we need shaded.",
    avoid="A rule with no bar. Dividing by the numerator. Stopping at one part. Using the original whole in step 2.",
    rotate="division facts (fluency), × 10 with decimals (last month), mixed numbers (last month), rounding decimals (last term)",
    checks=["2,100 ÷ 7 = 300.", "1/3 of 12 = 4.", "The denominator of 5/6 is 6."],
    gate="if dividing by the denominator is shaky, students cannot find one part: secure the division facts first (TA pre-teach: 1/3 of 12, 1/5 of 10 with an array).",
    vocab=[("denominator", "the parts in the whole"), ("numerator", "the parts we need"), ("equal parts", "parts the same size")],
    words=["“How many equal parts is the whole divided into?”", "“What is one part worth? How do we find it?”",
           "“Now how many of those parts do we need?”", "“Divide by the denominator, multiply by the numerator.”"],
    routine="Read it, draw the bar, divide for one part, multiply for the parts we need, check.",
    route=["1/6 of 30 = 5.", "5/6 of 30: 5 × 5 = 25.", "3/8 of QR 176: 22 × 3 = QR 66."],
    ido_watch=["<b>Divides by the numerator</b> (30 ÷ 5 for 5/6): “Which number is the parts in the whole?”", "<b>Stops at one part:</b> “How many parts do we need?”"],
    talk="Partner A divides and labels the parts, partner B shades and multiplies. Swap.",
    wedo_watch=["<b>Uses 120 in Dora's step 2:</b> “A fraction of what is LEFT: draw a new bar of 60.”", "<b>Division slips:</b> keep the concept moving with a multiplication chart."],
    stuck="Shade one part and count up in that part (5, 10, 15, 20, 25) before writing × 5.",
    indep="Check every student's first ★ problem within 2 minutes. Bar strips, a multiplication chart and grid paper on the tables.",
    skip="Protect: divide by the denominator, multiply by the numerator (★ and ★★). Leave the missing numerator and the ★★★ school problem until the 2 steps are secure.",
    exits=["3/5 of 200 = 120. Shows: divides, then multiplies.", "5/6 of 240 m = 200 m. Shows: uses the bar with a measure."],
    show="Show 5/6 of 30 on a bar. “Why do we divide by 6 but multiply by 5?”",
    stems="“The whole is divided into ___ equal parts.” “Each part is worth ___.” “To find 1/6, I divide by 6.” “If 1/6 is 5, then 5/6 is 25.”",
    support="Bar strips, a multiplication chart, grid paper, play riyal notes.",
)

for p, g in zip(L["prereq"], [
    dict(intro="In this problem we divide a big number.", point="21 hundreds ÷ 7 = 3 hundreds = 300.", ell="Frame: “21 ÷ 7 = 3, so 2,100 ÷ 7 = ___.”",
         tier2="Place value counters: 21 hundreds.", watch="Circling 30. Response: “21 HUNDREDS ÷ 7.”", stuck="Gate: secure division facts first.", tools=[COL_T("÷", "2100", "7")]),
    dict(intro="In this problem we find a unit fraction of 12.", point="12 ÷ 3 = 4 in one part.", ell="Frame: “One part is ___.”",
         tier2="12 counters in 3 groups.", watch="Circling 36. Response: “A third is smaller than the whole.”", tools=[BAR_T(12, 3, 4)]),
    dict(intro="In this problem we find the denominator.", point="The denominator is the bottom number: 6 equal parts.", ell="Point: numerator top, denominator bottom.",
         tier2="Fraction bar of 6 parts.", watch="Circling 5. Response: “The bottom number.”", tools=[FB_T(6, 5)]),
]): p["g"] = g
for p, g in zip(L["ido"], [
    dict(intro="In this problem we find 1/6 of 30.", point="6 equal parts, so 30 ÷ 6 = 5 in each part.",
         steps=["Draw 6 equal parts.", "30 ÷ 6 = 5.", "1/6 of 30 = 5."],
         say="“How many equal parts?”", student="“The whole is divided into 6 equal parts. Each part is worth 5.”",
         ell="Point to the 6, then the parts.", tier2="30 counters into 6 parts.", watch="Writing 180 (× 6). Response: “A sixth is smaller than the whole.”", tools=[BAR_T(30, 6, 5), FB_T(6, 1)]),
    dict(intro="In this problem we find 5/6 of 30.", point="One part is 5 and we need 5 parts: 5 × 5 = 25. The bar shows 5 shaded parts of 5.",
         steps=["One part: 30 ÷ 6 = 5.", "Shade 5 parts.", "5 × 5 = 25."],
         say="“Now how many parts do we need?”", student="“If 1/6 is 5, then 5/6 is 25.”",
         ell="Frame: “5 parts are worth ___.”", tier2="Count up in 5s: 5, 10, 15, 20, 25.", watch="Writing 6 (30 ÷ 5). Response: “Divide by the parts in the whole: 6.”", tools=[BAR_T(30, 6, 5), FB_T(6, 5)]),
    dict(intro="In this problem we find 3/8 of QR 176.", point="Same 2 steps with money: 176 ÷ 8 = 22, 22 × 3 = 66.",
         steps=["176 ÷ 8 = 22 (160 ÷ 8 and 16 ÷ 8).", "Shade 3 parts.", "22 × 3 = 66: QR 66."],
         say="“Partition 176 to divide.”", student="“Each part is worth 22. 3 parts are worth 66.”",
         ell="Pre-teach QR = riyals.", tier2="Column method for 176 ÷ 8.", watch="Writing QR 22. Response: “That is one part. We need 3.”", tools=[BAR_T(176, 8, 22), COL_T("÷", "176", "8")]),
]): p["g"] = g
for p, g in zip(L["wedo"], [
    dict(intro="In this problem we find 2/3 of 36.", point="36 ÷ 3 = 12; 2 parts are 24.",
         steps=["36 ÷ 3 = 12.", "Write 12 in each part.", "2 × 12 = 24."],
         ell="Partners say the stem.", tier2="Multiplication chart.", watch="Writing 18 (36 ÷ 2). Response: “Divide by the denominator: 3.”", tools=[BAR_T(36, 3, 12)]),
    dict(intro="In this problem we find 4/5 of 300.", point="300 ÷ 5 = 60; 4 parts are 240.",
         steps=["300 ÷ 5 = 60.", "4 × 60 = 240.", "Check: 240 + 60 = 300."],
         ell="Frame: “Each part is worth ___.”", tier2="Think 30 ÷ 5 = 6.", watch="Writing 75 (÷ 4). Response: “How many parts in the whole?”", tools=[BAR_T(300, 5, 60)]),
    dict(intro="In this problem we find 7/10 of 490 g on the grid.", point="490 ÷ 10 = 49; 49 × 7 = 343 g.",
         steps=["490 ÷ 10 = 49.", "49 × 7 = 343.", "343 g."],
         ell="Say “grams”.", tier2="Column method for 49 × 7.", watch="Writing 70 (490 ÷ 7). Response: “Divide by 10, the denominator.”", tools=[COL_T("×", "49", "7")]),
    dict(intro="In this problem Dora spends money in 2 steps.", point="The second fraction is of what is LEFT: 1/4 of 60, not of 120.",
         steps=["1/2 of 120 = 60. 60 is left.", "New bar: 1/4 of 60 = 15.", "60 − 15 = QR 45."],
         ell="Teach “what is left”.", tier2="Cover step 2 until step 1 is done.", watch="Using 120 in step 2 (QR 30). Response: “1/4 of what is left.”", tools=[BAR_T(120, 2, 60), BAR_T(60, 4, 15)]),
]): p["g"] = g
for p, g in zip(L["youdo"], [
    dict(intro="In this problem we find 1/4 of 28.", point="28 ÷ 4 = 7.",
         steps=["1. 4 equal parts.", "2. 28 ÷ 4 = 7.", "3. Write 7."], tell="“Write the value in each part.”",
         ell="Frame: “Each part is worth ___.”", tier2="28 counters.", watch="Writing 112. Response: “A quarter is smaller than 28.”", tools=[BAR_T(28, 4, 7)]),
    dict(intro="In this problem we find 3/4 of 28.", point="One part is 7; 3 parts are 21.",
         steps=["1. One part: 7.", "2. 3 shaded parts.", "3. 3 × 7 = 21."], tell="“Look at the shaded parts.”",
         ell="Frame: “3 parts are worth ___.”", tier2="Count up in 7s.", watch="Writing 7. Response: “We need 3 parts.”", tools=[BAR_T(28, 4, 7)]),
    dict(intro="In this problem we find 2/5 of 45 on the grid.", point="45 ÷ 5 = 9; 9 × 2 = 18.",
         steps=["1. 45 ÷ 5 = 9.", "2. 9 × 2 = 18."], tell="“Draw a bar if it helps.”",
         ell="Say the 2 steps aloud.", tier2="Draw a 5-part bar.", watch="Writing 22.5 (÷ 2). Response: “Divide by 5.”", tools=[BAR_T(45, 5, 9)]),
    dict(intro="In this problem we find 5/8 of 96 on the grid.", point="96 ÷ 8 = 12; 12 × 5 = 60.",
         steps=["1. 96 ÷ 8 = 12.", "2. 12 × 5 = 60."], tell="“Partition 96 to divide: 80 and 16.”",
         ell="Say the 2 steps aloud.", tier2="Multiplication chart, column 8.", watch="Writing 12. Response: “That is 1 part. We need 5.”", tools=[BAR_T(96, 8, 12)]),
    dict(intro="In this problem we choose the answer.", point="63 ÷ 7 = 9, 9 × 3 = 27. 9 is one part; 21 divides by 3; 147 multiplies first.",
         steps=["1. 63 ÷ 7 = 9.", "2. 9 × 3 = 27.", "3. Circle a)."], tell="“Is your answer less than 63?”",
         ell="Read the choices aloud.", tier2="Draw a 7-part bar.", watch="Circling 21. Response: “Divide by the denominator: 7.”", tools=[BAR_T(63, 7, 9)]),
    dict(intro="In this problem we find a missing numerator.", point="Work backwards: one part = 960 ÷ 12 = 80; 560 ÷ 80 = 7 parts.",
         steps=["1. One part: 960 ÷ 12 = 80.", "2. How many 80s make 560?", "3. 560 ÷ 80 = 7."], tell="“Find one part first.”",
         ell="Frame: “560 is ___ parts of 80.”", tier2="Count in 80s.", watch="Writing 560/960. Response: “The denominator is 12.”", tools=[BAR_T(960, 12, 80)]),
    dict(intro="In this problem we find how many boys play football.", point="3 steps: girls (4/9 of 540 = 240), boys (300), half of the boys (150).",
         steps=["1. 540 ÷ 9 = 60. 4 × 60 = 240 girls.", "2. 540 − 240 = 300 boys.", "3. 1/2 of 300 = 150."], tell="“Find the boys first. Then half of the boys.”",
         ell="Pre-teach “girls”, “boys”, “play football”.", tier2="Draw a 9-part bar, then a new bar for the boys.", watch="Half of 240 or of 540. Response: “Half of the BOYS.”",
         reveals="Carries a remainder into the next step.", tools=[BAR_T(540, 9, 60), BAR_T(300, 2, 150)]),
    dict(intro="In this problem we decide true or false.", point="2/3 of 18 = 12: true. 3/4 of 20 = 15, not 16: false.",
         steps=["1. 18 ÷ 3 = 6, 6 × 2 = 12. True.", "2. 20 ÷ 4 = 5, 5 × 3 = 15.", "3. False."], tell="“Work out the left side first.”",
         ell="Frame: “It is false because ___.”", tier2="Bars.", watch="True for 16. Response: “Check: 20 ÷ 4.”", reveals="Checks a statement.", tools=[BAR_T(20, 4, 5)]),
]): p["g"] = g
for p, g in zip(L["exit"], [
    dict(intro="In this problem we find 3/5 of 200.", point="40 × 3 = 120.", ell="Read the task aloud once.",
         tier2="Grid paper only.", watch="40 or 66. Note it.", reveals="Divides, then multiplies.", tools=[BAR_T(200, 5, 40)]),
    dict(intro="In this problem we find 5/6 of 240 m.", point="240 ÷ 6 = 40; 40 × 5 = 200 m.", ell="Read the task aloud once.",
         tier2="No prompting.", watch="48 (÷ 5) or 40. Note it.", reveals="Uses the bar with a measure.", tools=[BAR_T(240, 6, 40)]),
]): p["g"] = g

done(L, ["division facts", "decimals × 10", "mixed numbers", "rounding decimals"],
     "Read the boxes aloud. Have a multiplication chart, a place value chart and fraction strips.",
     dict(intro="In this lesson we will find fractions of amounts, like 5/6 of 30. We find one part, then the parts we need.",
          point="The denominator tells how many equal parts make the whole, so dividing by it gives one part. The numerator tells how many parts we need, so we multiply.",
          ell="Pre-teach 3 words with the bar: denominator (count all the parts), numerator (count the shaded parts), equal parts.",
          student="“The whole is divided into ___ equal parts. Each part is worth ___.” Choral, partner, alone.",
          tier2="Draw the bar for every problem. Give a multiplication chart so division facts do not block the method.",
          watch="Students who divide by the numerator. Response: “Which number is the parts in the whole? Divide by that.”"))
