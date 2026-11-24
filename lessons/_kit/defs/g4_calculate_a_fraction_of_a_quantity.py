"""G4 · Calculate a fraction of a quantity.
Sources: WRM Y5 Spring Block 2 (Fractions B) Step 4 teaching slides, worksheet and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn (defs/_yb34.py): a bar for the whole amount split into equal parts (the
denominator), filled with counters, the parts we need shaded (the numerator). Divide by the denominator to find one
part, multiply by the numerator. Stays concrete and pictorial (bars, counters, place value counters for big numbers).
Money in Qatari riyals (QR). Every fraction is stacked.
Built by year batch yb34 in the new design (warm4, intros, tools, calc cells, test formats, work areas)."""
from defs._yb34 import (lines, yes_no, Wm, wcalc, big, fr, frs, ffr, choices, mc, tf_rows, share_bar,
                        note, attach, guide, gd, finish_warm, CNT, FBAR, GRID)

EG = lambda total, groups: {"k": "barmodel", "mode": "share", "total": total, "groups": groups}
PVC = lambda d: {"k": "pvchart", "digits": d, "cols": ["T", "O"]}

L = dict(
    id="G4_Calculate_a_fraction_of_a_quantity", warm_h=30, check_h=46,
    tools=["barmodel", "counters", "pvchart", "fractionbar"],
    grade="Grade 4",
    title="Calculate a fraction of a quantity",
    ican="I can find a fraction of an amount. I divide by the denominator and multiply by the numerator.",
    ccss="4.NF.B.4",
    wrm="WRM Year 5 · Spring Block 2 · Step 4",
    prereq=[
        dict(q=fr("20 shared into 5 equal groups: {B} each"), a="4", slide="Share 20 into 5 equal groups. How many in each?"),
        dict(q=f'In 3/5, which number is the denominator? Circle.{choices(["3", "5"])}', a="5", slide="In 3 fifths, which number is the denominator?"),
        dict(q=big("6 × 4 ="), a="24", slide="6 × 4 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("numerator", "the top number: the parts we take"), ("denominator", "the bottom number: how many equal parts"),
               ("unit fraction", "one equal part: 1 over a number")],
        svg=share_bar(20, 5, 2, each=4, counters=True),
        rule="Divide the amount by the denominator: that is one part. Multiply by the numerator: that is the parts we need.",
        stem="Divide by the bottom, multiply by the top. ___ of ___ is ___.",
    ),
    ido=[
        dict(prompt="Find 1/3 of 15.", svg=share_bar(15, 3, 1, each=5, counters=True), work=fr("1/3 of 15 = {B}"), a="5",
             notes="SAY: “The denominator is 3: cut the bar into 3 equal parts. Share 15 counters: 5 in each part. 1 part is 5.”"),
        dict(prompt="Find 2/5 of 20.", svg=share_bar(20, 5, 2, each=4, counters=True), work=frs("1/5 of 20 = {B}", "2/5 of 20 = {B}"), a="4. 8.",
             notes="THINK ALOUD: “20 ÷ 5 = 4: one fifth is 4. I need 2 fifths: 2 × 4 = 8.” “Divide by the bottom, multiply by the top.”"),
        dict(prompt="Find 1/4 of 84. Share the tens, then the ones.", svg=share_bar(84, 4, 1, each="?"), work=frs("84 ÷ 4 = {B}", "1/4 of 84 = {B}"), a="21. 21.",
             notes="DO: Place value counters: 8 tens into 4 groups is 2 tens each; 4 ones into 4 groups is 1 each. 21."),
    ],
    wedo=[
        dict(prompt="Find 2/3 of 12.", svg=share_bar(12, 3, 2, each=4, counters=True), work=fr("2/3 of 12 = {B}"), a="8",
             notes="Partners: A shares 12 into 3 parts (4 each). B takes 2 parts: 8."),
        dict(prompt="Find 3/4 of 28.", svg=share_bar(28, 4, 3), work=frs("1/4 of 28 = {B}", "3/4 of 28 = {B}"), a="7. 21.",
             notes="ASK: “What is the denominator? Divide by it.” 28 ÷ 4 = 7. “The numerator is 3.” 3 × 7 = 21."),
        dict(prompt="Ron says 4/8 of 20 is 5. Is Ron right? Explain.", work=yes_no() + fr("4/8 of 20 = {B}") + lines(1),
             a="No. 4/8 is the same as 1/2. Half of 20 is 10.",
             notes="ASK: “What is 4 eighths the same as?” 1 half. “Half of 20 is 10, not 5.” Ron divided by the numerator."),
        dict(prompt="Circle True or False for each one.", work=tf_rows("3/5 of 10 = 2", "1/6 of 30 = 5"), a="False (10 ÷ 5 = 2, × 3 = 6). True.",
             notes="Row 1: 2 is only 1 fifth. 3 fifths is 6. Row 2: 30 ÷ 6 = 5: true."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 1/3 of 18.", svg=share_bar(18, 3, 1), work=fr("1/3 of 18 = {B}"), a="6"),
        dict(stars=1, prompt="Find 3/4 of 24.", svg=share_bar(24, 4, 3), work=frs("1/4 of 24 = {B}", "3/4 of 24 = {B}"), a="6. 18."),
        dict(stars=1, prompt="Find the unit fraction.", work=fr("1/5 of 35 = {B}"), a="7"),
        dict(stars=2, prompt="A class has 32 students. 3/8 of them walk to school. How many students walk?", work=True,
             a="32 ÷ 8 = 4. 4 × 3 = 12 students."),
        dict(stars=2, prompt="What is 2/7 of 21? Circle it.", work=mc(["3", "6", "7", "14"]), a="b) 6 (21 ÷ 7 = 3, 3 × 2 = 6)"),
        dict(stars=2, prompt="Find 5/6 of 42.", work=frs("1/6 of 42 = {B}", "5/6 of 42 = {B}"), a="7. 35."),
        dict(stars=3, prompt="Noor has QR 60. She spends 2/3 of it. How much money does she have left?", work=True,
             a="60 ÷ 3 = 20. Spent 2 × 20 = QR 40. Left: QR 20."),
        dict(stars=3, prompt="Which is more: 3/4 of 20 or 2/3 of 24? Explain.", work=frs("3/4 of 20 = {B}", "2/3 of 24 = {B}") + lines(1),
             a="15 and 16. 2/3 of 24 is more."),
    ],
    exit=[
        dict(wide=True, prompt="1/5 of 15 = 3. Use this to find 2/5 of 15.", work=fr("2/5 of 15 = {B}"), a="6 (2 parts of 3)"),
        dict(wide=True, prompt="True or false? 3/5 of 15 = 5. Explain.", work=choices(["True", "False"]) + fr("3/5 of 15 = {B}"),
             a="False. 15 ÷ 5 = 3, 3 × 3 = 9. 3/5 is more than half, so it must be more than 7."),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 2 · Step 4 · Calculate a fraction of a quantity"
L["guide_url"] = "https://drive.google.com/file/d/1L_ehjXUI9YtUDGGfVO-CJDen2hVFJC7G/view"
L["guide"] = guide(
    one="To find a fraction of a quantity, divide the whole by the denominator to find one equal part, then multiply by the numerator: “Divide by the bottom, multiply by the top.”",
    dnm="divide by the DENOMINATOR (not the numerator); a non-unit fraction needs the second step (× the numerator).",
    model="A bar for the whole split into equal parts and filled with counters; place value counters for big numbers.",
    avoid="Jumping to the written method before the bar and counters are secure. Dividing by the numerator.",
    strands=[], checks=["20 into 5 groups: 4 each.", "In 3/5 the denominator is 5.", "6 × 4 = 24."],
    gate="if sharing into equal groups is not secure, run the TA pre-teach: 28 counters into 2, then 4 equal groups.",
    vocab=[("numerator", "the parts we take"), ("denominator", "how many equal parts"), ("unit fraction", "one equal part")],
    words=["“Cut the bar into ___ equal parts.”", "“One part is ___.”", "“I know 1 fifth, so 2 fifths is 2 groups.”"],
    routine="Read the fraction → cut the bar into denominator parts → share the amount → one part → × numerator → say the stem.",
    route=["1/3 of 15: 3 equal parts of 5.", "2/5 of 20: 1 fifth is 4, 2 fifths is 8.", "1/4 of 84 with place value counters: 21."],
    ido_watch=["<b>Divides by the numerator (2/5 of 20 = 10):</b> “The bottom tells how many parts.”", "<b>Stops at 1 part (4):</b> “We need 2 parts.”"],
    talk="A cuts the bar and shares. B takes the parts and multiplies. Swap.",
    wedo_watch=["<b>Ron's 5 for 4/8 of 20:</b> “Divide by the bottom: 8. Or 4 eighths is a half.”", "<b>Calls 3/5 of 10 = 2 true:</b> “2 is 1 fifth. How many fifths?”"],
    stuck="Give real counters and a paper bar; share one counter at a time into the parts.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and bar strips on every table. Grid areas: write each step.",
    skip="Protect: divide by the denominator, multiply by the numerator. Leave ★★★ 8 (which is more) for fast finishers.",
    exits=["2/5 of 15 = 6: extends a unit fraction to a non-unit fraction.", "3/5 of 15 = 5 is false (9): divides by the denominator and checks size."],
    show="Show Ron's 4/8 of 20 = 5. “What did Ron do? What is the answer?”",
    stems="“Divide by the bottom, multiply by the top.” “1 part is ___, so ___ parts is ___.” “___ of ___ is ___.”",
    support="Counters, bar strips, place value counters, a times table chart.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: numerator, denominator and unit fraction.",
                      point="The denominator cuts the amount into equal parts; the numerator says how many parts we take. Sharing (÷) finds one part.",
                      ell="Point to the bottom of a fraction card: “how many parts”; the top: “parts we take”. Frame: “___ of ___ is ___.”",
                      student="“Divide by the bottom, multiply by the top.” Choral, partner, alone.",
                      tier2="Share 20 real counters into 5 cups. Lift 2 cups: 8.")
finish_warm(L, [
    wcalc("7 × 8 =", "56", "Multiply", "fluency"),
    Wm(ffr("2/9 × 4 = {F}"), "8/9", "2/9 × 4 = ___", "Fraction × integer", "last week"),
    Wm(ffr("3/8 + 4/8 = {F}"), "7/8", "3/8 + 4/8 = ___", "Add fractions", "last month"),
    wcalc("4,236 + 1,857 =", "6,093", "Add", "last term"),
], "A times table chart for box 1; fraction strips for boxes 2 and 3; base 10 for box 4.")

N = note
attach(L, {
    "prereq": [
        N("In this problem we share 20 into 5 groups.", "20 ÷ 5 = 4 in each group.", "Frame: “20 shared into 5 is 4 each.”", "20 counters into 5 cups.",
          "Writing 5. Response: “How many in EACH group?”", tools=[EG(20, 5)]),
        N("In this problem we find the denominator.", "The denominator is the bottom number: 5 equal parts.", "Point to the bottom: “denominator”.",
          "Fraction strip in fifths.", "Circling 3. Response: “Top or bottom?”", tools=[FBAR(5, 3)]),
        N("In this problem we multiply.", "6 × 4 = 24.", "Frame: “6 times 4 is 24.”", "Times table chart.",
          "Writing 10 (added). Response: “The sign is times.”", stuck="Gate: if equal sharing is not secure, run the TA pre-teach with counters.", tools=[GRID(8, 4)]),
    ],
    "ido": [
        N("In this problem we find a unit fraction of 15.", "Cut the bar into 3 equal parts; share 15: 5 in each part.", "Frame: “15 shared into 3 is 5.”",
          "15 counters into 3 cups.", "Writing 45 (multiplied). Response: “A third is smaller than 15. Share.”",
          steps="1. Denominator 3: 3 equal parts. 2. Share 15: 5 each. 3. 1 part = 5.", student="“1 third of 15 is 5.”", tools=[EG(15, 3), CNT(15, 5)]),
        N("In this problem we find 2 fifths of 20.", "1 fifth is 20 ÷ 5 = 4; 2 fifths is 2 × 4 = 8.", "Frame: “I know 1 fifth, so 2 fifths is 2 groups.”",
          "Counters in 5 cups; lift 2 cups.", "Writing 10 (÷ 2). Response: “Divide by the bottom: 5.”",
          steps="1. Divide by 5: 4. 2. One fifth is 4. 3. × 2: 8. 4. Say the stem.", tools=[EG(20, 5), CNT(20, 5)]),
        N("In this problem we find 1 quarter of a big number.", "Share 8 tens into 4: 2 tens each; 4 ones into 4: 1 each. 21.", "Frame: “8 tens shared into 4 is 2 tens.”",
          "Place value counters on a chart.", "Writing 12. Response: “2 tens and 1 one.”",
          steps="1. Share the tens: 2 tens each. 2. Share the ones: 1 each. 3. 21.", tools=[PVC(84)]),
    ],
    "wedo": [
        N("In this problem we find 2 thirds of 12.", "12 ÷ 3 = 4; 2 × 4 = 8.", "Frame: “1 third is 4, so 2 thirds is 8.”", "Counters in 3 cups.",
          "Writing 6 (÷ 2). Response: “Divide by the bottom.”", tools=[EG(12, 3)]),
        N("In this problem we find 3 quarters of 28.", "28 ÷ 4 = 7; 3 × 7 = 21.", "Frame: “Divide by the bottom, multiply by the top.”", "Bar in 4 parts.",
          "Stopping at 7. Response: “We need 3 parts.”", tools=[EG(28, 4)]),
        N("In this problem we check Ron's answer.", "4 eighths is 1 half: half of 20 is 10, not 5.", "Frame: “Ron is not right because ___.”",
          "Fraction strips: 4 eighths next to 1 half.", "Agreeing with Ron. Response: “Is 5 half of 20?”", tools=[FBAR(8, 4)]),
        N("In this problem we check 2 sentences.", "3 fifths of 10 is 6 (row 1 false); 30 ÷ 6 = 5 (row 2 true).", "Teach: True = right. False = not right.",
          "Bars for each row.", "Calling row 1 true. Response: “2 is only 1 part.”", tools=[EG(10, 5)]),
    ],
    "youdo": [
        N("In this problem we find 1 third of 18.", "18 ÷ 3 = 6.", "Frame: “1 third of 18 is 6.”", "18 counters into 3 groups.",
          "Writing 54. Response: “Share, do not multiply.”", steps="1. Denominator 3. 2. 18 ÷ 3 = 6. 3. 1 part = 6.", tell="“Divide by the bottom.”", tools=[EG(18, 3)]),
        N("In this problem we find 3 quarters of 24.", "24 ÷ 4 = 6; 3 × 6 = 18.", "Frame: “1 quarter is 6, so 3 quarters is 18.”", "Bar in 4 parts with counters.",
          "Writing 6. Response: “We need 3 parts.”", steps="1. 24 ÷ 4 = 6. 2. 3 × 6 = 18.", tell="“Divide by the bottom, multiply by the top.”", tools=[EG(24, 4)]),
        N("In this problem we find 1 fifth of 35.", "35 ÷ 5 = 7.", "Frame: “1 fifth of 35 is 7.”", "Times table chart: 5 × ? = 35.",
          "Writing 5. Response: “How many in each part?”", steps="1. Denominator 5. 2. 35 ÷ 5 = 7.", tell="“Use a times fact.”", tools=[EG(35, 5)]),
        N("In this problem we solve a word problem.", "32 ÷ 8 = 4; 3 × 4 = 12 students.", "Frame: “1 eighth is ___, so 3 eighths is ___.”",
          "Draw a bar in 8 parts on the grid.", "Writing 4. Response: “3 eighths walk: 3 parts.”",
          steps="1. Draw a bar of 32 in 8 parts. 2. 32 ÷ 8 = 4. 3. 3 × 4 = 12. 4. Write students.", tell="“Draw the bar. Divide, then multiply.”", tools=[EG(32, 8)]),
        N("In this problem we choose 2 sevenths of 21.", "21 ÷ 7 = 3; 2 × 3 = 6: b).", "Read the 4 choices aloud.", "Bar in 7 parts.",
          "Circling 3. Response: “That is 1 seventh.”", steps="1. 21 ÷ 7 = 3. 2. × 2 = 6. 3. Circle b.", tell="“Work it out first.”", tools=[EG(21, 7)]),
        N("In this problem we find 5 sixths of 42.", "42 ÷ 6 = 7; 5 × 7 = 35.", "Frame: “1 sixth is 7, so 5 sixths is 35.”", "Times table chart.",
          "Writing 7. Response: “5 parts.”", steps="1. 42 ÷ 6 = 7. 2. 5 × 7 = 35.", tell="“2 steps: divide, then multiply.”", tools=[EG(42, 6)]),
        N("In this problem we find how much money is left.", "60 ÷ 3 = 20; she spends 2 parts (QR 40); 1 part is left: QR 20.", "Frame: “She spends ___. She has ___ left.”",
          "Draw a bar of QR 60 in 3 parts.", "Writing QR 40 (the amount spent). Response: “How much is LEFT?”",
          steps="1. 60 ÷ 3 = 20. 2. Spent: 2 × 20 = 40. 3. Left: 60 − 40 = 20. 4. QR 20.", tell="“Read the question: spent or left?”", tools=[EG(60, 3)]),
        N("In this problem we compare 2 fractions of amounts.", "3/4 of 20 = 15; 2/3 of 24 = 16; 2/3 of 24 is more.", "Frame: “___ is more because ___.”",
          "Bars for both.", "Comparing the fractions only. Response: “Work out both amounts.”",
          steps="1. 20 ÷ 4 × 3 = 15. 2. 24 ÷ 3 × 2 = 16. 3. Compare. 4. Explain.", tell="“Find both answers first.”", reveals="Calculates and compares.", tools=[EG(20, 4), EG(24, 3)]),
    ],
    "exit": [
        N("In this problem we use a unit fraction.", "1 fifth is 3, so 2 fifths is 6.", "Read it aloud.", "Allow counters.",
          "Writing 3 or 30. Note it; reteach × the numerator.", reveals="Extends a unit fraction to a non-unit fraction."),
        N("In this problem we judge a statement.", "15 ÷ 5 = 3; 3 × 3 = 9, so false. 3 fifths is more than half.", "Read it aloud.", "Allow a bar.",
          "Circling True. Note it; reteach dividing by the denominator.", reveals="Divides by the denominator and checks the size."),
    ],
})
