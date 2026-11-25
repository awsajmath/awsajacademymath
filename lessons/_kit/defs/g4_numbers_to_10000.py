"""Grade 4 · Numbers to 10,000 (G4 W01).
Sources: WRM Year 5 Autumn Block 1 (Place value) Step 2 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). A 4-digit number on a place value chart (Th H T O) with counters; the value of a digit comes
from its place; adding or taking away 1, 10, 100 or 1,000 changes one place (two when it crosses a 9); the 0
placeholder; partition 2,607 = 2,000 + 600 + 7. Simplified for Grade 4 (SPED / ELL). Test formats practised:
4-option multiple choice, circle all that apply, True / False, "Explain", a 2-step word problem with its own working
grid. Year build yb78."""
import svg
from defs._yb78 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, vis, pvc, pwl,
                        PVT, lines, Q, bx)
from defs._yb48 import rect
from defs._yb18 import rect_parts

C4 = ["Th", "H", "T", "O"]

WARM4 = [
    calc("7 × 3 =", "21", "Multiply", "fluency"),
    Wm(wq("Write the time.", svg.clock(3, 15), "{B}"), "3:15", "Write the time on the clock: ___", "Time", "last term"),
    Wm(wq("Find the perimeter.", rect(6, 4), "{B} cm"), "20", "A rectangle is 6 cm by 4 cm. Perimeter = ___ cm", "Perimeter", "last term"),
    Wm(wq("What fraction is shaded?", rect_parts([1, 1, 1, 1], shaded=(0, 1, 2)), "{B}"), "3/4", "What fraction is shaded? ___",
       "Fractions", "last term"),
]

