"""Grade 4 · Add decimals with the same number of decimal places.
Sources: WRM Y5 Summer Block 3 (Decimals) Step 4 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Line up the decimal points (tenths under tenths, hundredths under hundredths), add the
smallest place first, and exchange 10 of one place for 1 of the next (10 hundredths = 1 tenth, 10 tenths = 1 one). The
point in the answer sits straight under the other points. Biggest error: lining up the last digits like whole numbers.
Pictures are our own: place value column charts with the decimal points lined up, a rectangle for perimeter.
Test formats: column addition, multiple choice, "circle all that apply", True / False with "Explain", &lt; &gt; =,
a multi-step problem with its own working grid. Money as QR 5.75. Year build yb68."""
from defs._yb68_dec import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, cq, col,
                            rectangle, PVC, PVC3, PVT)

WARM4 = [
    calc("9 × 6 =", "54", "Multiplication facts", "fluency"),
    calc("632 − 258 =", "374", "Subtraction", "last term"),
    Wm(wq("Round 367 to the nearest 10.") + fr("{B}"), "370", "Round 367 to the nearest 10.", "Rounding", "earlier grade"),
    Wm(wq("A rectangle is 8 cm long and 6 cm wide. Find the area.") + fr("Area = {B} cm²"), "48 cm²",
       "A rectangle is 8 cm long and 6 cm wide. Find the area.", "Area", "last term"),
]

