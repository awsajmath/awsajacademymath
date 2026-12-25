"""G3 · Hundredths as fractions. Support block lesson (G3 W20).
Sources: WRM Y4 Spring Block 4 (Decimals A) Step 7 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: hundred squares shaded down full columns (so the
tenths show), a 100-bead Rekenrek, tenths bars. Fractions are always stacked (never a slash). No decimal notation
(Guide D: decimals are the next step). Year build yb44 (24 Nov)."""
import svg
from lessons import lines, yes_no
from defs._yb37 import fr, frs, big, calc, Wm, vis, W, sf, choices, tf_rows, big_boxes, finish, BOX
from defs._yb37_dec import hsq, tbar
from defs._yb18 import N, attach, finish_warm, guide, gd, nc

INK = "#222"
FB = lambda d, n: {"k": "fractionbar", "den": d, "shaded": n}
DG = lambda n, n2=0: dict({"k": "decimalgrid", "shaded": n}, **({"shaded2": n2} if n2 else {}))
RK = lambda n: {"k": "rekenrek", "beads": 100, "show": n}
BF = lambda d: sf(BOX, d)            # a stacked fraction with an empty numerator box over d


def rek(left, r=16, gap=3):
    """a 100-bead Rekenrek: 10 rows of 10. `left` beads are slid to the left (row by row); the rest sit on the right.
    Beads are red and white in fives, like the classroom frame."""
    d = 2 * r + gap
    W_ = 10 * d + 84
    b = (f'<rect x="4" y="4" width="10" height="{10 * d + 26}" fill="#8a5a2b" stroke="{INK}" stroke-width="1.5"/>'
         f'<rect x="{W_ - 14}" y="4" width="10" height="{10 * d + 26}" fill="#8a5a2b" stroke="{INK}" stroke-width="1.5"/>')
    for row in range(10):
        y = 17 + row * d + r
        b += f'<line x1="14" y1="{y}" x2="{W_ - 14}" y2="{y}" stroke="#555" stroke-width="2"/>'
        k = max(0, min(10, left - row * 10))
        for i in range(10):
            x = (16 + r + i * d) if i < k else (W_ - 16 - r - (9 - i) * d)
            fill = "#d62828" if i < 5 else "white"
            b += f'<circle data-cell="0" cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>'
    return nc(svg._svg(W_, 10 * d + 34, b))


def two(a, b, gap=40):
    return svg.side_by_side(a, b, gap=gap)


WARM4 = [
    calc("8 × 7 =", "56", "Multiply", "fluency"),
    # (was "what fraction is shaded?" with a tenths bar, the same as check B: page 1 had no room for both)
    Wm('Count on in tenths.' + fr("6 tenths, 7 tenths, {B} tenths"), "8", "Count on in tenths: 6 tenths, 7 tenths, ___ tenths",
       "Fractions", "last week"),
    calc("452 − 138 =", "314", "Subtract", "last term"),
    calc("36 ÷ 4 =", "9", "Divide", "last month"),
]

