"""G4 · Equivalent fractions and decimals (G4 W18).
Sources: WRM Year 5 Spring Block 3 (Decimals and percentages) Step 4 teaching slides, worksheet, TA pre-teach,
answers, true or false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: hundred squares to
build the fact (1/2 = 50/100), stacked equation rows, and number lines with fractions above and decimals below the
same line (count the intervals, not the marks). Route (Guide D): make an equivalent fraction over 10 or 100, read the
decimal, scale a unit fact for a non-unit fraction (1/5 = 0.2, so 3/5 = 0.6)."""
from defs._yb39 import (BOX, SFB, big, fr, vis, NC, hgrid, fline, xeq, row, choices, mc, tf_rows, done, guide, C, Wb,
                        DG_T, PV_T, NL_T, FB_T)
from defs._yb05 import rect

HG = lambda n, cell=24: NC(hgrid(n, cell=cell))
FD = lambda d: f'<span class="sfrac fbox"><span class="fn">{BOX}</span><span class="fd">{d}</span></span>'   # box over a fixed denominator
D3 = ("O", "t", "h")
L5 = lambda top, bot: fline(5, top=top, bot=bot, big_at=(0, 5))

L = dict(
    id="G4_Equivalent_fractions_and_decimals", warm_h=30, check_h=48,
    tools=["decimalgrid", "numberline", "fractionbar", "pvchart"],
    grade="Grade 4",
    title="Equivalent fractions and decimals",
    ican="I can write halves, quarters and fifths as decimals by making hundredths.",
    ccss="4.NF.C.6",
    wrm="WRM Year 5 · Spring Block 3 · Step 4",
    student_intro="In this lesson we will write fractions like 1/4 and 3/5 as decimals. We make an equivalent fraction over 100 first.",
    warm4=[
        C("8 × 4 =", "32", "Multiply", "fluency"),
        C("3,600 ÷ 10 =", "360", "Divide by 10", "last month"),
        Wb(f'Find the perimeter.{vis(rect("9 cm", "4 cm"))}{big(f"{BOX} cm")}', "26 cm", "A rectangle is 9 cm by 4 cm. Find the perimeter.", "Perimeter", "last term"),
        Wb(f'Circle the fraction equal to 1/2.{choices(["3/8", "4/8", "5/8"])}', "4/8", "Which fraction is equal to 1/2: 3/8, 4/8 or 5/8?", "Fractions", "last month"),
    ],
    prereq=[
        dict(q=f'Write 25/100 as a decimal. Circle.{choices(["0.25", "2.5", "0.025"])}', a="0.25", slide="25/100 as a decimal: 0.25, 2.5 or 0.025?"),
        dict(q=f'Complete.{big(f"1/2 = {FD(100)}")}', a="50/100", slide="1/2 = ___ hundredths"),
        dict(q=f'How many equal intervals?{vis(fline(4, top={0: "0", 4: "1"}))}{big(f"{BOX} intervals")}', a="4", slide="How many equal intervals from 0 to 1?"),
    ],
    intro=dict(
        vocab=[("equivalent", "the same value, a different form"), ("numerator", "the top number"), ("denominator", "the bottom number")],
        svg=row(HG(50), xeq([(1, 2), "=", (50, 100), "=", "0.5"], fs=40), gap=40),
        rule="Make an equivalent fraction with 10 or 100 as the denominator. Multiply the top and the bottom by the same number. Then write the decimal.",
        stem="___ is equivalent to ___ hundredths, which is the decimal ___.",
    ),
    ido=[
        dict(prompt="1/2 of the square is shaded. Write it as hundredths and as a decimal.", svg=HG(50), work=fr(f"1/2 = {FD(100)} = {BOX}"), a="50/100 = 0.5",
             notes="SAY: “Half the square is shaded: 50 squares. 1/2 = 50/100.” Show × 50 on the top and the bottom. “50 hundredths = 5 tenths = 0.5.”"),
        dict(prompt="Write 1/4 as hundredths and as a decimal.", svg=row(HG(25), xeq([(1, 4), "=", (25, 100)], fs=38), gap=30), work=fr(f"1/4 = {BOX}"), a="0.25",
             notes="ASK: “What times 4 makes 100?” (25.) “Do the same to the top: 1 × 25 = 25.” “25/100 = 0.25.”"),
        dict(prompt="1/5 = 0.2. Find 3/5 as a decimal.", svg=row(HG(60), xeq([(1, 5), "=", (20, 100), "=", "0.2"], fs=34), gap=30), work=fr(f"3/5 = {BOX}"), a="0.6",
             notes="SAY: “1/5 is 20 hundredths: 0.2.” “3/5 is 3 of those: 3 × 0.2 = 0.6.” Show 60 squares shaded: 60/100 = 0.6."),
    ],
    wedo=[
        dict(prompt="Write 3/4 as hundredths and as a decimal.", svg=HG(75), work=fr(f"3/4 = {FD(100)} = {BOX}"), a="75/100 = 0.75",
             notes="Partners: “1/4 = 25/100, so 3/4 = 75/100.” Check on the grid: 75 squares. 0.75."),
        dict(prompt="The line from 0 to 1 has 5 equal intervals. Complete the fraction and the decimal.",
             svg=L5({0: "0", 1: None, 5: "1"}, {0: "0", 1: None, 5: "1"}), work="", a="1/5 and 0.2",
             notes="ASK: “Count the intervals, not the marks.” (5.) “Each interval is 1/5.” “1/5 = 20/100 = 0.2.” Ron counted 6 marks: why is that wrong?"),
        dict(prompt="Tiny says, “3/20 = 0.3, because the numerator is 3.” Do you agree?", work=choices(["Agree", "Disagree"]) + fr(f"3/20 = {FD(100)} = {BOX}"),
             a="Disagree. × 5: 3/20 = 15/100 = 0.15.",
             notes="ASK: “What times 20 makes 100?” (5.) “3 × 5 = 15. 15/100 = 0.15.” SAY: “Never read the numerator as the decimal.”"),
        dict(prompt="Match. Use each decimal once.", work=choices(["0.2", "0.25", "0.5"]) + big(f"1/2 = {BOX}") + big(f"1/4 = {BOX}") + big(f"1/5 = {BOX}"), a="1/2 = 0.5, 1/4 = 0.25, 1/5 = 0.2",
             notes="Partners make each one over 100: 50, 25, 20 hundredths. Then match: 0.5, 0.25, 0.2."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", work=big(f"2/5 = {FD(10)} = {BOX}"), a="4/10 = 0.4"),
        dict(stars=1, wide=True, prompt="Complete the number line.", svg=fline(4, top={0: "0", 1: (1, 4), 2: None, 3: (3, 4), 4: "1"}, bot={0: "0", 1: "0.25", 2: None, 3: None, 4: "1"}),
             work="", a="2/4; 0.5 and 0.75"),
        dict(stars=1, prompt="Complete.", work=big(f"4/5 = {FD(100)} = {BOX}"), a="80/100 = 0.8"),
        dict(stars=2, prompt="Complete.", work=big(f"9/20 = {FD(100)} = {BOX}"), a="45/100 = 0.45"),
        dict(stars=2, prompt="Which decimal is equal to 3/4? Circle.", work=mc(["0.34", "0.75", "0.3", "3.4"]), a="b) 0.75"),
        dict(stars=2, prompt="Write 0.5 as a fraction in 2 ways.", work=big(f"0.5 = {FD(10)} = {FD(2)}"), a="5/10 = 1/2"),
        dict(stars=3, prompt="True or false? Circle.", work=tf_rows("1/5 = 0.5", "2.50 = 2.5"), a="False (1/5 = 0.2). True."),
        dict(stars=3, prompt="Kim says, “1/4 = 0.4.” Explain the mistake. Circle.", work=choices(["1/4 = 25/100 = 0.25", "Kim is right"]),
             a="1/4 = 25/100 = 0.25. Kim read the denominator as the decimal."),
    ],
    exit=[
        dict(wide=True, prompt="Write 1/4 and 3/5 as decimals.", work=big(f"1/4 = {BOX}") + big(f"3/5 = {BOX}"), a="0.25 and 0.6"),
        dict(wide=True, prompt="The line has 5 equal intervals. Write the fraction and the decimal for the first mark.",
             svg=L5({0: "0", 1: None, 5: "1"}, {0: "0", 1: None, 5: "1"}), work="", a="1/5 = 0.2"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 4 · Equivalent fractions and decimals"
L["guide_url"] = "https://drive.google.com/file/d/1ONQIHY1l_BhutMU_SmYqOZ3_y3f9ukY2/view"
L["guide"] = guide(
    one="Any fraction can be written as a decimal by making an equivalent fraction with 10 or 100 as the denominator: “___ is equivalent to ___ hundredths, which is the decimal ___.”",
    dnm="Never read the numerator as the decimal (3/20 is not 0.3). Make the denominator 100 first. Count intervals, not marks.",
    model="The hundred square to build the fact (1/2 = 50/100 = 0.5), then a number line with fractions above and decimals below.",
    avoid="Guessing the decimal. Skipping the equivalent fraction step. Counting the marks on a number line.",
    rotate="multiply facts (fluency), divide by 10 (last month), perimeter (last term), equivalent fractions (last month)",
    checks=["25/100 = 0.25.", "1/2 = 50/100.", "0 to 1 with 4 intervals."],
    gate="if making equivalent fractions (× top and bottom) is shaky, do not start converting: reteach 1/2 = 50/100 on the hundred square.",
    vocab=[("equivalent", "same value, different form"), ("numerator", "the top number"), ("denominator", "the bottom number")],
    words=["“What can we multiply the denominator by to make 10 or 100?”", "“Do the same to the numerator. Now read the decimal.”",
           "“1/5 is 0.2. So what is 3/5? Use the fact.”", "“How many intervals are on this line? What is each one worth?”"],
    routine="Read it, make it over 100, say the decimal, place it on the line, check.",
    route=["1/2 = 50/100 = 0.5 on the hundred square.", "1/4 = 25/100 = 0.25 (× 25).", "1/5 = 0.2, so 3/5 = 0.6."],
    ido_watch=["<b>1/2 = 0.2</b> (reads the denominator): “Shade half the square: 50 hundredths.”", "<b>3/5 = 0.35:</b> “3 fifths is 3 lots of 0.2.”"],
    talk="Partner A says the multiplier (× 25, × 20), partner B writes the hundredths and the decimal. Swap.",
    wedo_watch=["<b>Counts marks, not intervals (Ron):</b> “Count the gaps. 5 intervals: fifths.”", "<b>3/20 = 0.3 (Tiny):</b> “Make it over 100 first: 15/100.”"],
    stuck="Give the unit fact (1/5 = 0.2) and ask them to scale it. Forced choice: “1/4 = 0.25 or 0.4?”",
    indep="Check every student's first ★ problem within 2 minutes. Hundred squares and number lines on the tables.",
    skip="Protect: make it over 100, read the decimal, for 1/2, 1/4, 1/5. Leave twentieths and the ★★★ items until unit fractions are secure.",
    exits=["1/4 = 0.25 and 3/5 = 0.6. Shows: converts a unit fraction and scales a non-unit one.", "5 intervals: 1/5 = 0.2. Shows: counts intervals."],
    show="Tiny says: “3/20 = 0.3.” “Do you agree? Prove it with an equivalent fraction over 100.” (15/100 = 0.15.)",
    stems="“1/2 is equivalent to 50/100, which is 0.5.” “I multiply the top and the bottom by the same number.” “1/5 is 0.2, so 3/5 is 0.6.”",
    support="Hundred squares, fraction strips, number lines, a multiplication chart.",
)

for p, g in zip(L["prereq"], [
    dict(intro="In this problem we write hundredths as a decimal.", point="25/100 = 2 tenths 5 hundredths = 0.25.", ell="Frame: “25 hundredths is ___.”",
         tier2="Shade 25 squares.", watch="Circling 2.5. Response: “Is it more than 1?”", stuck="Gate: reteach hundredths on the grid if needed.", tools=[DG_T(25)]),
    dict(intro="In this problem we make an equivalent fraction.", point="× 50 top and bottom: 1/2 = 50/100.", ell="Frame: “1/2 = ___ hundredths.”",
         tier2="Shade half a hundred square.", watch="Writing 2/100. Response: “Half of 100 squares?”", tools=[DG_T(50)]),
    dict(intro="In this problem we count intervals.", point="Intervals are the gaps between marks: 4.", ell="Point to each gap: “1, 2, 3, 4.”",
         tier2="Trace each gap with a finger.", watch="Writing 5 (marks). Response: “Count the gaps, not the lines.”", tools=[NL_T(0, 1, 0.25, den=4)]),
]): p["g"] = g
for p, g in zip(L["ido"], [
    dict(intro="In this problem we write 1/2 as a decimal.", point="Half of 100 squares is 50: 1/2 = 50/100 = 0.5. Same amount, different form.",
         steps=["Shade half: 50 squares.", "× 50 top and bottom: 50/100.", "50 hundredths = 5 tenths = 0.5."],
         say="“What times 2 makes 100?”", student="“1/2 is equivalent to 50/100, which is 0.5.”",
         ell="Point to the shaded half, then the 50.", tier2="Fold a paper square in half.", watch="Writing 0.2. Response: “The 2 is the denominator, not the decimal.”",
         tools=[DG_T(50), FB_T(2, 1)]),
    dict(intro="In this problem we write 1/4 as a decimal.", point="4 × 25 = 100, so 1/4 = 25/100 = 0.25.",
         steps=["What times 4 makes 100? 25.", "1 × 25 = 25: 25/100.", "0.25."],
         say="“Do the same to the top.”", student="“1/4 is equivalent to 25/100, which is 0.25.”",
         ell="Frame: “4 × ___ = 100.”", tier2="Shade 1 quarter of a hundred square: 25.", watch="Writing 0.4. Response: “Make it over 100 first.”", tools=[DG_T(25), FB_T(4, 1)]),
    dict(intro="In this problem we scale 1/5 to find 3/5.", point="1/5 = 0.2, and 3/5 is 3 lots of 1/5: 3 × 0.2 = 0.6.",
         steps=["1/5 = 20/100 = 0.2.", "3/5 is 3 lots of 1/5.", "3 × 0.2 = 0.6."],
         say="“1/5 is 0.2. So what is 3/5?”", student="“1/5 is 0.2, so 3/5 is 0.6.”",
         ell="Frame: “3 lots of 0.2 is ___.”", tier2="Shade 3 blocks of 20 squares.", watch="Writing 0.35. Response: “3 fifths: 3 lots of 0.2.”", tools=[DG_T(60), FB_T(5, 3)]),
]): p["g"] = g
for p, g in zip(L["wedo"], [
    dict(intro="In this problem we write 3/4 as a decimal.", point="1/4 = 25/100, so 3/4 = 75/100 = 0.75.",
         steps=["1/4 = 25/100.", "3/4 = 75/100.", "0.75."],
         ell="Partners say the stem.", tier2="Count 3 blocks of 25 on the grid.", watch="Writing 0.34. Response: “Make it over 100.”", tools=[DG_T(75)]),
    dict(intro="In this problem we read a number line in fifths.", point="5 intervals, so each is 1/5 = 0.2.",
         steps=["Count the intervals: 5.", "Each is 1/5.", "1/5 = 0.2."],
         ell="Frame: “There are ___ intervals, so each one is ___.”", tier2="Trace each interval.", watch="Writing 1/6 (counts marks). Response: “Count the gaps.”",
         tools=[NL_T(0, 1, 0.2, decimals=1)]),
    dict(intro="In this problem we check Tiny.", point="20 × 5 = 100, so 3/20 = 15/100 = 0.15, not 0.3.",
         steps=["What times 20 makes 100? 5.", "3 × 5 = 15: 15/100.", "0.15. Disagree."],
         ell="Frame: “I disagree because ___.”", tier2="Multiplication chart, column 5.", watch="Agreeing. Response: “Is the denominator 10 or 100?”", tools=[DG_T(15)]),
    dict(intro="In this problem we match fractions and decimals.", point="1/2 = 50/100, 1/4 = 25/100, 1/5 = 20/100.",
         steps=["Make each over 100.", "Read each decimal.", "Write 0.5, 0.25, 0.2."],
         ell="Read the cards aloud.", tier2="Shade each on a grid.", watch="Matching 1/5 to 0.5. Response: “1/5 is 20 hundredths.”", tools=[DG_T(50), DG_T(25), DG_T(20)]),
]): p["g"] = g
for p, g in zip(L["youdo"], [
    dict(intro="In this problem we write 2/5 as tenths and a decimal.", point="× 2: 2/5 = 4/10 = 0.4.",
         steps=["1. 5 × 2 = 10.", "2. 2 × 2 = 4: 4/10.", "3. 0.4."], tell="“Same number on the top and the bottom.”",
         ell="Frame: “2/5 = ___ tenths.”", tier2="Fraction strips: fifths and tenths.", watch="Writing 2/10. Response: “Multiply the top too.”", tools=[FB_T(5, 2), FB_T(10, 4)]),
    dict(intro="In this problem we complete a number line in quarters.", point="Quarters above, decimals below: 2/4 = 0.5, 3/4 = 0.75.",
         steps=["1. Count intervals: 4, quarters.", "2. Top: 2/4.", "3. Bottom: 0.5 and 0.75."], tell="“Each interval is 1/4 = 0.25.”",
         ell="Frame: “2/4 is ___.”", tier2="Count on in 0.25s.", watch="Writing 0.50 as 0.2. Response: “Count on 0.25 from 0.25.”", tools=[NL_T(0, 1, 0.25, decimals=2)]),
    dict(intro="In this problem we write 4/5 as a decimal.", point="× 20: 4/5 = 80/100 = 0.8.",
         steps=["1. 5 × 20 = 100.", "2. 4 × 20 = 80.", "3. 0.8."], tell="“Use 1/5 = 0.2 to check: 4 × 0.2.”",
         ell="Frame: “4/5 = ___ hundredths.”", tier2="Shade 4 blocks of 20.", watch="Writing 0.45. Response: “Make it over 100.”", tools=[DG_T(80)]),
    dict(intro="In this problem we write 9/20 as a decimal.", point="× 5: 9/20 = 45/100 = 0.45.",
         steps=["1. 20 × 5 = 100.", "2. 9 × 5 = 45.", "3. 0.45."], tell="“Do not read 9 as the decimal.”",
         ell="Frame: “9/20 = ___ hundredths.”", tier2="Multiplication chart, column 5.", watch="Writing 0.9. Response: “Make the denominator 100 first.”", tools=[DG_T(45)]),
    dict(intro="In this problem we choose the decimal for 3/4.", point="3/4 = 75/100 = 0.75.",
         steps=["1. 1/4 = 0.25.", "2. 3 × 0.25 = 0.75.", "3. Circle b)."], tell="“Watch out: 0.34 just copies the digits.”",
         ell="Read the choices aloud.", tier2="Shade 75 squares.", watch="Circling 0.34. Response: “Make it over 100.”", tools=[DG_T(75)]),
    dict(intro="In this problem we write 0.5 as a fraction 2 ways.", point="0.5 = 5/10, and 5/10 = 1/2.",
         steps=["1. 0.5 is 5 tenths: 5/10.", "2. ÷ 5 top and bottom.", "3. 1/2."], tell="“Equivalent: the same value.”",
         ell="Frame: “0.5 = ___ tenths = ___ halves.”", tier2="Fraction strips.", watch="Writing 1/5. Response: “Is 0.5 a half or a fifth?”", tools=[FB_T(10, 5), FB_T(2, 1)]),
    dict(intro="In this problem we decide true or false.", point="1/5 = 0.2, not 0.5: false. 2.50 = 2.5: true, the 0 hundredths changes nothing.",
         steps=["1. 1/5 = 20/100 = 0.2. False.", "2. 2.50 = 2 and 50 hundredths = 2 and 5 tenths.", "3. True."], tell="“Make each fraction over 100 first.”",
         ell="Frame: “It is ___ because ___.”", tier2="Grids.", watch="True for 1/5 = 0.5. Response: “Shade 1/5: 20 squares.”", reveals="Rejects reading the denominator.", tools=[DG_T(20), DG_T(50)]),
    dict(intro="In this problem we explain Kim's mistake.", point="1/4 is 25 hundredths. Kim used the denominator as the digit.",
         steps=["1. 1/4 = 25/100.", "2. 25/100 = 0.25.", "3. Circle the reason."], tell="“What did Kim do with the 4?”",
         ell="Frame: “Kim is wrong because ___.”", tier2="Shade 1/4 of a hundred square.", watch="Agreeing with Kim. Response: “Is 0.4 less or more than half?”", reveals="Explains why.", tools=[DG_T(25)]),
]): p["g"] = g
for p, g in zip(L["exit"], [
    dict(intro="In this problem we write 1/4 and 3/5 as decimals.", point="0.25 and 0.6.", ell="Read the task aloud once.",
         tier2="No grid. No prompting.", watch="0.4 or 0.35. Note it.", reveals="Converts a unit fraction and scales a non-unit one.", tools=[DG_T(25), DG_T(60)]),
    dict(intro="In this problem we read the first mark.", point="5 intervals: 1/5 = 0.2.", ell="Read the task aloud once.",
         tier2="No prompting.", watch="1/6 or 0.5. Note who counts marks.", reveals="Counts intervals and links the fraction to the decimal.", tools=[NL_T(0, 1, 0.2, decimals=1)]),
]): p["g"] = g

done(L, ["multiply facts", "divide by 10", "perimeter", "equivalent fractions"],
     "Read the boxes aloud. Have a multiplication chart, a place value chart, a ruler and fraction strips.",
     dict(intro="In this lesson we will write fractions like 1/4 and 3/5 as decimals. We make an equivalent fraction over 100 first.",
          point="An equivalent fraction names the same amount. When the denominator is 10 or 100, the decimal can be read straight off: 25/100 is 0.25. The hundred square shows the amounts are equal.",
          ell="Pre-teach 3 words: equivalent (two cards, same value), numerator (top), denominator (bottom).",
          student="“___ is equivalent to ___ hundredths, which is the decimal ___.” Choral, partner, alone.",
          tier2="Build each fact on a hundred square before writing it. Give a multiplication chart.",
          watch="Students who read the numerator or denominator as the decimal. Response: “Make it over 100 first.”"))