L = dict(
    id="G4_Add_decimals_with_the_same_number_of_decimal_places", warm_h=30, check_h=46,
    tools=["pvchart", "counters", "grid", "decimalgrid"],
    grade="Grade 4",
    title="Add decimals with the same number of decimal places",
    ican="I can add decimals in columns. I line up the decimal points.",
    ccss="4.NBT.B.4, 5.NBT.B.7",
    wrm="WRM Year 5 · Summer Block 3 · Step 4",
    prereq=[
        calc("457 + 286 =", "743", "Column addition", "check"),
        dict(q=wq("What is the 4 in 1.45 worth? Circle it.") + mc(["4", "0.4", "0.04"]), a="b) 0.4 (4 tenths)",
             slide="What is the 4 in 1.45 worth: 4, 0.4 or 0.04?"),
        dict(q=wq("How many tenths do 10 hundredths make?") + fr("{B}"), a="1 tenth", slide="10 hundredths = ___ tenth"),
    ],
    intro=dict(
        vocab=[("tenths", "1 of 10 equal parts: 0.1"), ("hundredths", "1 of 100 equal parts: 0.01"),
               ("exchange", "swap 10 for 1 of the next place")],
        svg=col("0.85", "0.26", "1.11", carries={-1: "1", 0: "1"}),
        rule="Line up the decimal points. Add the hundredths first. 5 + 6 = 11 hundredths: exchange 10 hundredths for 1 tenth. The point in the answer goes under the points.",
        stem="___ hundredths + ___ hundredths = ___ hundredths. 10 hundredths = 1 tenth.",
    ),
    ido=[
        dict(prompt="Add. Line up the decimal points.", svg=col("4.45", "3.21"), work=fr("4.45 + 3.21 = {B}"), a="7.66",
             notes="Points under points. Hundredths: 5 + 1 = 6. Tenths: 4 + 2 = 6. Ones: 4 + 3 = 7. No exchange: 7.66."),
        dict(prompt="Add. Exchange when a place has 10 or more.", svg=col("0.85", "0.26"), work=fr("0.85 + 0.26 = {B}"), a="1.11",
             notes="5 + 6 = 11 hundredths: write 1, exchange 10 for 1 tenth. 8 + 2 + 1 = 11 tenths: write 1, exchange 10 for 1 one. 1.11."),
        dict(prompt="Add. Exchange when a place has 10 or more.", svg=col("7.75", "2.46", span=(1, -2)), work=fr("7.75 + 2.46 = {B}"), a="10.21",
             notes="5 + 6 = 11 hundredths: exchange. 7 + 4 + 1 = 12 tenths: exchange. 7 + 2 + 1 = 10 ones: write 0, exchange 1 ten. 10.21."),
    ],
    wedo=[
        dict(prompt="Add. Line up the decimal points.", svg=col("5.67", "2.58"), work=fr("5.67 + 2.58 = {B}"), a="8.25"),
        dict(prompt="Add. Line up the decimal points.", svg=col("8.95", "4.43", span=(1, -2)), work=fr("8.95 + 4.43 = {B}"), a="13.38"),
        dict(prompt="Write &lt;, &gt; or =.", work=frs("0.64 + 4.79 {B} 5.01 + 0.23"), a="&gt; (5.43 &gt; 5.24)", multistep=True),
        dict(prompt="A book costs QR 5.75. A game costs QR 11.20. Find the total cost.", svg=col("5.75", "11.20", span=(1, -2)),
             work=fr("QR {B}"), a="QR 16.95"),
    ],
    youdo=[
        dict(stars=1, prompt="Add. Line up the decimal points.", svg=col("5.3", "2.5"), work=fr("5.3 + 2.5 = {B}"), a="7.8"),
        dict(stars=1, prompt="Add. Line up the decimal points.", svg=col("6.03", "3.91"), work=fr("6.03 + 3.91 = {B}"), a="9.94"),
        dict(stars=1, prompt="Add. Exchange when you need to.", svg=col("2.37", "1.46"), work=fr("2.37 + 1.46 = {B}"), a="3.83"),
        cq("Use the column method.", "6.37 + 6.26 =", "12.63", stars=2),
        cq("Use the column method.", "3.14 + 5.78 =", "8.92", stars=2),
        dict(stars=2, prompt="Circle all the additions that make 5.5.", work=choices(["2.25 + 3.25", "1.9 + 3.6", "4.45 + 1.15", "2.8 + 2.8"]),
             a="2.25 + 3.25 and 1.9 + 3.6"),
        dict(stars=3, prompt="Find the perimeter of the rectangle.", svg=rectangle("4.5 cm", "9.3 cm"), work=fr("Perimeter = {B} cm"),
             a="27.6 cm (4.5 + 9.3 + 4.5 + 9.3)", multistep=True),
        dict(stars=3, prompt="Talal says: “1.62 + 1.18 cannot be 2.8. The answer must have 2 decimal places.” Circle True or False. Explain.",
             work=TF + fr("1.62 + 1.18 = {B}"), a="False. 1.62 + 1.18 = 2.80, and 2.80 = 2.8."),
    ],
    exit=[
        dict(wide=True, prompt="Add. Use the column method.", svg=col("4.45", "3.78"), work=fr("4.45 + 3.78 = {B}"), a="8.23"),
        dict(wide=True, prompt="Is it true? Circle True or False.", work=big("2.43 + 1.42 = 3.85") + TF, a="True (3 ones, 8 tenths, 5 hundredths)"),
    ],
)
L["student_intro"] = "In this lesson we will add decimals in columns. We line up the decimal points and exchange 10 for 1."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, base 10 for box 2, a number line from 360 to 370 for box 3 and squared paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 3 · Step 4 · Add decimals with the same number of decimal places"
L["guide_url"] = "https://drive.google.com/file/d/1cP8ECwh3ETWOuZkCLT8obniNZKD4eBz-/view"
L["guide"] = guide(
    one="We add decimals by lining up the decimal points, adding the smallest place first and exchanging at 10: “___ hundredths + ___ hundredths = ___ hundredths; 10 hundredths = 1 tenth.”",
    dnm="Points under points: tenths under tenths, hundredths under hundredths. Exchange when a place has 10 or more. The point in the answer drops straight down.",
    model="Place value chart (ones, tenths, hundredths) with counters (1, 0.1, 0.01), side by side with the column method.",
    avoid="Lining up the last digits like whole numbers; numbers with different numbers of decimal places (a later step).",
    strands=["multiplication facts (fluency)", "subtraction (last term)", "rounding (earlier grade)", "area (last term)"],
    checks=["457 + 286 = 743 (2 exchanges).", "The 4 in 1.45 is 4 tenths: 0.4.", "10 hundredths = 1 tenth."],
    gate="if exchange in whole-number column addition is not secure, stay there first. Then add 1.52 + 2.16 (no exchange) on a place value chart.",
    vocab=[("tenths", "1 of 10 equal parts: 0.1"), ("hundredths", "1 of 100 equal parts: 0.01"), ("exchange", "swap 10 for 1 of the next place")],
    words=["“Line up the decimal points: tenths under tenths.”", "“Which place has the smallest value? Start there.”",
           "“Is it 10 or more? Then we exchange.”", "“Where does the point go in the answer? Why?”"],
    routine="Read it. Line up the points. Add the smallest place. 10 or more? Exchange. Next place. Drop the point straight down. Check.",
    route=["Build both numbers with counters in the chart.", "Add the hundredths first.", "10 or more: exchange 10 for 1 tenth; write the 1 under the next place.",
           "Repeat for tenths and ones.", "Match each step to the column method.", "Only then the column method alone, compare and word problems."],
    ido_watch=["<b>Writes 11 in one place:</b> “Only 1 digit fits. 10 hundredths make 1 tenth: exchange.”",
               "<b>Forgets the exchanged 1:</b> “Write it under the next place first, then add it.”"],
    talk="Partner A says the hundredths sum and “exchange” or “no exchange”. Partner B writes it in the column. Swap for tenths.",
    wedo_watch=["<b>Compares before adding:</b> “Find each total first, then compare.”", "<b>Puts 11.20 under 5.75 by the last digit:</b> “Line up the points.”"],
    stuck="Give place value counters. Build both numbers, put them together in each place, exchange 10 for 1, then read the total.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. The perimeter problem has a grid to work on.",
    skip="Protect: line up the points, add the smallest place first, exchange. Leave the perimeter (★★★ 7) and Talal (★★★ 8) until 2 places are secure.",
    exits=["8.23 (2 exchanges).", "True: 3.85."],
    show="Show Talal's work with QR 11.20 lined up by its last digit under QR 5.75. “What is the mistake? Line it up and add.” QR 16.95.",
    stems="“I start with the hundredths.” “10 hundredths make 1 tenth, so I exchange.” “The point goes under the other points.”",
    support="Place value chart and counters (1, 0.1, 0.01), squared paper, a hundred square, a cover-up card.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: tenths, hundredths and exchange.",
                      point="We add each place: hundredths with hundredths, tenths with tenths. 11 hundredths is 1 tenth and 1 hundredth, so we exchange 10 hundredths for 1 tenth. That is why the points must line up.",
                      ell="Show 10 hundredth counters, then swap them for 1 tenth counter: “exchange”. Students echo: “10 hundredths make 1 tenth.”",
                      student="“5 hundredths + 6 hundredths = 11 hundredths. I exchange 10 hundredths for 1 tenth.” Choral, partner, alone.",
                      tier2="Build 0.85 and 0.26 with counters. Push the hundredths together, count 11, swap 10 for 1 tenth.",
                      watch="Students who write 11 in the hundredths place. Response: “Only 1 digit fits. Exchange 10.”")

