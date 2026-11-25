"""Grade 5 · Numbers to 1,000,000 (G5 W01).
Sources: WRM Year 6 Autumn Block 1 (Place value) Step 1 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). The places O, T, H, Th, TTh, HTh (each 10 times the place to its right); read a 6-digit number
from a grouped chart; change one place and say what changes; the 0 placeholder (Tiny reads 308,105 as 38,105); the
value of a digit; partition in place order and out of order (2,000 + 8 + 60,000 + 500 + 700,000). Words come in Step 3.
Simplified for Grade 5 (SPED / ELL). Test formats practised: 4-option multiple choice, circle all that apply,
True / False, compare with &lt; &gt;, "Explain". Year build yb78."""
from defs._yb78 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pvc, pwl, gat,
                        eq_svg, expand, PVT, lines, Q, bx)

C6 = ["HTh", "TTh", "Th", "H", "T", "O"]

WARM4 = [
    calc("36 × 4 =", "144", "Multiply", "fluency"),
    Wm(wq("Add.", None, "2/5 + 1/5 = {B}"), "3/5", "2 fifths + 1 fifth = ___", "Fractions", "last term"),
    Wm(wq("Complete.", None, "A right angle is {B}°"), "90", "A right angle is ___ degrees.", "Angles", "last term"),
    Wm(wq("Complete.", None, "0.7 = {B} tenths"), "7", "0.7 = ___ tenths", "Decimals", "last term"),
]

