"""Grade 5 · Formulas.
Sources: WRM Y6 Spring Block 2 (Algebra) Step 5 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). A formula is a rule with letters and an = sign that links 2 or more amounts (an expression has no =).
Spot the rule in a table, write it in words, then in letters (c = 2s, l = 8s); say what each letter represents; meet
familiar formulas (P = 4t, A = lw); substitute a value to find the other (c = 9h + 3, h = 4: c = 39). Prices are in
Qatari riyals (QR). Pictures are our own: tables and word-to-letter strips. Test formats practiced: multiple choice,
"circle all that apply", True / False with "Explain", multi-step problems with their own working grid. Year build yb67."""
from defs._yb67 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, stable)

RT = lambda rule, ins: {"k": "ruletable", "rule": rule, "inputs": ins}
MC = lambda col: {"k": "multchart", "col": col, "upTo": 12}

WARM4 = [
    calc("7 × 9 =", "63", "Multiplication facts", "fluency"),
    Wm(wq("Round 6,482 to the nearest 100.") + fr("{B}"), "6,500", "Round 6,482 to the nearest 100.", "Rounding", "last year"),
    Wm(wq("2 angles are on a straight line. 1 angle is 130°. Find the other angle.") + fr("{B}°"), "50°",
       "2 angles on a straight line. 1 is 130°. Find the other.", "Angles", "last month"),
    dict(calc("3/4 of 12 =", "9", "Fractions of amounts", "last term"), slide="3 quarters of 12 = ___"),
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
        dict(q=wq("Find the rule.", stable(["squares", "circles"], [["1", "2"], ["2", "4"], ["3", "6"]])) + fr("Rule: × {B}"), a="× 2",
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
             svg=stable(["s", "c"], [["1", "2"], ["2", "4"], ["3", "6"]]), work=fr("c = {B}"), a="2s",
             notes="The rule in the table is × 2: circles = 2 × squares. In letters: c = 2s. It works for any number of squares."),
        dict(prompt="A spider has 8 legs. The formula is l = 8s. l represents legs. s represents spiders. Find l when s = 5.",
             work=fr("l = 8 × 5 = {B}"), a="40",
             notes="Say what each letter represents. We know s = 5 spiders. Substitute: l = 8 × 5 = 40 legs."),
        dict(prompt="A bike costs c = 9h + 3 to rent. c represents the cost in QR. h represents hours. Find c when h = 4.",
             work=frs("9 × 4 = {B}", "c = QR {B}"), a="36; QR 39",
             notes="Substitute h = 4. 9h is 9 × 4 = 36. Then add 3: c = QR 39. Not 9 + 4 + 3.", multistep=True),
    ],
    wedo=[
        dict(prompt="The perimeter of a square is P = 4t. t represents the side length. Find P when t = 6 cm.", work=fr("P = {B} cm"), a="24 cm"),
        dict(prompt="Circle the formula.", work=mc(["3a + 1", "y = 2x + 5", "4t", "9h + 3"]), a="b) y = 2x + 5 (it has an = sign)"),
        dict(prompt="Saad says: “The formula for spiders is s = 8l.” Test it with 1 spider. Circle True or False.",
             work=TF + frs("1 spider: {B} legs", "l = {B}s"), a="False. 1 spider has 8 legs, so l = 8s."),
        dict(prompt="A phone card costs QR 5. Then it costs QR 2 for each day (d). Write a formula for the cost (c).",
             work=fr("c = {B}"), a="2d + 5"),
    ],
    youdo=[
        dict(stars=1, prompt="l = 8s. Find l when s = 3.", work=fr("l = {B}"), a="24"),
        dict(stars=1, prompt="A = lw. A represents area, l length and w width. Find A when l = 7 cm and w = 3 cm.", work=fr("A = {B} cm²"), a="21 cm²"),
        dict(stars=1, prompt="The formula is c = 2s. Complete the table.", svg=stable(["s", "c"], [["4", None], ["10", None], ["25", None]]),
             a="8; 20; 50"),
        dict(stars=2, prompt="An ant has 6 legs. a represents ants. Write a formula for the legs (l).", work=fr("l = {B}"), a="6a"),
        dict(stars=2, prompt="c = 9h + 3. Find c when h = 2.", work=frs("9 × 2 = {B}", "c = {B}"), a="18; 21", multistep=True),
        dict(stars=2, prompt="A school trip costs c = 5p + 20. c is the cost in QR. p represents students. Find c when p = 10.",
             work=frs("5 × 10 = {B}", "c = QR {B}"), a="50; QR 70", multistep=True),
        dict(stars=3, prompt="Majid says: “c = 9h + 3. When h = 4, c = 9 + 4 + 3 = 16.” Circle True or False. Explain.",
             work=TF + fr("9h means 9 × h, so c = {B}."), a="39; False: 9 times 4 is 36, then add 3"),
        dict(stars=3, prompt="A square has side t. Circle all the formulas that are right.", work=choices(["P = 4t", "A = t × t", "P = t + 4", "A = 4t"]),
             a="P = 4t and A = t × t"),
    ],
    exit=[
        dict(wide=True, prompt="A taxi costs QR 3. Then it costs QR 2 for each km (k). Write a formula for the cost (c).", work=fr("c = {B}"),
             a="2k + 3"),
        dict(wide=True, prompt="c = 9h + 3. Find c when h = 5.", work=frs("9 × 5 = {B}", "c = {B}"), a="45; 48", multistep=True),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
L["youdo"] += [
    dict(stars=1, extra=True, prompt="w = 4c. w represents wheels. c represents cars. Find w when c = 6.", work=fr("w = {B}"), a="24"),
    dict(stars=1, extra=True, prompt="The perimeter of a square is P = 4t. t represents the side length. Find P when t = 9 cm.", work=fr("P = {B} cm"), a="36 cm"),
    dict(stars=2, extra=True, prompt="A bicycle has 2 wheels. b represents bicycles. Write a formula for the wheels (w).", work=fr("w = {B}"), a="2b"),
    dict(stars=2, extra=True, prompt="c = 4d + 6. Find c when d = 5.", work=frs("4 × 5 = {B}", "c = {B}"), a="20; 26", multistep=True),
    dict(stars=3, extra=True, prompt="A gym costs QR 10 to join. Then it costs QR 3 for each visit (v). Write a formula for the cost (c). Then find c when v = 8.",
         work=frs("c = {B}", "c = QR {B}"), a="3v + 10; QR 34", multistep=True),
]
L["student_intro"] = "In this lesson we will use formulas. We say what each letter represents. Then we substitute to find the answer."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a number line from 6,400 to 6,500 for box 2, a 180° bar for box 3 and a 4-part bar for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 2 · Step 5 · Formulas"
L["guide_url"] = "https://drive.google.com/file/d/1hf3FPUmrBJQqTH7Mf7q6vNvtR95Y6hoL/view"
L["guide"] = guide(
    one="A formula is a rule with an = sign that links amounts; we say what each letter represents, then substitute a known value to find the other: “In the formula ___, ___ represents ___. To find ___, I substitute ___.”",
    dnm="a formula has an = sign, an expression does not. 9h + 3 means 9 × h + 3, never 9 + h + 3. Test a formula with 1 (1 spider has 8 legs: l = 8s).",
    model="Table, spot the rule, write it in words, then in letters (legs = 8 × spiders, l = 8s), then substitute.",
    avoid="Naming letters before saying what each one represents; forming or solving equations (later steps); index notation (t²).",
    strands=["multiplication facts (fluency)", "rounding (last year)", "angles (last month)", "fractions of amounts (last term)"],
    checks=["3a + b = 34 when a = 10, b = 4.", "The rule is × 2.", "Area 6 cm × 4 cm = 24 cm²."],
    gate="if a student cannot substitute (last lesson), stop: a formula is no use without it. Rehearse “replace the letter with its value, then calculate”.",
    vocab=[("formula", "a rule with letters and an = sign"), ("rule", "what we do to one amount to get the other"),
           ("represents", "stands for")],
    words=["“What is the rule between these 2 columns?”", "“What does each letter represent? Say it before you use it.”",
           "“Is this a formula or an expression? Where is the = sign?”", "“Which letter do you know? Which can you find?”"],
    routine="Read it. Say what each letter represents. Write the rule. Substitute. Check with 1.",
    route=["Recall substitution: a = 10, b = 4.", "Define formula: a rule with letters and an = sign.", "Table, rule in words, then letters: c = 2s.",
           "Say what each letter represents: l = 8s, l is legs, s is spiders.", "Familiar formulas: P = 4t, A = lw.",
           "Substitute into 2-step formulas: c = 9h + 3."],
    ido_watch=["<b>Writes s = 2c:</b> “Test it: 1 square. How many circles? Which number is bigger?”",
               "<b>Reads 9h + 3 as 9 + 4 + 3:</b> “9h means 9 × h. Multiply first.”"],
    talk="Partner A says what each letter represents. Partner B substitutes and says the answer with its unit.",
    wedo_watch=["<b>Circles 3a + 1:</b> “Where is the = sign? No = sign, no formula.”", "<b>Agrees with Saad:</b> “1 spider: how many legs? So which letter is 8 times bigger?”"],
    stuck="Write the rule in words first (cost = 2 × days + 5), then swap each word for its letter.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Multi-step problems have a grid to work on.",
    skip="Protect: say what each letter represents, substitute into a 1-step formula. Leave 2-step formulas (★★ 5, 6) until 1-step is secure.",
    exits=["c = 2k + 3 (builds a formula from words).", "c = 48 (9 × 5 + 3)."],
    show="Show Saad's “s = 8l”. “Do you agree? Test with 1 spider.” No: 1 spider has 8 legs, so l = 8s.",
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
        N("In this problem we test Saad's formula.", "1 spider has 8 legs. Legs are 8 times spiders: l = 8s. Saad swapped the letters.",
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
        N("In this problem we use a cost formula.", "p = 10: 5 × 10 = 50. Add the QR 20 paid once: QR 70.", ["1. 5 × 10 = 50.", "2. 50 + 20 = 70.", "3. QR 70."],
          "Frame: “c = 5 × 10 + 20.”", "Use the grid to write each step.", "Writing 35 (5 + 10 + 20). Response: “5p means 5 × p.”",
          tell="“Write each step on the grid.”"),
        N("In this problem we find Majid's mistake.", "9h means 9 × h, not 9 + h. 9 × 4 = 36, 36 + 3 = 39.", ["1. 9 × 4 = 36.", "2. 36 + 3 = 39.", "3. Circle False."],
          "Frame: “9h means 9 × h, so c = 39.”", "Show 4 groups of 9 counters.", "Circling True. Response: “Is 9h the same as 9 + h?”",
          tell="“Check what 9h means.”", reveals="Knows 9h means multiply."),
        N("In this problem we circle all the right formulas.", "4 equal sides: P = 4t. Area is side × side: A = t × t. P = t + 4 and A = 4t are wrong.",
          ["1. Draw a square, label each side t.", "2. Add the sides: 4t.", "3. Area: t × t."], "Frame: “Perimeter is ___. Area is ___.”",
          "Test with t = 3: P = 12, A = 9.", "Circling A = 4t. Response: “Test it: t = 3. Is the area 12?”",
          tell="“Test each one with t = 3.”", reveals="Knows perimeter and area formulas."),
        N("In this problem we substitute into w = 4c.", "c = 6 cars: 4 × 6 = 24 wheels.", ["1. Say what c represents.", "2. Write 4 × 6.", "3. 24."],
          "Frame: “w = 4 × 6.”", "Multiplication chart: the 4 column.", "Writing 10 (4 + 6). Response: “4c means 4 × c.”",
          tell="“A number next to a letter means multiply.”", tools=[MC(4)]),
        N("In this problem we use P = 4t.", "A square has 4 equal sides: P = 4 × 9 = 36 cm.", ["1. t = 9.", "2. 4 × 9 = 36.", "3. Write cm."],
          "Frame: “t represents the side. P = 4 × 9.”", "Draw a square and label each side 9.", "Writing 13 (4 + 9). Response: “4t means 4 × t.”",
          tell="“Say what each letter represents first.”", tools=[MC(4)]),
        N("In this problem we write a formula.", "2 wheels for each bicycle: wheels = 2 × bicycles, w = 2b. Test: 1 bicycle, 2 wheels.",
          ["1. Say it in words.", "2. Swap words for letters.", "3. Test with 1 bicycle."], "Frame: “wheels = 2 × bicycles.”",
          "Draw 3 bicycles: 6 wheels.", "Writing b = 2w. Response: “Test it with 1 bicycle.”", tell="“Test your formula with 1.”"),
        N("In this problem we use a 2-step formula.", "d = 5: 4 × 5 = 20, then + 6 = 26.", ["1. 4 × 5 = 20.", "2. 20 + 6 = 26."],
          "Frame: “4d is ___. c is ___.”", "Cover the + 6 first.", "Writing 15 (4 + 5 + 6). Response: “4d means 4 × d.”",
          tell="“Multiply first, then add.”", tools=[RT("× 4 + 6", [5])]),
        N("In this problem we write a formula, then substitute.", "QR 3 each visit is 3v. QR 10 once: c = 3v + 10. v = 8: 3 × 8 = 24, 24 + 10 = QR 34.",
          ["1. Each visit: 3v.", "2. Add 10 once: c = 3v + 10.", "3. 3 × 8 = 24.", "4. 24 + 10 = 34."], "Frame: “cost = 3 × visits + 10.”",
          "Write the rule in words first. Use the grid for each step.", "Writing c = 10v + 3. Response: “Which price is for each visit?”",
          tell="“Write the formula first. Then substitute.”", reveals="Builds a formula from words and substitutes into it.", tools=[RT("× 3 + 10", [1, 2, 8])]),
    ],
    "exit": [
        N("In this problem we write a formula.", "QR 2 for each km: 2k. QR 3 once: c = 2k + 3.", ["2 × k.", "+ 3."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing c = 3k + 2. Note it.", reveals="Builds a formula from words."),
        N("In this problem we substitute into a formula.", "9 × 5 = 45. 45 + 3 = 48.", ["9 × 5 = 45.", "45 + 3 = 48."], "Read the question aloud.",
          "Read aloud.", "Writing 17 (9 + 5 + 3). Note it.", reveals="Substitutes into a 2-step formula."),
    ],
})


# ---- 26 Nov additions: support card on every problem, warm-up guides, tools pre-loaded with each problem's numbers ----
from lessons import _gd as _gdl


def SC(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards, warm):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = getattr(g, "kw", None)
            if kw is not None:
                kw = dict(kw, support=s); kw.setdefault("tools", s["tools"])
                g2 = type(g)(_gdl(**kw)); g2.kw = kw; p["guide"] = g2
            else:
                p["guide"] = ("" if "gtools" in g else _gdl(tools=s["tools"])) + g + _gdl(support=s)
    assert len(warm) == 4
    L["warm4_guides"] = [_gdl(**w) for w in warm]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

def _sub(form, k, v, mul, add, ans, what):
    """substitute: form 'c = 9h + 3', letter k = v; mul × v + add = ans"""
    t = [{"k": "ruletable", "rule": f"× {mul}" + (f" + {add}" if add else ""), "inputs": [1, 2, v]}]
    if mul * v <= 144: t.append({"k": "equalgroups", "groups": v, "each": mul, "item": what})
    return SC([f"Make {v} groups of {mul} counters ({k} = {v}).", f"Count them: {mul * v}." + (f" Put {add} more counters to the side, once: {ans}." if add else "")],
              [f"Bar model: {v} equal parts of {mul}" + (f", then 1 part of {add}." if add else "."), f"{form}: {mul} × {v}" + (f" + {add}" if add else "") + f" = {ans}."],
              f"“{mul}{k} means {mul} groups of {k}: multiply. {'The ' + str(add) + ' is added once.' if add else ''}”".replace(" ”", "”"), t)
def _write(words, form, unit_each, fixed, k):
    return SC([f"Act it out with play money or counters: {unit_each} for every {k}, " + (f"plus {fixed} once." if fixed else "nothing else."),
               f"Try {k} = 1, 2, 3 and make a table.", "Look at the table: what do we always do?"],
              [f"Table of {k} and the total.", f"In words: {words}. In letters: {form}."], "“Test your formula with 1. Does it give the right amount?”",
              [{"k": "ruletable", "rule": f"× {unit_each}" + (f" + {fixed}" if fixed else ""), "inputs": [1, 2, 3]}])
_support(L, {
    "prereq": [_sub("3a + b", "a", 10, 3, 4, 34, "counters"),
               SC(["Build it: 1 square card with 2 circle counters, then 2 squares with 4, then 3 with 6.", "Each square always has 2 circles."], ["Table of squares and circles: each row × 2."],
                  "“The rule is what we do every time.”", [RT("× 2", [1, 2, 3])]),
               SC(["Cover a 6 cm by 4 cm card with 1 cm squares.", "4 rows of 6: 24."], ["Draw a 6 by 4 array: 24 cm²."], "“Area = length × width counts the squares.”",
                  [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}])],
    "ido": [SC(["Build 1, 2, 3 squares with 2 circles each.", "Count circles: 2, 4, 6. Circles are always 2 times squares."], ["Table s and c: c = 2 × s.", "Write c = 2s."],
               "“The letter stands for any number of squares. The rule works for all of them.”", [RT("× 2", [1, 2, 3])]),
            _sub("l = 8s", "s", 5, 8, 0, 40, "legs"), _sub("c = 9h + 3", "h", 4, 9, 3, 39, "riyals")],
    "wedo": [SC(["Make a square with 4 sticks, each 6 cm.", "Add the 4 sides: 6 + 6 + 6 + 6 = 24."], ["Draw the square; label each side 6.", "P = 4 × 6 = 24 cm."], "“4t means 4 sides of t.”",
                [{"k": "equalgroups", "groups": 4, "each": 6}, {"k": "grid", "cols": 8, "rows": 8}]),
             SC(["Cards: 3a + 1, y = 2x + 5, 4t, 9h + 3.", "Sort: has an = sign / no = sign."], ["Highlight every = sign.", "Only y = 2x + 5 links 2 amounts."], "“A formula links 2 amounts with =.”",
                [{"k": "ruletable", "rule": "× 2 + 5", "inputs": [1, 2, 3]}]),
             SC(["Draw 1 spider; count its legs: 8.", "Test Saad: s = 8l with l = 8 gives 64 spiders. That is wrong."], ["Table: spiders 1, 2; legs 8, 16.", "Legs = 8 × spiders: l = 8s."],
                "“Test a formula with 1. Does it match the picture?”", [RT("× 8", [1, 2, 3])]),
             _write("cost = 2 × days + 5", "c = 2d + 5", 2, 5, "d")],
    "youdo": [_sub("l = 8s", "s", 3, 8, 0, 24, "legs"),
              SC(["Cover a 7 by 3 rectangle with squares.", "3 rows of 7: 21."], ["Array 3 by 7: 21 cm².", "A = l × w = 7 × 3."], "“lw means l times w.”",
                 [{"k": "array", "rows": 3, "cols": 7, "showTotal": True}]),
              SC(["Counters: 4 groups of 2, then 10 groups of 2, then 25 groups of 2.", "Count: 8, 20, 50."], ["Table: s = 4, 10, 25; c = 2 × s."], "“Use the same rule on every row.”",
                 [RT("× 2", [4, 10, 25])]),
              _write("legs = 6 × ants", "l = 6a", 6, 0, "a"), _sub("c = 9h + 3", "h", 2, 9, 3, 21, "riyals"), _sub("c = 5p + 20", "p", 10, 5, 20, 70, "riyals"),
              _sub("c = 9h + 3", "h", 4, 9, 3, 39, "riyals"),
              SC(["Make a square with 4 sticks of 3 cm (t = 3).", "Count around: 12. Fill it with squares: 9.", "Test each card with t = 3."],
                 ["Draw the 3 by 3 square.", "P = 4 × 3 = 12; A = 3 × 3 = 9. P = t + 4 gives 7 and A = 4t gives 12: wrong."], "“Test every formula with a number.”",
                 [{"k": "array", "rows": 3, "cols": 3, "showTotal": True}]),
              _sub("w = 4c", "c", 6, 4, 0, 24, "wheels"),
              SC(["Make a square with 4 sticks, each 9 cm.", "Add the 4 sides: 9 + 9 + 9 + 9 = 36."], ["Draw the square; label each side 9.", "P = 4 × 9 = 36 cm."], "“4t means 4 sides of t.”",
                 [{"k": "equalgroups", "groups": 4, "each": 9}, {"k": "grid", "cols": 9, "rows": 9}]),
              _write("wheels = 2 × bicycles", "w = 2b", 2, 0, "b"), _sub("c = 4d + 6", "d", 5, 4, 6, 26, "counters"),
              _write("cost = 3 × visits + 10", "c = 3v + 10", 3, 10, "v")],
    "exit": [_write("cost = 2 × km + 3", "c = 2k + 3", 2, 3, "k"), _sub("c = 9h + 3", "h", 5, 9, 3, 48, "riyals")],
}, [
    dict(intro="In this box we multiply 7 by 9.", point="7 × 9 is 7 × 10 take away 7: 70 − 7 = 63.", steps=["7 × 10 = 70.", "70 − 7 = 63."],
         ell="Frame: “7 times 9 is ___.”", tier2="Multiplication chart: the 9 column.", watch="Saying 56 or 72. Response: “7 tens, take one 7 away.”",
         tools=[{"k": "array", "rows": 7, "cols": 9, "showTotal": True}],
         support=SC(["Make 7 rows of 10 cubes. Take 1 off each row.", "Count: 63."], ["Draw a 7 by 10 array. Cross out the last column.", "70 − 7 = 63."], "“9 is 1 less than 10.”",
                    [{"k": "array", "rows": 7, "cols": 9, "showTotal": True}])),
    dict(intro="In this box we round to the nearest hundred.", point="6,482 is between 6,400 and 6,500. 82 is past the halfway 50, so it is nearer 6,500.",
         steps=["Find the hundreds on each side: 6,400 and 6,500.", "Halfway is 6,450.", "6,482 is past halfway: 6,500."], ell="Frame: “6,482 rounds to ___.”",
         tier2="Number line 6,400 to 6,500.", watch="Writing 6,400 or 6,480. Response: “Which hundred is it nearer?”",
         tools=[{"k": "numberline", "from": 6400, "to": 6500, "step": 10, "labels": [6400, 6450, 6500], "marks": [6482]}],
         support=SC(["Show 6,482 with place value counters.", "Is 8 tens more than 5 tens? Yes: it is nearer 6,500."], ["Number line 6,400 to 6,500 with 6,450 halfway.", "Mark 6,482: closer to 6,500."],
                    "“We round to the nearest hundred: the closer one.”", [{"k": "numberline", "from": 6400, "to": 6500, "step": 10, "labels": [6400, 6450, 6500], "marks": [6482]}])),
    dict(intro="In this box we find an angle on a straight line.", point="A straight line is a half turn, 180°: 180 − 130 = 50°.", steps=["Angles on a line add to 180°.", "180 − 130 = 50."],
         ell="Frame: “The other angle is ___°.”", tier2="A 180° bar.", watch="Writing 230 (used 360). Response: “Straight line: 180.”",
         tools=[{"k": "angle", "deg": 180, "split": 130}],
         support=SC(["Lay a ruler: a straight line.", "Open an angle maker to 130° on it. The rest of the line is 50°."], ["Bar of 180 split into 130 and ?.", "? = 50."], "“A straight line is 180°.”",
                    [{"k": "angle", "deg": 180, "split": 130}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [130, "?"]}])),
    dict(intro="In this box we find 3 quarters of 12.", point="1 quarter of 12 is 3, so 3 quarters is 9.", steps=["12 ÷ 4 = 3.", "3 × 3 = 9."],
         ell="Frame: “3 quarters of 12 is ___.”", tier2="12 counters in 4 cups.", watch="Writing 3 (only 1 quarter). Response: “How many quarters?”",
         tools=[{"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": 3}],
         support=SC(["Share 12 counters into 4 cups: 3 each.", "Take 3 cups: 9."], ["Bar of 12 in 4 parts. Shade 3 parts: 9."], "“Quarters: 4 equal parts. We take 3 of them.”",
                    [{"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Formulas with letters are Grade 6 (6.EE.A.2c)."
