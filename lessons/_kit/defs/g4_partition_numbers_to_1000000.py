"""G4 · Break apart numbers to 1,000,000.
Sources: WRM Y5 Autumn Block 1 (Place value) Step 8 teaching slides, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Split a number into the value of its digits (standard way to break apart: 21,067 = 20,000 + 1,000 + 60 + 7)
and in flexible ways by exchanging 1 in a column for 10 in the next (4,326 = 3,000 + 1,300 + 20 + 6). A digit's value
depends on its column. Show it in a part-whole model and add the parts back to the whole.
CCSS test type added (G4 NBT test Q3): write a 6-digit number in expanded form and in word form; write an expanded form
in standard form, in We Do, You Do and Exit. Also practised: multiple choice, True / False with Explain.
Pictures are our own: place value charts, part-whole models with wide boxes for big numbers. Year build yb77."""
from defs._yb77 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pvchart, pw, wb,
                        COLS5, COLS6)
from lessons import lines

C4 = ("Th", "H", "T", "O")
PV = lambda d, cols=COLS6: {"k": "pvchart", "cols": list(cols), "digits": str(d)}
B5, B6, B7 = wb(5), wb(6), wb(7)

WARM4 = [
    calc("7 × 8 =", "56", "Times tables", "fluency"),
    Wm(big("1,000 more than 256,301 is {B}."), "257,301", "1,000 more than 256,301 is ___", "Place value", "last week"),
    calc("520 − 300 =", "220", "Subtraction", "last term"),
    Wm(big("10,000 less than 64,309 is {B}."), "54,309", "10,000 less than 64,309 is ___", "Place value", "last week"),
]

