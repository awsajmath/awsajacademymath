"""G5 · Subtract mixed numbers. WRM Y6 Autumn Block 3 (Fractions A) Step 8.
Sources: the step's Guide D teaching guide, teaching slides (5 3/4 − 1 3/8 with no break; Tiny thinks 2 1/4 − 5/12 is
impossible; 4 7/20 − 2 7/10 breaks a whole; Alex, Amir and Kim's methods) and worksheet (bars, calculations, Filip's
potatoes). Denominators can be unrelated now. CCSS test items added: 4 1/3 − 1 5/9 (You Do and Exit type) and the word
problem 4 1/8 in − 2 1/2 in. Pictures are our own: the first number as bars cut into the common denominator, the second
crossed out. Year build yb33."""
from defs._yb33 import (M, psub, n_sub, n_gen, take_bars, work_sub, xeq, col, tools_mx, tools_fb, tools_fl, gurl, WORK, explain)
from defs._cc_b5 import guide, learn_guide, calc
from defs._cc_b2 import finish, warm_guide
from defs._yb17 import markall, choices

E = lambda *it, fs=40: xeq(list(it), fs=fs)

L = dict(
    id="G5_Subtract_mixed_numbers", warm_h=30, check_h=48,
    tools=["mixedfrac", "fractionbar", "fractionlines", "multchart"],
    grade="Grade 5",
    title="Subtract mixed numbers",
    ican="I can subtract mixed numbers with different denominators.",
    ccss="5.NF.A.1",
    wrm="WRM Year 6 · Autumn Block 3 · Step 8",
    student_intro="In this lesson we will subtract mixed numbers, and break a whole when we need to.",
    warm4=[
        calc("7 × 9 =", "63", strand="Multiply", when="fluency"),
        dict(q=f'Complete.<div class="vis">{E(M(2, 2, 3), "+", M(1, 1, 6), "=", ("m", None, None, 6), fs=34)}</div>', a="3 5/6",
             slide="2 2/3 + 1 1/6 = ___", strand="Add mixed numbers", when="last week"),
        calc("5.4 + 2.75 =", "8.15", strand="Decimals", when="last month"),
        calc("2,016 ÷ 6 =", "336", strand="Divide", when="last term"),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{E(M(3, 1, 4), "=", M(2, None, 4), fs=46)}</div>', a="2 5/4", slide="3 1/4 = 2 ___/4"),
        calc("5/6 − 1/4 =", "7/12"),
        dict(q=f'Is 3/8 enough to take 1/2?{choices(["Yes", "No"])}', a="No (1/2 = 4/8)", slide="Is 3/8 enough to take away 1/2?"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 3 1/4"), ("common multiple", "a number in both times tables: 12 is in the 3s and the 4s"),
               ("difference", "the answer to a subtraction")],
        svg=col(take_bars(M(3, 1, 3), M(1, 1, 2)), E(M(3, 2, 6), "=", M(2, 8, 6), fs=30), E(M(2, 8, 6), "−", M(1, 3, 6), "=", M(1, 5, 6), fs=30), gap=6),
        rule="Change the parts to a common denominator. Is the first part big enough? If not, break 1 whole. Subtract the wholes, then the parts.",
        stem="The parts are ___ and ___. I (do / do not) break a whole. The answer is ___.",
    ),
    ido=[
        psub(M(5, 3, 4), M(1, 3, 8)),
        psub(M(3, 1, 3), M(1, 1, 2)),
        psub(M(4, 7, 20), M(2, 7, 10), bars_=False),
    ],
    wedo=[
        psub(M(4, 5, 6), M(2, 1, 4), bars_=False),
        psub(M(5, 1, 4), M(2, 2, 3), bars_=False),
        dict(prompt="Tiny says 3 1/5 − 1 1/2 is impossible because 1/5 is less than 1/2. Is Tiny right?", svg=work_sub(M(3, 1, 5), M(1, 1, 2)),
             work=choices(["Yes", "No"]), a="No. Break a whole: 3 2/10 = 2 12/10. 2 12/10 − 1 5/10 = 1 7/10."),
        psub(M(6, 2, 3), M(3, 3, 4), bars_=False),
    ],
    youdo=[
        psub(M(3, 3, 4), M(1, 1, 2), stars=1),
        psub(M(4, 5, 6), M(1, 1, 3), stars=1, bars_=False),
        dict(stars=1, prompt="Find 5 1/2 − 2 1/4. Circle the answer.", svg=E(M(5, 1, 2), "−", M(2, 1, 4), "=", "?", fs=44),
             work=choices(["3 1/4", "3 1/2", "7 3/4"]), a="3 1/4"),
        psub(M(4, 1, 3), M(1, 5, 9), stars=2, bars_=False),
        psub(M(6, 1, 5), M(1, 3, 4), stars=2, bars_=False),
        psub(M(4, 1, 8), M(2, 1, 2), stars=2, bars_=False, prompt="A plant is 4 1/8 in tall. Another plant is 2 1/2 in tall. Find how much taller the first plant is."),
        dict(stars=3, prompt="Filip has 4 2/5 kg of potatoes. He uses 1 1/2 kg. He has 2 3/4 kg of carrots. Find how many more kg of potatoes than carrots he has now.", **WORK,
             svg=E((None, None), "kg", fs=34), a="4 2/5 − 1 1/2 = 4 4/10 − 1 5/10 = 2 9/10; 2 9/10 − 2 3/4 = 2 18/20 − 2 15/20 = 3/20 kg"),
        dict(stars=3, prompt="True or false? 7 1/6 − 2 2/3 is more than 5. Explain why.", svg=E(M(7, 1, 6), "−", M(2, 2, 3), fs=44),
             work=choices(["True", "False"]) + explain("It is not, because"), a="False. 1/6 is less than 4/6, so we break a whole: 6 7/6 − 2 4/6 = 4 3/6."),
    ],
    exit=[
        psub(M(4, 2, 5), M(2, 3, 4), bars_=False, prompt="Filip has 4 2/5 kg of potatoes and 2 3/4 kg of carrots. Find how much heavier the potatoes are."),
        psub(M(5, 2, 3), M(1, 8, 9), bars_=False),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 3 · Step 8 · Subtract mixed numbers"
L["guide_url"] = gurl("G5", 3, 8)
L["guide"] = guide(
    one="Change the fraction parts to a common denominator, compare them, break 1 whole if the first part is too small, then subtract the wholes and the parts: “The first part is too small, so I break 1 whole.”",
    dnm="compare the parts AFTER making the denominators the same (1/5 = 2/10 is less than 1/2 = 5/10). Never take the small part from the big one the wrong way round.",
    model="Bars of the first number cut into the common denominator; cross out whole bars, then the parts from the right (the broken whole shows).",
    avoid="Saying it is impossible (Tiny). Taking the parts in the wrong order. Always changing to improper fractions. Subtracting unlike parts.",
    strands=["multiply facts (fluency)", "add mixed numbers (last week)", "add decimals (last month)", "divide (last term)"],
    checks=["Break a whole: 3 1/4 = 2 5/4.", "5/6 − 1/4 = 7/12.", "Compare parts: 3/8 is less than 4/8."],
    gate="if breaking a whole is shaky, run the TA pre-teach (bar model, one whole broken into parts) before unlike denominators.",
    vocab=[("mixed number", "a whole number and a fraction"), ("common multiple", "a number in both times tables"), ("difference", "the answer to a subtraction")],
    words=["“What number do both denominators go into?”", "“Is the first part big enough?”", "“Break 1 whole: how many parts is 1 whole?”",
           "“Check: add your answer back.”"],
    routine="Read it, change the parts, say “break” or “no break”, solve it, check by adding back. Choral, partner, alone.",
    route=["5 3/4 − 1 3/8: 6/8 − 3/8, no break: 4 3/8.", "3 1/3 − 1 1/2: 2/6 is less than 3/6: break, 2 8/6 − 1 3/6 = 1 5/6.",
           "4 7/20 − 2 7/10: 7/20 is less than 14/20: break, 3 27/20 − 2 14/20 = 1 13/20."],
    ido_watch=["<b>Taking 2/6 from 3/6</b> the wrong way: “Can you take 3 from 2?”", "<b>Forgetting the broken whole</b>: “We used 1 whole. Count the wholes again.”"],
    talk="Partner A changes the parts, partner B says “break” or “no break” and why. Stem: “The first part is ___, so ___.”",
    wedo_watch=["<b>Agreeing with Tiny</b>: “Can we break a whole?”", "<b>Not changing to twelfths</b> before comparing: “Same-size parts first.”"],
    stuck="Forced choice: “Break a whole: yes or no?” Then shade the bar and cross out one part at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts, fraction strips and the Mixed numbers tool ready.",
    skip="Protect: no-break subtraction, then one break on bars. Leave Filip's 2-step problem and the true or false (★★★) for later.",
    exits=["Filip: 4 2/5 − 2 3/4 = 4 8/20 − 2 15/20 = 3 28/20 − 2 15/20 = 1 13/20 kg. Shows: breaks a whole in a word problem.",
           "5 2/3 − 1 8/9 = 5 6/9 − 1 8/9 = 4 15/9 − 1 8/9 = 3 7/9. Shows: CCSS test type (like 4 1/3 − 1 5/9)."],
    show="Show 5 3/4 − 1 3/8 and 4 7/20 − 2 7/10: “Which needs breaking a whole? How do you know?” (The second: 7/20 is less than 14/20.)",
    stems="“The parts are ___ and ___.” · “The first part is too small, so I break 1 whole.” · “The difference is ___.”",
    support="Multiplication chart, fraction strips (several wholes), the Mixed numbers tool, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["multiply facts", "add mixed numbers", "add decimals", "divide"],
                             "Give a multiplication chart for box 1, fraction strips for box 2, a place value chart for box 3 and grid paper for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will subtract mixed numbers, and break a whole when we need to.",
    point="3 1/3 − 1 1/2: in sixths, 3 2/6 − 1 3/6. 2/6 is less than 3/6, so break 1 whole into 6/6: 2 8/6. Then 2 − 1 = 1 and 8/6 − 3/6 = 5/6: 1 5/6.",
    ell="Pre-teach mixed number, common multiple, difference. Act out “break”: swap 1 whole strip for 6 sixths. Frame: “The first part is too small, so I break 1 whole.”",
    student="“3 2/6 = 2 8/6. 2 8/6 − 1 3/6 = 1 5/6.” Choral, partner, alone.",
    tier2="Fraction strips: build 3 1/3 in sixths, swap a whole for 6 sixths, take away 1 whole and 3 sixths.",
    watch="Students who write 2 1/6 (took 2/6 from 3/6). Response: “Is 2/6 enough to take 3/6? Break a whole.”")

finish(L, {
    "prereq": [
        n_gen("We break 1 whole of 3 1/4.", "1 whole = 4/4. 3 1/4 = 2 + 4/4 + 1/4 = 2 5/4. The value is the same.",
              ["Take 1 whole from the 3.", "1 whole = 4/4.", "4/4 + 1/4 = 5/4.", "Write 2 5/4."], "Frame: “1 whole = ___ quarters.”",
              "Strips: swap 1 whole for 4 quarters.", "Writing 2 1/4. Response: “Where did the whole go?”", [tools_mx(3, 1, 4)], you=False,
              stuck="Gate: if breaking a whole is not secure, run the TA pre-teach first."),
        n_gen("We find 5/6 − 1/4.", "6 and 4 both go into 12: 10/12 − 3/12 = 7/12.", ["6 and 4 both go into 12.", "10/12 − 3/12.", "Write 7/12."],
              "Frame: “6 and 4 both go into ___.”", "Strips in twelfths.", "Writing 4/2. Response: “Same-size parts first.”", [tools_fl([4, 6, 12])], you=False),
        n_gen("We decide if 3/8 is enough to take 1/2.", "1/2 = 4/8. 3/8 is less than 4/8, so it is not enough: we would break a whole.",
              ["1/2 = 4/8.", "Compare 3/8 and 4/8.", "3 is less than 4: circle No."], "Frame: “3/8 is less than ___, so ___.”",
              "Strips: lay 3/8 next to 1/2.", "Saying Yes (3 is more than 1). Response: “Same-size parts first.”", [tools_fl([2, 8])], you=False),
    ],
    "ido": [
        n_sub(M(5, 3, 4), M(1, 3, 8), you=False, say="“3/4 = 6/8. Is 6/8 enough to take 3/8? Yes.”", student="“5 − 1 = 4. 6/8 − 3/8 = 3/8. 4 3/8.”"),
        n_sub(M(3, 1, 3), M(1, 1, 2), you=False, say="“Sixths: 2/6 and 3/6. Not enough. Break a whole.”", student="“2 8/6 − 1 3/6 = 1 5/6.”"),
        n_sub(M(4, 7, 20), M(2, 7, 10), you=False, say="“7/10 = 14/20. Is 7/20 enough? No.”", student="“3 27/20 − 2 14/20 = 1 13/20.”"),
    ],
    "wedo": [
        n_sub(M(4, 5, 6), M(2, 1, 4), you=False),
        n_sub(M(5, 1, 4), M(2, 2, 3), you=False),
        n_gen("We check Tiny's idea.", "It is possible: break a whole. 3 2/10 = 2 12/10. 2 12/10 − 1 5/10 = 1 7/10.",
              ["1/5 = 2/10, 1/2 = 5/10.", "2/10 is not enough: break a whole.", "2 12/10 − 1 5/10 = 1 7/10.", "Circle No."],
              "Frame: “Tiny is not right because we can ___.”", "Strips in tenths: swap a whole for 10 tenths.",
              "Agreeing with Tiny. Response: “Can we break a whole into tenths?”", [tools_mx(3, 2, 10), tools_fb(10, 32, 4)], you=False),
        n_sub(M(6, 2, 3), M(3, 3, 4), you=False),
    ],
    "youdo": [
        n_sub(M(3, 3, 4), M(1, 1, 2)),
        n_sub(M(4, 5, 6), M(1, 1, 3)),
        n_gen("We find 5 1/2 − 2 1/4 and circle the answer.", "1/2 = 2/4. Wholes 5 − 2 = 3. Parts 2/4 − 1/4 = 1/4. Answer 3 1/4.",
              ["1/2 = 2/4.", "Wholes: 5 − 2 = 3.", "Parts: 2/4 − 1/4 = 1/4.", "Circle 3 1/4."], "Frame: “I subtract the wholes. Then the parts.”",
              "Strips in quarters.", "Circling 7 3/4 (added). Response: “Point to the sign.”", [tools_mx(5, 2, 4)], tell="“Same-size parts first.”"),
        n_sub(M(4, 1, 3), M(1, 5, 9), reveals="CCSS test item: 4 1/3 − 1 5/9 = 2 7/9."),
        n_sub(M(6, 1, 5), M(1, 3, 4)),
        n_sub(M(4, 1, 8), M(2, 1, 2), intro="We find how much taller the first plant is.", ell="Frame: “The first plant is ___ in taller.” Point to “taller”: find the difference.",
              reveals="CCSS test item: word problem, 1 5/8 in."),
        n_gen("We find how many more kg of potatoes than carrots after Filip uses some.", "Step 1: 4 2/5 − 1 1/2 = 4 4/10 − 1 5/10: break, 3 14/10 − 1 5/10 = 2 9/10. Step 2: 2 9/10 − 2 3/4 = 2 18/20 − 2 15/20 = 3/20 kg.",
              ["4 2/5 − 1 1/2 = 2 9/10.", "2 9/10 = 2 18/20, 2 3/4 = 2 15/20.", "2 − 2 = 0. 18/20 − 15/20 = 3/20.", "Write 3/20 kg."],
              "Frame: “First ___. Then ___. ___ kg more.”", "Bars: first the potatoes, then compare with the carrots.",
              "Comparing before using 1 1/2 kg. Response: “What happens first?”", [tools_fl([2, 4, 5, 10])],
              tell="“Two steps. Write each step on the grid.”", reveals="Multi-step with a broken whole."),
        n_gen("We decide if 7 1/6 − 2 2/3 is more than 5 and explain.", "2/3 = 4/6. 1/6 is less than 4/6, so we break a whole: 6 7/6 − 2 4/6 = 4 3/6. That is less than 5. False.",
              ["2/3 = 4/6.", "1/6 is not enough: break a whole.", "6 7/6 − 2 4/6 = 4 3/6.", "Circle False. Explain: we break a whole."],
              "Frame: “It is not, because ___.”", "Strips in sixths.", "Circling True (7 − 2 = 5). Response: “Is 1/6 enough to take 4/6?”",
              [tools_mx(7, 1, 6)], tell="“Explain with the word ‘break’.”", reveals="Reasons about breaking a whole (test format: explain why)."),
    ],
    "exit": [
        n_sub(M(4, 2, 5), M(2, 3, 4), you=False, intro="We find how much heavier the potatoes are.", reveals="Breaks a whole in a word problem: 1 13/20 kg."),
        n_sub(M(5, 2, 3), M(1, 8, 9), you=False, reveals="CCSS test type: unlike denominators with a break, 3 7/9."),
    ],
})
