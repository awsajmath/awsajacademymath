"""Grade 5 · Substitution.
Sources: WRM Y6 Spring Block 2 (Algebra) Step 4 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Substitute = replace the letter with its value, then calculate. A cube stands for a letter (cube = a);
3a means 3 × a, so we multiply first, then add. The same expression has a different value when the letter's value
changes (a table of values); then 2 letters (2b − a). The letter's value is GIVEN, never its place in the alphabet.
Pictures are our own: letter cubes and counters, substitution tables. Test formats practised: multiple choice,
"circle all that apply", True / False with "Explain", multi-step problems with their own working grid. Year build yb67."""
from defs._yb67 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, cq, xcubes, stable)

RT = lambda rule, ins: {"k": "ruletable", "rule": rule, "inputs": ins}
CT = lambda n: {"k": "counters", "n": n, "color": "yellow"}
MC = lambda col: {"k": "multchart", "col": col, "upTo": 12}

WARM4 = [
    calc("6 × 8 =", "48", "Multiplication facts", "fluency"),
    Wm(wq("For every 1 red bead there are 4 blue beads. There are 3 red beads.") + fr("{B} blue beads"), "12",
       "For every 1 red bead there are 4 blue beads. 3 red beads: how many blue?", "Ratio", "last week"),
    Wm(wq("A rectangle is 7 cm long and 5 cm wide. Find the area.") + fr("Area = {B} cm²"), "35 cm²",
       "A rectangle is 7 cm long and 5 cm wide. Find the area.", "Area", "last month"),
    calc("0.4 + 0.35 =", "0.75", "Add decimals", "last term"),
]

