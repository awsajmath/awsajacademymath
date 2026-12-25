"""G4 · Multiply a non-unit fraction by an integer.
Sources: WRM Y5 Spring Block 2 (Fractions B) Step 2 teaching slides, worksheet and its Guide D teaching guide
(Curriculum Hub), plus the G4 CCSS Number & Operations: Fractions test item (fraction × whole number with a mixed
number answer: 1/2 × 7, 3 × 5/8). Pictures are redrawn (defs/_yb34.py): bars of equal parts with one color per lot,
and a fraction number line with equal jumps. Repeated addition → multiply the numerator, keep the denominator;
an improper answer becomes a mixed number. Every fraction is stacked (the renderer stacks a/b; boxes are box over box).
Built by year batch yb34 in the new design (warm4, intros, tools, calc cells, test formats, work areas)."""
from defs._yb34 import (lines, yes_no, Wm, wcalc, big, fr, ffr, ffrs, choices, mc, tf_rows, frac_lots, frac_jumps, fnum,
                        note, attach, guide, gd, finish_warm, FBAR, NLF, MIX, GRID)

L = dict(
    id="G4_Multiply_a_non_unit_fraction_by_an_integer", warm_h=30, check_h=46,
    tools=["fractionbar", "numberline", "mixedfrac", "grid"],
    grade="Grade 4",
    title="Multiply a non-unit fraction by an integer",
    ican="I can multiply a fraction by a whole number. I write big answers as mixed numbers.",
    ccss="4.NF.B.4",
    wrm="WRM Year 5 · Spring Block 2 · Step 2",
    prereq=[
        dict(q=ffr("1/5 × 3 = {F}"), a="3/5", slide="1/5 × 3 = ___"),
        dict(q=fr("2 + 2 + 2 is {B} lots of 2."), a="3", slide="2 + 2 + 2 is ___ lots of 2."),
        dict(q=f'Write 8/7 as a mixed number.{ffr("{M}")}', a="1 1/7", slide="Write 8/7 as a mixed number."),
    ],
    intro=dict(
        vocab=[("numerator", "the top number: how many parts"), ("denominator", "the bottom number: the size of the parts"),
               ("integer", "a whole number")],
        svg=frac_lots(2, 9, 3),
        rule="Multiply the numerator by the integer. The denominator stays the same. If the numerator is bigger, write a mixed number.",
        stem="___ lots of ___ is ___. The denominator stays the same.",
    ),
    ido=[
        dict(prompt="Rashid drinks 2/9 of a pitcher each day. He drinks for 3 days. How much does he drink?", svg=frac_lots(2, 9, 3),
             work=ffrs("2/9 + 2/9 + 2/9 = {F}", "2/9 × 3 = {F}"), a="6/9. 6/9.",
             notes="SAY: “3 lots of 2 ninths. Count the shaded ninths: 2, 4, 6. 6 ninths.” “Only the top changes: the parts are still ninths.”"),
        dict(wide=True, prompt="Jump 4 times. Each jump is 2/7.", svg=frac_jumps(2, 7, 4, land="?"),
             work=ffr("2/7 × 4 = {F} = {M}"), a="8/7 = 1 1/7",
             notes="DO: Jump 2 sevenths 4 times: 2, 4, 6, 8 sevenths. “We passed 1. 7 sevenths make 1 whole, 1 seventh more: 1 and 1 seventh.”"),
        dict(prompt="Multiply. Then simplify to a whole number.", work=ffr("5/6 × 6 = {F} = {B}"), a="30/6 = 5",
             notes="THINK ALOUD: “5 × 6 = 30. 30 sixths. 6 sixths make 1 whole, so 30 sixths make 5 wholes.”"),
    ],
    wedo=[
        dict(prompt="Use the bar. Complete.", svg=frac_lots(3, 8, 2), work=ffr("3/8 × 2 = {F}"), a="6/8",
             notes="Partners: A counts the eighths in each lot, B writes. 3 + 3 = 6 eighths."),
        dict(prompt="Multiply. Write a mixed number.", work=ffr("1/2 × 7 = {F} = {M}"), a="7/2 = 3 1/2",
             notes="ASK: “7 halves. How many wholes?” 2 halves make 1: 6 halves = 3 wholes, 1 half left: 3 and 1 half."),
        dict(prompt="Circle True or False for each one.", work=tf_rows("3/5 × 2 = 6/10", "2/11 × 5 = 10/11"), a="False (6/5). True.",
             notes="ASK: “Did the parts change size?” No: still fifths. 3/5 × 2 = 6/5, not 6/10. Row 2: 2 × 5 = 10 elevenths: true."),
        dict(prompt="Which is equal to 3/4 × 3? Circle it.", work=mc(["9/12", "9/4", "3/12", "6/4"]), a="b) 9/4",
             notes="ASK: “What happens to the denominator?” It stays 4. 3 × 3 = 9: 9 quarters."),
    ],
    youdo=[
        dict(stars=1, prompt="Use the bar. Complete.", svg=frac_lots(2, 7, 3), work=ffr("2/7 × 3 = {F}"), a="6/7"),
        dict(stars=1, prompt="Complete.", work=ffr("4/11 + 4/11 = 4/11 × {B} = {F}"), a="2. 8/11."),
        dict(stars=1, prompt="Multiply.", work=ffr("3/10 × 3 = {F}"), a="9/10"),
        dict(stars=2, prompt="Multiply. Write a mixed number.", work=ffr("3 × 5/8 = {F} = {M}"), a="15/8 = 1 7/8"),
        dict(stars=2, wide=True, prompt="Jump 3 times. Each jump is 3/5. Write a mixed number.", svg=frac_jumps(3, 5, 3, land="?"),
             work=ffr("3/5 × 3 = {F} = {M}"), a="9/5 = 1 4/5"),
        dict(stars=2, prompt="Amna uses 3/4 of a cup of rice for 1 pot. She makes 5 pots. How many cups of rice does she use? Write a mixed number.",
             work=True, a="3/4 × 5 = 15/4 = 3 3/4 cups"),
        dict(stars=3, prompt="Tamim says 3/7 × 3 = 9/21. Circle Yes or No. Explain.", work=yes_no() + lines(2),
             a="No. Tamim multiplied the denominator too. The parts are still sevenths: 9/7 = 1 2/7."),
        dict(stars=3, prompt="Find the missing numbers.", work=ffr(f"{fnum(7)} × 3 = 12/7") + ffr("2/9 × {B} = 10/9"), a="4. 5."),
    ],
    exit=[
        dict(wide=True, prompt="Multiply.", work=ffr("2/9 × 4 = {F}"), a="8/9"),
        dict(wide=True, prompt="Multiply. Write a mixed number.", work=ffr("4/5 × 3 = {F} = {M}"), a="12/5 = 2 2/5"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 2 · Step 2 · Multiply a non-unit fraction by an integer"
L["guide_url"] = "https://drive.google.com/file/d/1wmy5e7dKLBVTlvaJjR80MJdaMHasp2BN/view"
L["guide"] = guide(
    one="Multiplying a non-unit fraction by an integer is repeated addition of that fraction: multiply the numerator by the integer and keep the denominator.",
    dnm="the denominator stays the same (3/5 × 2 is 6/5, not 6/10); an improper answer becomes a mixed number.",
    model="Bars of equal parts with each lot in its own color; a fraction number line with equal jumps.",
    avoid="Multiplying the denominator too. Thinking the answer must be bigger than both numbers.",
    strands=[], checks=["1/5 × 3 = 3/5.", "2 + 2 + 2 is 3 lots of 2.", "8/7 = 1 1/7."],
    gate="if converting improper fractions to mixed numbers is not secure, keep answers at 1 or less first (as the instructional assistant pre-teach does).",
    vocab=[("numerator", "the top number"), ("denominator", "the bottom number"), ("integer", "a whole number")],
    words=["“3 lots of 2 ninths.”", "“Only the top changes. The parts stay ninths.”", "“How many wholes? How many parts left?”"],
    routine="Write the repeated addition → write it as × → shade the lots → multiply the numerator → convert to a mixed number if needed.",
    route=["2/9 × 3 as 2/9 + 2/9 + 2/9 = 6/9.", "2/7 × 4 = 8/7 = 1 1/7 on a number line.", "5/6 × 6 = 30/6 = 5."],
    ido_watch=["<b>3/5 × 2 = 6/10:</b> “Did the parts get smaller? No: still fifths.”", "<b>Leaves 8/7:</b> “7 sevenths make 1 whole.”"],
    talk="A says the repeated addition. B says the multiplication and the answer. Swap.",
    wedo_watch=["<b>1/2 × 7 = 7/14:</b> “Halves stay halves: 7 halves.”", "<b>Circles 9/12:</b> “Check the denominator.”"],
    stuck="Shade the lots on fraction strips, one color per lot, and count the parts.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips on every table. Grid areas: write each step.",
    skip="Protect: multiply the numerator, keep the denominator, convert. Leave ★★★ 8 (missing numbers) for fast finishers.",
    exits=["2/9 × 4 = 8/9: multiplies the numerator, keeps the denominator.", "4/5 × 3 = 12/5 = 2 2/5: multiplies, then converts (CCSS assessment format)."],
    show="Show Tamim's 3/7 × 3 = 9/21. “Shade it. Are the parts twenty-firsts?”",
    stems="“___ lots of ___ is ___.” “The denominator stays the same.” “___ is ___ wholes and ___ left.”",
    support="Fraction strips, a fraction number line, the mixed numbers tool.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: numerator, denominator and integer.",
                      point="× an integer means lots of the fraction. The parts do not change size, so only the numerator is multiplied.",
                      ell="Point to the top and the bottom of a fraction card as you say the words. Frame: “___ lots of ___ is ___.”",
                      student="“3 lots of 2 ninths is 6 ninths.” Choral, partner, alone.",
                      tier2="Fraction strips: lay down 3 lots of 2 ninths and count the ninths.")
finish_warm(L, [
    wcalc("8 × 7 =", "56", "Multiply", "fluency"),
    Wm(f'Round 4,628 to the nearest hundred.{fr("{B}")}', "4,600", "Round 4,628 to the nearest hundred.", "Rounding", "last term"),
    Wm(f'Find the time from 9:40 to 10:15.{fr("{B} minutes")}', "35 minutes", "Find the time from 9:40 to 10:15.", "Time", "earlier grade"),
    Wm(f'Is 29 a prime number? Circle.{choices(["yes", "no"])}', "yes (only 1 × 29)", "Is 29 a prime number?", "Prime numbers", "last term"),
], "A times table chart for box 1; a number line 4,600 to 4,700 for box 2; a clock for box 3; counters for box 4.")

N = note
NOTES = {
    "prereq": [
        N("In this problem we multiply a unit fraction.", "3 lots of 1 fifth is 3 fifths.", "Frame: “3 lots of 1 fifth is 3 fifths.”",
          "Fraction strip: shade 1 fifth 3 times.", "Writing 3/15. Response: “Are the parts still fifths?”", tools=[FBAR(5, 3)]),
        N("In this problem we see repeated addition as lots of.", "2 + 2 + 2 is 3 lots of 2.", "Frame: “___ lots of 2.”",
          "Count the 2s on fingers.", "Writing 6. Response: “How many 2s? Count them.”", tools=[{"k": "equalgroups", "groups": 3, "each": 2, "total": 6}]),
        N("In this problem we write 8 sevenths as a mixed number.", "7 sevenths make 1 whole; 1 seventh is left: 1 and 1 seventh.", "Frame: “8 sevenths is 1 whole and 1 seventh.”",
          "Number line in sevenths to 2.", "Writing 1 8/7. Response: “Take 7 sevenths away for the whole.”",
          stuck="Gate: if converting is not secure, keep answers at 1 or less first.", tools=[MIX(8, 7)]),
    ],
    "ido": [
        N("In this problem we see 2/9 × 3 as repeated addition.", "3 lots of 2 ninths: 6 ninths. The parts stay ninths.", "Frame: “3 lots of 2 ninths is 6 ninths.”",
          "Fraction strips in 3 colors.", "Writing 6/27. Response: “Are the parts smaller? No: still ninths.”",
          steps="1. Add: 2/9 + 2/9 + 2/9. 2. Count the ninths: 6. 3. Write × 3. 4. 6/9.", student="“The denominator stays the same.”", tools=[FBAR(9, 6, 1)]),
        N("In this problem we jump on a number line.", "4 jumps of 2 sevenths land on 8 sevenths = 1 and 1 seventh.", "Frame: “8 sevenths is 1 whole and 1 seventh.”",
          "Count the jumps aloud: 2, 4, 6, 8 sevenths.", "Stopping at 1. Response: “Count all 4 jumps.”",
          steps="1. Jump 2 sevenths 4 times. 2. Land on 8 sevenths. 3. 7 sevenths = 1 whole. 4. 1 and 1 seventh.",
          tools=[NLF(2, 7), MIX(8, 7)]),
        N("In this problem we multiply and get a whole number.", "5 × 6 = 30 sixths; 6 sixths = 1, so 30 sixths = 5.", "Frame: “30 sixths is 5 wholes.”",
          "Mixed numbers tool: 30 sixths.", "Writing 30/36. Response: “The denominator stays 6.”",
          steps="1. Multiply the numerator: 5 × 6 = 30. 2. Keep 6. 3. 30 ÷ 6 = 5 wholes.", tools=[MIX(30, 6)]),
    ],
    "wedo": [
        N("In this problem we use a bar.", "2 lots of 3 eighths: 6 eighths.", "Frame: “2 lots of 3 eighths is 6 eighths.”", "Fraction strips in 2 colors.",
          "Writing 6/16. Response: “Still eighths.”", tools=[FBAR(8, 6, 1)]),
        N("In this problem we multiply 1/2 by 7.", "7 halves: 6 halves make 3 wholes, 1 half left: 3 and 1 half.", "Frame: “7 halves is 3 and 1 half.”",
          "Draw 4 circles cut in half; shade 7 halves.", "Writing 7/14. Response: “Halves stay halves.”", tools=[MIX(7, 2)]),
        N("In this problem we check 2 sentences.", "3/5 × 2 = 6/5 (still fifths), so row 1 is false. Row 2: 2 × 5 = 10 elevenths, so it is true.", "Teach: True = right. False = not right.",
          "Shade 3 fifths twice on fifths strips.", "Calling row 1 true. Response: “Are the parts tenths?”", tools=[FBAR(5, 6, 2)]),
        N("In this problem we choose 3/4 × 3.", "3 × 3 = 9 quarters: 9/4.", "Read the 4 choices aloud.", "Fraction strips: 3 lots of 3 quarters.",
          "Circling 9/12. Response: “The denominator stays the same.”", tools=[FBAR(4, 9, 3)]),
    ],
    "youdo": [
        N("In this problem we use a bar.", "3 lots of 2 sevenths: 6 sevenths.", "Frame: “3 lots of 2 sevenths is 6 sevenths.”", "Fraction strips.",
          "Writing 6/21. Response: “Still sevenths.”", steps="1. Count the lots: 3. 2. Count the sevenths: 6. 3. Write 6/7.",
          tell="“Only the top number changes.”", tools=[FBAR(7, 6, 1)]),
        N("In this problem we write addition as multiplication.", "2 lots of 4 elevenths = 4/11 × 2 = 8/11.", "Frame: “2 lots of 4 elevenths.”",
          "Count the 4/11s: how many?", "Writing 8/22. Response: “Elevenths stay elevenths.”", steps="1. Count the fractions added: 2. 2. Write × 2. 3. 4 × 2 = 8. 4. 8/11.",
          tell="“How many groups? That is the integer.”", tools=[FBAR(11, 8, 1)]),
        N("In this problem we multiply a fraction.", "3 × 3 = 9 tenths: 9/10.", "Frame: “3 lots of 3 tenths is 9 tenths.”", "Fraction strips.",
          "Writing 9/30. Response: “Keep the tenths.”", steps="1. Multiply the numerator: 9. 2. Keep 10. 3. 9/10.", tell="“Keep the denominator.”", tools=[FBAR(10, 9, 1)]),
        N("In this problem we multiply and write a mixed number.", "3 × 5 eighths = 15 eighths = 1 and 7 eighths.", "Frame: “15 eighths is 1 whole and 7 eighths.”",
          "Mixed numbers tool: 15 eighths.", "Writing 15/24. Response: “Eighths stay eighths.”",
          steps="1. 3 × 5 = 15. 2. 15/8. 3. 8 eighths = 1 whole. 4. 7 left: 1 7/8.", tell="“The integer can come first. It is the same.”", tools=[MIX(15, 8)]),
        N("In this problem we jump on a number line.", "3 jumps of 3 fifths: 9 fifths = 1 and 4 fifths.", "Frame: “9 fifths is 1 whole and 4 fifths.”",
          "Count each jump aloud.", "Writing 9/15. Response: “Still fifths.”", steps="1. Jump 3 fifths 3 times. 2. Land on 9/5. 3. 5 fifths = 1. 4. 1 4/5.",
          tell="“Count the fifths. Past 1? Make a mixed number.”", tools=[NLF(2, 5)]),
        N("In this problem we solve a 2-step word problem.", "3/4 × 5 = 15/4 = 3 and 3 quarters cups.", "Frame: “5 lots of 3 quarters is ___.”",
          "Draw 5 cups on the grid; shade 3 quarters in each.", "Writing 15/20. Response: “The parts are quarters.”",
          steps="1. Write 3/4 × 5. 2. 15/4. 3. 4 quarters = 1: 12 quarters = 3. 4. 3 left: 3 3/4 cups.", tell="“Multiply first. Then make a mixed number.”",
          tools=[MIX(15, 4)]),
        N("In this problem we check Tamim's answer.", "Tamim multiplied the denominator. Sevenths stay sevenths: 9/7 = 1 2/7.", "Frame: “Tamim is not right because ___.”",
          "Shade it on sevenths strips.", "Agreeing with Tamim. Response: “Shade it. Are the parts twenty-firsts?”",
          steps="1. 3/7 × 3: 3 lots of 3 sevenths. 2. 9 sevenths. 3. Tamim changed the parts. 4. Circle No. Explain.", tell="“What happens to the denominator?”",
          reveals="Knows why the denominator stays.", tools=[FBAR(7, 9, 2), MIX(9, 7)]),
        N("In this problem we find missing numbers.", "4 × 3 = 12, so the numerator is 4. 2 × 5 = 10, so the integer is 5.", "Frame: “___ × 3 = 12.”",
          "Use the times tables.", "Writing 9 (12 − 3). Response: “It is ×, not +.”", steps="1. Look at the numerators. 2. Which times fact? 3. Write the missing number.",
          tell="“Use a times table fact.”", tools=[{"k": "multchart", "col": 3, "hit": [4, 3]}, {"k": "multchart", "col": 2, "hit": [5, 2]}]),
    ],
    "exit": [
        N("In this problem we multiply a fraction.", "2 × 4 = 8 ninths.", "Read it aloud.", "Allow fraction strips.",
          "Writing 8/36. Note it; reteach keeping the denominator.", tools=[FBAR(9, 8, 1)], reveals="Multiplies the numerator, keeps the denominator."),
        N("In this problem we multiply and convert.", "4 × 3 = 12 fifths. 12/5 = 2 2/5.", "Read it aloud.", "Allow the mixed numbers tool.",
          "Leaving 12/5 or writing 2 12/5. Note it; reteach converting.", tools=[MIX(12, 5)], reveals="Multiplies, then converts (the CCSS assessment format)."),
    ],
}


# ---- 26 Nov (QA qw7): Visual / concrete support card on every problem; warm-up wording and tools (pre-loaded)
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


SUP = {
    "prereq": [
        S(["Take 3 fifths strips (1 fifth each).", "Lay them in a row on a whole strip.", "Count: 1, 2, 3 fifths."],
          ["Draw a bar in 5 equal parts.", "Shade 1 part 3 times.", "Write 3 fifths."], "“The parts are fifths. 3 lots of 1 fifth is 3 fifths.”", [FBAR(5, 3, 1)]),
        S(["Make 3 groups of 2 counters.", "Count the groups: 3."], ["Draw 3 circles with 2 dots in each.", "Write 3 lots of 2."],
          "“How many 2s? That is how many lots.”", [{"k": "equalgroups", "groups": 3, "each": 2, "total": 6}]),
        S(["Lay 8 sevenths strips.", "Put 7 of them on a whole strip: 1 whole.", "1 seventh is left: 1 and 1 seventh."],
          ["Draw 2 bars in 7 parts.", "Shade 7 parts in bar 1 and 1 part in bar 2."], "“7 sevenths make 1 whole.”", [MIX(8, 7), FBAR(7, 8, 2)]),
    ],
    "ido": [
        S(["Take 2 ninths strips in blue, 2 in yellow, 2 in green.", "Lay them on a whole strip in ninths.", "Count all the ninths: 6."],
          ["Draw a bar in 9 parts.", "Shade 2 parts, 3 times, a new color each time.", "6 ninths shaded."], "“3 lots of 2 ninths. The parts stay ninths.”", [FBAR(9, 6, 1)]),
        S(["Make a paper strip from 0 to 2 in sevenths.", "Jump a counter 2 sevenths, 4 times: 2, 4, 6, 8.", "It lands past 1: 1 and 1 seventh."],
          ["Draw 2 bars in 7 parts.", "Shade 8 parts: 1 full bar and 1 part."], "“7 sevenths is 1 whole. 1 seventh more.”", [NLF(2, 7), MIX(8, 7)]),
        S(["Make 6 bars of 5 sixths with fraction strips.", "Move sixths to fill wholes: 6 sixths each.", "30 sixths fill 5 wholes."],
          ["Draw 5 bars in 6 parts, all shaded.", "Count: 30 sixths. 5 wholes."], "“6 sixths is 1 whole. 30 sixths is 5 wholes.”", [MIX(30, 6), FBAR(6, 30, 5)]),
    ],
    "wedo": [
        S(["Lay 3 eighths strips in blue, 3 in yellow.", "Count the eighths: 6."], ["Draw a bar in 8 parts.", "Shade 3, then 3 more."],
          "“2 lots of 3 eighths is 6 eighths.”", [FBAR(8, 6, 1)]),
        S(["Take 7 half strips.", "Put 2 halves on each whole strip: 3 wholes.", "1 half is left: 3 and 1 half."],
          ["Draw 4 circles cut in half.", "Shade 7 halves.", "3 full circles and 1 half."], "“2 halves make 1 whole.”", [MIX(7, 2), FBAR(2, 7, 4)]),
        S(["Row 1: lay 3 fifths strips, 2 times: 6 fifths, not tenths.", "Row 2: lay 2 elevenths strips, 5 times: 10 elevenths."],
          ["Draw a bar in 5 parts. Shade 3, then 3 more: it goes past 1.", "The parts are still fifths."], "“Did the parts change size? No. So the denominator stays.”",
          [FBAR(5, 6, 2), FBAR(11, 10, 1)]),
        S(["Lay 3 quarters strips, 3 times.", "Count the quarters: 9."], ["Draw 3 bars in 4 parts. Shade 3 in each.", "9 quarters: 9 over 4."],
          "“3 lots of 3 quarters is 9 quarters.”", [FBAR(4, 9, 3), MIX(9, 4)]),
    ],
    "youdo": [
        S(["Lay 2 sevenths strips, 3 times.", "Count the sevenths: 6."], ["Draw a bar in 7 parts. Shade 2 parts, 3 times."],
          "“3 lots of 2 sevenths is 6 sevenths.”", [FBAR(7, 6, 1)]),
        S(["Lay 4 elevenths strips, 2 times.", "2 lots: × 2. Count: 8 elevenths."], ["Draw a bar in 11 parts. Shade 4, then 4 more."],
          "“How many groups? 2. So × 2.”", [FBAR(11, 8, 1)]),
        S(["Lay 3 tenths strips, 3 times.", "Count: 9 tenths."], ["Draw a bar in 10 parts. Shade 3, 3 times."],
          "“3 lots of 3 tenths is 9 tenths.”", [FBAR(10, 9, 1)]),
        S(["Lay 5 eighths strips, 3 times: 15 eighths.", "Fill 1 whole with 8 eighths.", "7 eighths left: 1 and 7 eighths."],
          ["Draw 2 bars in 8 parts.", "Shade 15 parts: 1 full bar and 7 parts."], "“8 eighths is 1 whole.”", [MIX(15, 8), FBAR(8, 15, 2)]),
        S(["Jump a counter 3 fifths, 3 times on a 0 to 2 strip.", "It lands on 9 fifths: past 1.", "5 fifths = 1 whole, 4 fifths left."],
          ["Draw 2 bars in 5 parts. Shade 9 parts."], "“5 fifths is 1 whole. 4 fifths more.”", [NLF(2, 5), MIX(9, 5)]),
        S(["Use 5 paper cups. Put a 3 quarters strip in each.", "Count the quarters: 15.", "Make wholes: 4 quarters each. 3 wholes, 3 quarters left."],
          ["Draw 4 bars in 4 parts.", "Shade 15 parts: 3 full bars and 3 parts."], "“5 pots, 3 quarters each. 15 quarters is 3 and 3 quarters.”",
          [MIX(15, 4), FBAR(4, 15, 4)]),
        S(["Lay 3 sevenths strips, 3 times: 9 sevenths.", "Put a twenty-firsts strip next to it: the parts are much smaller."],
          ["Draw 2 bars in 7 parts. Shade 9 parts.", "Count: 1 whole and 2 sevenths."], "“Tamim changed the size of the parts. The parts are still sevenths.”",
          [FBAR(7, 9, 2), MIX(9, 7)]),
        S(["Row 1: make 12 sevenths in 3 equal lots. Each lot has 4 sevenths.", "Row 2: lay 2 ninths strips until you have 10 ninths. Count the lots: 5."],
          ["Draw 12 parts in 3 equal groups: 4 in each.", "Draw 10 parts in groups of 2: 5 groups."], "“The numerators multiply: 4 × 3 = 12 and 2 × 5 = 10.”",
          [{"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "equalgroups", "groups": 5, "each": 2, "total": 10}]),
    ],
    "exit": [
        S(["Lay 2 ninths strips, 4 times.", "Count: 8 ninths."], ["Draw a bar in 9 parts. Shade 2 parts, 4 times."],
          "“4 lots of 2 ninths is 8 ninths.”", [FBAR(9, 8, 1)]),
        S(["Lay 4 fifths strips, 3 times: 12 fifths.", "Fill wholes with 5 fifths: 2 wholes.", "2 fifths left: 2 and 2 fifths."],
          ["Draw 3 bars in 5 parts.", "Shade 12 parts: 2 full bars and 2 parts."], "“5 fifths is 1 whole.”", [MIX(12, 5), FBAR(5, 12, 3)]),
    ],
}
for _sec, _l in SUP.items():
    for _d, _s in zip(NOTES[_sec], _l): _d["support"] = _s
attach(L, NOTES)

L["warm4_guides"] = [
    gd(intro="In this box we multiply 8 × 7.", steps=["Find column 8 on the chart.", "Go down to row 7.", "Write 56."],
       point="8 × 7 is 8 groups of 7. 5 sevens are 35 and 3 more sevens are 21: 35 + 21 = 56.", ell="Frame: “8 times 7 is 56.”",
       tier2="Use 4 × 7 = 28, then double it: 56.", watch="Writing 54 or 48. Response: “Count 8 groups of 7.”",
       tools=[{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}],
       support=S(["Make 8 rows of 7 counters.", "Count 4 rows: 28. 4 more rows: 28. Total 56."], ["Draw an 8 by 7 array.", "Split it after 4 rows: 28 + 28."],
                 "“8 sevens is double 4 sevens.”", [{"k": "array", "rows": 8, "cols": 7, "split": 4, "showTotal": True}])),
    gd(intro="In this box we round 4,628 to the nearest hundred.", steps=["Find the hundreds before and after: 4,600 and 4,700.", "The middle is 4,650. 4,628 is below it.", "Write 4,600."],
       point="4,628 is between 4,600 and 4,700. It is closer to 4,600, so it rounds down to 4,600.", ell="Frame: “4,628 is closer to 4,600.”",
       tier2="Mark 4,628 on the number line and look at the 2 ends.", watch="Writing 4,700 or 4,630. Response: “Nearest hundred: which hundred is closer?”",
       tools=[{"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": "ends", "marks": [4628, 4650]}],
       support=S(["Build 4,628 with place value counters.", "Look at the tens: 2 tens. Less than 5 tens, so it is closer to 4,600."],
                 ["Number line 4,600 to 4,700. Mark the middle, 4,650.", "Mark 4,628: it is on the 4,600 side."],
                 "“Closer to 4,600, so 4,628 rounds to 4,600.”", [{"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": "ends", "marks": [4628, 4650]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,628"}])),
    gd(intro="In this box we find the time from 9:40 to 10:15.", steps=["9:40 to 10:00 is 20 minutes.", "10:00 to 10:15 is 15 minutes.", "20 + 15 = 35 minutes."],
       point="Jump to the next o'clock first, then on to the end time. Add the jumps.", ell="Frame: “From 9:40 to 10:15 is 35 minutes.”",
       tier2="Count on in 5s on the clock from 9:40.", watch="Writing 75 (10:15 − 9:40 as numbers). Response: “An hour has 60 minutes, not 100.”",
       tools=[{"k": "clock", "time": "9:40", "to": "10:15"}],
       support=S(["Set a clock to 9:40.", "Turn the minute hand to 10:00: 20 minutes.", "Turn on to 10:15: 15 more."], ["Draw a time line 9:40, 10:00, 10:15.", "Jumps: 20 and 15."],
                 "“Jump to the o'clock, then jump on.”", [{"k": "clock", "time": "9:40", "to": "10:15"}])),
    gd(intro="In this box we check if 29 is a prime number.", steps=["Try 2, 3, 4, 5: none divide 29.", "Only 1 × 29 = 29.", "Circle yes."],
       point="A prime number has exactly 2 factors: 1 and itself. 29 has only 1 and 29.", ell="Frame: “29 is prime. Its only factors are 1 and 29.”",
       tier2="Try to make 29 counters into equal rows.", watch="Circling no because 29 is odd like 9 or 21. Response: “Find a factor pair other than 1 × 29.”",
       tools=[{"k": "counters", "n": 29, "rows": 5}],
       support=S(["Take 29 counters.", "Try rows of 2, 3, 4, 5: always some left over.", "Only 1 row of 29 works."], ["Draw arrays: 2 rows, 3 rows... none are equal."],
                 "“Only 1 and 29 multiply to make 29.”", [{"k": "counters", "n": 29}, {"k": "array", "rows": 1, "cols": 29}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

L["student_intro"] = "In this lesson we will multiply a fraction by a whole number. We write big answers as mixed numbers."


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": "ends", "marks": [4628, 4650]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,628"}],
        [{"k": "clock", "time": "9:40", "to": "10:15"}, {"k": "timeline", "start": "9:40", "end": "10:15", "ticks": 5}],
        [{"k": "counters", "n": 29, "rows": 5}, {"k": "array", "rows": 1, "cols": 29}, {"k": "grid", "cols": 29, "rows": 1}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "jumps": [[0, "1/5", "1/5"], ["1/5", "2/5", "1/5"], ["2/5", "3/5", "1/5"]]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": "1/5", "total": "?", "answer": "3/5"}],
        [{"k": "equalgroups", "groups": 3, "each": 2, "total": 6}, {"k": "numberline", "from": 2, "to": 4, "open": True, "jumps": [[2, 4, "+2"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [2, 2], "answer": 4}],
        [{"k": "mixedfrac", "num": 8, "den": 7}, {"k": "numberline", "from": 0, "to": 2, "den": 7, "labels": "ends", "marks": [{"at": "8/7"}]}, {"k": "fractionbar", "den": 7, "shaded": 8, "bars": 2}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 9, "shaded": 6, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "ends", "marks": [{"at": "6/9"}]}, {"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 6}}],
        [{"k": "numberline", "from": 0, "to": 2, "den": 7}, {"k": "fractionbar", "den": 7, "shaded": 8, "bars": 2}, {"k": "fractionstrips", "dens": [1, 7]}],
        [{"k": "mixedfrac", "num": 30, "den": 6}, {"k": "numberline", "from": 0, "to": 5, "den": 6, "labels": "ends", "marks": [{"at": "30/6"}]}, {"k": "fractionbar", "den": 6, "shaded": 30, "bars": 5}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 8, "shaded": 6, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "6/8"}]}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 6}}],
        [{"k": "mixedfrac", "num": 7, "den": 2}, {"k": "numberline", "from": 0, "to": 4, "den": 2, "labels": "ends", "marks": [{"at": "7/2"}]}, {"k": "fractionbar", "den": 2, "shaded": 7, "bars": 4}],
        [{"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "labels": "ends", "marks": [{"at": "6/5"}]}, {"k": "fractionstrips", "dens": [1, 5, 11], "shade": {"5": 5}}],
        [{"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 4, "labels": "ends", "jumps": [[0, "3/4", "3/4"], ["3/4", "1 2/4", "3/4"], ["1 2/4", "2 1/4", "3/4"]]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": "3/4", "total": "?", "answer": "2 1/4"}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 7, "shaded": 6, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "labels": "ends", "marks": [{"at": "6/7"}]}, {"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 6}}],
        [{"k": "fractionbar", "den": 11, "shaded": 8, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 11, "labels": "ends", "marks": [{"at": "8/11"}]}, {"k": "fractionstrips", "dens": [1, 11], "shade": {"11": 8}}],
        [{"k": "fractionbar", "den": 10, "shaded": 9, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "9/10"}]}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 9}}],
        [{"k": "mixedfrac", "num": 15, "den": 8}, {"k": "numberline", "from": 0, "to": 2, "den": 8, "labels": "ends", "marks": [{"at": "15/8"}]}, {"k": "fractionbar", "den": 8, "shaded": 15, "bars": 2}],
        [{"k": "numberline", "from": 0, "to": 2, "den": 5}, {"k": "fractionbar", "den": 5, "shaded": 9, "bars": 2}, {"k": "fractionstrips", "dens": [1, 5]}],
        [{"k": "mixedfrac", "num": 15, "den": 4}, {"k": "numberline", "from": 0, "to": 4, "den": 4, "labels": "ends", "marks": [{"at": "15/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 15, "bars": 4}],
        [{"k": "fractionbar", "den": 7, "shaded": 9, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 7, "labels": "ends", "jumps": [[0, "3/7", "3/7"], ["3/7", "6/7", "3/7"], ["6/7", "1 2/7", "3/7"]]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": "3/7", "total": "?", "answer": "1 2/7"}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 4, "total": 12}, {"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "multchart", "col": 3, "hit": [4, 3]}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 9, "shaded": 8, "bars": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "ends", "marks": [{"at": "8/9"}]}, {"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 8}}],
        [{"k": "mixedfrac", "num": 12, "den": 5}, {"k": "numberline", "from": 0, "to": 3, "den": 5, "labels": "ends", "marks": [{"at": "12/5"}]}, {"k": "fractionbar", "den": 5, "shaded": 12, "bars": 3}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "split": 4, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "split": 4, "showTotal": True}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,628"}, {"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": "ends", "marks": [4628, 4650]}),
        ({"k": "clock", "time": "9:40", "to": "10:15"}, [{"k": "timeline", "start": "9:40", "end": "10:15", "ticks": 5}, {"k": "clock", "time": "9:40", "to": "10:15"}]),
        ({"k": "array", "rows": 1, "cols": 29}, {"k": "array", "rows": 1, "cols": 29}),
    ],
    "prereq": [
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 3}}, {"k": "fractionbar", "den": 5, "shaded": 3}], {"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1}),
        ([{"k": "sharemat", "total": 6, "groups": 3, "mode": "share", "answer": 2}, {"k": "equalgroups", "groups": 3, "each": 2, "total": 6}], {"k": "array", "rows": 3, "cols": 2, "showTotal": True}),
        ([{"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 7}}, {"k": "fractionbar", "den": 7, "shaded": 8, "bars": 2}], {"k": "fractionbar", "den": 7, "shaded": 8, "bars": 2}),
    ],
    "ido": [
        ([{"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 6}}, {"k": "fractionbar", "den": 9, "shaded": 6, "bars": 1}], {"k": "fractionbar", "den": 9, "shaded": 6, "bars": 1}),
        ({"k": "numberline", "from": 0, "to": 2, "den": 7}, {"k": "fractionbar", "den": 7, "shaded": 8, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 6}}, {"k": "fractionbar", "den": 6, "shaded": 30, "bars": 5}], {"k": "fractionbar", "den": 6, "shaded": 30, "bars": 5}),
    ],
    "wedo": [
        ([{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 6}}, {"k": "fractionbar", "den": 8, "shaded": 6, "bars": 1}], {"k": "fractionbar", "den": 8, "shaded": 6, "bars": 1}),
        ([{"k": "fractionstrips", "dens": [1, 2], "shade": {"2": 2}}, {"k": "fractionbar", "den": 2, "shaded": 7, "bars": 4}], {"k": "mixedfrac", "num": 7, "den": 2}),
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}], {"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, {"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3}], {"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3}),
    ],
    "youdo": [
        ([{"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 6}}, {"k": "fractionbar", "den": 7, "shaded": 6, "bars": 1}], {"k": "fractionbar", "den": 7, "shaded": 6, "bars": 1}),
        ([{"k": "fractionstrips", "dens": [1, 11], "shade": {"11": 8}}, {"k": "fractionbar", "den": 11, "shaded": 8, "bars": 1}], {"k": "fractionbar", "den": 11, "shaded": 8, "bars": 1}),
        ([{"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 9}}, {"k": "fractionbar", "den": 10, "shaded": 9, "bars": 1}], {"k": "fractionbar", "den": 10, "shaded": 9, "bars": 1}),
        ([{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 8}}, {"k": "fractionbar", "den": 8, "shaded": 15, "bars": 2}], {"k": "fractionbar", "den": 8, "shaded": 15, "bars": 2}),
        ({"k": "numberline", "from": 0, "to": 2, "den": 5}, {"k": "fractionbar", "den": 5, "shaded": 9, "bars": 2}),
        ({"k": "mixedfrac", "num": 15, "den": 4}, {"k": "fractionbar", "den": 4, "shaded": 15, "bars": 4}),
        ([{"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 7}}, {"k": "fractionbar", "den": 7, "shaded": 9, "bars": 2}], {"k": "fractionbar", "den": 7, "shaded": 9, "bars": 2}),
        ({"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": 12}),
    ],
    "exit": [
        ([{"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 8}}, {"k": "fractionbar", "den": 9, "shaded": 8, "bars": 1}], {"k": "fractionbar", "den": 9, "shaded": 8, "bars": 1}),
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 12, "bars": 3}], {"k": "fractionbar", "den": 5, "shaded": 12, "bars": 3}),
    ],
})
# ---- end best tools ----
