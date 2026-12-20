"""G3 · Halves and quarters as decimals. Support block lesson (G3 W20).
Sources: WRM Y4 Summer Block 1 (Decimals B) Step 8 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: hundred squares shaded down full columns, a 0 to 1
decimal number line in tenths with arrows at 0.25, 0.5 and 0.75, a bar of 4 quarters. Fractions are always stacked
(never a slash). Test formats added: lettered multiple choice, circle all that apply, true or false, explain, a
decimal to fraction conversion (0.39) and a 2-step money problem in QR decimals. Year build yb44 (24 Nov)."""
from lessons import lines, yes_no
from defs._yb37 import fr, frs, big, calc, Wm, vis, W, sf, choices, tf_rows, mc, big_boxes, finish, BOX, frac_bar
from defs._yb37_dec import hsq, dline
from defs._yb18 import N, attach, finish_warm, guide, gd

DG = lambda n, n2=0: dict({"k": "decimalgrid", "shaded": n}, **({"shaded2": n2} if n2 else {}))
FB = lambda d, n: {"k": "fractionbar", "den": d, "shaded": n}
NL = {"k": "numberline", "from": 0, "to": 1, "step": 0.25, "labels": "all"}
BF = lambda d: sf(BOX, d)            # an empty numerator box over d

WARM4 = [
    calc("7 × 6 =", "42", "Multiply", "fluency"),
    Wm(f'Write 36 hundredths as a fraction.{big("{F}")}', "36/100", "Write 36 hundredths as a fraction.",
       "Fractions", "last week"),
    calc("503 − 247 =", "256", "Subtract", "last term"),
    calc("48 ÷ 6 =", "8", "Divide", "last month"),
]

