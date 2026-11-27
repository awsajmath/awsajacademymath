"""Grade 5 · Solve problems with multiplication (G5 W03).
Sources: WRM Year 6 Autumn Block 2 (Addition, subtraction, multiplication and division) Step 8 teaching slides,
worksheet, answers and its Guide D teaching guide (Curriculum Hub). Choose a quick way to multiply instead of long
multiplication: split the multiplier (342 × 12 = 342 × 10 + 342 × 2), adjust (63 × 99 = 6,300 − 63), multiply by 10 and
halve for × 5 (628 × 5 = 6,280 ÷ 2), or use factors (16 × 6 = 8 × 12). Pictures: partition bars with "× 10" and "× 2" over
the parts, and an area bar for × 99 (× 100, then take 1 group away). Simplified for Grade 5 (SPED / ELL). Test formats
practised: 4-option multiple choice, True / False rows, 2-step money and word problems with their own working grid,
"Explain why". Money in QR. Year build yb76."""
from defs._yb76_g5 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, pbar,
                           MUL_T, MC_T, PV_T, GRID_T)
from defs._g4_problems import adjust_bar
from defs._yb48 import nc


def ADJ(n, m):
    return nc(adjust_bar(n, m))


WARM4 = [
    calc("7 × 6 =", "42", "Multiply", "fluency"),
    calc("4,508 + 2,795 =", "7,303", "Add", "last month"),
    Wm(wq("Round 3,748,215 to the nearest 100,000.", None, "{B}"), "3,700,000", "Round 3,748,215 to the nearest 100,000.",
       "Place value", "last week"),
    Wm(wq("Write &lt;, &gt; or =.", None, "0.7 {B} 0.65"), "&gt;", "0.7 ___ 0.65", "Decimals", "last term"),
]