L = dict(
    id="G4_Partition_numbers_to_1000000", warm_h=30, check_h=46,
    tools=["pvchart", "partwhole", "numberline"],
    grade="Grade 4",
    title="Break apart numbers to 1,000,000",
    ican="I can break apart numbers to 1,000,000 in different ways.",
    ccss="4.NBT.A.2",
    wrm="WRM Year 5 · Autumn Block 1 · Step 8",
    prereq=[
        dict(q=big(f"In 231,465 the 3 is worth {B6}."), a="30,000", slide="In 231,465, what is the 3 worth?"),
        dict(q=wq("Complete.", None, "700 + 80 + 9 = {B}"), a="789", slide="700 + 80 + 9 = ___"),
        dict(q=big(f"10 hundreds = {B5}"), a="1,000", slide="10 hundreds = ___"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("value", "what a digit is worth in its column"), ("exchange", "swap 1 in a column for 10 in the next")],
        svg=pvchart([21067], cols=COLS5),
        rule="Each digit has a value: 2 ten thousands = 20,000; 1 thousand = 1,000; 0 hundreds; 6 tens = 60; 7 ones = 7. 21,067 = 20,000 + 1,000 + 60 + 7.",
        stem="___ is equal to ___ ten thousands, ___ thousands, ___ hundreds, ___ tens and ___ ones.",
    ),
    ido=[
        dict(wide=True, prompt="Break apart 21,067.", svg=pvchart([21067], cols=COLS5), work=big("21,067 =") + frs(f"{B6} + {B5} +", f"{B5} + {wb(3)}"), a="20,000 + 1,000 + 60 + 7",
             notes="Read each column's value. 0 hundreds: no part for the hundreds."),
        dict(wide=True, prompt="Complete the part-whole model.", svg=pw(204539, [None] * 5, bw=136), work="", a="200,000, 4,000, 500, 30, 9",
             notes="Each part is one digit's value. 0 ten thousands: no part. Add the parts back: 204,539."),
        dict(wide=True, prompt="Exchange 1 thousand for 10 hundreds. Complete.", svg=pvchart([4326], cols=C4, hot="H"),
             work=big(f"4,326 = 3,000 + {B5} + 20 + 6"), a="1,300", notes="1 thousand = 10 hundreds. 3 hundreds + 10 hundreds = 13 hundreds = 1,300. Still 4,326."),
    ],
    wedo=[
        dict(wide=True, prompt="Write 134,923 in expanded form.", svg=pvchart([134923]), work=big("134,923 =") + frs(f"{B7} + {B6} + {B5} +", f"{B5} + {wb(3)} + {wb(2)}"),
             a="100,000 + 30,000 + 4,000 + 900 + 20 + 3", notes="This is an assessment question. One part for each digit, the value of that digit."),
        dict(wide=True, prompt="Write 134,923 in words.", work=frs(wb(14), "thousand,", wb(14)),
             a="one hundred thirty-four thousand, nine hundred twenty-three", notes="This is an assessment question. Read the thousands group, say “thousand”, then the last 3 digits."),
        dict(wide=True, prompt="Write the number in standard form.", work=big(f"80,000 + 2,000 + 100 + 60 + 3 = {B6}"), a="82,163",
             notes="This is an assessment question. Put each value in its column: 8 TTh, 2 Th, 1 H, 6 T, 3 O."),
        dict(wide=True, prompt="Aisha writes: 45,627 = 40 + 50,000 + 600 + 2 + 7,000. Circle True or False. Explain.", svg=pvchart([45627], cols=COLS5), work=TF + lines(1),
             a="False. 40,000 + 5,000 + 600 + 20 + 7", notes="Each digit's value depends on its column. The 4 is 40,000, not 40."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Complete.", work=big(f"52,318 = 50,000 + {B5} + 300 + {{B}} + 8"), a="2,000 and 10"),
        dict(stars=1, wide=True, prompt="Write the number in standard form.", work=big(f"600,000 + 40,000 + 5,000 + 200 + 7 = {B7}"), a="645,207"),
        dict(stars=1, prompt="Complete.", work=big(f"In 45,627 the 4 is worth {B6}."), a="40,000"),
        dict(stars=2, wide=True, prompt="Complete the part-whole model.", svg=pw(674000, [500000, None, 4000], bw=170), work="", a="170,000"),
        dict(stars=2, wide=True, prompt="Complete.", work=big("35,462 =") + big(f"30,000 + 4,000 + {B5}") + big("+ 60 + 2"), a="1,400"),
        dict(stars=2, wide=True, prompt="Write 408,056 in expanded form.", work=big("408,056 =") + frs(f"{B7} + {B5} +", f"{wb(3)} + {wb(2)}"), a="400,000 + 8,000 + 50 + 6"),
        dict(stars=3, wide=True, prompt="Which is equal to 63,205? Circle it.", work=mc(["60,000 + 3,000 + 200 + 5", "60,000 + 300 + 20 + 5", "6,000 + 3,000 + 200 + 5"]),
             a="a) 60,000 + 3,000 + 200 + 5"),
        dict(stars=3, wide=True, prompt="Write 26,045 in words.", work=frs(wb(12), "thousand,", wb(12)), a="twenty-six thousand, forty-five"),
    ],
    exit=[
        dict(wide=True, prompt="Break apart 438,390.", work=big("438,390 =") + frs(f"{B7} + {B6} + {B5} +", f"{wb(3)} + {wb(2)}"), a="400,000 + 30,000 + 8,000 + 300 + 90"),
        dict(wide=True, prompt="Write the number in standard form.", work=big(f"70,000 + 500 + 9 = {B6}"), a="70,509"),
    ],
)
L["student_intro"] = "In this lesson we will break apart numbers to 1,000,000. Each part is the value of a digit."
finish_warm(L, WARM4, "A multiplication chart for box 1; a place value chart for boxes 2 and 4; base 10 for box 3.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 8 · Break apart numbers to 1,000,000"
L["guide_url"] = ""
L["guide"] = guide(
    one="A number splits into the value of its digits, the standard way and flexible ways: “___ is equal to ___ thousands, ___ hundreds, ___ tens and ___ ones.”",
    dnm="each part is a digit's VALUE, not the digit: the 4 in 45,627 is 40,000. The same number has many correct ways to break apart: exchange 1 in a column for 10 in the next.",
    model="Place value counters in a chart (HTh TTh Th | H T O) feeding a part-whole model.",
    avoid="Only ever showing the standard way to break apart; adding face values; a written column method (that is the next block).",
    strands=["times tables (fluency)", "place value (last week)", "subtraction (last term)", "place value (last week)"],
    checks=["In 231,465 the 3 is worth 30,000.", "700 + 80 + 9 = 789.", "10 hundreds = 1,000."],
    gate="if a digit's value is not secure (the 3 in 231,465 read as 3), stay there with a place value chart before breaking apart.",
    vocab=[("partition", "split a number into parts"), ("value", "what a digit is worth in its column"), ("exchange", "swap 1 in a column for 10 in the next")],
    words=["“What is the value of this digit? Which column?”", "“Write the value of each part, then add them.”", "“Exchange 1 thousand for how many hundreds?”",
           "“Is this still equal to the whole?”"],
    routine="Read the value, write each part, say the stem, add back to the whole.",
    route=["Standard way to break apart of 21,067 (0 hundreds: no part).", "Part-whole model for 204,539.", "Exchange: 4,326 = 3,000 + 1,300 + 20 + 6.",
           "Expanded form, word form, standard form (assessment formats).", "Fix Aisha: values, not digits.", "Missing parts in different ways to break apart."],
    ido_watch=["<b>Writes 2 + 1 + 6 + 7:</b> “What is the 2 worth? Which column is it in?”", "<b>Writes a 0 part (0 + ...):</b> “0 hundreds: we can leave that part out.”"],
    talk="Partner A points to a digit. Partner B says its value: “The 3 is worth 30,000.” Then swap and build the expanded form together.",
    wedo_watch=["<b>Agrees with Aisha:</b> “The 4 is in the ten thousands. What is it worth?”", "<b>Writes 8,213 for 80,000 + 2,000 + ...:</b> “Put each value in its own column.”"],
    stuck="Start with a 4-digit number and one exchange. Ask: “Is this part 300 or 3,000?”",
    indep="Check every child's first ★ problem within 2 minutes. Charts on tables. Say the value aloud before writing it.",
    skip="Protect: standard way to break apart, the stem, one exchange, expanded and standard form. Leave word form and multiple choice (★★★) until secure.",
    exits=["438,390 = 400,000 + 30,000 + 8,000 + 300 + 90.", "70,000 + 500 + 9 = 70,509 (zeros held)."],
    show="Show 35,462 two ways (30,000 + 5,000 + 400 + 60 + 2 and 30,000 + 4,000 + 1,400 + 60 + 2). “Are these equal? How do you know?”",
    stems="“___ is equal to ___ thousands, ___ hundreds, ___ tens and ___ ones.” “The value of this digit is ___.” “It is still equal because the total is the same.”",
    support="Place value charts to HTh, place value counters, part-whole mats.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: break apart, value and exchange.",
                      point="A digit's column gives its value: the 2 in the ten thousands column is 2 ten thousands, 20,000. Adding every digit's value gives back the number.",
                      ell="Point to each column and say its value. Students echo: “2 ten thousands is 20,000.”",
                      student="“21,067 is equal to 2 ten thousands, 1 thousand, 0 hundreds, 6 tens and 7 ones.” Choral, partner, alone.",
                      tier2="Build 21,067 with counters; move each column into its own part box.",
                      watch="Children who write the digit, not its value. Response: “Which column? What is it worth?”")

attach(L, {
    "prereq": [
        N("In this problem we find a digit's value.", "The 3 is in the ten thousands: 30,000.", ["Find the column of the 3.", "Write 30,000."], "Frame: “The 3 is worth 30,000.”",
          "Place value chart.", "Writing 3 or 3,000. Response: “Which column?”", tools=[PV(231465)],
          stuck="Gate: if a digit's value is not secure, read digits off a chart before breaking apart."),
        N("In this problem we join the parts.", "7 hundreds, 8 tens, 9 ones: 789.", ["700: 7 in the hundreds.", "80: 8 in the tens.", "9 ones. Write 789."],
          "Frame: “700 + 80 + 9 = 789.”", "Counters in a chart.", "Writing 7,809. Response: “One digit per column.”", tools=[PV(789, C4)]),
        N("In this problem we exchange.", "10 hundreds make 1 thousand: 1,000.", ["10 × 100.", "Write 1,000."], "Frame: “10 hundreds make 1,000.”", "Swap 10 hundred counters for 1 thousand.",
          "Writing 100. Response: “10 hundreds.”", tools=[PV(1000, C4)]),
    ],
    "ido": [
        N("In this problem we break apart the standard way.", "Each column's digit gives one part, its value. The hundreds digit is 0, so there is no hundreds part.",
          ["Read TTh: 20,000.", "Th: 1,000.", "H: 0, no part.", "T: 60. O: 7."], "Frame: “21,067 is equal to 2 ten thousands, 1 thousand, 6 tens and 7 ones.”",
          "Counters: move each column into a part.", "Writing 2 + 1 + 6 + 7. Response: “What is the 2 worth?”", say="“Read each column's value.”", tools=[PV(21067, COLS5)]),
        N("In this problem we fill a part-whole model.", "The whole 204,539 splits into one part per non-zero digit: 200,000, 4,000, 500, 30, 9.",
          ["HTh: 200,000.", "TTh: 0, skip.", "Th: 4,000.", "H 500, T 30, O 9."], "Frame: “The parts are ___.”", "Write each value in the matching color.",
          "Writing 20,000 for the 2. Response: “Count the columns.”", tools=[PV(204539)]),
        N("In this problem we break apart flexibly.", "1 thousand exchanges for 10 hundreds, so 3 hundreds become 13 hundreds: 1,300. The total stays 4,326.",
          ["4,326 = 4,000 + 300 + 20 + 6.", "Take 1,000 from 4,000: 3,000.", "Add it to 300: 1,300.", "Check: still 4,326."],
          "Frame: “It is still equal because the total is the same.”", "Swap 1 thousand counter for 10 hundreds.", "Writing 300. Response: “Where did the 1,000 go?”", tools=[PV(4326, C4)]),
    ],
    "wedo": [
        N("In this problem we write expanded form. This is an assessment question.", "Expanded form adds the value of every digit: 100,000 + 30,000 + 4,000 + 900 + 20 + 3.",
          ["Read each column.", "Write each value.", "Join with +."], "Teach “expanded form” = the values added. Frame: “The 1 is worth 100,000.”", "Chart: one box per column.",
          "Writing 1 + 3 + 4 + .... Response: “What is each digit worth?”", tools=[PV(134923)]),
        N("In this problem we write word form. This is an assessment question.", "Read the first 3 digits and say “thousand”, then the last 3: one hundred thirty-four thousand, nine hundred twenty-three.",
          ["Cover the last 3 digits: 134.", "Say “one hundred thirty-four thousand”.", "Read 923.", "Write both parts."], "Word bank: hundred, thousand, thirty, twenty. Choral read.",
          "Give a word bank card with number words.", "Writing “one three four”. Response: “Read it as a number.”", tools=[PV(134923)]),
        N("In this problem we write standard form. This is an assessment question.", "Put each value in its column: 8 TTh, 2 Th, 1 H, 6 T, 3 O: 82,163.",
          ["80,000: 8 in TTh.", "2,000: 2 in Th.", "100, 60, 3.", "Read 82,163."], "Teach “standard form” = the number written with digits.", "Empty chart to fill.",
          "Writing 8,216,3 or 802,163. Response: “One digit per column.”", tools=[PV(82163, COLS5)]),
        N("In this problem we check Aisha.", "Aisha used the digits in the wrong columns: the 4 is 40,000 and the 2 is 20.", ["Find each digit's column.", "4: 40,000. 5: 5,000.", "Circle False."],
          "Frame: “Aisha is wrong because ___.”", "Chart with the digits.", "Agreeing with Aisha (the total is the same digits). Response: “Add her parts. Do you get 45,627?”",
          tools=[PV(45627, COLS5)]),
    ],
    "youdo": [
        N("In this problem we find missing parts.", "The 2 is 2,000; the 1 is 10.", ["Th: 2,000.", "T: 10."], "Frame: “The 2 is worth 2,000.”", "Place value chart.",
          "Writing 2 and 1. Response: “Value, not digit.”", tell="“Write the value of each digit.”", tools=[PV(52318, COLS5)]),
        N("In this problem we write standard form.", "6 HTh, 4 TTh, 5 Th, 2 H, 0 T, 7 O: 645,207.", ["Place each value.", "Put 0 in the tens.", "Write 645,207."],
          "Frame: “The number is 645,207.”", "Empty chart.", "Writing 64,527 (no 0). Response: “Which column is empty?”", tell="“An empty column needs a 0.”", tools=[PV(645207)]),
        N("In this problem we find a digit's value.", "The 4 is in the ten thousands: 40,000.", ["Find the column.", "Write 40,000."], "Frame: “The 4 is worth 40,000.”", "Chart.",
          "Writing 4,000. Response: “Count the columns.”", tell="“Count the columns from the right.”", tools=[PV(45627, COLS5)]),
        N("In this problem the parts are not standard.", "★★ 674,000 − 500,000 − 4,000 = 170,000. The missing part is 170,000, not 70,000.",
          ["Add the parts you know: 504,000.", "Find what is left: 170,000.", "Check: 500,000 + 170,000 + 4,000."], "Frame: “The missing part is ___.”", "Number line or counters.",
          "Writing 70,000. Response: “Add your parts. Do you get 674,000?”", tell="“Check: the parts add to the whole.”", tools=[PV(674000)]),
        N("In this problem we break apart flexibly.", "★★ 1 thousand moved to the hundreds: 400 + 1,000 = 1,400.", ["5,000 became 4,000.", "The 1,000 joins the hundreds: 1,400."],
          "Frame: “1 thousand is 10 hundreds.”", "Exchange counters.", "Writing 400. Response: “Add up your parts.”", tell="“The total must stay 35,462.”", tools=[PV(35462, COLS5)]),
        N("In this problem we write expanded form with zeros.", "★★ 0 ten thousands and 0 hundreds: no parts. 400,000 + 8,000 + 50 + 6.", ["HTh: 400,000.", "Th: 8,000.", "T: 50. O: 6."],
          "Frame: “There are 0 ten thousands.”", "Chart.", "Writing 40,000 for the 4. Response: “Count the columns.”", tell="“Skip the 0 columns.”", tools=[PV(408056)]),
        N("In this problem we choose the equal way to break apart.", "★★★ 63,205 = 6 TTh, 3 Th, 2 H, 0 T, 5 O: a).", ["Write 63,205's values.", "Match a).", "Check b) and c) are smaller."],
          "Frame: “a) is equal because ___.”", "Chart.", "Circling c). Response: “What is the 6 worth?”", tell="“Add each option.”", reveals="Matches expanded form. Skip if overloaded.",
          tools=[PV(63205, COLS5)]),
        N("In this problem we write word form.", "★★★ twenty-six thousand, forty-five.", ["Read 26, say “thousand”.", "Read 045: forty-five.", "Write it."],
          "Word bank card.", "Give a word bank.", "Writing “zero hundred”. Response: “0 hundreds: we do not say it.”", tell="“Say it aloud first.”",
          reveals="Writes number names. Skip if overloaded.", tools=[PV(26045, COLS5)]),
    ],
    "exit": [
        N("In this problem we break apart the standard way.", "400,000 + 30,000 + 8,000 + 300 + 90.", ["Read each column's value."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing digits. Note it.", reveals="Standard way to break apart and digit values."),
        N("In this problem we write standard form.", "7 TTh, 0 Th, 5 H, 0 T, 9 O: 70,509.", ["Place each value.", "Zeros in empty columns."], "Read the question aloud.", "Read aloud.",
          "Writing 7,509. Note it.", reveals="Holds zeros in standard form."),
    ],
})

# ---- 27 Nov QA (qw5 b05): visual / concrete support cards, warm-up notes and pre-loaded tools
from lessons import _gd as _gd0  # noqa: E402


def S(concrete, visual, say, tools, ideas=None, ptools=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas:
        d["ideas"] = ideas
    return (d, ptools)


def _sup(L, d):
    for sec, lst in d.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (s, pt) in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {})
            kw["support"] = s
            if pt is not None:
                kw["tools"] = pt
            p["guide"] = gd(**kw)

PWT = lambda w, parts: {"k": "partwhole", "whole": w, "parts": parts}
_sup(L, {
    "prereq": [
        S(["Write 231,465 on a mat, one digit per column.", "Put a counter on the 3. Name the column: ten thousands."], ["Write the value under each digit. The 3 is 30,000."],
          "“3 ten thousands are 30,000.”", [PV(231465)]),
        S(["Put 7 hundred, 8 ten and 9 one counters on a H T O chart.", "Read the chart."], ["Draw a part-whole model: 700, 80, 9 make 789."],
          "“Each part goes in its own column.”", [PWT(789, [700, 80, 9])]),
        S(["Put 10 hundred counters in the hundreds.", "Exchange them for 1 thousand counter."], ["Count in hundreds on a number line: 100, 200 ... 1,000."],
          "“10 hundreds make 1 thousand.”", [PV(1000, C4), {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}]),
    ],
    "ido": [
        S(["Build 21,067 with counters.", "Move each column into its own part box.", "The hundreds are empty: no part."], ["Draw a part-whole model: 20,000, 1,000, 60, 7."],
          "“Each part is a digit's value.”", [PV(21067, COLS5), PWT(21067, [20000, 1000, 60, 7])]),
        S(["Build 204,539 with counters.", "Move each column of counters into a part."], ["Write the value under each digit, skip the 0."],
          "“5 parts, one for each digit that is not 0.”", [PV(204539), PWT(204539, [200000, 4000, 500, 30, 9])]),
        S(["Build 4,326 with counters.", "Exchange 1 thousand counter for 10 hundred counters.", "Count the hundreds: 13."], ["Draw 2 part-whole models: 4,000 + 300 + 20 + 6 and 3,000 + 1,300 + 20 + 6."],
          "“We moved 1,000. The total is still 4,326.”", [PV(4326, C4), PWT(4326, [3000, 1300, 20, 6])]),
    ],
    "wedo": [
        S(["Build 134,923 with counters.", "Say each column's value as you point."], ["Write each value under the chart. Join them with +."],
          "“Expanded form adds every digit's value.”", [PV(134923), PWT(134923, [100000, 30000, 4000, 900, 20, 3])]),
        S(["Cover the last 3 digits with a card. Read “134 thousand”.", "Uncover. Read “923”."], ["Draw a line at the comma. Write the words for each group."],
          "“The comma tells us to say thousand.”", [PV(134923)]),
        S(["Put 8, 2, 1, 6, 3 counters in the TTh, Th, H, T, O columns.", "Read the chart."], ["Write each value in a chart, one digit per column."],
          "“One digit in each column.”", [PV(82163, COLS5), PWT(82163, [80000, 2000, 100, 60, 3])]),
        S(["Build Aisha's parts: 40 is 4 tens, 50,000 is 5 ten thousands.", "Build 45,627. Compare the two."], ["Add Aisha's parts: 57,642. Is it 45,627?"],
          "“The 4 is in the ten thousands, so it is 40,000.”", [PV(45627, COLS5), PV(57642, COLS5)]),
    ],
    "youdo": [
        S(["Build 52,318 with counters.", "Find the thousands and the tens counters."], ["Write each value under the chart."], "“2 thousands are 2,000. 1 ten is 10.”",
          [PV(52318, COLS5), PWT(52318, [50000, 2000, 300, 10, 8])]),
        S(["Put 6, 4, 5, 2, 0, 7 counters in the columns.", "No tens: write 0."], ["Write the digits in a chart."], "“An empty column needs a 0.”",
          [PV(645207), PWT(645207, [600000, 40000, 5000, 200, 7])]),
        S(["Write 45,627 on a mat.", "Point to the 4. Name the column."], ["Write the value under each digit."], "“The 4 is in the ten thousands: 40,000.”", [PV(45627, COLS5)]),
        S(["Build 674,000 with counters.", "Take away 500,000 and 4,000.", "Count what is left: 1 hundred thousand, 7 ten thousands."],
          ["Bar model: whole 674,000, parts 500,000, ?, 4,000."], "“The parts must add to the whole.”",
          [PWT(674000, [500000, "?", 4000]), {"k": "barmodel", "mode": "partwhole", "whole": 674000, "parts": [500000, "?", 4000], "answer": 170000}]),
        S(["Build 35,462. Exchange 1 thousand for 10 hundreds.", "Count the hundreds: 14."], ["Draw 2 part-whole models: standard and with 1,400."],
          "“We moved 1,000 into the hundreds.”", [PV(35462, COLS5), PWT(35462, [30000, 4000, 1400, 60, 2])]),
        S(["Build 408,056 with counters.", "Move each column into a part. Skip the empty columns."], ["Write the value under each digit."],
          "“0 ten thousands and 0 hundreds: no parts.”", [PV(408056), PWT(408056, [400000, 8000, 50, 6])]),
        S(["Build 63,205 with counters.", "Build each choice. Which one matches?"], ["Add each choice: a) 63,205, b) 60,325, c) 9,205."],
          "“Only a) gives the same number.”", [PV(63205, COLS5)]),
        S(["Cover the last 3 digits: read “26 thousand”.", "Uncover: read “045”, forty-five."], ["Draw a line at the comma. Write words for each group."],
          "“0 hundreds: we do not say hundred.”", [PV(26045, COLS5)]),
    ],
    "exit": [
        S(["Build 438,390 with counters.", "Move each column into a part."], ["Write the value under each digit."], "“Each part is a digit's value.”",
          [PV(438390), PWT(438390, [400000, 30000, 8000, 300, 90])], ptools=[PV(438390)]),
        S(["Put 7 counters in the ten thousands, 5 in the hundreds, 9 in the ones.", "Write 0 in the empty columns."], ["Write the digits in a chart."],
          "“Zeros hold the empty columns: 70,509.”", [PV(70509, COLS5)], ptools=[PV(70509, COLS5)]),
    ],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 7 × 8.", steps=["Think 7 × 4 = 28.", "Double it: 56.", "Write 56."],
         point="7 × 8 is 7 groups of 8; doubling 7 × 4 gives the same total.", ell="Frame: “7 times 8 is ___.”",
         tier2="Use the multiplication chart: row 7, column 8.", watch="Writing 54 or 63. Response: “Count in 8s 7 times.”",
         tools=[{"k": "multchart", "hit": [7, 8]}],
         support=dict(concrete=["Make 7 rows of 8 counters.", "Split into 2 halves of 7 × 4 = 28."], visual=["Draw a 7 by 8 array split after 4 columns."],
                      say="“28 and 28 make 56.”", tools=[{"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}])),
    _gd0(intro="In this box we find 1,000 more.", steps=["Find the thousands digit: 6.", "Add 1 thousand: 7.", "Write 257,301."],
         point="1,000 more changes only the thousands, because we add 1 thousand.", ell="Frame: “1,000 more than ___ is ___.”",
         tier2="Add 1 counter to the thousands on a chart.", watch="Changing the hundreds (256,401). Response: “Which place is 1,000?”",
         tools=[PV(256301)],
         support=dict(concrete=["Build 256,301 with counters.", "Add 1 thousand counter."], visual=["Number line 255,000 to 258,000. Jump 1,000."],
                      say="“Only the thousands change.”", tools=[PV(256301), {"k": "numberline", "from": 255000, "to": 258000, "step": 1000, "marks": [256301, 257301], "jumps": [[256301, 257301, "+ 1,000"]]}])),
    _gd0(intro="In this box we subtract 520 − 300.", steps=["Take 3 hundreds from 5 hundreds: 2 hundreds.", "Tens and ones stay: 20.", "Write 220."],
         point="Subtracting hundreds changes only the hundreds.", ell="Frame: “520 − 300 = ___.”",
         tier2="Build 520 with base 10 blocks. Take 3 flats.", watch="Writing 820 (added). Response: “Minus means take away.”",
         tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 520}],
         support=dict(concrete=["Build 520 with 5 flats and 2 rods.", "Take away 3 flats."], visual=["Number line: jump back 300 from 520 to 220."],
                      say="“5 hundreds take away 3 hundreds is 2 hundreds.”",
                      tools=[{"k": "numberline", "from": 200, "to": 550, "step": 50, "marks": [220, 520], "jumps": [[520, 220, "− 300"]]}])),
    _gd0(intro="In this box we find 10,000 less.", steps=["Find the ten thousands digit: 6.", "Take 1 ten thousand: 5.", "Write 54,309."],
         point="10,000 less changes only the ten thousands, because we take 1 ten thousand.", ell="Frame: “10,000 less than ___ is ___.”",
         tier2="Take 1 counter from the ten thousands on a chart.", watch="Writing 63,309. Response: “Which place is 10,000?”",
         tools=[PV(64309, COLS5)],
         support=dict(concrete=["Build 64,309 with counters.", "Take away 1 ten thousand counter."], visual=["Number line 50,000 to 70,000. Jump back 10,000."],
                      say="“Only the ten thousands change.”", tools=[PV(64309, COLS5)])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}, {"k": "column", "op": "x", "a": "7", "b": "8"}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "256301"}, {"k": "arrowcards", "n": 256301, "split": True}, {"k": "numberline", "from": 255000, "to": 258000, "step": 1000, "marks": [256301, 257301], "jumps": [[256301, 257301, "+ 1,000"]]}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 520}, {"k": "arrowcards", "n": 520, "split": True}, {"k": "numberline", "from": 200, "to": 550, "step": 50, "marks": [220, 520], "jumps": [[520, 220, "− 300"]]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "64309"}, {"k": "arrowcards", "n": 64309, "split": True}, {"k": "numberline", "from": 60000, "to": 70000, "step": 1000, "labels": "ends", "marks": [64309]}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "231465"}, {"k": "arrowcards", "n": 231465, "split": True}, {"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "ends", "marks": [231465]}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "789"}, {"k": "arrowcards", "n": 789, "split": True}, {"k": "partwhole", "whole": 789, "parts": [700, 80, 9]}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "1000"}, {"k": "arrowcards", "n": 1000, "split": True}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "21067"}, {"k": "arrowcards", "n": 21067, "split": True}, {"k": "partwhole", "whole": 21067, "parts": [20000, 1000, 60, 7]}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "204539"}, {"k": "arrowcards", "n": 204539, "split": True}, {"k": "partwhole", "whole": 204539, "parts": [200000, 4000, 500, 30, 9]}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4326"}, {"k": "arrowcards", "n": 4326, "split": True}, {"k": "partwhole", "whole": 4326, "parts": [3000, 1300, 20, 6]}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "134923"}, {"k": "arrowcards", "n": 134923, "split": True}, {"k": "partwhole", "whole": 134923, "parts": [100000, 30000, 4000, 900, 20, 3]}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "134923"}, {"k": "arrowcards", "n": 134923, "split": True}, {"k": "numberline", "from": 100000, "to": 200000, "step": 10000, "labels": "ends", "marks": [134923]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "82163"}, {"k": "arrowcards", "n": 82163, "split": True}, {"k": "partwhole", "whole": 82163, "parts": [80000, 2000, 100, 60, 3]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "45627"}, {"k": "arrowcards", "n": 45627, "split": True}, {"k": "partwhole", "whole": "?", "parts": [40, 50000], "answer": 50040}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "52318"}, {"k": "arrowcards", "n": 52318, "split": True}, {"k": "partwhole", "whole": 52318, "parts": [50000, 2000, 300, 10, 8]}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "645207"}, {"k": "arrowcards", "n": 645207, "split": True}, {"k": "partwhole", "whole": 645207, "parts": [600000, 40000, 5000, 200, 7]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "45627"}, {"k": "arrowcards", "n": 45627, "split": True}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [45627]}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "674000"}, {"k": "arrowcards", "n": 674000, "split": True}, {"k": "partwhole", "whole": 674000, "parts": [500000, "?", 4000]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "35462"}, {"k": "arrowcards", "n": 35462, "split": True}, {"k": "partwhole", "whole": 35462, "parts": [30000, 4000, 1400, 60, 2]}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "408056"}, {"k": "arrowcards", "n": 408056, "split": True}, {"k": "partwhole", "whole": 408056, "parts": [400000, 8000, 50, 6]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "63205"}, {"k": "arrowcards", "n": 63205, "split": True}, {"k": "numberline", "from": 60000, "to": 70000, "step": 1000, "labels": "ends", "marks": [63205]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "26045"}, {"k": "arrowcards", "n": 26045, "split": True}, {"k": "numberline", "from": 20000, "to": 30000, "step": 1000, "labels": "ends", "marks": [26045]}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "438390"}, {"k": "arrowcards", "n": 438390, "split": True}, {"k": "partwhole", "whole": 438390, "parts": [400000, 30000, 8000, 300, 90]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "70509"}, {"k": "arrowcards", "n": 70509, "split": True}, {"k": "numberline", "from": 70000, "to": 80000, "step": 1000, "labels": "ends", "marks": [70509]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "256301"}, {"k": "numberline", "from": 255000, "to": 258000, "step": 1000, "marks": [256301, 257301], "jumps": [[256301, 257301, "+ 1,000"]]}),
        ([{"k": "base10", "a": 520, "b": 300, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 520}], {"k": "numberline", "from": 200, "to": 550, "step": 50, "marks": [220, 520], "jumps": [[520, 220, "− 300"]]}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "64309"}, {"k": "numberline", "from": 60000, "to": 70000, "step": 1000, "labels": "ends", "marks": [64309]}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "231465"}, {"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "ends", "marks": [231465]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "789"}, {"k": "partwhole", "whole": 789, "parts": [700, 80, 9]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "1000"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "21067"}, {"k": "partwhole", "whole": 21067, "parts": [20000, 1000, 60, 7]}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "204539"}, {"k": "partwhole", "whole": 204539, "parts": [200000, 4000, 500, 30, 9]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4326"}, {"k": "partwhole", "whole": 4326, "parts": [3000, 1300, 20, 6]}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "134923"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "134923"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "134923"}, {"k": "numberline", "from": 100000, "to": 200000, "step": 10000, "labels": "ends", "marks": [134923]}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "82163"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "82163"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "45627"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "57642"}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "52318"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "52318"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "645207"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "645207"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "45627"}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [45627]}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "674000"}, {"k": "barmodel", "mode": "partwhole", "whole": 674000, "parts": [500000, "?", 4000], "answer": 170000}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "35462"}, {"k": "partwhole", "whole": 35462, "parts": [30000, 4000, 1400, 60, 2]}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "408056"}, {"k": "partwhole", "whole": 408056, "parts": [400000, 8000, 50, 6]}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "63205"}, {"k": "numberline", "from": 60000, "to": 70000, "step": 1000, "labels": "ends", "marks": [63205]}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "26045"}, {"k": "numberline", "from": 20000, "to": 30000, "step": 1000, "labels": "ends", "marks": [26045]}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "438390"}, {"k": "partwhole", "whole": 438390, "parts": [400000, 30000, 8000, 300, 90]}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "70509"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "70509"}),
    ],
})
# ---- end best tools ----

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402,F401
_P5 = lambda n: {"k": "pvchart", "cols": list(COLS5), "digits": str(n)}
_P6 = lambda n: {"k": "pvchart", "cols": list(COLS6), "digits": str(n)}
# decision 7: a partly worked We Do 1 (the I Do 1 type): the ten thousands, thousands and hundreds parts are written; students write the last 2 parts
add_problem(L, "wedo", dict(wide=True, prompt="Break apart 37,254.", svg=pvchart([37254], cols=COLS5),
                            work=big("37,254 =") + fr(f"30,000 + 7,000 + 200 + {wb(2)} + {wb(1)}"), a="30,000 + 7,000 + 200 + 50 + 4",
                            notes="Partly worked: the ten thousands, thousands and hundreds parts are written. Students write the tens and ones parts."),
            dict(intro="In this problem we finish the last step.", point="Each part is a digit's value. The first 3 parts are done: 30,000 + 7,000 + 200. The tens part is 50 and the ones part is 4.",
                 steps=["Read the parts that are done: 30,000, 7,000, 200.", "Point to the 5 in the tens: 50.", "Point to the 4 in the ones: 4.", "Students write 50 and 4."],
                 say="“3 parts are done. What is the 5 worth? What is the 4 worth?”", student="“37,254 is equal to 30,000 + 7,000 + 200 + 50 + 4.”",
                 ell="Frame: “The 5 is worth ___.”", tier2="Build 37,254 with place value counters. Move the tens and the ones into their own parts.",
                 watch="Writing 5 for the tens part. Response: “Which column is the 5 in? What is it worth?”",
                 stuck="Reteach the prerequisite: a digit's value. Put 254 in a H T O chart and say the value of each digit: 200, 50, 4.", tools=[_P5(37254)]),
            dict(concrete=["Build 37,254 with place value counters.", "The first 3 parts are done. Move the tens counters into a part: 50. Move the ones: 4."],
                 visual=["Write the value under each digit in the chart: 30,000, 7,000, 200, 50, 4."], say="“Each part is a digit's value.”",
                 tools=[_P5(37254), {"k": "partwhole", "whole": 37254, "parts": [30000, 7000, 200, 50, 4]}]),
            best=[_P5(37254), {"k": "arrowcards", "n": 37254, "split": True}, {"k": "partwhole", "whole": 37254, "parts": [30000, 7000, 200, 50, 4]}],
            tools=(_P5(37254), {"k": "partwhole", "whole": 37254, "parts": [30000, 7000, 200, 50, 4]}), at=0)
