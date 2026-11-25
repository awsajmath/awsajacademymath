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
    Wm(wq("A notebook costs QR 3.50. Pay QR 5. Find the change.", None, "QR {B}"), "1.50", "QR 5 − QR 3.50 = QR ___", "Money", "last term"),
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
        Q("What is the value of the 2 in 214,254?", "200,000", "The value of the 2 in 214,254 is ___.", None, bx("200,000")),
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
        dict(prompt="Tiny writes “seventeen thousand” as 570. Write it in standard form.", work=fr(f"seventeen thousand = {bx('17,000')}"),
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
        dict(stars=2, prompt="Which is seven hundred thousand, eleven? Circle.", work=mc(["711,000", "700,011", "70,011", "700,110"]),
             a="b) 700,011"),
        dict(stars=2, prompt="Circle all the ways to show 45,060.", work=choices(["40,000 + 5,000 + 60", "forty-five thousand, sixty", "4,000 + 500 + 60", "45 thousands, 6 tens"]),
             a="40,000 + 5,000 + 60; forty-five thousand, sixty; 45 thousands, 6 tens"),
        dict(stars=2, prompt="Write 608,030 in words.", work=WRD, a="six hundred eight thousand, thirty"),
        dict(stars=3, prompt="True or False? 900,000 + 4,000 + 6 = 904,600.", work=TF + fr(f"900,000 + 4,000 + 6 = {bx('904,006')}"),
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
finish_warm(L, WARM4, "Give a multiplication chart for box 1, QR coin and note cards for box 2, a meter stick for box 3 and fraction strips for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 5 · Read and write numbers to 1,000,000"
L["guide_url"] = "https://drive.google.com/file/d/1E3linpNazLTW3bRetOmtRGj7h0B36MnO/view"
L["guide"] = guide(
    one="A big number is read and written in 2 parts split at the comma: “The part before the comma is ___ thousand. The part after is ___. The number is ___.” Standard, word and expanded form show the same number.",
    dnm="split at the comma; say “thousand” at the comma. Keep 0 placeholders (700,011). US words: no “and” inside a whole number (“and” is for the decimal point later).",
    model="A part-whole model split at the comma (481,384 = 481,000 and 384); a grouped place value chart.",
    avoid="Spelling drills; reading straight across without stopping at the comma; “and” between the parts.",
    strands=["multiply (fluency)", "money (last term)", "length (last term)", "fractions (last term)"],
    checks=["384 in words.", "The 2 in 214,254 is 200,000.", "4,000 + 10 = 4,010."],
    gate="if students cannot say a 3-digit number in words, practice hundreds, tens and ones words first.",
    vocab=[("standard form", "digits: 481,384"), ("word form", "words"), ("expanded form", "the sum of the place values")],
    words=["“What is before the comma? What is after?”", "“Read the thousands part first, then the ones part.”", "“Which places hold 0? We do not say them.”"],
    routine="Circle the comma, read the thousands part, say “thousand”, read the ones part, write it.",
    route=["481,384: split at the comma, then words.", "506,101: words with 0 placeholders, then expanded form.", "134,923 in expanded form.",
           "Expanded form to standard form.", "Tiny's “seventeen thousand”.", "317,413: thirteen or thirty?"],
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

attach(L, {
    "prereq": [
        N("In this problem we write a 3-digit number in words.", "384 = 3 hundreds, 8 tens, 4 ones: three hundred eighty-four.", ["Say the hundreds.", "Say the tens and ones.", "Write it."],
          "Word card with number words.", "Say it first, then write.", "Writing “three eight four”. Response: “Say the place words.”",
          stuck="Gate: if 3-digit words are not secure, practice them first."),
        N("In this problem we find a value.", "The 2 is in the hundred thousands place: 200,000.", ["Find the 2.", "Count its place.", "Write the value."],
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
        N("In this problem we fix Tiny's mistake.", "seventeen thousand = 17 thousands = 17,000. Tiny wrote 570 (7 tens?).", ["17 before the comma.", "000 after the comma.", "Write 17,000."],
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
          "Writing “it looks nice”. Response: “What does the comma split?”", tell="“Use the words thousand and ones.”"),
    ],
    "exit": [
        N("In this problem we write expanded form and words.", "200,000 + 7,000 + 40 + 5; two hundred seven thousand, forty-five.", ["Chart.", "Expanded form.", "Words."],
          "Read the question aloud.", "Read aloud; no prompting.", "Saying “twenty-seven thousand”. Note it.", reveals="Expanded and word form with 0 placeholders."),
        N("In this problem we write standard form.", "306 thousand, 15: 306,015.", ["306.", "Comma.", "015."], "Read aloud.", "Read aloud.",
          "Writing 306,15 or 360,015. Note it.", reveals="Words to standard form, teen and placeholders."),
    ],
})