L = dict(
    id="G5_Solve_problems_with_multiplication", warm_h=30, check_h=46,
    tools=["column", "multchart", "pvchart", "grid"],
    grade="Grade 5",
    title="Solve problems with multiplication",
    ican="I can choose a quick way to multiply and solve word problems.",
    ccss="5.NBT.B.5, 4.OA.A.3",
    wrm="WRM Year 6 · Autumn Block 2 · Step 8",
    prereq=[
        calc("34 × 10 =", "340", "Multiply by 10", "check"),
        calc("6 × 100 =", "600", "Multiply by 100", "check"),
        dict(q=big("28 = 4 × {B}"), a="7", slide="28 = 4 × ___"),
    ],
    intro=dict(
        vocab=[("efficient", "quick, with fewer steps"), ("adjust", "change a little: × 100, then take 1 group away"),
               ("factor pair", "2 numbers that multiply to make a number: 4 × 7 = 28")],
        svg=pbar(342, [("× 10", 10, "3,420"), ("× 2", 2, "684")], total="342 × 12 = 3,420 + 684 = 4,104"),
        rule="Look at the numbers first. Split, adjust, × 10 then halve, or use factors. Pick the quickest way.",
        stem="I can multiply by ___ and then add (or subtract) ___. ___ = ___ × ___, so I multiply by ___, then by ___.",
    ),
    ido=[
        dict(wide=True, prompt="Find 342 × 12. Split 12 into 10 and 2.", svg=pbar(342, [("× 10", 10, None), ("× 2", 2, None)]),
             work=frs("342 × 10 = {B}", "342 × 2 = {B}", "{B} + {B} = {B}"), a="3,420; 684; 4,104",
             notes="12 = 10 + 2. 342 × 10 = 3,420. 342 × 2 = 684. Add: 4,104."),
        dict(wide=True, prompt="Find 63 × 99. Use 63 × 100, then adjust.", svg=ADJ(63, 99), work=frs("63 × 100 = {B}", "{B} − 63 = {B}"),
             a="6,300; 6,300 − 63 = 6,237", notes="99 is 1 less than 100. 63 × 100 = 6,300 is 1 group of 63 too many. Take away 63: 6,237."),
        dict(prompt="Find 628 × 5. Multiply by 10, then halve.", work=frs("628 × 10 = {B}", "{B} ÷ 2 = {B}"),
             a="6,280; 6,280 ÷ 2 = 3,140", notes="5 is half of 10. 628 × 10 = 6,280. Half of 6,280 is 3,140."),
    ],
    wedo=[
        dict(prompt="Use factors. Complete.", work=frs("16 × 6 = 8 × 2 × 6", "16 × 6 = 8 × {B}", "16 × 6 = {B}"), a="12; 96"),
        dict(prompt="19 children go on a trip. A ticket costs QR 24. Find the total cost. Use 24 × 20, then adjust.",
             work=frs("24 × 20 = QR {B}", "QR {B} − QR 24 = QR {B}"), a="QR 480; QR 480 − QR 24 = QR 456", multistep=True),
        dict(prompt="Circle True or False.", work=tf_rows("64 × 5 = 640 ÷ 2", "6 × 24 = 12 × 12", "45 × 99 = 4,500 − 99"),
             a="True; True; False (45 × 99 = 4,500 − 45)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 514 × 21. Use the bar model.", svg=pbar(514, [("× 10", 10, None), ("× 10", 10, None), ("× 1", 1, None)]),
             work=frs("514 × 10 = {B}", "{B} + {B} + 514 = {B}"), a="5,140; 5,140 + 5,140 + 514 = 10,794"),
        dict(stars=1, prompt="Find 64 × 5. Multiply by 10, then halve.", work=frs("64 × 10 = {B}", "{B} ÷ 2 = {B}"), a="640; 320"),
        dict(stars=1, prompt="Find the answer.", work=big("126 × 5 ="), calc=True, a="630"),
        dict(stars=2, prompt="Use factors. Complete.", work=frs("36 × 4 = 12 × {B}", "36 × 4 = {B}"), a="12; 144"),
        dict(stars=2, prompt="Which is the same as 45 × 99? Circle.", work=mc(["4,500 − 99", "4,500 − 45", "4,500 + 45", "45 + 99"]),
             a="b) 4,500 − 45 (= 4,455)"),
        dict(stars=2, prompt="A bus has 44 seats. There are 6 buses. How many seats in all?", work=fr("{B} seats"),
             a="264 seats (44 × 6 = 44 × 2 × 3 = 88 × 3 = 264)", multistep=True),
        dict(stars=3, prompt="A laptop costs QR 1,999. A school buys 3 laptops. Find the total cost.", work=frs("QR 2,000 × 3 = QR {B}", "Total: QR {B}"),
             a="QR 6,000; QR 6,000 − QR 3 = QR 5,997", multistep=True),
        dict(stars=3, prompt="Explain why 32 × 25 = 8 × 100.", work=frs("32 = 8 × {B}", "{B} × 25 = 100", "32 × 25 = {B}"),
             a="4; 4; 800. 32 = 8 × 4 and 4 × 25 = 100, so 32 × 25 = 8 × 100 = 800.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find 53 × 99. Use 53 × 100, then adjust.", svg=ADJ(53, 99), work=frs("53 × 100 = {B}", "{B} − 53 = {B}"), a="5,300; 5,247"),
        dict(wide=True, prompt="A machine packs 1,010 boxes in 1 day. There are 32 machines. How many boxes in 1 day?",
             svg=pbar(32, [("× 1,000", 6, None), ("× 10", 1.4, None)]), work=fr("{B} boxes"), a="32,320 boxes", multistep=True),
    ],
)
L["student_intro"] = "In this lesson we will choose a quick way to multiply. Then we solve word problems."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, grid paper for box 2, a place value chart for box 3 and a decimal grid for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 8 · Solve problems with multiplication"
L["guide_url"] = "https://drive.google.com/file/d/18c6fgXxYT-KDYME0wtn2kmMbsrxNs4Oh/view"
L["guide"] = guide(
    one="Many multiplications are quicker than long multiplication: split, adjust (× 99 = × 100 − 1 group), × 10 then halve (× 5), or use factors: “I can multiply by ___ and then subtract ___.”",
    dnm="when we adjust × 99 we take away 1 GROUP (63), not 1: 6,300 − 63. Look at the numbers before choosing.",
    model="A partition bar with “× 10” and “× 2” over the parts, and an area bar for × 99 with the extra group crossed out.",
    avoid="One “best” method for every problem; “add a zero” (say “× 10 makes each digit 10 times bigger”); division problems (later).",
    strands=["multiply (fluency)", "add (last month)", "place value (last week)", "decimals (last term)"],
    checks=["34 × 10 = 340.", "6 × 100 = 600.", "28 = 4 × 7."],
    gate="if × 10 and × 100 are not secure, practice them on a place value chart first.",
    vocab=[("efficient", "quick, with fewer steps"), ("adjust", "× 100, then take 1 group away"), ("factor pair", "2 numbers that multiply to make a number")],
    words=["“Look at the numbers. Is one close to 10 or 100?”", "“99 is 1 less than 100, so take away 1 group.”", "“5 is half of 10, so × 10, then halve.”"],
    routine="Look at the numbers, choose a way, say the way, work it, check with an estimate.",
    route=["342 × 12: split 12 into 10 and 2.", "63 × 99: × 100, then take away 63.", "628 × 5: × 10, then halve.",
           "We Do: factors (16 × 6 = 8 × 12), the train tickets, True or False."],
    ido_watch=["<b>6,300 − 1:</b> “We have 1 group of 63 too many. Take away 63.”", "<b>Forgets to add the 2 parts:</b> “Point to both parts of the bar.”"],
    talk="Partner A says the quick way, partner B works it; swap. Compare: “Which way was quicker? Why?”",
    wedo_watch=["<b>Takes away 1, not 24:</b> “19 tickets is 20 tickets minus 1 TICKET: QR 24.”", "<b>Circles True for 4,500 − 99:</b> “How many groups of 45 are too many?”"],
    stuck="Draw the bar: write the parts over it and find each part first.",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper and multiplication charts on the tables.",
    skip="Protect: split, adjust and × 5 (★). Leave the laptop problem and Explain until the ways are secure.",
    exits=["53 × 99 = 5,300 − 53 = 5,247. Shows: adjusts by 1 group.", "1,010 × 32 = 32,000 + 320 = 32,320. Shows: splits a number to multiply."],
    show="“Is 45 × 99 = 4,500 − 99?” (No: we take away 1 group of 45: 4,455.)",
    stems="“I can multiply by ___ and then subtract ___.” “___ = ___ × ___, so I multiply by ___, then by ___.” “The quicker way is ___ because ___.”",
    support="Grid paper (8 mm), a multiplication chart, a place value chart, bar model cards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: efficient, adjust, factor pair.",
                      point="12 is 10 and 2, so 342 × 12 is 342 × 10 plus 342 × 2. The bar shows both parts: the whole is the sum of the parts.",
                      ell="Point to each part of the bar and say “× 10”, “× 2”. Students echo. Gesture “adjust”: a small twist of the hand.",
                      student="“I can multiply by 10 and by 2, then add.” Rehearse: choral, partner, on your own.",
                      tier2="Use place value counters for 342 × 10. Write each part under the bar before adding.",
                      watch="Students who multiply 342 × 1 for the “1” in 12. Response: “The 1 is 1 ten: 342 × 10.”")