L = dict(
    id="G3_Hundredths_as_fractions", warm_h=30, check_h=46,
    tools=["decimalgrid", "fractionbar", "rekenrek", "numberline"],
    grade="Grade 3",
    title="Hundredths as fractions",
    ican="I can write hundredths as fractions: 7 out of 100 is 7 hundredths.",
    ccss="3.NF.A.1, 4.NF.C.5",
    wrm="WRM Year 4 · Spring Block 4 · Step 7",
    prereq=[
        dict(q=big("10 tenths = {B} whole"), a="1", slide="10 tenths = ___ whole"),
        dict(q=f'What fraction is shaded?{vis(tbar(4, w=300, h=44))}{big("{F}")}', a="4/10", slide="4 of 10 equal parts are shaded. What fraction is shaded?"),
        dict(q=f'Write 7 tenths as a fraction.{big("{F}")}', a="7/10", slide="Write 7 tenths as a fraction."),
    ],
    intro=dict(
        vocab=[("hundredth", "1 of 100 equal parts"), ("tenth", "1 of 10 equal parts"), ("equivalent", "the same amount, written another way")],
        svg=two(hsq(1, cell=18), hsq(10, cell=18), gap=60),
        rule="1 whole is 100 equal parts. 1 part is 1/100. 1 column is 10/100. 10 hundredths = 1 tenth: 10/100 = 1/10.",
        stem="___ out of 100 is shaded. It is ___ hundredths.",
    ),
    ido=[
        dict(prompt="What fraction of the hundred square is shaded?", svg=hsq(7, cell=22), work=big("{F}"), a="7/100"),
        dict(prompt="10 hundredths = 1 tenth. Complete.", svg=two(hsq(10, cell=14), hsq(30, cell=14), gap=30),
             work=frs(sf(10, 100) + " = " + sf(1, 10), sf(30, 100) + " = " + BF(10)), a="30/100 = 3/10"),
        dict(wide=True, prompt="32 hundredths is 3 tenths and 2 hundredths. Complete.", svg=hsq(30, cell=20, n2=2),
             work=fr(sf(32, 100) + " = " + BF(10) + " + " + BF(100)), a="32/100 = 3/10 + 2/100"),
    ],
    wedo=[
        dict(prompt="The Rekenrek has 100 beads. Write the fraction on the left and on the right.", svg=rek(40),
             work=fr("left {F}&nbsp; right {F}"), a="left 40/100, right 60/100"),
        dict(prompt="Badr says 1/100 is greater than 1/10 because 100 is greater than 10. Is Badr right? Explain.",
             svg=two(hsq(1, cell=13), hsq(10, cell=13), gap=40), work=yes_no() + lines(1),
             a="No. 1/100 is 1 small square. 1/10 is a whole column. 1/10 is greater."),
        dict(prompt="Circle all that are equal to 6 tenths.", work=choices([sf(6, 10), sf(60, 100), sf(6, 100), "60 hundredths"]),
             a="6/10, 60/100 and 60 hundredths"),
    ],
    youdo=[
        dict(stars=1, prompt="What fraction is shaded?", svg=hsq(23, cell=18), work=big("{F}"), a="23/100"),
        dict(stars=1, prompt="Shade 45/100 of the hundred square.", svg=W(hsq(0, cell=20)), a="4 full columns and 5 more squares (45 squares)"),
        dict(stars=1, prompt="Write as a fraction.", work=frs("8 hundredths = {F}", "65 hundredths = {F}"), a="8/100. 65/100."),
        dict(stars=2, prompt="Complete.", work=frs(sf(7, 10) + " = " + BF(100), sf(80, 100) + " = " + BF(10)), a="7/10 = 70/100. 80/100 = 8/10."),
        dict(stars=2, prompt="Break apart 57/100 into tenths and hundredths.", svg=hsq(50, cell=16, n2=7),
             work=fr(sf(57, 100) + " = " + BF(10) + " + " + BF(100)), a="57/100 = 5/10 + 7/100"),
        dict(stars=2, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows(sf(4, 10) + " = " + sf(40, 100), sf(1, 100) + " is greater than " + sf(1, 10),
                          sf(25, 100) + " = " + sf(2, 10) + " + " + sf(5, 100)),
             a="True. False (1/10 is greater). True."),
        dict(stars=3, prompt="Eman says 32/100 is greater than 4/10. Is Eman right? Explain.", svg=two(hsq(32, cell=13), hsq(40, cell=13), gap=40),
             work=yes_no() + lines(1), a="No. 4/10 = 40/100. 40 hundredths is more than 32 hundredths."),
        dict(stars=3, work=True, multistep=True,
             prompt="Sara shades 45/100 of a hundred square. Ali shades 3/10. How many more hundredths does Sara shade?",
             a="3/10 = 30/100. 45 − 30 = 15. Sara shades 15/100 more."),
    ],
    exit=[
        dict(wide=True, prompt="What fraction is shaded?", svg=hsq(7, cell=14), work=big("{F}"), a="7/100"),
        dict(wide=True, prompt="Complete.", work=fr(sf(3, 10) + " = " + BF(100) + "&nbsp;&nbsp;&nbsp; " + sf(20, 100) + " = " + BF(10)),
             a="30/100 and 2/10"),
    ],
)
L["student_intro"] = "In this lesson we will write hundredths as fractions."

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 4 · Step 7 · Hundredths as fractions"
L["guide_url"] = "https://drive.google.com/file/d/18H82CdCLfD9OE-HmCshe9oVw-tP9J7HX/view"
L["guide"] = guide(
    one="A hundredth is 1 whole split into 100 equal parts, so a shaded part of a hundred square is a fraction out of 100: “___ out of 100 is ___ hundredths. 10 hundredths make 1 tenth.”",
    dnm="1 hundredth is 1 of 100 equal parts. 10 hundredths = 1 tenth. 100 hundredths = 1 whole. Hundredths are smaller than tenths.",
    model="The hundred square (1 whole): a column is 1 tenth, a small square is 1 hundredth. A 100-bead Rekenrek to count in tens.",
    avoid="Decimal notation (0.01): that is the next step. Judging size by the bottom number (100 is greater than 10).",
    strands=["multiply (fluency)", "fractions (last week)", "subtract (last term)", "divide (last month)"],
    checks=["10 tenths = 1 whole.", "4 of 10 parts shaded = 4/10.", "7 tenths = 7/10."],
    gate="if “10 tenths make 1 whole” is not secure, stay with tenths. Run the instructional assistant pre-teach: color 10 squares (1 tenth), then 20 squares (2 tenths) on a hundred square.",
    vocab=[("hundredth", "1 of 100 equal parts"), ("tenth", "1 of 10 equal parts"), ("equivalent", "the same amount, written another way")],
    words=["“How many small squares are there altogether?”", "“How many out of 100 are shaded?”", "“How many hundredths make 1 tenth?”",
           "“How else can we write it?”"],
    routine="Count the whole (100), count the shaded squares (full columns first), write the fraction out of 100, say the sentence.",
    route=["Recap: 10 tenths make 1 whole; 1 column is 1 tenth.", "Learn picture: split each column into 10: 100 small squares; 1 square is 1/100; 7 squares are 7/100.",
           "Shade a column: 10/100 = 1/10.", "Break apart 32/100 = 3/10 + 2/100."],
    ido_watch=["<b>Says “one hundred”:</b> “Say hundred-THS. It is a very small part.”", "<b>3/100 + 2/100 for 32/100:</b> “3 full columns are 3 tenths.”"],
    talk="Partner A counts the full columns (tenths), partner B counts the extra squares (hundredths). Together say the fraction. Swap.",
    wedo_watch=["<b>1/100 greater than 1/10:</b> “More equal parts make each part smaller. Look: 1 small square or a whole column?”",
                "<b>Counts every bead one by one:</b> “Each row is 10. Count the rows in tens.”"],
    stuck="Shade one column first (10 hundredths = 1 tenth), then build up.",
    indep="Check every student's first ★ problem within 2 minutes. Hundred squares and fraction bars on the tables. Read each question aloud. The ★★★ word problem has grid paper.",
    skip="Protect: hundred square to a fraction out of 100, and 10 hundredths = 1 tenth. Leave the breaking apart and the ★★★ problems until reading a fraction out of 100 is secure.",
    exits=["7/100: reads hundredths as a fraction.", "3/10 = 30/100 and 20/100 = 2/10: links tenths and hundredths."],
    show="Show a hundred square with 30 squares shaded. “Write this 2 ways. Which is greater, 1/100 or 1/10? How do you know?” (30/100 = 3/10.)",
    stems="“___ out of 100 is ___ hundredths.” “There are 10 hundredths in 1 tenth.” “___ hundredths is ___ tenths and ___ hundredths.”",
    support="Hundred squares, colored pencils, fraction bars in tenths, a 100-bead Rekenrek.",
)
finish_warm(L, WARM4, "Multiplication chart for box 1; a tenths fraction bar for box 2; base 10 blocks for box 3; counters for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: hundredth, tenth and equivalent.",
                      point="A hundred square is 1 whole split into 100 equal parts. 1 square is 1 hundredth; a column of 10 squares is 1 tenth, so 10 hundredths = 1 tenth.",
                      ell="Point to 1 square: “1 hundredth.” Point to a column: “1 tenth.” Students echo. Stress the end: hundred-THS.",
                      student="“There are 100 hundredths in 1 whole. There are 10 hundredths in 1 tenth.” Choral, partner, alone.",
                      tier2="Cover all but one column. Count its 10 squares, then shade it: “10 hundredths, 1 tenth.”",
                      watch="Saying “one hundred”. Response: “One hundredTH: 1 tiny part of 100.”")

