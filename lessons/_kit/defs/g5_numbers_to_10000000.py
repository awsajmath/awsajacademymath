"""Grade 5 · Numbers to 10,000,000 (G5 W01).
Sources: WRM Year 6 Autumn Block 1 (Place value) Step 2 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). A million is a unit like a thousand: a 7-digit number is read in 3 groups (millions,
thousands, ones) split by commas; commas go in groups of 3 from the right (Ron's odometer 367842 is 367,842, not
3,678,42); 0 placeholders (2,080,201); the value of a digit; partition with a part-whole model. Comparing and rounding
come later. Simplified for Grade 5 (SPED / ELL). Test formats practised: 4-option multiple choice, circle all that
apply, True / False, "Explain". Year build yb78."""
from defs._yb78 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pvc, pwl,
                        eq_svg, expand, PVT, lines, Q, bx, KEYS)
from defs._yb48 import rect

C7 = KEYS

WARM4 = [
    calc("245 × 3 =", "735", "Multiply", "fluency"),
    Wm(wq("Find the area.", rect(8, 5, unit="m"), "{B} square meters"), "40", "A rectangle is 8 m by 5 m. Area = ___ square meters", "Area", "last term"),
    Wm(wq("Circle the fraction equal to 1/2.", None, None) + choices(["2/4", "2/3", "3/4"]), "2/4",
       "Which fraction is equal to 1/2: 2/4, 2/3 or 3/4?", "Fractions", "last term"),
    Wm(wq("Add.", None, "QR 4.75 + QR 2.50 = QR {B}"), "7.25", "QR 4.75 + QR 2.50 = QR ___", "Money", "last term"),
]

