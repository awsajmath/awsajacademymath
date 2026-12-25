"""Grade 5 · Numbers to 10,000,000 (G5 W01).
Sources: WRM Year 6 Autumn Block 1 (Place value) Step 2 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). A million is a unit like a thousand: a 7-digit number is read in 3 groups (millions,
thousands, ones) split by commas; commas go in groups of 3 from the right (Amir's meter 367842 is 367,842, not
3,678,42); 0 placeholders (2,080,201); the value of a digit; break apart with a part-whole model. Comparing and rounding
come later. Simplified for Grade 5 (SPED / ELL). Test formats practised: 4-option multiple choice, circle all that
apply, True / False, "Explain". Year build yb78."""
from defs._yb78 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pvc, pwl,
                        eq_svg, expand, PVT, lines, Q, bx, KEYS)
from defs._yb48 import rect

C7 = KEYS

WARM4 = [
    calc("245 × 3 =", "735", "Multiply", "fluency"),
    Wm(wq("Find the area.", rect(8, 5, unit="m"), "{B} square meters"), "40", "A rectangle is 8 m by 5 m. Area = ___ square meters", "Area", "last term"),
    Wm(wq("Circle the fraction equal to 1/2.", None, None) + choices(["2/4", "2/3", "3/4"]), "2 quarters",
       "Which fraction is equal to 1 half: 2 quarters, 2 thirds or 3 quarters?", "Fractions", "last term"),
    Wm(wq("Add.", None, "QR 4.75 + QR 2.50 = QR {B}"), "7.25", "QR 4.75 + QR 2.50 = QR ___", "Money", "last term"),
]

