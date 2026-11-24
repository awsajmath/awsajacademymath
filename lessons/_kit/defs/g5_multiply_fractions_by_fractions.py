"""G5 · Multiply fractions by fractions. WRM Y6 Autumn Block 4 (Fractions B) Step 2.
Sources: the step's teaching slides, worksheet (Dexter's grid for 1/2 × 1/3, shade grids for fraction × fraction,
divide a square to show 2/3 × 3/4 = 6/12, Tiny's claim, multiply unit and non-unit fractions, missing numbers, areas
of rectangles with fractional sides), TA pre-teach, true or false and its Guide D teaching guide (Curriculum Hub).
Core idea (Guide D): a fraction of a fraction: split a whole square into columns for one fraction and rows for the
other; the overlap is the product. The model shows the rule: multiply the numerators, multiply the denominators, then
simplify (3/8 × 2/5 = 6/40 = 3/20). CCSS domain test (NF Q7, 5.NF.B.4): bare fraction × fraction (2/3 × 4/5 = 8/15)
and fraction × whole number (2/5 × 6 = 2 2/5) are taught in I Do / We Do and practised in You Do and the exit
ticket. Pictures are our own: area (grid) models in a unit square, stacked equations, rectangles with fractional
sides. Year build yb35."""
from fractions import Fraction as Fr
from defs._yb35 import (BOX, choices, fin, N, guide, learn_guide, warm_guide, calc, mc, FB, MIXT, GRIDT, story)
from defs._g4_fractions_b import xeq, col
from defs._cc_b5 import area_rect, rect_sides

E = lambda *it, fs=36: xeq(list(it), fs=fs)
V = lambda *it, fs=36: f'<div class="vis">{E(*it, fs=fs)}</div>'
FB_ = (None, None)
MB = ("m", None, None, None)
AR = lambda a, b, d1, d2, shade=True, W=230: area_rect(Fr(a, d1), Fr(b, d2), shade=shade, W=W, H=W, fs=30)
GT = lambda d1, d2: [GRIDT(d1, d2)]