attach(L, {
    "prereq": [
        N("In this problem we find how many tenths make 1 whole.", "10 equal tenths fill 1 whole.", ["Count the tenths in 1 bar: 10.", "Write 1."],
          "Frame: “10 tenths make 1 whole.”", "Count 10 parts of a bar.", "Writing 10. Response: “10 tenths is 1 whole bar. How many wholes?”",
          tools=[FB(10, 10)]),
        N("In this problem we name the shaded fraction.", "4 of 10 equal parts are shaded: 4 tenths.", ["Count all parts: 10.", "Count shaded: 4.", "Write 4 over 10."],
          "Frame: “4 out of 10 parts are shaded.”", "Touch each part as you count.", "Writing 4 over 6. Response: “The bottom is all the parts: 10.”",
          tools=[FB(10, 4)]),
        N("In this problem we write tenths as a fraction.", "7 tenths is 7 of 10 equal parts: 7 over 10.", ["Tenths: the bottom is 10.", "7 parts: the top is 7."],
          "Frame: “7 tenths is 7 out of 10.”", "Shade 7 parts of a 10-part bar.", "Writing 10 over 7. Response: “The bottom is how many parts in the whole.”",
          stuck="Gate: if tenths are not secure, run the instructional assistant pre-teach first.", tools=[FB(10, 7)]),
    ],
    "ido": [
        N("In this problem we write a fraction out of 100.", "The whole is 100 equal squares. 7 are shaded, so 7 out of 100: 7/100.",
          ["Count all the squares: 100.", "Count the shaded squares: 7.", "Write 7 over 100."], "Frame: “7 out of 100 is 7 hundredths.”",
          "Point to each shaded square and count.", "Writing 7/10. Response: “How many squares make the whole? 100.”",
          say="“How many small squares altogether? How many are shaded?”", student="“7 out of 100 is shaded. It is 7 hundredths.”", tools=[DG(7)]),
        N("In this problem we link hundredths and tenths.", "1 column is 10 squares: 10/100 = 1/10. 3 columns: 30/100 = 3/10. Same amount, 2 ways.",
          ["Count the squares in 1 column: 10.", "1 column is 1 tenth.", "3 columns: 30 hundredths = 3 tenths."], "Frame: “10 hundredths make 1 tenth.”",
          "Lay a 1 tenth strip on a column: it fits.", "Writing 30/10. Response: “Count the columns: how many tenths?”",
          say="“How many hundredths make 1 tenth?”", tools=[DG(30)]),
        N("In this problem we break apart 32 hundredths.", "3 full columns are 3 tenths; 2 more squares are 2 hundredths: 32/100 = 3/10 + 2/100.",
          ["Count the full columns: 3 tenths.", "Count the extra squares: 2 hundredths.", "32/100 = 3/10 + 2/100."], "Frame: “32 hundredths is 3 tenths and 2 hundredths.”",
          "Color the columns blue and the extra squares yellow.", "Writing 3/100 + 2/100. Response: “3 full columns: are they hundredths or tenths?”",
          student="“32 hundredths is 3 tenths and 2 hundredths.”", tools=[DG(30, 2)]),
    ],
    "wedo": [
        N("In this problem we read a 100-bead Rekenrek.", "Each row is 10 beads, 1 tenth. 4 rows on the left: 40/100. The right has 60/100. Together 100/100.",
          ["Count the left rows in tens: 40.", "Write 40/100.", "The right is the rest: 100 − 40 = 60.", "Write 60/100."],
          "Frame: “There are 40 beads on the left. It is 40 hundredths.”", "Count each row in tens with a finger.",
          "Counting every bead one by one. Response: “Each row is 10. Count in tens.”", tools=[RK(40)]),
        N("In this problem we check what Badr says.", "More equal parts make each part smaller: 1/100 is 1 small square, 1/10 is a whole column.",
          ["Look at 1 square and 1 column.", "Which is bigger? The column.", "So 1/10 is greater. Badr is not right."],
          "Frame: “Badr is not right because ___.”", "Shade 1 square and 1 column on 2 grids.", "Agreeing with Badr. Response: “100 parts: is each part big or small?”",
          tools=[DG(1), DG(10)]),
        N("In this problem we circle every card equal to 6 tenths.", "6 tenths = 6 columns = 60 squares: 6/10, 60/100 and 60 hundredths. 6/100 is only 6 squares.",
          ["Read each card.", "Is it 6 columns or 60 squares?", "Circle every one that is."], "Read each card aloud.",
          "Shade 6 tenths, then check each card on it.", "Circling 6/100. Response: “6 squares or 6 columns?”", tools=[DG(60)]),
    ],
    "youdo": [
        N("In this problem we write the shaded fraction.", "★ 2 columns and 3 squares: 23 out of 100.", ["Count the full columns in tens: 20.", "Count on the extra squares: 23.", "Write 23 over 100."],
          "Frame: “23 out of 100 is shaded.”", "Count columns in tens, then ones.", "Writing 23/10. Response: “The whole is 100 squares.”",
          tell="“Count the full columns in tens first.”", tools=[DG(23)]),
        N("In this problem we shade a fraction.", "★ 45/100 is 45 squares: 4 full columns and 5 more.", ["45 is 4 tens and 5.", "Shade 4 full columns.", "Shade 5 more squares."],
          "Frame: “45 hundredths is 4 columns and 5 squares.”", "Shade with a ruler down each column.", "Shading 4 or 5 squares only. Response: “45 squares: how many full columns?”",
          tell="“Shade full columns first. Then the extra squares.”", tools=[DG(45)]),
        N("In this problem we write words as fractions.", "★ 8 hundredths = 8/100; 65 hundredths = 65/100. Hundredths means the bottom is 100.",
          ["Read the number: 8.", "Hundredths: bottom 100.", "Write 8 over 100."], "Read each line aloud.", "Point to the word hundredths, then write 100.",
          "Writing 8/10. Response: “Hundred-THS: the bottom is 100.”", tell="“Hundredths means 100 on the bottom.”", tools=[DG(65)]),
        N("In this problem we change tenths and hundredths.", "★★ 1 tenth = 10 hundredths: 7/10 = 70/100; 80/100 = 8/10.",
          ["7 tenths is 7 columns.", "7 columns is 70 squares.", "80 squares is 8 columns."], "Frame: “7 tenths is 70 hundredths.”",
          "Shade on a hundred square.", "Writing 7/100. Response: “7 columns: how many squares?”", tell="“1 column is 10 squares.”", tools=[DG(70)]),
        N("In this problem we break apart 57 hundredths.", "★★ 5 full columns are 5/10; 7 extra squares are 7/100.",
          ["Count the full columns: 5 tenths.", "Count the extra squares: 7 hundredths.", "57/100 = 5/10 + 7/100."],
          "Frame: “57 hundredths is 5 tenths and 7 hundredths.”", "Color columns and extra squares in 2 colors.",
          "Writing 50/10. Response: “5 columns: 5 tenths.”", tell="“Full columns are tenths. Extra squares are hundredths.”", tools=[DG(50, 7)]),
        N("In this problem we check 3 equations.", "★★ 4/10 = 40/100 is true; 1/100 is not greater than 1/10; 25/100 = 2/10 + 5/100 is true.",
          ["Read one line.", "Picture it on a hundred square.", "Circle True or False.", "Next line."], "Teach True = right, False = not right.",
          "Shade each one on a grid.", "Calling line 2 true. Response: “1 square or 1 column: which is bigger?”",
          tell="“Picture the hundred square for each line.”", tools=[DG(25)]),
        N("In this problem we check Eman and explain.", "★★★ 4/10 = 40/100, and 40 hundredths is more than 32 hundredths, so Eman is not right.",
          ["Change 4/10 to hundredths: 40/100.", "Compare 32 and 40.", "Write why."], "Frame: “Eman is not right because 4 tenths is ___ hundredths.”",
          "Shade both on 2 hundred squares.", "Agreeing because 32 is bigger than 4. Response: “4 tenths is 4 columns. Count the squares.”",
          tell="“Make both fractions hundredths first.”", reveals="Compares tenths and hundredths. Skip if overloaded.", tools=[DG(32), DG(40)]),
        N("In this problem we solve a 2-step problem.", "★★★ Step 1: 3/10 = 30/100. Step 2: 45 − 30 = 15, so 15/100 more.",
          ["Draw or shade on the grid.", "Change 3/10 to 30/100.", "Subtract: 45 − 30 = 15.", "Write 15/100."],
          "Pre-teach “how many more”. Frame: “Sara shades ___ hundredths more.”", "Shade both on 2 hundred squares and compare.",
          "Writing 42/100 (45 − 3). Response: “3 tenths is 30 hundredths.”", tell="“Step 1: make tenths into hundredths. Step 2: subtract.”",
          reveals="Plans 2 steps. Skip if overloaded.", tools=[DG(45), DG(30)]),
    ],
    "exit": [
        N("In this problem we write the shaded fraction.", "7/100.", ["Count the shaded squares.", "Write over 100."], "Read the question aloud.", "Read aloud.",
          "Writing 7/10. Note it; reteach the whole is 100.", reveals="Reads hundredths as a fraction."),
        N("In this problem we change tenths and hundredths.", "3/10 = 30/100 and 20/100 = 2/10.", ["1 tenth = 10 hundredths."], "Read the question aloud.", "Read aloud.",
          "Writing 3/100. Note it for tomorrow.", reveals="Links tenths and hundredths."),
    ],
})
big_boxes(L)
finish(L)
L["ido"].pop(0)   # 7/100 on a hundred square is the Learn picture talk, You Do 1 and the exit; keeps 5 pages

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wsub, wdiv, DG, FB  # noqa: E402


