"""Grade 5 · Formulae.
Sources: WRM Y6 Spring Block 2 (Algebra) Step 5 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). A formula is a rule with letters and an = sign that links 2 or more amounts (an expression has no =).
Spot the rule in a table, write it in words, then in letters (c = 2s, l = 8s); say what each letter represents; meet
familiar formulae (P = 4t, A = lw); substitute a value to find the other (c = 9h + 3, h = 4: c = 39). Prices are in
Qatari riyals (QR). Pictures are our own: tables and word-to-letter strips. Test formats practised: multiple choice,
"circle all that apply", True / False with "Explain", multi-step problems with their own working grid. Year build yb67."""
from defs._yb67 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, stable)

RT = lambda rule, ins: {"k": "ruletable", "rule": rule, "inputs": ins}
MC = lambda col: {"k": "multchart", "col": col, "upTo": 12}

WARM4 = [
    calc("7 × 9 =", "63", "Multiplication facts", "fluency"),
    Wm(wq("a = 3. Find the value of 5a + 2.") + fr("5a + 2 = {B}"), "17", "a = 3. Find the value of 5a + 2.", "Substitution", "last week"),
    Wm(wq("2 angles are on a straight line. 1 angle is 130°. Find the other angle.") + fr("{B}°"), "50°",
       "2 angles on a straight line. 1 is 130°. Find the other.", "Angles", "last month"),
    calc("3/4 of 12 =", "9", "Fractions of amounts", "last term"),
]

