"""G5 · Add or multiply? (G5 W18).
Sources: WRM Year 6 Spring Block 1 (Ratio) Step 1 teaching slides, worksheet, TA pre-teach, answers, true or false and
its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb39.py): two numbers linked by a top arrow
(+ 6 or × 4) and a bottom arrow (its inverse), comparison bars (the 8 bar as 2 + 6, or as 4 copies of 2), number
sequences in boxes, and a double number line (two separate lines, lined up, × 3 down). Guide D: the ratio symbol
and the word "ratio" are not taught yet."""
from defs._yb39 import (BOX, SFB, big, fr, vis, arrows2, cbars, dnl2, seqrow, row, col, choices, mc, tf_rows, done, guide, C, Wb,
                        MC_T, NL_T)

CMP = lambda a, b: {"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": a}, {"label": "B", "value": b}], "diff": "?"}
EQB = lambda g, e: {"k": "barmodel", "mode": "equal", "groups": g, "each": e, "total": g * e}

L = dict(
    id="G5_Add_or_multiply", warm_h=30, check_h=48,
    tools=["barmodel", "numberline", "multchart"],
    grade="Grade 5",
    title="Add or multiply?",
    ican="I can describe how two numbers are linked by adding and by multiplying.",
    ccss="5.NF.B.5, 4.OA.A.2",
    wrm="WRM Year 6 · Spring Block 1 · Step 1",
    student_intro="In this lesson we will link 2 numbers in 2 ways: how much more, and how many times the size.",
    warm4=[
        C("12 × 6 =", "72", "Multiply", "fluency"),
        Wb(f'Simplify.{big(f"6/8 = {SFB}")}', "3/4", "Simplify 6/8.", "Fractions", "last month"),
        C("3.45 + 2.7 =", "6.15", "Decimals", "last month"),
        Wb(f'Round 4,567,890 to the nearest million.{big(BOX)}', "5,000,000", "Round 4,567,890 to the nearest million.", "Place value", "last term"),
    ],
    prereq=[
        dict(q=f'30 is how many times the size of 5? Circle.{choices(["6", "25", "35"])}', a="6", slide="30 is how many times the size of 5: 6, 25 or 35?"),
        dict(q=f'What is the inverse of × 4? Circle.{choices(["÷ 4", "+ 4", "− 4"])}', a="÷ 4", slide="What is the inverse of × 4?"),
        dict(q=f'Continue the sequence.{vis(seqrow([4, 8, 12, None]))}', a="16 (+ 4)", slide="4, 8, 12, ___"),
    ],
    intro=dict(
        vocab=[("times the size", "how many of one fit in the other: 8 is 4 times the size of 2"), ("inverse", "the operation that undoes it"),
               ("multiply", "make equal groups: × 4")],
        svg=row(arrows2(2, 8, "+ 6", "− 6"), arrows2(2, 8, "× 4", "÷ 4"), gap=50),
        rule="One pair, two links: how much MORE (add) and how many TIMES the size (multiply). Each link has an inverse.",
        stem="8 is ___ more than 2. 8 is ___ times the size of 2.",
    ),
    ido=[
        dict(wide=True, prompt="Link 2 and 8 by adding.", svg=row(arrows2(2, 8, "+ 6", "− 6"), cbars(2, 8), gap=40), work=fr(f"8 is {BOX} more than 2."), a="6",
             notes="SAY: “The B bar is the A bar and 6 more.” “2 + 6 = 8. The inverse: 8 − 6 = 2.” “8 is 6 more than 2. 2 is 6 less than 8.”"),
        dict(wide=True, prompt="Link 2 and 8 by multiplying.", svg=row(arrows2(2, 8, "× 4", "÷ 4"), cbars(2, 8, k=4), gap=40), work=fr(f"8 is {BOX} times the size of 2."), a="4",
             notes="SAY: “The B bar is 4 copies of the A bar.” “2 × 4 = 8. The inverse: 8 ÷ 4 = 2.” “8 is 4 times the size of 2. 2 is a quarter the size of 8.”"),
        dict(wide=True, prompt="What comes next? Find 2 answers.", svg=seqrow([3, 6, None], cw=110, ch=120, fs=60), work=fr(f"Add 3: {BOX}") + fr(f"Multiply by 2: {BOX}"), a="9 (+ 3) or 12 (× 2)",
             notes="ASK: “3 to 6: what is the step?” (+ 3, or × 2.) SAY: “Both are true for 3 and 6. Adding gives 9. Multiplying gives 12.” “2 numbers are not enough to know the rule.”"),
    ],
    wedo=[
        dict(prompt="Link 4 and 12 in 2 ways.", svg=arrows2(4, 12, False, False), work=fr(f"12 is {BOX} more than 4.") + fr(f"12 is {BOX} times the size of 4."), a="8 and 3",
             notes="Partner A finds the add link (+ 8), partner B the multiply link (× 3). Both say the 2 stems and the inverses (− 8, ÷ 3)."),
        dict(prompt="Tiny says, “4, 12, … the next number is 16, because 4 + 12 = 16.” Do you agree?", svg=seqrow([4, 12, None]),
             work=choices(["Agree", "Disagree"]) + fr(f"Add 8: {BOX}") + fr(f"Multiply by 3: {BOX}"), a="Disagree. Use the same step: + 8 gives 20, × 3 gives 36.",
             notes="ASK: “What is the step from 4 to 12?” (+ 8 or × 3.) SAY: “Use the SAME step again: 12 + 8 = 20, or 12 × 3 = 36.” Tiny added the 2 numbers."),
        dict(wide=True, prompt="Complete the double number line.", svg=dnl2([0, 2, 4, 6, 8], [0, 6, None, None, None], kdown="× 3"), work="", a="12, 18, 24",
             notes="SAY: “Both lines start at 0.” ASK: “Across the top: + 2. Across the bottom: + 6. Down: 2 to 6 is × 3.” 4 × 3 = 12, 6 × 3 = 18, 8 × 3 = 24."),
        dict(prompt="Circle all that are true for 10 and 100.",
             work=choices(["100 is 90 more than 10", "100 is 10 times the size of 10", "10 is a tenth the size of 100", "100 is 10 more than 10"]),
             a="The first 3 are true. 100 is 90 more than 10, not 10 more.",
             notes="Check each card: 10 + 90 = 100 (true), 10 × 10 = 100 (true), 100 ÷ 10 = 10 (true), 10 + 10 = 20 (false)."),
    ],
    youdo=[
        dict(stars=1, prompt="Link 5 and 15 by adding. Fill the boxes.", svg=arrows2(5, 15, None, None), work="", a="+ 10 and − 10"),
        dict(stars=1, prompt="Link 5 and 15 by multiplying. Fill the boxes.", svg=arrows2(5, 15, None, None), work="", a="× 3 and ÷ 3"),
        dict(stars=1, prompt="Complete.", svg=cbars(3, 12, k=4), work=fr(f"B is {BOX} times the size of A."), a="4"),
        dict(stars=2, prompt="Continue 5, 10 in 2 ways.", work=big(f"+ 5: 5, 10, {BOX}, {BOX}") + big(f"× 2: 5, 10, {BOX}, {BOX}"), a="15, 20 and 20, 40"),
        dict(stars=2, wide=True, prompt="Complete the double number line.", svg=dnl2([0, 3, 6, 9, 12], [0, 12, None, None, None], kdown="× 4"), work="", a="24, 36, 48"),
        dict(stars=2, prompt="Which is true for 6 and 24? Circle.",
             work=mc(["24 is 4 times the size of 6", "24 is 4 more than 6", "6 is 18 times the size of 24", "24 is 6 times the size of 6"]), a="a)"),
        dict(stars=3, prompt="True or false? Circle.", work=tf_rows("9 is 3 times the size of 3", "20 is 5 more than 4"), a="True. False (20 is 16 more than 4; 5 times the size)."),
        dict(stars=3, prompt="Mo says the next number in 2, 6 is 10. Amir says 18. Who is right? Explain.", work=choices(["Mo", "Amir", "Both"]) + fr(f"Mo: + {BOX}   Amir: × {BOX}"),
             a="Both. Mo adds 4. Amir multiplies by 3."),
    ],
    exit=[
        dict(wide=True, prompt="Link 3 and 9 in 2 ways.", svg=arrows2(3, 9, False, False), work=fr(f"9 is {BOX} more than 3.") + fr(f"9 is {BOX} times the size of 3."), a="6 and 3"),
        dict(wide=True, prompt="Tiny says the next number in 7, 21 is 28, because 7 + 21 = 28. Write 2 real next numbers.",
             work=fr(f"Add 14: {BOX}") + fr(f"Multiply by 3: {BOX}"), a="35 and 63"),
    ],
)

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 1 · Step 1 · Add or multiply?"
L["guide_url"] = "https://drive.google.com/file/d/1nAwkyx_FqvPHhEXaPJAHqf-3KLLmOXs1/view"
L["guide"] = guide(
    one="Two numbers can be linked by adding (8 is 6 more than 2) or by multiplying (8 is 4 times the size of 2; 2 is a quarter the size of 8), and each link has an inverse.",
    dnm="The SAME pair has both links. A sequence rule can be + or ×: 3, 6 can go on to 9 or to 12. Never “add the two terms”.",
    model="Two-way arrows on one pair, comparison bars (added on, or copied), then a double number line read across (+) and down (×).",
    avoid="The ratio symbol (:) and the word “ratio” (later steps). Treating a sequence rule as fixed after 2 terms.",
    rotate="multiply facts (fluency), simplifying fractions (last month), adding decimals (last month), rounding (last term)",
    checks=["30 is 6 times the size of 5.", "The inverse of × 4 is ÷ 4.", "4, 8, 12, 16."],
    gate="if “times the size” is not secure, stay here: get from 5 to 30 by × 6 and by + 25 with cubes (TA pre-teach).",
    vocab=[("times the size", "how many of one fit in the other"), ("inverse", "the operation that undoes it"), ("multiply", "make equal groups")],
    words=["“How can you link this pair by adding? By multiplying?”", "“What is the inverse of that step?”",
           "“Is this sequence adding or multiplying? Could it be both?”", "“On the double number line, what happens across? What happens down?”"],
    routine="Read it, model it with bars or arrows, say the 2 stems, check the inverse.",
    route=["2 and 8 by adding: + 6, − 6.", "2 and 8 by multiplying: × 4, ÷ 4; a quarter the size.", "3, 6, then 9 (+ 3) or 12 (× 2)."],
    ido_watch=["<b>Sees only the add link:</b> “Now how many times the size? What do you multiply by?”", "<b>“2 is 4 times smaller”:</b> say “a quarter the size”."],
    talk="Partner A gives the add link, partner B the multiply link. Both say the inverses.",
    wedo_watch=["<b>Adds the 2 terms (Tiny):</b> “What is the step from 4 to 12? Use the same step again.”", "<b>Double number line not from 0:</b> “Line up 0 with 0.”"],
    stuck="Forced choice: “Add the same, or multiply by the same?” Start with a friendly pair (2 and 6).",
    indep="Check every student's first ★ problem within 2 minutes. Cubes, a multiplication chart and bar strips on the tables.",
    skip="Protect: one pair, both links, with the stems. Leave the double number line and “who is right” items until the pair is secure.",
    exits=["3 and 9: 6 more, 3 times the size. Shows: links a pair both ways.", "7, 21: 35 or 63. Shows: uses one rule, not “add the terms”."],
    show="Show 3 and 9. “Link this pair by adding AND by multiplying. What are the inverses?” (+ 6 and − 6; × 3 and ÷ 3.)",
    stems="“8 is 6 more than 2; 2 is 6 less than 8.” “8 is 4 times the size of 2; 2 is a quarter the size of 8.” “The rule is + ___ or × ___.”",
    support="Cubes, bar strips, a multiplication chart, number lines.",
)

