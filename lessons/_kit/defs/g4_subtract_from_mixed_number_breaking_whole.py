"""G4 · Subtract from a mixed number - breaking the whole.
Sources: WRM Y5 Autumn Block 4 (Fractions A) Step 16 teaching slides, worksheet, TA pre-teach, TA worksheet, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Simplified for SPED / ELL: one method only, as Guide D
asks: make the denominators the same, see there are not enough parts, exchange 1 whole for equal parts, subtract.
"Breaking the whole" is said as "exchange 1 whole" (README fixed math words). The improper fraction method is named in
the guide only. Pictures are redrawn (defs/_b014.py): whole bars stacked over a fraction bar with the last whole bar
split into equal parts, and 2 or 3 write-in lines (convert, exchange, answer)."""
from lessons import BOX, choices
from defs._b014 import (xeq, col, row, bubble, frame, vis, guide, P, finish5, warm_note, learn_note, brk_note, stack, brk,
                        E, M, MIX, FB, FL, NL, PW, BM, MC)

L = dict(
    id="G4_Subtract_from_a_mixed_number_breaking_the_whole", warm_h=30, check_h=48,
    tools=["fractionbar", "fractionlines", "numberline", "barmodel", "multchart"],
    grade="Grade 4",
    title="Subtract from a mixed number - breaking the whole",
    ican="I can subtract a fraction from a mixed number. I exchange 1 whole when I need to.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 16",
    student_intro="In this lesson we will subtract a fraction from a mixed number. When there are not enough parts, we will exchange 1 whole.",
    warm4=[
        dict(q='<p class="big">6 × 8 =</p>', a="48", slide="6 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Compare. Write &lt;, &gt; or =.<div class="vis">{xeq(["45,320", "o", "45,302"], fs=34)}</div>', a=">",
             slide="Compare 45,320 and 45,302. Write <, > or =.", strand="Place value", when="last term", calc=False),
        dict(q=f'Find the total.<div class="vis">{xeq(["QR 2.50 + QR 1.25"], fs=32)}</div>{frame(f"QR {BOX}")}', a="QR 3.75",
             slide="Find the total: QR 2.50 + QR 1.25", strand="Money", when="last term", calc=False),
        dict(q='<p class="big">5,000 − 1,248 =</p>', a="3,752", slide="5,000 − 1,248 = ___", strand="Subtract", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{E("1", "=", (None, 5), fs=50)}</div>', a="5/5", slide="1 = ___/5"),
        dict(q=f'Complete.<div class="vis">{E((1, 4), "=", (None, 12), fs=50)}</div>', a="3/12", slide="1/4 = ___/12"),
        dict(q=f'<div class="vis">{E("2", "−", (1, 3), "=", MIX(3), fs=46)}</div>', a="1 2/3", slide="2 − 1/3 = ___ ___/3"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 2 1/5"), ("exchange", "swap 1 whole for equal parts: 1 = 5/5"),
               ("common denominator", "the same denominator for both fractions")],
        svg=col(stack(2, 1, 5, broke=True, cross=3, unit=300, h=36, gap=10),
                E(M(2, 1, 5), "−", (3, 5), "=", M(1, 6, 5), "−", (3, 5), "=", M(1, 3, 5), fs=32), gap=8),
        rule="Not enough parts? Exchange 1 whole for equal parts. Then subtract.",
        stem="There are not enough ___. I exchange 1 whole for ___ ___.",
    ),
    ido=[
        dict(prompt="Find 2 1/4 − 5/12.", svg=col(stack(2, 3, 12, broke=True, unit=420, h=44, gap=10), brk(2, (1, 4), (5, 12)), gap=12),
             a="2 3/12 − 5/12 = 1 15/12 − 5/12 = 1 10/12"),
        dict(prompt="Find 2 1/5 − 7/10.", svg=brk(2, (1, 5), (7, 10)), a="2 2/10 = 1 12/10. 1 12/10 − 7/10 = 1 5/10"),
        dict(prompt="Find 2 1/6 − 2/3.", svg=brk(2, (1, 6), (2, 3)), a="2 1/6 − 4/6 = 1 7/6 − 4/6 = 1 3/6"),
    ],
    wedo=[
        dict(prompt="Which one needs an exchange? Circle A or B.",
             svg=col(E("A:", M(3, 1, 2), "−", (9, 10), fs=40), E("B:", M(7, 3, 4), "−", (1, 8), fs=40), gap=6),
             work=choices(["A", "B"]), a="A (1/2 = 5/10, less than 9/10)"),
        dict(prompt="Find 5 1/10 − 4/5.", svg=brk(5, (1, 10), (4, 5)), a="5 1/10 − 8/10 = 4 11/10 − 8/10 = 4 3/10"),
        dict(prompt="Find 3 1/4 − 3/8.", svg=brk(3, (1, 4), (3, 8)), a="3 2/8 − 3/8 = 2 10/8 − 3/8 = 2 7/8"),
        dict(prompt="Mona jumps 3 2/9 m. Mona's second jump is 2/3 m shorter. Find the second jump.", svg=brk(3, (2, 9), (2, 3), unit="m"),
             a="3 2/9 − 6/9 = 2 11/9 − 6/9 = 2 5/9 m"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 2 1/3 − 2/3.", svg=row(stack(2, 1, 3, broke=True, unit=260, h=38, gap=10), brk(2, (1, 3), (2, 3)), gap=24),
             a="1 4/3 − 2/3 = 1 2/3"),
        dict(stars=1, prompt="Find 3 1/8 − 5/8.", svg=brk(3, (1, 8), (5, 8)), a="2 9/8 − 5/8 = 2 4/8"),
        dict(stars=1, prompt="Find 2 1/2 − 7/12.", svg=brk(2, (1, 2), (7, 12)), a="2 6/12 − 7/12 = 1 18/12 − 7/12 = 1 11/12"),
        dict(stars=2, prompt="Find 3 1/5 − 7/15.", svg=brk(3, (1, 5), (7, 15)), a="3 3/15 − 7/15 = 2 18/15 − 7/15 = 2 11/15"),
        dict(stars=2, prompt="Find 2 1/6 − 5/12.", svg=brk(2, (1, 6), (5, 12)), a="2 2/12 − 5/12 = 1 14/12 − 5/12 = 1 9/12"),
        dict(stars=2, prompt="Find 4 5/12 − 5/6.", svg=brk(4, (5, 12), (5, 6)), a="4 5/12 − 10/12 = 3 17/12 − 10/12 = 3 7/12"),
        dict(stars=3, prompt="A bag has 1 2/5 kg of carrots. Ali uses 7/10 kg. Find the mass left.", svg=brk(1, (2, 5), (7, 10), unit="kg"),
             a="1 4/10 = 14/10. 14/10 − 7/10 = 7/10 kg"),
        dict(stars=3, prompt="Tiny says you cannot find 4 1/6 − 2/3. Find the answer.", svg=bubble("Tiny", ["I cannot find", M(4, 1, 6), "−", (2, 3)], fs=34),
             work=vis(brk(4, (1, 6), (2, 3))), a="4 1/6 − 4/6 = 3 7/6 − 4/6 = 3 3/6"),
    ],
    exit=[
        dict(prompt="Find 3 1/5 − 4/5.", svg=brk(3, (1, 5), (4, 5)), a="2 6/5 − 4/5 = 2 2/5"),
        dict(prompt="Aisha has 3 1/4 kg of sugar. Aisha uses 7/8 kg. Find the mass left.", svg=brk(3, (1, 4), (7, 8), unit="kg"),
             a="3 2/8 − 7/8 = 2 10/8 − 7/8 = 2 3/8 kg"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 16 · Subtract from a mixed number - breaking the whole"
L["guide_url"] = "https://drive.google.com/file/d/1WsNkSpU5P5IoqsXsknRtzxDz8Rqx4a-W/view"
L["guide"] = guide(
    one="When the fraction we subtract is greater than the fraction part, there are not enough parts: “There are not enough twelfths, so I exchange 1 whole for 12 twelfths.” Then subtract.",
    dnm="never subtract the fractions the other way round (3 1/5 − 4/5 is not 3 3/5). Make the denominators the same, then exchange 1 whole.",
    model="Whole bars stacked over a fraction bar. Split the last whole bar into equal parts before any writing, then cross out.",
    avoid="Two methods at once. Teach the exchange (partition) method only; the improper fraction method (2 1/5 = 11/5) is for fast finishers. Say “exchange”, not “borrow”.",
    strands=["multiply facts", "compare numbers", "money", "subtract"],
    checks=["1 = 5/5 (a whole in equal parts).", "1/4 = 3/12 (equivalent fractions).", "2 − 1/3 = 1 2/3 (subtract from a whole)."],
    gate="if students cannot write 1 = 5/5 or 1/4 = 3/12, they cannot exchange. Run the TA pre-teach (bars, 2 1/3 − 2/9) first.",
    vocab=[("mixed number", "a whole number and a fraction: 2 1/5"), ("exchange", "swap 1 whole for equal parts: 1 = 5/5"),
           ("common denominator", "the same denominator for both fractions")],
    words=["“Which fraction is greater: the fraction part, or what we subtract?”", "“Is there enough to subtract? If not, what must we do?”",
           "“Exchange 1 whole for ___ parts.”", "“How many wholes are left now?”"],
    routine="Make the denominators the same. Compare the fractions. Not enough? Exchange 1 whole. Subtract. Write the mixed number.",
    route=["2 1/4 − 5/12 on bars: 2 3/12 = 1 15/12, so 1 10/12.", "2 1/5 − 7/10: 2 2/10 = 1 12/10, so 1 5/10.", "2 1/6 − 2/3: 2/3 = 4/6, 2 1/6 = 1 7/6, so 1 3/6."],
    ido_watch=["<b>Subtracting the other way (5/12 − 3/12):</b> “Is there enough to take 5 twelfths from 3 twelfths? No. Exchange 1 whole.”",
               "<b>Forgetting to take 1 from the wholes (2 15/12):</b> “You used 1 whole. How many wholes are left?”"],
    talk="A says “enough” or “not enough”. B exchanges 1 whole. Both subtract. Swap.",
    wedo_watch=["<b>Exchanging when there is enough:</b> “Compare first. 6/8 is more than 1/8: no exchange needed.”"],
    stuck="Forced choice: “Enough or not enough?” Give 2 1/3 − 2/3 with bars and one method only.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction bars and a multiplication chart on the tables.",
    skip="Protect: same denominators (★). Leave the ★★★ problems for later.",
    exits=["3 1/5 − 4/5 = 2 6/5 − 4/5 = 2 2/5. Shows: exchanges 1 whole.",
           "3 1/4 − 7/8 = 3 2/8 − 7/8 = 2 10/8 − 7/8 = 2 3/8 kg. Shows: converts, exchanges in a problem."],
    show="A) 2 1/7 − 6/14 and B) 2 6/7 − 1/14. “Which one needs an exchange? How do you know?” (A: 1/7 = 2/14, less than 6/14.)",
    stems="“There are not enough ___. I exchange 1 whole for ___ ___.” “The answer is ___.”",
    support="Fraction bars (whole bars that split into parts), a number line, a multiplication chart.",
)
L["warm_guide"] = warm_note(["multiply facts", "compare numbers", "money", "subtract"], "Give a multiplication chart for box 1 and grid paper for box 4.")
L["learn_guide"] = learn_note(
    ["mixed number", "exchange", "common denominator"], "Not enough parts: exchange 1 whole for equal parts, then subtract.",
    say="“Is there enough to subtract 3/5? No. Exchange 1 whole for 5 fifths.”", student="“There are not enough fifths. I exchange 1 whole for 5 fifths.”",
    tier2="Build 2 1/5 with bars. Swap 1 whole bar for 5 fifths. Cross out 3 fifths.",
    watch="Subtracting 1/5 from 3/5 instead. Response: “Start with 2 1/5. Take away 3/5.”",
    ar=["mixed number", "exchange", "common denominator"])

finish5(L, {
    "prereq": [
        P("In this problem we write 1 whole in fifths.", "1 whole is 5 fifths.", ["Split 1 whole into 5 equal parts.", "Count the parts: 5.", "Write 5/5."],
          "“How many fifths make 1 whole?”", "“1 = ___/5.”",
          "Point to the 5 parts. Say “fifths”.", "Fold a paper strip into 5 parts.",
          "Writing 1/5. Response: “Count all the parts in 1 whole.”", [FB(5, 5)], ar=["whole", "denominator"],
          stuck="Gate: run the TA pre-teach with fraction bars."),
        P("In this problem we write 1/4 in twelfths.", "Multiply the numerator and denominator by 3.", ["4 × 3 = 12.", "1 × 3 = 3.", "1/4 = 3/12."],
          "“What do we multiply 4 by to make 12?”", "“1/4 = ___/12.”",
          "Point to the numerator and the denominator.", "Lay a quarters strip over twelfths.",
          "Writing 1/12. Response: “Same to the numerator and the denominator.”", [FL([4, 12], ["1/4"])], ar=["equivalent fractions"]),
        P("In this problem we subtract 1/3 from 2.", "Exchange 1 whole for 3 thirds.", ["2 = 1 + 3/3.", "3/3 − 1/3 = 2/3.", "Write 1 2/3."],
          "“How many thirds in 1 whole?”", "“2 − 1/3 = ___ ___/3.”",
          "Point to the 2 whole bars.", "Build 2 whole bars. Split 1 bar into 3 thirds.",
          "Writing 2 1/3 or 1 1/3. Response: “Take 1/3 away from 1 whole: 2/3 is left.”", [FB(3, 6, 2), NL(3, 2, 0, jumps=[["2", "1 2/3", "−1/3"]])],
          ar=["whole", "mixed number"]),
    ],
    "ido": [
        brk_note(2, (1, 4), (5, 12), tier2="Point to the bars: the last whole bar is split into 12 twelfths."),
        brk_note(2, (1, 5), (7, 10)),
        brk_note(2, (1, 6), (2, 3)),
    ],
    "wedo": [
        P("In this problem we find which one needs an exchange.", "Compare the fraction part with what we subtract.",
          ["A: 1/2 = 5/10. 5/10 is less than 9/10.", "B: 3/4 = 6/8. 6/8 is more than 1/8.", "Circle A."],
          "“Is there enough to subtract?”", "“___ needs an exchange because ___ is less than ___.”",
          "Pre-teach “enough” and “not enough”.", "Shade 1/2 and 9/10 on tenths bars. Compare.",
          "Circling B (the bigger numbers). Response: “Compare the fractions, not the whole numbers.”", [FL([2, 10], ["1/2", "9/10"]), FL([4, 8], ["3/4", "1/8"])],
          ar=["exchange", "compare"]),
        brk_note(5, (1, 10), (4, 5)),
        brk_note(3, (1, 4), (3, 8)),
        brk_note(3, (2, 9), (2, 3), intro="In this problem we find Mona's second jump: 3 2/9 m − 2/3 m.", unit=" m",
                 tools=[BM("Jump 1", "3 2/9", "Jump 2", "?", "m"), FB(9, 29, 4)], ar=("exchange", "meter")),
    ],
    "youdo": [
        brk_note(2, (1, 3), (2, 3), star="★", tell="“Look at the bars. 1/3 is not enough. Exchange 1 whole.”"),
        brk_note(3, (1, 8), (5, 8), star="★", tell="“1/8 is less than 5/8. Exchange 1 whole for 8/8.”"),
        brk_note(2, (1, 2), (7, 12), star="★", tell="“Convert 1/2 to twelfths first. Then compare.”"),
        brk_note(3, (1, 5), (7, 15), star="★★", tell="“1/5 = 3/15. Is 3/15 enough?”"),
        brk_note(2, (1, 6), (5, 12), star="★★", tell="“1/6 = 2/12. Exchange 1 whole for 12/12.”"),
        brk_note(4, (5, 12), (5, 6), star="★★", tell="“Convert 5/6 to twelfths. Then compare.”"),
        brk_note(1, (2, 5), (7, 10), star="★★★", intro="In this problem we find the carrots left: 1 2/5 kg − 7/10 kg.", unit=" kg",
                 tell="“Convert 2/5 to tenths. There is only 1 whole to exchange.”", ar=("exchange", "kilogram")),
        brk_note(4, (1, 6), (2, 3), star="★★★", intro="In this problem we check Tiny: can we find 4 1/6 − 2/3?",
                 tell="“We can. Convert 2/3 to sixths. Then exchange 1 whole.”",
                 watch="Agreeing with Tiny. Response: “Exchange 1 whole. Now is there enough?”"),
    ],
    "exit": [
        brk_note(3, (1, 5), (4, 5), reveals="Sees 1/5 is less than 4/5 and exchanges 1 whole."),
        brk_note(3, (1, 4), (7, 8), intro="In this problem we find the sugar left: 3 1/4 kg − 7/8 kg.", unit=" kg",
                 reveals="Converts (1/4 = 2/8) and exchanges 1 whole in a problem."),
    ],
})
