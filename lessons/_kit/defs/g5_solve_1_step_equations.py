"""Grade 5 · Solve 1-step equations.
Sources: WRM Y6 Spring Block 2 (Algebra) Step 7 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). An equation is balanced: both sides are worth the same. To solve it we do the same to both sides with
the inverse operation (+ and −, × and ÷): x + 3 = 8, take 3 from both sides, x = 5. Models in order: a balance with
letter cubes and counters, then a bar model (the whole on top), then a function machine run backwards. Check by
substituting. Only 1-step equations. Pictures are our own. Test formats practiced: multiple choice, True / False with
"Explain", multi-step problems with their own working grid. Year build yb67."""
from defs._yb67 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, abal, ebar, machine)

BM = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}
EQ = lambda groups, each, total: {"k": "barmodel", "mode": "equal", "groups": groups, "each": each, "total": total}
CT = lambda n: {"k": "counters", "n": n, "color": "yellow"}

WARM4 = [
    calc("56 ÷ 8 =", "7", "Division facts", "fluency"),
    Wm(wq("A rectangle is 6 cm by 4 cm. Find the area.") + fr("{B} square cm"), "24", "Area of a 6 cm by 4 cm rectangle: ___ square cm", "Area", "last week"),
    Wm(wq("3 pens cost QR 6. Find the cost of 9 pens.") + fr("QR {B}"), "QR 18", "3 pens cost QR 6. What do 9 pens cost?", "Proportion", "last month"),
    calc("5,031 − 2,784 =", "2,247", "Subtraction", "last term"),
]

