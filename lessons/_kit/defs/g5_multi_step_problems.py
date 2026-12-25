"""G5 · Multi-step problems. WRM Y6 Autumn Block 3 (Fractions A) Step 9.
Sources: the step's teaching slides, worksheet (add and subtract mixed numbers, missing values on a bar and a number
line, a part-whole model, 5/6 + 1 2/9 − 1/2, true or false without calculating, an addition grid, the painter's green
and purple paint, Eman and Amir), TA pre-teach, true or false and its Guide D teaching guide (Curriculum Hub).
Core idea (Guide D): no new fraction skill: read the whole problem, plan the steps, do one step at a time with a
common denominator, then check the question is answered. CCSS domain test (NF Q3 and Q4, 5.NF.A.2): word problems
adding fractions with unlike denominators (1/5 cup + 3/4 cup) and subtracting mixed numbers with unlike denominators
(4 1/8 in − 2 1/2 in) are taught in We Do and practised in You Do and the exit ticket. Multi-step word problems have
their own grid working space (work=True). Pictures are our own: stacked equations and word problems drawn with stacked
fractions. Year build yb35."""
from defs._yb35 import (BOX, choices, fin, N, guide, learn_guide, warm_guide, calc, mc, tf_rows, FB, MIXT, story)
from defs._g4_fractions_b import xeq, col

E = lambda *it, fs=36: xeq(list(it), fs=fs)
V = lambda *it, fs=36: f'<div class="vis">{E(*it, fs=fs)}</div>'
FB_ = (None, None)
MB = ("m", None, None, None)
M = lambda w, n, d: ("m", w, n, d)
FL = lambda dens: [{"k": "fractionlines", "dens": dens, "to": 2}]

