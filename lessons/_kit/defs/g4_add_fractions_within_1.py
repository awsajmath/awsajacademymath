"""G4 · Add fractions within 1. WRM Y5 Autumn Block 4 (Fractions A) Step 10.
Sources: the step's Guide D teaching guide (lesson journey, teaching points, misconceptions, exit ticket), teaching slides
(fraction wall 1/4 + 3/8, worked examples 1/3 + 1/6, 3/4 + 1/12, abstract 7/20 + 2/5) and worksheet (bars, part-whole,
missing numerators). One denominator is a multiple of the other; totals stay within 1 (Step 11 crosses 1).
Pictures are our own: fraction bars of the same length that line up, and × arrows top and bottom."""
from defs._yb17 import (BOX, SBOX, choices, _gd, finish, warm_guide, guide, learn_guide, calc, xeq, fbars, R, col,
                        C1, C2, addbars, scale, wcompare, n_add, n_gen, tools_fb, tools_fl, stack, MC, eqa, markall, vis)

E = lambda *it, fs=40: xeq(list(it), fs=fs)


def P(f1, f2, bars=True, split=False, total=True, **kw):
    """an addition problem: the bars on top (if any), the 2-line working below."""
    d = dict(prompt=f"Find {f1[0]}/{f1[1]} + {f2[0]}/{f2[1]}.", work=vis(eqa(f1, f2)))
    if bars:
        d["svg"] = addbars(f1, f2, total=total, split=split, lab_total=None)
    d.update(kw)
    return d