L = dict(
    id="G5_Numbers_to_1000000", warm_h=30, check_h=46,
    tools=["pvchart", "partwhole", "numberline", "grid"],
    grade="Grade 5",
    title="Numbers to 1,000,000",
    ican="I can read, show and partition numbers to 1,000,000 and say the value of each digit.",
    ccss="5.NBT.A.1, 4.NBT.A.2",
    wrm="WRM Year 6 · Autumn Block 1 · Step 1",
    prereq=[
        Q("What number is shown?", "31,043", "What number is shown? ___", pvc(31043, ["TTh", "Th", "H", "T", "O"]), bx("31,043")),
        Q("Complete.", "2,000", "42,305 = 40,000 + ___ + 300 + 5", None, "42,305 = 40,000 + {B} + 300 + 5"),
        Q("What is the value of the 3 in 42,305?", "300", "The value of the 3 in 42,305 is ___.", None, bx("300")),
    ],
    intro=dict(
        vocab=[("place value", "what a digit is worth in its place: the 7 in 371,250 is 70,000"), ("placeholder", "a 0 that holds an empty place: 308,105"),
               ("partition", "split a number into parts: 230,405 = 200,000 + 30,000 + 400 + 5")],
        svg=pvc(371250, C6, group=True, vals=True, mode="digits"),
        rule="Each place is 10 times the place to its right. An empty place still needs a 0.",
        stem="The value of the ___ in ___ is ___.",
    ),
    ido=[
        dict(prompt="What number is shown?", svg=pvc(512407, C6, group=True), work=fr(bx("512,407")), a="512,407",
             notes="Thousands group: 5 hundreds, 1 ten, 2 ones = 512 thousand. Ones group: 4 hundreds, 0 tens, 7 ones = 407."),
        dict(prompt="Partition 503,962.", svg=pvc(503962, C6, mode="digits", vals=True), work=fr("503,962 = 500,000 + {B} + 900 + 60 + 2"),
             a="3,000", notes="Each digit times its place. The ten thousands are empty, so there is no ten thousands part."),
    ],
    wedo=[
        dict(prompt="Tiny says: “The number is 38,105.” Circle True or False.", svg=pvc(308105, C6), work=TF + fr(bx("308,105")),
             a="False: 308,105. The ten thousands place is empty, so write 0."),
        dict(prompt="Add 2 counters to the thousands. What is the number now?", svg=pvc(245130, C6, group=True, ring=2), work=fr(bx("247,130")),
             a="247,130"),
        dict(prompt="Find the total.", svg=eq_svg([["2,000", "+", "8", "+", "60,000"], ["+", "500", "+", "700,000"], ["=", None]]), work="",
             calc=False, a="762,508"),
        dict(prompt="Circle the value of the 6 in 362,415.", work=mc(["6", "6,000", "60,000", "600,000"]), a="c) 60,000"),
    ],
    youdo=[
        dict(stars=1, prompt="What number is shown?", svg=pvc(430562, C6, group=True), work=fr(bx("430,562")), a="430,562"),
        dict(stars=1, prompt="What is the value of the 9 in 591,036?", work=fr(bx("90,000")), a="90,000"),
        dict(stars=1, prompt="Partition 352,140.", svg=expand(352140, per=2)[0], work="", calc=False, a="300,000 + 50,000 + 2,000 + 100 + 40"),
        dict(stars=2, prompt="Circle all the numbers with a 4 worth 40,000.", work=choices(["142,300", "41,230", "400,123", "324,001"]),
             a="142,300 and 41,230"),
        dict(stars=2, prompt="Write &lt; or &gt;.", work=fr("409,999 {B} 410,000"), a="&lt;"),
        dict(stars=2, prompt="Find the missing part.", svg=pwl("1,000,000", ["900,000", None]), work=fr("1,000,000 = 900,000 + {B}"), a="100,000"),
        dict(stars=3, prompt="True or False? 5,000 + 40 + 300,000 + 7 = 305,047.", work=TF, a="True: 300,000 + 5,000 + 40 + 7 = 305,047."),
        dict(stars=3, prompt="Explain why 7 has a different value in 274,815 and 27,481.", work=frs("In 274,815 the 7 is worth {B}.", "In 27,481 the 7 is worth {B}.") + lines(1),
             a="70,000 and 7,000. The 7 is in a different place: ten thousands, then thousands."),
    ],
    exit=[
        dict(wide=True, prompt="What is the value of the 4 in 472,692?", work=fr(bx("400,000")), a="400,000"),
        dict(wide=True, prompt="Complete.", work=fr("604,821 = 600,000 + {B} + {B} + 20 + 1"), a="4,000 and 800"),
    ],
)
L["student_intro"] = "In this lesson we will read and partition numbers to 1,000,000. We say the value of each digit."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, fraction strips for box 2, a right-angle checker for box 3 and a tenths strip for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 1 · Step 1 · Numbers to 1,000,000"
L["guide_url"] = "https://drive.google.com/file/d/1st3pAXS7XmYvrOhEwVg8gWM1FlePWWQs/view"
L["guide"] = guide(
    one="Every 6-digit number is built place by place (O, T, H, Th, TTh, HTh), so the place of a digit sets its value: “The value of the ___ in ___ is ___.”",
    dnm="an empty place still needs a 0 (308,105 is not 38,105). Parts can come in any order: 2,000 + 8 + 60,000 + 500 + 700,000 = 762,508.",
    model="A grouped place value chart (Thousands H T O | Ones H T O) with counters; values written under the digits.",
    avoid="Number words (Step 3); 7-digit numbers (Step 2).",
    strands=["multiply (fluency)", "fractions (last term)", "angles (last term)", "decimals (last term)"],
    checks=["31,043 from a chart.", "42,305 = 40,000 + 2,000 + 300 + 5.", "The 3 in 42,305 is 300."],
    gate="if students cannot draw or read 31,043 and partition 42,305, reteach 5-digit place value first (TA pre-teach).",
    vocab=[("place value", "what a digit is worth in its place"), ("placeholder", "a 0 that holds an empty place"), ("partition", "split into parts")],
    words=["“Which place is this? What is each counter worth here?”", "“Read it from the biggest place.”", "“The place is empty: what do we write?”"],
    routine="Build it, read it in groups, say a digit's value, partition, check the 0s.",
    route=["Read 512,407 from the grouped chart.", "Partition 503,962.", "Tiny forgets the 0.", "Add 2 thousands.",
           "Parts out of order: 762,508.", "Value of the 6."],
    ido_watch=["<b>Reads 51,247:</b> “Count every place, even empty ones.”", "<b>Writes 40,000 for the 4:</b> “Which place is the 4 in?”"],
    talk="Partner A builds a number, partner B partitions it; then swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Is the 3 worth 300,000 or 30,000?”", "<b>Adds the parts in the order given and loses track:</b> “Put each part in the chart first.”"],
    stuck="Write each part in the grouped chart, one digit per place, then read the number.",
    indep="Check every student's first ★ problem within 2 minutes. Grouped charts and counters on the tables.",
    skip="Protect: read, value of a digit, standard partition. Leave the out-of-order True or False and the Explain until the chart is secure.",
    exits=["400,000. Shows: value of a digit by place.", "4,000 and 800. Shows: partition by place."],
    show="Show a chart with an empty ten thousands place. “What number is this? Why must we write a 0?”",
    stems="“The value of the ___ in ___ is ___.” “The place is empty, so I write 0.” “Each place is 10 times the place to its right.”",
    support="A grouped place value chart, counters, a Gattegno chart, mini whiteboards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: place value, placeholder, partition.",
                      point="Each place is 10 times the place to its right, so the same digit 7 is 70,000 in one place and 7,000 in the next.",
                      ell="Point to each place and say it. Students echo. Arabic support on the vocab card.",
                      student="“The value of the 7 in 371,250 is 70,000.” Choral, partner, on your own.",
                      tier2="Write the value under each digit. Cover places not in use.",
                      watch="Students who say the digit, not the value. Response: “Which place? So it is worth ___.”")

