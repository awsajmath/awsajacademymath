"""G4 · Multiply a unit fraction by an integer. WRM Y5 Spring Block 2 (Fractions B) Step 1.
Sources: the step's teaching slides, worksheet (match repeated additions to multiplications, bar models, 3 × 1/8,
number lines to 2, answers as improper fractions and mixed numbers, the length of 5 bricks of 1/10 m, missing
numbers), TA pre-teach, true or false and its Guide D teaching guide (Curriculum Hub).
Core idea (Guide D): multiplying a unit fraction by an integer is repeated addition of the unit fraction: multiply the
numerator, the denominator stays the same (5 × 1/3 = 5/3 = 1 2/3). CCSS domain test (NF Q7, 4.NF.B.4): fraction ×
whole number with the answer as a mixed number (1/2 × 7 = 3 1/2; 3 × 5/8 = 1 7/8) is taught in I Do / We Do and
practised in You Do and the exit ticket. Pictures are our own: fraction bars, number lines with jumps, stacked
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
        dict(q=calc("6 × 9 ="), a="54", slide="6 × 9 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Find the time from 3:25 to 4:10.<p class="frame">{BOX} minutes</p>', a="45 minutes", slide="Find the time from 3:25 to 4:10.", strand="Time", when="last term"),
        dict(q=f'Find the perimeter.<div class="vis">{rect_sides("6 cm", "4 cm", W=240, H=120, fs=30)}</div><p class="frame">{BOX} cm</p>',
             a="20 cm", slide="Find the perimeter of a rectangle 6 cm by 4 cm.", strand="Measurement", when="last term"),
        dict(q=f'Round 3,684 to the nearest hundred.<p class="frame">{BOX}</p>', a="3,700",
             slide="Round 3,684 to the nearest hundred.", strand="Place value", when="last term"),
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
        dict(prompt="Circle Yes or No. Explain.", svg=BAR(10, 5, n=1, w=420, h=40),
             work='<p class="frame">1 brick is 1/10 m long. Maha says 5 bricks are 5/50 m long.</p>' + choices(["Yes", "No"]) + f'<div class="vis">{E("5", "×", (1, 10), "=", FBOX, "m")}</div>', a="No. 5 × 1/10 = 5/10 m. The denominator stays 10."),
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
             work=f'<div class="vis">{E("3", "×", (3, 4), "=", FBOX, "=", MBOX)}</div>', a="9/4 = 2 1/4"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 2 · Step 1 · Multiply a unit fraction by an integer"
L["guide_url"] = "https://drive.google.com/file/d/1qNjQGqOIzLMKShPbF9y76s1bb-jEFzQs/view"
L["guide"] = guide(
    one="Multiplying a unit fraction by an integer is adding the same unit fraction again and again: multiply the numerator, keep the denominator: “5 lots of 1 third is 5 thirds.”",
    dnm="only the numerator is multiplied: 5 × 1/10 = 5/10, never 5/50 (the parts stay tenths). An answer greater than 1 is written as a mixed number too: 5/3 = 1 2/3.",
    model="Fraction bars (one bar per whole), a number line with jumps of the unit fraction, then the stacked equation.",
    avoid="Multiplying the denominator. Saying “times makes bigger” as a rule. Leaving 15/8 without converting when asked for a mixed number.",
    strands=["multiply facts", "time", "perimeter", "rounding"],
    checks=["1/5 + 1/5 + 1/5 = 3/5.", "7/4 = 1 3/4.", "3 + 3 + 3 + 3 = 4 × 3."],
    gate="if repeated addition of a unit fraction is not secure, shade 1/5 three times on a bar first (instructional assistant pre-teach).",
    vocab=[("unit fraction", "a fraction with numerator 1, like 1/5"), ("integer", "a whole number, like 3"), ("product", "the answer when we multiply")],
    words=["“How many lots of 1 eighth?”", "“The parts stay eighths.”", "“Is the answer more than 1 whole?”", "“Write it as a mixed number.”"],
    routine="Say it in words (3 lots of 1 eighth), shade or jump it, write the addition, write the multiplication, convert if over 1.",
    route=["3 × 1/8 on a bar: 1/8 + 1/8 + 1/8 = 3/8.", "1/2 × 7 on bars: 7 halves = 7/2 = 3 1/2 (the factors can swap)."],
    ido_watch=["<b>3 × 1/8 = 3/24</b>: “Are the parts still eighths? Count the shaded parts.”", "<b>Stops at 5/3</b>: “How many wholes are in 5 thirds?”"],
    talk="Partner A says it in words (“3 lots of 5 eighths”), partner B writes the equation. Swap for the next one.",
    wedo_watch=["<b>Agrees with Maha (5/50)</b>: “5 bricks of 1 tenth: how many tenths?”", "<b>3 × 5/8 = 15/24</b>: “Count the shaded eighths on the bars.”"],
    stuck="Draw the bar for 1 unit fraction, then the same bar again for each lot; count the shaded parts.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and the Mixed numbers tool ready.",
    skip="Protect: unit fraction × integer with answers under 1, then improper to mixed. Leave 3 × 2/5 and the ribbon problem until this is secure.",
    exits=["5 × 1/3 = 5/3 = 1 2/3. Shows: multiplies the numerator, converts.", "3 × 3/4 = 9/4 = 2 1/4. Shows: the CCSS assessment format, non-unit fraction × whole number as a mixed number."],
    show="True or false: “4 × 1/9 = 4/36.” (False: 4 lots of 1 ninth is 4 ninths.)",
    stems="“___ lots of 1 ___ is ___ ___.” · “The denominator stays the same because the parts do not change.”",
    support="Fraction strips, the Mixed numbers tool, number lines to 3, multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "time", "perimeter", "rounding"],
                             "Multiplication chart for box 1; a clock for box 2; let students trace the 4 sides for box 3; a number line 3,600 to 3,700 for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will multiply a unit fraction by a whole number.",
    point="3 × 1/5 means 3 lots of 1 fifth: 1/5 + 1/5 + 1/5 = 3/5. The parts are still fifths, so only the numerator changes.",
    ell="Pre-teach unit fraction, integer, product. Read “3 × 1/5” as “3 lots of 1 fifth”. Frame: “___ lots of 1 fifth is ___ fifths.”",
    student="“3 lots of 1 fifth is 3 fifths.” Choral, partner, alone.",
    tier2="Fraction strips: lay down 1 fifth, then another, then another; count the fifths. Then write the equation.",
    watch="Students who multiply the denominator too (3/15). Response: “Are the parts still fifths?”")

NOTES = {
    "prereq": [
        N("We add 3 fifths.", "Same denominator: 1 + 1 + 1 = 3, so 3/5.", ["All the parts are fifths.", "Add the numerators: 3.", "Write 3/5."],
          "Frame: “1 fifth + 1 fifth + 1 fifth = ___ fifths.”", "Shade 1 fifth three times on a strip.", "Writing 3/15. Response: “Fifths + fifths make fifths.”",
          tools=[FB(5, 3)]),
        N("We write 7/4 as a mixed number.", "4 quarters make 1 whole; 3 quarters are left: 1 3/4.", ["Take 4 quarters: 1 whole.", "7 − 4 = 3 quarters left.", "Write 1 3/4."],
          "Frame: “7 quarters = ___ whole and ___ quarters.”", "Mixed numbers tool: 7 quarters.", "Writing 3/4. Response: “Where is the whole?”", tools=[MIXT(7, 4)]),
        N("We link adding and multiplying.", "4 lots of 3: 3 + 3 + 3 + 3 = 4 × 3.", ["Count the 3s: 4.", "4 lots of 3.", "Write 4."],
          "Frame: “___ lots of 3.”", "Count the 3s with a finger.", "Writing 12. Response: “How many 3s are added?”", tools=[{"k": "equalgroups", "groups": 4, "each": 3, "total": 12}],
          stuck="Gate: if repeated addition of a unit fraction is not secure, shade 1/5 three times on a bar first."),
    ],
    "ido": [
        N("We write 3 × 1/8 two ways.", "3 parts of 1 eighth are shaded: 1/8 + 1/8 + 1/8 = 3/8, and 3 × 1/8 = 3/8. The parts stay eighths.",
          ["Count the shaded eighths: 3.", "Write the addition: 3/8.", "3 lots of 1 eighth: 3 × 1/8.", "Write 3/8."],
          "Read “3 × 1/8” as “3 lots of 1 eighth”.", "Fraction strips: lay down 3 eighths.", "Writing 3/24. Response: “Are the parts still eighths?”",
          say="“3 lots of 1 eighth. How many eighths?”", student="“3 lots of 1 eighth is 3 eighths.”", tools=[FB(8, 3)]),
        N("We find 1/2 × 7.", "1/2 × 7 is the same as 7 × 1/2: 7 halves. 2 halves make 1, so 7/2 = 3 1/2 (a CCSS assessment format).",
          ["7 lots of 1 half: 7/2.", "Every 2 halves is 1 whole: 3 wholes.", "1 half is left.", "Write 3 1/2."],
          "Frame: “7 halves is ___ wholes and ___ half.”", "Count the full bars, then the half.", "Writing 7/14. Response: “Are the parts halves?”",
          say="“The order can swap: 1/2 × 7 = 7 × 1/2.”", student="“7 halves is 3 and 1 half.”", tools=[FB(2, 7, 4)]),
    ],
    "wedo": [
        N("We write 4 × 1/10.", "4 tenths are shaded: 4 × 1/10 = 4/10.", ["Count the shaded tenths: 4.", "4 lots of 1 tenth.", "Write 4/10."],
          "Partners: A says it in words, B writes it.", "Fraction strips: 4 tenths.", "Writing 4/40. Response: “Still tenths?”", tools=[FB(10, 4)]),
        N("We find 6 × 1/7.", "6 lots of 1 seventh is 6 sevenths.", ["Multiply the numerator: 6 × 1 = 6.", "Keep the denominator: 7.", "Write 6/7."],
          "Frame: “6 lots of 1 seventh is ___ sevenths.”", "Shade 6 sevenths on a strip.", "Writing 6/42. Response: “The parts do not change.”", tools=[FB(7, 6)]),
        N("We find 3 × 5/8.", "3 lots of 5 eighths is 15 eighths. 8 eighths make 1: 15/8 = 1 7/8 (a CCSS assessment format).",
          ["3 × 5 = 15 eighths: 15/8.", "Take 8 eighths: 1 whole.", "15 − 8 = 7 eighths left.", "Write 1 7/8."],
          "Frame: “3 lots of 5 eighths is ___ eighths.”", "Shade 5 eighths 3 times on 2 bars.", "Writing 15/24. Response: “Count the shaded eighths.”",
          tools=[FB(8, 15, 2), MIXT(15, 8)]),
        N("We check Maha's brick length.", "5 bricks of 1 tenth m is 5 tenths m: 5/10 m, not 5/50.",
          ["5 lots of 1 tenth.", "Multiply the numerator only: 5/10.", "Circle No.", "Explain: the parts stay tenths."],
          "Frame: “Maha is wrong because ___.”", "Shade 5 tenths on a strip.", "Agreeing with Maha. Response: “Did the parts change size?”", tools=[FB(10, 5)]),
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
        N("Use the number line for 6 × 1/4.", "★★ 6 jumps of 1 quarter: 6/4. 4 quarters make 1, so 1 2/4.",
          ["1. Count the hops: 6.", "2. Write 6/4.", "3. 4 quarters = 1 whole; 2 quarters left: 1 2/4."], "Frame: “6 quarters is ___ whole and ___ quarters.”",
          "Find 1 on the line.", "Writing 6/24. Response: “Each jump is 1 quarter.”", tell="“Look where the jumps pass 1.”", tools=[MIXT(6, 4)]),
        N("Circle the product of 7 × 1/3.", "★★ 7 lots of 1 third: 7/3 (an assessment format: circle 1 answer).",
          ["1. Multiply the numerator: 7.", "2. Keep the denominator: 3.", "3. Circle a) 7/3."], "Read each choice aloud.",
          "Shade 7 thirds on 3 bars.", "Circling 7/21. Response: “Did the parts change?”", tell="“Only 1 choice keeps thirds and 7 parts.”", tools=[FB(3, 7, 3)]),
        N("Find 1/2 × 9.", "★★ 9 halves: 9/2 = 4 1/2 (CCSS assessment format).", ["1. 9 lots of 1 half: 9/2.", "2. 8 halves = 4 wholes.", "3. 1 half left: 4 1/2."],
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
          "Fraction strips allowed; no prompting.", "Writing 5/15. Note it for tomorrow.", tools=[MIXT(5, 3)], reveals="Multiplies the numerator and converts."),
        N("Find 3 × 3/4.", "9/4 = 2 1/4.", ["3 × 3 = 9 quarters.", "Convert: 8 quarters = 2 wholes, 1 quarter left."], "Read the task aloud once.",
          "No prompting.", "Writing 9/12. Note it for tomorrow.", tools=[MIXT(9, 4)], reveals="CCSS assessment format: non-unit fraction × whole number as a mixed number."),
    ],
}


# ---- 26 Nov (QA qw7): Visual / concrete support card on every problem; warm-up wording and tools (pre-loaded)
from defs._yb18 import gd as _gdk


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


NLQ = lambda to, den: {"k": "numberline", "from": 0, "to": to, "den": den, "labels": "all"}
SUP = {
    "prereq": [
        S(["Take 3 strips of 1 fifth.", "Lay them on a whole strip in fifths.", "Count: 3 fifths."], ["Draw a bar in 5 equal parts.", "Shade 1 part, 3 times."],
          "“Fifths plus fifths make fifths.”", [FB(5, 3)]),
        S(["Take 7 quarter strips.", "Fill 1 whole strip with 4 quarters.", "3 quarters are left: 1 and 3 quarters."], ["Draw 2 bars in 4 parts.", "Shade 7 parts: 1 full bar and 3 parts."],
          "“4 quarters make 1 whole.”", [MIXT(7, 4), FB(4, 7, 2)]),
        S(["Make 4 groups of 3 counters.", "Count the groups: 4."], ["Draw 4 circles with 3 dots in each.", "4 lots of 3."],
          "“How many 3s? That is the number of lots.”", [{"k": "equalgroups", "groups": 4, "each": 3, "total": 12}]),
    ],
    "ido": [
        S(["Lay 3 strips of 1 eighth on a whole strip in eighths.", "Count: 3 eighths."], ["Draw a bar in 8 parts.", "Shade 1 part, 3 times. Write 3 eighths."],
          "“3 lots of 1 eighth is 3 eighths. The parts stay eighths.”", [FB(8, 3)]),
        S(["Take 7 half strips.", "Put 2 halves on each whole strip: 3 wholes.", "1 half is left: 3 and 1 half."], ["Draw 4 bars cut in half.", "Shade 7 halves: 3 full bars and 1 half."],
          "“2 halves make 1 whole.”", [FB(2, 7, 4), MIXT(7, 2)]),
    ],
    "wedo": [
        S(["Lay 4 strips of 1 tenth on a whole strip in tenths.", "Count: 4 tenths."], ["Draw a bar in 10 parts. Shade 4."],
          "“4 lots of 1 tenth is 4 tenths.”", [FB(10, 4)]),
        S(["Lay 6 strips of 1 seventh.", "Count: 6 sevenths."], ["Draw a bar in 7 parts. Shade 6."], "“6 lots of 1 seventh is 6 sevenths.”", [FB(7, 6)]),
        S(["Lay 5 eighths strips, 3 times: 15 eighths.", "Fill 1 whole with 8 eighths.", "7 eighths are left: 1 and 7 eighths."],
          ["Draw 2 bars in 8 parts.", "Shade 15 parts: 1 full bar and 7 parts."], "“8 eighths make 1 whole.”", [FB(8, 15, 2), MIXT(15, 8)]),
        S(["Use 5 tenth strips as 5 bricks.", "Lay them on a 1 m strip in tenths: 5 tenths.", "Put a fiftieths strip next to it: those parts are much smaller."],
          ["Draw a 1 m bar in 10 parts. Shade 5.", "Write 5 tenths of a meter."], "“The bricks are tenths. 5 of them is 5 tenths, not fiftieths.”", [FB(10, 5)]),
    ],
    "youdo": [
        S(["Lay 2 strips of 1 fifth.", "Count: 2 fifths."], ["Draw a bar in 5 parts. Shade 2."], "“2 lots of 1 fifth is 2 fifths.”", [FB(5, 2)]),
        S(["Lay 4 strips of 1 seventh.", "Count: 4 sevenths."], ["Draw a bar in 7 parts. Shade 4."], "“Each part is 1 seventh. 4 parts: 4 sevenths.”", [FB(7, 4)]),
        S(["Lay 1 ninth strips for each 1 ninth added.", "Count the strips: 4."], ["Draw a bar in 9 parts. Shade 1 part for each ninth added."],
          "“4 ninths added is 4 lots of 1 ninth.”", [FB(9, 4)]),
        S(["Jump a counter 1 quarter, 6 times on a 0 to 2 strip.", "It lands on 6 quarters, past 1.", "4 quarters = 1 whole; 2 quarters more."],
          ["Draw 2 bars in 4 parts. Shade 6 parts."], "“4 quarters make 1 whole.”", [NLQ(2, 4), MIXT(6, 4)]),
        S(["Lay 7 strips of 1 third on bars in thirds.", "Count: 7 thirds."], ["Draw 3 bars in 3 parts. Shade 7 parts."],
          "“The parts stay thirds. 7 thirds.”", [FB(3, 7, 3), MIXT(7, 3)]),
        S(["Take 9 half strips.", "Put 2 halves on each whole: 4 wholes.", "1 half is left: 4 and 1 half."], ["Draw 5 bars cut in half. Shade 9 halves."],
          "“2 halves make 1 whole.”", [FB(2, 9, 5), MIXT(9, 2)]),
        S(["Lay 2 fifths strips, 3 times: 6 fifths.", "Fill 1 whole with 5 fifths.", "1 fifth is left: 1 and 1 fifth."], ["Draw 2 bars in 5 parts. Shade 6 parts."],
          "“3 lots of 2 fifths is 6 fifths.”", [FB(5, 6, 2), MIXT(6, 5)]),
        S(["Cut 9 quarter-meter paper strips.", "Take away 5: 4 strips left.", "Lay the 4 strips end to end on a meter stick: 1 m."],
          ["Draw 9 small bars. Cross out 5.", "Draw a 1 m bar in 4 parts. Shade 4."], "“First find the pieces left. Then multiply.”", [FB(4, 4), {"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [5, "?"], "unit": "pieces", "answer": 4}]),
    ],
    "exit": [
        S(["Lay 5 strips of 1 third.", "Fill 1 whole with 3 thirds.", "2 thirds are left: 1 and 2 thirds."], ["Draw 2 bars in 3 parts. Shade 5 parts."],
          "“3 thirds make 1 whole.”", [FB(3, 5, 2), MIXT(5, 3)]),
        S(["Lay 3 quarters strips, 3 times: 9 quarters.", "Fill 2 wholes with 8 quarters.", "1 quarter is left: 2 and 1 quarter."], ["Draw 3 bars in 4 parts. Shade 9 parts."],
          "“4 quarters make 1 whole.”", [FB(4, 9, 3), MIXT(9, 4)]),
    ],
}
for _sec, _l in SUP.items():
    for _d, _s in zip(NOTES[_sec], _l): _d["support"] = _s
fin(L, NOTES)

L["warm4_guides"] = [
    _gdk(intro="In this box we multiply 6 × 9.", steps=["Find column 6 on the chart.", "Go down to row 9.", "Write 54."],
         point="6 × 9 is 6 groups of 9. 6 tens are 60; take away 6: 54.", ell="Frame: “6 times 9 is 54.”",
         tier2="Use 5 × 9 = 45, then add 9: 54.", watch="Writing 56 or 63. Response: “Count 6 groups of 9.”",
         tools=[{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}],
         support=S(["Make 6 rows of 9 counters.", "Count 5 rows: 45. Add the last row: 54."], ["Draw a 6 by 9 array.", "Split it after 5 rows: 45 + 9."],
                   "“6 nines is 5 nines and 1 more nine.”", [{"k": "array", "rows": 6, "cols": 9, "split": 5, "showTotal": True}])),
    _gdk(intro="In this box we find the time from 3:25 to 4:10.", steps=["3:25 to 4:00 is 35 minutes.", "4:00 to 4:10 is 10 minutes.", "35 + 10 = 45 minutes."],
         point="Jump to the next o'clock first, then on to the end time. Add the jumps.", ell="Frame: “From 3:25 to 4:10 is 45 minutes.”",
         tier2="Count on in 5s on the clock from 3:25.", watch="Writing 85 (4:10 − 3:25 as numbers). Response: “An hour has 60 minutes.”",
         tools=[{"k": "clock", "time": "3:25", "to": "4:10"}],
         support=S(["Set a clock to 3:25.", "Turn the minute hand to 4:00: 35 minutes.", "Turn on to 4:10: 10 more."], ["Draw a time line 3:25, 4:00, 4:10.", "Jumps: 35 and 10."],
                   "“Jump to the o'clock, then jump on.”", [{"k": "clock", "time": "3:25", "to": "4:10"}])),
    _gdk(intro="In this box we find the perimeter of a rectangle 6 cm by 4 cm.", steps=["Write the 4 sides: 6, 4, 6, 4.", "Add: 6 + 4 + 6 + 4 = 20.", "Write 20 cm."],
         point="Perimeter is the distance all the way around. A rectangle has 2 long sides and 2 short sides.", ell="Frame: “The perimeter is 20 cm.”",
         tier2="Trace the sides with a finger and say each length.", watch="Writing 10 (only 2 sides) or 24 (area). Response: “Go all the way around.”",
         tools=[{"k": "grid", "cols": 8, "rows": 6}],
         support=S(["Draw a 6 by 4 rectangle on cm grid paper.", "Count the cm along each side as you go around: 20."], ["Sketch the rectangle. Label every side: 6, 4, 6, 4."],
                   "“Perimeter: all the way around.”", [{"k": "grid", "cols": 8, "rows": 6}])),
    _gdk(intro="In this box we round 3,684 to the nearest hundred.", steps=["Find the hundreds before and after: 3,600 and 3,700.", "The middle is 3,650. 3,684 is past it.", "Write 3,700."],
         point="3,684 is between 3,600 and 3,700. It is closer to 3,700, so it rounds up.", ell="Frame: “3,684 is closer to 3,700.”",
         tier2="Mark 3,684 on the number line and look at the 2 ends.", watch="Writing 3,600 or 3,680. Response: “Nearest hundred: which hundred is closer?”",
         tools=[{"k": "numberline", "from": 3600, "to": 3700, "step": 10, "labels": "ends", "marks": [3650, 3684]}],
         support=S(["Build 3,684 with place value counters.", "Look at the tens: 8 tens. 5 tens or more, so it is closer to 3,700."],
                   ["Number line 3,600 to 3,700. Mark the middle, 3,650.", "Mark 3,684: it is on the 3,700 side."],
                   "“Closer to 3,700, so 3,684 rounds to 3,700.”",
                   [{"k": "numberline", "from": 3600, "to": 3700, "step": 10, "labels": "ends", "marks": [3650, 3684]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,684"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "clock", "time": "3:25", "to": "4:10"}, {"k": "timeline", "start": "3:25", "end": "4:10", "ticks": 5}],
        [{"k": "grid", "cols": 8, "rows": 6}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "areatiles", "cols": 8, "rows": 6}],
        [{"k": "numberline", "from": 3600, "to": 3700, "step": 10, "labels": "ends", "marks": [3650, 3684]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,684"}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5"}]}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 3}}],
        [{"k": "mixedfrac", "num": 7, "den": 4}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "labels": "ends", "marks": [{"at": "7/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 7, "bars": 2}],
        [{"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "numberline", "from": 3, "to": 6, "open": True, "jumps": [[3, 6, "+3"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 3], "answer": 6}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "3/8"}]}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 3}}],
        [{"k": "fractionbar", "den": 2, "shaded": 7, "bars": 4}, {"k": "numberline", "from": 0, "to": 4, "den": 2, "labels": "ends", "marks": [{"at": "7/2"}]}, {"k": "fractionstrips", "dens": [1, 2], "shade": {"2": 2}}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 10, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "4/10"}]}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 4}}],
        [{"k": "fractionbar", "den": 7, "shaded": 6}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "labels": "ends", "marks": [{"at": "6/7"}]}, {"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 6}}],
        [{"k": "fractionbar", "den": 8, "shaded": 15, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 8, "labels": "ends", "marks": [{"at": "15/8"}]}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 8}}],
        [{"k": "fractionbar", "den": 10, "shaded": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "5/10"}]}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 5}}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 5, "shaded": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "2/5"}]}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 2}}],
        [{"k": "fractionbar", "den": 7, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "labels": "ends", "marks": [{"at": "4/7"}]}, {"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 4}}],
        [{"k": "fractionbar", "den": 9, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "ends", "marks": [{"at": "4/9"}]}, {"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 4}}],
        [{"k": "mixedfrac", "num": 6, "den": 4}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "labels": "all"}, {"k": "fractionbar", "den": 4, "shaded": 6, "bars": 2}],
        [{"k": "fractionbar", "den": 3, "shaded": 7, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 3, "labels": "ends", "marks": [{"at": "7/3"}]}, {"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 3}}],
        [{"k": "mixedfrac", "num": 9, "den": 2}, {"k": "numberline", "from": 0, "to": 5, "den": 2, "labels": "ends", "marks": [{"at": "9/2"}]}, {"k": "fractionbar", "den": 2, "shaded": 9, "bars": 5}],
        [{"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "labels": "ends", "marks": [{"at": "6/5"}]}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}],
        [{"k": "fractionbar", "den": 4, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "4/4"}]}, {"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [5, "?"], "unit": "pieces", "answer": 4}],
    ],
    "exit": [
        [{"k": "mixedfrac", "num": 5, "den": 3}, {"k": "numberline", "from": 0, "to": 2, "den": 3, "labels": "ends", "marks": [{"at": "5/3"}]}, {"k": "fractionbar", "den": 3, "shaded": 5, "bars": 2}],
        [{"k": "mixedfrac", "num": 9, "den": 4}, {"k": "numberline", "from": 0, "to": 3, "den": 4, "labels": "ends", "marks": [{"at": "9/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 9, "split": 5, "showTotal": True}, {"k": "array", "rows": 6, "cols": 9, "split": 5, "showTotal": True}),
        ({"k": "clock", "time": "3:25", "to": "4:10"}, [{"k": "timeline", "start": "3:25", "end": "4:10", "ticks": 5}, {"k": "clock", "time": "3:25", "to": "4:10"}]),
        ({"k": "grid", "cols": 8, "rows": 6}, {"k": "areatiles", "cols": 8, "rows": 6}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,684"}, {"k": "numberline", "from": 3600, "to": 3700, "step": 10, "labels": "ends", "marks": [3650, 3684]}),
    ],
    "prereq": [
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 3}}, {"k": "fractionbar", "den": 5, "shaded": 3}], {"k": "fractionbar", "den": 5, "shaded": 3}),
        ([{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, {"k": "fractionbar", "den": 4, "shaded": 7, "bars": 2}], {"k": "fractionbar", "den": 4, "shaded": 7, "bars": 2}),
        ([{"k": "sharemat", "total": 12, "groups": 4, "mode": "share", "answer": 3}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}], {"k": "array", "rows": 4, "cols": 3, "showTotal": True}),
    ],
    "ido": [
        ([{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 3}}, {"k": "fractionbar", "den": 8, "shaded": 3}], {"k": "fractionbar", "den": 8, "shaded": 3}),
        ([{"k": "fractionstrips", "dens": [1, 2], "shade": {"2": 2}}, {"k": "fractionbar", "den": 2, "shaded": 7, "bars": 4}], {"k": "fractionbar", "den": 2, "shaded": 7, "bars": 4}),
    ],
    "wedo": [
        ([{"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 4}}, {"k": "fractionbar", "den": 10, "shaded": 4}], {"k": "fractionbar", "den": 10, "shaded": 4}),
        ([{"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 6}}, {"k": "fractionbar", "den": 7, "shaded": 6}], {"k": "fractionbar", "den": 7, "shaded": 6}),
        ([{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 8}}, {"k": "fractionbar", "den": 8, "shaded": 15, "bars": 2}], {"k": "fractionbar", "den": 8, "shaded": 15, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 5}}, {"k": "fractionbar", "den": 10, "shaded": 5}], {"k": "fractionbar", "den": 10, "shaded": 5}),
    ],
    "youdo": [
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 2}}, {"k": "fractionbar", "den": 5, "shaded": 2}], {"k": "fractionbar", "den": 5, "shaded": 2}),
        ([{"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 4}}, {"k": "fractionbar", "den": 7, "shaded": 4}], {"k": "fractionbar", "den": 7, "shaded": 4}),
        ([{"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 4}}, {"k": "fractionbar", "den": 9, "shaded": 4}], {"k": "fractionbar", "den": 9, "shaded": 4}),
        ({"k": "numberline", "from": 0, "to": 2, "den": 4, "labels": "all"}, {"k": "fractionbar", "den": 4, "shaded": 6, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 3}}, {"k": "fractionbar", "den": 3, "shaded": 7, "bars": 3}], {"k": "fractionbar", "den": 3, "shaded": 7, "bars": 3}),
        ([{"k": "fractionstrips", "dens": [1, 2], "shade": {"2": 2}}, {"k": "fractionbar", "den": 2, "shaded": 9, "bars": 5}], {"k": "fractionbar", "den": 2, "shaded": 9, "bars": 5}),
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}], {"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, {"k": "fractionbar", "den": 4, "shaded": 4}], {"k": "fractionbar", "den": 4, "shaded": 4}),
    ],
    "exit": [
        ([{"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 3}}, {"k": "fractionbar", "den": 3, "shaded": 5, "bars": 2}], {"k": "fractionbar", "den": 3, "shaded": 5, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, {"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3}], {"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3}),
    ],
})
# ---- end best tools ----