L = dict(
    id="G5_Substitution", warm_h=30, check_h=46,
    tools=["ruletable", "counters", "multchart", "grid"],
    grade="Grade 5",
    title="Substitution",
    ican="I can substitute a number for a letter. Then I find the value.",
    ccss="5.OA.A.2, 6.EE.A.2.C",
    wrm="WRM Year 6 · Spring Block 2 · Step 4",
    prereq=[
        dict(q=wq("Each cube is worth 5. Find the total.", xcubes(3, letter="5")) + fr("{B}"), a="15",
             slide="Each cube is worth 5. What are 3 cubes worth?"),
        dict(q=wq("Circle what 4x means.") + mc(["4 + x", "4 × x", "44"]), a="b) 4 × x", slide="What does 4x mean? 4 + x, 4 × x or 44?"),
        calc("3 × 5 + 1 =", "16", "Multiply first", "check"),
    ],
    intro=dict(
        vocab=[("substitute", "put the value in place of the letter"), ("expression", "numbers and letters with no = sign, like 3a + 1"),
               ("value", "the number a letter stands for")],
        svg=stable(["Expression", "a", "Substitute", "Value"], [["3a + 1", "5", "3 × 5 + 1", "16"]]),
        rule="To substitute, cover the letter and write its value. Then calculate. 3a means 3 × a: multiply first, then add.",
        stem="When a = ___, 3a + 1 = 3 × ___ + 1 = ___.",
    ),
    ido=[
        dict(prompt="a = 5. Find the value of 2a + 1.", svg=xcubes(2, 1, letter="a"), work=fr("2 × 5 + 1 = {B}"), a="11",
             notes="Each cube is a. a = 5, so each cube is worth 5. 2 cubes are 10, and 1 counter: 11."),
        dict(prompt="x = 10. Find the value of each expression.", work=frs("x + 4 = {B}", "2x + 1 = {B}"), a="14; 21",
             notes="Cover x, write 10. 10 + 4 = 14. 2x means 2 × 10 = 20, then + 1: 21."),
        dict(prompt="t = 5 and g = 6. Find the value of 3t + 4g.", work=frs("3 × 5 = {B}", "4 × 6 = {B}", "3t + 4g = {B}"), a="15; 24; 39",
             notes="Substitute both letters. 3 × 5 = 15. 4 × 6 = 24. 15 + 24 = 39.", multistep=True),
    ],
    wedo=[
        dict(prompt="a = 4. Find the value of 3a + 1.", svg=xcubes(3, 1, letter="a"), work=frs("3 × 4 = {B}", "3a + 1 = {B}"), a="12; 13"),
        dict(prompt="Complete the table.", svg=stable(["a", "5a"], [["1", None], ["5", None], ["10", None]]), a="5 · 25 · 50"),
        dict(prompt="a = 5. Kim says: “2a = 25.” Circle True or False. Explain.", work=TF + fr("2a means 2 × a, so 2a = {B}."),
             a="False. 2a means 2 × 5 = 10, not 25."),
        dict(prompt="m = 6. What is the value of 20 − 2m? Circle it.", work=mc(["8", "18", "12", "26"]), a="a) 8 (20 − 12)"),
    ],
    youdo=[
        dict(stars=1, prompt="a = 6. Find the value of a + 9.", work=fr("a + 9 = {B}"), a="15"),
        dict(stars=1, prompt="a = 6. Find the value of 4a.", work=fr("4a = {B}"), a="24"),
        dict(stars=1, prompt="n = 4. Find the value of 3n + 2.", svg=xcubes(3, 2, letter="n"), work=fr("3 × 4 + 2 = {B}"), a="14"),
        dict(stars=2, prompt="Complete the table.", svg=stable(["x", "3x + 5"], [["2", None], ["4", None], ["10", None]]), a="11 · 17 · 35"),
        dict(stars=2, prompt="y = 8. Circle all the expressions with a value of 16.", work=choices(["2y", "y + 8", "y × y", "24 − y"]),
             a="2y, y + 8 and 24 − y (y × y = 64)"),
        cq("p = 7 and q = 3", "2p + q =", "17 (14 + 3)", stars=2, multistep=True),
        dict(stars=3, prompt="The rule for a pattern is 4n + 1. Complete the table.", svg=stable(["n", "4n + 1"], [["1", None], ["2", None], ["10", None]]),
             a="5 · 9 · 41"),
        dict(stars=3, prompt="a = 4. Tiny says: “3a + 1 = 4, because a is 1.” Circle True or False. Explain.",
             work=TF + fr("a = 4, so 3a + 1 = {B}."), a="False. The value of a is given: a = 4, so 3 × 4 + 1 = 13."),
    ],
    exit=[
        dict(wide=True, prompt="a = 4. Find the value of 3a + 1. Show the substitution.", work=frs("3 × 4 = {B}", "3a + 1 = {B}"), a="12; 13"),
        dict(wide=True, prompt="a = 5 and b = 12. Find the value of 2b − a.", work=frs("2b = {B}", "2b − a = {B}"), a="24; 19", multistep=True),
    ],
)
L["student_intro"] = "In this lesson we will substitute a number for a letter. Then we find the value of the expression."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, counters in 2 colors for box 2, squared paper for box 3 and a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 2 · Step 4 · Substitution"
L["guide_url"] = "https://drive.google.com/file/d/1Al71GLmqpHpTrojj9H5t6alfQIHw5tv6/view"
L["guide"] = guide(
    one="An expression's value depends on the number we substitute: replace each letter with its value, then calculate: “To find the value of ___, I replace ___ with ___, then calculate.”",
    dnm="3a means 3 × a, never “3 and a” (2a with a = 5 is 10, not 25). The value of the letter is given; it is not its place in the alphabet.",
    model="A cube stands for the letter (cube = a), counters are 1s; then a substitution table: expression, value, substitute, answer.",
    avoid="Writing digits side by side; adding before multiplying; forming or solving equations (later steps).",
    strands=["multiplication facts (fluency)", "ratio (last week)", "area (last month)", "add decimals (last term)"],
    checks=["3 cubes worth 5 are 15.", "4x means 4 × x.", "3 × 5 + 1 = 16 (multiply first)."],
    gate="if a student thinks a = 1 because it is the first letter, stop. “1 cube is worth 5 counters. What are 3 cubes worth?” The value is given.",
    vocab=[("substitute", "put the value in place of the letter"), ("expression", "numbers and letters with no = sign, like 3a + 1"),
           ("value", "the number a letter stands for")],
    words=["“What is the value of this letter? Replace it with the number.”", "“3a means 3 × a. Which part do we work out first?”",
           "“Same expression, new value of a: does the answer change? Why?”", "“Show me the substitution before the answer.”"],
    routine="Read the value of the letter. Cover the letter and write the number with ×. Multiply first. Then add or subtract. Say the answer.",
    route=["Cubes with a value: 1 cube = 5 counters; 2 cubes and 1 counter = 11.", "Say the word: substitute means replace.",
           "One letter: x = 10, find x + 4 and 2x + 1.", "Stress 3a = 3 × a: multiply first.", "Same expression, different values: a table.",
           "Only then 2 letters: 3t + 4g, 2b − a."],
    ido_watch=["<b>Writes 25 for 2a (a = 5):</b> “2a means 2 × a. Write the × sign.”", "<b>Adds first in 2x + 1:</b> “Cover the + 1. Do 2 × 10 first.”"],
    talk="Partner A says the value of the letter. Partner B says the substitution with “×” and the answer. Swap.",
    wedo_watch=["<b>Agrees with Kim (25):</b> “2a is 2 × a. What is 2 × 5?”", "<b>Circles 18 (20 − 2):</b> “2m is 2 × 6, not 2.”"],
    stuck="Give letter cubes and counters: build 3a + 1 with 3 cubes and 1 counter, swap each cube for its value, then count.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Multi-step problems have a grid to work on.",
    skip="Protect: substitute 1 letter, multiply first, calculate. Leave 2 letters (★★ 6) and the pattern table (★★★ 7) until 1 letter is secure.",
    exits=["13 (3 × 4 + 1).", "19 (24 − 5)."],
    show="Show Kim's “2a = 25 when a = 5.” “Is Kim right? Explain, then write the right value.” No: 2 × 5 = 10.",
    stems="“When a = ___, ___ = ___.” “3a means 3 × a.” “I multiply first, then add.” “The value changes because a changed.”",
    support="Letter cubes and yellow counters, a substitution table, a multiplication chart, a cover-up card.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: substitute, expression and value.",
                      point="A letter stands for a number. When we know its value we substitute: 3a + 1 with a = 5 is 3 × 5 + 1 = 16. The letter is a place for a number, so the answer changes when the number changes.",
                      ell="Act it out: cover the a with a card and write 5 on the card: “substitute”. Students echo: “I replace a with 5.”",
                      student="“When a = 5, 3a + 1 = 3 × 5 + 1 = 16.” Choral, partner, alone.",
                      tier2="Build 3a + 1 with 3 cubes and 1 counter. Swap each cube for 5 counters. Count: 16.",
                      watch="Students who write 351. Response: “3a means 3 × a. Write the × sign first.”")

