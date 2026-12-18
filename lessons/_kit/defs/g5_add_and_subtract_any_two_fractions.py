"""G5 · Add and subtract any two fractions. WRM Y6 Autumn Block 3 (Fractions A) Step 6.
Sources: the step's Guide D teaching guide, teaching slides (1/3 + 1/4 on strips; Rashid uses 12 and Eman uses 24 for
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
        dict(q='Round 4,672 to the nearest hundred.<p class="big">4,672 ≈ <span class="box"></span></p>', a="4,700",
             slide="Round 4,672 to the nearest hundred.", strand="Round", when="last month"),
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
        dict(prompt="Bilal says 1/4 + 1/3 = 2/7. Is Bilal right?", svg=work_frac((1, 4), (1, 3)), work=choices(["Yes", "No"]),
             a="No. 3/12 + 4/12 = 7/12. Bilal added the denominators."),
        dict(prompt="Rashid uses 12 for 1/4 + 5/6. Eman uses 24. Find both answers. Are they equal?",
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
        dict(stars=3, prompt="A tank is 5/6 full. Saad uses 1/4 of the tank. Then he adds 1/3 of the tank. Find how full it is now.", **WORK,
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
    strands=["multiply facts (fluency)", "simplify (last week)", "round numbers (last month)", "divide (last term)"],
    checks=["A common multiple of 4 and 6: 12.", "1/3 = 4/12.", "Related denominators: 5/8 + 1/4 = 7/8."],
    gate="if students cannot list multiples or find equivalent fractions, practice with a multiplication chart and strips first (instructional assistant pre-teach).",
    vocab=[("denominator", "the equal parts in 1 whole"), ("common multiple", "a number in both times tables"), ("simplify", "divide top and bottom by the same number")],
    words=["“Are the parts the same size?”", "“What number do both denominators go into?”", "“What did you multiply by? Top and bottom.”",
           "“Is the answer more than 1? Can you simplify?”"],
    routine="List, change, add or subtract, check. Say each step aloud. Choral, partner, alone.",
    route=["1/3 + 1/4: 3s and 4s meet at 12: 4/12 + 3/12 = 7/12.", "1/4 + 5/6: 3/12 + 10/12 = 13/12 = 1 1/12.", "3/4 − 2/5: 15/20 − 8/20 = 7/20."],
    ido_watch=["<b>Adding the denominators</b>: “Are the parts the same size? Split the strips.”", "<b>Changing only 1 fraction</b>: “Both must be twelfths.”"],
    talk="Partner A lists the multiples, partner B changes the fractions. Swap for the next one. Stem: “___ and ___ both go into ___.”",
    wedo_watch=["<b>Agreeing with Bilal</b>: “Is 2/7 bigger than 1/3? It should be.”", "<b>Thinking Eman is wrong</b>: “Simplify 26/24. What do you get?”"],
    stuck="Give a multiplication chart: find the 2 rows and the first number in both. Then strips for the change.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts and fraction strips ready.",
    skip="Protect: add 2 unit fractions with the lists. Leave 4/5 + 5/4 and the tank (★★★) for later.",
    exits=["1/5 + 3/4 = 4/20 + 15/20 = 19/20. Shows: common denominator, changes both, adds.",
           "2/3 + 3/4 = 8/12 + 9/12 = 17/12 = 1 5/12. Shows: adds and writes an answer over 1 as a mixed number."],
    show="Show Rashid (12) and Eman (24) for 1/4 + 5/6: “What is the same? What is different? Which do you prefer?” (Both 1 1/12; 12 is the smallest.)",
    stems="“___ and ___ both go into ___.” · “I change ___ to ___.” · “The answer is more than 1, so ___.”",
    support="Multiplication chart, fraction strips, the Compare fraction lines tool, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["multiply facts", "simplify", "round numbers", "divide"],
                             "Give a multiplication chart for boxes 1 and 2, a number line 4,600 to 4,700 for box 3 and place value counters for box 4.")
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
        n_gen("We check Bilal's answer.", "Bilal added the denominators. Quarters and thirds are different sizes: 3/12 + 4/12 = 7/12, not 2/7.",
              ["4 and 3 both go into 12.", "1/4 = 3/12, 1/3 = 4/12.", "3/12 + 4/12 = 7/12.", "Circle No."], "Frame: “Bilal is not right because ___.”",
              "Strips: is 2/7 even as big as 1/3?", "Agreeing with Bilal. Response: “Is the total smaller than 1/3? It cannot be.”",
              [tools_fl([3, 4, 12])], you=False),
        n_gen("We compare Rashid's and Eman's methods.", "Any common multiple works. 13/12 = 1 1/12 and 26/24 = 1 2/24 = 1 1/12: the same. 12 is the smallest, so the numbers are smaller.",
              ["Rashid: 3/12 + 10/12 = 13/12 = 1 1/12.", "Eman: 6/24 + 20/24 = 26/24 = 1 2/24.", "Simplify 2/24 = 1/12.", "Circle Yes."],
              "Frame: “Both are right because ___.”", "Strips in twelfths and twenty-fourths side by side.",
              "Thinking only one is right. Response: “Simplify Eman's answer.”", [tools_fl([4, 6, 12])], you=False),
    ],
    "youdo": [
        n_frac((1, 2), (1, 3)),
        n_frac((3, 4), (1, 3), "−"),
        n_gen("We find 1/5 + 1/2 and circle the answer.", "5 and 2 both go into 10: 2/10 + 5/10 = 7/10.",
              ["5 and 2 both go into 10.", "1/5 = 2/10, 1/2 = 5/10.", "2 + 5 = 7: circle 7/10."], "Frame: “5 and 2 both go into ___.”",
              "Strips in tenths.", "Circling 2/7 (added the denominators). Response: “Are the parts the same size?”",
              [tools_fl([2, 5, 10])], tell="“Find a common multiple first.”"),
        n_frac((1, 4), (5, 6), reveals="CCSS assessment item: 1/4 + 5/6 = 1 1/12."),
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
        n_frac((2, 3), (3, 4), you=False, reveals="Adds and writes an answer over 1 as a mixed number: 1 5/12 (CCSS assessment type)."),
    ],
})


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0
from defs._yb33 import ft as _ft, mt as _mt
from math import lcm as _lcm


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _fs(a, b, op="+"):
    """support for a op b with unlike denominators: strips cut into the common denominator, bars drawn the same length."""
    D = _lcm(a[1], b[1]); x, y = a[0] * D // a[1], b[0] * D // b[1]; r = x + y if op == "+" else x - y
    A, B = _ft(a), _ft(b)
    res = f"{r}/{D}" + (f" = {_mt(r // D, r % D, D)}" if r > D else "")
    act = "Put the 2 sets of parts together" if op == "+" else f"Take {y}/{D} away from {x}/{D}"
    return _sup([f"Take fraction strips: {A} and {B}.", f"Lay {D}-part strips under each: {A} = {x}/{D}, {B} = {y}/{D}.",
                 f"{act}. Count the parts: {res}."],
                [f"Draw 2 bars the same length: one cut in {a[1]}, one cut in {b[1]}.", f"Cut both bars into {D} equal parts.",
                 f"Shade and count the {D}-parts: {x} {op} {y} = {r}."],
                f"“We can only {'add' if op == '+' else 'subtract'} parts of the same size. {a[1]} and {b[1]} both go into {D}.”",
                [tools_fl([a[1], b[1], D] if D <= 12 else [a[1], b[1]], to=2 if r > D else 1), tools_fb(D, r if op == "+" else x, 2 if r > D else 1)])


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p.get("guide", "") + _gd0(support=s)


_add_support(L, {
    "prereq": [
        _sup(["Make 4 rows of cubes in 4s: 4, 8, 12.", "Make towers of 6: 6, 12.", "Both reach 12."],
             ["Write the 4s and the 6s in 2 rows.", "Ring the first number in both rows: 12."],
             "“A common multiple is in both times tables.”", [MC(4, 6), {"k": "numberline", "from": 0, "to": 24, "step": 2, "marks": [12, 24]}]),
        _sup(["Lay a 1/3 strip.", "Lay twelfths under it until they match: 4 twelfths.", "1/3 = 4/12."],
             ["Draw a bar cut in 3. Shade 1 part.", "Cut each third into 4: 12 parts, 4 shaded."],
             "“Each third is cut into 4. The size does not change.”", [tools_fl([3, 12], marks=["1/3", "4/12"])]),
        _sup(["Lay 5/8 with eighth strips.", "Lay 1/4: it matches 2 eighths.", "Count the eighths: 7."],
             ["Draw a bar cut in 8. Shade 5.", "1/4 is 2 more eighths. Shade 2 more: 7/8."],
             "“Quarters cut in 2 make eighths, so 1/4 = 2/8.”", [tools_fl([4, 8]), tools_fb(8, 7)]),
    ],
    "ido": [_fs((1, 3), (1, 4)), _fs((1, 4), (5, 6)), _fs((3, 4), (2, 5), "−")],
    "wedo": [
        _fs((2, 3), (1, 5)), _fs((5, 6), (1, 4), "−"),
        _sup(["Lay 1/4 and 1/3 strips end to end.", "Compare with a 2/7 strip: 2/7 is shorter than 1/3 alone.", "Lay twelfths under: 3 + 4 = 7 twelfths."],
             ["Draw bars in 4 and in 3. Cut both into 12.", "Shade 3 twelfths and 4 twelfths: 7/12."],
             "“The total must be more than 1/3. 2/7 is less, so Bilal is not right.”", [tools_fl([3, 4, 12]), tools_fb(12, 7)]),
        _sup(["Lay 1/4 + 5/6 with twelfths: 3 + 10 = 13 twelfths.", "Lay it again with twenty-fourths: 6 + 20 = 26.", "Both reach 1 whole and a bit more: the same length."],
             ["Draw 2 bars of 1 whole: one in 12, one in 24.", "Shade 13 twelfths and 26 twenty-fourths. They end at the same place."],
             "“Any common multiple works. 12 gives smaller numbers.”", [tools_fl([4, 6, 12]), tools_fb(12, 13, 2)]),
    ],
    "youdo": [
        _fs((1, 2), (1, 3)), _fs((3, 4), (1, 3), "−"),
        _sup(["Lay 1/5 and 1/2 strips.", "Lay tenths under each: 2 tenths and 5 tenths.", "Count: 7 tenths."],
             ["Draw bars in 5 and in 2. Cut both into 10.", "Shade 2 + 5 = 7 tenths.", "2/7 is smaller than 1/2: it cannot be."],
             "“Make the parts the same size: tenths.”", [tools_fl([2, 5, 10]), tools_fb(10, 7)]),
        _fs((1, 4), (5, 6)), _fs((7, 8), (2, 3), "−"), _fs((1, 5), (3, 4)), _fs((4, 5), (5, 4)),
        _sup(["Take a twelfths strip for the tank. Lay 10 twelfths (5/6).", "Take 3 twelfths away (1/4): 7 left.", "Add 4 twelfths (1/3): 11 twelfths."],
             ["Draw a bar in 12 for the tank.", "Shade 10. Cross out 3. Shade 4 more.", "Count the shaded parts: 11/12."],
             "“Uses is take away. Adds is add. Use twelfths for both steps.”", [tools_fb(12, 11), tools_fl([3, 4, 6, 12])]),
    ],
    "exit": [_fs((1, 5), (3, 4)), _fs((2, 3), (3, 4))],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 8 × 7.", steps=["Find 8 groups of 7.", "Use 8 × 5 = 40 and 8 × 2 = 16.", "40 + 16 = 56. Write 56."],
         point="8 × 7 is 8 groups of 7. Split 7 into 5 and 2: 40 + 16 = 56.", ell="Frame: “8 times 7 is 56.”",
         tier2="Multiplication chart: read down the 8s column to 7.", watch="Writing 54 or 48. Response: “Count on 7 from 49: 7 × 7 + 7.”",
         tools=[{"k": "multchart", "col": 8, "row": 7}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}],
         support=_sup(["Make 8 rows of 7 counters.", "Split each row into 5 and 2.", "Count 40 and 16: 56."], ["Draw an 8 by 7 array split after 5 columns.", "40 + 16 = 56."],
                      "“8 sevens: 8 fives and 8 twos.”", [{"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}])),
    _gd0(intro="In this box we simplify 8/12.", steps=["Find a number that goes into 8 and 12: 4.", "8 ÷ 4 = 2. 12 ÷ 4 = 3.", "Write 2/3."],
         point="Dividing the numerator and the denominator by the same number makes bigger parts, not a different amount: 8/12 = 2/3.",
         ell="Frame: “8 and 12 both divide by 4.”", tier2="Fraction strips: 8 twelfths match 2 thirds.",
         watch="Writing 4/6 and stopping. Response: “Can you divide again?”", tools=[tools_fl([3, 12], marks=["8/12", "2/3"])],
         support=_sup(["Lay 8 twelfth strips.", "Find the thirds strip that matches: 2 thirds."], ["Draw a bar in 12, shade 8.", "Ring groups of 4 parts: 3 groups, 2 shaded."],
                      "“Same amount, bigger parts.”", [tools_fl([3, 12], marks=["8/12", "2/3"]), tools_fb(12, 8)])),
    _gd0(intro="In this box we round 4,672 to the nearest hundred.", steps=["Find the hundreds before and after: 4,600 and 4,700.", "Look at the tens: 7 tens. That is past 4,650.", "Write 4,700."],
         point="4,672 is between 4,600 and 4,700. It is past the middle, 4,650, so it is closer to 4,700.", ell="Frame: “4,672 is closer to 4,700.”",
         tier2="Number line 4,600 to 4,700: mark the middle.", watch="Writing 4,600 or 4,670. Response: “Which hundred is closer?”",
         tools=[{"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": "ends", "marks": [4650, 4672]}],
         support=_sup(["Build 4,672 with place value counters.", "Look at the tens: 7 tens is more than 5 tens.", "Round up: 4,700."],
                      ["Number line 4,600 to 4,700. Mark 4,650 and 4,672.", "4,672 is past the middle."],
                      "“Past the middle, so it rounds up.”", [{"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": "ends", "marks": [4650, 4672]},
                                                             {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,672"}])),
    _gd0(intro="In this box we divide 1,248 by 4.", steps=["Share 12 hundreds: 3 hundreds each.", "Share 4 tens: 1 ten each.", "Share 8 ones: 2 each. Write 312."],
         point="Division shares each place equally into 4 groups: 1,200 ÷ 4 = 300, 40 ÷ 4 = 10, 8 ÷ 4 = 2.", ell="Frame: “1,248 shared into 4 is 312.”",
         tier2="Place value counters on a chart, shared into 4 rows.", watch="Writing 3,12 or 302. Response: “How many tens in each group?”",
         tools=[{"k": "column", "op": "÷", "a": "1,248", "b": 4, "layout": "short"}],
         support=_sup(["Build 1,248 with counters. Exchange 1 thousand for 10 hundreds: 12 hundreds.", "Share into 4 groups: 3 hundreds, 1 ten, 2 ones each."],
                      ["Bar model: 1,248 split into 4 equal parts.", "Each part: 312."],
                      "“Share each place equally.”", [{"k": "barmodel", "mode": "share", "total": 1248, "groups": 4, "each": "?", "answer": 312},
                                                     {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "1,248"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# fractionstrips fractionlines fractionbar numberline multchart (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "row": 7}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "areamodel", "a": 7, "b": 8, "split": [[7], [5, 3]]}],
        [{"k": "fractionlines", "dens": [3, 12], "to": 1, "marks": ["8/12", "2/3"]}, {"k": "fractionbar", "den": 12, "shaded": 8}, {"k": "fractionstrips", "dens": [1, 3, 12], "line": "8/12"}],
        [{"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": "ends", "marks": [4650, 4672]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,672"}, {"k": "zoomline", "n": "4650", "round": "100"}],
        [{"k": "column", "op": "÷", "a": "1,248", "b": 4, "layout": "short"}, {"k": "barmodel", "mode": "share", "total": 1248, "groups": 4, "each": "?", "answer": 312}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "1,248"}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 24, "step": 2, "marks": [12, 24]}, {"k": "multchart", "col": 4, "row": 6}, {"k": "hundred", "start": 1, "end": 100, "multiples": 4, "shade": [12, 24, 36, 48, 60, 72, 84, 96]}],
        [{"k": "fractionstrips", "dens": [1, 3, 12]}, {"k": "fractionlines", "dens": [3, 12], "to": 1}, {"k": "fractionbar", "den": 3, "shaded": 1, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 4, 8]}, {"k": "fractionlines", "dens": [4, 8], "to": 1}, {"k": "fractionbar", "den": 8, "shaded": 7}],
    ],
    "ido": [
        [{"k": "fractionstrips", "dens": [1, 3, 4, 12]}, {"k": "fractionlines", "dens": [3, 4, 12], "to": 1}, {"k": "fractionbar", "den": 12, "shaded": 7, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 4, 6, 12]}, {"k": "fractionlines", "dens": [4, 6, 12], "to": 2}, {"k": "fractionbar", "den": 12, "shaded": 13, "bars": 2}],
        [{"k": "fractionstrips", "dens": [1, 4, 5]}, {"k": "fractionlines", "dens": [4, 5], "to": 1}, {"k": "fractionbar", "den": 20, "shaded": 15, "bars": 1}],
    ],
    "wedo": [
        [{"k": "fractionstrips", "dens": [1, 3, 5]}, {"k": "fractionlines", "dens": [3, 5], "to": 1}, {"k": "fractionbar", "den": 15, "shaded": 13, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 4, 6, 12]}, {"k": "fractionlines", "dens": [4, 6, 12], "to": 1}, {"k": "fractionbar", "den": 12, "shaded": 10, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 3, 4, 12]}, {"k": "fractionlines", "dens": [3, 4, 12], "to": 1}, {"k": "fractionbar", "den": 12, "shaded": 7}],
        [{"k": "fractionstrips", "dens": [1, 4, 6, 12]}, {"k": "fractionlines", "dens": [4, 6, 12], "to": 1}, {"k": "fractionbar", "den": 12, "shaded": 13, "bars": 2}],
    ],
    "youdo": [
        [{"k": "fractionstrips", "dens": [1, 2, 3, 6]}, {"k": "fractionlines", "dens": [2, 3, 6], "to": 1}, {"k": "fractionbar", "den": 6, "shaded": 5, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 3, 4, 12]}, {"k": "fractionlines", "dens": [3, 4, 12], "to": 1}, {"k": "fractionbar", "den": 12, "shaded": 9, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 2, 5, 10]}, {"k": "fractionlines", "dens": [2, 5, 10], "to": 1}, {"k": "fractionbar", "den": 10, "shaded": 7}],
        [{"k": "fractionstrips", "dens": [1, 4, 6, 12]}, {"k": "fractionlines", "dens": [4, 6, 12], "to": 2}, {"k": "fractionbar", "den": 12, "shaded": 13, "bars": 2}],
        [{"k": "fractionstrips", "dens": [1, 3, 8]}, {"k": "fractionlines", "dens": [3, 8], "to": 1}, {"k": "fractionbar", "den": 24, "shaded": 21, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 4, 5]}, {"k": "fractionlines", "dens": [4, 5], "to": 1}, {"k": "fractionbar", "den": 20, "shaded": 19, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 4, 5]}, {"k": "fractionlines", "dens": [4, 5], "to": 2}, {"k": "fractionbar", "den": 20, "shaded": 41, "bars": 2}],
        [{"k": "fractionstrips", "dens": [1, 3, 4, 6]}, {"k": "fractionlines", "dens": [3, 4, 6, 12], "to": 1}, {"k": "fractionbar", "den": 12, "shaded": 11}],
    ],
    "exit": [
        [{"k": "fractionstrips", "dens": [1, 4, 5]}, {"k": "fractionlines", "dens": [4, 5], "to": 1}, {"k": "fractionbar", "den": 20, "shaded": 19, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 3, 4, 12]}, {"k": "fractionlines", "dens": [3, 4, 12], "to": 2}, {"k": "fractionbar", "den": 12, "shaded": 17, "bars": 2}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 56, "rows": 7}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "fractionstrips", "dens": [1, 3, 12], "line": "8/12"}, {"k": "fractionbar", "den": 12, "shaded": 8}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,672"}, {"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": "ends", "marks": [4650, 4672]}),
        ({"k": "barmodel", "mode": "share", "total": 1248, "groups": 4, "each": "?", "answer": 312}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "1,248"}),
    ],
    "prereq": [
        ({"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "row": 6}),
        ({"k": "fractionbar", "den": 3, "shaded": 1, "bars": 1}, {"k": "fractionlines", "dens": [3, 12], "to": 1, "marks": ["1/3", "4/12"]}),
        ({"k": "fractionstrips", "dens": [1, 4, 8]}, {"k": "fractionbar", "den": 8, "shaded": 7}),
    ],
    "ido": [
        ({"k": "fractionstrips", "dens": [1, 3, 4, 12]}, {"k": "fractionbar", "den": 12, "shaded": 7, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 4, 6, 12]}, {"k": "fractionbar", "den": 12, "shaded": 13, "bars": 2}),
        ({"k": "fractionstrips", "dens": [1, 4, 5]}, {"k": "fractionbar", "den": 20, "shaded": 15, "bars": 1}),
    ],
    "wedo": [
        ({"k": "fractionstrips", "dens": [1, 3, 5]}, {"k": "fractionbar", "den": 15, "shaded": 13, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 4, 6, 12]}, {"k": "fractionbar", "den": 12, "shaded": 10, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 3, 4, 12]}, {"k": "fractionbar", "den": 12, "shaded": 7}),
        ({"k": "fractionbar", "den": 12, "shaded": 13, "bars": 2}, {"k": "fractionlines", "dens": [4, 6, 12], "to": 1}),
    ],
    "youdo": [
        ({"k": "fractionstrips", "dens": [1, 2, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 5, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 3, 4, 12]}, {"k": "fractionbar", "den": 12, "shaded": 9, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 2, 5, 10]}, {"k": "fractionbar", "den": 10, "shaded": 7}),
        ({"k": "fractionstrips", "dens": [1, 4, 6, 12]}, {"k": "fractionbar", "den": 12, "shaded": 13, "bars": 2}),
        ({"k": "fractionstrips", "dens": [1, 3, 8]}, {"k": "fractionbar", "den": 24, "shaded": 21, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 4, 5]}, {"k": "fractionbar", "den": 20, "shaded": 19, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 4, 5]}, {"k": "fractionbar", "den": 20, "shaded": 41, "bars": 2}),
        ({"k": "fractionbar", "den": 12, "shaded": 11}, {"k": "fractionlines", "dens": [3, 4, 6, 12], "to": 1}),
    ],
    "exit": [
        ({"k": "fractionstrips", "dens": [1, 4, 5]}, {"k": "fractionbar", "den": 20, "shaded": 19, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 3, 4, 12]}, {"k": "fractionbar", "den": 12, "shaded": 17, "bars": 2}),
    ],
})
