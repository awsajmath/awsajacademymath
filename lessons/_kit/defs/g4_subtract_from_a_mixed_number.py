"""G4 · Subtract from a mixed number. WRM Y5 Autumn Block 4 (Fractions A) Step 15.
Sources: the step's Guide D teaching guide, teaching slides (2 1/3 − 1/12 and 2 1/3 − 1 on bar models, Ron's
1 3/4 − 5/8, the difference 8 − 7 5/8 by counting on, Tiny converting to an improper fraction) and worksheet.
Partition the mixed number: subtract a whole (keep the fraction) or a fraction (keep the whole); no breaking a whole
yet (next step). Pictures are our own: every whole is one bar cut into the common denominator; what we take away is
crossed out. Year build yb33."""
from fractions import Fraction as Fr
from defs._yb33 import (M, psub, n_sub, n_gen, take_bars, work_sub, xeq, col, nl_seg, tools_mx, tools_fb, tools_fl, gurl, BOX)
from defs._cc_b5 import guide, learn_guide, calc, vis
from defs._cc_b2 import finish, warm_guide
from defs._yb17 import markall, choices, flist

E = lambda *it, fs=40: xeq(list(it), fs=fs)
WORK = {"work": True, "multistep": True}

L = dict(
    id="G4_Subtract_from_a_mixed_number", warm_h=30, check_h=48,
    tools=["mixedfrac", "fractionbar", "fractionlines", "numberline"],
    grade="Grade 4",
    title="Subtract from a mixed number",
    ican="I can subtract a whole or a fraction from a mixed number.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 15",
    student_intro="In this lesson we will subtract a whole or a fraction from a mixed number.",
    warm4=[
        calc("9 × 6 =", "54", strand="Multiply", when="fluency"),
        dict(q=f'Is 7 a factor of 42?{choices(["Yes", "No"])}', a="Yes (7 × 6 = 42)", slide="Is 7 a factor of 42?", strand="Factors", when="last month"),
        dict(q=f'Complete.<div class="vis">{E((3, 7), "+", (5, 7), "=", (None, 7), "=", ("m", None, None, 7), fs=36)}</div>', a="8/7 = 1 1/7",
             slide="3/7 + 5/7 = ___ = ___ (a mixed number)", strand="Add fractions", when="last week"),
        calc("4,023 − 1,658 =", "2,365", strand="Subtract", when="last term"),
    ],
    prereq=[
        dict(q=f'Partition the mixed number.<div class="vis">{E(M(3, 4, 5), "=", "box", "+", (None, 5), fs=40)}</div>', a="3 + 4/5",
             slide="3 4/5 = ___ + ___"),
        calc("4/5 − 1/5 =", "3/5"),
        dict(q=f'Complete.<div class="vis">{E((1, 4), "=", (None, 8), fs=44)}</div>', a="2/8", slide="1/4 = ___/8"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 2 1/3"), ("partition", "split a number into parts: 2 1/3 = 2 + 1/3"),
               ("subtract", "take away: −")],
        svg=col(take_bars(M(2, 1, 3), 1), E(M(2, 1, 3), "−", "1", "=", M(1, 1, 3), fs=34), gap=16),
        rule="Partition the mixed number. Take a whole from the wholes, or a fraction from the fraction. The other part stays the same.",
        stem="I subtract from the ___. The ___ stays the same.",
    ),
    ido=[
        psub(M(2, 1, 3), (1, 12)),
        psub(M(2, 1, 3), 1),
        psub(M(1, 3, 4), (5, 8), prompt="Ron finds 1 3/4 − 5/8. Find the answer."),
    ],
    wedo=[
        psub(M(3, 4, 5), 2),
        psub(M(2, 4, 5), (1, 5)),
        psub(M(3, 1, 2), (3, 10), bars_=False),
        dict(prompt="Tiny says: “To find 2 5/14 − 4/14, I must change 2 5/14 to an improper fraction.” Is Tiny right?",
             svg=work_sub(M(2, 5, 14), (4, 14)), work=choices(["Yes", "No"]), a="No. Keep the whole: 5/14 − 4/14 = 1/14, so 2 1/14."),
    ],
    youdo=[
        psub(M(3, 2, 5), 1, stars=1),
        psub(M(2, 3, 4), (1, 4), stars=1),
        dict(stars=1, prompt="Find 4 5/6 − 2. Circle the answer.", svg=E(M(4, 5, 6), "−", "2", "=", "?", fs=44),
             work=choices(["2 5/6", "4 3/6", "2 3/6"]), a="2 5/6"),
        psub(M(3, 7, 10), (2, 5), stars=2, bars_=False),
        psub(M(3, 5, 6), (1, 3), stars=2, bars_=False),
        psub(M(5, 3, 4), (1, 8), stars=2, bars_=False, prompt="A bag has 5 3/4 kg of rice. Ali uses 1/8 kg. Find how much is left."),
        psub(M(4, 5, 8), 1, stars=3, bars_=False, **WORK,
             prompt="Sara has 4 5/8 m of ribbon. She uses 1 m. Then she uses 3/8 m. Find how much is left.",
             svg=E(("m", None, None, 8), "m", fs=34),
             a="4 5/8 − 1 = 3 5/8; 3 5/8 − 3/8 = 3 2/8 m"),
        dict(stars=3, prompt="Find the difference between 7 5/8 and 8. Count on.",
             svg=col(nl_seg(7, 8, 8, marks=[(Fr(61, 8), M(7, 5, 8))], w=460, fs=40), E("8", "−", M(7, 5, 8), "=", (None, 8), fs=44), gap=10),
             a="3/8 (count on 3 eighths from 7 5/8 to 8)"),
    ],
    exit=[
        psub(M(3, 4, 5), 2, bars_=False),
        psub(M(2, 2, 3), (1, 6), bars_=False),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 15 · Subtract from a mixed number"
L["guide_url"] = gurl("G4", 4, 15)
L["guide"] = guide(
    one="A mixed number is a whole part and a fraction part: subtract from just one part and leave the other: “I subtract from the ___. The ___ stays the same.”",
    dnm="decide first: are we taking a whole or a fraction? Make the denominators the same before taking a fraction. No breaking a whole today.",
    model="Bars: one bar for each whole, cut into the common denominator; cross out what we take away. A number line to count on for a difference.",
    avoid="Changing the whole mixed number to an improper fraction (not needed here). Taking a whole from the numerator.",
    strands=["multiply facts (fluency)", "factors (last month)", "add fractions (last week)", "column subtraction (last term)"],
    checks=["Partition 3 4/5 = 3 + 4/5.", "Subtract the same denominator: 4/5 − 1/5.", "Equivalent: 1/4 = 2/8."],
    gate="if partitioning or same-denominator subtraction is shaky, run the TA pre-teach (2 1/4 − 1, then 2 4/5 − 1/5) on bars first.",
    vocab=[("mixed number", "a whole number and a fraction"), ("partition", "split a number into parts"), ("subtract", "take away")],
    words=["“How can we partition the mixed number?”", "“Are we subtracting a whole or a fraction?”",
           "“Are the denominators the same? What do we do first?”", "“What stays the same?”"],
    routine="Point, then say: point to the part we take from, say “whole” or “fraction”, then work. Choral, partner, alone.",
    route=["2 1/3 − 1/12: 1/3 = 4/12, take 1/12, keep the 2: 2 3/12.", "2 1/3 − 1: take 1 whole, keep 1/3: 1 1/3.",
           "Ron: 1 3/4 − 5/8 = 1 6/8 − 5/8 = 1 1/8."],
    ido_watch=["<b>Taking from the wrong part</b>: “Is 1 a whole or a fraction?”", "<b>Not changing to eighths</b>: “Are the parts the same size?”"],
    talk="Partner A says “whole” or “fraction”; partner B says what stays the same. Swap. Stem: “I subtract from the ___. The ___ stays the same.”",
    wedo_watch=["<b>2 5/14 − 4/14 = 1/14</b> (dropped the whole): “Where did the 2 go?”", "<b>Agreeing with Tiny</b>: “Is there an easier way?”"],
    stuck="Forced choice: “Are we subtracting a whole or a fraction?” Then point to that part on the bar.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and the Mixed numbers tool ready.",
    skip="Protect: take a whole, then a fraction with the same denominator. Leave the ribbon and the difference problems (★★★) for later.",
    exits=["3 4/5 − 2 = 1 4/5. Shows: subtracts a whole, keeps the fraction.", "2 2/3 − 1/6 = 2 3/6 (= 2 1/2). Shows: changes thirds to sixths, keeps the whole."],
    show="True or false: “2 − 3/7 is less than 1.” (False: we take away less than 1 whole, so more than 1 is left: 1 4/7.)",
    stems="“I subtract from the ___. The ___ stays the same.” · “I change ___ to ___.”",
    support="Fraction strips, the Mixed numbers tool, mini whiteboards, a multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "factors", "add fractions", "column subtraction"],
                             "Give a multiplication chart for boxes 1 and 2, fraction strips for box 3 and place value counters for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will subtract a whole or a fraction from a mixed number.",
    point="2 1/3 is 2 wholes and 1/3. Taking 1 whole changes only the wholes: 1 1/3. The fraction stays because we did not take any thirds.",
    ell="Pre-teach mixed number, partition, subtract. Point to the whole bars, then the part bar. Frame: “I subtract from the wholes.”",
    student="“2 1/3 − 1 = 1 1/3. I subtract from the wholes. The fraction stays the same.” Choral, partner, alone.",
    tier2="Real fraction strips: lay 2 wholes and 1/3, take 1 whole strip away, read what is left.",
    watch="Students who take 1 from the numerator (2 0/3). Response: “Is 1 a whole or a third? Take it from the wholes.”")

finish(L, {
    "prereq": [
        n_gen("We partition 3 4/5.", "A mixed number is a whole part and a fraction part: 3 4/5 = 3 + 4/5.",
              ["Find the whole number: 3.", "Find the fraction: 4/5.", "Write 3 + 4/5."], "Frame: “The whole is ___. The fraction is ___.”",
              "Bars: 3 full bars and 4/5 of a bar.", "Writing 3 + 4. Response: “4 what? 4 fifths.”", [tools_mx(3, 4, 5)], you=False),
        n_gen("We subtract fifths.", "Same denominator: 4 fifths − 1 fifth = 3 fifths, 3/5.", ["Both are fifths.", "4 − 1 = 3.", "Write 3/5."],
              "Frame: “4 fifths − 1 fifth = ___ fifths.”", "Shade 4 parts of a bar of 5, cross out 1.",
              "Writing 3/0. Response: “Fifths − fifths = fifths.”", [tools_fb(5, 4)], you=False,
              stuck="Gate: if this is not secure, run the TA pre-teach first."),
        n_gen("We change 1/4 to eighths.", "Each quarter splits into 2 eighths: × 2 top and bottom, 2/8.", ["8 = 4 × 2.", "× 2 top and bottom.", "Write 2/8."],
              "Frame: “1 quarter = ___ eighths.”", "Fraction strips: lay eighths under a quarter.", "Writing 1/8. Response: “Is 1/8 as big as 1/4?”",
              [tools_fl([4, 8])], you=False),
    ],
    "ido": [
        n_sub(M(2, 1, 3), (1, 12), you=False, say="“Thirds and twelfths: not the same size. 1/3 = 4/12.”", student="“2 4/12 − 1/12 = 2 3/12.”"),
        n_sub(M(2, 1, 3), 1, you=False, say="“We take a whole. Which part changes?”", student="“2 1/3 − 1 = 1 1/3. The fraction stays.”"),
        n_sub(M(1, 3, 4), (5, 8), you=False, say="“3/4 = 6/8. Is 6/8 enough to take 5/8? Yes.”", student="“1 6/8 − 5/8 = 1 1/8.”"),
    ],
    "wedo": [
        n_sub(M(3, 4, 5), 2, you=False),
        n_sub(M(2, 4, 5), (1, 5), you=False),
        n_sub(M(3, 1, 2), (3, 10), you=False),
        n_gen("We check Tiny's idea.", "We only take fourteenths, so the whole 2 stays: 5/14 − 4/14 = 1/14, answer 2 1/14. Changing to 33/14 works but is harder.",
              ["Look: we take a fraction.", "Keep the whole: 2.", "5/14 − 4/14 = 1/14.", "Write 2 1/14. Circle No."],
              "Frame: “Tiny is not right because ___.”", "Bars cut in 14: cross out 4 parts of the last bar.",
              "Circling Yes. Response: “Do we need to change the whole? Which part changes?”", [tools_fb(14, 33, 3)], you=False),
    ],
    "youdo": [
        n_sub(M(3, 2, 5), 1),
        n_sub(M(2, 3, 4), (1, 4)),
        n_gen("We find 4 5/6 − 2 and circle the answer.", "We take 2 wholes, so only the wholes change: 4 − 2 = 2. The 5/6 stays: 2 5/6.",
              ["Take the wholes: 4 − 2 = 2.", "Keep 5/6.", "Circle 2 5/6."], "Frame: “I subtract from the wholes. 5/6 stays.”",
              "Bars: 4 wholes and 5/6, cross out 2 whole bars.", "Circling 4 3/6 (took 2 from the numerator). Response: “Is 2 a whole or a sixth?”",
              [tools_mx(4, 5, 6)], tell="“Is it a whole or a fraction?”"),
        n_sub(M(3, 7, 10), (2, 5)),
        n_sub(M(3, 5, 6), (1, 3)),
        n_sub(M(5, 3, 4), (1, 8), intro="We find how much rice is left.", ell="Frame: “___ kg is left.” Point to “left”: subtract."),
        n_gen("We find how much ribbon is left after 2 cuts.", "2 steps: take the whole (4 5/8 − 1 = 3 5/8), then the fraction (3 5/8 − 3/8 = 3 2/8). The working grid holds both steps.",
              ["Read: start 4 5/8 m.", "Take 1 whole: 3 5/8.", "Take 3/8: 5/8 − 3/8 = 2/8.", "Write 3 2/8 m."],
              "Frame: “First ___. Then ___. ___ m is left.”", "Bars: 4 5/8 shaded; cross out 1 whole, then 3 eighths.",
              "Taking 1 3/8 from the fraction only. Response: “Step 1 is a whole. Step 2 is a fraction.”", [tools_mx(4, 5, 8), tools_fb(8, 37, 5)],
              tell="“Two steps. Do one at a time.”", reveals="Multi-step: whole, then fraction."),
        n_gen("We find the difference between 7 5/8 and 8.", "Count on from 7 5/8 to 8 in eighths: 6/8, 7/8, 8/8. That is 3 jumps, so the difference is 3/8.",
              ["Find 7 5/8 on the line.", "Count on to 8 in eighths.", "3 jumps: write 3/8."], "Frame: “From 7 5/8 to 8 is ___ eighths.”",
              "Count each tick with a finger from the dot to 8.", "Writing 5/8 (the part shaded). Response: “How far is it to 8?”",
              [{"k": "numberline", "from": 7, "to": 8, "den": 8, "marks": ["7 5/8"]}], tell="“Count on to the next whole.”",
              reveals="Finds a difference by counting on."),
    ],
    "exit": [
        n_sub(M(3, 4, 5), 2, you=False, reveals="Subtracts a whole and keeps the fraction."),
        n_sub(M(2, 2, 3), (1, 6), you=False, reveals="Changes thirds to sixths and keeps the whole (2 3/6 = 2 1/2)."),
    ],
})