L = dict(
    id="G5_Multi_step_problems", warm_h=30, check_h=48,
    tools=["fractionlines", "mixedfrac", "fractionbar", "barmodel"],
    grade="Grade 5",
    title="Multi-step problems",
    ican="I can solve problems with 2 or more steps using fractions.",
    ccss="5.NF.A.2",
    wrm="WRM Year 6 · Autumn Block 3 · Step 9",
    student_intro="In this lesson we will solve problems with 2 or more steps. We plan the steps. We do one step at a time.",
    warm4=[
        dict(q=calc("12 × 11 ="), a="132", slide="12 × 11 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Complete.{V((2, 5), "+", (1, 5), "=", FB_, fs=40)}', a="3 fifths", slide="2 fifths + 1 fifth = ___", strand="Fractions", when="last week"),
        dict(q=calc("1,236 × 4 ="), a="4,944", slide="1,236 × 4 = ___", strand="Multiply", when="last month", calc=True),
        dict(q=f'Write as an improper fraction.{V(M(2, 3, 4), "=", FB_, fs=40)}', a="11 quarters", slide="Write 2 and 3 quarters as an improper fraction.", strand="Fractions", when="last term"),
    ],
    prereq=[
        dict(q=f'Complete.{V((2, 3), "+", (1, 6), "=", FB_, fs=38)}', a="5/6", slide="2/3 + 1/6 = ___"),
        dict(q=f'Complete.{V(M(3, 1, 4), "−", M(1, 1, 2), "=", MB, fs=34)}', a="1 3/4", slide="3 1/4 − 1 1/2 = ___"),
        dict(q=f'Complete.{V((5, 6), "−", (1, 3), "=", FB_, fs=38)}', a="3/6 = 1/2", slide="5/6 − 1/3 = ___"),
    ],
    intro=dict(
        vocab=[("denominator", "the bottom number: the size of the parts"), ("mixed number", "a whole number and a fraction: 1 and 5 ninths"),
               ("difference", "how much more or less")],
        svg=col(E((5, 6), "+", M(1, 2, 9), "−", (1, 2), fs=34), E("=", (15, 18), "+", (22, 18), "−", (9, 18), "=", (28, 18), "=", M(1, 5, 9), fs=30), gap=6),
        rule="Read the whole problem. Plan the steps. Make the denominators the same. Do one step at a time. Check the question.",
        stem="First I ___. Then I ___. The answer is ___.",
    ),
    ido=[
        dict(prompt="Find the answer. Make the denominators the same first.", svg=E((5, 6), "+", M(1, 2, 9), "−", (1, 2), "=", MB, fs=30),  # picture fixes (G5): one line (the 2nd line began with a minus sign)
             work=True, a="15/18 + 22/18 − 9/18 = 28/18 = 1 10/18 = 1 5/9"),
        dict(prompt="How much more green paint than purple paint?",
             svg=story(["Green paint:", (2, 3), "L and", (3, 5), "L."], ["Purple paint:", (1, 4), "L and", (1, 6), "L."], fs=32),
             work=True, a="Green 2/3 + 3/5 = 19/15 L. Purple 1/4 + 1/6 = 5/12 L. 19/15 − 5/12 = 76/60 − 25/60 = 51/60 = 17/20 L."),
    ],
    wedo=[
        dict(prompt="How much does Noor drink in all?", svg=story(["Noor drinks", (1, 5), "cup of milk."], ["Noor drinks", (3, 4), "cup of water."], fs=32),
             work=f'<p class="frame">{BOX} cup</p>', a="1/5 + 3/4 = 4/20 + 15/20 = 19/20 cup"),
        dict(prompt="How much taller is the first plant?", svg=story(["Plant A is", M(4, 1, 8), "inches tall."], ["Plant B is", M(2, 1, 2), "inches tall."], fs=32),
             work=f'<p class="frame">{BOX} inches</p>', a="4 1/8 − 2 1/2 = 33/8 − 20/8 = 13/8 = 1 5/8 inches"),
        dict(prompt="Find the missing value.", svg="", work=V(M(3, 1, 4), "+", MB, "=", "10"), a="6 3/4"),
        dict(prompt="Find the missing part.", svg="",
             work=V(M(4, 1, 2), "−", M(1, 1, 3), "−", M(2, 1, 6), "=", "box", fs=32), a="27/6 − 8/6 − 13/6 = 6/6 = 1"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the answer.", svg="", work=V((2, 3), "+", (1, 6), "+", (1, 12), "=", FB_), a="8/12 + 2/12 + 1/12 = 11/12"),
        dict(stars=1, prompt="Find the answer.", svg="", work=V(M(3, 1, 2), "−", M(1, 1, 4), "=", MB), a="2 1/4"),
        dict(stars=1, prompt="Find the answer.", svg="", work=V(M(1, 3, 4), "−", (1, 2), "+", (1, 4), "=", MB, fs=34), a="7/4 − 2/4 + 1/4 = 6/4 = 1 1/2"),
        dict(stars=2, prompt="Circle True or False. Do not calculate. Explain why.", svg=E(M(2, 1, 3), "+", M(3, 1, 4), "=", M(3, 1, 3), "+", M(2, 1, 4), fs=30),
             work=choices(["True", "False"]) + '<p class="frame">Because ___</p>', a="True. Both sides have 5 wholes and 1/3 + 1/4."),
        dict(stars=2, prompt="Find the missing number.", svg="", work=V((2, 5), "+", FB_, "=", M(1, 1, 10)), a="7/10"),
        dict(stars=2, prompt="How much taller is the sunflower?", svg=story(["A sunflower is", M(5, 1, 4), "feet tall."], ["A rose is", M(2, 1, 2), "feet tall."], fs=32),
             work=f'<p class="frame">{BOX} feet</p>', a="21/4 − 10/4 = 11/4 = 2 3/4 feet"),
        dict(stars=3, prompt="How much rope is left?", svg=story(["Ali has", M(3, 1, 2), "m of rope."], ["Ali cuts", (3, 4), "m and", M(1, 1, 8), "m."], fs=32),
             work=True, a="28/8 − 6/8 − 9/8 = 13/8 = 1 5/8 m"),
        dict(stars=3, prompt="How much water is in the pitcher now?", svg=story(["A pitcher has", M(2, 1, 4), "L of water."], ["Mo pours out", (3, 8), "L."], ["Then Mo adds", (1, 2), "L."], fs=32),
             work=True, a="18/8 − 3/8 + 4/8 = 19/8 = 2 3/8 L"),
        dict(stars=2, prompt="Find the answer.", svg="", work=V((1, 2), "+", (1, 3), "+", (1, 6), "=", FB_), a="3/6 + 2/6 + 1/6 = 6/6 = 1"),
        dict(stars=2, prompt="How far does Saad walk in all?", svg=story(["Saad walks", M(1, 1, 2), "km."], ["Then Saad walks", (3, 4), "km."], fs=32),
             work=f'<p class="frame">{BOX} km</p>', a="1 2/4 + 3/4 = 1 5/4 = 2 1/4 km"),
        dict(stars=3, prompt="How much ribbon is left?", svg=story(["Lina has 5 m of ribbon."], ["Lina uses", M(1, 1, 2), "m and", M(2, 1, 4), "m."], fs=32),
             work=True, a="1 2/4 + 2 1/4 = 3 3/4; 5 − 3 3/4 = 1 1/4 m"),
    ],
    exit=[
        dict(prompt="Find the answer.", svg="", work=V((3, 4), "+", M(1, 1, 3), "−", (1, 2), "=", MB, fs=34), a="9/12 + 16/12 − 6/12 = 19/12 = 1 7/12"),
        dict(prompt="How much more water than milk does Noor drink?", svg=story(["Milk:", (1, 5), "cup. Water:", (3, 4), "cup."], fs=30),
             work=f'<p class="frame">{BOX} cup</p>', a="3/4 − 1/5 = 15/20 − 4/20 = 11/20 cup"),
    ],
)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 3 · Step 9 · Multi-step problems"
L["guide_url"] = "https://drive.google.com/file/d/1tavGJ6seHHKO140X_WJmvA5qESKt5taS/view"
L["guide"] = guide(
    one="No new fraction skill: read the whole problem, plan the steps, make the denominators the same, do one step at a time and check the question is answered: “First I ___. Then I ___.”",
    dnm="a multi-step problem is not finished after step 1: re-read the question. Find a common denominator before adding or subtracting.",
    model="A step plan (Step 1, Step 2, Answer) on grid paper; bar models for comparing amounts.",
    avoid="Adding the denominators. Stopping after one step. Converting everything when breaking apart is quicker.",
    strands=["multiply facts", "add fractions (same denominator)", "multiply 4 digits by 1 digit", "mixed to improper"],
    checks=["2/3 + 1/6 = 5/6.", "3 1/4 − 1 1/2 = 1 3/4.", "5/6 − 1/3 = 1/2."],
    gate="if adding fractions with different denominators is not secure, practice 2/3 + 1/6 with fraction strips first (instructional assistant pre-teach).",
    vocab=[("denominator", "the bottom number: the size of the parts"), ("mixed number", "a whole number and a fraction"), ("difference", "how much more or less")],
    words=["“What does the question ask?”", "“What is step 1? What is step 2?”", "“Are the denominators the same?”", "“Have you answered the question?”"],
    routine="Read, underline the question, plan the steps, common denominator, calculate, simplify, check. Choral, partner, alone.",
    route=["5/6 + 1 2/9 − 1/2: denominators to 18; 15/18 + 22/18 − 9/18 = 28/18 = 1 5/9.",
           "Paint: green 2/3 + 3/5 = 19/15; purple 1/4 + 1/6 = 5/12; difference 51/60 = 17/20 L."],
    ido_watch=["<b>Stops after green</b>: “Re-read the question: how much MORE?”", "<b>Adds the denominators</b>: “The parts must be the same size first.”"],
    talk="Partner A says the plan (“First I ___. Then I ___.”), partner B does the steps. Swap.",
    wedo_watch=["<b>4 1/8 − 2 1/2 = 2 3/8</b> (subtracts parts the wrong way): “Can you take 4 eighths from 1 eighth? Exchange a whole.”", "<b>19/9 cups</b>: “Make the denominators the same.”"],
    stuck="Draw a bar model for the amounts, label what you know and put a ? on what you need.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips, the Compare fraction lines tool and grid paper ready.",
    skip="Protect: one common denominator and two-step calculations. Leave the rope and pitcher problems until this is secure.",
    exits=["3/4 + 1 1/3 − 1/2 = 1 7/12. Shows: plans and sequences the steps.", "3/4 − 1/5 = 11/20 cup. Shows: the CCSS word problem with unlike denominators."],
    show="Show Eman's long way and Amir's quick way for 3/4 − 25/100 − 2/9 + 5/36: “Which is quicker? Why?” (3/4 − 25/100 = 1/2 first.)",
    stems="“First I ___. Then I ___. The answer is ___.” · “I changed the denominators to ___.”",
    support="Fraction strips, the Compare fraction lines tool, grid paper, multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "add fractions (same denominator)", "multiply 4 digits by 1 digit", "mixed to improper"],
                             "Multiplication chart for box 1; fraction strips for boxes 2 and 4; place value counters for box 3.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will solve problems with 2 or more steps.",
    point="Each step is a skill we know. We plan the steps, then do them one at a time. To add or subtract, the parts must be the same size, so we find a common denominator first.",
    ell="Pre-teach denominator, mixed number, difference. Underline the question. Frame: “First I ___. Then I ___.”",
    student="“First I add the green paint. Then I find the difference.” Choral, partner, alone.",
    tier2="Give a 2-box plan on the grid: Step 1 and Step 2. Fraction strips to check each step.",
    watch="Students who stop after one step. Response: “Read the question again. Is it answered?”")

fin(L, {
    "prereq": [
        N("We add 2/3 + 1/6.", "Thirds to sixths: 4/6 + 1/6 = 5/6.", ["6 is a multiple of 3.", "2/3 = 4/6.", "4/6 + 1/6 = 5/6."],
          "Frame: “2 thirds is ___ sixths.”", "Fraction strips: thirds and sixths.", "Writing 3/9. Response: “Same size parts first.”", tools=FL([3, 6])),
        N("We subtract mixed numbers.", "3 1/4 − 1 1/2: 13/4 − 6/4 = 7/4 = 1 3/4.", ["Make quarters: 1 1/2 = 1 2/4.", "Exchange: 3 1/4 = 2 5/4.", "2 5/4 − 1 2/4 = 1 3/4."],
          "Frame: “I exchange 1 whole for 4 quarters.”", "Mixed numbers tool.", "Writing 2 1/4. Response: “Can you take 2 quarters from 1 quarter?”", tools=[MIXT(13, 4)]),
        N("We subtract 1/3 from 5/6.", "5/6 − 2/6 = 3/6 = 1/2.", ["1/3 = 2/6.", "5/6 − 2/6 = 3/6.", "Simplify: 1/2."],
          "Frame: “1 third is ___ sixths.”", "Fraction strips.", "Writing 4/3. Response: “Same denominator first.”", tools=FL([3, 6]),
          stuck="Gate: if unlike denominators are not secure, use fraction strips first."),
    ],
    "ido": [
        N("We add and subtract in one calculation.", "Denominators 6, 9 and 2 all go into 18: 15/18 + 22/18 − 9/18 = 28/18 = 1 10/18 = 1 5/9.",
          ["Find a common denominator: 18.", "Change each fraction: 15/18, 22/18, 9/18.", "Add, then subtract: 28/18.", "Convert and simplify: 1 5/9."],
          "Frame: “I changed the denominators to ___.”", "Fraction lines for sixths, ninths, halves.", "Adding the denominators. Response: “Are the parts the same size?”",
          say="“Step 1: same denominators. Step 2: add and subtract.”", student="“The answer is 1 5/9.”", tools=FL([2, 6, 9])),
        N("We compare the green and the purple paint.", "3 steps: green 2/3 + 3/5 = 19/15 L; purple 1/4 + 1/6 = 5/12 L; difference 19/15 − 5/12 = 51/60 = 17/20 L.",
          ["Step 1: green: 10/15 + 9/15 = 19/15.", "Step 2: purple: 3/12 + 2/12 = 5/12.", "Step 3: 76/60 − 25/60 = 51/60.", "Simplify: 17/20 L."],
          "Underline “how much more”. Frame: “First I ___. Then I ___.”", "Bar model: green bar above purple bar, ? for the difference.",
          "Stopping at 19/15. Response: “Is that the answer to the question?”", say="“Plan before you calculate.”", student="“There is 17/20 L more green paint.”",
          tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "green", "value": "1 4/15"}, {"label": "purple", "value": "5/12"}], "diff": "?"}]),
    ],
    "wedo": [
        N("We add milk and water.", "1/5 + 3/4 with denominator 20: 4/20 + 15/20 = 19/20 cup (a CCSS assessment format).",
          ["Common denominator: 20.", "1/5 = 4/20, 3/4 = 15/20.", "Add: 19/20 cup."], "Partners: A finds the denominator, B adds. Frame: “Noor drinks ___ cup.”",
          "Fraction lines for fifths and quarters.", "Writing 4/9 (adds the bottoms). Response: “Same size parts first.”", tools=FL([4, 5])),
        N("We find how much taller plant A is.", "4 1/8 − 2 1/2 = 33/8 − 20/8 = 13/8 = 1 5/8 inches (a CCSS assessment format).",
          ["2 1/2 = 2 4/8.", "Exchange: 4 1/8 = 3 9/8.", "3 9/8 − 2 4/8 = 1 5/8 inches."], "Frame: “Plant A is ___ inches taller.”",
          "Bar model: two bars, ? for the difference.", "Writing 2 3/8. Response: “Can you take 4 eighths from 1 eighth?”", tools=[MIXT(33, 8)]),
        N("We find the missing value.", "10 − 3 1/4 = 6 3/4.", ["The whole is 10.", "Take away 3: 7.", "Take away 1/4: 6 3/4."],
          "Frame: “3 1/4 and ___ make 10.”", "Count on from 3 1/4 to 4, then to 10.", "Writing 7 1/4. Response: “Take away the quarter too.”", tools=[MIXT(27, 4)]),
        N("We find the missing part.", "Sixths: 27/6 − 8/6 − 13/6 = 6/6 = 1.", ["Change to sixths.", "Subtract both parts.", "6/6 = 1."],
          "Frame: “The missing part is ___.”", "Part-whole model with the whole 4 1/2.", "Subtracting only one part. Response: “There are 2 parts to take away.”",
          tools=[{"k": "partwhole", "whole": "4 1/2", "parts": ["1 1/3", "2 1/6", "?"]}]),
    ],
    "youdo": [
        N("Add three fractions.", "Twelfths: 8/12 + 2/12 + 1/12 = 11/12.", ["1. Common denominator: 12.", "2. Change each fraction.", "3. Add: 11/12."],
          "Frame: “I changed the denominators to ___.”", "Fraction strips.", "Writing 4/21. Response: “Same size parts first.”",
          tell="“Find one denominator for all 3.”", tools=FL([3, 6, 12])),
        N("Subtract mixed numbers.", "3 2/4 − 1 1/4 = 2 1/4.", ["1. 1/2 = 2/4.", "2. Wholes: 3 − 1 = 2.", "3. Parts: 2/4 − 1/4 = 1/4."],
          "Frame: “Wholes ___, parts ___.”", "Mixed numbers tool.", "Writing 2 1/2. Response: “Quarters first.”", tell="“Wholes, then parts.”", tools=[MIXT(14, 4)]),
        N("Subtract, then add.", "7/4 − 2/4 + 1/4 = 6/4 = 1 1/2.", ["1. Quarters: 7/4, 2/4, 1/4.", "2. Left to right: 5/4, then 6/4.", "3. 6/4 = 1 2/4 = 1 1/2."],
          "Frame: “First I subtract. Then I add.”", "Fraction strips.", "Adding first then subtracting. Response: “Left to right.”",
          tell="“Work left to right.”", tools=[MIXT(6, 4)]),
        N("Decide true or false without calculating.", "★★ Both sides have the same wholes (2 + 3 and 3 + 2) and the same parts (1/3 + 1/4): true (an assessment format).",
          ["1. Compare the wholes: 5 and 5.", "2. Compare the parts: the same.", "3. Circle True and explain."], "Frame: “It is true because ___.”",
          "Write each side's wholes and parts.", "Calculating every row fully. Response: “Look at the parts first.”",
          tell="“Look for the same numbers.”", tools=FL([2, 4])),
        N("Find the missing fraction.", "★★ 1 1/10 − 2/5 = 11/10 − 4/10 = 7/10.", ["1. Tenths: 2/5 = 4/10.", "2. 1 1/10 = 11/10.", "3. 11 − 4 = 7: 7/10."],
          "Frame: “2 fifths and ___ make 1 1/10.”", "Fraction strips in tenths.", "Writing 7/5. Response: “Tenths.”", tell="“Use the inverse: subtract.”", tools=FL([5, 10])),
        N("Find how much taller the sunflower is.", "★★ 5 1/4 − 2 1/2 = 21/4 − 10/4 = 11/4 = 2 3/4 feet.", ["1. 2 1/2 = 2 2/4.", "2. Exchange: 5 1/4 = 4 5/4.", "3. 4 5/4 − 2 2/4 = 2 3/4."],
          "Frame: “The sunflower is ___ feet taller.”", "Bar model.", "Writing 3 1/4. Response: “Exchange a whole.”", tell="“Difference means subtract.”", tools=[MIXT(21, 4)]),
        N("Find how much rope is left.", "★★★ 2 steps: 28/8 − 6/8 − 9/8 = 13/8 = 1 5/8 m.", ["1. Eighths: 3 1/2 = 28/8, 3/4 = 6/8, 1 1/8 = 9/8.", "2. 28 − 6 − 9 = 13.", "3. 13/8 = 1 5/8 m."],
          "Frame: “First Ali cuts ___. Then ___.”", "Bar model: 3 1/2 with two parts cut.", "Subtracting only one piece. Response: “Ali cuts 2 pieces.”",
          tell="“Work on the grid. Plan 2 steps.”", reveals="Multi-step problem. Skip if overloaded."),
        N("Find the water in the pitcher.", "★★★ 2 steps: 18/8 − 3/8 = 15/8; 15/8 + 4/8 = 19/8 = 2 3/8 L.", ["1. Eighths: 18/8, 3/8, 4/8.", "2. Pour out: 15/8.", "3. Add: 19/8 = 2 3/8 L."],
          "Pre-teach “pours out” (less) and “adds” (more).", "Draw the pitcher level at each step.", "Adding both. Response: “Pours out means less.”",
          tell="“Work on the grid. One step at a time.”", reveals="Multi-step problem. Skip if overloaded."),
        N("Add three fractions.", "★★ Sixths: 3/6 + 2/6 + 1/6 = 6/6 = 1 whole.", ["1. Common denominator: 6.", "2. 1/2 = 3/6, 1/3 = 2/6.", "3. Add: 6/6 = 1."],
          "Frame: “6 sixths make 1 whole.”", "Fraction strips: halves, thirds, sixths under 1 whole.", "Writing 3/11. Response: “Same size parts first.”",
          tell="“Find one denominator for all 3.”", tools=FL([2, 3, 6])),
        N("Find how far Saad walks.", "★★ 1 1/2 + 3/4 = 1 2/4 + 3/4 = 1 5/4 = 2 1/4 km.", ["1. Quarters: 1 1/2 = 1 2/4.", "2. Add the parts: 5/4.", "3. 1 5/4 = 2 1/4 km."],
          "Frame: “Saad walks ___ km in all.”", "Number line in quarters from 0 to 3.", "Writing 1 4/6. Response: “Same size parts first.”",
          tell="“In all means add.”", tools=[MIXT(9, 4), FL([2, 4])[0]]),
        N("Find how much ribbon is left.", "★★★ 2 steps: used 1 1/2 + 2 1/4 = 3 3/4 m; left 5 − 3 3/4 = 1 1/4 m.", ["1. Quarters: 1 2/4 + 2 1/4 = 3 3/4.", "2. 5 − 3 3/4 = 1 1/4 m."],
          "Frame: “First I add the parts used. Then I subtract from 5.”", "Bar model: 5 m whole, 2 parts used, ? left.", "Subtracting only one piece. Response: “Lina uses 2 pieces.”",
          tell="“Work on the grid. Plan 2 steps.”", reveals="Multi-step problem. Skip if overloaded.",
          tools=[{"k": "partwhole", "whole": 5, "parts": ["1 1/2", "2 1/4", "?"]}]),
    ],
    "exit": [
        N("Add and subtract.", "1 7/12.", ["Twelfths.", "Add, then subtract.", "Convert."], "Read the task aloud once.", "No prompting.",
          "Adding the denominators. Note it for tomorrow.", reveals="Sequences the steps with a common denominator."),
        N("Find how much more water.", "3/4 − 1/5 = 11/20 cup.", ["Twentieths.", "Subtract."], "Read the problem aloud once.", "No prompting.",
          "Writing 2/1 or 4/20. Note it for tomorrow.", reveals="CCSS word problem with unlike denominators."),
    ],
})