L = dict(
    id="G5_Formulae", warm_h=30, check_h=46,
    tools=["ruletable", "multchart", "counters", "grid"],
    grade="Grade 5",
    title="Formulae",
    ican="I can use a formula. I say what each letter represents, then I substitute.",
    ccss="5.OA.A.2, 6.EE.A.2.C",
    wrm="WRM Year 6 · Spring Block 2 · Step 5",
    prereq=[
        dict(q=wq("a = 10 and b = 4. Find the value.") + fr("3a + b = {B}"), a="34", slide="a = 10 and b = 4. Find 3a + b."),
        dict(q=wq("Find the rule.", stable(["squares", "circles"], [["1", "2"], ["2", "4"], ["3", "6"]])) + fr("circles = squares × {B}"), a="2",
             slide="1 square, 2 circles. 2 squares, 4 circles. What is the rule?"),
        dict(q=wq("A rectangle is 6 cm long and 4 cm wide. Find the area.") + fr("{B} cm²"), a="24 cm²",
             slide="A rectangle is 6 cm by 4 cm. Find the area."),
    ],
    intro=dict(
        vocab=[("formula", "a rule with letters and an = sign"), ("rule", "what we do to one amount to get the other"),
               ("represents", "stands for")],
        svg=stable(["In words", "In letters"], [["legs = 8 × spiders", "l = 8s"]]),
        rule="A formula is a rule with letters and an = sign. Say what each letter represents. Then substitute to find the other amount.",
        stem="In the formula ___, ___ represents ___. To find ___, I substitute ___.",
    ),
    ido=[
        dict(prompt="1 square has 2 circles. s represents squares. c represents circles. Write a formula for c.",
             svg=stable(["s", "c"], [["1", "2"], ["2", "4"], ["3", "6"]]), work=fr("c = {B}"), a="2s (c = 2s)",
             notes="The rule in the table is × 2: circles = 2 × squares. In letters: c = 2s. It works for any number of squares."),
        dict(prompt="A spider has 8 legs. The formula is l = 8s. l represents legs. s represents spiders. Find l when s = 5.",
             work=fr("l = 8 × 5 = {B}"), a="40",
             notes="Say what each letter represents. We know s = 5 spiders. Substitute: l = 8 × 5 = 40 legs."),
        dict(prompt="A bike costs c = 9h + 3 to rent. c represents the cost in QR. h represents hours. Find c when h = 4.",
             work=frs("9 × 4 = {B}", "c = {B} + 3 = {B}"), a="36; 36 + 3 = QR 39",
             notes="Substitute h = 4. 9h is 9 × 4 = 36. Then add 3: c = QR 39. Not 9 + 4 + 3.", multistep=True),
    ],
    wedo=[
        dict(prompt="The perimeter of a square is P = 4t. t represents the side length. Find P when t = 6 cm.", work=fr("P = {B} cm"), a="24 cm"),
        dict(prompt="Circle the formula.", work=mc(["3a + 1", "y = 2x + 5", "4t", "9h + 3"]), a="b) y = 2x + 5 (it has an = sign)"),
        dict(prompt="Sam says: “The formula for spiders is s = 8l.” Test it with 1 spider. Circle True or False.",
             work=TF + fr("1 spider has {B} legs, so l = {B}s."), a="False. 1 spider has 8 legs, so l = 8s."),
        dict(prompt="A phone card costs QR 5. Then it costs QR 2 for each day (d). Write a formula for the cost (c).",
             work=fr("c = {B}"), a="c = 2d + 5"),
    ],
    youdo=[
        dict(stars=1, prompt="l = 8s. Find l when s = 3.", work=fr("l = {B}"), a="24"),
        dict(stars=1, prompt="A = lw. A represents area, l length and w width. Find A when l = 7 cm and w = 3 cm.", work=fr("A = {B} cm²"), a="21 cm²"),
        dict(stars=1, prompt="The formula is c = 2s. Complete the table.", svg=stable(["s", "c"], [["4", None], ["10", None], ["25", None]]),
             a="8 · 20 · 50"),
        dict(stars=2, prompt="An ant has 6 legs. a represents ants. Write a formula for the legs (l).", work=fr("l = {B}"), a="l = 6a"),
        dict(stars=2, prompt="c = 9h + 3. Find c when h = 2.", work=frs("9 × 2 = {B}", "c = {B}"), a="18; 21", multistep=True),
        dict(stars=2, prompt="A school trip costs c = 15p + 50. c is the cost in QR. p represents students. Find c when p = 10.",
             work=frs("15 × 10 = {B}", "c = QR {B}"), a="150; QR 200", multistep=True),
        dict(stars=3, prompt="Max says: “c = 9h + 3. When h = 4, c = 9 + 4 + 3 = 16.” Circle True or False. Explain.",
             work=TF + fr("9h means 9 × h, so c = {B}."), a="False. 9h = 9 × 4 = 36, so c = 39."),
        dict(stars=3, prompt="A square has side t. Circle all the formulae that are right.", work=choices(["P = 4t", "A = t × t", "P = t + 4", "A = 4t"]),
             a="P = 4t and A = t × t"),
    ],
    exit=[
        dict(wide=True, prompt="A taxi costs QR 3. Then it costs QR 2 for each km (k). Write a formula for the cost (c).", work=fr("c = {B}"),
             a="c = 2k + 3"),
        dict(wide=True, prompt="c = 9h + 3. Find c when h = 5.", work=frs("9 × 5 = {B}", "c = {B}"), a="45; 48", multistep=True),
    ],
)
L["student_intro"] = "In this lesson we will use formulae. We say what each letter represents. Then we substitute to find the answer."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, letter cubes for box 2, a 180° bar for box 3 and a 4-part bar for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 2 · Step 5 · Formulae"
L["guide_url"] = "https://drive.google.com/file/d/1hf3FPUmrBJQqTH7Mf7q6vNvtR95Y6hoL/view"
L["guide"] = guide(
    one="A formula is a rule with an = sign that links amounts; we say what each letter represents, then substitute a known value to find the other: “In the formula ___, ___ represents ___. To find ___, I substitute ___.”",
    dnm="a formula has an = sign, an expression does not. 9h + 3 means 9 × h + 3, never 9 + h + 3. Test a formula with 1 (1 spider has 8 legs: l = 8s).",
    model="Table, spot the rule, write it in words, then in letters (legs = 8 × spiders, l = 8s), then substitute.",
    avoid="Naming letters before saying what each one represents; forming or solving equations (later steps); index notation (t²).",
    strands=["multiplication facts (fluency)", "substitution (last week)", "angles (last month)", "fractions of amounts (last term)"],
    checks=["3a + b = 34 when a = 10, b = 4.", "The rule is × 2.", "Area 6 cm × 4 cm = 24 cm²."],
    gate="if a student cannot substitute (last lesson), stop: a formula is no use without it. Rehearse “replace the letter with its value, then calculate”.",
    vocab=[("formula", "a rule with letters and an = sign"), ("rule", "what we do to one amount to get the other"),
           ("represents", "stands for")],
    words=["“What is the rule between these 2 columns?”", "“What does each letter represent? Say it before you use it.”",
           "“Is this a formula or an expression? Where is the = sign?”", "“Which letter do you know? Which can you find?”"],
    routine="Read it. Say what each letter represents. Write the rule. Substitute. Check with 1.",
    route=["Recall substitution: a = 10, b = 4.", "Define formula: a rule with letters and an = sign.", "Table, rule in words, then letters: c = 2s.",
           "Say what each letter represents: l = 8s, l is legs, s is spiders.", "Familiar formulae: P = 4t, A = lw.",
           "Substitute into 2-step formulae: c = 9h + 3."],
    ido_watch=["<b>Writes s = 2c:</b> “Test it: 1 square. How many circles? Which number is bigger?”",
               "<b>Reads 9h + 3 as 9 + 4 + 3:</b> “9h means 9 × h. Multiply first.”"],
    talk="Partner A says what each letter represents. Partner B substitutes and says the answer with its unit.",
    wedo_watch=["<b>Circles 3a + 1:</b> “Where is the = sign? No = sign, no formula.”", "<b>Agrees with Sam:</b> “1 spider: how many legs? So which letter is 8 times bigger?”"],
    stuck="Write the rule in words first (cost = 2 × days + 5), then swap each word for its letter.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Multi-step problems have a grid to work on.",
    skip="Protect: say what each letter represents, substitute into a 1-step formula. Leave 2-step formulae (★★ 5, 6) until 1-step is secure.",
    exits=["c = 2k + 3 (builds a formula from words).", "c = 48 (9 × 5 + 3)."],
    show="Show Sam's “s = 8l”. “Do you agree? Test with 1 spider.” No: 1 spider has 8 legs, so l = 8s.",
    stems="“___ represents ___.” “The rule is ___.” “To find ___, I substitute ___.” “A formula has an = sign.”",
    support="A word-to-letter strip, a substitution table, a multiplication chart, counters.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: formula, rule and represents.",
                      point="A formula is a rule that works for any amount: legs = 8 × spiders for 1 spider, 5 spiders or 100. The letters represent the amounts, so l = 8s says the same rule in fewer words.",
                      ell="Point to each letter and say what it represents: “l represents legs. s represents spiders.” Students echo.",
                      student="“In the formula l = 8s, l represents legs and s represents spiders.” Choral, partner, alone.",
                      tier2="Match word cards (legs, spiders) to letter cards (l, s) before reading the formula.",
                      watch="Students who swap the letters (s = 8l). Response: “Test it with 1 spider.”")