attach(L, {
    "prereq": [
        N("In this problem we read a 5-digit number.", "3 ten thousands, 1 thousand, 0 hundreds, 4 tens, 3 ones: 31,043.", ["Count each place.", "Write it."],
          "Frame: “There are ___ ten thousands ...”", "Counters.", "Writing 3,143. Response: “The hundreds are empty: 0.”",
          stuck="Gate: if this is not secure, reteach 5-digit place value first.", tools=[PVT(31043, ["TTh", "Th", "H", "T", "O"])]),
        N("In this problem we find a missing part.", "42,305: the 2 is in the thousands: 2,000.", ["Read each place.", "Find the missing one."],
          "Frame: “The 2 is worth ___.”", "Part-whole model.", "Writing 200. Response: “Count the places.”", tools=[{"k": "partwhole", "whole": 42305, "parts": [40000, 2000, 300, 5]}]),
        N("In this problem we find a value.", "The 3 is in the hundreds: 300.", ["Find the 3.", "Name its place."], "Frame: “The 3 is in the ___ place.”",
          "Chart.", "Writing 3. Response: “3 what?”", tools=[PVT(42305, ["TTh", "Th", "H", "T", "O"])]),
    ],
    "ido": [
        N("In this problem we read a 6-digit number.", "Thousands group 512, ones group 407: 512,407. The tens are empty: 0.",
          ["Count the thousands group: 512.", "Say “thousand”.", "Count the ones group: 407.", "Write 512,407."], "Point to each group.",
          "Cover one group.", "Writing 512,47. Response: “Every place needs a digit.”", say="“Start from the biggest place.”", tools=[PVT(512407, C6)]),
        N("In this problem we partition.", "Each digit times its place: 500,000 + 3,000 + 900 + 60 + 2. No ten thousands part.",
          ["Read the values under the chart.", "The 3 is in the thousands: 3,000.", "Skip the 0."], "Frame: “The ___ is worth ___.”",
          "Values written under the digits.", "Writing 30,000. Response: “Which place is the 3 in?”", student="“We skip the empty place.”", tools=[PVT(503962, C6)]),
    ],
    "wedo": [
        N("In this problem we check Tiny.", "3 hundred thousands, no ten thousands: 308,105. Tiny dropped the 0.", ["Count each place.", "The ten thousands is empty.", "Circle False."],
          "Frame: “Tiny forgot the ___.”", "Point to the empty place.", "Circling True. Response: “Is the 3 worth 300,000?”", tools=[PVT(308105, C6)]),
        N("In this problem we add 2 thousands.", "5 thousands + 2 = 7 thousands: 247,130. Only that digit changes.", ["Read 245,130.", "Add 2 thousands.", "247,130."],
          "Frame: “The ___ place changed.”", "Move counters.", "Writing 245,330. Response: “Which place did we add to?”", tools=[PVT(245130, C6)]),
        N("In this problem the parts are out of order.", "Put each part in its place: 7 HTh, 6 TTh, 2 Th, 5 H, 0 T, 8 O: 762,508.",
          ["Write each part in a chart.", "Fill empty places with 0.", "Read 762,508."], "Frame: “The total is ___.”", "Chart.",
          "Writing 2,860,500,700... Response: “Put each part in its place.”", tools=[PVT(762508, C6)]),
        N("In this problem we choose a value.", "The 6 is in the ten thousands: 60,000.", ["Find the 6.", "Count its place.", "Circle c)."], "Read the choices aloud.",
          "Chart.", "Circling d). Response: “Count from the right.”", tools=[PVT(362415, C6)]),
    ],
    "youdo": [
        N("In this problem we read a number from counters.", "Thousands group 430, ones group 562: 430,562.", ["Count each place.", "Read in groups.", "Write it."],
          "Frame: “___ thousand, ___.”", "Cover a group.", "Writing 43,562. Response: “The thousands are empty: 0.”", tell="“Count every place.”", tools=[PVT(430562, C6)]),
        N("In this problem we find a value.", "The 9 is in the ten thousands: 90,000.", ["Find the 9.", "Count its place.", "Write the value."],
          "Frame: “The 9 is worth ___.”", "Chart.", "Writing 9,000. Response: “Count from the right.”", tell="“Find the place first.”", tools=[PVT(591036, C6)]),
        N("In this problem we partition.", "300,000 + 50,000 + 2,000 + 100 + 40. No ones part.", ["Chart.", "Write each value.", "Skip the 0."],
          "Frame: “The ___ is worth ___.”", "Values under a chart.", "Writing a part for the 0. Response: “0 ones is no part.”", tell="“One part for each digit that is not 0.”",
          tools=[PVT(352140, C6)]),
        N("In this problem we find a 4 worth 40,000.", "40,000 means a 4 in the ten thousands, 5th from the right: 142,300 and 41,230.",
          ["Count 5 places from the right.", "Is it 4?", "Circle all."], "Frame: “The 4 is worth ___.”", "Charts.", "Circling 400,123. Response: “That 4 is worth 400,000.”",
          tell="“There may be more than 1.”", tools=[PVT(142300, C6)]),
        N("In this problem we compare.", "Compare from the biggest place: both 4 HTh; 0 TTh vs 1 TTh. 409,999 &lt; 410,000.", ["Line up the places.", "Find the first different digit.", "Write &lt;."],
          "Frame: “___ is less than ___.”", "Both in charts.", "Writing &gt; because of the 9s. Response: “Look at the biggest place first.”",
          tell="“Start at the biggest place.”", tools=[PVT(410000, C6)]),
        N("In this problem we partition 1 million.", "1,000,000 = 10 hundred thousands. 900,000 is 9 of them, so 1 more: 100,000.", ["Count in hundred thousands.", "9 + 1 = 10.", "100,000."],
          "Frame: “900,000 + ___ = 1,000,000.”", "Number line in 100,000s.", "Writing 10,000. Response: “Count in hundred thousands.”",
          tell="“Count in 100,000s.”", tools=[{"k": "partwhole", "whole": 1000000, "parts": [900000, 100000]}]),
        N("In this problem the parts are out of order.", "300,000 + 5,000 + 40 + 7: 3 HTh, 0 TTh, 5 Th, 0 H, 4 T, 7 O = 305,047. True.",
          ["Write each part in a chart.", "Read the number.", "Circle True."], "Frame: “It is true because ___.”", "Chart.",
          "Circling False because of the order. Response: “Does the order matter when we add?”", tell="“Put each part in its place.”",
          reveals="Partition out of order. Skip if overloaded.", tools=[PVT(305047, C6)]),
        N("In this problem we explain.", "The 7 is in the ten thousands in 274,815 (70,000) and in the thousands in 27,481 (7,000).",
          ["Find each 7.", "Name each place.", "Write the reason."], "Frame: “The 7 is in a different ___.”", "Two charts.",
          "Saying “the numbers are different”. Response: “Use the word place.”", tell="“Use the word place.”", tools=[PVT(274815, C6)]),
    ],
    "exit": [
        N("In this problem we find a value.", "The 4 is in the hundred thousands: 400,000.", ["Find the place.", "Write the value."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 40,000. Note it.", reveals="Value of a digit from its place."),
        N("In this problem we partition.", "604,821 = 600,000 + 4,000 + 800 + 20 + 1.", ["Find the thousands and hundreds.", "Write the values."], "Read aloud.",
          "Read aloud.", "Writing 4 and 8. Note it.", reveals="Partition by place."),
    ],
})