def hf(n, extra=None):
    """support card: n hundredths as a fraction."""
    t, h = divmod(n, 10)
    return S([f"Shade {n} small squares on a hundred square" + (f": {t} full column{'s' if t > 1 else ''} and {h} more." if t else "."), "The whole square has 100 equal parts.", f"{n} out of 100: {n}/100."],
             [f"Draw the fraction: {n} on top, 100 under.", f"Say: {n} hundredths."], "“The whole is 100 equal parts.”", [DG(n)], extra)


done(L, warm=[
    wmul(8, 7),
    W("In this box we count on in tenths.", ["Say: 6 tenths, 7 tenths.", "Count on 1 more tenth.", "8 tenths."],
      "Each count adds 1 more tenth.", "Frame: “After 7 tenths comes ___ tenths.”", "Count along a tenths strip with a finger.",
      "Writing 8/8 or 70. Response: “We count tenths. 1 more tenth.”", [FB(10, 8)],
      S(["Fold a strip into 10 parts. Touch each part: 1 tenth … 6, 7, 8 tenths."], ["Draw a 0 to 1 line in tenths.", "Jump 6, 7, 8."], "“Count on 1 tenth each time.”", [FB(10, 8), {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "all"}])),
    wsub(452, 138),
    wdiv(36, 4),
], sup={
    "prereq": [
        S(["Fold a strip into 10 parts.", "10 tenths fill the whole strip: 1."], ["Draw the bar. Shade all 10.", "10/10 = 1."], "“10 tenths make 1 whole.”", [FB(10, 10)]),
        S(["Fold a strip into 10 parts. Shade 4.", "4 out of 10 parts: 4/10."], ["Draw the bar. Shade 4.", "Write 4 on top, 10 under."], "“4 out of 10 equal parts.”", [FB(10, 4)]),
        S(["Fold a strip into 10 parts. Shade 7.", "7 tenths: 7/10."], ["Draw the bar. Shade 7.", "Write 7/10."], "“7 out of 10 equal parts.”", [FB(10, 7)]),
    ],
    "ido": [
        S(["Shade 3 columns of a hundred square.", "3 columns are 3 tenths. Count the squares: 30 hundredths."], ["Draw the grid. Shade 3 columns.", "Write 30/100 = 3/10."], "“10 hundredths make 1 tenth.”", [DG(30)]),
        S(["Shade 3 columns and 2 more squares: 32 squares.", "3 columns = 3 tenths. 2 squares = 2 hundredths."], ["Shade the columns blue and the 2 squares red.", "32/100 = 3/10 + 2/100."], "“Columns are tenths. Squares are hundredths.”", [DG(30, 2)]),
    ],
    "wedo": [
        S(["Use a 100-bead string. Push 40 beads left.", "40 out of 100 on the left, 60 out of 100 on the right."], ["Draw a bar of 100: 40 and 60.", "40/100 + 60/100 = 100/100."], "“Left and right make 100 hundredths.”", [{"k": "rekenrek", "beads": 100, "show": 40}, DG(40)]),
        S(["Shade 1 small square on one grid and 1 column on another.", "1 column is 10 small squares: bigger."], ["Draw both grids.", "1/10 covers more than 1/100."], "“More parts in the whole means smaller parts.”", [DG(1), DG(10)]),
        S(["Shade 6 columns of a hundred square.", "6 columns = 6/10. 60 squares = 60/100."], ["Draw the grid. Shade 6 columns.", "Circle each card that names this amount."], "“6 tenths is 60 hundredths.”", [DG(60)]),
    ],
    "youdo": [
        hf(23), hf(45),
        S(["Shade 8 squares: 8/100.", "Shade 65 squares: 6 columns and 5 more: 65/100."], ["Draw 2 grids.", "Count the squares in each."], "“Count the hundredths.”", [DG(8), DG(65)]),
        S(["Shade 7 columns: 7 tenths. Count the squares: 70.", "Shade 80 squares: 8 columns: 8 tenths."], ["Draw the grids.", "Each column is 10 hundredths."], "“1 tenth is 10 hundredths.”", [DG(70), DG(80)]),
        S(["Shade 57 squares: 5 columns and 7 more.", "5 columns = 5/10. 7 squares = 7/100."], ["Shade the columns blue, the squares red.", "57/100 = 5/10 + 7/100."], "“Columns are tenths. Squares are hundredths.”", [DG(50, 7)]),
        S(["Shade each one on a hundred square.", "1/10 is a full column: more than 1/100."], ["Change each to hundredths.", "Compare the number of squares."], "“Change to hundredths. Then compare.”", [DG(25), DG(10), DG(1)]),
        S(["Shade 32 squares on one grid and 4 columns on another.", "4 columns = 40 squares: more than 32."], ["Write 4/10 = 40/100.", "40 > 32."], "“Change tenths to hundredths. Then compare.”", [DG(32), DG(40)]),
        S(["Sara: shade 45 squares. Ali: shade 3 columns (30 squares).", "Lay the grids together: 15 more squares."], ["Draw both grids.", "45 − 30 = 15 hundredths."], "“Change 3 tenths to 30 hundredths first.”", [DG(45), DG(30)]),
    ],
    "exit": [
        hf(7),
        S(["Shade 3 columns: 3 tenths = 30 hundredths.", "Shade 20 squares: 2 columns = 2 tenths."], ["Draw the grids.", "Each column is 10 hundredths."], "“1 tenth is 10 hundredths.”", [DG(30), DG(20)]),
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [8]}, {"k": "multchart", "col": 7, "hit": [8, 7]}],
        [{"k": "fractionbar", "den": 10, "shaded": 8}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 8}}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "all"}],
        [{"k": "base10", "a": 452, "b": 138, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 452, "b": 138, "mode": "steps"}, {"k": "pvchart", "digits": 452}],
        [{"k": "barmodel", "mode": "group", "total": 36, "groups": 4, "each": 9}, {"k": "array", "rows": 9, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [9, 4]}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 10, "shaded": 10}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "10/10", "show": "?"}]}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 10}}],
        [{"k": "fractionbar", "den": 10, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "4/10", "show": "?"}]}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 4}}],
        [{"k": "fractionbar", "den": 10, "shaded": 7}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "7/10", "show": "?"}]}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 7}}],
    ],
    "ido": [
        [{"k": "decimalgrid", "shaded": 30}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.3, "show": "?", "answer": "0.30"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.30"}],
        [{"k": "decimalgrid", "shaded": 30, "shaded2": 2}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.3, "show": "?", "answer": "0.30"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.30"}],
    ],
    "wedo": [
        [{"k": "rekenrek", "beads": 100, "show": 40}, {"k": "decimalgrid", "shaded": 40}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.4, "show": "?", "answer": "0.40"}]}],
        [{"k": "decimalgrid", "shaded": 1}, {"k": "numberline", "from": 0.0, "to": 0.1, "decimals": 2, "labels": "ends", "marks": [{"at": 0.01, "show": "?", "answer": "0.01"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.01"}],
        [{"k": "decimalgrid", "shaded": 60}, {"k": "numberline", "from": 0.6, "to": 0.7, "decimals": 2, "labels": "ends", "marks": [{"at": 0.6, "show": "?", "answer": "0.60"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.60"}],
    ],
    "youdo": [
        [{"k": "decimalgrid", "shaded": 23}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.23, "show": "?", "answer": "0.23"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.23"}],
        [{"k": "decimalgrid", "shaded": 45}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.45, "show": "?", "answer": "0.45"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}],
        [{"k": "decimalgrid", "shaded": 65}, {"k": "numberline", "from": 0.6, "to": 0.7, "decimals": 2, "labels": "ends", "marks": [{"at": 0.65, "show": "?", "answer": "0.65"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.65"}],
        [{"k": "decimalgrid", "shaded": 70}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.7, "show": "?", "answer": "0.70"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.70"}],
        [{"k": "decimalgrid", "shaded": 50, "shaded2": 7}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.50"}],
        [{"k": "decimalgrid", "shaded": 25}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.25, "show": "?", "answer": "0.25"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.25"}],
        [{"k": "decimalgrid", "shaded": 32}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.32, "show": "?", "answer": "0.32"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.32"}],
        [{"k": "decimalgrid", "shaded": 45}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.45, "show": "?", "answer": "0.45"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}],
    ],
    "exit": [
        [{"k": "decimalgrid", "shaded": 7}, {"k": "numberline", "from": 0.0, "to": 0.1, "decimals": 2, "labels": "ends", "marks": [{"at": 0.07, "show": "?", "answer": "0.07"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.07"}],
        [{"k": "decimalgrid", "shaded": 30}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.3, "show": "?", "answer": "0.30"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.30"}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 8}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "all"}),
        ({"k": "base10", "a": 452, "b": 138, "op": "-", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 452}),
        ({"k": "equalgroups", "groups": 4, "each": 9, "total": 36}, {"k": "equalgroups", "groups": 4, "each": 9, "total": 36}),
    ],
    "prereq": [
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 10}, {"k": "fractionbar", "den": 10, "shaded": 10}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 4}, {"k": "fractionbar", "den": 10, "shaded": 4}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 7}, {"k": "fractionbar", "den": 10, "shaded": 7}),
    ],
    "ido": [
        ({"k": "decimalgrid", "shaded": 30}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.3, "show": "?", "answer": "0.30"}]}),
        ({"k": "decimalgrid", "shaded": 30, "shaded2": 2}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.3, "show": "?", "answer": "0.30"}]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.4, "show": "?", "answer": "0.40"}]}, {"k": "rekenrek", "beads": 100, "show": 40}),
        ({"k": "decimalgrid", "shaded": 1}, {"k": "numberline", "from": 0.0, "to": 0.1, "decimals": 2, "labels": "ends", "marks": [{"at": 0.01, "show": "?", "answer": "0.01"}]}),
        ({"k": "decimalgrid", "shaded": 60}, {"k": "numberline", "from": 0.6, "to": 0.7, "decimals": 2, "labels": "ends", "marks": [{"at": 0.6, "show": "?", "answer": "0.60"}]}),
    ],
    "youdo": [
        ({"k": "decimalgrid", "shaded": 23}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.23, "show": "?", "answer": "0.23"}]}),
        ({"k": "decimalgrid", "shaded": 45}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.45, "show": "?", "answer": "0.45"}]}),
        ({"k": "decimalgrid", "shaded": 8}, {"k": "numberline", "from": 0.6, "to": 0.7, "decimals": 2, "labels": "ends", "marks": [{"at": 0.65, "show": "?", "answer": "0.65"}]}),
        ({"k": "decimalgrid", "shaded": 70}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.7, "show": "?", "answer": "0.70"}]}),
        ({"k": "decimalgrid", "shaded": 50, "shaded2": 7}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}),
        ({"k": "decimalgrid", "shaded": 25}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.25, "show": "?", "answer": "0.25"}]}),
        ({"k": "decimalgrid", "shaded": 32}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.32, "show": "?", "answer": "0.32"}]}),
        ({"k": "decimalgrid", "shaded": 45}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.45, "show": "?", "answer": "0.45"}]}),
    ],
    "exit": [
        ({"k": "decimalgrid", "shaded": 7}, {"k": "numberline", "from": 0.0, "to": 0.1, "decimals": 2, "labels": "ends", "marks": [{"at": 0.07, "show": "?", "answer": "0.07"}]}),
        ({"k": "decimalgrid", "shaded": 30}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.3, "show": "?", "answer": "0.30"}]}),
    ],
})
