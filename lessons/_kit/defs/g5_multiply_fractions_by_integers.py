"""G5 · Multiply fractions by integers. WRM Y6 Autumn Block 4 (Fractions B) Step 1.
Sources: the step's teaching slides, worksheet (2/5 × 4 on bars, patterns in 1/3 × 1 to 6, 2 2/5 × 3 on bars, match
the calculations, answers in simplest form, missing numbers, Tommy's dog food, towers of gray and red blocks), TA
pre-teach, true or false and its Guide D teaching guide (Curriculum Hub).
Core idea (Guide D): fraction × integer is repeated addition: multiply the numerator, keep the denominator, then
simplify or write a mixed number (2/5 × 4 = 8/5 = 1 3/5). A mixed number × integer: partition, multiply the whole and
the fraction, recombine (2 1/5 × 3 = 6 + 3/5 = 6 3/5). Fraction × fraction is the next step. Pictures are our own:
fraction bars, stacked equations, word problems drawn with stacked fractions. Year build yb35."""
from defs._yb35 import (BOX, choices, fin, N, guide, learn_guide, warm_guide, calc, bigs, mc, FB, MIXT, story)
from defs._g4_fractions import barsm
from defs._g4_fractions_b import xeq, col

E = lambda *it, fs=36: xeq(list(it), fs=fs)
V = lambda *it, fs=36: f'<div class="vis">{E(*it, fs=fs)}</div>'
FB_ = (None, None)
MB = ("m", None, None, None)
BAR = lambda d, k, n=None, w=420, h=42: barsm(d, k, n=n, w=w, h=h)
PART = lambda w, n, d, k: f'<div class="vis">{col(E(str(w), "×", str(k), "=", "box"), E((n, d), "×", str(k), "=", FB_), E(("m", w, n, d), "×", str(k), "=", MB), gap=4)}</div>'