attach(L, {
    "prereq": [
        N("In this problem we add in columns.", "7 + 6 = 13 ones: exchange 10 ones for 1 ten. 5 + 8 + 1 = 14 tens: exchange. 4 + 2 + 1 = 7 hundreds.",
          ["Add the ones: 13, write 3.", "Add the tens: 14, write 4.", "Add the hundreds: 7."], "Frame: “I exchange 10 ones for 1 ten.”",
          "Base 10 blocks for 457 and 286.", "Writing 6,133 (no exchange). Response: “Only 1 digit fits in each place.”", tools=[{"k": "pvchart", "digits": 457}]),
        N("In this problem we find the value of a digit.", "The 4 is just after the point: the tenths place. 4 tenths = 0.4.", ["Find the point.", "The next place is tenths.", "4 tenths = 0.4."],
          "Frame: “The 4 is in the tenths. It is worth ___.”", "Place value chart: put 1.45 in it.", "Circling 4. Response: “Which place is it in?”", tools=[PVC(1.45)]),
        N("In this problem we exchange hundredths.", "10 hundredths fill 1 tenth: 10 small squares = 1 column of the hundred square.", ["Count 10 hundredths.", "They make 1 tenth."],
          "Frame: “10 hundredths = 1 tenth.”", "Hundred square: 10 small squares make 1 column.", "Writing 10. Response: “How many tenths do they make?”",
          tools=[{"k": "decimalgrid", "shaded": 10}]),
    ],
    "ido": [
        N("In this problem we add with no exchange.", "Each place on its own: 5 + 1 = 6 hundredths, 4 + 2 = 6 tenths, 4 + 3 = 7 ones: 7.66.",
          ["Line up the points.", "Add hundredths, tenths, ones.", "Drop the point down."], "Frame: “___ hundredths + ___ hundredths = ___ hundredths.”",
          "Counters in the chart for both numbers.", "Adding 4 + 1 (digits not in the same place). Response: “Hundredths with hundredths.”",
          say="“Which place has the smallest value? Start there.”", tools=[PVC(4.45)]),
        N("In this problem we exchange twice.", "11 hundredths = 1 tenth + 1 hundredth. 11 tenths = 1 one + 1 tenth. So 1.11.",
          ["5 + 6 = 11: write 1, exchange 1 tenth.", "8 + 2 + 1 = 11: write 1, exchange 1 one.", "0 + 0 + 1 = 1."], "Frame: “10 hundredths make 1 tenth, so I exchange.”",
          "Do it with counters: swap 10 hundredth counters for 1 tenth.", "Writing 0.1011. Response: “1 digit in each place. Exchange.”", tools=[PVC(0.85)]),
        N("In this problem we exchange into the tens.", "11 hundredths, 12 tenths, then 10 ones: 10 ones = 1 ten. 10.21.",
          ["Hundredths: 11, exchange.", "Tenths: 12, exchange.", "Ones: 10, write 0, exchange 1 ten."], "Frame: “10 ones make 1 ten.”",
          "Counters: show each exchange.", "Writing 9.21 (forgets the last exchange). Response: “Add the exchanged 1 too.”", tools=[PVT(7.75)]),
    ],
    "wedo": [
        N("In this problem we add with 1 exchange.", "7 + 8 = 15 hundredths: exchange. 6 + 5 + 1 = 12 tenths: exchange. 5 + 2 + 1 = 8. 8.25.",
          ["Hundredths first.", "Exchange 10.", "Add the exchanged 1."], "Frame: “I start with the hundredths.”",
          "Counters in the chart.", "Writing 7.125. Response: “1 digit in each place.”", tools=[PVC(5.67)]),
        N("In this problem we add across 10.", "5 + 3 = 8 hundredths. 9 + 4 = 13 tenths: exchange 1 one. 8 + 4 + 1 = 13 ones. 13.38.",
          ["Hundredths: 8.", "Tenths: 13, exchange.", "Ones: 13."], "Frame: “13 tenths = 1 one and 3 tenths.”",
          "Counters: 13 tenths, swap 10 for 1 one.", "Writing 12.38. Response: “Did you add the exchanged one?”", tools=[PVT(8.95)]),
        N("In this problem we compare 2 totals.", "0.64 + 4.79 = 5.43. 5.01 + 0.23 = 5.24. 5.43 is greater: &gt;.",
          ["1. Add the left side: 5.43.", "2. Add the right side: 5.24.", "3. Compare: &gt;."], "Frame: “___ is greater than ___.”",
          "Work each side on the grid in columns.", "Choosing &lt; because 5.01 starts bigger. Response: “Find both totals first.”"),
        N("In this problem we add money.", "QR 5.75 + QR 11.20: points lined up. 5 + 0 = 5, 7 + 2 = 9, 5 + 1 = 6, then 1 ten: QR 16.95.",
          ["Line up the points.", "Add each place.", "Write QR 16.95."], "Frame: “The total is QR ___.”",
          "Riyal notes and dirham coins: QR 5.75 and QR 11.20.", "Lining up the last digits (68.70). Response: “Points under points.”",
          tools=[{"k": "coins", "price": "QR 16.95"}]),
    ],
    "youdo": [
        N("In this problem we add tenths.", "3 + 5 = 8 tenths, 5 + 2 = 7 ones. 7.8.", ["Line up the points.", "Tenths: 3 + 5 = 8.", "Ones: 5 + 2 = 7."],
          "Frame: “___ tenths + ___ tenths = ___ tenths.”", "Counters in the chart.", "Writing 7.8 as 78. Response: “Drop the point down.”",
          tell="“Start with the smallest place.”", tools=[PVC(5.3)]),
        N("In this problem we add with no exchange.", "3 + 1 = 4 hundredths, 0 + 9 = 9 tenths, 6 + 3 = 9 ones: 9.94.", ["Hundredths, tenths, ones.", "Drop the point."],
          "Frame: “___ hundredths + ___ hundredths = ___ hundredths.”", "Counters in the chart.", "Writing 9.49 (mixes places). Response: “Keep each digit in its place.”",
          tell="“Points under points.”", tools=[PVC(6.03)]),
        N("In this problem we add with 1 exchange.", "7 + 6 = 13 hundredths: exchange 1 tenth. 3 + 4 + 1 = 8 tenths. 2 + 1 = 3. 3.83.",
          ["Hundredths: 13, write 3, exchange.", "Tenths: 3 + 4 + 1 = 8.", "Ones: 3."], "Frame: “13 hundredths = 1 tenth and 3 hundredths.”",
          "Counters: swap 10 hundredths for 1 tenth.", "Writing 3.713. Response: “Only 1 digit fits. Exchange.”",
          tell="“10 or more? Exchange.”", tools=[PVC(2.37)]),
        N("In this problem we use the column method on the grid.", "6.37 + 6.26: 13 hundredths, exchange; 6 tenths; 12 ones. 12.63.",
          ["Write 6.37, then 6.26 under it, points in 1 column.", "Add from the right.", "Drop the point down."], "Frame: “I exchange 10 hundredths for 1 tenth.”",
          "One digit in each grid square; the point on a line.", "Writing 12.513. Response: “1 digit in each place.”",
          tell="“1 digit in each square. Points in 1 column.”", tools=[{"k": "column", "op": "+", "a": "6.37", "b": "6.26"}, {"k": "grid", "cols": 6, "rows": 4}]),
        N("In this problem we add with 1 exchange on the grid.", "3.14 + 5.78: 4 + 8 = 12 hundredths, exchange 1 tenth. 1 + 7 + 1 = 9 tenths. 3 + 5 = 8. 8.92.",
          ["Line up the points.", "Hundredths: 12, write 2, exchange.", "Tenths: 1 + 7 + 1 = 9.", "Ones: 8. Write 8.92."], "Frame: “12 hundredths = 1 tenth and 2 hundredths.”",
          "Counters in the chart for 3.14 and 5.78.", "Writing 8.812 (no exchange). Response: “Only 1 digit fits. Exchange 10 hundredths.”",
          tell="“Start with the hundredths. 10 or more? Exchange.”", tools=[{"k": "column", "op": "+", "a": "3.14", "b": "5.78"}, PVC(3.14)]),
        N("In this problem we circle all that make 5.5.", "2.25 + 3.25 = 5.5. 1.9 + 3.6 = 5.5. 4.45 + 1.15 = 5.6. 2.8 + 2.8 = 5.6.",
          ["Add each one.", "Circle each total of 5.5.", "Check all 4."], "Frame: “___ + ___ = 5.5.”",
          "Work each one in columns on scrap paper.", "Circling only 1. Response: “Check every one. There can be more than 1.”",
          tell="“Check all 4. 5.50 = 5.5.”"),
        N("In this problem we find a perimeter.", "Perimeter = all 4 sides: 4.5 + 9.3 + 4.5 + 9.3. 9 + 18.6 = 27.6 cm.",
          ["1. 4.5 + 4.5 = 9.", "2. 9.3 + 9.3 = 18.6.", "3. 9 + 18.6 = 27.6 cm."], "Frame: “The perimeter is ___ cm.”",
          "Label all 4 sides first; point and count them.", "Writing 13.8 (2 sides only). Response: “How many sides does a rectangle have?”",
          tell="“Add all 4 sides.”", tools=[{"k": "column", "op": "+", "a": "9.3", "b": "9.3"}, {"k": "column", "op": "+", "a": "18.6", "b": "9.0"}]),
        N("In this problem we explain Talal's mistake.", "1.62 + 1.18 = 2.80: 10 hundredths became 1 tenth, so 0 hundredths are left. 2.80 = 2.8.",
          ["Add: 2.80.", "2.80 and 2.8 are equal.", "Circle False."], "Frame: “2.80 = 2.8 because there are 0 hundredths.”",
          "Hundred square: 80 hundredths fill 8 columns = 8 tenths.", "Circling True. Response: “Is 2.80 the same as 2.8?”",
          tell="“A 0 at the end does not change the value.”", tools=[PVC(2.8)]),
    ],
    "exit": [
        N("In this problem we add with 2 exchanges.", "13 hundredths, exchange; 12 tenths, exchange; 8 ones. 8.23.", ["Hundredths first.", "Exchange twice."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 7.1213 or 7.23. Note it.", reveals="Lines up, adds and exchanges."),
        N("In this problem we check an addition.", "2 + 1 = 3, 4 + 4 = 8, 3 + 2 = 5: 3.85. True.", ["Add each place.", "Compare with 3.85."],
          "Read the question aloud.", "Read aloud.", "Circling False with no reason. Note it.", reveals="Adds each place with no exchange."),
    ],
})


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = dict(getattr(g, "kw", {}) or {})
            if kw:
                kw.setdefault("tools", s["tools"]); kw["support"] = s
                p["guide"] = gd(**kw)
            else:
                p["guide"] = g + _gd0(support=s)


CA = lambda a, b: {"k": "column", "op": "+", "a": a, "b": b}
DG = lambda a, b: {"k": "decimalgrid", "shaded": a, "shaded2": b, "show": "hidden"}
_add_support(L, {
    "prereq": [
        _sup(["Build 457 and 286 with base 10.", "Ones: 13. Swap 10 ones for 1 ten.", "Tens: 14. Swap 10 tens for 1 hundred.", "Count: 7 hundreds, 4 tens, 3 ones."],
             ["Number line: 457, jump 200 to 657, jump 80 to 737, jump 6 to 743."],
             "“10 ones make 1 ten. 10 tens make 1 hundred.”", [CA(457, 286), {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 457}]),
        _sup(["Build 1.45 with place value counters: 1 one, 4 tenths, 5 hundredths.", "Point to the 4 tenth counters.", "4 tenths = 0.4."],
             ["Draw a chart: O | t | h. Write 1, 4, 5.", "The 4 is under t: tenths."],
             "“The place tells us the value. The 4 is 4 tenths.”", [PVC(1.45)]),
        _sup(["Lay 10 hundredth counters in a row.", "Swap them for 1 tenth counter.", "Same amount, 1 counter."],
             ["Shade 10 small squares on a hundred square.", "They fill 1 column: 1 tenth."],
             "“10 hundredths make 1 tenth.”", [{"k": "decimalgrid", "shaded": 10}]),
    ],
    "ido": [
        _sup(["Build 4.45 and 3.21 with counters in an O | t | h chart.", "Push each place together: 6 hundredths, 6 tenths, 7 ones.", "Read 7.66."],
             ["Write the 2 numbers with the points in 1 column.", "Color each place: ones blue, tenths red, hundredths green."],
             "“Hundredths with hundredths. Tenths with tenths.”", [PVC(4.45), CA("4.45", "3.21")]),
        _sup(["Build 0.85 and 0.26 with counters.", "11 hundredths: swap 10 for 1 tenth.", "11 tenths: swap 10 for 1 one. Read 1.11."],
             ["Hundred square: shade 85 in blue, then 26 in yellow.", "It fills 1 whole square and 11 more hundredths: 1.11."],
             "“When a place has 10, we exchange. Only 1 digit fits.”", [PVC(0.85), DG(85, 26), CA("0.85", "0.26")]),
        _sup(["Build 7.75 and 2.46 with counters in a T | O | t | h chart.", "Exchange 10 hundredths, then 10 tenths, then 10 ones.", "Read 10.21."],
             ["Number line: 7.75, jump 2 to 9.75, jump 0.4 to 10.15, jump 0.06 to 10.21."],
             "“10 ones make 1 ten, so the answer has a tens digit.”", [PVT(7.75), CA("7.75", "2.46")]),
    ],
    "wedo": [
        _sup(["Build 5.67 and 2.58 with counters.", "15 hundredths: exchange 10 for 1 tenth.", "12 tenths: exchange 10 for 1 one. Read 8.25."],
             ["Column method on squared paper.", "Write each exchanged 1 under the next place."],
             "“Start with the smallest place. Exchange at 10.”", [PVC(5.67), CA("5.67", "2.58")]),
        _sup(["Build 8.95 and 4.43 with counters.", "Hundredths: 8. Tenths: 13, exchange 1 one.", "Ones: 13. Read 13.38."],
             ["Number line: 8.95, jump 4 to 12.95, jump 0.4 to 13.35, jump 0.03 to 13.38."],
             "“13 tenths is 1 one and 3 tenths.”", [PVT(8.95), CA("8.95", "4.43")]),
        _sup(["Build each side with counters.", "Left: 0.64 + 4.79 = 5.43. Right: 5.01 + 0.23 = 5.24.", "Compare the tenths: 4 is more than 2."],
             ["Mark 5.24 and 5.43 on a number line from 5.2 to 5.5.", "5.43 is further right: greater."],
             "“Find both totals first. Then compare.”", [CA("0.64", "4.79"), CA("5.01", "0.23"),
                                                       {"k": "numberline", "from": 5.2, "to": 5.5, "step": 0.1, "decimals": 2, "marks": [5.24, 5.43]}]),
        _sup(["Make QR 5.75 and QR 11.20 with notes and coins.", "Put the riyals together: QR 16. Put the dirhams together: 95 dirhams.", "Total: QR 16.95."],
             ["Write the 2 prices with the points in 1 column.", "Add each place: QR 16.95."],
             "“Riyals with riyals, dirhams with dirhams. Points under points.”",
             [{"k": "coins", "bills": [10, 5, 1, 1], "coins": [0.5, 0.25, 0.25, 0.1, 0.05], "total": True}, CA("5.75", "11.20")]),
    ],
    "youdo": [
        _sup(["Build 5.3 and 2.5 with counters.", "Tenths: 3 + 5 = 8. Ones: 5 + 2 = 7.", "Read 7.8."],
             ["Number line: 5.3, jump 2 to 7.3, jump 0.5 to 7.8."],
             "“Tenths with tenths, ones with ones.”", [PVC(5.3), CA("5.3", "2.5")]),
        _sup(["Build 6.03 and 3.91 with counters.", "Hundredths 4, tenths 9, ones 9.", "Read 9.94."],
             ["Write the numbers with the points in 1 column.", "Add each column."],
             "“The 0 holds the tenths place in 6.03.”", [PVC(6.03), CA("6.03", "3.91")]),
        _sup(["Build 2.37 and 1.46 with counters.", "13 hundredths: swap 10 for 1 tenth.", "Read 3.83."],
             ["Hundred squares: shade 2.37, then 1.46 in a new color.", "Count: 3 wholes and 83 hundredths."],
             "“13 hundredths is 1 tenth and 3 hundredths.”", [PVC(2.37), CA("2.37", "1.46")]),
        _sup(["Build 6.37 and 6.26 with counters.", "13 hundredths: exchange 1 tenth. 6 tenths. 12 ones.", "Read 12.63."],
             ["Number line: 6.37, jump 6 to 12.37, jump 0.2 to 12.57, jump 0.06 to 12.63."],
             "“1 digit in each place.”", [PVC(6.37), CA("6.37", "6.26")]),
        _sup(["Build 3.14 and 5.78 with counters.", "12 hundredths: swap 10 for 1 tenth.", "Tenths 9, ones 8. Read 8.92."],
             ["Number line: 3.14, jump 5 to 8.14, jump 0.7 to 8.84, jump 0.08 to 8.92."],
             "“12 hundredths is 1 tenth and 2 hundredths.”", [PVC(3.14), CA("3.14", "5.78")]),
        _sup(["Build each pair with counters.", "Add and read the total.", "Keep the pairs that make 5 ones and 5 tenths."],
             ["Number line 5 to 6: mark 5.5.", "Mark each total: 5.5, 5.5, 5.6, 5.6."],
             "“5.50 and 5.5 are the same amount.”", [CA("2.25", "3.25"), CA("1.9", "3.6"), CA("4.45", "1.15"), CA("2.8", "2.8")]),
        _sup(["Cut 4 paper strips: 4.5, 9.3, 4.5 and 9.3 squares long.", "Lay them end to end round a rectangle.", "Add the 2 short, then the 2 long: 9 + 18.6 = 27.6."],
             ["Label all 4 sides of the rectangle.", "Bar model: 4 parts, 4.5, 9.3, 4.5, 9.3. Whole: 27.6."],
             "“Perimeter is the distance all the way around: 4 sides.”",
             [CA("9.3", "9.3"), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4.5, 9.3, 4.5, 9.3], "unit": "cm", "answer": 27.6}]),
        _sup(["Build 1.62 and 1.18 with counters.", "10 hundredths: swap for 1 tenth. 0 hundredths left.", "8 tenths: 2.80 is 2 ones and 8 tenths."],
             ["Hundred square: shade 80 hundredths: 8 full columns.", "8 columns = 8 tenths = 0.8."],
             "“2.80 = 2.8. The 0 hundredths does not change the value.”", [PVC(2.8), DG(62, 18)]),
    ],
    "exit": [
        _sup(["Build 4.45 and 3.78 with counters.", "13 hundredths: exchange. 12 tenths: exchange.", "Read 8.23."],
             ["Column method with each exchanged 1 written under the next place."],
             "“Exchange at 10, every place.”", [PVC(4.45), CA("4.45", "3.78")]),
        _sup(["Build 2.43 and 1.42 with counters.", "Hundredths 5, tenths 8, ones 3: 3.85."],
             ["Write it in columns and check each place."],
             "“Check each place. Then decide true or false.”", [PVC(2.43), CA("2.43", "1.42")]),
    ],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 9 × 6.", steps=["Find 10 × 6 = 60.", "Take away 1 six: 60 − 6.", "Write 54."],
       point="9 × 6 is 9 groups of 6. 10 sixes are 60, so 9 sixes are 6 less: 54.", ell="Frame: “9 groups of 6 is 54.”",
       tier2="Read the chart down the 6 column to row 9.", watch="Writing 56 or 63. Response: “10 sixes, then take 1 six.”",
       tools=[{"k": "multchart", "hit": [9, 6], "col": 6}],
       support=_sup(["Make 9 rows of 6 counters.", "Count in 6s: 6, 12, 18, ... 54."], ["Draw a 10 by 6 array. Cross out 1 row: 60 − 6 = 54."],
                    "“9 sixes is 1 six less than 10 sixes.”", [{"k": "array", "rows": 9, "cols": 6, "showTotal": True}])),
    gd(intro="In this box we subtract 632 − 258.", steps=["Ones: 2 − 8, exchange 1 ten: 12 − 8 = 4.", "Tens: 2 − 5, exchange 1 hundred: 12 − 5 = 7.", "Hundreds: 5 − 2 = 3. Write 374."],
       point="When the top digit is smaller, we exchange 1 from the next place: 1 ten = 10 ones.", ell="Frame: “632 − 258 = 374.”",
       tier2="Base 10: build 632 and take away 258.", watch="Writing 426 (took the smaller from the bigger). Response: “2 − 8: can we? Exchange.”",
       tools=[{"k": "column", "op": "-", "a": 632, "b": 258}],
       support=_sup(["Build 632 with base 10.", "Take 8 ones: swap 1 ten for 10 ones first.", "Take 5 tens: swap 1 hundred for 10 tens. Take 2 hundreds. 374 left."],
                    ["Number line: count on from 258 to 260 (2), to 300 (40), to 632 (332). 2 + 40 + 332 = 374."],
                    "“We exchange 1 ten for 10 ones.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 632},
                                                       {"k": "numberline", "from": 250, "to": 650, "step": 50, "open": True, "jumps": [[258, 260, "+2"], [260, 300, "+40"], [300, 632, "+332"]]}])),
    gd(intro="In this box we round 367 to the nearest 10.", steps=["Find the tens before and after: 360 and 370.", "The middle is 365. 367 is past it.", "Write 370."],
       point="367 is between 360 and 370. It is closer to 370, so it rounds to 370.", ell="Frame: “367 is closer to 370.”",
       tier2="Count the steps on the number line: 7 to 360, 3 to 370.", watch="Writing 360 or 400. Response: “Which ten is closer?”",
       tools=[{"k": "numberline", "from": 360, "to": 370, "step": 1, "labels": "all", "marks": [367]}],
       support=_sup(["Build 367: 3 hundreds, 6 tens, 7 ones.", "3 more ones make 370. 7 ones back make 360."], ["Number line 360 to 370. Mark 365 and 367."],
                    "“Closer to 370, so 367 rounds to 370.”", [{"k": "numberline", "from": 360, "to": 370, "step": 1, "labels": "all", "marks": [365, 367]}])),
    gd(intro="In this box we find the area of a rectangle.", steps=["Count the rows: 6. Count the columns: 8.", "Multiply: 8 × 6 = 48.", "Write 48 cm²."],
       point="Area counts the square centimeters inside. A rectangle is rows of squares: 6 rows of 8 is 48.", ell="Frame: “The area is 48 square centimeters.”",
       tier2="Draw it on squared paper and count rows.", watch="Writing 28 (the perimeter). Response: “Area is the squares inside.”",
       tools=[{"k": "array", "rows": 6, "cols": 8, "showTotal": True}],
       support=_sup(["Cover an 8 by 6 rectangle with square tiles.", "Count 1 row: 8. Count the rows: 6. 6 eights: 48."], ["Draw the rectangle on squared paper. Shade the rows."],
                    "“Area: how many squares cover it.”", [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "grid", "cols": 8, "rows": 6}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [9, 6], "col": 6}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "column", "op": "-", "a": 632, "b": 258}, {"k": "base10", "a": 632, "b": 258, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 632}],
        [{"k": "numberline", "from": 360, "to": 370, "step": 1, "labels": "all", "marks": [367]}, {"k": "pvchart", "digits": 367}],
        [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "multchart", "col": 8, "hit": [6, 8]}, {"k": "grid", "cols": 8, "rows": 6}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": 457}, {"k": "base10", "a": 457, "b": 286, "op": "+"}, {"k": "numberline", "from": 457, "to": 743, "open": True, "jumps": [[457, 743, "+286"]]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 1.45}, {"k": "zoomline", "n": "1.45", "from": 1, "to": 2, "levels": 2}],
        [{"k": "decimalgrid", "shaded": 10}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.1"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.1"]}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 4.45}, {"k": "base10", "a": "4.45", "b": "3.21", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "column", "op": "+", "a": "4.45", "b": "3.21"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 0.85}, {"k": "base10", "a": "0.85", "b": "0.26", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 85, "shaded2": 26, "show": "hidden"}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 7.75}, {"k": "base10", "a": "7.75", "b": "2.46", "op": "+", "whole": "flat", "cols": ["T", "O", "t", "h"]}, {"k": "column", "op": "+", "a": "7.75", "b": "2.46"}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 5.67}, {"k": "base10", "a": "5.67", "b": "2.58", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "column", "op": "+", "a": "5.67", "b": "2.58"}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 8.95}, {"k": "base10", "a": "8.95", "b": "4.43", "op": "+", "whole": "flat", "cols": ["T", "O", "t", "h"]}, {"k": "column", "op": "+", "a": "8.95", "b": "4.43"}],
        [{"k": "column", "op": "+", "a": "0.64", "b": "4.79"}, {"k": "pvchart", "digits": "5.24"}, {"k": "base10", "a": "0.64", "b": "4.79", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "coins", "price": "QR 16.95"}, {"k": "pvchart", "digits": "5.75"}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 2}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 5.3}, {"k": "base10", "a": "5.3", "b": "2.5", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "column", "op": "+", "a": "5.3", "b": "2.5"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 6.03}, {"k": "base10", "a": "6.03", "b": "3.91", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "column", "op": "+", "a": "6.03", "b": "3.91"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 2.37}, {"k": "base10", "a": "2.37", "b": "1.46", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "column", "op": "+", "a": "2.37", "b": "1.46"}],
        [{"k": "column", "op": "+", "a": "6.37", "b": "6.26"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 6.37}, {"k": "base10", "a": "6.37", "b": "6.26", "op": "+", "whole": "flat", "cols": ["T", "O", "t", "h"]}],
        [{"k": "column", "op": "+", "a": "3.14", "b": "5.78"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 3.14}, {"k": "base10", "a": "3.14", "b": "5.78", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "+", "a": "2.25", "b": "3.25"}, {"k": "pvchart", "digits": "2.25"}, {"k": "base10", "a": "2.25", "b": "3.25", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "+", "a": "9.3", "b": "9.3"}, {"k": "pvchart", "digits": "9.3"}, {"k": "base10", "a": "9.3", "b": "9.3", "op": "+", "whole": "flat", "cols": ["T", "O", "t", "h"]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 2.8}, {"k": "base10", "a": "1.62", "b": "1.18", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 62, "shaded2": 18, "show": "hidden"}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 4.45}, {"k": "base10", "a": "4.45", "b": "3.78", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "column", "op": "+", "a": "4.45", "b": "3.78"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 2.43}, {"k": "base10", "a": "2.43", "b": "1.42", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "column", "op": "+", "a": "2.43", "b": "1.42"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}),
        ([{"k": "base10", "a": 632, "b": 258, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 632}], {"k": "numberline", "from": 250, "to": 650, "step": 50, "open": True, "jumps": [[258, 260, "+2"], [260, 300, "+40"], [300, 632, "+332"]]}),
        ({"k": "numberline", "from": 360, "to": 370, "step": 1, "labels": "all", "marks": [365, 367]}, {"k": "numberline", "from": 360, "to": 370, "step": 1, "labels": "all", "marks": [365, 367]}),
        ({"k": "areatiles", "cols": 8, "rows": 6}, {"k": "grid", "cols": 8, "rows": 6}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 457, "b": 286, "op": "+"}, {"k": "pvchart", "digits": 457}], {"k": "numberline", "from": 457, "to": 743, "open": True, "jumps": [[457, 743, "+286"]]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": 1.45}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 1.45}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.1"}, {"k": "decimalgrid", "shaded": 10}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": 4.45}, {"k": "column", "op": "+", "a": "4.45", "b": "3.21"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": 0.85}, {"k": "decimalgrid", "shaded": 85, "shaded2": 26, "show": "hidden"}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 7.75}, [{"k": "zoomline", "n": "7.75", "from": 7, "to": 8, "levels": 2}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 7.75}]),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": 5.67}, {"k": "column", "op": "+", "a": "5.67", "b": "2.58"}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 8.95}, [{"k": "zoomline", "n": "8.95", "from": 8, "to": 9, "levels": 2}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 8.95}]),
        ({"k": "pvchart", "digits": "5.24"}, {"k": "numberline", "from": 5.2, "to": 5.5, "step": 0.1, "decimals": 2, "marks": [5.24, 5.43]}),
        ({"k": "coins", "bills": [10, 5, 1, 1], "coins": [0.5, 0.25, 0.25, 0.1, 0.05], "total": True}, {"k": "column", "op": "+", "a": "5.75", "b": "11.20"}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": 5.3}, [{"k": "zoomline", "n": "5.3", "from": 5, "to": 6, "levels": 1}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 5.3}]),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": 6.03}, {"k": "column", "op": "+", "a": "6.03", "b": "3.91"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": 2.37}, {"k": "column", "op": "+", "a": "2.37", "b": "1.46"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": 6.37}, [{"k": "zoomline", "n": "6.37", "from": 6, "to": 7, "levels": 2}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 6.37}]),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": 3.14}, [{"k": "zoomline", "n": "3.14", "from": 3, "to": 4, "levels": 2}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 3.14}]),
        ({"k": "pvchart", "digits": "2.25"}, {"k": "column", "op": "+", "a": "2.25", "b": "3.25"}),
        ({"k": "column", "op": "+", "a": "9.3", "b": "9.3"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4.5, 9.3, 4.5, 9.3], "unit": "cm", "answer": 27.6}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": 2.8}, {"k": "decimalgrid", "shaded": 62, "shaded2": 18, "show": "hidden"}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": 4.45}, {"k": "column", "op": "+", "a": "4.45", "b": "3.78"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": 2.43}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 2.43}),
    ],
})
# ---- end best tools ----
