"""G4 · Multiply a non-unit fraction by an integer.
Sources: WRM Y5 Spring Block 2 (Fractions B) Step 2 teaching slides, worksheet, TA pre-teach, TA worksheet, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Simplified for SPED / ELL: repeated addition of the
fraction on a bar first (each group in its own color), then the rule (multiply the numerator, keep the denominator),
then answers over 1 as mixed numbers on a number line. "Groups of" replaces WRM's "lots of" (fixed math words).
Pictures are redrawn (defs/_b021.py)."""
from lessons import BOX
from defs._b021 import (E, col, fw, bar, gbar, jumps, radd, bubble, frame, vis, guide, P, finish5, warm_note, learn_note,
                        rect_sides, M, MIX, FB, NL, NLJ, MC, nm, mixed)

L = dict(
    id="G4_Multiply_a_non_unit_fraction_by_an_integer", warm_h=30, check_h=48,
    tools=["fractionbar", "numberline", "fractionstrips", "multchart"],
    grade="Grade 4",
    title="Multiply a non-unit fraction by an integer",
    ican="I can multiply a non-unit fraction by an integer. I multiply the numerator. The denominator stays the same.",
    ccss="4.NF.B.4",
    wrm="WRM Year 5 · Spring Block 2 · Step 2",
    student_intro="In this lesson we will multiply a non-unit fraction by an integer. We will add equal groups of the fraction.",
    warm4=[
        dict(q='<p class="big">56 ÷ 8 =</p>', a="7", slide="56 ÷ 8 = ___", strand="Divide", when="fluency", calc=True),
        dict(q=f'Write all the factors of 12.{frame(BOX)}', a="1, 2, 3, 4, 6, 12",
             slide="Write all the factors of 12.", strand="Factors", when="last month", calc=False),
        dict(q='<p class="big">40 × 30 =</p>', a="1,200", slide="40 × 30 = ___", strand="Multiply", when="last term", calc=True),
        dict(q=f'Find the perimeter.<div class="vis">{rect_sides("9 cm", "4 cm", W=240, H=110, fs=30)}</div>{frame(f"{BOX} cm")}', a="26 cm",
             slide="Find the perimeter of a rectangle 9 cm by 4 cm.", strand="Perimeter", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{E((1, 5), "×", "3", "=", (None, 5), fs=48)}</div>', a="3/5", slide="1/5 × 3 = ___/5"),
        dict(q=f'Add.<div class="vis">{E((3, 8), "+", (3, 8), "=", (None, 8), fs=48)}</div>', a="6/8", slide="3/8 + 3/8 = ___/8"),
        dict(q=f'Write a mixed number.<div class="vis">{E((8, 7), "=", MIX(7), fs=48)}</div>', a="1 1/7", slide="8/7 = ___ ___/7"),
    ],
    intro=dict(
        vocab=[("non-unit fraction", "a fraction with numerator more than 1: 2/9"), ("integer", "a whole number: 0, 1, 2, 3"),
               ("denominator", "the bottom number: the size of the parts")],
        svg=col(gbar(9, 2, 3, unit=420, h=50), E((2, 9), "+", (2, 9), "+", (2, 9), "=", (2, 9), "×", "3", "=", (6, 9), fs=34), gap=8),
        rule="Multiply the numerator by the integer. The denominator stays the same.",
        stem="___ groups of 2/9 is ___/9. So 2/9 × ___ = ___/9.",
    ),
    ido=[
        dict(prompt="Ron drinks 2/9 L of juice each day. Find the total for 3 days.",
             svg=col(gbar(9, 2, 3, unit=400), radd(3, 2, 9, fs=46), fw(3, 2, 9, "frac", unit="L"), gap=6), a="2/9 + 2/9 + 2/9 = 6/9. 2/9 × 3 = 6/9 L"),
        dict(prompt="Find 3/10 × 3.", svg=col(gbar(10, 3, 3, unit=360), fw(3, 3, 10, "frac"), gap=10), a="9/10"),
        dict(prompt="Find 4 × 2/7. Write a mixed number.", svg=col(jumps(4, 2, 7, w=350), fw(4, 2, 7), gap=6), a="8/7 = 1 1/7"),
    ],
    wedo=[
        dict(prompt="Find 2/7 × 3. Shade the bar.", svg=col(bar(7, 0, unit=360), fw(3, 2, 7, "frac"), gap=10), a="6/7"),
        dict(prompt="Alex says 4/11 × 2 = 8/22. Find the mistake.", svg=bubble("Alex", [(4, 11), "×", "2", "=", (8, 22)], fs=36),
             work=vis(fw(2, 4, 11, "frac")), a="Alex multiplied the denominator too. 4/11 × 2 = 8/11"),
        dict(prompt="Find 13 × 3/8. Write a mixed number.", svg=fw(13, 3, 8, fs=50), a="39/8 = 4 7/8"),
        dict(prompt="Find the missing number.", svg=E((3, 11), "×", "box", "=", (33, 11), fs=54), a="11 (33/11 = 3)"),
    ],
    youdo=[
        dict(stars=1, prompt="Shade the bar. Complete.", svg=col(bar(9, 0, unit=380), radd(2, 4, 9, fs=50), fw(2, 4, 9, fs=50), gap=4),
             a="8/9. 2 × 4/9 = 8/9"),
        dict(stars=1, prompt="Find 3 × 3/11.", svg=col(bar(11, 0, unit=380), fw(3, 3, 11), gap=10), a="9/11"),
        dict(stars=1, prompt="Find 2/15 × 7.", svg=col(bar(15, 0, unit=390), fw(7, 2, 15, "frac"), gap=10), a="14/15"),
        dict(stars=2, prompt="Find 3 × 3/4. Write a mixed number.", svg=col(jumps(3, 3, 4, hi=3, w=360), fw(3, 3, 4), gap=6), a="9/4 = 2 1/4"),
        dict(stars=2, prompt="Find 4 × 3/5. Draw the jumps. Write a mixed number.",
             svg=col(jumps(4, 3, 5, hi=3, w=360, show=False), fw(4, 3, 5), gap=6), a="12/5 = 2 2/5"),
        dict(stars=2, prompt="A class uses 2/15 of a box of paper each day. Find how much it uses in 4 days.",
             svg=fw(4, 2, 15, fs=52), a="8/15 of the box"),
        dict(stars=3, prompt="Find 17 × 2/11. Write a mixed number.", svg=fw(17, 2, 11, fs=52), a="34/11 = 3 1/11"),
        dict(stars=3, prompt="Find the missing number.", svg=E("box", "×", (2, 9), "=", M(1, 1, 9), fs=54), a="5 (1 1/9 = 10/9)"),
    ],
    exit=[
        dict(prompt="Find 2/9 × 4.", svg=col(bar(9, 0, unit=360), fw(4, 2, 9, "frac", fs=50), gap=10), a="8/9"),
        dict(prompt="Find 3/8 × 5. Write a mixed number.", svg=fw(5, 3, 8, "frac", fs=50), a="15/8 = 1 7/8"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 2 · Step 2 · Multiply a non-unit fraction by an integer"
L["guide_url"] = "https://drive.google.com/file/d/1wmy5e7dKLBVTlvaJjR80MJdaMHasp2BN/view"
L["guide"] = guide(
    one="Multiplying a non-unit fraction by an integer is repeated addition of that fraction: “3 groups of 2/9 is 6/9. 2/9 × 3 = 6/9.” Multiply the numerator. The denominator stays the same.",
    dnm="the denominator never changes (3/5 × 2 is 6/5, not 6/10), and an answer over 1 is written as a mixed number.",
    model="A fraction bar: shade the fraction again and again, each group in its own color. A number line: equal jumps of the fraction.",
    avoid="Saying multiplying always makes a number bigger. Say “groups of”, not “lots of”. Drawing counters: the bar shows why the denominator stays.",
    strands=["divide facts", "factors", "multiply by 10s", "perimeter"],
    checks=["1/5 × 3 = 3/5 (unit fraction × integer).", "3/8 + 3/8 = 6/8 (add the same fraction).", "8/7 = 1 1/7 (improper to mixed)."],
    gate="if 8/7 to a mixed number is not secure, keep the answers 1 or less first (TA pre-teach) and add the mixed numbers later.",
    vocab=[("non-unit fraction", "a fraction with numerator more than 1: 2/9"), ("integer", "a whole number: 0, 1, 2, 3"),
           ("denominator", "the bottom number: the size of the parts")],
    words=["“Write the multiplication as an addition.”", "“What happens to the numerator? The denominator?”",
           "“How do you know 3/5 × 2 = 6/10 is not correct?”", "“Write your answer as a mixed number.”"],
    routine="Read it. Shade the groups on the bar. Say “top × integer, bottom stays.” Write it. Change an answer over 1 to a mixed number.",
    route=["Ron's juice: 2/9 + 2/9 + 2/9 = 6/9, so 2/9 × 3 = 6/9 L.", "3/10 × 3 on a bar: 3 groups of 3 tenths = 9/10.",
           "4 × 2/7 on a number line: 4 jumps of 2/7 = 8/7 = 1 1/7."],
    ido_watch=["<b>Multiplying the denominator too (6/27):</b> “Add 2/9 + 2/9 + 2/9. Did the ninths change?”",
               "<b>Leaving 8/7:</b> “How many wholes in 8/7? Jump on the line.”"],
    talk="A shades the groups and says the addition. B writes the multiplication. Swap.",
    wedo_watch=["<b>Alex's 8/22:</b> “Elevenths stay elevenths. 8/11.”", "<b>13 × 3/8:</b> “39 eighths. How many groups of 8 in 39?”"],
    stuck="Use a number line: count equal jumps of the fraction and read where you land.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction bars and a multiplication chart on the tables.",
    skip="Protect: repeated addition and the rule (answers 1 or less). Leave the mixed number problems (★★★) for later.",
    exits=["2/9 × 4 = 8/9. Shows: multiplies the numerator, keeps the denominator.",
           "3/8 × 5 = 15/8 = 1 7/8. Shows: multiplies, then changes an improper fraction to a mixed number."],
    show="Display 3/5 × 2 = 6/10. “How do you know this is not correct?” (The fifths stay fifths: 6/5 = 1 1/5.)",
    stems="“___ groups of 2/9 is ___/9. So 2/9 × ___ = ___/9.” “I multiply the numerator by the integer. The denominator stays the same.”",
    support="Fraction bars and strips, a number line 0 to 3, a multiplication chart.",
)
L["warm_guide"] = warm_note(["divide facts", "factors", "multiply by 10s", "perimeter"], "Give a multiplication chart for boxes 1 and 2 and grid paper for box 3.")
L["learn_guide"] = learn_note(
    ["non-unit fraction", "integer", "denominator"], "Equal groups of a fraction: multiply the numerator; the denominator stays.",
    say="“3 groups of 2/9. How many ninths?”", student="“3 groups of 2/9 is 6/9. So 2/9 × 3 = 6/9.”",
    tier2="Shade 2 ninths in blue, 2 in orange, 2 in blue. Count the ninths.",
    watch="Writing 6/27. Response: “The parts are still ninths. The denominator stays 9.”",
    ar=["non-unit fraction", "integer", "denominator"])


def nf(k, n, d, first="int", star="", tell=None, intro=None, tools=None, watch=None, tier2=None, unit="", **kw):
    """teacher wording for k × n/d (first='int') or n/d × k (first='frac')."""
    expr = f"{k} × {n}/{d}" if first == "int" else f"{n}/{d} × {k}"
    p = k * n
    over = p >= d
    steps = [f"Read it: {k} groups of {n}/{d}.", f"Multiply the numerator: {n} × {k} = {p}.", f"Keep the denominator: {p}/{d}{unit}."]
    if over:
        steps.append(f"{p}/{d} is more than 1: {p}/{d} = {mixed(p, d)}{unit}.")
    return P(intro or f"In this problem we find {expr}.",
             (star + " " if star else "") + f"Multiply the numerator by {k}. The denominator stays {d}." + (" Then write a mixed number." if over else ""),
             steps,
             f"“{k} groups of {n}/{d}. How many {nm(d)}?”",
             f"“{k} groups of {n}/{d} is {p}/{d}.”" + (f" “{p}/{d} = {mixed(p, d)}.”" if over else ""),
             f"Point to the numerator, then the denominator. Say “{nm(d)}” together.",
             tier2 or f"Shade {n} {nm(d)} at a time on a fraction bar, {k} times. Count the {nm(d)}.",
             watch or f"Writing {p}/{d * k}. Response: “Add {n}/{d} again and again. Did the {nm(d)} change?”",
             tools or ([NLJ(k, n, d), FB(d, p)] if over else [FB(d, p), NLJ(k, n, d)]),
             ar=("non-unit fraction", "numerator", "denominator"), tell=tell, **kw)


finish5(L, {
    "prereq": [
        P("In this problem we find 1/5 × 3.", "Multiply the numerator. The denominator stays 5.",
          ["1 × 3 = 3.", "Keep the fifths: 3/5."],
          "“1 fifth, 3 times. How many fifths?”", "“1/5 × 3 = ___/5.”",
          "Point to the numerator and the denominator.", "Shade 1 fifth at a time on a bar.",
          "Writing 3/15. Response: “The parts are still fifths.”", [FB(5, 3), NLJ(3, 1, 5)], ar=["unit fraction", "numerator"],
          stuck="Gate: go back to unit fractions on a bar (last lesson)."),
        P("In this problem we add 3/8 and 3/8.", "Add the numerators. The denominator stays 8.",
          ["3 eighths + 3 eighths = 6 eighths.", "Write 6/8."],
          "“How many eighths?”", "“3/8 + 3/8 = ___/8.”",
          "Point to each numerator.", "Shade 3 eighths, then 3 more on a bar.",
          "Writing 6/16. Response: “Eighths plus eighths make eighths.”", [FB(8, 6)], ar=["numerator", "denominator"]),
        P("In this problem we write 8/7 as a mixed number.", "7 sevenths make 1 whole.",
          ["7/7 = 1 whole.", "8 − 7 = 1 seventh left.", "8/7 = 1 1/7."],
          "“How many sevenths make 1 whole?”", "“8/7 = ___ whole and ___ seventh.”",
          "Point to 1 on the number line.", "Count sevenths on a number line 0 to 2.",
          "Writing 1 8/7. Response: “Take 7 sevenths out for the whole.”", [NL(7, 2, 0, marks=["8/7"])], ar=["mixed number", "improper fraction"]),
    ],
    "ido": [
        nf(3, 2, 9, first="frac", unit=" L", intro="In this problem we find the juice Ron drinks in 3 days: 2/9 L each day.",
           tier2="Give 3 paper strips, each shaded 2/9. Lay them on 1 bar."),
        nf(3, 3, 10, first="frac"),
        nf(4, 2, 7, tier2="Jump 2/7 at a time on the number line. Stop at 4 jumps."),
    ],
    "wedo": [
        nf(3, 2, 7, first="frac"),
        P("In this problem we find Alex's mistake: 4/11 × 2 = 8/22.", "Only the numerator is multiplied.",
          ["Alex multiplied 11 × 2 too.", "Multiply the numerator: 4 × 2 = 8.", "Keep the denominator: 8/11."],
          "“Add 4/11 + 4/11. Did the elevenths change?”", "“Alex multiplied the ___. The answer is ___.”",
          "Pre-teach “mistake”. Point to the denominator.", "Shade 4 elevenths twice on 1 bar.",
          "Agreeing with Alex. Response: “8/22 is less than 4/11. Can 2 groups be less than 1 group?”", [FB(11, 8), NLJ(2, 4, 11)],
          ar=["numerator", "denominator"]),
        nf(13, 3, 8, tier2="Use the multiplication chart: 3 × 13 = 39. Count 8s to 39."),
        P("In this problem we find the missing number: 3/11 × ___ = 33/11.", "The denominator stays 11. Look at the numerators.",
          ["The numerator went from 3 to 33.", "3 × ___ = 33. 3 × 11 = 33.", "The missing number is 11."],
          "“3 times what makes 33?”", "“3 × ___ = 33, so 3/11 × ___ = 33/11.”",
          "Pre-teach “missing number”. Point to 3 and 33.", "Use the multiplication chart, column 3.",
          "Writing 30. Response: “We multiply, not add. 3 × ___ = 33.”", [MC(3), FB(11, 33, 3)],
          ar=["numerator", "multiply"]),
    ],
    "youdo": [
        nf(2, 4, 9, star="★", intro="In this problem we shade 4/9 two times and write the multiplication.",
           tell="“Shade 4 ninths, then 4 more. Count the ninths.”"),
        nf(3, 3, 11, star="★", tell="“The parts are elevenths. The denominator stays 11.”"),
        nf(7, 2, 15, first="frac", star="★", tell="“Multiply the numerator only: 2 × 7.”"),
        nf(3, 3, 4, star="★★", tell="“Count the jumps. 4 quarters make 1 whole.”"),
        nf(4, 3, 5, star="★★", tell="“Draw 4 jumps of 3/5. How many wholes?”"),
        nf(4, 2, 15, star="★★", intro="In this problem we find the paper a class uses in 4 days: 2/15 of a box each day.",
           unit=" of the box", tell="“4 days, 2/15 each day. Write the multiplication first.”"),
        nf(17, 2, 11, star="★★★", tier2="Use the multiplication chart: 2 × 17 = 34. Count 11s to 34.",
           tell="“Multiply the numerator. Then count the 11s for the wholes.”"),
        P("In this problem we find the missing number: ___ × 2/9 = 1 1/9.", "★★★ Write the mixed number as ninths first.",
          ["1 whole = 9/9.", "1 1/9 = 9/9 + 1/9 = 10/9.", "___ × 2 = 10. The number is 5."],
          "“How many ninths in 1 1/9?”", "“1 1/9 = ___/9. ___ × 2/9 = ___/9.”",
          "Point to the whole number, then the fraction.", "Jump 2/9 at a time on a number line to 1 1/9.",
          "Writing 1. Response: “1 × 2/9 = 2/9. Is that 1 1/9?”", [NL(9, 2, 0, marks=["1 1/9"]), NLJ(5, 2, 9)],
          ar=["mixed number", "improper fraction"], tell="“Change 1 1/9 to ninths first.”"),
    ],
    "exit": [
        nf(4, 2, 9, first="frac", reveals="Multiplies the numerator and keeps the denominator (8/9)."),
        nf(5, 3, 8, first="frac", reveals="Multiplies, then changes 15/8 to the mixed number 1 7/8."),
    ],
})
