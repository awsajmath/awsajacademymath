"""G4 · Add two mixed numbers. WRM Y5 Autumn Block 4 (Fractions A) Step 13.
Sources: the step's Guide D teaching guide, teaching slides (2 1/5 + 3 3/5 two ways, partition method on bars,
1 2/3 + 2 7/9 crossing a whole) and worksheet (Teddy and Mo, Ron's error 2 3/5 + 1 7/10 = 3 13/10, ribbons, totals).
We teach the partition method (wholes, then parts, then put back together); the improper-fraction method is mentioned in
the guide only. Pictures are our own: whole bars and part bars for each mixed number."""
from defs._yb17 import (BOX, SBOX, choices, finish, warm_guide, guide, learn_guide, xeq, fbars, R, col, C1, C2,
                        n_gen, tools_fb, tools_fl, tools_mx, tools_imp, stack, MC, markall, vis, M, mixbars, mwork, pmix,
                        n_mix, flist, W)
from defs._cc_b5 import rect_sides

E = lambda *it, fs=40: xeq(list(it), fs=fs)

L = dict(
    id="G4_Add_two_mixed_numbers", warm_h=30, check_h=48,
    tools=["mixedfrac", "fractionbar", "fractionlines", "multchart"],
    grade="Grade 4",
    title="Add two mixed numbers",
    ican="I can add two mixed numbers: the wholes, then the parts.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 13",
    student_intro="In this lesson we will add two mixed numbers.",
    warm4=[
        dict(q='<p class="big">8 × 4 =</p>', a="32", slide="8 × 4 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Complete the factors of 20.<div class="vis">{flist(20, [1, 2, None, 5, None, 20], fs=34)}</div>', a="4, 10",
             slide="Factors of 20: 1, 2, ___, 5, ___, 20", strand="Factors", when="last month"),
        dict(q=f'Find the perimeter.<div class="vis">{rect_sides("7 cm", "3 cm", W=260, H=130, fs=30)}</div><p class="frame">{BOX} cm</p>',
             a="20 cm", slide="Find the perimeter of a rectangle 7 cm by 3 cm.", strand="Measurement", when="last term"),
        dict(q='<p class="big">36 × 24 =</p>', a="864", slide="36 × 24 = ___", strand="Multiply", when="last term", calc=True),
    ],
    prereq=[
        dict(q='<p class="big">4 1/3 + 2 =</p>', a="6 1/3", slide="4 1/3 + 2 = ___", calc=True),
        dict(q='<p class="big">2/7 + 3/7 =</p>', a="5/7", slide="2/7 + 3/7 = ___", calc=True),
        dict(q=f'Write 13/9 as a mixed number.<div class="vis">{E((13, 9), "=", ("m", None, None, 9), fs=40)}</div>', a="1 4/9",
             slide="Write 13/9 as a mixed number."),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 2 1/5"), ("partition", "split a number into parts: 2 1/5 = 2 + 1/5"),
               ("improper fraction", "the numerator is greater than the denominator: 13/9")],
        svg=stack(mixbars(M(2, 1, 5), M(3, 3, 5)), col(E("2", "+", "3", "=", "5", fs=30), E((1, 5), "+", (3, 5), "=", (4, 5), fs=30),
                                                       E("=", M(5, 4, 5), fs=30), gap=2)),
        rule="Partition both mixed numbers. Add the wholes. Add the parts. Put them back together.",
        stem="I add the wholes: ___. I add the parts: ___. The total is ___.",
    ),
    ido=[
        pmix(M(2, 1, 5), M(3, 3, 5), a="2 + 3 = 5; 1/5 + 3/5 = 4/5; 5 4/5"),
        pmix(M(1, 2, 3), M(2, 7, 9), bars=False, a="1 + 2 = 3; 6/9 + 7/9 = 13/9 = 1 4/9; 4 4/9"),
        pmix(M(1, 4, 5), M(2, 3, 10), bars=False, a="1 + 2 = 3; 8/10 + 3/10 = 11/10 = 1 1/10; 4 1/10"),
    ],
    wedo=[
        pmix(M(1, 1, 4), M(2, 2, 4), a="1 + 2 = 3; 1/4 + 2/4 = 3/4; 3 3/4"),
        pmix(M(3, 1, 6), M(1, 1, 3), bars=False, a="3 + 1 = 4; 1/6 + 2/6 = 3/6; 4 3/6"),
        pmix(M(2, 3, 4), M(1, 3, 4), a="2 + 1 = 3; 3/4 + 3/4 = 6/4 = 1 2/4; 4 2/4"),
        dict(prompt="Ron says 2 3/5 + 1 7/10 = 3 13/10. Is Ron finished?", svg=E(M(3, 13, 10), "=", ("m", None, None, 10), fs=44),
             work=choices(["Yes", "No"]), a="No. 13/10 = 1 3/10, so 3 13/10 = 4 3/10."),
    ],
    youdo=[
        pmix(M(1, 1, 3), M(2, 1, 3), stars=1, a="1 + 2 = 3; 1/3 + 1/3 = 2/3; 3 2/3"),
        pmix(M(2, 2, 5), M(1, 1, 5), stars=1, a="2 + 1 = 3; 2/5 + 1/5 = 3/5; 3 3/5"),
        pmix(M(3, 1, 8), M(1, 4, 8), stars=1, bars=False, a="3 + 1 = 4; 1/8 + 4/8 = 5/8; 4 5/8"),
        pmix(M(2, 1, 4), M(1, 3, 8), stars=2, bars=False, a="2 + 1 = 3; 2/8 + 3/8 = 5/8; 3 5/8"),
        dict(stars=2, prompt="Find 4 1/2 + 2 3/10.", work='<p class="big">4 1/2 + 2 3/10 =</p>', calc=True, a="4 + 2 = 6; 5/10 + 3/10 = 8/10; 6 8/10"),
        pmix(M(1, 3, 4), M(2, 1, 8), stars=2, bars=False, prompt="A red ribbon is 1 3/4 m. A blue ribbon is 2 1/8 m. Find the total length.",
             a="1 + 2 = 3; 6/8 + 1/8 = 7/8; 3 7/8 m"),
        pmix(M(2, 5, 6), M(1, 2, 3), stars=3, bars=False, a="2 + 1 = 3; 5/6 + 4/6 = 9/6 = 1 3/6; 4 3/6"),
        dict(stars=3, prompt="Find the missing mixed number.", svg=E(M(1, 2, 5), "+", ("m", None, None, 5), "=", M(4, 4, 5), fs=46),
             a="3 2/5 (1 + 3 = 4; 2/5 + 2/5 = 4/5)"),
    ],
    exit=[
        pmix(M(2, 2, 5), M(2, 3, 10), bars=False, a="2 + 2 = 4; 4/10 + 3/10 = 7/10; 4 7/10"),
        pmix(M(3, 2, 3), M(2, 7, 12), bars=False, a="3 + 2 = 5; 8/12 + 7/12 = 15/12 = 1 3/12; 6 3/12"),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 13 · Add two mixed numbers"
L["guide_url"] = "https://drive.google.com/file/d/1XyxpeK0wrasmJbEFAgBHsuA-RE-nZT9x/view"
L["guide"] = guide(
    one="Partition both mixed numbers, add the wholes, add the parts, then put them back together: “I add the wholes, then the parts, then I put them together.”",
    dnm="when the parts add to more than 1, change them to a mixed number and add the new whole (3 13/10 = 4 3/10). Make the denominators the same before adding the parts.",
    model="Fraction bars: full bars for the wholes, part bars for the fractions. The working has 3 lines: wholes, parts, total.",
    avoid="Leaving an improper fraction part (3 13/10). Adding the denominators. Saying you must change to improper fractions first: partition is often quicker.",
    strands=["multiply facts", "factors", "perimeter", "multiply 2 digits by 2 digits"],
    checks=["Add a whole: 4 1/3 + 2.", "Add the same denominator: 2/7 + 3/7.", "Improper to mixed: 13/9 = 1 4/9."],
    gate="if adding to a mixed number is not secure, do 4 1/3 + 2 and 2/5 + 3 1/5 with a part-whole model first (TA pre-teach).",
    vocab=[("mixed number", "a whole number and a fraction: 2 1/5"), ("partition", "split a number into parts: 2 1/5 = 2 + 1/5"),
           ("improper fraction", "numerator greater than the denominator: 13/9")],
    words=["“Partition both mixed numbers.”", "“Add the wholes. Then add the parts.”", "“Are the denominators the same?”",
           "“Are the parts more than 1 whole? Make a new whole.”"],
    routine="Line 1 the wholes, line 2 the parts, line 3 the total; check: are the parts more than 1? Choral, partner, alone.",
    route=["2 1/5 + 3 3/5 on bars: 5 wholes and 4/5.", "1 2/3 + 2 7/9: change thirds to ninths; 13/9 = 1 4/9; total 4 4/9.",
           "1 4/5 + 2 3/10: 11/10 = 1 1/10; total 4 1/10."],
    ido_watch=["<b>Leaving 3 13/9</b>: “13/9 is more than 1. Make a new whole.”", "<b>Adding the denominators</b>: “The denominator names the parts. It stays.”"],
    talk="Partner A adds the wholes, partner B adds the parts; then put them together. Stem: “I add the wholes: ___. I add the parts: ___.”",
    wedo_watch=["<b>Forgetting to change</b> the thirds: “Are the parts the same size?”", "<b>Agreeing with Ron</b>: “Is 13/10 less than 1?”"],
    stuck="Forced choice: “Are the parts less than 1 or more than 1?” Then ask what to do next.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and the Mixed numbers tool ready.",
    skip="Protect: the partition method with the same denominator and parts under 1. Leave crossing a whole and the missing number for later.",
    exits=["2 2/5 + 2 3/10 = 4 7/10. Shows: partition and change fifths to tenths.",
           "3 2/3 + 2 7/12 = 5 15/12 = 6 3/12. Shows: crosses a whole and makes a new whole."],
    show="True or false: “To add two mixed numbers you must change them to improper fractions first.” (False: partition is often quicker.)",
    stems="“I add the wholes: ___. I add the parts: ___.” · “The parts are more than 1, so ___.”",
    support="Fraction strips (several wholes), the Mixed numbers tool, colored pencils, multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "factors", "perimeter", "multiply 2 digits by 2 digits"],
                             "Give a multiplication chart for boxes 1 and 2 and grid paper for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will add two mixed numbers.",
    point="Each mixed number is wholes and a part. Add the wholes (2 + 3 = 5), add the parts (1/5 + 3/5 = 4/5), then put them together: 5 4/5.",
    ell="Pre-teach mixed number, partition, improper fraction. Point to the full bars (wholes) and the part bars. Frame: “I add the wholes: ___.”",
    student="“2 + 3 = 5. 1/5 + 3/5 = 4/5. The total is 5 4/5.” Choral, partner, alone.",
    tier2="Real fraction strips: line up the full strips (5), then the fifths (4). Count each group.",
    watch="Students who add everything as one (2 1/5 + 3 3/5 = 5 4/10). Response: “The denominator names the parts. It stays 5.”")

finish(L, {
    "prereq": [
        n_mix(M(4, 1, 3), 2, you=False, intro="We add 2 to 4 1/3."),
        n_gen("We add sevenths.", "Same denominator: 2 + 3 = 5, so 5/7.", ["Both are sevenths.", "2 + 3 = 5.", "Write 5/7."],
              "Frame: “2 sevenths + 3 sevenths = ___ sevenths.”", "Shade 2, then 3 parts on a bar of 7.", "Writing 5/14. Response: “Sevenths + sevenths = sevenths.”",
              [tools_fb(7, 5)], you=False),
        n_gen("We write 13/9 as a mixed number.", "9 ninths make 1 whole. 13 − 9 = 4, so 13/9 = 1 4/9.",
              ["Take 9 ninths: 1 whole.", "13 − 9 = 4 ninths left.", "Write 1 4/9."], "Frame: “13/9 = ___ whole and ___ ninths.”",
              "Mixed numbers tool: 13 ninths, ring 9.", "Writing 4/9. Response: “Where is the whole?”", [tools_imp(13, 9)], you=False,
              stuck="Gate: if this is not secure, practice improper to mixed with strips first."),
    ],
    "ido": [
        n_mix(M(2, 1, 5), M(3, 3, 5), you=False, say="“2 wholes and 3 wholes: 5 wholes. 1 fifth and 3 fifths: 4 fifths.”", student="“The total is 5 4/5.”"),
        n_mix(M(1, 2, 3), M(2, 7, 9), you=False, say="“9 is a multiple of 3. × 3 top and bottom.”", student="“13/9 = 1 4/9. The total is 4 4/9.”"),
        n_mix(M(1, 4, 5), M(2, 3, 10), you=False, say="“The parts are 11/10. That is more than 1.”", student="“11/10 = 1 1/10. The total is 4 1/10.”"),
    ],
    "wedo": [
        n_mix(M(1, 1, 4), M(2, 2, 4), you=False),
        n_mix(M(3, 1, 6), M(1, 1, 3), you=False),
        n_mix(M(2, 3, 4), M(1, 3, 4), you=False),
        n_gen("We check Ron's answer.", "13/10 is more than 1: 13/10 = 1 3/10. 3 + 1 3/10 = 4 3/10. Ron is not finished.",
              ["Look at 13/10: is it more than 1?", "13/10 = 1 3/10.", "3 + 1 = 4: write 4 3/10.", "Circle No."], "Frame: “Ron is not finished because ___.”",
              "Mixed numbers tool: 13 tenths, ring 10.", "Saying Yes because the sum is right. Response: “Is 13/10 less than 1 whole?”",
              [tools_imp(13, 10), tools_mx(4, 3, 10)], you=False),
    ],
    "youdo": [
        n_mix(M(1, 1, 3), M(2, 1, 3)),
        n_mix(M(2, 2, 5), M(1, 1, 5)),
        n_mix(M(3, 1, 8), M(1, 4, 8)),
        n_mix(M(2, 1, 4), M(1, 3, 8), tell="“Change the quarter to eighths first.”"),
        n_mix(M(4, 1, 2), M(2, 3, 10), tell="“Wholes first. Then change 1/2 to tenths. Use the grid.”"),
        n_mix(M(1, 3, 4), M(2, 1, 8), intro="We find the total length of the ribbons.", tell="“Add the two lengths. Write m.”",
              ell="Frame: “The total length is ___ m.” Point to “total”: add."),
        n_mix(M(2, 5, 6), M(1, 2, 3), tell="“Check: are the parts more than 1?”", reveals="Crosses a whole with different denominators."),
        n_gen("We find the missing mixed number.", "Wholes: 1 + ___ = 4, so 3. Parts: 2/5 + ___ = 4/5, so 2/5. The missing number is 3 2/5.",
              ["Wholes: 1 + ___ = 4.", "Write 3.", "Parts: 2/5 + ___/5 = 4/5.", "Write 2."], "Frame: “1 + ___ = 4. 2 + ___ = 4.”",
              "Bars: 1 2/5 shaded; count on to 4 4/5.", "Writing 5 6/5 (adding). Response: “What do we add to get 4 4/5?”",
              [tools_mx(4, 4, 5)], tell="“Work on the wholes, then the parts.”", reveals="Works back from the total."),
    ],
    "exit": [
        n_mix(M(2, 2, 5), M(2, 3, 10), you=False, reveals="Partitions and changes fifths to tenths."),
        n_mix(M(3, 2, 3), M(2, 7, 12), you=False, reveals="Crosses a whole and makes a new whole."),
    ],
})