L = dict(
    id="G5_Solve_1_step_equations", warm_h=30, check_h=46,
    tools=["barmodel", "counters", "ruletable", "grid"],
    grade="Grade 5",
    title="Solve 1-step equations",
    ican="I can solve an equation. I do the inverse to both sides.",
    ccss="6.EE.B.7",
    wrm="WRM Year 6 · Spring Block 2 · Step 7",
    prereq=[
        dict(q=wq("Circle the inverse of × 3.") + mc(["+ 3", "÷ 3", "− 3"]), a="b) ÷ 3", slide="What undoes × 3? + 3, ÷ 3 or − 3?"),
        dict(q=big("{B} + 5 = 12"), a="7", slide="___ + 5 = 12"),
        dict(q=wq("Write the equation for the bar model.", ebar([("a", 1), ("a", 1), ("a", 1)], "15")) + fr("{B} = 15"), a="3a",
             slide="3 equal parts make 15. Write the equation."),
    ],
    intro=dict(
        vocab=[("equation", "2 sides with an = sign, worth the same"), ("balanced", "both sides are worth the same"),
               ("inverse", "the operation that undoes it: + and −, × and ÷")],
        svg=abal(["x", 3], [8], caps=("x + 3", "8")),
        rule="An equation is balanced. To solve it, do the inverse to both sides. Then check: substitute your answer.",
        stem="The inverse of ___ is ___. I ___ both sides, so ___ = ___.",
    ),
    ido=[
        dict(prompt="Solve x + 3 = 8.", svg=abal(["x", 3], [8], caps=("x + 3", "8")), work=fr("x = {B}"), a="5",
             notes="The pans balance. Take 3 counters off BOTH sides: it still balances. x = 8 − 3 = 5. Check: 5 + 3 = 8."),
        dict(prompt="Solve 3c = 9.", svg=abal(["c", "c", "c"], [9], caps=("3c", "9")), work=fr("c = {B}"), a="3",
             notes="3 cubes balance 9 counters. Share both sides into 3 equal groups: 1 cube balances 3. 9 ÷ 3 = 3."),
        dict(prompt="Solve q ÷ 4 = 5.", svg=ebar([("5", 1), ("5", 1), ("5", 1), ("5", 1)], "q"), work=fr("q = {B}"), a="20",
             notes="q is the whole. It is split into 4 parts of 5. The inverse of ÷ 4 is × 4: q = 5 × 4 = 20."),
    ],
    wedo=[
        dict(prompt="Solve y + 6 = 13.", svg=abal(["y", 6], [13], caps=("y + 6", "13")), work=fr("y = {B}"), a="7"),
        dict(prompt="Solve 4a = 20.", svg=ebar([("a", 1), ("a", 1), ("a", 1), ("a", 1)], "20"), work=fr("a = {B}"), a="5"),
        dict(prompt="Tiny solves x + 3 = 5. Tiny says: “x = 8.” Circle True or False. Explain.",
             work=TF + frs("The inverse of + 3 is {B}.", "x = {B}"), a="False. The inverse of + 3 is − 3: x = 2."),
        dict(prompt="Find the input. Then complete the equation.", svg=machine(None, ["+ 9"], 20), work=fr("n + 9 = 20, so n = {B}"), a="11"),
    ],
    youdo=[
        dict(stars=1, prompt="Solve a + 7 = 15.", work=fr("a = {B}"), a="8"),
        dict(stars=1, prompt="Solve 5b = 35.", work=fr("b = {B}"), a="7"),
        dict(stars=1, prompt="Solve m − 4 = 10.", svg=ebar([("10", 10), ("4", 4)], "m"), work=fr("m = {B}"), a="14"),
        dict(stars=2, prompt="6n = 42. Circle the inverse. Then solve.", work=mc(["+ 6", "− 6", "× 6", "÷ 6"]) + fr("n = {B}"), a="7 (circle d, divide by 6)"),
        dict(stars=2, prompt="Solve 12 = p − 6.", svg=ebar([("12", 12), ("6", 6)], "p"), work=fr("p = {B}"), a="18"),
        dict(stars=2, prompt="Solve q ÷ 3 = 9.", work=fr("q = {B}"), a="27"),
        dict(stars=3, prompt="Nijah solves x − 8 = 20. Nijah says: “x = 12.” Circle True or False. Explain.",
             work=TF + frs("The inverse of − 8 is {B}.", "x = {B}"), a="False. The inverse of − 8 is + 8: x = 28."),
        dict(stars=3, prompt="3 bags of rice weigh 12 kg. 1 bag weighs b kg. Write the equation. Then solve it.",
             work=frs("3b = {B}", "b = {B} kg"), a="3b = 12; b = 4 kg", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Solve y + 5 = 11.", work=fr("y = {B}"), a="6"),
        dict(wide=True, prompt="Solve 3x = 21.", work=fr("x = {B}"), a="7"),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
L["youdo"] += [
    dict(stars=1, extra=True, prompt="Solve x + 4 = 13.", svg=abal(["x", 4], [13], caps=("x + 4", "13")), work=fr("x = {B}"), a="9"),
    dict(stars=1, extra=True, prompt="Solve 4d = 24.", work=fr("d = {B}"), a="6"),
    dict(stars=2, extra=True, prompt="Solve 30 = 5r.", work=fr("r = {B}"), a="6"),
    dict(stars=2, extra=True, prompt="Solve h ÷ 6 = 4.", svg=ebar([("4", 1)] * 6, "h"), work=fr("h = {B}"), a="24"),
    dict(stars=3, extra=True, prompt="Noor has some dates. She eats 9 dates. She has 23 dates left. d is the number of dates at the start. Write the equation. Then solve it.",
         work=frs("d − 9 = {B}", "d = {B}"), a="d − 9 = 23; d = 32", multistep=True),
]
L["student_intro"] = "In this lesson we will solve equations. We keep both sides balanced and use the inverse."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, squared paper for box 2, a ratio table for box 3 and place value counters for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 2 · Step 7 · Solve 1-step equations"
L["guide_url"] = "https://drive.google.com/file/d/1nmhoLnmyYBYr5JfxMc1-saLABC47vUws/view"
L["guide"] = guide(
    one="An equation is balanced, so to solve it we do the same to both sides with the inverse operation: “The inverse of ___ is ___. Whatever I do to one side, I do to the other.”",
    dnm="use the inverse, not the same operation (x + 3 = 5 gives x = 2, not 8). Do it to BOTH sides. Check by substituting the answer back.",
    model="A balance with letter cubes and counters, then a bar model (the whole on top), then a function machine run backwards.",
    avoid="Guessing; 2-step equations and formal rearranging (later); carrying a solved x into the next equation.",
    strands=["division facts (fluency)", "area (last week)", "proportion (last month)", "subtraction (last term)"],
    checks=["The inverse of × 3 is ÷ 3.", "7 + 5 = 12.", "3 equal parts make 15: 3a = 15."],
    gate="if students pick the wrong inverse (x + 3 = 5 gives 8), stop. Hide 3 counters under a cup with 2 beside it: 5 in all. How many under the cup?",
    vocab=[("equation", "2 sides with an = sign, worth the same"), ("balanced", "both sides are worth the same"),
           ("inverse", "the operation that undoes it: + and −, × and ÷")],
    words=["“The scales balance: both sides are equal.”", "“Whatever I do to one side, I do to the other.”",
           "“What is the inverse of + 9? Of × 3?”", "“Don't guess. Use the inverse. Then check.”"],
    routine="Read the equation. Say what was done to the letter. Say the inverse. Do it to both sides. Check by substituting.",
    route=["Recall forming an equation from a bar model.", "Balance: both sides are equal.", "Take the same off both sides: x + 3 = 8.",
           "Share both sides: 3c = 9.", "Bar model: the whole on top; q ÷ 4 = 5 means q = 4 × 5.", "Function machine backwards: input + 9 = 20."],
    ido_watch=["<b>Adds instead (x + 3 = 8 gives 11):</b> “3 was added to x. What undoes + 3?”",
               "<b>Changes one side only:</b> “Take 3 off the other side too. Does it balance?”"],
    talk="Partner A says the inverse. Partner B says “I ___ both sides” and the answer. Swap and check by substituting.",
    wedo_watch=["<b>Agrees with Tiny (x = 8):</b> “Check: is 8 + 3 = 5?”", "<b>Writes the output as the input:</b> “Go backwards: undo + 9.”"],
    stuck="Give the fact family first: ___ + 3 = 5, so 5 − 3 = ___. Then the balance with real counters.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. The rice problem has a grid to work on.",
    skip="Protect: the balance idea and the inverse for + and ×. Leave 12 = p − 6 (★★ 5) and the rice problem (★★★ 8) until inverses are secure.",
    exits=["y = 6 (− 5 both sides).", "x = 7 (÷ 3 both sides)."],
    show="Show “x + 3 = 5, so x = 8.” “Is this right? What undoes + 3?” No: x = 2. Check: 2 + 3 = 5.",
    stems="“The inverse of ___ is ___.” “I ___ both sides.” “___ = ___.” “Check: ___ + ___ = ___.”",
    support="A balance (or 2 plates) with cubes and counters, bar model strips, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: equation, balanced and inverse.",
                      point="The 2 pans balance, so x + 3 is worth the same as 8. If we take 3 off both pans it still balances, and x is left alone: x = 5. The inverse undoes what was done to x.",
                      ell="Tip your hands like scales: “balanced”. Point: “+ 3. The inverse is − 3.” Students echo.",
                      student="“The inverse of + 3 is − 3. I take 3 from both sides. x = 5.” Choral, partner, alone.",
                      tier2="Use 2 paper plates: a cup (x) and 3 counters on one, 8 counters on the other. Take 3 off each plate.",
                      watch="Students who take 3 off one side only. Response: “Does it still balance?”")

attach(L, {
    "prereq": [
        N("In this problem we find an inverse.", "× 3 makes a number 3 times bigger; ÷ 3 undoes it.", ["What undoes × 3?", "Circle ÷ 3."],
          "Frame: “The inverse of × 3 is ÷ 3.”", "Fact family: 4 × 3 = 12, 12 ÷ 3 = 4.", "Circling − 3. Response: “− undoes +. What undoes ×?”"),
        N("In this problem we find a missing number.", "___ + 5 = 12. Undo + 5: 12 − 5 = 7.", ["12 − 5 = 7.", "Check: 7 + 5 = 12."],
          "Frame: “12 − 5 = ___.”", "Number line: count back 5 from 12.", "Writing 17. Response: “Is 17 + 5 = 12?”", tools=[BM(12, ["?", 5])]),
        N("In this problem we write an equation.", "3 equal parts, each a, make 15: 3a = 15.", ["Count the parts: 3.", "Each part is a.", "3a = 15."],
          "Frame: “3 parts of a make 15.”", "Point to each part and say “a”.", "Writing a + 3 = 15. Response: “3 parts of a: 3 × a.”",
          tools=[EQ(3, "a", 15)]),
    ],
    "ido": [
        N("In this problem we use a balance.", "x and 3 counters balance 8 counters. Take 3 off both sides and it still balances: x = 5.",
          ["Take 3 off the left.", "Take 3 off the right.", "x = 5. Check: 5 + 3 = 8."], "Frame: “I take 3 from both sides.”",
          "2 plates, a cup and counters.", "Writing 11 (8 + 3). Response: “Did we add or take away 3?”",
          say="“Whatever I do to one side, I do to the other.”", tools=[BM(8, ["x", 3])]),
        N("In this problem we share both sides.", "3 equal cubes balance 9. Share both sides into 3: 1 cube balances 3. The inverse of × 3 is ÷ 3.",
          ["3c means 3 × c.", "9 ÷ 3 = 3.", "c = 3. Check: 3 × 3 = 9."], "Frame: “I divide both sides by 3.”",
          "Split 9 counters into 3 equal groups.", "Writing 6 (9 − 3). Response: “3c is 3 × c. Undo × 3.”", tools=[EQ(3, "?", 9)]),
        N("In this problem we use a bar model.", "q is the whole bar: 4 parts of 5. The inverse of ÷ 4 is × 4: q = 20.",
          ["q is the whole.", "4 parts of 5.", "5 × 4 = 20."], "Frame: “The inverse of ÷ 4 is × 4.”",
          "Point to the whole, then to each part.", "Writing 1 (5 − 4) or 9. Response: “q is the whole. What are 4 fives?”", tools=[EQ(4, 5, "?")]),
    ],
    "wedo": [
        N("In this problem we use a balance.", "y and 6 balance 13. Take 6 off both sides: y = 7.", ["Inverse of + 6: − 6.", "13 − 6 = 7.", "Check: 7 + 6 = 13."],
          "Frame: “I take 6 from both sides.”", "Plates and counters.", "Writing 19. Response: “Check: is 19 + 6 = 13?”", tools=[BM(13, ["y", 6])]),
        N("In this problem we use a bar model.", "4 equal parts of a make 20. Divide both sides by 4: a = 5.", ["Inverse of × 4: ÷ 4.", "20 ÷ 4 = 5."],
          "Frame: “I divide both sides by 4.”", "Share 20 counters into 4 groups.", "Writing 16 (20 − 4). Response: “4a means 4 × a.”",
          tools=[EQ(4, "?", 20)]),
        N("In this problem we check Tiny's answer.", "3 was added to x, so we take 3 away: 5 − 3 = 2. Tiny added. Check 8: 8 + 3 = 11, not 5.",
          ["Inverse of + 3: − 3.", "5 − 3 = 2.", "Circle False."], "Frame: “The inverse of + 3 is − 3.”",
          "Substitute 8 to check.", "Circling True. Response: “Check: is 8 + 3 = 5?”"),
        N("In this problem we run a machine backwards.", "The input + 9 gives 20. Undo + 9: 20 − 9 = 11. That is the equation n + 9 = 20.",
          ["Start at the output: 20.", "Inverse of + 9: − 9.", "20 − 9 = 11."], "Frame: “I go backwards and do − 9.”",
          "Draw the arrow backwards.", "Writing 29. Response: “Is 29 + 9 = 20?”", tools=[{"k": "ruletable", "rule": "+ 9", "inputs": ["?"], "outputs": [20]}]),
    ],
    "youdo": [
        N("In this problem we solve an add equation.", "Inverse of + 7 is − 7: 15 − 7 = 8.", ["1. Say the inverse: − 7.", "2. 15 − 7 = 8.", "3. Check: 8 + 7 = 15."],
          "Frame: “I take 7 from both sides.”", "Number line 0 to 20.", "Writing 22. Response: “Check by substituting.”",
          tell="“Use the inverse. Then check.”", tools=[BM(15, ["a", 7])]),
        N("In this problem we solve a multiply equation.", "5b is 5 × b. Divide both sides by 5: 35 ÷ 5 = 7.", ["1. Inverse of × 5: ÷ 5.", "2. 35 ÷ 5 = 7.", "3. Check: 5 × 7 = 35."],
          "Frame: “I divide both sides by 5.”", "Multiplication chart: the 5 column.", "Writing 30 (35 − 5). Response: “5b means 5 × b.”",
          tell="“5b means 5 × b.”", tools=[EQ(5, "?", 35)]),
        N("In this problem we solve a subtract equation.", "m is the whole: 10 and 4 make m. Inverse of − 4 is + 4: 14.", ["1. Inverse of − 4: + 4.", "2. 10 + 4 = 14.", "3. Check: 14 − 4 = 10."],
          "Frame: “I add 4 to both sides.”", "Point to the whole bar: m.", "Writing 6 (10 − 4). Response: “m is the whole bar.”",
          tell="“The letter is the whole bar.”", tools=[BM("m", [10, 4])]),
        N("In this problem we choose the inverse.", "6n is 6 × n, so the inverse is ÷ 6: 42 ÷ 6 = 7.", ["1. What was done to n? × 6.", "2. Circle ÷ 6.", "3. 42 ÷ 6 = 7."],
          "Frame: “The inverse of × 6 is ÷ 6.”", "Forced choice: “add or divide?”", "Circling − 6. Response: “6n means 6 × n.”",
          tell="“Find what was done to the letter first.”", tools=[EQ(6, "?", 42)]),
        N("In this problem the letter is on the right.", "12 = p − 6: p is the whole, 12 and 6 are the parts. Add 6: p = 18.",
          ["1. p is the whole bar.", "2. 12 + 6 = 18.", "3. Check: 18 − 6 = 12."], "Frame: “I add 6 to both sides.”",
          "Read it as p − 6 = 12.", "Writing 6 (12 − 6). Response: “Check: is 6 − 6 = 12?”", tell="“= works both ways.”", tools=[BM("p", [12, 6])]),
        N("In this problem we solve a divide equation.", "q shared into 3 gives 9. The inverse of ÷ 3 is × 3: q = 27.", ["1. Inverse of ÷ 3: × 3.", "2. 9 × 3 = 27.", "3. Check: 27 ÷ 3 = 9."],
          "Frame: “I multiply both sides by 3.”", "Bar: 3 parts of 9.", "Writing 3 (9 ÷ 3). Response: “q is the whole. 3 parts of 9.”",
          tell="“Undo ÷ with ×.”", tools=[EQ(3, 9, "?")]),
        N("In this problem we fix Nijah's mistake.", "8 was taken from x. Undo it: add 8 to both sides: 20 + 8 = 28. Nijah subtracted again.",
          ["1. Inverse of − 8: + 8.", "2. 20 + 8 = 28.", "3. Check: 28 − 8 = 20."], "Frame: “The inverse of − 8 is + 8.”",
          "Check Nijah's 12: is 12 − 8 = 20?", "Circling True. Response: “Substitute 12. Does it work?”", tell="“Check by substituting.”",
          reveals="Chooses the inverse and checks."),
        N("In this problem we write and solve an equation.", "3 bags of b kg make 12 kg: 3b = 12. Divide both sides by 3: b = 4 kg.",
          ["1. Write 3b = 12.", "2. Inverse of × 3: ÷ 3.", "3. b = 4 kg."], "Frame: “3 bags of b make 12, so 3b = 12.”",
          "Draw a bar with 3 equal parts and 12 on top.", "Writing b = 9 (12 − 3). Response: “3b means 3 × b.”",
          tell="“Write the equation first. Then solve it.”", tools=[EQ(3, "?", 12)], reveals="Forms and solves an equation."),
        N("In this problem we solve an add equation.", "Take 4 counters off both pans. Inverse of + 4 is − 4: 13 − 4 = 9.", ["1. Say the inverse: − 4.", "2. 13 − 4 = 9.", "3. Check: 9 + 4 = 13."],
          "Frame: “I take 4 from both sides.”", "Take 4 off each pan of the balance.", "Writing 17. Response: “Check by substituting.”",
          tell="“Use the inverse. Then check.”", tools=[BM(13, ["x", 4])]),
        N("In this problem we solve a multiply equation.", "4d is 4 × d. Divide both sides by 4: 24 ÷ 4 = 6.", ["1. Inverse of × 4: ÷ 4.", "2. 24 ÷ 4 = 6.", "3. Check: 4 × 6 = 24."],
          "Frame: “I divide both sides by 4.”", "Multiplication chart: the 4 column.", "Writing 20 (24 − 4). Response: “4d means 4 × d.”",
          tell="“4d means 4 × d.”", tools=[EQ(4, "?", 24)]),
        N("In this problem the letter is on the right.", "30 = 5r is the same as 5r = 30. Divide both sides by 5: r = 6.",
          ["1. Read it as 5r = 30.", "2. Inverse of × 5: ÷ 5.", "3. 30 ÷ 5 = 6. Check: 5 × 6 = 30."], "Frame: “I divide both sides by 5.”",
          "Multiplication chart: the 5 column.", "Writing 25 (30 − 5). Response: “5r means 5 × r.”", tell="“= works both ways.”", tools=[EQ(5, "?", 30)]),
        N("In this problem we solve a divide equation.", "h shared into 6 gives 4. The inverse of ÷ 6 is × 6: h = 24.", ["1. Inverse of ÷ 6: × 6.", "2. 4 × 6 = 24.", "3. Check: 24 ÷ 6 = 4."],
          "Frame: “I multiply both sides by 6.”", "Bar: 6 parts of 4.", "Writing 2 (6 − 4) or 10 (6 + 4). Response: “h is the whole. 6 parts of 4.”",
          tell="“Undo ÷ with ×.”", tools=[EQ(6, 4, "?")]),
        N("In this problem we write and solve an equation.", "d dates, take away 9, leaves 23: d − 9 = 23. Add 9 to both sides: d = 32.",
          ["1. Write d − 9 = 23.", "2. Inverse of − 9: + 9.", "3. 23 + 9 = 32. Check: 32 − 9 = 23."], "Frame: “She ate 9, so d − 9 = 23.”",
          "Draw a bar: whole d, parts 23 and 9.", "Writing d = 14 (23 − 9). Response: “d is the whole: the dates at the start.”",
          tell="“Write the equation first. Then solve it.”", tools=[BM("d", [23, 9])], reveals="Forms and solves a subtract equation."),
    ],
    "exit": [
        N("In this problem we solve an add equation.", "Inverse of + 5: 11 − 5 = 6.", ["11 − 5 = 6."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 16. Note it.", reveals="Uses the inverse of +."),
        N("In this problem we solve a multiply equation.", "Inverse of × 3: 21 ÷ 3 = 7.", ["21 ÷ 3 = 7."], "Read the question aloud.",
          "Read aloud.", "Writing 18 (21 − 3). Note it.", reveals="Uses the inverse of ×."),
    ],
})


# ---------- 26 Nov: visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


def AS(x, a, rhs, ans):
    """x + a = rhs on 2 plates."""
    return _S([f"Plate 1: a cup ({x}) and {a} counters. Plate 2: {rhs} counters.", f"Take {a} counters off BOTH plates.", f"The cup matches {ans} counters: {x} = {ans}."],
              [f"Bar model: whole {rhs}, parts {x} and {a}.", f"{rhs} − {a} = {ans}."], f"“The inverse of + {a} is − {a}. Whatever I do to one side, I do to the other.”",
              [BM(rhs, [x, a]), {"k": "numberline", "from": 0, "to": rhs + 2, "jumps": [[ans, rhs, f"+ {a}"]]}])


def MS(x, k, rhs, ans):
    """k x = rhs: share both plates into k groups."""
    return _S([f"Plate 1: {k} cups ({x}). Plate 2: {rhs} counters.", f"Share the {rhs} counters into {k} equal groups, one for each cup.", f"Each cup is {ans}: {x} = {ans}."],
              [f"Bar of {rhs} in {k} equal parts, each {x}.", f"{rhs} ÷ {k} = {ans}."], f"“{k}{x} means {k} × {x}. The inverse of × {k} is ÷ {k}.”",
              [EQ(k, "?", rhs), {"k": "array", "rows": k, "cols": ans}])


def WS(x, a, part, op, ans):
    """the letter is the whole: x − a = part or x ÷ a = part."""
    if op == "−":
        return _S([f"{x} is the whole. Put {part} counters and {a} counters together.", f"Count them all: {ans}."], [f"Bar: whole {x}, parts {part} and {a}.", f"{part} + {a} = {ans}."],
                  f"“The inverse of − {a} is + {a}.”", [BM("?", [part, a]), {"k": "numberline", "from": 0, "to": ans + 2, "jumps": [[part, ans, f"+ {a}"]]}])
    return _S([f"{x} is shared into {a} groups of {part}.", f"Make {a} groups of {part} counters. Count them all: {ans}."], [f"Bar: {a} parts of {part}; {x} is the whole."],
              f"“The inverse of ÷ {a} is × {a}.”", [EQ(a, part, "?"), {"k": "array", "rows": a, "cols": part}])


_add_support(L, {
    "prereq": [
        _S(["Make 4 groups of 3 counters: 12 (× 3).", "Share the 12 back into 3 groups: 4 (÷ 3)."], ["Fact family: 4 × 3 = 12, 12 ÷ 3 = 4."], "“÷ 3 undoes × 3.”", [EQ(4, 3, 12), {"k": "multchart", "col": 3}]),
        AS("?", 5, 12, 7),
        _S(["Make 3 cups with the same number of counters, 15 in all.", "Each cup is a. 3 cups: 3a."], ["Bar: 15 on top, 3 equal parts a."], "“3 parts of a make 15: 3a = 15.”", [EQ(3, "a", 15)]),
    ],
    "ido": [AS("x", 3, 8, 5), MS("c", 3, 9, 3), WS("q", 4, 5, "÷", 20)],
    "wedo": [AS("y", 6, 13, 7), MS("a", 4, 20, 5),
             _S(["Plate 1: a cup (x) and 3 counters. Plate 2: 5 counters.", "Take 3 off both plates: the cup is 2.", "Try Tiny's 8: 8 + 3 is 11, not 5."], ["Bar: whole 5, parts x and 3."],
                "“Tiny added 3. The inverse of + 3 is − 3.”", [BM(5, ["x", 3]), {"k": "numberline", "from": 0, "to": 12, "jumps": [[2, 5, "+ 3"]]}]),
             _S(["Hold 20 counters (the output).", "The machine added 9. Take 9 away: 11.", "Check: 11 + 9 = 20."], ["Draw the machine with a backwards arrow: − 9."],
                "“Go backwards: undo + 9 with − 9.”", [{"k": "ruletable", "rule": "+ 9", "inputs": [11], "outputs": ["?"]}, BM(20, ["n", 9])])],
    "youdo": [AS("a", 7, 15, 8), MS("b", 5, 35, 7), WS("m", 4, 10, "−", 14), MS("n", 6, 42, 7), WS("p", 6, 12, "−", 18), WS("q", 3, 9, "÷", 27),
              _S(["Put out 20 counters. Nijah's x had 8 taken away to leave 20.", "Put the 8 back: 28.", "Try Nijah's 12: 12 − 8 is 4, not 20."], ["Bar: whole x, parts 20 and 8."],
                 "“The inverse of − 8 is + 8.”", [BM("?", [20, 8]), {"k": "numberline", "from": 0, "to": 30, "step": 2, "jumps": [[20, 28, "+ 8"]]}]),
              _S(["Put 12 counters (kg) into 3 bags equally.", "Each bag: 4."], ["Bar: 12 kg on top, 3 equal parts b."], "“3 bags of b make 12: 3b = 12, so b = 12 ÷ 3.”",
                 [EQ(3, "?", 12), {"k": "scale", "mode": "dial", "value": 12, "max": 20, "unit": "kg"}]),
              AS("x", 4, 13, 9), MS("d", 4, 24, 6), MS("r", 5, 30, 6), WS("h", 6, 4, "÷", 24), WS("d", 9, 23, "−", 32)],
    "exit": [AS("y", 5, 11, 6), MS("x", 3, 21, 7)],
})

L["warm4_guides"] = [
    gd(intro="In this box we divide 56 by 8.", steps=["Think: 8 times what is 56?", "8 × 7 = 56.", "Write 7."],
       point="Division undoes multiplication: 56 shared into 8 equal groups is 7 each.", ell="Frame: “56 divided by 8 is ___.”", tier2="Multiplication chart: column 8, find 56.",
       watch="Writing 6 or 8. Response: “Check: 8 × 7 = 56.”", tools=[{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 8, "cols": 7}],
       support=_S(["Take 56 counters. Share into 8 rows.", "Count one row: 7."], ["Draw 56 as 8 rows of 7."], "“How many 8s make 56?”", [{"k": "array", "rows": 8, "cols": 7}])),
    gd(intro="In this box we find the area of a 6 cm by 4 cm rectangle.", steps=["Area is the squares inside.", "4 rows of 6.", "6 × 4 = 24 square cm."],
       point="A rectangle's area is rows × squares in each row.", ell="Frame: “The area is ___ square cm.”", tier2="Squared paper: draw it and count.",
       watch="Writing 20 (perimeter). Response: “Area is inside: count the squares.”", tools=[{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 8, "rows": 6}],
       support=_S(["Cover the rectangle with square tiles.", "4 rows of 6: 24."], ["Draw it on squared paper."], "“Area counts the squares inside.”", [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}])),
    gd(intro="In this box we find the cost of 9 pens.", steps=["9 pens is 3 times 3 pens.", "QR 6 × 3 = QR 18.", "Write QR 18."],
       point="3 times as many pens cost 3 times as much.", ell="Frame: “9 pens cost QR ___.”", tier2="A table: 3 pens QR 6, 6 pens QR 12, 9 pens QR 18.",
       watch="Writing QR 12 (6 + 6). Response: “9 is 3 groups of 3 pens.”", tools=[{"k": "datatable", "cols": ["Pens", "Cost (QR)"], "data": [[3, 6], [6, 12], [9, "?"]], "answers": [18]}],
       support=_S(["Make 3 groups of 3 pens; put QR 6 (notes) under each group.", "Count the money: QR 18."], ["Bar: 3 parts of QR 6."], "“3 groups of 3 pens: 3 groups of QR 6.”",
                  [{"k": "coins", "bills": [5, 1, 5, 1, 5, 1], "price": "QR 18"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 6, "total": "?", "unit": "QR", "answer": 18}])),
    gd(intro="In this box we subtract 2,784 from 5,031.", steps=["Ones: 1 − 4. 3 tens: exchange 1 ten. 11 − 4 = 7.", "Tens: 2 − 8: exchange 1 hundred (0 hundreds: exchange 1 thousand first). 12 − 8 = 4.", "Hundreds: 9 − 7 = 2.", "Thousands: 4 − 2 = 2. Write 2,247."],
       point="When a place does not have enough, we exchange 1 from the next place.", ell="Frame: “5,031 minus 2,784 is ___.”", tier2="Place value counters on a chart.",
       watch="Writing 3,353 (smaller digit from bigger). Response: “1 − 4: do we have enough ones? Exchange.”",
       tools=[{"k": "column", "op": "-", "a": "5,031", "b": "2,784"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5031}],
       support=_S(["Show 5,031 with place value counters.", "Exchange where a place does not have enough.", "Take away 2,784."],
                  ["Number line: 2,784 to 2,800 (16), to 5,000 (2,200), to 5,031 (31)."], "“16 + 2,200 + 31 = 2,247.”",
                  [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5031}, {"k": "numberline", "from": 2700, "to": 5100, "step": 100, "labels": [2784, 2800, 5000, 5031], "jumps": [[2784, 2800, "+ 16"], [2800, 5000, "+ 2,200"], [5000, 5031, "+ 31"]]}])),
]

# the renderer reads each warm-up box guide from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Solving equations is Grade 6 (6.EE.B.7)."
