"""Grade 5 · Find pairs of values (G5 W32).
Sources: WRM Year 6 Spring Block 2 (Algebra) Step 9 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). An equation with 2 unknowns has many pairs of values; find them systematically: fix one unknown, work
out the other, go in order, include 0 (a + b = 5: 0 and 5, 1 and 4 ...). Products use factor pairs (ab = 18);
differences (e − f = 6); 2-step rules (3a + b = 12). Whole numbers 0 and up only. Pictures: a shape equation and
2-row tables (one unknown fixed in order, the other to write in). Simplified for Grade 5 (SPED / ELL). Test formats
practised: 4-option multiple choice, "circle all", True / False, a 2-step money problem with its own working grid,
"Explain". Year build yb64."""
import svg
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, shapes_eq, BX, T, INK,
                        WR, BOX, GRID_T)

SP = "&nbsp;&nbsp;&nbsp;"
P2 = lambda *x: fr(SP.join(x))


def ptab(a, b, avals, bvals, cw=78, rh=64, fs=36):
    """a 2-row table: the first row (a) is fixed in order, the second (b) to find. '?' = a write-in box."""
    n = len(avals)
    lw = max(92, max(len(a), len(b)) * fs * 0.58 + 22)
    out = ""
    for r, (name, vals) in enumerate(((a, avals), (b, bvals))):
        y = 4 + r * rh
        out += (f'<rect x="4" y="{y}" width="{lw}" height="{rh}" fill="#dcebfa" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
                + T(4 + lw / 2, y + rh / 2 + fs * 0.36, name, fs, w="700"))
        for i, v in enumerate(vals):
            x = 4 + lw + i * cw
            out += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
            if str(v) == "?":
                out += BX(x + 8, y + 8, cw - 16, rh - 16, 1.8)
            else:
                out += T(x + cw / 2, y + rh / 2 + fs * 0.36, str(v), fs, w="400")
    s = svg._svg(round(8 + lw + n * cw), 8 + 2 * rh, out)
    return WR(s, "?" in [str(v) for v in avals + bvals])


WARM4 = [
    calc("12 × 12 =", "144", "Multiply", "fluency"),
    calc("−3 + 8 =", "5", "Negative numbers", "last week"),
    Wm(wq("Simplify the ratio.", None, "4 : 8 = 1 : {B}"), "2", "4 : 8 = 1 : ___", "Ratio", "last week"),
    Wm(wq("Find the mean of 3, 5 and 7.", None, "{B}"), "5", "The mean of 3, 5 and 7 = ___", "Statistics", "last term"),
]

