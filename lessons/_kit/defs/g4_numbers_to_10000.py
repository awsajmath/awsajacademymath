"""Grade 4 · Numbers to 10,000 (G4 W01).
Sources: WRM Year 5 Autumn Block 1 (Place value) Step 2 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). A 4-digit number on a place value chart (Th H T O) with counters; the value of a digit comes
from its place; adding or taking away 1, 10, 100 or 1,000 changes one place (two when it crosses a 9); the 0
placeholder; break apart 2,607 = 2,000 + 600 + 7. Simplified for Grade 4 (SPED / ELL). Test formats practised:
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
    Wm(wq("Write the time.", svg.clock(3, 15, r=120).replace("<svg ", "<svg data-write=\"1\" ", 1), "{B}"), "3:15", "Write the time on the clock: ___", "Time", "last term"),   # picture fixes (G4): clock 3.5 cm+ on paper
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
        dict(prompt="Yousef says: “6,510 − 10 = 650.” Circle True or False.", work=TF + fr("6,510 − 10 = {B}"),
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
        dict(stars=3, prompt="A library has 4,250 books. It gets 100 more books. It gives away 1,000 books. How many books are left?",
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
    gate="if students cannot read a 3-digit number from a chart, build numbers with counters first (instructional assistant pre-teach: 2,327).",
    vocab=[("digit", "one symbol 0 to 9"), ("value", "what a digit is worth in its place"), ("placeholder", "a 0 that holds an empty place")],
    words=["“What number is shown? How do you know?”", "“What is the value of this digit? Which place is it in?”", "“We add 100. Which place changes?”"],
    routine="Read it, put it on the chart, change one place, say which place changed, read it again.",
    route=["Read 5,442 from counters.", "3,741 + 100: one more hundred.", "3,711 − 10: the tens are empty, write 0.",
           "The value of the 7 in 3 numbers.", "Break apart 2,607.", "2,950 + 100 crosses into the thousands."],
    ido_watch=["<b>Writes 371 for 3,711 − 10:</b> “Which place is empty? Write 0 there.”", "<b>Says “7” for the value:</b> “Which place? So it is worth ___.”"],
    talk="Partner A changes the chart, partner B says which place changed and reads the new number.",
    wedo_watch=["<b>Writes 2,1050:</b> “10 hundreds make 1 thousand. Exchange.”", "<b>Agrees with Yousef:</b> “Build 6,500. Are the 0s needed?”"],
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
        N("In this problem we break apart 2,607.", "2,607 is 2 thousands, 6 hundreds, 0 tens, 7 ones: 2,000 + 600 + 7.",
          ["Read each place.", "The 6 is in the hundreds: 600.", "No tens: no part."], "Frame: “2,607 = 2,000 + ___ + 7.”",
          "Part-whole model with counters.", "Writing 60. Response: “Which place is the 6 in?”", tools=[{"k": "partwhole", "whole": 2607, "parts": [2000, 600, 7]}]),
        N("In this problem we cross a 9.", "9 hundreds + 1 hundred = 10 hundreds = 1 thousand. So the thousands change too: 3,050.",
          ["Add 1 hundred: 10 hundreds.", "Exchange 10 hundreds for 1 thousand.", "Read: 3,050."], "Frame: “10 hundreds make 1 ___.”",
          "Counters: exchange 10 for 1.", "Writing 2,1050 or 2,050. Response: “10 hundreds make 1 thousand.”", tools=[PVT(2950, C4)]),
        N("In this problem we check Yousef's answer.", "650 is only 6 hundreds. 6,510 − 10 keeps 6 thousands and 5 hundreds; the empty tens need 0: 6,500.",
          ["Build 6,510.", "Take 1 ten.", "Read: 6,500.", "Circle False."], "Frame: “Yousef forgot the ___.”",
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
          ["Add 100: 4,350.", "Take 1,000: 3,350.", "Write the answer."], "Pre-teach “gives away”. Frame: “___ books are left.”",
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


_sup(L, {
    "prereq": [
        S(["Put 2 hundreds, 5 tens and 3 ones counters on a H T O mat.", "Count each column.", "Write the digit under each column."],
          ["Draw 2 squares (hundreds), 5 sticks (tens), 3 dots (ones).", "Write 200 + 50 + 3 under them."],
          "“Each column tells how many of that place. 2 hundreds is 200.”", [PVT(253, ["H", "T", "O"])]),
        S(["Build 348 with base 10 blocks: 3 flats, 4 rods, 8 cubes.", "Hold up the 4 rods. Count them in tens: 10, 20, 30, 40."],
          ["Write 348 in a H T O chart.", "Ring the 4. Write 40 under it."],
          "“The 4 is 4 rods. 4 tens are 40.”", [PVT(348, ["H", "T", "O"])]),
        S(["Put 1 flat, 6 rods and 5 cubes on the table.", "Count: 100, 110, 120 ... 160, 161 ... 165."],
          ["Draw a part-whole model: parts 100, 60, 5.", "Write the whole: 165."],
          "“The parts go in their places. Together they make 165.”", [{"k": "partwhole", "whole": 165, "parts": [100, 60, 5]}]),
    ],
    "ido": [
        S(["Put 5, 4, 4 and 2 counters in the Th, H, T, O columns.", "Count each column.", "Say “5 thousands, 4 hundreds, 4 tens, 2 ones.”"],
          ["Write 5,000 + 400 + 40 + 2 under the chart.", "Write 5,442 with the comma after the thousands."],
          "“Each counter is worth its place. 5 counters in thousands are 5,000.”", [PVT(5442, C4)]),
        S(["Build 3,741 with counters.", "Add 1 hundred counter: 8 hundreds. Read 3,841.", "Build 3,711. Take 1 ten counter: no tens. Read 3,701."],
          ["Draw the chart. Cross out 7 hundreds, write 8.", "Draw 3,711; cross out the 1 ten; write 0 in the tens."],
          "“We change only the place we add to. An empty place needs a 0.”", [PVT(3741, C4), PVT(3711, C4)]),
    ],
    "wedo": [
        S(["Write 7,692, 1,074 and 1,711 on 3 place value mats.", "Put a counter on the 7 in each one.", "Say the place, then the value."],
          ["Draw each number in a Th H T O chart.", "Ring the 7. Write its value under it."],
          "“Same digit 7, different places. The place gives the value.”", [PVT(7692, C4), PVT(1074, C4), PVT(1711, C4)]),
        S(["Build 2,607 with counters: 2 thousands, 6 hundreds, 0 tens, 7 ones.", "Move each column into its own part."],
          ["Draw the part-whole model: 2,000, 600, 7.", "No tens, so no tens part."],
          "“The parts are the places. 6 hundreds are 600.”", [{"k": "partwhole", "whole": 2607, "parts": [2000, 600, 7]}]),
        S(["Build 2,950 with counters. Add 1 hundred: 10 hundreds.", "Exchange 10 hundred counters for 1 thousand counter.", "Read 3,050."],
          ["Draw a number line from 2,900 to 3,100 in hundreds.", "Jump 100 from 2,950 to 3,050."],
          "“10 hundreds make 1 thousand, so 2 places change.”",
          [PVT(2950, C4), {"k": "numberline", "from": 2900, "to": 3100, "step": 50, "labels": [2900, 3000, 3100], "marks": [2950, 3050], "jumps": [[2950, 3050, "+ 100"]]}]),
        S(["Build 6,510 with counters.", "Take away 1 ten counter.", "Read the chart: 6,500. Compare with 650."],
          ["Draw 6,510 and 6,500 in 2 charts.", "Ring the empty tens: it needs a 0."],
          "“Yousef lost the thousands. 6,500 still has 6 thousands.”", [PVT(6510, C4), {"k": "compare", "a": 6500, "b": 650}]),
    ],
    "youdo": [
        S(["Put 2, 4, 1 and 6 counters in the Th, H, T, O columns.", "Count each column. Write the digits."],
          ["Write 2,000 + 400 + 10 + 6.", "Write 2,416."], "“How many in each place? That is the digit.”", [PVT(2416, C4)]),
        S(["Build 4,382 with counters.", "Add 1 thousand counter: read 5,382.", "Build 4,382 again. Add 1 ten counter: read 4,392."],
          ["Draw the chart. Ring the place that changes each time."], "“Adding 1,000 changes the thousands. Adding 10 changes the tens.”",
          [PVT(4382, C4)]),
        S(["Build 6,215 with base 10 blocks or counters.", "Point to the 6. Name its place: thousands."],
          ["Write 6,215 in a chart.", "Write 6,000 under the 6."], "“6 thousands are worth 6,000.”", [PVT(6215, C4)]),
        S(["Write each number on a Th H T O mat.", "Put a counter in the hundreds column of each.", "Is the digit there a 2?"],
          ["Draw 4 charts. Shade the hundreds column.", "Circle the numbers with 2 in the shaded column."],
          "“The hundreds are the 3rd place from the right.”", [PVT(295, C4), PVT(2095, C4), PVT(8216, C4), PVT(1207, C4)]),
        S(["Build 5,094 with counters.", "Split the counters into places: 5 thousands, 9 tens, 4 ones."],
          ["Draw a part-whole model: ?, 90, 4.", "The missing part is 5,000."], "“5 thousands are 5,000.”",
          [{"k": "partwhole", "whole": 5094, "parts": [5000, 90, 4]}]),
        S(["Build 6,904. Add 1 hundred: 10 hundreds.", "Exchange 10 hundreds for 1 thousand.", "Read 7,004."],
          ["Draw a number line from 6,900 to 7,100.", "Jump 100 from 6,904 to 7,004."], "“10 hundreds make 1 thousand.”",
          [PVT(6904, C4), {"k": "numberline", "from": 6900, "to": 7100, "step": 100, "marks": [6904, 7004], "jumps": [[6904, 7004, "+ 100"]]}]),
        S(["Build 4,250 with counters.", "Add 1 hundred counter: 4,350.", "Take away 1 thousand counter: 3,350."],
          ["Draw a bar: 4,250 + 100 = 4,350.", "Then 4,350 − 1,000 = 3,350."], "“First the library gets books, then gives books.”",
          [PVT(4250, C4), {"k": "barmodel", "mode": "partwhole", "whole": 4350, "parts": [4250, 100], "unit": "books"}]),
        S(["Build 3,050 with counters: hundreds column empty.", "Take the 0 away. Read 350. Is it the same?"],
          ["Write 3,050 and 350 in 2 charts.", "Ring the 3: 3,000 or 300?"], "“The 0 keeps the 3 in the thousands.”",
          [PVT(3050, C4), {"k": "compare", "a": 3050, "b": 350}]),
    ],
    "exit": [
        S(["Build 7,004 with counters.", "Point to the 7. Name its place."], ["Write 7,004 in a chart. Write 7,000 under the 7."],
          "“7 thousands are worth 7,000.”", [PVT(7004, C4)], ptools=[PVT(7004, C4)]),
        S(["Build 1,256 with counters.", "Take away 1 hundred counter.", "Read 1,156."], ["Draw the chart. Cross out 2 hundreds, write 1."],
          "“Taking 100 changes the hundreds.”", [PVT(1256, C4)], ptools=[PVT(1256, C4)]),
    ],
})
L["wedo"][0]["guide"] = gd(**{**L["wedo"][0]["guide"].kw, "tools": [PVT(7692, C4), PVT(1074, C4), PVT(1711, C4)]})
L["youdo"][3]["guide"] = gd(**{**L["youdo"][3]["guide"].kw, "tools": [PVT(295, C4), PVT(2095, C4), PVT(8216, C4), PVT(1207, C4)]})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 7 × 3.", steps=["Read 7 × 3 as 7 groups of 3.", "Count in 3s 7 times.", "Write 21."],
         point="7 × 3 is 7 equal groups of 3: 3, 6, 9, 12, 15, 18, 21.", ell="Frame: “7 groups of 3 is ___.”",
         tier2="Use the multiplication chart: row 7, column 3.", watch="Writing 10 (adds). Response: “Times means groups of.”",
         tools=[{"k": "array", "rows": 7, "cols": 3, "showTotal": True}, {"k": "multchart", "hit": [7, 3]}],
         support=dict(concrete=["Make 7 groups of 3 counters.", "Count them in 3s."], visual=["Draw a 7 by 3 array of dots.", "Count each row: 3, 6, 9 ... 21."],
                      say="“7 rows of 3 make 21.”", tools=[{"k": "equalgroups", "groups": 7, "each": 3, "total": 21}])),
    _gd0(intro="In this box we read the time.", steps=["The short hand is just past 3.", "The long hand points to 3: 15 minutes.", "Write 3:15."],
         point="The long hand counts minutes in 5s: 3 on the clock is 15 minutes past.", ell="Frame: “It is ___ fifteen.”",
         tier2="Count the 5s around the clock with a finger.", watch="Writing 3:03. Response: “Count the minutes in 5s.”",
         tools=[{"k": "clock", "time": "3:15"}],
         support=dict(concrete=["Set 3:15 on a toy clock.", "Count in 5s to the long hand: 5, 10, 15."], visual=["Draw a clock. Shade a quarter from 12 to 3."],
                      say="“Quarter past 3 is 3:15.”", tools=[{"k": "clock", "time": "3:15"}])),
    _gd0(intro="In this box we find the perimeter.", steps=["Write the 4 sides: 6, 4, 6, 4.", "Add them: 20.", "Write cm."],
         point="Perimeter is the distance all the way around, so we add all 4 sides.", ell="Frame: “The perimeter is ___ cm.”",
         tier2="Trace the sides with a finger and say each length.", watch="Writing 10 (2 sides only). Response: “How many sides?”",
         tools=[{"k": "grid", "cols": 6, "rows": 4}],
         support=dict(concrete=["Make a 6 by 4 rectangle with string on cm grid paper.", "Count the cm all around."],
                      visual=["Draw the rectangle. Write 6, 4, 6, 4 on the sides.", "Add: 6 + 4 + 6 + 4 = 20."],
                      say="“We walk all the way around: 20 cm.”", tools=[{"k": "grid", "cols": 6, "rows": 4}])),
    _gd0(intro="In this box we name a fraction.", steps=["Count all the parts: 4.", "Count the shaded parts: 3.", "Write 3 over 4."],
         point="The bottom number says how many equal parts; the top number says how many are shaded.", ell="Frame: “___ out of ___ parts are shaded.”",
         tier2="Fold a paper strip into 4 and color 3.", watch="Writing 3 over 1 (shaded over not shaded). Response: “How many parts in all?”",
         tools=[{"k": "fractionbar", "den": 4, "shaded": 3}],
         support=dict(concrete=["Fold a strip into 4 equal parts.", "Color 3 parts."], visual=["Draw a bar in 4 parts. Shade 3."],
                      say="“3 of the 4 equal parts are shaded: 3 quarters.”", tools=[{"k": "fractionbar", "den": 4, "shaded": 3}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 3, "showTotal": True}, {"k": "areamodel", "a": 7, "b": 3, "split": "place"}, {"k": "multchart", "hit": [7, 3]}],
        [{"k": "clock", "time": "3:15"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [15], "label": "minutes past the hour"}],
        [{"k": "grid", "cols": 6, "rows": 4}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "areatiles", "cols": 6, "rows": 4}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4"}]}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 3}}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": 253, "show": "hidden", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 253, "split": True}, {"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": "ends", "marks": [253]}],
        [{"k": "pvchart", "digits": 348, "show": "hidden", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 348, "split": True}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": "ends", "marks": [348]}],
        [{"k": "pvchart", "digits": 165, "show": "hidden", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 165, "split": True}, {"k": "partwhole", "whole": 165, "parts": [100, 60, 5]}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": 5442, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 5442, "split": True}, {"k": "numberline", "from": 5000, "to": 6000, "step": 100, "labels": "ends", "marks": [5442]}],
        [{"k": "pvchart", "digits": 3741, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 3741, "split": True}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3741]}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": 7692, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 7692, "split": True}, {"k": "numberline", "from": 7000, "to": 8000, "step": 100, "labels": "ends", "marks": [7692]}],
        [{"k": "partwhole", "whole": 2607, "parts": [2000, 600, 7]}, {"k": "barmodel", "mode": "partwhole", "whole": 2607, "parts": [2000, 600, 7]}],
        [{"k": "pvchart", "digits": 2950, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 2950, "split": True}, {"k": "partwhole", "whole": "?", "parts": [2950, 100], "answer": 3050}],
        [{"k": "pvchart", "digits": 6510, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 6510, "split": True}, {"k": "partwhole", "whole": 6510, "parts": [10, "?"], "answer": 6500}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": 2416, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 2416, "split": True}, {"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": "ends", "marks": [2416]}],
        [{"k": "pvchart", "digits": 4382, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 4382, "split": True}, {"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "ends", "marks": [4382]}],
        [{"k": "pvchart", "digits": 6215, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 6215, "split": True}, {"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": "ends", "marks": [6215]}],
        [{"k": "pvchart", "digits": 295, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 295, "split": True}, {"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": "ends", "marks": [295]}],
        [{"k": "partwhole", "whole": 5094, "parts": [5000, 90, 4]}, {"k": "barmodel", "mode": "partwhole", "whole": 5094, "parts": [5000, 90, 4]}],
        [{"k": "pvchart", "digits": 6904, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 6904, "split": True}, {"k": "partwhole", "whole": "?", "parts": [6904, 100], "answer": 7004}],
        [{"k": "pvchart", "digits": 4250, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 4250, "split": True}, {"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "ends", "marks": [4250]}],
        [{"k": "pvchart", "digits": 3050, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 3050, "split": True}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3050]}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": 7004, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 7004, "split": True}, {"k": "numberline", "from": 7000, "to": 8000, "step": 100, "labels": "ends", "marks": [7004]}],
        [{"k": "pvchart", "digits": 1256, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 1256, "split": True}, {"k": "partwhole", "whole": 1256, "parts": [100, "?"], "answer": 1156}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 7, "each": 3, "total": 21}, {"k": "array", "rows": 7, "cols": 3, "showTotal": True}),
        ({"k": "clock", "time": "3:15"}, {"k": "clock", "time": "3:15"}),
        ({"k": "grid", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}], {"k": "fractionbar", "den": 4, "shaded": 3}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": 253, "show": "hidden", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": "ends", "marks": [253]}),
        ({"k": "pvchart", "digits": 348, "show": "hidden", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 348, "show": "hidden", "cols": ["H", "T", "O"]}),
        ([{"k": "base10", "a": 100, "b": 60, "op": "+"}, {"k": "pvchart", "digits": 165, "show": "hidden", "cols": ["H", "T", "O"]}], {"k": "partwhole", "whole": 165, "parts": [100, 60, 5]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": 5442, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 5442, "show": "hidden", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 3741, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 3741, "show": "hidden", "cols": ["Th", "H", "T", "O"]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": 7692, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 7692, "show": "hidden", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "partwhole", "whole": 2607, "parts": [2000, 600, 7]}, {"k": "partwhole", "whole": 2607, "parts": [2000, 600, 7]}),
        ({"k": "pvchart", "digits": 2950, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 2900, "to": 3100, "step": 50, "labels": [2900, 3000, 3100], "marks": [2950, 3050], "jumps": [[2950, 3050, "+ 100"]]}),
        ({"k": "pvchart", "digits": 6510, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 6510, "show": "hidden", "cols": ["Th", "H", "T", "O"]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 2416, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": "ends", "marks": [2416]}),
        ({"k": "pvchart", "digits": 4382, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 4382, "show": "hidden", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 6215, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 6215, "show": "hidden", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 295, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 295, "show": "hidden", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "partwhole", "whole": 5094, "parts": [5000, 90, 4]}, {"k": "partwhole", "whole": 5094, "parts": [5000, 90, 4]}),
        ({"k": "pvchart", "digits": 6904, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 6900, "to": 7100, "step": 100, "marks": [6904, 7004], "jumps": [[6904, 7004, "+ 100"]]}),
        ({"k": "pvchart", "digits": 4250, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 4350, "parts": [4250, 100], "unit": "books"}),
        ({"k": "pvchart", "digits": 3050, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 3050, "show": "hidden", "cols": ["Th", "H", "T", "O"]}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": 7004, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 7004, "show": "hidden", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 1256, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 1256, "show": "hidden", "cols": ["Th", "H", "T", "O"]}),
    ],
})
# ---- end best tools ----


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402


def _read(n, say=None):
    """a "What number is shown?" support card (plain dict for add_problem)"""
    d = [int(c) for c in f"{n:04d}"]
    return dict(concrete=[f"Put {d[0]}, {d[1]}, {d[2]} and {d[3]} counters in the Th, H, T, O columns.", "Count each column. Write the digits."],
                visual=[f"Write {d[0] * 1000:,} + {d[1] * 100} + {d[2] * 10} + {d[3]}.", f"Write {n:,} with the comma after the thousands."],
                say=say or "“How many in each place? That is the digit.”", tools=[PVT(n, C4)])


# decision 7: a partly worked We Do 1 (the I Do 1 type): each place is counted; students write the number
add_problem(L, "wedo", dict(prompt="What number is shown?", svg=pvc(3215, C4), work=fr("3 thousands, 2 hundreds, 1 ten, 5 ones is " + bx("3,215") + "."), a="3,215",
                            notes="Partly worked: each place is counted. Students write the number with the comma."),
            dict(intro="In this problem we finish the last step.", point="Each place is counted: 3 thousands, 2 hundreds, 1 ten, 5 ones. Students write 3,215, with the comma after the thousands.",
                 steps=["Read the line: 3 thousands, 2 hundreds, 1 ten, 5 ones.", "Write the digits in order: 3, 2, 1, 5.", "Put the comma after the thousands: 3,215."],
                 say="“Each place is counted. Write the number. Where does the comma go?”", student="“The number is 3,215.”",
                 ell="Frame: “There are 3 thousands, 2 hundreds, 1 ten and 5 ones. The number is ___.”", tier2="Counters on a chart: count each column again.",
                 watch="Writing 3215 or 32,15. Response: “The comma goes after the thousands.”",
                 stuck="Reteach the prerequisite: read a 3-digit number from counters. Build 215 on a H T O chart.", tools=[PVT(3215, C4)]),
            _read(3215, "“3 thousands, 2 hundreds, 1 ten, 5 ones: 3,215.”"),
            best=[PVT(3215, C4), {"k": "base10", "a": 3215, "op": "show"}], tools=(PVT(3215, C4), PVT(3215, C4)), at=0)
# decision 7: 3 ★ problems of one type in a row (What number is shown?): 2,416 and new 3,508 and 1,762; then + 1,000 / + 10 and the value of the 6
for _n, _at in ((3508, 1), (1762, 2)):
    _ds = f"{_n:,}"; _d = [int(c) for c in f"{_n:04d}"]
    add_problem(L, "youdo", dict(stars=1, prompt="What number is shown?", svg=pvc(_n, C4), work=fr(bx(_ds)), a=_ds),
                dict(intro="In this problem we read a number from counters.", point=f"{_d[0]} thousands, {_d[1]} hundreds, {_d[2]} tens, {_d[3]} ones: {_ds}."
                     + (" No tens: write 0." if _d[2] == 0 else ""),
                     steps=["Count each place.", "Write the number." + (" Write 0 for the empty tens." if _d[2] == 0 else ""), "Put the comma."],
                     ell="Frame: “There are ___ thousands ...”", tier2="Point and count.",
                     watch=("Writing 358. Response: “The tens are empty. Write 0.”" if _d[2] == 0 else f"Writing {_n} with no comma. Response: “Comma after the thousands.”"),
                     tell="“Count each place. Then write.”",
                     stuck="Reteach the prerequisite: read a 3-digit number from counters. Build 253 on a H T O chart.", tools=[PVT(_n, C4)]),
                _read(_n), best=[PVT(_n, C4), {"k": "base10", "a": _n, "op": "show"}], tools=(PVT(_n, C4), PVT(_n, C4)), at=_at)
_R = "Reteach the prerequisite: read a 3-digit number from counters. Build 253 on a H T O chart and count each column."
_V = "Reteach the prerequisite: the value of a digit in a 3-digit number. In 348, the 4 is 4 rods: 40."
_X = "Reteach the prerequisite: 10 in one place make 1 in the next. Swap 10 hundred counters for 1 thousand counter."
_C = "Reteach the prerequisite: add 1, 10 or 100 to a 3-digit number. Add 1 counter to one column and read the number."
fill_teacher(L, {
    "prereq": [("“How many hundreds? Tens? Ones?”", None), ("“Which place is the 4 in?”", "Reteach the prerequisite: the place names. Point from the right: ones, tens, hundreds."),
               ("“Put each part in its own place.”", "Reteach the prerequisite: 100, 60 and 5 with base 10: 1 flat, 6 rods, 5 cubes.")],
    "ido": [(None, _R), ("“Which place changes? Is a place empty?”", _C)],
    "wedo": [(None, None), ("“Find the 7. Which place is it in?”", _V), ("“The 6 is in which place? What is it worth?”", _V),
             ("“9 hundreds and 1 more hundred. What do we exchange?”", _X), ("“Is Yousef right? Build 6,510 and take 1 ten.”", "Reteach the prerequisite: the 0 placeholder. Build 3,701 with no tens counters.")],
    "youdo": [(None, _R), (None, None), (None, None), (None, _C), (None, _V), (None, _V), (None, _V), (None, _X),
              (None, "Reteach the prerequisite: 1 step first. Add 100 to 4,250 on the chart. Then take 1,000."),
              (None, "Reteach the prerequisite: the 0 placeholder. Cover the 0 in 3,050 and read 350.")],
    "exit": [("“Read it yourself. Which place is the 7 in?”", _V), ("“Read it yourself. Which place changes?”", _C)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "What number is shown?" problems
