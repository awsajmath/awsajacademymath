"""G5 · Add and subtract any two fractions. WRM Y6 Autumn Block 3 (Fractions A) Step 6.
Sources: the step's Guide D teaching guide, teaching slides (1/3 + 1/4 on strips; Ron uses 12 and Eva uses 24 for
1/4 + 5/6; subtracting unlike fractions; answers over 1 as mixed numbers) and worksheet. The denominators are NOT
multiples of each other now: find a common multiple (lists of multiples), change both fractions, then add or
subtract. CCSS test item added: 1/4 + 5/6 = 1 1/12 (We Do, You Do, Exit-type). Pictures are our own: both fractions
as bars of the same length, then both cut into the common denominator; lists with the common multiple circled.
Year build yb33."""
from defs._yb33 import (pfrac, n_frac, n_gen, frac_bars, mults, work_frac, xeq, col, tools_fb, tools_fl, gurl, WORK, explain)
from defs._cc_b5 import guide, learn_guide, calc
from defs._cc_b2 import finish, warm_guide
from defs._yb17 import markall, choices

E = lambda *it, fs=40: xeq(list(it), fs=fs)
MC = lambda c, r: {"k": "multchart", "col": c, "row": r}

L = dict(
    id="G5_Add_and_subtract_any_two_fractions", warm_h=30, check_h=48,
    tools=["fractionbar", "fractionlines", "multchart", "barmodel"],
    grade="Grade 5",
    title="Add and subtract any two fractions",
    ican="I can add and subtract fractions with any denominators.",
    ccss="5.NF.A.1",
    wrm="WRM Year 6 · Autumn Block 3 · Step 6",
    student_intro="In this lesson we will add and subtract fractions when the denominators are different.",
    warm4=[
        calc("8 × 7 =", "56", strand="Multiply", when="fluency"),
        dict(q=f'Simplify.<div class="vis">{E((8, 12), "=", (None, None), fs=44)}</div>', a="2/3", slide="Simplify 8/12.",
             strand="Simplify", when="last week"),
        dict(q='Round 4.67 to the nearest tenth.<p class="big">4.67 ≈ <span class="box"></span></p>', a="4.7",
             slide="Round 4.67 to the nearest tenth.", strand="Decimals", when="last month"),
        calc("1,248 ÷ 4 =", "312", strand="Divide", when="last term"),
    ],
    prereq=[
        dict(q=f'Find a common multiple of 4 and 6.<div class="vis">{mults(4, 6, n=5, ring=-1)}</div><p class="big"><span class="box"></span></p>',
             a="12 (or 24)", slide="Find a common multiple of 4 and 6."),
        dict(q=f'Complete.<div class="vis">{E((1, 3), "=", (None, 12), fs=46)}</div>', a="4/12", slide="1/3 = ___/12"),
        calc("5/8 + 1/4 =", "7/8 (1/4 = 2/8)"),
    ],
    intro=dict(
        vocab=[("denominator", "the bottom number: the equal parts in 1 whole"), ("common multiple", "a number in both times tables: 12 is in the 4s and the 6s"),
               ("simplify", "divide the numerator and the denominator by the same number")],
        svg=col(frac_bars((1, 4), (1, 6), 12, unit=300), E((1, 4), "+", (1, 6), "=", (3, 12), "+", (2, 12), "=", (5, 12), fs=32), gap=12),
        rule="Find a common multiple of the denominators. Change both fractions. Add or subtract the numerators. Simplify if you can.",
        stem="___ and ___ both go into ___. I change both fractions to ___.",
    ),
    ido=[
        pfrac((1, 3), (1, 4), lists=True),
        pfrac((1, 4), (5, 6)),
        pfrac((3, 4), (2, 5), "−", lists=True),
    ],
    wedo=[
        pfrac((2, 3), (1, 5)),
        pfrac((5, 6), (1, 4), "−"),
        dict(prompt="Tiny says 1/4 + 1/3 = 2/7. Is Tiny right?", svg=work_frac((1, 4), (1, 3)), work=choices(["Yes", "No"]),
             a="No. 3/12 + 4/12 = 7/12. Tiny added the denominators."),
        dict(prompt="Ron uses 12 for 1/4 + 5/6. Eva uses 24. Find both answers. Are they equal?",
             svg=col(E((3, 12), "+", (10, 12), "=", (None, 12), "=", ("m", None, None, 12), fs=34),
                     E((6, 24), "+", (20, 24), "=", (None, 24), "=", ("m", None, None, 24), fs=34), gap=10),
             work=choices(["Yes", "No"]), wide=True, a="13/12 = 1 1/12 and 26/24 = 1 2/24 = 1 1/12. Yes, equal. 12 is the smallest common multiple."),
    ],
    youdo=[
        pfrac((1, 2), (1, 3), stars=1),
        pfrac((3, 4), (1, 3), "−", stars=1),
        dict(stars=1, prompt="Find 1/5 + 1/2. Circle the answer.", svg=E((1, 5), "+", (1, 2), "=", "?", fs=48),
             work=choices(["2/7", "7/10", "2/10"]), a="7/10"),
        pfrac((1, 4), (5, 6), stars=2),
        pfrac((7, 8), (2, 3), "−", stars=2),
        pfrac((1, 5), (3, 4), stars=2, prompt="Noor drinks 1/5 l of milk and 3/4 l of water. Find how much she drinks in all."),
        pfrac((4, 5), (5, 4), stars=3, prompt="Find 4/5 + 5/4. Write the answer as a mixed number."),
        dict(stars=3, prompt="A tank is 5/6 full. Sam uses 1/4 of the tank. Then he adds 1/3 of the tank. Find how full it is now.", **WORK,
             svg=E((None, None), "full", fs=34), a="5/6 − 1/4 = 10/12 − 3/12 = 7/12; 7/12 + 1/3 = 7/12 + 4/12 = 11/12 full"),
    ],
    exit=[
        pfrac((1, 5), (3, 4)),
        pfrac((2, 3), (3, 4)),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 3 · Step 6 · Add and subtract any two fractions"
L["guide_url"] = gurl("G5", 3, 6)
L["guide"] = guide(
    one="To add or subtract fractions with different denominators, find a common multiple, change BOTH fractions to that denominator, then add or subtract the numerators: “4 and 6 both go into 12, so I change both fractions to twelfths.”",
    dnm="both fractions usually change now (neither denominator is a multiple of the other). Multiply the numerator and the denominator by the same number. Write an answer over 1 as a mixed number; simplify.",
    model="Two bars of the same length, then both cut into the common denominator. Lists of multiples with the first common one circled.",
    avoid="Adding the denominators (1/4 + 1/3 = 2/7). Changing only one fraction. Changing the numerator only.",
    strands=["multiply facts (fluency)", "simplify (last week)", "round decimals (last month)", "divide (last term)"],
    checks=["A common multiple of 4 and 6: 12.", "1/3 = 4/12.", "Related denominators: 5/8 + 1/4 = 7/8."],
    gate="if students cannot list multiples or find equivalent fractions, practice with a multiplication chart and strips first (TA pre-teach).",
    vocab=[("denominator", "the equal parts in 1 whole"), ("common multiple", "a number in both times tables"), ("simplify", "divide top and bottom by the same number")],
    words=["“Are the parts the same size?”", "“What number do both denominators go into?”", "“What did you multiply by? Top and bottom.”",
           "“Is the answer more than 1? Can you simplify?”"],
    routine="List, change, add or subtract, check. Say each step aloud. Choral, partner, alone.",
    route=["1/3 + 1/4: 3s and 4s meet at 12: 4/12 + 3/12 = 7/12.", "1/4 + 5/6: 3/12 + 10/12 = 13/12 = 1 1/12.", "3/4 − 2/5: 15/20 − 8/20 = 7/20."],
    ido_watch=["<b>Adding the denominators</b>: “Are the parts the same size? Split the strips.”", "<b>Changing only 1 fraction</b>: “Both must be twelfths.”"],
    talk="Partner A lists the multiples, partner B changes the fractions. Swap for the next one. Stem: “___ and ___ both go into ___.”",
    wedo_watch=["<b>Agreeing with Tiny</b>: “Is 2/7 bigger than 1/3? It should be.”", "<b>Thinking Eva is wrong</b>: “Simplify 26/24. What do you get?”"],
    stuck="Give a multiplication chart: find the 2 rows and the first number in both. Then strips for the change.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts and fraction strips ready.",
    skip="Protect: add 2 unit fractions with the lists. Leave 4/5 + 5/4 and the tank (★★★) for later.",
    exits=["1/5 + 3/4 = 4/20 + 15/20 = 19/20. Shows: common denominator, changes both, adds.",
           "2/3 + 3/4 = 8/12 + 9/12 = 17/12 = 1 5/12. Shows: adds and writes an answer over 1 as a mixed number."],
    show="Show Ron (12) and Eva (24) for 1/4 + 5/6: “What is the same? What is different? Which do you prefer?” (Both 1 1/12; 12 is the smallest.)",
    stems="“___ and ___ both go into ___.” · “I change ___ to ___.” · “The answer is more than 1, so ___.”",
    support="Multiplication chart, fraction strips, the Compare fraction lines tool, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["multiply facts", "simplify", "round decimals", "divide"],
                             "Give a multiplication chart for boxes 1 and 2, a number line in tenths for box 3 and place value counters for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will add and subtract fractions when the denominators are different.",
    point="Quarters and sixths are different sizes, so we cannot count them together. Cut both into twelfths (the same size): 1/4 = 3/12, 1/6 = 2/12, so 5/12.",
    ell="Pre-teach denominator, common multiple, simplify. Say the 4s and 6s aloud and point to 12 in both lists. Frame: “4 and 6 both go into 12.”",
    student="“1/4 = 3/12. 1/6 = 2/12. 3/12 + 2/12 = 5/12.” Choral, partner, alone.",
    tier2="Fraction strips: lay a quarter and a sixth on the twelfths strip and count the twelfths under each.",
    watch="Students who write 2/10. Response: “Are quarters and sixths the same size? Make them the same first.”")

finish(L, {
    "prereq": [
        n_gen("We find a common multiple of 4 and 6.", "List the 4s and the 6s: 12 is in both lists, so 12 is a common multiple (24 is too).",
              ["Count in 4s: 4, 8, 12.", "Count in 6s: 6, 12.", "12 is in both: write 12."], "Frame: “12 is in the 4s and the 6s.”",
              "Multiplication chart: ring the 4 and 6 rows.", "Writing 10 (4 + 6). Response: “Is 10 in the 4s?”", [MC(4, 6)], you=False),
        n_gen("We change 1/3 to twelfths.", "3 × 4 = 12, so × 4 top and bottom: 1/3 = 4/12.", ["3 × 4 = 12.", "1 × 4 = 4.", "Write 4/12."],
              "Frame: “× 4 top and bottom.”", "Strips: lay twelfths under 1/3.", "Writing 1/12. Response: “Top and bottom both × 4.”",
              [tools_fl([3, 12])], you=False, stuck="Gate: if equivalent fractions are shaky, use strips first."),
        n_gen("We find 5/8 + 1/4.", "8 is a multiple of 4: 1/4 = 2/8. 5/8 + 2/8 = 7/8.", ["1/4 = 2/8.", "5 + 2 = 7.", "Write 7/8."],
              "Frame: “1/4 = ___/8.”", "Strips in eighths.", "Writing 6/12. Response: “Same-size parts first.”", [tools_fl([4, 8])], you=False),
    ],
    "ido": [
        n_frac((1, 3), (1, 4), you=False, say="“3s: 3, 6, 9, 12. 4s: 4, 8, 12. 12 is in both.”", student="“4/12 + 3/12 = 7/12.”"),
        n_frac((1, 4), (5, 6), you=False, say="“4 and 6 both go into 12. Change both.”", student="“3/12 + 10/12 = 13/12 = 1 1/12.”"),
        n_frac((3, 4), (2, 5), "−", you=False, say="“4s and 5s meet at 20.”", student="“15/20 − 8/20 = 7/20.”"),
    ],
    "wedo": [
        n_frac((2, 3), (1, 5), you=False),
        n_frac((5, 6), (1, 4), "−", you=False),
        n_gen("We check Tiny's answer.", "Tiny added the denominators. Quarters and thirds are different sizes: 3/12 + 4/12 = 7/12, not 2/7.",
              ["4 and 3 both go into 12.", "1/4 = 3/12, 1/3 = 4/12.", "3/12 + 4/12 = 7/12.", "Circle No."], "Frame: “Tiny is not right because ___.”",
              "Strips: is 2/7 even as big as 1/3?", "Agreeing with Tiny. Response: “Is the total smaller than 1/3? It cannot be.”",
              [tools_fl([3, 4, 12])], you=False),
        n_gen("We compare Ron's and Eva's methods.", "Any common multiple works. 13/12 = 1 1/12 and 26/24 = 1 2/24 = 1 1/12: the same. 12 is the smallest, so the numbers are smaller.",
              ["Ron: 3/12 + 10/12 = 13/12 = 1 1/12.", "Eva: 6/24 + 20/24 = 26/24 = 1 2/24.", "Simplify 2/24 = 1/12.", "Circle Yes."],
              "Frame: “Both are right because ___.”", "Strips in twelfths and twenty-fourths side by side.",
              "Thinking only one is right. Response: “Simplify Eva's answer.”", [tools_fl([4, 6, 12])], you=False),
    ],
    "youdo": [
        n_frac((1, 2), (1, 3)),
        n_frac((3, 4), (1, 3), "−"),
        n_gen("We find 1/5 + 1/2 and circle the answer.", "5 and 2 both go into 10: 2/10 + 5/10 = 7/10.",
              ["5 and 2 both go into 10.", "1/5 = 2/10, 1/2 = 5/10.", "2 + 5 = 7: circle 7/10."], "Frame: “5 and 2 both go into ___.”",
              "Strips in tenths.", "Circling 2/7 (added the denominators). Response: “Are the parts the same size?”",
              [tools_fl([2, 5, 10])], tell="“Find a common multiple first.”"),
        n_frac((1, 4), (5, 6), reveals="CCSS test item: 1/4 + 5/6 = 1 1/12."),
        n_frac((7, 8), (2, 3), "−"),
        n_frac((1, 5), (3, 4), intro="We find how much Noor drinks in all.", ell="Frame: “Noor drinks ___ l in all.” Point to “in all”: add."),
        n_frac((4, 5), (5, 4), tell="“The answer is more than 1. Write a mixed number.”"),
        n_gen("We find how full the tank is after 2 steps.", "Step 1: 5/6 − 1/4 = 10/12 − 3/12 = 7/12. Step 2: 7/12 + 1/3 = 7/12 + 4/12 = 11/12. The grid holds both steps.",
              ["5/6 = 10/12, 1/4 = 3/12.", "10/12 − 3/12 = 7/12.", "1/3 = 4/12.", "7/12 + 4/12 = 11/12 full."],
              "Frame: “First ___. Then ___. The tank is ___ full.”", "A bar of 12 for the tank: shade 10, cross out 3, shade 4 more.",
              "Adding all 3 fractions. Response: “Uses means take away. Adds means add.”", [tools_fb(12, 11), tools_fl([3, 4, 6, 12])],
              tell="“Two steps. Use twelfths for both.”", reveals="Multi-step with unlike denominators."),
    ],
    "exit": [
        n_frac((1, 5), (3, 4), you=False, reveals="Common denominator, changes both, adds: 19/20."),
        n_frac((2, 3), (3, 4), you=False, reveals="Adds and writes an answer over 1 as a mixed number: 1 5/12 (CCSS test type)."),
    ],
})
