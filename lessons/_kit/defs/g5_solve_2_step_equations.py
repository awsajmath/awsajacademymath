"""Grade 5 · Solve 2-step equations.
Sources: WRM Y6 Spring Block 2 (Algebra) Step 8 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). A 2-step equation has 2 operations on the letter (2s + 2 = 10: × 2, then + 2). We undo them in
reverse: the + or − first, then the × or ÷, and we do the same to both sides to keep it balanced. Then we check by
substituting back. Models: a level balance with letter cubes and counters, cups hiding equal counters, an equation bar
model. Then the subtraction case (add first), word problems (Joud's number, ages) and a perimeter problem.
Pictures are our own. Test formats practised: multiple choice, "circle all that apply", True / False with "Explain",
multi-step problems with their own working grid. Year build yb68."""
from defs._yb68 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, calc, mc, choices, xcubes, ebar, abal,
                        rect_dims)

BAR = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}
CT = lambda n: {"k": "counters", "n": n, "color": "yellow"}
RT = lambda rule, ins: {"k": "ruletable", "rule": rule, "inputs": ins}
GRID = {"k": "grid", "cols": 12, "rows": 8}

WARM4 = [
    calc("7 × 9 =", "63", "Multiplication facts", "fluency"),
    Wm(wq("a = 5. Find the value of 3a + 2.") + fr("3a + 2 = {B}"), "17", "a = 5. Find the value of 3a + 2.", "Substitution", "last week"),
    Wm(wq("Find 1/4 of 80.") + fr("{B}"), "20", "Find 1 quarter of 80.", "Fractions", "last month"),
    calc("2,406 × 3 =", "7,218", "Multiply", "last term"),
]

