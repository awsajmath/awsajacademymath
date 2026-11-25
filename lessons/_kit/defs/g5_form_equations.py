"""Grade 5 · Form equations.
Sources: WRM Y6 Spring Block 2 (Algebra) Step 6 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). An expression has no equals sign (2x + 3); an equation says two things
are equal (2x + 3 = 11). Form the equation from cubes and counters (1 cube = x, 1 counter = 1), from a bar model (the
whole on top, the parts below) and from words in order ("multiply by 2, then add 5"). Form it; do not solve it yet.
3x is 3 lots of x; x + 3 is x add 3. Pictures are our own: cubes with the letter on them, yellow counters, equation
bar models. Test formats: multiple choice, "circle all that apply", True / False with "Explain", QR money.
Year build yb66."""
from defs._yb66 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, xcubes, ebar)

BAL = {"k": "balance"}
BARQ = lambda w, g: {"k": "barmodel", "mode": "equal", "groups": g, "each": "?", "total": w}
RT = lambda rule, ins: {"k": "ruletable", "rule": rule, "inputs": ins}

WARM4 = [
    calc("12 × 6 =", "72", "Multiplication facts", "fluency"),
    Wm(wq("Find 3n + 2 when n = 5.") + big("{B}"), "17", "3n + 2 when n = 5", "Substitution", "last week"),
    Wm(wq("For every 2 red there are 3 blue. There are 6 red. Find the blue.") + big("{B} blue"), "9",
       "For every 2 red there are 3 blue. 6 red: how many blue?", "Ratio", "last month"),
    Wm(wq("Find 1/5 of 35.") + big("{B}"), "7", "1/5 of 35 = ___", "Fractions of amounts", "last term"),
]