L = dict(
    id="G4_Numbers_to_10000", warm_h=30, check_h=46,
    tools=["pvchart", "flat", "numberline", "grid"],
    grade="Grade 4",
    title="Numbers to 10,000",
    ican="I can read, write and show numbers to 10,000 and say the value of each digit.",
    ccss="4.NBT.A.2",
    wrm="WRM Year 5 · Autumn Block 1 · Step 2",
    prereq=[
        Q("What number is shown?", "253", "What number is shown? ___", pvc(253, ["H", "T", "O"]), "{B}"),
        Q("What is the value of the 4 in 348?", "40", "The value of the 4 in 348 is ___.", None, "{B}"),
        Q("Complete.", "165", "100 + 60 + 5 = ___", None, "100 + 60 + 5 = {B}"),
    ],
    intro=dict(
        vocab=[("digit", "one symbol from 0 to 9: 3,741 has 4 digits"), ("value", "what a digit is worth in its place: the 7 in 3,741 is 700"),
               ("placeholder", "a 0 that holds an empty place: 3,701")],
        svg=pvc(3741, C4, vals=True),
        rule="The place of a digit gives its value. Each place is 10 times the place to its right.",
        stem="There are ___ thousands, ___ hundreds, ___ tens and ___ ones. The number is ___.",
    ),
    ido=[
        dict(prompt="What number is shown?", svg=pvc(5442, C4), work=fr(bx("5,442")), a="5,442",
             notes="5 thousands, 4 hundreds, 4 tens, 2 ones: 5,442. The comma goes after the thousands."),
        dict(prompt="Add 100 to 3,741. Then take 10 away from 3,711.", svg=pvc(3741, C4, mode="digits", ring=1),
             work=frs("3,741 + 100 = {B}", "3,711 − 10 = {B}"), a="3,841; 3,701",
             notes="+ 100 adds 1 counter to the hundreds: 7 hundreds become 8. 3,711 − 10: the tens are empty, so write a 0 placeholder: 3,701."),
    ],
    wedo=[
        dict(prompt="What is the value of the 7 in each number?", work=frs(f"7,692: {bx(5)}", f"1,074: {bx(5)}", f"1,711: {bx(5)}"),
             a="7,000; 70; 700"),
        dict(prompt="Complete.", svg=pwl("2,607", ["2,000", None, "7"]), work=fr("2,607 = 2,000 + {B} + 7"), a="600"),
        dict(prompt="Find 2,950 + 100.", svg=pvc(2950, C4, mode="digits", ring=1), work=fr("2,950 + 100 = {B}"),
             a="3,050: 10 hundreds make 1 thousand."),
        dict(prompt="Sam says: “6,510 − 10 = 650.” Circle True or False.", work=TF + fr("6,510 − 10 = {B}"),
             a="False. The tens place is empty, so write 0: 6,500."),
    ],
    youdo=[
        dict(stars=1, prompt="What number is shown?", svg=pvc(2416, C4), work=fr(bx("2,416")), a="2,416"),
        dict(stars=1, prompt="Complete.", work=frs("4,382 + 1,000 = {B}", "4,382 + 10 = {B}"), a="5,382; 4,392"),
        dict(stars=1, prompt="What is the value of the 6 in 6,215?", work=mc(["6", "60", "600", "6,000"]), a="d) 6,000"),
        dict(stars=2, prompt="Circle all the numbers with a 2 in the hundreds place.", work=choices(["295", "2,095", "8,216", "1,207"]),
             a="295, 8,216 and 1,207 (2,095 has 2 thousands)."),
        dict(stars=2, prompt="Complete.", work=fr("5,094 = {B} + 90 + 4"), a="5,000"),
        dict(stars=2, prompt="Find 6,904 + 100.", work=fr("6,904 + 100 = {B}"), a="7,004"),
        dict(stars=3, prompt="A library has 4,250 books. It gets 100 more books. Then it gives away 1,000 books. How many books are there now?",
             work=frs(f"Step 1: {bx(5)} books", f"Step 2: {bx(5)} books"), a="4,350; 3,350 books", multistep=True),
        dict(stars=3, prompt="Explain why 3,050 has a 0 in the hundreds place.", work=fr("The 0 shows there are no {B}.") + lines(1),
             a="There are no hundreds. The 0 holds the place, so the 3 stays in the thousands (3,000)."),
    ],
    exit=[
        dict(wide=True, prompt="What is the value of the 7 in 7,004?", svg=pvc(7004, C4, mode="digits"), work=fr(bx("7,000")), a="7,000"),
        dict(wide=True, prompt="Find 1,256 − 100. Circle the place that changes.", work=fr("1,256 − 100 = {B}") +
             '<p class="frame"><span class="pick">thousands</span> <span class="pick">hundreds</span> <span class="pick">tens</span> <span class="pick">ones</span></p>',
             a="1,156; the hundreds"),
    ],
)
L["student_intro"] = "In this lesson we will read and show numbers to 10,000. We say the value of each digit."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, a ruler picture for box 3 and fraction strips for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 2 · Numbers to 10,000"
L["guide_url"] = "https://drive.google.com/file/d/1y-Kdv81S2vkA9oOXoBABbw_xpC5J7dog/view"
L["guide"] = guide(
    one="The place of a digit gives its value (Th, H, T, O), so + or − 1, 10, 100 or 1,000 changes one place, unless it crosses a 9: “There are ___ thousands, ___ hundreds, ___ tens and ___ ones.”",
    dnm="2,950 + 100 = 3,050: 10 hundreds make 1 thousand, so 2 places change. Keep the 0 placeholder (3,711 − 10 = 3,701).",
    model="A Th H T O place value chart with counters; the value of each digit written under its place.",
    avoid="The column method for + 10 or + 100 (use place value); “+ 100 only changes the hundreds”.",
    strands=["multiply (fluency)", "time (last term)", "perimeter (last term)", "fractions (last term)"],
    checks=["253 from a chart.", "The 4 in 348 is 40.", "100 + 60 + 5 = 165."],
    gate="if students cannot read a 3-digit number from a chart, build numbers with counters first (TA pre-teach: 2,327).",
    vocab=[("digit", "one symbol 0 to 9"), ("value", "what a digit is worth in its place"), ("placeholder", "a 0 that holds an empty place")],
    words=["“What number is shown? How do you know?”", "“What is the value of this digit? Which place is it in?”", "“We add 100. Which place changes?”"],
    routine="Read it, put it on the chart, change one place, say which place changed, read it again.",
    route=["Read 5,442 from counters.", "3,741 + 100: one more hundred.", "3,711 − 10: the tens are empty, write 0.",
           "The value of the 7 in 3 numbers.", "Partition 2,607.", "2,950 + 100 crosses into the thousands."],
    ido_watch=["<b>Writes 371 for 3,711 − 10:</b> “Which place is empty? Write 0 there.”", "<b>Says “7” for the value:</b> “Which place? So it is worth ___.”"],
    talk="Partner A changes the chart, partner B says which place changed and reads the new number.",
    wedo_watch=["<b>Writes 2,1050:</b> “10 hundreds make 1 thousand. Exchange.”", "<b>Agrees with Sam:</b> “Build 6,500. Are the 0s needed?”"],
    stuck="Build the number with counters. Move 1 counter in or out. Read the chart again.",
    indep="Check every student's first ★ problem within 2 minutes. Place value charts and counters on the tables.",
    skip="Protect: read, value of a digit, + or − 10, 100, 1,000. Leave the library story and the Explain until the chart is secure.",
    exits=["7,000. Shows: value of a digit by its place.", "1,156, the hundreds. Shows: − 100 changes the hundreds."],
    show="Show 4,905 + 100 on the chart. “Which places change? Why not just the hundreds?” (5,005.)",
    stems="“There are ___ thousands, ___ hundreds, ___ tens and ___ ones.” “The 7 is in the ___ place, so it is worth ___.” “Adding 100 changes the ___.”",
    support="A Th H T O place value chart, counters, base 10 blocks, mini whiteboards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: digit, value, placeholder.",
                      point="3,741: the 3 is in the thousands place, so it is worth 3,000. Same digit, different place, different value.",
                      ell="Point to each place and say its name: “thousands, hundreds, tens, ones.” Students echo. Arabic support on the vocab card.",
                      student="“There are 3 thousands, 7 hundreds, 4 tens and 1 one. The number is 3,741.” Choral, partner, on your own.",
                      tier2="Build 3,741 with counters. Write the value under each place.",
                      watch="Students who say the digit, not the value. Response: “Which place? So it is worth ___.”")

