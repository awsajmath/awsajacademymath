"""G4 · Add two mixed numbers.
Sources: WRM Y5 Autumn Block 4 (Fractions A) Step 13 teaching slides, worksheet, TA pre-teach, TA worksheet, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Simplified for SPED / ELL: one method only, partition
(add the whole numbers, add the fractions, put them together), as Guide D calls it the most efficient. The improper
fraction method is named in the guide only. Fractions that make more than 1 add 1 more whole (★★ and up). Pictures are
redrawn (defs/_wk14g4.py): whole bars and a fraction bar for each mixed number, a 3-line working with write-in boxes."""
import svg
from lessons import BOX, choices
from defs._wk14g4 import (xeq, bubble, col, row, mixbars, frame, vis, guide, P, finish5, warm_note, learn_note, mm_note,
                          M, MIX, FB, FL, NL, PW, C1, C2, T, INK)

E = lambda *items, fs=44, gap=12: xeq(list(items), fs=fs, gap=gap)


def grid_rect(c, r, s=34):
    """a c by r rectangle of unit squares (area by counting)."""
    b = ""
    for i in range(c):
        for j in range(r):
            b += f'<rect x="{6 + i * s}" y="{6 + j * s}" width="{s}" height="{s}" fill="#cdeac0" stroke="{INK}" stroke-width="1.6"/>'
    b += f'<rect x="6" y="6" width="{c * s}" height="{r * s}" fill="none" stroke="{INK}" stroke-width="3"/>'
    return svg._svg(c * s + 12, r * s + 12, b)


def pw3(a, b, D, fs=52, unit=None):
    """3-line partition working: wholes, fractions (in D-ths), then the total as a mixed number."""
    (w1, n1, d1), (w2, n2, d2) = a, b
    l1 = [str(w1), "+", str(w2), "=", "box"]
    l2 = [(n1, d1) if d1 == D else (None, D), "+", (n2, d2) if d2 == D else (None, D), "=", (None, D)]
    l3 = [M(w1, n1, d1), "+", M(w2, n2, d2), "=", MIX(D)] + ([unit] if unit else [])
    return col(E(*l1, fs=fs, gap=6), E(*l2, fs=fs, gap=6), E(*l3, fs=fs, gap=6), gap=0)


