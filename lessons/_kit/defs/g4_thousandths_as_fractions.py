"""G4 · Thousandths as fractions (G4 W18).
Sources: WRM Year 5 Spring Block 3 (Decimals and percentages) Step 5 worksheet, TA pre-teach, answers, true or false,
lesson notes and its Guide D teaching guide (Curriculum Hub; the teaching slides did not convert, the guide and the
lesson notes give the slide sequence). Pictures are redrawn (defs/_yb39.py): a thousandths grid (10 columns =
tenths, 10 boxes in a column = hundredths, 10 slivers in a box = thousandths) and a place value chart of tenths,
hundredths and thousandths with counters labeled as stacked fractions. Guide D: stay in fraction form (decimals for
thousandths are the next step)."""
from defs._yb39 import (BOX, SFB, big, fr, vis, NC, hgrid, kgrid, pvd, row, choices, mc, tf_rows, done, guide, C, Wb, DG_T, PV_T)

FD = lambda d: f'<span class="sfrac fbox"><span class="fn">{BOX}</span><span class="fd">{d}</span></span>'
K = lambda n: kgrid(n, cell=30)
TH = ["t", "h", "th"]
PV = lambda a, b, c: pvd(TH, [a, b, c], frac=True, cw=150, r=20)
PART = f"{FD(10)} + {FD(100)} + {FD(1000)}"
PT = lambda d: PV_T(d, ("O", "t", "h", "th"))

