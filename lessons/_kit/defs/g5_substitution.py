"""Grade 5 · Substitution.
Sources: WRM Y6 Spring Block 2 (Algebra) Step 4 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Substitute = replace the letter with its value, then calculate. A cube stands for a letter (cube = a);
3a means 3 × a, so we multiply first, then add. The same expression has a different value when the letter's value
changes (a table of values); then 2 letters (2b − a). The letter's value is GIVEN, never its place in the alphabet.
Pictures are our own: letter cubes and counters, substitution tables. Test formats practiced: multiple choice,
"circle all that apply", True / False with "Explain", multi-step problems with their own working grid. Year build yb67."""
from defs._yb67 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, cq, xcubes, stable)

RT = lambda rule, ins: {"k": "ruletable", "rule": rule, "inputs": ins}
CT = lambda n: {"k": "counters", "n": n, "color": "yellow"}
MC = lambda col: {"k": "multchart", "col": col, "upTo": 12}

WARM4 = [
    calc("6 × 8 =", "48", "Multiplication facts", "fluency"),
    Wm(wq("For every 1 red bead there are 4 blue beads. There are 3 red beads. Find the number of blue beads.") + fr("{B} blue beads"), "12",
       "For every 1 red bead there are 4 blue beads. There are 3 red beads. Find the number of blue beads.", "Ratio", "last week"),
    Wm(wq("A rectangle is 7 cm long and 5 cm wide. Find the area.") + fr("Area = {B} cm²"), "35 cm²",
       "A rectangle is 7 cm long and 5 cm wide. Find the area.", "Area", "last month"),
    Wm(wq("Write 35 hundredths as a decimal.") + fr("{B}"), "0.35", "Write 35 hundredths as a decimal.", "Decimals", "last term"),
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
             slide="Each cube is worth 5. Find the total of 3 cubes."),
        dict(q=wq("Circle what 4x means.") + mc(["4 + x", "4 × x", "44"]), a="b) 4 × x", slide="Circle what 4x means: 4 + x, 4 × x or 44."),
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
        dict(prompt="Complete the table.", svg=stable(["a", "5a"], [["1", None], ["5", None], ["10", None]]), a="5; 25; 50"),
        dict(prompt="a = 5. Khadija says: “2a = 25.” Circle True or False. Explain.", work=TF + fr("2a means 2 × a, so 2a = {B}."),
             a="10; False: 2 times 5 is 10, not 25"),
        dict(prompt="m = 6. Circle the value of 20 − 2m.", work=mc(["8", "18", "12", "26"]), a="a) 8 (20 − 12)"),
    ],
    youdo=[
        dict(stars=1, prompt="a = 6. Find the value of a + 9.", work=fr("a + 9 = {B}"), a="15"),
        dict(stars=1, prompt="a = 6. Find the value of 4a.", work=fr("4a = {B}"), a="24"),
        dict(stars=1, prompt="n = 4. Find the value of 3n + 2.", svg=xcubes(3, 2, letter="n"), work=fr("3 × 4 + 2 = {B}"), a="14"),
        dict(stars=2, prompt="Complete the table.", svg=stable(["x", "3x + 5"], [["2", None], ["4", None], ["10", None]]), a="11; 17; 35"),
        dict(stars=2, prompt="y = 8. Circle all the expressions with a value of 16.", work=choices(["2y", "y + 8", "y × y", "24 − y"]),
             a="2y, y + 8 and 24 − y (y × y = 64)"),
        cq("p = 7 and q = 3. Find the value of 2p + q.", "2p + q =", "17 (14 + 3)", stars=2, multistep=True),
        dict(stars=3, prompt="The rule for a pattern is 4n + 1. Complete the table.", svg=stable(["n", "4n + 1"], [["1", None], ["2", None], ["10", None]]),
             a="5; 9; 41"),
        dict(stars=3, prompt="a = 4. Dhiyab says: “3a + 1 = 4, because a is 1.” Circle True or False. Explain.",
             work=TF + fr("a = 4, so 3a + 1 = {B}."), a="13; False: the value of a is given as 4"),
    ],
    exit=[
        dict(prompt="a = 4. Find the value of 3a + 1. Show the substitution.", work=frs("3 × 4 = {B}", "3a + 1 = {B}"), a="12; 13"),
        dict(prompt="a = 5 and b = 12. Find the value of 2b − a.", work=frs("2b = {B}", "2b − a = {B}"), a="24; 19"),
    ],
)
L["student_intro"] = "In this lesson we will substitute a number for a letter. Then we find the value of the expression."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, counters in 2 colors for box 2, squared paper for box 3 and a place value chart to hundredths for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 2 · Step 4 · Substitution"
L["guide_url"] = "https://drive.google.com/file/d/1Al71GLmqpHpTrojj9H5t6alfQIHw5tv6/view"
L["guide"] = guide(
    one="An expression's value depends on the number we substitute: replace each letter with its value, then calculate: “To find the value of ___, I replace ___ with ___, then calculate.”",
    dnm="3a means 3 × a, never “3 and a” (2a with a = 5 is 10, not 25). The value of the letter is given; it is not its place in the alphabet.",
    model="A cube stands for the letter (cube = a), counters are 1s; then a substitution table: expression, value, substitute, answer.",
    avoid="Writing digits side by side; adding before multiplying; forming or solving equations (later steps).",
    strands=["multiplication facts (fluency)", "ratio (last week)", "area (last month)", "decimals (last term)"],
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
    wedo_watch=["<b>Agrees with Khadija (25):</b> “2a is 2 × a. What is 2 × 5?”", "<b>Circles 18 (20 − 2):</b> “2m is 2 × 6, not 2.”"],
    stuck="Give letter cubes and counters: build 3a + 1 with 3 cubes and 1 counter, swap each cube for its value, then count.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Multi-step problems have a grid to work on.",
    skip="Protect: substitute 1 letter, multiply first, calculate. Leave 2 letters (★★ 6) and the pattern table (★★★ 7) until 1 letter is secure.",
    exits=["13 (3 × 4 + 1).", "19 (24 − 5)."],
    show="Show Khadija's “2a = 25 when a = 5.” “Is Khadija right? Explain, then write the right value.” No: 2 × 5 = 10.",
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
        N("In this problem we check Khadija's answer.", "2a means 2 × a. With a = 5 that is 10. Khadija wrote the 2 and the 5 side by side.",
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
        N("In this problem we explain Dhiyab's mistake.", "The value of a is given: a = 4. Dhiyab used 1 because a is the first letter. 3 × 4 + 1 = 13.",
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


# ---- 26 Nov additions: Visual / concrete support card on every problem + warm-up notes (qw6 part 3) ----
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _sub(k, letter, v, c=0, op="+"):
    tot = k * v + c if op == "+" else c - k * v
    expr = (f"{k if k != 1 else ''}{letter}" + (f" + {c}" if c and op == "+" else "")) if op == "+" else f"{c} − {k}{letter}"
    con = [f"Build {expr} with {k} letter cube{'s' if k > 1 else ''} ({letter})" + (f" and {c} counters." if c and op == "+" else "."),
           f"{letter} = {v}: swap each cube for {v} counters.", f"Count all the counters: {tot}."]
    if op == "−":
        con = [f"Put out {c} counters.", f"2{letter} is 2 groups of {v}: take away {k * v} counters.", f"Count what is left: {tot}."]
    return _S(con, [f"Draw a bar of {k} equal parts, each {letter} = {v}" + (f", and a part of {c}." if c and op == "+" else "."), f"Write {k} × {v}" + (f" + {c}" if c and op == "+" else "") + f" = {tot}."],
              f"“{letter} is {v}, so each cube is worth {v}. Multiply first.”",
              [{"k": "barmodel", "mode": "equal", "groups": k, "each": v, "total": "?", "answer": k * v}, CT(tot if tot <= 50 else 50)])


SUP = {
    "prereq": [_sub(3, "cube", 5),
               _S(["Show 4 cubes each with an x sticker: 4 groups of x.", "4x is 4 × x, not 4 + x."], ["Draw 4 equal boxes labeled x."], "“A number next to a letter means multiply.”",
                  [{"k": "barmodel", "mode": "equal", "groups": 4, "each": "x", "total": "?"}]),
               _S(["Make 3 groups of 5 counters: 15. Add 1 more: 16."], ["Cover the + 1 with a card. Work out 3 × 5 first."], "“Multiply first, then add.”", [CT(16), MC(3)])],
    "ido": [_sub(2, "a", 5, 1),
            _S(["Write 10 on a card. Put it over x in each expression.", "10 + 4 = 14. 2 cards of 10 make 20, then + 1 = 21."], ["Draw a bar: 10 and 4. Draw 2 bars of 10 and 1."],
               "“Replace x with 10 every time.”", [RT("+ 4", [10]), RT("× 2 + 1", [10])]),
            _S(["Build 3 blue cubes (t) and 4 red cubes (g).", "Swap each blue cube for 5 counters and each red cube for 6 counters.", "15 + 24 = 39."],
               ["Draw 3 bars of 5 and 4 bars of 6."], "“Each letter has its own value.”",
               [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 5, "total": "?", "answer": 15}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 6, "total": "?", "answer": 24}])],
    "wedo": [_sub(3, "a", 4, 1),
             _S(["Build 5 cubes for 5a. Swap each cube for 1, then 5, then 10 counters.", "5, 25, 50."], ["Draw 5 equal boxes; write a in each, then the number."], "“When a changes, the value changes.”",
                [RT("× 5", [1, 5, 10])]),
             _S(["Make 2 groups of 5 counters: 10.", "25 would be 2 and 5 written side by side."], ["Draw 2 bars of 5: 10."], "“2a means 2 × a.”",
                [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 5, "total": "?", "answer": 10}]),
             _sub(2, "m", 6, 20, "−")],
    "youdo": [_S(["Put a card with 6 over a. Count on 9 from 6: 15."], ["Draw a bar: 6 and 9."], "“Replace a with 6.”", [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 9], "answer": 15}]),
              _sub(4, "a", 6), _sub(3, "n", 4, 2),
              _S(["Build 3 cubes (x) and 5 counters.", "Swap each cube for 2, then 4, then 10 counters: 11, 17, 35."], ["Draw 3 boxes of x and a part of 5 for each row."], "“Multiply first, then add 5.”",
                 [RT("× 3 + 5", [2, 4, 10])]),
              _S(["Write 8 on 4 cards. Put a card over every y.", "2 × 8 = 16, 8 + 8 = 16, 8 × 8 = 64, 24 − 8 = 16."], ["Write 8 under every y, then work each out."], "“Check every one.”",
                 [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 8, "total": "?", "answer": 16}]),
              _S(["Build 2 blue cubes (p) and 1 red cube (q).", "Swap blue for 7 counters and red for 3: 14 + 3 = 17."], ["Draw 2 bars of 7 and 1 bar of 3."], "“Match each letter to its value.”",
                 [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 7, 3], "answer": 17}]),
              _S(["Build 4 cubes (n) and 1 counter.", "Swap each cube for 1, 2, then 10 counters: 5, 9, 41."], ["Draw the table with a × 4 + 1 machine."], "“Substitute each n.”", [RT("× 4 + 1", [1, 2, 10])]),
              _sub(3, "a", 4, 1)],
    "exit": [_sub(3, "a", 4, 1),
             _S(["Put out 2 cubes worth 12: 24 counters.", "Take away a = 5 counters: 19."], ["Draw a bar of 24: 5 and ?."], "“2b first, then take away a.”",
                [{"k": "barmodel", "mode": "partwhole", "whole": 24, "parts": [5, "?"], "answer": 19}])],
}
for _k, _lst in SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)
for _k, _i, _t in (("prereq", 1, [{"k": "barmodel", "mode": "equal", "groups": 4, "each": "x", "total": "?"}]), ("wedo", 2, [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 5, "total": "?", "answer": 10}]),
                   ("wedo", 3, [RT("× 2", [6]), {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [12, "?"], "answer": 8}]), ("youdo", 0, [RT("+ 9", [6])]),
                   ("youdo", 4, [RT("× 2", [8])]), ("youdo", 5, [RT("× 2 + 3", [7])]), ("youdo", 7, [RT("× 3 + 1", [4])]),
                   ("exit", 0, [RT("× 3 + 1", [4])]), ("exit", 1, [RT("× 2", [12]), {"k": "barmodel", "mode": "partwhole", "whole": 24, "parts": [5, "?"], "answer": 19}])):
    L[_k][_i]["guide"] = _gd(tools=_t) + L[_k][_i]["guide"]