L = dict(
    id="G5_Multiply_fractions_by_integers", warm_h=30, check_h=48,
    tools=["fractionbar", "mixedfrac", "multchart", "grid"],
    grade="Grade 5",
    title="Multiply fractions by integers",
    ican="I can multiply a fraction or a mixed number by a whole number.",
    ccss="5.NF.B.4",
    wrm="WRM Year 6 · Autumn Block 4 · Step 1",
    student_intro="In this lesson we will multiply fractions by whole numbers. We multiply the numerator. The denominator stays the same.",
    warm4=[
        dict(q=calc("6 × 8 ="), a="48", slide="6 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write in simplest form.{V((9, 12), "=", FB_, fs=40)}', a="3/4", slide="Write 9/12 in simplest form.", strand="Fractions", when="last month"),
        dict(q=calc("3.45 + 1.2 ="), a="4.65", slide="3.45 + 1.2 = ___", strand="Decimals", when="last term", calc=True),
        dict(q=f'Complete.{V((3, 4), "+", (1, 8), "=", FB_, fs=40)}', a="7/8", slide="3/4 + 1/8 = ___", strand="Fractions", when="last week"),
    ],
    prereq=[
        dict(q=f'Complete.{V((2, 7), "+", (2, 7), "+", (2, 7), "=", FB_, fs=34)}', a="6/7", slide="2/7 + 2/7 + 2/7 = ___"),
        dict(q=f'Write as a mixed number.{V((13, 5), "=", MB, fs=40)}', a="2 3/5", slide="Write 13/5 as a mixed number."),
        dict(q=f'Complete.{V("4", "×", (1, 6), "=", FB_, fs=40)}', a="4/6", slide="4 × 1/6 = ___"),
    ],
    intro=dict(
        vocab=[("integer", "a whole number, like 4"), ("mixed number", "a whole number and a fraction: 1 3/5"),
               ("simplest form", "the numerator and denominator cannot be divided by the same number")],
        svg=col(BAR(5, 8, w=380, h=38), E((2, 5), "×", "4", "=", (8, 5), "=", ("m", 1, 3, 5), fs=34), gap=10),
        rule="Multiply the numerator by the integer. Keep the denominator. Then simplify or write a mixed number.",
        stem="___ lots of ___ fifths is ___ fifths.",
    ),
    ido=[
        dict(prompt="Use the bars. Write the answer 2 ways.", svg=BAR(5, 8),
             work=V((2, 5), "×", "4", "=", FB_, "=", MB), a="8/5 = 1 3/5"),
        dict(prompt="Partition the mixed number. Multiply each part.", svg=BAR(5, 11, n=3, w=360, h=34),
             work=PART(2, 1, 5, 3), a="2 × 3 = 6; 1/5 × 3 = 3/5; 2 1/5 × 3 = 6 3/5"),
    ],
    wedo=[
        dict(prompt="Write the answer as a mixed number in simplest form.", svg="",
             work=V((3, 4), "×", "2", "=", FB_, "=", MB), a="6/4 = 1 2/4 = 1 1/2"),
        dict(prompt="Write the answer as a mixed number in simplest form.", svg="",
             work=V((5, 12), "×", "4", "=", FB_, "=", MB), a="20/12 = 1 8/12 = 1 2/3"),
        dict(prompt="Partition the mixed number. Multiply each part.", svg="",
             work=PART(1, 1, 2, 3), a="1 × 3 = 3; 1/2 × 3 = 3/2 = 1 1/2; 1 1/2 × 3 = 4 1/2"),
        dict(prompt="How many tins does the dog eat in 4 weeks?", svg=story(["A dog eats", ("m", 3, 1, 2)], ["tins of food a week."], fs=34),
             work=True, a="3 × 4 = 12; 1/2 × 4 = 2; 12 + 2 = 14 tins"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the product.", svg="", work=V((2, 7), "×", "3", "=", FB_), a="6/7"),
        dict(stars=1, prompt="Use the bars. Write the answer 2 ways.", svg=BAR(5, 6, w=380, h=38),
             work=V((3, 5), "×", "2", "=", FB_, "=", MB), a="6/5 = 1 1/5"),
        dict(stars=1, prompt="Find the product.", svg="", work=V("4", "×", (2, 9), "=", FB_), a="8/9"),
        dict(stars=2, prompt="Circle the answer.", svg=E((3, 4), "×", "6", "=", "?"), work=mc(["4 1/2", "3/24", "18/24", "3 1/4"]),
             a="a) 4 1/2 (18/4 = 4 2/4 = 4 1/2)"),
        dict(stars=2, prompt="Partition the mixed number. Multiply each part.", svg="", work=PART(2, 2, 5, 3),
             a="2 × 3 = 6; 2/5 × 3 = 6/5 = 1 1/5; 7 1/5"),
        dict(stars=2, prompt="Write the answer in simplest form.", svg="", work=V((2, 9), "×", "3", "=", FB_, "=", FB_), a="6/9 = 2/3"),
        dict(stars=3, prompt="True or false? Explain why.", svg=E((3, 8), "×", "4", "=", ("m", 1, 1, 2)),
             work=choices(["True", "False"]) + '<p class="frame">Because ___</p>', a="True. 12/8 = 1 4/8 = 1 1/2."),
        dict(stars=3, prompt="How tall is the tower?", svg=story(["Gray block:", ("m", 2, 1, 4), "cm"], ["Red block:", ("m", 1, 1, 2), "cm"],
                                                                   ["Jo stacks 4 gray"], ["and 2 red blocks."], fs=34),
             work=True, a="2 1/4 × 4 = 9 cm; 1 1/2 × 2 = 3 cm; 9 + 3 = 12 cm"),
    ],
    exit=[
        dict(prompt="Write the answer 2 ways.", svg="", work=V((2, 5), "×", "4", "=", FB_, "=", MB), a="8/5 = 1 3/5"),
        dict(prompt="Find the product.", svg="", work=V(("m", 2, 2, 5), "×", "3", "=", MB), a="7 1/5"),
    ],
)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 4 · Step 1 · Multiply fractions by integers"
L["guide_url"] = "https://drive.google.com/file/d/1FdTMejHLxyKQUI7WqWjvoXME5Sn5k-EI/view"
L["guide"] = guide(
    one="Fraction × integer is repeated addition of the fraction: multiply the numerator, keep the denominator, then simplify or convert: “4 lots of 2 fifths is 8 fifths.”",
    dnm="the denominator never changes (2/5 × 4 is 8/5, not 8/20). For a mixed number, multiply BOTH the whole and the fraction (2 1/5 × 3 = 6 3/5, not 6 1/5).",
    model="Fraction bars (one bar per whole), then a 3-line partition for mixed numbers: whole × integer, fraction × integer, total.",
    avoid="Multiplying the denominator. Multiplying only the whole part of a mixed number. Fraction × fraction (next step).",
    strands=["multiply facts", "simplest form", "add decimals", "add fractions"],
    checks=["2/7 + 2/7 + 2/7 = 6/7.", "13/5 = 2 3/5.", "4 × 1/6 = 4/6."],
    gate="if repeated addition of a fraction is not secure, shade 2 fifths again and again on bars first (TA pre-teach).",
    vocab=[("integer", "a whole number, like 4"), ("mixed number", "a whole number and a fraction: 1 3/5"),
           ("simplest form", "the numerator and denominator cannot be divided by the same number")],
    words=["“How many lots of 2 fifths?”", "“The parts stay fifths.”", "“Is it more than 1 whole? Convert it.”", "“Can you simplify?”"],
    routine="Say it in words, multiply the numerator, keep the denominator, convert, simplify. Mixed numbers: partition first.",
    route=["2/5 × 4 on bars: 8 fifths = 8/5 = 1 3/5.", "2 1/5 × 3: 2 × 3 = 6, 1/5 × 3 = 3/5, total 6 3/5."],
    ido_watch=["<b>8/20</b>: “Did the parts change size? Count the fifths.”", "<b>2 1/5 × 3 = 6 1/5</b>: “Multiply the fraction too.”"],
    talk="Partner A multiplies the whole, partner B multiplies the fraction; then put them together. Swap.",
    wedo_watch=["<b>Leaves 6/4</b>: “Is it more than 1? Simplest form?”", "<b>12 tins</b> (forgot the half): “3 1/2 is 3 and 1 half. Multiply both.”"],
    stuck="Draw one bar per whole; shade the fraction once per lot; count wholes and parts.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and the Mixed numbers tool ready.",
    skip="Protect: fraction × integer with conversion; mixed number × integer by partitioning. Leave the true or false and the tower problem until this is secure.",
    exits=["2/5 × 4 = 8/5 = 1 3/5. Shows: numerator rule and converting.", "2 2/5 × 3 = 7 1/5. Shows: partitions a mixed number."],
    show="True or false: “2/5 × 4 = 8/20.” (False: 4 lots of 2 fifths is 8 fifths.)",
    stems="“___ lots of ___ fifths is ___ fifths.” · “I multiply the whole: ___. I multiply the fraction: ___. Total: ___.”",
    support="Fraction strips, the Mixed numbers tool, multiplication chart, grid paper.",
)
L["warm_guide"] = warm_guide(["multiply facts", "simplest form", "add decimals", "add fractions"],
                             "Multiplication chart for box 1; fraction strips for boxes 2 and 4; line up the decimal points on the grid for box 3.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will multiply fractions by whole numbers.",
    point="2/5 × 4 is 4 lots of 2 fifths: 2/5 + 2/5 + 2/5 + 2/5 = 8/5. The parts stay fifths, so only the numerator is multiplied. 5 fifths make 1, so 8/5 = 1 3/5.",
    ell="Pre-teach integer, mixed number, simplest form. Read “2/5 × 4” as “4 lots of 2 fifths”.",
    student="“4 lots of 2 fifths is 8 fifths.” Choral, partner, alone.",
    tier2="Fraction strips: lay 2 fifths down 4 times; count the fifths; make wholes.",
    watch="Students who multiply the denominator (8/20). Response: “Are the parts still fifths?”")

fin(L, {
    "prereq": [
        N("We add 2/7 three times.", "Same denominator: 2 + 2 + 2 = 6 sevenths.", ["All sevenths.", "Add the numerators: 6.", "Write 6/7."],
          "Frame: “2 sevenths 3 times is ___ sevenths.”", "Shade 2 sevenths 3 times.", "Writing 6/21. Response: “Sevenths stay sevenths.”", tools=[FB(7, 6)]),
        N("We convert 13/5.", "5 fifths make 1: 10 fifths make 2, 3 fifths left: 2 3/5.", ["How many 5s in 13? 2.", "13 − 10 = 3.", "Write 2 3/5."],
          "Frame: “13 fifths = ___ wholes and ___ fifths.”", "Mixed numbers tool: 13 fifths.", "Writing 3/5. Response: “Where are the wholes?”", tools=[MIXT(13, 5)]),
        N("We find 4 × 1/6.", "4 lots of 1 sixth: 4/6.", ["Multiply the numerator: 4.", "Keep the denominator: 6.", "Write 4/6."],
          "Frame: “4 lots of 1 sixth.”", "Shade 4 sixths.", "Writing 4/24. Response: “Still sixths?”", tools=[FB(6, 4)],
          stuck="Gate: if this is not secure, shade 2 fifths again and again on bars first."),
    ],
    "ido": [
        N("We find 2/5 × 4 on bars.", "4 lots of 2 fifths is 8 fifths; 5 fifths fill 1 bar, so 8/5 = 1 3/5.",
          ["Shade 2 fifths, 4 times: 8 fifths.", "Write 8/5.", "1 full bar = 5 fifths; 3 fifths more.", "Write 1 3/5."],
          "Read it as “4 lots of 2 fifths”.", "Fraction strips: 2 fifths, 4 times.", "Writing 8/20. Response: “Count the fifths. Did the size change?”",
          say="“The parts stay fifths. How many fifths?”", student="“2/5 × 4 = 8/5 = 1 3/5.”", tools=[FB(5, 8, 2), MIXT(8, 5)]),
        N("We find 2 1/5 × 3 by partitioning.", "2 1/5 is 2 and 1/5. 2 × 3 = 6; 1/5 × 3 = 3/5; together 6 3/5.",
          ["Partition: 2 and 1/5.", "Multiply the whole: 2 × 3 = 6.", "Multiply the fraction: 1/5 × 3 = 3/5.", "Put them together: 6 3/5."],
          "Frame: “I multiply the whole: ___. I multiply the fraction: ___.”", "Mixed numbers tool: 2 1/5 three times.",
          "Writing 6 1/5. Response: “Did you multiply the fraction too?”", say="“Multiply each part.”", student="“2 1/5 × 3 = 6 3/5.”", tools=[{"k": "mixedfrac", "whole": 2, "num": 1, "den": 5}]),
    ],
    "wedo": [
        N("We find 3/4 × 2 in simplest form.", "6 quarters = 1 2/4 = 1 1/2.", ["3 × 2 = 6 quarters: 6/4.", "4 quarters = 1: 1 2/4.", "Simplify 2/4: 1 1/2."],
          "Partners: A converts, B simplifies.", "Fraction strips.", "Stopping at 6/4. Response: “Mixed number, simplest form.”", tools=[MIXT(6, 4)]),
        N("We find 5/12 × 4 in simplest form.", "20 twelfths = 1 8/12 = 1 2/3.", ["5 × 4 = 20: 20/12.", "12 twelfths = 1: 1 8/12.", "Divide 8 and 12 by 4: 1 2/3."],
          "Frame: “20 twelfths is ___ whole and ___ twelfths.”", "Multiplication chart for 20 ÷ 4.", "Writing 20/48. Response: “Twelfths stay twelfths.”", tools=[MIXT(20, 12)]),
        N("We find 1 1/2 × 3 by partitioning.", "1 × 3 = 3; 1/2 × 3 = 3/2 = 1 1/2; 3 + 1 1/2 = 4 1/2.",
          ["Multiply the whole: 3.", "Multiply the half: 3/2 = 1 1/2.", "Add: 4 1/2."], "Frame: “3 and 1 1/2 is ___.”",
          "Draw 3 lots of 1 1/2 as bars.", "Writing 3 3/2. Response: “Convert 3/2 first.”", tools=[{"k": "mixedfrac", "whole": 1, "num": 1, "den": 2}]),
        N("We find the tins in 4 weeks.", "2 steps: 3 1/2 × 4: 3 × 4 = 12, 1/2 × 4 = 2, total 14 tins.",
          ["Write 3 1/2 × 4.", "Multiply the whole: 12.", "Multiply the half: 4 halves = 2.", "Add: 14 tins."],
          "Pre-teach “a week”. Frame: “In 4 weeks the dog eats ___ tins.”", "Draw 4 rows of 3 tins and a half tin.",
          "Writing 12. Response: “What about the half tins?”", tools=[{"k": "mixedfrac", "whole": 3, "num": 1, "den": 2}]),
    ],
    "youdo": [
        N("Find 2/7 × 3.", "3 lots of 2 sevenths is 6 sevenths.", ["1. Multiply the numerator: 6.", "2. Keep 7.", "3. Write 6/7."],
          "Frame: “3 lots of 2 sevenths.”", "Shade on a strip.", "Writing 6/21. Response: “Still sevenths?”", tell="“Keep the denominator.”", tools=[FB(7, 6)]),
        N("Find 3/5 × 2 on bars.", "6 fifths: 6/5 = 1 1/5.", ["1. Count the shaded fifths: 6.", "2. Write 6/5.", "3. 5 fifths = 1: 1 1/5."],
          "Frame: “6 fifths is ___ whole and ___ fifth.”", "Count on the bars.", "Writing 6/10. Response: “Count fifths.”", tell="“Look for 1 full bar.”", tools=[FB(5, 6, 2)]),
        N("Find 4 × 2/9.", "8 ninths.", ["1. 4 × 2 = 8.", "2. Keep 9.", "3. Write 8/9."], "Frame: “4 lots of 2 ninths.”",
          "Shade 2 ninths 4 times.", "Writing 8/36. Response: “Ninths stay ninths.”", tell="“The order does not matter.”", tools=[FB(9, 8)]),
        N("Circle the product of 3/4 × 6.", "★★ 18 quarters = 4 2/4 = 4 1/2 (a test format: circle 1 answer).",
          ["1. 3 × 6 = 18 quarters.", "2. 16 quarters = 4 wholes; 2 left.", "3. 4 2/4 = 4 1/2: circle a)."], "Read each choice aloud.",
          "Mixed numbers tool: 18 quarters.", "Circling 18/24. Response: “Did the parts change?”", tell="“Work it out first, then find it.”", tools=[MIXT(18, 4)]),
        N("Find 2 2/5 × 3.", "★★ 2 × 3 = 6; 2/5 × 3 = 6/5 = 1 1/5; 6 + 1 1/5 = 7 1/5.",
          ["1. Multiply the whole: 6.", "2. Multiply the fraction: 6/5 = 1 1/5.", "3. Add: 7 1/5."], "Frame: “Whole ___, fraction ___, total ___.”",
          "Bars for each part.", "Writing 6 6/5. Response: “Convert 6/5.”", tell="“Multiply both parts.”", tools=[{"k": "mixedfrac", "whole": 2, "num": 2, "den": 5}]),
        N("Find 2/9 × 3 in simplest form.", "★★ 6/9; divide 6 and 9 by 3: 2/3.", ["1. 2 × 3 = 6: 6/9.", "2. 3 divides 6 and 9.", "3. Write 2/3."],
          "Frame: “6 ninths is ___ thirds.”", "Fraction strips: ninths and thirds.", "Writing 6/27. Response: “Keep the denominator first.”",
          tell="“Then simplify.”", tools=[FB(9, 6)]),
        N("Decide if 3/8 × 4 = 1 1/2.", "★★★ 12/8 = 1 4/8 = 1 1/2: true.", ["1. 3 × 4 = 12 eighths.", "2. 1 4/8.", "3. 4/8 = 1/2: True. Explain."],
          "Frame: “It is true because ___.”", "Fraction strips.", "Saying false because 12/8 ≠ 1 1/2. Response: “Simplify both.”",
          tell="“Explain with the steps.”", reveals="Reasons with equivalence. Skip if overloaded.", tools=[MIXT(12, 8)]),
        N("Find the height of the tower.", "★★★ 3 steps: 2 1/4 × 4 = 9 cm; 1 1/2 × 2 = 3 cm; 9 + 3 = 12 cm.",
          ["1. Grey: 2 1/4 × 4 = 8 + 1 = 9 cm.", "2. Red: 1 1/2 × 2 = 3 cm.", "3. Add: 12 cm."], "Frame: “The gray blocks are ___. The red blocks are ___.”",
          "Draw the tower block by block.", "Adding 2 1/4 + 1 1/2 once. Response: “How many of each block?”",
          tell="“Work on the grid. One step at a time.”", reveals="Multi-step problem. Skip if overloaded."),
    ],
    "exit": [
        N("Find 2/5 × 4.", "8/5 = 1 3/5.", ["Multiply the numerator.", "Convert."], "Read the task aloud once.", "No prompting.",
          "Writing 8/20. Note it for tomorrow.", reveals="Numerator rule and conversion."),
        N("Find 2 2/5 × 3.", "7 1/5.", ["Partition.", "Multiply both parts.", "Recombine."], "Read the task aloud once.", "No prompting.",
          "Writing 6 2/5. Note it for tomorrow.", reveals="Partitions a mixed number."),
    ],
})
