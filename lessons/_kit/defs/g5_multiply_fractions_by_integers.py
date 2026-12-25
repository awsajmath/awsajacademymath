"""G5 · Multiply fractions by integers. WRM Y6 Autumn Block 4 (Fractions B) Step 1.
Sources: the step's teaching slides, worksheet (2/5 × 4 on bars, patterns in 1/3 × 1 to 6, 2 2/5 × 3 on bars, match
the calculations, answers in simplest form, missing numbers, Tamim's dog food, towers of gray and red blocks), TA
pre-teach, true or false and its Guide D teaching guide (Curriculum Hub).
Core idea (Guide D): fraction × integer is repeated addition: multiply the numerator, keep the denominator, then
simplify or write a mixed number (2/5 × 4 = 8/5 = 1 3/5). A mixed number × integer: break apart, multiply the whole and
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
# picture fixes (G5): "Use the bars" problems show the multiplication with the bars (the slide showed the bars only)
# and color each group of fifths (4 groups of 2 fifths), so the picture shows which multiplication it is
from defs._g5_pics import group_bars as _gb  # noqa: E402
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
        dict(q=f'Write in simplest form.{V((9, 12), "=", FB_, fs=40)}', a="3 quarters", slide="Write 9 twelfths in simplest form.", strand="Fractions", when="last month"),
        dict(q=calc("3.45 + 1.2 ="), a="4.65", slide="3.45 + 1.2 = ___", strand="Decimals", when="last term", calc=True),
        dict(q=f'Complete.{V((3, 8), "+", (4, 8), "=", FB_, fs=40)}', a="7 eighths", slide="3 eighths + 4 eighths = ___", strand="Fractions", when="last week"),
    ],
    prereq=[
        dict(q=f'Complete.{V((2, 7), "+", (2, 7), "+", (2, 7), "=", FB_, fs=34)}', a="6/7", slide="2/7 + 2/7 + 2/7 = ___"),
        dict(q=f'Write as a mixed number.{V((13, 5), "=", MB, fs=40)}', a="2 3/5", slide="Write 13/5 as a mixed number."),
        dict(q=f'Complete.{V("4", "×", (1, 6), "=", FB_, fs=40)}', a="4/6", slide="4 × 1/6 = ___"),
    ],
    intro=dict(
        vocab=[("integer", "a whole number, like 4"), ("mixed number", "a whole number and a fraction: 1 and 3 fifths"),
               ("simplest form", "the numerator and denominator cannot be divided by the same number")],
        svg=col(BAR(5, 8, w=380, h=38), E((2, 5), "×", "4", "=", (8, 5), "=", ("m", 1, 3, 5), fs=34), gap=10),
        rule="Multiply the numerator by the integer. Keep the denominator. Then simplify or write a mixed number.",
        stem="___ lots of ___ fifths is ___ fifths.",
    ),
    ido=[
        dict(prompt="Find 2/5 × 4. Use the bars. Write the answer 2 ways.", svg=_gb(5, 4, 2),
             work=V((2, 5), "×", "4", "=", FB_, "=", MB), a="8/5 = 1 3/5"),
        dict(prompt="Find 2 1/5 × 3. Break apart the mixed number. Multiply each part.", svg=BAR(5, 11, n=3, w=360, h=34),
             work=PART(2, 1, 5, 3), a="2 × 3 = 6; 1/5 × 3 = 3/5; 2 1/5 × 3 = 6 3/5"),
    ],
    wedo=[
        dict(prompt="Write the answer as a mixed number in simplest form.", svg="",
             work=V((3, 4), "×", "2", "=", FB_, "=", MB), a="6/4 = 1 2/4 = 1 1/2"),
        dict(prompt="Write the answer as a mixed number in simplest form.", svg="",
             work=V((5, 12), "×", "4", "=", FB_, "=", MB), a="20/12 = 1 8/12 = 1 2/3"),
        dict(prompt="Break apart the mixed number. Multiply each part.", svg="",
             work=PART(1, 1, 2, 3), a="1 × 3 = 3; 1/2 × 3 = 3/2 = 1 1/2; 1 1/2 × 3 = 4 1/2"),
        dict(prompt="How many cans does the dog eat in 4 weeks?", svg=story(["A dog eats", ("m", 3, 1, 2)], ["cans of food a week."], fs=34),
             work=True, a="3 × 4 = 12; 1/2 × 4 = 2; 12 + 2 = 14 cans"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the product.", svg="", work=V((2, 7), "×", "3", "=", FB_), a="6/7"),
        dict(stars=1, prompt="Find 3/5 × 2. Use the bars. Write the answer 2 ways.", svg=_gb(5, 2, 3, w=380, h=38),
             work=V((3, 5), "×", "2", "=", FB_, "=", MB), a="6/5 = 1 1/5"),
        dict(stars=1, prompt="Find the product.", svg="", work=V("4", "×", (2, 9), "=", FB_), a="8/9"),
        dict(stars=2, prompt="Circle the answer.", svg=E((3, 4), "×", "6", "=", "?"), work=mc(["4 1/2", "3/24", "18/24", "3 1/4"]),
             a="a) 4 1/2 (18/4 = 4 2/4 = 4 1/2)"),
        dict(stars=2, prompt="Break apart the mixed number. Multiply each part.", svg="", work=PART(2, 2, 5, 3),
             a="2 × 3 = 6; 2/5 × 3 = 6/5 = 1 1/5; 7 1/5"),
        dict(stars=2, prompt="Write the answer in simplest form.", svg="", work=V((2, 9), "×", "3", "=", FB_, "=", FB_), a="6/9 = 2/3"),
        dict(stars=3, prompt="True or false? Explain why.", svg=E((3, 8), "×", "4", "=", ("m", 1, 1, 2)),
             work=choices(["True", "False"]) + '<p class="frame">Because ___</p>', a="True. 12/8 = 1 4/8 = 1 1/2."),
        dict(stars=3, prompt="How tall is the tower?", svg=story(["Gray block:", ("m", 2, 1, 4), "cm"], ["Red block:", ("m", 1, 1, 2), "cm"],
                                                                   ["Joud stacks 4 gray"], ["and 2 red blocks."], fs=34),
             work=True, a="2 1/4 × 4 = 9 cm; 1 1/2 × 2 = 3 cm; 9 + 3 = 12 cm"),
    ],
    exit=[
        dict(prompt="Write the answer 2 ways.", svg="", work=V((3, 7), "×", "4", "=", FB_, "=", MB), a="12/7 = 1 5/7"),
        dict(prompt="Find the product.", svg="", work=V(("m", 1, 3, 4), "×", "3", "=", MB), a="5 1/4"),
    ],
)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 4 · Step 1 · Multiply fractions by integers"
L["guide_url"] = "https://drive.google.com/file/d/1FdTMejHLxyKQUI7WqWjvoXME5Sn5k-EI/view"
L["guide"] = guide(
    one="Fraction × integer is repeated addition of the fraction: multiply the numerator, keep the denominator, then simplify or convert: “4 lots of 2 fifths is 8 fifths.”",
    dnm="the denominator never changes (2/5 × 4 is 8/5, not 8/20). For a mixed number, multiply BOTH the whole and the fraction (2 1/5 × 3 = 6 3/5, not 6 1/5).",
    model="Fraction bars (one bar per whole), then a 3-line break apart for mixed numbers: whole × integer, fraction × integer, total.",
    avoid="Multiplying the denominator. Multiplying only the whole part of a mixed number. Fraction × fraction (next step).",
    strands=["multiply facts", "simplest form", "add decimals", "add fractions"],
    checks=["2/7 + 2/7 + 2/7 = 6/7.", "13/5 = 2 3/5.", "4 × 1/6 = 4/6."],
    gate="if repeated addition of a fraction is not secure, shade 2 fifths again and again on bars first (instructional assistant pre-teach).",
    vocab=[("integer", "a whole number, like 4"), ("mixed number", "a whole number and a fraction: 1 and 3 fifths"),
           ("simplest form", "the numerator and denominator cannot be divided by the same number")],
    words=["“How many lots of 2 fifths?”", "“The parts stay fifths.”", "“Is it more than 1 whole? Convert it.”", "“Can you simplify?”"],
    routine="Say it in words, multiply the numerator, keep the denominator, convert, simplify. Mixed numbers: break apart first.",
    route=["2/5 × 4 on bars: 8 fifths = 8/5 = 1 3/5.", "2 1/5 × 3: 2 × 3 = 6, 1/5 × 3 = 3/5, total 6 3/5."],
    ido_watch=["<b>8/20</b>: “Did the parts change size? Count the fifths.”", "<b>2 1/5 × 3 = 6 1/5</b>: “Multiply the fraction too.”"],
    talk="Partner A multiplies the whole, partner B multiplies the fraction; then put them together. Swap.",
    wedo_watch=["<b>Leaves 6/4</b>: “Is it more than 1? Simplest form?”", "<b>12 cans</b> (forgot the half): “3 1/2 is 3 and 1 half. Multiply both.”"],
    stuck="Draw one bar per whole; shade the fraction once per lot; count wholes and parts.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and the Mixed numbers tool ready.",
    skip="Protect: fraction × integer with conversion; mixed number × integer by breaking apart. Leave the true or false and the tower problem until this is secure.",
    exits=["3/7 × 4 = 12/7 = 1 5/7. Shows: numerator rule and converting.", "1 3/4 × 3 = 3 + 9/4 = 5 1/4. Shows: breaks apart a mixed number."],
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
        N("We find 2 1/5 × 3 by breaking apart.", "2 1/5 is 2 and 1/5. 2 × 3 = 6; 1/5 × 3 = 3/5; together 6 3/5.",
          ["Break apart: 2 and 1/5.", "Multiply the whole: 2 × 3 = 6.", "Multiply the fraction: 1/5 × 3 = 3/5.", "Put them together: 6 3/5."],
          "Frame: “I multiply the whole: ___. I multiply the fraction: ___.”", "Mixed numbers tool: 2 1/5 three times.",
          "Writing 6 1/5. Response: “Did you multiply the fraction too?”", say="“Multiply each part.”", student="“2 1/5 × 3 = 6 3/5.”", tools=[{"k": "mixedfrac", "whole": 2, "num": 1, "den": 5}]),
    ],
    "wedo": [
        N("We find 3/4 × 2 in simplest form.", "6 quarters = 1 2/4 = 1 1/2.", ["3 × 2 = 6 quarters: 6/4.", "4 quarters = 1: 1 2/4.", "Simplify 2/4: 1 1/2."],
          "Partners: A converts, B simplifies.", "Fraction strips.", "Stopping at 6/4. Response: “Mixed number, simplest form.”", tools=[MIXT(6, 4)]),
        N("We find 5/12 × 4 in simplest form.", "20 twelfths = 1 8/12 = 1 2/3.", ["5 × 4 = 20: 20/12.", "12 twelfths = 1: 1 8/12.", "Divide 8 and 12 by 4: 1 2/3."],
          "Frame: “20 twelfths is ___ whole and ___ twelfths.”", "Multiplication chart for 20 ÷ 4.", "Writing 20/48. Response: “Twelfths stay twelfths.”", tools=[MIXT(20, 12)]),
        N("We find 1 1/2 × 3 by breaking apart.", "1 × 3 = 3; 1/2 × 3 = 3/2 = 1 1/2; 3 + 1 1/2 = 4 1/2.",
          ["Multiply the whole: 3.", "Multiply the half: 3/2 = 1 1/2.", "Add: 4 1/2."], "Frame: “3 and 1 1/2 is ___.”",
          "Draw 3 lots of 1 1/2 as bars.", "Writing 3 3/2. Response: “Convert 3/2 first.”", tools=[{"k": "mixedfrac", "whole": 1, "num": 1, "den": 2}]),
        N("We find the cans in 4 weeks.", "2 steps: 3 1/2 × 4: 3 × 4 = 12, 1/2 × 4 = 2, total 14 cans.",
          ["Write 3 1/2 × 4.", "Multiply the whole: 12.", "Multiply the half: 4 halves = 2.", "Add: 14 cans."],
          "Pre-teach “a week”. Frame: “In 4 weeks the dog eats ___ cans.”", "Draw 4 rows of 3 cans and a half can.",
          "Writing 12. Response: “What about the half cans?”", tools=[{"k": "mixedfrac", "whole": 3, "num": 1, "den": 2}]),
    ],
    "youdo": [
        N("Find 2/7 × 3.", "3 lots of 2 sevenths is 6 sevenths.", ["1. Multiply the numerator: 6.", "2. Keep 7.", "3. Write 6/7."],
          "Frame: “3 lots of 2 sevenths.”", "Shade on a strip.", "Writing 6/21. Response: “Still sevenths?”", tell="“Keep the denominator.”", tools=[FB(7, 6)]),
        N("Find 3/5 × 2 on bars.", "6 fifths: 6/5 = 1 1/5.", ["1. Count the shaded fifths: 6.", "2. Write 6/5.", "3. 5 fifths = 1: 1 1/5."],
          "Frame: “6 fifths is ___ whole and ___ fifth.”", "Count on the bars.", "Writing 6/10. Response: “Count fifths.”", tell="“Look for 1 full bar.”", tools=[FB(5, 6, 2)]),
        N("Find 4 × 2/9.", "8 ninths.", ["1. 4 × 2 = 8.", "2. Keep 9.", "3. Write 8/9."], "Frame: “4 lots of 2 ninths.”",
          "Shade 2 ninths 4 times.", "Writing 8/36. Response: “Ninths stay ninths.”", tell="“The order does not matter.”", tools=[FB(9, 8)]),
        N("Circle the product of 3/4 × 6.", "★★ 18 quarters = 4 2/4 = 4 1/2 (an assessment format: circle 1 answer).",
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
          ["1. Gray: 2 1/4 × 4 = 8 + 1 = 9 cm.", "2. Red: 1 1/2 × 2 = 3 cm.", "3. Add: 12 cm."], "Frame: “The gray blocks are ___. The red blocks are ___.”",
          "Draw the tower block by block.", "Adding 2 1/4 + 1 1/2 once. Response: “How many of each block?”",
          tell="“Work on the grid. One step at a time.”", reveals="Multi-step problem. Skip if overloaded.", tools=[{"k": "mixedfrac", "whole": 2, "num": 1, "den": 4}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [9, 3], "answer": 12}]),
    ],
    "exit": [
        N("Find 3/7 × 4.", "3 sevenths 4 times is 12 sevenths: 12/7 = 1 5/7.", ["Multiply the numerator.", "Convert."], "Read the task aloud once.", "No prompting.",
          "Writing 12/28. Note it for tomorrow.", reveals="Numerator rule and conversion.", tools=[{"k": "fractionbar", "den": 7, "shaded": 12, "bars": 2}, MIXT(12, 7)]),
        N("Find 1 3/4 × 3.", "1 × 3 = 3; 3/4 × 3 = 9/4 = 2 1/4; 3 + 2 1/4 = 5 1/4.", ["Break apart.", "Multiply both parts.", "Recombine."], "Read the task aloud once.", "No prompting.",
          "Writing 3 9/4 or 3 3/4. Note it for tomorrow.", reveals="Breaks apart a mixed number.", tools=[{"k": "mixedfrac", "whole": 1, "num": 3, "den": 4}]),
    ],
})


# ---------- 26 Nov additions (qw6): support card on every problem, warm-up guides with tools ----------
from lessons import _gd


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def _cards(kind, cards):
    assert len(cards) == len(L[kind]), (kind, len(cards), len(L[kind]))
    for p, c in zip(L[kind], cards):
        p["guide"] = p.get("guide", "") + c


from math import gcd as _gcd
FBA = lambda d, k: {"k": "fractionbar", "den": d, "shaded": k, "bars": max(1, -(-k // d))}


def MF(n, d, k):
    """support: n/d × k."""
    t = n * k
    w, r = divmod(t, d)
    g = _gcd(r, d) if r else d
    mixed = f"{w} {r}/{d}" if w and r else (str(w) if not r else f"{r}/{d}")
    simp = f" = {w} {r // g}/{d // g}" if r and g > 1 and w else (f" = {r // g}/{d // g}" if r and g > 1 else "")
    return _sup([f"Make {k} groups of {n} fraction pieces labeled 1/{d}.", f"Count all the pieces: {t} pieces of 1/{d}, so {t}/{d}.",
                 (f"Fill whole bars with {d} pieces each: {w} whole{'s' if w != 1 else ''} and {r}/{d} left." if w else "It is less than 1 whole.")],
                [f"Draw {k} jumps of {n}/{d} on a number line from 0.", f"It lands on {t}/{d} = {mixed}{simp}."],
                f"“{k} lots of {n}/{d}. The parts stay 1/{d} in size; we have {t} of them.”",
                [FBA(d, t), {"k": "mixedfrac", "num": t, "den": d}, {"k": "numberline", "from": 0, "to": max(1, -(-t // d)), "den": d,
                                                                     "jumps": [[i * n / d, (i + 1) * n / d, ""] for i in range(k)]}])


def MM(w, n, d, k):
    """support: w n/d × k by breaking apart."""
    t = n * k
    ww, r = divmod(t, d)
    return _sup([f"Make {w} n/d with fraction strips: {w} whole bar{'s' if w > 1 else ''} and {n}/{d}.".replace("n/d", f"{n}/{d}"), f"Make it {k} times.",
                 f"Wholes: {w} × {k} = {w * k}. Parts: {k} × {n}/{d} = {t}/{d}" + (f" = {ww} {r}/{d}." if ww and r else (f" = {ww}." if ww else ".")),
                 "Put them together."],
                [f"Part-whole model: {w} {n}/{d} split into {w} and {n}/{d}.", "Multiply each part by " + str(k) + ", then add."],
                "“Multiply the wholes, multiply the fraction, then add them.”",
                [{"k": "mixedfrac", "whole": w, "num": n, "den": d}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [w * k, f"{t}/{d}"]}])


_cards("prereq", [
    _sup(["Take 3 pieces of 2/7: 2 + 2 + 2 sevenths.", "Count: 6 sevenths."], ["Bar of 7: shade 2, 2, 2."], "“Same size parts. Add how many.”", [FBA(7, 6)]),
    _sup(["Take 13 fifth pieces.", "Fill bars with 5 pieces each: 2 bars.", "3 fifths left: 2 3/5."], ["3 bars of 5: shade 13 parts."], "“5 fifths make 1 whole.”",
         [FBA(5, 13), {"k": "mixedfrac", "num": 13, "den": 5}]),
    MF(1, 6, 4),
])
_cards("ido", [MF(2, 5, 4), MM(2, 1, 5, 3)])
_cards("wedo", [MF(3, 4, 2), MF(5, 12, 4), MM(1, 1, 2, 3),
                _sup(["Take 3 1/2 paper cans for 1 week.", "Make 4 weeks: 4 × 3 = 12 whole cans, 4 halves = 2 cans.", "12 + 2 = 14 cans."],
                     ["Bar model: 4 bars of 3 1/2."], "“4 weeks: 4 lots of 3 1/2.”", [{"k": "mixedfrac", "whole": 3, "num": 1, "den": 2}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": "3 1/2", "total": "?", "answer": 14}])])
_cards("youdo", [MF(2, 7, 3), MF(3, 5, 2), MF(2, 9, 4), MF(3, 4, 6), MM(2, 2, 5, 3), MF(2, 9, 3), MF(3, 8, 4),
                 _sup(["Gray: 4 blocks of 2 1/4: 4 × 2 = 8 and 4 quarters = 1. 9 cm.", "Red: 2 blocks of 1 1/2: 2 + 1 = 3 cm.", "Stack them: 9 + 3 = 12 cm."],
                      ["Draw the tower: 4 gray blocks and 2 red blocks with their heights."], "“Multiply each kind of block, then add.”",
                      [{"k": "mixedfrac", "whole": 2, "num": 1, "den": 4}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [9, 3], "answer": 12}])])
_cards("exit", [MF(3, 7, 4), MM(1, 3, 4, 3)])

L["warm4_guides"] = [
    _gd(intro="In this box we use a times fact.", steps=["6 × 8: 5 × 8 = 40.", "1 more 8: 48."], point="6 eights is 5 eights and 1 more eight.",
        ell="Frame: “6 times 8 is ___.”", tier2="Multiplication chart: row 6, column 8.", watch="Writing 46 or 56.", tools=[{"k": "multchart", "row": 6, "col": 8}],
        support=dict(concrete=["Make 6 rows of 8 counters.", "5 rows are 40. 1 more row: 48."], visual=["Array 6 by 8 split after 5 rows."], say="“5 eights and 1 more eight.”",
                     tools=[{"k": "array", "rows": 6, "cols": 8, "showTotal": True}])),
    _gd(intro="In this box we simplify a fraction.", steps=["Find a number that divides 9 and 12: 3.", "9 ÷ 3 = 3. 12 ÷ 3 = 4.", "3/4."],
        point="9/12 and 3/4 cover the same part of the bar; the parts are just bigger.", ell="Frame: “9/12 is the same as ___.”",
        tier2="Fraction strips: twelfths under quarters.", watch="Dividing only the top.", tools=[{"k": "fractionlines", "dens": [4, 12], "marks": ["9/12", "3/4"]}],
        support=dict(concrete=["Lay 9 twelfth pieces under a quarters strip.", "They match 3 quarters."], visual=["Bar of 12 with 9 shaded; group the parts in 3s."],
                     say="“Same amount, bigger parts.”", tools=[{"k": "fractionlines", "dens": [4, 12], "marks": ["9/12", "3/4"]}])),
    _gd(intro="In this box we add decimals.", steps=["Line up the decimal points: 3.45 and 1.20.", "Add hundredths, tenths, ones.", "4.65."],
        point="We add the same place values: tenths to tenths.", ell="Frame: “3.45 plus 1.2 is ___.”", tier2="Place value chart.", watch="Writing 3.57 (lining up the right ends).",
        tools=[{"k": "column", "op": "+", "a": 3.45, "b": 1.2}],
        support=dict(concrete=["Make 3.45 and 1.2 with place value counters.", "Put the same columns together.", "4 ones, 6 tenths, 5 hundredths."],
                     visual=["Place value chart with both numbers lined up."], say="“Tenths go with tenths.”",
                     tools=[{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 3.45}, {"k": "column", "op": "+", "a": 3.45, "b": 1.2}])),
    _gd(intro="In this box we add fractions with the same denominator.", steps=["Both are eighths.", "3 eighths + 4 eighths = 7 eighths."], point="Same size parts: add how many parts.",
        ell="Frame: “3 eighths and 4 eighths is ___ eighths.”", tier2="Fraction strip of 8.", watch="Writing 7/16.", tools=[FBA(8, 7)],
        support=dict(concrete=["Take 3 eighth pieces and 4 eighth pieces.", "Count: 7 eighths."], visual=["Bar of 8: shade 3, then 4 more."], say="“The parts are still eighths.”",
                     tools=[FBA(8, 7), {"k": "fractionlines", "dens": [8], "marks": ["3/8", "7/8"]}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# fractionbar numberline mixedfrac barmodel (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "row": 6, "col": 8}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "areamodel", "a": 6, "b": 8, "split": [[6], [5, 3]]}],
        [{"k": "fractionlines", "dens": [4, 12], "marks": ["9/12", "3/4"]}, {"k": "fractionstrips", "dens": [1, 4, 12], "line": "9/12"}],
        [{"k": "column", "op": "+", "a": 3.45, "b": 1.2}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 3.45}, {"k": "base10", "a": 3.45, "b": 1.2, "op": "+", "whole": "flat"}],
        [{"k": "fractionbar", "den": 8, "shaded": 7, "bars": 1}, {"k": "fractionlines", "dens": [8], "marks": ["3/8", "7/8"]}, {"k": "fractionstrips", "dens": [1, 8], "line": "3/8"}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 7, "shaded": 6}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "labels": "ends", "marks": [{"at": "6/7", "show": "?", "answer": "6/7"}]}, {"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 6}}],
        [{"k": "fractionbar", "den": 5, "shaded": 13, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 5, "labels": "ends", "marks": [{"at": "13/5", "show": "?", "answer": "13/5"}]}, {"k": "mixedfrac", "num": 13, "den": 5}],
        [{"k": "fractionbar", "den": 6, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "jumps": [[0.0, 0.16666666666666666, ""], [0.16666666666666666, 0.3333333333333333, ""], [0.3333333333333333, 0.5, ""], [0.5, 0.6666666666666666, ""]]}, {"k": "mixedfrac", "num": 4, "den": 6}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 5, "shaded": 8, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "jumps": [[0.0, 0.4, ""], [0.4, 0.8, ""], [0.8, 1.2, ""], [1.2, 1.6, ""]]}, {"k": "mixedfrac", "num": 8, "den": 5}],
        [{"k": "fractionbar", "den": 5, "shaded": 11, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 5, "labels": "ends", "marks": ["11/5"]}, {"k": "mixedfrac", "whole": 2, "num": 1, "den": 5}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 4, "shaded": 6, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "jumps": [[0.0, 0.75, ""], [0.75, 1.5, ""]]}, {"k": "mixedfrac", "num": 6, "den": 4}],
        [{"k": "fractionbar", "den": 12, "shaded": 20, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 12, "jumps": [[0.0, 0.4166666666666667, ""], [0.4166666666666667, 0.8333333333333334, ""], [0.8333333333333334, 1.25, ""], [1.25, 1.6666666666666667, ""]]}, {"k": "mixedfrac", "num": 20, "den": 12}],
        [{"k": "fractionbar", "den": 2, "shaded": 3, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 2, "labels": "ends", "marks": ["3/2"]}, {"k": "mixedfrac", "whole": 1, "num": 1, "den": 2}],
        [{"k": "fractionbar", "den": 2, "shaded": 7, "bars": 4}, {"k": "numberline", "from": 0, "to": 4, "den": 2, "labels": "ends", "marks": ["7/2"]}, {"k": "mixedfrac", "whole": 3, "num": 1, "den": 2}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 7, "shaded": 6}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "jumps": [[0.0, 0.2857142857142857, ""], [0.2857142857142857, 0.5714285714285714, ""], [0.5714285714285714, 0.8571428571428571, ""]]}, {"k": "mixedfrac", "num": 6, "den": 7}],
        [{"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "jumps": [[0.0, 0.6, ""], [0.6, 1.2, ""]]}, {"k": "mixedfrac", "num": 6, "den": 5}],
        [{"k": "fractionbar", "den": 9, "shaded": 8}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "jumps": [[0.0, 0.2222222222222222, ""], [0.2222222222222222, 0.4444444444444444, ""], [0.4444444444444444, 0.6666666666666666, ""], [0.6666666666666666, 0.8888888888888888, ""]]}, {"k": "mixedfrac", "num": 8, "den": 9}],
        [{"k": "fractionbar", "den": 4, "shaded": 18, "bars": 5}, {"k": "numberline", "from": 0, "to": 5, "den": 4, "jumps": [[0.0, 0.75, ""], [0.75, 1.5, ""], [1.5, 2.25, ""], [2.25, 3.0, ""], [3.0, 3.75, ""], [3.75, 4.5, ""]]}, {"k": "mixedfrac", "num": 18, "den": 4}],
        [{"k": "fractionbar", "den": 5, "shaded": 12, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 5, "labels": "ends", "marks": ["12/5"]}, {"k": "mixedfrac", "whole": 2, "num": 2, "den": 5}],
        [{"k": "fractionbar", "den": 9, "shaded": 6}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "jumps": [[0.0, 0.2222222222222222, ""], [0.2222222222222222, 0.4444444444444444, ""], [0.4444444444444444, 0.6666666666666666, ""]]}, {"k": "mixedfrac", "num": 6, "den": 9}],
        [{"k": "fractionbar", "den": 8, "shaded": 12, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 8, "jumps": [[0.0, 0.375, ""], [0.375, 0.75, ""], [0.75, 1.125, ""], [1.125, 1.5, ""]]}, {"k": "mixedfrac", "num": 12, "den": 8}],
        [{"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 4, "labels": "ends", "marks": ["9/4"]}, {"k": "mixedfrac", "whole": 2, "num": 1, "den": 4}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 7, "shaded": 12, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 7, "jumps": [[0.0, 0.42857142857142855, ""], [0.42857142857142855, 0.8571428571428571, ""], [0.8571428571428571, 1.2857142857142858, ""], [1.2857142857142858, 1.7142857142857142, ""]]}, {"k": "mixedfrac", "num": 12, "den": 7}],
        [{"k": "fractionbar", "den": 4, "shaded": 7, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "labels": "ends", "marks": ["7/4"]}, {"k": "mixedfrac", "whole": 1, "num": 3, "den": 4}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 48, "rows": 8}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}),
        ({"k": "fractionlines", "dens": [4, 12], "marks": ["9/12", "3/4"]}, {"k": "fractionstrips", "dens": [1, 4, 12], "line": "9/12"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": 3.45}, {"k": "column", "op": "+", "a": 3.45, "b": 1.2}),
        ({"k": "fractionbar", "den": 8, "shaded": 7, "bars": 1}, {"k": "fractionlines", "dens": [8], "marks": ["3/8", "7/8"]}),
    ],
    "prereq": [
        ({"k": "fractionbar", "den": 7, "shaded": 6, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "labels": "ends", "marks": [{"at": "6/7", "show": "?", "answer": "6/7"}]}),
        ({"k": "fractionbar", "den": 5, "shaded": 13, "bars": 3}, {"k": "mixedfrac", "num": 13, "den": 5}),
        ({"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 4}}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "jumps": [[0.0, 0.16666666666666666, ""], [0.16666666666666666, 0.3333333333333333, ""], [0.3333333333333333, 0.5, ""], [0.5, 0.6666666666666666, ""]]}),
    ],
    "ido": [
        ({"k": "fractionstrips", "dens": [1, 5]}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "jumps": [[0.0, 0.4, ""], [0.4, 0.8, ""], [0.8, 1.2, ""], [1.2, 1.6, ""]]}),
        ({"k": "fractionstrips", "dens": [1, 5]}, {"k": "mixedfrac", "whole": 2, "num": 1, "den": 5}),
    ],
    "wedo": [
        ({"k": "fractionstrips", "dens": [1, 4]}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "jumps": [[0.0, 0.75, ""], [0.75, 1.5, ""]]}),
        ({"k": "fractionstrips", "dens": [1, 12]}, {"k": "numberline", "from": 0, "to": 2, "den": 12, "jumps": [[0.0, 0.4166666666666667, ""], [0.4166666666666667, 0.8333333333333334, ""], [0.8333333333333334, 1.25, ""], [1.25, 1.6666666666666667, ""]]}),
        ({"k": "fractionstrips", "dens": [1, 2]}, {"k": "mixedfrac", "whole": 1, "num": 1, "den": 2}),
        ({"k": "fractionbar", "den": 2, "shaded": 7, "bars": 4}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": "3 1/2", "total": "?", "answer": 14}),
    ],
    "youdo": [
        ({"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 6}}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "jumps": [[0.0, 0.2857142857142857, ""], [0.2857142857142857, 0.5714285714285714, ""], [0.5714285714285714, 0.8571428571428571, ""]]}),
        ({"k": "fractionstrips", "dens": [1, 5]}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "jumps": [[0.0, 0.6, ""], [0.6, 1.2, ""]]}),
        ({"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 8}}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "jumps": [[0.0, 0.2222222222222222, ""], [0.2222222222222222, 0.4444444444444444, ""], [0.4444444444444444, 0.6666666666666666, ""], [0.6666666666666666, 0.8888888888888888, ""]]}),
        ({"k": "fractionstrips", "dens": [1, 4]}, {"k": "numberline", "from": 0, "to": 5, "den": 4, "jumps": [[0.0, 0.75, ""], [0.75, 1.5, ""], [1.5, 2.25, ""], [2.25, 3.0, ""], [3.0, 3.75, ""], [3.75, 4.5, ""]]}),
        ({"k": "fractionstrips", "dens": [1, 5]}, {"k": "mixedfrac", "whole": 2, "num": 2, "den": 5}),
        ({"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 6}}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "jumps": [[0.0, 0.2222222222222222, ""], [0.2222222222222222, 0.4444444444444444, ""], [0.4444444444444444, 0.6666666666666666, ""]]}),
        ({"k": "fractionstrips", "dens": [1, 8]}, {"k": "numberline", "from": 0, "to": 2, "den": 8, "jumps": [[0.0, 0.375, ""], [0.375, 0.75, ""], [0.75, 1.125, ""], [1.125, 1.5, ""]]}),
        ({"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3}, {"k": "mixedfrac", "whole": 2, "num": 1, "den": 4}),
    ],
    "exit": [
        ({"k": "fractionstrips", "dens": [1, 7]}, {"k": "numberline", "from": 0, "to": 2, "den": 7, "jumps": [[0.0, 0.42857142857142855, ""], [0.42857142857142855, 0.8571428571428571, ""], [0.8571428571428571, 1.2857142857142858, ""], [1.2857142857142858, 1.7142857142857142, ""]]}),
        ({"k": "fractionstrips", "dens": [1, 4]}, {"k": "mixedfrac", "whole": 1, "num": 3, "den": 4}),
    ],
})
