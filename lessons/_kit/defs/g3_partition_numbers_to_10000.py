"""G3 · Break apart numbers to 10,000. Year build yb61 (G3 W30).
Sources: WRM Y4 Autumn Block 1 Step 6 teaching slides, worksheet, TA pre-teach, TA worksheet, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Standard way to break apart only (thousands + hundreds + tens + ones);
different ways to break apart are the next step. Pictures are our own: base-10 and place value counters on a Th | H | T | O
chart, gray counters (the column gives the value), and part-whole models.
CCSS test format (4.NBT.A.2, scaled to 4 digits): expanded form, word form and standard form."""
from lessons import yes_no, lines
from defs._yb61 import (uniq, fr, frs, big, calc, Wm, vis, W, choices, tf_rows, big_boxes, finish, N, attach,
                        finish_warm, guide, gd, mc)
from defs._yb54 import shape_angles
from defs._yb51 import rect
from defs._yb61_d import chart, pv4, pwm

YN = yes_no()
PV = lambda d: {"k": "pvchart", "digits": d}
PWT = lambda w, parts: {"k": "partwhole", "whole": w, "parts": parts}
BIG = lambda s: uniq(W(s.replace(' data-cell="0"', "")))
PIC = lambda s: uniq(s)

WARM4 = [
    calc("8 × 6 =", "48", "Multiply", "fluency"),
    Wm(f'Count the right angles.{vis(shape_angles("square", s=200))}{big("{B} right angles")}', "4",
       "How many right angles does a square have?", "Angles", "last week"),
    Wm(big("1 hour = {B} minutes"), "60", "1 hour = ___ minutes", "Time", "last month"),
    Wm(f'Find the perimeter.{vis(rect(6, 3, "6 cm", "3 cm", unit=60, fs=40))}{big("{B} cm")}', "18 cm",
       "A rectangle is 6 cm long and 3 cm wide. Find the perimeter.", "Perimeter", "last term"),
]

