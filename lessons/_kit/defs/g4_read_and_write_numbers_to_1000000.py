"""Grade 4 · Read and write numbers to 1,000,000 (G4 W01).
Sources: WRM Year 5 Autumn Block 1 (Place value) Step 5 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub), plus the Grade 4 NBT domain test (Q3: expanded form, word form, standard form; see
handoff/team/tests/gaps_by_lesson.md). Read and write a 6-digit number in two parts split at the comma (481,384 is
481 thousand and 384); 0 placeholders (700,011; 506,101); teen and -ty words (317,413); standard form, word form and
expanded form. US number words (no “and” inside a whole number). Simplified for Grade 4 (SPED / ELL). Test formats
practised: expanded form, word form, standard form, 4-option multiple choice, circle all that apply, True / False,
"Explain". Year build yb78."""
from defs._yb78 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pvc, pwl,
                        PVT, lines, Q, bx, eq_svg, expand)

C6 = ["HTh", "TTh", "Th", "H", "T", "O"]
WRD = lines(1)

WARM4 = [
    calc("9 × 8 =", "72", "Multiply", "fluency"),
    Wm(wq("A notebook costs QR 7. Pay QR 20. Find the change.", None, "QR {B}"), "13", "QR 20 − QR 7 = QR ___", "Money", "earlier grade"),
    Wm(wq("How many centimeters are in 1 meter?", None, "{B} cm"), "100", "1 meter = ___ centimeters", "Length", "last term"),
    Wm(wq("Circle the fraction equal to 1 whole.", None, None) + choices(["3/4", "4/4", "1/4"]), "4/4",
       "Which fraction is 1 whole: 3/4, 4/4 or 1/4?", "Fractions", "last term"),
]

