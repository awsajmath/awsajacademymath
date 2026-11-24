"""G5 · Add and subtract simple fractions. WRM Y6 Autumn Block 3 (Fractions A) Step 5.
Sources: the step's Guide D teaching guide, teaching slides (same denominator flashback 7/9 − 4/9; 1/5 + 3/10 on a bar;
7/12 − 1/4 and 7/12 + 1/4 on bar models; 3/8 + ?/24 = 13/24; 1/2 − 3/16 − 1/4; Tiny's 3/5 + 1/15 = 4/20) and worksheet
(add, subtract, difference, part-whole, juice). One denominator is a multiple of the other; no mixed numbers yet.
Pictures are our own: fraction bars of the same length; for subtraction the parts taken away are crossed out."""
from defs._yb17 import (WORK, BOX, SBOX, choices, finish, warm_guide, guide, learn_guide, xeq, fbars, R, col, C1, C2, C3,
                        scale, n_gen, tools_fb, tools_fl, stack, MC, markall, vis, pas, n_as, subbars, addbars, eqs2, coord, W)

E = lambda *it, fs=40: xeq(list(it), fs=fs)
FL = lambda dens, marks=None: tools_fl(dens, 1, marks)

L = dict(
    id="G5_Add_and_subtract_simple_fractions", warm_h=30, check_h=48,
    tools=["fractionbar", "fractionlines", "barmodel", "multchart"],
    grade="Grade 5",
    title="Add and subtract simple fractions",
    ican="I can add and subtract fractions by making the denominators the same.",
    ccss="5.NF.A.1",
    wrm="WRM Year 6 · Autumn Block 3 · Step 5",
    student_intro="In this lesson we will add and subtract fractions with different denominators.",
    warm4=[
        dict(q='<p class="big">9 × 8 =</p>', a="72", slide="9 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q='<p class="big">(5 + 3) × 2 =</p>', a="16", slide="(5 + 3) × 2 = ___", strand="Expressions", when="last month", calc=True),
        dict(q=f'Write the coordinates of C.<div class="vis">{coord(2, 4, "C")}</div>', a="(2, 4)", slide="Write the coordinates of point C.",
             strand="Coordinates", when="last week"),
        dict(q='<p class="big">7.5 − 2.36 =</p>', a="5.14", slide="7.5 − 2.36 = ___", strand="Decimals", when="last term", calc=True),
    ],
    prereq=[
        dict(q='<p class="big">7/9 − 4/9 =</p>', a="3/9", slide="7/9 − 4/9 = ___", calc=True),
        dict(q=f'Complete.<div class="vis">{scale(1, 4, 3, n2=None)}</div>', a="3/12", slide="1/4 = ___/12"),
        dict(q=f'Is 12 a multiple of 4?{choices(["Yes", "No"])}', a="Yes (4 × 3 = 12)", slide="Is 12 a multiple of 4?"),
    ],
    intro=dict(
        vocab=[("denominator", "the bottom number: the equal parts in 1 whole"), ("equivalent fractions", "fractions with the same value: 1/4 = 3/12"),
               ("simplify", "divide the numerator and the denominator by the same number")],
        svg=stack(subbars((7, 12), (1, 4), unit=260), E((7, 12), "−", (3, 12), "=", (4, 12), "=", (1, 3), fs=32)),
        rule="Make the denominators the same. Add or subtract the numerators. The denominator stays the same. Simplify if you can.",
        stem="I change ___ to ___. ___ − ___ = ___. In its simplest form it is ___.",
    ),
    ido=[
        pas((1, 5), (3, 10), a="2/10 + 3/10 = 5/10 = 1/2"),
        pas((7, 12), (1, 4), "−", a="7/12 − 3/12 = 4/12 = 1/3"),
        pas((7, 12), (1, 4), a="7/12 + 3/12 = 10/12 = 5/6"),
    ],
    wedo=[
        pas((1, 3), (1, 6), a="2/6 + 1/6 = 3/6 = 1/2"),
        pas((5, 8), (1, 4), "−", a="5/8 − 2/8 = 3/8"),
        dict(prompt="Find the missing numerator.", svg=E((3, 8), "+", (None, 24), "=", (13, 24), fs=46), a="4 (3/8 = 9/24; 9/24 + 4/24 = 13/24)"),
        dict(prompt="Tiny says 3/5 + 1/15 = 4/20. Is Tiny right?", svg=col(E((3, 5), "+", (1, 15), "=", (None, 15), fs=38), E("=", (None, None), fs=38), gap=4),
             work=choices(["Yes", "No"]), a="No. 9/15 + 1/15 = 10/15 = 2/3."),
    ],
    youdo=[
        pas((1, 2), (1, 4), stars=1, split=True, simp_line=False, a="2/4 + 1/4 = 3/4"),
        pas((3, 4), (1, 8), "−", stars=1, a="6/8 − 1/8 = 5/8"),
        pas((1, 3), (2, 9), stars=1, a="3/9 + 2/9 = 5/9"),
        pas((5, 6), (1, 3), "−", stars=2, bars=False, a="5/6 − 2/6 = 3/6 = 1/2"),
        dict(stars=2, prompt="Find 7/10 − 1/5.", work='<p class="big">7/10 − 1/5 =</p>', calc=True, a="7/10 − 2/10 = 5/10 = 1/2"),
        pas((3, 4), (3, 8), "−", stars=2, bars=False, prompt="A jug has 3/4 liter of juice. Mo drinks 3/8 liter. Find how much is left.",
            a="6/8 − 3/8 = 3/8 liter"),
        dict(stars=3, prompt="Find 1/2 − 3/16 − 1/4.", **WORK, svg=col(E((None, 16), "−", (3, 16), "−", (None, 16), fs=40), E("=", (None, 16), fs=40), gap=4),
             a="8/16 − 3/16 − 4/16 = 1/16"),
        dict(stars=3, prompt="The whole is 9/10. One part is 2/5. Find the other part.", **WORK,
             svg=stack(fbars([R(10, 9, fill=C1, lab=(9, 10)), R(5, 2, fill=C2, lab=(2, 5))], unit=230, h=44, fs=30), col(E((9, 10), "−", (None, 10), "=", (None, 10), fs=36), E("=", (None, None), fs=36), gap=4)),
             a="9/10 − 4/10 = 5/10 = 1/2"),
    ],
    exit=[
        pas((1, 3), (7, 12), bars=False, a="4/12 + 7/12 = 11/12"),
        pas((3, 4), (5, 8), "−", bars=False, a="6/8 − 5/8 = 1/8"),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 3 · Step 5 · Add and subtract simple fractions"
L["guide_url"] = "https://drive.google.com/file/d/1TW3ReX-XC9QH63iNiHyIB-7Mcls8oK6E/view"
L["guide"] = guide(
    one="Fractions must have the same denominator before we add or subtract: change one fraction, add or subtract the numerators, keep the denominator, then simplify.",
    dnm="the denominator names the size of the parts: it does not get added or subtracted (1/2 + 1/4 is not 2/6). Simplify the answer when you can.",
    model="Two bars of the same length: cut the bigger parts to match (1/4 = 3/12), then combine; for subtraction cross out the parts taken away.",
    avoid="Adding or subtracting the denominators. Leaving 4/12 unsimplified. Mixed numbers (later steps).",
    strands=["multiply facts", "expressions", "coordinates", "subtract decimals"],
    checks=["Same denominator: 7/9 − 4/9 = 3/9.", "Equivalent fractions: 1/4 = 3/12.", "Is 12 a multiple of 4?"],
    gate="if students cannot do 7/9 − 4/9 keeping the denominator, stay here: 2/5 + 1/5 on a bar of 5 and 5/6 − 2/6 on a bar of 6 (TA pre-teach).",
    vocab=[("denominator", "the bottom number: the equal parts in 1 whole"), ("equivalent fractions", "same value: 1/4 = 3/12"),
           ("simplify", "divide the numerator and the denominator by the same number")],
    words=["“Do the fractions have the same denominator?”", "“Is one denominator a multiple of the other?”",
           "“Now the denominators match. Add or subtract the numerators.”", "“Can you simplify your answer? How do you know?”"],
    routine="Same denominator? Change one fraction, add or subtract the numerators, keep the denominator, simplify. Choral, partner, alone.",
    route=["1/5 + 3/10 on bars: 2/10 + 3/10 = 5/10 = 1/2.", "7/12 − 1/4: 1/4 = 3/12, cross out 3: 4/12 = 1/3.", "7/12 + 1/4 = 10/12 = 5/6."],
    ido_watch=["<b>Adding tops and bottoms</b> (1/2 + 1/4 = 2/6): “Do the parts change size? No.”", "<b>Not simplifying</b> (4/12): “Any common factor?”"],
    talk="Partner A changes one fraction, partner B adds or subtracts; together simplify. Stem: “I change ___ to ___.”",
    wedo_watch=["<b>Changing only the numerator</b>: “× top and bottom.”", "<b>Agreeing with Tiny</b> (4/20): “15 is a multiple of 5. Change 3/5.”"],
    stuck="Forced choice: “Same denominator, or do we change one?” Then ask why.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and a multiplication chart on the tables.",
    skip="Protect: the bar model, change one fraction, add or subtract, simplify. Leave the three fractions and the part-whole problem for later.",
    exits=["1/3 + 7/12 = 4/12 + 7/12 = 11/12. Shows: changes one fraction and adds.", "3/4 − 5/8 = 6/8 − 5/8 = 1/8. Shows: changes one fraction and subtracts."],
    show="Show Tiny's 3/5 + 1/15 = 4/20. “Explain the mistake. Find the right answer.” (9/15 + 1/15 = 10/15 = 2/3.)",
    stems="“I change ___ to ___.” · “___ + ___ = ___.” · “In its simplest form it is ___.”",
    support="Fraction strips, the Fraction bar tool, multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "expressions", "coordinates", "subtract decimals"],
                             "Give a multiplication chart for box 1. For box 4: “Line up the decimal points. 7.5 = 7.50.”")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will add and subtract fractions with different denominators.",
    point="Quarters are bigger than twelfths. Cut each quarter into 3: 1/4 = 3/12. Now the parts match: 7/12 − 3/12 = 4/12 = 1/3.",
    ell="Pre-teach denominator, equivalent fractions, simplify. Point to the crossed-out parts: “take away”. Frame: “I change ___ to ___.”",
    student="“1/4 = 3/12. 7/12 − 3/12 = 4/12. 4/12 = 1/3.” Choral, partner, alone.",
    tier2="Real fraction strips: lay the 1/4 strip on the twelfths and count 3.",
    watch="Students who subtract the denominators (6/8). Response: “Do the parts change size? Keep 12.”")

finish(L, {
    "prereq": [
        n_gen("We subtract ninths.", "Same denominator: 7 − 4 = 3, so 3/9 (= 1/3).", ["Both are ninths.", "7 − 4 = 3.", "Write 3/9."],
              "Frame: “7 ninths − 4 ninths = ___ ninths.”", "Bar of 9: shade 7, cross out 4.", "Writing 3/0. Response: “Ninths − ninths = ninths.”",
              [tools_fb(9, 7)], you=False, stuck="Gate: if this is not secure, practice on bars first."),
        n_gen("We write 1/4 with denominator 12.", "4 × 3 = 12, so × 3 top and bottom: 1/4 = 3/12.", ["4 × 3 = 12.", "1 × 3 = 3.", "Write 3/12."],
              "Frame: “1/4 = ___/12.”", "Fraction lines in quarters and twelfths.", "Writing 1/12. Response: “Same number, top and bottom.”", [FL([4, 12], ["1/4"])], you=False),
        n_gen("We check if 12 is a multiple of 4.", "4 × 3 = 12, so 12 is in the 4 times table: yes. So 12 can be the common denominator.",
              ["Count in 4s: 4, 8, 12.", "12 is there.", "Circle Yes."], "Frame: “12 is a multiple of 4 because 4 × ___ = 12.”",
              "Multiplication chart: column 4.", "Circling No. Response: “Count in 4s.”", [MC(4)], you=False),
    ],
    "ido": [
        n_as((1, 5), (3, 10), you=False, say="“Cut each fifth into 2. Now both are tenths.”", student="“2/10 + 3/10 = 5/10 = 1/2.”"),
        n_as((7, 12), (1, 4), "−", you=False, say="“1/4 is 3 twelfths. Cross out 3.”", student="“7/12 − 3/12 = 4/12 = 1/3.”"),
        n_as((7, 12), (1, 4), you=False, say="“Same change. Now add.”", student="“7/12 + 3/12 = 10/12 = 5/6.”"),
    ],
    "wedo": [
        n_as((1, 3), (1, 6), you=False),
        n_as((5, 8), (1, 4), "−", you=False),
        n_gen("We find the missing numerator.", "3/8 = 9/24. 9/24 + ___/24 = 13/24, so the missing numerator is 4.",
              ["Change 3/8 to 9/24.", "9 + ___ = 13.", "Write 4."], "Frame: “9 + ___ = 13.”", "Bar of 24: shade 9, count on to 13.",
              "Writing 10 (13 − 3). Response: “Change 3/8 first.”", [FL([8, 24], ["3/8"]), MC(8, 3)], you=False),
        n_gen("We check what Tiny says.", "Tiny added the tops and the bottoms. 3/5 = 9/15. 9/15 + 1/15 = 10/15 = 2/3.",
              ["Change 3/5 to 9/15.", "9/15 + 1/15 = 10/15.", "Simplify: ÷ 5: 2/3.", "Circle No."], "Frame: “Tiny is not right because ___.”",
              "Fraction lines in fifths and fifteenths.", "Agreeing because 3 + 1 = 4. Response: “Did the parts change size?”", [FL([5, 15], ["3/5"])], you=False),
    ],
    "youdo": [
        n_as((1, 2), (1, 4), tell="“Change 1/2 to quarters.”"),
        n_as((3, 4), (1, 8), "−"),
        n_as((1, 3), (2, 9)),
        n_as((5, 6), (1, 3), "−"),
        n_as((7, 10), (1, 5), "−", tell="“Change 1/5 to tenths. Simplify. Use the grid.”"),
        n_as((3, 4), (3, 8), "−", intro="We find how much juice is left.", tell="“Left means subtract. Write liter.”",
             ell="Frame: “There is ___ liter left.” Point to “drinks”: take away."),
        n_gen("We subtract three fractions.", "Make all the denominators 16: 8/16 − 3/16 − 4/16 = 1/16.",
              ["Change 1/2 to 8/16.", "Change 1/4 to 4/16.", "8 − 3 − 4 = 1.", "Write 1/16."], "Frame: “All the denominators are ___.”",
              "Bar of 16: shade 8, cross out 3, then 4.", "Changing only one fraction. Response: “Are all three in sixteenths?”",
              [tools_fb(16, 8), FL([2, 4, 16], ["1/2"])], tell="“Change every fraction to sixteenths first.”", reveals="Subtracts with three fractions."),
        n_gen("We find the other part.", "Whole − part = other part. 2/5 = 4/10. 9/10 − 4/10 = 5/10 = 1/2.",
              ["Change 2/5 to 4/10.", "9/10 − 4/10 = 5/10.", "Simplify: 1/2."], "Frame: “The other part is ___.”",
              "Bar of 10: shade 9, cross out 4.", "Adding the part to the whole. Response: “Whole minus part gives the other part.”",
              [{"k": "barmodel", "mode": "partwhole", "whole": "9/10", "parts": ["2/5", "?"]}, tools_fb(10, 9)], tell="“Whole minus part.”",
              reveals="Uses subtraction to find a missing part."),
    ],
    "exit": [
        n_as((1, 3), (7, 12), you=False, reveals="Changes one fraction and adds."),
        n_as((3, 4), (5, 8), "−", you=False, reveals="Changes one fraction and subtracts."),
    ],
})
