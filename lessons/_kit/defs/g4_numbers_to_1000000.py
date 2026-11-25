"""Grade 4 · Numbers to 1,000,000 (G4 W01).
Sources: WRM Year 5 Autumn Block 1 (Place value) Step 4 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). The new hundred thousands place (HTh); the thousands repeat the hundreds, tens, ones pattern
(the grouped Thousands | Ones chart); read 6-digit numbers in groups of three at the comma; add counters and see which
digit changes (406,320 + 30,000); Tiny forgets the 0 placeholder (403,210 is not 43,210); the value of a digit. Words
come in the next step. Simplified for Grade 4 (SPED / ELL). Test formats practised: 4-option multiple choice, circle
all that apply, True / False, compare with &lt; &gt;, "Explain". Year build yb78."""
from defs._yb78 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pvc, pwl,
                        PVT, lines, Q, bx)
from defs._yb64 import sqgrid

C6 = ["HTh", "TTh", "Th", "H", "T", "O"]

WARM4 = [
    calc("56 ÷ 7 =", "8", "Divide", "fluency"),
    Wm(wq("Complete.", None, "1 hour = {B} minutes"), "60", "1 hour = ___ minutes", "Time", "last term"),
    Wm(wq("Count the squares. Find the area.", sqgrid(3, 4, cell=40), "{B} squares"), "12",
       "A 4 by 3 rectangle. Area = ___ squares", "Area", "last term"),
    Wm(wq("How many sides does a hexagon have?", None, "{B} sides"), "6", "A hexagon has ___ sides.", "Shapes", "last term"),
]