attach(L, {
    "prereq": [
        N("In this problem we substitute 2 letters.", "a = 10 and b = 4: 3 × 10 + 4 = 34.", ["3 × 10 = 30.", "30 + 4 = 34."],
          "Frame: “a is 10 and b is 4.”", "Cover each letter with its value.", "Writing 17 (3 + 10 + 4). Response: “3a means 3 × a.”"),
        N("In this problem we find a rule.", "Each row: circles are 2 times the squares. The rule is × 2.", ["1 to 2, 2 to 4, 3 to 6.", "Each time × 2."],
          "Frame: “The rule is × 2.”", "Counters: 1 square, 2 circles.", "Writing + 1 (only the first row). Response: “Check every row.”",
          tools=[RT("× 2", [1, 2, 3])]),
        N("In this problem we find an area.", "Area of a rectangle = length × width: 6 × 4 = 24 cm².", ["6 × 4 = 24.", "Write cm²."],
          "Frame: “Area = length × width.”", "Squared paper: draw 6 by 4.", "Writing 20 (perimeter). Response: “Area: count the squares inside.”",
          tools=[{"k": "grid", "cols": 6, "rows": 4}]),
    ],
    "ido": [
        N("In this problem we write a formula from a table.", "Each square has 2 circles, so circles = 2 × squares. In letters c = 2s. Test: s = 3, c = 6.",
          ["Find the rule: × 2.", "Say it in words.", "Write c = 2s."], "Frame: “c represents circles. s represents squares.”",
          "Build 1, 2, 3 squares with 2 circles each.", "Writing s = 2c. Response: “Test it: 1 square has how many circles?”",
          say="“What is the rule between these 2 columns?”", tools=[RT("× 2", [1, 2, 3])]),
        N("In this problem we substitute into l = 8s.", "s represents spiders: 5 spiders. l = 8 × 5 = 40 legs.", ["Say what l and s represent.", "s = 5.", "8 × 5 = 40."],
          "Frame: “s represents spiders. l represents legs.”", "Count in 8s 5 times.", "Writing 13 (8 + 5). Response: “8s means 8 × s.”",
          tools=[MC(8)]),
        N("In this problem we use a 2-step formula.", "h = 4 hours. 9h = 9 × 4 = 36. Add 3: c = 39. The 3 is paid once, the 9 every hour.",
          ["9 × 4 = 36.", "36 + 3 = 39.", "c = QR 39."], "Frame: “To find c, I substitute h = 4.”",
          "Cover the + 3. Do 9h first.", "Writing 16 (9 + 4 + 3). Response: “9h means 9 × h.”", tools=[RT("× 9 + 3", [4])]),
    ],
    "wedo": [
        N("In this problem we use P = 4t.", "A square has 4 equal sides: P = 4 × 6 = 24 cm.", ["t = 6.", "4 × 6 = 24.", "Write cm."],
          "Frame: “t represents the side. P = 4 × 6.”", "Draw a square and label each side 6.", "Writing 10 (4 + 6). Response: “4t means 4 × t.”"),
        N("In this problem we find the formula.", "Only y = 2x + 5 has an = sign. The others are expressions.", ["Look for the = sign.", "Circle b)."],
          "Frame: “A formula has an = sign.”", "Highlight every = sign.", "Circling 9h + 3. Response: “Where is the = sign?”"),
        N("In this problem we test Sam's formula.", "1 spider has 8 legs. Legs are 8 times spiders: l = 8s. Sam swapped the letters.",
          ["1 spider: 8 legs.", "So legs = 8 × spiders.", "Circle False."], "Frame: “1 spider has 8 legs, so l = 8s.”",
          "Draw 1 spider with 8 legs.", "Circling True. Response: “Test it with 1 spider.”"),
        N("In this problem we write a formula from words.", "QR 2 each day is 2 × d = 2d. QR 5 once: c = 2d + 5.", ["Each day: 2d.", "Add 5 once.", "c = 2d + 5."],
          "Frame: “cost = 2 × days + 5.”", "Write the rule in words first.", "Writing c = 5d + 2. Response: “Which price is for each day?”"),
    ],
    "youdo": [
        N("In this problem we substitute into l = 8s.", "s = 3 spiders: 8 × 3 = 24 legs.", ["1. Say what s represents.", "2. Write 8 × 3.", "3. 24."],
          "Frame: “l = 8 × 3.”", "Multiplication chart: the 8 column.", "Writing 11 (8 + 3). Response: “8s means 8 × s.”",
          tell="“A number next to a letter means multiply.”", tools=[MC(8)]),
        N("In this problem we use A = lw.", "lw means l × w: 7 × 3 = 21 cm².", ["1. l = 7, w = 3.", "2. 7 × 3 = 21.", "3. Write cm²."],
          "Frame: “A = 7 × 3.”", "Squared paper: draw 7 by 3.", "Writing 10 (7 + 3). Response: “lw means l × w.”",
          tell="“Say what each letter represents first.”", tools=[{"k": "grid", "cols": 7, "rows": 3}]),
        N("In this problem we complete a table.", "c = 2s: 4 gives 8, 10 gives 20, 25 gives 50.", ["1. Read s.", "2. Do 2 × s.", "3. Write c."],
          "Frame: “When s = ___, c = ___.”", "Do row 1 together.", "Writing 6, 12, 27 (s + 2). Response: “2s means 2 × s.”",
          tell="“Use the rule on every row.”", tools=[RT("× 2", [4, 10, 25])]),
        N("In this problem we write a formula.", "6 legs for each ant: legs = 6 × ants, l = 6a. Test: 1 ant, 6 legs.",
          ["1. Say it in words.", "2. Swap words for letters.", "3. Test with 1 ant."], "Frame: “legs = 6 × ants.”",
          "Draw 2 ants: 12 legs.", "Writing a = 6l. Response: “Test it with 1 ant.”", tell="“Test your formula with 1.”"),
        N("In this problem we use a 2-step formula.", "h = 2: 9 × 2 = 18, then + 3 = 21.", ["1. 9 × 2 = 18.", "2. 18 + 3 = 21."],
          "Frame: “9h is ___. c is ___.”", "Cover the + 3 first.", "Writing 14 (9 + 2 + 3). Response: “9h means 9 × h.”",
          tell="“Multiply first, then add.”", tools=[RT("× 9 + 3", [2])]),
        N("In this problem we use a cost formula.", "p = 10: 15 × 10 = 150. Add the QR 50 paid once: QR 200.", ["1. 15 × 10 = 150.", "2. 150 + 50 = 200.", "3. QR 200."],
          "Frame: “c = 15 × 10 + 50.”", "Use the grid to write each step.", "Writing 75 (15 + 10 + 50). Response: “15p means 15 × p.”",
          tell="“Write each step on the grid.”"),
        N("In this problem we find Max's mistake.", "9h means 9 × h, not 9 + h. 9 × 4 = 36, 36 + 3 = 39.", ["1. 9 × 4 = 36.", "2. 36 + 3 = 39.", "3. Circle False."],
          "Frame: “9h means 9 × h, so c = 39.”", "Show 4 groups of 9 counters.", "Circling True. Response: “Is 9h the same as 9 + h?”",
          tell="“Check what 9h means.”", reveals="Knows 9h means multiply."),
        N("In this problem we circle all the right formulae.", "4 equal sides: P = 4t. Area is side × side: A = t × t. P = t + 4 and A = 4t are wrong.",
          ["1. Draw a square, label each side t.", "2. Add the sides: 4t.", "3. Area: t × t."], "Frame: “Perimeter is ___. Area is ___.”",
          "Test with t = 3: P = 12, A = 9.", "Circling A = 4t. Response: “Test it: t = 3. Is the area 12?”",
          tell="“Test each one with t = 3.”", reveals="Knows perimeter and area formulae."),
    ],
    "exit": [
        N("In this problem we write a formula.", "QR 2 for each km: 2k. QR 3 once: c = 2k + 3.", ["2 × k.", "+ 3."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing c = 3k + 2. Note it.", reveals="Builds a formula from words."),
        N("In this problem we substitute into a formula.", "9 × 5 = 45. 45 + 3 = 48.", ["9 × 5 = 45.", "45 + 3 = 48."], "Read the question aloud.",
          "Read aloud.", "Writing 17 (9 + 5 + 3). Note it.", reveals="Substitutes into a 2-step formula."),
    ],
})