L = dict(
    id="G3_Halves_and_quarters_as_decimals", warm_h=30, check_h=46,
    tools=["decimalgrid", "fractionbar", "numberline", "coins"],
    grade="Grade 3",
    title="Halves and quarters as decimals",
    ican="I can write 1 half, 1 quarter and 3 quarters as decimals.",
    ccss="3.NF.A.1, 4.NF.C.6",
    wrm="WRM Year 4 · Summer Block 1 · Step 8",
    prereq=[
        dict(q=f'Write 1 quarter as a fraction.{big("{F}")}', a="1/4", slide="Write 1 quarter as a fraction."),
        dict(q=f'Write 50 hundredths as a decimal.{big("{B}")}', a="0.5 (or 0.50)", slide="Write 50 hundredths as a decimal."),
        dict(q=f'Complete.{big(sf(1, 2) + " = " + BF(10))}', a="5", slide="1 half = ___ tenths"),
    ],
    intro=dict(
        vocab=[("half", "1 of 2 equal parts"), ("quarter", "1 of 4 equal parts"), ("equivalent", "the same amount, written another way")],
        svg=__import__("svg").side_by_side(hsq(50, cell=13), hsq(25, cell=13), hsq(75, cell=13), gap=30),
        rule="1/2 = 50/100 = 0.5. 1/4 = 25/100 = 0.25. 3/4 = 75/100 = 0.75.",
        stem="___ is the same as ___ hundredths. As a decimal it is ___.",
    ),
    ido=[
        dict(wide=True, prompt="1 half and 1 quarter are shaded. Complete.", svg=__import__("svg").side_by_side(hsq(50, cell=15), hsq(25, cell=15), gap=60),
             work=fr(sf(1, 2) + " = " + BF(100) + " = {B}") + fr(sf(1, 4) + " = " + BF(100) + " = {B}"), a="1/2 = 50/100 = 0.5. 1/4 = 25/100 = 0.25."),
        dict(wide=True, prompt="3 quarters = 1 half + 1 quarter. Complete.", svg=hsq(50, cell=17, n2=25),
             work=fr(sf(50, 100) + " + " + sf(25, 100) + " = " + BF(100)) + fr(sf(3, 4) + " = {B}"), a="75/100. 3/4 = 0.75."),
    ],
    wedo=[
        dict(wide=True, prompt="Write the decimal for each arrow.", svg=dline(w=640, labels="ends", arrows={0.25: "A", 0.5: "B", 0.75: "C"}, top=90),
             work=fr("A = {B}&nbsp;&nbsp; B = {B}&nbsp;&nbsp; C = {B}"), a="A = 0.25. B = 0.5. C = 0.75."),
        dict(prompt="Jaber says 1/4 = 0.4. Is Jaber right? Explain.", svg=hsq(25, cell=13), work=yes_no() + lines(1),
             a="No. 1/4 is 25 hundredths: 0.25."),
        dict(prompt="Write as a fraction.", work=frs("0.39 = {F}", "0.07 = {F}"), a="39/100. 7/100."),
        dict(prompt="Which decimal is equal to 3/4? Circle one.", work=mc(["0.34", "0.75", "0.3", "0.43"]), a="b) 0.75"),
    ],
    youdo=[
        dict(stars=1, prompt="Shade 1/4 of the hundred square. Write it as a decimal.", svg=W(hsq(0, cell=16)), work=big("{B}"),
             a="25 squares shaded. 0.25."),
        dict(stars=1, prompt="Write as a decimal.", work=frs(sf(1, 2) + " = {B}", sf(3, 4) + " = {B}"), a="0.5. 0.75."),
        dict(stars=1, prompt="Write as a decimal or a fraction.", work=frs(sf(52, 100) + " = {B}", "0.39 = {F}"), a="0.52. 39/100."),
        dict(stars=2, prompt="Complete.", work=frs(sf(25, 100) + " = " + BF(4), sf(75, 100) + " = " + BF(4)), a="1/4. 3/4."),
        dict(stars=2, prompt="Circle all that are equal to 1/2.", work=choices(["0.5", "0.2", sf(50, 100), sf(5, 10), "0.12"]),
             a="0.5, 50/100 and 5/10"),
        dict(stars=2, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows(sf(1, 4) + " = 0.4", sf(3, 4) + " = 0.75", "0.5 = " + sf(1, 2)), a="False (1/4 = 0.25). True. True."),
        dict(stars=3, prompt="Amna says: “I know 1/2 and 1/4 as decimals, so I know 3/4.” Explain how.",
             work=fr(sf(50, 100) + " + " + BF(100) + " = " + BF(100)) + lines(1), a="3/4 = 1/2 + 1/4 = 50/100 + 25/100 = 75/100 = 0.75."),
        dict(stars=3, work=True, multistep=True,
             prompt="Omar has QR 1. He spends 1/4 of it on a pencil. How much does he spend? How much is left?",
             a="1/4 of QR 1 is QR 0.25. QR 1 − QR 0.25 = QR 0.75 left."),
    ],
    exit=[
        dict(wide=True, prompt="Write as decimals.", work=fr(sf(1, 2) + " = {B}&nbsp;&nbsp; " + sf(1, 4) + " = {B}&nbsp;&nbsp; " + sf(3, 4) + " = {B}"),
             a="0.5. 0.25. 0.75."),
        dict(wide=True, prompt="Write 0.25 as a fraction.", work=fr("0.25 = {F}"), a="1/4 (or 25/100)"),
    ],
)
L["student_intro"] = "In this lesson we will write 1 half, 1 quarter and 3 quarters as decimals."

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 1 · Step 8 · Halves and quarters as decimals"
L["guide_url"] = "https://drive.google.com/file/d/1KyYyfOiopMdujiTSN_6-zglGlXxG2NPb/view"
L["guide"] = guide(
    one="On a hundred square 1 half is 50 hundredths, 1 quarter is 25 hundredths and 3 quarters is 75 hundredths, so “1/2 = 0.5, 1/4 = 0.25, 3/4 = 0.75”.",
    dnm="1/4 is 0.25, not 0.4. 3/4 is 0.75, not 0.34. 0.5 = 0.50 = 1/2: the zero at the end does not change the value.",
    model="The hundred square: shade the fraction, count the hundredths, write the decimal. A 0 to 1 number line to place 0.25, 0.5 and 0.75.",
    avoid="Memorizing the 3 facts with no model. Reading the digits of a fraction as a decimal (1/4 as 0.4).",
    strands=["multiply (fluency)", "fractions (last week)", "subtract (last term)", "divide (last month)"],
    checks=["1 quarter = 1/4.", "50 hundredths = 0.5.", "1/2 = 5/10."],
    gate="if tenths and hundredths as decimals are shaky, recap with the instructional assistant pre-teach and a shaded hundred square first.",
    vocab=[("half", "1 of 2 equal parts"), ("quarter", "1 of 4 equal parts"), ("equivalent", "the same amount, written another way")],
    words=["“How many hundredths are shaded?”", "“So what is 1/2 as a decimal?”", "“1/2 is 5 tenths. How do we write that?”",
           "“How can 1/2 and 1/4 help you find 3/4?”"],
    routine="Shade it, count the hundredths, write it as a decimal, say the sentence.",
    route=["Shade 1/2 of a hundred square: 50/100 = 5/10 = 0.5.", "Shade 1/4: 25/100 = 0.25.", "Shade 3/4: 75/100 = 0.75; 3/4 = 1/2 + 1/4.",
           "Place 0.25, 0.5 and 0.75 on a 0 to 1 number line.", "Go back: 0.39 = 39/100."],
    ido_watch=["<b>1/4 = 0.4:</b> “Shade 1/4. Count: 25 hundredths. 0.25.”", "<b>Reads 0.5 as “five”:</b> “0.5 is 5 tenths: less than 1 whole.”"],
    talk="Partner A shades the fraction. Partner B counts the hundredths and says the decimal with the stem. Swap.",
    wedo_watch=["<b>3/4 = 0.34:</b> “3 quarters is 75 hundredths. Show it.”", "<b>0.07 = 7/10:</b> “7 hundredths: the bottom is 100.”"],
    stuck="Do 1/2 first, then 1/4, then 3/4. Forced choice: “Is 1/4 0.25 or 0.4?”",
    indep="Check every student's first ★ problem within 2 minutes. Hundred squares and fraction bars on the tables. Read each question aloud. The ★★★ money problem has grid paper.",
    skip="Protect: 1/2 = 0.5, 1/4 = 0.25, 3/4 = 0.75 with the hundred square. Leave the ★★★ problems until the 3 facts are secure.",
    exits=["0.5, 0.25, 0.75: knows the 3 key facts.", "0.25 = 1/4: converts a decimal to a fraction with meaning."],
    show="Show 2 hundred squares, one with 25 squares shaded in columns, one with 25 squares shaded in a block. “Do both show 1 quarter? How do you know?” (Yes: 25 of 100 each.)",
    stems="“___ is the same as ___ hundredths. As a decimal it is ___.” “3/4 = 1/2 + 1/4 = 50/100 + 25/100 = 75/100 = 0.75.”",
    support="Hundred squares, colored pencils, fraction bars, a 0 to 1 number line, plain QR coins (0.25).",
)
finish_warm(L, WARM4, "Multiplication chart for box 1; a hundred square for box 2 (shade 36); base 10 blocks for box 3; counters for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: half, quarter and equivalent.",
                      point="A hundred square is 1 whole. Half of it is 50 squares, so 1/2 = 50/100 = 0.5. A quarter is 25 squares: 0.25. 3 quarters are 75 squares: 0.75.",
                      ell="Fold a paper square in 2: “half”. Fold again: “quarter”. Students echo. Frame: “1/2 is equivalent to 0.5.”",
                      student="“1/2 is the same as 50 hundredths. As a decimal it is 0.5.” Choral, partner, alone.",
                      tier2="Shade each fraction on a hundred square before writing any decimal.",
                      watch="Saying 1/4 is 0.4. Response: “Count the squares in 1 quarter: 25.”")