for p, g in zip(L["prereq"], [
    dict(intro="In this problem we say times the size.", point="5 × 6 = 30, so 30 is 6 times the size of 5.", ell="Frame: “30 is ___ times the size of 5.”",
         tier2="6 bars of 5 cubes.", watch="Circling 25 (the difference). Response: “How many 5s make 30?”", stuck="Gate: run the TA pre-teach (5 to 30 two ways).",
         tools=[EQB(6, 5), MC_T(5)]),
    dict(intro="In this problem we find an inverse.", point="÷ 4 undoes × 4.", ell="Frame: “The inverse of × 4 is ___.”",
         tier2="2 × 4 = 8, then 8 ÷ 4 = 2.", watch="Circling − 4. Response: “What undoes multiplying?”", tools=[MC_T(4)]),
    dict(intro="In this problem we continue a sequence.", point="The step is + 4: 16.", ell="Frame: “The next number is ___.”",
         tier2="Number line in 4s.", watch="Writing 24 (doubles). Response: “Check the step from 8 to 12.”", tools=[NL_T(0, 20, 4)]),
]): p["g"] = g
for p, g in zip(L["ido"], [
    dict(intro="In this problem we link 2 and 8 by adding.", point="The B bar is the A bar plus a part of 6: 2 + 6 = 8, and 8 − 6 = 2 undoes it.",
         steps=["Compare the bars.", "B is A and 6 more.", "Top arrow: + 6.", "Bottom arrow: − 6."],
         say="“How much more is 8 than 2?”", student="“8 is 6 more than 2. 2 is 6 less than 8.”",
         ell="Gesture: add on with one hand.", tier2="Cube towers of 2 and 8.", watch="Writing 4. Response: “That is times the size. How much MORE?”", tools=[CMP(2, 8)]),
    dict(intro="In this problem we link 2 and 8 by multiplying.", point="The B bar is 4 copies of the A bar: 2 × 4 = 8, so 2 is a quarter the size of 8.",
         steps=["Count the copies of A in B: 4.", "Top arrow: × 4.", "Bottom arrow: ÷ 4.", "Say: “a quarter the size”."],
         say="“How many 2s fit in 8?”", student="“8 is 4 times the size of 2. 2 is a quarter the size of 8.”",
         ell="Gesture: stamp copies.", tier2="Lay 4 towers of 2 beside a tower of 8.", watch="Writing 6. Response: “How many copies, not how many more.”", tools=[EQB(4, 2), MC_T(2)]),
    dict(intro="In this problem we find 2 next numbers.", point="3 to 6 is both + 3 and × 2, so the next number could be 9 or 12.",
         steps=["Find the step: + 3 or × 2.", "Add 3: 9.", "Multiply by 2: 12."],
         say="“Could it be both?”", student="“The rule could be + 3 or × 2.”",
         ell="Frame: “If we add ___, the next is ___.”", tier2="Number line for + 3; cubes for × 2.", watch="Writing 9 only. Response: “Try multiplying too.”", tools=[NL_T(0, 15, 3)]),
]): p["g"] = g
for p, g in zip(L["wedo"], [
    dict(intro="In this problem we link 4 and 12 in 2 ways.", point="12 = 4 + 8 and 12 = 4 × 3.",
         steps=["How much more: + 8.", "How many times: × 3.", "Say both stems."],
         ell="Partners say a stem each.", tier2="Bars of 4 and 12.", watch="Writing 8 for both. Response: “How many 4s fit in 12?”", tools=[CMP(4, 12), EQB(3, 4)]),
    dict(intro="In this problem we check Tiny's sequence.", point="A rule repeats the same step; 4 + 12 is not a step. + 8 gives 20; × 3 gives 36.",
         steps=["Find the step: + 8 or × 3.", "Use the same step: 20 or 36.", "Disagree."],
         ell="Frame: “I disagree because ___.”", tier2="Number line jumps of 8.", watch="Agreeing. Response: “What is the step from 4 to 12?”", tools=[NL_T(0, 40, 4)]),
    dict(intro="In this problem we complete a double number line.", point="Across: + 2 and + 6. Down: × 3 every time.",
         steps=["Start both at 0.", "Down: 2 → 6 is × 3.", "4 × 3 = 12, 6 × 3 = 18, 8 × 3 = 24."],
         ell="Frame: “Down is × ___.”", tier2="Count on in 6s on the bottom.", watch="Writing 8, 10, 12 (+ 2 on the bottom). Response: “The bottom line steps in 6s.”", tools=[MC_T(3)]),
    dict(intro="In this problem we circle all the true sentences.", point="10 and 100: + 90, × 10, and 10 is a tenth the size of 100.",
         steps=["Check each card with a calculation.", "10 + 90 = 100, 10 × 10 = 100, 100 ÷ 10 = 10.", "10 + 10 = 20: false."],
         ell="Read each card aloud.", tier2="Check one card at a time.", watch="Circling “10 more”. Response: “10 + 10 = ?”", tools=[CMP(10, 100)]),
]): p["g"] = g
for p, g in zip(L["youdo"], [
    dict(intro="In this problem we link 5 and 15 by adding.", point="15 − 5 = 10: + 10 and − 10.",
         steps=["1. Find the difference: 10.", "2. Top: + 10.", "3. Bottom: − 10."], tell="“The bottom arrow undoes the top arrow.”",
         ell="Frame: “15 is ___ more than 5.”", tier2="Bars of 5 and 15.", watch="Writing × 3. Response: “This one is adding.”", tools=[CMP(5, 15)]),
    dict(intro="In this problem we link 5 and 15 by multiplying.", point="5 × 3 = 15: × 3 and ÷ 3.",
         steps=["1. How many 5s in 15? 3.", "2. Top: × 3.", "3. Bottom: ÷ 3."], tell="“Use × and ÷ this time.”",
         ell="Frame: “15 is ___ times the size of 5.”", tier2="Multiplication chart.", watch="Writing × 10. Response: “5 × 10 = 50.”", tools=[EQB(3, 5), MC_T(5)]),
    dict(intro="In this problem we read comparison bars.", point="B is 4 copies of A: 4 times the size.",
         steps=["1. Count the copies of A in B.", "2. 4.", "3. Write 4."], tell="“Count the parts of B.”",
         ell="Frame: “B is ___ times the size of A.”", tier2="Touch each copy.", watch="Writing 9 (the difference). Response: “Times the size, not how much more.”", tools=[EQB(4, 3)]),
    dict(intro="In this problem we continue 5, 10 in 2 ways.", point="+ 5: 15, 20. × 2: 20, 40.",
         steps=["1. Add 5 each time: 15, 20.", "2. Multiply by 2 each time: 20, 40."], tell="“Keep the same step each time.”",
         ell="Frame: “The next numbers are ___.”", tier2="Number line in 5s.", watch="Mixing steps (15, 30). Response: “Same step every time.”", tools=[NL_T(0, 40, 5)]),
    dict(intro="In this problem we complete a double number line.", point="Down is × 4: 6 × 4 = 24, 9 × 4 = 36, 12 × 4 = 48.",
         steps=["1. Down: 3 → 12 is × 4.", "2. 6 × 4 = 24.", "3. 9 × 4 = 36, 12 × 4 = 48."], tell="“Check: the bottom line goes up in 12s.”",
         ell="Frame: “Down is × ___.”", tier2="Multiplication chart, column 4.", watch="Writing 15, 18, 21 (+ 3). Response: “The bottom steps in 12s.”", tools=[MC_T(4)]),
    dict(intro="In this problem we choose the true sentence.", point="6 × 4 = 24: 24 is 4 times the size of 6 (and 18 more).",
         steps=["1. 6 × 4 = 24.", "2. 24 − 6 = 18.", "3. Circle a)."], tell="“Test each one with a calculation.”",
         ell="Read the choices aloud.", tier2="Bars of 6 and 24.", watch="Circling b). Response: “6 + 4 = 10, not 24.”", tools=[EQB(4, 6)]),
    dict(intro="In this problem we decide true or false.", point="3 × 3 = 9: true. 4 + 5 = 9, not 20: false (20 is 16 more than 4).",
         steps=["1. 3 × 3 = 9. True.", "2. 4 + 5 = 9.", "3. 9 is not 20. False."], tell="“Do the calculation each sentence says.”",
         ell="Frame: “It is false because ___.”", tier2="Bars.", watch="True for the second. Response: “Is 4 + 5 equal to 20?”", reveals="Reads the 2 kinds of link.", tools=[CMP(4, 20)]),
    dict(intro="In this problem we decide who is right.", point="2 to 6 is + 4 and × 3, so 10 and 18 both follow a rule.",
         steps=["1. Mo: + 4, 6 + 4 = 10.", "2. Amir: × 3, 6 × 3 = 18.", "3. Circle Both."], tell="“Check each rule from 2 to 6.”",
         ell="Frame: “Both are right because ___.”", tier2="Number line and cubes.", watch="Choosing one. Response: “Does Mo's rule work? Does Amir's?”", reveals="Sees both rules.", tools=[NL_T(0, 20, 2)]),
]): p["g"] = g
for p, g in zip(L["exit"], [
    dict(intro="In this problem we link 3 and 9 in 2 ways.", point="6 more and 3 times the size.", ell="Read the task aloud once.",
         tier2="No prompting.", watch="3 for both. Note who sees only one link.", reveals="Links a pair both ways.", tools=[CMP(3, 9)]),
    dict(intro="In this problem we fix Tiny's next number.", point="+ 14: 35. × 3: 63.", ell="Read the task aloud once.",
         tier2="No prompting.", watch="28 again. Note who adds the terms.", reveals="Uses one rule consistently.", tools=[MC_T(3)]),
]): p["g"] = g

done(L, ["multiply facts", "simplify fractions", "add decimals", "rounding"],
     "Read the boxes aloud. Have a multiplication chart, fraction strips and a place value chart.",
     dict(intro="In this lesson we will link 2 numbers in 2 ways: how much more, and how many times the size.",
          point="Adding compares by a difference; multiplying compares by a scale. The bars show it: add a piece, or make copies. Both are true for the same pair.",
          ell="Pre-teach 3 words: times the size (stamp copies), inverse (undo gesture), multiply.",
          student="“8 is ___ more than 2. 8 is ___ times the size of 2.” Choral, partner, alone.",
          tier2="Cube towers or bar strips for every pair before the arrows.",
          watch="Students who see only the add link. Response: “Now how many times the size?”"))