# decision 7: 3 ★ problems of one type in a row (break apart the standard way): 2 new problems, then "Complete. 52,318 = ..."
add_problem(L, "youdo", dict(stars=1, wide=True, prompt="Break apart 74,182.", work=big("74,182 =") + frs(f"{B6} + {B5} +", f"{wb(3)} + {wb(2)} + {wb(1)}"),
                             a="70,000 + 4,000 + 100 + 80 + 2"),
            dict(intro="In this problem we break apart 74,182.", point="★ One part for each digit, the value of that digit: 70,000 + 4,000 + 100 + 80 + 2.",
                 steps=["TTh: 70,000.", "Th: 4,000.", "H: 100. T: 80. O: 2."], tell="“Read each column's value.”", ell="Frame: “The 7 is worth 70,000.”",
                 tier2="Build 74,182 with counters on a chart.", watch="Writing 7 + 4 + 1 + 8 + 2. Response: “What is the 7 worth? Which column?”",
                 stuck="Reteach the prerequisite: a digit's value. Point to each digit of 74,182 in a chart and say its value.", tools=[_P5(74182)]),
            dict(concrete=["Build 74,182 with counters.", "Move each column into its own part."], visual=["Write the value under each digit."],
                 say="“Each part is a digit's value.”", tools=[_P5(74182), {"k": "partwhole", "whole": 74182, "parts": [70000, 4000, 100, 80, 2]}]),
            best=[_P5(74182), {"k": "arrowcards", "n": 74182, "split": True}, {"k": "partwhole", "whole": 74182, "parts": [70000, 4000, 100, 80, 2]}],
            tools=(_P5(74182), {"k": "partwhole", "whole": 74182, "parts": [70000, 4000, 100, 80, 2]}), at=0)