L = dict(
    id="G4_Read_and_write_numbers_to_1000000", warm_h=30, check_h=46,
    tools=["pvchart", "partwhole", "grid"],
    grade="Grade 4",
    title="Read and write numbers to 1,000,000",
    ican="I can read and write numbers to 1,000,000 in standard form, word form and expanded form.",
    ccss="4.NBT.A.2",
    wrm="WRM Year 5 · Autumn Block 1 · Step 5",
    prereq=[
        Q("Write 384 in words.", "three hundred eighty-four", "Say 384 in words.", None, None),
        Q("What is the value of the first 2 in 214,254?", "200,000", "The value of the first 2 in 214,254 is ___.", None, bx("200,000")),
        Q("Complete.", "4,010", "4,000 + 10 = ___", None, "4,000 + 10 = {B}"),
    ],
    intro=dict(
        vocab=[("standard form", "a number in digits: 481,384"), ("word form", "a number in words: four hundred eighty-one thousand, three hundred eighty-four"),
               ("expanded form", "a number as the sum of its place values: 400,000 + 80,000 + 1,000 + 300 + 80 + 4")],
        svg=pwl("481,384", ["481,000", "384"], fs=40),
        rule="Split at the comma. Read the part before the comma and say “thousand”. Then read the part after the comma.",
        stem="The part before the comma is ___ thousand. The part after is ___. The number is ___.",
    ),
    ido=[
        dict(prompt="Write 481,384 in words.", svg=pwl("481,384", ["481,000", "384"], fs=40), work=WRD,
             a="four hundred eighty-one thousand, three hundred eighty-four",
             notes="Before the comma: 481, say “thousand”. After the comma: 384. Put a comma in the words where the number has one."),
        dict(prompt="Write 506,101 in words. Then write it in expanded form.", svg=pvc(506101, C6, group=True, mode="digits"),
             work=WRD + fr("506,101 = 500,000 + {B} + 100 + 1"),
             a="five hundred six thousand, one hundred one; 6,000",
             notes="The 0s hold empty places: we do not say them. 5 hundred thousands, 6 thousands, 1 hundred, 1 one."),
    ],
    wedo=[
        dict(prompt="Write 134,923 in expanded form.", svg=expand(134923, per=2)[0], work="", calc=False,
             a="100,000 + 30,000 + 4,000 + 900 + 20 + 3"),
        dict(prompt="Write in standard form.", svg=eq_svg([["80,000", "+", "2,000"], ["+", "100", "+", "60"], ["+", "3", "=", None]]), work="", calc=False, a="82,163"),
        dict(prompt="Dhiyab writes “seventeen thousand” as 70,000. Write it in standard form.", work=fr(f"seventeen thousand = {bx('17,000')}"),
             a="17,000"),
        dict(prompt="Write the number in standard form.", work=fr("three hundred seventeen thousand, four hundred thirteen") + fr(bx("317,413")),
             a="317,413"),
    ],
    youdo=[
        dict(stars=1, prompt="Write 426,281 in words.", svg=pwl("426,281", ["426,000", "281"], fs=40), work=WRD,
             a="four hundred twenty-six thousand, two hundred eighty-one"),
        dict(stars=1, prompt="Write in standard form.", svg=eq_svg([["200,000", "+", "50,000"], ["+", "3,000", "+", "400"], ["+", "70", "+", "1", "=", None]]), work="", calc=False, a="253,471"),
        dict(stars=1, prompt="Write 362,519 in expanded form.", svg=expand(362519, per=2)[0], work="", calc=False,
             a="300,000 + 60,000 + 2,000 + 500 + 10 + 9"),
        dict(stars=2, prompt="Circle seven hundred thousand, eleven.", work=mc(["711,000", "700,011", "70,011", "700,110"]),
             a="b) 700,011"),
        dict(stars=2, prompt="Circle all the ways to show 45,060.", work=choices(["40,000 + 5,000 + 60", "forty-five thousand, sixty", "4,000 + 500 + 60", "45 thousands, 6 tens"]),
             a="40,000 + 5,000 + 60; forty-five thousand, sixty; 45 thousands, 6 tens"),
        dict(stars=2, prompt="Write 608,030 in words.", work=WRD, a="six hundred eight thousand, thirty"),
        dict(stars=3, prompt="900,000 + 4,000 + 6 = 904,600. Circle True or False.", work=TF + fr(f"900,000 + 4,000 + 6 = {bx('904,006')}"),
             a="False. There are no hundreds or tens: 904,006."),
        dict(stars=3, prompt="Explain how the comma helps you read 213,640.", work=fr("Before the comma is {B} thousand.") + lines(1),
             a="213. The comma splits the thousands from the ones: two hundred thirteen thousand, six hundred forty."),
    ],
    exit=[
        dict(wide=True, prompt="Write 207,045 in expanded form and in words.", svg=expand(207045, per=4)[0], work=WRD,
             a="200,000 + 7,000 + 40 + 5; two hundred seven thousand, forty-five"),
        dict(wide=True, prompt="Write three hundred six thousand, fifteen in standard form.", svg=pvc(None, C6, mode="write"), work="",
             a="306,015"),
    ],
)
L["prereq"][0]["q"] += WRD
L["student_intro"] = "In this lesson we will read and write numbers to 1,000,000. We use standard form, word form and expanded form."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, QR note cards for box 2, a meter stick for box 3 and fraction strips for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 5 · Read and write numbers to 1,000,000"
L["guide_url"] = "https://drive.google.com/file/d/1E3linpNazLTW3bRetOmtRGj7h0B36MnO/view"
L["guide"] = guide(
    one="A big number is read and written in 2 parts split at the comma: “The part before the comma is ___ thousand. The part after is ___. The number is ___.” Standard, word and expanded form show the same number.",
    dnm="split at the comma; say “thousand” at the comma. Keep 0 placeholders (700,011). US words: no “and” inside a whole number (“and” is for the decimal point later).",
    model="A part-whole model split at the comma (481,384 = 481,000 and 384); a grouped place value chart.",
    avoid="Spelling drills; reading straight across without stopping at the comma; “and” between the parts.",
    strands=["multiply (fluency)", "money (last term)", "length (last term)", "fractions (last term)"],
    checks=["384 in words.", "The first 2 in 214,254 is 200,000.", "4,000 + 10 = 4,010."],
    gate="if students cannot say a 3-digit number in words, practice hundreds, tens and ones words first.",
    vocab=[("standard form", "digits: 481,384"), ("word form", "words"), ("expanded form", "the sum of the place values")],
    words=["“What is before the comma? What is after?”", "“Read the thousands part first, then the ones part.”", "“Which places hold 0? We do not say them.”"],
    routine="Circle the comma, read the thousands part, say “thousand”, read the ones part, write it.",
    route=["481,384: split at the comma, then words.", "506,101: words with 0 placeholders, then expanded form.", "134,923 in expanded form.",
           "Expanded form to standard form.", "Dhiyab's “seventeen thousand”.", "317,413: thirteen or thirty?"],
    ido_watch=["<b>Says “four hundred eighty-one three hundred ...”:</b> “Say thousand at the comma.”", "<b>Says “zero”:</b> “We do not say empty places.”"],
    talk="Partner A covers the ones part and reads the thousands part; partner B reads the ones part; then both write.",
    wedo_watch=["<b>Writes 82,1063:</b> “One digit for each place. Use a chart.”", "<b>Writes 317,430:</b> “Thir-teen or thir-ty? Say it slowly.”"],
    stuck="Write the digits in a grouped chart first. Cover one group at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Grouped charts and a word card (one to nineteen, twenty to ninety) on the tables.",
    skip="Protect: read and write with the comma split, expanded form. Leave the True or False and Explain until the 2-part read is secure.",
    exits=["200,000 + 7,000 + 40 + 5; two hundred seven thousand, forty-five. Shows: expanded and word form with 0s.", "306,015. Shows: words to standard form."],
    show="Show 140,050 in a chart. “Read it. Which places do we not say? Why?”",
    stems="“The part before the comma is ___ thousand.” “The part after the comma is ___.” “The number is ___.”",
    support="A grouped place value chart, a number word card (one to nineteen, twenty to ninety), mini whiteboards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: standard form, word form, expanded form.",
                      point="The comma splits the number into a thousands part and a ones part. 481,384 = 481 thousand + 384.",
                      ell="Circle the comma. Say “thousand” at the comma together. Arabic support on the vocab card.",
                      student="“The part before the comma is 481 thousand. The part after is 384.” Choral, partner, on your own.",
                      tier2="Cover the ones part with a card. Read one part at a time.",
                      watch="Students who read without stopping at the comma. Response: “Stop at the comma. Say thousand.”")

