"""G4 · Subtract two mixed numbers. WRM Y5 Autumn Block 4 (Fractions A) Step 17.
Sources: the step's Guide D teaching guide, teaching slides (3 3/5 − 1 8/15 by partition: wholes, then parts;
5 9/14 − 3 2/7 and 2 1/2 − 1 1/6; Kim's wrong-order error 4 3/7 − 2 11/14; 2 1/4 − 1 5/8 breaking a whole) and
worksheet (methods, dog food, ribbon). CCSS test item added: 3 1/4 − 2 3/4 (mixed minus mixed with a break), and a
"circle all that apply" item. Pictures are our own: bars of the first number cut into the common denominator; the
second number crossed out (whole bars with an X, parts from the right). Year build yb33."""
from defs._yb33 import (M, psub, n_sub, n_gen, take_bars, work_sub, xeq, col, tools_mx, tools_fb, tools_fl, gurl, WORK, explain)
import svg
from defs._cc_b5 import guide, learn_guide, calc
from defs._cc_b2 import finish, warm_guide
from defs._yb17 import markall, choices

E = lambda *it, fs=40: xeq(list(it), fs=fs)

L = dict(
    id="G4_Subtract_two_mixed_numbers", warm_h=30, check_h=48,
    tools=["mixedfrac", "fractionbar", "fractionlines", "multchart"],
    grade="Grade 4",
    title="Subtract two mixed numbers",
    ican="I can subtract two mixed numbers: the wholes, then the parts.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 17",
    student_intro="In this lesson we will subtract two mixed numbers.",
    warm4=[
        calc("6 × 7 =", "42", strand="Multiply", when="fluency"),
        calc("9 − 4 =", "5", strand="Subtract", when="fluency"),
        dict(q=f'Complete.<div class="vis">{E(M(2, 1, 6), "−", (4, 6), "=", ("m", None, None, 6), fs=36)}</div>', a="1 3/6",
             slide="2 1/6 − 4/6 = ___", strand="Mixed numbers", when="last week"),
        calc("358 × 4 =", "1,432", strand="Multiply", when="last term"),
    ],
    prereq=[
        calc("4 − 1 =", "3"),
        calc("7/8 − 1/4 =", "5/8 (1/4 = 2/8)"),
        dict(q=f'Complete.<div class="vis">{E(M(2, 1, 6), "=", M(1, None, 6), fs=46)}</div>', a="1 7/6", slide="2 1/6 = 1 ___/6"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 3 3/5"), ("partition", "split a number into parts: 3 3/5 = 3 + 3/5"),
               ("difference", "how much more one number is than another: the answer to a subtraction")],
        svg=col(take_bars(M(3, 4, 5), M(1, 1, 5)), E("3", "−", "1", "=", "2", fs=30), E((4, 5), "−", (1, 5), "=", (3, 5), fs=30),
                E(M(3, 4, 5), "−", M(1, 1, 5), "=", M(2, 3, 5), fs=30), gap=6),
        rule="Partition both mixed numbers. Subtract the wholes. Subtract the parts. If the parts are not enough, break 1 whole first.",
        stem="I subtract the wholes: ___. I subtract the parts: ___. The answer is ___.",
    ),
    ido=[
        psub(M(4, 2, 3), M(1, 4, 9)),
        psub(M(5, 9, 14), M(3, 2, 7), bars_=False),
        psub(M(3, 1, 4), M(1, 5, 8)),
    ],
    wedo=[
        psub(M(4, 5, 6), M(2, 1, 6)),
        psub(M(2, 1, 2), M(1, 1, 6), bars_=False),
        dict(prompt="Kim says 4 3/7 − 2 11/14 = 2 5/14. Is Kim right?", svg=work_sub(M(4, 3, 7), M(2, 11, 14)), work=choices(["Yes", "No"]),
             a="No. 6/14 is not enough to take 11/14. 4 6/14 = 3 20/14; 3 20/14 − 2 11/14 = 1 9/14."),
        psub(M(3, 1, 3), M(1, 2, 3)),
    ],
    youdo=[
        psub(M(5, 7, 8), M(2, 3, 8), stars=1),
        psub(M(4, 4, 5), M(1, 1, 5), stars=1),
        dict(stars=1, prompt="Find 3 5/6 − 1 1/6. Circle the answer.", svg=E(M(3, 5, 6), "−", M(1, 1, 6), "=", "?", fs=44),
             work=choices(["2 4/6", "4 4/6", "2 6/6"]), a="2 4/6"),
        psub(M(6, 3, 4), M(2, 1, 8), stars=2, bars_=False),
        psub(M(2, 1, 4), M(1, 5, 8), stars=2, bars_=False),
        psub(M(4, 1, 3), M(1, 2, 3), stars=2, bars_=False, prompt="A bag has 4 1/3 kg of dog food. The dog eats 1 2/3 kg. Find how much is left."),
        psub(M(6, 1, 4), M(2, 3, 4), stars=3, bars_=False, **WORK,
             prompt="A ribbon is 6 1/4 m long. Sam cuts off 2 3/4 m. Then he cuts off 1 2/4 m. Find how much is left.",
             svg=E("box", "m", fs=34), a="6 1/4 − 2 3/4 = 3 2/4; 3 2/4 − 1 2/4 = 2 m"),
        dict(stars=3, prompt="Circle all that apply. Which subtractions break a whole?",
             svg=col(svg.side_by_side(E("A", " ", M(3, 1, 5), "−", M(1, 3, 5), fs=44), E("B", " ", M(4, 7, 8), "−", M(2, 3, 8), fs=44), gap=50),
                     svg.side_by_side(E("C", " ", M(5, 1, 4), "−", M(2, 1, 2), fs=44), E("D", " ", M(6, 5, 6), "−", M(1, 1, 3), fs=44), gap=50), gap=10), wide=True,
             work=choices(["A", "B", "C", "D"]), a="A and C (1/5 &lt; 3/5; 1/4 = 1/4 &lt; 2/4)"),
    ],
    exit=[
        psub(M(3, 3, 5), M(1, 8, 15), bars_=False),
        psub(M(3, 1, 4), M(2, 3, 4), bars_=False),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 17 · Subtract two mixed numbers"
L["guide_url"] = gurl("G4", 4, 17)
L["guide"] = guide(
    one="Partition both mixed numbers: subtract the wholes, then the parts in the same denominator, and break a whole only if the parts are not enough: “Wholes, then parts.”",
    dnm="check before subtracting the parts: is the first fraction big enough? If not, break 1 whole of the first number (2 2/8 = 1 10/8). Never take the parts in the wrong order (Kim).",
    model="Bars of the first number cut into the common denominator; cross out the second number: whole bars with an X, then the parts from the right.",
    avoid="Always changing to improper fractions (big numbers, more mistakes). Subtracting the denominators.",
    strands=["multiply facts (fluency)", "subtract facts (fluency)", "subtract from a mixed number (last week)", "multiply 3 digits by 1 digit (last term)"],
    checks=["4 − 1 = 3.", "7/8 − 1/4 = 5/8.", "Break a whole: 2 1/6 = 1 7/6."],
    gate="if students cannot break a whole in 2 1/6 − 4/6 (yesterday), run the TA pre-teach on bars before two mixed numbers.",
    vocab=[("mixed number", "a whole number and a fraction"), ("partition", "split a number into parts"), ("difference", "the answer to a subtraction")],
    words=["“Can we subtract the wholes and the parts on their own?”", "“Are the denominators the same?”",
           "“Is the first fraction big enough? Break a whole or not?”", "“Which way is easier here?”"],
    routine="Read it, bar it, say “break” or “no break”, solve it, check it by adding back. Choral, partner, alone.",
    route=["4 2/3 − 1 4/9: 2/3 = 6/9; 4 − 1 = 3; 6/9 − 4/9 = 2/9: 3 2/9.", "5 9/14 − 3 2/7: 2/7 = 4/14; 2; 5/14: 2 5/14.",
           "3 1/4 − 1 5/8: 3 2/8, not enough eighths: 2 10/8 − 1 5/8 = 1 5/8."],
    ido_watch=["<b>Taking the parts the wrong way</b> (2/8 from 5/8): “Can you take 5/8 from 2/8?”", "<b>Forgetting the broken whole</b>: “We used 1 whole. Count the wholes again.”"],
    talk="Partner A subtracts the wholes, partner B the parts; together decide “break” or “no break”. Stem: “I subtract the wholes: ___.”",
    wedo_watch=["<b>Agreeing with Kim</b>: “Is 6/14 enough to take 11/14?”", "<b>2 1/2 − 1 1/6 = 1 0/6</b>: “Change halves to sixths first.”"],
    stuck="Forced choice: “Break a whole: yes or no?” Then cross out on the bar one part at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and the Mixed numbers tool ready.",
    skip="Protect: no-break subtraction with the same denominator, then one break on bars. Leave the ribbon and “circle all” (★★★) for later.",
    exits=["3 3/5 − 1 8/15 = 2 1/15. Shows: partitions and makes the same denominator, no break.",
           "3 1/4 − 2 3/4 = 2/4. Shows: breaks a whole (test format: mixed minus mixed with a break)."],
    show="Show Kim's work: 4 3/7 − 2 11/14 = 2 5/14. “What mistake has Kim made?” (She took the parts the wrong way. Break a whole: 1 9/14.)",
    stems="“I subtract the wholes: ___. I subtract the parts: ___.” · “There are not enough ___, so I break 1 whole.”",
    support="Fraction strips (several wholes), the Mixed numbers tool, mini whiteboards, a multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "subtract facts", "subtract from a mixed number", "multiply 3 digits"],
                             "Give a multiplication chart for box 1, fraction strips for box 3 and grid paper for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will subtract two mixed numbers.",
    point="3 4/5 − 1 1/5: wholes 3 − 1 = 2, parts 4/5 − 1/5 = 3/5, so 2 3/5. We can split the subtraction because 3 4/5 is 3 + 4/5 and 1 1/5 is 1 + 1/5.",
    ell="Pre-teach mixed number, partition, difference. Point to the crossed whole bar (“1 whole”) and the crossed part (“1 fifth”). Frame: “I subtract the wholes: ___.”",
    student="“3 − 1 = 2. 4/5 − 1/5 = 3/5. The answer is 2 3/5.” Choral, partner, alone.",
    tier2="Real fraction strips: build 3 4/5, take away 1 whole strip and 1 fifth, read what is left.",
    watch="Students who add instead of subtract the parts. Response: “Point to the minus sign. Take away.”")

finish(L, {
    "prereq": [
        n_gen("We find 4 − 1.", "Take 1 whole from 4 wholes: 3.", ["Start at 4.", "Take 1.", "Write 3."], "Frame: “4 − 1 = ___.”",
              "Fingers or 4 cubes.", "Writing 5. Response: “Point to the sign: take away.”", [{"k": "numberline", "from": 0, "to": 5, "jumps": [[4, 3, "−1"]]}], you=False),
        n_gen("We find 7/8 − 1/4.", "1/4 = 2/8, so the parts are the same size: 7/8 − 2/8 = 5/8.",
              ["1/4 = 2/8.", "7 − 2 = 5.", "Write 5/8."], "Frame: “1/4 = ___/8.”", "Strips: lay eighths under 1/4.",
              "Writing 6/4. Response: “Same-size parts first.”", [tools_fl([4, 8])], you=False),
        n_gen("We break 1 whole of 2 1/6.", "1 whole = 6/6. 2 1/6 = 1 + 6/6 + 1/6 = 1 7/6. The value is the same.",
              ["Take 1 whole from the 2.", "1 whole = 6/6.", "6/6 + 1/6 = 7/6.", "Write 1 7/6."], "Frame: “1 whole = ___ sixths.”",
              "Bars: swap 1 whole bar for 6 sixths.", "Writing 1 1/6. Response: “Where did the whole go?”", [tools_mx(2, 1, 6)], you=False,
              stuck="Gate: if breaking a whole is not secure, run the TA pre-teach first."),
    ],
    "ido": [
        n_sub(M(4, 2, 3), M(1, 4, 9), you=False, say="“2/3 = 6/9. Wholes: 4 − 1 = 3. Parts: 6/9 − 4/9 = 2/9.”", student="“The answer is 3 2/9.”"),
        n_sub(M(5, 9, 14), M(3, 2, 7), you=False, say="“2/7 = 4/14. Is 9/14 enough to take 4/14? Yes.”", student="“2 5/14.”"),
        n_sub(M(3, 1, 4), M(1, 5, 8), you=False, say="“1/4 = 2/8. Is 2/8 enough to take 5/8? No. Break a whole.”", student="“3 2/8 = 2 10/8. 2 10/8 − 1 5/8 = 1 5/8.”"),
    ],
    "wedo": [
        n_sub(M(4, 5, 6), M(2, 1, 6), you=False),
        n_sub(M(2, 1, 2), M(1, 1, 6), you=False),
        n_gen("We check Kim's answer.", "Kim took 6/14 from 11/14 (the wrong way). 6/14 is not enough: 4 6/14 = 3 20/14. 3 20/14 − 2 11/14 = 1 9/14.",
              ["3/7 = 6/14.", "Is 6/14 enough to take 11/14? No.", "Break a whole: 3 20/14.", "Wholes 3 − 2 = 1. Parts 20 − 11 = 9: 1 9/14. Circle No."],
              "Frame: “Kim is not right because ___.”", "Bars cut in 14: cross out 2 wholes, then 11 parts one at a time.",
              "Agreeing with Kim. Response: “Which fraction is first? Can you take 11 from 6?”", [tools_fb(14, 62, 5)], you=False),
        n_sub(M(3, 1, 3), M(1, 2, 3), you=False),
    ],
    "youdo": [
        n_sub(M(5, 7, 8), M(2, 3, 8)),
        n_sub(M(4, 4, 5), M(1, 1, 5)),
        n_gen("We find 3 5/6 − 1 1/6 and circle the answer.", "Wholes 3 − 1 = 2. Parts 5/6 − 1/6 = 4/6. The answer is 2 4/6.",
              ["Wholes: 3 − 1 = 2.", "Parts: 5/6 − 1/6 = 4/6.", "Circle 2 4/6."], "Frame: “I subtract the wholes. Then the parts.”",
              "Bars: cross out 1 whole and 1 sixth.", "Circling 4 4/6 (added the wholes). Response: “Point to the sign.”",
              [tools_mx(3, 5, 6)], tell="“Wholes, then parts.”"),
        n_sub(M(6, 3, 4), M(2, 1, 8)),
        n_sub(M(2, 1, 4), M(1, 5, 8), tell="“Is 2/8 enough to take 5/8?”"),
        n_sub(M(4, 1, 3), M(1, 2, 3), intro="We find how much dog food is left.", ell="Frame: “___ kg is left.” Point to “left”: subtract."),
        n_gen("We find how much ribbon is left after 2 cuts.", "Cut 1: 6 1/4 − 2 3/4 breaks a whole: 5 5/4 − 2 3/4 = 3 2/4. Cut 2: 3 2/4 − 1 2/4 = 2. The grid holds both steps.",
              ["6 1/4 = 5 5/4.", "5 5/4 − 2 3/4 = 3 2/4.", "3 2/4 − 1 2/4 = 2.", "Write 2 m."], "Frame: “First ___. Then ___. ___ m is left.”",
              "Bars in quarters: cross out 2 3/4, then 1 2/4.", "Adding the 2 cuts wrong. Response: “One cut at a time.”",
              [tools_mx(6, 1, 4), tools_fb(4, 25, 6)], tell="“Two steps. Write each step on the grid.”", reveals="Multi-step with a broken whole."),
        n_gen("We circle all the subtractions that break a whole.", "Compare the first fraction with the second in the same denominator: A 1/5 &lt; 3/5 (break), B 7/8 &gt; 3/8, C 1/4 &lt; 2/4 (break), D 5/6 &gt; 2/6.",
              ["A: 1/5 and 3/5: break.", "B: 7/8 and 3/8: no break.", "C: 1/2 = 2/4, and 1/4 &lt; 2/4: break.", "D: 1/3 = 2/6, and 5/6 &gt; 2/6: no break.", "Circle A and C."],
              "Frame: “___ breaks a whole because ___ is less than ___.”", "Strips for each pair of fraction parts.",
              "Circling only one (test: “all that apply” can be more than 1). Response: “Check every one.”", [tools_fl([4, 5, 6, 8])],
              tell="“There can be more than 1 answer.”", reveals="Decides when to break the whole (test format: circle all that apply)."),
    ],
    "exit": [
        n_sub(M(3, 3, 5), M(1, 8, 15), you=False, reveals="Partitions and makes the same denominator, no break."),
        n_sub(M(3, 1, 4), M(2, 3, 4), you=False, reveals="Breaks a whole (CCSS test format): 2/4."),
    ],
})