L = dict(
    id="G3_Partition_numbers_to_10000", warm_h=30, check_h=46,
    tools=["pvchart", "pv100", "pv10", "partwhole", "flat"],
    grade="Grade 3",
    title="Break apart numbers to 10,000",
    ican="I can break apart a 4-digit number into thousands, hundreds, tens and ones.",
    ccss="4.NBT.A.2",
    wrm="WRM Year 4 · Autumn Block 1 · Step 6",
    prereq=[
        dict(q=big("342 = 300 + {B} + 2"), a="40", slide="342 = 300 + ___ + 2"),
        dict(q=f'Circle the value of the 2 in 2,401.{choices([2, 200, "2,000"])}', a="2,000", slide="What is the 2 in 2,401 worth? 2, 200 or 2,000?"),
        dict(q='Write the number.' + big("4 thousands, 3 hundreds, 1 ten, 5 ones") + big("{B}"), a="4,315", slide="4 thousands, 3 hundreds, 1 ten and 5 ones. What is the number?"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("value", "what a digit is worth in its column"),
               ("expanded form", "the number written as its parts: 2,000 + 100 + 40 + 4")],
        svg=chart(2, 1, 4, 4, foot=["2,000", "100", "40", "4"], cw=140),
        rule="Break apart a number into thousands, hundreds, tens and ones. 2,144 = 2,000 + 100 + 40 + 4.",
        stem="There are ___ thousands, ___ hundreds, ___ tens and ___ ones, so ___ = ___ + ___ + ___ + ___.",
    ),
    ido=[
        dict(wide=True, prompt="Complete.", svg=PIC(pv4(2, 1, 4, 4, "base10", cw=140)),
             work=frs("2,144 = {B} + {B}", "+ {B} + {B}"), a="2,144 = 2,000 + 100 + 40 + 4"),
        dict(prompt="The parts can be in any order. Complete the part-whole model.", svg=BIG(pwm(6238, [8, 30, None, None])), work="",
             a="200 and 6,000"),
        dict(prompt="6,038 has 0 hundreds. Complete the part-whole model.", svg=BIG(pwm(6038, [None, None, None])), work="",
             a="6,000, 30 and 8"),
    ],
    wedo=[
        dict(prompt="Complete the part-whole model.", svg=BIG(pwm(4516, [None, None, None, None])), work="",
             a="4,000, 500, 10 and 6"),
        dict(prompt="There are 0 hundreds and 0 ones. Complete the part-whole model.", svg=BIG(pwm(3050, [None, None])), work="",
             a="3,000 and 50"),
        dict(wide=True, prompt="Write 3,472 in expanded form. Then write it in words.",
             work=frs("3,472 = {B} + {B}", "+ {B} + {B}") + lines(1),
             a="3,000 + 400 + 70 + 2. three thousand, four hundred seventy-two"),
        dict(wide=True, prompt="Write the number in standard form.", work=big("8,000 + 200 + 60 + 3 = {B}"), a="8,263"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Complete.", svg=PIC(pv4(2, 1, 5, 6, "base10", cw=140)),
             work=frs("2,156 = 2,000 + {B}", "+ {B} + {B}"), a="100, 50, 6"),
        dict(stars=1, prompt="Complete the part-whole model.", svg=BIG(pwm(3421, [None, None, None, None])), work="",
             a="3,000, 400, 20 and 1"),
        dict(stars=1, prompt="Complete the part-whole model.", svg=BIG(pwm(7039, [None, None, None])), work="", a="7,000, 30 and 9"),
        dict(stars=2, wide=True, prompt="Complete.", work=frs("2,348 is equal to 2 thousands, {B} hundreds,", "{B} tens and {B} ones."),
             a="3 hundreds, 4 tens and 8 ones"),
        dict(stars=2, wide=True, prompt="The counters are gray. Complete.", svg=PIC(chart(5, 3, 0, 8, grey=True)),
             work=frs("The number is {B}.", "It is {B} + {B} + {B}."), a="5,308. 5,000 + 300 + 8"),
        dict(stars=2, wide=True, prompt="Circle all that make 4,285.",
             work=choices(["4,000 + 200 + 80 + 5", "4 + 2 + 8 + 5", "5 + 80 + 200 + 4,000", "4,000 + 28 + 5"]),
             a="4,000 + 200 + 80 + 5 and 5 + 80 + 200 + 4,000"),
        dict(stars=3, wide=True, prompt="Write 6,054 in expanded form. Then write it in words.",
             work=fr("6,054 = {B} + {B} + {B}") + lines(1), a="6,000 + 50 + 4. six thousand, fifty-four"),
        dict(stars=3, wide=True, prompt="Joud says 7,000 + 3 + 20 + 700 = 7,327. Is Joud right? Explain.",
             work=YN + lines(2), a="No. 700 is 7 hundreds, 20 is 2 tens, 3 is 3 ones. The number is 7,723."),
    ],
    exit=[
        dict(prompt="Write 8,294 in expanded form.",
             work=frs("8,294 = {B} + {B}", "+ {B} + {B}"), a="8,000 + 200 + 90 + 4"),
        dict(prompt="Which is equal to 9,108? Circle.",
             work=mc(["9,000 + 100 + 80", "9,000 + 100 + 8", "900 + 100 + 8", "9,000 + 10 + 8"]), a="b) 9,000 + 100 + 8"),
    ],
)
L["student_intro"] = "In this lesson we will break apart a 4-digit number into thousands, hundreds, tens and ones."

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 6 · Break apart numbers to 10,000"
L["guide_url"] = "https://drive.google.com/file/d/1MgxlMGeFeYmyubKe6rL9rbyi3tcPkgHD/view"
L["guide"] = guide(
    one="A 4-digit number is the total of its thousands, hundreds, tens and ones: “There are ___ thousands, ___ hundreds, ___ tens and ___ ones, so ___ = ___ + ___ + ___ + ___.”",
    dnm="Write the value, not the digit (the 3 in 6,348 is worth 300). A 0 column keeps its place (6,038 is not 638). The order of the parts does not change the number.",
    model="Place value counters or base-10 on a Thousands | Hundreds | Tens | Ones chart, then a part-whole model.",
    avoid="Flexible splits such as 3,500 = 2,000 + 1,500 (next lesson). Starting from the digits before the model.",
    strands=["multiply (fluency)", "angles (last week)", "time (last month)", "perimeter (last term)"],
    checks=["342 = 300 + 40 + 2.", "The 2 in 2,401 is worth 2,000.", "4 thousands, 3 hundreds, 1 ten, 5 ones = 4,315."],
    gate="if students cannot say the value of each column, stay here: label a blank Th | H | T | O chart and put counters in each column before any writing.",
    vocab=[("partition", "split a number into parts"), ("value", "what a digit is worth in its column"),
           ("expanded form", "the number written as its parts: 2,000 + 100 + 40 + 4")],
    words=["“How many thousands? Hundreds? Tens? Ones?”", "“What is this digit worth here?”",
           "“There are no hundreds. What do we write to hold the place?”", "“Does the order of the parts change the number?”"],
    routine="Read it, build it on the chart, say each column (“2 thousands is 2,000”), write the parts with +, read the total back.",
    route=["Build 2,144 in base-10 on the chart.", "Count each column and say its value.", "Write 2,144 = 2,000 + 100 + 40 + 4.",
           "Same parts in another order: still 6,238.", "A 0 column: 6,038 = 6,000 + 30 + 8.", "Part-whole models, expanded form, word form and standard form."],
    ido_watch=["<b>Writes the digit, not its value (3 for 300):</b> “Which column? So what is it worth?”",
               "<b>Drops the 0 (6,038 read as 638):</b> “No hundreds. The 0 keeps the thousands apart from the tens.”"],
    talk="Partner A says a 4-digit number. Partner B builds it with counters and says “There are ___ thousands, ___ hundreds, ___ tens and ___ ones.” Swap.",
    wedo_watch=["<b>3,050: writes 4 parts with 0s:</b> “A 0 column gives no part. Which columns have counters?”",
                "<b>Word form: says “four hundred and seventy two thousand”:</b> “Say the thousands first, then the rest: three thousand, four hundred seventy-two.”"],
    stuck="Cover all but one column. Ask the value of that column only. Then join the parts.",
    indep="Check every student's first ★ problem within 2 minutes. Keep counters and a chart on every table. Read each question aloud.",
    skip="Protect: build, count the columns, write Th + H + T + O, including a 0 case. Leave the ★★★ problems until the standard way to break apart is secure.",
    exits=["8,294 = 8,000 + 200 + 90 + 4: expanded form.", "9,108 = 9,000 + 100 + 8: value of each digit with a 0 ten."],
    show="Show a part-whole model: 8,000, 600, 40 and 1. “Does it show 8,641? How do you know?” (Yes: the order of the parts does not matter.)",
    stems="“There are ___ thousands, ___ hundreds, ___ tens and ___ ones.” “The 3 is worth 300 because it is in the hundreds column.” “6,038 = 6,000 + 30 + 8.”",
    support="Place value counters, base-10, a Th | H | T | O chart mat, mini whiteboards.",
)
finish_warm(L, WARM4, "Counters in 8 groups of 6 for box 1; a paper right-angle checker for box 2; a clock for box 3; walk around the rectangle and add each side for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: break apart, value and expanded form.",
                      point="Each digit is worth its digit times its column: 2 thousands is 2,000. The number is the total of the column values, so we can write it as parts.",
                      ell="Point to each column and chorus its name. Frame: “The ___ is worth ___ because it is in the ___ column.”",
                      student="“There are 2 thousands, 1 hundred, 4 tens and 4 ones, so 2,144 = 2,000 + 100 + 40 + 4.” Choral, partner, alone.",
                      tier2="Build 2,144 with counters on a chart mat. Cover 3 columns; say the value of 1 column at a time.",
                      watch="Writing 2 + 1 + 4 + 4. Response: “What is the 2 worth here? Look at the column.”")

