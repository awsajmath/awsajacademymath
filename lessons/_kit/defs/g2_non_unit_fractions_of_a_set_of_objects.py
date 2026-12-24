"""G2 · Non-unit fractions of a set of objects (support block, G2 W18).
Sources: WRM Year 3 Summer Block 1 (Fractions B) Step 5 teaching slides, worksheet, TA pre-teach, answers, true or
false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb39.py): bar models cut into the
denominator's equal parts, counters dealt into the parts, the parts we take shaded. Route (Guide D): divide by the
denominator to find one part, then multiply by the numerator. Bar model reasoning only, no written algorithm."""
from defs._yb39 import (BOX, big, fr, vis, fbar, xeq, choices, mc, tf_rows, coins_svg, done, guide, C, Wb,
                        FB_T, BAR_T, CNT_T, MC_T)
from defs._w07_g3 import clock

F = lambda d, whole, k=0, each=None, **kw: fbar(d, whole, counters=each, shade=k, **kw)

L = dict(
    id="G2_Non_unit_fractions_of_a_set_of_objects", warm_h=30, check_h=48,
    tools=["fractionbar", "barmodel", "counters", "multchart"],
    grade="Grade 2",
    title="Non-unit fractions of a set of objects",
    ican="I can find a non-unit fraction of a set: divide to find one part, then take more parts.",
    ccss="3.NF.A.1, 3.OA.A.2",
    wrm="WRM Year 3 · Summer Block 1 · Step 5",
    student_intro="In this lesson we will find fractions like three quarters of 12. We find one part first. Then we take more parts.",
    warm4=[
        C("4 × 5 =", "20", "Multiply", "fluency"),
        Wb(f'Write the time.{vis(clock(7, 30, r=70))}{big(f"{BOX} : {BOX}")}', "7:30", "What time does the clock show?", "Time", "last month"),
        C("45 + 32 =", "77", "Add", "last term"),
        Wb(f'Count the money.{vis(coins_svg([50, 25, 10, 5], grade="Grade 2"))}{big(f"{BOX} dirhams")}', "90 dirhams",
           "Count the money: 50 dh, 25 dh, 10 dh, 5 dh.", "Money", "last month"),
    ],
    prereq=[
        dict(q=f'12 ÷ 4 = ? Circle.{choices(["3", "8", "16"])}', a="3", slide="12 ÷ 4 = ? 3, 8 or 16?"),
        dict(q=f'1/3 of 15 = ? Circle.{choices(["3", "5", "12"])}', a="5", slide="1/3 of 15 = ? 3, 5 or 12?"),
        dict(q=f'Circle the denominator of 3/4.{choices(["3", "4"])}', a="4", slide="Which number is the denominator of 3/4: 3 or 4?"),
    ],
    intro=dict(
        vocab=[("denominator", "the bottom number: how many equal parts"), ("numerator", "the top number: how many parts we take"),
               ("equal parts", "parts with the same number in each")],
        svg=F(4, 12, 3, 3, w=440),
        rule="Divide by the denominator to find one part. Then multiply by the numerator.",
        stem="The whole is divided into ___ equal parts. One part is ___. ___ parts are ___.",
    ),
    ido=[
        dict(prompt="Eman has 12 counters. Find 3/4 of 12.", svg=F(4, 12, 3, 3, w=460), work=fr(f"3/4 of 12 = {BOX}"),
             a="12 ÷ 4 = 3, so 1/4 is 3. 3 × 3 = 9. 3/4 of 12 = 9.",
             notes="SAY: “The denominator is 4. Divide the bar into 4 equal parts.” Deal 12 counters, one to each part, around and around: 3 in each. “One part is 3.” “The numerator is 3. Take 3 parts: 3, 6, 9.” 3/4 of 12 = 9."),
        dict(prompt="Find 2/3 of 15.", svg=fbar(3, 15, parts=["5", "5", "5"], shade=2, w=420), work=fr(f"2/3 of 15 = {BOX}"),
             a="15 ÷ 3 = 5. 2 × 5 = 10. 2/3 of 15 = 10.",
             notes="SAY: “Divided into 3 equal parts. 15 ÷ 3 = 5. Each part is 5.” Write 5 in each part. “Take 2 parts: 5 and 5. 2 × 5 = 10.”"),
        dict(prompt="Find 3/5 of 40. Is 10 in each part right?", svg=fbar(5, 40, parts=["10", "", "", "", ""], shade=3, w=470), work=fr(f"3/5 of 40 = {BOX}"),
             a="40 ÷ 5 = 8. 3 × 8 = 24. 3/5 of 40 = 24.",
             notes="ASK: “Is 10 in one part right?” (No: 5 × 10 = 50, not 40.) “40 ÷ 5 = 8. One part is 8.” Take 3 parts: 8, 16, 24. Bigger numbers, same 2 steps."),
    ],
    wedo=[
        dict(prompt="Find 2/3 of 9. Draw the counters.", svg=fbar(3, 9, write=True, w=400), work=fr(f"2/3 of 9 = {BOX}"),
             a="9 ÷ 3 = 3. 2 × 3 = 6. 2/3 of 9 = 6.",
             notes="Partner A deals 9 counters into 3 parts. Partner B shades 2 parts. Both say: “One part is 3. 2 parts are 6.”"),
        dict(prompt="Find 3/5 of 15.", svg=fbar(5, 15, parts=[None] * 5, w=470), work=fr(f"3/5 of 15 = {BOX}"),
             a="15 ÷ 5 = 3. 3 × 3 = 9. 3/5 of 15 = 9.",
             notes="ASK: “How many equal parts?” (5.) “15 ÷ 5?” (3.) Write 3 in each box. “Take 3 parts: 3, 6, 9.”"),
        dict(prompt="Jassim says, “To find 3/4 of 12, divide by 3. Then multiply by 4.” Do you agree?",
             svg=F(4, 12, 3, 3, w=420), work=choices(["Agree", "Disagree"]),
             a="Disagree. Divide by 4 (the denominator): 3. Multiply by 3 (the numerator): 9.",
             notes="ASK: “How many equal parts in the bar?” (4.) SAY: “The denominator tells us to divide by 4. The numerator tells us to take 3.” Jassim swapped the jobs."),
        dict(prompt="Find 5/8 of 16.", svg=fbar(8, 16, parts=[None] * 8, w=520), work=fr(f"5/8 of 16 = {BOX}"),
             a="16 ÷ 8 = 2. 5 × 2 = 10. 5/8 of 16 = 10.",
             notes="Partners: “16 ÷ 8 = 2. Each part is 2.” Count 5 parts in 2s: 2, 4, 6, 8, 10."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 2/3 of 12. Draw the counters.", svg=fbar(3, 12, write=True, w=420), work=fr(f"2/3 of 12 = {BOX}"), a="8"),
        dict(stars=1, prompt="Find 3/4 of 8.", svg=fbar(4, 8, parts=[None] * 4, w=440), work=fr(f"3/4 of 8 = {BOX}"), a="6 (8 ÷ 4 = 2, 3 × 2 = 6)"),
        dict(stars=1, prompt="Find 2/5 of 20.", svg=fbar(5, 20, parts=["4", "4", "4", "4", "4"], shade=2, w=460), work=fr(f"2/5 of 20 = {BOX}"), a="8"),
        dict(stars=2, prompt="Find the answer.", work=big("3/4 of 20 ="), calc=True, a="15 (20 ÷ 4 = 5, 3 × 5 = 15)"),
        dict(stars=2, prompt="Find 3/5 of 10. Circle the answer.", work=mc(["2", "6", "5", "30"]), a="b) 6 (10 ÷ 5 = 2, 3 × 2 = 6)"),
        dict(stars=2, prompt="There are 24 dates in a box. Sara eats 3/8 of the dates. How many dates does Sara eat?", work=True,
             a="24 ÷ 8 = 3. 3 × 3 = 9. Sara eats 9 dates."),
        dict(stars=3, prompt="Circle all the ones that equal 6.", work=choices(["2/3 of 9", "3/4 of 8", "2/5 of 20", "3/5 of 10"]),
             a="2/3 of 9, 3/4 of 8 and 3/5 of 10 (2/5 of 20 is 8)"),
        dict(stars=3, prompt="True or false? Circle.", work=tf_rows("2/3 of 12 = 8", "3/4 of 12 = 4"),
             a="True (12 ÷ 3 = 4, 2 × 4 = 8). False (12 ÷ 4 = 3, 3 × 3 = 9)."),
    ],
    exit=[
        dict(wide=True, prompt="Find 3/4 of 16. Use the bar.", svg=fbar(4, 16, parts=[None] * 4, w=460), work=fr(f"3/4 of 16 = {BOX}"),
             a="16 ÷ 4 = 4. 3 × 4 = 12."),
        dict(wide=True, prompt="Find the answer.", work=big("2/5 of 25 ="), calc=True, a="10 (25 ÷ 5 = 5, 2 × 5 = 10)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 1 · Step 5 · Non-unit fractions of a set of objects"
L["guide_url"] = "https://drive.google.com/file/d/18UjwdbUCdZTv3l2rT40g4Tpr0twQJPmO/view"
L["guide"] = guide(
    one="To find a non-unit fraction of a set, divide by the denominator to find one part, then multiply by the numerator: “The whole is divided into ___ equal parts. One part is ___. ___ parts are ___.”",
    dnm="The denominator tells how many equal parts (divide by it). The numerator tells how many parts we take (multiply by it). Never swap the jobs.",
    model="A bar model cut into the denominator's equal parts, counters dealt into the parts one at a time, the parts we take shaded.",
    avoid="A bare “divide then multiply” rule with no bar. Stopping at one part. Unequal parts.",
    rotate="multiply facts (fluency), time (last month), adding 3-digit numbers (last term), money in dirhams (last month)",
    checks=["12 ÷ 4 = 3.", "1/3 of 15 = 5 (unit fraction of a set).", "The denominator of 3/4 is 4."],
    gate="if 1/4 of 12 (a unit fraction of a set) is not automatic, stay there first: deal 12 counters into 4 equal parts and count one part (instructional assistant pre-teach).",
    vocab=[("denominator", "how many equal parts"), ("numerator", "how many parts we take"), ("equal parts", "the same number in each part")],
    words=["“What is the whole? Into how many equal parts?”", "“The denominator tells us how many parts. Divide by it.”",
           "“How many in one part? Now how many parts do we take?”", "“One part is ___, so ___ parts are ___ × ___.”"],
    routine="Read it, split the bar, deal and find one part, shade the numerator, multiply, say it.",
    route=["3/4 of 12 with counters dealt into a 4-part bar: one part 3, three parts 9.", "2/3 of 15 with numbers in the parts: 5 each, 10.",
           "3/5 of 40: one part 8, three parts 24."],
    ido_watch=["<b>Stops at one part</b> (says 3 for 3/4 of 12): “That is one part. We take 3 parts.”",
               "<b>Unequal parts:</b> deal one counter to each part, around and around."],
    talk="Partner A deals the counters (or divides), partner B shades the parts and says the stem. Swap each problem.",
    wedo_watch=["<b>Jassim's error</b> (divide by the numerator): “How many equal parts in the bar? Divide by that.”",
                "<b>Writes one part as the answer:</b> “Count the shaded parts.”"],
    stuck="Back to real counters on a paper bar. Forced choice: “Do we divide by 4 or by 3 for quarters?”",
    indep="Check every student's first ★ problem within 2 minutes. Counters, paper bars and a multiplication chart on the tables.",
    skip="Protect: the bar, divide by the denominator, multiply by the numerator. Leave the ★★★ circle-all and true or false items until the bar method is secure.",
    exits=["3/4 of 16 = 12. Shows: uses the bar to divide, then multiply.", "2/5 of 25 = 10. Shows: applies the 2 steps without a picture."],
    show="Jassim says: “To find 2/3 of 18, divide by 2 and multiply by 3.” “Do you agree?” (No: 18 ÷ 3 = 6, 2 × 6 = 12.)",
    stems="“The whole is divided into ___ equal parts.” “One part is ___.” “___ parts are ___ × ___ = ___.”",
    support="Two-color counters, paper bars cut into parts, a multiplication chart.",
)

# ---------- notes (one per problem)
for p, g in zip(L["prereq"], [
    dict(intro="In this problem we divide 12 by 4.", point="12 shared into 4 equal groups is 3 in each.",
         ell="Frame: “12 ÷ 4 = ___.”", tier2="Deal 12 counters into 4 groups.", watch="Writing 8 (12 − 4). Response: “÷ means share equally.”",
         tools=[BAR_T(12, 4, 3), MC_T(4)]),
    dict(intro="In this problem we find a unit fraction of 15.", point="1/3 of 15: 15 shared into 3 equal parts, one part is 5.",
         ell="Frame: “One part is ___.”", tier2="Deal 15 real counters into 3 parts.", watch="Unequal parts. Response: “Deal one to each part, around and around.”",
         stuck="Gate: if this is not secure, run the instructional assistant pre-teach first.", tools=[BAR_T(15, 3, 5), FB_T(3, 1)]),
    dict(intro="In this problem we find the denominator.", point="The denominator is the bottom number: how many equal parts.",
         ell="Point and say: “numerator, top; denominator, bottom.”", tier2="Cover the top number with a finger.", watch="Circling 3. Response: “The denominator is the bottom number.”",
         tools=[FB_T(4, 3)]),
]): p["g"] = g
for p, g in zip(L["ido"], [
    dict(intro="In this problem we find 3/4 of 12.", point="4 equal parts, so 12 ÷ 4 = 3 in one part; we take 3 parts, so 3 × 3 = 9. The bar shows why: 3 shaded parts hold 9 counters.",
         steps=["Split the bar into 4 equal parts.", "Deal 12 counters: 3 in each part.", "Shade 3 parts.", "Count the shaded counters: 9."],
         say="“One part is 3. We take 3 parts.”", student="“The whole is divided into 4 equal parts. One part is 3. 3 parts are 9.”",
         ell="Point to the 4, then the parts; point to the 3, then the shaded parts.", tier2="Real counters on a paper bar.",
         watch="Answering 3 (one part). Response: “How many parts do we take? 3.”", tools=[BAR_T(12, 4, 3), FB_T(4, 3), CNT_T(12, 4)]),
    dict(intro="In this problem we find 2/3 of 15.", point="Numbers in the parts work like counters: 15 ÷ 3 = 5 in each part, 2 parts are 10.",
         steps=["15 ÷ 3 = 5.", "Write 5 in each part.", "Take 2 parts: 5 + 5 = 10."],
         say="“15 ÷ 3. What is one part?”", student="“One part is 5. 2 parts are 10.”",
         ell="Frame: “One part is ___.”", tier2="Count 15 counters into the 3 parts first.",
         watch="Writing 15 ÷ 2. Response: “Divide by the denominator: 3.”", tools=[BAR_T(15, 3, 5), FB_T(3, 2)]),
    dict(intro="In this problem we find 3/5 of 40.", point="Bigger numbers, same 2 steps: 40 ÷ 5 = 8, then 3 × 8 = 24.",
         steps=["Check the 10: 5 × 10 = 50, too many.", "40 ÷ 5 = 8 in each part.", "Take 3 parts: 8, 16, 24."],
         say="“Does 10 in each part make 40?”", student="“One part is 8. 3 parts are 24.”",
         ell="Frame: “5 × ___ = 40.”", tier2="Multiplication chart: read down the 5 column to 40.",
         watch="Keeping 10 in each part (30). Response: “Check: 5 parts of 10 is 50.”", tools=[BAR_T(40, 5, 8), MC_T(5)]),
]): p["g"] = g
for p, g in zip(L["wedo"], [
    dict(intro="In this problem we find 2/3 of 9.", point="9 ÷ 3 = 3 in each part, take 2 parts: 6.",
         steps=["Draw 9 counters in 3 equal parts.", "One part is 3.", "Shade 2 parts: 6."],
         ell="Partners say the stem in turn.", tier2="Real counters first, then draw.", watch="Drawing 2 parts. Response: “The bar has 3 parts. Deal into all 3.”",
         tools=[BAR_T(9, 3, 3), CNT_T(9, 3)]),
    dict(intro="In this problem we find 3/5 of 15.", point="15 ÷ 5 = 3 in each part; 3 parts are 9.",
         steps=["15 ÷ 5 = 3.", "Write 3 in each box.", "3 parts: 3, 6, 9."],
         ell="Frame: “One part is ___. 3 parts are ___.”", tier2="Count in 3s on fingers.", watch="Writing 5 in each box (15 ÷ 3). Response: “How many parts? 5.”",
         tools=[BAR_T(15, 5, 3), FB_T(5, 3)]),
    dict(intro="In this problem we check Jassim's method.", point="The denominator (4) is the number of parts, so divide by 4. The numerator (3) is how many we take.",
         steps=["Count the parts: 4.", "12 ÷ 4 = 3.", "3 × 3 = 9. Circle Disagree."],
         ell="Frame: “I disagree because the denominator is ___.”", tier2="Forced choice: “Divide by 4 or by 3?”",
         watch="Agreeing. Response: “Try Jassim's way: 12 ÷ 3 = 4, 4 × 4 = 16. Is 16 less than 12?”", tools=[FB_T(4, 3)]),
    dict(intro="In this problem we find 5/8 of 16.", point="16 ÷ 8 = 2 in each part; 5 parts are 10.",
         steps=["16 ÷ 8 = 2.", "Write 2 in each part.", "Count 5 parts in 2s: 10."],
         ell="Frame: “5 parts are ___.”", tier2="Multiplication chart, 2 column.", watch="Writing 16 ÷ 5. Response: “The bar has 8 parts.”",
         tools=[BAR_T(16, 8, 2), FB_T(8, 5)]),
]): p["g"] = g
for p, g in zip(L["youdo"], [
    dict(intro="In this problem we find 2/3 of 12.", point="12 ÷ 3 = 4 in each part; 2 parts are 8.",
         steps=["1. Draw 12 counters in 3 equal parts.", "2. One part is 4.", "3. Shade 2 parts: 8."],
         tell="“Deal one counter to each part, around and around.”", ell="Frame: “One part is ___.”",
         tier2="Real counters on a paper bar.", watch="Unequal parts. Response: “Count each part. Are they the same?”", tools=[BAR_T(12, 3, 4), CNT_T(12, 3)]),
    dict(intro="In this problem we find 3/4 of 8.", point="8 ÷ 4 = 2 in each part; 3 parts are 6.",
         steps=["1. 8 ÷ 4 = 2.", "2. Write 2 in each box.", "3. 3 parts: 2, 4, 6."],
         tell="“The bar has 4 parts. Divide by 4.”", ell="Frame: “3 parts are ___.”",
         tier2="8 counters on the bar.", watch="Writing 2. Response: “That is one part. Take 3.”", tools=[BAR_T(8, 4, 2), FB_T(4, 3)]),
    dict(intro="In this problem we find 2/5 of 20.", point="One part is 4; 2 shaded parts are 8.",
         steps=["1. Read one part: 4.", "2. Count the shaded parts: 2.", "3. 2 × 4 = 8."],
         tell="“Look at the shaded parts only.”", ell="Frame: “2 parts are ___.”",
         tier2="Touch each shaded part and count on in 4s.", watch="Writing 20. Response: “That is the whole. How much is shaded?”", tools=[BAR_T(20, 5, 4), FB_T(5, 2)]),
    dict(intro="In this problem we find 3/4 of 20 on the grid.", point="20 ÷ 4 = 5, then 3 × 5 = 15.",
         steps=["1. Divide by 4: 20 ÷ 4 = 5.", "2. Multiply by 3: 3 × 5 = 15.", "3. Write 15."],
         tell="“Draw a bar on the grid if it helps.”", ell="Frame: “One part is ___. 3 parts are ___.”",
         tier2="Draw a 4-part bar on the grid.", watch="Writing 5. Response: “That is one part. Take 3.”", tools=[BAR_T(20, 4, 5), MC_T(4)]),
    dict(intro="In this problem we choose the right answer.", point="10 ÷ 5 = 2, 3 × 2 = 6. 2 is one part; 30 multiplies the wrong numbers.",
         steps=["1. 10 ÷ 5 = 2.", "2. 3 × 2 = 6.", "3. Circle b) 6."],
         tell="“Work it out first. Then find it in the list.”", ell="Read the 4 choices aloud.",
         tier2="Draw a 5-part bar.", watch="Circling 2. Response: “2 is one part. How many parts do we take?”", tools=[BAR_T(10, 5, 2)]),
    dict(intro="In this problem Sara eats 3/8 of 24 dates.", point="Two steps: 24 ÷ 8 = 3 dates in one part, then 3 parts: 3 × 3 = 9 dates.",
         steps=["1. Draw a bar with 8 parts.", "2. 24 ÷ 8 = 3 in each part.", "3. Shade 3 parts: 3 × 3 = 9.", "4. Write: Sara eats 9 dates."],
         tell="“Find the whole and the fraction first. Then draw the bar.”", ell="Pre-teach “eats”. Frame: “Sara eats ___ dates.”",
         tier2="Give a ready 8-part bar.", watch="Writing 3. Response: “That is one part. Sara eats 3 parts.”", tools=[BAR_T(24, 8, 3), FB_T(8, 3)]),
    dict(intro="In this problem we circle all the ones that equal 6.", point="Work out each one: 6, 6, 8, 6. More than one answer can be right.",
         steps=["1. Work out each card.", "2. 2/3 of 9 = 6, 3/4 of 8 = 6.", "3. 2/5 of 20 = 8, 3/5 of 10 = 6.", "4. Circle the three that make 6."],
         tell="“More than one card can be right. Check every card.”", ell="Frame: “___ of ___ = 6.”",
         tier2="Do one card at a time; cover the others.", watch="Circling only the first one. Response: “Check all 4 cards.”",
         reveals="Applies the method to several fractions.", tools=[BAR_T(9, 3, 3), BAR_T(20, 5, 4)]),
    dict(intro="In this problem we decide true or false.", point="2/3 of 12 = 8 is true. 3/4 of 12 is 9, not 4, so it is false.",
         steps=["1. 2/3 of 12: 12 ÷ 3 = 4, 2 × 4 = 8. True.", "2. 3/4 of 12: 12 ÷ 4 = 3, 3 × 3 = 9.", "3. 9 is not 4. False."],
         tell="“Work out the left side. Is it the same as the right side?”", ell="Frame: “It is true because ___.”",
         tier2="Draw both bars.", watch="Circling True for 3/4 of 12 = 4 (12 ÷ 3). Response: “Divide by the denominator: 4.”",
         reveals="Checks a statement with the 2 steps.", tools=[BAR_T(12, 3, 4), BAR_T(12, 4, 3)]),
]): p["g"] = g
for p, g in zip(L["exit"], [
    dict(intro="In this problem we find 3/4 of 16.", point="16 ÷ 4 = 4, 3 × 4 = 12.", ell="Read the task aloud once.",
         tier2="Counters allowed. No prompting.", watch="Writing 4 (one part). Note it for tomorrow.", reveals="Divides, then multiplies, with the bar.",
         tools=[BAR_T(16, 4, 4)]),
    dict(intro="In this problem we find 2/5 of 25.", point="25 ÷ 5 = 5, 2 × 5 = 10.", ell="Read the task aloud once.",
         tier2="Grid paper to draw a bar.", watch="Writing 12 (25 ÷ 2). Note who divides by the numerator.", reveals="Applies the method without a picture.",
         tools=[BAR_T(25, 5, 5)]),
]): p["g"] = g

done(L, ["multiply facts", "time", "add 2-digit numbers", "money in dirhams"],
     "Read the boxes aloud. Have a multiplication chart, a real clock, base 10 blocks and play dirham coins.",
     dict(intro="In this lesson we will find fractions like three quarters of 12. We find one part first. Then we take more parts.",
          point="The bar shows the whole split into equal parts. The denominator says how many parts, so we divide by it to find one part. The numerator says how many parts we take, so we multiply.",
          ell="Pre-teach 3 words with the bar: point to the denominator, then the parts. Gesture: chop for “divide”, scoop for “take”.",
          student="“The whole is divided into ___ equal parts. One part is ___. ___ parts are ___.” Choral, partner, alone.",
          tier2="Real counters dealt into a paper bar before any picture. Keep the bar visible while writing.",
          watch="Students who divide by the numerator. Response: “Count the parts in the bar. That is the number we divide by.”"))


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W as Wn, warm, NL, EQ, ARR, BUN, CNT, SHARE, FB, CLK, MONEY, COL

_NAME = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 8: "eighths"}


def _fs(n, d, tot, what="counters"):
    e = tot // d
    return S([f"Count out {tot} {what}.", f"Share them into {d} equal groups: {e} in each.", f"Take {n} groups: {n} × {e} = {n * e}."],
             [f"Draw a bar of {tot}. Split it into {d} equal parts. Write {e} in each.", f"Shade {n} parts: {n * e}."],
             f"“Divide by {d} to find 1 part. Then take {n} parts.”", [SHARE(tot, d, e), FB(d, n), CNT(tot, e)])


sup(L, {
    "prereq": [
        S(["Share 12 counters into 4 equal groups.", "Count one group: 3."], ["Draw a bar of 12. Split it into 4 equal parts of 3."],
          "“12 shared into 4 groups is 3 each.”", [SHARE(12, 4, 3), CNT(12, 3)]),
        S(["Share 15 counters into 3 equal groups.", "One group is 1 third: 5."], ["Draw a bar of 15. Split it into 3 equal parts. 1 part is 5."],
          "“1 third: share into 3, take 1 group.”", [SHARE(15, 3, 5), FB(3, 1)]),
        S(["Fold a paper strip into 4 equal parts. Shade 3.", "The 4 parts is the bottom number."], ["Draw a bar in 4 parts. Shade 3. Point to the 4 under the line."],
          "“The denominator tells how many equal parts.”", [FB(4, 3)]),
    ],
    "ido": [_fs(3, 4, 12), _fs(2, 3, 15),
            S(["Make 40 with 4 rods of 10. Share into 5 equal groups: 8 each (swap rods for cubes).", "Take 3 groups: 24."],
              ["Draw a bar of 40 in 5 equal parts of 8.", "Shade 3 parts: 8, 16, 24."], "“Divide by 5. Then take 3 parts.”", [SHARE(40, 5, 8), FB(5, 3)])],
    "wedo": [_fs(2, 3, 9), _fs(3, 5, 15),
             S(["Share 12 counters into 4 groups (the denominator): 3 each.", "Take 3 groups (the numerator): 9.", "Try Jassim’s way: 12 ÷ 3 = 4, × 4 = 16. Too many."],
               ["Draw a bar in 4 parts of 3. Shade 3 parts: 9."], "“Divide by the bottom number. Multiply by the top number.”", [SHARE(12, 4, 3), FB(4, 3)]),
             _fs(5, 8, 16)],
    "youdo": [_fs(2, 3, 12), _fs(3, 4, 8), _fs(2, 5, 20), _fs(3, 4, 20), _fs(3, 5, 10), _fs(3, 8, 24, "dates"),
              S(["Use counters for each one. Share, then take the parts.", "2 thirds of 9 = 6. 3 quarters of 8 = 6. 2 fifths of 20 = 8. 3 fifths of 10 = 6."],
                ["Draw a bar for each one. Write the answer under it.", "Circle the bars that show 6."], "“Work out each one. Then check: is it 6?”",
                [SHARE(9, 3, 3), SHARE(8, 4, 2), SHARE(20, 5, 4), SHARE(10, 5, 2)]),
              S(["Share 12 counters into 3 groups: 4 each. Take 2: 8. True.", "Share 12 into 4 groups: 3 each. Take 3: 9, not 4. False."],
                ["Draw 2 bars of 12: one in 3 parts, one in 4 parts.", "Shade the parts. Count."], "“Work it out. Then check the sentence.”",
                [SHARE(12, 3, 4), SHARE(12, 4, 3)])],
    "exit": [_fs(3, 4, 16), _fs(2, 5, 25)],
})

warm(L, [
    Wn("In this box we find 4 × 5.", ["4 groups of 5.", "Count in 5s: 5, 10, 15, 20.", "Write 20."],
       "4 × 5 is 4 equal groups of 5.", "Frame: “4 groups of 5 is ___.”", "Hold up 4 hands. Count the fingers in 5s.",
       "Writing 9 (4 + 5). Response: “× means groups. Count in 5s.”", [EQ(4, 5), ARR(4, 5)],
       S(["Make 4 groups of 5 counters.", "Count in 5s: 5, 10, 15, 20."], ["Draw 4 rows of 5 dots."], "“4 fives is 20.”", [ARR(4, 5)])),
    Wn("In this box we read the time.", ["The long hand points to 6: 30 minutes.", "The short hand is past 7.", "Write 7:30."],
       "Half past 7 is 7:30: 30 minutes past 7.", "Frame: “It is 7:30.”", "Use a real clock with a digital card.",
       "Writing 6:30. Response: “The short hand has just passed 7.”", [CLK("7:30", digital=True, hands=True)],
       S(["Set a toy clock to 7 o’clock.", "Move the long hand to 6: 30 minutes. Write 7:30."], ["Draw a clock. Shade the half from 12 to 6."],
         "“Half past 7 is 7:30.”", [CLK("7:30", digital=True, hands=True)])),
    Wn("In this box we add 45 and 32.", ["Ones: 5 + 2 = 7.", "Tens: 4 + 3 = 7.", "Write 77."],
       "Add the ones, then the tens.", "Frame: “4 tens and 3 tens is 7 tens.”", "Build both numbers with base 10.",
       "Adding the tens to the ones (45 + 3). Response: “32 has 3 tens.”", [COL("+", 45, 32), BUN(77)],
       S(["Build 45 and 32 with rods and cubes.", "Count the tens: 7. Count the ones: 7."], ["Draw sticks and dots for both. Count: 77."],
         "“Tens with tens. Ones with ones.”", [BUN(77), COL("+", 45, 32)])),
    Wn("In this box we count the money.", ["Start with 50.", "Count on: 75, 85, 90.", "Write 90 dirhams."],
       "Count the biggest coins first, then count on.", "Frame: “There are ___ dirhams.”", "Real coins. Touch each one as you count.",
       "Writing 4 (coins). Response: “Read the value on each coin.”", [MONEY(coins=[50, 25, 10, 5])],
       S(["Lay out 50, 25, 10 and 5 dh.", "Count on: 50, 75, 85, 90."], ["Draw the coins. Jump on a number line: 50, 75, 85, 90."],
         "“Big coins first. Count on.”", [MONEY(coins=[50, 25, 10, 5]), NL(0, 90, 5, labels=[0, 50, 75, 85, 90], marks=[50, 75, 85, 90])])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Fractions of a set of objects are beyond Grade 2 (3.NF.A.1, 4.NF.B.4)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 5 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': '?', 'answer': 20}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['6:30', '7:30', '8:30'], answer='7:30', correct_when='Points to or taps 7:30: 7:30', tool={'k': 'clock', 'time': '7:30', 'digital': True, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 + 32 with your number cards.', choices=[76, 77, 78], answer=77, correct_when='Shows 77 (the number cards): 77', tool={'k': 'bundles', 'tens': 7, 'ones': 7}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['80 dirhams', '90 dirhams', '100 dirhams'], answer='90 dirhams', correct_when='Points to or taps 90 dirhams: 90 dirhams', tool={'k': 'coins', 'coins': [50, 25, 10, 5]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[3, 8, 16], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'barmodel', 'mode': 'share', 'total': 12, 'groups': 4, 'each': 3}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[3, 5, 12], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'barmodel', 'mode': 'share', 'total': 15, 'groups': 3, 'each': 5}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[3, 4], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 after the steps: 12 ÷ 4 = 3, so 1 quarter is 3. 3 × 3 = 9. 3 quarters of 12 = 9.', tool={'k': 'barmodel', 'mode': 'share', 'total': 12, 'groups': 4, 'each': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 after the steps: 15 ÷ 3 = 5. 2 × 5 = 10. 2 thirds of 15 = 10.', tool={'k': 'barmodel', 'mode': 'share', 'total': 15, 'groups': 3, 'each': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 after the steps: 40 ÷ 5 = 8. 3 × 8 = 24. 3 fifths of 40 = 24.', tool={'k': 'barmodel', 'mode': 'share', 'total': 40, 'groups': 5, 'each': 8}),
    ],
    "wedo": [
        dict(mode='build', prompt='Use the bar model to show the counters.', correct_when='Builds it: 9 ÷ 3 = 3. 2 × 3 = 6. 2 thirds of 9 = 6.', tool={'k': 'barmodel', 'mode': 'share', 'total': 9, 'groups': 3, 'each': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 after the steps: 15 ÷ 5 = 3. 3 × 3 = 9. 3 fifths of 15 = 9.', tool={'k': 'barmodel', 'mode': 'share', 'total': 15, 'groups': 5, 'each': 3}),
        dict(mode='say', prompt='Tell me your answer.', frame='It is ___.', correct_when='Says it (or points while the adult says it): Disagree. Divide by 4 (the denominator): 3. Multiply by 3 (the numerator): 9.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 after the steps: 16 ÷ 8 = 2. 5 × 2 = 10. 5 eighths of 16 = 10.', tool={'k': 'barmodel', 'mode': 'share', 'total': 16, 'groups': 8, 'each': 2}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use the bar model to show the counters.', correct_when='Builds it: 8', tool={'k': 'barmodel', 'mode': 'share', 'total': 12, 'groups': 3, 'each': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 (8 ÷ 4 = 2, 3 × 2 = 6)', tool={'k': 'barmodel', 'mode': 'share', 'total': 8, 'groups': 4, 'each': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'barmodel', 'mode': 'share', 'total': 20, 'groups': 5, 'each': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15 (20 ÷ 4 = 5, 3 × 5 = 15)', tool={'k': 'barmodel', 'mode': 'share', 'total': 20, 'groups': 4, 'each': 5}),
        dict(mode='tap', card='number', prompt='Point to the right answer.', choices=[2, 6, 5, 30], answer=6, correct_when='Points to or taps 6: b) 6 (10 ÷ 5 = 2, 3 × 2 = 6)', tool={'k': 'barmodel', 'mode': 'share', 'total': 10, 'groups': 5, 'each': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many dates on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 24 ÷ 8 = 3. 3 × 3 = 9. Sara eats 9 dates.', tool={'k': 'barmodel', 'mode': 'share', 'total': 24, 'groups': 8, 'each': 3}),
        dict(mode='point', prompt='Point to all the ones that equal 6.', correct_when='Points to 2 thirds of 9, 3 quarters of 8 and 3 fifths of 10 (2 fifths of 20 is 8)', tool={'k': 'barmodel', 'mode': 'share', 'total': 9, 'groups': 3, 'each': 3}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True (12 ÷ 3 = 4, 2 × 4 = 8). False (12 ÷ 4 = 3, 3 × 3 = 9).', tool={'k': 'barmodel', 'mode': 'share', 'total': 12, 'groups': 3, 'each': 4}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 after the steps: 16 ÷ 4 = 4. 3 × 4 = 12.', tool={'k': 'barmodel', 'mode': 'share', 'total': 16, 'groups': 4, 'each': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10 (25 ÷ 5 = 5, 2 × 5 = 10)', tool={'k': 'barmodel', 'mode': 'share', 'total': 25, 'groups': 5, 'each': 5}),
    ],
})