L = dict(
    id="G5_Multiply_fractions_by_fractions", warm_h=30, check_h=48,
    tools=["grid", "fractionbar", "mixedfrac", "multchart"],
    grade="Grade 5",
    title="Multiply fractions by fractions",
    ican="I can multiply a fraction by a fraction.",
    ccss="5.NF.B.4",
    wrm="WRM Year 6 · Autumn Block 4 · Step 2",
    student_intro="In this lesson we will multiply a fraction by a fraction. We multiply the numerators. We multiply the denominators.",
    warm4=[
        dict(q=calc("7 × 9 ="), a="63", slide="7 × 9 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Complete.{V((3, 5), "×", "2", "=", FB_, fs=40)}', a="6/5", slide="3/5 × 2 = ___", strand="Fractions", when="last week"),
        dict(q=calc("4.6 − 1.25 ="), a="3.35", slide="4.6 − 1.25 = ___", strand="Decimals", when="last term", calc=True),
        dict(q=f'Write in simplest form.{V((6, 8), "=", FB_, fs=40)}', a="3/4", slide="Write 6/8 in simplest form.", strand="Fractions", when="last month"),
    ],
    prereq=[
        dict(q=f'Complete.{V((1, 3), "of", "6", "=", "box", fs=36)}', a="2", slide="1/3 of 6 = ___"),
        dict(q=f'Complete.{V((2, 3), "×", "4", "=", FB_, fs=38)}', a="8/3", slide="2/3 × 4 = ___"),
        dict(q=f'Write in simplest form.{V((6, 40), "=", FB_, fs=38)}', a="3/20", slide="Write 6/40 in simplest form."),
    ],
    intro=dict(
        vocab=[("product", "the answer when we multiply"), ("numerator", "the top number"), ("simplest form", "the numerator and denominator cannot be divided by the same number")],
        svg=col(AR(1, 1, 2, 3, W=200), E((1, 2), "×", (1, 3), "=", (1, 6), fs=34), gap=6),
        rule="Multiply the numerators. Multiply the denominators. Then simplify if you can.",
        stem="___ of ___ is ___.",
    ),
    ido=[
        dict(prompt="Use the grid. Find the product.", svg=AR(1, 1, 2, 3), work=V((1, 2), "×", (1, 3), "=", FB_), a="1/6"),
        dict(prompt="Use the grid. Find the product.", svg=AR(2, 4, 3, 5), work=V((2, 3), "×", (4, 5), "=", FB_), a="8/15"),
    ],
    wedo=[
        dict(prompt="Use the grid. Find the product.", svg=AR(1, 1, 4, 3), work=V((1, 4), "×", (1, 3), "=", FB_), a="1/12"),
        dict(prompt="Use the grid. Find the product.", svg=AR(3, 1, 4, 2), work=V((3, 4), "×", (1, 2), "=", FB_), a="3/8"),
        dict(prompt="Write the answer 2 ways.", svg="", work=V((2, 5), "×", "6", "=", FB_, "=", MB), a="12/5 = 2 2/5"),
        dict(prompt="Is Tiny right? Explain why.", svg=col(E((2, 3), "×", (3, 4), "=", (6, 12), fs=40), story(["Tiny says this is equal to", (1, 2)], fs=30), gap=4),
             work=choices(["Yes", "No"]) + '<p class="frame">Because ___</p>', a="Yes. 6/12 = 1/2 (divide by 6)."),
    ],
    youdo=[
        dict(stars=1, prompt="Use the grid. Find the product.", svg=AR(1, 1, 2, 4, W=200), work=V((1, 2), "×", (1, 4), "=", FB_), a="1/8"),
        dict(stars=1, prompt="Find the product.", svg="", work=V((1, 3), "×", (1, 5), "=", FB_), a="1/15"),
        dict(stars=1, prompt="Use the grid. Find the product.", svg=AR(2, 1, 3, 2, W=200), work=V((2, 3), "×", (1, 2), "=", FB_), a="2/6"),
        dict(stars=2, prompt="Circle the answer.", svg=E((2, 3), "×", (4, 5), "=", "?"), work=mc(["8/15", "6/8", "8/5", "6/15"]), a="a) 8/15"),
        dict(stars=2, prompt="Find the product. Write it in simplest form.", svg="", work=V((3, 8), "×", (2, 5), "=", FB_, "=", FB_), a="6/40 = 3/20"),
        dict(stars=2, prompt="Find the missing number.", svg="", work=V((1, 10), "×", (1, None), "=", (1, 50)), a="5"),
        dict(stars=3, prompt="Find the area of the rectangle.", svg=rect_sides("4/5 m", "2/3 m", W=240, H=150, fs=32),
             work='<p class="frame">' + BOX + ' m²</p>', a="4/5 × 2/3 = 8/15 m²"),
        dict(stars=3, prompt="What area do the flowers cover?", svg=story(["A garden is", (3, 4), "m by", (1, 2), "m."], ["Flowers cover", (2, 3), "of it."], fs=32),
             work=True, a="3/4 × 1/2 = 3/8 m²; 2/3 × 3/8 = 6/24 = 1/4 m²"),
    ],
    exit=[
        dict(prompt="Find the product.", svg="", work=V((1, 4), "×", (1, 3), "=", FB_), a="1/12"),
        dict(prompt="Find the product in simplest form.", svg="", work=V((3, 8), "×", (2, 5), "=", FB_, "=", FB_), a="6/40 = 3/20"),
    ],
)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 4 · Step 2 · Multiply fractions by fractions"
L["guide_url"] = "https://drive.google.com/file/d/1HfJRJgBmG7h83gZYPLlFJuEjq3Wod-x-/view"
L["guide"] = guide(
    one="A fraction of a fraction: split a whole square into columns and rows; the overlap is the product. Multiply the numerators, multiply the denominators: “1/2 of 1/3 is 1/6.”",
    dnm="the product of two fractions less than 1 is SMALLER than both (1/2 × 1/3 = 1/6). Multiply the denominators too (not like adding). Simplify at the end.",
    model="An area (grid) model in a 1 by 1 square: columns for the first fraction, rows for the second, the overlap shaded.",
    avoid="Finding a common denominator first (that is for adding). Saying “multiplying makes bigger”. Dividing fractions (next step).",
    strands=["multiply facts", "fraction × integer", "subtract decimals", "simplest form"],
    checks=["1/3 of 6 = 2.", "2/3 × 4 = 8/3.", "6/40 = 3/20."],
    gate="if “fraction of an amount” is not secure, fold a paper square in half, then in thirds, and count the parts (TA pre-teach).",
    vocab=[("product", "the answer when we multiply"), ("numerator", "the top number"), ("simplest form", "cannot be divided by the same number")],
    words=["“Split the square into ___ columns.”", "“Now split it into ___ rows.”", "“How many small parts in the whole square?”",
           "“How many are in the overlap?”"],
    routine="Draw the square, columns for the first fraction, rows for the second, shade the overlap, count overlap over all parts, then check with the rule.",
    route=["1/2 × 1/3: 2 columns, 3 rows, 6 small parts; overlap 1: 1/6.", "2/3 × 4/5: 3 columns, 5 rows, 15 parts; overlap 2 × 4 = 8: 8/15."],
    ido_watch=["<b>Says 1/2 × 1/3 = 2/6</b> (adds): “Count the small parts in the overlap.”", "<b>Thinks the answer must be bigger</b>: “Half of a third: is it more or less than a third?”"],
    talk="Partner A splits the square into columns, partner B into rows; both count the overlap and say “___ of ___ is ___.”",
    wedo_watch=["<b>2/5 × 6 = 12/30</b>: “6 is 6 wholes: 6 lots of 2 fifths.”", "<b>Says Tiny is wrong</b>: “Simplify 6/12.”"],
    stuck="Fold a paper square: fold into columns, shade; fold into rows, shade again; count the double-shaded parts.",
    indep="Check every student's first ★ problem within 2 minutes. Squared paper and fraction strips ready.",
    skip="Protect: the grid for unit fractions and the rule for non-unit fractions. Leave the missing number and the garden until this is secure.",
    exits=["1/4 × 1/3 = 1/12. Shows: the rule for unit fractions.", "3/8 × 2/5 = 6/40 = 3/20. Shows: the rule and simplifying."],
    show="True or false: “3/4 × 1/2 is greater than 3/4.” (False: half of 3/4 is less than 3/4.)",
    stems="“___ of ___ is ___.” · “I multiply the numerators: ___. I multiply the denominators: ___.”",
    support="Squared paper, paper squares to fold, colored pencils, multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "fraction × integer", "subtract decimals", "simplest form"],
                             "Multiplication chart for box 1; fraction strips for boxes 2 and 4; line up the decimal points on the grid for box 3.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will multiply a fraction by a fraction.",
    point="1/2 × 1/3 means 1 half of 1 third. Split a square into 3 rows: 1 third. Split it into 2 columns: half of that third is 1 of 6 small parts, so 1/6. The rule 1 × 1 over 2 × 3 says the same.",
    ell="Pre-teach product, numerator, simplest form. Read “×” as “of”: “1 half of 1 third”.",
    student="“1 half of 1 third is 1 sixth.” Choral, partner, alone.",
    tier2="Fold a paper square into thirds, shade 1; fold into halves, shade again; count the double-shaded parts.",
    watch="Students who add the denominators or keep one denominator. Response: “Count the small parts in the whole square.”")

fin(L, {
    "prereq": [
        N("We find 1/3 of 6.", "Split 6 into 3 equal groups: 2 in each.", ["6 ÷ 3 = 2.", "1 group is 2.", "Write 2."],
          "Frame: “1 third of 6 is ___.”", "6 counters in 3 groups.", "Writing 18. Response: “Of means a part of 6.”", tools=[{"k": "equalgroups", "groups": 3, "each": 2, "total": 6}]),
        N("We find 2/3 × 4.", "4 lots of 2 thirds is 8 thirds.", ["2 × 4 = 8.", "Keep 3.", "Write 8/3."],
          "Frame: “4 lots of 2 thirds.”", "Shade 2 thirds 4 times.", "Writing 8/12. Response: “Still thirds?”", tools=[FB(3, 8, 3)]),
        N("We simplify 6/40.", "2 divides 6 and 40: 3/20.", ["Find a number that divides 6 and 40: 2.", "6 ÷ 2 = 3, 40 ÷ 2 = 20.", "Write 3/20."],
          "Frame: “I divide both by ___.”", "Multiplication chart for the 2s.", "Dividing only the top. Response: “Top AND bottom.”",
          stuck="Gate: if a fraction of an amount is not secure, fold paper squares first."),
    ],
    "ido": [
        N("We find 1/2 × 1/3 on a grid.", "3 rows: 1 row is 1 third. 2 columns: half of that row is 1 small part. 6 parts in the square, so 1/6.",
          ["Count the columns: 2. The rows: 3.", "6 small parts make the whole.", "The overlap is 1 part.", "Write 1/6."],
          "Read it as “1 half of 1 third”.", "Fold a paper square.", "Writing 2/6 or 2/5. Response: “Count the small parts.”",
          say="“How many small parts make the whole square?”", student="“1 half of 1 third is 1 sixth.”", tools=GT(2, 3)),
        N("We find 2/3 × 4/5 on a grid.", "3 columns and 5 rows make 15 parts; the overlap is 2 × 4 = 8 parts: 8/15 (a CCSS test format). The rule says the same.",
          ["3 columns × 5 rows = 15 parts.", "The overlap: 2 columns × 4 rows = 8.", "Write 8/15.", "Check: 2 × 4 = 8, 3 × 5 = 15."],
          "Frame: “The tops make ___. The bottoms make ___.”", "Shade with 2 colors.", "Writing 6/8 (adds). Response: “Count the overlap.”",
          say="“The grid shows why we multiply the tops and the bottoms.”", student="“2/3 × 4/5 = 8/15.”", tools=GT(3, 5)),
    ],
    "wedo": [
        N("We find 1/4 × 1/3.", "12 small parts; the overlap is 1: 1/12.", ["4 columns, 3 rows: 12 parts.", "Overlap: 1.", "Write 1/12."],
          "Partners: A counts the parts, B counts the overlap.", "Fold a paper square.", "Writing 2/7. Response: “Count all the small parts.”", tools=GT(4, 3)),
        N("We find 3/4 × 1/2.", "8 parts; the overlap is 3: 3/8.", ["4 columns, 2 rows: 8 parts.", "Overlap: 3 × 1 = 3.", "Write 3/8."],
          "Frame: “3 quarters of 1 half is ___.”", "Shade with 2 colors.", "Writing 4/6. Response: “Multiply, do not add.”", tools=GT(4, 2)),
        N("We find 2/5 × 6.", "6 lots of 2 fifths: 12/5 = 2 2/5 (a CCSS test format).", ["2 × 6 = 12 fifths.", "10 fifths = 2 wholes.", "2 fifths left: 2 2/5."],
          "Frame: “12 fifths is ___ wholes and ___ fifths.”", "Mixed numbers tool: 12 fifths.", "Writing 12/30. Response: “6 is 6 wholes, not sixths.”", tools=[MIXT(12, 5)]),
        N("We check Tiny's claim.", "6/12: divide top and bottom by 6: 1/2. Tiny is right.", ["2 × 3 = 6, 3 × 4 = 12.", "Simplify 6/12: 1/2.", "Circle Yes. Explain."],
          "Frame: “Tiny is right because ___.”", "Shade 6 of 12 parts of a square.", "Saying No because 6/12 looks different. Response: “Is 6 half of 12?”", tools=GT(3, 4)),
    ],
    "youdo": [
        N("Use the grid for 1/2 × 1/4.", "8 parts; overlap 1: 1/8.", ["1. Count all the small parts: 8.", "2. Count the overlap: 1.", "3. Write 1/8."],
          "Frame: “1 half of 1 quarter is ___.”", "Fold a paper square.", "Writing 2/6. Response: “Count the parts.”", tell="“Count the small parts in the whole square.”", tools=GT(2, 4)),
        N("Find 1/3 × 1/5.", "1 × 1 = 1, 3 × 5 = 15: 1/15.", ["1. Multiply the numerators: 1.", "2. Multiply the denominators: 15.", "3. Write 1/15."],
          "Frame: “1 third of 1 fifth.”", "Draw a 3 by 5 grid.", "Writing 2/8. Response: “Multiply, do not add.”", tell="“Tops times tops, bottoms times bottoms.”", tools=GT(3, 5)),
        N("Use the grid for 2/3 × 1/2.", "6 parts; overlap 2: 2/6.", ["1. 3 columns, 2 rows: 6.", "2. Overlap: 2.", "3. Write 2/6."],
          "Frame: “2 thirds of 1 half is ___.”", "Shade with 2 colors.", "Writing 3/5. Response: “Count the overlap.”", tell="“The overlap is shaded twice.”", tools=GT(3, 2)),
        N("Circle the product of 2/3 × 4/5.", "★★ 8/15 (a test format: circle 1 answer).", ["1. 2 × 4 = 8.", "2. 3 × 5 = 15.", "3. Circle a) 8/15."],
          "Read each choice aloud.", "Draw the grid.", "Circling 6/8 (added). Response: “Multiply.”", tell="“Work it out first.”", tools=GT(3, 5)),
        N("Find 3/8 × 2/5 in simplest form.", "★★ 6/40 = 3/20.", ["1. 3 × 2 = 6, 8 × 5 = 40.", "2. Divide both by 2.", "3. Write 3/20."],
          "Frame: “6/40 simplifies to ___.”", "Multiplication chart.", "Stopping at 6/40. Response: “Can 2 divide both?”", tell="“Simplify at the end.”"),
        N("Find the missing denominator.", "★★ 10 × ? = 50, so ? = 5.", ["1. 1 × 1 = 1.", "2. 10 × ? = 50.", "3. Write 5."],
          "Frame: “10 times ___ is 50.”", "Multiplication chart down the 10 column.", "Writing 40. Response: “Multiply, do not add.”", tell="“The denominators multiply.”"),
        N("Find the area of the rectangle.", "★★★ Area = length × width: 4/5 × 2/3 = 8/15 m².", ["1. Area = length × width.", "2. 4 × 2 = 8, 5 × 3 = 15.", "3. Write 8/15 m²."],
          "Frame: “The area is ___ square meters.”", "Draw it in a 1 m square grid.", "Adding the sides. Response: “Area is length times width.”",
          tell="“Area means multiply the sides.”", reveals="Links multiplying fractions to area. Skip if overloaded.", tools=GT(5, 3)),
        N("Find the area of the flowers.", "★★★ 2 steps: garden 3/4 × 1/2 = 3/8 m²; flowers 2/3 of 3/8 = 6/24 = 1/4 m².",
          ["1. Garden area: 3/4 × 1/2 = 3/8.", "2. Flowers: 2/3 × 3/8 = 6/24.", "3. Simplify: 1/4 m²."], "Frame: “The garden is ___. The flowers are ___.”",
          "Draw the garden on squared paper.", "Stopping at 3/8. Response: “Is that the flowers or the whole garden?”",
          tell="“Work on the grid. Step 1, then step 2.”", reveals="Multi-step problem. Skip if overloaded."),
    ],
    "exit": [
        N("Find 1/4 × 1/3.", "1/12.", ["Multiply the tops.", "Multiply the bottoms."], "Read the task aloud once.", "No prompting.",
          "Writing 2/7. Note it for tomorrow.", reveals="The rule for unit fractions."),
        N("Find 3/8 × 2/5 in simplest form.", "6/40 = 3/20.", ["Multiply.", "Simplify."], "Read the task aloud once.", "No prompting.",
          "Stopping at 6/40. Note it for tomorrow.", reveals="The rule and simplifying."),
    ],
})