NOTES = {
    "prereq": [
        N("In this problem we write a 3-digit number in words.", "384 = 3 hundreds, 8 tens, 4 ones: three hundred eighty-four.", ["Say the hundreds.", "Say the tens and ones.", "Write it."],
          "Word card with number words.", "Say it first, then write.", "Writing “three eight four”. Response: “Say the place words.”", tools=[PVT(384, ["H", "T", "O"])],
          stuck="Gate: if 3-digit words are not secure, practice them first."),
        N("In this problem we find a value.", "The first 2 is in the hundred thousands place: 200,000.", ["Find the 2.", "Count its place.", "Write the value."],
          "Frame: “The 2 is worth ___.”", "Grouped chart.", "Writing 2,000. Response: “Count the places from the right.”", tools=[PVT(214254, C6)]),
        N("In this problem we join 2 parts.", "4 thousands and 1 ten: 4,010. 0s hold the hundreds and ones.", ["Write the thousands.", "Put 10 in the tens and ones."],
          "Frame: “4,000 + 10 = ___.”", "Chart.", "Writing 4,10 or 40,010. Response: “One digit in each place.”", tools=[PVT(4010, ["Th", "H", "T", "O"])]),
    ],
    "ido": [
        N("In this problem we write a number in words.", "481,384 = 481 thousand and 384 ones. We read each part like a 3-digit number.",
          ["Circle the comma.", "Read 481, say “thousand”.", "Read 384.", "Write it with a comma."], "Point to each part as you read.",
          "Cover the ones part.", "Saying “and” between the parts. Response: “Say thousand, then the next part.”", say="“What is before the comma?”",
          tools=[{"k": "partwhole", "whole": 481384, "parts": [481000, 384]}]),
        N("In this problem we read 0 placeholders.", "506,101: the 0s hold the ten thousands and tens. We do not say them: five hundred six thousand, one hundred one.",
          ["Read 506, say “thousand”.", "Read 101.", "Expanded: 500,000 + 6,000 + 100 + 1."], "Frame: “The 0 holds the ___.”", "Chart: point to every place.",
          "Saying “fifty-six thousand”. Response: “Is the 5 in the hundred thousands?”", student="“We do not say the empty places.”", tools=[PVT(506101, C6)]),
    ],
    "wedo": [
        N("In this problem we write expanded form.", "Each digit times its place: 100,000 + 30,000 + 4,000 + 900 + 20 + 3.",
          ["Write the number in a chart.", "Write each value.", "Join with +."], "Frame: “The ___ is worth ___.”", "Chart with values under it.",
          "Writing 1 + 3 + 4 ... Response: “Write the value, not the digit.”", tools=[PVT(134923, C6)]),
        N("In this problem we write standard form.", "8 ten thousands, 2 thousands, 1 hundred, 6 tens, 3 ones: 82,163.", ["Put each part in its place.", "Read the number."],
          "Frame: “The number is ___.”", "Chart: one digit per place.", "Writing 80,2000... Response: “Each part fills one place.”", tools=[PVT(82163, C6)]),
        N("In this problem we fix Dhiyab's mistake.", "seventeen thousand = 17 thousands = 17,000. Dhiyab heard seventy, not seventeen: 70,000.", ["17 before the comma.", "000 after the comma.", "Write 17,000."],
          "Frame: “seventeen thousand is ___.”", "Chart.", "Writing 70,000. Response: “seven-teen or seven-ty?”", tools=[PVT(17000, C6)]),
        N("In this problem we listen for teen and -ty.", "three hundred seventeen thousand: 317 thousand. four hundred thirteen: 413. 317,413.",
          ["Write the thousands part: 317.", "Comma.", "Write 413."], "Say “thir-TEEN” and “THIR-ty” slowly.", "Word card for teen and -ty words.",
          "Writing 370,430. Response: “teen is 1 ten.”", tools=[PVT(317413, C6)]),
    ],
    "youdo": [
        N("In this problem we write a number in words.", "426 thousand, 281: four hundred twenty-six thousand, two hundred eighty-one.",
          ["Read 426, say “thousand”.", "Read 281.", "Write it."], "Frame: “___ thousand, ___.”", "Word card.", "Missing “thousand”. Response: “Say it at the comma.”",
          tell="“Stop at the comma.”", tools=[{"k": "partwhole", "whole": 426281, "parts": [426000, 281]}]),
        N("In this problem we write standard form.", "2 hundred thousands, 5 ten thousands, 3 thousands, 4 hundreds, 7 tens, 1 one: 253,471.",
          ["Put each part in its place.", "Read the number."], "Frame: “The number is ___.”", "Chart.", "Writing a long string of 0s. Response: “One digit per place.”",
          tell="“One digit for each part.”", tools=[PVT(253471, C6)]),
        N("In this problem we write expanded form.", "300,000 + 60,000 + 2,000 + 500 + 10 + 9.", ["Chart.", "Write each value.", "Join with +."],
          "Frame: “The ___ is worth ___.”", "Chart with values.", "Writing 3 + 6 + ... Response: “Value, not digit.”", tell="“6 digits, 6 parts.”", tools=[PVT(362519, C6)]),
        N("In this problem we choose standard form.", "seven hundred thousand = 700,000; eleven = 11 in the tens and ones: 700,011.", ["Write 700.", "Comma.", "011.", "Circle b)."],
          "Read the choices aloud.", "Chart.", "Circling 711,000. Response: “Is eleven thousands or ones?”", tell="“After the comma we need 3 digits.”",
          tools=[PVT(700011, C6)]),
        N("In this problem we find all the ways.", "45,060 = 40,000 + 5,000 + 60 = forty-five thousand, sixty = 45 thousands and 6 tens. 4,000 + 500 + 60 is 4,560.",
          ["Check each card.", "Make each one a number.", "Circle all that are 45,060."], "Pre-teach “circle all”. Frame: “This is ___.”",
          "Build 45,060 with counters.", "Circling 4,000 + 500 + 60. Response: “Is the 4 worth 40,000?”", tell="“More than 1 is right.”", tools=[PVT(45060, C6)]),
        N("In this problem we write words with 0s.", "608 thousand, 30: six hundred eight thousand, thirty.", ["Read 608, say “thousand”.", "Read 030: thirty."],
          "Frame: “___ thousand, ___.”", "Chart.", "Writing “sixty-eight thousand”. Response: “The 0 holds the ten thousands.”", tell="“We do not say 0.”", tools=[PVT(608030, C6)]),
        N("In this problem we check an equation.", "900,000 + 4,000 + 6: no hundreds, no tens. 904,006, not 904,600.", ["Put each part in a chart.", "Read the number.", "Circle False."],
          "Frame: “It is false because ___.”", "Chart.", "Circling True. Response: “Where does the 6 go?”", tell="“Put each part in its place.”",
          reveals="Expanded form to standard form with 0 placeholders. Skip if overloaded.", tools=[PVT(904006, C6)]),
        N("In this problem we explain the comma.", "The comma splits 213 thousand from 640, so we read 2 small numbers and say “thousand” between them.",
          ["Find the comma.", "Read the part before it.", "Write the reason."], "Frame: “Before the comma is ___ thousand.”", "Cover one part.",
          "Writing “it looks nice”. Response: “What does the comma split?”", tell="“Use the words thousand and ones.”", tools=[{"k": "partwhole", "whole": 213640, "parts": [213000, 640]}]),
    ],
    "exit": [
        N("In this problem we write expanded form and words.", "200,000 + 7,000 + 40 + 5; two hundred seven thousand, forty-five.", ["Chart.", "Expanded form.", "Words."],
          "Read the question aloud.", "Read aloud; no prompting.", "Saying “twenty-seven thousand”. Note it.", tools=[PVT(207045, C6)], reveals="Expanded and word form with 0 placeholders."),
        N("In this problem we write standard form.", "306 thousand, 15: 306,015.", ["306.", "Comma.", "015."], "Read aloud.", "Read aloud.",
          "Writing 306,15 or 360,015. Note it.", tools=[PVT(306015, C6)], reveals="Words to standard form, teen and placeholders."),
    ],
}


