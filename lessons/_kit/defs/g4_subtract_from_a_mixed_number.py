"""G4 · Subtract from a mixed number.
Sources: WRM Y5 Autumn Block 4 (Fractions A) Step 15 teaching slides, worksheet, TA pre-teach, TA worksheet, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Simplified for SPED / ELL: partition the mixed number
and subtract from one part only: a whole number from the wholes (the fraction stays), or a fraction from the fraction
(the whole number stays). One denominator is a multiple of the other. No exchange here (that is the lesson "Subtract from a mixed number -
breaking the whole"), except the count-on difference to the next whole on a number line (WRM slide). Pictures are redrawn (defs/_b014.py): whole bars
stacked over a fraction bar, a number line from 7 to 8, one-line working with write-in boxes."""
from lessons import BOX, choices
from defs._b014 import (xeq, col, bubble, rect_sides, frame, vis, guide, P, finish5, warm_note, learn_note, mf_note, mw_note, stack,
                        mf2, fline, E, M, MIX, FB, FL, NL, PW, BM, MC)

L = dict(
    id="G4_Subtract_from_a_mixed_number", warm_h=30, check_h=48,
    tools=["fractionbar", "partwhole", "numberline", "fractionlines", "multchart"],
    grade="Grade 4",
    title="Subtract from a mixed number",
    ican="I can subtract a whole number or a fraction from a mixed number.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 15",
    student_intro="In this lesson we will partition a mixed number. Then we will subtract a whole number or a fraction.",
    warm4=[
        dict(q='<p class="big">1,000 − 450 =</p>', a="550", slide="1,000 − 450 = ___", strand="Subtract", when="fluency", calc=True),
        dict(q=f'Find 10,000 more than 64,250.{frame(BOX)}', a="74,250",
             slide="Find 10,000 more than 64,250.", strand="Place value", when="last term", calc=False),
        dict(q=f'Find the perimeter of the square.<div class="vis">{rect_sides("7 cm", "7 cm", W=130, H=130)}</div>{frame(f"{BOX} cm")}', a="28 cm",
             slide="Find the perimeter of a square with sides of 7 cm.", strand="Perimeter", when="last term", calc=False),
        dict(q='<p class="big">34 × 6 =</p>', a="204", slide="34 × 6 = ___", strand="Multiply", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Partition.<div class="vis">{E(M(3, 4, 5), "=", "box", "+", (None, 5), fs=46)}</div>', a="3 + 4/5", slide="3 4/5 = ___ + ___/5"),
        dict(q=f'<div class="vis">{E((4, 5), "−", (1, 5), "=", (None, 5), fs=50)}</div>', a="3/5", slide="4/5 − 1/5 = ___/5"),
        dict(q=f'Complete.<div class="vis">{E((1, 4), "=", (None, 8), fs=50)}</div>', a="2/8", slide="1/4 = ___/8"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 2 3/4"), ("partition", "split a number into parts: 2 3/4 = 2 + 3/4"),
               ("common denominator", "the same denominator for both fractions")],
        svg=col(stack(2, 3, 4, cross=1, unit=300, h=36, gap=10), E(M(2, 3, 4), "−", (1, 4), "=", M(2, 2, 4), fs=34), gap=8),
        rule="Partition the mixed number. Subtract a whole number from the wholes. Subtract a fraction from the fraction.",
        stem="I subtract from the ___. The ___ stays the same.",
    ),
    ido=[
        dict(prompt="Find 2 1/3 − 1/12.", svg=col(stack(2, 4, 12, unit=420, h=44, gap=10), mf2(2, (1, 3), (1, 12)), gap=12),
             a="2 4/12 − 1/12 = 2 3/12"),
        dict(prompt="Find 2 1/3 − 1.", svg=col(stack(2, 1, 3, unit=300, h=40, gap=10), E(M(2, 1, 3), "−", "1", "=", MIX(3), fs=46), gap=10),
             a="1 1/3"),
        dict(prompt="Find 2 3/8 − 1/4.", svg=mf2(2, (3, 8), (1, 4)), a="2 3/8 − 2/8 = 2 1/8"),
    ],
    wedo=[
        dict(prompt="Find 4 2/7 − 3.", svg=E(M(4, 2, 7), "−", "3", "=", MIX(7), fs=48), a="1 2/7"),
        dict(prompt="Find 1 7/8 − 3/4.", svg=mf2(1, (7, 8), (3, 4)), a="1 7/8 − 6/8 = 1 1/8"),
        dict(prompt="Ali cycles 8 km. Mona cycles 7 5/8 km. Find the difference.",
             svg=col(fline(7, 8, w=560, fs=32, mark=5), E("8", "−", M(7, 5, 8), "=", (None, 8), "km", fs=44), gap=8), a="3/8 km"),
        dict(prompt="A jug has 1 3/5 L of juice. Noor pours 4/15 L into a cup. Find the juice left.", svg=mf2(1, (3, 5), (4, 15), unit="L"),
             a="1 9/15 − 4/15 = 1 5/15 L"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 3 4/7 − 2/7.", svg=col(stack(3, 4, 7, unit=300, h=36, gap=8), mf2(3, (4, 7), (2, 7)), gap=10), a="3 2/7"),
        dict(stars=1, prompt="Find 5 3/4 − 2.", svg=E(M(5, 3, 4), "−", "2", "=", MIX(4), fs=48), a="3 3/4"),
        dict(stars=1, prompt="Find 1 1/2 − 3/8.", svg=mf2(1, (1, 2), (3, 8)), a="1 4/8 − 3/8 = 1 1/8"),
        dict(stars=2, prompt="Find 3 3/16 − 1/8.", svg=mf2(3, (3, 16), (1, 8)), a="3 3/16 − 2/16 = 3 1/16"),
        dict(stars=2, prompt="Find 2 5/6 − 2/3.", svg=mf2(2, (5, 6), (2, 3)), a="2 5/6 − 4/6 = 2 1/6"),
        dict(stars=2, prompt="Find 6 11/12 − 3/4.", svg=mf2(6, (11, 12), (3, 4)), a="6 11/12 − 9/12 = 6 2/12"),
        dict(stars=3, prompt="Complete. Find 1 way.", svg=E(("m", 3, None, 5), "−", (None, 20), "=", M(3, 1, 20), fs=50),
             a="For example 3 1/5 − 3/20 (4/20 − 3/20), 3 2/5 − 7/20, 3 3/5 − 11/20, 3 4/5 − 15/20"),
        dict(stars=3, prompt="Hamad throws 15 3/4 m. Ali throws 7/12 m less. Find Ali's throw.", svg=mf2(15, (3, 4), (7, 12), unit="m"),
             a="15 9/12 − 7/12 = 15 2/12 m"),
    ],
    exit=[
        dict(prompt="Find 3 4/5 − 2.", svg=E(M(3, 4, 5), "−", "2", "=", MIX(5), fs=48), a="1 4/5"),
        dict(prompt="Find 2 2/3 − 1/6.", svg=mf2(2, (2, 3), (1, 6)), a="2 4/6 − 1/6 = 2 3/6"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 15 · Subtract from a mixed number"
L["guide_url"] = "https://drive.google.com/file/d/11-Isu36In5G_aodkVusyfflsMaPVxAKM/view"
L["guide"] = guide(
    one="Partition the mixed number and subtract from one part only: “A mixed number is a whole part and a fraction part. I subtract from one part. The other part stays the same.”",
    dnm="subtract a whole number from the wholes (the fraction stays); subtract a fraction from the fraction (the whole number stays). Make the denominators the same first.",
    model="Whole bars stacked over a fraction bar: cross out a whole bar, or cross out parts of the fraction bar. A number line for the difference.",
    avoid="Converting the mixed number to an improper fraction (not needed). No exchange here: that is the lesson “Subtract from a mixed number - breaking the whole”.",
    strands=["subtract", "place value", "perimeter", "multiply"],
    checks=["3 4/5 = 3 + 4/5 (partition).", "4/5 − 1/5 = 3/5 (same denominator).", "1/4 = 2/8 (equivalent fractions)."],
    gate="if partitioning a mixed number or 4/5 − 1/5 is not secure, run the TA pre-teach (2 1/4 − 1, then 2 4/5 − 1/5) on bars first.",
    vocab=[("mixed number", "a whole number and a fraction: 2 3/4"), ("partition", "split a number into parts: 2 3/4 = 2 + 3/4"),
           ("common denominator", "the same denominator for both fractions")],
    words=["“Partition the mixed number. Which part do we subtract from?”", "“Are we subtracting a whole or a fraction?”",
           "“If the denominators are different, what do we do first?”", "“What stays the same: the whole number or the fraction?”"],
    routine="Partition. Decide: a whole or a fraction? Subtract from that part. Keep the other part. Put them together.",
    route=["2 1/3 − 1/12 on bars: 1/3 = 4/12, so 2 3/12.", "2 1/3 − 1 on bars: cross out 1 whole bar, 1 1/3.", "2 3/8 − 1/4: 1/4 = 2/8, so 2 1/8."],
    ido_watch=["<b>Subtracting from the wrong part (2 1/3 − 1 = 2 0/3):</b> “1 is a whole. Subtract it from the wholes.”",
               "<b>Dropping the whole number (writing 3/12):</b> “Where did the 2 go? It stays.”"],
    talk="A says “a whole” or “a fraction”. B subtracts from that part. Both say what stays the same. Swap.",
    wedo_watch=["<b>Subtracting over different denominators (1 7/8 − 3/4 = 1 4/4):</b> “Same-size parts first. Make both eighths.”"],
    stuck="Forced choice: “Are we subtracting a whole or a fraction?” Then cross out on the bars.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction bars and a multiplication chart on the tables.",
    skip="Protect: subtract a whole, or a fraction with the same denominator (★). Leave the ★★★ problems for later.",
    exits=["3 4/5 − 2 = 1 4/5. Shows: subtracts the whole, keeps the fraction.",
           "2 2/3 − 1/6 = 2 4/6 − 1/6 = 2 3/6. Shows: converts, keeps the whole number."],
    show="True or false: “2 − 3/7 is less than 1.” False: 2 − 3/7 = 1 4/7. “We take less than 1 from 2, so more than 1 is left.”",
    stems="“I subtract from the ___. The ___ stays the same.” “The answer is ___.”",
    support="Fraction bars (whole bars and fraction bars), a number line, a multiplication chart.",
)
L["warm_guide"] = warm_note(["subtract", "place value", "perimeter", "multiply"], "Give grid paper for box 4 and a place value chart for box 2.")
L["learn_guide"] = learn_note(
    ["mixed number", "partition", "common denominator"], "Partition the mixed number. Subtract from one part. The other part stays the same.",
    say="“Are we subtracting a whole or a fraction?”", student="“I subtract from the fraction. The whole number stays the same.”",
    tier2="Build 2 3/4 with bars. Cross out 1 quarter. The 2 whole bars stay.",
    watch="Subtracting from the whole number (1 3/4). Response: “1/4 is a fraction. Subtract it from the fraction.”",
    ar=["mixed number", "partition", "common denominator"])

finish5(L, {
    "prereq": [
        P("In this problem we partition 3 4/5.", "A mixed number is a whole number and a fraction.", ["The whole number is 3.", "The fraction is 4/5."],
          "“What is the whole number? What is the fraction?”", "“3 4/5 = ___ + ___.”",
          "Point to 3, then to 4/5.", "Build it: 3 whole bars and 4 fifths.",
          "Writing 3 + 4. Response: “The second part is a fraction: 4/5.”", [PW("3 4/5", ["3", "4/5"])], ar=["partition", "mixed number"],
          stuck="Gate: run the TA pre-teach with bars."),
        P("In this problem we subtract 1/5 from 4/5.", "Same denominator: subtract the numerators.", ["The denominators are the same.", "4 − 1 = 3.", "Write 3/5."],
          "“4 fifths − 1 fifth = ___ fifths.”", "“4/5 − 1/5 = ___.”",
          "Say “fifths” with the class.", "Shade 4 fifths. Cross out 1.",
          "Writing 3/0. Response: “Fifths stay fifths.”", [FB(5, 4)], ar=["numerator", "denominator"]),
        P("In this problem we write 1/4 in eighths.", "Multiply the numerator and denominator by 2.", ["4 × 2 = 8.", "1 × 2 = 2.", "1/4 = 2/8."],
          "“What do we multiply 4 by to make 8?”", "“1/4 = ___/8.”",
          "Point to the numerator and the denominator.", "Lay a quarters strip over eighths.",
          "Writing 1/8. Response: “Same to the numerator and the denominator.”", [FL([4, 8], ["1/4"])], ar=["equivalent fractions"]),
    ],
    "ido": [
        mf_note(2, (1, 3), (1, 12), tier2="Point to the bars: 2 whole bars and 4 twelfths. Cross out 1 twelfth."),
        mw_note(2, 1, 3, 1, tier2="Point to the bars. Cross out 1 whole bar. The 1/3 stays."),
        mf_note(2, (3, 8), (1, 4)),
    ],
    "wedo": [
        mw_note(4, 2, 7, 3),
        mf_note(1, (7, 8), (3, 4)),
        P("In this problem we find the difference between 8 km and 7 5/8 km.", "Count on from 7 5/8 to 8 on the number line.",
          ["Find 7 5/8 on the line.", "Count on in eighths to 8: 3 jumps.", "The difference is 3/8 km."],
          "“How many eighths from 7 5/8 to 8?”", "“The difference is ___ km.”",
          "Pre-teach “difference” with 2 bars: Ali and Mona.", "Point to each eighth on the line. Count 1, 2, 3.",
          "Writing 1 3/8 (8 − 7 = 1). Response: “7 5/8 is close to 8. Count on.”",
          [NL(8, 8, 7, marks=["7 5/8"], jumps=[["7 5/8", "8", "+3/8"]]), BM("Ali", "8", "Mona", "7 5/8", "km")], ar=["difference", "kilometer"]),
        mf_note(1, (3, 5), (4, 15), intro="In this problem we find the juice left: 1 3/5 L − 4/15 L.", unit=" L", ar=("mixed number", "liter")),
    ],
    "youdo": [
        mf_note(3, (4, 7), (2, 7), star="★", tell="“Cross out 2 sevenths. The 3 wholes stay.”"),
        mw_note(5, 3, 4, 2, star="★", tell="“2 is a whole number. The 3/4 stays.”"),
        mf_note(1, (1, 2), (3, 8), star="★", tell="“Convert 1/2 to eighths first.”"),
        mf_note(3, (3, 16), (1, 8), star="★★", tell="“Convert 1/8 to sixteenths: multiply by 2.”"),
        mf_note(2, (5, 6), (2, 3), star="★★", tell="“Convert 2/3 to sixths. The 2 stays.”"),
        mf_note(6, (11, 12), (3, 4), star="★★", tell="“Convert 3/4 to twelfths: multiply by 3.”"),
        P("In this problem we complete 3 ___/5 − ___/20 = 3 1/20.", "★★★ The whole number 3 stays. Convert fifths to twentieths.",
          ["Choose a numerator: 1/5 = 4/20.", "4/20 − ___/20 = 1/20.", "4 − 3 = 1. Write 3."],
          "“What is 1/5 in twentieths?”", "“3 ___/5 − ___/20 = 3 1/20.”",
          "Pre-teach “find 1 way”.", "Use a fraction wall: fifths over twentieths.",
          "Writing 3 1/5 − 1/20. Response: “1/5 = 4/20. 4/20 − 1/20 is 3/20, not 1/20.”", [FL([5, 20], ["1/5", "2/5"]), MC(5)],
          ar=["equivalent fractions", "mixed number"], tell="“The 3 stays. Convert the fifths to twentieths first.”"),
        mf_note(15, (3, 4), (7, 12), star="★★★", intro="In this problem we find Ali's throw: 15 3/4 m − 7/12 m.", unit=" m",
                tell="“Less means subtract. Convert 3/4 to twelfths.”", ar=("mixed number", "meter"),
                tools=[BM("Hamad", "15 3/4", "Ali", "?", "m"), FL([4, 12], ["3/4", "7/12"])]),
    ],
    "exit": [
        mw_note(3, 4, 5, 2, reveals="Subtracts the whole number and keeps the fraction."),
        mf_note(2, (2, 3), (1, 6), reveals="Converts (2/3 = 4/6), subtracts the fraction and keeps the whole number."),
    ],
})