L = dict(
    id="G4_Numbers_to_1000000", warm_h=30, check_h=46,
    tools=["pvchart", "numberline", "partwhole", "grid"],
    grade="Grade 4",
    title="Numbers to 1,000,000",
    ican="I can read and show numbers to 1,000,000 and say the value of each digit.",
    ccss="4.NBT.A.2",
    wrm="WRM Year 5 · Autumn Block 1 · Step 4",
    prereq=[
        Q("What number is shown?", "42,305", "What number is shown? ___", pvc(42305, ["TTh", "Th", "H", "T", "O"]), bx("42,305")),
        Q("What comes after ten thousands? Circle.", "hundred thousands", "What place comes after ten thousands?", None, None),
        calc("60,000 + 20 =", "60,020", "Place value", "check"),
    ],
    intro=dict(
        vocab=[("hundred thousands", "10 ten thousands: the place left of the ten thousands"), ("million", "1,000 thousands: 1,000,000"),
               ("placeholder", "a 0 that holds an empty place: 403,210")],
        svg=pvc(406320, C6, group=True, vals=True),
        rule="The thousands repeat hundreds, tens, ones. Read the part before the comma, say “thousand”, then read the rest.",
        stem="The value of the ___ in ___ is ___.",
    ),
    ido=[
        dict(prompt="What number is shown?", svg=pvc(406320, C6, group=True), work=fr(bx("406,320")), a="406,320",
             notes="Thousands part: 4 hundreds, 0 tens, 6 ones: 406 thousand. Ones part: 320. The tens of thousands are empty: write 0."),
        dict(prompt="Add 3 counters to the ten thousands. What is the number now?", svg=pvc(406320, C6, group=True, ring=1),
             work=fr(bx("436,320")), a="436,320", notes="3 counters in the ten thousands = + 30,000. Only that digit changes: 0 becomes 3."),
    ],
    wedo=[
        dict(prompt="Tiny says: “The number is 43,210.” Circle True or False.", svg=pvc(403210, C6), work=TF + fr(bx("403,210")),
             a="False: 403,210. The ten thousands place is empty, so write 0."),
        dict(prompt="What is the value of the 7 in each number?", work=frs(f"472,692: {bx(7)}", f"47,964: {bx(7)}", f"23,671: {bx(7)}"),
             a="70,000; 7,000; 70"),
        dict(prompt="Find the number with an 8 in the thousands place. Circle.", work=choices(["834,492", "6,207", "328,704", "180,000"]),
             a="328,704"),
        dict(prompt="Complete.", svg=pwl("124,306", ["100,000", None, "4,000", "300", "6"]), work=fr("124,306 = 100,000 + {B} + 4,000 + 300 + 6"),
             a="20,000"),
    ],
    youdo=[
        dict(stars=1, prompt="What number is shown?", svg=pvc(215403, C6, group=True), work=fr(bx("215,403")), a="215,403"),
        dict(stars=1, prompt="What is the value of the 4 in 124,306?", work=mc(["4", "400", "4,000", "40,000"]), a="c) 4,000"),
        dict(stars=1, prompt="Write 690,018 in the chart.", svg=pvc(None, C6, mode="write"), work="", a="6 9 0 0 1 8"),
        dict(stars=2, prompt="Circle all the numbers with a 5 in the hundred thousands place.", work=choices(["512,064", "152,064", "500,300", "50,300"]),
             a="512,064 and 500,300"),
        dict(stars=2, prompt="Write &lt; or &gt;.", work=fr("99,999 {B} 100,000"), a="&lt;"),
        dict(stars=2, prompt="Add 2 counters to the hundred thousands. What is the number now?", svg=pvc(304521, C6, group=True),
             work=fr(bx("504,521")), a="504,521"),
        dict(stars=3, prompt="True or False? In 578,620 the 8 has a greater value than the 7.", work=TF + frs(f"8 is worth {bx(5)}", f"7 is worth {bx(6)}"),
             a="False. The 8 is worth 8,000. The 7 is worth 70,000."),
        dict(stars=3, prompt="Explain why every 6-digit number is greater than 99,999.", work=fr("A 6-digit number has at least 1 {B}.") + lines(1),
             a="hundred thousand. 100,000 is 1 more than 99,999, so a number with hundred thousands is greater."),
    ],
    exit=[
        dict(wide=True, prompt="What is the value of the 4 in 245,812?", svg=pvc(245812, C6, mode="digits"), work=fr(bx("40,000")), a="40,000"),
        dict(wide=True, prompt="Write the numeral for three hundred thousand, forty-two.", svg=pvc(None, C6, mode="write"), work="",
             a="300,042"),
    ],
)
L["prereq"][1]["q"] += choices(["hundred thousands", "millions"])
L["student_intro"] = "In this lesson we will read and show numbers to 1,000,000. We find the value of each digit."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, let students touch and count squares for box 3 and a shape card for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 4 · Numbers to 1,000,000"
L["guide_url"] = "https://drive.google.com/file/d/1OGs2WRN4wDF6kHFXpPAx-nEJTmt6BWPm/view"
L["guide"] = guide(
    one="The thousands places (Th, TTh, HTh) repeat the ones, tens, hundreds pattern, so a 6-digit number goes up to 1,000,000; we read it in groups of three and name each digit's value: “The value of the ___ in ___ is ___.”",
    dnm="the places go O, T, H, Th, TTh, HTh (not “thousands, millions”). Keep the 0 placeholder: 403,210 is not 43,210.",
    model="A grouped place value chart (Thousands: H T O | Ones: H T O) with counters; commas in groups of three.",
    avoid="Writing numbers in words (next step); “more digits is bigger” without a place value reason.",
    strands=["divide (fluency)", "time (last term)", "area (last term)", "shapes (last term)"],
    checks=["42,305 from a chart.", "Hundred thousands come after ten thousands.", "60,000 + 20 = 60,020."],
    gate="if 5-digit numbers are not secure, reteach Numbers to 100,000 on the TTh chart first.",
    vocab=[("hundred thousands", "10 ten thousands"), ("million", "1,000 thousands"), ("placeholder", "a 0 that holds an empty place")],
    words=["“What number is shown? Read it in groups of three.”", "“Where does the comma go? Why there?”", "“Which place changed when we added counters?”"],
    routine="Build it, read it in groups of three, say a digit's value, write the numeral, explain the 0.",
    route=["Add the hundred thousands place.", "Read 406,320 from the grouped chart.", "+ 3 ten thousand counters: 436,320.",
           "Tiny forgets the 0: 403,210.", "The value of the 7 in 3 numbers.", "Partition 124,306."],
    ido_watch=["<b>Reads 46,320:</b> “Which place is empty? Write 0.”", "<b>Changes the wrong digit:</b> “Which place did we add to?”"],
    talk="Partner A builds a number with counters, partner B reads it in groups of three; then swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Is the 4 worth 400,000 or 40,000?”", "<b>Says 7 for every value:</b> “Which place? So it is worth ___.”"],
    stuck="Cover the ones part with a card. Read the thousands part. Then the ones part.",
    indep="Check every student's first ★ problem within 2 minutes. Grouped charts and counters on the tables.",
    skip="Protect: build, read in threes, value of a digit. Leave the True or False and the Explain until reading is secure.",
    exits=["40,000. Shows: value of a digit by place.", "300,042. Shows: read in threes with 0 placeholders."],
    show="Show the chart for 502,130 beside 52,130. “Which place is empty? Why does the 0 matter?”",
    stems="“The value of the ___ in ___ is ___.” “The thousands repeat hundreds, tens, ones.” “The 0 holds the empty place.”",
    support="A grouped place value chart, counters, a card to cover a part, mini whiteboards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: hundred thousands, million, placeholder.",
                      point="10 ten thousands make 1 hundred thousand. The thousands group has its own hundreds, tens and ones, like the ones group.",
                      ell="Point to the 2 groups: “thousands” and “ones”. Students echo. Show the comma between them.",
                      student="“The value of the 4 in 406,320 is 400,000.” Choral, partner, on your own.",
                      tier2="Build the number with counters. Cover one group at a time.",
                      watch="Students who jump from thousands to millions. Response: “The thousands have hundreds, tens and ones too.”")