# ---- 26 Nov (QA qw7): Visual / concrete support card on every problem; warm-up wording and tools (pre-loaded)
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


PS = lambda n, cols=C6: {"k": "pvchart", "digits": n, "cols": list(cols)}
PW = lambda w, parts: {"k": "partwhole", "whole": w, "parts": parts}
SUP = {
    "prereq": [
        S(["Build 384 with base 10: 3 flats, 8 rods, 4 cubes.", "Say each part: three hundred, eighty, four."], ["Chart H T O. Write the word under each digit's value."],
          "“Say the hundreds, then the tens and ones.”", [PS("384", ["H", "T", "O"])]),
        S(["Build 214,254 with counters in a grouped chart.", "Point to the 2 in the HTh column: 2 hundred thousands."], ["Chart: shade the HTh column. Write 200,000."],
          "“The place tells the value.”", [PS("214,254")]),
        S(["Put 4 thousand counters and 1 ten counter on a chart.", "Read the chart: 4,010."], ["Chart: 4 | 0 | 1 | 0. The 0s hold empty places."],
          "“The 0s hold the hundreds and the ones.”", [PS("4,010", ["Th", "H", "T", "O"])]),
    ],
    "ido": [
        S(["Build 481,384 with counters.", "Cover the H T O part with a card. Read 481, say thousand.", "Uncover. Read 384."],
          ["Part-whole: 481,384 = 481,000 and 384.", "Write the words under each part."], "“Before the comma: thousands. After: ones.”", [PW(481384, [481000, 384]), PS("481,384")]),
        S(["Build 506,101 with counters: 5 HTh, 6 Th, 1 H, 1 O.", "Point to the empty columns: we do not say them."],
          ["Chart: write each value under its digit: 500,000, 6,000, 100, 1.", "Join them with +."], "“Empty places hold a 0. We do not say 0.”", [PS("506,101")]),
    ],
    "wedo": [
        S(["Build 134,923 with counters.", "Make a card for each column's value: 100,000, 30,000, 4,000, 900, 20, 3."], ["Chart with each value written under it. Join with +."],
          "“Write the value, not the digit.”", [PS("134,923"), PW(134923, [100000, 30000, 4000, 900, 20, 3])]),
        S(["Put each part on the chart with counters: 8 TTh, 2 Th, 1 H, 6 T, 3 O.", "Read the chart: 82,163."], ["Write each part in its column."],
          "“Each part fills one place.”", [PS("82,163")]),
        S(["Build seventeen thousand: 1 TTh counter, 7 Th counters.", "Build seventy thousand: 7 TTh counters. Different!"],
          ["Chart: 17,000 above 70,000. Compare the columns."], "“Seven-teen is 1 ten and 7. Seven-ty is 7 tens.”", [PS("17,000"), PS("70,000")]),
        S(["Build 317 thousand: 3 HTh, 1 TTh, 7 Th counters.", "Build 413: 4 H, 1 T, 3 O.", "Read 317,413."], ["Chart: write 317 | 413 in the 2 groups."],
          "“Thir-teen has 1 ten. Thir-ty has 3 tens.”", [PS("317,413")]),
    ],
    "youdo": [
        S(["Build 426,281. Cover the ones part.", "Read 426, say thousand. Uncover. Read 281."], ["Part-whole: 426,000 and 281. Words under each part."],
          "“Stop at the comma. Say thousand.”", [PW(426281, [426000, 281])]),
        S(["Put each part on the chart with counters.", "Read 253,471."], ["Write each part in its column."], "“One digit for each part.”", [PS("253,471")]),
        S(["Build 362,519 with counters.", "Make a value card for each column."], ["Chart with each value under it. Join with +."],
          "“6 digits, 6 parts.”", [PS("362,519"), PW(362519, [300000, 60000, 2000, 500, 10, 9])]),
        S(["Build seven hundred thousand: 7 HTh counters.", "Build eleven: 1 T, 1 O.", "Read the chart: 700,011."], ["Chart: 700 | 011. Compare with each choice."],
          "“Eleven is in the ones part: 011.”", [PS("700,011")]),
        S(["Build 45,060 with counters.", "Build each card's number. Which ones match 45,060?"], ["Write each card as a number in a chart."],
          "“More than 1 card can be right. 4,000 + 500 + 60 is 4,560.”", [PS("45,060"), PS("4,560")]),
        S(["Build 608,030 with counters: 6 HTh, 8 Th, 3 T.", "Read 608, thousand; then 030: thirty."], ["Chart: 608 | 030. Words under each part."],
          "“We do not say the 0s.”", [PS("608,030")]),
        S(["Put 900,000, 4,000 and 6 on a chart with counters.", "Read the chart: 904,006."], ["Chart: 9 | 0 | 4 | 0 | 0 | 6. Compare with 904,600."],
          "“The 6 is in the ones, not the hundreds.”", [PS("904,006"), PS("904,600")]),
        S(["Build 213,640. Lay a pencil on the comma.", "Read each side: 213 thousand, then 640."], ["Part-whole: 213,000 and 640."],
          "“The comma splits the thousands from the ones.”", [PW(213640, [213000, 640])]),
    ],
    "exit": [
        S(["Build 207,045 with counters.", "Make a value card for each column with counters: 200,000, 7,000, 40, 5.", "Read 207 thousand, forty-five."],
          ["Chart with values under it. Words under each part."], "“Skip the empty places.”", [PS("207,045")]),
        S(["Build three hundred six thousand: 3 HTh, 6 Th.", "Build fifteen: 1 T, 5 O.", "Read 306,015."], ["Chart: 306 | 015."],
          "“Fifteen is in the ones part: 015.”", [PS("306,015")]),
    ],
}
for _sec, _l in SUP.items():
    for _d, _s in zip(NOTES[_sec], _l): _d["support"] = _s
