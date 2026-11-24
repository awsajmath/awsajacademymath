"""G4 · Add to a mixed number. WRM Y5 Autumn Block 4 (Fractions A) Step 12.
Sources: the step's Guide D teaching guide, teaching slides (partition 1 1/3 = 1 + 1/3; 2 3/5 + 5; 4 1/7 + 4/7;
2 1/3 + 5/9; 5 3/10 + 1/5; 1 1/3 + 5/6 crossing a whole) and worksheet (part-whole, bars, Tiny's error, missing numbers).
Adding two mixed numbers is the next step. Pictures are our own: whole bars and a part bar for each mixed number."""
from defs._yb17 import (BOX, SBOX, choices, finish, warm_guide, guide, learn_guide, xeq, fbars, R, col, C1, C2,
                        scale, n_gen, tools_fb, tools_fl, tools_mx, stack, MC, markall, vis, M, mixbars, mwork, pmix,
                        ans_mix, n_mix, rect_grid, seq, W, part_mixed)

E = lambda *it, fs=40: xeq(list(it), fs=fs)

L = dict(
    id="G4_Add_to_a_mixed_number", warm_h=30, check_h=48,
    tools=["mixedfrac", "fractionbar", "fractionlines", "multchart"],
    grade="Grade 4",
    title="Add to a mixed number",
    ican="I can add a whole number or a fraction to a mixed number.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 12",
    student_intro="In this lesson we will add a whole number or a fraction to a mixed number.",
    warm4=[
        dict(q='<p class="big">6 × 9 =</p>', a="54", slide="6 × 9 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Find the next term.<div class="vis">{seq([5, 9, 13, 17, None], "+ 4", fs=34, bw=86, gap=40)}</div>', a="21",
             slide="5, 9, 13, 17, ___ (add 4)", strand="Patterns", when="last month"),
        dict(q=f'Find the area. Count the squares.<div class="vis">{rect_grid(6, 4, cell=30)}</div><p class="frame">{BOX} square units</p>',
             a="24 square units", slide="Find the area of a 6 by 4 rectangle.", strand="Measurement", when="last term"),
        dict(q='<p class="big">4,005 − 1,238 =</p>', a="2,767", slide="4,005 − 1,238 = ___", strand="Subtract", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{E(M(2, 1, 3), "=", "box", "+", (1, 3), fs=40)}</div>', a="2", slide="2 1/3 = ___ + 1/3"),
        dict(q='<p class="big">1/5 + 3/5 =</p>', a="4/5", slide="1/5 + 3/5 = ___", calc=True),
        dict(q=f'Complete.<div class="vis">{scale(1, 5, 2, n2=None)}</div>', a="2/10", slide="1/5 = ___/10"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 2 3/5"), ("whole", "1 full shape, bar or amount"),
               ("denominator", "the bottom number: the equal parts in 1 whole")],
        svg=stack(mixbars(M(2, 3, 5), unit=150), E(M(2, 3, 5), "=", "2", "+", (3, 5), fs=34)),
        rule="Partition the mixed number: the whole and the fraction. Add the wholes. Add the fractions.",
        stem="I add the wholes: ___. I add the fractions: ___. The total is ___.",
    ),
    ido=[
        pmix(M(2, 3, 5), 5, a="2 + 5 = 7; 7 3/5"),
        pmix(M(4, 1, 7), (4, 7), a="4 1/7 + 4/7 = 4 5/7"),
        pmix(M(2, 1, 3), (5, 9), bars=scale(1, 3, 3, n2=None), a="1/3 = 3/9; 2 3/9 + 5/9 = 2 8/9"),
    ],
    wedo=[
        pmix(M(3, 2, 5), 4, a="3 + 4 = 7; 7 2/5"),
        pmix(M(1, 3, 8), (4, 8), a="1 3/8 + 4/8 = 1 7/8"),
        pmix(M(5, 3, 10), (1, 5), bars=scale(1, 5, 2, n2=None), a="1/5 = 2/10; 5 3/10 + 2/10 = 5 5/10"),
        dict(prompt="Tiny says 4 2/9 + 5/9 = 7/9. Is Tiny right?", svg=mixbars(M(4, 2, 9), (5, 9)), work=choices(["Yes", "No"]),
             a="No. 4 2/9 + 5/9 = 4 7/9. Tiny dropped the 4 wholes."),
    ],
    youdo=[
        pmix(M(1, 1, 4), 2, stars=1, a="1 + 2 = 3; 3 1/4"),
        pmix(M(2, 2, 6), (3, 6), stars=1, a="2 2/6 + 3/6 = 2 5/6"),
        pmix(M(3, 1, 5), (2, 5), stars=1, a="3 1/5 + 2/5 = 3 3/5"),
        pmix(M(1, 1, 4), (3, 8), stars=2, bars=False, a="1/4 = 2/8; 1 2/8 + 3/8 = 1 5/8"),
        dict(stars=2, prompt="Find 6 1/3 + 1/6.", work='<p class="big">6 1/3 + 1/6 =</p>', calc=True, a="6 2/6 + 1/6 = 6 3/6"),
        pmix(M(2, 1, 2), (1, 4), stars=2, bars=False, prompt="Sara runs 2 1/2 km. Then Sara runs 1/4 km more. Find how far Sara runs.",
             a="1/2 = 2/4; 2 2/4 + 1/4 = 2 3/4 km"),
        pmix(M(1, 2, 3), (5, 6), stars=3, bars=False, a="1 4/6 + 5/6 = 1 9/6 = 2 3/6"),
        dict(stars=3, prompt="Find the missing fraction.", svg=E(M(3, 1, 4), "+", (None, 8), "=", M(3, 7, 8), fs=46),
             a="5/8 (3 1/4 = 3 2/8; 3 2/8 + 5/8 = 3 7/8)"),
    ],
    exit=[
        pmix(M(3, 4, 7), (2, 7), bars=False, a="3 4/7 + 2/7 = 3 6/7"),
        pmix(M(2, 1, 3), (4, 9), bars=False, a="1/3 = 3/9; 2 3/9 + 4/9 = 2 7/9"),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 12 · Add to a mixed number"
L["guide_url"] = "https://drive.google.com/file/d/1ckNYCS4AP20SiQLmzv6LYwvR56Y6BdHz/view"
L["guide"] = guide(
    one="Partition the mixed number into its whole and its fraction, add the wholes, then add the fractions: “I add the whole numbers first, then add the fraction back on.”",
    dnm="keep the parts apart: wholes with wholes, fractions with fractions. Keep the whole number (4 2/9 + 5/9 = 4 7/9, not 7/9). Make the denominators the same before adding fractions.",
    model="Fraction bars: one full bar for each whole, then a part bar for the fraction. Adding a whole adds full bars; adding a fraction adds parts.",
    avoid="Adding two mixed numbers (next lesson). Adding the denominators. Adding a whole number to the numerator.",
    strands=["multiply facts", "number patterns", "area by counting squares", "subtract 4-digit numbers"],
    checks=["Partition: 2 1/3 = 2 + 1/3.", "Add the same denominator: 1/5 + 3/5.", "Equivalent fractions: 1/5 = 2/10."],
    gate="if adding fractions with the same denominator is not secure, add 2 + 1/4, then 2 1/4 + 2/4 on bars first (TA pre-teach).",
    vocab=[("mixed number", "a whole number and a fraction: 2 3/5"), ("whole", "1 full shape, bar or amount"),
           ("denominator", "the bottom number: the equal parts in 1 whole")],
    words=["“Partition the mixed number. What is the whole? What is the fraction?”", "“Add the whole numbers first. Then add the fraction.”",
           "“Are the denominators the same?”", "“Is the fraction part greater than 1?”"],
    routine="Partition, add the wholes, add the fractions, recombine. Choral, partner, alone.",
    route=["2 3/5 + 5: add the wholes, keep 3/5.", "4 1/7 + 4/7: keep 4, add the sevenths.", "2 1/3 + 5/9: change 1/3 to 3/9, then add."],
    ido_watch=["<b>Adding 5 to the numerator</b> (2 8/5): “5 is wholes. Add it to the 2.”",
               "<b>Dropping the whole</b>: “Where did the 4 go?”"],
    talk="Partner A adds the wholes, partner B adds the fractions; then swap. Stem: “I add the wholes: ___. I add the fractions: ___.”",
    wedo_watch=["<b>Adding the denominators</b>: “The denominator names the parts. It stays the same.”",
                "<b>Agreeing with Tiny</b> (7/9): point to the 4 full bars."],
    stuck="Forced choice: “Is 4 a whole or a part?” Then ask where it goes.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and the Mixed numbers tool ready.",
    skip="Protect: add a whole, add a fraction with the same denominator. Leave crossing a whole and the missing fraction for later.",
    exits=["3 4/7 + 2/7 = 3 6/7. Shows: keeps the whole, adds the fraction.", "2 1/3 + 4/9 = 2 3/9 + 4/9 = 2 7/9. Shows: changes the third to ninths."],
    show="Show 3 3/8 + 2 = 3 5/8. “What went wrong?” (2 is wholes: 5 3/8.)",
    stems="“The whole is ___. The fraction is ___.” · “I add the wholes: ___. I add the fractions: ___.”",
    support="Fraction strips (several wholes), the Mixed numbers tool, colored pencils, multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "number patterns", "area by counting squares", "subtract 4-digit numbers"],
                             "Give a multiplication chart for box 1 and grid paper for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will add a whole number or a fraction to a mixed number.",
    point="A mixed number is wholes and a part: 2 3/5 = 2 + 3/5. We can add the wholes and the parts on their own, then put them back together.",
    ell="Pre-teach mixed number, whole, denominator. Point to the 2 full bars: “2 wholes”; to the part bar: “3/5”. Frame: “The whole is ___. The fraction is ___.”",
    student="“2 3/5 is 2 and 3/5.” Choral, partner, alone.",
    tier2="Real fraction strips: lay 2 full strips and 3 fifths. Say “2 wholes and 3 fifths.”",
    watch="Students who read 2 3/5 as 23/5. Response: “The big number is wholes. Count the full bars.”")

finish(L, {
    "prereq": [
        n_gen("We partition 2 1/3.", "2 1/3 is 2 wholes and 1/3: 2 1/3 = 2 + 1/3.", ["Find the whole number: 2.", "Find the fraction: 1/3.", "Write 2."],
              "Frame: “The whole is ___. The fraction is ___.”", "Bars: 2 full bars and 1 third.", "Writing 21. Response: “The big number is the wholes.”",
              [tools_mx(2, 1, 3)], you=False, stuck="Gate: if this is not secure, build mixed numbers with strips first."),
        n_gen("We add fifths.", "Same denominator: 1 + 3 = 4, so 4/5.", ["Both are fifths.", "1 + 3 = 4.", "Write 4/5."],
              "Frame: “1 fifth + 3 fifths = ___ fifths.”", "Shade 1, then 3 parts on a bar of 5.", "Writing 4/10. Response: “Fifths + fifths = fifths.”",
              [tools_fb(5, 4)], you=False),
        n_gen("We write 1/5 with denominator 10.", "5 × 2 = 10, so × 2 top and bottom: 1/5 = 2/10.", ["5 × 2 = 10.", "1 × 2 = 2.", "Write 2/10."],
              "Frame: “1/5 = ___/10.”", "Fraction lines in fifths and tenths: find the same point.", "Writing 1/10. Response: “Same number top and bottom.”",
              [tools_fl([5, 10])], you=False),
    ],
    "ido": [
        n_mix(M(2, 3, 5), 5, you=False, say="“5 is 5 wholes. Add it to the 2 wholes.”", student="“2 + 5 = 7. 7 3/5.”"),
        n_mix(M(4, 1, 7), (4, 7), you=False, say="“The 4 wholes stay. Add the sevenths.”", student="“1/7 + 4/7 = 5/7. 4 5/7.”"),
        n_mix(M(2, 1, 3), (5, 9), you=False, say="“9 is a multiple of 3. × 3 top and bottom.”", student="“1/3 = 3/9. 2 3/9 + 5/9 = 2 8/9.”"),
    ],
    "wedo": [
        n_mix(M(3, 2, 5), 4, you=False),
        n_mix(M(1, 3, 8), (4, 8), you=False),
        n_mix(M(5, 3, 10), (1, 5), you=False, tier2="Use the arrows: 5 × 2 = 10, so 1 × 2 = 2."),
        n_gen("We check what Tiny says.", "Tiny added the fractions but dropped the 4 wholes. 4 2/9 + 5/9 = 4 7/9.",
              ["Look at the bars: 4 full bars.", "2/9 + 5/9 = 7/9.", "Keep the 4: 4 7/9.", "Circle No."], "Frame: “Tiny forgot the ___.”",
              "Count the full bars on the picture: 4.", "Agreeing because 2 + 5 = 7. Response: “Where are the 4 full bars in Tiny's answer?”",
              [tools_mx(4, 7, 9)], you=False),
    ],
    "youdo": [
        n_mix(M(1, 1, 4), 2),
        n_mix(M(2, 2, 6), (3, 6)),
        n_mix(M(3, 1, 5), (2, 5)),
        n_mix(M(1, 1, 4), (3, 8), tell="“Change the quarters to eighths first.”"),
        n_mix(M(6, 1, 3), (1, 6), tell="“Keep the 6. Change 1/3 to sixths. Use the grid.”"),
        n_mix(M(2, 1, 2), (1, 4), intro="We find how far Sara runs.", tell="“Add the two distances. Write km.”",
              ell="Frame: “Sara runs ___ km.” Point to “more”: we add."),
        n_mix(M(1, 2, 3), (5, 6), tell="“Check: is the fraction part greater than 1?”", reveals="Crosses a whole and makes a new whole."),
        n_gen("We find the missing fraction.", "3 1/4 = 3 2/8. 3 2/8 + ___/8 = 3 7/8. 2 + 5 = 7, so the missing fraction is 5/8.",
              ["Change 1/4 to 2/8.", "The wholes are the same: 3.", "2 + ___ = 7.", "Write 5."], "Frame: “2 + ___ = 7.”",
              "Bars of 8: shade 2, then count on to 7.", "Writing 6/8 (7 − 1). Response: “Change 1/4 to eighths first.”",
              [tools_mx(3, 7, 8), tools_fl([4, 8])], tell="“The wholes match. Look at the parts.”", reveals="Works back from the total."),
    ],
    "exit": [
        n_mix(M(3, 4, 7), (2, 7), you=False, reveals="Keeps the whole and adds the fraction."),
        n_mix(M(2, 1, 3), (4, 9), you=False, reveals="Changes thirds to ninths, then adds."),
    ],
})