L["warm4_guides"] = [
    _gd(intro="We multiply 6 by 8.", steps=["6 × 4 = 24.", "Double: 48."], point="8 is 2 fours, so 6 × 8 is double 6 × 4.", ell="Frame: “6 times 8 is ___.”",
        tier2="Read down the 8 column of the chart.", watch="Writing 46. Response: “Double 24.”", tools=[MC(8)],
        support=_S(["Build 6 rows of 8 cubes: 48."], ["Draw a 6 by 8 array split in half."], "“Double 6 fours.”", [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}])),
    _gd(intro="We use a ratio.", steps=["1 red : 4 blue.", "3 red: 3 groups of 4 blue.", "12 blue."], point="Each red bead comes with 4 blue beads, so 3 red beads come with 3 × 4 blue beads.",
        ell="Frame: “For every 1 red there are 4 blue.”", tier2="Build it with 2 colors of counters.", watch="Writing 7 (3 + 4). Response: “4 blue for EACH red.”",
        tools=[{"k": "barmodel", "mode": "equal", "groups": 3, "each": 4, "total": "?", "answer": 12}],
        support=_S(["Lay 1 red counter and 4 blue counters in a group. Make 3 groups.", "Count the blue: 12."], ["Draw 3 boxes: 1 red, 4 blue in each."], "“The same group, again and again.”",
                   [{"k": "counters", "n": 15, "rows": 5}])),
    _gd(intro="We find the area of a rectangle.", steps=["7 × 5 = 35.", "Write 35 cm²."], point="Area counts the squares inside: 5 rows of 7.", ell="Frame: “The area is ___ cm².”",
        tier2="Draw it on squared paper.", watch="Writing 24 (perimeter). Response: “Inside, not around.”", tools=[{"k": "array", "rows": 5, "cols": 7, "showTotal": True}],
        support=_S(["Cover a 7 by 5 rectangle with square tiles: 35."], ["Draw 5 rows of 7 squares."], "“Squares inside.”", [{"k": "array", "rows": 5, "cols": 7, "showTotal": True}])),
    _gd(intro="We write hundredths as a decimal.", steps=["35 hundredths = 3 tenths and 5 hundredths.", "Write 0.35."], point="The 2nd place after the point is hundredths.",
        ell="Frame: “35 hundredths is 0.35.”", tier2="Use a place value chart.", watch="Writing 3.5 or 0.035. Response: “2 places after the point.”",
        tools=[{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.35"}, {"k": "decimalgrid", "shaded": 35}],
        support=_S(["Shade 35 squares of a hundred grid."], ["Put 3 tenths and 5 hundredths counters on a chart."], "“Tenths, then hundredths.”",
                   [{"k": "decimalgrid", "shaded": 35}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.35"}])),
]

# the renderer shows a warm-up box note from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Substituting values into expressions is Grade 6 (6.EE.A.2c)."