L = dict(
    id="G5_Find_pairs_of_values", warm_h=30, check_h=46,
    tools=["ruletable", "multchart", "grid"],
    grade="Grade 5",
    title="Find pairs of values",
    ican="I can find all the pairs of values for an equation with 2 unknowns.",
    ccss="4.OA.B.4, 6.EE.B.6",
    wrm="WRM Year 6 · Spring Block 2 · Step 9",
    prereq=[
        calc("18 ÷ 3 =", "6", "Divide", "check"),
        dict(q=wq("Find a.", None, "a + 3 = 10" + SP + "a = {B}"), a="7", slide="a + 3 = 10, a = ___"),
        dict(q=f'Which is a factor pair of 12? Circle.{mc(["3 × 4", "5 × 2", "6 + 6"])}', a="a) 3 × 4", slide="A factor pair of 12: 3 × 4, 5 × 2 or 6 + 6?"),
    ],
    intro=dict(
        vocab=[("unknown", "a letter or shape for a number we do not know"), ("pair of values", "2 numbers that make the equation true: a = 2, b = 3"),
               ("systematic", "in order, so we find every pair")],
        svg=shapes_eq(["circle", "+", "square", "=", "5"]),
        rule="Fix one unknown. Work out the other. Go in order from 0 to find every pair.",
        stem="In a + b = ___, if a = ___ then b = ___.",
    ),
    ido=[
        dict(wide=True, prompt="a + b = 5. Find every pair of whole numbers.", svg=ptab("a", "b", [0, 1, 2, 3, 4, 5], ["?"] * 6), work="",
             a="5, 4, 3, 2, 1, 0", notes="Fix a = 0: b = 5. a = 1: b = 4. Go in order to a = 5: b = 0. 6 pairs. Going in order means we miss none."),
        dict(wide=True, prompt="a × b = 15. Find every pair of whole numbers.", svg=ptab("a", "b", [1, 3, 5, 15], ["?"] * 4), work="",
             a="15, 5, 3, 1", notes="Factor pairs of 15: 1 × 15, 3 × 5. Swap them too: 5 × 3, 15 × 1. 2 and 4 do not divide 15."),
    ],
    wedo=[
        dict(wide=True, prompt="e − f = 6. e is 10 or less. Find every pair.", svg=ptab("e", "f", [6, 7, 8, 9, 10], ["?"] * 5), work="", a="0, 1, 2, 3, 4"),
        dict(prompt="ab = 18. Complete the pairs.", work=P2("1 × {B}", "2 × {B}", "3 × {B}"), a="18; 9; 6"),
        dict(prompt="Which pair makes 2a + b = 10 true? Circle.", work=mc(["a = 2, b = 5", "a = 3, b = 4", "a = 4, b = 3", "a = 1, b = 7"]), a="b) 6 + 4 = 10"),
    ],
    youdo=[
        dict(stars=1, prompt="a + b = 4. Find every pair.", svg=ptab("a", "b", [0, 1, 2, 3, 4], ["?"] * 5), work="", a="4, 3, 2, 1, 0"),
        dict(stars=1, prompt="m × n = 12. Complete the pairs.", work=P2("1 × {B}", "2 × {B}", "3 × {B}"), a="12; 6; 4 (and 4 × 3, 6 × 2, 12 × 1)"),
        dict(stars=1, prompt="x + y = 10. Find y.", work=P2("x = 3, y = {B}", "x = 7, y = {B}"), a="7; 3"),
        dict(stars=2, prompt="Circle all the pairs that make p − q = 5.", work=mc(["p = 9, q = 4", "p = 5, q = 0", "p = 4, q = 9", "p = 12, q = 7"]),
             a="a), b) and d)"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("a = 4, b = 5: a + b = 9", "a = 3, b = 3: ab = 6", "a = 6, b = 2: a ÷ b = 3"),
             a="True, False (9), True"),
        dict(stars=2, prompt="3a + b = 12. Find every pair.", svg=ptab("a", "b", [0, 1, 2, 3, 4], ["?"] * 5), work="", a="12, 9, 6, 3, 0"),
        dict(stars=3, prompt="Pens cost QR 2. Pencils cost QR 1. Sara spends QR 7. She buys at least 1 of each. Find every pair.",
             svg=ptab("pens", "pencils", [1, 2, 3], ["?"] * 3), work="", a="5, 3, 1 (2 × 1 + 5 = 7; 2 × 2 + 3 = 7; 2 × 3 + 1 = 7)", multistep=True),
        dict(stars=3, prompt="ab + b = 18. Tiny says: “a and b must both be odd.” Circle True or False. Test a = 2, b = 6.",
             work=TF + fr("2 × 6 + 6 = {B}"), a="False. 12 + 6 = 18 and 2 and 6 are even.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="a + b = 8. Find every pair in order.", svg=ptab("a", "b", list(range(9)), ["?"] * 9, cw=66), work="",
             a="8, 7, 6, 5, 4, 3, 2, 1, 0"),
        dict(wide=True, prompt="ab = 24. Write 3 pairs.", work=P2("{B} × {B}", "{B} × {B}", "{B} × {B}"), a="e.g. 1 × 24, 2 × 12, 3 × 8, 4 × 6"),
    ],
)
L["student_intro"] = "In this lesson we will find pairs of values. We fix one number, then work out the other."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a number line for box 2, counters for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 2 · Step 9 · Find pairs of values"
L["guide"] = guide(
    one="An equation with 2 unknowns has many pairs of values, and we find them systematically, fixing one unknown and working out the other: “In a + b = ___, if a = ___ then b = ___.”",
    dnm="go in order from 0 so no pair is missed; 0 counts; a = 1, b = 4 and a = 4, b = 1 are different pairs. ab means a × b.",
    model="A 2-row table: the first unknown fixed in order (0, 1, 2 ...), the second written underneath. Shapes first (circle + square = 5), then letters.",
    avoid="Negative numbers and decimals (not the focus); guessing pairs at random; reading ab as a 2-digit number.",
    strands=["multiply (fluency)", "negative numbers (last week)", "ratio (last week)", "the mean (last term)"],
    checks=["18 ÷ 3 = 6.", "a + 3 = 10, so a = 7.", "A factor pair of 12: 3 × 4."],
    gate="if one-unknown equations (a + 3 = 10) are not secure, solve those with a bar model first.",
    vocab=[("unknown", "a letter for a number we do not know"), ("pair of values", "2 numbers that make it true"), ("systematic", "in order")],
    words=["“Fix a. What must b be?”", "“Did we start at 0?”", "“Have we found them all? How do you know?”"],
    routine="Fix the first unknown at 0, find the second, add 1, repeat, stop when the second cannot be a whole number.",
    route=["circle + square = 5 with shapes.", "a + b = 5 in a table, in order.", "a × b = 15: factor pairs.", "e − f = 6.", "ab = 18; 2a + b = 10.", "3a + b = 12."],
    ido_watch=["<b>Starts at 1 (misses 0 and 5):</b> “Can a be 0?”", "<b>Writes 2 × 7 for 15:</b> “Does 2 divide 15?”"],
    talk="Partner A fixes a; partner B says b: “If a = ___ then b = ___.” Swap after each pair.",
    wedo_watch=["<b>Writes f = 16 for e = 10:</b> “e − f = 6: 10 − ? = 6.”", "<b>Reads ab as a 2-digit number:</b> “ab means a × b.”"],
    stuck="Use counters: 5 counters split into 2 groups in every way, in order.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts on the tables.",
    skip="Protect: sums in order and factor pairs (★). Leave the money problem and Tiny until secure.",
    exits=["All 9 pairs, in order with 0. Shows: systematic listing.", "3 factor pairs of 24. Shows: uses factor pairs."],
    show="Show Tiny: for ab + b = 18, “a and b must both be odd.” “Is Tiny correct?” (No: a = 2, b = 6 gives 12 + 6 = 18.)",
    stems="“In a + b = ___, if a = ___ then b = ___.” “I go in order so I find every pair.” “___ and ___ is a pair because ___.”",
    support="Counters, a 2-row table, a multiplication chart, a rule table (in, out).",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: unknown, pair of values, systematic.",
                      point="One equation can have many answers: 5 counters can split as 0 and 5, 1 and 4 ... Going in order shows we have them all.",
                      ell="Point to the circle, then the square: “2 unknowns.” Students echo “If a = 1 then b = 4.”",
                      student="“If a = 2 then b = 3.” Rehearse: choral, partner, on your own.",
                      tier2="Split 5 real counters into 2 cups in every way, in order.",
                      watch="Students who stop after 1 pair. Response: “Is there another pair?”")

