"""G4 · Subtract from a mixed number - breaking the whole. WRM Y5 Autumn Block 4 (Fractions A) Step 16.
Sources: the step's Guide D teaching guide, teaching slides (Tiny: 2 1/4 − 5/12 is "impossible"; break one whole into
twelfths on the bar; 2 1/5 − 7/10 and 2 1/6 − 2/3 by the improper-fraction method; which one breaks the whole?) and
worksheet (bars, calculations, Aisha's sugar, the flexible partition 5 1/10 = 4 + 11/10). Denominators the same or
one a multiple of the other. Pictures are our own: bars cut into the common denominator, the parts taken crossed out
from the right, so the broken whole shows. Year build yb33."""
from defs._yb33 import (M, psub, n_sub, n_gen, take_bars, work_sub, xeq, col, tools_mx, tools_fb, tools_fl, gurl, WORK, explain)
from defs._cc_b5 import guide, learn_guide, calc
from defs._cc_b2 import finish, warm_guide
from defs._yb17 import markall, choices

E = lambda *it, fs=40: xeq(list(it), fs=fs)

L = dict(
    id="G4_Subtract_from_a_mixed_number_breaking_the_whole", warm_h=30, check_h=48,
    tools=["mixedfrac", "fractionbar", "fractionlines", "multchart"],
    grade="Grade 4",
    title="Subtract from a mixed number - breaking the whole",
    ican="I can break a whole to subtract a fraction from a mixed number.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 16",
    student_intro="In this lesson we will break 1 whole into parts when there are not enough parts to subtract.",
    warm4=[
        calc("7 × 8 =", "56", strand="Multiply", when="fluency"),
        dict(q=f'Circle the multiples of 6.{choices(["12", "16", "24", "33"])}', a="12 and 24", slide="Circle the multiples of 6: 12, 16, 24, 33.",
             strand="Multiples", when="last month"),
        dict(q=f'Complete.<div class="vis">{E(M(1, 1, 4), "+", M(2, 2, 4), "=", ("m", None, None, 4), fs=36)}</div>', a="3 3/4",
             slide="1 1/4 + 2 2/4 = ___", strand="Mixed numbers", when="last week"),
        dict(q='Round 6,482 to the nearest 1,000.<p class="big">6,482 ≈ <span class="box"></span></p>', a="6,000",
             slide="Round 6,482 to the nearest 1,000.", strand="Rounding", when="last term"),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{E("1", "=", (None, 5), fs=46)}</div>', a="5/5", slide="1 = ___/5"),
        dict(q=f'Complete.<div class="vis">{E("4", "=", (None, 3), fs=46)}</div>', a="12/3", slide="4 = ___/3"),
        calc("2/3 − 1/6 =", "3/6 (2/3 = 4/6)"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts: 2 1/4 = 1 + 5/4"), ("denominator", "the bottom number: the equal parts in 1 whole"),
               ("mixed number", "a whole number and a fraction: 2 1/4")],
        svg=col(take_bars(M(2, 1, 4), (3, 4)), E(M(2, 1, 4), "=", M(1, 5, 4), fs=32), E(M(1, 5, 4), "−", (3, 4), "=", M(1, 2, 4), fs=32), gap=10),
        rule="Not enough parts to subtract? Break 1 whole into equal parts. Then subtract the parts.",
        stem="There are not enough ___ to subtract, so I break 1 whole into ___ parts.",
    ),
    ido=[
        psub(M(2, 1, 4), (5, 12), prompt="Tiny says 2 1/4 − 5/12 is impossible. Find 2 1/4 − 5/12."),
        psub(M(2, 1, 5), (7, 10)),
        psub(M(3, 1, 6), (5, 6)),
    ],
    wedo=[
        psub(M(2, 1, 6), (2, 3)),
        dict(prompt="Which one breaks the whole? Circle A or B.", svg=col(E("A", " ", M(2, 1, 7), "−", (6, 14), fs=40), E("B", " ", M(2, 6, 7), "−", (1, 14), fs=40), gap=14),
             work=choices(["A", "B"]), a="A: 1/7 = 2/14, and 2/14 is less than 6/14."),
        psub(M(4, 1, 3), (5, 6), bars_=False),
        dict(prompt="Dora says 3 1/5 − 4/5 = 3 3/5. Is Dora right?", svg=work_sub(M(3, 1, 5), (4, 5)), work=choices(["Yes", "No"]),
             a="No. Dora took 1/5 from 4/5. Break a whole: 2 6/5 − 4/5 = 2 2/5."),
    ],
    youdo=[
        psub(M(2, 1, 3), (2, 3), stars=1),
        psub(M(3, 1, 4), (3, 4), stars=1),
        dict(stars=1, prompt="Find 4 2/5 − 3/5. Circle the answer.", svg=E(M(4, 2, 5), "−", (3, 5), "=", "?", fs=44),
             work=choices(["4 1/5", "3 4/5", "3 1/5"]), a="3 4/5"),
        psub(M(5, 1, 10), (8, 10), stars=2, bars_=False),
        psub(M(2, 3, 10), (4, 5), stars=2, bars_=False, prompt="A jug has 2 3/10 l of juice. Omar pours out 4/5 l. Find how much is left."),
        psub(M(6, 1, 3), (5, 9), stars=2, bars_=False),
        psub(M(4, 1, 6), (5, 6), stars=3, bars_=False, **WORK,
             prompt="Noor has 4 1/6 kg of flour. She uses 5/6 kg. Then she uses 1/3 kg. Find how much is left.",
             svg=E("box", "kg", fs=34), a="4 1/6 − 5/6 = 3 2/6; 1/3 = 2/6; 3 2/6 − 2/6 = 3 kg"),
        dict(stars=3, prompt="True or false? 5 1/8 − 3/8 is more than 5. Explain why.", svg=E(M(5, 1, 8), "−", (3, 8), fs=44),
             work=choices(["True", "False"]) + explain("It is not, because"), a="False. 3/8 is more than 1/8, so we break a whole: 4 6/8, less than 5."),
    ],
    exit=[
        psub(M(3, 1, 5), (4, 5), bars_=False),
        psub(M(3, 1, 4), (7, 8), bars_=False, prompt="Aisha has 3 1/4 bags of sugar. She uses 7/8 of a bag. Find how much is left."),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 16 · Subtract from a mixed number - breaking the whole"
L["guide_url"] = gurl("G4", 4, 16)
L["guide"] = guide(
    one="When the fraction we take is bigger than the fraction part, break 1 whole into equal parts so there are enough: “There are not enough twelfths to subtract, so I break 1 whole into 12 twelfths.”",
    dnm="compare the parts first (after the same denominator). Never take the small fraction from the big one the wrong way round (3 1/5 − 4/5 is not 3 3/5).",
    model="Bars cut into the common denominator: cross out the parts in the fraction bar, then keep crossing into the next whole. Improper fractions as a second method.",
    avoid="Subtracting the numerators and the denominators. Skipping the same denominator. Teaching two methods at once if one is not secure.",
    strands=["multiply facts (fluency)", "multiples (last month)", "add mixed numbers (last week)", "rounding (last term)"],
    checks=["1 = 5/5.", "4 = 12/3.", "Same denominator first: 2/3 − 1/6 = 3/6."],
    gate="if students cannot change 1 whole into fifths or twelfths, they cannot break the whole. Run the TA pre-teach (2 1/3 − 2/9 on bars) first.",
    vocab=[("partition", "split a number into parts"), ("denominator", "the equal parts in 1 whole"), ("mixed number", "a whole number and a fraction")],
    words=["“Are the denominators the same?”", "“Is there enough to subtract?”", "“Break 1 whole. How many parts is 1 whole?”",
           "“What is left?”"],
    routine="Read it, model it on the bar, say “break” or “no break”, solve it, check it. Choral, partner, alone.",
    route=["Tiny: 2 1/4 − 5/12. 1/4 = 3/12: not enough. 2 3/12 = 1 15/12. 15/12 − 5/12 = 10/12, so 1 10/12.",
           "2 1/5 − 7/10: 2 2/10 = 1 12/10; 12/10 − 7/10 = 5/10: 1 5/10. (Improper: 22/10 − 7/10 = 15/10.)",
           "3 1/6 − 5/6 = 2 7/6 − 5/6 = 2 2/6."],
    ido_watch=["<b>Taking 1/4 from 5/12 the wrong way</b>: “Is 3/12 enough to take 5/12?”", "<b>Forgetting the broken whole</b> (2 10/12): “We used 1 whole. How many are left?”"],
    talk="Partner A says “break” or “no break” and why; partner B checks on the bar. Stem: “There are not enough ___, so I break 1 whole.”",
    wedo_watch=["<b>Agreeing with Dora</b>: “Can you take 4 fifths from 1 fifth?”", "<b>Choosing B</b>: “Change to fourteenths first. Compare the parts.”"],
    stuck="Forced choice: “Is there enough to take away: yes or no?” Then shade the bar and cross out one part at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and the Mixed numbers tool ready.",
    skip="Protect: same denominator, break the whole on the bar. Leave the flour and true or false problems (★★★) for later.",
    exits=["3 1/5 − 4/5 = 2 2/5. Shows: breaks the whole with the same denominator.",
           "Aisha: 3 1/4 − 7/8 = 3 2/8 − 7/8 = 2 10/8 − 7/8 = 2 3/8. Shows: same denominator first, then breaks the whole in a problem."],
    show="Show A) 2 1/7 − 6/14 and B) 2 6/7 − 1/14: “Which one breaks the whole? How do you know?” (A: 2/14 is less than 6/14.)",
    stems="“There are not enough ___ to subtract, so I break 1 whole into ___ parts.” · “1 whole = ___/___.”",
    support="Fraction strips (several wholes), the Mixed numbers tool, mini whiteboards, a multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "multiples", "add mixed numbers", "rounding"],
                             "Give a multiplication chart for boxes 1 and 2, fraction strips for box 3 and a number line in thousands for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will break 1 whole into parts when there are not enough parts to subtract.",
    point="2 1/4 has only 1 quarter in its fraction part. To take 3/4, break 1 whole into 4 quarters: 2 1/4 = 1 5/4. Now 5/4 − 3/4 = 2/4, so 1 2/4. The value did not change: we only renamed it.",
    ell="Pre-teach partition, denominator, mixed number. Act out “break”: snap a strip of 4 cubes into 4 ones. Frame: “Not enough quarters, so I break 1 whole.”",
    student="“2 1/4 = 1 5/4. 5/4 − 3/4 = 2/4. The answer is 1 2/4.” Choral, partner, alone.",
    tier2="Real fraction strips: 2 whole strips and 1 quarter. Swap 1 whole strip for 4 quarter pieces. Take away 3 quarters.",
    watch="Students who write 2 2/4 (took 1/4 from 3/4). Response: “Is there enough to take 3/4 from 1/4? Break a whole.”")

finish(L, {
    "prereq": [
        n_gen("We write 1 whole as fifths.", "1 whole cut into 5 equal parts is 5 fifths: 1 = 5/5.", ["Cut 1 whole into 5 parts.", "Count the parts: 5.", "Write 5/5."],
              "Frame: “1 whole = ___ fifths.”", "Fraction strip: count the fifths along 1 whole.", "Writing 1/5. Response: “How many fifths fill 1 whole?”",
              [tools_fb(5, 5)], you=False),
        n_gen("We write 4 wholes as thirds.", "Each whole is 3 thirds, so 4 wholes are 4 × 3 = 12 thirds: 4 = 12/3.",
              ["Each whole is 3/3.", "4 × 3 = 12.", "Write 12/3."], "Frame: “4 wholes = ___ thirds.”", "4 bars cut in 3: count all the thirds.",
              "Writing 4/3. Response: “How many thirds in 1 whole? In 4 wholes?”", [tools_fb(3, 12, 4)], you=False,
              stuck="Gate: if changing wholes to parts is not secure, practice it on strips first."),
        n_gen("We find 2/3 − 1/6.", "Thirds and sixths are different sizes: 2/3 = 4/6. 4/6 − 1/6 = 3/6.",
              ["2/3 = 4/6.", "4/6 − 1/6 = 3/6.", "Write 3/6."], "Frame: “2/3 = ___/6.”",
              "Strips: lay sixths under 2/3.", "Writing 1/3 (subtracted across). Response: “Same-size parts first.”",
              [tools_fl([3, 6])], you=False),
    ],
    "ido": [
        n_sub(M(2, 1, 4), (5, 12), you=False, say="“1/4 = 3/12. Can I take 5/12 from 3/12? No. Break 1 whole into 12 twelfths.”",
              student="“2 1/4 = 1 15/12. 15/12 − 5/12 = 10/12. The answer is 1 10/12.”"),
        n_sub(M(2, 1, 5), (7, 10), you=False, say="“1/5 = 2/10. Not enough tenths. Break 1 whole: 1 12/10.”",
              student="“12/10 − 7/10 = 5/10. 1 5/10.” Also show: 22/10 − 7/10 = 15/10 = 1 5/10."),
        n_sub(M(3, 1, 6), (5, 6), you=False, say="“Same denominator. 1/6 is not enough to take 5/6.”", student="“3 1/6 = 2 7/6. 7/6 − 5/6 = 2/6. 2 2/6.”"),
    ],
    "wedo": [
        n_sub(M(2, 1, 6), (2, 3), you=False),
        n_gen("We find which one breaks the whole.", "Change to fourteenths and compare the parts: A has 2/14 and takes 6/14 (not enough: break). B has 12/14 and takes 1/14 (enough).",
              ["A: 1/7 = 2/14. Is 2/14 enough for 6/14? No.", "B: 6/7 = 12/14. Is 12/14 enough for 1/14? Yes.", "Circle A."],
              "Frame: “A breaks the whole because ___ is less than ___.”", "Strips in fourteenths for each fraction part.",
              "Comparing 1/7 and 6/14 without changing (thinks 6 is bigger, so B). Response: “Same-size parts first.”", [tools_fl([7, 14])], you=False),
        n_sub(M(4, 1, 3), (5, 6), you=False),
        n_gen("We check Dora's answer.", "Dora took 1/5 from 4/5 (the wrong way). 1/5 is not enough to take 4/5: 3 1/5 = 2 6/5, and 6/5 − 4/5 = 2/5, so 2 2/5.",
              ["Is 1/5 enough to take 4/5? No.", "Break 1 whole: 2 6/5.", "6/5 − 4/5 = 2/5.", "Write 2 2/5. Circle No."],
              "Frame: “Dora is not right because ___.”", "Bars: 3 1/5 shaded; cross out 4 fifths one at a time.",
              "Agreeing with Dora. Response: “Which fraction is first? Can you take 4 from 1?”", [tools_mx(3, 1, 5), tools_fb(5, 16, 4)], you=False),
    ],
    "youdo": [
        n_sub(M(2, 1, 3), (2, 3)),
        n_sub(M(3, 1, 4), (3, 4)),
        n_gen("We find 4 2/5 − 3/5 and circle the answer.", "2/5 is not enough to take 3/5: break 1 whole, 4 2/5 = 3 7/5. 7/5 − 3/5 = 4/5, so 3 4/5.",
              ["Is 2/5 enough to take 3/5? No.", "Break 1 whole: 3 7/5.", "7/5 − 3/5 = 4/5.", "Circle 3 4/5."], "Frame: “I break 1 whole into 5 fifths.”",
              "Bars: cross out 3 fifths one at a time.", "Circling 4 1/5 (3 − 2 the wrong way). Response: “Can you take 3 fifths from 2 fifths?”",
              [tools_mx(4, 2, 5)], tell="“Is there enough to take away?”"),
        n_sub(M(5, 1, 10), (8, 10), tell="“Is 1/10 enough to take 8/10?”"),
        n_sub(M(2, 3, 10), (4, 5), intro="We find how much juice is left.", ell="Frame: “___ l is left.” Point to “left”: subtract."),
        n_sub(M(6, 1, 3), (5, 9)),
        n_gen("We find how much flour is left after 2 steps.", "Step 1: 4 1/6 − 5/6: break a whole, 3 7/6 − 5/6 = 3 2/6. Step 2: 1/3 = 2/6, so 3 2/6 − 2/6 = 3. The grid holds both steps.",
              ["4 1/6 = 3 7/6.", "3 7/6 − 5/6 = 3 2/6.", "1/3 = 2/6.", "3 2/6 − 2/6 = 3. Write 3 kg."], "Frame: “First ___. Then ___. ___ kg is left.”",
              "Bars cut in 6: cross out 5 parts, then 2 more.", "Adding 5/6 and 1/3 wrong (6/9). Response: “One step at a time.”",
              [tools_mx(4, 1, 6), tools_fb(6, 25, 5)], tell="“Two steps. Write each step on the grid.”", reveals="Multi-step with a broken whole."),
        n_gen("We decide if 5 1/8 − 3/8 is more than 5 and explain.", "1/8 is not enough to take 3/8, so a whole breaks: 4 9/8 − 3/8 = 4 6/8. That is less than 5. False.",
              ["Is 1/8 enough to take 3/8? No.", "Break a whole: 4 9/8.", "4 9/8 − 3/8 = 4 6/8.", "Circle False. Explain: we break a whole."],
              "Frame: “It is not, because we break a whole, so ___.”", "Bars: 5 1/8; cross out 3 eighths.",
              "Circling True (5 stays). Response: “Do the 5 wholes stay? Is there enough?”", [tools_mx(5, 1, 8)], tell="“Explain with the word ‘break’.”",
              reveals="Reasons about breaking the whole."),
    ],
    "exit": [
        n_sub(M(3, 1, 5), (4, 5), you=False, reveals="Breaks the whole with the same denominator."),
        n_sub(M(3, 1, 4), (7, 8), you=False, intro="We find how much sugar Aisha has left.", reveals="Same denominator first, then breaks the whole in a problem."),
    ],
})
