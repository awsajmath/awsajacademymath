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
    Wm(wq("c = 4h + 2. Find c when h = 5.") + fr("c = {B}"), "22", "c = 4h + 2. Find c when h = 5.", "Formulae", "last week"),
    Wm(wq("3 pens cost QR 6. Find the cost of 9 pens.") + fr("QR {B}"), "QR 18", "3 pens cost QR 6. What do 9 pens cost?", "Proportion", "last month"),
    calc("2.5 × 4 =", "10", "Multiply decimals", "last term"),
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
L["student_intro"] = "In this lesson we will solve equations. We keep both sides balanced and use the inverse."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, letter cubes for box 2, a ratio table for box 3 and a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 2 · Step 7 · Solve 1-step equations"
L["guide_url"] = "https://drive.google.com/file/d/1nmhoLnmyYBYr5JfxMc1-saLABC47vUws/view"
L["guide"] = guide(
    one="An equation is balanced, so to solve it we do the same to both sides with the inverse operation: “The inverse of ___ is ___. Whatever I do to one side, I do to the other.”",
    dnm="use the inverse, not the same operation (x + 3 = 5 gives x = 2, not 8). Do it to BOTH sides. Check by substituting the answer back.",
    model="A balance with letter cubes and counters, then a bar model (the whole on top), then a function machine run backwards.",
    avoid="Guessing; 2-step equations and formal rearranging (later); carrying a solved x into the next equation.",
    strands=["division facts (fluency)", "formulae (last week)", "proportion (last month)", "multiply decimals (last term)"],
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
    ],
    "exit": [
        N("In this problem we solve an add equation.", "Inverse of + 5: 11 − 5 = 6.", ["11 − 5 = 6."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 16. Note it.", reveals="Uses the inverse of +."),
        N("In this problem we solve a multiply equation.", "Inverse of × 3: 21 ÷ 3 = 7.", ["21 ÷ 3 = 7."], "Read the question aloud.",
          "Read aloud.", "Writing 18 (21 − 3). Note it.", reveals="Uses the inverse of ×."),
    ],
})