attach(L, NOTES)

L["warm4_guides"] = [
    gd(intro="In this box we multiply 9 × 8.", steps=["Find column 9 on the chart.", "Go down to row 8.", "Write 72."],
       point="9 × 8 is 9 groups of 8. 10 groups of 8 are 80; take away 8: 72.", ell="Frame: “9 times 8 is 72.”",
       tier2="Use 10 × 8 = 80, then take away 8.", watch="Writing 64 or 81. Response: “Count 9 groups of 8.”",
       tools=[{"k": "multchart", "col": 9, "hit": [8, 9]}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}],
       support=S(["Make 10 rows of 8 counters: 80.", "Take 1 row away: 72."], ["Draw a 9 by 8 array. Split after 5 rows: 40 + 32."],
                 "“9 eights is 10 eights take away 8.”", [{"k": "array", "rows": 9, "cols": 8, "split": 5, "showTotal": True}])),
    gd(intro="In this box we find the change from QR 20.", steps=["The notebook costs QR 7.", "Count on from 7 to 20: 3 to 10, then 10 more.", "Write QR 13."],
       point="Change is what is left of the money we pay: 20 − 7 = 13.", ell="Frame: “The change is QR 13.”",
       tier2="Count on with QR notes from 7 to 20.", watch="Writing 27 (added). Response: “Change: what is left. Subtract.”",
       tools=[{"k": "coins", "bills": [10, 10], "price": 7}],
       support=S(["Pay with QR 20 in notes.", "Take away QR 7. Count what is left: QR 13."], ["Number line 7 to 20: jump 3, then 10."],
                 "“Count on from the price to what we pay.”", [{"k": "coins", "bills": [10, 10], "price": 7},
                                                              {"k": "numberline", "from": 7, "to": 20, "step": 1, "labels": "all", "jumps": [[7, 10, "3"], [10, 20, "10"]]}])),
    gd(intro="In this box we find how many centimeters are in 1 meter.", steps=["Look at a meter stick.", "Count the centimeters in 10s: 100.", "Write 100."],
       point="1 meter is 100 centimeters: a centimeter is a small part of a meter.", ell="Frame: “1 meter is 100 centimeters.”",
       tier2="Hold a meter stick and a 1 cm cube.", watch="Writing 10 or 1,000. Response: “Count the cm on the meter stick.”",
       tools=[{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}],
       support=S(["Lay 10 rods of 10 cm along a meter stick.", "Count in 10s: 100 cm."], ["Draw a 1 m bar split into 10 parts of 10 cm."],
                 "“100 centimeters make 1 meter.”", [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}])),
    gd(intro="In this box we find the fraction that is 1 whole.", steps=["1 whole: all the parts are shaded.", "4 quarters: all 4 parts.", "Circle 4 quarters."],
       point="When the numerator and denominator are the same, all the parts are there: 1 whole.", ell="Frame: “4 quarters is 1 whole.”",
       tier2="Fraction strips: lay 4 quarters on a whole strip.", watch="Circling 1 quarter. Response: “Is the whole shaded?”",
       tools=[{"k": "fractionbar", "den": 4, "shaded": 4}],
       support=S(["Lay 4 quarter strips on a whole strip.", "They cover it all: 1 whole."], ["Draw a bar in 4 parts. Shade all 4."],
                 "“All the parts: 1 whole.”", [{"k": "fractionbar", "den": 4, "shaded": 4}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "hit": [8, 9]}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "coins", "bills": [10, 10], "price": 7}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [10, 10], "answer": 20}, {"k": "numberline", "from": 7, "to": 20, "step": 1, "labels": "all", "jumps": [[7, 10, "3"], [10, 20, "10"]]}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "cm"}}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1, 100], [2, 200], [3, 300]]}],
        [{"k": "fractionbar", "den": 4, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "4/4"}]}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": 384, "show": "hidden", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 384, "split": True}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": "ends", "marks": [384]}],
        [{"k": "pvchart", "digits": 214254, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 214254, "split": True}, {"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "ends", "marks": [214254]}],
        [{"k": "pvchart", "digits": 4010, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 4010, "split": True}, {"k": "partwhole", "whole": "?", "parts": [4000, 10], "answer": 4010}],
    ],
    "ido": [
        [{"k": "partwhole", "whole": 481384, "parts": [481000, 384]}, {"k": "arrowcards", "n": 481384, "split": True}, {"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": "ends", "marks": [481384]}],
        [{"k": "pvchart", "digits": 506101, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 506101, "split": True}, {"k": "numberline", "from": 500000, "to": 600000, "step": 10000, "labels": "ends", "marks": [506101]}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": 134923, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 134923, "split": True}, {"k": "partwhole", "whole": 134923, "parts": [100000, 30000, 4000, 900, 20, 3]}],
        [{"k": "pvchart", "digits": 82163, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 82163, "split": True}, {"k": "numberline", "from": 80000, "to": 90000, "step": 1000, "labels": "ends", "marks": [82163]}],
        [{"k": "pvchart", "digits": 17000, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 17000, "split": True}, {"k": "numberline", "from": 10000, "to": 20000, "step": 1000, "labels": "ends", "marks": [17000]}],
        [{"k": "pvchart", "digits": 317413, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 317413, "split": True}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": "ends", "marks": [317413]}],
    ],
    "youdo": [
        [{"k": "partwhole", "whole": 426281, "parts": [426000, 281]}, {"k": "barmodel", "mode": "partwhole", "whole": 426281, "parts": [426000, 281]}],
        [{"k": "pvchart", "digits": 253471, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 253471, "split": True}, {"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "ends", "marks": [253471]}],
        [{"k": "pvchart", "digits": 362519, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 362519, "split": True}, {"k": "partwhole", "whole": 362519, "parts": [300000, 60000, 2000, 500, 10, 9]}],
        [{"k": "pvchart", "digits": 700011, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 700011, "split": True}, {"k": "numberline", "from": 700000, "to": 800000, "step": 10000, "labels": "ends", "marks": [700011]}],
        [{"k": "pvchart", "digits": 45060, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 45060, "split": True}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [45060]}],
        [{"k": "pvchart", "digits": 608030, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 608030, "split": True}, {"k": "numberline", "from": 600000, "to": 700000, "step": 10000, "labels": "ends", "marks": [608030]}],
        [{"k": "pvchart", "digits": 904006, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 904006, "split": True}, {"k": "partwhole", "whole": "?", "parts": [900000, 4000], "answer": 904000}],
        [{"k": "partwhole", "whole": 213640, "parts": [213000, 640]}, {"k": "barmodel", "mode": "partwhole", "whole": 213640, "parts": [213000, 640]}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": 207045, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 207045, "split": True}, {"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "ends", "marks": [207045]}],
        [{"k": "pvchart", "digits": 306015, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 306015, "split": True}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": "ends", "marks": [306015]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 8, "split": 5, "showTotal": True}, {"k": "array", "rows": 9, "cols": 8, "split": 5, "showTotal": True}),
        ({"k": "coins", "bills": [10, 10], "price": 7}, {"k": "numberline", "from": 7, "to": 20, "step": 1, "labels": "all", "jumps": [[7, 10, "3"], [10, 20, "10"]]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "cm"}}, {"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}]),
        ([{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, {"k": "fractionbar", "den": 4, "shaded": 4}], {"k": "fractionbar", "den": 4, "shaded": 4}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "384", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": "384", "cols": ["H", "T", "O"]}),
        ({"k": "pvchart", "digits": "214,254", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "214,254", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "4,010", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "4,010", "cols": ["Th", "H", "T", "O"]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "481,384", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 481384, "parts": [481000, 384]}),
        ({"k": "pvchart", "digits": "506,101", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "506,101", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "134,923", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "134,923", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "82,163", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 82163, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "17,000", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "17,000", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "317,413", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "317,413", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
    ],
    "youdo": [
        ({"k": "partwhole", "whole": 426281, "parts": [426000, 281]}, {"k": "partwhole", "whole": 426281, "parts": [426000, 281]}),
        ({"k": "pvchart", "digits": "253,471", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 253471, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "362,519", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "362,519", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "700,011", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "700,011", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "45,060", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "45,060", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "608,030", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "608,030", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "904,006", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "904,006", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "partwhole", "whole": 213640, "parts": [213000, 640]}, {"k": "partwhole", "whole": 213640, "parts": [213000, 640]}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "207,045", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "207,045", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": "306,015", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "306,015", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
    ],
})
# ---- end best tools ----

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402,F401
_RB = lambda n, a, b: [PS(f"{n:,}"), PW(n, [a, b]), {"k": "arrowcards", "n": n, "split": True}]
# decision 7: a partly worked We Do 1 (the I Do 1 type): the thousands part is written in words; students write the part after the comma
add_problem(L, "wedo", dict(prompt="Write 352,619 in words.", svg=pwl("352,619", ["352,000", "619"], fs=40),
                            work=fr("three hundred fifty-two thousand,") + WRD, a="three hundred fifty-two thousand, six hundred nineteen",
                            notes="Partly worked: the part before the comma is written (three hundred fifty-two thousand). Students write the part after the comma."),
            dict(intro="In this problem we finish the last step.", point="The part before the comma is done: three hundred fifty-two thousand. The part after the comma is 619: six hundred nineteen.",
                 steps=["Read the part that is done: 352 thousand.", "Point to the part after the comma: 619.", "Say it: six hundred nineteen.", "Students write it."],
                 say="“The thousands part is done. Read the part after the comma.”", student="“three hundred fifty-two thousand, six hundred nineteen.”",
                 ell="Word card: six, nineteen. Frame: “After the comma is ___.”", tier2="Cover the thousands part with a card. Read 619 like a 3-digit number.",
                 watch="Writing “six hundred ninety” (nineteen or ninety). Response: “Thir-teen or thir-ty? Say 19 slowly: 1 ten and 9.”",
                 stuck="Reteach the prerequisite: write 3-digit numbers in words. Build 619 with base 10 and say each part: six hundred, nineteen.", tools=[PW(352619, [352000, 619])]),
            S(["Build 352,619 with counters. Cover the H T O part: 352 thousand is done.", "Uncover. Read 619."], ["Part-whole: 352,000 and 619. Write the words under 619."],
              "“Stop at the comma. Then read the ones part.”", [PW(352619, [352000, 619]), PS("352,619")]),
            best=_RB(352619, 352000, 619), tools=(PS("352,619"), PW(352619, [352000, 619])), at=0)
# decision 7: 3 ★ problems of one type in a row (write a 6-digit number in words, the I Do 1 type): 426,281, then 2 new
for _i, (_n, _w) in enumerate([(735148, "seven hundred thirty-five thousand, one hundred forty-eight"), (219563, "two hundred nineteen thousand, five hundred sixty-three")], 1):
    _a, _b = _n // 1000 * 1000, _n % 1000
    add_problem(L, "youdo", dict(stars=1, prompt=f"Write {_n:,} in words.", svg=pwl(f"{_n:,}", [f"{_a:,}", f"{_b}"], fs=40), work=WRD, a=_w),
                dict(intro="In this problem we write a number in words.", point=f"★ {_n // 1000} thousand, {_b}: {_w}.",
                     steps=[f"Read {_n // 1000}, say “thousand”.", f"Read {_b}.", "Write it."], tell="“Stop at the comma.”", ell="Frame: “___ thousand, ___.”",
                     tier2="Word card.", watch="Missing “thousand”. Response: “Say it at the comma.”",
                     stuck="Reteach the prerequisite: write 3-digit numbers in words. Build the ones part with base 10 and say each part.", tools=[PW(_n, [_a, _b])]),
                S([f"Build {_n:,}. Cover the ones part.", f"Read {_n // 1000}, say thousand. Uncover. Read {_b}."], [f"Part-whole: {_a:,} and {_b}. Words under each part."],
                  "“Stop at the comma. Say thousand.”", [PW(_n, [_a, _b])]),
                best=_RB(_n, _a, _b), tools=(PS(f"{_n:,}"), PW(_n, [_a, _b])), at=_i)
_W = "Reteach the prerequisite: write 3-digit numbers in words. Build 384 with base 10 and say each part: three hundred, eighty-four."
_V = "Reteach the prerequisite: a digit's value. Put the number in a grouped place value chart and say what each digit is worth."
_Z = "Reteach the prerequisite: 0 holds a place. Build the number with counters and write 0 in each empty column."
fill_teacher(L, {
    "prereq": [("“Say it first. Then write it.”", None), ("“Count the places from the right. What is the 2 worth?”", "Reteach the prerequisite: the place names. Point to each column head of a grouped chart and say it."),
               ("“4 thousands and 1 ten. Which places are empty?”", _Z)],
    "ido": [(None, _W), ("“Which places hold 0? We do not say them.”", _Z)],
    "wedo": [(None, None), ("“Write the value of each digit. Join them with +.”", _V), ("“Put each part in its place. Read the number.”", _Z),
             ("“Seven-teen or seven-ty?”", "Reteach the prerequisite: teen and -ty numbers. Build 17 and 70 with rods and cubes and compare them."),
             ("“Write the thousands part. Then the comma. Then the ones part.”", "Reteach the prerequisite: teen and -ty numbers. Build 13 and 30 with rods and cubes and compare them.")],
    "youdo": [(None, _W), (None, None), (None, None), (None, _Z), (None, _V), (None, _Z), (None, _V), (None, _Z), (None, _Z), (None, _W)],
    "exit": [("“Read it yourself. Skip the empty places.”", _Z), ("“Read it yourself. Thousands part first.”", _W)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "write in words" problems
