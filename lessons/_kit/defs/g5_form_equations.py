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
    Wm(wq("Round 4,862 to the nearest hundred.") + big("{B}"), "4,900", "Round 4,862 to the nearest hundred.", "Place value", "last term"),
    Wm(wq("Convert to centimeters.") + big("3 m = {B} cm"), "300", "3 m = ___ cm", "Measurement", "last month"),
    Wm(wq("Find ⅕ of 35.") + big("{B}"), "7", "⅕ of 35 = ___", "Fractions of amounts", "last term"),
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
        dict(prompt="Dana says: “x + 3 means 3 lots of x.” Circle True or False. Explain.", work=TF + fr("3 groups of x is {B}."),
             a="False. x + 3 is x add 3. 3 groups of x is 3x."),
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
        dict(stars=3, prompt="“Multiply n by 2, then add 3. The answer is 17.” Badr writes 3 + 2n = 17. Circle True or False. Explain.",
             work=TF + fr("2n + 3 = {B} + 2n"), a="True; the box is 3. 2n + 3 = 3 + 2n: adding works in any order."),
    ],
    exit=[
        dict(wide=True, prompt="Write the equation for the bar model.", svg=ebar([("b", 1)] * 5, "35"), work=fr("{B} = 35"), a="5b = 35"),
        dict(wide=True, prompt="I think of a number, m. I multiply it by 4. I add 3. The answer is 23. Write the equation.", work=fr("{B} = 23"),
             a="4m + 3 = 23"),
    ],
)
L["student_intro"] = "In this lesson we will write equations. An equation has an equals sign."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a number line for box 2, a meter stick for box 3 and a bar model for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 2 · Step 6 · Form equations"
L["guide_url"] = "https://drive.google.com/file/d/16Zo1RZw6S9XkYlMzTKqm8z3jOz07ao3v/view"
L["guide"] = guide(
    one="An equation says 2 things are equal; we form it from cubes and counters, a bar model or words in order: “The equation is ___ = ___.”",
    dnm="the = sign makes it an equation (2x + 3 is an expression; 2x + 3 = 11 is an equation). 3x is 3 lots of x; x + 3 is x add 3. Form it, do not solve it.",
    model="Cubes (1 cube = x, the letter on it) and yellow counters (1 each), then a bar model (whole on top, parts below), then words.",
    avoid="Solving the equation (next steps); letters as objects (“c is a cube”: c is the number the cube is worth).",
    strands=["multiplication facts (fluency)", "place value (last term)", "measurement (last month)", "fractions of amounts (last term)"],
    checks=["2 cubes and 3 counters: 2x + 3.", "x + x + x = 3x.", "3 × 7 + 2 = 23."],
    gate="if students write 3 + x for 3 lots of x, stop. Build x + x + x with cubes and say “3 groups of x is 3x”.",
    vocab=[("expression", "letters and numbers with no = sign: 2x + 3"), ("equation", "2 things that are equal: 2x + 3 = 11"),
           ("unknown", "a letter for a number we do not know yet: x")],
    words=["“What is each cube worth? What is each counter worth?”", "“What is it equal to? Write the = and the whole.”",
           "“Is this an expression or an equation? How do you know?”", "“Say the steps in order: first ___, then ___.”"],
    routine="Name the unknown, write the parts (cubes as a number × letter, counters as a number), add the = and the whole, read it back.",
    route=["Recap expressions from cubes: 3x, x + 3.", "Expression or equation: the = sign is the difference.", "Cubes and counters with a total: write the equation.",
           "Bar model: whole on top, parts below.", "Words in order: multiply first, then add.", "Read the equation back in words to check."],
    ido_watch=["<b>Leaves out = 11:</b> “What is it equal to? Add the = and the whole.”", "<b>Writes 2 + 5n:</b> “Say the steps in order: × 2 first.”"],
    talk="Partner A says what each part is worth. Partner B writes the equation and reads it back.",
    wedo_watch=["<b>Agrees with Dana:</b> “Build x + 3 and 3x with cubes. Are they the same?”", "<b>Circles 2b + 9:</b> “Where is the = sign?”"],
    stuck="Give cubes and counters. Build the picture, then write 1 part at a time under it.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud.",
    skip="Protect: cubes and counters, bar model, words with 2 steps. Leave the 2 equations problem (★★★) until forming is secure.",
    exits=["5b = 35.", "4m + 3 = 23."],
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
        N("In this problem we collect letters.", "x + x + x is 3 lots of x: 3x.", ["Count the x's: 3.", "3x."], "Frame: “3 groups of x is 3x.”",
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
        N("In this problem we test Dana's idea.", "x + 3 is x add 3. 3 groups of x is x + x + x = 3x. They are different.", ["Build x + 3: 1 cube, 3 counters.", "Build 3x: 3 cubes.", "Circle False."],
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
        N("In this problem we check Badr's equation.", "2n + 3 and 3 + 2n are equal: we can add in any order. True.", ["Read the words: 2n, then + 3.", "3 + 2n is the same.", "Circle True."],
          "Frame: “Badr is right because ___.”", "Build 2 cubes and 3 counters, then swap them.", "Circling False. Response: “Does adding in a new order change the total?”",
          tell="“Can we add in any order?”", reveals="Knows addition is commutative."),
    ],
    "exit": [
        N("In this problem we read a bar model.", "5 parts of b make 35: 5b = 35.", ["5b.", "= 35."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing b + 5 = 35. Note it.", reveals="Forms an equation from a bar model."),
        N("In this problem we write an equation from words.", "m × 4 = 4m, add 3, = 23: 4m + 3 = 23.", ["4m.", "+ 3.", "= 23."], "Read the question aloud.",
          "Read aloud.", "Writing 3m + 4 = 23. Note it.", reveals="Translates words in the right order."),
    ],
})


# ---------- qw7 (27 Nov): every problem's tools pre-loaded + a visual / concrete support card; warm-up guides ----------
import json as _json, html as _html, re as _re


def _sup(L, S):
    """S: {part: [(tools, concrete, visual, say), ...]} one per problem. tools None keeps the problem's own pre-loaded
    tools row. Tools row first, support card last (def-only)."""
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (tools, conc, vis, say) in zip(L[sec], lst):
            g0 = p.get("guide", "")
            m = _re.match(r'^<div class="gtools" data-tools="([^"]*)"></div>', str(g0))
            if tools is None:
                tools = _json.loads(_html.unescape(m.group(1)))
            g = str(g0)[m.end():] if m else str(g0)
            g = (f'<div class="gtools" data-tools="{_html.escape(_json.dumps(tools))}"></div>' + g
                 + _gd(support=dict(concrete=conc, visual=vis, say=say, tools=tools)))
            ng = type(g0)(g) if isinstance(g0, str) else g
            if hasattr(g0, "kw"): ng.kw = dict(g0.kw, tools=tools, support=dict(concrete=conc, visual=vis, say=say, tools=tools))
            p["guide"] = ng


_W = lambda intro, steps, point, ell, tier2, watch, tools, sup: _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch,
                                                                     tools=tools, support=dict(zip(("concrete", "visual", "say"), sup), tools=tools))
from lessons import _gd
PWB = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}
RTQ = lambda rule, ins: {"k": "ruletable", "rule": rule, "inputs": ins, "outputs": ["?"] * len(ins)}
_sup(L, {
    "prereq": [
        ([PWB("?", ["x", "x", 3])], ["Take 2 cubes with x on them and 3 counters.", "Say: “x, x, 1, 2, 3.”", "Write the cubes as 2x and the counters as 3."], ["Draw a bar: 2 parts of x and a part of 3.", "Write 2x + 3 under it."], "“Cubes are worth x. Counters are worth 1.”"),
        ([PWB("?", ["x", "x", "x"])], ["Line up 3 cubes with x on them.", "Count them: 3 lots of x."], ["Draw 3 equal parts, each x.", "Write 3x."], "“x + x + x is 3 lots of x: 3x.”"),
        ([RTQ("× 3 + 2", [7]), {"k": "barmodel", "mode": "equal", "groups": 3, "each": 7, "total": "?", "answer": 21}],
         ["Make 3 groups of 7 counters: 21.", "Add 2 more counters: 23."], ["Bar of 3 parts of 7, then a part of 2.", "21 + 2 = 23."], "“Multiply first, then add.”"),
    ],
    "ido": [
        ([PWB(11, ["x", "x", 3])], ["Put 2 cubes and 3 counters on one side of the desk, 11 counters on the other.", "Say: “2x add 3 is equal to 11.”", "Write 2x + 3 = 11."], ["Bar model: whole 11 on top; x, x, 3 below.", "Write the parts = the whole."], "“The = sign says both sides are worth the same.”"),
        ([PWB(21, ["a", "a", "a"]), {"k": "barmodel", "mode": "equal", "groups": 3, "each": "a", "total": 21}],
         ["Lay 3 equal strips under a strip labeled 21.", "Label each small strip a.", "Say: “3 lots of a is equal to 21.”"], ["Point to the 3 parts, then the whole.", "Write 3a = 21."], "“The parts together make the whole: 3a = 21.”"),
        ([RTQ("× 2 + 5", [7]), PWB(19, ["n", "n", 5])], ["Hide a number under a cup: n.", "Make it twice (2 cups), then add 5 counters.", "The total is 19: 2n + 5 = 19."], ["Draw a machine: n → × 2 → + 5 → 19.", "Write each step in order."], "“We write the steps in the order we do them.”"),
    ],
    "wedo": [
        ([PWB(18, ["x", "x", "x"])], ["Put 3 cubes on one side, 18 counters on the other.", "Say: “3 groups of x is equal to 18.”"], ["Bar: 18 on top, x, x, x below.", "Write 3x = 18."], "“3 cubes is 3x. They are worth 18.”"),
        ([PWB(20, ["y", "y", 4])], ["Lay 2 strips labeled y and a strip labeled 4 under a strip of 20.", "Read the parts, then the whole."], ["Bar: y, y, 4 below 20.", "Write 2y + 4 = 20."], "“2 lots of y add 4 is equal to 20.”"),
        ([PWB("?", ["x", 3]), PWB("?", ["x", "x", "x"])], ["Build x + 3: 1 cube and 3 counters.", "Build 3 lots of x: 3 cubes.", "Put them side by side: different."], ["Draw a bar x, 3 and a bar x, x, x.", "They are not the same bar."], "“x + 3 is x add 3. 3x is x + x + x.”"),
        ([PWB(15, ["b", "b", 9])], ["Write each choice on a card.", "Put a finger on the = sign: only b) has one."], ["Circle the = sign in b).", "An expression has no = sign."], "“An equation says 2 things are equal.”"),
    ],
    "youdo": [
        ([PWB(12, ["c", "c", "c", "c"])], ["Put 4 cubes on one side, 12 counters on the other.", "Say: “4 lots of c is equal to 12.”"], ["Bar: 12 on top, 4 parts of c.", "Write 4c = 12."], "“4 cubes is 4c.”"),
        ([PWB(9, ["x", 5])], ["Put 1 cube and 5 counters on one side, 9 counters on the other.", "Say: “x add 5 is equal to 9.”"], ["Bar: 9 on top, x and 5 below.", "Write x + 5 = 9."], "“1 cube is x. 5 counters are 5.”"),
        ([PWB(32, ["p", "p", "p", "p"])], ["Lay 4 strips labeled p under a strip of 32.", "Count the p strips: 4."], ["Point to each part, then the whole.", "Write 4p = 32."], "“4 lots of p is equal to 32.”"),
        ([PWB(15, ["a", "a", "a"]), PWB(20, ["b", 4])], ["Write each choice on a card.", "Find the = sign on each card.", "Keep the cards with an = sign."], ["Circle every = sign.", "3a = 15 and 20 = b − 4 have one."], "“The = sign can be on either side.”"),
        ([RTQ("× 3 − 4", [5]), PWB("3n", [11, 4])], ["Hide a number under a cup: n.", "Make 3 cups (3n), then take away 4 counters.", "The answer is 11: 3n − 4 = 11."], ["Draw a machine: n → × 3 → − 4 → 11.", "Write each step in order."], "“First × 3, then − 4.”"),
        ([PWB(18, ["p", "p", "p", "p", "p", 3]), {"k": "coins", "bills": [10, 5, 1, 1, 1], "price": "QR 18", "grade": "Grade 5"}],
         ["Draw 5 pen cards labeled p and a ruler card labeled QR 3.", "Put QR 18 in notes beside them.", "Say: “5p add 3 is equal to 18.”"], ["Bar: 18 on top; p, p, p, p, p, 3 below.", "Write 5p + 3 = 18."], "“5 pens at p each is 5p. In all means equal to the total.”"),
        ([PWB(30, ["x", "x", 6])], ["Lay strips x, x, 6 under a strip of 30.", "Read the parts to the whole: 2x + 6 = 30.", "Take the 6 strip away: 30 − 6 = 2x."], ["Bar: 30 on top; x, x, 6 below.", "Write 2 equations from it."], "“The parts make the whole, so we can start with the parts or the whole.”"),
        ([RTQ("× 2 + 3", [7]), PWB(17, ["n", "n", 3])], ["Put 2 cups (2n) and 3 counters on the desk: 2n + 3.", "Swap them: 3 counters, then 2 cups.", "The total is the same: 17."], ["Bar: n, n, 3 and bar: 3, n, n.", "Both bars are 17 long."], "“We can add in any order: 2n + 3 = 3 + 2n.”"),
    ],
    "exit": [
        ([PWB(35, ["b", "b", "b", "b", "b"])], ["Lay 5 strips labeled b under a strip of 35.", "Count the b strips: 5."], ["Bar: 35 on top, 5 parts of b.", "Write 5b = 35."], "“5 lots of b is equal to 35.”"),
        ([RTQ("× 4 + 3", [5]), PWB(23, ["m", "m", "m", "m", 3])], ["Hide a number under a cup: m.", "Make 4 cups (4m), then add 3 counters.", "The answer is 23: 4m + 3 = 23."], ["Draw a machine: m → × 4 → + 3 → 23.", "Write each step in order."], "“We write the steps in the order we do them.”"),
    ],
})