L = dict(
    id="G5_Solve_2_step_equations", warm_h=30, check_h=46,
    tools=["barmodel", "counters", "ruletable", "grid"],
    grade="Grade 5",
    title="Solve 2-step equations",
    ican="I can solve a 2-step equation. I undo the + or − first, then the × or ÷.",
    ccss="3.OA.D.8, 6.EE.B.7",
    wrm="WRM Year 6 · Spring Block 2 · Step 8",
    prereq=[
        dict(q=wq("Solve the equation.") + fr("a + 4 = 20 &nbsp; a = {B}"), a="16", slide="a + 4 = 20. What is a?"),
        dict(q=wq("Solve the equation.") + fr("3a = 30 &nbsp; a = {B}"), a="10", slide="3a = 30. What is a?"),
        dict(q=wq("What undoes + 5? Circle it.") + mc(["+ 5", "− 5", "× 5"]), a="b) − 5", slide="What undoes + 5?"),
    ],
    intro=dict(
        vocab=[("equation", "2 sides that are equal, with an = sign"), ("inverse", "the opposite operation: − undoes +, ÷ undoes ×"),
               ("both sides", "the left side and the right side of the = sign")],
        svg=abal(["s", "s", 2], [10], caps=("2s + 2", "10")),
        rule="Undo the + or − first. Then undo the × or ÷. Do the same to both sides. Check: put your answer back in.",
        stem="First I subtract ___ from both sides. Then I divide both sides by ___. So x = ___.",
    ),
    ido=[
        dict(prompt="The scale is level. Solve 2s + 2 = 10.", svg=abal(["s", "s", 2], [10]), work=frs("2s = {B}", "s = {B}"), a="8; 4",
             notes="Take 2 counters off both sides: 2s = 8. Share 8 between 2 cubes: s = 4. Check: 2 × 4 + 2 = 10."),
        dict(prompt="Solve 3x + 3 = 21.", svg=ebar([("x", 1), ("x", 1), ("x", 1), ("3", 1)], "21"), work=frs("3x = {B}", "x = {B}"), a="18; 6",
             notes="The bar shows 3 parts of x and a part of 3. Remove the 3: 21 − 3 = 18. 3 equal parts: 18 ÷ 3 = 6."),
        dict(prompt="Solve 4t − 4 = 36.", work=frs("4t = {B}", "t = {B}"), a="40; 10",
             notes="Here 4 was taken away, so we add 4 to both sides: 4t = 40. Then divide by 4: t = 10. Check: 40 − 4 = 36."),
    ],
    wedo=[
        dict(prompt="Each box has the same number of counters. There are 16 counters in all. Solve 2y + 4 = 16.",
             svg=xcubes(2, 4, letter="y", total="= 16"), work=frs("2y = {B}", "y = {B}"), a="12; 6"),
        dict(prompt="The bar model shows 3b + 10 = 46. Solve it.", svg=ebar([("b", 1), ("b", 1), ("b", 1), ("10", 1.2)], "46"),
             work=frs("3b = {B}", "b = {B}"), a="36; 12"),
        dict(prompt="Solve 5x + 1 = 31. Circle the value of x.", work=mc(["x = 6", "x = 7", "x = 30", "x = 150"]), a="a) x = 6 (5x = 30)"),
        dict(prompt="Ebtisam solves 2x + 6 = 20: “20 ÷ 2 = 10. 10 − 6 = 4. So x = 4.” Circle True or False. Explain.",
             work=TF + frs("2x = {B}", "x = {B}"), a="False. Subtract 6 first: 2x = 14, x = 7. Check: 2 × 4 + 6 = 14, not 20."),
    ],
    youdo=[
        dict(stars=1, prompt="Solve 3x + 2 = 14.", work=frs("3x = {B}", "x = {B}"), a="12; 4"),
        dict(stars=1, prompt="The bar model shows 2a + 9 = 21. Solve it.", svg=ebar([("a", 1), ("a", 1), ("9", 1)], "21"),
             work=frs("2a = {B}", "a = {B}"), a="12; 6"),
        dict(stars=1, prompt="Each box has the same number of counters. Solve 3n + 2 = 17.", svg=xcubes(3, 2, letter="n", total="= 17"),
             work=frs("3n = {B}", "n = {B}"), a="15; 5"),
        dict(stars=2, prompt="Solve 10g − 2 = 46.", work=frs("10g = {B}", "g = {B}"), a="48; 4.8"),
        dict(stars=2, prompt="x = 4. Circle all the equations that are true.",
             work=choices(["2x + 1 = 9", "3x − 2 = 10", "5x + 4 = 20", "4x − 6 = 10"]), a="2x + 1 = 9, 3x − 2 = 10 and 4x − 6 = 10 (5 × 4 + 4 = 24)"),
        dict(stars=2, prompt="Joud thinks of a number, n. She doubles it. Then she adds 3. She gets 15. Write an equation. Find n.",
             work=fr("n = {B}"), a="2n + 3 = 15, so 2n = 12 and n = 6", multistep=True),
        dict(stars=3, prompt="The perimeter of the rectangle is 40 cm. Find x. Then find the area.",
             svg=rect_dims("(2x + 1) cm", "5 cm", w=380, h=150), work=frs("x = {B}", "Area = {B} cm²"),
             a="x = 7 (2 × (2x + 1) + 10 = 40, so 2x + 1 = 15); area = 15 × 5 = 75 cm²", multistep=True),
        dict(stars=3, prompt="Ahmed is y years old. Badr is 3 years older. Their ages add up to 25. How old is each?",
             work=frs("Ahmed = {B}", "Badr = {B}"), a="y + y + 3 = 25, so 2y = 22: Ahmed 11, Badr 14", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Solve 3b + 4 = 19. Show both steps.", work=frs("3b = {B}", "b = {B}"), a="15; 5"),
        dict(wide=True, prompt="Solve 26 = 4b + 2. Then check your answer.", work=frs("4b = {B}", "b = {B}"), a="24; 6 (4 × 6 + 2 = 26)",
             multistep=True),
    ],
)
L["student_intro"] = "In this lesson we will solve 2-step equations. We undo the + or − first, then the × or ÷."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, letter cubes and counters for box 2, a bar of 4 parts for box 3 and a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 2 · Step 8 · Solve 2-step equations"
L["guide_url"] = "https://drive.google.com/file/d/1j_Mz85wWZ_EwqTmll52KerHUrlGyNO3H/view"
L["guide"] = guide(
    one="A 2-step equation is solved by undoing its 2 operations in reverse, the + or − first, then the × or ÷, doing the same to both sides: “First I subtract ___ from both sides; then I divide both sides by ___, so x = ___.”",
    dnm="undo the last operation first and keep the equation balanced (same to both sides). Say “subtract 2 from both sides”, never “move the 2 over”.",
    model="A level balance with letter cubes and counters, cups hiding equal counters, then an equation bar model beside the written steps.",
    avoid="Jumping to a rule with no model; dividing before subtracting; negative answers.",
    strands=["multiplication facts (fluency)", "substitution (last week)", "fractions of amounts (last month)", "4-digit × 1-digit (last term)"],
    checks=["a + 4 = 20, so a = 16.", "3a = 30, so a = 10.", "− 5 undoes + 5."],
    gate="if 1-step equations are not secure, stay there. Build 2 cups and 7 counters on one pan, 11 counters on the other, and undo one step at a time.",
    vocab=[("equation", "2 sides that are equal, with an = sign"), ("inverse", "the opposite operation: − undoes +, ÷ undoes ×"),
           ("both sides", "the left side and the right side of the = sign")],
    words=["“What happened to x? In what order?”", "“To keep it balanced, do the same to both sides.”",
           "“Undo the + or − first, then the × or ÷.”", "“Check it: put your answer back in.”"],
    routine="Say what happened to the letter (× 2, then + 2). Undo the + or − on both sides. Undo the × or ÷ on both sides. Check by substituting.",
    route=["Recap 1-step equations: a + 4 = 20, 3a = 30.", "Build 2s + 2 = 10 on a level balance.", "Say what happened to s: × 2, then + 2.",
           "Take 2 off both sides: 2s = 8. Share: s = 4.", "Bar model beside the written steps: 3x + 3 = 21.",
           "Only then the subtraction case (add first) and word problems."],
    ido_watch=["<b>Divides first (10 ÷ 2 = 5, then 5 − 2 = 3):</b> “Which happened to s last? Undo that one first.”",
               "<b>Takes 2 off one side only:</b> “Is the scale still level? Do the same to both sides.”"],
    talk="Partner A says what happened to the letter. Partner B says the 2 undo steps with “both sides”. Swap.",
    wedo_watch=["<b>Agrees with Ebtisam:</b> “Put x = 4 back in. Do you get 20?”", "<b>Circles 30 for 5x + 1 = 31:</b> “30 is 5x. What is 1 x?”"],
    stuck="Give cups and counters: hide the same number under each cup, then take counters off both sides.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Multi-step problems have a grid to work on.",
    skip="Protect: subtract then divide on equations like 3x + 2 = 14, with a check. Leave the perimeter (★★★ 7) and the ages (★★★ 8) until the order is secure.",
    exits=["3b = 15, b = 5.", "4b = 24, b = 6, check 4 × 6 + 2 = 26."],
    show="Show Ebtisam's “20 ÷ 2 = 10, 10 − 6 = 4”. “Do you agree? Put 4 back in. What went wrong?” Subtract 6 first: x = 7.",
    stems="“First I subtract ___ from both sides.” “Then I divide both sides by ___.” “So x = ___.” “I checked by putting my answer back in.”",
    support="Cups and counters, letter cubes, a balance picture, bar model strips, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: equation, inverse and both sides.",
                      point="The scale is level, so both sides are worth the same: 2s + 2 = 10. Take 2 off both sides and it stays level: 2s = 8, so s = 4. Undoing keeps the 2 sides equal.",
                      ell="Point to each pan: “left side”, “right side”, “both sides”. Act out taking 2 counters off each pan. Students echo: “I subtract 2 from both sides.”",
                      student="“First I subtract 2 from both sides. Then I divide both sides by 2. So s = 4.” Choral, partner, alone.",
                      tier2="Real cups and counters on a paper balance: hide 4 under each cup, add 2, match 10 on the other side.",
                      watch="Students who say “move the 2 over”. Response: “We take 2 from both sides to keep it level.”")

attach(L, {
    "prereq": [
        N("In this problem we solve a 1-step equation.", "4 was added to a. The inverse is − 4: 20 − 4 = 16.", ["Say what happened to a: + 4.", "Do − 4.", "a = 16."],
          "Frame: “a + 4 = 20, so a = ___.”", "Bar model: 20 split into a and 4.", "Writing 24 (added). Response: “What undoes + 4?”",
          tools=[BAR(20, ["?", 4])]),
        N("In this problem we solve a 1-step equation.", "3a means 3 × a. The inverse is ÷ 3: 30 ÷ 3 = 10.", ["3a is 3 × a.", "Do ÷ 3.", "a = 10."],
          "Frame: “3a = 30, so a = ___.”", "3 cubes on one pan, 30 counters on the other: share.", "Writing 27 (30 − 3). Response: “3a is 3 × a. What undoes × 3?”"),
        N("In this problem we find the inverse.", "Subtraction undoes addition: + 5 then − 5 gets back to the start.", ["Start at 10.", "+ 5 is 15.", "− 5 is 10 again."],
          "Frame: “− 5 undoes + 5.”", "Number line: jump forward 5, then back 5.", "Circling × 5. Response: “Do it on the number line. Are you back at the start?”"),
    ],
    "ido": [
        N("In this problem we solve 2s + 2 = 10 on a balance.", "The scale is level. Take 2 counters off both sides: 2s = 8. 2 cubes are worth 8, so 1 cube is 4. Undoing keeps it level.",
          ["Say: “× 2, then + 2.”", "Subtract 2 from both sides: 2s = 8.", "Divide both sides by 2: s = 4.", "Check: 2 × 4 + 2 = 10."],
          "Frame: “First I subtract ___. Then I divide by ___.”", "Paper balance with cups and counters.", "Dividing first (10 ÷ 2 = 5, 5 − 2 = 3). Response: “What happened last? Undo that first.”",
          say="“To keep it balanced, do the same to both sides.”", tools=[CT(10)]),
        N("In this problem we use a bar model.", "The bar is 21: 3 parts of x and a part of 3. Remove the 3: 18 is left for the 3 x parts, so x = 6.",
          ["Remove the 3: 21 − 3 = 18.", "3x = 18.", "18 ÷ 3 = 6."], "Frame: “The x parts make ___. Each x is ___.”",
          "Paper strip: cut off the 3, fold the rest into 3.", "Writing 8 (21 ÷ 3 − 1). Response: “Remove the 3 from the whole bar first.”",
          tools=[BAR(21, ["x", "x", "x", 3])]),
        N("In this problem we add first.", "4 was taken away from 4t. The inverse is + 4 on both sides: 4t = 40. Then ÷ 4: t = 10.",
          ["What happened to t: × 4, then − 4.", "Add 4 to both sides: 4t = 40.", "Divide both sides by 4: t = 10."],
          "Frame: “First I add ___ to both sides.”", "Forced choice: “Add 4 or subtract 4?”", "Subtracting 4 (4t = 32, t = 8). Response: “Check: 4 × 8 − 4 = 28. What undoes − 4?”",
          tools=[RT("× 4 − 4", [10])]),
    ],
    "wedo": [
        N("In this problem we solve with boxes.", "2 boxes and 4 counters are 16. Take 4 away: 12 counters for 2 boxes, so 6 in each box.",
          ["16 − 4 = 12.", "2y = 12.", "12 ÷ 2 = 6."], "Frame: “2 boxes have ___. 1 box has ___.”", "Real boxes or cups and 16 counters.",
          "Writing 8 (16 ÷ 2). Response: “Take the 4 loose counters away first.”", tools=[CT(16)]),
        N("In this problem we solve from a bar model.", "The bar shows 3b + 10 = 46. Remove the 10: 3b = 36. 3 equal parts: b = 12.",
          ["Read 3b + 10 = 46.", "46 − 10 = 36.", "36 ÷ 3 = 12."], "Frame: “3b + 10 = 46, so 3b = ___.”", "Cover the 10 with a card.",
          "Writing b + 10 = 46 (b = 36). Response: “Count the b parts. There are 3.”", tools=[BAR(46, ["b", "b", "b", 10])]),
        N("In this problem we choose the solution.", "5x + 1 = 31. Subtract 1: 5x = 30. Divide by 5: x = 6.", ["31 − 1 = 30.", "30 ÷ 5 = 6.", "Circle a)."],
          "Frame: “5x = ___, so x = ___.”", "Check each option by substituting.", "Circling 30. Response: “30 is 5x. What is 1 x?”"),
        N("In this problem we check Ebtisam's working.", "Ebtisam divided first. 6 was added last, so subtract 6 first: 2x = 14, x = 7. Check: 2 × 7 + 6 = 20.",
          ["Substitute 4: 2 × 4 + 6 = 14.", "14 is not 20: False.", "20 − 6 = 14, 14 ÷ 2 = 7."], "Frame: “Ebtisam is wrong because ___.”",
          "Balance picture: take the 6 off first.", "Circling True. Response: “Put 4 back in. Do you get 20?”"),
    ],
    "youdo": [
        N("In this problem we solve 3x + 2 = 14.", "Subtract 2: 3x = 12. Divide by 3: x = 4.", ["14 − 2 = 12.", "12 ÷ 3 = 4.", "Check: 3 × 4 + 2 = 14."],
          "Frame: “First I subtract ___. Then I divide by ___.”", "Cups and counters: 3 cups and 2 counters.", "Writing 5.33 (14 ÷ 3 first). Response: “Undo the + 2 first.”",
          tell="“Undo the + first. Then divide.”"),
        N("In this problem we use a bar model.", "2a + 9 = 21. Remove 9: 2a = 12. a = 6.", ["21 − 9 = 12.", "12 ÷ 2 = 6."],
          "Frame: “The a parts make ___.”", "Cover the 9 with a card.", "Writing 12 for a. Response: “12 is 2 a parts. What is 1 part?”",
          tell="“Remove the number part. Then share.”", tools=[BAR(21, ["a", "a", 9])]),
        N("In this problem we solve with boxes.", "3 boxes and 2 counters are 17. Remove 2: 15. 15 ÷ 3 = 5 in each box.", ["17 − 2 = 15.", "15 ÷ 3 = 5."],
          "Frame: “3 boxes have ___. 1 box has ___.”", "Real boxes or cups and 17 counters.", "Writing 6.33 (17 ÷ 3). Response: “Take the loose counters away first.”",
          tell="“Take away the loose counters first.”", tools=[CT(17)]),
        N("In this problem we add first.", "2 was taken away, so add 2 to both sides: 10g = 48. g = 4.8.", ["46 + 2 = 48.", "48 ÷ 10 = 4.8."],
          "Frame: “First I add ___ to both sides.”", "Forced choice: “Add 2 or subtract 2?”", "Writing 4.4 (46 − 2). Response: “What undoes − 2?”",
          tell="“− 2 is undone by + 2.”"),
        N("In this problem we circle all that are true.", "Substitute x = 4 in each: 9, 10, 24, 10. 3 equations are true.",
          ["Write 4 under each x.", "Calculate each left side.", "Circle each one that matches."], "Frame: “When x = 4, ___ = ___.”",
          "Do the first one together.", "Circling only 1. Response: “Check every one. There can be more than 1.”", tell="“Check every equation.”"),
        N("In this problem we write and solve.", "Doubles it: 2n. Adds 3: 2n + 3. Gets 15: 2n + 3 = 15. Subtract 3: 2n = 12, n = 6.",
          ["Write 2n + 3 = 15.", "15 − 3 = 12.", "12 ÷ 2 = 6."], "Frame: “Joud's number is ___ because ___.”",
          "Draw a bar: n, n, 3, whole 15.", "Writing 9 (15 ÷ 2 + 3 confusion) or 2n + 3n. Response: “What did Joud do first? Write it in order.”",
          tell="“Write each thing Joud does, in order.”", tools=[BAR(15, ["n", "n", 3])]),
        N("In this problem we use the perimeter.", "Perimeter = 2 lengths + 2 widths: 2(2x + 1) + 10 = 40. So 2 lengths are 30, 1 length is 15. 2x + 1 = 15, x = 7. Area = 15 × 5 = 75 cm².",
          ["40 − 10 = 30 (2 lengths).", "30 ÷ 2 = 15 (1 length).", "2x + 1 = 15, x = 7.", "15 × 5 = 75 cm²."], "Frame: “1 length is ___, so x is ___.”",
          "Label all 4 sides of the rectangle first.", "Using x = 7 as the length (area 35). Response: “The length is 2x + 1, not x.”",
          tell="“Label all 4 sides first.”", tools=[GRID], reveals="Forms and solves an equation from a shape."),
        N("In this problem we solve an age problem.", "Ahmed is y, Badr is y + 3. Together: 2y + 3 = 25. Subtract 3: 2y = 22, y = 11. Badr is 14.",
          ["Write y + y + 3 = 25.", "25 − 3 = 22.", "22 ÷ 2 = 11.", "Badr: 11 + 3 = 14."], "Frame: “Ahmed is ___. Badr is ___.”",
          "Bar model: 2 bars, Badr's has an extra 3.", "Writing 12.5 and 12.5 (halving 25). Response: “Badr is 3 older. Take the 3 away first.”",
          tell="“Badr is older. The ages are not equal.”", tools=[BAR(25, ["y", "y", 3])], reveals="Forms an equation from words."),
    ],
    "exit": [
        N("In this problem we solve 3b + 4 = 19.", "19 − 4 = 15, 15 ÷ 3 = 5.", ["Subtract 4.", "Divide by 3."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 7.67 or 23. Note it.", reveals="Correct order of inverses."),
        N("In this problem we solve and check.", "The equation is the other way around: 4b + 2 = 26. 26 − 2 = 24, 24 ÷ 4 = 6. Check: 4 × 6 + 2 = 26.",
          ["Subtract 2.", "Divide by 4.", "Substitute back."], "Read the question aloud.", "Read aloud.", "Writing 7 (added 2) or no check. Note it.",
          reveals="Solves an equation written the other way around and checks."),
    ],
})


# ---------- 26 Nov additions (qw6): support card on every problem, warm-up guides with tools ----------
from lessons import _gd


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def _cards(kind, cards):
    assert len(cards) == len(L[kind]), (kind, len(cards), len(L[kind]))
    for p, c in zip(L[kind], cards):
        p["guide"] = p.get("guide", "") + c


def _tools(kind, i, tools):
    """give a problem with no Tools row its pre-loaded tools (qw6)."""
    import json as _j, html as _h
    p = L[kind][i]
    if 'class="gtools"' not in p.get("guide", "").split("<h4>")[0]:
        p["guide"] = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>' + p.get("guide", "")


PW = lambda whole, parts, ans=None: dict({"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}, **({"answer": ans} if ans is not None else {}))
FMQ = lambda rules, out, ans: {"k": "functionmachine", "input": "?", "rules": rules, "output": out, "answer": ans}
_tools("prereq", 1, [{"k": "barmodel", "mode": "share", "total": 30, "groups": 3, "each": "?", "answer": 10}])
_tools("prereq", 2, [{"k": "numberline", "from": 0, "to": 15, "step": 1, "marks": [5, 10], "jumps": [[5, 10, "+ 5"], [10, 5, "− 5"]]}])
_tools("wedo", 2, [PW(31, ["x", "x", "x", "x", "x", 1]), FMQ(["× 5", "+ 1"], 31, 6)])
_tools("wedo", 3, [PW(20, ["x", "x", 6]), FMQ(["× 2", "+ 6"], 20, 7)])
_tools("youdo", 0, [PW(14, ["x", "x", "x", 2]), FMQ(["× 3", "+ 2"], 14, 4)])
_tools("youdo", 3, [FMQ(["× 10", "− 2"], 46, 4.8), {"k": "pvchart", "cols": ["T", "O", "t"], "digits": 48}])
_tools("youdo", 4, [{"k": "functionmachine", "input": 4, "rules": ["× 2", "+ 1"], "output": "?", "answer": 9}, {"k": "functionmachine", "input": 4, "rules": ["× 5", "+ 4"], "output": "?", "answer": 24}])
_tools("exit", 0, [PW(19, ["b", "b", "b", 4]), FMQ(["× 3", "+ 4"], 19, 5)])
_tools("exit", 1, [PW(26, ["b", "b", "b", "b", 2]), FMQ(["× 4", "+ 2"], 26, 6)])


def EQ(k, v, op, c, total, ans, ctx=None):
    """support: k v op c = total."""
    mid = total - c if op == "+" else total + c
    undo = f"take away {c}" if op == "+" else f"put {c} back"
    conc = [f"Make {k} cups (each holds {v}) and {c} loose counters: the total is {total}." if op == "+" else
            f"Make {k} cups (each holds {v}). Take {c} counters out: {total} are left.",
            f"Undo {op} {c}: {undo}. Now {mid} counters are in the {k} cups.", f"Share {mid} equally into the {k} cups: {ans} in each."]
    if ctx: conc.insert(0, ctx)
    return _sup(conc, [f"Bar model: {total} on top; {k} boxes of {v} and a box of {c} below." if op == "+" else f"Bar model: {k} boxes of {v} = {total} + {c} = {mid}.",
                       (f"Cover the {c}: {k}{v} = {mid}." if op == "+" else f"{k}{v} = {mid}.") + f" Then {mid} ÷ {k} = {ans}."],
                f"“Undo the {op} first, then the ×. Check: {k} × {ans} {op} {c} = {total}.”",
                [PW(total, [v] * k + [c]) if op == "+" else PW(mid, [v] * k), FMQ([f"× {k}", f"{op} {c}"], total, ans)])


_cards("prereq", [
    _sup(["Take 20 counters. Hide 4.", "Count the rest: a = 16."], ["Bar: 20 = a + 4."], "“What with 4 makes 20?”", [PW(20, ["a", 4], 16)]),
    _sup(["Take 30 counters. Share into 3 cups: 10 each."], ["Bar of 30 in 3 parts of a."], "“3a means 3 lots of a.”", [{"k": "barmodel", "mode": "share", "total": 30, "groups": 3, "each": "?", "answer": 10}]),
    _sup(["Put 5 counters on, then take the 5 off: back where we started."], ["Number line: + 5 jump, then − 5 jump back."], "“The inverse undoes it.”",
         [{"k": "numberline", "from": 0, "to": 15, "step": 1, "marks": [5, 10], "jumps": [[5, 10, "+ 5"], [10, 5, "− 5"]]}]),
])
_cards("ido", [EQ(2, "s", "+", 2, 10, 4, "On a balance: 2 cups and 2 counters on one side, 10 counters on the other. Take 2 off both sides."),
               EQ(3, "x", "+", 3, 21, 6), EQ(4, "t", "−", 4, 36, 10)])
_cards("wedo", [EQ(2, "y", "+", 4, 16, 6), EQ(3, "b", "+", 10, 46, 12), EQ(5, "x", "+", 1, 31, 6),
                EQ(2, "x", "+", 6, 20, 7, "Ebtisam divided first. Check Ebtisam's 4: 2 × 4 + 6 = 14, not 20.")])
_cards("youdo", [EQ(3, "x", "+", 2, 14, 4), EQ(2, "a", "+", 9, 21, 6), EQ(3, "n", "+", 2, 17, 5), _sup(["Undo − 2: add 2 to both sides. 46 + 2 = 48, so 10g = 48.", "Put 48 on a place value chart with counters.", "÷ 10: slide every counter 1 place right: 4.8."],
                      ["Bar model: 10 boxes of g = 46 + 2 = 48.", "48 ÷ 10: each digit moves 1 place right: g = 4.8."], "“Undo the − first, then the ×. Check: 10 × 4.8 − 2 = 46.”",
                      [FMQ(["× 10", "− 2"], 46, 4.8), {"k": "pvchart", "cols": ["T", "O", "t"], "digits": 48}]),
                 _sup(["Put 4 counters in each x cup.", "2x + 1: 2 cups and 1 = 9. True.", "3x − 2: 12 − 2 = 10. True.", "5x + 4: 20 + 4 = 24, not 20. 4x − 6: 16 − 6 = 10. True."],
                      ["Replace x with 4 in each equation."], "“Put 4 in for x. Are both sides the same?”",
                      [{"k": "functionmachine", "input": 4, "rules": ["× 5", "+ 4"], "output": "?", "answer": 24}]),
                 EQ(2, "n", "+", 3, 15, 6, "Joud's number: doubled is 2n, add 3: 2n + 3 = 15."),
                 _sup(["Make the rectangle with string: 2 long sides (2x + 1) and 2 short sides (5).", "40 − 10 = 30 for the 2 long sides: each is 15.", "2x + 1 = 15: 2x = 14, x = 7.", "Area: 15 × 5 = 75 cm²."],
                      ["Bar: 40 = long + 5 + long + 5."], "“Find the long side first. Then solve for x.”", [PW(40, ["?", 5, "?", 5]), {"k": "array", "rows": 5, "cols": 15, "showTotal": True}]),
                 EQ(2, "y", "+", 3, 25, 11, "Ahmed is y, Badr is y + 3: y + y + 3 = 25. Badr is 11 + 3 = 14.")])
_cards("exit", [EQ(3, "b", "+", 4, 19, 5), EQ(4, "b", "+", 2, 26, 6, "26 = 4b + 2 is the same as 4b + 2 = 26.")])

L["warm4_guides"] = [
    _gd(intro="In this box we use a times fact.", steps=["7 × 9: 7 × 10 = 70.", "Take away 1 seven: 63."], point="9 sevens is 10 sevens take away 1 seven.",
        ell="Frame: “7 times 9 is ___.”", tier2="Multiplication chart: row 7, column 9.", watch="Writing 72 or 56.", tools=[{"k": "multchart", "row": 7, "col": 9}],
        support=dict(concrete=["Make 7 rows of 9 counters.", "Or 7 rows of 10, then take 1 from each row: 63."], visual=["Array 7 by 9."], say="“10 sevens is 70. 1 seven less is 63.”",
                     tools=[{"k": "array", "rows": 7, "cols": 9, "showTotal": True}])),
    _gd(intro="In this box we put a number into an expression.", steps=["a is 5.", "3a = 3 × 5 = 15.", "15 + 2 = 17."], point="3a means 3 groups of a.",
        ell="Frame: “When a is 5, 3a + 2 is ___.”", tier2="Write 3 × 5 + 2.", watch="Writing 37 (35 + 2).",
        tools=[{"k": "functionmachine", "input": 5, "rules": ["× 3", "+ 2"], "output": "?", "answer": 17}],
        support=dict(concrete=["Make 3 cups of 5 counters and 2 loose counters.", "Count: 17."], visual=["Bar: a | a | a | 2 with 5 in each a."], say="“3a is 3 cups of a.”",
                     tools=[PW("?", [5, 5, 5, 2], 17)])),
    _gd(intro="In this box we find 1/4 of an amount.", steps=["1/4 means 1 of 4 equal parts.", "80 ÷ 4 = 20."], point="To find 1 quarter, we divide by 4.",
        ell="Frame: “1/4 of 80 is ___.”", tier2="Bar of 80 in 4 parts.", watch="Writing 25 or 320.", tools=[{"k": "barmodel", "mode": "share", "total": 80, "groups": 4, "each": "?", "answer": 20}],
        support=dict(concrete=["Share 80 counters into 4 groups: 20."], visual=["Bar of 80 in 4 parts of 20."], say="“1/4 of 80: share 80 into 4 equal parts.”",
                     tools=[{"k": "barmodel", "mode": "share", "total": 80, "groups": 4, "each": "?", "answer": 20}])),
    _gd(intro="In this box we multiply a 4-digit number by 3.", steps=["2,000 × 3 = 6,000.", "400 × 3 = 1,200. 6 × 3 = 18.", "6,000 + 1,200 + 18 = 7,218."],
        point="We multiply each place value, then add.", ell="Frame: “2,406 times 3 is ___.”", tier2="Place value counters.", watch="Writing 6,218 (forgetting the exchange).",
        tools=[{"k": "column", "op": "x", "a": "2,406", "b": 3}],
        support=dict(concrete=["Make 2,406 with place value counters 3 times.", "Exchange 10 ones for 1 ten and 10 hundreds for 1 thousand."], visual=["Area model: 2,000 | 400 | 6 by 3."],
                     say="“3 groups of 2,406.”", tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "2,406"}, {"k": "column", "op": "x", "a": "2,406", "b": 3}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Two-step equations (3x + 3 = 21) are Grade 7 (7.EE.B.4)."