L["youdo"] = [L["youdo"][i] for i in (0, 1, 2, 3, 4, 5, 8, 9, 6, 7, 10)]   # ★★ before ★★★

# ---------- 26 Nov: Visual / concrete support card on every problem + warm-up guides (QA qw6 part 4)
from lessons import _gd as _gd26
def _S(c, v, s, t, i=None):
    return dict(concrete=c, visual=v, say=s, tools=t, **({"ideas": i} if i else {}))
def _FR(dens, cd, steps, say, tools):
    return _S([f"Take fraction strips for {dens}.", f"Lay {cd} strips under them to match each fraction.", steps],
              [f"Draw bars cut into {cd}.", "Shade each fraction in its own color.", "Count the shaded parts."], say, tools)
SAME = "“The parts must be the same size before we add or take away.”"
_SUP = {
    "prereq": [
        _FR("thirds and sixths", "sixths", "2 thirds = 4 sixths; 4 + 1 = 5 sixths.", SAME, FL([3, 6])),
        _S(["Build 3 1/4 with fraction circles: 3 wholes and 1 quarter.", "Exchange 1 whole for 4 quarters: 2 wholes and 5 quarters.", "Take away 1 whole and 2 quarters: 1 and 3 quarters."],
           ["Draw 3 1/4 as circles.", "Cross out 1 whole and 2 quarters.", "Count what is left."], "“Exchange a whole when the parts are too few.”", [MIXT(13, 4)]),
        _FR("thirds and sixths", "sixths", "5 sixths take away 2 sixths: 3 sixths = 1 half.", SAME, FL([2, 3, 6])),
    ],
    "ido": [
        _FR("sixths, ninths and halves", "eighteenths", "15 + 22 − 9 = 28 eighteenths = 1 and 10 eighteenths = 1 5/9.", "“One denominator for all: 18.”", FL([2, 6, 9])),
        _S(["Fill a green cup with 2 thirds and 3 fifths of water (fraction strips).", "Fill a purple cup with 1 quarter and 1 sixth.", "Line up the strips: the extra green part is the difference."],
           ["Bar model: a green bar and a purple bar.", "Mark the difference with ?.", "Step 1, step 2, step 3 in boxes."], "“Plan the steps: green, purple, then the difference.”",
           [{"k": "barmodel", "mode": "compare", "bars": [{"label": "green", "value": "1 4/15"}, {"label": "purple", "value": "5/12"}], "diff": "?"}, FL([3, 5])]),
    ],
    "wedo": [
        _FR("fifths and quarters", "twentieths", "4 twentieths + 15 twentieths = 19 twentieths cup.", SAME, FL([4, 5])),
        _S(["Lay strips for 4 1/8 and 2 1/2 under each other (2 1/2 = 2 4/8).", "Exchange 1 whole of 4 1/8 for 8 eighths: 3 9/8.", "3 9/8 − 2 4/8 = 1 5/8."],
           ["Bar model: A and B bars, ? for the difference.", "Number line in eighths: count on from 2 1/2 to 4 1/8."], "“How much taller: find the difference.”",
           [MIXT(33, 8), {"k": "numberline", "from": 2, "to": 5, "step": "1/8", "labels": "ends", "marks": ["2 1/2", "4 1/8"]}]),
        _S(["Build 3 1/4 with fraction circles.", "Add 3 quarters: 4. Add 6 wholes: 10."], ["Number line from 3 1/4 to 10: jump to 4 (3 quarters), then to 10 (6).", "6 3/4."],
           "“Count on to 10.”", [{"k": "numberline", "from": 3, "to": 10, "step": "1/4", "labels": "ends", "jumps": [["3 1/4", 4, "3/4"], [4, 10, "6"]]}]),
        _S(["Build 4 1/2 with fraction circles in sixths: 27 sixths.", "Take away 1 1/3 (8 sixths) and 2 1/6 (13 sixths).", "6 sixths are left: 1."], ["Part-whole model: whole 4 1/2, parts 1 1/3, 2 1/6, ?."],
           "“Take away both parts.”", [{"k": "partwhole", "whole": "4 1/2", "parts": ["1 1/3", "2 1/6", "?"]}]),
    ],
    "youdo": [
        _FR("thirds, sixths and twelfths", "twelfths", "8 + 2 + 1 = 11 twelfths.", SAME, FL([3, 6, 12])),
        _S(["Build 3 1/2 with fraction circles in quarters: 3 2/4.", "Take away 1 whole and 1 quarter.", "2 1/4 left."], ["Draw 3 2/4. Cross out 1 1/4."], "“Wholes, then parts.”", [MIXT(14, 4)]),
        _FR("quarters and halves", "quarters", "7 quarters − 2 quarters + 1 quarter = 6 quarters = 1 1/2.", "“Left to right.”", [MIXT(6, 4)]),
        _S(["Build each side with fraction circles.", "Both sides: 5 wholes, 1 third and 1 quarter."], ["Write the wholes and the parts of each side in a table."], "“Same wholes, same parts: equal.”", FL([3, 4])),
        _FR("fifths and tenths", "tenths", "1 1/10 = 11 tenths; 11 − 4 = 7 tenths.", "“Use the inverse: take away.”", FL([5, 10])),
        _S(["Lay strips for 5 1/4 and 2 1/2 (2 2/4) side by side.", "Exchange 1 whole of 5 1/4: 4 5/4.", "4 5/4 − 2 2/4 = 2 3/4."], ["Bar model: 2 bars, ? for the difference."],
           "“Difference: take away.”", [MIXT(21, 4)]),
        _FR("halves, thirds and sixths", "sixths", "3 + 2 + 1 = 6 sixths = 1 whole.", SAME, FL([2, 3, 6])),
        _S(["Walk 1 1/2 laps, then 3 quarters of a lap (or use fraction circles).", "1 2/4 + 3/4 = 1 5/4 = 2 1/4."], ["Number line in quarters: start at 1 1/2, jump 3 quarters."], "“In all: add.”",
           [{"k": "numberline", "from": 0, "to": 3, "step": "1/4", "labels": "ends", "jumps": [["1 1/2", "2 1/4", "3/4"]]}]),
        _S(["Cut a 3 1/2 m paper strip (in eighths). Cut off 3/4 and 1 1/8.", "Count the eighths left: 13 = 1 5/8."], ["Bar model: 3 1/2 whole, 2 parts cut, ? left."], "“Ali cuts 2 pieces.”",
           [{"k": "partwhole", "whole": "3 1/2", "parts": ["3/4", "1 1/8", "?"]}]),
        _S(["Use a pitcher with eighths marked. Fill to 2 1/4 (18 eighths).", "Pour out 3 eighths: 15 eighths. Add 4 eighths: 19 eighths = 2 3/8."], ["Draw the pitcher level at each step."],
           "“Pours out: less. Adds: more.”", [{"k": "jug", "value": 2250, "max": 3000, "step": 250, "unit": "ml"}, MIXT(19, 8)]),
        _S(["Cut a 5 m paper strip in quarters. Cut off 1 1/2 and 2 1/4.", "Count what is left: 1 1/4."], ["Bar model: 5 whole, parts 1 1/2 and 2 1/4, ? left."], "“First add what is used, then take it from 5.”",
           [{"k": "partwhole", "whole": 5, "parts": ["1 1/2", "2 1/4", "?"]}]),
    ],
    "exit": [
        _FR("quarters, thirds and halves", "twelfths", "9 + 16 − 6 = 19 twelfths = 1 7/12.", "“One denominator for all: 12.”", FL([2, 3, 4])),
        _FR("fifths and quarters", "twentieths", "15 twentieths − 4 twentieths = 11 twentieths cup.", "“How much more: take away.”", FL([4, 5])),
    ],
}
for _k, _rows in _SUP.items():
    assert len(_rows) == len(L[_k]), (_k, len(_rows), len(L[_k]))
    for _p, _s in zip(L[_k], _rows):
        _p["guide"] = _p["guide"] + _gd26(support=_s)