L = dict(
    id="G5_Numbers_to_10000000", warm_h=30, check_h=46,
    tools=["pvchart", "partwhole", "grid"],
    grade="Grade 5",
    title="Numbers to 10,000,000",
    ican="I can read, write and break apart numbers to 10,000,000 and say the value of each digit.",
    ccss="5.NBT.A.1, 4.NBT.A.2",
    wrm="WRM Year 6 · Autumn Block 1 · Step 2",
    prereq=[
        Q("Write the value of the 4 in 415,208.", "400,000", "The value of the 4 in 415,208 is ___.", None, bx("400,000")),
        Q("Name the place left of the hundred thousands. Circle.", "millions", "Which place is left of the hundred thousands?", None, None),
        Q("Circle the place of the first 0 in 302,530.", "the ten thousands", "Which place does the first 0 in 302,530 hold?", None, None),
    ],
    intro=dict(
        vocab=[("million", "1,000 thousands: 1,000,000"), ("group", "3 places: millions, thousands, ones"),
               ("placeholder", "a 0 that holds an empty place: 2,080,201")],
        svg=pvc(2080201, C7, group=True, mode="digits", vals=True),
        rule="Put a comma after every 3 digits from the right. Read the millions, then the thousands, then the ones.",
        stem="There are ___ millions, ___ thousands and ___ ones. The number is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Write the number shown.", svg=pvc(2080201, C7, group=True), work=fr(bx("2,080,201")), a="2,080,201",
             notes="Millions: 2. Thousands group: 0 hundreds, 8 tens, 0 ones = 080 thousand. Ones group: 201. Every empty place needs a 0."),
        dict(prompt="Amir reads 367842 on a meter. He writes 3,678,42. Put the commas in the right places.", svg=pvc(367842, ["HTh", "TTh", "Th", "H", "T", "O"], mode="digits"),
             work=fr(bx("367,842")), a="367,842", notes="Group in 3s from the right: 842 is the ones group, 367 the thousands group. So 367,842."),
    ],
    wedo=[
        dict(prompt="Write the value of the 4 in 1,432,310.", svg=pvc(1432310, C7, group=True, mode="digits"), work=fr(bx("400,000")), a="400,000"),
        dict(prompt="Complete.", svg=pwl("4,260,800", ["4,000,000", None, "60,000", "800"]), work=fr("The missing part is {B}."),
             a="200,000"),
        dict(prompt="Write the number with commas.", work=fr("4104053 = {B}"), a="4,104,053"),
        dict(prompt="There are 52 hundred thousands in 5,200,000. Circle True or False.", work=TF, a="True: 50 hundred thousands make 5 million, and 2 more make 52."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the number shown.", svg=pvc(3125406, C7, group=True), work=fr(bx("3,125,406")), a="3,125,406"),
        dict(stars=1, prompt="Circle the value of the 6 in 6,051,327.", work=mc(["6", "6,000", "600,000", "6,000,000"]), a="d) 6,000,000"),
        dict(stars=1, prompt="Write the number with commas.", work=fr("1360325 = {B}"), a="1,360,325"),
        dict(stars=2, prompt="Write 1,204,514 in the chart.", svg=pvc(None, C7, mode="write", group=True), work="", a="1 2 0 4 5 1 4"),
        dict(stars=2, prompt="Circle all the numbers with a 3 worth 30,000.", work=choices(["2,437,105", "5,031,284", "3,300,000", "8,130,562"]),
             a="2,437,105, 5,031,284 and 8,130,562"),
        dict(stars=2, prompt="Complete.", svg=pwl("6,040,300", [None, "40,000", None]), work=fr("6,040,300 = {B} + 40,000 + {B}"), a="6,000,000 and 300"),
        dict(stars=3, prompt="Break apart 7,305,062.", svg=expand(7305062, per=2)[0], work="", calc=False, a="7,000,000 + 300,000 + 5,000 + 60 + 2"),
        dict(stars=3, prompt="Explain why 5,002,000 needs 2 zeros between the 5 and the 2.", work=fr("The {B} and the {B} places are empty.") + lines(1),
             a="hundred thousands and ten thousands. Without the zeros the 5 moves to the wrong place (fifty-two thousand)."),
    ],
    exit=[
        dict(wide=True, prompt="Write the numeral: three million, twenty thousand, five hundred three.", svg=pvc(None, C7, mode="write", group=True), work="",
             a="3,020,503"),
        dict(wide=True, prompt="Write the value of the 4 in 2,741,906.", work=fr(bx("40,000")), a="40,000"),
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
    avoid="Reading digit by digit; grouping from the left (Amir's 3,678,42); comparing and rounding (later steps).",
    strands=["multiply (fluency)", "area (last term)", "fractions (last term)", "money (last term)"],
    checks=["The 4 in 415,208 is 400,000.", "Millions come after hundred thousands.", "The 0 in 302,530 holds the ten thousands."],
    gate="if students cannot read a 6-digit number and say each digit's value, reteach Numbers to 1,000,000 first.",
    vocab=[("million", "1,000 thousands"), ("group", "3 places"), ("placeholder", "a 0 that holds an empty place")],
    words=["“How many millions? How many thousands? How many ones?”", "“Group the digits in 3s from the right. Where do the commas go?”", "“What does this 0 do?”"],
    routine="Build it, group in 3s from the right, write the commas, read each group, say a digit's value.",
    route=["Add the millions place.", "Read 2,080,201 in 3 groups.", "We Do 1, partly worked: the 3 groups are read; students write 4,317,052.", "Amir's commas: group from the right.", "Value of the 4 in 1,432,310.",
           "Break apart 4,260,800.", "52 hundred thousands in 5,200,000."],
    ido_watch=["<b>Writes 2,8,201:</b> “Each group has 3 places. Fill empty places with 0.”", "<b>Groups from the left:</b> “Start at the ones. Count 3.”"],
    talk="Partner A writes a 7-digit number without commas, partner B puts the commas in and reads it; then swap.",
    wedo_watch=["<b>Says 40,000 for the 4:</b> “Point to its place. Which group?”", "<b>Says False for 52 hundred thousands:</b> “Build 5,200,000. Count the hundred thousands.”"],
    stuck="Write the digits in the grouped chart first, from the ones. Cover 2 groups, read 1 group.",
    indep="Check every student's first ★ problem within 2 minutes. Grouped charts and counters on the tables.",
    skip="Protect: read in 3 groups, commas, value of a digit. Leave the 7-part way to break apart and the Explain until reading is secure.",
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
        N("In this problem we fix Amir's commas.", "Commas go every 3 digits from the right: 842 ones, 367 thousands. 367,842.",
          ["Start at the ones.", "Count 3 digits: 842.", "Comma.", "367 is left: 367,842."], "Frame: “Group in 3s from the right.”",
          "Write the digits in a chart.", "Grouping from the left. Response: “Start at the ones.”", student="“The comma goes after the thousands group.”",
          tools=[PVT(367842, ["HTh", "TTh", "Th", "H", "T", "O"])]),
    ],
    "wedo": [
        N("In this problem we find a value.", "1,432,310: the 4 is in the hundred thousands: 400,000.", ["Find the 4.", "Name its group and place.", "Write the value."],
          "Frame: “The 4 is in the ___ place.”", "Grouped chart.", "Writing 4,000,000. Response: “Is it in the millions group?”", tools=[PVT(1432310, C7)]),
        N("In this problem we break apart.", "4,260,800: 4 millions, 2 hundred thousands, 6 ten thousands, 8 hundreds. Missing: 200,000.",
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
        N("In this problem we find a 3 worth 30,000.", "30,000: a 3 in the ten thousands, 5th from the right. 2,437,105, 5,031,284 and 8,130,562.",
          ["Count 5 places from the right.", "Is it 3?", "Circle all."], "Frame: “The 3 is worth ___.”", "Charts.", "Circling 3,300,000. Response: “Those 3s are millions and hundred thousands.”",
          tell="“There may be more than 1.”", tools=[PVT(2437105, C7)]),
        N("In this problem we find 2 missing parts.", "6,040,300 = 6,000,000 + 40,000 + 300.", ["Read each place.", "Write the millions part.", "Write the hundreds part."],
          "Frame: “The 6 is worth ___.”", "Part-whole model.", "Writing 6,000 and 3. Response: “Which places?”", tell="“Each part is one place.”",
          tools=[{"k": "partwhole", "whole": 6040300, "parts": [6000000, 40000, 300]}]),
        N("In this problem we break apart a 7-digit number.", "7,000,000 + 300,000 + 5,000 + 60 + 2. 0s make no part.", ["Chart.", "Write each value.", "Skip the 0s."],
          "Frame: “The ___ is worth ___.”", "Values under a chart.", "Writing 50,000 for the 5. Response: “Count the places.”", tell="“5 digits are not 0: 5 parts.”",
          reveals="Break apart of a 7-digit number. Skip if overloaded.", tools=[PVT(7305062, C7)]),
        N("In this problem we explain the 0s.", "5,002,000: 5 millions, 0 hundred thousands, 0 ten thousands, 2 thousands. Without the 0s we get 52,000.",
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


# ---- 26 Nov additions: Visual / concrete support card on every problem + warm-up notes (qw6 part 3) ----
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _read(n, cols=C7):
    s = f"{n:,}"
    return _S([f"Build {s} with place value counters on a grouped chart (millions | thousands | ones).", "Cover 2 groups with cards. Read 1 group at a time.",
               "Put a 0 counter-card in every empty place."],
              [f"Write the digits in the grouped chart boxes, one per box, from the ones.", f"Draw a comma between the groups: {s}."],
              "“Read the millions, then the thousands, then the ones.”", [PVT(n, cols)])


def _val(n, d, v, cols=C7):
    return _S([f"Build {n:,} on a place value chart.", f"Take away every counter except the {d}s in its column.", f"What is left is {v}."],
              [f"Write the column names over the digits of {n:,}.", f"Write the {d} and fill the places to its right with 0: {v}."],
              "“The column tells the value of the digit.”", [PVT(n, cols), PVT(int(v.replace(',', '')), cols)])


SUP = {
    "prereq": [_val(415208, 4, "400,000", ["HTh", "TTh", "Th", "H", "T", "O"]),
               _S(["Make 10 hundred thousand counters. Swap them for 1 million counter.", "The million goes in the next column on the left."],
                  ["Draw the place strip: M, HTh, TTh, Th, H, T, O. Circle M."], "“10 of one place make 1 of the next place left.”", [PVT(1000000, C7)]),
               _S(["Build 302,530 with counters: no counters in the ten thousands column.", "That empty column is the first 0."], ["Write the digits under the column names. Ring the first 0: TTh."],
                  "“A 0 holds an empty place.”", [PVT(302530, ["HTh", "TTh", "Th", "H", "T", "O"])])],
    "ido": [_read(2080201),
            _S(["Write 367842 on digit cards in a place value chart.", "Count 3 cards from the ones: 842. Put a comma card. The rest is 367."], ["Ring groups of 3 from the right."],
               "“Group in 3s from the right.”", [PVT(367842, ["HTh", "TTh", "Th", "H", "T", "O"])])],
    "wedo": [_val(1432310, 4, "400,000"),
             _S(["Build 4,260,800 with counters.", "Make a pile for each column with counters: 4 millions, 2 hundred thousands, 6 ten thousands, 8 hundreds.", "The missing pile is 2 hundred thousands: 200,000."],
                ["Draw the part-whole model. Write each part under its column."], "“Each part is one place.”",
                [{"k": "partwhole", "whole": 4260800, "parts": [4000000, 200000, 60000, 800]}, PVT(4260800, C7)]),
             _S(["Put the digit cards 4 1 0 4 0 5 3 in a chart.", "From the ones: 053, comma, 104, comma, 4."], ["Ring groups of 3 from the right."], "“Group in 3s from the right.”", [PVT(4104053, C7)]),
             _S(["Build 5,200,000. Swap each million for 10 hundred thousands: 50.", "Add the 2 hundred thousands: 52."], ["Cover the last 5 digits of 5,200,000: 52 is left."],
                "“1 million is 10 hundred thousands.”", [PVT(5200000, C7)])],
    "youdo": [_read(3125406), _val(6051327, 6, "6,000,000"),
              _S(["Put the digit cards 1 3 6 0 3 2 5 in a chart.", "From the ones: 325, comma, 360, comma, 1."], ["Ring groups of 3 from the right."], "“Group in 3s from the right.”", [PVT(1360325, C7)]),
              _read(1204514),
              _S(["Build each number. Look only at the ten thousands column.", "A 3 there is 30,000: 2,437,105, 5,031,284 and 8,130,562."], ["Write each number under column names. Ring the TTh digit."],
                 "“30,000 is 3 in the ten thousands.”", [PVT(2437105, C7), PVT(5031284, C7)]),
              _S(["Build 6,040,300 with counters.", "Pile each column: 6 millions, 4 ten thousands, 3 hundreds."], ["Draw the part-whole model: 6,000,000, 40,000, 300."], "“Each part is one place.”",
                 [{"k": "partwhole", "whole": 6040300, "parts": [6000000, 40000, 300]}]),
              _S(["Build 7,305,062 with counters.", "Make a card for each column with counters: 7,000,000, 300,000, 5,000, 60, 2."], ["Write each value under the chart. Skip the 0s."],
                 "“5 digits that are not 0 make 5 parts.”", [PVT(7305062, C7), {"k": "partwhole", "whole": 7305062, "parts": [7000000, 300000, 5000, 60, 2]}]),
              _S(["Build 5,002,000 with counters. The HTh and TTh columns are empty.", "Take the 0s away: the 2 slides to the wrong place: 52,000."], ["Write the digits under column names. Ring the 2 zeros."],
                 "“A 0 holds an empty place.”", [PVT(5020000, C7)])],
    "exit": [_read(3020503), _val(2741906, 4, "40,000")],
}
for _k, _lst in SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)
L["exit"][0]["guide"] = _gd(tools=[PVT(3020503, C7)]) + L["exit"][0]["guide"]
L["exit"][1]["guide"] = _gd(tools=[PVT(2741906, C7)]) + L["exit"][1]["guide"]

L["warm4_guides"] = [
    _gd(intro="We multiply 245 by 3.", steps=["5 × 3 = 15: write 5, exchange 1 ten.", "4 × 3 = 12, + 1 = 13: write 3, exchange 1 hundred.", "2 × 3 = 6, + 1 = 7: 735."],
        point="We multiply each place, then exchange 10 for 1 in the next place.", ell="Frame: “245 times 3 is ___.”", tier2="Use the column method.", watch="Writing 6,125. Response: “Exchange, do not write 2 digits.”",
        tools=[{"k": "column", "op": "x", "a": "245", "b": "3"}],
        support=_S(["Build 245 with base-10 three times.", "Join: 6 hundreds, 12 tens, 15 ones. Exchange: 735."], ["Draw 3 bars of 245."], "“3 groups of 245.”",
                   [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 245, "total": "?", "answer": 735}])),
    _gd(intro="We find the area.", steps=["5 rows of 8 squares.", "5 × 8 = 40.", "40 square meters."], point="Area counts the squares inside: rows times squares in a row.",
        ell="Frame: “The area is ___ square meters.”", tier2="Draw the squares on grid paper.", watch="Writing 26 (perimeter). Response: “Inside, not around.”",
        tools=[{"k": "array", "rows": 5, "cols": 8, "showTotal": True}],
        support=_S(["Cover a 8 by 5 rectangle with square tiles.", "Count rows of 8: 40."], ["Draw the grid inside the rectangle."], "“Area is the squares inside.”", [{"k": "array", "rows": 5, "cols": 8, "showTotal": True}])),
    _gd(intro="We find an equivalent fraction.", steps=["Fold a strip in half.", "Fold it again: 2 of 4 parts.", "Circle 2/4."], point="2/4 covers the same length as 1/2.",
        ell="Frame: “2 fourths is the same as 1 half.”", tier2="Use fraction strips.", watch="Circling 2/3. Response: “Lay the strips side by side.”",
        tools=[{"k": "fractionlines", "dens": [2, 3, 4], "marks": ["1/2", "2/4", "2/3"]}],
        support=_S(["Lay a 1/2 strip, then 2 of 1/4, then 2 of 1/3 under it.", "Only 2 fourths matches."], ["Draw 3 bars the same length. Shade 1/2, 2/4, 2/3."], "“Same length, same value.”",
                   [{"k": "fractionlines", "dens": [2, 3, 4], "marks": ["1/2", "2/4", "2/3"]}])),
    _gd(intro="We add money.", steps=["QR 4 + QR 2 = QR 6.", "75 dirhams + 50 dirhams = 125 dirhams = QR 1.25.", "QR 7.25."], point="100 dirhams make QR 1, so 125 dirhams is QR 1 and 25 dirhams.",
        ell="Frame: “QR 4.75 add QR 2.50 is QR ___.”", tier2="Use money cards.", watch="Writing QR 6.125. Response: “100 dirhams make 1 riyal.”",
        tools=[{"k": "coins", "bills": [1, 1, 1, 1, 1, 1], "coins": [0.5, 0.25, 0.5]}],
        support=_S(["Show QR 4.75 and QR 2.50 with notes and coins.", "Swap 4 coins of 25 dirhams for QR 1. Count: QR 7.25."], ["Draw a bar: 4.75 and 2.50 make ?."],
                   "“100 dirhams make 1 riyal.”", [{"k": "coins", "bills": [1, 1, 1, 1, 1, 1], "coins": [0.5, 0.25, 0.5]}, {"k": "column", "op": "+", "a": "4.75", "b": "2.50"}])),
]

# the renderer shows a warm-up box note from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# pvchart arrowcards partwhole numberline (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "column", "op": "x", "a": "245", "b": "3"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 245, "total": "?", "answer": 735}, {"k": "pvchart", "digits": "245", "cols": ["H", "T", "O"]}],
        [{"k": "array", "rows": 5, "cols": 8, "showTotal": True}, {"k": "multchart", "col": 8, "hit": [5, 8]}, {"k": "areamodel", "a": 5, "b": 8, "split": [[5], [5, 3]]}],
        [{"k": "fractionlines", "dens": [2, 3, 4], "marks": ["1/2", "2/4", "2/3"]}, {"k": "fractionstrips", "dens": [1, 2, 3, 4], "line": "1/2"}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}],
        [{"k": "coins", "bills": [1, 1, 1, 1, 1, 1], "coins": [0.5, 0.25, 0.5]}, {"k": "column", "op": "+", "a": "4.75", "b": "2.50"}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": 415208, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "415208"}, {"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": "ends", "marks": [415208]}],
        [{"k": "pvchart", "digits": 1000000, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "1000000"}, {"k": "numberline", "from": 1000000, "to": 2000000, "step": 100000, "labels": "ends", "marks": [1000000]}],
        [{"k": "pvchart", "digits": 302530, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "302530"}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": "ends", "marks": [302530]}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": 2080201, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "2080201"}, {"k": "numberline", "from": 2000000, "to": 3000000, "step": 100000, "labels": "ends", "marks": [2080201]}],
        [{"k": "pvchart", "digits": 367842, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "367842"}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": "ends", "marks": [367842]}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": 1432310, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "1432310"}, {"k": "numberline", "from": 1000000, "to": 2000000, "step": 100000, "labels": "ends", "marks": [1432310]}],
        [{"k": "pvchart", "digits": 4260800, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "4260800"}, {"k": "partwhole", "whole": 4260800, "parts": [4000000, 200000, 60000, 800]}],
        [{"k": "pvchart", "digits": 4104053, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "4104053"}, {"k": "numberline", "from": 4000000, "to": 5000000, "step": 100000, "labels": "ends", "marks": [4104053]}],
        [{"k": "pvchart", "digits": 5200000, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "5200000"}, {"k": "numberline", "from": 5000000, "to": 6000000, "step": 100000, "labels": "ends", "marks": [5200000]}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": 3125406, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "3125406"}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": "ends", "marks": [3125406]}],
        [{"k": "pvchart", "digits": 6051327, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "6051327"}, {"k": "numberline", "from": 6000000, "to": 7000000, "step": 100000, "labels": "ends", "marks": [6051327]}],
        [{"k": "pvchart", "digits": 1360325, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "1360325"}, {"k": "numberline", "from": 1000000, "to": 2000000, "step": 100000, "labels": "ends", "marks": [1360325]}],
        [{"k": "pvchart", "digits": 1204514, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "1204514"}, {"k": "numberline", "from": 1000000, "to": 2000000, "step": 100000, "labels": "ends", "marks": [1204514]}],
        [{"k": "pvchart", "digits": 2437105, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "2437105"}, {"k": "numberline", "from": 2000000, "to": 3000000, "step": 100000, "labels": "ends", "marks": [2437105]}],
        [{"k": "partwhole", "whole": 6040300, "parts": [6000000, 40000, 300]}, {"k": "barmodel", "mode": "partwhole", "whole": 6040300, "parts": [6000000, 40000, 300]}],
        [{"k": "pvchart", "digits": 7305062, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "7305062"}, {"k": "partwhole", "whole": 7305062, "parts": [7000000, 300000, 5000, 60, 2]}],
        [{"k": "pvchart", "digits": 5020000, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "5020000"}, {"k": "numberline", "from": 5000000, "to": 6000000, "step": 100000, "labels": "ends", "marks": [5020000]}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": 3020503, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "3020503"}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": "ends", "marks": [3020503]}],
        [{"k": "pvchart", "digits": 2741906, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "2741906"}, {"k": "numberline", "from": 2000000, "to": 3000000, "step": 100000, "labels": "ends", "marks": [2741906]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "pvchart", "digits": "245", "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 245, "total": "?", "answer": 735}),
        ({"k": "areatiles", "cols": 8, "rows": 5}, {"k": "array", "rows": 5, "cols": 8, "showTotal": True}),
        ({"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}, {"k": "fractionlines", "dens": [2, 3, 4], "marks": ["1/2", "2/4", "2/3"]}),
        ({"k": "coins", "bills": [1, 1, 1, 1, 1, 1], "coins": [0.5, 0.25, 0.5]}, {"k": "column", "op": "+", "a": "4.75", "b": "2.50"}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": 415208, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": "ends", "marks": [415208]}),
        ({"k": "pvchart", "digits": 1000000, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 1000000, "to": 2000000, "step": 100000, "labels": "ends", "marks": [1000000]}),
        ({"k": "pvchart", "digits": 302530, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": "ends", "marks": [302530]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": 2080201, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 2000000, "to": 3000000, "step": 100000, "labels": "ends", "marks": [2080201]}),
        ({"k": "pvchart", "digits": 367842, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": "ends", "marks": [367842]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": 1432310, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 1000000, "to": 2000000, "step": 100000, "labels": "ends", "marks": [1432310]}),
        ({"k": "pvchart", "digits": 4260800, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 4260800, "parts": [4000000, 200000, 60000, 800]}),
        ({"k": "pvchart", "digits": 4104053, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 4000000, "to": 5000000, "step": 100000, "labels": "ends", "marks": [4104053]}),
        ({"k": "pvchart", "digits": 5200000, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 5000000, "to": 6000000, "step": 100000, "labels": "ends", "marks": [5200000]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 3125406, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": "ends", "marks": [3125406]}),
        ({"k": "pvchart", "digits": 6051327, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 6000000, "to": 7000000, "step": 100000, "labels": "ends", "marks": [6051327]}),
        ({"k": "pvchart", "digits": 1360325, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 1000000, "to": 2000000, "step": 100000, "labels": "ends", "marks": [1360325]}),
        ({"k": "pvchart", "digits": 1204514, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 1000000, "to": 2000000, "step": 100000, "labels": "ends", "marks": [1204514]}),
        ({"k": "pvchart", "digits": 2437105, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 2000000, "to": 3000000, "step": 100000, "labels": "ends", "marks": [2437105]}),
        ({"k": "partwhole", "whole": 6040300, "parts": [6000000, 40000, 300]}, {"k": "barmodel", "mode": "partwhole", "whole": 6040300, "parts": [6000000, 40000, 300]}),
        ({"k": "pvchart", "digits": 7305062, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 7305062, "parts": [7000000, 300000, 5000, 60, 2]}),
        ({"k": "pvchart", "digits": 5020000, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 5000000, "to": 6000000, "step": 100000, "labels": "ends", "marks": [5020000]}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": 3020503, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": "ends", "marks": [3020503]}),
        ({"k": "pvchart", "digits": 2741906, "show": "hidden", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 2000000, "to": 3000000, "step": 100000, "labels": "ends", "marks": [2741906]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, set_stars  # noqa: E402


def _bt(n):
    """a 'Write the number shown' problem's best tools and support tools (the I Do 1 type)."""
    lo = n // 1000000 * 1000000
    pv = {"k": "pvchart", "digits": n, "show": "hidden", "cols": C7}
    nl = {"k": "numberline", "from": lo, "to": lo + 1000000, "step": 100000, "labels": "ends", "marks": [n]}
    return [pv, {"k": "arrowcards", "n": str(n)}, nl], (pv, nl)


# decision 7: a partly worked We Do 1 (the I Do 1 type): the 3 groups are read; students write the number
_b, _t = _bt(4317052)
add_problem(L, "wedo", dict(wide=True, prompt="Write the number shown.", svg=pvc(4317052, C7, group=True),
                            work=fr("Millions: 4. Thousands group: 317. Ones group: 052.") + fr(bx("4,317,052")),
                            a="4,317,052", notes="Partly worked: the 3 groups are read. Students write the number with commas."),
            dict(intro="In this problem we finish the last step.", point="The groups are read: 4 millions, 317 thousands and 052 ones. The number is 4,317,052. A comma goes between the groups.",
                 steps=["Read the groups together: 4, 317, 052.", "The tens of the ones group are empty: 0.", "Students write 4,317,052 in the box."],
                 say="“The groups are read. 4 million, 317 thousand, 52. Write the number. Where do the commas go?”", student="“There are 4 millions, 317 thousands and 52 ones. The number is 4,317,052.”",
                 ell="Frame: “There are ___ millions, ___ thousands and ___ ones. The number is ___.”", tier2="Build it with counters on a grouped chart. Cover 2 groups at a time.",
                 watch="Writing 4,317,52 (no 0). Response: “Each group has 3 digits. The ones group is 052.”",
                 stuck="Reteach the prerequisite: read a 6-digit number in 2 groups. Build 317,052 with counters: 317 thousand, 52.", tools=[PVT(4317052, C7)]),
            _read(4317052), best=_b, tools=_t, at=0)
# decision 7: 3 ★ problems of one type in a row (write the number shown from a grouped chart)
for _i, _n in ((1, 5203617), (2, 8046390)):
    _b, _t = _bt(_n)
    _m, _r = divmod(_n, 1000000)
    _th, _on = divmod(_r, 1000)
    add_problem(L, "youdo", dict(stars=1, prompt="Write the number shown.", svg=pvc(_n, C7, group=True), work=fr(bx(f"{_n:,}")), a=f"{_n:,}"),
                dict(intro="In this problem we read a 7-digit number.", point=f"★ {_m} millions, {_th:03d} thousands, {_on:03d} ones: {_n:,}. Every empty place needs a 0.",
                     steps=["Count the millions.", "Read the thousands group, then the ones group.", "Write the number with commas."],
                     tell="“3 digits in each group. Write 0 in an empty place.”", ell="Frame: “___ million, ___ thousand, ___.”", tier2="Cover 2 groups with cards.",
                     watch="Dropping a 0. Response: “Count 7 digits. Is every place filled?”",
                     stuck="Reteach the prerequisite: an empty place needs a 0. Build 403 with counters and write it.", tools=[PVT(_n, C7)]),
                _read(_n), best=_b, tools=_t, at=_i)
set_stars(L["youdo"][3], 2)     # the value of the 6 and the commas follow as ★★
set_stars(L["youdo"][4], 2)
_V = "Reteach the prerequisite: the value of a digit. Build 415,208 with counters: the 4 is in the hundred thousands, so it is 400,000."
_G = "Reteach the prerequisite: read a 6-digit number in 2 groups. Build 367,842 with counters: 367 thousand, 842."
_C = "Reteach the prerequisite: group in 3s from the right. Put digit cards in a chart and ring 3 cards from the ones."
_P = "Reteach the prerequisite: break apart a 6-digit number. Write 302,530 in a chart and write the value under each digit."
fill_teacher(L, {
    "prereq": [("“Find the 4. Which place is it in?”", None), ("“Say the places from the right. What comes next?”", "Reteach the prerequisite: 10 of one place make 1 of the next. Swap 10 hundred thousand counters for 1 million."),
               ("“Write it in a chart. Which place is empty?”", "Reteach the prerequisite: an empty place needs a 0. Build 302 with base 10: no tens.")],
    "ido": [(None, _G), (None, _C)],
    "wedo": [(None, None), ("“Find the 4. Which group? Which place?”", _V), ("“Which place is the 2 in? What is it worth?”", _P), ("“Start at the ones. Count 3. Comma.”", _C),
             ("“How many hundred thousands make 1 million?”", "Reteach the prerequisite: 10 hundred thousands make 1 million. Count in hundred thousands to 1,000,000 on a number line.")],
    "youdo": [(None, _G), (None, _G), (None, _G), (None, _V), (None, _C), (None, _G), (None, _V), (None, _P), (None, _P),
              (None, "Reteach the prerequisite: an empty place needs a 0. Build 502 with base 10, then take the 0 away: 52.")],
    "exit": [("“Read it yourself. Write each group, then the commas.”", _G), ("“Read it yourself. Find the place first.”", _V)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Write the number shown" problems