R = lambda rule, ins, outs: {"k": "ruletable", "rule": rule, "inputs": ins, "outputs": outs}

attach(L, {
    "prereq": [
        N("In this problem we divide.", "18 ÷ 3 = 6.", ["3 × ? = 18."], "Frame: “18 ÷ 3 = ___.”", "Multiplication chart.", "Writing 15. Response: “÷ means how many 3s.”",
          tools=[{"k": "multchart", "col": 3}]),
        N("In this problem we find 1 unknown.", "a + 3 = 10, so a = 10 − 3 = 7.", ["10 − 3 = 7."], "Frame: “a = ___ because ___.”", "Bar model.",
          "Writing 13. Response: “What adds to 3 to make 10?”", stuck="Gate: if this is not secure, solve one-unknown equations with a bar model first.",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": ["a", 3]}]),
        N("In this problem we find a factor pair.", "3 × 4 = 12 (or 1 × 12, 2 × 6).", ["Think: what × what = 12?"], "Frame: “___ × ___ = 12.”", "Arrays of 12.",
          "Writing 6 + 6. Response: “× not +.”", tools=[{"k": "array", "rows": 3, "cols": 4}]),
    ],
    "ido": [
        N("In this problem we list every pair.", "Fixing a in order from 0 to 5 gives every b once: 6 pairs, none missed.",
          ["a = 0: b = 5.", "a = 1: b = 4.", "Keep going to a = 5.", "Count the pairs: 6."], "Frame: “If a = ___ then b = ___.”",
          "5 counters, 2 cups.", "Starting at 1. Response: “Can a be 0?”", say="“Fix a. What must b be?”", tools=[R("5 −", [0, 1, 2, 3, 4, 5], [])]),
        N("In this problem the unknowns multiply.", "a × b = 15: only the factor pairs work: 1 and 15, 3 and 5, then swapped.",
          ["1 × 15.", "3 × 5.", "5 × 3.", "15 × 1."], "Frame: “___ × ___ = 15.”", "Arrays of 15.", "Writing 2 × 7.5. Response: “Whole numbers only.”",
          student="“I use factor pairs.”", tools=[{"k": "multchart", "col": 5}]),
    ],
    "wedo": [
        N("In this problem the unknowns subtract.", "e − f = 6: f is always 6 less than e: 0, 1, 2, 3, 4.", ["e = 6: f = 0.", "e = 7: f = 1.", "Keep going."],
          "Partners say “If e = ___ then f = ___.”", "Number line.", "Adding (f = 12). Response: “e − f = 6.”", tools=[R("− 6", [6, 7, 8, 9, 10], [])]),
        N("In this problem ab = 18.", "ab means a × b: 1 × 18, 2 × 9, 3 × 6.", ["1 × 18.", "2 × 9.", "3 × 6."], "Frame: “ab means a × b.”",
          "Multiplication chart.", "Reading ab as 18 = a and b digits. Response: “ab is a × b.”", tools=[{"k": "multchart", "col": 6}]),
        N("In this problem we test pairs.", "2a + b: a = 3, b = 4 gives 6 + 4 = 10.", ["Test each pair.", "2 × a first, then + b.", "Circle b)."],
          "Frame: “2 × ___ + ___ = ___.”", "Rule table.", "Doing 2 + a. Response: “2a means 2 × a.”", tools=[R("× 2 + b", [3], [])]),
    ],
    "youdo": [
        N("In this problem we list every pair.", "a + b = 4: 4, 3, 2, 1, 0.", ["a = 0: b = 4.", "Keep going."], "Frame: “If a = ___ then b = ___.”",
          "4 counters.", "Missing a = 0. Response: “Start at 0.”", tell="“Go in order.”", tools=[R("4 −", [0, 1, 2, 3, 4], [])]),
        N("In this problem m × n = 12.", "1 × 12, 2 × 6, 3 × 4.", ["Factor pairs of 12."], "Frame: “___ × ___ = 12.”", "Arrays of 12.",
          "Writing 2 × 10. Response: “× not +.”", tell="“Use factor pairs.”", tools=[{"k": "multchart", "col": 4}]),
        N("In this problem we fix x.", "x = 3: y = 7; x = 7: y = 3.", ["10 − 3.", "10 − 7."], "Frame: “If x = ___ then y = ___.”", "10 counters.",
          "Writing 13. Response: “x + y = 10.”", tell="“What makes 10?”", tools=[R("10 −", [3, 7], [])]),
        N("In this problem we circle all the pairs.", "9 − 4 = 5, 5 − 0 = 5, 12 − 7 = 5. 4 − 9 is not 5.", ["Test each.", "Circle a), b), d)."],
          "Frame: “___ − ___ = 5.”", "Number line.", "Circling 4 and 9. Response: “p − q: p first.”", tell="“Test every pair.”", tools=[R("− 5", [9, 5, 12], [])]),
        N("In this problem we check 3 statements.", "4 + 5 = 9 (True); 3 × 3 = 9, not 6 (False); 6 ÷ 2 = 3 (True).", ["Test each.", "Circle."],
          "Frame: “This is false because ___.”", "Multiplication chart.", "Reading ab as 3 + 3. Response: “ab is a × b.”", tell="“ab means a × b.”",
          tools=[{"k": "multchart", "col": 3}]),
        N("In this problem 3a + b = 12.", "a = 0: 12; a = 1: 9; a = 2: 6; a = 3: 3; a = 4: 0.", ["3 × a first.", "12 − 3a = b."], "Frame: “3 × ___ + ___ = 12.”",
          "Rule table.", "Doing 3 + a. Response: “3a means 3 × a.”", tell="“3a means 3 × a.”", tools=[R("12 − 3 ×", [0, 1, 2, 3, 4], [])]),
        N("In this problem we find what Sara buys.", "2 × pens + pencils = 7: 1 pen and 5 pencils, 2 and 3, 3 and 1.", ["1 pen: QR 2, 5 pencils.", "2 pens: QR 4, 3 pencils.", "3 pens: QR 6, 1 pencil."],
          "Pre-teach “at least 1 of each”. Frame: “___ pens and ___ pencils.”", "Coins: QR 7 in 1s.", "Including 0 pens. Response: “At least 1 of each.”",
          tell="“Fix the pens first.”", reveals="Finds pairs in a money story. Skip if overloaded.", tools=[R("7 − 2 ×", [1, 2, 3], [])]),
        N("In this problem we test Tiny.", "a = 2, b = 6: 2 × 6 + 6 = 18, and both are even, so Tiny is wrong.", ["2 × 6 = 12.", "12 + 6 = 18.", "Circle False."],
          "Frame: “Tiny is wrong because ___.”", "Rule table.", "Agreeing without testing. Response: “Test a = 2, b = 6.”", tell="“1 example can prove it false.”",
          reveals="Uses a counterexample. Skip if overloaded.", tools=[R("× b + b", [2], [])]),
    ],
    "exit": [
        N("In this problem we list every pair.", "8, 7, 6, 5, 4, 3, 2, 1, 0.", ["In order from 0."], "Read the question aloud.", "Read aloud; no prompting.",
          "Missing 0 or 8. Note it.", reveals="Systematic listing with 0."),
        N("In this problem ab = 24.", "1 × 24, 2 × 12, 3 × 8, 4 × 6.", ["Factor pairs."], "Read the question aloud.", "Read aloud.",
          "Writing sums. Note it.", reveals="Uses factor pairs."),
    ],
})
