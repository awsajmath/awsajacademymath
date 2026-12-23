"""G5 · Multiply fractions by fractions. WRM Y6 Autumn Block 4 (Fractions B) Step 2.
Sources: the step's teaching slides, worksheet (Dhiyab's grid for 1/2 × 1/3, shade grids for fraction × fraction,
divide a square to show 2/3 × 3/4 = 6/12, Nasser's claim, multiply unit and non-unit fractions, missing numbers, areas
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
        dict(q=calc("4,600 − 1,250 ="), a="3,350", slide="4,600 − 1,250 = ___", strand="Subtract", when="last term", calc=True),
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
        dict(prompt="Is Nasser right? Explain why.", svg=col(E((2, 3), "×", (3, 4), "=", (6, 12), fs=40), story(["Nasser says this is equal to", (1, 2)], fs=30), gap=4),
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
        dict(prompt="Find the product.", svg="", work=V((1, 5), "×", (1, 2), "=", FB_), a="1/10"),
        dict(prompt="Find the product in simplest form.", svg="", work=V((3, 4), "×", (2, 9), "=", FB_, "=", FB_), a="6/36 = 1/6"),
    ],
)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 4 · Step 2 · Multiply fractions by fractions"
L["guide_url"] = "https://drive.google.com/file/d/1HfJRJgBmG7h83gZYPLlFJuEjq3Wod-x-/view"
L["guide"] = guide(
    one="A fraction of a fraction: split a whole square into columns and rows; the overlap is the product. Multiply the numerators, multiply the denominators: “1/2 of 1/3 is 1/6.”",
    dnm="the product of two fractions less than 1 is SMALLER than both (1/2 × 1/3 = 1/6). Multiply the denominators too (not like adding). Simplify at the end.",
    model="An area (grid) model in a 1 by 1 square: columns for the first fraction, rows for the second, the overlap shaded.",
    avoid="Finding a common denominator first (that is for adding). Saying “multiplying makes bigger”. Dividing fractions (next step).",
    strands=["multiply facts", "fraction × integer", "subtract", "simplest form"],
    checks=["1/3 of 6 = 2.", "2/3 × 4 = 8/3.", "6/40 = 3/20."],
    gate="if “fraction of an amount” is not secure, fold a paper square in half, then in thirds, and count the parts (instructional assistant pre-teach).",
    vocab=[("product", "the answer when we multiply"), ("numerator", "the top number"), ("simplest form", "cannot be divided by the same number")],
    words=["“Split the square into ___ columns.”", "“Now split it into ___ rows.”", "“How many small parts in the whole square?”",
           "“How many are in the overlap?”"],
    routine="Draw the square, columns for the first fraction, rows for the second, shade the overlap, count overlap over all parts, then check with the rule.",
    route=["1/2 × 1/3: 2 columns, 3 rows, 6 small parts; overlap 1: 1/6.", "2/3 × 4/5: 3 columns, 5 rows, 15 parts; overlap 2 × 4 = 8: 8/15."],
    ido_watch=["<b>Says 1/2 × 1/3 = 2/6</b> (adds): “Count the small parts in the overlap.”", "<b>Thinks the answer must be bigger</b>: “Half of a third: is it more or less than a third?”"],
    talk="Partner A splits the square into columns, partner B into rows; both count the overlap and say “___ of ___ is ___.”",
    wedo_watch=["<b>2/5 × 6 = 12/30</b>: “6 is 6 wholes: 6 lots of 2 fifths.”", "<b>Says Nasser is wrong</b>: “Simplify 6/12.”"],
    stuck="Fold a paper square: fold into columns, shade; fold into rows, shade again; count the double-shaded parts.",
    indep="Check every student's first ★ problem within 2 minutes. Squared paper and fraction strips ready.",
    skip="Protect: the grid for unit fractions and the rule for non-unit fractions. Leave the missing number and the garden until this is secure.",
    exits=["1/5 × 1/2 = 1/10. Shows: the rule for unit fractions.", "3/4 × 2/9 = 6/36 = 1/6. Shows: the rule and simplifying."],
    show="True or false: “3/4 × 1/2 is greater than 3/4.” (False: half of 3/4 is less than 3/4.)",
    stems="“___ of ___ is ___.” · “I multiply the numerators: ___. I multiply the denominators: ___.”",
    support="Squared paper, paper squares to fold, colored pencils, multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "fraction × integer", "subtract", "simplest form"],
                             "Multiplication chart for box 1; fraction strips for boxes 2 and 4; the column method on the grid for box 3.")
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
          "Frame: “I divide both by ___.”", "Multiplication chart for the 2s.", "Dividing only the top. Response: “Numerator AND denominator.”",
          stuck="Gate: if a fraction of an amount is not secure, fold paper squares first.", tools=[{"k": "multchart", "col": 2}]),
    ],
    "ido": [
        N("We find 1/2 × 1/3 on a grid.", "3 rows: 1 row is 1 third. 2 columns: half of that row is 1 small part. 6 parts in the square, so 1/6.",
          ["Count the columns: 2. The rows: 3.", "6 small parts make the whole.", "The overlap is 1 part.", "Write 1/6."],
          "Read it as “1 half of 1 third”.", "Fold a paper square.", "Writing 2/6 or 2/5. Response: “Count the small parts.”",
          say="“How many small parts make the whole square?”", student="“1 half of 1 third is 1 sixth.”", tools=GT(2, 3)),
        N("We find 2/3 × 4/5 on a grid.", "3 columns and 5 rows make 15 parts; the overlap is 2 × 4 = 8 parts: 8/15 (a CCSS assessment format). The rule says the same.",
          ["3 columns × 5 rows = 15 parts.", "The overlap: 2 columns × 4 rows = 8.", "Write 8/15.", "Check: 2 × 4 = 8, 3 × 5 = 15."],
          "Frame: “The tops make ___. The bottoms make ___.”", "Shade with 2 colors.", "Writing 6/8 (adds). Response: “Count the overlap.”",
          say="“The grid shows why we multiply the tops and the bottoms.”", student="“2/3 × 4/5 = 8/15.”", tools=GT(3, 5)),
    ],
    "wedo": [
        N("We find 1/4 × 1/3.", "12 small parts; the overlap is 1: 1/12.", ["4 columns, 3 rows: 12 parts.", "Overlap: 1.", "Write 1/12."],
          "Partners: A counts the parts, B counts the overlap.", "Fold a paper square.", "Writing 2/7. Response: “Count all the small parts.”", tools=GT(4, 3)),
        N("We find 3/4 × 1/2.", "8 parts; the overlap is 3: 3/8.", ["4 columns, 2 rows: 8 parts.", "Overlap: 3 × 1 = 3.", "Write 3/8."],
          "Frame: “3 quarters of 1 half is ___.”", "Shade with 2 colors.", "Writing 4/6. Response: “Multiply, do not add.”", tools=GT(4, 2)),
        N("We find 2/5 × 6.", "6 lots of 2 fifths: 12/5 = 2 2/5 (a CCSS assessment format).", ["2 × 6 = 12 fifths.", "10 fifths = 2 wholes.", "2 fifths left: 2 2/5."],
          "Frame: “12 fifths is ___ wholes and ___ fifths.”", "Mixed numbers tool: 12 fifths.", "Writing 12/30. Response: “6 is 6 wholes, not sixths.”", tools=[MIXT(12, 5)]),
        N("We check Nasser's claim.", "6/12: divide top and bottom by 6: 1/2. Nasser is right.", ["2 × 3 = 6, 3 × 4 = 12.", "Simplify 6/12: 1/2.", "Circle Yes. Explain."],
          "Frame: “Nasser is right because ___.”", "Shade 6 of 12 parts of a square.", "Saying No because 6/12 looks different. Response: “Is 6 half of 12?”", tools=GT(3, 4)),
    ],
    "youdo": [
        N("Use the grid for 1/2 × 1/4.", "8 parts; overlap 1: 1/8.", ["1. Count all the small parts: 8.", "2. Count the overlap: 1.", "3. Write 1/8."],
          "Frame: “1 half of 1 quarter is ___.”", "Fold a paper square.", "Writing 2/6. Response: “Count the parts.”", tell="“Count the small parts in the whole square.”", tools=GT(2, 4)),
        N("Find 1/3 × 1/5.", "1 × 1 = 1, 3 × 5 = 15: 1/15.", ["1. Multiply the numerators: 1.", "2. Multiply the denominators: 15.", "3. Write 1/15."],
          "Frame: “1 third of 1 fifth.”", "Draw a 3 by 5 grid.", "Writing 2/8. Response: “Multiply, do not add.”", tell="“Tops times tops, bottoms times bottoms.”", tools=GT(3, 5)),
        N("Use the grid for 2/3 × 1/2.", "6 parts; overlap 2: 2/6.", ["1. 3 columns, 2 rows: 6.", "2. Overlap: 2.", "3. Write 2/6."],
          "Frame: “2 thirds of 1 half is ___.”", "Shade with 2 colors.", "Writing 3/5. Response: “Count the overlap.”", tell="“The overlap is shaded twice.”", tools=GT(3, 2)),
        N("Circle the product of 2/3 × 4/5.", "★★ 8/15 (an assessment format: circle 1 answer).", ["1. 2 × 4 = 8.", "2. 3 × 5 = 15.", "3. Circle a) 8/15."],
          "Read each choice aloud.", "Draw the grid.", "Circling 6/8 (added). Response: “Multiply.”", tell="“Work it out first.”", tools=GT(3, 5)),
        N("Find 3/8 × 2/5 in simplest form.", "★★ 6/40 = 3/20.", ["1. 3 × 2 = 6, 8 × 5 = 40.", "2. Divide both by 2.", "3. Write 3/20."],
          "Frame: “6/40 simplifies to ___.”", "Multiplication chart.", "Stopping at 6/40. Response: “Can 2 divide both?”", tell="“Simplify at the end.”", tools=GT(8, 5)),
        N("Find the missing denominator.", "★★ 10 × ? = 50, so ? = 5.", ["1. 1 × 1 = 1.", "2. 10 × ? = 50.", "3. Write 5."],
          "Frame: “10 times ___ is 50.”", "Multiplication chart down the 10 column.", "Writing 40. Response: “Multiply, do not add.”", tell="“The denominators multiply.”", tools=[{"k": "multchart", "col": 10, "hit": [5, 10]}]),
        N("Find the area of the rectangle.", "★★★ Area = length × width: 4/5 × 2/3 = 8/15 m².", ["1. Area = length × width.", "2. 4 × 2 = 8, 5 × 3 = 15.", "3. Write 8/15 m²."],
          "Frame: “The area is ___ square meters.”", "Draw it in a 1 m square grid.", "Adding the sides. Response: “Area is length times width.”",
          tell="“Area means multiply the sides.”", reveals="Links multiplying fractions to area. Skip if overloaded.", tools=GT(5, 3)),
        N("Find the area of the flowers.", "★★★ 2 steps: garden 3/4 × 1/2 = 3/8 m²; flowers 2/3 of 3/8 = 6/24 = 1/4 m².",
          ["1. Garden area: 3/4 × 1/2 = 3/8.", "2. Flowers: 2/3 × 3/8 = 6/24.", "3. Simplify: 1/4 m²."], "Frame: “The garden is ___. The flowers are ___.”",
          "Draw the garden on squared paper.", "Stopping at 3/8. Response: “Is that the flowers or the whole garden?”",
          tell="“Work on the grid. Step 1, then step 2.”", reveals="Multi-step problem. Skip if overloaded.", tools=GT(4, 2) + GT(3, 8)),
    ],
    "exit": [
        N("Find 1/5 × 1/2.", "Half of 1 fifth: 1 × 1 = 1, 5 × 2 = 10: 1/10.", ["Multiply the numerators.", "Multiply the denominators."], "Read the task aloud once.", "No prompting.",
          "Writing 2/7. Note it for tomorrow.", reveals="The rule for unit fractions.", tools=GT(5, 2)),
        N("Find 3/4 × 2/9 in simplest form.", "3 × 2 = 6, 4 × 9 = 36: 6/36; divide both by 6: 1/6.", ["Multiply.", "Simplify."], "Read the task aloud once.", "No prompting.",
          "Stopping at 6/36. Note it for tomorrow.", reveals="The rule and simplifying.", tools=GT(4, 9)),
    ],
})


# ---------- 26 Nov (qw7): visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd as _gd_s


def _S(concrete, visual, say, tools, ideas=None, pt=None):
    """pt: the problem's own tools (pre-loaded), added in front of the note when the note has none."""
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    if pt: d["_pt"] = pt
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            pt = s.pop("_pt", None)
            top = _gd_s(tools=pt) if pt and "gtools" not in str(g) else ""
            ng = type(g)(top + g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


FBR = lambda den, sh, bars=1: {"k": "fractionbar", "den": den, "shaded": sh, "bars": bars}
AM = lambda c, r: {"k": "array", "rows": r, "cols": c}
_fold = lambda c, r, a, b: [f"Fold a paper square into {c} columns. Shade {a}.", f"Fold it into {r} rows. Shade {b} with a new color.", f"Count the parts shaded twice, out of {c * r}."]
_add_support(L, {
    "prereq": [
        _S(["Take 6 counters.", "Share them into 3 equal groups.", "One group is 2."], ["Draw a bar of 6 in 3 equal parts.", "One part is 2."],
           "“1 third of 6 is one of 3 equal groups.”", [{"k": "barmodel", "mode": "share", "total": 6, "groups": 3, "each": "?", "answer": 2}]),
        _S(["Take 4 groups of 2 third strips.", "Count the thirds: 8.", "8 thirds is 2 wholes and 2 thirds."], ["Draw 3 bars cut into thirds.", "Shade 2 thirds, 4 times: 8 thirds."],
           "“4 lots of 2 thirds is 8 thirds.”", [FBR(3, 8, 3), MIXT(8, 3)]),
        _S(["Use fraction strips in 20ths and 40ths.", "Lay 6 fortieths next to 3 twentieths: the same length.", "Each twentieth is 2 fortieths, so divide both by 2: 3/20."],
           ["Draw a 40-part bar and a 20-part bar, the same length.", "Shade 6 and 3: the same amount."], "“Same amount, fewer, bigger parts.”",
           [{"k": "fractionlines", "dens": [20, 40], "marks": [{"den": 20, "num": 3}, {"den": 40, "num": 6}]}]),
    ],
    "ido": [
        _S(_fold(2, 3, "1 column", "1 row"), ["Draw a square, 2 columns and 3 rows.", "Shade 1 column and 1 row: 1 of 6 parts is shaded twice."],
           "“Half of 1 third is 1 sixth: the whole has 6 parts.”", [AM(2, 3), FBR(6, 1)]),
        _S(_fold(3, 5, "2 columns", "4 rows"), ["Draw a 3 by 5 grid in a square.", "The overlap is 2 by 4: 8 of 15 parts."],
           "“2 × 4 parts in the overlap, 3 × 5 parts in the whole.”", [AM(3, 5), FBR(15, 8)]),
    ],
    "wedo": [
        _S(_fold(4, 3, "1 column", "1 row"), ["Draw a 4 by 3 grid.", "1 of 12 parts is shaded twice."], "“1 quarter of 1 third is 1 twelfth.”", [AM(4, 3), FBR(12, 1)]),
        _S(_fold(4, 2, "3 columns", "1 row"), ["Draw a 4 by 2 grid.", "3 of 8 parts are shaded twice."], "“3 quarters of 1 half is 3 eighths.”", [AM(4, 2), FBR(8, 3)]),
        _S(["Take 6 groups of 2 fifth strips.", "Count the fifths: 12.", "5 fifths make 1 whole: 2 wholes and 2 fifths."], ["Draw 3 bars of 5 fifths.", "Shade 12 fifths: 2 full bars and 2 fifths."],
           "“6 lots of 2 fifths is 12 fifths = 2 2/5.”", [FBR(5, 12, 3), MIXT(12, 5)]),
        _S(_fold(3, 4, "2 columns", "3 rows"), ["Draw a 3 by 4 grid: 6 of 12 shaded twice.", "6 of 12 is half the square."], "“6 twelfths covers half the square: Nasser is right.”",
           [AM(3, 4), {"k": "fractionlines", "dens": [2, 12], "marks": [{"den": 2, "num": 1}, {"den": 12, "num": 6}]}]),
    ],
    "youdo": [
        _S(_fold(2, 4, "1 column", "1 row"), ["Draw a 2 by 4 grid.", "1 of 8 is shaded twice."], "“Half of 1 quarter is 1 eighth.”", [AM(2, 4), FBR(8, 1)]),
        _S(_fold(3, 5, "1 column", "1 row"), ["Draw a 3 by 5 grid.", "1 of 15 is shaded twice."], "“1 third of 1 fifth is 1 fifteenth.”", [AM(3, 5), FBR(15, 1)]),
        _S(_fold(3, 2, "2 columns", "1 row"), ["Draw a 3 by 2 grid.", "2 of 6 are shaded twice."], "“2 thirds of 1 half is 2 sixths.”", [AM(3, 2), FBR(6, 2)]),
        _S(_fold(3, 5, "2 columns", "4 rows"), ["Draw a 3 by 5 grid.", "8 of 15 are shaded twice: circle 8/15."], "“The overlap is 2 × 4. The whole is 3 × 5.”", [AM(3, 5), FBR(15, 8)]),
        _S(_fold(8, 5, "3 columns", "2 rows"), ["Draw an 8 by 5 grid: 6 of 40 shaded twice.", "Pair the parts in 2s: 3 of 20."], "“6 of 40 is the same amount as 3 of 20.”",
           [AM(8, 5), {"k": "fractionlines", "dens": [20, 40], "marks": [{"den": 20, "num": 3}, {"den": 40, "num": 6}]}]),
        _S(["Fold a paper square into 10 columns. Shade 1.", "Fold rows until the overlap is 1 of 50 parts: 5 rows.", "So the missing denominator is 5."], ["Draw a 10 by ? grid with 50 parts.", "10 × 5 = 50."],
           "“The denominators multiply: 10 × 5 = 50.”", [AM(10, 5), {"k": "multchart", "col": 10, "hit": [5, 10]}]),
        _S(["Draw a 1 m square on the floor with tape.", "Split it into 5 columns and 3 rows.", "The rectangle covers 4 columns and 2 rows: 8 of 15."],
           ["Draw a 5 by 3 grid in a unit square.", "Shade 4 by 2: 8/15 m²."], "“Area is length × width, even with fractions.”", [AM(5, 3), FBR(15, 8)]),
        _S(["Garden: fold a square into 4 columns, shade 3; into 2 rows, shade 1: 3 of 8.", "Split each of the 3 garden parts into 3: 9 small parts. Flowers cover 2 of every 3: 6.", "6 of 24 = 1 quarter."],
           ["Draw the garden 3/8 of a square.", "Shade 2/3 of it: 6/24 = 1/4."], "“First the garden. Then 2/3 of the garden.”", [AM(4, 2), FBR(24, 6), FBR(4, 1)]),
    ],
    "exit": [
        _S(_fold(5, 2, "1 column", "1 row"), ["Draw a 5 by 2 grid.", "1 of 10 is shaded twice."], "“Half of 1 fifth is 1 tenth.”", [AM(5, 2), FBR(10, 1)]),
        _S(_fold(4, 9, "3 columns", "2 rows"), ["Draw a 4 by 9 grid: 6 of 36 shaded twice.", "Group the parts in 6s: 1 of 6."], "“6 of 36 is the same amount as 1 sixth.”",
           [AM(4, 9), {"k": "fractionlines", "dens": [6, 36], "marks": [{"den": 6, "num": 1}, {"den": 36, "num": 6}]}]),
    ],
})

L["warm4_guides"] = [
    _gd_s(intro="In this box we multiply 7 × 9.", steps=["Think 7 × 10 = 70.", "Take away one 7: 63.", "Write 63."],
          point="9 groups of 7 is one group less than 10 groups of 7.", ell="Frame: “7 times 9 is ___.”", tier2="Multiplication chart: column 9, row 7.",
          watch="Writing 56 or 72. Response: “10 sevens is 70. Take one 7 away.”", tools=[{"k": "multchart", "col": 9, "hit": [7, 9]}, {"k": "array", "rows": 7, "cols": 9}],
          support=_S(["Make 7 rows of 9 counters.", "Count 7 rows of 10, then take 7 away."], ["Draw an array 7 by 9.", "Split it: 7 by 10 minus 7."],
                     "“7 × 9 is 7 equal rows of 9.”", [{"k": "array", "rows": 7, "cols": 9, "showTotal": True}])),
    _gd_s(intro="In this box we multiply 3/5 by 2.", steps=["2 lots of 3 fifths.", "3 × 2 = 6 fifths.", "Write 6/5."],
          point="× 2 means 2 groups of 3 fifths; the parts stay fifths.", ell="Frame: “2 lots of 3 fifths is ___ fifths.”", tier2="Fraction strips: 3 fifths twice.",
          watch="Writing 6/10. Response: “The parts are still fifths.”", tools=[FBR(5, 6, 2), MIXT(6, 5)],
          support=_S(["Take 3 fifth strips, then 3 more.", "Count: 6 fifths = 1 whole and 1 fifth."], ["Draw 2 jumps of 3/5 on a number line.", "Land on 6/5."],
                     "“Twice 3 fifths is 6 fifths.”", [FBR(5, 6, 2), {"k": "numberline", "from": 0, "to": 2, "den": 5, "jumps": [[0, 0.6, "3/5"], [0.6, 1.2, "3/5"]]}])),
    _gd_s(intro="In this box we subtract 1,250 from 4,600.", steps=["Tens: 0 − 5 cannot; exchange a hundred: 10 − 5 = 5.", "Hundreds: 5 − 2 = 3.", "Thousands: 4 − 1 = 3.", "Write 3,350."],
          point="When a column is too small we exchange 1 from the next place for 10, so the value stays the same.", ell="Frame: “4,600 take away 1,250 is ___.”", tier2="Place value counters for 4,600.",
          watch="Writing 3,450 (5 − 0 in the tens). Response: “Top take away bottom: 0 − 5 needs an exchange.”",
          tools=[{"k": "column", "op": "-", "a": "4,600", "b": "1,250"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4600}],
          support=_S(["Show 4,600 with place value counters.", "Exchange 1 hundred for 10 tens.", "Take away 1 thousand, 2 hundreds, 5 tens."],
                     ["Number line: 1,250 to 4,250 is 3,000; to 4,600 is 350 more.", "3,000 + 350 = 3,350."], "“Exchange keeps the value the same.”",
                     [{"k": "numberline", "from": 1000, "to": 5000, "step": 250, "labels": [1000, 2000, 3000, 4000, 5000], "jumps": [[1250, 4250, "+ 3,000"], [4250, 4600, "+ 350"]]}])),
    _gd_s(intro="In this box we write 6/8 in simplest form.", steps=["Find a number that divides 6 and 8: 2.", "6 ÷ 2 = 3, 8 ÷ 2 = 4.", "Write 3/4."],
          point="6 eighths and 3 quarters cover the same amount; quarters are fewer, bigger parts.", ell="Frame: “6/8 is the same as ___.”", tier2="Fraction lines for eighths and quarters.",
          watch="Writing 3/8 (dividing only the numerator). Response: “Divide the numerator and the denominator.”",
          tools=[{"k": "fractionlines", "dens": [4, 8], "marks": [{"den": 4, "num": 3}, {"den": 8, "num": 6}]}],
          support=_S(["Lay 6 eighth strips next to 3 quarter strips.", "They are the same length."], ["Draw a bar of 8, shade 6.", "Ring the parts in 2s: 3 of 4."],
                     "“Same amount, bigger parts: 3 quarters.”", [FBR(8, 6), FBR(4, 3)])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (27 Nov, pilot; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Fraction x fraction: the area model (planned: a 1 by 1 square cut one way by one fraction and the other way by the other,
# the overlap is the product) is the best tool; until it is built the grid (the same square on squares) stands in second,
# then a fraction bar or fraction wall for the product or simplest form.
from lessons import set_best  # noqa: E402
AM = lambda a, b, **k: dict({"k": "areamodel", "mode": "fraction", "a": a, "b": b}, **k)
GR = lambda c, r: {"k": "grid", "cols": c, "rows": r}
FBP = lambda d, s: {"k": "fractionbar", "den": d, "shaded": s}
set_best(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "hit": [7, 9]}, {"k": "array", "rows": 7, "cols": 9, "split": 5}, {"k": "areamodel", "a": 7, "b": 9, "split": [[7], [5, 4]]}],
        [{"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2},
         {"k": "numberline", "from": 0, "to": 2, "den": 5, "labels": "ends", "jumps": [[0, "3/5", "3/5"], ["3/5", "6/5", "3/5"]]},
         {"k": "mixedfrac", "num": 6, "den": 5}],
        [{"k": "column", "op": "-", "a": "4,600", "b": "1,250"},
         {"k": "numberline", "from": 1000, "to": 5000, "open": True, "jumps": [[1250, 2000, "+750"], [2000, 4600, "+2,600"]]},
         {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4600}],
        [{"k": "fractionstrips", "dens": [1, 4, 8], "shade": {"8": 6, "4": 3}, "line": "3/4"},
         {"k": "fractionlines", "dens": [4, 8], "marks": [{"den": 4, "num": 3}, {"den": 8, "num": 6}]}, FBP(8, 6)],
    ],
    "prereq": [
        [{"k": "fractionofset", "total": 6, "num": 1, "den": 3}, {"k": "barmodel", "mode": "share", "total": 6, "groups": 3, "each": "?", "answer": 2},
         {"k": "equalgroups", "groups": 3, "each": 2, "total": 6}],
        [{"k": "fractionbar", "den": 3, "shaded": 8, "bars": 3},
         {"k": "numberline", "from": 0, "to": 3, "den": 3, "labels": "ends", "jumps": [[0, "2/3", "2/3"], ["2/3", "4/3", "2/3"], ["4/3", 2, "2/3"], [2, "8/3", "2/3"]]},
         {"k": "mixedfrac", "num": 8, "den": 3}],
        [{"k": "factorpairs", "n": 40}, {"k": "factorpairs", "n": 6}, {"k": "multchart", "col": 2}],
    ],
    "ido": [
        [AM("1/2", "1/3"), GR(2, 3), FBP(6, 1)],
        [AM("2/3", "4/5"), GR(3, 5), FBP(15, 8)],
    ],
    "wedo": [
        [AM("1/4", "1/3"), GR(4, 3), FBP(12, 1)],
        [AM("3/4", "1/2"), GR(4, 2), FBP(8, 3)],
        [{"k": "mixedfrac", "num": 12, "den": 5}, {"k": "fractionbar", "den": 5, "shaded": 12, "bars": 3},
         {"k": "numberline", "from": 0, "to": 3, "den": 5, "labels": "ends", "marks": [{"at": "12/5", "show": "?"}]}],
        [AM("2/3", "3/4"), {"k": "fractionstrips", "dens": [1, 2, 12], "shade": {"12": 6, "2": 1}, "line": "1/2"}, GR(3, 4)],
    ],
    "youdo": [
        [AM("1/2", "1/4"), GR(2, 4), FBP(8, 1)],
        [AM("1/3", "1/5"), GR(3, 5), FBP(15, 1)],
        [AM("2/3", "1/2"), GR(3, 2), {"k": "fractionstrips", "dens": [1, 3, 6], "shade": {"6": 2, "3": 1}, "line": "1/3"}],
        [AM("2/3", "4/5"), GR(3, 5)],
        [AM("3/8", "2/5"), GR(8, 5), {"k": "factorpairs", "n": 40}],
        [AM("1/10", "1/?", answer=5), {"k": "multchart", "col": 10, "hit": [5, 10]}],
        [AM("4/5", "2/3", units="m"), GR(5, 3)],
        [AM("3/4", "1/2", units="m"), GR(4, 2), GR(3, 8)],
    ],
    "exit": [
        [AM("1/5", "1/2"), GR(5, 2)],
        [AM("3/4", "2/9"), GR(4, 9)],
    ],
})

# the Visual / concrete support card's own tools (Tim, 27 Nov): (concrete_tool, visual_tool) per problem. Concrete =
# folding a paper square into columns and rows (planned paperfold, square mode) or fraction strips (planned
# fractionstrips); visual = the grid the card asks students to draw (built), or a bar / number line.
from lessons import set_support_tools  # noqa: E402
SQ = lambda c, sc, r, sr: {"k": "paperfold", "shape": "square", "cols": c, "shadeCols": sc, "rows": r, "shadeRows": sr}
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 63, "rows": 9}, {"k": "array", "rows": 7, "cols": 9}),
        ({"k": "fractionstrips", "dens": [1, 5]}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "labels": "ends", "jumps": [[0, "3/5", "3/5"], ["3/5", "6/5", "3/5"]]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4600}, {"k": "numberline", "from": 1000, "to": 5000, "open": True, "jumps": [[1250, 4250, "+3,000"], [4250, 4600, "+350"]]}),
        ({"k": "fractionstrips", "dens": [1, 4, 8], "line": "3/4"}, FBP(8, 6)),
    ],
    "prereq": [({"k": "equalgroups", "groups": 3, "each": 2, "total": 6}, {"k": "barmodel", "mode": "share", "total": 6, "groups": 3, "each": "?", "answer": 2}),
               ({"k": "fractionstrips", "dens": [1, 3]}, {"k": "fractionbar", "den": 3, "shaded": 8, "bars": 3}),
               ({"k": "fractionstrips", "dens": [1, 20, 40], "line": "3/20"}, [FBP(40, 6), FBP(20, 3)])],
    "ido": [(SQ(2, 1, 3, 1), GR(2, 3)), (SQ(3, 2, 5, 4), GR(3, 5))],
    "wedo": [(SQ(4, 1, 3, 1), GR(4, 3)), (SQ(4, 3, 2, 1), GR(4, 2)),
             ({"k": "fractionstrips", "dens": [1, 5]}, {"k": "fractionbar", "den": 5, "shaded": 12, "bars": 3}), (SQ(3, 2, 4, 3), GR(3, 4))],
    "youdo": [(SQ(2, 1, 4, 1), GR(2, 4)), (SQ(3, 1, 5, 1), GR(3, 5)), (SQ(3, 2, 2, 1), GR(3, 2)), (SQ(3, 2, 5, 4), GR(3, 5)),
              (SQ(8, 3, 5, 2), GR(8, 5)), (SQ(10, 1, 5, 1), GR(10, 5)), (SQ(5, 4, 3, 2), GR(5, 3)), (SQ(4, 3, 2, 1), [GR(4, 2), GR(3, 8)])],
    "exit": [(SQ(5, 1, 2, 1), GR(5, 2)), (SQ(4, 3, 9, 2), GR(4, 9))],
})