L["warm4_guides"] = [
    _gd26(intro="In this box we multiply 12 by 11.", steps=["12 × 10 = 120.", "12 × 1 = 12.", "120 + 12 = 132."], point="11 twelves is 10 twelves and 1 more twelve.",
          ell="Frame: “12 times 11 is ___.”", tier2="Multiplication chart, row 12.", watch="Writing 122. Response: “10 twelves is 120. Add 12.”",
          tools=[{"k": "array", "rows": 11, "cols": 12, "split": 10}],
          support=_S(["Make 11 rows of 12 counters (or 11 strips of 12).", "10 rows: 120. 1 more row: 132."], ["Draw an 11 by 12 array split after 10 rows."], "“10 twelves and 1 twelve.”",
                     [{"k": "array", "rows": 11, "cols": 12}])),
    _gd26(intro="In this box we add 2 fifths and 1 fifth.", steps=["The parts are fifths.", "2 + 1 = 3.", "3 fifths."], point="The parts are the same size, so we count them: the denominator stays 5.",
          ell="Frame: “2 fifths + 1 fifth = ___ fifths.”", tier2="Fraction strip of 5 parts.", watch="Writing 3 tenths. Response: “Are the parts still fifths?”",
          tools=[{"k": "fractionbar", "den": 5, "shaded": 3}],
          support=_S(["Take a strip of 5 parts.", "Shade 2 parts, then 1 more: 3 fifths."], ["Draw a bar of 5 parts. Shade 2 red, 1 blue."], "“Count the fifths.”", [{"k": "fractionbar", "den": 5, "shaded": 3}])),
    _gd26(intro="In this box we multiply 1,236 by 4.", steps=["6 × 4 = 24: write 4, exchange 2 tens.", "3 tens × 4 = 12, + 2 = 14 tens: write 4, exchange 1.", "2 hundreds × 4 = 8, + 1 = 9; 1 thousand × 4 = 4: 4,944."],
          point="We multiply each place by 4 and exchange 10 of a place for 1 of the next.", ell="Frame: “1,236 times 4 is ___.”", tier2="Place value counters: 4 rows of 1,236.",
          watch="Forgetting an exchanged digit (4,924). Response: “Add the exchanged tens.”", tools=[{"k": "column", "op": "x", "a": 1236, "b": 4}],
          support=_S(["Make 1,236 with place value counters 4 times.", "Put the ones together: 24. Exchange 20 ones for 2 tens.", "Do each place: 4,944."],
                     ["Area model: 1,000, 200, 30, 6 across, 4 down.", "4,000 + 800 + 120 + 24 = 4,944."], "“Multiply each place, then add.”",
                     [{"k": "pvchart", "digits": "1,236", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "x", "a": 1236, "b": 4}])),
    _gd26(intro="In this box we write 2 3/4 as an improper fraction.", steps=["1 whole = 4 quarters.", "2 wholes = 8 quarters.", "8 + 3 = 11 quarters."],
          point="Each whole is 4 quarters, so 2 wholes and 3 quarters is 11 quarters.", ell="Frame: “2 and 3 quarters is ___ quarters.”", tier2="Fraction circles in quarters.",
          watch="Writing 9 quarters (2 + 4 + 3). Response: “How many quarters in 2 wholes?”", tools=[MIXT(11, 4)],
          support=_S(["Build 2 3/4 with fraction circles cut in quarters.", "Count all the quarters: 11."], ["Draw 3 circles in quarters. Shade 2 whole and 3 parts. Count: 11."], "“Count the quarters.”", [MIXT(11, 4)])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):
    _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# fractionlines mixedfrac partwhole numberline barmodel (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "array", "rows": 11, "cols": 12, "split": 10}, {"k": "multchart", "col": 12, "hit": [11, 12]}, {"k": "areamodel", "a": 12, "b": 11, "split": "place"}],
        [{"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5", "show": "?", "answer": "3/5"}]}],
        [{"k": "column", "op": "x", "a": 1236, "b": 4}, {"k": "pvchart", "digits": "1,236", "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 1236, "op": "show"}],
        [{"k": "mixedfrac", "num": 11, "den": 4}, {"k": "fractionbar", "den": 4, "shaded": 11, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 4, "labels": "ends", "marks": ["11/4"]}],
    ],
    "prereq": [
        [{"k": "fractionlines", "dens": [3, 6], "to": 2}, {"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 3, "shaded": 2, "bars": 1}],
        [{"k": "mixedfrac", "num": 13, "den": 4}, {"k": "numberline", "from": 0, "to": 4, "den": 4, "labels": "ends", "marks": ["13/4"]}, {"k": "fractionbar", "den": 4, "shaded": 13, "bars": 4}],
        [{"k": "fractionlines", "dens": [3, 6], "to": 2}, {"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 5, "bars": 1}],
    ],
    "ido": [
        [{"k": "fractionlines", "dens": [2, 6, 9], "to": 2}, {"k": "fractionstrips", "dens": [1, 2, 6, 9]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "green", "value": "1 4/15"}, {"label": "purple", "value": "5/12"}], "diff": "?"}, {"k": "barbuilder", "story": "How much more green paint than purple paint?", "target": {"mode": "compare", "bars": [{"label": "green", "value": "1 4/15"}, {"label": "purple", "value": "5/12"}], "diff": "?", "k": "barmodel"}}],
    ],
    "wedo": [
        [{"k": "fractionlines", "dens": [4, 5], "to": 2}, {"k": "fractionstrips", "dens": [1, 4, 5]}],
        [{"k": "mixedfrac", "num": 33, "den": 8}, {"k": "numberline", "from": 2, "to": 5, "step": "1/8", "labels": "ends", "marks": ["2 1/2", "4 1/8"]}, {"k": "fractionbar", "den": 8, "shaded": 33, "bars": 5}],
        [{"k": "mixedfrac", "num": 27, "den": 4}, {"k": "numberline", "from": 3, "to": 10, "step": "1/4", "labels": "ends", "jumps": [["3 1/4", 4, "3/4"], [4, 10, "6"]]}, {"k": "fractionbar", "den": 4, "shaded": 27, "bars": 7}],
        [{"k": "partwhole", "whole": "4 1/2", "parts": ["1 1/3", "2 1/6", "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": "4 1/2", "parts": ["1 1/3", "2 1/6", "?"]}],
    ],
    "youdo": [
        [{"k": "fractionlines", "dens": [3, 6, 12], "to": 2}, {"k": "fractionstrips", "dens": [1, 3, 6, 12]}],
        [{"k": "mixedfrac", "num": 14, "den": 4}, {"k": "numberline", "from": 0, "to": 4, "den": 4, "labels": "ends", "marks": ["14/4"]}, {"k": "fractionbar", "den": 4, "shaded": 14, "bars": 4}],
        [{"k": "mixedfrac", "num": 6, "den": 4}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "labels": "ends", "marks": ["6/4"]}, {"k": "fractionbar", "den": 4, "shaded": 6, "bars": 2}],
        [{"k": "fractionlines", "dens": [2, 4], "to": 2}, {"k": "fractionstrips", "dens": [1, 2, 4]}],
        [{"k": "fractionlines", "dens": [5, 10], "to": 2}, {"k": "fractionstrips", "dens": [1, 5, 10]}],
        [{"k": "mixedfrac", "num": 21, "den": 4}, {"k": "numberline", "from": 0, "to": 6, "den": 4, "labels": "ends", "marks": ["21/4"]}, {"k": "fractionbar", "den": 4, "shaded": 21, "bars": 6}],
        [{"k": "fractionlines", "dens": [2, 3, 6], "to": 2}, {"k": "fractionstrips", "dens": [1, 2, 3, 6]}],
        [{"k": "fractionlines", "dens": [2, 4], "to": 2}, {"k": "mixedfrac", "num": 9, "den": 4}, {"k": "numberline", "from": 0, "to": 3, "step": "1/4", "labels": "ends", "jumps": [["1 1/2", "2 1/4", "3/4"]]}],
        [{"k": "partwhole", "whole": "3 1/2", "parts": ["3/4", "1 1/8", "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": "3 1/2", "parts": ["3/4", "1 1/8", "?"]}],
        [{"k": "mixedfrac", "num": 19, "den": 8}, {"k": "numberline", "from": 0, "to": 3, "den": 8, "labels": "ends", "marks": ["19/8"]}, {"k": "fractionbar", "den": 8, "shaded": 19, "bars": 3}],
        [{"k": "partwhole", "whole": 5, "parts": ["1 1/2", "2 1/4", "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 5, "parts": ["1 1/2", "2 1/4", "?"]}],
    ],
    "exit": [
        [{"k": "fractionlines", "dens": [2, 3, 4], "to": 2}, {"k": "fractionstrips", "dens": [1, 2, 3, 4]}],
        [{"k": "fractionlines", "dens": [4, 5], "to": 2}, {"k": "fractionstrips", "dens": [1, 4, 5]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 11, "cols": 12}, {"k": "multchart", "col": 12, "hit": [11, 12]}),
        ({"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5", "show": "?", "answer": "3/5"}]}),
        ({"k": "pvchart", "digits": "1,236", "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "a": 1236, "b": 4, "split": "place"}),
        ({"k": "fractionbar", "den": 4, "shaded": 11, "bars": 3}, {"k": "mixedfrac", "num": 11, "den": 4}),
    ],
    "prereq": [
        ({"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 3, "shaded": 2, "bars": 1}),
        ({"k": "pvchart", "digits": "4", "cols": ["O"]}, {"k": "fractionbar", "den": 4, "shaded": 13, "bars": 4}),
        ({"k": "fractionstrips", "dens": [1, 2, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 5, "bars": 1}),
    ],
    "ido": [
        ({"k": "fractionstrips", "dens": [1, 2, 6, 9]}, {"k": "fractionlines", "dens": [2, 6, 9], "to": 2}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "green", "value": "1 4/15"}, {"label": "purple", "value": "5/12"}], "diff": "?"}, {"k": "barbuilder", "story": "How much more green paint than purple paint?", "target": {"mode": "compare", "bars": [{"label": "green", "value": "1 4/15"}, {"label": "purple", "value": "5/12"}], "diff": "?", "k": "barmodel"}}),
    ],
    "wedo": [
        ({"k": "fractionstrips", "dens": [1, 4, 5]}, {"k": "fractionlines", "dens": [4, 5], "to": 2}),
        ({"k": "fractionstrips", "dens": [1, 8]}, {"k": "numberline", "from": 2, "to": 5, "step": "1/8", "labels": "ends", "marks": ["2 1/2", "4 1/8"]}),
        ({"k": "fractionbar", "den": 4, "shaded": 27, "bars": 7}, {"k": "numberline", "from": 3, "to": 10, "step": "1/4", "labels": "ends", "jumps": [["3 1/4", 4, "3/4"], [4, 10, "6"]]}),
        ({"k": "partwhole", "whole": "4 1/2", "parts": ["1 1/3", "2 1/6", "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": "4 1/2", "parts": ["1 1/3", "2 1/6", "?"]}),
    ],
    "youdo": [
        ({"k": "fractionstrips", "dens": [1, 3, 6, 12]}, {"k": "fractionlines", "dens": [3, 6, 12], "to": 2}),
        ({"k": "fractionbar", "den": 4, "shaded": 14, "bars": 4}, {"k": "mixedfrac", "num": 14, "den": 4}),
        ({"k": "fractionstrips", "dens": [1, 4]}, {"k": "fractionbar", "den": 4, "shaded": 6, "bars": 2}),
        ({"k": "fractionlines", "dens": [3, 4], "to": 2}, {"k": "fractionlines", "dens": [2, 4], "to": 2}),
        ({"k": "fractionstrips", "dens": [1, 5, 10]}, {"k": "fractionlines", "dens": [5, 10], "to": 2}),
        ({"k": "fractionstrips", "dens": [1, 4]}, {"k": "fractionbar", "den": 4, "shaded": 21, "bars": 6}),
        ({"k": "fractionstrips", "dens": [1, 2, 3, 6]}, {"k": "fractionlines", "dens": [2, 3, 6], "to": 2}),
        ({"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "step": "1/4", "labels": "ends", "jumps": [["1 1/2", "2 1/4", "3/4"]]}),
        ({"k": "partwhole", "whole": "3 1/2", "parts": ["3/4", "1 1/8", "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": "3 1/2", "parts": ["3/4", "1 1/8", "?"]}),
        ({"k": "jug", "value": 2250, "max": 3000, "step": 250, "unit": "ml"}, {"k": "mixedfrac", "num": 19, "den": 8}),
        ({"k": "partwhole", "whole": 5, "parts": ["1 1/2", "2 1/4", "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 5, "parts": ["1 1/2", "2 1/4", "?"]}),
    ],
    "exit": [
        ({"k": "fractionstrips", "dens": [1, 2, 3, 4]}, {"k": "fractionlines", "dens": [2, 3, 4], "to": 2}),
        ({"k": "fractionstrips", "dens": [1, 4, 5]}, {"k": "fractionlines", "dens": [4, 5], "to": 2}),
    ],
})
