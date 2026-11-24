"""G4 · Multiply a unit fraction by an integer.
Sources: WRM Y5 Spring Block 2 (Fractions B) Step 1 teaching slides, worksheet, TA pre-teach, TA worksheet, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Simplified for SPED / ELL: repeated addition on a
fraction bar first, then the rule (multiply the numerator, keep the denominator), then answers over 1 as mixed numbers
on a number line. Only unit fractions this step. Pictures are redrawn (defs/_b021.py)."""
from lessons import BOX, choices
from defs._b021 import (E, col, fw, bar, jumps, radd, bubble, frame, vis, guide, P, finish5, warm_note, learn_note,
                        M, MIX, FB, NL, NLJ, MC, nm, mixed)

L = dict(
    id="G4_Multiply_a_unit_fraction_by_an_integer", warm_h=30, check_h=48,
    tools=["fractionbar", "numberline", "fractionstrips", "multchart"],
    grade="Grade 4",
    title="Multiply a unit fraction by an integer",
    ican="I can multiply a unit fraction by an integer. I multiply the numerator. The denominator stays the same.",
    ccss="4.NF.B.4",
    wrm="WRM Year 5 · Spring Block 2 · Step 1",
    student_intro="In this lesson we will multiply a unit fraction by an integer. We will add the same fraction again and again.",
    warm4=[
        dict(q='<p class="big">6 × 8 =</p>', a="48", slide="6 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Circle the multiples of 6.{choices(["12", "15", "18", "22", "24"])}', a="12, 18, 24",
             slide="Circle the multiples of 6: 12, 15, 18, 22, 24.", strand="Multiples", when="last month", calc=False),
        dict(q=f'Round 4,682 to the nearest 100.{frame(BOX)}', a="4,700",
             slide="Round 4,682 to the nearest 100.", strand="Place value", when="last term", calc=False),
        dict(q='<p class="big">5,306 − 2,748 =</p>', a="2,558", slide="5,306 − 2,748 = ___", strand="Subtract", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{col(E("5", "+", "5", "+", "5", fs=48), E("=", "box", "×", "5", fs=48), gap=0)}</div>', a="3",
             slide="5 + 5 + 5 = ___ × 5"),
        dict(q=f'Add.<div class="vis">{E((1, 5), "+", (1, 5), "=", (None, 5), fs=48)}</div>', a="2/5", slide="1/5 + 1/5 = ___/5"),
        dict(q=f'Write a mixed number.<div class="vis">{E((7, 5), "=", MIX(5), fs=48)}</div>', a="1 2/5", slide="7/5 = ___ ___/5"),
    ],
    intro=dict(
        vocab=[("unit fraction", "a fraction with numerator 1: 1/5"), ("integer", "a whole number: 0, 1, 2, 3"),
               ("numerator", "the top number: how many parts")],
        svg=col(bar(5, 3, unit=420, h=50), E((1, 5), "+", (1, 5), "+", (1, 5), "=", "3", "×", (1, 5), "=", (3, 5), fs=34), gap=8),
        rule="Multiply the numerator by the integer. The denominator stays the same.",
        stem="1/5 added ___ times is ___/5. So ___ × 1/5 = ___/5.",
    ),
    ido=[
        dict(prompt="Alex has 4 pieces of wood. Each piece is 1/7 m long. Find the total length.",
             svg=col(bar(7, 4, unit=420), radd(4, 1, 7, fs=38), E("4", "×", (1, 7), "=", (None, 7), "m", fs=40), gap=6), a="1/7 + 1/7 + 1/7 + 1/7 = 4/7. 4 × 1/7 = 4/7 m"),
        dict(prompt="Find 1/10 × 3.", svg=col(bar(10, 3, unit=320), fw(3, 1, 10, "frac"), gap=10), a="3/10"),
        dict(prompt="Find 5 × 1/4. Write a mixed number.",
             svg=col(jumps(5, 1, 4, w=380), fw(5, 1, 4), gap=6), a="5/4 = 1 1/4"),
    ],
    wedo=[
        dict(prompt="Find 1/8 × 5. Shade the bar.", svg=col(bar(8, 0, unit=340), fw(5, 1, 8, "frac"), gap=10), a="5/8"),
        dict(prompt="Find 8 × 1/2. Shade the bars.", svg=col(bar(2, 0, nb=4, unit=84), E("8", "×", (1, 2), "=", (None, 2), "=", "box", fs=46), gap=10),
             a="8/2 = 4"),
        dict(prompt="Find the missing number.", svg=col(bar(9, 18, unit=190), E((1, 9), "×", "box", "=", "2", fs=48), gap=10), a="18"),
        dict(prompt="Tiny says 1/10 × 12 = 12/120. Find the mistake.", svg=bubble("Tiny", [(1, 10), "×", "12", "=", (12, 120)], fs=36),
             work=vis(fw(12, 1, 10, "frac")),
             a="Tiny multiplied the denominator too. 1/10 × 12 = 12/10 = 1 2/10"),
    ],
    youdo=[
        dict(stars=1, prompt="Shade the bar. Complete.", svg=col(bar(5, 0, unit=380), radd(3, 1, 5, fs=50), fw(3, 1, 5, fs=50), gap=4),
             a="3/5. 3 × 1/5 = 3/5"),
        dict(stars=1, prompt="Find 4 × 1/9.", svg=col(bar(9, 0, unit=360), fw(4, 1, 9), gap=10), a="4/9"),
        dict(stars=1, prompt="Find 1/6 × 5.", svg=col(bar(6, 0, unit=360), fw(5, 1, 6, "frac"), gap=10), a="5/6"),
        dict(stars=2, prompt="Find 6 × 1/5. Write a mixed number.",
             svg=col(jumps(6, 1, 5, w=380), fw(6, 1, 5), gap=6), a="6/5 = 1 1/5"),
        dict(stars=2, prompt="Find 1/4 × 9. Draw the jumps. Write a mixed number.",
             svg=col(jumps(9, 1, 4, hi=3, w=390, show=False), fw(9, 1, 4, "frac"), gap=6), a="9/4 = 2 1/4"),
        dict(stars=2, prompt="A brick is 1/20 m long. Tiny says 5 bricks are 5/100 m. Find the correct length.",
             svg=bubble("Tiny", ["5", "×", (1, 20), "=", (5, 100), "m"], fs=34),
             work=vis(E("5", "×", (1, 20), "=", (None, 20), "m", fs=46)), a="5/20 m. Tiny multiplied the denominator too."),
        dict(stars=3, prompt="Find the missing number.", svg=E("box", "×", (1, 8), "=", M(1, 3, 8), fs=52), a="11 (1 3/8 = 11/8)"),
        dict(stars=3, prompt="Find the missing numbers.", svg=col(E((1, 6), "×", "box", "=", "1", fs=50), E((1, 3), "×", "box", "=", "2", fs=50), gap=16),
             a="6 and 6 (6/6 = 1, 6/3 = 2)"),
    ],
    exit=[
        dict(prompt="Find 3 × 1/8. Write the addition first.", svg=col(radd(3, 1, 8, fs=50), fw(3, 1, 8, fs=50), gap=6),
             a="1/8 + 1/8 + 1/8 = 3/8. 3 × 1/8 = 3/8"),
        dict(prompt="Find 5 × 1/3. Write a mixed number.", svg=fw(5, 1, 3, fs=50), a="5/3 = 1 2/3"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 2 · Step 1 · Multiply a unit fraction by an integer"
L["guide_url"] = "https://drive.google.com/file/d/1qNjQGqOIzLMKShPbF9y76s1bb-jEFzQs/view"
L["guide"] = guide(
    one="Multiplying a unit fraction by an integer is repeated addition of that fraction: “1/5 added 3 times is 3/5. 3 × 1/5 = 3/5.” Multiply the numerator. The denominator stays the same.",
    dnm="the denominator never changes: the parts stay the same size, there are just more of them (3 × 1/5 is not 3/15).",
    model="A fraction bar: shade 1 part at a time and count the parts. A number line 0 to 2 for answers over 1.",
    avoid="Giving the rule before the bar shows why. Non-unit fractions (next lesson). Say “multiply the numerator”, not “multiply the fraction”.",
    strands=["multiply facts", "multiples", "rounding", "subtract"],
    checks=["5 + 5 + 5 = 3 × 5 (× is repeated addition).", "1/5 + 1/5 = 2/5 (add unit fractions).", "7/5 = 1 2/5 (improper to mixed)."],
    gate="if students do not see × as repeated addition, stay here: run the TA pre-teach (match 4 × 1/5 to 1/5 + 1/5 + 1/5 + 1/5).",
    vocab=[("unit fraction", "a fraction with numerator 1: 1/5"), ("integer", "a whole number: 0, 1, 2, 3"),
           ("numerator", "the top number: how many parts")],
    words=["“How many equal parts are we adding?”", "“Write the addition as a multiplication.”",
           "“Which number do we multiply: the numerator or the denominator?”", "“Is the answer more than 1 whole? Write a mixed number.”"],
    routine="Read it. Shade 1 part per count. Say “1/5 added 3 times is 3/5.” Write 3 × 1/5 = 3/5.",
    route=["4 pieces of wood, each 1/7 m: 1/7 + 1/7 + 1/7 + 1/7 = 4/7, so 4 × 1/7 = 4/7.", "1/10 × 3 on a bar: 3/10. Only the numerator changes.",
           "5 × 1/4 = 5/4 on a number line: 5/4 = 1 1/4."],
    ido_watch=["<b>Multiplying the denominator too (3/15):</b> “The parts are still fifths. Only how many changes.”",
               "<b>Leaving 5/4:</b> “Is it more than 1 whole? How many wholes?”"],
    talk="A shades the bar and says the addition. B writes the multiplication. Swap.",
    wedo_watch=["<b>Tiny's 12/120:</b> “Only the numerator is multiplied. 12/10 = 1 2/10.”",
                "<b>Missing number 2:</b> “How many ninths make 2 wholes? 9 + 9.”"],
    stuck="Give a fraction strip. Shade 1 part per count. Point: “Does the part size change, or just how many?”",
    indep="Check every student's first ★ problem within 2 minutes. Fraction bars and a number line on the tables.",
    skip="Protect: repeated addition, 4 × 1/7 on a bar, the rule. Leave the missing numbers (★★★) for later.",
    exits=["3 × 1/8: 1/8 + 1/8 + 1/8 = 3/8. Shows: repeated addition, multiplies the numerator only.",
           "5 × 1/3 = 5/3 = 1 2/3. Shows: writes an answer over 1 as a mixed number."],
    show="Kim's work: “7 × 1/9 = 7/63.” “Do you agree?” (No. Only the numerator: 7/9.)",
    stems="“1/5 added ___ times is ___/5. So ___ × 1/5 = ___/5.” “I multiply the numerator. The denominator stays the same.”",
    support="Fraction bars and strips, a number line 0 to 3, a multiplication chart.",
)
L["warm_guide"] = warm_note(["multiply facts", "multiples", "rounding", "subtract"], "Give a multiplication chart for boxes 1 and 2 and grid paper for box 4.")
L["learn_guide"] = learn_note(
    ["unit fraction", "integer", "numerator"], "Repeated addition of a unit fraction is multiplication. Multiply the numerator; the denominator stays.",
    say="“1/5, 3 times. How many fifths?”", student="“1/5 added 3 times is 3/5. So 3 × 1/5 = 3/5.”",
    tier2="Shade the bar 1 fifth at a time. Count: 1 fifth, 2 fifths, 3 fifths.",
    watch="Writing 3/15. Response: “The parts are still fifths. The denominator stays 5.”",
    ar=["unit fraction", "integer", "numerator"])


def uf(k, d, first="int", star="", tell=None, intro=None, tools=None, watch=None, tier2=None, unit="", **kw):
    """teacher wording for k × 1/d (first='int') or 1/d × k (first='frac')."""
    expr = f"{k} × 1/{d}" if first == "int" else f"1/{d} × {k}"
    over = k >= d
    steps = [f"Read it: {k} groups of 1/{d}.", f"Shade 1/{d}, {k} times. Count the {nm(d)}.",
             f"Multiply the numerator: 1 × {k} = {k}.", f"Keep the denominator: {k}/{d}{unit}."]
    if over:
        steps.append(f"{k}/{d} is more than 1: {k}/{d} = {mixed(k, d)}{unit}.")
    return P(intro or f"In this problem we find {expr}.",
             (star + " " if star else "") + f"Multiply the numerator by {k}. The denominator stays {d}." + (" Then write a mixed number." if over else ""),
             steps,
             f"“How many {nm(d)}? Does the denominator change?”",
             f"“1/{d} added {k} times is {k}/{d}. So {expr} = {k}/{d}.”" + (f" “{k}/{d} = {mixed(k, d)}.”" if over else ""),
             f"Point to the numerator, then the denominator. Say “{nm(d)}” together.",
             tier2 or f"Shade a {nm(d)} bar 1 part at a time. Count aloud.",
             watch or f"Writing {k}/{d * k}. Response: “The parts are still {nm(d)}. Only how many changes.”",
             tools or ([NLJ(k, 1, d), FB(d, k)] if over else [FB(d, k), NLJ(k, 1, d)]),
             ar=("unit fraction", "numerator", "denominator"), tell=tell, **kw)


finish5(L, {
    "prereq": [
        P("In this problem we write an addition as a multiplication.", "Repeated addition is multiplication.",
          ["Count the 5s: 3.", "3 groups of 5: 3 × 5."],
          "“How many 5s are added?”", "“5 added ___ times is ___ × 5.”",
          "Point to each 5 and count aloud.", "Give 3 cups of 5 counters.",
          "Writing 15. Response: “How many 5s? Write that number.”", [{"k": "equalgroups", "groups": 3, "each": 5, "total": 15}],
          ar=["repeated addition"], stuck="Gate: run the TA pre-teach (match × to repeated addition)."),
        P("In this problem we add 1/5 and 1/5.", "Add the numerators. The denominator stays 5.",
          ["1 fifth + 1 fifth = 2 fifths.", "Write 2/5."],
          "“1 fifth and 1 more fifth. How many fifths?”", "“1/5 + 1/5 = ___/5.”",
          "Point to the numerator and the denominator.", "Shade 1 fifth, then 1 more on a bar.",
          "Writing 2/10. Response: “Fifths plus fifths make fifths.”", [FB(5, 2)], ar=["numerator", "denominator"]),
        P("In this problem we write 7/5 as a mixed number.", "5 fifths make 1 whole.",
          ["5/5 = 1 whole.", "7 − 5 = 2 fifths left.", "7/5 = 1 2/5."],
          "“How many fifths make 1 whole?”", "“7/5 = ___ whole and ___ fifths.”",
          "Point to 1 on the number line.", "Count fifths on a number line 0 to 2.",
          "Writing 2 1/5. Response: “5 fifths is 1 whole, not 2.”", [NL(5, 2, 0, marks=["7/5"])], ar=["mixed number", "improper fraction"]),
    ],
    "ido": [
        uf(4, 7, intro="In this problem we find the total length of 4 pieces of wood. Each is 1/7 m.", unit=" m",
           tier2="Give 4 strips, each 1/7 of a meter strip. Lay them end to end."),
        uf(3, 10, first="frac"),
        uf(5, 4, tier2="Jump 1/4 at a time on the number line. Stop at 5 jumps."),
    ],
    "wedo": [
        uf(5, 8, first="frac"),
        uf(8, 2, tier2="Shade 4 half bars. Count the halves: 8 halves = 4 wholes.",
           watch="Writing 8/16. Response: “Halves stay halves. 8/2 = 4 wholes.”"),
        P("In this problem we find the missing number: 1/9 × ___ = 2.", "2 wholes are 18 ninths.",
          ["1 whole = 9/9.", "2 wholes = 9 + 9 = 18 ninths.", "1/9 × 18 = 18/9 = 2."],
          "“How many ninths make 1 whole? 2 wholes?”", "“2 wholes are ___ ninths. 1/9 × ___ = 2.”",
          "Pre-teach “missing number”. Point to each whole bar.", "Count the ninths on the 2 bars.",
          "Writing 2. Response: “1/9 × 2 = 2/9. Is that 2 wholes?”", [FB(9, 18, 2), NLJ(18, 1, 9)],
          ar=["unit fraction", "whole number"]),
        P("In this problem we find Tiny's mistake: 1/10 × 12 = 12/120.", "Only the numerator is multiplied.",
          ["Tiny multiplied 10 × 12 too.", "Multiply the numerator: 1 × 12 = 12.", "Keep the denominator: 12/10.",
           "12/10 = 1 2/10."],
          "“Did the tenths change size?”", "“Tiny multiplied the ___. The answer is ___.”",
          "Pre-teach “mistake”. Point to the denominator.", "Shade 12 tenths on 2 tenths bars.",
          "Agreeing with Tiny. Response: “12/120 is very small. Is 12 tenths small?”", [FB(10, 12, 2), NLJ(12, 1, 10)],
          ar=["numerator", "denominator"]),
    ],
    "youdo": [
        uf(3, 5, star="★", intro="In this problem we shade 1/5 three times and write the multiplication.",
           tell="“Shade 1 fifth at a time. Count the fifths.”"),
        uf(4, 9, star="★", tell="“The parts are ninths. The denominator stays 9.”"),
        uf(5, 6, first="frac", star="★", tell="“Shade 5 sixths. Multiply the numerator only.”"),
        uf(6, 5, star="★★", tell="“Count the jumps. 5 fifths make 1 whole.”"),
        uf(9, 4, first="frac", star="★★", tell="“Draw 9 jumps of 1/4. How many wholes?”"),
        P("In this problem we find the length of 5 bricks. Each is 1/20 m.", "★★ Tiny multiplied the denominator. Twentieths stay twentieths.",
          ["5 × 1/20 is 5 groups of 1/20.", "Multiply the numerator: 1 × 5 = 5.", "Keep the denominator: 5/20 m."],
          "“Did the bricks get smaller?”", "“5 × 1/20 = ___/20 m. Tiny is not correct.”",
          "Pre-teach “brick” with a picture. Point to the denominator.", "Draw 5 bricks in a row. Label each 1/20.",
          "Writing 5/100. Response: “The parts are twentieths. Only how many changes.”", [FB(20, 5), NLJ(5, 1, 20)],
          ar=["numerator", "denominator"], tell="“Check Tiny: which number did Tiny multiply?”"),
        P("In this problem we find the missing number: ___ × 1/8 = 1 3/8.", "★★★ Write the mixed number as eighths first.",
          ["1 whole = 8/8.", "1 3/8 = 8/8 + 3/8 = 11/8.", "___ × 1/8 = 11/8, so the number is 11."],
          "“How many eighths in 1 3/8?”", "“1 3/8 = ___/8. So ___ × 1/8 = 1 3/8.”",
          "Point to the whole number, then the fraction.", "Shade 1 3/8 on 2 eighths bars. Count the eighths.",
          "Writing 3. Response: “3 × 1/8 = 3/8. We need 1 whole too.”", [FB(8, 11, 2), NL(8, 2, 0, marks=["1 3/8"])],
          ar=["mixed number", "improper fraction"], tell="“Change 1 3/8 to eighths first.”"),
        P("In this problem we find the missing numbers: 1/6 × ___ = 1 and 1/3 × ___ = 2.", "★★★ A unit fraction times its denominator is 1 whole.",
          ["1 = 6/6, so 1/6 × 6 = 1.", "2 = 6/3, so 1/3 × 6 = 2."],
          "“How many sixths make 1 whole?”", "“1 whole = ___/6. 2 wholes = ___/3.”",
          "Pre-teach “whole”. Show 1 whole bar.", "Shade 1 whole sixths bar. Then 2 whole thirds bars.",
          "Writing 1/6 × 1 = 1. Response: “1/6 × 1 = 1/6. How many sixths make 1?”", [FB(6, 6), FB(3, 6, 2)],
          ar=["unit fraction", "whole number"], tell="“How many parts make 1 whole?”"),
    ],
    "exit": [
        uf(3, 8, reveals="Writes the repeated addition and multiplies the numerator only (3/8)."),
        uf(5, 3, reveals="Multiplies the numerator and writes 5/3 as the mixed number 1 2/3."),
    ],
})