attach(L, {
    "prereq": [
        N("In this problem we multiply by 10.", "× 10 makes each digit 10 times bigger: 34 becomes 340.", ["Each digit moves 1 place left.", "0 holds the ones."],
          "Frame: “34 × 10 = ___.”", "Place value chart: move the counters 1 place.", "Writing 304. Response: “Each digit moves 1 place.”",
          stuck="Gate: if × 10 is not secure, practice on the chart first.", tools=[PV_T(340, ["H", "T", "O"])]),
        N("In this problem we multiply by 100.", "× 100 makes each digit 100 times bigger: 6 becomes 600.", ["Each digit moves 2 places left."],
          "Frame: “6 × 100 = ___.”", "Place value chart.", "Writing 60. Response: “× 100: 2 places.”", tools=[PV_T(600, ["H", "T", "O"])]),
        N("In this problem we find a factor pair.", "4 × 7 = 28, so 4 and 7 are a factor pair of 28.", ["Count in 4s to 28.", "7 jumps."],
          "Frame: “4 × ___ = 28.”", "Multiplication chart: read down the 4 column.", "Writing 6. Response: “4 × 6 = 24.”", tools=[MC_T(4)]),
    ],
    "ido": [
        N("In this problem we split 12 into 10 and 2.", "342 × 12 = 342 × 10 + 342 × 2 = 3,420 + 684 = 4,104: the bar is the 2 parts together.",
          ["12 = 10 + 2.", "342 × 10 = 3,420.", "342 × 2 = 684.", "Add: 4,104."], "Point to each part: “× 10”, “× 2”.",
          "Write each part under the bar.", "Forgetting to add. Response: “The whole bar is both parts.”", say="“What is 12 made of?”",
          tools=[MUL_T(342, 12)]),
        N("In this problem we adjust.", "63 × 99 is 1 group of 63 less than 63 × 100, so 6,300 − 63 = 6,237.",
          ["99 is 1 less than 100.", "63 × 100 = 6,300.", "Take away 1 group: 63.", "6,237."], "Frame: “99 is 1 less than 100.”",
          "Point to the crossed part of the bar.", "Writing 6,299. Response: “1 group of 63 too many.”", say="“How many 63s too many?”",
          tools=[MUL_T(63, 99)]),
        N("In this problem we multiply by 10, then halve.", "5 is half of 10, so 628 × 5 is half of 628 × 10: 6,280 ÷ 2 = 3,140.",
          ["628 × 10 = 6,280.", "Half of 6,280 = 3,140."], "Frame: “5 is half of 10.”", "Halve in parts: 6,000 and 280.",
          "Halving 628 instead. Response: “× 10 first.”", tools=[MUL_T(628, 5)]),
    ],
    "wedo": [
        N("In this problem we use factors.", "16 = 8 × 2, so 16 × 6 = 8 × 2 × 6 = 8 × 12 = 96.", ["16 = 8 × 2.", "2 × 6 = 12.", "8 × 12 = 96."],
          "Partners say: “16 is 8 × 2.”", "Multiplication chart.", "Writing 8 × 6. Response: “Where did the 2 go?”", tools=[MC_T(8)]),
        N("In this problem we adjust with money.", "19 tickets = 20 tickets − 1 ticket: QR 480 − QR 24 = QR 456.",
          ["24 × 20 = 480.", "1 ticket too many: − 24.", "QR 456."], "Pre-teach “ticket”, “total cost”. Frame: “The total cost is QR ___.”",
          "Bar of 20 tickets with 1 crossed out.", "QR 479. Response: “We take away 1 ticket: QR 24.”", tools=[MUL_T(24, 19)]),
        N("In this problem we check 3 statements.", "× 5 = × 10 then halve: true. 6 × 24 = 6 × 2 × 12 = 12 × 12: true. 45 × 99 = 4,500 − 45: so the last is false.",
          ["Check each way.", "Circle True or False."], "Frame: “It is ___ because ___.”", "Work each one on grid paper.",
          "Circling True for the last. Response: “Take away 1 group of 45.”", tools=[MUL_T(45, 99)]),
    ],
    "youdo": [
        N("In this problem we split 21.", "21 = 10 + 10 + 1: 5,140 + 5,140 + 514 = 10,794.", ["514 × 10 = 5,140.", "Twice: 10,280.", "Add 514: 10,794."],
          "Frame: “21 = 10 + 10 + 1.”", "Label each part of the bar.", "Forgetting the × 1 part. Response: “Count the parts: 3.”",
          tell="“Find each part, then add.”", tools=[MUL_T(514, 21)]),
        N("In this problem we use × 10, then halve.", "64 × 10 = 640; half is 320. So 64 × 5 = 320.", ["64 × 10 = 640.", "640 ÷ 2 = 320."],
          "Frame: “Half of ___ is ___.”", "Counters to halve.", "Writing 640. Response: “Now halve it.”", tell="“2 steps: × 10, then halve.”",
          tools=[MUL_T(64, 5)]),
        N("In this problem we choose a way.", "126 × 10 = 1,260; half is 630.", ["× 10: 1,260.", "Halve: 630."], "Frame: “126 × 5 = ___.”",
          "Grid paper.", "Writing 6,300. Response: “× 5 is half of × 10.”", tell="“× 5: × 10, then halve.”", tools=[MUL_T(126, 5)]),
        N("In this problem we use factors.", "36 = 12 × 3, so 36 × 4 = 12 × 3 × 4 = 12 × 12 = 144.", ["36 = 12 × 3.", "3 × 4 = 12.", "12 × 12 = 144."],
          "Frame: “36 = 12 × ___.”", "Multiplication chart.", "Writing 12 × 4. Response: “Where did the 3 go?”", tell="“Split 36 into 12 × 3.”",
          tools=[MC_T(12)]),
        N("In this problem we pick the same value.", "45 × 99 = 45 × 100 − 45 = 4,500 − 45.", ["45 × 100 = 4,500.", "Take away 1 group: 45.", "Circle b)."],
          "Frame: “Take away 1 group of ___.”", "The area bar for × 99.", "Circling a). Response: “1 group of 45, not 99.”", tell="“How many 45s too many?”",
          tools=[MUL_T(45, 99)]),
        N("In this problem we find the seats.", "44 × 6 = 44 × 2 × 3 = 88 × 3 = 264.", ["6 = 2 × 3.", "44 × 2 = 88.", "88 × 3 = 264."],
          "Pre-teach “seats”. Frame: “There are ___ seats.”", "Bar of 6 buses of 44.", "Adding 44 + 6. Response: “6 buses with 44 each: multiply.”",
          tell="“Equal groups: multiply.”", tools=[MUL_T(44, 6)]),
        N("In this problem we adjust money.", "QR 1,999 is QR 1 less than QR 2,000. 3 laptops: QR 6,000 − QR 3 = QR 5,997.",
          ["QR 2,000 × 3 = QR 6,000.", "1 riyal too many each: 3 riyals.", "QR 5,997."], "Pre-teach “laptop”. Frame: “The total is QR ___.”",
          "3 bars of QR 2,000, each with QR 1 crossed out.", "QR 5,999. Response: “Too many by QR 1 for each laptop.”",
          tell="“Round to QR 2,000, then adjust.”", reveals="Adjusts with money. Skip if overloaded.", tools=[MUL_T(1999, 3)]),
        N("In this problem we explain with factors.", "32 = 8 × 4 and 4 × 25 = 100, so 32 × 25 = 8 × 100 = 800.", ["32 = 8 × 4.", "4 × 25 = 100.", "8 × 100 = 800."],
          "Frame: “It is the same because ___.”", "4 groups of 25 counters make 100.", "Saying “32 is not 8.” Response: “32 is 8 groups of 4.”",
          tell="“Find 4 × 25 first.”", reveals="Explains factor strategies. Skip if overloaded.", tools=[MC_T(8)]),
    ],
    "exit": [
        N("In this problem we adjust.", "53 × 100 = 5,300; − 53 = 5,247.", ["× 100.", "Take away 1 group."], "Read the question aloud.",
          "Read aloud; no prompting.", "5,299. Note it.", reveals="Adjusts by 1 group."),
        N("In this problem we split a number.", "1,010 = 1,000 + 10: 32,000 + 320 = 32,320.", ["32 × 1,000.", "32 × 10.", "Add."],
          "Read the question aloud.", "Read aloud.", "3,232. Note it.", reveals="Splits a number to multiply."),
    ],
})

# R7 (page cap: answer-sized boxes made the sheet longer; the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False
