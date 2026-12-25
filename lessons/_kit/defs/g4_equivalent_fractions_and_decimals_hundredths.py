"""G4 · Equivalent fractions and decimals (hundredths) (G4 W18).
Sources: WRM Year 5 Spring Block 3 (Decimals and percentages) Step 3 teaching slides, worksheet, TA pre-teach,
answers, true or false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: hundred squares
(1 whole, shaded down the columns so the tenths show), place value charts (ones, tenths, hundredths) with the
decimal point on the line, and a number line from 0 to 1 in tenths. CCSS test gap (gaps_by_lesson.md, NF test Q11):
convert decimals to fractions (0.04, 0.39) and fractions to decimals (7/10, 52/100), in You Do and Exit."""
from defs._yb39 import (BOX, SFB, big, fr, vis, NC, hgrid, grids, pvd, fline, row, choices, mc, tf_rows, done, guide, C, Wb,
                        DG_T, PV_T, NL_T)
from defs._yb05 import rect
from defs._yb39 import MC_T, FB_T, CNT_T

HG = lambda n, cell=24: NC(hgrid(n, cell=cell))
D3 = ("O", "t", "h")

L = dict(
    id="G4_Equivalent_fractions_and_decimals_hundredths", warm_h=30, check_h=48,
    tools=["decimalgrid", "pvchart", "numberline", "fractionbar"],
    grade="Grade 4",
    title="Equivalent fractions and decimals (hundredths)",
    ican="I can write hundredths as a fraction and as a decimal.",
    ccss="4.NF.C.6",
    wrm="WRM Year 5 · Spring Block 3 · Step 3",
    student_intro="In this lesson we will write hundredths 2 ways: as a fraction and as a decimal.",
    warm4=[
        C("6 × 9 =", "54", "Multiply", "fluency"),
        Wb(f'Is 7 a factor of 42? Circle.{choices(["Yes", "No"])}', "Yes (6 × 7 = 42)", "Is 7 a factor of 42?", "Factors", "last term"),
        Wb(f'Circle the bigger fraction.{choices(["2/5", "4/5"])}', "4/5", "Which is bigger: 2/5 or 4/5?", "Fractions", "last month"),
        Wb(f'Find the area.{vis(rect("8 cm", "6 cm"))}{big(f"{BOX} cm²")}', "48 cm²", "A rectangle is 8 cm by 6 cm. Find the area.", "Area", "last term"),
    ],
    prereq=[
        dict(q=f'Write 4/10 as a decimal. Circle.{choices(["0.4", "4.10", "0.04"])}', a="0.4", slide="4/10 as a decimal: 0.4, 4.10 or 0.04?"),
        dict(q=f'Complete.{big(f"1 whole = {BOX} hundredths")}', a="100", slide="1 whole = ___ hundredths"),
        dict(q=f'Which digit of 19.08 is in the hundredths place? Circle.{choices(["0", "8", "9"])}', a="8",
             slide="Which digit of 19.08 is in the hundredths place: 0, 8 or 9?"),
    ],
    intro=dict(
        vocab=[("hundredths", "1 whole split into 100 equal parts"), ("tenths", "1 whole split into 10 equal parts"),
               ("decimal point", "it separates the ones from the tenths")],
        svg=row(HG(47), pvd(list(D3), [0, 4, 7], mode="digits"), gap=40),
        rule="Count the shaded squares: that many hundredths. Hundredths fill 2 places after the decimal point.",
        stem="___ hundredths is ___ over 100, which is the decimal 0.___.",
    ),
    ido=[
        dict(prompt="What fraction is shaded? Write it as a decimal.", svg=HG(9), work=fr(f"{SFB} = {BOX}"), a="9/100 = 0.09",
             notes="SAY: “The hundred square is 1 whole: 100 hundredths.” Count: 9 squares. “9 hundredths: 9/100.” Show the chart: 0 tenths, 9 hundredths. “The 9 goes in the hundredths place: 0.09. The 0 holds the tenths place.”"),
        dict(prompt="What fraction is shaded? Write it as a decimal.", svg=row(HG(41), pvd(list(D3), [0, 4, 1]), gap=30), work=fr(f"{SFB} = {BOX}"),
             a="41/100 = 0.41 (4 tenths and 1 hundredth)",
             notes="SAY: “Count full columns first: 4 columns of 10 = 40. And 1 more: 41.” “41/100.” Point to the chart: “4 columns is 4 tenths. 1 square is 1 hundredth. 0.41.”"),
        dict(prompt="Each hundred square is 1 whole. Write the number as a decimal.", svg=grids(100, 51, cell=20), work=fr(f"1 51/100 = {BOX}"),
             a="1.51",
             notes="SAY: “The first square is full: 1 whole.” “The second has 51 hundredths.” “1 whole and 51 hundredths: 1 51/100 = 1.51.”"),
    ],
    wedo=[
        dict(prompt="Write the fraction and the decimal.", svg=HG(27), work=fr(f"{SFB} = {BOX}"), a="27/100 = 0.27",
             notes="Partner A counts the columns (2 tenths), partner B counts the squares (7 hundredths). “27/100 = 0.27.”"),
        dict(prompt="7 squares are shaded. Circle the decimal.", svg=HG(7), work=choices(["0.7", "0.07"]), a="0.07",
             notes="ASK: “Is it 7 columns or 7 squares?” (7 squares.) “7 hundredths: the 7 is in the hundredths place. 0.07.” Show 0.7 as 7 columns."),
        dict(wide=True, prompt="Write the decimal the arrow points to.", svg=fline(10, top={0: "0", 10: "1"}, bot={0: "0", 3: "0.3", 4: "0.4", 10: "1"}, arrows=[3.5]),
             work=fr(f"{BOX}"), a="0.35",
             notes="ASK: “The arrow is between which tenths?” (0.3 and 0.4.) “Halfway: 35 hundredths. 0.35.”"),
        dict(prompt="True or false? 40/100 = 0.40 = 0.4", svg=row(HG(40), HG(40), gap=30), work=choices(["True", "False"]),
             a="True. 40 hundredths fill 4 columns: 4 tenths.",
             notes="ASK: “How many squares? How many columns?” (40 squares, 4 columns.) “40 hundredths and 4 tenths are the same amount. True.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the fraction and the decimal.", svg=HG(63), work=fr(f"{SFB} = {BOX}"), a="63/100 = 0.63"),
        dict(stars=1, prompt="Write the fraction and the decimal.", svg=HG(5), work=fr(f"{SFB} = {BOX}"), a="5/100 = 0.05"),
        dict(stars=1, prompt="Write as a decimal.", work=big(f"52/100 = {BOX}") + big(f"7/10 = {BOX}"), a="0.52 and 0.7"),
        dict(stars=2, prompt="Write as a fraction.", work=big(f"0.39 = {SFB}") + big(f"0.04 = {SFB}"), a="39/100 and 4/100"),
        dict(stars=2, prompt="Each hundred square is 1 whole. Write the decimal.", svg=grids(100, 100, 23, cell=16), work=fr(f"{BOX}"), a="2.23"),
        dict(stars=2, prompt="Which decimal is 7/100? Circle.", work=mc(["0.7", "0.07", "7.0", "0.17"]), a="b) 0.07"),
        dict(stars=3, prompt="True or false? Circle.", work=tf_rows("0.6 = 60/100", "0.06 = 6/10"), a="True. False (0.06 = 6/100)."),
        dict(stars=3, prompt="Write 4.27 in ones, tenths and hundredths.",
             work=fr(f"{BOX} ones") + fr(f"{BOX} tenths") + fr(f"{BOX} hundredths"), a="4 ones, 2 tenths and 7 hundredths"),
    ],
    exit=[
        dict(wide=True, prompt="Write 3/100 as a decimal. Write 0.06 as a fraction.", work=big(f"3/100 = {BOX}") + big(f"0.06 = {SFB}"), a="0.03 and 6/100"),
        dict(wide=True, prompt="Write 2 55/100 as a decimal.", work=big(f"2 55/100 = {BOX}"), a="2.55"),
    ],
)


