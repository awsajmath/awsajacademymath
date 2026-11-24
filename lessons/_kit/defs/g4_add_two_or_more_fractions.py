"""G4 · Add two or more fractions (Grade 4 lesson built from the Grade 3 source step).
Sources: WRM Y4 Spring Block 3 (Fractions) Step 11 teaching slides, worksheet, TA pre-teach, TA worksheet, answers,
true or false and its Guide D teaching guide (Curriculum Hub; the site lists it as G3 block 7 step 11). Same
denominators only: add 2 or 3 fractions, and write totals greater than 1 as a mixed number (the Grade 4 link to this
week's lessons). Pictures are redrawn (defs/_wk14g4.py): one bar per sum with each fraction in its own color, part-whole
models with 2 or 3 parts, equation rows with write-in boxes."""
from lessons import BOX, choices
from defs._wk14g4 import (xeq, sumbar, pwf, bubble, col, row, fbars, R, frame, vis, guide, P, finish5, warm_note, learn_note,
                          same_note, M, MIX, FB, NL, PW, C1)

E = lambda *items, fs=46: xeq(list(items), fs=fs)
MC = lambda c: {"k": "multchart", "col": c}

L = dict(
    id="G4_Add_two_or_more_fractions", warm_h=30, check_h=48,
    tools=["fractionbar", "numberline", "partwhole", "fractionlines"],
    grade="Grade 4",
    title="Add two or more fractions",
    ican="I can add 2 or 3 fractions with the same denominator.",
    ccss="4.NF.B.3",
    wrm="WRM Year 4 · Spring Block 3 · Step 11",
    student_intro="In this lesson we will add 2 or 3 fractions with the same denominator.",
    warm4=[
        dict(q='<p class="big">36 ÷ 4 =</p>', a="9", slide="36 ÷ 4 = ___", strand="Divide", when="fluency", calc=True),
        dict(q=f'Complete the pattern.<div class="vis">{xeq(["7,", "14,", "21,", "box", ",", "box"], fs=40)}</div>', a="28, 35", slide="Complete the pattern: 7, 14, 21, ___, ___",
             strand="Patterns", when="last month", calc=False),
        dict(q=f'Find the time 25 minutes after 3:40.{frame(BOX)}', a="4:05", slide="Find the time 25 minutes after 3:40.",
             strand="Time", when="last term", calc=False),
        dict(q='<p class="big">23 × 14 =</p>', a="322", slide="23 × 14 = ___", strand="Multiply", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Count in fifths.<div class="vis">{xeq([(1, 5), ",", (2, 5), ",", (None, 5)], fs=50)}</div>', a="3/5",
             slide="Count in fifths: 1/5, 2/5, ___"),
        dict(q=f'Write the fraction shaded.<div class="vis">{col(fbars([R(8, 3, lab=None)], unit=260, h=50, label=False), xeq([(None, 8)], fs=44), gap=8)}</div>',
             a="3/8", slide="What fraction is shaded? 3 of 8 equal parts."),
        dict(q=f'<div class="vis">{xeq([(6, 6), "=", "box"], fs=50)}</div>', a="1", slide="6/6 = ___"),
    ],
    intro=dict(
        vocab=[("numerator", "the top number: how many parts"), ("denominator", "the bottom number: equal parts in 1 whole"),
               ("sum", "the answer when we add")],
        svg=col(sumbar(5, [1, 2], unit=320), xeq([(1, 5), "+", (2, 5), "=", (3, 5)], fs=36), gap=8),
        rule="When the denominators are the same, add the numerators. The denominator stays the same.",
        stem="___ fifths + ___ fifths = ___ fifths.",
    ),
    ido=[
        dict(prompt="Find 2/9 + 4/9.", svg=col(sumbar(9, [2, 4], unit=320), E((2, 9), "+", (4, 9), "=", (None, 9), fs=42), gap=10), a="6/9"),
        dict(prompt="Find 1/8 + 3/8 + 2/8.", svg=col(sumbar(8, [1, 3, 2], unit=320), E((1, 8), "+", (3, 8), "+", (2, 8), "=", (None, 8), fs=40), gap=10), a="6/8"),
        dict(prompt="Find 4/6 + 5/6.", svg=col(sumbar(6, [4, 5], nb=2, unit=200), E((4, 6), "+", (5, 6), "=", (None, 6), "=", MIX(6), fs=38), gap=10),
             a="9/6 = 1 3/6"),
    ],
    wedo=[
        dict(prompt="Find 3/10 + 4/10.", svg=col(sumbar(10, [3, 4], unit=300), E((3, 10), "+", (4, 10), "=", (None, 10), fs=42), gap=10), a="7/10"),
        dict(prompt="Complete the part-whole model.", svg=pwf(None, [(2, 7), (1, 7), (3, 7)], r=56, fs=30), a="6/7"),
        dict(prompt="Tommy says 3/4 + 3/4 = 6/8. Is Tommy right?", svg=bubble("Tommy", [(3, 4), "+", (3, 4), "=", (6, 8)], fs=42),
             work=choices(["Yes", "No"]) + vis(E((3, 4), "+", (3, 4), "=", (None, 4), fs=50)), a="No. 3/4 + 3/4 = 6/4 = 1 2/4."),
        dict(prompt="Find 5/8 + 6/8.", svg=col(E((5, 8), "+", (6, 8), "=", (None, 8), fs=50), E("=", MIX(8), fs=50), gap=4), a="11/8 = 1 3/8"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 1/5 + 3/5.", svg=col(sumbar(5, [1, 3], unit=300), E((1, 5), "+", (3, 5), "=", (None, 5), fs=44), gap=10), a="4/5"),
        dict(stars=1, prompt="Find 3/7 + 3/7.", svg=E((3, 7), "+", (3, 7), "=", (None, 7), fs=52), a="6/7"),
        dict(stars=1, prompt="Complete the part-whole model.", svg=pwf(None, [(1, 6), (4, 6)], r=62, fs=32), a="5/6"),
        dict(stars=2, prompt="Find 4/11 + 4/11 + 6/11.", svg=col(E((4, 11), "+", (4, 11), "+", (6, 11), "=", (None, 11), fs=44), E("=", MIX(11), fs=44), gap=4),
             a="14/11 = 1 3/11"),
        dict(stars=2, prompt="Find 8/5 + 6/5.", svg=col(E((8, 5), "+", (6, 5), "=", (None, 5), fs=50), E("=", MIX(5), fs=50), gap=4), a="14/5 = 2 4/5"),
        dict(stars=2, prompt="Find the missing numerator.", svg=E((3, 8), "+", (None, 8), "=", "1", fs=54), a="5 (3/8 + 5/8 = 8/8 = 1)"),
        dict(stars=3, prompt="Omar walks 5/8 km. Mariam walks 7/8 km. Ali walks 3/8 km. Find the total distance.",
             svg=col(E((5, 8), "+", (7, 8), "+", (3, 8), "=", (None, 8), fs=42), E("=", MIX(8), "km", fs=42), gap=4), a="15/8 = 1 7/8 km"),
        dict(stars=3, prompt="Find 2 ways to make 9/4.", svg=col(E((None, 4), "+", (None, 4), "=", (9, 4), fs=48), E((None, 4), "+", (None, 4), "=", (9, 4), fs=48), gap=10),
             a="Numerators that add to 9, e.g. 4/4 + 5/4 and 2/4 + 7/4"),
    ],
    exit=[
        dict(prompt="Find 3/8 + 1/8.", svg=E((3, 8), "+", (1, 8), "=", (None, 8), fs=54), a="4/8"),
        dict(prompt="Find 3/5 + 4/5.", svg=col(E((3, 5), "+", (4, 5), "=", (None, 5), fs=50), E("=", MIX(5), fs=50), gap=4), a="7/5 = 1 2/5"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 11 · Add two or more fractions"
L["guide_url"] = "https://drive.google.com/file/d/1zUIzD5Uo0Xi1wyV5SBaPSoFsGEMX14li/view"
L["guide"] = guide(
    one="When the denominators are the same, add the numerators and keep the denominator: “When the denominators are the same, to add the fractions I add the numerators.”",
    dnm="the denominator names the size of the parts, so it does not change (3/9 + 2/9 = 5/9, not 5/18). A total past 1 is written as a mixed number.",
    model="One bar per sum, each fraction in its own color, so students count the parts of ONE whole.",
    avoid="Two bars for two fractions (it looks like two wholes). Do not add the denominators.",
    strands=["divide facts", "patterns", "time", "multiply"],
    checks=["Count in fifths: 3/5, 4/5.", "Name a shaded fraction: 3/8.", "6/6 = 1 whole."],
    gate="if students cannot name 3/8 from a bar, shade and count unit fractions first (TA pre-teach).",
    vocab=[("numerator", "the top number: how many parts"), ("denominator", "the bottom number: equal parts in 1 whole"), ("sum", "the answer when we add")],
    words=["“2 ninths + 4 ninths = 6 ninths.”", "“Same size parts, so I just count them.”", "“How many ninths make 1 whole?”"],
    routine="Say the fractions as words (“2 ninths”). Count the parts. Write the numerator. Keep the denominator.",
    route=["2/9 + 4/9 = 6/9 on one bar.", "3 fractions: 1/8 + 3/8 + 2/8 = 6/8.", "Past 1: 4/6 + 5/6 = 9/6 = 1 3/6."],
    ido_watch=["<b>Adding the denominators (6/18):</b> “The parts stay ninths. Only count how many.”"],
    talk="A says it in words (“3 tenths + 4 tenths”). B writes it. Swap.",
    wedo_watch=["<b>Leaving 6/4 (stuck past 1):</b> “How many quarters make 1? 4/4 = 1, so 6/4 = 1 2/4.”"],
    stuck="Shade each fraction on one bar in its own color. Count all the shaded parts.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction bars and colored pencils on the tables.",
    skip="Protect: 2 fractions, total within 1. Leave the ★★★ problems for later.",
    exits=["3/8 + 1/8 = 4/8. Shows: adds the numerators, keeps the denominator.", "3/5 + 4/5 = 7/5 = 1 2/5. Shows: adds past 1 and converts."],
    show="“Tiny says 3/9 + 2/9 = 5/18.” Shade one bar: 5 ninths. “What did Tiny do?”",
    stems="“___ fifths + ___ fifths = ___ fifths.” “When the denominators are the same, I add the numerators.”",
    support="Fraction bars, colored pencils, a number line in eighths.",
)
L["warm_guide"] = warm_note(["divide facts", "patterns", "time", "multiply"], "Give a multiplication chart for box 1 and a clock for box 3.")
L["learn_guide"] = learn_note(
    ["numerator", "denominator", "sum"], "Same denominator: add the numerators. The denominator stays the same.",
    say="“1 fifth + 2 fifths = 3 fifths.”", student="“1/5 + 2/5 = 3/5.”",
    tier2="Shade 1 part blue and 2 parts orange on one fifths bar. Count them.",
    watch="Adding the denominators (3/10). Response: “The parts stay fifths.”",
    ar=["numerator", "denominator", "sum"])

finish5(L, {
    "prereq": [
        P("In this problem we count in fifths.", "Each step is 1 more fifth.", ["Say 1 fifth, 2 fifths.", "Next: 3 fifths. Write 3/5."],
          "“Count with me in fifths.”", "“1/5, 2/5, ___.”",
          "Count on fingers in fifths.", "Point to each part of a fifths bar.",
          "Writing 3/6. Response: “The denominator stays 5.”", [NL(5, 1, 0)], ar=["fraction"],
          stuck="Gate: count the parts of a fifths bar."),
        P("In this problem we name the fraction shaded.", "Parts shaded over equal parts in 1 whole.", ["Count the shaded parts: 3.", "Count all the parts: 8.", "Write 3/8."],
          "“How many parts are shaded? How many in all?”", "“___ out of 8 parts. It is ___/8.”",
          "Point to the shaded parts, then all parts.", "Touch and count each part.",
          "Writing 3/5 (shaded over not shaded). Response: “Count ALL the parts: 8.”", [FB(8, 3)], ar=["numerator", "denominator"]),
        P("In this problem we find 6/6.", "6 sixths make 1 whole.", ["All 6 parts are shaded.", "6/6 = 1 whole."],
          "“6 sixths. Is the whole bar shaded?”", "“6/6 = ___ whole.”",
          "Gesture a full bar.", "Shade a whole sixths bar.",
          "Writing 6. Response: “6 sixths fill 1 whole.”", [FB(6, 6)], ar=["whole"]),
    ],
    "ido": [
        same_note([2, 4], 9),
        same_note([1, 3, 2], 8, tier2="Shade 1, then 3, then 2 parts in 3 colors on one eighths bar."),
        same_note([4, 5], 6, ar=("numerator", "mixed number")),
    ],
    "wedo": [
        same_note([3, 4], 10),
        same_note([2, 1, 3], 7, intro="In this problem we find the whole: 2/7, 1/7 and 3/7.", ar=("sum", "part-whole model"),
                  tools=[PW("?", ["2/7", "1/7", "3/7"]), FB(7, 6)]),
        P("In this problem we check Tommy's answer.", "Tommy added the denominators. The parts stay quarters.",
          ["3 + 3 = 6 quarters: 6/4.", "6/4 = 1 2/4.", "Circle No."],
          "“Did the parts change size?”", "“Tommy is not right. 3/4 + 3/4 = ___.”",
          "Pre-teach “right” and “not right”.", "Shade 3 quarters twice on 2 bars.",
          "Circling Yes. Response: “6/8 is less than 1. Is 3/4 + 3/4 less than 1?”", [FB(4, 6, 2)], ar=["denominator", "mixed number"]),
        same_note([5, 6], 8, ar=("numerator", "mixed number")),
    ],
    "youdo": [
        same_note([1, 3], 5, star="★", tell="“Count the shaded parts. The denominator stays 5.”"),
        same_note([3, 3], 7, star="★", tell="“3 sevenths + 3 sevenths. Keep sevenths.”"),
        same_note([1, 4], 6, star="★", intro="In this problem we find the whole: 1/6 and 4/6.", tell="“The whole is the sum of the parts.”",
                  tools=[PW("?", ["1/6", "4/6"]), FB(6, 5)], ar=("sum", "part-whole model")),
        same_note([4, 4, 6], 11, star="★★", tell="“Add all 3 numerators. Is it greater than 1?”", ar=("numerator", "mixed number")),
        same_note([8, 6], 5, star="★★", tell="“5 fifths make 1 whole. How many wholes in 14/5?”", ar=("improper fraction", "mixed number")),
        P("In this problem we find the missing numerator.", "★★ 1 whole is 8/8.", ["1 = 8/8.", "3 + ___ = 8.", "Write 5."],
          "“How many eighths make 1 whole?”", "“3/8 + ___/8 = 8/8.”",
          "Point to the 1: “1 whole”.", "Shade 3 eighths. Count the parts left.",
          "Writing 1 or 7. Response: “1 whole is 8 eighths.”", [FB(8, 3)], ar=["numerator", "whole"],
          tell="“1 whole is 8 eighths.”"),
        same_note([5, 7, 3], 8, star="★★★", intro="In this problem we add 3 distances: 5/8 km, 7/8 km and 3/8 km.",
                  tell="“Add all 3. Write a mixed number and km.”", ar=("sum", "kilometer")),
        P("In this problem we find 2 ways to make 9/4.", "★★★ The numerators add to 9.", ["Choose a numerator: 4.", "9 − 4 = 5.", "4/4 + 5/4 = 9/4."],
          "“Which 2 numbers add to 9?”", "“___/4 + ___/4 = 9/4.”",
          "Pre-teach “2 ways”.", "Use 9 quarter pieces. Split them into 2 groups.",
          "Writing 9/2 + 9/2. Response: “The denominator stays 4.”", [FB(4, 9, 3), PW("9/4", ["?", "?"])], ar=["numerator", "sum"],
          tell="“The denominator stays 4. The numerators make 9.”"),
    ],
    "exit": [
        same_note([3, 1], 8, reveals="Adds the numerators and keeps the denominator."),
        same_note([3, 4], 5, reveals="Adds past 1 and converts to a mixed number.", ar=("numerator", "mixed number")),
    ],
})