attach(L, {
    "prereq": [
        N("In this problem we find what cubes are worth.", "Each cube is worth 5, so 3 cubes are 3 groups of 5: 15.",
          ["Count the cubes: 3.", "Each is worth 5.", "3 × 5 = 15."], "Frame: “3 cubes worth 5 are ___.”",
          "Swap each cube for 5 counters and count.", "Writing 3 (counted the cubes). Response: “Count what they are worth.”", tools=[CT(15)]),
        N("In this problem we read 4x.", "A number next to a letter means multiply: 4x is 4 × x.", ["Read 4x.", "Say “4 times x.”", "Circle b)."],
          "Frame: “4x means 4 × x.”", "Show 4 cubes each labeled x.", "Circling 44. Response: “x is a number. 4x is 4 groups of x.”"),
        N("In this problem we multiply first.", "In 3 × 5 + 1 we multiply first: 15, then add 1: 16.", ["Cover the + 1.", "3 × 5 = 15.", "15 + 1 = 16."],
          "Frame: “I multiply first. Then I add.”", "Cover-up card over the + 1.", "Writing 18 (3 × 6). Response: “Multiply first. Then add.”", tools=[MC(3)]),
    ],
    "ido": [
        N("In this problem we substitute into 2a + 1.", "Each cube is a. a = 5, so each cube is worth 5: 5 + 5 + 1 = 11. That is 2 × 5 + 1.",
          ["Say “a = 5.”", "Swap each cube for 5.", "2 × 5 = 10. 10 + 1 = 11."], "Frame: “When a = 5, 2a + 1 = ___.”",
          "Cubes and counters: swap each cube for 5 counters.", "Writing 26 (2 and 5 side by side) + 1. Response: “2a means 2 × a.”",
          say="“What is the value of a? Replace it with the number.”", tools=[CT(11)]),
        N("In this problem we substitute into 2 expressions.", "x = 10 in both. x + 4 = 10 + 4 = 14. 2x + 1 = 2 × 10 + 1 = 21. Same letter, different expressions, different values.",
          ["Cover x. Write 10.", "10 + 4 = 14.", "2 × 10 = 20. 20 + 1 = 21."], "Frame: “I replace x with 10.”",
          "Cover-up card: write 10 on it, put it over x.", "Writing 3 for 2x + 1 (2 + 1). Response: “Where did the x go? Write 10.”",
          tools=[RT("× 2 + 1", [10])]),
        N("In this problem we substitute 2 letters.", "Replace t with 5 and g with 6: 3 × 5 + 4 × 6. Multiply both first: 15 + 24 = 39.",
          ["Write 3 × 5.", "Write 4 × 6.", "15 + 24 = 39."], "Frame: “t is ___ and g is ___.”",
          "Color t and its value blue, g and its value red.", "Swapping the values (3 × 6 + 4 × 5 = 38). Response: “Which number goes with t?”",
          tools=[MC(4)]),
    ],
    "wedo": [
        N("In this problem we substitute into 3a + 1.", "a = 4: 3 cubes worth 4 are 12, and 1 more: 13.", ["Swap each a for 4.", "3 × 4 = 12.", "12 + 1 = 13."],
          "Frame: “When a = 4, 3a + 1 = ___.”", "Swap each cube for 4 counters.", "Writing 8 (3 + 4 + 1). Response: “3a is 3 × 4.”", tools=[CT(13)]),
        N("In this problem we complete a table.", "5a is 5 × a. a = 1 gives 5, a = 5 gives 25, a = 10 gives 50: the value changes when a changes.",
          ["Read a in each row.", "Do 5 × a.", "Write each value."], "Frame: “When a = ___, 5a = ___.”", "Multiplication chart: the 5 column.",
          "Writing 6, 10, 15 (5 + a). Response: “5a means 5 × a.”", tools=[RT("× 5", [1, 5, 10])]),
        N("In this problem we check Kim's answer.", "2a means 2 × a. With a = 5 that is 10. Kim wrote the 2 and the 5 side by side.",
          ["Read 2a as “2 times a”.", "2 × 5 = 10.", "Circle False."], "Frame: “2a means 2 × a, so 2a = 10.”",
          "Show 2 cubes worth 5.", "Circling True. Response: “Is 25 the same as 2 × 5?”"),
        N("In this problem we choose the value.", "2m = 2 × 6 = 12. 20 − 12 = 8.", ["2 × 6 = 12.", "20 − 12 = 8.", "Circle a)."],
          "Frame: “2m is ___, so 20 − 2m is ___.”", "Cover 20 −. Find 2m first.", "Circling 18 (20 − 2). Response: “2m means 2 × m.”"),
    ],
    "youdo": [
        N("In this problem we substitute into a + 9.", "a = 6: 6 + 9 = 15.", ["Cover a. Write 6.", "6 + 9 = 15."], "Frame: “When a = 6, a + 9 = ___.”",
          "Number line from 0 to 20.", "Writing a9 or 69. Response: “Replace a with 6.”", tell="“Replace the letter with its value.”"),
        N("In this problem we substitute into 4a.", "4a is 4 × a: 4 × 6 = 24.", ["4a = 4 × a.", "4 × 6 = 24."], "Frame: “4a means 4 × a.”",
          "Multiplication chart: the 4 column.", "Writing 46 or 10. Response: “4a means 4 times a.”",
          tell="“A number next to a letter means multiply.”", tools=[MC(4)]),
        N("In this problem we use cubes.", "Each cube is n = 4: 3 cubes are 12, plus 2 counters: 14.", ["3 × 4 = 12.", "12 + 2 = 14."],
          "Frame: “3 cubes worth 4 and 2 counters make ___.”", "Swap each cube for 4 counters.", "Writing 9 (3 + 4 + 2). Response: “Multiply first.”",
          tell="“Multiply first, then add.”", tools=[CT(14)]),
        N("In this problem we complete a table.", "3x + 5: x = 2 gives 6 + 5 = 11, x = 4 gives 12 + 5 = 17, x = 10 gives 30 + 5 = 35.",
          ["For each row: 3 × x.", "Then + 5.", "Write the value."], "Frame: “When x = ___, 3x + 5 = ___.”", "Do row 1 together; cover the other rows.",
          "Adding 5 first (3 × 7). Response: “Multiply first, then add 5.”", tell="“Each row has a new value of x.”", tools=[RT("× 3 + 5", [2, 4, 10])]),
        N("In this problem we circle all that are 16.", "y = 8: 2y = 16, y + 8 = 16, y × y = 64, 24 − y = 16. 3 expressions are 16.",
          ["Substitute 8 into each one.", "Calculate.", "Circle each one that is 16."], "Frame: “When y = 8, ___ = ___.”",
          "Write 8 under every y first.", "Circling only 1. Response: “Check every one. There can be more than 1.”",
          tell="“Check every expression.”"),
        N("In this problem we substitute 2 letters.", "p = 7 and q = 3: 2 × 7 + 3 = 14 + 3 = 17.", ["2 × 7 = 14.", "14 + 3 = 17."],
          "Frame: “p is 7 and q is 3.”", "Color p and 7 blue, q and 3 red.", "Writing 13 (2 × 3 + 7). Response: “Which number goes with p?”",
          tell="“Match each letter to its own value.”"),
        N("In this problem we find terms of a pattern.", "4n + 1: n = 1 gives 5, n = 2 gives 9, n = 10 gives 41. The rule works for any n.",
          ["4 × 1 + 1 = 5.", "4 × 2 + 1 = 9.", "4 × 10 + 1 = 41."], "Frame: “When n = ___, 4n + 1 = ___.”",
          "Build each term with cubes worth n and 1 counter.", "Writing 13 for n = 10 (counting on by 4). Response: “Substitute 10: 4 × 10 + 1.”",
          tell="“Substitute n. Do not count on.”", tools=[RT("× 4 + 1", [1, 2, 10])],
          reveals="Uses the rule for any term."),
        N("In this problem we explain Tiny's mistake.", "The value of a is given: a = 4. Tiny used 1 because a is the first letter. 3 × 4 + 1 = 13.",
          ["Read “a = 4”.", "3 × 4 + 1 = 13.", "Circle False."], "Frame: “a = 4, so 3a + 1 = 13.”",
          "Point to “a = 4” in the question.", "Circling True. Response: “What does the question say a is?”",
          tell="“The question tells you the value.”",
          reveals="Knows the value is given, not the alphabet."),
    ],
    "exit": [
        N("In this problem we substitute 1 letter.", "3 × 4 + 1 = 13.", ["3 × 4 = 12.", "12 + 1 = 13."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 35 or 8. Note it.", reveals="Substitutes and multiplies first."),
        N("In this problem we substitute 2 letters.", "2b = 24, then 24 − 5 = 19.", ["2 × 12 = 24.", "24 − 5 = 19."], "Read the question aloud.",
          "Read aloud.", "Writing 7 (12 − 5) or 117. Note it.", reveals="Substitutes 2 letters."),
    ],
})