def SP(concrete, visual, say, tools, ideas=None):
    """Visual / concrete support card for one problem (Tim, 25 Nov): hands-on way, picture way, teacher words, tools."""
    return dict(concrete=concrete, visual=visual, say=say, tools=tools, **({"ideas": ideas} if ideas else {}))


def SUPPORT(L):
    S = dict(
        prereq=[
            SP(["Put 4 tenths counters in the t column of a place value chart.", "0 ones, 4 tenths: read 0.4."],
               ["Shade 4 columns of a hundred square.", "4 columns = 4 tenths = 0.4."], "“4 tenths: the 4 goes in the tenths place.”", [PV_T("0.4", D3), DG_T(40)]),
            SP(["Lay 10 ten-strips of squares side by side.", "Count in 10s to 100."], ["Point to each column of a hundred square: 10, 20 … 100."],
               "“1 whole is cut into 100 equal squares: 100 hundredths.”", [DG_T(100)]),
            SP(["Build 19.08 with counters on a place value chart.", "Name each column: tens, ones, tenths, hundredths."], ["Write 19.08 in a chart, one digit a column.", "Circle the 2nd place after the point: 8."],
               "“Hundredths is the 2nd place after the point.”", [PV_T("19.08", ("T", "O", "t", "h"))]),
        ],
        ido=[
            SP(["Put 9 hundredths counters in the h column.", "No counters in tenths: write 0 there."], ["Shade 9 squares, not 9 columns.", "Write 9/100 and 0.09."],
               "“9 squares is 9 hundredths. The 0 holds the tenths place.”", [DG_T(9), PV_T("0.09", D3)]),
            SP(["Put 4 tenths counters and 1 hundredth counter on the chart.", "Exchange idea: 4 tenths = 40 hundredths."], ["Shade 4 columns and 1 square.", "Write 41/100 = 0.41."],
               "“4 columns and 1 square: 4 tenths and 1 hundredth.”", [DG_T(41), PV_T("0.41", D3)]),
            SP(["Put 1 one counter, 5 tenths and 1 hundredth on the chart.", "Read it: 1.51."], ["Shade 1 full square and 51 squares of a second.", "Write 1 and 51/100 = 1.51."],
               "“1 whole, then 51 hundredths after the point.”", [PV_T("1.51", D3), DG_T(51)]),
        ],
        wedo=[
            SP(["Put 2 tenths and 7 hundredths counters on the chart.", "Read 0.27."], ["Shade 2 columns and 7 squares.", "Write 27/100 = 0.27."],
               "“2 columns is 2 tenths. 7 squares is 7 hundredths.”", [DG_T(27), PV_T("0.27", D3)]),
            SP(["Put 7 counters in hundredths, then 7 in tenths on a second chart.", "Compare: they are not the same amount."], ["Shade 7 squares on one grid, 7 columns on another."],
               "“7 squares is 0.07. 7 columns is 0.7.”", [DG_T(7), DG_T(70)]),
            SP(["Lay a tenths ruler from 0 to 1.", "Split the gap from 0.3 to 0.4 into 10 small steps.", "The arrow is 5 small steps on: 0.35."], ["Zoom in: draw 0.30 to 0.40 in hundredths.", "Mark 0.35 halfway."],
               "“Halfway from 30 hundredths to 40 hundredths is 35 hundredths.”", [NL_T(0.3, 0.4, 0.01, decimals=2, marks=[0.35]), NL_T(0, 1, 0.1, decimals=2, marks=[0.35])]),
            SP(["Put 40 hundredths counters in the h column.", "Exchange each 10 hundredths for 1 tenth: 4 tenths."], ["Shade 40 squares: they fill 4 columns.", "40/100, 0.40 and 0.4 shade the same."],
               "“40 hundredths and 4 tenths are the same amount.”", [DG_T(40), PV_T("0.40", D3)]),
        ],
        youdo=[
            SP(["Put 6 tenths and 3 hundredths on the chart."], ["Shade 6 columns and 3 squares.", "Write 63/100 = 0.63."], "“6 columns and 3 squares: 63 hundredths.”", [DG_T(63), PV_T("0.63", D3)]),
            SP(["Put 5 counters in hundredths, none in tenths.", "Write 0 in the tenths place."], ["Shade 5 squares.", "Write 5/100 = 0.05."], "“No full column, so 0 tenths: 0.05.”", [DG_T(5), PV_T("0.05", D3)]),
            SP(["52/100: put 5 tenths and 2 hundredths on the chart.", "7/10: put 7 tenths."], ["Shade 52 squares on one grid, 7 columns on another.", "Write 0.52 and 0.7."],
               "“Look at the denominator: hundredths need 2 places, tenths 1.”", [DG_T(52), DG_T(70), PV_T("0.52", D3)]),
            SP(["Build 0.39 on the chart: 3 tenths, 9 hundredths.", "Exchange the tenths: 39 hundredths."], ["Shade 39 squares, then 4 squares.", "Write 39/100 and 4/100."],
               "“0.04 is 4 squares: 4 hundredths.”", [PV_T("0.39", D3), DG_T(39), DG_T(4)]),
            SP(["Put 2 ones, 2 tenths and 3 hundredths on the chart."], ["2 full squares, and 23 squares of the third.", "Write 2.23."], "“Each full square is 1 whole.”", [PV_T("2.23", D3), DG_T(23)]),
            SP(["Put 7 counters in hundredths.", "Read 0.07."], ["Shade 7 squares (not 7 columns)."], "“7 hundredths is 0.07.”", [DG_T(7), PV_T("0.07", D3)]),
            SP(["Build 0.6 (6 tenths) and exchange: 60 hundredths.", "Build 0.06: 6 hundredths. Compare with 6 tenths."], ["Shade 6 columns, then 6 squares.", "6 columns = 60/100. 6 squares = 6/100."],
               "“0.06 is 6 squares, not 6 columns.”", [DG_T(60), DG_T(6)]),
            SP(["Build 4.27 with counters: 4 ones, 2 tenths, 7 hundredths."], ["Write each digit in its column of a chart.", "4 + 0.2 + 0.07 = 4.27."],
               "“One digit in each place.”", [PV_T("4.27", D3)]),
        ],
        exit=[
            SP(["Put 3 counters in hundredths: 0.03.", "Build 0.06: 6 hundredths."], ["Shade 3 squares, then 6 squares.", "Write 0.03 and 6/100."], "“Squares are hundredths.”", [DG_T(3), DG_T(6)]),
            SP(["Put 2 ones, 5 tenths and 5 hundredths on the chart."], ["2 full squares and 55 squares.", "Write 2.55."], "“2 wholes and 55 hundredths.”", [PV_T("2.55", D3), DG_T(55)]),
        ],
    )
    for sec, cards in S.items():
        assert len(cards) == len(L[sec]), sec
        for p, c in zip(L[sec], cards):
            p["g"]["support"] = c