attach(L, {
    "prereq": [
        N("In this problem we write 1 quarter as a fraction.", "1 quarter is 1 of 4 equal parts: 1 over 4.", ["Quarter: 4 equal parts, bottom 4.", "1 part: top 1."],
          "Frame: “1 out of 4 equal parts is 1 quarter.”", "Show a bar of 4 parts with 1 shaded.", "Writing 4 over 1. Response: “The bottom is all the parts.”",
          tools=[FB(4, 1)]),
        N("In this problem we write hundredths as a decimal.", "50 hundredths fill 5 columns: 5 tenths, 0.5.", ["50 hundredths is 5 columns.", "5 columns is 5 tenths.", "Write 0.5."],
          "Frame: “50 hundredths is 0.5.”", "Shade 50 squares on a hundred square.", "Writing 0.05. Response: “50 squares is 5 whole columns. 5 tenths.”",
          tools=[DG(50)]),
        N("In this problem we write a half in tenths.", "Half of 10 equal parts is 5 parts: 1/2 = 5/10.", ["Split a bar into 10.", "Shade half: 5 parts.", "Write 5."],
          "Frame: “1 half is 5 tenths.”", "Fold a 10-part strip in half.", "Writing 2. Response: “How many tenths make half of the bar?”",
          stuck="Gate: if tenths and hundredths as decimals are shaky, run the instructional assistant pre-teach first.", tools=[FB(10, 5)]),
    ],
    "ido": [
        N("In this problem we write 1 half and 1 quarter as decimals.", "Half the square is 50 of 100 squares (5 columns): 50/100 = 0.5. A quarter is 25 squares: 25/100 = 0.25.",
          ["Left: count the shaded columns: 5. 50 squares: 50/100.", "5 columns are 5 tenths: 0.5.", "Right: 2 columns and 5 squares: 25/100.", "Write 0.25."],
          "Frame: “1/2 is the same as 50 hundredths. As a decimal it is 0.5.”", "Fold a paper hundred square in half, then in half again, and count.",
          "Writing 0.4 for 1/4. Response: “The 4 means 4 equal parts. Count the squares in 1 part: 25.”",
          say="“How many hundredths are shaded? So what is 1/2 as a decimal?”", student="“1/2 = 50/100 = 0.5. 1/4 = 25/100 = 0.25.”", tools=[DG(50), DG(25)]),
        N("In this problem we find 3 quarters from known facts.", "3/4 = 1/2 + 1/4, so 50/100 + 25/100 = 75/100 = 0.75: 75 squares are shaded.",
          ["Blue is 1 half: 50/100.", "Yellow is 1 quarter: 25/100.", "Add: 50 hundredths + 25 hundredths = 75 hundredths.", "3/4 = 75/100 = 0.75."],
          "Frame: “3 quarters is 1 half and 1 quarter.”", "Count 75 squares: 7 columns and 5 more.", "Writing 0.34. Response: “3 quarters is 75 hundredths. Count them.”",
          student="“3/4 = 50/100 + 25/100 = 0.75.”", tools=[DG(50, 25)]),
    ],
    "wedo": [
        N("In this problem we read arrows on a 0 to 1 number line.", "Half way is 0.5. Half way to 0.5 is 0.25; half way from 0.5 to 1 is 0.75.",
          ["Find half way: 0.5.", "Half of the first half: 0.25.", "Half of the second half: 0.75."], "Frame: “Arrow A is at ___.”",
          "Fold a paper strip into quarters and lay it on the line.", "Writing 0.2 and 0.7. Response: “A is half way between 0.2 and 0.3: 0.25.”", tools=[NL]),
        N("In this problem we check what Jaber says.", "1/4 is 25 of 100 squares, so 0.25. 0.4 is 40 squares: too many.",
          ["Count the shaded squares: 25.", "25 hundredths is 0.25.", "Jaber is not right."], "Frame: “Jaber is not right because 1/4 is ___.”",
          "Shade 0.4 on a second grid and compare.", "Agreeing with Jaber. Response: “0.4 is 4 columns. Is that 1 quarter of the square?”", tools=[DG(25)]),
        N("In this problem we write decimals as fractions.", "0.39 is 39 hundredths: 39/100. 0.07 is 7 hundredths: 7/100.",
          ["Read the decimal: 39 hundredths.", "Top: 39. Bottom: 100.", "0.07: 7 hundredths: 7 over 100."], "Frame: “0.39 is 39 hundredths.”",
          "Shade it on a hundred square first.", "Writing 7/10 for 0.07. Response: “The 7 is in the hundredths place.”", tools=[DG(39)]),
        N("In this problem we choose the decimal for 3 quarters.", "3/4 = 75/100 = 0.75. 0.34 just copies the digits.",
          ["Think: 3/4 = 75 hundredths.", "Find 0.75.", "Circle b."], "Read each choice aloud.", "Shade 3/4 on a hundred square.",
          "Circling 0.34. Response: “Does 0.34 fill 3 quarters of the square?”", tools=[DG(75)]),
    ],
    "youdo": [
        N("In this problem we shade 1 quarter and write the decimal.", "★ A quarter of 100 squares is 25: 0.25.",
          ["Shade 2 full columns.", "Shade 5 more squares.", "Count: 25.", "Write 0.25."], "Frame: “1/4 is 25 hundredths.”",
          "Fold the square in half and half again first.", "Shading 4 squares. Response: “1 quarter of 100 squares, not 4 squares.”",
          tell="“A quarter of 100 is 25.”", tools=[DG(25)]),
        N("In this problem we write fractions as decimals.", "★ 1/2 = 50/100 = 0.5; 3/4 = 75/100 = 0.75.",
          ["Think hundredths: 50, 75.", "Write 0.5.", "Write 0.75."], "Read each line aloud.", "Shade each on a hundred square.",
          "Writing 0.12 for 1/2. Response: “1/2 is 50 hundredths.”", tell="“Think: how many hundredths?”", tools=[DG(50), DG(75)]),
        N("In this problem we change between decimals and fractions.", "★ 52/100 = 0.52; 0.39 = 39/100.",
          ["52 hundredths: 0.52.", "0.39 is 39 hundredths.", "Write 39 over 100."], "Frame: “___ hundredths is 0.___.”",
          "Use a hundred square.", "Writing 0.052. Response: “Hundredths: 2 places after the point.”", tell="“Hundredths have 2 digits after the point.”",
          tools=[DG(52)]),
        N("In this problem we write hundredths as quarters.", "★★ 25/100 is 1 quarter; 75/100 is 3 quarters.",
          ["25 squares is 1 quarter of the square.", "75 squares is 3 quarters.", "Write 1 and 3."], "Frame: “25 hundredths is 1 quarter.”",
          "Shade on a hundred square folded in quarters.", "Writing 25. Response: “How many quarters is 25 squares?”", tell="“1 quarter is 25 squares.”",
          tools=[DG(75)]),
        N("In this problem we circle all that equal 1 half.", "★★ 0.5, 50/100 and 5/10 are all 1 half. 0.2 and 0.12 copy digits.",
          ["Read each card.", "Is it 50 hundredths?", "Circle every one that is."], "Read each card aloud.", "Shade each on a hundred square.",
          "Circling 0.2 or 0.12. Response: “Is that half the square?”", tell="“More than one card is right.”", tools=[DG(50)]),
        N("In this problem we check 3 equations.", "★★ 1/4 = 0.4 is false (it is 0.25); 3/4 = 0.75 and 0.5 = 1/2 are true.",
          ["Read one line.", "Think hundredths.", "Circle True or False.", "Next line."], "Teach True = right, False = not right.",
          "Hundred square for each line.", "Calling 1/4 = 0.4 true. Response: “Count 1 quarter: 25 squares.”", tell="“Think: how many hundredths?”", tools=[DG(25)]),
        N("In this problem we explain Amna's idea.", "★★★ 3 quarters is 1 half and 1 quarter, so 50/100 + 25/100 = 75/100 = 0.75.",
          ["Write 3/4 = 1/2 + 1/4.", "Write the hundredths: 50/100 + 25/100.", "Add: 75/100 = 0.75."], "Frame: “3/4 = 1/2 + 1/4 = ___/100 + ___/100 = ___.”",
          "Shade 1/2 blue and 1/4 yellow on a hundred square.", "Writing 50/100 + 4/100. Response: “How many hundredths is 1/4?”",
          tell="“Use what you know: 1/2 and 1/4.”", reveals="Uses known facts. Skip if overloaded.", tools=[DG(50, 25)]),
        N("In this problem we solve a 2-step money problem.", "★★★ QR 1 is 100 dirhams. 1/4 of QR 1 is QR 0.25. QR 1 − QR 0.25 = QR 0.75.",
          ["Draw QR 1 as a bar of 4 quarters on the grid.", "1 quarter: QR 0.25 spent.", "3 quarters left: QR 0.75."],
          "Pre-teach “spends” and “left”. Frame: “He spends QR ___. QR ___ is left.”", "Use 4 coins of 0.25 to make QR 1.",
          "Writing QR 0.4. Response: “QR 1 is 100 dirhams. 1 quarter of 100?”", tell="“Step 1: find 1/4 of QR 1. Step 2: what is left?”",
          reveals="Plans 2 steps with money. Skip if overloaded.", tools=[{"k": "coins", "coins": [25, 25, 25, 25]}]),
    ],
    "exit": [
        N("In this problem we write the 3 facts.", "0.5, 0.25, 0.75.", ["Think hundredths."], "Read the question aloud.", "Read aloud.",
          "Writing 0.4 for 1/4. Note it; reteach with the hundred square.", reveals="Knows the 3 key facts."),
        N("In this problem we write a decimal as a fraction.", "0.25 = 25/100 = 1/4.", ["25 hundredths."], "Read the question aloud.", "Read aloud.",
          "Writing 2/5. Note it for tomorrow.", reveals="Converts a decimal to a fraction."),
    ],
})
big_boxes(L)
finish(L)
L["wedo"].pop(2)   # decimal to fraction (0.39) is You Do 3 and the exit; keeps the sheet at 5 pages

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wsub, wdiv, DG, FB, NL, MON, PVD  # noqa: E402