L = dict(
    id="G4_Add_two_mixed_numbers", warm_h=30, check_h=48,
    tools=["partwhole", "fractionbar", "numberline", "fractionlines", "multchart"],
    grade="Grade 4",
    title="Add two mixed numbers",
    ican="I can add two mixed numbers. I add the whole numbers, then the fractions.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 13",
    student_intro="In this lesson we will add two mixed numbers. We will add the whole numbers, then add the fractions.",
    warm4=[
        dict(q='<p class="big">6 × 9 =</p>', a="54", slide="6 × 9 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write the number.<div class="vis">{xeq(["40,000 + 3,000 + 50 + 6"], fs=30)}</div>{frame(BOX)}', a="43,056",
             slide="Write the number: 40,000 + 3,000 + 50 + 6", strand="Place value", when="last term", calc=False),
        dict(q=f'Find the area. Count the squares.<div class="vis">{grid_rect(6, 4)}</div>{frame(f"{BOX} square units")}', a="24 square units",
             slide="Find the area of a rectangle 6 squares by 4 squares.", strand="Area", when="last term", calc=False),
        dict(q='<p class="big">945 ÷ 5 =</p>', a="189", slide="945 ÷ 5 = ___", strand="Divide", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Partition.<div class="vis">{E(M(2, 3, 8), "=", "box", "+", (None, 8), fs=44)}</div>', a="2 + 3/8", slide="2 3/8 = ___ + ___/8"),
        dict(q=f'<div class="vis">{E((2, 5), "=", (None, 10), fs=50)}</div>', a="4/10", slide="2/5 = ___/10"),
        dict(q=f'Write as a mixed number.<div class="vis">{E((9, 7), "=", MIX(7), fs=46)}</div>', a="1 2/7", slide="9/7 = ___ ___/7"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 2 1/5"), ("partition", "split a number into parts: 2 1/5 = 2 + 1/5"),
               ("improper fraction", "the numerator is the same as or greater than the denominator: 9/7")],
        svg=col(row(mixbars(1, 2, 7, color=C1, unit=110, h=40), mixbars(2, 3, 7, color=C2, unit=110, h=40), gap=40),
                E(M(1, 2, 7), "+", M(2, 3, 7), "=", "3", "+", (5, 7), "=", M(3, 5, 7), fs=32), gap=10),
        rule="Add the whole numbers. Add the fractions. If the fractions make more than 1, add 1 more whole.",
        stem="The whole numbers make ___. The fractions make ___. The total is ___.",
    ),
    ido=[
        dict(prompt="Find 2 1/5 + 3 3/5.", svg=col(row(mixbars(2, 1, 5, color=C1, unit=100, h=40), mixbars(3, 3, 5, color=C2, unit=100, h=40), gap=30),
                                                  pw3((2, 1, 5), (3, 3, 5), 5), gap=10), a="5 + 4/5 = 5 4/5"),
        dict(prompt="Find 1 2/5 + 2 3/10.", svg=pw3((1, 2, 5), (2, 3, 10), 10), a="3 + 4/10 + 3/10 = 3 7/10"),
        dict(prompt="Find 1 2/3 + 2 7/9.", svg=col(pw3((1, 2, 3), (2, 7, 9), 9), E("=", MIX(9), fs=52, gap=6), gap=0),
             a="3 + 6/9 + 7/9 = 3 + 13/9 = 3 + 1 4/9 = 4 4/9"),
    ],
    wedo=[
        dict(prompt="Find 3 1/4 + 2 5/8.", svg=pw3((3, 1, 4), (2, 5, 8), 8), a="5 + 2/8 + 5/8 = 5 7/8"),
        dict(prompt="Find 4 1/6 + 2 1/3.", svg=pw3((4, 1, 6), (2, 1, 3), 6), a="6 + 1/6 + 2/6 = 6 3/6"),
        dict(prompt="Ron says 2 3/5 + 1 7/10 = 3 13/10. Write a better answer.", svg=bubble("Ron", [M(2, 3, 5), "+", M(1, 7, 10), "=", M(3, 13, 10)], fs=36),
             work=vis(E((13, 10), "=", MIX(10), fs=46)) + vis(E(M(3, 13, 10), "=", MIX(10), fs=46)), a="13/10 = 1 3/10, so 4 3/10"),
        dict(prompt="A blue ribbon is 2 4/9 m. A yellow ribbon is 3 2/3 m. Find the total length.",
             svg=col(pw3((2, 4, 9), (3, 2, 3), 9), E("=", MIX(9), "m", fs=52, gap=6), gap=0), a="5 + 4/9 + 6/9 = 5 + 1 1/9 = 6 1/9 m"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 1 1/5 + 2 2/5.", svg=pw3((1, 1, 5), (2, 2, 5), 5), a="3 3/5"),
        dict(stars=1, prompt="Find 3 2/7 + 1 4/7.", svg=pw3((3, 2, 7), (1, 4, 7), 7), a="4 6/7"),
        dict(stars=1, prompt="Find 2 1/4 + 1 1/2.", svg=pw3((2, 1, 4), (1, 1, 2), 4), a="3 + 1/4 + 2/4 = 3 3/4"),
        dict(stars=2, prompt="Find 3 2/3 + 2 1/12.", svg=pw3((3, 2, 3), (2, 1, 12), 12), a="5 + 8/12 + 1/12 = 5 9/12"),
        dict(stars=2, prompt="Find 5 1/6 + 3 11/12.", svg=col(pw3((5, 1, 6), (3, 11, 12), 12), E("=", MIX(12), fs=52, gap=6), gap=0),
             a="8 + 2/12 + 11/12 = 8 + 1 1/12 = 9 1/12"),
        dict(stars=2, prompt="Find 2 3/8 + 1 5/8.", svg=pw3((2, 3, 8), (1, 5, 8), 8), a="3 + 8/8 = 3 + 1 = 4"),
        dict(stars=3, prompt="Hamad says 2 1/2 + 1 1/4 = 3 2/6. Find the right answer.", svg=bubble("Hamad", [M(2, 1, 2), "+", M(1, 1, 4), "=", M(3, 2, 6)], fs=36),
             work=vis(E(M(2, 1, 2), "+", M(1, 1, 4), "=", MIX(4), fs=54, gap=6)), a="1/2 = 2/4, so 3 + 3/4 = 3 3/4"),
        dict(stars=3, prompt="Find the missing mixed number.", svg=E(M(3, 1, 4), "+", MIX(4), "=", M(7, 3, 4), fs=56, gap=6), a="4 2/4"),
    ],
    exit=[
        dict(prompt="Find 2 2/5 + 2 3/10.", svg=pw3((2, 2, 5), (2, 3, 10), 10), a="4 + 4/10 + 3/10 = 4 7/10"),
        dict(prompt="Find 3 2/3 + 2 7/12.", svg=col(pw3((3, 2, 3), (2, 7, 12), 12), E("=", MIX(12), fs=52, gap=6), gap=0),
             a="5 + 8/12 + 7/12 = 5 + 1 3/12 = 6 3/12 (= 6 1/4)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 13 · Add two mixed numbers"
L["guide_url"] = "https://drive.google.com/file/d/1XyxpeK0wrasmJbEFAgBHsuA-RE-nZT9x/view"
L["guide"] = guide(
    one="To add two mixed numbers, partition them: “I add the whole numbers, then add the fractions, then put them together.” When the fractions make more than 1, “I convert the improper fraction and add 1 more whole.”",
    dnm="never leave an improper fraction in the answer (3 13/10 is 4 3/10), and make the denominators the same before adding the fractions.",
    model="Whole bars and a fraction bar for each mixed number, then 3 lines: whole numbers, fractions, total.",
    avoid="Teaching two methods at once. The improper fraction method (2 1/5 = 11/5) is slower; show it only to fast finishers.",
    strands=["multiply facts", "place value", "area", "divide"],
    checks=["2 3/8 = 2 + 3/8 (partition).", "2/5 = 4/10 (equivalent fractions).", "9/7 = 1 2/7 (improper to mixed)."],
    gate="if 9/7 = 1 2/7 is not secure, shade 9 sevenths on 2 bars first (TA pre-teach).",
    vocab=[("mixed number", "a whole number and a fraction: 2 1/5"), ("partition", "split a number into parts: 2 1/5 = 2 + 1/5"),
           ("improper fraction", "the numerator is the same as or greater than the denominator: 9/7")],
    words=["“Partition both mixed numbers.”", "“Add the whole numbers. Add the fractions.”", "“Is the fraction more than 1? Convert it. Add 1 more whole.”"],
    routine="Line 1: whole numbers. Line 2: fractions (same denominator first). Line 3: put them together.",
    route=["2 1/5 + 3 3/5 = 5 4/5 with bars.", "1 2/5 + 2 3/10: convert 2/5 = 4/10.", "1 2/3 + 2 7/9: fractions make 13/9 = 1 4/9, so 4 4/9."],
    ido_watch=["<b>Leaving 3 13/9:</b> “13/9 is more than 1. Convert it: 1 4/9. Add 1 more whole.”",
               "<b>Adding the denominators:</b> “The denominator stays. Add only the numerators.”"],
    talk="A adds the whole numbers. B adds the fractions. Both put them together. Swap.",
    wedo_watch=["<b>Converting only one fraction:</b> “Are both fractions in sixths now?”"],
    stuck="Build each mixed number with bars. Move the whole bars together, then the fraction parts.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction bars and a multiplication chart on the tables.",
    skip="Protect: same denominators, no crossing 1. Leave ★★★ for later.",
    exits=["2 2/5 + 2 3/10 = 4 + 4/10 + 3/10 = 4 7/10. Shows: partitions and converts.",
           "3 2/3 + 2 7/12 = 5 + 15/12 = 6 3/12 (= 6 1/4). Shows: fractions cross 1 whole."],
    show="“Teddy: 3 1/4 + 2 5/8 = 5 + 7/8. Mo: 26/8 + 21/8 = 47/8 = 5 7/8.” “Which method is quicker?”",
    stems="“The whole numbers make ___. The fractions make ___. The total is ___.”",
    support="Fraction bars (whole bars and fraction bars), a number line, a multiplication chart.",
)
L["warm_guide"] = warm_note(["multiply facts", "place value", "area", "divide"], "Give a multiplication chart for box 1 and grid paper for box 4.")
L["learn_guide"] = learn_note(
    ["mixed number", "partition", "improper fraction"], "Partition both mixed numbers: add the whole numbers, then the fractions.",
    say="“Whole numbers first. Then the fractions.”", student="“The whole numbers make 3. The fractions make 5/7. The total is 3 5/7.”",
    tier2="Build 1 2/7 and 2 3/7 with bars. Move the whole bars together.",
    watch="Adding 1 + 2 and forgetting the fractions. Response: “Now add the fractions.”",
    ar=["mixed number", "partition", "improper fraction"])

finish5(L, {
    "prereq": [
        P("In this problem we partition 2 3/8.", "A mixed number is a whole number and a fraction.", ["The whole number is 2.", "The fraction is 3/8."],
          "“What is the whole number? What is the fraction?”", "“2 3/8 = ___ + ___.”",
          "Point to 2, then to 3/8.", "Build it: 2 whole bars and 3 eighths.",
          "Writing 2 + 3. Response: “The second part is a fraction: 3/8.”", [PW("2 3/8", ["2", "3/8"])], ar=["partition", "mixed number"],
          stuck="Gate: build 2 3/8 with bars first."),
        P("In this problem we write 2/5 in tenths.", "Multiply the numerator and denominator by 2.", ["5 × 2 = 10.", "2 × 2 = 4.", "2/5 = 4/10."],
          "“What do we multiply 5 by to make 10?”", "“2/5 = ___/10.”",
          "Point to the numerator and the denominator.", "Lay a fifths strip over tenths.",
          "Writing 2/10. Response: “Same to the numerator and the denominator.”", [FL([5, 10], ["2/5"])], ar=["equivalent fractions"]),
        P("In this problem we write 9/7 as a mixed number.", "7 sevenths make 1 whole.", ["7/7 = 1 whole.", "9 − 7 = 2 sevenths left.", "Write 1 2/7."],
          "“How many sevenths make 1 whole?”", "“9/7 = ___ and ___ sevenths.”",
          "Point to the whole number and the fraction.", "Shade 9 sevenths on 2 bars.",
          "Writing 2 1/7. Response: “7 sevenths make 1 whole.”", [FB(7, 9, 2)], ar=["improper fraction", "mixed number"]),
    ],
    "ido": [
        mm_note((2, 1, 5), (3, 3, 5), tier2="Point to the bars: 2 blue wholes and 3 orange wholes make 5."),
        mm_note((1, 2, 5), (2, 3, 10)),
        mm_note((1, 2, 3), (2, 7, 9)),
    ],
    "wedo": [
        mm_note((3, 1, 4), (2, 5, 8)),
        mm_note((4, 1, 6), (2, 1, 3)),
        P("In this problem we improve Ron's answer.", "The fraction part 13/10 is more than 1.", ["13/10 = 1 3/10.", "Add 1 more whole: 3 + 1 = 4.", "Write 4 3/10."],
          "“Is 13/10 more than 1?”", "“13/10 = 1 ___. So the total is ___.”",
          "Pre-teach “improve” and “better”.", "Shade 13 tenths on 2 bars.",
          "Writing 3 1 3/10. Response: “Add the 1 to the whole number 3.”", [FB(10, 13, 2), PW("4 3/10", ["3", "1 3/10"])], ar=["improper fraction", "mixed number"]),
        mm_note((2, 4, 9), (3, 2, 3), intro="In this problem we add 2 ribbons: 2 4/9 m and 3 2/3 m.", unit=" m"),
    ],
    "youdo": [
        mm_note((1, 1, 5), (2, 2, 5), star="★", tell="“Whole numbers first. Then the fifths.”"),
        mm_note((3, 2, 7), (1, 4, 7), star="★", tell="“Whole numbers first. Then the sevenths.”"),
        mm_note((2, 1, 4), (1, 1, 2), star="★", tell="“Convert 1/2 to quarters first.”"),
        mm_note((3, 2, 3), (2, 1, 12), star="★★", tell="“Convert 2/3 to twelfths: multiply by 4.”"),
        mm_note((5, 1, 6), (3, 11, 12), star="★★", tell="“The fractions make more than 1. Add 1 more whole.”"),
        mm_note((2, 3, 8), (1, 5, 8), star="★★", tell="“8/8 is 1 whole. Add it to the whole numbers.”",
                watch="Writing 3 8/8. Response: “8/8 is 1 whole. 3 + 1 = 4.”"),
        P("In this problem we find Hamad's mistake.", "★★★ Hamad added the denominators. Convert 1/2 = 2/4.",
          ["Whole numbers: 2 + 1 = 3.", "1/2 = 2/4.", "2/4 + 1/4 = 3/4.", "The answer is 3 3/4."],
          "“Did Hamad make the denominators the same?”", "“Hamad added the ___. The answer is ___.”",
          "Pre-teach “mistake”.", "Lay a halves strip over quarters.",
          "Writing 3 2/6 again. Response: “The denominator stays 4. Add only the numerators.”", [FL([2, 4], ["1/2"]), FB(4, 15, 4)],
          ar=["denominator", "common denominator"], tell="“Check the denominators. Hamad added them.”"),
        P("In this problem we find the missing mixed number.", "★★★ Work back: 7 3/4 − 3 1/4.",
          ["Whole numbers: 7 − 3 = 4.", "Fractions: 3/4 − 1/4 = 2/4.", "Write 4 2/4."],
          "“What do we add to 3 1/4 to make 7 3/4?”", "“3 1/4 + ___ = 7 3/4.”",
          "Point to the box: “the missing part”.", "Use a number line from 3 1/4 to 7 3/4.",
          "Writing 10 4/4 (adding). Response: “The total is 7 3/4. Find the missing part.”",
          [NL(4, 8, 3, marks=["3 1/4", "7 3/4"], jumps=[["3 1/4", "7 1/4", "+4"], ["7 1/4", "7 3/4", "+2/4"]]), PW("7 3/4", ["3 1/4", "?"])],
          ar=["mixed number", "whole number"], tell="“The total is 7 3/4. Find the missing part.”"),
    ],
    "exit": [
        mm_note((2, 2, 5), (2, 3, 10), reveals="Partitions and converts to a common denominator (2/5 = 4/10)."),
        mm_note((3, 2, 3), (2, 7, 12), reveals="The fractions cross 1 whole: converts 15/12 and adds 1 more whole."),
    ],
})
