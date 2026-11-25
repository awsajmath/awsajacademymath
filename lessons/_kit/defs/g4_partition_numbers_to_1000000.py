"""G4 · Partition numbers to 1,000,000.
Sources: WRM Y5 Autumn Block 1 (Place value) Step 8 teaching slides, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Split a number into the value of its digits (standard partition: 21,067 = 20,000 + 1,000 + 60 + 7)
and in flexible ways by exchanging 1 in a column for 10 in the next (4,326 = 3,000 + 1,300 + 20 + 6). A digit's value
depends on its column. Show it in a part-whole model and add the parts back to the whole.
CCSS test type added (G4 NBT test Q3): write a 6-digit number in expanded form and in word form; write an expanded form
in standard form, in We Do, You Do and Exit. Also practised: multiple choice, True / False with Explain.
Pictures are our own: place value charts, part-whole models with wide boxes for big numbers. Year build yb77."""
from defs._yb77 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pvchart, pw, wb,
                        COLS5, COLS6)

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
    title="Partition numbers to 1,000,000",
    ican="I can partition numbers to 1,000,000 in different ways.",
    ccss="4.NBT.A.2",
    wrm="WRM Year 5 · Autumn Block 1 · Step 8",
    prereq=[
        dict(q=big(f"In 231,465 the 3 is worth {B6}."), a="30,000", slide="In 231,465, what is the 3 worth?"),
        dict(q=wq("Join the parts.", None, "700 + 80 + 9 = {B}"), a="789", slide="700 + 80 + 9 = ___"),
        dict(q=big(f"10 hundreds = {B5}"), a="1,000", slide="10 hundreds = ___"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("value", "what a digit is worth in its column"), ("exchange", "swap 1 in a column for 10 in the next")],
        svg=pvchart([21067], cols=COLS5),
        rule="Each digit has a value: 2 ten thousands = 20,000; 1 thousand = 1,000; 0 hundreds; 6 tens = 60; 7 ones = 7. 21,067 = 20,000 + 1,000 + 60 + 7.",
        stem="___ is equal to ___ ten thousands, ___ thousands, ___ hundreds, ___ tens and ___ ones.",
    ),
    ido=[
        dict(wide=True, prompt="Partition 21,067.", svg=pvchart([21067], cols=COLS5), work=big("21,067 =") + frs(f"{B6} + {B5} +", f"{B5} + {wb(3)}"), a="20,000 + 1,000 + 60 + 7",
             notes="Read each column's value. 0 hundreds: no part for the hundreds."),
        dict(wide=True, prompt="Complete the part-whole model.", svg=pw(204539, [None] * 5, bw=136), work="", a="200,000, 4,000, 500, 30, 9",
             notes="Each part is one digit's value. 0 ten thousands: no part. Add the parts back: 204,539."),
        dict(wide=True, prompt="Exchange 1 thousand for 10 hundreds. Complete.", svg=pvchart([4326], cols=C4, hot="H"),
             work=big(f"4,326 = 3,000 + {B5} + 20 + 6"), a="1,300", notes="1 thousand = 10 hundreds. 3 hundreds + 10 hundreds = 13 hundreds = 1,300. Still 4,326."),
    ],
    wedo=[
        dict(wide=True, prompt="Write 134,923 in expanded form.", svg=pvchart([134923]), work=big("134,923 =") + frs(f"{B7} + {B6} + {B5} +", f"{B5} + {wb(3)} + {wb(2)}"),
             a="100,000 + 30,000 + 4,000 + 900 + 20 + 3", notes="This is a test question. One part for each digit, the value of that digit."),
        dict(wide=True, prompt="Write 134,923 in words.", work=frs(wb(14), "thousand,", wb(14)),
             a="one hundred thirty-four thousand, nine hundred twenty-three", notes="This is a test question. Read the thousands group, say “thousand”, then the last 3 digits."),
        dict(wide=True, prompt="Write the number in standard form.", work=big(f"80,000 + 2,000 + 100 + 60 + 3 = {B6}"), a="82,163",
             notes="This is a test question. Put each value in its column: 8 TTh, 2 Th, 1 H, 6 T, 3 O."),
        dict(wide=True, prompt="Aisha writes: 45,627 = 40 + 50,000 + 600 + 2 + 7,000. Circle True or False. Explain.", svg=pvchart([45627], cols=COLS5), work=TF,
             a="False. 40,000 + 5,000 + 600 + 20 + 7", notes="Each digit's value depends on its column. The 4 is 40,000, not 40."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Complete.", work=big(f"52,318 = 50,000 + {B5} + 300 + {{B}} + 8"), a="2,000 and 10"),
        dict(stars=1, wide=True, prompt="Write the number in standard form.", work=big(f"600,000 + 40,000 + 5,000 + 200 + 7 = {B7}"), a="645,207"),
        dict(stars=1, prompt="Complete.", work=big(f"In 45,627 the 4 is worth {B6}."), a="40,000"),
        dict(stars=2, wide=True, prompt="Complete the part-whole model.", svg=pw(674000, [500000, None, 4000], bw=170), work="", a="170,000"),
        dict(stars=2, wide=True, prompt="Complete.", work=big(f"35,462 = 30,000 + 4,000 + {B5} + 60 + 2"), a="1,400"),
        dict(stars=2, wide=True, prompt="Write 408,056 in expanded form.", work=big("408,056 =") + frs(f"{B7} + {B5} +", f"{wb(3)} + {wb(2)}"), a="400,000 + 8,000 + 50 + 6"),
        dict(stars=3, wide=True, prompt="Which is equal to 63,205? Circle it.", work=mc(["60,000 + 3,000 + 200 + 5", "60,000 + 300 + 20 + 5", "6,000 + 3,000 + 200 + 5"]),
             a="a) 60,000 + 3,000 + 200 + 5"),
        dict(stars=3, wide=True, prompt="Write 26,045 in words.", work=frs(wb(12), "thousand,", wb(12)), a="twenty-six thousand, forty-five"),
    ],
    exit=[
        dict(wide=True, prompt="Partition 438,390.", work=big("438,390 =") + frs(f"{B7} + {B6} + {B5} +", f"{wb(3)} + {wb(2)}"), a="400,000 + 30,000 + 8,000 + 300 + 90"),
        dict(wide=True, prompt="Write the number in standard form.", work=big(f"70,000 + 500 + 9 = {B6}"), a="70,509"),
    ],
)
L["student_intro"] = "In this lesson we will partition numbers to 1,000,000. Each part is the value of a digit."
finish_warm(L, WARM4, "A multiplication chart for box 1; a place value chart for boxes 2 and 4; base 10 for box 3.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 8 · Partition numbers to 1,000,000"
L["guide_url"] = ""
L["guide"] = guide(
    one="A number splits into the value of its digits, the standard way and flexible ways: “___ is equal to ___ thousands, ___ hundreds, ___ tens and ___ ones.”",
    dnm="each part is a digit's VALUE, not the digit: the 4 in 45,627 is 40,000. The same number has many correct partitions: exchange 1 in a column for 10 in the next.",
    model="Place value counters in a chart (HTh TTh Th | H T O) feeding a part-whole model.",
    avoid="Only ever showing the standard partition; adding face values; a written column method (that is the next block).",
    strands=["times tables (fluency)", "place value (last week)", "subtraction (last term)", "place value (last week)"],
    checks=["In 231,465 the 3 is worth 30,000.", "700 + 80 + 9 = 789.", "10 hundreds = 1,000."],
    gate="if a digit's value is not secure (the 3 in 231,465 read as 3), stay there with a place value chart before partitioning.",
    vocab=[("partition", "split a number into parts"), ("value", "what a digit is worth in its column"), ("exchange", "swap 1 in a column for 10 in the next")],
    words=["“What is the value of this digit? Which column?”", "“Write the value of each part, then add them.”", "“Exchange 1 thousand for how many hundreds?”",
           "“Is this still equal to the whole?”"],
    routine="Read the value, write each part, say the stem, add back to the whole.",
    route=["Standard partition of 21,067 (0 hundreds: no part).", "Part-whole model for 204,539.", "Exchange: 4,326 = 3,000 + 1,300 + 20 + 6.",
           "Expanded form, word form, standard form (test formats).", "Fix Aisha: values, not digits.", "Missing parts in flexible partitions."],
    ido_watch=["<b>Writes 2 + 1 + 6 + 7:</b> “What is the 2 worth? Which column is it in?”", "<b>Writes a 0 part (0 + ...):</b> “0 hundreds: we can leave that part out.”"],
    talk="Partner A points to a digit. Partner B says its value: “The 3 is worth 30,000.” Then swap and build the expanded form together.",
    wedo_watch=["<b>Agrees with Aisha:</b> “The 4 is in the ten thousands. What is it worth?”", "<b>Writes 8,213 for 80,000 + 2,000 + ...:</b> “Put each value in its own column.”"],
    stuck="Start with a 4-digit number and one exchange. Ask: “Is this part 300 or 3,000?”",
    indep="Check every child's first ★ problem within 2 minutes. Charts on tables. Say the value aloud before writing it.",
    skip="Protect: standard partition, the stem, one exchange, expanded and standard form. Leave word form and multiple choice (★★★) until secure.",
    exits=["438,390 = 400,000 + 30,000 + 8,000 + 300 + 90.", "70,000 + 500 + 9 = 70,509 (zeros held)."],
    show="Show 35,462 two ways (30,000 + 5,000 + 400 + 60 + 2 and 30,000 + 4,000 + 1,400 + 60 + 2). “Are these equal? How do you know?”",
    stems="“___ is equal to ___ thousands, ___ hundreds, ___ tens and ___ ones.” “The value of this digit is ___.” “It is still equal because the total is the same.”",
    support="Place value charts to HTh, place value counters, part-whole mats.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: partition, value and exchange.",
                      point="A digit's column gives its value: the 2 in the ten thousands column is 2 ten thousands, 20,000. Adding every digit's value gives back the number.",
                      ell="Point to each column and say its value. Students echo: “2 ten thousands is 20,000.”",
                      student="“21,067 is equal to 2 ten thousands, 1 thousand, 0 hundreds, 6 tens and 7 ones.” Choral, partner, alone.",
                      tier2="Build 21,067 with counters; move each column into its own part box.",
                      watch="Children who write the digit, not its value. Response: “Which column? What is it worth?”")

attach(L, {
    "prereq": [
        N("In this problem we find a digit's value.", "The 3 is in the ten thousands: 30,000.", ["Find the column of the 3.", "Write 30,000."], "Frame: “The 3 is worth 30,000.”",
          "Place value chart.", "Writing 3 or 3,000. Response: “Which column?”", tools=[PV(231465)],
          stuck="Gate: if a digit's value is not secure, read digits off a chart before partitioning."),
        N("In this problem we join the parts.", "7 hundreds, 8 tens, 9 ones: 789.", ["700: 7 in the hundreds.", "80: 8 in the tens.", "9 ones. Write 789."],
          "Frame: “700 + 80 + 9 = 789.”", "Counters in a chart.", "Writing 7,809. Response: “One digit per column.”", tools=[PV(789, C4)]),
        N("In this problem we exchange.", "10 hundreds make 1 thousand: 1,000.", ["10 × 100.", "Write 1,000."], "Frame: “10 hundreds make 1,000.”", "Swap 10 hundred counters for 1 thousand.",
          "Writing 100. Response: “10 hundreds.”", tools=[PV(1000, C4)]),
    ],
    "ido": [
        N("In this problem we partition the standard way.", "Each column's digit gives one part, its value. The hundreds digit is 0, so there is no hundreds part.",
          ["Read TTh: 20,000.", "Th: 1,000.", "H: 0, no part.", "T: 60. O: 7."], "Frame: “21,067 is equal to 2 ten thousands, 1 thousand, 6 tens and 7 ones.”",
          "Counters: move each column into a part.", "Writing 2 + 1 + 6 + 7. Response: “What is the 2 worth?”", say="“Read each column's value.”", tools=[PV(21067, COLS5)]),
        N("In this problem we fill a part-whole model.", "The whole 204,539 splits into one part per non-zero digit: 200,000, 4,000, 500, 30, 9.",
          ["HTh: 200,000.", "TTh: 0, skip.", "Th: 4,000.", "H 500, T 30, O 9."], "Frame: “The parts are ___.”", "Write each value in the matching color.",
          "Writing 20,000 for the 2. Response: “Count the columns.”", tools=[PV(204539)]),
        N("In this problem we partition flexibly.", "1 thousand exchanges for 10 hundreds, so 3 hundreds become 13 hundreds: 1,300. The total stays 4,326.",
          ["4,326 = 4,000 + 300 + 20 + 6.", "Take 1,000 from 4,000: 3,000.", "Add it to 300: 1,300.", "Check: still 4,326."],
          "Frame: “It is still equal because the total is the same.”", "Swap 1 thousand counter for 10 hundreds.", "Writing 300. Response: “Where did the 1,000 go?”", tools=[PV(4326, C4)]),
    ],
    "wedo": [
        N("In this problem we write expanded form. This is a test question.", "Expanded form adds the value of every digit: 100,000 + 30,000 + 4,000 + 900 + 20 + 3.",
          ["Read each column.", "Write each value.", "Join with +."], "Teach “expanded form” = the values added. Frame: “The 1 is worth 100,000.”", "Chart: one box per column.",
          "Writing 1 + 3 + 4 + .... Response: “What is each digit worth?”", tools=[PV(134923)]),
        N("In this problem we write word form. This is a test question.", "Read the first 3 digits and say “thousand”, then the last 3: one hundred thirty-four thousand, nine hundred twenty-three.",
          ["Cover the last 3 digits: 134.", "Say “one hundred thirty-four thousand”.", "Read 923.", "Write both parts."], "Word bank: hundred, thousand, thirty, twenty. Choral read.",
          "Give a word bank card with number words.", "Writing “one three four”. Response: “Read it as a number.”", tools=[PV(134923)]),
        N("In this problem we write standard form. This is a test question.", "Put each value in its column: 8 TTh, 2 Th, 1 H, 6 T, 3 O: 82,163.",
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
        N("In this problem we partition flexibly.", "★★ 1 thousand moved to the hundreds: 400 + 1,000 = 1,400.", ["5,000 became 4,000.", "The 1,000 joins the hundreds: 1,400."],
          "Frame: “1 thousand is 10 hundreds.”", "Exchange counters.", "Writing 400. Response: “Add up your parts.”", tell="“The total must stay 35,462.”", tools=[PV(35462, COLS5)]),
        N("In this problem we write expanded form with zeros.", "★★ 0 ten thousands and 0 hundreds: no parts. 400,000 + 8,000 + 50 + 6.", ["HTh: 400,000.", "Th: 8,000.", "T: 50. O: 6."],
          "Frame: “There are 0 ten thousands.”", "Chart.", "Writing 40,000 for the 4. Response: “Count the columns.”", tell="“Skip the 0 columns.”", tools=[PV(408056)]),
        N("In this problem we choose the equal partition.", "★★★ 63,205 = 6 TTh, 3 Th, 2 H, 0 T, 5 O: a).", ["Write 63,205's values.", "Match a).", "Check b) and c) are smaller."],
          "Frame: “a) is equal because ___.”", "Chart.", "Circling c). Response: “What is the 6 worth?”", tell="“Add each option.”", reveals="Matches expanded form. Skip if overloaded.",
          tools=[PV(63205, COLS5)]),
        N("In this problem we write word form.", "★★★ twenty-six thousand, forty-five.", ["Read 26, say “thousand”.", "Read 045: forty-five.", "Write it."],
          "Word bank card.", "Give a word bank.", "Writing “zero hundred”. Response: “0 hundreds: we do not say it.”", tell="“Say it aloud first.”",
          reveals="Writes number names. Skip if overloaded.", tools=[PV(26045, COLS5)]),
    ],
    "exit": [
        N("In this problem we partition the standard way.", "400,000 + 30,000 + 8,000 + 300 + 90.", ["Read each column's value."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing digits. Note it.", reveals="Standard partition and digit values."),
        N("In this problem we write standard form.", "7 TTh, 0 Th, 5 H, 0 T, 9 O: 70,509.", ["Place each value.", "Zeros in empty columns."], "Read the question aloud.", "Read aloud.",
          "Writing 7,509. Note it.", reveals="Holds zeros in standard form."),
    ],
})