L["warm4_guides"] = [
    _W("In this box we multiply 12 × 6.", ["Think 10 × 6 = 60.", "Add 2 × 6 = 12.", "Write 72."],
       "12 groups of 6 is 10 groups of 6 and 2 more groups of 6.", "Frame: “12 times 6 is ___.”", "Multiplication chart: column 6, down to row 12.",
       "Writing 62 or 66. Response: “10 sixes is 60. 2 more sixes?”", [{"k": "multchart", "col": 6, "hit": [12, 6]}, {"k": "array", "rows": 12, "cols": 6}],
       (["Make 12 rows of 6 counters.", "Count 10 rows (60), then 2 rows (12)."], ["Draw an array 12 by 6.", "Split it into 10 rows and 2 rows."], "“12 × 6 is 10 sixes and 2 sixes.”")),
    _W("In this box we round 4,862 to the nearest hundred.", ["Find the hundreds before and after: 4,800 and 4,900.", "Look at the tens: 6.", "Closer to 4,900."],
       "4,862 is past 4,850, the middle, so it is closer to 4,900.", "Frame: “4,862 is closer to ___.”", "Number line 4,800 to 4,900.",
       "Writing 4,800 or 4,860. Response: “Hundreds only. Is it past 4,850?”",
       [{"k": "numberline", "from": 4800, "to": 4900, "step": 10, "labels": [4800, 4850, 4900], "marks": [4862]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4862}],
       (["Show 4,862 with place value counters.", "Ask: 48 hundreds or 49 hundreds? 62 is more than 50."], ["Draw a line from 4,800 to 4,900 with 4,850 in the middle.", "Mark 4,862: past the middle."], "“Past the middle, so we round up to 4,900.”")),
    _W("In this box we change 3 m to centimeters.", ["1 m = 100 cm.", "3 m = 3 × 100.", "Write 300."],
       "A meter is 100 centimeters, so 3 meters is 3 groups of 100 centimeters.", "Frame: “3 meters is ___ centimeters.”", "A meter stick.",
       "Writing 30 or 3,000. Response: “1 m is 100 cm. How many hundreds?”",
       [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 100, "total": "?", "answer": 300, "unit": "cm"}],
       (["Lay 3 meter sticks end to end.", "Count in hundreds: 100, 200, 300 cm."], ["Bar of 3 equal parts, each 100 cm.", "Total 300 cm."], "“Each meter is 100 centimeters.”")),
    _W("In this box we find one fifth of 35.", ["Share 35 into 5 equal groups.", "35 ÷ 5 = 7.", "Write 7."],
       "One fifth means 1 of 5 equal parts, so we divide 35 by 5.", "Frame: “One fifth of 35 is ___.”", "Bar model of 35 in 5 parts.",
       "Writing 30 (35 − 5) or 175. Response: “5 equal parts. How big is one?”",
       [{"k": "barmodel", "mode": "share", "total": 35, "groups": 5, "each": "?", "answer": 7}, {"k": "fractionbar", "den": 5, "shaded": 1}],
       (["Take 35 counters.", "Share them into 5 equal groups.", "Count one group: 7."], ["Draw a bar of 35 cut into 5 equal parts.", "Write 7 in each part."], "“One fifth is one of 5 equal parts.”")),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Equations with letters are Grade 6 (6.EE.B.6-7)."