L = dict(
    id="G5_Numbers_to_10000000", warm_h=30, check_h=46,
    tools=["pvchart", "partwhole", "grid"],
    grade="Grade 5",
    title="Numbers to 10,000,000",
    ican="I can read, write and partition numbers to 10,000,000 and say the value of each digit.",
    ccss="5.NBT.A.1, 4.NBT.A.2",
    wrm="WRM Year 6 · Autumn Block 1 · Step 2",
    prereq=[
        Q("What is the value of the 4 in 415,208?", "400,000", "The value of the 4 in 415,208 is ___.", None, bx("400,000")),
        Q("Name the place left of the hundred thousands. Circle.", "millions", "Which place is left of the hundred thousands?", None, None),
        Q("What does the 0 in 302,530 hold? Circle.", "the ten thousands", "Which place does the first 0 in 302,530 hold?", None, None),
    ],
    intro=dict(
        vocab=[("million", "1,000 thousands: 1,000,000"), ("group", "3 places: millions, thousands, ones"),
               ("placeholder", "a 0 that holds an empty place: 2,080,201")],
        svg=pvc(2080201, C7, group=True, mode="digits", vals=True),
        rule="Put a comma after every 3 digits from the right. Read the millions, then the thousands, then the ones.",
        stem="There are ___ millions, ___ thousands and ___ ones. The number is ___.",
    ),
    ido=[
        dict(wide=True, prompt="What number is shown?", svg=pvc(2080201, C7, group=True), work=fr(bx("2,080,201")), a="2,080,201",
             notes="Millions: 2. Thousands group: 0 hundreds, 8 tens, 0 ones = 080 thousand. Ones group: 201. Every empty place needs a 0."),
        dict(prompt="Ron reads 367842 on a meter. He writes 3,678,42. Put the commas in the right places.", svg=pvc(367842, ["HTh", "TTh", "Th", "H", "T", "O"], mode="digits"),
             work=fr(bx("367,842")), a="367,842", notes="Group in 3s from the right: 842 is the ones group, 367 the thousands group. So 367,842."),
    ],
    wedo=[
        dict(prompt="What is the value of the 4 in 1,432,310?", svg=pvc(1432310, C7, group=True, mode="digits"), work=fr(bx("400,000")), a="400,000"),
        dict(prompt="Complete.", svg=pwl("4,260,800", ["4,000,000", None, "60,000", "800"]), work=fr("4,260,800 = 4,000,000 + {B} + 60,000 + 800"),
             a="200,000"),
        dict(prompt="Write the number with commas.", work=fr("4104053 = {B}"), a="4,104,053"),
        dict(prompt="True or False? There are 52 hundred thousands in 5,200,000.", work=TF, a="True: 50 hundred thousands make 5 million, and 2 more make 52."),
    ],
    youdo=[
        dict(stars=1, prompt="What number is shown?", svg=pvc(3125406, C7, group=True), work=fr(bx("3,125,406")), a="3,125,406"),
        dict(stars=1, prompt="What is the value of the 6 in 6,051,327?", work=mc(["6", "6,000", "600,000", "6,000,000"]), a="d) 6,000,000"),
        dict(stars=1, prompt="Write the number with commas.", work=fr("1360325 = {B}"), a="1,360,325"),
        dict(stars=2, prompt="Write 1,204,514 in the chart.", svg=pvc(None, C7, mode="write", group=True), work="", a="1 2 0 4 5 1 4"),
        dict(stars=2, prompt="Circle all the numbers with a 3 worth 30,000.", work=choices(["2,437,105", "5,031,284", "3,300,000", "8,130,562"]),
             a="2,437,105 and 5,031,284"),
        dict(stars=2, prompt="Complete.", svg=pwl("6,040,300", [None, "40,000", None]), work=fr("6,040,300 = {B} + 40,000 + {B}"), a="6,000,000 and 300"),
        dict(stars=3, prompt="Partition 7,305,062.", svg=expand(7305062, per=2)[0], work="", calc=False, a="7,000,000 + 300,000 + 5,000 + 60 + 2"),
        dict(stars=3, prompt="Explain why 5,020,000 needs 2 zeros between the 5 and the 2.", work=fr("The {B} and the {B} places are empty.") + lines(1),
             a="hundred thousands and ten thousands. Without the 0s the 2 would be in the wrong place (52,000)."),
    ],
    exit=[
        dict(wide=True, prompt="Write the numeral: three million, twenty thousand, five hundred three.", svg=pvc(None, C7, mode="write", group=True), work="",
             a="3,020,503"),
        dict(wide=True, prompt="What is the value of the 4 in 2,741,906?", work=fr(bx("40,000")), a="40,000"),
    ],
)
L["prereq"][1]["q"] += choices(["millions", "ten thousands"])
L["prereq"][2]["q"] += choices(["the ten thousands", "the tens"])
L["student_intro"] = "In this lesson we will read and write numbers to 10,000,000. We read them in 3 groups."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a grid picture for box 2, fraction strips for box 3 and QR coin and note cards for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 1 · Step 2 · Numbers to 10,000,000"
L["guide_url"] = "https://drive.google.com/file/d/1ZGcJnOkJUWPMtcCyuObUNKP2_Ujuf7hb/view"
L["guide"] = guide(
    one="A million is a unit like a thousand, so a 7-digit number is read in 3 groups (millions, thousands, ones): “There are ___ millions, ___ thousands and ___ ones. The number is ___.”",
    dnm="group digits in 3s from the right; a comma marks each group. Keep every 0 placeholder (2,080,201).",
    model="A grouped place value chart (Millions: O | Thousands: H T O | Ones: H T O) with counters; a part-whole model.",
    avoid="Reading digit by digit; grouping from the left (Ron's 3,678,42); comparing and rounding (later steps).",
    strands=["multiply (fluency)", "area (last term)", "fractions (last term)", "money (last term)"],
    checks=["The 4 in 415,208 is 400,000.", "Millions come after hundred thousands.", "The 0 in 302,530 holds the ten thousands."],
    gate="if students cannot read a 6-digit number and say each digit's value, reteach Numbers to 1,000,000 first.",
    vocab=[("million", "1,000 thousands"), ("group", "3 places"), ("placeholder", "a 0 that holds an empty place")],
    words=["“How many millions? How many thousands? How many ones?”", "“Group the digits in 3s from the right. Where do the commas go?”", "“What does this 0 do?”"],
    routine="Build it, group in 3s from the right, write the commas, read each group, say a digit's value.",
    route=["Add the millions place.", "Read 2,080,201 in 3 groups.", "Ron's commas: group from the right.", "Value of the 4 in 1,432,310.",
           "Partition 4,260,800.", "52 hundred thousands in 5,200,000."],
    ido_watch=["<b>Writes 2,8,201:</b> “Each group has 3 places. Fill empty places with 0.”", "<b>Groups from the left:</b> “Start at the ones. Count 3.”"],
    talk="Partner A writes a 7-digit number without commas, partner B puts the commas in and reads it; then swap.",
    wedo_watch=["<b>Says 40,000 for the 4:</b> “Point to its place. Which group?”", "<b>Says False for 52 hundred thousands:</b> “Build 5,200,000. Count the hundred thousands.”"],
    stuck="Write the digits in the grouped chart first, from the ones. Cover 2 groups, read 1 group.",
    indep="Check every student's first ★ problem within 2 minutes. Grouped charts and counters on the tables.",
    skip="Protect: read in 3 groups, commas, value of a digit. Leave the 7-part partition and the Explain until reading is secure.",
    exits=["3,020,503. Shows: groups, 0 placeholders and commas.", "40,000. Shows: value of a digit in a 7-digit number."],
    show="Show 6,500,000 on the chart. “How many hundred thousands are there? Prove it.” (65.)",
    stems="“There are ___ millions, ___ thousands and ___ ones.” “The value of the ___ is ___.” “The 0 holds the ___ place.”",
    support="A grouped place value chart, counters, a card to cover groups, mini whiteboards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: million, group, placeholder.",
                      point="10 hundred thousands make 1 million. The millions group starts again: ones, then (later) tens and hundreds of millions.",
                      ell="Point to the 3 groups and say “millions, thousands, ones”. Students echo. Show each comma.",
                      student="“There are 2 millions, 80 thousands and 201 ones. The number is 2,080,201.” Choral, partner, on your own.",
                      tier2="Cover 2 groups. Read 1 group at a time.",
                      watch="Students who drop the 0s. Response: “Which places are empty? Write 0 in each.”")