attach(L, {
    "prereq": [
        N("In this problem we read a 5-digit number.", "4 ten thousands, 2 thousands, 3 hundreds, 0 tens, 5 ones: 42,305.", ["Count each place.", "Write it with a comma."],
          "Frame: “There are ___ ten thousands ...”", "Counters on a chart.", "Writing 4,235. Response: “The tens are empty: write 0.”",
          stuck="Gate: if this is not secure, reteach Numbers to 100,000 first.", tools=[PVT(42305, ["TTh", "Th", "H", "T", "O"])]),
        N("In this problem we name the next place.", "Each place is 10 times the place to its right: 10 ten thousands = 1 hundred thousand.",
          ["Say the places from the right.", "Circle the next one."], "Say the places together.", "A place strip O to HTh.",
          "Circling millions. Response: “Thousands have hundreds too.”", tools=[PVT(100000, C6)]),
        N("In this problem we join 2 parts.", "6 ten thousands and 2 tens: 60,020. The 0s hold the empty places.", ["Write 60,000.", "Put 20 in the tens and ones."],
          "Frame: “60,000 + 20 = ___.”", "A chart to write the digits in.", "Writing 6,020 or 60,0020. Response: “Each part in its place.”", tools=[PVT(60020, C6)]),
    ],
    "ido": [
        N("In this problem we read a 6-digit number.", "Thousands part: 4 hundreds, 0 tens, 6 ones = 406 thousand. Ones part: 320. So 406,320.",
          ["Read the thousands part: 406.", "Say “thousand”.", "Read the ones part: 320.", "Write 406,320."], "Point to each group as you say it.",
          "Cover the ones part with a card.", "Writing 46,320. Response: “An empty place still needs 0.”", say="“How many in the thousands group?”",
          tools=[PVT(406320, C6)]),
        N("In this problem we add counters.", "3 counters in the ten thousands is 30,000 more. Only that digit changes: 406,320 becomes 436,320.",
          ["Add 3 counters to the ten thousands.", "0 becomes 3.", "Read 436,320."], "Frame: “The ___ place changed.”", "Move real counters.",
          "Writing 409,320. Response: “Which place did we add to?”", student="“The ten thousands changed.”", tools=[PVT(406320, C6)]),
    ],
    "wedo": [
        N("In this problem we check Tiny.", "4 counters in the hundred thousands, none in the ten thousands: 403,210. Tiny left out the 0.",
          ["Count each place.", "The ten thousands is empty: 0.", "Circle False.", "Write 403,210."], "Frame: “Tiny forgot the ___.”",
          "Point to the empty place.", "Circling True. Response: “Is the 4 worth 40,000 or 400,000?”", tools=[PVT(403210, C6)]),
        N("In this problem we find the value of the 7.", "472,692: ten thousands, 70,000. 47,964: thousands, 7,000. 23,671: tens, 70.",
          ["Find the 7.", "Count its place from the right.", "Write its value."], "Frame: “The 7 is in the ___ place.”", "Write each number in a chart.",
          "Writing 7. Response: “7 what?”", tools=[PVT(472692, C6)]),
        N("In this problem we find an 8 in the thousands.", "The thousands is 4th from the right. 328,704 has 8 there.", ["Count 4 places from the right.", "Is it 8?", "Circle it."],
          "Frame: “The 8 is in the ___ place.”", "Write each in a chart.", "Circling 834,492. Response: “That 8 is in the hundred thousands.”",
          tools=[PVT(328704, C6)]),
        N("In this problem we partition 124,306.", "1 hundred thousand, 2 ten thousands, 4 thousands, 3 hundreds, 0 tens, 6 ones. The missing part is 20,000.",
          ["Read each place.", "The 2 is in the ten thousands.", "Write 20,000."], "Frame: “The 2 is worth ___.”", "Part-whole model.",
          "Writing 2,000. Response: “Count the places.”", tools=[{"k": "partwhole", "whole": 124306, "parts": [100000, 20000, 4000, 300, 6]}]),
    ],
    "youdo": [
        N("In this problem we read a 6-digit number.", "Thousands part 215, ones part 403: 215,403.", ["Count each place.", "Read in 2 groups.", "Write it."],
          "Frame: “___ thousand, ___.”", "Cover one group.", "Writing 215,43. Response: “The tens are empty: 0.”", tell="“Count every place, even empty ones.”",
          tools=[PVT(215403, C6)]),
        N("In this problem we choose a value.", "The 4 is in the thousands place: 4,000.", ["Find the 4.", "Count its place.", "Circle c)."], "Read the choices aloud.",
          "Write 124,306 in a chart.", "Circling d). Response: “Count the places from the right.”", tell="“Find the place first.”", tools=[PVT(124306, C6)]),
        N("In this problem we write a number in a chart.", "690,018: HTh 6, TTh 9, Th 0, H 0, T 1, O 8.", ["Read in 2 groups: 690 and 018.", "One digit in each box.", "Write 0 in empty places."],
          "Frame: “The ___ goes in the ___ place.”", "Counters first.", "Leaving boxes empty. Response: “Every place needs a digit.”", tell="“6 boxes, 6 digits.”",
          tools=[PVT(690018, C6)]),
        N("In this problem we find 5 hundred thousands.", "Hundred thousands is 6th from the right. 512,064 and 500,300 have a 5 there.",
          ["Count 6 places from the right.", "Is it 5?", "Circle all that are."], "Frame: “The 5 is worth ___.”", "Write each in a chart.",
          "Circling 50,300. Response: “It has 5 digits. Is there a hundred thousands?”", tell="“There may be more than 1.”", tools=[PVT(512064, C6)]),
        N("In this problem we compare.", "99,999 has no hundred thousands; 100,000 has 1. So 99,999 &lt; 100,000.", ["Count the digits.", "Compare the biggest place.", "Write &lt;."],
          "Frame: “___ is less than ___.”", "Both in charts.", "Writing &gt; because of many 9s. Response: “Which has a hundred thousand?”",
          tell="“Look at the biggest place.”", tools=[PVT(100000, C6)]),
        N("In this problem we add 2 hundred thousands.", "3 hundred thousands + 2 = 5 hundred thousands: 504,521. Only that digit changes.",
          ["Add 2 counters.", "3 becomes 5.", "Read 504,521."], "Frame: “The ___ place changed.”", "Move counters.", "Writing 304,721. Response: “Which place?”",
          tell="“Only 1 place changes.”", tools=[PVT(304521, C6)]),
        N("In this problem we compare 2 digits.", "8 is a bigger digit, but it is in the thousands: 8,000. The 7 is in the ten thousands: 70,000. So False.",
          ["Find the 8: 8,000.", "Find the 7: 70,000.", "Compare.", "Circle False."], "Frame: “The 7 is worth more because ___.”",
          "Chart with values under it.", "Circling True because 8 &gt; 7. Response: “Look at the places.”", tell="“Compare values, not digits.”",
          reveals="Value comes from place, not the digit. Skip if overloaded.", tools=[PVT(578620, C6)]),
        N("In this problem we explain.", "The smallest 6-digit number is 100,000, 1 more than 99,999. Every 6-digit number has a hundred thousands digit.",
          ["Find the smallest 6-digit number.", "Compare with 99,999.", "Write the reason."], "Frame: “A 6-digit number has at least 1 ___.”",
          "Count on from 99,999 on a chart.", "Writing “more digits is bigger” only. Response: “Why? Which place?”", tell="“Use a place word.”"),
    ],
    "exit": [
        N("In this problem we find a value.", "The 4 is in the ten thousands: 40,000.", ["Find the place.", "Write the value."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 4,000. Note it.", reveals="Value of a digit by place."),
        N("In this problem we write a numeral.", "300 thousand, 42: 300,042. The ten thousands, thousands and hundreds hold 0.", ["Write 300.", "Comma.", "Write 042."],
          "Read aloud.", "Read aloud.", "Writing 30,042 or 300,42. Note it.", reveals="Read in threes and 0 placeholders."),
    ],
})
