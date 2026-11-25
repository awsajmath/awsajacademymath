"""Grade 4 · Subtract whole numbers with more than four digits.
Sources: WRM Y5 Autumn Block 2 (Addition and subtraction) Step 3 teaching slides, worksheet, answers, true or false,
TA pre-teach and its Guide D teaching guide (Curriculum Hub). The column method for subtraction: line up the digits
by place value, start at the ones, and when the top digit is too small exchange 1 from the next place (also across a
0). Pictures are our own: column subtraction in headed place value columns (colpic from the add lesson), exchanges
shown with the top digit crossed out and its new value small above it. CCSS test item (4.NBT.B.4, NBT Q6):
4,214 − 2,539 in columns. Test formats: column subtraction, multiple choice, "circle all that apply", True / False
with "Explain", a multi-step word problem with a working grid, QR money. Year build yb74."""
from defs._yb74 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, cq, choices)
from defs.g4_add_whole_numbers_more_than_four_digits import colpic

COL = lambda a, b: {"k": "column", "op": "-", "a": a, "b": b, "mode": "steps"}
PVC = lambda d: {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": d}
S = lambda a, b, **k: colpic(a, b, op="−", **k)

WARM4 = [
    calc("56 ÷ 7 =", "8", "Division facts", "fluency"),
    calc("38,724 + 15,368 =", "54,092", "Add with more than 4 digits", "last week"),
    Wm(wq("Round 67,450 to the nearest 10,000.") + big("{B}"), "70,000", "Round 67,450 to the nearest 10,000.", "Rounding", "last month"),
    Wm(wq("How many minutes are in 2 hours?") + big("{B} minutes"), "120", "2 hours = ___ minutes", "Time", "last term"),
]

L = dict(
    id="G4_Subtract_whole_numbers_more_than_four_digits", warm_h=30, check_h=46,
    tools=["column", "pvchart", "barmodel", "grid"],
    grade="Grade 4",
    title="Subtract whole numbers with more than four digits",
    ican="I can subtract numbers with more than 4 digits in columns.",
    ccss="4.NBT.B.4",
    wrm="WRM Year 5 · Autumn Block 2 · Step 3",
    prereq=[
        calc("5,841 − 1,920 =", "3,921", "Column subtraction", "check"),
        dict(q=wq("Complete.") + big("1 thousand =") + big("{B} hundreds"), a="10", slide="1 thousand = ___ hundreds"),
        dict(q=wq("Circle the ten thousands digit in 47,382.") + choices(["4", "7", "3"]), a="4", slide="Which digit is in the ten thousands place in 47,382?"),
    ],
    intro=dict(
        vocab=[("difference", "the answer when you subtract"), ("exchange", "swap 1 of a place for 10 of the next place"),
               ("column", "one place value line you subtract down")],
        svg=S(31534, 3274, answer=True, blanks=False, ex=True, cw=50, rh=56, fs=36),
        rule="Line up the digits by place value. Start with the ones. Top digit too small? Exchange 1 from the next column.",
        stem="There are not enough ___, so I exchange 1 ___ for 10 ___.",
    ),
    ido=[
        dict(prompt="Find 36,582 − 13,201. Start with the ones.", svg=S(36582, 13201), a="23,381 (no exchange)",
             notes="2 − 1 = 1, 8 − 0 = 8, 5 − 2 = 3, 6 − 3 = 3, 3 − 1 = 2. 23,381."),
        dict(prompt="Find 31,534 − 3,274. Line up the ones first.", svg=S(31534, 3274), a="28,260",
             notes="4 − 4 = 0. 3 − 7: exchange 1 hundred for 10 tens, 13 − 7 = 6. 4 − 2 = 2. 1 − 3: exchange 1 ten thousand, 11 − 3 = 8. 2. 28,260."),
        dict(prompt="Find 30,723 − 4,516. There is a 0. Exchange across it.", svg=S(30723, 4516), a="26,207",
             notes="3 − 6: exchange 1 ten, 13 − 6 = 7. 1 − 1 = 0. 7 − 5 = 2. 0 − 4: no thousands, so exchange 1 ten thousand for 10 thousands, 10 − 4 = 6. 2. 26,207."),
    ],
    wedo=[
        dict(prompt="Subtract. Use the columns.", svg=S(4214, 2539), a="1,675"),
        dict(prompt="Amir says 68,945 − 34,758 = 34,213. Circle True or False. Explain.",
             work=TF + fr("The difference is {B}"), a="False. Amir took the smaller digit from the larger. 68,945 − 34,758 = 34,187."),
        dict(prompt="A family has QR 22,658. They spend QR 3,600 on a holiday. How much money is left?", svg=S(22658, 3600),
             work=fr("QR {B}"), a="QR 19,058"),
        dict(prompt="Find 10,000 − 6,727. Circle the answer.", work=mc(["3,273", "4,273", "3,383", "4,383"]), a="a) 3,273"),
    ],
    youdo=[
        dict(stars=1, prompt="Subtract. Use the columns.", svg=S(57315, 22104), a="35,211"),
        dict(stars=1, prompt="Subtract. Is there an exchange?", svg=S(46832, 19024), a="27,808"),
        cq("Subtract.", "34,520 − 679 =", "33,841", stars=1),
        dict(stars=2, prompt="Subtract. Use the columns.", svg=S(245630, 128415), a="117,215"),
        dict(stars=2, prompt="Circle all the differences that are less than 20,000.",
             work=mc(["45,000 − 26,000", "63,200 − 41,100", "30,000 − 10,500", "52,800 − 31,900"]), a="a) 19,000 and c) 19,500"),
        dict(stars=2, prompt="Plane A flies 14,825 km. Plane B flies 9,968 km. How much farther does plane A fly?",
             work=fr("{B} km"), a="4,857", multistep=True),
        dict(stars=3, prompt="Teddy scores 55,890 points. Jack scores 36,475 fewer points than Teddy. 1. Find Jack's score. 2. Find the total score.",
             work=frs("Jack: {B}", "Total: {B}"), a="Jack: 19,415; total: 75,305", multistep=True),
        dict(stars=3, prompt="Rosie says 45,541 − 25,865 = 20,324. Circle True or False. Explain.", svg=S(45541, 25865),
             work=TF + fr("The difference is {B}"), a="False. Rosie took the smaller digit from the larger. 45,541 − 25,865 = 19,676."),
    ],
    exit=[
        dict(wide=True, prompt="Subtract. Use the columns.", svg=S(52413, 18265), a="34,148"),
        cq("Subtract. Use the column method.", "10,000 − 3,456 =", "6,544", wide=True),
    ],
)
L["student_intro"] = "In this lesson we will subtract numbers with more than 4 digits. We line up the columns and exchange when the top digit is too small."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, the column method for box 2, a number line in 10,000s for box 3 and a clock for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 2 · Step 3 · Subtract whole numbers with more than four digits"
L["guide_url"] = "https://drive.google.com/file/d/1m2crr29kf5PDZXZwUyXCiIUM0b6LMubZ/view"
L["guide"] = guide(
    one="We subtract numbers with more than 4 digits with the column method: line up by place value, start at the ones, and exchange when the top digit is too small.",
    dnm="always top digit subtract bottom digit. If the top digit is too small, exchange 1 from the next column (across a 0 too). Never take the smaller from the larger.",
    model="A place value chart with counters (TTh to O) beside the column method; the exchange shown on the chart and in the digits at the same time.",
    avoid="“Take the small number from the big one” in each column; digits not lined up; skipping the exchange across a 0. Say “exchange”, not “borrow”.",
    strands=["division facts (fluency)", "add with more than 4 digits (last week)", "rounding (last month)", "time (last term)"],
    checks=["5,841 − 1,920 = 3,921.", "1 thousand = 10 hundreds.", "The ten thousands digit in 47,382 is 4."],
    gate="if 4-digit column subtraction (5,841 − 1,920) is not secure, stop. Run the TA pre-teach with place value counters first.",
    vocab=[("difference", "the answer when you subtract"), ("exchange", "swap 1 of a place for 10 of the next place"),
           ("column", "one place value line you subtract down")],
    words=["“Line up the columns: ones under ones.”", "“Is the top digit big enough? Do we need to exchange?”",
           "“Exchange 1 ten for 10 ones.”", "“Show me the same move on the chart and in the numbers.”"],
    routine="Line up, start at the ones, ask “top big enough?”, exchange if not, subtract, move left.",
    route=["Line up the digits with headings.", "Start at the ones.", "Ask “Is the top digit big enough?”",
           "If not: cross out the next digit, write 1 less, put 10 more in this column.", "Subtract the column.",
           "Across a 0: go to the next column that is not 0, then exchange down."],
    ido_watch=["<b>Smaller from larger:</b> “Is the top big enough? If not, exchange.”", "<b>Stuck at a 0:</b> “There are no thousands. Exchange 1 ten thousand first.”"],
    talk="Partner A asks “Is the top digit big enough?” for each column. Partner B does the exchange on the chart and in the digits.",
    wedo_watch=["<b>Agrees with Amir:</b> “5 − 8: is the top digit big enough?”", "<b>Picks 4,273:</b> “Add it back to 6,727. Do you get 10,000?”"],
    stuck="Forced choice: “3 tens subtract 7 tens: exchange, yes or no?” Then move 1 counter on the chart.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Word problems have a grid to work on.",
    skip="Protect: line up, top subtract bottom, one clean exchange. Leave the points problem (★★★) until the method is secure.",
    exits=["52,413 − 18,265 = 34,148.", "10,000 − 3,456 = 6,544 (exchange across the zeros)."],
    show="Show Amir's working. “Which is wrong, and why? Fix it.”",
    stems="“___ ones subtract ___ ones is equal to ___.” “There are not enough ___, so I exchange 1 ___ for 10 ___.” “1 thousand equals 10 hundreds.”",
    support="Place value chart and counters, squared paper, the column method tool, a bar model.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: difference, exchange and column.",
                      point="We subtract each column, top subtract bottom. 3 tens subtract 7 tens: not enough, so we exchange 1 hundred for 10 tens. The value stays the same.",
                      ell="Point to the crossed digit: “exchange”. Point to the answer: “difference”. Students echo.",
                      student="“There are not enough tens, so I exchange 1 hundred for 10 tens.” Choral, partner, alone.",
                      tier2="Place value chart and counters: break 1 hundred counter into 10 tens, then take away.",
                      watch="Students who take 3 from 7. Response: “Top subtract bottom. Is the top big enough?”")

attach(L, {
    "prereq": [
        N("In this problem we subtract 4-digit numbers.", "Ones 1 − 0 = 1. Tens 4 − 2 = 2. Hundreds 8 − 9: exchange 1 thousand, 18 − 9 = 9. 4 − 1 = 3. 3,921.",
          ["Ones: 1.", "Tens: 2.", "Hundreds: exchange, 9.", "Thousands: 3."], "Frame: “There are not enough hundreds, so I exchange.”",
          "Place value counters.", "Writing 4,121 (9 − 8). Response: “Top subtract bottom.”", tools=[COL(5841, 1920)]),
        N("In this problem we exchange thousands.", "1 thousand counter swaps for 10 hundred counters: the same value.", ["Take 1 thousand.", "Swap for 10 hundreds."],
          "Frame: “1 thousand = 10 hundreds.”", "Counters: break 1 thousand into 10 hundreds.", "Writing 100. Response: “How many hundred counters?”",
          tools=[PVC(1000)]),
        N("In this problem we find the ten thousands digit.", "47,382 has 5 digits. Count from the ones: O, T, H, Th, TTh. The 4 is in the ten thousands.",
          ["Label the columns.", "Find TTh.", "Circle 4."], "Frame: “The ten thousands digit is ___.”", "Place value chart with labels.",
          "Circling 7. Response: “7 is in the thousands. Count again from the ones.”", tools=[PVC(47382)]),
    ],
    "ido": [
        N("In this problem we subtract with no exchange.", "Every top digit is big enough, so we subtract each column: 23,381.",
          ["Line up.", "Ones: 1.", "Tens: 8.", "Hundreds: 3.", "Thousands: 3.", "Ten thousands: 2."],
          "Frame: “___ ones subtract ___ ones is equal to ___.”", "Counters on the chart beside the columns.",
          "Starting on the left. Response: “Start with the smallest column.”", say="“Start with the smallest place value column.”",
          tools=[COL(36582, 13201)]),
        N("In this problem we subtract with exchanges.", "3 tens − 7 tens: exchange 1 hundred for 10 tens, 13 − 7 = 6. 1 thousand − 3: exchange 1 ten thousand, 11 − 3 = 8. 28,260.",
          ["Line up the ones.", "Ones: 0.", "Tens: exchange, 6.", "Hundreds: 2.", "Thousands: exchange, 8.", "Ten thousands: 2."],
          "Frame: “There are not enough tens, so I exchange 1 hundred for 10 tens.”", "Do each exchange on the chart.",
          "7 − 3 = 4 in the tens. Response: “Top subtract bottom. Is 3 big enough?”", tools=[COL(31534, 3274)]),
        N("In this problem we exchange across a 0.", "0 thousands − 4: there are no thousands, so exchange 1 ten thousand for 10 thousands. 10 − 4 = 6. 26,207.",
          ["Ones: exchange, 7.", "Tens: 0.", "Hundreds: 2.", "Thousands: exchange from the ten thousands, 6.", "Ten thousands: 2."],
          "Frame: “There are no thousands, so I exchange 1 ten thousand.”", "Counters: break the ten thousand.",
          "Writing 4 in the thousands. Response: “0 − 4: is the top big enough?”", tools=[COL(30723, 4516)]),
    ],
    "wedo": [
        N("In this problem we subtract 2,539 from 4,214.", "4 − 9: exchange, 14 − 9 = 5. 0 − 3: exchange, 10 − 3 = 7. 1 − 5: exchange, 11 − 5 = 6. 3 − 2 = 1. 1,675.",
          ["Ones: exchange, 5.", "Tens: exchange, 7.", "Hundreds: exchange, 6.", "Thousands: 1."], "Frame: “There are not enough ___, so I exchange.”",
          "Counters for each exchange.", "Writing 2,325 (smaller from larger). Response: “Top subtract bottom.”", tools=[COL(4214, 2539)]),
        N("In this problem we check Amir's answer.", "Amir did 8 − 5 in the ones. 5 − 8 needs an exchange. 68,945 − 34,758 = 34,187.",
          ["Ones: 5 − 8, exchange.", "Work it out: 34,187.", "Circle False."], "Frame: “Amir is wrong because ___.”", "Counters for the ones.",
          "Circling True. Response: “Which number is on top in the ones?”", tools=[COL(68945, 34758)]),
        N("In this problem we find the money left.", "Spend means take away: QR 22,658 − QR 3,600 = QR 19,058.", ["Line up the ones.", "Thousands: exchange.", "QR 19,058."],
          "Point to “left”. Frame: “They have QR ___ left.”", "Bar model: whole 22,658, part 3,600.",
          "Lining up 3,600 on the left. Response: “Ones under ones.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 22658, "parts": [3600, "?"]}]),
        N("In this problem we subtract from 10,000.", "Count on from 6,727: + 3 = 6,730, + 70 = 6,800, + 200 = 7,000, + 3,000 = 10,000. 3,273.",
          ["Count on, or exchange across the zeros.", "3,273.", "Check: 6,727 + 3,273 = 10,000."], "Frame: “10,000 − 6,727 = ___.”",
          "Number line with jumps.", "Picking 4,273. Response: “Add it back. Do you get 10,000?”", tools=[COL(10000, 6727)]),
    ],
    "youdo": [
        N("In this problem we subtract with no exchange.", "Every top digit is big enough: 35,211.", ["Ones.", "Tens.", "Hundreds.", "Thousands.", "Ten thousands."],
          "Frame: “___ ones subtract ___ ones is equal to ___.”", "Cover all but 1 column.", "Starting on the left. Response: “Start at the ones.”",
          tell="“Start with the ones.”", tools=[COL(57315, 22104)]),
        N("In this problem we subtract with exchanges.", "2 − 4: exchange, 12 − 4 = 8. 2 − 2 = 0. 8 − 0 = 8. 6 − 9: exchange, 16 − 9 = 7. 3 − 1 = 2. 27,808.",
          ["Ones: exchange.", "Tens, hundreds.", "Thousands: exchange.", "Ten thousands."], "Frame: “There are not enough ___, so I exchange.”",
          "Counters for each exchange.", "Writing 4 in the ones (4 − 2). Response: “Top subtract bottom.”", tell="“Is the top digit big enough?”",
          tools=[COL(46832, 19024)]),
        N("In this problem we line up and subtract.", "679 has 3 digits: its 6 goes under the 5 hundreds. 34,520 − 679 = 33,841.",
          ["Write in columns, ones under ones.", "Subtract with exchanges.", "33,841."], "Frame: “34,520 − 679 = ___.”", "Grid paper: 1 digit per square.",
          "Lining up the left digits. Response: “Ones under ones.”", tell="“Line up the ones first.”", tools=[COL(34520, 679)]),
        N("In this problem we subtract 6-digit numbers.", "0 − 5: exchange, 5. 2 − 1 = 1. 6 − 4 = 2. 5 − 8: exchange, 7. 3 − 2 = 1. 2 − 1 = 1. 117,215.",
          ["Ones: exchange.", "Tens, hundreds.", "Thousands: exchange.", "Finish."], "Frame: “I exchange ___ times.”",
          "Write each exchange small.", "Forgetting the 1 less after an exchange. Response: “You took 1 from here. Cross it out.”",
          tell="“Cross out and write 1 less when you exchange.”", tools=[COL(245630, 128415)]),
        N("In this problem we circle all differences under 20,000.", "a) 19,000 and c) 19,500 are less. b) 22,100 and d) 20,900 are not.",
          ["Subtract each one.", "Compare with 20,000.", "Circle all that are less."], "Frame: “___ is less than 20,000.”",
          "Place value chart for 20,000.", "Circling only 1. Response: “Check every one.”", tell="“Check every difference.”"),
        N("In this problem we find how much farther.", "Farther means find the difference: 14,825 − 9,968 = 4,857 km.", ["Line up the ones.", "Subtract with exchanges.", "4,857 km."],
          "Point to “farther”. Frame: “Plane A flies ___ km farther.”", "Bar model: compare 2 bars.", "Adding. Response: “How much farther means find the difference.”",
          tell="“How much farther: subtract.”", tools=[COL(14825, 9968)]),
        N("In this problem we use 2 steps.", "Step 1: fewer means subtract: 55,890 − 36,475 = 19,415. Step 2: total means add: 55,890 + 19,415 = 75,305.",
          ["Subtract to find Jack.", "Add to find the total.", "Check both."], "Frame: “Jack scores ___. The total is ___.”",
          "Bar model: 2 bars, Jack's is shorter.", "Using 36,475 as Jack's score. Response: “36,475 is how many fewer, not Jack's score.”",
          tell="“2 steps: subtract, then add.”", tools=[COL(55890, 36475)], reveals="Plans a multi-step problem."),
        N("In this problem we check Rosie's answer.", "Rosie did 5 − 1 in the ones. 1 − 5 needs an exchange. 45,541 − 25,865 = 19,676.",
          ["Ones: 1 − 5, exchange.", "Work it out: 19,676.", "Circle False."], "Frame: “Rosie is wrong because ___.”", "Counters for each exchange.",
          "Circling True. Response: “Top subtract bottom. Which digit is on top?”", tell="“Top subtract bottom in every column.”",
          reveals="Spots smaller-from-larger."),
    ],
    "exit": [
        N("In this problem we subtract 18,265 from 52,413.", "Exchanges in the ones, tens and thousands. 34,148.", ["Line up.", "Subtract with exchanges.", "34,148."],
          "Read the question aloud.", "Read aloud; no prompting.", "Smaller from larger. Note it.", reveals="Line up and exchange."),
        N("In this problem we subtract from 10,000.", "Exchange across the zeros, or count on from 3,456. 6,544.", ["Exchange or count on.", "6,544."],
          "Read the question aloud.", "Read aloud.", "Writing 7,456 or 7,654. Note it.", reveals="Exchange across 0."),
    ],
})