L = dict(
    id="G4_Add_fractions_within_1", warm_h=30, check_h=48,
    tools=["fractionbar", "fractionlines", "fractionstrips", "multchart"],
    grade="Grade 4",
    title="Add fractions within 1",
    ican="I can make the denominators the same and add fractions.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 10",
    student_intro="In this lesson we will make the denominators the same and add fractions.",
    warm4=[
        dict(q='<p class="big">7 × 8 =</p>', a="56", slide="7 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Circle the prime number.{choices(["9", "15", "17", "21"])}', a="17", slide="Circle the prime number: 9, 15, 17, 21",
             strand="Factors and primes", when="last month"),
        dict(q=f'Write &lt;, &gt; or =.<div class="vis">{wcompare((5, 8), (3, 8))}</div>', a="5/8 &gt; 3/8",
             slide="Write <, > or =: 5/8 ___ 3/8", strand="Fractions", when="last week"),
        dict(q='<p class="big">1,425 × 4 =</p>', a="5,700", slide="1,425 × 4 = ___", strand="Multiply", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{scale(1, 3, 2, n2=None)}</div>', a="2/6", slide="1/3 = ___/6"),
        dict(q='<p class="big">2/6 + 1/6 =</p>', a="3/6", slide="2/6 + 1/6 = ___", calc=True),
        dict(q='<p class="big">20 ÷ 5 =</p>', a="4", slide="20 ÷ 5 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("denominator", "the bottom number: the equal parts in 1 whole"), ("numerator", "the top number: how many parts"),
               ("equivalent fractions", "fractions with the same value: 1/3 = 2/6")],
        svg=stack(addbars((1, 3), (1, 6), lab_total=(3, 6)), E((1, 3), "+", (1, 6), "=", (2, 6), "+", (1, 6), "=", (3, 6), fs=30)),
        rule="Make the denominators the same. Then add the numerators. The denominator stays the same.",
        stem="I change ___ to ___. Then ___ + ___ = ___.",
    ),
    ido=[
        P((1, 3), (1, 6), a="2/6 + 1/6 = 3/6"),
        P((3, 4), (1, 12), a="9/12 + 1/12 = 10/12"),
        P((7, 20), (2, 5), bars=False, svg=scale(2, 5, 4), a="2/5 = 8/20; 7/20 + 8/20 = 15/20"),
    ],
    wedo=[
        P((1, 4), (3, 8), a="2/8 + 3/8 = 5/8"),
        P((2, 5), (3, 10), total=False, a="4/10 + 3/10 = 7/10"),
        P((1, 3), (1, 9), bars=False, svg=scale(1, 3, 3), a="1/3 = 3/9; 3/9 + 1/9 = 4/9"),
        dict(prompt="Tiny says 1/2 + 1/4 = 2/6. Is Tiny right?", svg=addbars((1, 2), (1, 4), lab_total=None),
             work=choices(["Yes", "No"]),
             a="No. 2/4 + 1/4 = 3/4."),
    ],
    youdo=[
        P((1, 2), (1, 4), stars=1, split=True, total=False, a="2/4 + 1/4 = 3/4"),
        P((1, 5), (2, 10), stars=1, split=True, total=False, a="2/10 + 2/10 = 4/10"),
        P((2, 3), (1, 6), stars=1, total=False, a="4/6 + 1/6 = 5/6"),
        P((3, 8), (1, 4), stars=2, bars=False, a="3/8 + 2/8 = 5/8"),
        dict(stars=2, prompt="Find 1/6 + 1/2.", work='<p class="big">1/6 + 1/2 =</p>', calc=True, a="1/6 + 3/6 = 4/6"),
        dict(stars=2, prompt="A jug has 1/4 liter of juice. Ali pours in 5/8 liter. Find how much juice is in the jug.",
             work=vis(eqa((1, 4), (5, 8))), a="2/8 + 5/8 = 7/8 liter"),
        dict(stars=3, prompt="Find the missing numerator.", svg=E((1, 3), "+", (None, 12), "=", (11, 12), fs=48),
             a="7 (1/3 = 4/12; 4/12 + 7/12 = 11/12)"),
        dict(stars=3, prompt="Mo says 2/5 + 1/10 = 1/2. Is Mo right? Explain.", svg=addbars((2, 5), (1, 10), lab_total=None),
             work=choices(["Yes", "No"]), a="Yes. 4/10 + 1/10 = 5/10, and 5/10 = 1/2."),
    ],
    exit=[
        P((1, 4), (1, 8), bars=False, a="2/8 + 1/8 = 3/8"),
        P((2, 3), (2, 9), bars=False, a="6/9 + 2/9 = 8/9"),
    ],
)

markall(L)
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 10 · Add fractions within 1"
L["guide_url"] = "https://drive.google.com/file/d/1-yDFGm_3Fb9Lqlh9NuI2LtSd-Zgt5avk/view"
L["guide"] = guide(
    one="Make the denominators the same, then add the numerators and keep the denominator: “Fractions must have the same denominator before I add them.”",
    dnm="one denominator is a multiple of the other, so change only that fraction (× the same number top and bottom). Never add the denominators. Totals stay within 1 today.",
    model="Fraction bars of the same length, one under the other: cut the bigger parts so all parts match, then count the parts.",
    avoid="Totals greater than 1 and mixed numbers (next lesson). Finding a bigger denominator when one is already a multiple.",
    strands=["multiply facts", "prime numbers", "compare fractions", "multiply 4 digits by 1 digit"],
    checks=["Equivalent fractions: 1/3 = 2/6.", "Add the same denominator: 2/6 + 1/6.", "Times table facts: 5 × 4 = 20."],
    gate="if 1/3 = 2/6 is not secure, fold a paper strip in thirds, then fold each third in half and count the sixths.",
    vocab=[("denominator", "the bottom number: the equal parts in 1 whole"), ("numerator", "the top number: how many parts"),
           ("equivalent fractions", "same value: 1/3 = 2/6")],
    words=["“Are the denominators the same?”", "“6 is a multiple of 3, so we make both sixths.”", "“Do the same to the top and the bottom.”",
           "“Now the parts match. Add the numerators. Keep the denominator.”"],
    routine="Look at the denominators, change one fraction, add the numerators, check on the bars. Choral, partner, alone.",
    route=["1/3 + 1/6 on bars: cut each third in 2.", "3/4 + 1/12 on bars: cut each quarter in 3.", "7/20 + 2/5 with × arrows only."],
    ido_watch=["<b>Adding the denominators</b> (1/3 + 1/6 = 2/9): “Do the parts change size when we add? No.”",
               "<b>Changing only the top</b> (1/3 = 2/3): “× 2 top and bottom.”"],
    talk="Partner A changes one fraction, partner B adds; then swap. Stem: “I change ___ to ___. Then ___ + ___ = ___.”",
    wedo_watch=["<b>Changing both fractions</b> when only one needs it: “Is one denominator already the one we want?”",
                "<b>Agreeing with Tiny</b> (2/6): count the parts on the bars."],
    stuck="Forced choice: “Do we make both thirds or both sixths?” Then ask why.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and a multiplication chart on the tables.",
    skip="Protect: change one fraction, add the numerators. Leave the missing numerator and Mo's problem for later.",
    exits=["1/4 + 1/8 = 2/8 + 1/8 = 3/8. Shows: changes the quarter to eighths.", "2/3 + 2/9 = 6/9 + 2/9 = 8/9. Shows: × 3 top and bottom."],
    show="Show 1/5 + 3/10 = 4/15. “What went wrong?” (1/5 = 2/10, so 2/10 + 3/10 = 5/10.)",
    stems="“I change ___ to ___.” · “___ + ___ = ___. The denominator stays ___.”",
    support="Fraction strips or a fraction wall, colored pencils (blue for the first fraction, orange for the second), multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "prime numbers", "compare fractions", "multiply 4 digits by 1 digit"],
                             "Give a multiplication chart for box 1 and grid paper for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will make the denominators the same and add fractions.",
    point="We can only add parts of the same size. 1/3 is the same as 2/6 because each third cuts into 2 sixths. So 1/3 + 1/6 = 2/6 + 1/6 = 3/6.",
    ell="Pre-teach denominator, numerator, equivalent fractions with the bars. Point to the bottom number: “denominator”. Frame: “I change ___ to ___.”",
    student="“1/3 = 2/6. 2/6 + 1/6 = 3/6.” Choral, partner, alone.",
    tier2="Real fraction strips: lay the 1/3 strip on the sixths and count 2 sixths.",
    watch="Students who add the denominators (2/9). Response: “Look at the bars. Did the parts get smaller? Keep the denominator.”")

finish(L, {
    "prereq": [
        n_gen("We write 1/3 with denominator 6.", "3 × 2 = 6, so × 2 top and bottom: 1/3 = 2/6. Each third is 2 sixths.",
              ["3 × 2 = 6.", "× 2 on top too: 1 × 2 = 2.", "Write 2/6."], "Frame: “1/3 = ___/6.”",
              "Fold a strip in thirds, then each third in half.", "Writing 1/6 (top not changed). Response: “Same number top and bottom.”",
              [tools_fl([3, 6])], you=False),
        n_gen("We add sixths.", "Same denominator: add the numerators. 2 + 1 = 3, so 3/6.", ["Both are sixths.", "2 + 1 = 3.", "Write 3/6."],
              "Frame: “2 sixths + 1 sixth = ___ sixths.”", "Shade 2, then 1 part on a bar of 6.",
              "Writing 3/12. Response: “Sixths + sixths = sixths.”", [tools_fb(6, 3)], you=False,
              stuck="Gate: if students add the denominators here, practice with bars first."),
        n_gen("We divide 20 by 5.", "20 ÷ 5 = 4 because 5 × 4 = 20. This fact helps us change fifths to twentieths.", ["Count in 5s to 20.", "Count the jumps: 4.", "Write 4."],
              "Frame: “5 times ___ is 20.”", "Use the multiplication chart: column 5, down to 20.", "Writing 15 (20 − 5). Response: “Divide, not subtract.”",
              [MC(5)], you=False),
    ],
    "ido": [
        n_add((1, 3), (1, 6), you=False, say="“Cut each third into 2. Now all the parts are sixths.”", student="“1/3 = 2/6. 2/6 + 1/6 = 3/6.”"),
        n_add((3, 4), (1, 12), you=False, say="“12 is a multiple of 4. Cut each quarter into 3.”", student="“3/4 = 9/12. 9/12 + 1/12 = 10/12.”"),
        n_add((7, 20), (2, 5), you=False, say="“5 × 4 = 20, so × 4 top and bottom.”", student="“2/5 = 8/20. 7/20 + 8/20 = 15/20.”",
              tier2="Use the multiplication chart: column 5, down to 20. That is × 4.", tools=[MC(5, 4), tools_fb(20, 15)]),
    ],
    "wedo": [
        n_add((1, 4), (3, 8), you=False),
        n_add((2, 5), (3, 10), you=False),
        n_add((1, 3), (1, 9), you=False, tier2="Use the arrows: 3 × 3 = 9, so 1 × 3 = 3."),
        n_gen("We check what Tiny says.", "Tiny added the denominators. Make both quarters: 1/2 = 2/4, so 2/4 + 1/4 = 3/4, not 2/6.",
              ["Look at the bars.", "1/2 = 2/4.", "2/4 + 1/4 = 3/4.", "Circle No."], "Frame: “I do not agree because ___.”",
              "Count the shaded parts on a bar of 4: 3.", "Agreeing because 1 + 1 = 2 and 2 + 4 = 6. Response: “Is 2/6 more or less than 1/2? The total must be more.”",
              [tools_fb(4, 3), tools_fl([2, 4])], you=False, say="“2/6 is less than 1/2. Can the total be less than one part?”"),
    ],
    "youdo": [
        n_add((1, 2), (1, 4)),
        n_add((1, 5), (2, 10)),
        n_add((2, 3), (1, 6)),
        n_add((3, 8), (1, 4), tell="“Which fraction changes? Only the quarters.”"),
        n_add((1, 6), (1, 2), tell="“The second fraction changes. Write your working on the grid.”"),
        n_add((1, 4), (5, 8), intro="We find how much juice is in the jug.", tell="“Add the two amounts. Write liters.”",
              ell="Frame: “The jug has ___ liter.” Point to “pours in”: add."),
        n_gen("We find the missing numerator.", "1/3 = 4/12. 4/12 + ___/12 = 11/12, so the missing numerator is 7 (4 + 7 = 11).",
              ["Change 1/3 to twelfths: 4/12.", "4 + ___ = 11.", "Write 7."], "Frame: “4 + ___ = 11.”",
              "Bar of 12: shade 4, then count on to 11.", "Writing 10 (11 − 1). Response: “Change 1/3 first.”",
              [tools_fb(12, 11), tools_fl([3, 12])], tell="“Change 1/3 to twelfths first.”", reveals="Uses equivalence to find a missing part."),
        n_gen("We check what Mo says.", "2/5 = 4/10, so 4/10 + 1/10 = 5/10. 5/10 = 1/2, so Mo is right.",
              ["Change 2/5 to 4/10.", "4/10 + 1/10 = 5/10.", "5/10 is half of the bar.", "Circle Yes."], "Frame: “Mo is right because ___.”",
              "Fold the bar of 10 in half: 5 parts.", "Saying No because 1/2 is not tenths. Response: “Is 5/10 half of the bar?”",
              [tools_fb(10, 5), tools_fl([2, 5, 10])], tell="“Find the total. Then compare it with 1/2.”", reveals="Links the total to an equivalent fraction."),
    ],
    "exit": [
        n_add((1, 4), (1, 8), you=False, reveals="Changes the quarter to eighths."),
        n_add((2, 3), (2, 9), you=False, reveals="× 3 top and bottom, then adds."),
    ],
})