attach(L, {
    "prereq": [
        N("In this problem we read a 3-digit number.", "2 hundreds, 5 tens, 3 ones make 253.", ["Count each place.", "Read it."],
          "Frame: “There are ___ hundreds.”", "Counters on a chart.", "Writing 235. Response: “Hundreds first.”",
          stuck="Gate: if this is not secure, build numbers with counters first.", tools=[PVT(253, ["H", "T", "O"])]),
        N("In this problem we find a value.", "The 4 is in the tens place: 4 tens = 40.", ["Find the 4.", "Name its place.", "Say the value."],
          "Frame: “The 4 is in the ___ place.”", "Point to the place on a chart.", "Writing 4. Response: “4 what? 4 tens.”", tools=[PVT(348, ["H", "T", "O"])]),
        N("In this problem we put parts together.", "1 hundred, 6 tens, 5 ones = 165.", ["Hundreds: 1.", "Tens: 6.", "Ones: 5."],
          "Frame: “___ + ___ + ___ = ___.”", "Base 10 blocks.", "Writing 100,605. Response: “Each part goes in one place.”", tools=[PVT(165, ["H", "T", "O"])]),
    ],
    "ido": [
        N("In this problem we read a number from counters.", "Count each place: 5 thousands, 4 hundreds, 4 tens, 2 ones. That is 5,442.",
          ["Count the thousands: 5.", "Count the hundreds: 4.", "Tens: 4. Ones: 2.", "Write 5,442. Comma after the thousands."],
          "Say the stem together.", "Counters on a chart.", "Writing 5442 or 54,42. Response: “The comma goes after the thousands.”",
          say="“How many thousands?”", tools=[PVT(5442, C4)]),
        N("In this problem we add 100 and take away 10.", "+ 100 is 1 more hundred: only the hundreds change. − 10 empties the tens, so 0 holds that place.",
          ["3,741: add 1 hundred counter.", "7 hundreds become 8: 3,841.", "3,711: take 1 ten counter.", "No tens left: write 0. 3,701."],
          "Frame: “Adding 100 changes the ___.”", "Move real counters.", "Writing 371. Response: “Read the chart. Is the place empty?”",
          student="“I write a 0 to hold the place.”", tools=[PVT(3741, C4)]),
    ],
    "wedo": [
        N("In this problem we find the value of the 7.", "Same digit, 3 places: thousands 7,000, tens 70, hundreds 700.",
          ["Find the 7.", "Name its place.", "Write its value."], "Frame: “The 7 is in the ___ place, so it is worth ___.”",
          "Write each number in a chart first.", "Writing 7 every time. Response: “Which place?”", tools=[PVT(7692, C4)]),
        N("In this problem we partition 2,607.", "2,607 is 2 thousands, 6 hundreds, 0 tens, 7 ones: 2,000 + 600 + 7.",
          ["Read each place.", "The 6 is in the hundreds: 600.", "No tens: no part."], "Frame: “2,607 = 2,000 + ___ + 7.”",
          "Part-whole model with counters.", "Writing 60. Response: “Which place is the 6 in?”", tools=[{"k": "partwhole", "whole": 2607, "parts": [2000, 600, 7]}]),
        N("In this problem we cross a 9.", "9 hundreds + 1 hundred = 10 hundreds = 1 thousand. So the thousands change too: 3,050.",
          ["Add 1 hundred: 10 hundreds.", "Exchange 10 hundreds for 1 thousand.", "Read: 3,050."], "Frame: “10 hundreds make 1 ___.”",
          "Counters: exchange 10 for 1.", "Writing 2,1050 or 2,050. Response: “10 hundreds make 1 thousand.”", tools=[PVT(2950, C4)]),
        N("In this problem we check Sam's answer.", "650 is only 6 hundreds. 6,510 − 10 keeps 6 thousands and 5 hundreds; the empty tens need 0: 6,500.",
          ["Build 6,510.", "Take 1 ten.", "Read: 6,500.", "Circle False."], "Frame: “Sam forgot the ___.”",
          "Counters on a chart.", "Circling True. Response: “Is 650 close to 6,510?”", tools=[PVT(6510, C4)]),
    ],
    "youdo": [
        N("In this problem we read a number from counters.", "2 thousands, 4 hundreds, 1 ten, 6 ones: 2,416.", ["Count each place.", "Write the number.", "Put the comma."],
          "Frame: “There are ___ thousands ...”", "Point and count.", "Writing 2416 with no comma. Response: “Comma after the thousands.”",
          tell="“Count each place. Then write.”", tools=[PVT(2416, C4)]),
        N("In this problem we add 1,000 and 10.", "+ 1,000 changes the thousands: 5,382. + 10 changes the tens: 4,392.", ["Find the place.", "Add 1 there.", "Read it."],
          "Frame: “Adding 1,000 changes the ___.”", "Chart and counters.", "Changing the wrong place. Response: “Is 1,000 thousands or tens?”",
          tell="“Only 1 place changes.”", tools=[PVT(4382, C4)]),
        N("In this problem we choose the value.", "The 6 is in the thousands place: 6,000.", ["Find the 6.", "Name the place.", "Circle d)."],
          "Read the 4 choices aloud.", "Write 6,215 in a chart.", "Circling a) 6. Response: “6 what? 6 thousands.”", tell="“Look at the place.”", tools=[PVT(6215, C4)]),
        N("In this problem we find the 2 in the hundreds.", "Hundreds is the 3rd place from the right. 295, 8,216 and 1,207 have 2 there.",
          ["Count 3 places from the right.", "Is it a 2?", "Circle all that are."], "Pre-teach “circle all”. Frame: “The 2 is in the ___ place.”",
          "Write each number in a chart.", "Circling 2,095. Response: “Is the 2 in the hundreds or thousands?”", tell="“There can be more than 1 answer.”",
          tools=[PVT(2095, C4)]),
        N("In this problem we find the missing part.", "5,094 has 5 thousands: 5,000 + 90 + 4. No hundreds.", ["Read each place.", "Find the 5.", "Write 5,000."],
          "Frame: “The 5 is worth ___.”", "Part-whole model.", "Writing 5. Response: “Which place?”", tell="“Each part is one place.”",
          tools=[{"k": "partwhole", "whole": 5094, "parts": [5000, 90, 4]}]),
        N("In this problem we add 100 across a 9.", "9 hundreds + 1 hundred = 1 thousand: 7,004.", ["Add 1 hundred.", "10 hundreds: exchange.", "Read: 7,004."],
          "Frame: “10 hundreds make ___.”", "Counters: exchange.", "Writing 6,1004 or 6,004. Response: “What do 10 hundreds make?”", tell="“Watch the 9.”",
          tools=[PVT(6904, C4)]),
        N("In this problem the library gets books, then gives books.", "4,250 + 100 = 4,350; 4,350 − 1,000 = 3,350 books.",
          ["Add 100: 4,350.", "Take 1,000: 3,350.", "Write the answer."], "Pre-teach “gives away”. Frame: “There are ___ books now.”",
          "Chart: add 1 hundred, take 1 thousand.", "Stopping at 4,350. Response: “What happens next?”", tell="“2 steps: add, then take away.”",
          reveals="Place value in a 2-step story. Skip if overloaded.", tools=[PVT(4250, C4)]),
        N("In this problem we explain the 0.", "3,050 = 3,000 + 50: no hundreds. Without the 0 we read 350, so the 3 would be worth 300, not 3,000.",
          ["Write 3,050 in a chart.", "Th 3, H 0, T 5, O 0.", "No hundreds: the 0 holds the place."], "Frame: “The 0 shows there are no ___.”",
          "Chart: cover the 0 and read 350. Compare.", "Saying “the 0 means nothing”. Response: “Take it away. What number is left?”",
          tell="“Read the chart first.”", tools=[PVT(3050, C4)]),
    ],
    "exit": [
        N("In this problem we find a value.", "The 7 is in the thousands place: 7,000.", ["Find the place.", "Say the value."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 7. Note it.", reveals="Value of a digit by its place."),
        N("In this problem we take away 100.", "1,256 − 100 = 1,156. Only the hundreds change.", ["Take 1 hundred.", "Circle hundreds."],
          "Read the question aloud.", "Read aloud.", "Changing the tens. Note it.", reveals="− 100 changes the hundreds."),
    ],
})