NLQ = lambda *m: NL(0, 1, 0.25, labels="all", decimals=2, marks=list(m))
HALF = S(["Fold a hundred square in half: 50 squares on each side.", "1 half = 50 hundredths = 0.5."], ["Shade 5 columns of a hundred square.", "Write 50/100 = 0.5."], "“1 half is 50 hundredths: 0.5.”", [DG(50)])
QUAR = S(["Fold a hundred square in half, then in half again: 4 equal parts of 25.", "1 quarter = 25 hundredths = 0.25."], ["Shade 2 and a half columns: 25 squares.", "Write 25/100 = 0.25."], "“1 quarter is 25 hundredths: 0.25.”", [DG(25)])
THREE = S(["Fold a hundred square into 4 equal parts of 25. Shade 3 parts.", "25 + 25 + 25 = 75 hundredths = 0.75."], ["Shade 1 half (50) and 1 quarter (25) in 2 colors.", "50 + 25 = 75: 0.75."], "“3 quarters is 75 hundredths: 0.75.”", [DG(50, 25)])

done(L, warm=[
    wmul(7, 6),
    W("In this box we write 36 hundredths as a fraction.", ["Hundredths: the denominator is 100.", "36 parts: the numerator is 36.", "36/100."],
      "Hundredths means 100 equal parts in the whole.", "Frame: “36 hundredths is 36 out of 100.”", "Shade 36 squares on a hundred square.",
      "Writing 36/10. Response: “How many parts in the whole square? 100.”", [DG(36)],
      S(["Shade 36 squares on a hundred square.", "36 out of 100 squares."], ["Draw the fraction: 36 on top, 100 under.", "Say: 36 hundredths."], "“36 out of 100 equal parts.”", [DG(36)])),
    wsub(503, 247),
    wdiv(48, 6),
], sup={
    "prereq": [
        S(["Fold a strip into 4 equal parts. Shade 1.", "1 of 4 equal parts: 1 quarter."], ["Draw a bar in 4 parts. Shade 1.", "Write 1/4."], "“1 quarter is 1 of 4 equal parts.”", [FB(4, 1)]),
        S(["Shade 50 squares of a hundred square: 5 columns.", "5 columns are 5 tenths: 0.5."], ["Write 0, 5, 0 in an O t h chart.", "0.50 = 0.5."], "“50 hundredths is 0.5.”", [DG(50), PVD("0.50")]),
        S(["Fold a tenths strip in half.", "Count the tenths in 1 half: 5."], ["Draw a bar in 10 parts. Shade half.", "5 parts are shaded."], "“1 half is 5 tenths.”", [FB(10, 5)]),
    ],
    "ido": [
        S(["Fold one hundred square in half and another into quarters.", "1 half = 50 squares = 0.5. 1 quarter = 25 squares = 0.25."], ["Shade 50 on one grid and 25 on the other.", "Write the fraction, the hundredths, the decimal."],
          "“Half of 100 is 50. A quarter of 100 is 25.”", [DG(50), DG(25)]),
        THREE,
    ],
    "wedo": [
        S(["Make a floor line from 0 to 1. Fold it in half, then in half again.", "The folds are at 0.25, 0.5 and 0.75."], ["Draw the line in 4 equal parts.", "Write 1 quarter = 0.25, 1 half = 0.5, 3 quarters = 0.75."],
          "“Quarters of 1 are 0.25, 0.5, 0.75.”", [NLQ(0.25, 0.5, 0.75)]),
        S(["Shade 1 quarter of a hundred square: 25 squares.", "0.4 would be 40 squares: too many."], ["Shade 0.25 and 0.4 on 2 grids.", "They are not the same."], "“1 quarter is 25 hundredths, not 4 tenths.”", [DG(25), DG(40)]),
        THREE,
    ],
    "youdo": [
        QUAR,
        S(["Fold a hundred square in half: 50 squares = 0.5.", "Fold into quarters. Shade 3: 75 squares = 0.75."], ["Shade 1 half and 3 quarters on 2 grids.", "Write 0.5 and 0.75."], "“Half is 50. 3 quarters is 75.”", [DG(50), DG(75)]),
        S(["Shade 52 squares: write 0.52.", "0.39 is 39 squares: 39/100."], ["Write each in an O t h chart.", "The digits after the point are the hundredths."], "“0.52 is 52 hundredths.”", [DG(52), DG(39)]),
        S(["Shade 25 squares: 1 quarter.", "Shade 75 squares: 3 quarters."], ["Draw a 0 to 1 line in quarters.", "0.25 is the first mark. 0.75 is the third."], "“25 is 1 quarter of 100.”", [DG(25), DG(75), NLQ(0.25, 0.75)]),
        S(["Shade each card on a hundred square.", "0.5, 50/100 and 5/10 all cover 50 squares."], ["Draw each one.", "Circle the ones that cover half."], "“Half of 100 squares is 50 squares.”", [DG(50)]),
        S(["Shade each one on a hundred square.", "1 quarter is 25 squares, not 0.4."], ["Write each in hundredths.", "Compare the number of squares."], "“Change to hundredths. Then check.”", [DG(25), DG(50), DG(75)]),
        THREE,
        S(["Show QR 1 as 4 coins of 25 dh.", "Spend 1 coin: 25 dh. 3 coins are left: 75 dh."], ["Draw QR 1 as a hundred square. Shade 1 quarter: 25.", "The rest is 75 hundredths."],
          "“QR 1 is 100 dirhams. 1 quarter of 100 is 25.”", [MON([], [25, 25, 25, 25]), DG(25)]),
    ],
    "exit": [
        S(["Fold hundred squares into halves and quarters.", "1 half = 0.5. 1 quarter = 0.25. 3 quarters = 0.75."], ["Shade each on a grid.", "Count the squares: 50, 25, 75."], "“Count the hundredths.”", [DG(50), DG(25), DG(75)]),
        QUAR,
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [7]}, {"k": "multchart", "col": 6, "hit": [7, 6]}],
        [{"k": "decimalgrid", "shaded": 36}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.36, "show": "?", "answer": "0.36"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.36"}],
        [{"k": "base10", "a": 503, "b": 247, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 503, "b": 247, "mode": "steps"}, {"k": "pvchart", "digits": 503}],
        [{"k": "barmodel", "mode": "group", "total": 48, "groups": 6, "each": 8}, {"k": "array", "rows": 8, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 6, "hit": [8, 6]}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "1/4", "show": "?"}]}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 1}}],
        [{"k": "decimalgrid", "shaded": 50}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.50"}],
        [{"k": "fractionbar", "den": 10, "shaded": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "5/10", "show": "?"}]}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 5}}],
    ],
    "ido": [
        [{"k": "decimalgrid", "shaded": 50}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.50"}],
        [{"k": "decimalgrid", "shaded": 50, "shaded2": 25}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.50"}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.25, "labels": "all"}, {"k": "zoomline", "n": 0.25, "from": 0, "to": 1, "levels": 2}, {"k": "decimalgrid", "grid": 100, "shaded": 25}],
        [{"k": "decimalgrid", "shaded": 25}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.25, "show": "?", "answer": "0.25"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.25"}],
        [{"k": "decimalgrid", "shaded": 75}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.75, "show": "?", "answer": "0.75"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.75"}],
    ],
    "youdo": [
        [{"k": "decimalgrid", "shaded": 25}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.25, "show": "?", "answer": "0.25"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.25"}],
        [{"k": "decimalgrid", "shaded": 50}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.50"}],
        [{"k": "decimalgrid", "shaded": 52}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.52, "show": "?", "answer": "0.52"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.52"}],
        [{"k": "decimalgrid", "shaded": 75}, {"k": "numberline", "from": 0, "to": 1, "step": 0.25, "labels": "all", "decimals": 2, "marks": [0.25, 0.75]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.75"}],
        [{"k": "decimalgrid", "shaded": 50}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.50"}],
        [{"k": "decimalgrid", "shaded": 25}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.25, "show": "?", "answer": "0.25"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.25"}],
        [{"k": "decimalgrid", "shaded": 50, "shaded2": 25}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.50"}],
        [{"k": "coins", "coins": [25, 25, 25, 25]}, {"k": "decimalgrid", "shaded": 25}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.25, "show": "?", "answer": "0.25"}]}],
    ],
    "exit": [
        [{"k": "decimalgrid", "shaded": 50}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.50"}],
        [{"k": "decimalgrid", "shaded": 25}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.25, "show": "?", "answer": "0.25"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.25"}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 6, "showTotal": True}, {"k": "array", "rows": 7, "cols": 6, "showTotal": True}),
        ({"k": "decimalgrid", "shaded": 36}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.36, "show": "?", "answer": "0.36"}]}),
        ({"k": "base10", "a": 503, "b": 247, "op": "-", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 503}),
        ({"k": "equalgroups", "groups": 6, "each": 8, "total": 48}, {"k": "equalgroups", "groups": 6, "each": 8, "total": 48}),
    ],
    "prereq": [
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "decimalgrid", "shaded": 50}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.50"}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 5}, {"k": "fractionbar", "den": 10, "shaded": 5}),
    ],
    "ido": [
        ({"k": "decimalgrid", "shaded": 50}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}),
        ({"k": "decimalgrid", "shaded": 50, "shaded2": 25}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.25, "labels": "all"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.25, "labels": "all"}),
        ({"k": "decimalgrid", "shaded": 25}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.25, "show": "?", "answer": "0.25"}]}),
        ({"k": "decimalgrid", "shaded": 50, "shaded2": 25}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.75, "show": "?", "answer": "0.75"}]}),
    ],
    "youdo": [
        ({"k": "decimalgrid", "shaded": 25}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.25, "show": "?", "answer": "0.25"}]}),
        ({"k": "decimalgrid", "shaded": 50}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}),
        ({"k": "decimalgrid", "shaded": 52}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.52"}),
        ({"k": "decimalgrid", "shaded": 25}, {"k": "numberline", "from": 0, "to": 1, "step": 0.25, "labels": "all", "decimals": 2, "marks": [0.25, 0.75]}),
        ({"k": "decimalgrid", "shaded": 50}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}),
        ({"k": "decimalgrid", "shaded": 25}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.25, "show": "?", "answer": "0.25"}]}),
        ({"k": "decimalgrid", "shaded": 50, "shaded2": 25}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}),
        ({"k": "coins", "coins": [25, 25, 25, 25]}, {"k": "decimalgrid", "shaded": 25}),
    ],
    "exit": [
        ({"k": "decimalgrid", "shaded": 50}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}),
        ({"k": "decimalgrid", "shaded": 25}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.25, "show": "?", "answer": "0.25"}]}),
    ],
})