def WARM(L):
    from lessons import _gd
    W = [
        _gd(intro="In this box we multiply 6 by 9.", steps=["Think 6 × 10 = 60.", "Take away 1 six: 60 − 6 = 54."],
            point="6 × 9 is 6 groups of 9, 1 group of 6 less than 6 × 10.", ell="Frame: “6 groups of 9 is ___.”", tier2="Multiplication chart, column 9.",
            watch="Writing 56. Response: “Check: 6 × 10 = 60, take 6.”", tools=[MC_T(9), {"k": "array", "rows": 6, "cols": 9, "showTotal": True}],
            support=SP(["Make 6 rows of 9 counters.", "Add 1 more to each row: 6 tens = 60. Take the 6 away."], ["Draw a 6 by 10 array. Cross out 1 column."],
                       "“6 nines is 6 tens take away 6.”", [{"k": "array", "rows": 6, "cols": 9}, CNT_T(54, 9)])),
        _gd(intro="In this box we check if 7 is a factor of 42.", steps=["Count in 7s: 7, 14, 21, 28, 35, 42.", "42 is in the 7s: yes."],
            point="7 is a factor of 42 when 42 shares into groups of 7 with none left: 6 × 7 = 42.", ell="Frame: “7 times ___ is 42.”", tier2="Multiplication chart, column 7.",
            watch="Saying no (42 is even). Response: “Count in 7s.”", tools=[MC_T(7), {"k": "array", "rows": 6, "cols": 7}],
            support=SP(["Put 42 counters in rows of 7.", "6 full rows, none left over: yes."], ["Draw an array of 6 rows of 7."],
                       "“No counters left over, so 7 is a factor.”", [CNT_T(42, 7), {"k": "equalgroups", "groups": 6, "each": 7, "total": 42}])),
        _gd(intro="In this box we compare 2/5 and 4/5.", steps=["Both are fifths: the parts are the same size.", "4 parts is more than 2 parts: 4/5."],
            point="With the same denominator, the parts are equal in size, so more parts is bigger.", ell="Frame: “___ is bigger because ___.”", tier2="Fraction strips: fifths.",
            watch="Circling 2/5. Response: “Shade both. Which shows more?”", tools=[FB_T(5, 2), FB_T(5, 4)],
            support=SP(["Take 2 fifth strips and 4 fifth strips.", "Line them up: 4 fifths is longer."], ["Draw 2 bars in fifths. Shade 2 and 4."],
                       "“Same size parts. 4 parts is more than 2 parts.”", [{"k": "fractionlines", "dens": [5], "marks": ["2/5", "4/5"]}, FB_T(5, 4)])),
        _gd(intro="In this box we find the area of a rectangle.", steps=["Rows of 8 squares, 6 rows.", "6 × 8 = 48 cm²."],
            point="Area counts the squares inside: 6 rows of 8 is 48 squares.", ell="Frame: “The area is ___ square centimeters.”", tier2="Draw the squares on grid paper.",
            watch="Writing 28 (perimeter). Response: “Area is the squares inside.”", tools=[{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "grid", "cols": 8, "rows": 6}],
            support=SP(["Cover the rectangle with 1 cm squares: 6 rows of 8.", "Count in 8s."], ["Draw the 8 by 6 rectangle on grid paper.", "Shade the squares inside."],
                       "“Area is how many squares cover it: 6 × 8 = 48.”", [{"k": "array", "rows": 6, "cols": 8}, {"k": "grid", "cols": 8, "rows": 6}])),
    ]
    L["warm4_guides"] = W
    for w, g in zip(L["warm4"], W):
        w["guide"] = g

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 3 · Equivalent fractions and decimals (hundredths)"
L["guide_url"] = "https://drive.google.com/file/d/1Ti3X5wAlSuaZYszkmb8dyIYfcV3vWg5W/view"
L["guide"] = guide(
    one="A hundredths fraction is the same number as a 2-place decimal: “___ hundredths is ___ over 100, which is the decimal 0.___.” 1 square of the hundred square = 1/100 = 0.01; 1 column = 10/100 = 0.1.",
    dnm="7 hundredths is 0.07, not 0.7: hundredths need 2 places, with a 0 in the tenths place if there are no tenths.",
    model="The hundred square (1 whole) linked to a place value chart (ones, tenths, hundredths).",
    avoid="Dropping the 0 in the tenths place. Treating the hundred square as tenths. Saying “point seven” for 0.07 in steps: say “7 hundredths”.",
    rotate="multiply facts (fluency), factors (last term), compare fractions (last month), area (last term)",
    checks=["4/10 = 0.4.", "1 whole = 100 hundredths.", "In 19.08 the hundredths digit is 8."],
    gate="if tenths as decimals is shaky, do not start hundredths: reteach 1 column of the hundred square = 1 tenth = 0.1 first.",
    vocab=[("hundredths", "1 of 100 equal parts"), ("tenths", "1 of 10 equal parts"), ("decimal point", "separates the ones from the tenths")],
    words=["“The hundred square is 1 whole. How many hundredths in 1 whole?”", "“How many hundredths are shaded? Write it over 100.”",
           "“Now write it as a decimal. How many places after the point?”", "“Is that 7 tenths or 7 hundredths? Which place?”"],
    routine="Read it, shade it, say the fraction over 100, write the decimal, check the places.",
    route=["9/100 = 0.09: the 0 holds the tenths.", "41/100 = 0.41: 4 tenths and 1 hundredth.", "Two squares: 1 51/100 = 1.51."],
    ido_watch=["<b>9/100 written 0.9:</b> “Hundredths need 2 places. 0 tenths, 9 hundredths.”", "<b>Counts all 41 squares one by one:</b> “Count full columns in 10s first.”"],
    talk="Partner A counts the columns (tenths), partner B counts the extra squares (hundredths). Both say the stem.",
    wedo_watch=["<b>0.7 for 7 hundredths:</b> compare 7 columns with 7 squares.", "<b>Thinks 0.40 is not 0.4:</b> both fill 4 columns."],
    stuck="Forced choice: “0.7 or 0.07?” Compare 1 column (0.1) with 1 square (0.01) on the grid.",
    indep="Check every student's first ★ problem within 2 minutes. Hundred squares and place value charts on the tables.",
    skip="Protect: shade, fraction over 100, 2-place decimal. Leave mixed numbers over 1 and the ★★★ items until single hundredths are secure.",
    exits=["3/100 = 0.03 and 0.06 = 6/100. Shows: fraction to decimal both ways.", "2 55/100 = 2.55. Shows: numbers greater than 1."],
    show="A hundred square with 7 squares shaded. “Fraction? Decimal? Is it 0.7 or 0.07? How do you know?”",
    stems="“There are ___ hundredths shaded.” “___ hundredths is ___ over 100, which is 0.___.” “7 hundredths is 0.07, not 0.7.”",
    support="Hundred squares, a place value chart (ones, tenths, hundredths), decimal place value counters.",
)

