"""G4 · Subtract two mixed numbers.
Sources: WRM Y5 Autumn Block 4 (Fractions A) Step 17 teaching slides, worksheet, TA pre-teach, TA worksheet, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Simplified for SPED / ELL: one method only, partition
(subtract the whole numbers, then the fractions), as Guide D asks until it is secure. The improper fraction method is
named in the guide only. Exchanging 1 whole when the first fraction is too small comes in the I Do and ★★ up.
Pictures are redrawn (defs/_b014.py): stacked whole bars and a fraction bar, 3-line and 4-line working with write-in
boxes, number cards."""
from lessons import BOX, choices
from defs._b014 import (xeq, col, row, cards2, bubble, frame, vis, guide, P, finish5, warm_note, learn_note, mms_note, stack, mm3, mm4,
                        grid_rect, E, M, MIX, FB, FL, NL, PW, BM, MC)

L = dict(
    id="G4_Subtract_two_mixed_numbers", warm_h=30, check_h=48,
    tools=["fractionbar", "partwhole", "numberline", "barmodel", "multchart"],
    grade="Grade 4",
    title="Subtract two mixed numbers",
    ican="I can subtract two mixed numbers. I subtract the whole numbers, then the fractions.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 17",
    student_intro="In this lesson we will subtract two mixed numbers. We will subtract the whole numbers, then the fractions.",
    warm4=[
        dict(q='<p class="big">63 ÷ 7 =</p>', a="9", slide="63 ÷ 7 = ___", strand="Divide", when="fluency", calc=True),
        dict(q=f'Write the value of the digit 7 in 372,415.{frame(BOX)}', a="70,000",
             slide="Write the value of the digit 7 in 372,415.", strand="Place value", when="last term", calc=False),
        dict(q=f'Find the area. Count the squares.<div class="vis">{grid_rect(5, 3)}</div>{frame(f"{BOX} square units")}', a="15 square units",
             slide="Find the area of a rectangle 5 squares by 3 squares.", strand="Area", when="last term", calc=False),
        dict(q='<p class="big">4,568 + 3,795 =</p>', a="8,363", slide="4,568 + 3,795 = ___", strand="Add", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'<div class="vis">{E((7, 12), "−", (1, 6), "=", (None, 12), fs=46)}</div>', a="5/12", slide="7/12 − 1/6 = ___/12"),
        dict(q=f'Partition.<div class="vis">{E(M(4, 2, 7), "=", "box", "+", (None, 7), fs=46)}</div>', a="4 + 2/7", slide="4 2/7 = ___ + ___/7"),
        dict(q=f'Complete.<div class="vis">{E((3, 5), "=", (None, 15), fs=48)}</div>', a="9/15", slide="3/5 = ___/15"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 2 4/5"), ("partition", "split a number into parts: 2 4/5 = 2 + 4/5"),
               ("exchange", "swap 1 whole for equal parts: 1 = 5/5")],
        svg=col(stack(2, 4, 5, cross_whole=1, cross=1, unit=300, h=36, gap=10),
                E(M(2, 4, 5), "−", M(1, 1, 5), "=", "1", "+", (3, 5), "=", M(1, 3, 5), fs=32), gap=8),
        rule="Subtract the whole numbers. Subtract the fractions. Not enough parts? Exchange 1 whole first.",
        stem="The whole numbers make ___. The fractions make ___. The answer is ___.",
    ),
    ido=[
        dict(prompt="Find 2 5/6 − 1 1/3.", svg=mm3((2, 5, 6), (1, 1, 3), 6), a="1 + 3/6 = 1 3/6"),
        dict(prompt="Find 5 9/14 − 3 2/7.", svg=mm3((5, 9, 14), (3, 2, 7), 14), a="2 + 9/14 − 4/14 = 2 5/14"),
        dict(prompt="Find 3 1/4 − 1 7/8.", svg=row(stack(3, 2, 8, broke=True, unit=320, h=40, gap=10), mm4((3, 1, 4), (1, 7, 8), 8), gap=30),
             a="3 2/8 = 2 10/8. 2 − 1 = 1. 10/8 − 7/8 = 3/8. 1 3/8"),
    ],
    wedo=[
        dict(prompt="Find 4 7/12 − 1 1/6.", svg=mm3((4, 7, 12), (1, 1, 6), 12), a="3 + 7/12 − 2/12 = 3 5/12"),
        dict(prompt="Find 5 1/10 − 3 3/5.", svg=mm4((5, 1, 10), (3, 3, 5), 10), a="5 1/10 = 4 11/10. 4 11/10 − 3 6/10 = 1 5/10"),
        dict(prompt="Omar says 5 2/3 − 3 5/6 = 2 1/6. Find the mistake.", svg=bubble("Omar", [M(5, 2, 3), "−", M(3, 5, 6), "=", M(2, 1, 6)], fs=36),
             work=vis(E(M(5, 2, 3), "−", M(3, 5, 6), "=", MIX(6), fs=48, gap=6)), a="Omar did 5/6 − 4/6. Exchange: 4 10/6 − 3 5/6 = 1 5/6"),
        dict(prompt="Car A travels 15 1/4 km. Car B travels 21 5/12 km. Find the difference.", svg=mm3((21, 5, 12), (15, 1, 4), 12, unit="km"),
             a="6 + 5/12 − 3/12 = 6 2/12 km"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 3 4/5 − 1 1/5.", svg=mm3((3, 4, 5), (1, 1, 5), 5), a="2 3/5"),
        dict(stars=1, prompt="Find 4 5/8 − 2 3/8.", svg=mm3((4, 5, 8), (2, 3, 8), 8), a="2 2/8"),
        dict(stars=1, prompt="Find 3 1/2 − 2 1/4.", svg=mm3((3, 1, 2), (2, 1, 4), 4), a="1 + 2/4 − 1/4 = 1 1/4"),
        dict(stars=2, prompt="Find 4 4/5 − 2 3/10.", svg=mm3((4, 4, 5), (2, 3, 10), 10), a="2 + 8/10 − 3/10 = 2 5/10"),
        dict(stars=2, prompt="Find 16 1/2 − 5 1/4.", svg=mm3((16, 1, 2), (5, 1, 4), 4), a="11 + 2/4 − 1/4 = 11 1/4"),
        dict(stars=2, prompt="Find 3 5/8 − 1 3/4.", svg=mm4((3, 5, 8), (1, 3, 4), 8), a="3 5/8 − 1 6/8: 2 13/8 − 1 6/8 = 1 7/8"),
        dict(stars=3, prompt="Find 5 2/7 − 2 11/14.", svg=mm4((5, 2, 7), (2, 11, 14), 14), a="5 4/14 = 4 18/14. 4 18/14 − 2 11/14 = 2 7/14"),
        dict(stars=3, prompt="Find 2 cards with the smallest difference.", svg=cards2([M(5, 1, 2), M(2, 1, 3), M(4, 1, 9), M(4, 5, 9)], fs=36, write=False),
             work=vis(E("box", "−", "box", "=", "box", fs=48)), a="4 5/9 − 4 1/9 = 4/9"),
    ],
    exit=[
        dict(prompt="Find 3 3/5 − 1 8/15.", svg=mm3((3, 3, 5), (1, 8, 15), 15), a="2 + 9/15 − 8/15 = 2 1/15"),
        dict(prompt="Find 2 1/4 − 1 5/8.", svg=mm4((2, 1, 4), (1, 5, 8), 8), a="2 2/8 = 1 10/8. 1 10/8 − 1 5/8 = 5/8"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 17 · Subtract two mixed numbers"
L["guide_url"] = "https://drive.google.com/file/d/1KG06BZXf4quibex8Us0giin5GkzwP4mi/view"
L["guide"] = guide(
    one="To subtract two mixed numbers, partition both: “I subtract the whole numbers, then the fractions.” When the first fraction is too small, “I exchange 1 whole first.”",
    dnm="make the denominators the same before subtracting the fractions, and never subtract the fractions the other way round: if there are not enough parts, exchange 1 whole.",
    model="Stacked bars: whole bars and 1 fraction bar for the first mixed number, then 3 lines: whole numbers, fractions, answer.",
    avoid="Always converting to improper fractions (big numbers, slow). Show it only to fast finishers. Never subtract the denominators.",
    strands=["divide facts", "place value", "area", "add"],
    checks=["7/12 − 1/6 = 5/12 (subtract fractions).", "4 2/7 = 4 + 2/7 (partition).", "3/5 = 9/15 (equivalent fractions)."],
    gate="if 7/12 − 1/6 is not secure, stay on subtracting fractions with bars first (TA pre-teach).",
    vocab=[("mixed number", "a whole number and a fraction: 2 4/5"), ("partition", "split a number into parts: 2 4/5 = 2 + 4/5"),
           ("exchange", "swap 1 whole for equal parts: 1 = 5/5")],
    words=["“Partition both mixed numbers.”", "“Subtract the whole numbers. Subtract the fractions.”",
           "“Are the denominators the same?”", "“Is there enough to subtract? If not, exchange 1 whole.”"],
    routine="Line 1: whole numbers. Line 2: fractions (same denominator first). Line 3: put them together.",
    route=["2 5/6 − 1 1/3 with bars: 1 + 3/6 = 1 3/6.", "5 9/14 − 3 2/7: convert 2/7 = 4/14.", "3 1/4 − 1 7/8: 2/8 is less than 7/8, so exchange 1 whole: 2 10/8."],
    ido_watch=["<b>Subtracting the fractions the other way (7/8 − 2/8):</b> “Is there enough to take 7/8 from 2/8? No. Exchange 1 whole.”",
               "<b>Subtracting the denominators:</b> “The denominator stays. Subtract only the numerators.”"],
    talk="A subtracts the whole numbers. B subtracts the fractions. Both put them together. Swap.",
    wedo_watch=["<b>Forgetting the exchanged whole (writing 5 1/10 = 5 11/10):</b> “You took 1 whole. How many wholes are left?”"],
    stuck="Build the first mixed number with bars. Split 1 whole bar into equal parts. Cross out the second number.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction bars and a multiplication chart on the tables.",
    skip="Protect: same denominators, no exchange. Leave the exchange problems (★★ 6 and ★★★) for later.",
    exits=["3 3/5 − 1 8/15 = 2 + 9/15 − 8/15 = 2 1/15. Shows: partitions and makes a common denominator.",
           "2 1/4 − 1 5/8 = 1 10/8 − 1 5/8 = 5/8. Shows: exchanges 1 whole."],
    show="Kim's work: “4 3/7 − 2 11/14 = 4 6/14 − 2 11/14 = 2 5/14.” “What mistake did Kim make?” (Kim did 11/14 − 6/14. Exchange: 3 20/14 − 2 11/14 = 1 9/14.)",
    stems="“The whole numbers make ___. The fractions make ___. The answer is ___.” “There are not enough ___. I exchange 1 whole.”",
    support="Fraction bars (whole bars and fraction bars), a number line, a multiplication chart.",
)
L["warm_guide"] = warm_note(["divide facts", "place value", "area", "add"], "Give a multiplication chart for box 1 and grid paper for box 4.")
L["learn_guide"] = learn_note(
    ["mixed number", "partition", "exchange"], "Partition both mixed numbers: subtract the whole numbers, then the fractions.",
    say="“Whole numbers first. Then the fractions.”", student="“The whole numbers make 1. The fractions make 3/5. The answer is 1 3/5.”",
    tier2="Build 2 4/5 with bars. Cross out 1 whole bar and 1 fifth.",
    watch="Subtracting the whole numbers and forgetting the fractions. Response: “Now subtract the fractions.”",
    ar=["mixed number", "partition", "exchange"])

finish5(L, {
    "prereq": [
        P("In this problem we subtract 1/6 from 7/12.", "Make both denominators 12. Then subtract the numerators.",
          ["1/6 = 2/12.", "7 − 2 = 5.", "Write 5/12."],
          "“12 is a multiple of 6. Make both twelfths.”", "“7/12 − 1/6 = 7/12 − ___/12 = ___.”",
          "Point to each denominator. Ask: “Same or different?”", "Lay a sixths strip over twelfths.",
          "Writing 6/6. Response: “Make the denominators the same first.”", [FL([6, 12], ["1/6", "7/12"]), FB(12, 7)],
          ar=["denominator", "common denominator"], stuck="Gate: run the TA pre-teach with fraction bars."),
        P("In this problem we partition 4 2/7.", "A mixed number is a whole number and a fraction.", ["The whole number is 4.", "The fraction is 2/7."],
          "“What is the whole number? What is the fraction?”", "“4 2/7 = ___ + ___.”",
          "Point to 4, then to 2/7.", "Build it: 4 whole bars and 2 sevenths.",
          "Writing 4 + 2. Response: “The second part is a fraction: 2/7.”", [PW("4 2/7", ["4", "2/7"])], ar=["partition", "mixed number"]),
        P("In this problem we write 3/5 in fifteenths.", "Multiply the numerator and denominator by 3.", ["5 × 3 = 15.", "3 × 3 = 9.", "3/5 = 9/15."],
          "“What do we multiply 5 by to make 15?”", "“3/5 = ___/15.”",
          "Point to the numerator and the denominator.", "Use the multiplication chart, column 5.",
          "Writing 3/15. Response: “Same to the numerator and the denominator.”", [FL([5, 15], ["3/5"]), MC(5)], ar=["equivalent fractions"]),
    ],
    "ido": [
        mms_note((2, 5, 6), (1, 1, 3), tier2="Point to the bars: 2 whole bars and 5 sixths. Cross out 1 whole and 2 sixths."),
        mms_note((5, 9, 14), (3, 2, 7)),
        mms_note((3, 1, 4), (1, 7, 8), tier2="Point to the bars: the last whole bar is split into 8 eighths."),
    ],
    "wedo": [
        mms_note((4, 7, 12), (1, 1, 6)),
        mms_note((5, 1, 10), (3, 3, 5)),
        P("In this problem we find Omar's mistake.", "Omar subtracted the fractions the other way. Exchange 1 whole.",
          ["Make both denominators 6: 5 4/6 − 3 5/6.", "4/6 is less than 5/6. Exchange 1 whole: 4 10/6.",
           "Whole numbers: 4 − 3 = 1.", "Fractions: 10/6 − 5/6 = 5/6.", "The answer is 1 5/6."],
          "“Is there enough to take 5/6 from 4/6?”", "“Omar did ___. The answer is ___.”",
          "Pre-teach “mistake”.", "Build 5 4/6 with bars. Split 1 whole bar into 6 sixths.",
          "Agreeing with Omar. Response: “Check: 3 5/6 + 2 1/6 = 6. Is it 5 2/3?”", [FB(6, 34, 6), NL(6, 6, 3, jumps=[["3 5/6", "5 4/6", "+1 5/6"]])],
          ar=["exchange", "mixed number"]),
        mms_note((21, 5, 12), (15, 1, 4), intro="In this problem we find the difference: Car A 15 1/4 km, Car B 21 5/12 km.",
                 tools=[BM("Car B", "21 5/12", "Car A", "15 1/4", "km"), NL(12, 22, 15, jumps=[["15 3/12", "21 5/12", "+6 2/12"]])],
                 ar=("difference", "kilometer"), unit=" km"),
    ],
    "youdo": [
        mms_note((3, 4, 5), (1, 1, 5), star="★", tell="“Whole numbers first. Then the fifths.”"),
        mms_note((4, 5, 8), (2, 3, 8), star="★", tell="“Whole numbers first. Then the eighths.”"),
        mms_note((3, 1, 2), (2, 1, 4), star="★", tell="“Convert 1/2 to quarters first.”"),
        mms_note((4, 4, 5), (2, 3, 10), star="★★", tell="“Convert 4/5 to tenths: multiply by 2.”"),
        mms_note((16, 1, 2), (5, 1, 4), star="★★", tell="“Big whole numbers. Subtract them first: 16 − 5.”"),
        mms_note((3, 5, 8), (1, 3, 4), star="★★", tell="“Convert 3/4 = 6/8. Is 5/8 enough? Exchange 1 whole.”"),
        mms_note((5, 2, 7), (2, 11, 14), star="★★★", tell="“Convert 2/7 to fourteenths. Then check: enough or not enough?”"),
        P("In this problem we find 2 cards with the smallest difference.", "★★★ Look for 2 cards with the same whole number.",
          ["Look at the whole numbers: 5, 2, 4, 4.", "4 5/9 and 4 1/9 have the same whole number.", "4 5/9 − 4 1/9 = 4/9."],
          "“Which 2 cards are closest together?”", "“The smallest difference is ___ − ___ = ___.”",
          "Pre-teach “smallest” and “closest”.", "Put the 4 cards on a number line from 2 to 6.",
          "Choosing 5 1/2 and 2 1/3 (the greatest difference). Response: “Smallest means closest together.”",
          [NL(9, 6, 2, marks=["4 1/9", "4 5/9"]), PW("4 5/9", ["4 1/9", "?"])], ar=["difference", "mixed number"],
          tell="“Smallest difference means closest together. Look at the whole numbers.”"),
    ],
    "exit": [
        mms_note((3, 3, 5), (1, 8, 15), reveals="Partitions and makes a common denominator (3/5 = 9/15)."),
        mms_note((2, 1, 4), (1, 5, 8), reveals="Sees 2/8 is less than 5/8 and exchanges 1 whole."),
    ],
})