L = dict(
    id="G4_Thousandths_as_fractions", warm_h=30, check_h=48,
    tools=["pvchart", "decimalgrid", "fractionbar"],
    grade="Grade 4",
    title="Thousandths as fractions",
    ican="I can read, write and partition thousandths as fractions.",
    ccss="4.NF.C.6, 5.NBT.A.3",
    wrm="WRM Year 5 · Spring Block 3 · Step 5",
    student_intro="In this lesson we will split 1 whole into 1,000 equal parts. Each part is 1 thousandth.",
    warm4=[
        C("7 × 7 =", "49", "Multiply", "fluency"),
        Wb(f'Round 46,382 to the nearest 1,000.{big(BOX)}', "46,000", "Round 46,382 to the nearest 1,000.", "Place value", "last term"),
        C("2 3/5 − 1 1/5 =", "1 2/5", "Fractions", "last month"),
        Wb(f'Is 48 a multiple of 6? Circle.{choices(["Yes", "No"])}', "Yes (6 × 8 = 48)", "Is 48 a multiple of 6?", "Multiples", "last term"),
    ],
    prereq=[
        dict(q=f'10 hundredths = ? Circle.{choices(["1 tenth", "10 tenths", "1 whole"])}', a="1 tenth", slide="10 hundredths = 1 tenth, 10 tenths or 1 whole?"),
        dict(q=f'Which is greater? Circle.{choices(["3/10", "3/100"])}', a="3/10", slide="Which is greater: 3/10 or 3/100?"),
        dict(q=f'Complete.{big(f"1/10 = {FD(100)}")}', a="10/100", slide="1/10 = ___ hundredths"),
    ],
    intro=dict(
        vocab=[("thousandths", "1 whole split into 1,000 equal parts"), ("partition", "split into tenths, hundredths and thousandths"),
               ("equivalent", "worth the same: 1/100 = 10/1000")],
        svg=row(K(143), PV(1, 4, 3), gap=30),
        rule="1 whole = 1,000 thousandths. 10 thousandths make 1 hundredth. 10 hundredths make 1 tenth.",
        stem="___ thousandths = ___ tenths + ___ hundredths + ___ thousandths.",
    ),
    ido=[
        dict(prompt="The grid is 1 whole. What fraction is shaded?", svg=K(6), work=big(SFB), a="6/1000",
             notes="SAY: “The whole is split into 1,000 equal parts. One thin part is 1/1000.” Count: 6. “6 parts out of 1,000: 6/1000.”"),
        dict(prompt="What fraction is shaded? Count columns, boxes, then thin parts.", svg=K(149), work=big(SFB), a="149/1000",
             notes="ASK: “Do we count all 149 parts?” (No.) “1 column is 100. 1 box is 10.” Count: 100, then 4 boxes: 140, then 9 thin parts: 149. “149/1000.”"),
        dict(prompt="Partition 143/1000.", svg=PV(1, 4, 3), work=big(f"143/1000 = {PART}"), a="1/10 + 4/100 + 3/1000",
             notes="SAY: “1 tenth counter, 4 hundredth counters, 3 thousandth counters.” “143/1000 = 1/10 + 4/100 + 3/1000.” Link: 1 tenth is 100 thousandths, 4 hundredths are 40 thousandths."),
    ],
    wedo=[
        dict(prompt="What fraction is shaded?", svg=K(22), work=big(SFB), a="22/1000",
             notes="Partners: “2 boxes is 20. And 2 thin parts: 22.” “22/1000.”"),
        dict(prompt="Write the fraction. Then partition it.", svg=PV(2, 0, 6), work=big(f"{SFB} = {PART}"), a="206/1000 = 2/10 + 0/100 + 6/1000",
             notes="ASK: “How many hundredths?” (0.) “206/1000 = 2/10 + 0/100 + 6/1000.” The 0 holds the hundredths place."),
        dict(prompt="Sam says, “9/1000 is greater than 1/100, because 9 is greater than 1.” Do you agree?",
             work=choices(["Agree", "Disagree"]) + big(f"1/100 = {FD(1000)}"), a="Disagree. 1/100 = 10/1000, and 10/1000 > 9/1000.",
             notes="ASK: “How many thousandths make 1 hundredth?” (10.) “So 1/100 = 10/1000. Compare 10 thousandths and 9 thousandths.” Sam compared numerators with different denominators."),
        dict(prompt="Partition 245/1000 another way. Complete.", work=big(f"245/1000 = 2/10 + 3/100 + {FD(1000)}"), a="15/1000",
             notes="SAY: “Exchange 1 hundredth for 10 thousandths.” 4 hundredths become 3 hundredths; 5 thousandths become 15 thousandths. Check: 200 + 30 + 15 = 245."),
    ],
    youdo=[
        dict(stars=1, prompt="What fraction is shaded?", svg=K(35), work=big(SFB), a="35/1000"),
        dict(stars=1, prompt="What fraction is shaded?", svg=K(310), work=big(SFB), a="310/1000"),
        dict(stars=1, prompt="Write the fraction. Then partition it.", svg=PV(3, 5, 2), work=big(f"{SFB} = {PART}"), a="352/1000 = 3/10 + 5/100 + 2/1000"),
        dict(stars=2, prompt="Partition.", work=big(f"685/1000 = {PART}"), a="6/10 + 8/100 + 5/1000"),
        dict(stars=2, prompt="Complete.", work=big(f"1/100 = {FD(1000)}") + big(f"3/10 = {FD(1000)}"), a="10/1000 and 300/1000"),
        dict(stars=2, prompt="Which is greater than 1/100? Circle.", work=mc(["9/1000", "15/1000", "1/1000", "5/1000"]), a="b) 15/1000 (1/100 = 10/1000)"),
        dict(stars=3, prompt="True or false? Circle.", work=tf_rows("4/10 = 400/1000", "7/1000 > 1/100"), a="True. False (1/100 = 10/1000 > 7/1000)."),
        dict(stars=3, prompt="Partition 136/1000 another way. Complete.", work=big(f"136/1000 = 1/10 + 2/100 + {FD(1000)}"), a="16/1000"),
    ],
    exit=[
        dict(wide=True, prompt="Partition 243/1000.", work=big(f"243/1000 = {PART}"), a="2/10 + 4/100 + 3/1000"),
        dict(wide=True, prompt="Which is greater: 1/100 or 7/1000? Circle. Then complete.", work=choices(["1/100", "7/1000"]) + big(f"1/100 = {FD(1000)}"),
             a="1/100, because 1/100 = 10/1000 and 10/1000 > 7/1000"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 5 · Thousandths as fractions"
L["guide_url"] = "https://drive.google.com/file/d/1by8IUzXZAgXulesC16mFKS93wynkYa4Z/view"
L["guide"] = guide(
    one="A thousandth is 1 of 1,000 equal parts of a whole, so a 3-digit numerator over 1000 partitions into tenths, hundredths and thousandths: “___ thousandths = ___ tenths + ___ hundredths + ___ thousandths.”",
    dnm="10 thousandths = 1 hundredth, so 1/100 = 10/1000 and 9/1000 is LESS than 1/100. Stay in fraction form: decimals for thousandths come next lesson.",
    model="The thousandths grid (column = tenth, box = hundredth, thin part = thousandth), then place value counters for tenths, hundredths and thousandths.",
    avoid="Writing decimals (0.006) in this lesson. Comparing numerators with different denominators. Counting every thin part.",
    rotate="multiply facts (fluency), rounding (last term), subtracting fractions (last month), multiples (last term)",
    checks=["10 hundredths = 1 tenth.", "3/10 is greater than 3/100.", "1/10 = 10/100."],
    gate="if 10 hundredths = 1 tenth is not secure, thousandths will not make sense: re-establish the hundred square first (TA pre-teach).",
    vocab=[("thousandths", "1 of 1,000 equal parts"), ("partition", "split into tenths, hundredths and thousandths"), ("equivalent", "worth the same")],
    words=["“The whole is split into 1,000 equal parts. What is one part worth?”", "“How many thousandths make one hundredth?” (10)",
           "“Do you need to count all 149 parts? What could you count instead?”", "“Partition it: how many tenths, hundredths and thousandths?”"],
    routine="Read it, model it on the chart, say the structure, write the partition, find a second way.",
    route=["6/1000 on the grid.", "149/1000: count a column (100), boxes (10), thin parts (1).", "143/1000 = 1/10 + 4/100 + 3/1000 with counters."],
    ido_watch=["<b>Counts all 149 parts one by one:</b> “One column is 100. One box is 10.”", "<b>Reads 1/1000 as a hundredth:</b> point to the thin part, then to a box."],
    talk="Partner A builds the number with counters, partner B writes the partition. Swap, then find a second partition.",
    wedo_watch=["<b>9/1000 > 1/100 (Sam):</b> “Change 1/100 to thousandths: 10/1000.”", "<b>Only one partition possible:</b> “Swap 1 hundredth for 10 thousandths.”"],
    stuck="Simpler numbers first (6/1000, 22/1000). Forced choice: “Is 1/100 the same as 10/1000?”",
    indep="Check every student's first ★ problem within 2 minutes. Thousandths grids and place value counters on the tables.",
    skip="Protect: read, shade and partition into tenths, hundredths and thousandths. Leave the non-standard partitions (★★★) until the standard one is secure.",
    exits=["243/1000 = 2/10 + 4/100 + 3/1000. Shows: the standard partition.", "1/100 > 7/1000 because 1/100 = 10/1000. Shows: compares by equivalence."],
    show="Sam says: “9/1000 is greater than 1/100.” “Agree? Prove it with equivalent fractions.” (1/100 = 10/1000 > 9/1000.)",
    stems="“___ parts out of 1,000 are shaded, so it is ___ thousandths.” “Ten thousandths equal one hundredth.” “1/100 is the same as 10/1000.”",
    support="Thousandths grids, a hundred square, a place value chart to thousandths, place value counters.",
)

for p, g in zip(L["prereq"], [
    dict(intro="In this problem we exchange hundredths.", point="10 hundredths make 1 tenth.", ell="Frame: “10 hundredths = 1 ___.”",
         tier2="Hundred square: 1 column = 10 squares.", watch="Circling 10 tenths. Response: “10 squares fill 1 column: 1 tenth.”",
         stuck="Gate: if this is not secure, run the TA pre-teach first.", tools=[DG_T(10)]),
    dict(intro="In this problem we compare tenths and hundredths.", point="3 tenths = 30 hundredths, so 3/10 is greater than 3/100.", ell="Frame: “___ is greater than ___.”",
         tier2="Shade 3 columns and 3 squares on a hundred square.", watch="Saying 3/100 (bigger denominator). Response: “Shade both. Which covers more?”", tools=[DG_T(30, 3)]),
    dict(intro="In this problem we write an equivalent fraction.", point="1 tenth is 10 hundredths: 1/10 = 10/100.", ell="Frame: “1/10 = ___ hundredths.”",
         tier2="Hundred square: shade 1 column.", watch="Writing 1/100. Response: “1 column has how many squares?”", tools=[DG_T(10)]),
]): p["g"] = g
for p, g in zip(L["ido"], [
    dict(intro="In this problem we read 6 thousandths.", point="The whole is 1,000 equal parts; 6 thin parts are 6/1000.",
         steps=["The grid is 1 whole: 1,000 parts.", "Count the thin parts: 6.", "Write 6/1000."],
         say="“What is one thin part worth?”", student="“6 parts out of 1,000 are shaded, so it is 6/1000.”",
         ell="Point to one thin part: “one thousandth.”", tier2="Zoom in on one box: 10 thin parts.", watch="Writing 6/100. Response: “Is it a box or a thin part?”",
         tools=[PT("0.006")]),
    dict(intro="In this problem we count 149 thousandths fast.", point="Use place value: a column is 100, a box is 10, a thin part is 1. So 100 + 40 + 9 = 149.",
         steps=["1 full column: 100.", "4 boxes: 40.", "9 thin parts: 9.", "149/1000."],
         say="“Do you need to count all 149 parts?”", student="“1 column is 100, 4 boxes are 40, and 9 more.”",
         ell="Frame: “___ columns, ___ boxes, ___ thin parts.”", tier2="Cover what is counted.", watch="Counting one by one. Response: “Count the column first.”",
         tools=[PT("0.149")]),
    dict(intro="In this problem we partition 143/1000.", point="1 tenth = 100 thousandths and 4 hundredths = 40 thousandths, so 143/1000 = 1/10 + 4/100 + 3/1000.",
         steps=["Count the counters in each column.", "1 tenth, 4 hundredths, 3 thousandths.", "Write the partition."],
         say="“How many tenths, hundredths and thousandths?”", student="“143/1000 = 1/10 + 4/100 + 3/1000.”",
         ell="Point to each column and say its name.", tier2="Real place value counters.", watch="Writing 143/10. Response: “Which column is each counter in?”",
         tools=[PT("0.143")]),
]): p["g"] = g
for p, g in zip(L["wedo"], [
    dict(intro="In this problem we read 22 thousandths.", point="2 boxes (20) and 2 thin parts: 22/1000.",
         steps=["Count boxes: 2 (20).", "Count thin parts: 2.", "22/1000."],
         ell="Partners say the stem.", tier2="Cover the rest of the grid.", watch="Writing 22/100. Response: “Thin parts are thousandths.”", tools=[PT("0.022")]),
    dict(intro="In this problem we write and partition 206/1000.", point="2 tenths, 0 hundredths, 6 thousandths: 206/1000.",
         steps=["Count each column: 2, 0, 6.", "Write 206/1000.", "2/10 + 0/100 + 6/1000."],
         ell="Frame: “There are ___ tenths.”", tier2="Real counters.", watch="Writing 26/1000. Response: “The 0 holds the hundredths.”", tools=[PT("0.206")]),
    dict(intro="In this problem we check Sam.", point="1/100 = 10/1000, so 1/100 is greater than 9/1000.",
         steps=["1 hundredth = 10 thousandths.", "Compare 10/1000 and 9/1000.", "Disagree."],
         ell="Frame: “I disagree because ___.”", tier2="Grid: shade 1 box and 9 thin parts.", watch="Agreeing. Response: “Is a box bigger than 9 thin parts?”", tools=[PT("0.01")]),
    dict(intro="In this problem we partition 245/1000 another way.", point="Exchange 1 hundredth for 10 thousandths: 3/100 and 15/1000.",
         steps=["Standard: 2/10 + 4/100 + 5/1000.", "Exchange 1 hundredth: 10 thousandths.", "3/100 and 15/1000."],
         ell="Frame: “I exchange 1 hundredth for 10 thousandths.”", tier2="Swap real counters.", watch="Writing 5. Response: “Add the 10 from the exchange.”", tools=[PT("0.245")]),
]): p["g"] = g
for p, g in zip(L["youdo"], [
    dict(intro="In this problem we read 35 thousandths.", point="3 boxes and 5 thin parts: 35/1000.",
         steps=["1. Count boxes: 3 (30).", "2. Count thin parts: 5.", "3. Write 35/1000."], tell="“Count boxes in 10s first.”",
         ell="Frame: “35 parts out of 1,000.”", tier2="Grid on the table.", watch="Writing 35/100. Response: “The whole is 1,000 parts.”", tools=[PT("0.035")]),
    dict(intro="In this problem we read 310 thousandths.", point="3 columns (300) and 1 box (10): 310/1000.",
         steps=["1. Columns: 3 (300).", "2. Boxes: 1 (10).", "3. 310/1000."], tell="“A column is 100 thousandths.”",
         ell="Frame: “___ columns and ___ box.”", tier2="Count 100, 200, 300, 310.", watch="Writing 31/1000. Response: “A column is 100.”", tools=[PT("0.31")]),
    dict(intro="In this problem we write and partition 352/1000.", point="3 tenths, 5 hundredths, 2 thousandths.",
         steps=["1. Count each column.", "2. 352/1000.", "3. 3/10 + 5/100 + 2/1000."], tell="“One digit for each column.”",
         ell="Point to each column.", tier2="Real counters.", watch="Writing 352/10. Response: “The whole is 1,000 parts.”", tools=[PT("0.352")]),
    dict(intro="In this problem we partition 685/1000.", point="6 hundred thousandths = 6 tenths; 8 tens of thousandths = 8 hundredths; 5 thousandths.",
         steps=["1. 600/1000 = 6/10.", "2. 80/1000 = 8/100.", "3. 5/1000."], tell="“Each digit tells one part.”",
         ell="Frame: “685/1000 = ___ tenths + ___ hundredths + ___ thousandths.”", tier2="Place value chart.", watch="Writing 68/10. Response: “One digit in each place.”", tools=[PT("0.685")]),
    dict(intro="In this problem we write equivalent fractions in thousandths.", point="1/100 = 10/1000 and 3/10 = 300/1000.",
         steps=["1. 1 hundredth = 10 thousandths.", "2. 1 tenth = 100 thousandths.", "3. 3 tenths = 300 thousandths."], tell="“× 10 for each place.”",
         ell="Frame: “1/100 = ___ thousandths.”", tier2="Grid: 1 box, 3 columns.", watch="Writing 30/1000. Response: “A column is 100 thousandths.”", tools=[PT("0.3")]),
    dict(intro="In this problem we find a fraction greater than 1/100.", point="1/100 = 10/1000, so only 15/1000 is greater.",
         steps=["1. 1/100 = 10/1000.", "2. Which numerator is more than 10?", "3. Circle b) 15/1000."], tell="“Change 1/100 to thousandths first.”",
         ell="Read the choices aloud.", tier2="Grid: shade 1 box.", watch="Circling 9/1000. Response: “Is 9 thousandths more than 10 thousandths?”", tools=[PT("0.015")]),
    dict(intro="In this problem we decide true or false.", point="4/10 = 400/1000 is true. 7/1000 is less than 1/100 (10/1000): false.",
         steps=["1. 4 tenths = 400 thousandths. True.", "2. 1/100 = 10/1000.", "3. 7 < 10, so false."], tell="“Change to thousandths, then compare.”",
         ell="Frame: “It is ___ because ___.”", tier2="Grids.", watch="True for 7/1000 > 1/100. Response: “Make the denominators the same.”", reveals="Compares by equivalence.", tools=[PT("0.4")]),
    dict(intro="In this problem we partition 136/1000 another way.", point="Exchange 1 hundredth: 2/100 and 16/1000.",
         steps=["1. Standard: 1/10 + 3/100 + 6/1000.", "2. Exchange 1 hundredth for 10 thousandths.", "3. 16/1000."], tell="“The total stays 136.”",
         ell="Frame: “I exchange ___.”", tier2="Swap real counters.", watch="Writing 6. Response: “Where did the exchanged 10 go?”", reveals="Non-standard partition.", tools=[PT("0.136")]),
]): p["g"] = g
for p, g in zip(L["exit"], [
    dict(intro="In this problem we partition 243/1000.", point="2/10 + 4/100 + 3/1000.", ell="Read the task aloud once.",
         tier2="No prompting.", watch="243/10 or digits in the wrong parts. Note it.", reveals="Standard partition.", tools=[PT("0.243")]),
    dict(intro="In this problem we compare 1/100 and 7/1000.", point="1/100 = 10/1000 > 7/1000.", ell="Read the task aloud once.",
         tier2="No prompting.", watch="Circling 7/1000. Note who compares numerators only.", reveals="Compares by equivalence.", tools=[PT("0.01")]),
]): p["g"] = g

done(L, ["multiply facts", "rounding", "subtract fractions", "multiples"],
     "Read the boxes aloud. Have a multiplication chart, a number line and fraction strips.",
     dict(intro="In this lesson we will split 1 whole into 1,000 equal parts. Each part is 1 thousandth.",
          point="Each place is 10 times the next: 10 thousandths make 1 hundredth, 10 hundredths make 1 tenth. That is why 143/1000 = 1/10 + 4/100 + 3/1000.",
          ell="Pre-teach 3 words with the grid: thousandths (one thin part), partition (split hands), equivalent (same value).",
          student="“___ thousandths = ___ tenths + ___ hundredths + ___ thousandths.” Choral, partner, alone.",
          tier2="Place value counters on a chart to thousandths, the grid beside it. Start with small numbers (6/1000, 22/1000).",
          watch="Students who think 9/1000 > 1/100. Response: “Change 1/100 to thousandths: 10/1000.”"))

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False