add_problem(L, "youdo", dict(stars=1, wide=True, prompt="Break apart 351,640.", work=big("351,640 =") + frs(f"{B7} + {B6} + {B5} +", f"{wb(3)} + {wb(2)}"),
                             a="300,000 + 50,000 + 1,000 + 600 + 40"),
            dict(intro="In this problem we break apart 351,640.", point="★ One part for each digit that is not 0: 300,000 + 50,000 + 1,000 + 600 + 40. 0 ones: no part.",
                 steps=["HTh: 300,000.", "TTh: 50,000.", "Th: 1,000.", "H: 600. T: 40. O: 0, no part."], tell="“Read each column's value. Skip the 0.”",
                 ell="Frame: “The 3 is worth 300,000.”", tier2="Build 351,640 with counters on a chart.", watch="Writing 30,000 for the 3. Response: “Count the columns from the right.”",
                 stuck="Reteach the prerequisite: a digit's value. Point to each digit of 351,640 in a chart and say its value.", tools=[_P6(351640)]),
            dict(concrete=["Build 351,640 with counters.", "Move each column into its own part. The ones are empty: no part."], visual=["Write the value under each digit."],
                 say="“0 ones: no part.”", tools=[_P6(351640), {"k": "partwhole", "whole": 351640, "parts": [300000, 50000, 1000, 600, 40]}]),
            best=[_P6(351640), {"k": "arrowcards", "n": 351640, "split": True}, {"k": "partwhole", "whole": 351640, "parts": [300000, 50000, 1000, 600, 40]}],
            tools=(_P6(351640), {"k": "partwhole", "whole": 351640, "parts": [300000, 50000, 1000, 600, 40]}), at=1)
