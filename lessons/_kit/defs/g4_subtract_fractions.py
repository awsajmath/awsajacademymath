"""G4 · Subtract fractions. WRM Y5 Autumn Block 4 (Fractions A) Step 14.
Sources: the step's Guide D teaching guide, teaching slides (3/4 − 3/8 on a bar, 9/15 − 1/5, difference on a number
line) and worksheet (bars, match equivalent calculations, Jack and Aisha walk, missing fractions, perimeter).
One denominator is a multiple of the other. Pictures are our own (defs/_yb32.py): the first fraction shaded in the
common denominator, the parts we take away crossed out. CCSS test formats: true or false, circle all that apply,
explain, a 2-step word problem with a working grid."""
from lessons import BOX, choices
from defs._yb17 import (finish, warm_guide, guide, learn_guide, xeq, col, markall, vis, tools_fb, tools_fl, MC, scale, wcompare)
from defs._yb32 import subbars, twobars, eqs, psub, n_sub

E = lambda *it, fs=40: xeq(list(it), fs=fs)
TF = choices(["True", "False"])

L = dict(
    id="G4_Subtract_fractions", warm_h=30, check_h=48,
    tools=["fractionbar", "fractionlines", "fractionstrips", "multchart"],
    grade="Grade 4",
    title="Subtract fractions",
    ican="I can make the denominators the same and subtract fractions.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 14",
    student_intro="In this lesson we will make the denominators the same and subtract fractions.",
    warm4=[
        dict(q='<p class="big">9 × 6 =</p>', a="54", slide="9 × 6 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Complete.<div class="vis">{E((1, 4), "+", (1, 8), "=", (None, 8))}</div>', a="3/8", slide="1/4 + 1/8 = ___ eighths",
             strand="Add fractions", when="last week"),
        dict(q=f'Write &lt;, &gt; or =.<div class="vis">{wcompare((3, 5), (4, 5))}</div>', a="3/5 < 4/5",
             slide="Write <, > or =: 3/5 ___ 4/5", strand="Compare fractions", when="last month"),
        dict(q='<p class="big">5,060 − 2,345 =</p>', a="2,715", slide="5,060 − 2,345 = ___", strand="Subtract", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{E((7, 10), "−", (3, 10), "=", (None, 10))}</div>', a="4/10", slide="7/10 − 3/10 = ___"),
        dict(q=f'Complete.<div class="vis">{scale(3, 4, 2, n2=None)}</div>', a="6/8", slide="3/4 = ___ eighths"),
        dict(q='<p class="big">15 ÷ 5 =</p>', a="3", slide="15 ÷ 5 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("denominator", "the bottom number: the equal parts in 1 whole"), ("numerator", "the top number: how many parts"),
               ("difference", "how much more one amount is than the other")],
        svg=col(subbars((3, 4), (3, 8), split=False), E((3, 4), "−", (3, 8), "=", (6, 8), "−", (3, 8), "=", (3, 8), fs=30), gap=16),
        rule="Make the denominators the same. Then subtract the numerators. The denominator stays the same.",
        stem="I change ___ to ___. Then ___ − ___ = ___.",
    ),
    ido=[
        psub((3, 4), (3, 8), split=False, a="3/4 = 6/8; 6/8 − 3/8 = 3/8",
             notes="Shade 3 quarters. Cut each quarter into 2: 6 eighths. Cross out 3 eighths. 3 eighths are left."),
        psub((9, 15), (1, 5), a="1/5 = 3/15; 9/15 − 3/15 = 6/15",
             notes="15 is a multiple of 5: change 1/5 to 3/15 (× 3 top and bottom). 9 − 3 = 6. Keep 15."),
        dict(prompt="Find the difference between 7/10 and 1/5.", svg=col(twobars((7, 10), (1, 5)), eqs((7, 10), (1, 5)), gap=18),
             a="1/5 = 2/10; 7/10 − 2/10 = 5/10",
             notes="Line up the bars. 1/5 is the same length as 2/10. The difference is the part of 7/10 that sticks out: 5/10."),
    ],
    wedo=[
        psub((5, 6), (1, 3), a="1/3 = 2/6; 5/6 − 2/6 = 3/6"),
        psub((7, 8), (1, 4), a="1/4 = 2/8; 7/8 − 2/8 = 5/8"),
        psub((11, 12), (2, 3), bars=False, a="2/3 = 8/12; 11/12 − 8/12 = 3/12"),
        dict(prompt="Tiny says 5/6 − 1/2 = 4/4. Is Tiny right?", svg=twobars((5, 6), (1, 2)),
             work=choices(["Yes", "No"]), a="No. 1/2 = 3/6, so 5/6 − 3/6 = 2/6."),
    ],
    youdo=[
        psub((5, 6), (1, 2), stars=1, a="1/2 = 3/6; 5/6 − 3/6 = 2/6"),
        psub((7, 8), (3, 4), stars=1, a="3/4 = 6/8; 7/8 − 6/8 = 1/8"),
        psub((9, 10), (2, 5), stars=1, bars=False, a="2/5 = 4/10; 9/10 − 4/10 = 5/10"),
        psub((4, 5), (3, 20), stars=2, bars=False, a="4/5 = 16/20; 16/20 − 3/20 = 13/20"),
        dict(stars=2, prompt="True or false?", work=vis(E((5, 7), "−", (4, 21), "=", (1, 14), fs=44)) + TF,
             a="False. 5/7 = 15/21; 15/21 − 4/21 = 11/21"),
        dict(stars=2, prompt="Circle all that equal 3/8.", work=choices(["3/4 − 3/8", "1/2 − 1/8", "7/8 − 1/2", "5/8 − 1/4"]),
             a="3/4 − 3/8, 7/8 − 1/2 and 5/8 − 1/4 (all = 3/8); 1/2 − 1/8 = 3/8 too", ),
        dict(stars=3, work=True, multistep=True, prompt="Jack walks 7/9 km to school. Aisha walks 2/3 km. How much further does Jack walk?",
             a="2/3 = 6/9; 7/9 − 6/9 = 1/9 km"),
        dict(stars=3, prompt="Find the missing fraction.", svg=E((3, 4), "−", (None, None), "=", (5, 12), fs=48),
             a="4/12 (3/4 = 9/12; 9/12 − 4/12 = 5/12)"),
    ],
    exit=[
        psub((4, 6), (1, 3), bars=False, a="1/3 = 2/6; 4/6 − 2/6 = 2/6"),
        dict(prompt="Explain why 3/5 − 1/10 is not 2/5.", work='<div class="wline"></div><div class="wline"></div>',
             a="The parts are different sizes. 3/5 = 6/10, so 6/10 − 1/10 = 5/10."),
    ],
)
# circle-all: fix the answer (every card equals 3/8)
L["youdo"][5]["work"] = choices(["3/4 − 3/8", "1/2 − 1/4", "7/8 − 1/2", "5/8 − 1/4"])
L["youdo"][5]["a"] = "3/4 − 3/8, 7/8 − 1/2 and 5/8 − 1/4 (1/2 − 1/4 = 1/4)"

markall(L)
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 14 · Subtract fractions"
L["guide_url"] = "https://drive.google.com/file/d/1UmecNblsrjeHShyuCyUFtXIWS5zdiuw4/view"
L["guide"] = guide(
    one="Make the denominators the same, then subtract the numerators and keep the denominator: “I can only subtract parts of the same size.”",
    dnm="one denominator is a multiple of the other, so change only that fraction (× the same number top and bottom). Never subtract the denominators.",
    model="One fraction bar: shade the first fraction in the common denominator, cross out the second, count what is left. Two bars lined up show the difference.",
    avoid="Mixed numbers and crossing a whole (next steps). Multiplying the two denominators when one is already a multiple.",
    strands=["multiply facts", "add fractions", "compare fractions", "column subtraction"],
    checks=["Same denominator: 7/10 − 3/10.", "Equivalent fractions: 3/4 = 6/8.", "Division facts: 15 ÷ 5."],
    gate="if 7/10 − 3/10 is not secure, shade 7 tenths on a bar and cross out 3 before any converting.",
    vocab=[("denominator", "the equal parts in 1 whole"), ("numerator", "how many parts"), ("difference", "how much more one amount is")],
    words=["“Are the denominators the same?”", "“8 is a multiple of 4, so we make both eighths.”",
           "“Do the same to the top and the bottom.”", "“Now the parts match. Subtract the numerators. Keep the denominator.”"],
    routine="Look at the denominators, change one fraction, shade it, cross out, count what is left. Choral, partner, alone.",
    route=["3/4 − 3/8 on a bar: cut each quarter in 2, cross out 3 eighths.", "9/15 − 1/5: × 3 top and bottom.",
           "Difference of 7/10 and 1/5: line up the bars."],
    ido_watch=["<b>Subtracting the denominators</b> (3/4 − 3/8 = 0/4): “Do the parts change size? No.”",
               "<b>Changing only the top</b> (1/5 = 3/5): “× 3 top and bottom.”"],
    talk="Partner A changes one fraction, partner B subtracts; then swap. Stem: “I change ___ to ___. Then ___ − ___ = ___.”",
    wedo_watch=["<b>Changing the wrong fraction</b>: “Which denominator is the multiple? Keep that one.”",
                "<b>Agreeing with Tiny</b> (4/4 is 1 whole): “Can the answer be more than 5/6?”"],
    stuck="Forced choice: “Do we make both halves or both sixths?” Then ask why.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and a multiplication chart on the tables.",
    skip="Protect: change one fraction, subtract the numerators. Leave the missing fraction for later.",
    exits=["4/6 − 1/3 = 4/6 − 2/6 = 2/6. Shows: changes the third to sixths.", "Explains that the parts must be the same size first."],
    show="Show 4/5 − 1/10 = 3/5. “What went wrong?” (1/10 is not a fifth. 8/10 − 1/10 = 7/10.)",
    stems="“I change ___ to ___.” · “___ − ___ = ___. The denominator stays ___.”",
    support="Fraction strips or a fraction wall, colored pencils, multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "add fractions", "compare fractions", "column subtraction"],
                             "Give a multiplication chart for box 1 and grid paper for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will make the denominators the same and subtract fractions.",
    point="We can only take away parts of the same size. 3/4 is the same as 6/8 because each quarter cuts into 2 eighths. So 3/4 − 3/8 = 6/8 − 3/8 = 3/8.",
    ell="Pre-teach denominator, numerator, difference with the bars. Gesture: cross out with a finger for “subtract”. Frame: “I change ___ to ___.”",
    student="“3/4 = 6/8. 6/8 − 3/8 = 3/8.” Choral, partner, alone.",
    tier2="Real fraction strips: lay the 3/4 strip on the eighths and count 6 eighths, then take 3 away.",
    watch="Students who subtract the denominators. Response: “Look at the bar. Did the parts change size? Keep the denominator.”")

N = lambda intro, point, steps, ell, tier2, watch, tools, tell=None, **kw: dict(
    intro=intro, point=point, steps=steps, ell=ell, tier2=tier2, watch=watch, tools=tools, **({"tell": tell} if tell else {}), **kw)

finish(L, {
    "prereq": [
        N("In this problem we subtract tenths.", "Same denominator: the parts are the same size, so subtract the numerators: 7 − 3 = 4 tenths.",
          ["Both are tenths.", "7 − 3 = 4.", "Write 4/10."], "Frame: “7 tenths − 3 tenths = ___ tenths.”",
          "Shade 7 parts of a bar of 10. Cross out 3.", "Writing 4/0. Response: “Tenths minus tenths is still tenths.”", [tools_fb(10, 4)],
          stuck="Gate: if this is not secure, practice with a bar first."),
        N("In this problem we write 3/4 with denominator 8.", "4 × 2 = 8, so × 2 top and bottom: 3/4 = 6/8. Each quarter is 2 eighths.",
          ["4 × 2 = 8.", "× 2 on top too: 3 × 2 = 6.", "Write 6/8."], "Frame: “3/4 = ___/8.”",
          "Fold a strip in quarters, then each quarter in half.", "Writing 3/8. Response: “Same number top and bottom.”", [tools_fl([4, 8])]),
        N("In this problem we divide 15 by 5.", "15 ÷ 5 = 3 because 5 × 3 = 15. This fact changes fifths into fifteenths.",
          ["Count in 5s to 15.", "Count the jumps: 3.", "Write 3."], "Frame: “5 times ___ is 15.”",
          "Multiplication chart: column 5, down to 15.", "Writing 10 (15 − 5). Response: “Divide, not subtract.”", [MC(5)]),
    ],
    "ido": [
        n_sub((3, 4), (3, 8), you=False, say="“Cut each quarter into 2. Now all the parts are eighths.”", student="“3/4 = 6/8. 6/8 − 3/8 = 3/8.”"),
        n_sub((9, 15), (1, 5), you=False, say="“5 × 3 = 15, so × 3 top and bottom.”", student="“1/5 = 3/15. 9/15 − 3/15 = 6/15.”"),
        n_sub((7, 10), (1, 5), you=False, intro="In this problem we find the difference between 7/10 and 1/5.",
              say="“The difference is the part that sticks out.”", student="“1/5 = 2/10. 7/10 − 2/10 = 5/10.”"),
    ],
    "wedo": [
        n_sub((5, 6), (1, 3), you=False),
        n_sub((7, 8), (1, 4), you=False),
        n_sub((11, 12), (2, 3), you=False, tier2="Use the arrows: 3 × 4 = 12, so 2 × 4 = 8."),
        N("In this problem we check what Tiny says.", "Tiny subtracted the tops and the bottoms. Make both sixths: 1/2 = 3/6, so 5/6 − 3/6 = 2/6.",
          ["Look at the bars.", "1/2 = 3/6.", "5/6 − 3/6 = 2/6.", "Circle No."], "Frame: “I do not agree because ___.”",
          "Count on a bar of 6: shade 5, cross out 3.", "Agreeing because 5 − 1 = 4 and 6 − 2 = 4. Response: “4/4 is 1 whole. Can it be more than 5/6?”",
          [tools_fb(6, 2), tools_fl([2, 6])]),
    ],
    "youdo": [
        n_sub((5, 6), (1, 2)),
        n_sub((7, 8), (3, 4)),
        n_sub((9, 10), (2, 5)),
        n_sub((4, 5), (3, 20), tier2="Multiplication chart: column 5, down to 20. That is × 4."),
        N("In this problem we decide true or false: 5/7 − 4/21 = 1/14.", "Subtracting tops and bottoms gives 1/14. Make both 21sts: 15/21 − 4/21 = 11/21. False.",
          ["1. 7 × 3 = 21, so 5/7 = 15/21.", "2. 15 − 4 = 11.", "3. 11/21 is not 1/14. Circle False."], "Frame: “It is false because ___.”",
          "Work it out first, then compare.", "Circling True. Response: “Did the parts change size?”", [tools_fl([7, 21])],
          tell="“Work it out first. Then decide.”"),
        N("In this problem we circle all the subtractions that equal 3/8.", "Change each to eighths: 6/8 − 3/8, 4/8 − 2/8, 7/8 − 4/8, 5/8 − 2/8. Three equal 3/8.",
          ["1. Change each card to eighths.", "2. Subtract each.", "3. Circle every card that makes 3/8."], "Frame: “___ equals 3/8.”",
          "Check each card on a bar of 8.", "Circling only one card. Response: “More than one can be right.”", [tools_fb(8, 3)],
          tell="“More than one card is right.”", reveals="Checks each subtraction with a common denominator."),
        N("In this problem we find how much further Jack walks.", "How much further means find the difference: 7/9 − 2/3. 2/3 = 6/9, so 1/9 km.",
          ["1. Further means subtract.", "2. 2/3 = 6/9.", "3. 7/9 − 6/9 = 1/9.", "4. Write 1/9 km."], "Pre-teach “further” with two paper strips.",
          "Draw 2 bars in ninths and compare.", "Adding (13/9). Response: “How much more, not how much in total.”", [tools_fl([3, 9])],
          tell="“Use the grid. Change 2/3 first. Write km.”", reveals="Chooses subtraction and converts in context."),
        N("In this problem we find the missing fraction.", "3/4 = 9/12. 9/12 − ___ = 5/12, so the missing fraction is 4/12 (9 − 4 = 5).",
          ["1. Change 3/4 to twelfths: 9/12.", "2. 9 − ___ = 5.", "3. Write 4/12."], "Frame: “9 − ___ = 5.”",
          "Bar of 12: shade 9, cross out until 5 are left.", "Writing 2/8 (subtracting tops and bottoms). Response: “Change 3/4 first.”",
          [tools_fb(12, 5), tools_fl([4, 12])], tell="“Change 3/4 to twelfths first.”", reveals="Uses equivalence to find a missing part."),
    ],
    "exit": [
        n_sub((4, 6), (1, 3), you=False, reveals="Changes the third to sixths."),
        N("In this problem we explain why 3/5 − 1/10 is not 2/5.", "Fifths and tenths are different sizes. 3/5 = 6/10, so 6/10 − 1/10 = 5/10.",
          ["Look at the denominators.", "3/5 = 6/10.", "6/10 − 1/10 = 5/10."], "Frame: “It is not 2/5 because ___.”",
          "Accept the frame and a bar drawing.", "Saying the tops subtract. Note it: reteach with bars.", [tools_fl([5, 10])],
          reveals="Explains why the denominators must match."),
    ],
})