L = dict(
    id="G5_Form_equations", warm_h=30, check_h=46,
    tools=["balance", "barmodel", "ruletable"],
    grade="Grade 5",
    title="Form equations",
    ican="I can write an equation from a picture, a bar model or words.",
    ccss="6.EE.B.6, 6.EE.B.7",
    wrm="WRM Year 6 · Spring Block 2 · Step 6",
    prereq=[
        dict(q=wq("1 cube is x. 1 counter is 1. Write the expression.", xcubes(2, 3)) + fr("{B}"), a="2x + 3",
             slide="1 cube is x. 1 counter is 1. 2 cubes and 3 counters: write the expression."),
        dict(q=wq("Complete.") + fr("x + x + x = {B}x"), a="3", slide="x + x + x = ___ x"),
        dict(q=wq("Multiply first. Then add.") + fr("3 × 7 + 2 = {B}"), a="23", slide="3 × 7 + 2 = ___"),
    ],
    intro=dict(
        vocab=[("expression", "letters and numbers with no = sign: 2x + 3"), ("equation", "2 things that are equal: 2x + 3 = 11"),
               ("unknown", "a letter for a number we do not know yet: x")],
        svg=xcubes(2, 3, total="= 11"),
        rule="2 cubes and 3 counters are equal to 11. The equation is 2x + 3 = 11. An expression has no = sign. We write the equation; we do not solve it yet.",
        stem="The equation is ___ = ___.",
    ),
    ido=[
        dict(prompt="1 cube is x. 1 counter is 1. Write the equation.", svg=xcubes(2, 3, total="= 11"), work=fr("{B} = 11"), a="2x + 3 = 11",
             notes="2 cubes is 2x. 3 counters is 3. Together they are equal to 11: 2x + 3 = 11."),
        dict(prompt="Write the equation for the bar model.", svg=ebar([("a", 1), ("a", 1), ("a", 1)], "21"), work=fr("{B} = 21"), a="3a = 21",
             notes="3 equal parts, each a, make the whole 21. a + a + a = 3a, so 3a = 21."),
        dict(prompt="I think of a number, n. I multiply it by 2. I add 5. The answer is 19. Write the equation.", work=fr("{B} = 19"), a="2n + 5 = 19",
             notes="In order: n × 2 = 2n, then add 5: 2n + 5. The answer is 19: 2n + 5 = 19."),
    ],
    wedo=[
        dict(prompt="1 cube is x. Write the equation.", svg=xcubes(3, 0, total="= 18"), work=fr("{B} = 18"), a="3x = 18"),
        dict(prompt="Write the equation for the bar model.", svg=ebar([("y", 1), ("y", 1), ("4", 0.7)], "20"), work=fr("{B} = 20"), a="2y + 4 = 20"),
        dict(prompt="Tiny says: “x + 3 means 3 lots of x.” Circle True or False. Explain.", work=TF + fr("3 lots of x is {B}."),
             a="False. x + 3 is x add 3. 3 lots of x is 3x."),
        dict(prompt="Which is an equation? Circle it.", work=mc(["2b + 9", "2b + 9 = 15", "15"]), a="b) 2b + 9 = 15 (it has an = sign)"),
    ],
    youdo=[
        dict(stars=1, prompt="1 cube is c. Write the equation.", svg=xcubes(4, 0, letter="c", total="= 12"), work=fr("{B} = 12"), a="4c = 12"),
        dict(stars=1, prompt="1 cube is x. 1 counter is 1. Write the equation.", svg=xcubes(1, 5, total="= 9"), work=fr("{B} = 9"), a="x + 5 = 9"),
        dict(stars=1, prompt="Write the equation for the bar model.", svg=ebar([("p", 1)] * 4, "32"), work=fr("{B} = 32"), a="4p = 32"),
        dict(stars=2, prompt="Circle all the equations.", work=mc(["3a = 15", "a + 7", "20 = b − 4", "4c"]), a="a) 3a = 15 and c) 20 = b − 4"),
        dict(stars=2, prompt="I think of a number, n. I multiply it by 3. I subtract 4. The answer is 11. Write the equation.",
             work=fr("{B} = 11"), a="3n − 4 = 11"),
        dict(stars=2, prompt="1 pen costs QR p. 5 pens and a QR 3 ruler cost QR 18 in all. Write the equation.", work=fr("{B} = 18"),
             a="5p + 3 = 18"),
        dict(stars=3, prompt="Write 2 different equations for the bar model.", svg=ebar([("x", 1), ("x", 1), ("6", 1)], "30"),
             work=frs("{B}", "{B}"), a="2x + 6 = 30 and 30 − 6 = 2x (or 30 = x + x + 6)"),
        dict(stars=3, prompt="“Multiply n by 2, then add 3. The answer is 17.” Tiny writes 3 + 2n = 17. Circle True or False. Explain.",
             work=TF + fr("2n + 3 = {B} + 2n"), a="True; the box is 3. 2n + 3 = 3 + 2n: adding works in any order."),
    ],
    exit=[
        dict(wide=True, prompt="Write the equation for the bar model.", svg=ebar([("a", 1), ("a", 1), ("a", 1)], "21"), work=fr("{B} = 21"), a="3a = 21"),
        dict(wide=True, prompt="I think of a number, m. I multiply it by 2. I add 5. The answer is 19. Write the equation.", work=fr("{B} = 19"),
             a="2m + 5 = 19"),
    ],
)
L["student_intro"] = "In this lesson we will write equations. An equation has an equals sign."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a rule table for box 2, a ratio table for box 3 and a bar model for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 2 · Step 6 · Form equations"
L["guide_url"] = "https://drive.google.com/file/d/16Zo1RZw6S9XkYlMzTKqm8z3jOz07ao3v/view"
L["guide"] = guide(
    one="An equation says 2 things are equal; we form it from cubes and counters, a bar model or words in order: “The equation is ___ = ___.”",
    dnm="the = sign makes it an equation (2x + 3 is an expression; 2x + 3 = 11 is an equation). 3x is 3 lots of x; x + 3 is x add 3. Form it, do not solve it.",
    model="Cubes (1 cube = x, the letter on it) and yellow counters (1 each), then a bar model (whole on top, parts below), then words.",
    avoid="Solving the equation (next steps); letters as objects (“c is a cube”: c is the number the cube is worth).",
    strands=["multiplication facts (fluency)", "substitution (last week)", "ratio (last month)", "fractions of amounts (last term)"],
    checks=["2 cubes and 3 counters: 2x + 3.", "x + x + x = 3x.", "3 × 7 + 2 = 23."],
    gate="if students write 3 + x for 3 lots of x, stop. Build x + x + x with cubes and say “3 lots of x is 3x”.",
    vocab=[("expression", "letters and numbers with no = sign: 2x + 3"), ("equation", "2 things that are equal: 2x + 3 = 11"),
           ("unknown", "a letter for a number we do not know yet: x")],
    words=["“What is each cube worth? What is each counter worth?”", "“What is it equal to? Write the = and the whole.”",
           "“Is this an expression or an equation? How do you know?”", "“Say the steps in order: first ___, then ___.”"],
    routine="Name the unknown, write the parts (cubes as a number × letter, counters as a number), add the = and the whole, read it back.",
    route=["Recap expressions from cubes: 3x, x + 3.", "Expression or equation: the = sign is the difference.", "Cubes and counters with a total: write the equation.",
           "Bar model: whole on top, parts below.", "Words in order: multiply first, then add.", "Read the equation back in words to check."],
    ido_watch=["<b>Leaves out = 11:</b> “What is it equal to? Add the = and the whole.”", "<b>Writes 2 + 5n:</b> “Say the steps in order: × 2 first.”"],
    talk="Partner A says what each part is worth. Partner B writes the equation and reads it back.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Build x + 3 and 3x with cubes. Are they the same?”", "<b>Circles 2b + 9:</b> “Where is the = sign?”"],
    stuck="Give cubes and counters. Build the picture, then write 1 part at a time under it.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud.",
    skip="Protect: cubes and counters, bar model, words with 2 steps. Leave the 2 equations problem (★★★) until forming is secure.",
    exits=["3a = 21.", "2m + 5 = 19."],
    show="Show 2b + 9 and 2b + 9 = 15. “Which is the equation? How do you know?”",
    stems="“1 cube is ___.” “___ cubes is ___.” “The equation is ___ = ___.” “It is an equation because it has an = sign.”",
    support="Interlocking cubes with letter stickers, yellow counters, a balance, bar model strips.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: expression, equation and unknown.",
                      point="2 cubes and 3 counters balance 11. The cubes are worth x each, so the left side is 2x + 3. The = sign says both sides are worth the same.",
                      ell="Point to a cube: “x, the unknown”. Point to the = sign: “equal to”. Students echo.",
                      student="“The equation is 2x + 3 = 11.” Choral, partner, alone.",
                      tier2="Put the cubes and counters on one side of a balance and 11 counters on the other.",
                      watch="Students who write 2x + 3 only. Response: “What is it equal to? Write the whole.”")