# Visual / concrete support card for every problem (26 Nov).
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
def _cols(n):
    d = f"{n:04d}"
    names = ["thousands", "hundreds", "tens", "ones"]
    return [(int(c), names[i], int(c) * 10 ** (3 - i)) for i, c in enumerate(d)]
def PS(n, parts=None):
    cs = _cols(n)
    vals = [v for c, _, v in cs if c]
    say = ", ".join(f"{c} {nm}" for c, nm, _ in cs)
    return S([f"Build {n:,} with place value counters on a chart mat.", f"Count each column: {say}.", "Swap each column's counters for 1 card with its value."],
             ["Draw the Th | H | T | O chart.", f"Write the value under each column: {' + '.join(f'{v:,}' for v in vals)}.", "An empty column gives no part."],
             f"“Each digit is worth its column. {n:,} = {' + '.join(f'{v:,}' for v in vals)}.”", "Cover all but 1 column. Say its value. Then the next.",
             [PV(n), PWT(n, parts if parts else vals)])
SUP = {
    "prereq": [PS(342), PS(2401), PS(4315)],
    "ido": [PS(2144), PS(6238, [8, 30, "?", "?"]), PS(6038)],
    "wedo": [PS(4516), PS(3050), PS(3472), PS(8263)],
    "youdo": [PS(2156), PS(3421), PS(7039), PS(2348), PS(5308),
              S(["Build 4,285 with counters.", "Make each choice with counters too.", "Same counters? Circle it."], ["Add each choice on paper.", "Circle the ones that make 4,285."],
                "“The parts can be in any order. 4 + 2 + 8 + 5 uses digits, not values.”", "Check 1 choice at a time.", [PV(4285)]),
              PS(6054),
              S(["Put each of Joud's parts on the chart: 7,000, 3, 20, 700.", "Read the chart: 7,723."], ["Write each part in its column.", "Read the number."],
                "“Put each part in its column first. Then read.”", "Sort the parts biggest first: 7,000 + 700 + 20 + 3.", [PV(7723)])],
    "exit": [PS(8294),
             S(["Build 9,108.", "Build each choice: which matches?"], ["Write 9,108 in a chart.", "Write the value of each column."], "“0 tens gives no part.”",
               "Exit ticket: support only after the student tries alone.", [PV(9108)])],
}