_V = "Reteach the prerequisite: a digit's value. Put the number in a place value chart and say the value of each digit."
_X = "Reteach the prerequisite: exchange. Swap 1 thousand counter for 10 hundred counters and count them."
_Z = "Reteach the prerequisite: 0 holds a place. Build the number with counters and write 0 in each empty column."
fill_teacher(L, {
    "prereq": [("“Which column is the 3 in? What is it worth?”", None), ("“Put each part in its own column.”", _V), ("“How many hundreds make 1 thousand?”", _X)],
    "ido": [(None, _V), ("“One part for each digit that is not 0.”", _V), ("“Exchange 1 thousand for 10 hundreds. Is it still 4,326?”", _X)],
    "wedo": [(None, None), ("“Write the value of each digit. Join them with +.”", _V),
             ("“Read the thousands group. Say thousand. Then read the last 3 digits.”", "Reteach the prerequisite: write 3-digit numbers in words: 384 is three hundred eighty-four."),
             ("“Put each value in its own column.”", _Z), ("“Add Aisha's parts. Is it 45,627?”", _V)],
    "youdo": [(None, None), (None, None), (None, _V), (None, _Z), (None, _V),
              (None, "Reteach the prerequisite: add the parts you know, then find what is left with counters."), (None, _X), (None, _Z), (None, _V),
              (None, "Reteach the prerequisite: write 3-digit numbers in words: 45 is forty-five."),],
    "exit": [("“Read it yourself. Write each digit's value.”", _V), ("“Read it yourself. Fill the empty columns with 0.”", _Z)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ break apart problems
for _p in L["wedo"][1:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
