"""G4 · Add to a mixed number.
Sources: WRM Y5 Autumn Block 4 (Fractions A) Step 12 teaching slides, worksheet, TA pre-teach, TA worksheet, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Simplified for SPED / ELL: partition the mixed number
(whole number + fraction), add the whole numbers, add the fractions (same denominator first, then one denominator a
multiple of the other), put them back together. Crossing a whole is kept for ★★★ only. Pictures are redrawn
(defs/_wk14g4.py): part-whole models, whole bars plus a fraction bar, equation rows with write-in boxes."""
from lessons import BOX, choices
from defs._wk14g4 import (xeq, pwf, bubble, col, row, mixbars, frame, vis, guide, P, finish5, warm_note, learn_note,
                          mfrac_note, whole_note, M, MIX, FB, FL, NL, PW, C1, C2)

MC = lambda c: {"k": "multchart", "col": c}
E = lambda *items, fs=36: xeq(list(items), fs=fs)


def two(l1, l2, gap=6):
    return col(l1, l2, gap=gap)


L = dict(
    id="G4_Add_to_a_mixed_number", warm_h=30, check_h=48,
    tools=["partwhole", "fractionbar", "numberline", "fractionlines", "multchart"],
    grade="Grade 4",
    title="Add to a mixed number",
    ican="I can add a whole number or a fraction to a mixed number.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 12",
    student_intro="In this lesson we will add to a mixed number. We will add the whole numbers, then add the fractions.",
    warm4=[
        dict(q='<p class="big">8 × 7 =</p>', a="56", slide="8 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q='Circle the prime number.' + choices(["9", "15", "7", "21"]), a="7",
             slide="Circle the prime number: 9, 15, 7, 21.", strand="Primes", when="last month", calc=False),
        dict(q='<p class="big">QR 5.00 − QR 2.75 =</p>', a="QR 2.25", slide="QR 5.00 − QR 2.75 = ___", strand="Money", when="last term", calc=True),
        dict(q='<p class="big">846 ÷ 3 =</p>', a="282", slide="846 ÷ 3 = ___", strand="Divide", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Complete the part-whole model.<div class="vis">{pwf(M(3, 1, 4), ["3", None], r=50, fs=30)}</div>', a="1/4", slide="3 1/4 = 3 + ___"),
        dict(q=f'<div class="vis">{E((4, 9), "+", (3, 9), "=", (None, 9), fs=46)}</div>', a="7/9", slide="4/9 + 3/9 = ___/9"),
        dict(q=f'<div class="vis">{E((1, 3), "=", (None, 9), fs=48)}</div>', a="3/9", slide="1/3 = ___/9"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 1 1/3"), ("whole number", "0, 1, 2, 3 ... with no fraction part"),
               ("partition", "split a number into parts: 1 1/3 = 1 + 1/3")],
        svg=row(pwf(M(1, 1, 3), ["1", (1, 3)], r=54, fs=30), E(M(1, 1, 3), "=", "1", "+", (1, 3), fs=36), gap=30),
        rule="Partition the mixed number. Add the whole numbers. Add the fractions. Put them back together.",
        stem="The whole numbers make ___. The fractions make ___. The total is ___.",
    ),
    ido=[
        dict(prompt="Find 2 3/5 + 5.", svg=two(E("2", "+", "5", "=", "box", fs=44), E(M(2, 3, 5), "+", "5", "=", MIX(5), fs=44)), a="2 + 5 = 7, so 7 3/5"),
        dict(prompt="Find 4 1/7 + 4/7.", svg=col(mixbars(4, 1, 7, unit=120, h=54), two(E((1, 7), "+", (4, 7), "=", (None, 7), fs=44), E(M(4, 1, 7), "+", (4, 7), "=", MIX(7), fs=44)), gap=14),
             a="1/7 + 4/7 = 5/7, so 4 5/7"),
        dict(prompt="Find 2 1/3 + 5/9.", svg=two(E((1, 3), "=", (None, 9), fs=44), E(M(2, 1, 3), "+", (5, 9), "=", MIX(9), fs=44)),
             a="3/9 + 5/9 = 8/9, so 2 8/9"),
    ],
    wedo=[
        dict(prompt="Find 3 1/4 + 2.", svg=two(E("3", "+", "2", "=", "box", fs=44), E(M(3, 1, 4), "+", "2", "=", MIX(4), fs=44)), a="5 1/4"),
        dict(prompt="Find 5 2/9 + 4/9.", svg=two(E((2, 9), "+", (4, 9), "=", (None, 9), fs=44), E(M(5, 2, 9), "+", (4, 9), "=", MIX(9), fs=44)), a="5 6/9"),
        dict(prompt="Tiny says 4 2/9 + 5/9 = 7/9. Is Tiny right?", svg=bubble("Tiny", [M(4, 2, 9), "+", (5, 9), "=", (7, 9)], fs=42),
             work=choices(["Yes", "No"]) + vis(E(M(4, 2, 9), "+", (5, 9), "=", MIX(9), fs=52)), a="No. 4 7/9: Tiny dropped the 4."),
        dict(prompt="Find 5 3/10 + 1/5.", svg=two(E((1, 5), "=", (None, 10), fs=44), E(M(5, 3, 10), "+", (1, 5), "=", MIX(10), fs=44)),
             a="3/10 + 2/10 = 5/10, so 5 5/10"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the part-whole model.", svg=pwf(M(4, 2, 5), [None, (2, 5)], r=62, fs=32), a="4"),
        dict(stars=1, prompt="Find 12 + 3 7/8.", svg=two(E("12", "+", "3", "=", "box", fs=44), E("12", "+", M(3, 7, 8), "=", MIX(8), fs=44)), a="15 7/8"),
        dict(stars=1, prompt="Find 5 4/9 + 3/9.", svg=two(E((4, 9), "+", (3, 9), "=", (None, 9), fs=52), E(M(5, 4, 9), "+", (3, 9), "=", MIX(9), fs=52)), a="5 7/9"),
        dict(stars=2, prompt="Find 3 1/9 + 4 + 6.", svg=col(E("3", "+", "4", "+", "6", "=", "box", fs=48), E(M(3, 1, 9), "+", "4", "+", "6", fs=48), E("=", MIX(9), fs=48), gap=2), a="13 1/9"),
        dict(stars=2, prompt="Find 2/12 + 3 7/12.", svg=two(E((2, 12), "+", (7, 12), "=", (None, 12), fs=44), E((2, 12), "+", M(3, 7, 12), "=", MIX(12), fs=44)), a="3 9/12"),
        dict(stars=2, prompt="Find 1/4 + 5 5/12.", svg=two(E((1, 4), "=", (None, 12), fs=44), E((1, 4), "+", M(5, 5, 12), "=", MIX(12), fs=44)),
             a="3/12 + 5/12 = 8/12, so 5 8/12"),
        dict(stars=3, prompt="Tiny says 2/9 + 3 1/3 = 3 3/12. Find the right answer.", svg=bubble("Tiny", [(2, 9), "+", M(3, 1, 3), "=", M(3, 3, 12)], fs=38),
             work=vis(E((2, 9), "+", M(3, 1, 3), "=", MIX(9), fs=52)), a="1/3 = 3/9, so 2/9 + 3/9 = 5/9. The answer is 3 5/9."),
        dict(stars=3, prompt="Find 1 1/3 + 5/6.", svg=col(E((1, 3), "=", (None, 6), fs=44), E((None, 6), "+", (5, 6), "=", (None, 6), fs=44), E(M(1, 1, 3), "+", (5, 6), "=", MIX(6), fs=44), gap=4),
             a="2/6 + 5/6 = 7/6 = 1 1/6, so 1 + 1 1/6 = 2 1/6"),
    ],
    exit=[
        dict(prompt="Find 3 4/7 + 2/7.", svg=E(M(3, 4, 7), "+", (2, 7), "=", MIX(7), fs=46), a="3 6/7"),
        dict(prompt="Find 2 1/3 + 4/9.", svg=two(E((1, 3), "=", (None, 9), fs=46), E(M(2, 1, 3), "+", (4, 9), "=", MIX(9), fs=46)), a="1/3 = 3/9, so 2 7/9"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 12 · Add to a mixed number"
L["guide_url"] = "https://drive.google.com/file/d/1ckNYCS4AP20SiQLmzv6LYwvR56Y6BdHz/view"
L["guide"] = guide(
    one="To add to a mixed number, keep the parts separate: add the whole numbers, then add the fractions: “I add the whole numbers first, then add the fraction back on.” When the denominators differ, “I make the denominators the same first.”",
    dnm="never drop the whole number (4 2/9 + 5/9 is 4 7/9, not 7/9), and never add the denominators.",
    model="A part-whole model (1 1/3 = 1 + 1/3) and whole bars with one fraction bar beside them.",
    avoid="Converting to improper fractions here (slower). Leave crossing a whole (1 1/3 + 5/6) to ★★★.",
    strands=["multiply facts", "prime numbers", "money", "divide"],
    checks=["3 1/4 = 3 + 1/4 (partition).", "4/9 + 3/9 = 7/9 (same denominator).", "1/3 = 3/9 (equivalent fractions)."],
    gate="if students cannot partition 3 1/4, build it with 3 whole bars and 1 quarter first (TA pre-teach).",
    vocab=[("mixed number", "a whole number and a fraction: 1 1/3"), ("whole number", "0, 1, 2, 3 ... with no fraction part"),
           ("partition", "split a number into parts: 1 1/3 = 1 + 1/3")],
    words=["“Partition the mixed number: the whole number and the fraction.”", "“Add the whole numbers first. Then put the fraction back on.”",
           "“The denominator names the parts. It stays the same.”", "“Make the denominators the same first.”"],
    routine="Point to the whole number. Point to the fraction. Add like parts. Put them back together.",
    route=["2 3/5 + 5: add the whole numbers.", "4 1/7 + 4/7: add the fractions.", "2 1/3 + 5/9: convert, then add the fractions."],
    ido_watch=["<b>Adding the whole number to the numerator (2 8/5):</b> “5 is a whole number. Add it to the 2.”",
               "<b>Dropping the whole number:</b> “Where did the 4 go? Add it back.”"],
    talk="A partitions the mixed number. B adds the like parts. Swap.",
    wedo_watch=["<b>Adding the denominators (2/9 + 3/3 = 5/12):</b> “The denominator names the parts. It stays.”"],
    stuck="Build the mixed number with whole bars and a fraction bar. Cover the whole bars while adding the fractions.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction bars and number lines on the tables.",
    skip="Protect: whole + mixed and fraction + mixed (same denominator). Leave the ★★★ problems for later.",
    exits=["3 4/7 + 2/7 = 3 6/7. Shows: adds the fractions, keeps the whole.", "2 1/3 + 4/9 = 2 3/9 + 4/9 = 2 7/9. Shows: converts, then adds."],
    show="“Sam says 4 2/9 + 5/9 = 7/9.” “What did Sam forget?” (The 4: 4 7/9.)",
    stems="“The whole numbers make ___. The fractions make ___. The total is ___.”",
    support="Fraction bars (whole bars and fraction bars), a number line, a multiplication chart.",
)
L["warm_guide"] = warm_note(["multiply facts", "prime numbers", "money", "divide"], "Give a multiplication chart for box 1 and grid paper for boxes 3 and 4.")
L["learn_guide"] = learn_note(
    ["mixed number", "whole number", "partition"], "A mixed number is a whole number and a fraction. Partition it to add.",
    say="“What is the whole number? What is the fraction?”", student="“1 1/3 = 1 + 1/3.”",
    tier2="Build 1 1/3 with 1 whole bar and 1 third. Point to each part.",
    watch="Reading 1 1/3 as 11/3. Response: “1 whole and 1 third. Partition it.”",
    ar=["mixed number", "whole number", "partition"])

finish5(L, {
    "prereq": [
        P("In this problem we partition 3 1/4.", "A mixed number is a whole number and a fraction.", ["The whole number is 3.", "The fraction is 1/4.", "Write 1/4."],
          "“What is the whole number? What is the fraction?”", "“3 1/4 = 3 + ___.”",
          "Point to 3, then to 1/4.", "Build it: 3 whole bars and 1 quarter.",
          "Writing 1. Response: “The other part is a fraction: 1/4.”", [PW("3 1/4", ["3", "1/4"])], ar=["partition", "mixed number"],
          stuck="Gate: build 3 1/4 with whole bars first."),
        P("In this problem we add 4/9 and 3/9.", "Same denominator: add the numerators.", ["4 + 3 = 7.", "Keep the denominator: 7/9."],
          "“4 ninths + 3 ninths = ___ ninths.”", "“4/9 + 3/9 = ___.”",
          "Say “ninths” with the class.", "Shade 4 then 3 parts on a ninths bar.",
          "Writing 7/18. Response: “Ninths stay ninths.”", [FB(9, 7)], ar=["numerator", "denominator"]),
        P("In this problem we write 1/3 in ninths.", "Multiply the numerator and denominator by 3.", ["3 × 3 = 9.", "1 × 3 = 3.", "1/3 = 3/9."],
          "“What do we multiply 3 by to make 9?”", "“1/3 = ___/9.”",
          "Point to the numerator and the denominator.", "Lay a thirds strip over ninths.",
          "Writing 1/9. Response: “Same to the numerator and the denominator.”", [FL([3, 9], ["1/3"])], ar=["equivalent fractions"]),
    ],
    "ido": [
        whole_note(5, 2, 3, 5),
        mfrac_note(4, (1, 7), (4, 7), tier2="Point to the bars: 4 full bars and 1 seventh. Shade 4 more sevenths."),
        mfrac_note(2, (1, 3), (5, 9)),
    ],
    "wedo": [
        whole_note(2, 3, 1, 4),
        mfrac_note(5, (2, 9), (4, 9)),
        P("In this problem we check Tiny's answer.", "Tiny dropped the whole number.", ["Partition: 4 + 2/9.", "2/9 + 5/9 = 7/9.", "Add the 4 back: 4 7/9. Circle No."],
          "“Where did the 4 go?”", "“Tiny is not right. The answer is ___.”",
          "Pre-teach “right” and “not right”.", "Build 4 2/9 with bars. Add 5 ninths.",
          "Circling Yes. Response: “Is 7/9 more or less than 4?”", [FB(9, 43, 5), PW("?", ["4 2/9", "5/9"])], ar=["mixed number", "whole number"]),
        mfrac_note(5, (3, 10), (1, 5)),
    ],
    "youdo": [
        P("In this problem we find the missing part of 4 2/5.", "★ The parts are the whole number and the fraction.", ["The fraction part is 2/5.", "The other part is the whole number: 4."],
          "“What is the whole number in 4 2/5?”", "“4 2/5 = ___ + 2/5.”",
          "Point to each circle.", "Build 4 2/5 with bars.",
          "Writing 2 or 5. Response: “4 2/5 is 4 wholes and 2 fifths.”", [PW("4 2/5", ["4", "2/5"])], ar=["partition", "whole number"],
          tell="“The missing part is the whole number.”"),
        whole_note(12, 3, 7, 8, intro="In this problem we add 12 and 3 7/8.", star="★", tell="“Add 12 and 3. Keep 7/8.”"),
        mfrac_note(5, (4, 9), (3, 9), star="★", tell="“Add the ninths. Keep the 5.”"),
        whole_note([4, 6], 3, 1, 9, star="★★", tell="“Add all the whole numbers: 3, 4 and 6.”"),
        mfrac_note(3, (7, 12), (2, 12), fr_first=True, star="★★", tell="“Add the twelfths. Keep the 3.”"),
        mfrac_note(5, (5, 12), (1, 4), fr_first=True, star="★★", tell="“Convert 1/4 to twelfths first.”"),
        P("In this problem we find Tiny's mistake.", "★★★ Make the denominators the same. Do not add them.",
          ["Convert: 1/3 = 3/9.", "2/9 + 3/9 = 5/9.", "Keep the 3: 3 5/9."],
          "“Did Tiny make the denominators the same?”", "“Tiny added the ___. The answer is ___.”",
          "Pre-teach “mistake”.", "Lay a thirds strip over ninths.",
          "Writing 3 3/9 (no conversion). Response: “1/3 is 3/9. Convert first.”", [FL([3, 9], ["1/3"]), FB(9, 32, 4)], ar=["denominator", "common denominator"],
          tell="“Check the denominators. Tiny added them.”"),
        mfrac_note(1, (1, 3), (5, 6), star="★★★", tell="“7/6 is more than 1. Add 1 more whole.”",
                   watch="Writing 1 7/6. Response: “7/6 is greater than 1. Convert it: 1 1/6.”"),
    ],
    "exit": [
        mfrac_note(3, (4, 7), (2, 7), reveals="Adds a same-denominator fraction and keeps the whole number."),
        mfrac_note(2, (1, 3), (4, 9), reveals="Converts to a common denominator, then adds."),
    ],
})