attach(L, {
    "prereq": [
        N("In this problem we write an expression.", "2 cubes are 2 lots of x: 2x. 3 counters are 3. Together: 2x + 3.", ["2 cubes: 2x.", "3 counters: 3.", "2x + 3."],
          "Frame: “2 cubes and 3 counters is 2x + 3.”", "Real cubes and counters.", "Writing 5x. Response: “Counters are 1 each, not x.”", tools=[BAL]),
        N("In this problem we collect letters.", "x + x + x is 3 lots of x: 3x.", ["Count the x's: 3.", "3x."], "Frame: “3 lots of x is 3x.”",
          "3 cubes in a row.", "Writing x3 or 3 + x. Response: “3 lots of x. We write 3x.”"),
        N("In this problem we multiply, then add.", "3 × 7 = 21, then add 2: 23.", ["3 × 7 = 21.", "21 + 2 = 23."], "Frame: “First multiply, then add.”",
          "Cover + 2 while you multiply.", "Writing 27 (7 + 2 first). Response: “Multiply first.”", tools=[RT("× 3 + 2", [7])]),
    ],
    "ido": [
        N("In this problem we write an equation from cubes.", "Each cube is x, so 2 cubes are 2x. 3 counters are 3. They are equal to 11: 2x + 3 = 11.",
          ["2 cubes: 2x.", "3 counters: + 3.", "Equal to 11: = 11."], "Frame: “The equation is 2x + 3 = 11.”", "Build it on a balance.",
          "Writing 2x + 3 only. Response: “What is it equal to?”", say="“What is each cube worth? What is it all equal to?”", tools=[BAL]),
        N("In this problem we write an equation from a bar model.", "3 equal parts, each a, make 21. a + a + a = 3a, so 3a = 21.",
          ["Count the a parts: 3.", "3a.", "The whole is 21: 3a = 21."], "Frame: “3 lots of a is equal to 21.”", "Point to each part, then the whole.",
          "Writing a + 3 = 21. Response: “3 lots of a, not a add 3.”", tools=[BARQ(21, 3)]),
        N("In this problem we write an equation from words.", "Follow the steps in order: n × 2 = 2n, add 5: 2n + 5, the answer is 19.",
          ["Multiply by 2: 2n.", "Add 5: 2n + 5.", "= 19."], "Frame: “First ___, then ___. The answer is ___.”", "Function machine: × 2, then + 5.",
          "Writing 2(n + 5) or 5n + 2. Response: “Which step is first?”", tools=[RT("× 2 + 5", [1, 2, 3])]),
    ],
    "wedo": [
        N("In this problem we write an equation from cubes.", "3 cubes are 3x. They are equal to 18: 3x = 18.", ["3 cubes: 3x.", "= 18."],
          "Frame: “The equation is ___ = 18.”", "Build it on a balance.", "Writing x + 3 = 18. Response: “3 lots of x.”", tools=[BAL]),
        N("In this problem we read a bar model.", "2 parts of y and a part of 4 make 20: 2y + 4 = 20.", ["2 y parts: 2y.", "+ 4.", "= 20."],
          "Frame: “2 lots of y add 4 is equal to 20.”", "Point to each part.", "Writing y + 4 = 20. Response: “How many y parts?”", tools=[BARQ(20, 2)]),
        N("In this problem we test Tiny's idea.", "x + 3 is x add 3. 3 lots of x is x + x + x = 3x. They are different.", ["Build x + 3: 1 cube, 3 counters.", "Build 3x: 3 cubes.", "Circle False."],
          "Frame: “x + 3 means ___. 3x means ___.”", "Cubes and counters side by side.", "Circling True. Response: “Build both. Are they the same?”", tools=[BAL]),
        N("In this problem we find the equation.", "An equation has an = sign: 2b + 9 = 15. 2b + 9 is an expression; 15 is a number.", ["Look for the = sign.", "Circle b)."],
          "Frame: “It is an equation because ___.”", "Point to the = sign.", "Circling a). Response: “Where is the = sign?”"),
    ],
    "youdo": [
        N("In this problem we write an equation from cubes.", "4 cubes are 4c. They are equal to 12: 4c = 12.", ["4 cubes: 4c.", "= 12."], "Frame: “The equation is ___.”",
          "Count the cubes.", "Writing c + 4. Response: “4 lots of c.”", tell="“Write the = and the total.”", tools=[BAL]),
        N("In this problem we write an equation from cubes and counters.", "1 cube is x. 5 counters are 5. Equal to 9: x + 5 = 9.", ["1 cube: x.", "5 counters: + 5.", "= 9."],
          "Frame: “The equation is ___.”", "Build it.", "Writing 5x = 9. Response: “Counters are 1 each.”", tell="“Cubes are x. Counters are 1.”", tools=[BAL]),
        N("In this problem we read a bar model.", "4 parts of p make 32: 4p = 32.", ["Count the p parts: 4.", "= 32."], "Frame: “4 lots of p is equal to 32.”",
          "Point to each part.", "Writing p + 4 = 32. Response: “How many lots of p?”", tell="“Count the parts.”", tools=[BARQ(32, 4)]),
        N("In this problem we circle all the equations.", "3a = 15 and 20 = b − 4 have an = sign. a + 7 and 4c are expressions.", ["Look for the = sign.", "Circle a) and c)."],
          "Frame: “___ is an equation because ___.”", "Highlight each = sign.", "Leaving out 20 = b − 4. Response: “The = can come first.”",
          tell="“The = sign can be on either side.”"),
        N("In this problem we write an equation from words.", "n × 3 = 3n, subtract 4: 3n − 4, the answer is 11.", ["× 3: 3n.", "− 4: 3n − 4.", "= 11."],
          "Frame: “First ___, then ___.”", "Function machine: × 3, then − 4.", "Writing 4 − 3n. Response: “Subtract 4 from 3n.”", tell="“Write the steps in order.”",
          tools=[RT("× 3 − 4", [1, 2, 5])]),
        N("In this problem we write an equation about money.", "5 pens cost 5p riyals. Add the QR 3 ruler: 5p + 3. All of it is QR 18: 5p + 3 = 18.",
          ["5 pens: 5p.", "Ruler: + 3.", "In all: = 18."], "Point to “in all”. Frame: “5 pens and a ruler cost ___.”", "Draw 5 pens and a ruler.",
          "Writing 5 + p + 3. Response: “5 pens at p each is 5p.”", tell="“In all means the total.”"),
        N("In this problem we write 2 equations.", "2 x parts and a 6 make 30: 2x + 6 = 30. Take the 6 away: 30 − 6 = 2x.", ["2x + 6 = 30.", "30 − 6 = 2x."],
          "Frame: “The parts add to the whole: ___.”", "Cover the 6 part, then the x parts.", "Writing the same equation twice. Response: “Start with the whole.”",
          tell="“Use the whole and the parts.”", tools=[BARQ(30, 2)], reveals="Sees more than 1 way to write it."),
        N("In this problem we check Tiny's equation.", "2n + 3 and 3 + 2n are equal: we can add in any order. True.", ["Read the words: 2n, then + 3.", "3 + 2n is the same.", "Circle True."],
          "Frame: “Tiny is right because ___.”", "Build 2 cubes and 3 counters, then swap them.", "Circling False. Response: “Does adding in a new order change the total?”",
          tell="“Can we add in any order?”", reveals="Knows addition is commutative."),
    ],
    "exit": [
        N("In this problem we read a bar model.", "3 parts of a make 21: 3a = 21.", ["3a.", "= 21."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing a + 3 = 21. Note it.", reveals="Forms an equation from a bar model."),
        N("In this problem we write an equation from words.", "m × 2 = 2m, add 5, = 19: 2m + 5 = 19.", ["2m.", "+ 5.", "= 19."], "Read the question aloud.",
          "Read aloud.", "Writing 5m + 2 = 19. Note it.", reveals="Translates words in the right order."),
    ],
})