for p, g in zip(L["prereq"], [
    dict(intro="In this problem we write tenths as a decimal.", point="4 tenths: the 4 goes in the tenths place, 0.4.", ell="Frame: “4 tenths is 0.___.”",
         tier2="Shade 4 columns on a hundred square.", watch="Circling 4.10. Response: “The denominator is not a digit of the decimal.”",
         stuck="Gate: if tenths are shaky, reteach 1 column = 0.1 first.", tools=[DG_T(40), PV_T("0.4", D3)]),
    dict(intro="In this problem we count hundredths in 1 whole.", point="The hundred square has 100 equal squares: 100 hundredths = 1 whole.",
         ell="Frame: “1 whole is ___ hundredths.”", tier2="Count the columns: 10 squares each.", watch="Writing 10. Response: “10 columns of 10 squares.”", tools=[DG_T(100)]),
    dict(intro="In this problem we find the value of a digit.", point="19.08: 1 ten, 9 ones, 0 tenths, 8 hundredths.", ell="Point to each place and say its name.",
         tier2="Write 19.08 in a place value chart.", watch="Circling 0 (the tenths digit). Response: “Tenths are first after the point. Hundredths are second.”", tools=[PV_T("19.08", ("T", "O", "t", "h"))]),
]): p["g"] = g
for p, g in zip(L["ido"], [
    dict(intro="In this problem we write 9 hundredths 2 ways.", point="9 of 100 squares is 9/100. The 9 sits in the hundredths place, so a 0 holds the tenths: 0.09.",
         steps=["Count the shaded squares: 9.", "Write 9/100.", "No full columns: 0 tenths.", "Write 0.09."],
         say="“Is that 9 tenths or 9 hundredths?”", student="“9 hundredths is 9/100, which is 0.09.”",
         ell="Point to one square: “one hundredth.”", tier2="Decimal grid tool; shade 9 squares together.",
         watch="Writing 0.9. Response: “0.9 is 9 columns. We have 9 squares.”", tools=[DG_T(9), PV_T("0.09", D3)]),
    dict(intro="In this problem we write 41 hundredths 2 ways.", point="4 full columns are 4 tenths, 1 more square is 1 hundredth: 41/100 = 0.41.",
         steps=["Count columns: 4 tens of squares = 40.", "1 more: 41.", "Write 41/100.", "4 tenths, 1 hundredth: 0.41."],
         say="“Count full columns first.”", student="“41 hundredths is 4 tenths and 1 hundredth.”",
         ell="Frame: “___ columns and ___ squares.”", tier2="Place value counters on the chart.",
         watch="Writing 0.401. Response: “One digit in each place.”", tools=[DG_T(41), PV_T("0.41", D3)]),
    dict(intro="In this problem we write a number greater than 1.", point="A full square is 1 whole; 51 hundredths more: 1.51.",
         steps=["First square: 1 whole.", "Second square: 51 hundredths.", "1 51/100.", "1.51."],
         say="“How many wholes? How many hundredths?”", student="“1 whole and 51 hundredths is 1.51.”",
         ell="Frame: “___ whole and ___ hundredths.”", tier2="Cover the full square, then the other.", watch="Writing 151 or 1.051. Response: “1 whole, then 51 hundredths after the point.”",
         tools=[PV_T("1.51", D3)]),
]): p["g"] = g
for p, g in zip(L["wedo"], [
    dict(intro="In this problem we write 27 hundredths 2 ways.", point="2 columns and 7 squares: 27/100 = 0.27.",
         steps=["Count columns: 2 (20).", "Count squares: 7.", "27/100 = 0.27."],
         ell="Partners say the stem.", tier2="Decimal grid tool.", watch="Writing 0.207. Response: “2 tenths, 7 hundredths: 2 digits.”", tools=[DG_T(27)]),
    dict(intro="In this problem we choose 0.7 or 0.07.", point="7 squares is 7 hundredths = 0.07; 0.7 would be 7 columns.",
         steps=["Count: 7 squares.", "7 hundredths.", "Circle 0.07."],
         ell="Forced choice, then explain: “It is 0.07 because ___.”", tier2="Shade 7 columns on another grid to compare.", watch="Circling 0.7. Response: “7 columns or 7 squares?”", tools=[DG_T(7), DG_T(70)]),
    dict(intro="In this problem we read a decimal on a number line.", point="Halfway between 0.3 and 0.4 is 35 hundredths: 0.35.",
         steps=["Find the tenths each side: 0.3 and 0.4.", "The arrow is halfway.", "0.35."],
         ell="Frame: “It is between ___ and ___.”", tier2="Zoom in: draw 10 small steps from 0.3 to 0.4.", watch="Writing 0.305. Response: “Count in hundredths from 0.30.”",
         tools=[NL_T(0, 1, 0.1, decimals=2, marks=[0.35])]),
    dict(intro="In this problem we check 40/100 = 0.40 = 0.4.", point="40 hundredths fill 4 columns, which are 4 tenths: all the same amount.",
         steps=["40 squares = 40/100.", "40 squares = 4 columns = 4 tenths.", "True."],
         ell="Frame: “It is true because ___.”", tier2="Shade both grids.", watch="Saying false (different digits). Response: “Compare the shaded parts.”", tools=[DG_T(40)]),
]): p["g"] = g
for p, g in zip(L["youdo"], [
    dict(intro="In this problem we write 63 hundredths 2 ways.", point="6 columns and 3 squares: 63/100 = 0.63.",
         steps=["1. Count columns: 6.", "2. Count squares: 3.", "3. Write 63/100 and 0.63."], tell="“Count full columns first.”",
         ell="Frame: “63 hundredths is ___.”", tier2="Decimal grid tool.", watch="Writing 0.36. Response: “Tenths first, then hundredths.”", tools=[DG_T(63)]),
    dict(intro="In this problem we write 5 hundredths 2 ways.", point="5 squares, no full columns: 5/100 = 0.05.",
         steps=["1. Count: 5 squares.", "2. Write 5/100.", "3. 0 tenths: 0.05."], tell="“No columns? Write 0 tenths.”",
         ell="Frame: “5 hundredths is ___.”", tier2="Place value chart.", watch="Writing 0.5. Response: “0.5 is 5 columns.”", tools=[DG_T(5)]),
    dict(intro="In this problem we write fractions as decimals.", point="52/100 = 0.52; 7/10 = 0.7 (7 tenths).",
         steps=["1. 52 hundredths: 5 tenths 2 hundredths.", "2. 0.52.", "3. 7 tenths: 0.7."], tell="“Look at the denominator: tenths or hundredths?”",
         ell="Frame: “52/100 is ___.”", tier2="Shade each on a grid.", watch="Writing 0.07 for 7/10. Response: “Tenths: 1 place.”", tools=[DG_T(52), DG_T(70)]),
    dict(intro="In this problem we write decimals as fractions.", point="0.39 is 39 hundredths: 39/100. 0.04 is 4 hundredths: 4/100.",
         steps=["1. Read the decimal: 39 hundredths.", "2. Write 39/100.", "3. 0.04: 4 hundredths, 4/100."], tell="“2 places after the point: hundredths.”",
         ell="Frame: “0.39 is ___ hundredths.”", tier2="Place value chart.", watch="Writing 4/10 for 0.04. Response: “The 4 is in the hundredths place.”", tools=[DG_T(39), DG_T(4)]),
    dict(intro="In this problem we write a number greater than 2.", point="2 full squares and 23 hundredths: 2.23.",
         steps=["1. Full squares: 2 wholes.", "2. Third square: 23 hundredths.", "3. 2.23."], tell="“Each full square is 1 whole.”",
         ell="Frame: “___ wholes and ___ hundredths.”", tier2="Cover the full squares.", watch="Writing 223. Response: “Where is the decimal point?”", tools=[PV_T("2.23", D3)]),
    dict(intro="In this problem we choose the decimal for 7/100.", point="7 hundredths: 0.07.",
         steps=["1. 7/100 is 7 hundredths.", "2. The 7 goes in the hundredths place.", "3. Circle b) 0.07."], tell="“How many places do hundredths need?”",
         ell="Read the choices aloud.", tier2="Place value chart.", watch="Circling 0.7. Response: “That is 7 tenths.”", tools=[DG_T(7)]),
    dict(intro="In this problem we decide true or false.", point="0.6 = 60/100 is true (6 columns). 0.06 is 6 hundredths, not 6 tenths: false.",
         steps=["1. 0.6 = 6 tenths = 60 hundredths. True.", "2. 0.06 = 6 hundredths.", "3. 6/10 is 6 tenths. False."], tell="“Shade each one in your head: columns or squares?”",
         ell="Frame: “It is false because ___.”", tier2="Shade on grids.", watch="True for both. Response: “Is 0.06 columns or squares?”", reveals="Knows tenths and hundredths.", tools=[DG_T(60), DG_T(6)]),
    dict(intro="In this problem we break apart 4.27.", point="4.27 = 4 ones, 2 tenths and 7 hundredths = 4 + 0.2 + 0.07.",
         steps=["1. Write each digit in the chart.", "2. 4 ones.", "3. 2 tenths.", "4. 7 hundredths."], tell="“One digit in each place.”",
         ell="Point to each place and say its name.", tier2="Place value counters.", watch="Writing 27 hundredths. Response: “Each place gets its own digit.”", reveals="Reads the place of each digit.", tools=[PV_T("4.27", D3)]),
]): p["g"] = g
for p, g in zip(L["exit"], [
    dict(intro="In this problem we convert both ways.", point="3/100 = 0.03 and 0.06 = 6/100.", ell="Read the task aloud once.",
         tier2="No grid. No prompting.", watch="0.3 or 6/10. Note who drops the tenths 0.", reveals="Converts fraction to decimal both ways.", tools=[DG_T(3)]),
    dict(intro="In this problem we write a mixed number as a decimal.", point="2 wholes and 55 hundredths: 2.55.", ell="Read the task aloud once.",
         tier2="No prompting.", watch="255 or 2.055. Note it.", reveals="Handles numbers greater than 1.", tools=[PV_T("2.55", D3)]),
]): p["g"] = g

