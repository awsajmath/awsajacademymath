"""G4 · Multiply a unit fraction by an integer. WRM Y5 Spring Block 2 (Fractions B) Step 1.
Sources: the step's teaching slides, worksheet (match repeated additions to multiplications, bar models, 3 × 1/8,
number lines to 2, answers as improper fractions and mixed numbers, the length of 5 bricks of 1/10 m, missing
numbers), TA pre-teach, true or false and its Guide D teaching guide (Curriculum Hub).
Core idea (Guide D): multiplying a unit fraction by an integer is repeated addition of the unit fraction: multiply the
numerator, the denominator stays the same (5 × 1/3 = 5/3 = 1 2/3). CCSS domain test (NF Q7, 4.NF.B.4): fraction ×
whole number with the answer as a mixed number (1/2 × 7 = 3 1/2; 3 × 5/8 = 1 7/8) is taught in I Do / We Do and
practised in You Do and the exit ticket. Pictures are our own: fraction bars, number lines with hops, stacked
equations. Year build yb35."""
from defs._yb35 import (BOX, choices, fin, N, guide, learn_guide, warm_guide, calc, bigs, mc, FB, MIXT, sf, mx)
from defs._yb20 import fnl
from defs._g4_fractions import barsm
from defs._g4_fractions_b import xeq, col
from defs._cc_b5 import rect_sides

E = lambda *it, fs=36: xeq(list(it), fs=fs)
FBOX = (None, None)
MBOX = ("m", None, None, None)
BAR = lambda d, k, n=None, w=420, h=46: barsm(d, k, n=n, w=w, h=h)
HOPS = lambda d, k, hi: fnl(d, hi=hi, labels="ends", hops=[(i, i + 1) for i in range(k)], hop_label=(1, d), w=520)