_NOTES = {
    "prereq": [
        N("In this problem we break apart a 3-digit number.", "342 is 3 hundreds, 4 tens and 2 ones: the missing part is 4 tens, 40.",
          ["Say the parts: 300, 40, 2.", "300 and 2 are given.", "Write 40."], "Frame: “342 = 300 + 40 + 2.”",
          "Build 342 with base-10.", "Writing 4. Response: “The 4 is in the tens. What is it worth?”", tools=[PV(342)]),
        N("In this problem we find the value of a digit.", "The 2 is in the thousands column, so it is worth 2,000.",
          ["Find the 2.", "Name its column: thousands.", "Circle 2,000."], "Frame: “The 2 is worth 2,000.”",
          "Put 2,401 in a chart.", "Circling 2. Response: “Which column? So what is it worth?”", tools=[PV(2401)]),
        N("In this problem we write a 4-digit number.", "One digit in each column: 4 thousands, 3 hundreds, 1 ten, 5 ones is 4,315.",
          ["Write 4 in thousands.", "3 in hundreds, 1 in tens, 5 in ones.", "Read it: 4,315."], "Frame: “The number is 4,315.”",
          "Write the digits in a blank chart.", "Writing 4000300105. Response: “One digit for each column.”",
          stuck="Gate: if column values are not secure, label a chart and use counters first.", tools=[PV(4315)]),
    ],
    "ido": [
        N("In this problem we break apart 2,144.", "Each column gives a part: 2 thousands is 2,000, 1 hundred is 100, 4 tens is 40, 4 ones is 4.",
          ["Count the thousand cubes: 2,000.", "Flats: 100. Rods: 40. Cubes: 4.", "Write the 4 parts with +."], "Frame: “There are ___ thousands … so 2,144 = ___ + ___ + ___ + ___.”",
          "Build it with real base-10 or counters.", "Writing 2 + 1 + 4 + 4. Response: “What is each part worth?”",
          say="“How many thousands? What are they worth?”", tools=[PV(2144)]),
        N("In this problem the parts are in another order.", "Adding in any order gives the same total, so 8 + 30 + 200 + 6,000 is still 6,238.",
          ["Say the columns of 6,238.", "8 and 30 are given.", "Write 200 and 6,000."], "Frame: “The order does not matter. It is the same number.”",
          "Point to each column as you write its part.", "Reading 8,326. Response: “Find each part's column. Read from thousands.”",
          say="“Does the order of the parts change the number?”", tools=[PWT(6238, [8, 30, "?", "?"])]),
        N("In this problem there are 0 hundreds.", "The empty hundreds column is worth 0. The 0 holds the place, so 6,038 is not 638.",
          ["Say each column.", "Hundreds: none, so no part.", "Write 6,000, 30 and 8.", "Read: 6,038 = 6,000 + 30 + 8."],
          "Frame: “There are 0 hundreds.”", "Point to the empty column.", "Writing 638. Response: “No hundreds. The 0 keeps its place.”",
          say="“There are no hundreds. What do we write to hold the place?”", tools=[PWT(6038, ["?", "?", "?"])]),
    ],
    "wedo": [
        N("In this problem we complete a part-whole model.", "The whole is 4,516. The parts are its column values: 4,000, 500, 10, 6.",
          ["Say the columns: 4 thousands, 5 hundreds, 1 ten, 6 ones.", "Write each value in a part.", "Check: add the parts."],
          "Frame: “4,516 is 4,000 and 500 and 10 and 6.”", "Build 4,516 first.", "Writing 1 for the tens. Response: “1 ten is worth 10.”",
          tools=[PWT(4516, ["?", "?", "?", "?"])]),
        N("In this problem the number has 0 hundreds and 0 ones.", "3,050 is 3 thousands and 5 tens. A 0 column gives no part, so 2 parts: 3,000 and 50.",
          ["Build 3,050.", "Say the columns: 3 thousands, 0 hundreds, 5 tens, 0 ones.", "Write 3,000 and 50."], "Frame: “3,050 is 3,000 and 50.”",
          "Point to the empty columns.", "Writing 300 and 5. Response: “Which column is the 3 in? The 5?”", tools=[PWT(3050, ["?", "?"])]),
        N("In this problem we write expanded form and word form.", "Expanded form shows each value: 3,000 + 400 + 70 + 2. Words say the thousands first, then the rest.",
          ["Write 3,000 + 400 + 70 + 2.", "Say it: three thousand, four hundred seventy-two.", "Write the words."],
          "Word bank on the board: three, four, seventy, thousand, hundred.", "Say the number together before writing.",
          "Writing “three four seven two.” Response: “Say the value: three thousand …”", tools=[PV(3472)]),
        N("In this problem we write a number in standard form.", "8,000 + 200 + 60 + 3: each part goes in its column, so the number is 8,263.",
          ["Put 8 in thousands.", "2 in hundreds, 6 in tens, 3 in ones.", "Read 8,263."], "Frame: “The number is 8,263.”",
          "Write the parts in a blank chart.", "Writing 800020063. Response: “One digit for each column.”", tools=[PV(8263)]),
    ],
    "youdo": [
        N("In this problem we break apart 2,156.", "★ Count each column of base-10 and write its value.",
          ["2 thousand cubes: 2,000.", "1 flat: 100. 5 rods: 50. 6 cubes: 6.", "Write 100, 50, 6."], "Frame: “There are 1 hundred, 5 tens and 6 ones.”",
          "Use base-10.", "Writing 1, 5, 6. Response: “What is a flat worth?”", tell="“Write what each column is worth.”", tools=[PV(2156)]),
        N("In this problem we complete a part-whole model.", "★ 3,421 is 3 thousands, 4 hundreds, 2 tens, 1 one: 3,000, 400, 20, 1.",
          ["Say the columns.", "Write each value in a part."], "Frame: “3,421 is 3,000 and 400 and 20 and 1.”",
          "Use counters on a chart.", "Writing 3, 4, 2, 1. Response: “What is the 4 worth?”", tell="“Write values, not digits.”", tools=[PWT(3421, ["?", "?", "?", "?"])]),
        N("In this problem we complete a part-whole model.", "★ 7,039 has 0 hundreds, so 3 parts: 7,000, 30 and 9.",
          ["Say the columns.", "Hundreds: 0, no part.", "Write 7,000, 30, 9."], "Frame: “7,039 is 7,000 and 30 and 9.”",
          "Build 7,039.", "Writing 300 for the 3. Response: “Which column is the 3 in?”", tell="“There are 3 parts. Which column is empty?”", tools=[PWT(7039, ["?", "?", "?"])]),
        N("In this problem we name the columns of 2,348.", "★★ 2,348 is 2 thousands, 3 hundreds, 4 tens and 8 ones.",
          ["Write 2,348 in a chart.", "Read each column.", "Write 3, 4, 8."], "Frame: “2,348 is 2 thousands, 3 hundreds, 4 tens and 8 ones.”",
          "Use a chart.", "Writing 300 for hundreds. Response: “The sentence says hundreds: how many?”", tell="“Write how many, not the value.”", tools=[PV(2348)]),
        N("In this problem the counters are gray.", "★★ The column gives the value: 5 thousands, 3 hundreds, 0 tens, 8 ones: 5,308.",
          ["Count each column.", "Write the number: 5,308.", "Write 5,000 + 300 + 8."], "Frame: “5,308 = 5,000 + 300 + 8.”",
          "Write 1,000 / 100 / 10 / 1 on gray counters.", "Writing 538. Response: “The tens are empty. Write 0.”", tell="“Look at the column, not the counter.”", tools=[PV(5308)]),
        N("In this problem we circle all that make 4,285.", "★★ The parts must be the column values: any order is fine.",
          ["Add each one.", "Circle the ones that make 4,285."], "Frame: “___ makes 4,285.”", "Build 4,285 to check.",
          "Circling 4 + 2 + 8 + 5. Response: “That is 19. Use the values.”", tell="“There can be more than 1 answer.”", tools=[PV(4285)]),
        N("In this problem we write expanded form and word form.", "★★★ 6,054 has 0 hundreds: 6,000 + 50 + 4, six thousand, fifty-four.",
          ["Write the 3 parts.", "Say the number.", "Write the words."], "Word bank: six, fifty, four, thousand.", "Say it with a partner first.",
          "Writing six hundred fifty-four. Response: “The 6 is in the thousands.”", tell="“Say the thousands first.”",
          reveals="Expanded and word form with a 0. Skip if overloaded.", tools=[PV(6054)]),
        N("In this problem we check what Joud says.", "★★★ The parts are out of order: put each in its column. 7,000, 700, 20, 3 make 7,723.",
          ["Put each part in its column.", "Read the number: 7,723.", "Circle No. Explain."], "Frame: “Joud is not right because ___.”",
          "Write the parts in a chart.", "Agreeing with Joud. Response: “Where does 700 go?”", tell="“Put each part in its column first.”",
          reveals="Values, not positions. Skip if overloaded.", tools=[PV(7723)]),
    ],
    "exit": [
        N("In this problem we write expanded form.", "Each digit gives a part worth its column: 8 thousands is 8,000, 2 hundreds 200, 9 tens 90, 4 ones 4.",
          ["Say each column.", "Write each value with +."], "Read the question aloud.", "Read aloud.",
          "Writing digits, not values. Note it; reteach with the chart.", reveals="Expanded form.", tools=[PV(8294), PWT(8294, ["?", "?", "?", "?"])]),
        N("In this problem we choose the number that equals 9,108.", "9,108 is 9 thousands, 1 hundred, 0 tens, 8 ones: 9,000 + 100 + 8. The 0 ten gives no part.",
          ["Say the columns of 9,108.", "Check each choice.", "Circle b."], "Read each choice aloud.",
          "Read aloud.", "Choosing a) (80). Note it for tomorrow.", reveals="Value of each digit with a 0 ten.", tools=[PV(9108)]),
    ],
}
for _sec, _ss in SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)
big_boxes(L)
finish(L)