SUPPORT(L)
done(L, ["multiply facts", "factors", "compare fractions", "area"],
     "Read the boxes aloud. Have a multiplication chart, fraction strips and squared paper.",
     dict(intro="In this lesson we will write hundredths 2 ways: as a fraction and as a decimal.",
          point="The hundred square is 1 whole. Each square is 1/100 = 0.01 and each column is 10/100 = 0.1, so the fraction and the decimal show the same shaded amount.",
          ell="Pre-teach 3 words: hundredths (point to one square), tenths (one column), decimal point (tap the dot).",
          student="“___ hundredths is ___ over 100, which is the decimal 0.___.” Choral, partner, alone.",
          tier2="Shade a hundred square and fill a place value chart side by side before writing the decimal.",
          watch="Students who write 0.7 for 7 hundredths. Response: “Hundredths need 2 places. Put 0 in the tenths.”"))
WARM(L)


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "multchart", "col": 7}, {"k": "array", "rows": 6, "cols": 7}, {"k": "equalgroups", "groups": 6, "each": 7, "total": 42}],
        [{"k": "fractionbar", "den": 5, "shaded": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "2/5"}]}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 2}}],
        [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "multchart", "col": 8, "hit": [6, 8]}, {"k": "grid", "cols": 8, "rows": 6}],
    ],
    "prereq": [
        [{"k": "decimalgrid", "shaded": 40}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.4"]}, {"k": "zoomline", "n": "0.4", "from": 0, "to": 1, "levels": 1}],
        [{"k": "decimalgrid", "shaded": 100}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": [1]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1"}],
        [{"k": "pvchart", "digits": "19.08", "cols": ["T", "O", "t", "h"]}, {"k": "zoomline", "n": "19.08", "from": 19, "to": 20, "levels": 2}],
    ],
    "ido": [
        [{"k": "decimalgrid", "shaded": 9}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.09"]}, {"k": "zoomline", "n": "0.09", "from": 0, "to": 1, "levels": 2}],
        [{"k": "decimalgrid", "shaded": 41}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.41"]}, {"k": "zoomline", "n": "0.41", "from": 0, "to": 1, "levels": 2}],
        [{"k": "pvchart", "digits": "1.51", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 51}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.51"]}],
    ],
    "wedo": [
        [{"k": "decimalgrid", "shaded": 27}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.27"]}, {"k": "zoomline", "n": "0.27", "from": 0, "to": 1, "levels": 2}],
        [{"k": "decimalgrid", "shaded": 7}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.07"]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.07"}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "marks": [0.35]}, {"k": "zoomline", "n": "0.35", "from": "0.3", "to": "0.4", "levels": 2}, {"k": "pvchart", "digits": "0.35"}],
        [{"k": "decimalgrid", "shaded": 40}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.4"]}, {"k": "zoomline", "n": "0.4", "from": 0, "to": 1, "levels": 1}],
    ],
    "youdo": [
        [{"k": "decimalgrid", "shaded": 63}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.63"]}, {"k": "zoomline", "n": "0.63", "from": 0, "to": 1, "levels": 2}],
        [{"k": "decimalgrid", "shaded": 5}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.05"]}, {"k": "zoomline", "n": "0.05", "from": 0, "to": 1, "levels": 2}],
        [{"k": "decimalgrid", "shaded": 52}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.52"]}, {"k": "zoomline", "n": "0.52", "from": 0, "to": 1, "levels": 2}],
        [{"k": "decimalgrid", "shaded": 39}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.39"]}, {"k": "zoomline", "n": "0.39", "from": 0, "to": 1, "levels": 2}],
        [{"k": "pvchart", "digits": "2.23", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 23}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.23"]}],
        [{"k": "decimalgrid", "shaded": 7}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.07"]}, {"k": "zoomline", "n": "0.07", "from": 0, "to": 1, "levels": 2}],
        [{"k": "decimalgrid", "shaded": 60}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.6"]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.6"}],
        [{"k": "pvchart", "digits": "4.27", "cols": ["O", "t", "h"]}, {"k": "zoomline", "n": "4.27", "from": 4, "to": 5, "levels": 2}],
    ],
    "exit": [
        [{"k": "decimalgrid", "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.03"]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.03"}],
        [{"k": "pvchart", "digits": "2.55", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 55}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.55"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 9}, {"k": "array", "rows": 6, "cols": 9}),
        ({"k": "array", "rows": 6, "cols": 7}, {"k": "array", "rows": 6, "cols": 7}),
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 2}}, {"k": "fractionbar", "den": 5, "shaded": 2}], {"k": "fractionbar", "den": 5, "shaded": 4}),
        ({"k": "array", "rows": 6, "cols": 8}, {"k": "grid", "cols": 8, "rows": 6}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "0.4", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 40}),
        ({"k": "decimalgrid", "shaded": 100}, {"k": "decimalgrid", "shaded": 100}),
        ({"k": "pvchart", "digits": "19.08", "cols": ["T", "O", "t", "h"]}, {"k": "pvchart", "digits": "19.08", "cols": ["T", "O", "t", "h"]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "0.09", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 9}),
        ({"k": "pvchart", "digits": "0.41", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 41}),
        ({"k": "pvchart", "digits": "1.51", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 51}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "0.27", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 27}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.07"}, {"k": "decimalgrid", "shaded": 7}),
        ({"k": "numberline", "from": 0.3, "to": 0.4, "step": 0.01, "decimals": 2, "marks": [0.35]}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "marks": [0.35]}),
        ({"k": "pvchart", "digits": "0.40", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 40}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "0.63", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 63}),
        ({"k": "pvchart", "digits": "0.05", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 5}),
        ({"k": "pvchart", "digits": "0.52", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 52}),
        ({"k": "pvchart", "digits": "0.39", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 39}),
        ({"k": "pvchart", "digits": "2.23", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 23}),
        ({"k": "pvchart", "digits": "0.07", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 7}),
        ({"k": "decimalgrid", "shaded": 60}, {"k": "decimalgrid", "shaded": 60}),
        ({"k": "pvchart", "digits": "4.27", "cols": ["O", "t", "h"]}, {"k": "pvchart", "digits": "4.27", "cols": ["O", "t", "h"]}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.03"}, {"k": "decimalgrid", "shaded": 3}),
        ({"k": "pvchart", "digits": "2.55", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 55}),
    ],
})
# ---- end best tools ----
