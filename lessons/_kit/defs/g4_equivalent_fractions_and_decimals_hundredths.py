"""G4 · Equivalent fractions and decimals (hundredths) (G4 W18).
Sources: WRM Year 5 Spring Block 3 (Decimals and percentages) Step 3 teaching slides, worksheet, TA pre-teach,
answers, true or false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: hundred squares
(1 whole, shaded down the columns so the tenths show), place value charts (ones, tenths, hundredths) with the
decimal point on the line, and a number line from 0 to 1 in tenths. CCSS test gap (gaps_by_lesson.md, NF test Q11):
convert decimals to fractions (0.04, 0.39) and fractions to decimals (7/10, 52/100), in You Do and Exit."""
from defs._yb39 import (BOX, SFB, big, fr, vis, NC, hgrid, grids, pvd, fline, row, choices, mc, tf_rows, done, guide, C, Wb,
                        DG_T, PV_T, NL_T)
from defs._yb05 import rect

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
        C("3/5 + 4/5 =", "7/5 = 1 2/5", "Fractions", "last month"),
        Wb(f'Find the area.{vis(rect("8 cm", "6 cm"))}{big(f"{BOX} cm²")}', "48 cm²", "A rectangle is 8 cm by 6 cm. Find the area.", "Area", "last term"),
    ],
    prereq=[
        dict(q=f'Write 4/10 as a decimal. Circle.{choices(["0.4", "4.10", "0.04"])}', a="0.4", slide="4/10 as a decimal: 0.4, 4.10 or 0.04?"),
        dict(q=f'1 whole is how many hundredths?{big(f"{BOX} hundredths")}', a="100", slide="1 whole = ___ hundredths"),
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
        dict(stars=3, prompt="Partition 4.27.",
             work=fr(f"{BOX} ones") + fr(f"{BOX} tenths") + fr(f"{BOX} hundredths"), a="4 ones, 2 tenths and 7 hundredths"),
    ],
    exit=[
        dict(wide=True, prompt="Write 3/100 as a decimal. Write 0.06 as a fraction.", work=big(f"3/100 = {BOX}") + big(f"0.06 = {SFB}"), a="0.03 and 6/100"),
        dict(wide=True, prompt="Write 2 55/100 as a decimal.", work=big(f"2 55/100 = {BOX}"), a="2.55"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 3 · Equivalent fractions and decimals (hundredths)"
L["guide_url"] = "https://drive.google.com/file/d/1Ti3X5wAlSuaZYszkmb8dyIYfcV3vWg5W/view"
L["guide"] = guide(
    one="A hundredths fraction is the same number as a 2-place decimal: “___ hundredths is ___ over 100, which is the decimal 0.___.” 1 square of the hundred square = 1/100 = 0.01; 1 column = 10/100 = 0.1.",
    dnm="7 hundredths is 0.07, not 0.7: hundredths need 2 places, with a 0 in the tenths place if there are no tenths.",
    model="The hundred square (1 whole) linked to a place value chart (ones, tenths, hundredths).",
    avoid="Dropping the 0 in the tenths place. Treating the hundred square as tenths. Saying “point seven” for 0.07 in steps: say “7 hundredths”.",
    rotate="multiply facts (fluency), factors (last term), adding fractions (last month), area (last term)",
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
    dict(intro="In this problem we partition 4.27.", point="4.27 = 4 ones, 2 tenths and 7 hundredths = 4 + 0.2 + 0.07.",
         steps=["1. Write each digit in the chart.", "2. 4 ones.", "3. 2 tenths.", "4. 7 hundredths."], tell="“One digit in each place.”",
         ell="Point to each place and say its name.", tier2="Place value counters.", watch="Writing 27 hundredths. Response: “Each place gets its own digit.”", reveals="Reads the place of each digit.", tools=[PV_T("4.27", D3)]),
]): p["g"] = g
for p, g in zip(L["exit"], [
    dict(intro="In this problem we convert both ways.", point="3/100 = 0.03 and 0.06 = 6/100.", ell="Read the task aloud once.",
         tier2="No grid. No prompting.", watch="0.3 or 6/10. Note who drops the tenths 0.", reveals="Converts fraction to decimal both ways.", tools=[DG_T(3)]),
    dict(intro="In this problem we write a mixed number as a decimal.", point="2 wholes and 55 hundredths: 2.55.", ell="Read the task aloud once.",
         tier2="No prompting.", watch="255 or 2.055. Note it.", reveals="Handles numbers greater than 1.", tools=[PV_T("2.55", D3)]),
]): p["g"] = g

done(L, ["multiply facts", "factors", "add fractions", "area"],
     "Read the boxes aloud. Have a multiplication chart, fraction strips and squared paper.",
     dict(intro="In this lesson we will write hundredths 2 ways: as a fraction and as a decimal.",
          point="The hundred square is 1 whole. Each square is 1/100 = 0.01 and each column is 10/100 = 0.1, so the fraction and the decimal show the same shaded amount.",
          ell="Pre-teach 3 words: hundredths (point to one square), tenths (one column), decimal point (tap the dot).",
          student="“___ hundredths is ___ over 100, which is the decimal 0.___.” Choral, partner, alone.",
          tier2="Shade a hundred square and fill a place value chart side by side before writing the decimal.",
          watch="Students who write 0.7 for 7 hundredths. Response: “Hundredths need 2 places. Put 0 in the tenths.”"))