L = dict(
    id="G4_Multiply_a_unit_fraction_by_an_integer", warm_h=30, check_h=48,
    tools=["fractionbar", "mixedfrac", "numberline", "multchart"],
    grade="Grade 4",
    title="Multiply a unit fraction by an integer",
    ican="I can multiply a unit fraction by a whole number.",
    ccss="4.NF.B.4",
    wrm="WRM Year 5 · Spring Block 2 · Step 1",
    student_intro="In this lesson we will multiply a unit fraction by a whole number. We add the same fraction again and again.",
    warm4=[
        dict(q=calc("8 × 7 ="), a="56", slide="8 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Complete.<div class="vis">{E((2, 9), "+", (5, 9), "=", FBOX, fs=40)}</div>', a="7/9", slide="2/9 + 5/9 = ___", strand="Fractions", when="last month"),
        dict(q=f'Find the perimeter.<div class="vis">{rect_sides("6 cm", "4 cm", W=240, H=120, fs=30)}</div><p class="frame">{BOX} cm</p>',
             a="20 cm", slide="Find the perimeter of a rectangle 6 cm by 4 cm.", strand="Measurement", when="last term"),
        dict(q=f'Write 11/4 as a mixed number.<div class="vis">{E((11, 4), "=", MBOX, fs=40)}</div>', a="2 3/4",
             slide="Write 11/4 as a mixed number.", strand="Fractions", when="last week"),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{E((1, 5), "+", (1, 5), "+", (1, 5), "=", FBOX, fs=38)}</div>', a="3/5", slide="1/5 + 1/5 + 1/5 = ___"),
        dict(q=f'Write 7/4 as a mixed number.<div class="vis">{E((7, 4), "=", MBOX, fs=40)}</div>', a="1 3/4", slide="Write 7/4 as a mixed number."),
        dict(q=f'Complete.{bigs("3 + 3 + 3 + 3 = " + BOX + " × 3")}', a="4", slide="3 + 3 + 3 + 3 = ___ × 3"),
    ],
    intro=dict(
        vocab=[("unit fraction", "a fraction with numerator 1, like 1/5"), ("integer", "a whole number, like 3"),
               ("product", "the answer when we multiply")],
        svg=col(BAR(5, 3, n=1, w=400), E((1, 5), "+", (1, 5), "+", (1, 5), "=", "3", "×", (1, 5), "=", (3, 5), fs=36), gap=12),
        rule="Multiply the numerator by the integer. The denominator stays the same.",
        stem="___ lots of 1 fifth is ___ fifths.",
    ),
    ido=[
        dict(prompt="Write the addition and the multiplication.", svg=BAR(8, 3, n=1),
             work=f'<div class="vis">{col(E((1, 8), "+", (1, 8), "+", (1, 8), "=", FBOX), E("3", "×", (1, 8), "=", FBOX), gap=6)}</div>',
             a="1/8 + 1/8 + 1/8 = 3/8. 3 × 1/8 = 3/8."),
        dict(prompt="Use the bars. Write the answer 2 ways.", svg=BAR(2, 7, w=300, h=38),
             work=f'<div class="vis">{E((1, 2), "×", "7", "=", FBOX, "=", MBOX)}</div>', a="7/2 = 3 1/2"),
    ],
    wedo=[
        dict(prompt="Write the multiplication.", svg=BAR(10, 4, n=1),
             work=f'<div class="vis">{E("4", "×", (1, 10), "=", FBOX)}</div>', a="4/10"),
        dict(prompt="Find the product.", svg="", work=f'<div class="vis">{E("6", "×", (1, 7), "=", FBOX)}</div>', a="6/7"),
        dict(prompt="Write the answer 2 ways.", svg=BAR(8, 15, w=420, h=40),
             work=f'<div class="vis">{E("3", "×", (5, 8), "=", FBOX, "=", MBOX)}</div>', a="15/8 = 1 7/8"),
        dict(prompt="Is Tiny right? Explain why.", svg=BAR(10, 5, n=1, w=420, h=40),
             work='<p class="frame">1 brick is 1/10 m long. Tiny says 5 bricks are 5/50 m long.</p>' + choices(["Yes", "No"]) + f'<div class="vis">{E("5", "×", (1, 10), "=", FBOX, "m")}</div>', a="No. 5 × 1/10 = 5/10 m. The denominator stays 10."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the product.", svg="", work=f'<div class="vis">{E("2", "×", (1, 5), "=", FBOX)}</div>', a="2/5"),
        dict(stars=1, prompt="Write the multiplication.", svg=BAR(7, 4, n=1),
             work=f'<div class="vis">{E("4", "×", (1, 7), "=", FBOX)}</div>', a="4/7"),
        dict(stars=1, prompt="Complete.", svg="",
             work=f'<div class="vis">{col(E((1, 9), "+", (1, 9), "+", (1, 9), "+", (1, 9), "=", "box", "×", (1, 9), fs=38))}</div>', a="4"),
        dict(stars=2, prompt="Use the number line. Write the answer 2 ways.", svg=HOPS(4, 6, 2),
             work=f'<div class="vis">{E("6", "×", (1, 4), "=", FBOX, "=", MBOX)}</div>', a="6/4 = 1 2/4"),
        dict(stars=2, prompt="Circle the answer.", svg=E("7", "×", (1, 3), "=", "?"), work=mc(["7/3", "7/21", "1/21", "8/3"]), a="a) 7/3 (= 2 1/3)"),
        dict(stars=2, prompt="Write the answer 2 ways.", svg="", work=f'<div class="vis">{E((1, 2), "×", "9", "=", FBOX, "=", MBOX)}</div>', a="9/2 = 4 1/2"),
        dict(stars=3, prompt="Find the product. Write it as a mixed number.", svg="",
             work=f'<div class="vis">{E("3", "×", (2, 5), "=", FBOX, "=", MBOX)}</div>', a="6/5 = 1 1/5"),
        dict(stars=3, prompt="A piece of ribbon is 1 quarter of a meter long. Sara has 9 pieces. Sara uses 5 pieces. How long are the pieces left in total?",
             svg="", work=True, a="9 − 5 = 4 pieces. 4 × 1/4 = 4/4 = 1 m."),
    ],
    exit=[
        dict(prompt="Write the answer as an improper fraction and as a mixed number.", svg="",
             work=f'<div class="vis">{E("5", "×", (1, 3), "=", FBOX, "=", MBOX)}</div>', a="5/3 = 1 2/3"),
        dict(prompt="Write the answer as a mixed number.", svg="",
             work=f'<div class="vis">{E("3", "×", (5, 8), "=", FBOX, "=", MBOX)}</div>', a="15/8 = 1 7/8"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 2 · Step 1 · Multiply a unit fraction by an integer"
L["guide_url"] = "https://drive.google.com/file/d/1qNjQGqOIzLMKShPbF9y76s1bb-jEFzQs/view"
L["guide"] = guide(
    one="Multiplying a unit fraction by an integer is adding the same unit fraction again and again: multiply the numerator, keep the denominator: “5 lots of 1 third is 5 thirds.”",
    dnm="only the numerator is multiplied: 5 × 1/10 = 5/10, never 5/50 (the parts stay tenths). An answer greater than 1 is written as a mixed number too: 5/3 = 1 2/3.",
    model="Fraction bars (one bar per whole), a number line with hops of the unit fraction, then the stacked equation.",
    avoid="Multiplying the denominator. Saying “times makes bigger” as a rule. Leaving 15/8 without converting when asked for a mixed number.",
    strands=["multiply facts", "add fractions", "perimeter", "improper to mixed numbers"],
    checks=["1/5 + 1/5 + 1/5 = 3/5.", "7/4 = 1 3/4.", "3 + 3 + 3 + 3 = 4 × 3."],
    gate="if repeated addition of a unit fraction is not secure, shade 1/5 three times on a bar first (TA pre-teach).",
    vocab=[("unit fraction", "a fraction with numerator 1, like 1/5"), ("integer", "a whole number, like 3"), ("product", "the answer when we multiply")],
    words=["“How many lots of 1 eighth?”", "“The parts stay eighths.”", "“Is the answer more than 1 whole?”", "“Write it as a mixed number.”"],
    routine="Say it in words (3 lots of 1 eighth), shade or hop it, write the addition, write the multiplication, convert if over 1.",
    route=["3 × 1/8 on a bar: 1/8 + 1/8 + 1/8 = 3/8.", "1/2 × 7 on bars: 7 halves = 7/2 = 3 1/2 (the factors can swap)."],
    ido_watch=["<b>3 × 1/8 = 3/24</b>: “Are the parts still eighths? Count the shaded parts.”", "<b>Stops at 5/3</b>: “How many wholes are in 5 thirds?”"],
    talk="Partner A says it in words (“3 lots of 5 eighths”), partner B writes the equation. Swap for the next one.",
    wedo_watch=["<b>Agrees with Tiny (5/50)</b>: “5 bricks of 1 tenth: how many tenths?”", "<b>3 × 5/8 = 15/24</b>: “Count the shaded eighths on the bars.”"],
    stuck="Draw the bar for 1 unit fraction, then the same bar again for each lot; count the shaded parts.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and the Mixed numbers tool ready.",
    skip="Protect: unit fraction × integer with answers under 1, then improper to mixed. Leave 3 × 2/5 and the ribbon problem until this is secure.",
    exits=["5 × 1/3 = 5/3 = 1 2/3. Shows: multiplies the numerator, converts.", "3 × 5/8 = 15/8 = 1 7/8. Shows: the CCSS test format, non-unit fraction × whole number as a mixed number."],
    show="True or false: “4 × 1/9 = 4/36.” (False: 4 lots of 1 ninth is 4 ninths.)",
    stems="“___ lots of 1 ___ is ___ ___.” · “The denominator stays the same because the parts do not change.”",
    support="Fraction strips, the Mixed numbers tool, number lines to 3, multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "add fractions", "perimeter", "improper to mixed numbers"],
                             "Multiplication chart for box 1; fraction strips for boxes 2 and 4; let students trace the 4 sides for box 3.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will multiply a unit fraction by a whole number.",
    point="3 × 1/5 means 3 lots of 1 fifth: 1/5 + 1/5 + 1/5 = 3/5. The parts are still fifths, so only the numerator changes.",
    ell="Pre-teach unit fraction, integer, product. Read “3 × 1/5” as “3 lots of 1 fifth”. Frame: “___ lots of 1 fifth is ___ fifths.”",
    student="“3 lots of 1 fifth is 3 fifths.” Choral, partner, alone.",
    tier2="Fraction strips: lay down 1 fifth, then another, then another; count the fifths. Then write the equation.",
    watch="Students who multiply the denominator too (3/15). Response: “Are the parts still fifths?”")

fin(L, {
    "prereq": [
        N("We add 3 fifths.", "Same denominator: 1 + 1 + 1 = 3, so 3/5.", ["All the parts are fifths.", "Add the numerators: 3.", "Write 3/5."],
          "Frame: “1 fifth + 1 fifth + 1 fifth = ___ fifths.”", "Shade 1 fifth three times on a strip.", "Writing 3/15. Response: “Fifths + fifths make fifths.”",
          tools=[FB(5, 3)]),
        N("We write 7/4 as a mixed number.", "4 quarters make 1 whole; 3 quarters are left: 1 3/4.", ["Take 4 quarters: 1 whole.", "7 − 4 = 3 quarters left.", "Write 1 3/4."],
          "Frame: “7 quarters = ___ whole and ___ quarters.”", "Mixed numbers tool: 7 quarters.", "Writing 3/4. Response: “Where is the whole?”", tools=[MIXT(7, 4)]),
        N("We link adding and multiplying.", "4 lots of 3: 3 + 3 + 3 + 3 = 4 × 3.", ["Count the 3s: 4.", "4 lots of 3.", "Write 4."],
          "Frame: “___ lots of 3.”", "Count the 3s with a finger.", "Writing 12. Response: “How many 3s are added?”",
          stuck="Gate: if repeated addition of a unit fraction is not secure, shade 1/5 three times on a bar first."),
    ],
    "ido": [
        N("We write 3 × 1/8 two ways.", "3 parts of 1 eighth are shaded: 1/8 + 1/8 + 1/8 = 3/8, and 3 × 1/8 = 3/8. The parts stay eighths.",
          ["Count the shaded eighths: 3.", "Write the addition: 3/8.", "3 lots of 1 eighth: 3 × 1/8.", "Write 3/8."],
          "Read “3 × 1/8” as “3 lots of 1 eighth”.", "Fraction strips: lay down 3 eighths.", "Writing 3/24. Response: “Are the parts still eighths?”",
          say="“3 lots of 1 eighth. How many eighths?”", student="“3 lots of 1 eighth is 3 eighths.”", tools=[FB(8, 3)]),
        N("We find 1/2 × 7.", "1/2 × 7 is the same as 7 × 1/2: 7 halves. 2 halves make 1, so 7/2 = 3 1/2 (a CCSS test format).",
          ["7 lots of 1 half: 7/2.", "Every 2 halves is 1 whole: 3 wholes.", "1 half is left.", "Write 3 1/2."],
          "Frame: “7 halves is ___ wholes and ___ half.”", "Count the full bars, then the half.", "Writing 7/14. Response: “Are the parts halves?”",
          say="“The order can swap: 1/2 × 7 = 7 × 1/2.”", student="“7 halves is 3 and 1 half.”", tools=[FB(2, 7, 4)]),
    ],
    "wedo": [
        N("We write 4 × 1/10.", "4 tenths are shaded: 4 × 1/10 = 4/10.", ["Count the shaded tenths: 4.", "4 lots of 1 tenth.", "Write 4/10."],
          "Partners: A says it in words, B writes it.", "Fraction strips: 4 tenths.", "Writing 4/40. Response: “Still tenths?”", tools=[FB(10, 4)]),
        N("We find 6 × 1/7.", "6 lots of 1 seventh is 6 sevenths.", ["Multiply the numerator: 6 × 1 = 6.", "Keep the denominator: 7.", "Write 6/7."],
          "Frame: “6 lots of 1 seventh is ___ sevenths.”", "Shade 6 sevenths on a strip.", "Writing 6/42. Response: “The parts do not change.”", tools=[FB(7, 6)]),
        N("We find 3 × 5/8.", "3 lots of 5 eighths is 15 eighths. 8 eighths make 1: 15/8 = 1 7/8 (a CCSS test format).",
          ["3 × 5 = 15 eighths: 15/8.", "Take 8 eighths: 1 whole.", "15 − 8 = 7 eighths left.", "Write 1 7/8."],
          "Frame: “3 lots of 5 eighths is ___ eighths.”", "Shade 5 eighths 3 times on 2 bars.", "Writing 15/24. Response: “Count the shaded eighths.”",
          tools=[FB(8, 15, 2), MIXT(15, 8)]),
        N("We check Tiny's brick length.", "5 bricks of 1 tenth m is 5 tenths m: 5/10 m, not 5/50.",
          ["5 lots of 1 tenth.", "Multiply the numerator only: 5/10.", "Circle No.", "Explain: the parts stay tenths."],
          "Frame: “Tiny is wrong because ___.”", "Shade 5 tenths on a strip.", "Agreeing with Tiny. Response: “Did the parts change size?”", tools=[FB(10, 5)]),
    ],
    "youdo": [
        N("Find 2 × 1/5.", "2 lots of 1 fifth: 2/5.", ["1. Multiply the numerator: 2.", "2. Keep the denominator: 5.", "3. Write 2/5."],
          "Frame: “2 lots of 1 fifth is ___ fifths.”", "Shade 2 fifths.", "Writing 2/10. Response: “Still fifths?”",
          tell="“The denominator stays the same.”", tools=[FB(5, 2)]),
        N("Write the multiplication for the bar.", "4 sevenths shaded: 4 × 1/7 = 4/7.", ["1. Count the shaded parts: 4.", "2. Each is 1/7.", "3. Write 4/7."],
          "Frame: “4 lots of 1 seventh.”", "Touch and count.", "Writing 4/28. Response: “What size is each part?”",
          tell="“Count the shaded parts.”", tools=[FB(7, 4)]),
        N("Match the addition to the multiplication.", "4 ninths are added: 4 × 1/9.", ["1. Count the ninths: 4.", "2. Write 4."],
          "Frame: “4 lots of 1 ninth.”", "Point to each 1/9.", "Writing 9. Response: “How many ninths are added?”",
          tell="“Count how many ninths are added.”", tools=[FB(9, 4)]),
        N("Use the number line for 6 × 1/4.", "★★ 6 hops of 1 quarter: 6/4. 4 quarters make 1, so 1 2/4.",
          ["1. Count the hops: 6.", "2. Write 6/4.", "3. 4 quarters = 1 whole; 2 quarters left: 1 2/4."], "Frame: “6 quarters is ___ whole and ___ quarters.”",
          "Find 1 on the line.", "Writing 6/24. Response: “Each hop is 1 quarter.”", tell="“Look where the hops pass 1.”", tools=[MIXT(6, 4)]),
        N("Circle the product of 7 × 1/3.", "★★ 7 lots of 1 third: 7/3 (a test format: circle 1 answer).",
          ["1. Multiply the numerator: 7.", "2. Keep the denominator: 3.", "3. Circle a) 7/3."], "Read each choice aloud.",
          "Shade 7 thirds on 3 bars.", "Circling 7/21. Response: “Did the parts change?”", tell="“Only 1 choice keeps thirds and 7 parts.”", tools=[FB(3, 7, 3)]),
        N("Find 1/2 × 9.", "★★ 9 halves: 9/2 = 4 1/2 (CCSS test format).", ["1. 9 lots of 1 half: 9/2.", "2. 8 halves = 4 wholes.", "3. 1 half left: 4 1/2."],
          "Frame: “9 halves is ___ wholes and ___ half.”", "Count halves on bars.", "Writing 9/18. Response: “Still halves?”",
          tell="“Write the mixed number on the grid.”", tools=[MIXT(9, 2)]),
        N("Find 3 × 2/5.", "★★★ 3 lots of 2 fifths is 6 fifths: 6/5 = 1 1/5.", ["1. 3 × 2 = 6 fifths.", "2. 5 fifths = 1 whole.", "3. 1 fifth left: 1 1/5."],
          "Frame: “3 lots of 2 fifths is ___ fifths.”", "Shade 2 fifths 3 times.", "Writing 6/15. Response: “Count fifths.”",
          tell="“Multiply the numerator only.”", reveals="Non-unit fraction × whole number. Skip if overloaded.", tools=[FB(5, 6, 2), MIXT(6, 5)]),
        N("Find the length of the ribbon left.", "★★★ 2 steps: 9 − 5 = 4 pieces, then 4 × 1/4 = 4/4 = 1 m.",
          ["1. Find the pieces left: 9 − 5 = 4.", "2. Multiply: 4 × 1/4 = 4/4.", "3. 4/4 = 1 whole: 1 m."],
          "Pre-teach “pieces left”. Frame: “___ pieces are left. They are ___ m.”", "Draw 9 quarter pieces; cross out 5.",
          "Finding 9 × 1/4. Response: “How many pieces are left?”", tell="“Work on the grid: step 1, then step 2.”",
          reveals="Multi-step problem. Skip if overloaded.", tools=[FB(4, 4)]),
    ],
    "exit": [
        N("Find 5 × 1/3 two ways.", "5/3 = 1 2/3.", ["Multiply the numerator.", "Convert to a mixed number."], "Read the task aloud once.",
          "Fraction strips allowed; no prompting.", "Writing 5/15. Note it for tomorrow.", reveals="Multiplies the numerator and converts."),
        N("Find 3 × 5/8.", "15/8 = 1 7/8.", ["3 × 5 = 15 eighths.", "Convert."], "Read the task aloud once.",
          "No prompting.", "Writing 15/24. Note it for tomorrow.", reveals="CCSS test format: non-unit fraction × whole number as a mixed number."),
    ],
})
