"""G5 · Add mixed numbers. WRM Y6 Autumn Block 3 (Fractions A) Step 7.
Sources: the step's Guide D teaching guide, teaching slides (add the wholes, then the parts in a common denominator;
19/15 = 1 4/15 carried as a whole; Amir partitions and Whitney changes to improper fractions for 1 3/4 + 3 2/5) and
worksheet. Denominators can be unrelated now (lowest common multiple). Pictures are our own: both mixed numbers as
bars cut into the common denominator; the working is wholes, parts, total. Year build yb33."""
from defs._yb33 import (M, padd, n_add, n_gen, two_bars, work_add, xeq, col, tools_mx, tools_fb, tools_fl, gurl, WORK, mults)
from defs._cc_b5 import guide, learn_guide, calc
from defs._cc_b2 import finish, warm_guide
from defs._yb17 import markall, choices

E = lambda *it, fs=40: xeq(list(it), fs=fs)

L = dict(
    id="G5_Add_mixed_numbers", warm_h=30, check_h=48,
    tools=["mixedfrac", "fractionbar", "fractionlines", "multchart"],
    grade="Grade 5",
    title="Add mixed numbers",
    ican="I can add mixed numbers with different denominators.",
    ccss="5.NF.A.1",
    wrm="WRM Year 6 · Autumn Block 3 · Step 7",
    student_intro="In this lesson we will add mixed numbers: the wholes, then the parts.",
    warm4=[
        calc("9 × 4 =", "36", strand="Multiply", when="fluency"),
        calc("1/3 + 1/4 =", "7/12", strand="Add fractions", when="last week"),
        dict(q=f'Circle the greatest.{choices(["0.6", "0.06", "0.66"])}', a="0.66", slide="Circle the greatest: 0.6, 0.06, 0.66.",
             strand="Decimals", when="last month"),
        calc("36 × 24 =", "864", strand="Multiply", when="last term"),
    ],
    prereq=[
        dict(q=f'Write as a mixed number.<div class="vis">{E((19, 15), "=", ("m", None, None, 15), fs=46)}</div>', a="1 4/15",
             slide="Write 19/15 as a mixed number."),
        dict(q=f'Complete.<div class="vis">{E((2, 3), "=", (None, 12), fs=46)}</div>', a="8/12", slide="2/3 = ___/12"),
        calc("2/3 + 1/4 =", "11/12"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 2 1/3"), ("common multiple", "a number in both times tables: 6 is in the 2s and the 3s"),
               ("improper fraction", "the numerator is greater than the denominator: 19/15")],
        svg=col(two_bars(M(2, 1, 3), M(1, 1, 2)), E("2", "+", "1", "=", "3", fs=30), E((2, 6), "+", (3, 6), "=", (5, 6), fs=30),
                E(M(2, 1, 3), "+", M(1, 1, 2), "=", M(3, 5, 6), fs=30), gap=6),
        rule="Add the wholes. Change the parts to a common denominator and add them. If the parts make more than 1, carry 1 whole.",
        stem="I add the wholes: ___. I add the parts: ___. The total is ___.",
    ),
    ido=[
        padd(M(2, 1, 3), M(1, 1, 2), bars_=True),
        padd(M(1, 3, 4), M(3, 2, 5)),
        padd(M(3, 5, 6), M(2, 1, 4)),
    ],
    wedo=[
        padd(M(1, 1, 2), M(2, 1, 5), bars_=True),
        padd(M(2, 1, 4), M(1, 1, 3)),
        dict(prompt="Max says 2 2/3 + 1 3/4 = 3 17/12. Is Max finished?", svg=E(M(3, 17, 12), "=", ("m", None, None, 12), fs=44),
             work=choices(["Yes", "No"]), a="No. 17/12 = 1 5/12, so 3 17/12 = 4 5/12."),
        padd(M(4, 3, 5), M(1, 1, 2)),
    ],
    youdo=[
        padd(M(1, 1, 4), M(2, 1, 3), stars=1),
        padd(M(3, 1, 2), M(1, 1, 3), stars=1),
        dict(stars=1, prompt="Find 1 1/2 + 2 1/4. Circle the answer.", svg=E(M(1, 1, 2), "+", M(2, 1, 4), "=", "?", fs=44),
             work=choices(["3 3/4", "3 2/6", "3 2/4"]), a="3 3/4"),
        padd(M(2, 3, 4), M(1, 2, 3), stars=2),
        padd(M(5, 4, 5), M(2, 1, 3), stars=2),
        padd(M(1, 3, 4), M(2, 1, 3), stars=2, prompt="Ali walks 1 3/4 km to school. Then he walks 2 1/3 km to the park. Find the total distance."),
        dict(stars=3, prompt="A triangle has sides 2 1/2 cm, 1 2/3 cm and 3 1/4 cm. Find the perimeter.", **WORK,
             svg=E(("m", None, None, 12), "cm", fs=34), a="2 6/12 + 1 8/12 + 3 3/12 = 6 17/12 = 7 5/12 cm"),
        dict(stars=3, prompt="Find the missing mixed number.", svg=E(M(1, 2, 5), "+", ("m", None, None, 10), "=", M(4, 1, 2), fs=44),
             a="3 1/10 (2/5 = 4/10, 1/2 = 5/10; 1 + 3 = 4; 4/10 + 1/10 = 5/10)"),
    ],
    exit=[
        padd(M(2, 2, 3), M(1, 1, 6)),
        padd(M(7, 5, 8), M(1, 2, 3)),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 3 · Step 7 · Add mixed numbers"
L["guide_url"] = gurl("G5", 3, 7)
L["guide"] = guide(
    one="Add the wholes, then the parts in a common denominator, and carry a whole when the parts make more than 1: “Wholes with wholes, parts with parts, and if the parts make a whole, carry it.”",
    dnm="a fraction part over 1 (19/15) is not a finished answer: 5 19/15 = 6 4/15. Change BOTH fraction parts when the denominators are not related.",
    model="Bars of both mixed numbers cut into the common denominator; the working has 3 lines: wholes, parts, total.",
    avoid="Leaving an improper fraction part. Adding the denominators. Always changing to improper fractions (big numbers).",
    strands=["multiply facts (fluency)", "add fractions (last week)", "decimals (last month)", "multiply 2 digits (last term)"],
    checks=["19/15 = 1 4/15.", "2/3 = 8/12.", "2/3 + 1/4 = 11/12."],
    gate="if improper to mixed is not secure, run the TA pre-teach (mixed and improper on strips) before adding.",
    vocab=[("mixed number", "a whole number and a fraction"), ("common multiple", "a number in both times tables"), ("improper fraction", "numerator greater than the denominator")],
    words=["“Add the wholes. Then the parts.”", "“What number do both denominators go into?”", "“Do the parts make more than 1 whole?”",
           "“Which method is easier here?”"],
    routine="Line 1 wholes, line 2 parts, line 3 total, then check: more than 1? Choral, partner, alone.",
    route=["2 1/3 + 1 1/2 on bars: 3 wholes; 2/6 + 3/6 = 5/6; 3 5/6.", "1 3/4 + 3 2/5: 4 wholes; 15/20 + 8/20 = 23/20 = 1 3/20; 5 3/20.",
           "3 5/6 + 2 1/4: 5 wholes; 10/12 + 3/12 = 13/12 = 1 1/12; 6 1/12."],
    ido_watch=["<b>Leaving 4 23/20</b>: “Is 23/20 more than 1? Carry it.”", "<b>Changing only one part</b>: “Both parts must be twentieths.”"],
    talk="Partner A adds the wholes, partner B the parts; then together check “more than 1?”. Stem: “I add the wholes: ___.”",
    wedo_watch=["<b>Agreeing with Max</b>: “Is 17/12 less than 1?”", "<b>Adding the denominators</b>: “Are the parts the same size?”"],
    stuck="Forced choice: “Do the parts make more than 1 whole: yes or no?” Then ring a whole on the bar.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts, fraction strips and the Mixed numbers tool ready.",
    skip="Protect: add with no carry. Leave the perimeter and missing number (★★★) for later.",
    exits=["2 2/3 + 1 1/6 = 3 + 4/6 + 1/6 = 3 5/6. Shows: common denominator on the parts, then adds.",
           "7 5/8 + 1 2/3 = 8 + 15/24 + 16/24 = 8 31/24 = 9 7/24. Shows: carries a fraction over 1 whole."],
    show="Show Amir (partition) and Whitney (improper: 7/4 + 17/5) for 1 3/4 + 3 2/5: “What is the same? Which do you prefer?” (Both 5 3/20.)",
    stems="“I add the wholes: ___. I add the parts: ___.” · “The parts make more than 1, so I carry ___.”",
    support="Multiplication chart, fraction strips (several wholes), the Mixed numbers tool, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["multiply facts", "add fractions", "decimals", "multiply 2 digits"],
                             "Give a multiplication chart for box 1, fraction strips for box 2, a place value chart for box 3 and grid paper for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will add mixed numbers: the wholes, then the parts.",
    point="2 1/3 + 1 1/2: the wholes make 3. Thirds and halves are different sizes, so cut both into sixths: 2/6 + 3/6 = 5/6. Total 3 5/6.",
    ell="Pre-teach mixed number, common multiple, improper fraction. Point to the full bars (“wholes”) and the part bars (“parts”). Frame: “I add the wholes: ___.”",
    student="“2 + 1 = 3. 2/6 + 3/6 = 5/6. The total is 3 5/6.” Choral, partner, alone.",
    tier2="Fraction strips: build both mixed numbers, line up the wholes, then lay the parts on a sixths strip.",
    watch="Students who write 3 2/5 (added the parts' tops and bottoms). Response: “Are thirds and halves the same size?”")

finish(L, {
    "prereq": [
        n_gen("We write 19/15 as a mixed number.", "15 fifteenths make 1 whole. 19 − 15 = 4, so 19/15 = 1 4/15.",
              ["15/15 = 1 whole.", "19 − 15 = 4.", "Write 1 4/15."], "Frame: “19/15 = ___ whole and ___ fifteenths.”",
              "Strips: 19 fifteenths, ring 15 of them.", "Writing 4/15. Response: “Where is the whole?”", [tools_fb(15, 19, 2)], you=False,
              stuck="Gate: if this is not secure, run the TA pre-teach first."),
        n_gen("We change 2/3 to twelfths.", "3 × 4 = 12, so × 4 top and bottom: 8/12.", ["3 × 4 = 12.", "2 × 4 = 8.", "Write 8/12."],
              "Frame: “× 4 top and bottom.”", "Strips: twelfths under 2/3.", "Writing 2/12. Response: “Top and bottom both × 4.”", [tools_fl([3, 12])], you=False),
        n_gen("We find 2/3 + 1/4.", "3 and 4 both go into 12: 8/12 + 3/12 = 11/12.", ["3 and 4 both go into 12.", "8/12 + 3/12.", "Write 11/12."],
              "Frame: “3 and 4 both go into ___.”", "Strips in twelfths.", "Writing 3/7. Response: “Same-size parts first.”", [tools_fl([3, 4, 12])], you=False),
    ],
    "ido": [
        n_add(M(2, 1, 3), M(1, 1, 2), you=False, say="“2 and 1 make 3 wholes. Thirds and halves: change both to sixths.”", student="“2/6 + 3/6 = 5/6. 3 5/6.”"),
        n_add(M(1, 3, 4), M(3, 2, 5), you=False, say="“4s and 5s meet at 20.”", student="“15/20 + 8/20 = 23/20 = 1 3/20. 5 3/20.”"),
        n_add(M(3, 5, 6), M(2, 1, 4), you=False, say="“6s and 4s meet at 12.”", student="“10/12 + 3/12 = 13/12 = 1 1/12. 6 1/12.”"),
    ],
    "wedo": [
        n_add(M(1, 1, 2), M(2, 1, 5), you=False),
        n_add(M(2, 1, 4), M(1, 1, 3), you=False),
        n_gen("We check if Max is finished.", "17/12 is more than 1: 17/12 = 1 5/12. 3 + 1 5/12 = 4 5/12. Max is not finished.",
              ["Is 17/12 more than 1? Yes.", "17/12 = 1 5/12.", "3 + 1 = 4: write 4 5/12.", "Circle No."], "Frame: “Max is not finished because ___.”",
              "Mixed numbers tool: 17 twelfths, ring 12.", "Circling Yes. Response: “Is 17/12 less than 1 whole?”", [tools_mx(4, 5, 12)], you=False),
        n_add(M(4, 3, 5), M(1, 1, 2), you=False),
    ],
    "youdo": [
        n_add(M(1, 1, 4), M(2, 1, 3)),
        n_add(M(3, 1, 2), M(1, 1, 3)),
        n_gen("We find 1 1/2 + 2 1/4 and circle the answer.", "Wholes 1 + 2 = 3. 1/2 = 2/4, so 2/4 + 1/4 = 3/4. Total 3 3/4.",
              ["Wholes: 1 + 2 = 3.", "1/2 = 2/4.", "2/4 + 1/4 = 3/4.", "Circle 3 3/4."], "Frame: “I add the wholes. Then the parts.”",
              "Strips in quarters.", "Circling 3 2/6 (added tops and bottoms). Response: “Are halves and quarters the same size?”",
              [tools_mx(3, 3, 4)], tell="“Same-size parts first.”"),
        n_add(M(2, 3, 4), M(1, 2, 3)),
        n_add(M(5, 4, 5), M(2, 1, 3)),
        n_add(M(1, 3, 4), M(2, 1, 3), intro="We find the total distance Ali walks.", ell="Frame: “Ali walks ___ km in all.” Point to “total”: add."),
        n_gen("We find the perimeter of the triangle.", "Add 3 mixed numbers: wholes 2 + 1 + 3 = 6; parts in twelfths 6/12 + 8/12 + 3/12 = 17/12 = 1 5/12. Perimeter 7 5/12 cm. The grid holds the steps.",
              ["Wholes: 2 + 1 + 3 = 6.", "Change: 1/2 = 6/12, 2/3 = 8/12, 1/4 = 3/12.", "Parts: 6 + 8 + 3 = 17: 17/12 = 1 5/12.", "Write 7 5/12 cm."],
              "Frame: “The perimeter is ___ cm.” Point to the 3 sides.", "Strips in twelfths for the 3 parts.",
              "Adding only 2 sides. Response: “How many sides? Add all 3.”", [tools_fl([2, 3, 4, 12])],
              tell="“Perimeter: add all the sides. Use twelfths.”", reveals="Multi-step: 3 addends with a carry."),
        n_gen("We find the missing mixed number.", "Wholes: 1 + ___ = 4, so 3. Parts in tenths: 4/10 + ___ = 5/10, so 1/10. Missing 3 1/10.",
              ["2/5 = 4/10. 1/2 = 5/10.", "Wholes: 1 + 3 = 4.", "Parts: 4/10 + 1/10 = 5/10.", "Write 3 1/10."], "Frame: “1 + ___ = 4. 4 + ___ = 5.”",
              "Strips in tenths: count on from 4/10 to 5/10.", "Adding (5 9/10). Response: “What do we add to get 4 1/2?”", [tools_mx(4, 5, 10)],
              tell="“Work back: wholes, then parts.”", reveals="Works back from the total."),
    ],
    "exit": [
        n_add(M(2, 2, 3), M(1, 1, 6), you=False, reveals="Common denominator on the parts, then adds: 3 5/6."),
        n_add(M(7, 5, 8), M(1, 2, 3), you=False, reveals="Carries a fraction over 1 whole: 9 7/24."),
    ],
})