L["warm4_guides"] = [
    gd(intro="In this box we multiply.", steps=["Read 8 × 6.", "5 × 6 = 30, 3 × 6 = 18.", "30 + 18 = 48."], point="8 × 6 is 8 groups of 6: split 8 into 5 and 3.",
       ell="Frame: “8 × 6 = ___.”", tier2="Give a multiplication chart.", watch="Writing 14 (8 + 6). Response: “8 groups of 6.”",
       tools=[{"k": "multchart", "col": 6, "hit": [8, 6]}, {"k": "array", "rows": 8, "cols": 6, "showTotal": True}],
       support=S(["Make 8 rows of 6 counters.", "Count in 6s: 6, 12 ... 48."], ["Draw 8 rows of 6 dots.", "Ring 5 rows (30) and 3 rows (18)."], "“5 sixes and 3 sixes make 8 sixes.”",
                 "Double 4 × 6 = 24.", [{"k": "array", "rows": 8, "cols": 6, "showTotal": True}])),
    gd(intro="In this box we count right angles.", steps=["Look at each corner.", "Check it with a paper corner.", "A square has 4 right angles."],
       point="A right angle is a square corner. A square has 4 square corners.", ell="Frame: “A square has ___ right angles.”", tier2="Give a paper right-angle checker.",
       watch="Writing 2. Response: “Check every corner.”", tools=[{"k": "shapes2d", "shapes": ["square"]}, {"k": "angle", "deg": 90}],
       support=S(["Fold a paper to make a right-angle checker.", "Put it in each corner of a square tile.", "Count: 4."], ["Draw a square.", "Mark each corner with a small square."],
                 "“A square corner is a right angle.”", "Find right angles in the classroom first.", [{"k": "angle", "deg": 90}])),
    gd(intro="In this box we recall a time fact.", steps=["The long hand goes once around the clock in 1 hour.", "Count in 5s around: 60.", "Write 60."],
       point="There are 60 minutes in 1 hour: the minute hand goes all the way around.", ell="Frame: “1 hour = ___ minutes.”", tier2="Give a geared clock.",
       watch="Writing 100 or 12. Response: “Count the minutes around the clock in 5s.”", tools=[{"k": "clock", "time": "3:00", "to": "4:00"}],
       support=S(["Turn the long hand on a geared clock from 12 all the way around.", "Count in 5s: 5, 10 ... 60."], ["Write 5, 10, 15 ... around a clock face."],
                 "“One full turn of the long hand is 60 minutes, 1 hour.”", "Use a timer for 1 minute first.", [{"k": "clock", "time": "3:00", "to": "4:00"}])),
    gd(intro="In this box we find the perimeter.", steps=["Write each side: 6, 3, 6, 3.", "Add: 6 + 3 + 6 + 3 = 18.", "Write 18 cm."], point="Perimeter is the distance all around: add all 4 sides.",
       ell="Frame: “The perimeter is ___ cm.”", tier2="Walk a finger around the sides.", watch="Writing 9 (2 sides) or 18 square cm. Response: “All 4 sides. Perimeter is in cm.”",
       tools=[{"k": "grid", "cols": 6, "rows": 3}],
       support=S(["Lay a string around the rectangle.", "Measure the string: 18 cm."], ["Write the length on every side.", "Check off each side as you add."], "“All the way around: 4 sides.”",
                 "Double 6 + 3 = 9.", [{"k": "grid", "cols": 6, "rows": 3}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Numbers to 10,000 are Grade 4 (4.NBT.A.2)."