attach(L, {
    "prereq": [
        N("In this problem we find a value.", "The 4 is in the hundred thousands: 400,000.", ["Find the 4.", "Count its place.", "Write the value."],
          "Frame: “The 4 is worth ___.”", "Chart.", "Writing 4,000. Response: “Count from the right.”",
          stuck="Gate: if this is not secure, reteach Numbers to 1,000,000 first.", tools=[PVT(415208, ["HTh", "TTh", "Th", "H", "T", "O"])]),
        N("In this problem we name the next place.", "Each place is 10 times the one to its right: 10 hundred thousands = 1 million.", ["Say the places.", "Circle millions."],
          "Say the places together.", "A place strip.", "Circling ten thousands. Response: “That is to the right.”", tools=[PVT(1000000, C7)]),
        N("In this problem we find what a 0 holds.", "302,530: 3 HTh, 0 TTh, 2 Th. The first 0 holds the ten thousands.", ["Write it in a chart.", "Find the first 0.", "Name its place."],
          "Frame: “The 0 holds the ___.”", "Chart.", "Circling tens. Response: “Which 0 comes first?”", tools=[PVT(302530, ["HTh", "TTh", "Th", "H", "T", "O"])]),
    ],
    "ido": [
        N("In this problem we read a 7-digit number.", "Millions 2; thousands group 080; ones group 201: 2,080,201. Each group always has 3 places.",
          ["Count the millions: 2.", "Thousands group: 0, 8, 0.", "Ones group: 2, 0, 1.", "Write 2,080,201."], "Point to each group as you say it.",
          "Cover 2 groups.", "Writing 2,8,201. Response: “Each group has 3 digits.”", say="“How many millions?”", tools=[PVT(2080201, C7)]),
        N("In this problem we fix Ron's commas.", "Commas go every 3 digits from the right: 842 ones, 367 thousands. 367,842.",
          ["Start at the ones.", "Count 3 digits: 842.", "Comma.", "367 is left: 367,842."], "Frame: “Group in 3s from the right.”",
          "Write the digits in a chart.", "Grouping from the left. Response: “Start at the ones.”", student="“The comma goes after the thousands group.”",
          tools=[PVT(367842, ["HTh", "TTh", "Th", "H", "T", "O"])]),
    ],
    "wedo": [
        N("In this problem we find a value.", "1,432,310: the 4 is in the hundred thousands: 400,000.", ["Find the 4.", "Name its group and place.", "Write the value."],
          "Frame: “The 4 is in the ___ place.”", "Grouped chart.", "Writing 4,000,000. Response: “Is it in the millions group?”", tools=[PVT(1432310, C7)]),
        N("In this problem we partition.", "4,260,800: 4 millions, 2 hundred thousands, 6 ten thousands, 8 hundreds. Missing: 200,000.",
          ["Read each place.", "The 2 is in the hundred thousands.", "200,000."], "Frame: “The 2 is worth ___.”", "Part-whole model.",
          "Writing 2,000. Response: “Count the places.”", tools=[{"k": "partwhole", "whole": 4260800, "parts": [4000000, 200000, 60000, 800]}]),
        N("In this problem we put in commas.", "From the right: 053, 104, 4: 4,104,053.", ["Start at the ones.", "Count 3: comma.", "Count 3: comma."],
          "Frame: “Group in 3s from the right.”", "Chart.", "Writing 410,405,3. Response: “Start at the ones.”", tools=[PVT(4104053, C7)]),
        N("In this problem we count hundred thousands.", "1 million = 10 hundred thousands, so 5 million = 50. Plus 2 more: 52. True.",
          ["5 millions = 50 hundred thousands.", "+ 2 hundred thousands.", "52: True."], "Frame: “There are ___ hundred thousands in ___.”",
          "Cover the last 5 digits: read 52.", "Circling False. Response: “Cover the places after the hundred thousands. Read.”", tools=[PVT(5200000, C7)]),
    ],
    "youdo": [
        N("In this problem we read a 7-digit number.", "3 millions, 125 thousands, 406 ones: 3,125,406.", ["Count each place.", "Read in 3 groups.", "Write with commas."],
          "Frame: “___ million, ___ thousand, ___.”", "Cover groups.", "Writing 3,125,46. Response: “The tens are empty: 0.”", tell="“3 digits in each group.”",
          tools=[PVT(3125406, C7)]),
        N("In this problem we choose a value.", "The 6 is in the millions: 6,000,000.", ["Find the 6.", "Name its place.", "Circle d)."], "Read the choices aloud.",
          "Grouped chart.", "Circling c). Response: “Which group is the 6 in?”", tell="“Find the group first.”", tools=[PVT(6051327, C7)]),
        N("In this problem we put in commas.", "From the right: 325, 360, 1: 1,360,325.", ["Start at the ones.", "Comma every 3 digits."], "Frame: “Group in 3s from the right.”",
          "Chart.", "Writing 136,032,5. Response: “Start at the ones.”", tell="“Count from the right.”", tools=[PVT(1360325, C7)]),
        N("In this problem we write a number in a chart.", "1,204,514: M 1 | H 2, T 0, O 4 | H 5, T 1, O 4.", ["One digit in each box.", "Start with the millions.", "0 in the empty place."],
          "Frame: “The ___ goes in the ___ place.”", "Counters first.", "Leaving the 0 out. Response: “Every box needs a digit.”", tell="“7 digits, 7 boxes.”",
          tools=[PVT(1204514, C7)]),
        N("In this problem we find a 3 worth 30,000.", "30,000: a 3 in the ten thousands, 5th from the right. 2,437,105 and 5,031,284.",
          ["Count 5 places from the right.", "Is it 3?", "Circle all."], "Frame: “The 3 is worth ___.”", "Charts.", "Circling 3,300,000. Response: “Those 3s are millions and hundred thousands.”",
          tell="“There may be more than 1.”", tools=[PVT(2437105, C7)]),
        N("In this problem we find 2 missing parts.", "6,040,300 = 6,000,000 + 40,000 + 300.", ["Read each place.", "Write the millions part.", "Write the hundreds part."],
          "Frame: “The 6 is worth ___.”", "Part-whole model.", "Writing 6,000 and 3. Response: “Which places?”", tell="“Each part is one place.”",
          tools=[{"k": "partwhole", "whole": 6040300, "parts": [6000000, 40000, 300]}]),
        N("In this problem we partition a 7-digit number.", "7,000,000 + 300,000 + 5,000 + 60 + 2. 0s make no part.", ["Chart.", "Write each value.", "Skip the 0s."],
          "Frame: “The ___ is worth ___.”", "Values under a chart.", "Writing 50,000 for the 5. Response: “Count the places.”", tell="“5 digits are not 0: 5 parts.”",
          reveals="Partition of a 7-digit number. Skip if overloaded.", tools=[PVT(7305062, C7)]),
        N("In this problem we explain the 0s.", "5,020,000: 5 millions, 0 hundred thousands, 2 ten thousands. Without the 0s we get 52,000.",
          ["Write it in a chart.", "Find the empty places.", "Write the reason."], "Frame: “The ___ and the ___ places are empty.”", "Chart.",
          "Saying “0 is nothing”. Response: “Take the 0s away. What number is left?”", tell="“Use place words.”", tools=[PVT(5020000, C7)]),
    ],
    "exit": [
        N("In this problem we write a numeral.", "3 millions, 020 thousands, 503: 3,020,503.", ["Millions: 3.", "Thousands: 020.", "Ones: 503."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 3,20,503. Note it.", reveals="Groups, 0 placeholders and commas."),
        N("In this problem we find a value.", "The 4 is in the ten thousands: 40,000.", ["Find the 4.", "Write its value."], "Read aloud.", "Read aloud.",
          "Writing 4,000. Note it.", reveals="Value of a digit in a 7-digit number."),
    ],
})
